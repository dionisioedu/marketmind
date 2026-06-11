# ── MarketMind Dockerfile ──────────────────────────────────────────────────
# Multi-stage: build C++ then serve Python API

FROM python:3.12-slim AS python-base

# Install system deps for building C++ extensions if needed later
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential cmake \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Python dependencies
COPY python/pyproject.toml python/pyproject.toml
RUN pip install uv && \
    cd python && uv pip install --system -r pyproject.toml

# Copy source
COPY python/ python/
COPY models/ models/
COPY reports/ reports/

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "marketmind.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
