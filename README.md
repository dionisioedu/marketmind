# MarketMind

MarketMind is a high-performance C++ limit order book and AI signal evaluation platform.

It combines a C++ market data engine, Python ML pipelines, ONNX-ready model serving, FastAPI APIs, benchmark reporting, and local LLM-assisted technical analysis through Ollama.

The project is designed as a portfolio-grade demonstration of high-performance software engineering, AI application development, model evaluation, and production-style backend practices.

> **Disclaimer:** This project is for software engineering and AI evaluation purposes only. It does not provide financial advice, does not execute trades, and does not claim trading profitability.

## Architecture

```
Synthetic Event Generator
        |
        v
C++ Limit Order Book Engine
        |
        v
C++ Feature Extractor
        |
        v
Feature CSV / Python Binding
        |
        v
Python ML Training + Evaluation
        |
        v
Model Artifact
        |
        v
FastAPI Prediction Service
        |
        v
Benchmark + Evaluation Reports
        |
        v
Ollama Local LLM Report Generator
```

## Tech Stack

| Layer          | Technology                        |
|----------------|-----------------------------------|
| **Engine**     | C++20, CMake, GoogleTest          |
| **ML**         | Python 3.12, scikit-learn, PyTorch|
| **API**        | FastAPI, Pydantic                 |
| **LLM**        | Ollama (local)                    |
| **Bindings**   | pybind11                          |
| **Container**  | Docker Compose                    |
| **CI**         | GitHub Actions                    |

## Quickstart

```bash
# Prerequisites: cmake, g++ (C++20), python 3.12, uv

make setup          # Install Python dependencies
make build          # Build C++ engine
make test           # Run all tests
make run-demo       # Run CLI demo
```

## Commands

```bash
make setup          Install dependencies
make build          Build C++ project
make test           Run all tests (C++ + Python)
make test-cpp       Run C++ tests only
make test-python    Run Python tests only
make run-demo       Run C++ demo
make generate-data  Generate synthetic market events
make benchmark      Run C++ benchmarks
make train          Train baseline ML model
make evaluate       Evaluate trained model
make serve          Start FastAPI service
make analyze        Generate LLM analysis report
make clean          Clean build artifacts
```

## API Endpoints

| Method | Path        | Description                        |
|--------|-------------|------------------------------------|
| GET    | /health     | Health check                       |
| GET    | /version    | Version info                       |
| POST   | /predict    | Prediction from features           |
| POST   | /analyze    | LLM-assisted report analysis       |
| GET    | /metrics    | Prometheus-compatible metrics      |

## Repository Structure

```
marketmind/
  cpp/             C++ limit order book engine + tests + bindings
  python/          Python ML pipeline, API, LLM client
  data/            Raw, synthetic, and processed data
  models/          Trained model artifacts
  reports/         Generated reports (benchmark, evaluation, LLM)
  docs/            Architecture, performance, evaluation docs
```

## Roadmap

| Version | Focus                               | Status       |
|---------|-------------------------------------|--------------|
| 0.1     | Project skeleton, CI, build system  | ✅ Current   |
| 0.2     | C++ order book engine               | 🚧 Planned   |
| 0.3     | Feature extraction + benchmarking   | 🚧 Planned   |
| 0.4     | Python ML training pipeline         | 🚧 Planned   |
| 0.5     | pybind11 C++/Python bindings        | 🚧 Planned   |
| 0.6     | FastAPI model serving               | 🚧 Planned   |
| 0.7     | Ollama LLM analysis                 | 🚧 Planned   |
| 1.0     | Portfolio release                   | 🚧 Planned   |

## Performance Targets (MVP)

System should be achievable on a modest local machine (no GPU required):

- Synthetic event generation: ≥ 100,000 events/sec
- C++ event processing: ≥ 500,000 events/sec
- Feature extraction: p95 < 1 ms for top-5 snapshot
- API prediction latency: p95 < 50 ms

## Limitations

- Uses synthetic (not real) market data.
- Model predictions are for educational/research purposes only.
- No connection to live exchanges or brokerage accounts.
- No real trading execution.
- LLM analysis requires local Ollama installation (optional).

## License

Apache-2.0 — see [LICENSE](LICENSE) for details.
