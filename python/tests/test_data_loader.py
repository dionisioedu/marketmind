"""Tests for data loading utilities."""

import tempfile
from pathlib import Path

import pytest
import pandas as pd

from marketmind.data.load_features import load_features


def test_load_features_basic():
    """Features CSV should load into DataFrame."""
    with tempfile.NamedTemporaryFile(suffix=".csv", delete=False, mode="w") as f:
        f.write("best_bid_price,best_ask_price,spread\n")
        f.write("10000,10002,2\n")
        f.write("10001,10003,2\n")
        tmp_path = f.name

    try:
        df = load_features(tmp_path)
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 2
        assert list(df.columns) == ["best_bid_price", "best_ask_price", "spread"]
    finally:
        Path(tmp_path).unlink()


def test_load_features_file_not_found():
    """Should raise FileNotFoundError for missing file."""
    with pytest.raises(FileNotFoundError):
        load_features("/nonexistent/path.csv")
