import argparse
from pathlib import Path

import torch
from PIL import Image
from torchvision import models, transforms

from dataset import load_config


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


def predict(model, image_path: str, cfg: dict, device: torch.device):
    size = cfg["predict"]["image_size"]
    transform = transforms.Compose([
        transforms.Resize(int(size * 1.14)),
        transforms.CenterCrop(size),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])

    image = Image.open(image_path).convert("RGB")
    tensor = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(tensor)
        probs = torch.softmax(output, dim=1)
        confidence, predicted = probs.max(1)

    class_names = cfg["dataset"]["class_names"]
    return class_names[predicted.item()], confidence.item(), probs.squeeze().cpu().tolist()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True, help="Path to image")
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()

    cfg = load_config(args.config)
    device = torch.device("mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu")
    model = load_model(cfg, device)

    label, confidence, probs = predict(model, args.image, cfg, device)
    class_names = cfg["dataset"]["class_names"]

    print(f"\nPrediction: {label} ({confidence:.1%})")
    for name, prob in zip(class_names, probs):
        print(f"  {name}: {prob:.1%}")


if __name__ == "__main__":
    main()
