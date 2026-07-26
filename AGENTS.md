# Regadron — PoC HU02: Clasificación de Salud de Árbol de Palta

## Qué es este repo

PoC del módulo de IA (HU02) para el proyecto **Regadron**: clasificación binaria de imágenes de árboles de palta (sano / enfermedad) usando transfer learning con MobileNetV3-Small, orientado a despliegue en Raspberry Pi.

## Setup

```bash
# Crear entorno conda (requiere Python 3.12, NO 3.14)
conda create -n regadron python=3.12 -y
conda activate regadron
pip install -r requirements.txt
```

**IMPORTANTE:** Siempre usar `conda activate regadron` antes de ejecutar scripts.
El `python3` del sistema es 3.14 y PyTorch no lo soporta.

## Comandos

```bash
# Entrenamiento (usa config.yaml por defecto)
python src/train.py
python src/train.py --seed 123          # seed específico

# Evaluación en test set (genera matriz de confusión)
python src/evaluate.py

# Ensemble de múltiples seeds
python src/ensemble_eval.py --seeds 42 123 777

# Inferencia en imagen individual
python src/predict.py --image dataset/test/Healthy/some_image.jpg

# Exportar a ONNX para RPi
python src/export_onnx.py
```

## Estructura del proyecto

```
dataset/              # train/valid/test con Healthy/ y Disease/
├── train/            # 471 Healthy + 444 Disease (915 total)
├── valid/            # 39 Healthy + 48 Disease (87 total)
└── test/             # 23 Healthy + 20 Disease (43 total)

src/
├── dataset.py        # DataLoader + augmentaciones (ImageFolder)
├── train.py          # Transfer learning: frozen → fine-tune, early stopping
├── predict.py        # Inferencia en imagen individual
├── evaluate.py       # Métricas en test set + matriz de confusión
├── ensemble_eval.py  # Ensemble de múltiples checkpoints
└── export_onnx.py    # Exporta modelo a ONNX

models/               # Checkpoints por seed (best_model_s42.pt, etc.)
config.yaml           # Hiperparámetros centralizados
requirements.txt      # Dependencias (torch, onnx, sklearn, etc.)
```

## Cómo funciona el entrenamiento

- **Fase 1 (5 epochs):** backbone congelado, solo entrena el clasificador final
- **Fase 2 (resto):** fine-tune completo con early stopping (patience=8)
- Optimizador: AdamW con cosine annealing LR
- Augmentaciones: flip, rotación, color jitter, random crop, random erasing
- Mixup (alpha=0.3) + label smoothing (0.15) para regularización
- Checkpoints se guardan como `models/best_model_s{seed}.pt`
- **Usar MPS** (GPU Apple Silicon) si está disponible — CPU es ~10x más lento

## Resultados PoC (actual)

| Métrica | Resultado | Target HU02 | Gap |
|---------|-----------|-------------|-----|
| Precision | 79.8% | ≥ 85% | -5.2pp |
| Recall | 79.1% | ≥ 80% | -0.9pp |
| F1-Score | 79.1% | ≥ 82% | -2.9pp |

**Test set = solo 43 imágenes.** Cada error cambia métricas ~2.3pp.
Estamos a 1-2 imágenes de los targets. El cuello de botella es el dataset (915 train).

## Cómo desplegar en RPi

1. Ejecutar `python src/export_onnx.py` → genera `models/model.onnx`
2. En RPi: `pip install onnxruntime` (versión ARM)
3. Cargar modelo con ONNX Runtime, inferencia típica: ~50-100ms

## Configuración

Todo se centraliza en `config.yaml`. Parámetros clave:
- `model.name`: mobilenet_v3_small (cambiar para probar otro backbone)
- `training.learning_rate`: 0.0003
- `training.weight_decay`: 0.05
- `training.label_smoothing`: 0.15
- `training.mixup_alpha`: 0.3
- `dataset.image_size`: 224 (estándar MobileNet)

## Dataset

Imágenes de origen Roboflow (nombres con hash `.rf.`). Clases balanceadas (~51/49%).
Formato: `dataset/{split}/{Healthy,Disease}/*.jpg`

## Próximos pasos

- **Más datos**: con ~2000+ imágenes los targets HU02 serían alcanzables
- **Detección (IoU)**: requiere dataset con bounding boxes → modelo YOLOv8
- **Edge vs Cloud scheduler**: módulo aparte de inferencia, no depende del clasificador
