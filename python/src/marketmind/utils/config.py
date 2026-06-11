"""Centralized configuration via environment variables."""

import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    """MarketMind configuration loaded from environment variables."""

    env: str = os.getenv("MARKETMIND_ENV", "local")
    log_level: str = os.getenv("MARKETMIND_LOG_LEVEL", "INFO")

    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    ollama_timeout: int = int(os.getenv("OLLAMA_TIMEOUT_SECONDS", "120"))

    model_path: str = os.getenv("MODEL_PATH", "models/baseline.pkl")
    reports_dir: str = os.getenv("REPORTS_DIR", "reports")
    max_report_bytes: int = int(os.getenv("MAX_REPORT_BYTES", "200000"))

    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))


_config: Config | None = None


def get_config() -> Config:
    """Get or create the global configuration."""
    global _config
    if _config is None:
        _config = Config()
    return _config
