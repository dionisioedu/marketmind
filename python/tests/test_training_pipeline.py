"""Tests for the training pipeline."""

import tempfile
from pathlib import Path

import pytest
import pandas as pd

from marketmind.ml.train import train


def test_train_logistic_regression():
    """Training logistic regression should produce a model file."""
    with tempfile.NamedTemporaryFile(suffix=".csv", delete=False, mode="w") as f:
        for i in range(50):
            f.write("best_bid_price,best_ask_price,label\n")
            f.write("10000,10002,0\n")
            f.write("10001,10003,1\n")
        tmp_csv = f.name

    with tempfile.NamedTemporaryFile(suffix=".pkl", delete=False) as f:
        tmp_model = f.name

    try:
        train(features_path=tmp_csv, model_type="logistic_regression", output_path=tmp_model)
        assert Path(tmp_model).exists()
    finally:
        Path(tmp_csv).unlink(missing_ok=True)
        Path(tmp_model).unlink(missing_ok=True)


def test_unsupported_model_raises():
    """Unsupported model type should raise ValueError."""
    with pytest.raises(ValueError, match="Unsupported model"):
        train("/fake/path.csv", model_type="nonexistent")
