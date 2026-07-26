import argparse
from pathlib import Path

import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
from torchvision import models

from dataset import create_dataloaders, load_config


def build_model(cfg: dict) -> nn.Module:
    num_classes = cfg["dataset"]["num_classes"]
    model_name = cfg["model"].get("name", "mobilenet_v3_small")
    weights = "IMAGENET1K_V1" if cfg["model"]["pretrained"] else None

    model_fn = getattr(models, model_name)
    model = model_fn(weights=weights)

    if "efficientnet" in model_name:
        in_features = model.classifier[1].in_features
        model.classifier[1] = nn.Linear(in_features, num_classes)
    else:
        in_features = model.classifier[3].in_features
        model.classifier[3] = nn.Linear(in_features, num_classes)
    return model


def freeze_backbone(model: nn.Module):
    for param in model.features.parameters():
        param.requires_grad = False


def unfreeze_backbone(model: nn.Module):
    for param in model.features.parameters():
        param.requires_grad = True


def mixup_data(x, y, alpha=0.2):
    if alpha <= 0:
        return x, y, y, 1.0
    lam = torch.distributions.Beta(alpha, alpha).sample().item()
    batch_size = x.size(0)
    index = torch.randperm(batch_size, device=x.device)
    mixed_x = lam * x + (1 - lam) * x[index]
    return mixed_x, y, y[index], lam


def train_one_epoch(model, loader, criterion, optimizer, device, mixup_alpha=0.0):
    model.train()
    total_loss, correct, total = 0, 0, 0
    for images, labels in loader:
        images, labels = images.to(device), labels.to(device)

        if mixup_alpha > 0:
            images, labels_a, labels_b, lam = mixup_data(images, labels, mixup_alpha)
            outputs = model(images)
            loss = lam * criterion(outputs, labels_a) + (1 - lam) * criterion(outputs, labels_b)
            preds = outputs.argmax(1)
            correct += (lam * (preds == labels_a).float() + (1 - lam) * (preds == labels_b).float()).sum().item()
        else:
            outputs = model(images)
            loss = criterion(outputs, labels)
            correct += (outputs.argmax(1) == labels).sum().item()

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total_loss += loss.item() * images.size(0)
        total += images.size(0)
    return total_loss / total, correct / total


@torch.no_grad()
def evaluate(model, loader, criterion, device):
    model.eval()
    total_loss, correct, total = 0, 0, 0
    all_preds, all_labels = [], []
    for images, labels in loader:
        images, labels = images.to(device), labels.to(device)
        outputs = model(images)
        loss = criterion(outputs, labels)
        total_loss += loss.item() * images.size(0)
        preds = outputs.argmax(1)
        correct += (preds == labels).sum().item()
        total += images.size(0)
        all_preds.extend(preds.cpu().tolist())
        all_labels.extend(labels.cpu().tolist())
    return total_loss / total, correct / total, all_preds, all_labels


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--seed", type=int, default=None, help="Override seed from config")
    args = parser.parse_args()

    cfg = load_config(args.config)
    seed = args.seed if args.seed is not None else cfg["training"]["seed"]
    torch.manual_seed(seed)
    device = torch.device("mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device} | Seed: {seed}")

    t_cfg = cfg["training"]
    train_loader, val_loader, _ = create_dataloaders(cfg)
    model = build_model(cfg).to(device)

    # Compute class weights from training set
    class_counts = [0] * cfg["dataset"]["num_classes"]
    for _, labels in train_loader.dataset:
        class_counts[labels] += 1
    total = sum(class_counts)
    class_weights = torch.tensor([total / c for c in class_counts], device=device)
    print(f"Class weights: {class_weights.tolist()}")

    label_smoothing = t_cfg.get("label_smoothing", 0.0)
    criterion = nn.CrossEntropyLoss(weight=class_weights, label_smoothing=label_smoothing) if label_smoothing > 0 else nn.CrossEntropyLoss(weight=class_weights)

    optimizer = AdamW(
        filter(lambda p: p.requires_grad, model.parameters()),
        lr=t_cfg["learning_rate"],
        weight_decay=t_cfg["weight_decay"],
    )

    best_val_acc = 0.0
    patience_counter = 0
    Path("models").mkdir(exist_ok=True)
    ckpt_path = f"models/best_model_s{seed}.pt"

    # Phase 1: frozen backbone
    print(f"\n--- Phase 1: Frozen backbone ({t_cfg['freeze_backbone_epochs']} epochs) ---")
    freeze_backbone(model)
    optimizer_frozen = AdamW(
        filter(lambda p: p.requires_grad, model.parameters()),
        lr=t_cfg["learning_rate"],
        weight_decay=t_cfg["weight_decay"],
    )

    for epoch in range(t_cfg["freeze_backbone_epochs"]):
        train_loss, train_acc = train_one_epoch(model, train_loader, criterion, optimizer_frozen, device)
        val_loss, val_acc, _, _ = evaluate(model, val_loader, criterion, device)
        print(f"Epoch {epoch+1}/{t_cfg['freeze_backbone_epochs']} | "
              f"Train Loss: {train_loss:.4f} Acc: {train_acc:.4f} | "
              f"Val Loss: {val_loss:.4f} Acc: {val_acc:.4f}")

    # Phase 2: fine-tune all layers
    print(f"\n--- Phase 2: Fine-tuning ({t_cfg['epochs'] - t_cfg['freeze_backbone_epochs']} epochs) ---")
    unfreeze_backbone(model)
    scheduler = CosineAnnealingLR(optimizer, T_max=t_cfg["epochs"] - t_cfg["freeze_backbone_epochs"])

    for epoch in range(t_cfg["epochs"] - t_cfg["freeze_backbone_epochs"]):
        train_loss, train_acc = train_one_epoch(
            model, train_loader, criterion, optimizer, device,
            mixup_alpha=t_cfg.get("mixup_alpha", 0.0),
        )
        val_loss, val_acc, _, _ = evaluate(model, val_loader, criterion, device)
        scheduler.step()

        if val_acc > best_val_acc:
            best_val_acc = val_acc
            patience_counter = 0
            torch.save(model.state_dict(), ckpt_path)
            print(f"  -> New best model saved (val_acc={val_acc:.4f})")
        else:
            patience_counter += 1

        print(f"Epoch {epoch+1}/{t_cfg['epochs'] - t_cfg['freeze_backbone_epochs']} | "
              f"Train Loss: {train_loss:.4f} Acc: {train_acc:.4f} | "
              f"Val Loss: {val_loss:.4f} Acc: {val_acc:.4f} | "
              f"LR: {scheduler.get_last_lr()[0]:.6f}")

        if patience_counter >= t_cfg["early_stopping_patience"]:
            print(f"\nEarly stopping at epoch {epoch+1}")
            break

    print(f"\nTraining complete. Best val accuracy: {best_val_acc:.4f}")
    print(f"Model saved to {ckpt_path}")


if __name__ == "__main__":
    main()
