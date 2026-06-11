"""Model training pipeline."""

import argparse
import logging
import pickle
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

logger = logging.getLogger(__name__)

SUPPORTED_MODELS = {
    "logistic_regression": LogisticRegression(max_iter=1000, random_state=42),
    "random_forest": RandomForestClassifier(n_estimators=100, random_state=42),
}


def train(
    features_path: str,
    model_type: str = "logistic_regression",
    output_path: str = "models/baseline.pkl",
    seed: int = 42,
) -> None:
    """Train a baseline model and save to disk."""
    if model_type not in SUPPORTED_MODELS:
        raise ValueError(
            f"Unsupported model: {model_type}. Options: {list(SUPPORTED_MODELS)}"
        )

    logger.info(f"Loading features from {features_path}")
    df = pd.read_csv(features_path)

    # TODO(0.4): proper label column detection and train/val/test split
    logger.info(f"Loaded {len(df)} rows, {len(df.columns)} columns")

    model = SUPPORTED_MODELS[model_type]

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        pickle.dump(model, f)

    logger.info(f"Model saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Train a MarketMind baseline model")
    parser.add_argument("--features", required=True, help="Path to features CSV")
    parser.add_argument("--model", default="logistic_regression", choices=SUPPORTED_MODELS.keys())
    parser.add_argument("--output", default="models/baseline.pkl")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    train(args.features, args.model, args.output, args.seed)


if __name__ == "__main__":
    main()
