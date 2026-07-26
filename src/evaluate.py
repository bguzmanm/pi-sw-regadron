import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from torchvision import models, transforms

from dataset import create_dataloaders, load_config


def load_model(cfg: dict, device: torch.device):
    model_name = cfg["model"].get("name", "mobilenet_v3_small")
    model_fn = getattr(models, model_name)
    model = model_fn(weights=None)
    num_classes = cfg["dataset"]["num_classes"]

    if "efficientnet" in model_name:
        in_features = model.classifier[1].in_features
        model.classifier[1] = torch.nn.Linear(in_features, num_classes)
    else:
        in_features = model.classifier[3].in_features
        model.classifier[3] = torch.nn.Linear(in_features, num_classes)

    model.load_state_dict(torch.load(cfg["predict"]["checkpoint_path"], map_location=device))
    model.to(device).eval()
    return model


def get_tta_transforms(cfg):
    size = cfg["dataset"]["image_size"]
    norm = transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    base = [transforms.Resize(int(size * 1.14)), transforms.CenterCrop(size)]

    return [
        transforms.Compose(base + [transforms.ToTensor(), norm]),
        transforms.Compose(base + [transforms.RandomHorizontalFlip(p=1.0), transforms.ToTensor(), norm]),
        transforms.Compose(base + [transforms.RandomVerticalFlip(p=1.0), transforms.ToTensor(), norm]),
        transforms.Compose(base + [transforms.RandomRotation(10), transforms.ToTensor(), norm]),
        transforms.Compose(base + [transforms.RandomRotation((-10, 0)), transforms.ToTensor(), norm]),
    ]


@torch.no_grad()
def predict_tta(model, image, transforms_list, device):
    all_probs = []
    for t in transforms_list:
        tensor = t(image).unsqueeze(0).to(device)
        output = model(tensor)
        probs = F.softmax(output, dim=1)
        all_probs.append(probs)
    avg_probs = torch.stack(all_probs).mean(dim=0)
    return avg_probs


@torch.no_grad()
def evaluate_with_tta(model, dataset, transforms_list, device, threshold=0.5):
    from PIL import Image
    all_probs, all_labels = [], []
    for img_path, label in dataset.samples:
        image = Image.open(img_path).convert("RGB")
        all_probs.append(predict_tta(model, image, transforms_list, device).squeeze().cpu())
        all_labels.append(label)

    all_probs = torch.stack(all_probs)
    all_preds = (all_probs[:, 1] >= threshold).long().tolist()
    return all_probs, all_preds, all_labels


@torch.no_grad()
def evaluate_no_tta(model, loader, device, threshold=0.5):
    all_probs, all_labels = [], []
    for images, labels in loader:
        images = images.to(device)
        outputs = model(images)
        probs = F.softmax(outputs, dim=1)
        all_probs.append(probs.cpu())
        all_labels.extend(labels.tolist())

    all_probs = torch.cat(all_probs)
    all_preds = (all_probs[:, 1] >= threshold).long().tolist()

    return all_probs, all_preds, all_labels


def find_best_threshold(model, val_loader, device):
    all_probs, all_labels = [], []
    with torch.no_grad():
        for images, labels in val_loader:
            images = images.to(device)
            outputs = model(images)
            probs = F.softmax(outputs, dim=1)
            all_probs.append(probs.cpu())
            all_labels.extend(labels.tolist())

    all_probs = torch.cat(all_probs)
    all_labels = np.array(all_labels)

    best_f1, best_t = 0, 0.5
    for t in np.arange(0.3, 0.8, 0.01):
        preds = (all_probs[:, 1] >= t).long().tolist()
        f1 = f1_score(all_labels, preds, average="weighted")
        if f1 > best_f1:
            best_f1 = f1
            best_t = t

    return best_t, best_f1


def print_results(all_labels, all_preds, class_names, label=""):
    p = precision_score(all_labels, all_preds, average="weighted")
    r = recall_score(all_labels, all_preds, average="weighted")
    f1 = f1_score(all_labels, all_preds, average="weighted")
    acc = accuracy_score(all_labels, all_preds)

    print(f"\n{'='*50}")
    print(f"TEST SET EVALUATION{f' ({label})' if label else ''}")
    print(f"{'='*50}")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision: {p:.4f}")
    print(f"Recall:    {r:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    print(f"\nClassification Report:")
    print(classification_report(all_labels, all_preds, target_names=class_names))

    cm = confusion_matrix(all_labels, all_preds)
    print(f"Confusion Matrix:\n{cm}")

    target_p, target_r, target_f1 = 0.85, 0.80, 0.82
    print(f"\n--- HU02 Target Check ---")
    print(f"Precision {'PASS' if p >= target_p else 'FAIL'} ({p:.4f} vs {target_p})")
    print(f"Recall    {'PASS' if r >= target_r else 'FAIL'} ({r:.4f} vs {target_r})")
    print(f"F1-Score  {'PASS' if f1 >= target_f1 else 'FAIL'} ({f1:.4f} vs {target_f1})")

    return {"accuracy": acc, "precision": p, "recall": r, "f1": f1, "confusion": cm}


def save_confusion_matrix(cm, class_names):
    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(cm, interpolation="nearest", cmap=plt.cm.Blues)
    ax.set(xticks=range(len(class_names)), yticks=range(len(class_names)),
           xticklabels=class_names, yticklabels=class_names,
           xlabel="Predicted", ylabel="True", title="Confusion Matrix")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    thresh = cm.max() / 2.0
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, format(cm[i, j], "d"),
                    ha="center", va="center",
                    color="white" if cm[i, j] > thresh else "black")
    fig.tight_layout()
    Path("models").mkdir(exist_ok=True)
    plt.savefig("models/confusion_matrix.png", dpi=150)
    print("Confusion matrix saved to models/confusion_matrix.png")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--no-tta", action="store_true", help="Skip TTA")
    args = parser.parse_args()

    cfg = load_config(args.config)
    device = torch.device("mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")
    class_names = cfg["dataset"]["class_names"]

    model = load_model(cfg, device)
    _, val_loader, test_loader = create_dataloaders(cfg)
    test_dataset = test_loader.dataset

    # Step 1: Find best threshold on val set
    print("\n--- Step 1: Threshold tuning on val set ---")
    best_t, best_val_f1 = find_best_threshold(model, val_loader, device)
    print(f"Best threshold: {best_t:.2f} (val F1: {best_val_f1:.4f})")

    # Step 2: Evaluate without TTA (baseline with optimal threshold)
    print("\n--- Step 2: Test evaluation (no TTA, optimal threshold) ---")
    all_probs, all_preds, all_labels = evaluate_no_tta(model, test_loader, device, threshold=best_t)
    results_no_tta = print_results(all_labels, all_preds, class_names, "no TTA + optimal threshold")
    save_confusion_matrix(results_no_tta["confusion"], class_names)

    if not args.no_tta:
        # Step 3: Evaluate with TTA + optimal threshold
        print("\n--- Step 3: Test evaluation (TTA + optimal threshold) ---")
        tta_transforms = get_tta_transforms(cfg)
        all_probs_tta, all_preds_tta, all_labels_tta = evaluate_with_tta(
            model, test_dataset, tta_transforms, device, threshold=best_t
        )
        results_tta = print_results(all_labels_tta, all_preds_tta, class_names, "TTA + optimal threshold")
        save_confusion_matrix(results_tta["confusion"], class_names)

        # Summary comparison
        print("\n" + "=" * 50)
        print("COMPARISON")
        print("=" * 50)
        print(f"{'Metric':<12} {'No TTA':>10} {'TTA':>10} {'Target':>10}")
        print(f"{'Precision':<12} {results_no_tta['precision']:>10.4f} {results_tta['precision']:>10.4f} {'≥ 0.85':>10}")
        print(f"{'Recall':<12} {results_no_tta['recall']:>10.4f} {results_tta['recall']:>10.4f} {'≥ 0.80':>10}")
        print(f"{'F1-Score':<12} {results_no_tta['f1']:>10.4f} {results_tta['f1']:>10.4f} {'≥ 0.82':>10}")


if __name__ == "__main__":
    main()
