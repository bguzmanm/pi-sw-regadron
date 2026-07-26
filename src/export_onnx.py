import argparse
from pathlib import Path

import torch
from torchvision import models

from dataset import load_config


def export_onnx(cfg: dict):
    device = torch.device("cpu")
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
    model.eval()

    image_size = cfg["dataset"]["image_size"]
    dummy = torch.randn(1, 3, image_size, image_size)

    onnx_path = cfg["export"]["onnx_path"]
    Path(onnx_path).parent.mkdir(exist_ok=True)

    torch.onnx.export(
        model,
        dummy,
        onnx_path,
        opset_version=cfg["export"]["opset_version"],
        input_names=["input"],
        output_names=["output"],
        dynamic_axes={"input": {0: "batch_size"}, "output": {0: "batch_size"}},
    )

    import onnx
    onnx_model = onnx.load(onnx_path)
    onnx.checker.check_model(onnx_model)

    size_mb = Path(onnx_path).stat().st_size / (1024 * 1024)
    print(f"ONNX model exported to {onnx_path} ({size_mb:.2f} MB)")
    print(f"Input: {dummy.shape}, Opset: {cfg['export']['opset_version']}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()

    cfg = load_config(args.config)
    export_onnx(cfg)


if __name__ == "__main__":
    main()
