"""Model evaluation pipeline."""

import argparse
import logging
import pickle
from pathlib import Path
from datetime import datetime

logger = logging.getLogger(__name__)


def evaluate(
    model_path: str,
    features_path: str,
    output_path: str = "reports/model_evaluation_report.md",
) -> None:
    """Evaluate a trained model and write a markdown report."""
    model_file = Path(model_path)
    if not model_file.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    # TODO(0.4): load model, load features, compute metrics, generate report
    report = f"""# Model Evaluation Report

Generated: {datetime.now().isoformat()}

## Status

This is a skeleton report (v0.1). Full evaluation will be implemented in v0.4.

## Model

- Path: {model_path}
- Version: 0.1.0

## Disclaimer

This analysis is educational and not financial advice.
"""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(report)
    logger.info(f"Report saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Evaluate a MarketMind model")
    parser.add_argument("--model", required=True, help="Path to model file")
    parser.add_argument("--features", required=True, help="Path to features CSV")
    parser.add_argument("--output", default="reports/model_evaluation_report.md")
    args = parser.parse_args()

    evaluate(args.model, args.features, args.output)


if __name__ == "__main__":
    main()
