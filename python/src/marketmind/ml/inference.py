"""Model inference utilities."""

import logging
import pickle
from pathlib import Path

import numpy as np

logger = logging.getLogger(__name__)


class ModelInference:
    """Load a trained model and run predictions."""

    def __init__(self, model_path: str):
        self.model_path = Path(model_path)
        self.model = None
        self.model_name = "baseline"
        self.model_version = "0.1.0"

    def load(self) -> None:
        """Load the model from disk."""
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found: {self.model_path}")
        with open(self.model_path, "rb") as f:
            self.model = pickle.load(f)
        logger.info(f"Loaded model from {self.model_path}")

    def predict(self, features: np.ndarray) -> tuple[str, float]:
        """Run prediction and return (label, confidence)."""
        if self.model is None:
            self.load()
        # TODO(0.4/0.6): implement actual prediction with proba
        return ("STABLE", 0.33)
