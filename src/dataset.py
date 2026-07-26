from pathlib import Path

import yaml
from torch.utils.data import DataLoader
from torchvision import datasets, transforms


def load_config(config_path: str = "config.yaml") -> dict:
    with open(config_path) as f:
        return yaml.safe_load(f)


def get_transforms(cfg: dict, split: str = "train") -> transforms.Compose:
    aug = cfg["augmentation"]
    size = cfg["dataset"]["image_size"]

    if split == "train":
        return transforms.Compose([
            transforms.RandomHorizontalFlip(p=aug["horizontal_flip_p"]),
            transforms.RandomVerticalFlip(p=aug["vertical_flip_p"]),
            transforms.RandomRotation(aug["rotation_degrees"]),
            transforms.ColorJitter(
                brightness=aug["color_jitter"]["brightness"],
                contrast=aug["color_jitter"]["contrast"],
                saturation=aug["color_jitter"]["saturation"],
                hue=aug["color_jitter"]["hue"],
            ),
            transforms.RandomResizedCrop(size, scale=(0.7, 1.0)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
            transforms.RandomErasing(p=aug.get("random_erasing_p", 0.0), scale=(0.02, 0.15)),
        ])
    else:
        return transforms.Compose([
            transforms.Resize(int(size * 1.14)),
            transforms.CenterCrop(size),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
        ])


def create_dataloaders(cfg: dict) -> tuple[DataLoader, DataLoader, DataLoader]:
    batch = cfg["training"]["batch_size"]

    train_ds = datasets.ImageFolder(
        cfg["dataset"]["train_dir"], transform=get_transforms(cfg, "train")
    )
    val_ds = datasets.ImageFolder(
        cfg["dataset"]["val_dir"], transform=get_transforms(cfg, "val")
    )
    test_ds = datasets.ImageFolder(
        cfg["dataset"]["test_dir"], transform=get_transforms(cfg, "test")
    )

    train_loader = DataLoader(train_ds, batch_size=batch, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_ds, batch_size=batch, shuffle=False, num_workers=0)
    test_loader = DataLoader(test_ds, batch_size=batch, shuffle=False, num_workers=0)

    return train_loader, val_loader, test_loader
