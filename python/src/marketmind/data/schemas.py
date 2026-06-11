"""Pydantic data schemas for MarketMind."""

from pydantic import BaseModel, Field


class FeatureInput(BaseModel):
    """Feature vector for model prediction."""
    best_bid_price: int
    best_ask_price: int
    spread: int
    mid_price: float
    microprice: float
    bid_quantity_level_1: int = 0
    ask_quantity_level_1: int = 0
    bid_quantity_top_5: int = 0
    ask_quantity_top_5: int = 0
    imbalance_level_1: float = 0.0
    imbalance_top_5: float = 0.0
    book_depth_bid_levels: int = 0
    book_depth_ask_levels: int = 0
    event_type_encoded: int = 0
    last_trade_direction: int = 0


class PredictionRequest(BaseModel):
    """Request body for POST /predict."""
    features: FeatureInput


class PredictionResponse(BaseModel):
    """Response body for POST /predict."""
    prediction: str
    confidence: float
    model_name: str = "baseline"
    model_version: str = "0.1.0"
    latency_ms: float


class HealthResponse(BaseModel):
    """Response body for GET /health."""
    status: str = "ok"
    service: str = "marketmind-api"
    version: str = "0.1.0"


class AnalyzeRequest(BaseModel):
    """Request body for POST /analyze."""
    report_type: str = Field(
        description="Type of report to analyze (benchmark or model_evaluation)"
    )
    report_path: str = Field(
        description="Path to report file within the reports directory"
    )


class AnalyzeResponse(BaseModel):
    """Response body for POST /analyze."""
    status: str
    analysis_path: str | None = None
    error: str | None = None
