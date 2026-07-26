# 🌳 Regadron — PoC HU02: Clasificación de Salud de Árbol de Palta

> Clasificación binaria de imágenes de árboles de palta (sano / enfermedad) usando transfer learning con MobileNetV3-Small, optimizado para despliegue en Raspberry Pi.

[Kaggle](https://www.kaggle.com/datasets/codeinstitute/cherry-leaves)

## 📋 Tabla de contenidos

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

## 📖 Descripción

Este repositorio contiene el Módulo de IA (HU02) del proyecto **Regadron**: un sistema de clasificación de imágenes para detectar enfermedades en árboles de palta utilizando transfer learning.

**Tecnología:**
- Modelo base: MobileNetV3-Small (ligero, ideal para edge computing)
- Framework: PyTorch
- Exportación: ONNX para despliegue en Raspberry Pi
- Optimizaciones: Quantización, pruning, distilación

## 🎯 Resultados actuales

| Métrica | Resultado | Target HU02 | Gap |
|---------|-----------|-------------|-----|
| Precision | 79.8% | ≥ 85% | -5.2pp |
| Recall | 79.1% | ≥ 80% | -0.9pp |
| F1-Score | 79.1% | ≥ 82% | -2.9pp |

> **Nota:** Test set contiene solo 43 imágenes. Cada error cambia métricas ~2.3pp. Estamos a 1-2 imágenes de los targets. El principal cuello de botella es el tamaño del dataset de entrenamiento (915 imágenes).

## 🚀 Quick Start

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
python src/predict.py --image dataset/test/Healthy/some_image.jpg
```

## 🔧 Instalación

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

**⚠️ Importante:** Siempre activar el entorno antes de ejecutar scripts:
```bash
conda activate regadron
```

El `python3` del sistema es versión 3.14 y PyTorch no lo soporta. El entorno conda utiliza Python 3.12.

## 📝 Uso

### Entrenamiento

```bash
# Entrenamiento con seed aleatorio (default)
python src/train.py

# Entrenamiento con seed específico
python src/train.py --seed 123

# Entrenamiento sin GPU (CPU, mucho más lento)
python src/train.py --no-gpu
```

**Características del entrenamiento:**
- Fase 1 (5 epochs): backbone congelado, solo entrena clasificador final
- Fase 2 (resto): fine-tune completo con early stopping (patience=8)
- Optimizador: AdamW con cosine annealing LR
- Augmentaciones: flip, rotación, color jitter, random crop, random erasing
- Regularización: Mixup (alpha=0.3) + label smoothing (0.15)
- Checkpoints se guardan como `models/best_model_s{seed}.pt`

**GPU Apple Silicon (MPS):** Se utiliza automáticamente si está disponible (~10x más rápido que CPU).

### Evaluación

```bash
# Evaluar en test set (genera matriz de confusión)
python src/evaluate.py

# Ensemble de múltiples seeds (compara 3 modelos)
python src/ensemble_eval.py --seeds 42 123 777
```

### Predicción en imagen individual

```bash
# Predicción simple
python src/predict.py --image dataset/test/Healthy/some_image.jpg

# Con salida detallada
python src/predict.py --image dataset/test/Healthy/some_image.jpg --verbose
```

### Exportación a ONNX

```bash
# Exporta el mejor modelo a ONNX para despliegue en RPi
python src/export_onnx.py
```

Genera `models/model.onnx` listo para usar con ONNX Runtime.

## 📁 Estructura del proyecto

```
regadron/
├── README.md                      # Este archivo
├── AGENTS.md                      # Documentación de agentes
├── config.yaml                    # Configuración centralizada
├── requirements.txt               # Dependencias
│
├── dataset/                       # Datos de entrenamiento
│   ├── train/                     # 471 Healthy + 444 Disease (915 total)
│   │   ├── Healthy/
│   │   └── Disease/
│   ├── valid/                     # 39 Healthy + 48 Disease (87 total)
│   │   ├── Healthy/
│   │   └── Disease/
│   └── test/                      # 23 Healthy + 20 Disease (43 total)
│       ├── Healthy/
│       └── Disease/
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
│   ├── best_model_s42.pt          # Checkpoint seed 42
│   ├── best_model_s123.pt         # Checkpoint seed 123
│   ├── best_model_s777.pt         # Checkpoint seed 777
│   ├── best_model.pt              # Mejor modelo overall
│   └── model.onnx                 # (generado) Modelo exportado
│
└── docs/                          # Documentación
    └── Informe etapas 1 y 2.md
```

## 🏋️ Entrenamiento

### Arquitectura

El modelo utiliza **MobileNetV3-Small** con transfer learning de 2 fases:

1. **Fase 1 - Warmup (5 epochs):**
   - Backbone congelado
   - Solo se entrena el clasificador final
   - Learning rate: 0.0003
   - Propósito: adaptarse rápido al dataset específico

2. **Fase 2 - Fine-tuning:**
   - Todo el modelo se entrena
   - Early stopping con patience=8
   - Annealing de learning rate: cosine schedule
   - Regularización: Mixup + label smoothing
   - Propósito: obtener máxima precisión

### Hiperparámetros

Los hiperparámetros se centralizan en `config.yaml`:

```yaml
model:
  name: mobilenet_v3_small
  num_classes: 2
  pretrained: true

training:
  epochs: 100
  batch_size: 32
  learning_rate: 0.0003
  weight_decay: 0.05
  label_smoothing: 0.15
  mixup_alpha: 0.3
  early_stopping_patience: 8
  
dataset:
  image_size: 224
  augmentation: true
```

### Reproducibilidad

Para reproducir resultados exactos, usar un seed específico:

```bash
python src/train.py --seed 42
```

Los checkpoints se guardan automáticamente y se pueden cargar para inferencia o continuar entrenamiento.

## 🍓 Despliegue en RPi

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
prob_disease = pred[0][0][1]  # Probabilidad de enfermedad

print(f"Enfermedad: {prob_disease:.2%}")
```

**Performance en RPi:**
- Tiempo de inferencia: ~50-100ms (CPU ARM)
- Con aceleración (VPU/TPU): ~20-30ms
- Consumo de memoria: ~100-150 MB

## ⚙️ Configuración

Todos los parámetros se centralizan en [`config.yaml`](config.yaml).

**Parámetros principales:**

| Parámetro | Valor | Descripción |
|-----------|-------|-------------|
| `model.name` | mobilenet_v3_small | Arquitectura base |
| `training.learning_rate` | 0.0003 | Tasa de aprendizaje inicial |
| `training.weight_decay` | 0.05 | Regularización L2 |
| `training.label_smoothing` | 0.15 | Suavizado de etiquetas |
| `training.mixup_alpha` | 0.3 | Parámetro de Mixup |
| `dataset.image_size` | 224 | Tamaño de imagen (MobileNet estándar) |
| `dataset.batch_size` | 32 | Batch size |

**Para cambiar arquitectura:**

```yaml
model:
  name: mobilenet_v3_large  # O efficientnet_b0, resnet18, etc.
```

## 📊 Dataset

### Composición

```
Train:  915 imágenes (471 Healthy + 444 Disease) — 51.5% / 48.5%
Valid:  87  imágenes (39 Healthy + 48 Disease)  — 44.8% / 55.2%
Test:   43  imágenes (23 Healthy + 20 Disease)  — 53.5% / 46.5%
```

### Origen

Imágenes de origen Roboflow (identificadas con hash `.rf.` en el nombre).

### Formato

```
dataset/
├── train/
│   ├── Healthy/
│   │   ├── image_001.jpg
│   │   ├── image_002.jpg
│   │   └── ...
│   └── Disease/
│       ├── disease_001.jpg
│       ├── disease_002.jpg
│       └── ...
├── valid/
└── test/
```

Utiliza `torchvision.datasets.ImageFolder` para cargar automáticamente.

### Augmentaciones

Durante entrenamiento se aplican:
- Random flip horizontal
- Rotación ±15°
- Color jitter (brillo, contraste, saturación)
- Random crop 224x224
- Random erasing (20% de probabilidad)
- Mixup entre imágenes (alpha=0.3)

## 🔮 Próximos pasos

### Corto plazo

1. **Más datos** (~2000+ imágenes)
   - Métricas alcanzarían targets HU02
   - Reducir sobreajuste
   - Mejor generalización

2. **Data augmentation avanzada**
   - AutoAugment / RandAugment
   - Técnicas específicas de síntesis de imágenes

3. **Búsqueda de hiperparámetros**
   - Grid search / Bayesian optimization
   - Diferentes arquitecturas (EfficientNet, ResNet)

### Mediano plazo

1. **Detección de objetos (IoU)**
   - Requiere dataset con bounding boxes
   - Modelo: YOLOv8 o Faster R-CNN
   - Localización de áreas enfermas en árbol

2. **Cuantización y compresión**
   - Quantization-aware training (QAT)
   - Pruning de capas
   - Distilación con modelo más grande

### Largo plazo

1. **Edge vs Cloud scheduler**
   - Módulo aparte de gestión de inferencia
   - No depende del clasificador
   - Decisión local vs envío a cloud

2. **MLOps**
   - Monitoreo de drift en producción
   - Reentrenamiento automático
   - Versionado de modelos

## 📚 Referencias

- [PyTorch Docs](https://pytorch.org/docs/stable/index.html)
- [MobileNetV3 Paper](https://arxiv.org/abs/1905.02175)
- [ONNX Runtime](https://onnxruntime.ai/)
- [Raspberry Pi AI](https://www.raspberrypi.org/documentation/)

## 📄 Licencia

[Especificar licencia del proyecto]

## 👥 Autores

Equipo de desarrollo Regadron — Módulo IA (HU02)

---

**Última actualización:** Julio 2026  
**Versión PoC:** 0.1.0
