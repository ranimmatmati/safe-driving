
import os
from pathlib import Path


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent


# Detect execution environment
ENVIRONMENT = os.getenv("SDR_ENV", "auto").lower()

if ENVIRONMENT == "auto":
    IS_COLAB = (
        "COLAB_RELEASE_TAG" in os.environ
        or str(PROJECT_ROOT).startswith("/content/")
    )
else:
    IS_COLAB = ENVIRONMENT == "colab"

ENVIRONMENT = "colab" if IS_COLAB else "local"


# Project directories
MODELS_DIR = PROJECT_ROOT / "models"
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

VEHICLE_MODEL_PATH = MODELS_DIR / "yolov8s.pt"

# Vehicle classes (COCO dataset)
VEHICLE_CLASSES = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck",
}
