"""Data loading utilities for feature CSV files."""

import pandas as pd
from pathlib import Path


def load_features(csv_path: str | Path) -> pd.DataFrame:
    """Load a feature CSV into a pandas DataFrame."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Feature file not found: {path}")
    return pd.read_csv(path)


def normalize_features(df: pd.DataFrame) -> pd.DataFrame:
    """Apply standard scaling to numeric feature columns."""
    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()
    # TODO: skip label columns
    numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])
    return df
