"""Constantes canónicas y rutas base del proyecto SMShield."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
FRONTEND_DIR = BASE_DIR / "frontend"

CATALOGO_PATH = DATA_DIR / "catalogo_dominios.json"
PLANTILLAS_XAI_PATH = DATA_DIR / "plantillas_xai.json"
MODELS_MANIFEST_PATH = MODELS_DIR / "models_manifest.json"
DEFAULT_DB_PATH = DATA_DIR / "smshield.db"

W1_TEXT: float = 0.45
W2_URL: float = 0.55

RISK_THRESHOLD_BAJO: float = 30.0
RISK_THRESHOLD_CRITICO: float = 70.0

CACHE_TTL_SECONDS: int = 86400
DEFAULT_MODEL_TYPE: str = os.getenv("SMSHIELD_MODEL", "MultinomialNB")
