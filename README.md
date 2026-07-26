# Regadron — PoC HU02: Clasificación de Salud de Hojas de Cerezo

> Clasificación binaria de imágenes de hojas de cerezo (sano / powdery mildew) usando transfer learning con MobileNetV3-Small, optimizado para despliegue en Raspberry Pi.

[Kaggle - Cherry Leaves](https://www.kaggle.com/datasets/codeinstitute/cherry-leaves)

## Tabla de contenidos

- [Descripción](#descripción)
- [Resultados actuales](#resultados-actuales)
- [Quick Start](#quick-start)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Entrenamiento](#entrenamiento)
- [Despliegue en RPi](#despliegue-en-rpi)
- [Configuración](#configuración)
- [Dataset](#dataset)
- [Próximos pasos](#próximos-pasos)

## Descripción

Este repositorio contiene el Módulo de IA (HU02) del proyecto **Regadron**: un sistema de clasificación de imágenes para detectar enfermedades en hojas de cerezo (cerezas) utilizando transfer learning.

**Tecnología:**
- Modelo base: MobileNetV3-Small (ligero, ideal para edge computing)
- Framework: PyTorch
- Exportación: ONNX para despliegue en Raspberry Pi

## Resultados actuales

### Cherry Leaves (dataset actual)

| Métrica | Resultado | Target HU02 | Estado |
|---------|-----------|-------------|--------|
| Precision | 99.76% | ≥ 85% | **PASS** |
| Recall | 99.76% | ≥ 80% | **PASS** |
| F1-Score | 99.76% | ≥ 82% | **PASS** |

> Test set: 844 imágenes (422 healthy + 422 powdery_mildew). Solo 2 errores de 844.

### Resultados anteriores (dataset de palta — descartado)

| Métrica | Resultado | Target HU02 | Gap |
|---------|-----------|-------------|-----|
| Precision | 79.8% | ≥ 85% | -5.2pp |
| Recall | 79.1% | ≥ 80% | -0.9pp |
| F1-Score | 79.1% | ≥ 82% | -2.9pp |

> Dataset de palta tenía solo 915 imágenes de train y 43 de test. Fue reemplazado por cherry leaves (2944 train, 844 test).

## Quick Start

```bash
# 1. Clonar repo y navegar
cd pi-sw-redragon

# 2. Crear entorno (requiere Python 3.12)
conda create -n regadron python=3.12 -y
conda activate regadron
pip install -r requirements.txt

# 3. Entrenar modelo
python src/train.py

# 4. Evaluar
python src/evaluate.py

# 5. Probar con una imagen
python src/predict.py --image dataset/test/healthy/some_image.jpg
```

## Instalación

### Requisitos previos

- **Python 3.12** (NO 3.14 — PyTorch no lo soporta actualmente)
- **Conda** (recomendado) o `venv`
- ~5 GB de espacio en disco (incluyendo dataset + modelos)

### Paso a paso

```bash
# Crear entorno conda
conda create -n regadron python=3.12 -y
conda activate regadron

# Instalar dependencias
pip install -r requirements.txt

# Verificar instalación
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import torch; print(f'MPS disponible: {torch.backends.mps.is_available()}')"
```

**Importante:** Siempre activar el entorno antes de ejecutar scripts:
```bash
conda activate regadron
```

El `python3` del sistema es versión 3.14 y PyTorch no lo soporta. El entorno conda utiliza Python 3.12.

## Uso

### Entrenamiento

```bash
# Entrenamiento con seed default (42)
python src/train.py

# Entrenamiento con seed específico
python src/train.py --seed 123

# Usar config específico (cherry leaves)
python src/train.py --config config_cherry.yaml
```

**Características del entrenamiento:**
- Fase 1 (5 epochs): backbone congelado, solo entrena clasificador final
- Fase 2 (resto): fine-tune completo con early stopping (patience=12)
- Optimizador: AdamW con cosine annealing LR
- Augmentaciones: flip, rotación, color jitter, random crop, random erasing
- Regularización: Mixup (alpha=0.3) + label smoothing (0.15)
- Checkpoints se guardan como `models/best_model_s{seed}.pt`

**GPU Apple Silicon (MPS):** Se utiliza automáticamente si está disponible (~10x más rápido que CPU).

### Evaluación

```bash
# Evaluar en test set (genera matriz de confusión)
python src/evaluate.py

# Evaluar con config de cherry
python src/evaluate.py --config config_cherry.yaml

# Ensemble de múltiples seeds
python src/ensemble_eval.py --seeds 42 123 777
```

### Predicción en imagen individual

```bash
# Predicción simple
python src/predict.py --image dataset/test/healthy/some_image.jpg

# Con config específico
python src/predict.py --image dataset/test/healthy/some_image.jpg --config config_cherry.yaml
```

### Exportación a ONNX

```bash
# Exporta el mejor modelo a ONNX para despliegue en RPi o app móvil
python src/export_onnx.py
```

Genera `models/model.onnx` listo para usar con ONNX Runtime.

## Estructura del proyecto

```
regadron/
├── README.md                      # Este archivo
├── AGENTS.md                      # Documentación de agentes
├── config.yaml                    # Configuración (cherry leaves)
├── config_cherry.yaml             # Config alternativa (hiperparámetros agresivos)
├── requirements.txt               # Dependencias Python
│
├── dataset/                       # Datos de entrenamiento (cherry leaves)
│   ├── train/                     # 1472 healthy + 1472 powdery_mildew (2944 total)
│   │   ├── healthy/
│   │   └── powdery_mildew/
│   ├── validation/                # 210 healthy + 210 powdery_mildew (420 total)
│   │   ├── healthy/
│   │   └── powdery_mildew/
│   └── test/                      # 422 healthy + 422 powdery_mildew (844 total)
│       ├── healthy/
│       └── powdery_mildew/
│
├── src/                           # Código fuente
│   ├── dataset.py                 # DataLoader + augmentaciones (ImageFolder)
│   ├── train.py                   # Transfer learning: frozen → fine-tune
│   ├── predict.py                 # Inferencia en imagen individual
│   ├── evaluate.py                # Métricas en test set + matriz confusión
│   ├── ensemble_eval.py           # Ensemble de múltiples checkpoints
│   └── export_onnx.py             # Exporta modelo a ONNX
│
├── models/                        # Checkpoints de modelos
│   ├── best_model_s42.pt          # Checkpoint seed 42 (entrenado)
│   └── model.onnx                 # (generado) Modelo exportado ONNX
│
└── docs/                          # Documentación
    └── Informe etapas 1 y 2.md
```

## Entrenamiento

### Arquitectura

El modelo utiliza **MobileNetV3-Small** con transfer learning de 2 fases:

1. **Fase 1 - Warmup (5 epochs):**
   - Backbone congelado
   - Solo se entrena el clasificador final
   - Learning rate: 0.0002
   - Propósito: adaptarse rápido al dataset específico

2. **Fase 2 - Fine-tuning:**
   - Todo el modelo se entrena
   - Early stopping con patience=12
   - Annealing de learning rate: cosine schedule
   - Regularización: Mixup + label smoothing
   - Propósito: obtener máxima precisión

### Hiperparámetros

Los hiperparámetros se centralizan en `config.yaml` y `config_cherry.yaml`:

```yaml
model:
  name: mobilenet_v3_small
  num_classes: 2
  pretrained: true

training:
  batch_size: 64
  epochs: 40
  learning_rate: 0.0002
  weight_decay: 0.05
  label_smoothing: 0.15
  mixup_alpha: 0.3
  early_stopping_patience: 12

dataset:
  image_size: 224
```

### Reproducibilidad

Para reproducir resultados exactos, usar un seed específico:

```bash
python src/train.py --seed 42
```

Los checkpoints se guardan automáticamente y se pueden cargar para inferencia o continuar entrenamiento.

## Despliegue en RPi

### Paso 1: Exportar a ONNX

Desde la máquina de desarrollo:

```bash
python src/export_onnx.py
```

Genera `models/model.onnx`.

### Paso 2: Instalar ONNX Runtime en RPi

```bash
# En Raspberry Pi
pip install onnxruntime  # Versión ARM específica
```

### Paso 3: Inferencia en RPi

```python
import onnxruntime as rt
import numpy as np
from PIL import Image

# Cargar modelo
sess = rt.InferenceSession("model.onnx")

# Preparar imagen (224x224, normalización ImageNet)
img = Image.open("image.jpg").convert("RGB")
img = img.resize((224, 224))
x = np.array(img).astype(np.float32) / 255.0
x = np.expand_dims(x.transpose(2, 0, 1), axis=0)  # NCHW

# Predicción
input_name = sess.get_inputs()[0].name
pred = sess.run(None, {input_name: x})
prob_disease = pred[0][0][1]  # Probabilidad de powdery mildew

print(f"Powdery Mildew: {prob_disease:.2%}")
```

**Performance en RPi:**
- Tiempo de inferencia: ~50-100ms (CPU ARM)
- Con aceleración (VPU/TPU): ~20-30ms
- Consumo de memoria: ~100-150 MB

## Configuración

Hay dos archivos de configuración:

| Archivo | Uso |
|---------|-----|
| `config.yaml` | Configuración principal |
| `config_cherry.yaml` | Configuración agresiva (batch=64, lr=0.0002, epochs=40) |

**Parámetros principales:**

| Parámetro | Valor | Descripción |
|-----------|-------|-------------|
| `model.name` | mobilenet_v3_small | Arquitectura base |
| `training.learning_rate` | 0.0002 | Tasa de aprendizaje inicial |
| `training.weight_decay` | 0.05 | Regularización L2 |
| `training.label_smoothing` | 0.15 | Suavizado de etiquetas |
| `training.mixup_alpha` | 0.3 | Parámetro de Mixup |
| `dataset.image_size` | 224 | Tamaño de imagen (MobileNet estándar) |
| `training.batch_size` | 64 | Batch size |

**Para cambiar arquitectura:**

```yaml
model:
  name: mobilenet_v3_large  # O efficientnet_b0, resnet18, etc.
```

## Dataset

### Cherry Leaves (actual)

```
Train:      2944 imágenes (1472 healthy + 1472 powdery_mildew) — 50% / 50%
Validation: 420  imágenes (210 healthy + 210 powdery_mildew)   — 50% / 50%
Test:       844  imágenes (422 healthy + 422 powdery_mildew)   — 50% / 50%
```

**Total: 4208 imágenes.** Dataset balanceado, 3x más train que el dataset anterior.

### Origen

- [Kaggle - Cherry Leaves](https://www.kaggle.com/datasets/codeinstitute/cherry-leaves)
- Imágenes ya augmentadas (nombres con transformaciones aplicadas)

### Formato

```
dataset/
├── train/
│   ├── healthy/
│   │   ├── image_001.jpg
│   │   └── ...
│   └── powdery_mildew/
│       ├── image_001.jpg
│       └── ...
├── validation/
└── test/
```

Utiliza `torchvision.datasets.ImageFolder` para cargar automáticamente.

### Augmentaciones (entrenamiento)

- Random flip horizontal (50%)
- Random flip vertical (30%)
- Rotación ±25°
- Color jitter (brillo, contraste, saturación, hue)
- Random resized crop (scale 0.7-1.0)
- Random erasing (40% de probabilidad)
- Mixup entre imágenes (alpha=0.3)

## Próximos pasos

### Corto plazo

2. **Más especies de plantas**
   - Agregar datasets de otras enfermedades
   - Multi-clase o multi-modelo

### Mediano plazo

1. **Detección de objetos (IoU)**
   - Requiere dataset con bounding boxes
   - Modelo: YOLOv8 o Faster R-CNN
   - Localización de áreas enfermas en hoja

2. **Cuantización y compresión**
   - Quantization-aware training (QAT)
   - Pruning de capas
   - Modelo aún más ligero para RPi

### Largo plazo

1. **Edge vs Cloud scheduler**
   - Módulo aparte de gestión de inferencia
   - No depende del clasificador
   - Decisión local vs envío a cloud

2. **MLOps**
   - Monitoreo de drift en producción
   - Reentrenamiento automático
   - Versionado de modelos

## Referencias

- [PyTorch Docs](https://pytorch.org/docs/stable/index.html)
- [MobileNetV3 Paper](https://arxiv.org/abs/1905.02175)
- [ONNX Runtime](https://onnxruntime.ai/)
- [Raspberry Pi AI](https://www.raspberrypi.org/documentation/)

---

**Ultima actualizacion:** Julio 2026
**Version PoC:** 0.2.0
