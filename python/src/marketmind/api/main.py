"""FastAPI prediction/analysis service."""

import logging
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from marketmind.data.schemas import (
    PredictionRequest,
    PredictionResponse,
    HealthResponse,
    AnalyzeRequest,
    AnalyzeResponse,
)
from marketmind.ml.inference import ModelInference
from marketmind.utils.config import get_config

logger = logging.getLogger(__name__)

app = FastAPI(
    title="MarketMind API",
    version="0.1.0",
    description="AI signal evaluation API for the MarketMind platform",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Lazy-initialized model
_inference: ModelInference | None = None


def get_inference() -> ModelInference:
    global _inference
    if _inference is None:
        cfg = get_config()
        _inference = ModelInference(cfg.model_path)
    return _inference


@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse()


@app.get("/version")
async def version():
    return {"version": "0.1.0", "git_commit": None, "model_version": "0.1.0"}


@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    start = time.monotonic()

    try:
        inference = get_inference()
        import numpy as np

        feat_dict = request.features.model_dump()
        feat_array = np.array([list(feat_dict.values())], dtype=np.float64)
        label, confidence = inference.predict(feat_array)

        latency_ms = (time.monotonic() - start) * 1000
        return PredictionResponse(
            prediction=label,
            confidence=confidence,
            latency_ms=round(latency_ms, 2),
        )

    except Exception as e:
        latency_ms = (time.monotonic() - start) * 1000
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {e}")


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    """Generate an LLM-assisted analysis of a benchmark or evaluation report."""
    cfg = get_config()
    reports_dir = Path(cfg.reports_dir).resolve()
    report_path = (reports_dir / request.report_path).resolve()

    # Security: only allow files within the reports directory
    if reports_dir not in report_path.parents:
        raise HTTPException(
            status_code=403,
            detail="Report path must be within the reports directory",
        )

    if not report_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Report not found: {request.report_path}",
        )

    # TODO(0.7): integrate Ollama client for LLM analysis
    logger.info(f"LLM analysis requested for {request.report_type} — not yet implemented")

    return AnalyzeResponse(
        status="not_implemented",
        error="LLM analysis will be available in v0.7",
    )


@app.get("/metrics")
async def metrics():
    """Return Prometheus-compatible metrics."""
    return {
        "request_count": 0,
        "request_latency_ms": 0,
        "prediction_count": 0,
        "prediction_latency_ms": 0,
        "llm_analysis_count": 0,
        "llm_analysis_failures": 0,
    }
