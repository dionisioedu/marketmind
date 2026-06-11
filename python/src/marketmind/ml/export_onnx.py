"""ONNX model export (optional)."""

import logging

logger = logging.getLogger(__name__)


def export_to_onnx(model_path: str, output_path: str) -> None:
    """Export a trained model to ONNX format."""
    # TODO(0.5/0.6): implement ONNX export
    logger.info("ONNX export not yet implemented (scheduled for v0.5+)")
    raise NotImplementedError("ONNX export coming in v0.5")
