import argparse
from pathlib import Path

import torch
import torch.nn as nn
from sklearn.metrics import classification_report, confusion_matrix, f1_score, precision_score, recall_score
from torchvision import models

from dataset import create_dataloaders, load_config


def build_model(cfg: dict, device: torch.device):
    model_name = cfg["model"].get("name", "mobilenet_v3_small")
    model_fn = getattr(models, model_name)
    model = model_fn(weights=None)
    num_classes = cfg["dataset"]["num_classes"]

    if "efficientnet" in model_name:
        in_features = model.classifier[1].in_features
        model.classifier[1] = nn.Linear(in_features, num_classes)
    else:
        in_features = model.classifier[3].in_features
        model.classifier[3] = nn.Linear(in_features, num_classes)
    return model.to(device)


@torch.no_grad()
def ensemble_evaluate(cfg, seeds, device):
    _, _, test_loader = create_dataloaders(cfg)
    class_names = cfg["dataset"]["class_names"]
    all_probs = []

    for seed in seeds:
        ckpt = f"models/best_model_s{seed}.pt"
        if not Path(ckpt).exists():
            print(f"  Skipping {ckpt} (not found)")
            continue
        model = build_model(cfg, device)
        model.load_state_dict(torch.load(ckpt, map_location=device))
        model.eval()

        seed_probs = []
        for images, _ in test_loader:
            images = images.to(device)
            outputs = model(images)
            probs = torch.softmax(outputs, dim=1)
            seed_probs.append(probs.cpu())
        all_probs.append(torch.cat(seed_probs))

    if not all_probs:
        print("No models found!")
        return

    avg_probs = torch.stack(all_probs).mean(dim=0)
    preds = avg_probs.argmax(dim=1).tolist()

    all_labels = []
    for _, labels in test_loader:
        all_labels.extend(labels.tolist())

    p = precision_score(all_labels, preds, average="weighted")
    r = recall_score(all_labels, preds, average="weighted")
    f1 = f1_score(all_labels, preds, average="weighted")

    print(f"\n{'='*50}")
    print(f"ENSEMBLE ({len(all_probs)} models) — TEST SET")
    print(f"{'='*50}")
    print(f"Precision: {p:.4f}")
    print(f"Recall:    {r:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    print(f"\n{classification_report(all_labels, preds, target_names=class_names)}")

    cm = confusion_matrix(all_labels, preds)
    print(f"Confusion Matrix:\n{cm}")

    target_p, target_r, target_f1 = 0.85, 0.80, 0.82
    print(f"\n--- HU02 Target Check ---")
    print(f"Precision {'PASS' if p >= target_p else 'FAIL'} ({p:.4f} vs {target_p})")
    print(f"Recall    {'PASS' if r >= target_r else 'FAIL'} ({r:.4f} vs {target_r})")
    print(f"F1-Score  {'PASS' if f1 >= target_f1 else 'FAIL'} ({f1:.4f} vs {target_f1})")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--seeds", nargs="+", type=int, default=[42, 123, 777])
    args = parser.parse_args()

    cfg = load_config(args.config)
    device = torch.device("mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")
    ensemble_evaluate(cfg, args.seeds, device)


if __name__ == "__main__":
    main()
