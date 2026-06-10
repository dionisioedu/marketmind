# SPEC.md — MarketMind: High-Performance Limit Order Book + AI Signal Evaluation Platform

## 1. Product Vision

MarketMind is a portfolio-grade engineering project that combines high-performance C++, Python-based AI workflows, local LLM analysis, and production-style backend practices.

The project simulates and processes market microstructure events through a high-performance C++ Limit Order Book engine, extracts real-time features, trains and evaluates AI/ML models in Python, serves predictions through APIs, and generates local LLM-assisted analysis reports.

The goal is not to create a trading bot or provide financial advice. The goal is to demonstrate strong engineering capability in:

* High-performance C++.
* Market data processing.
* Python AI/ML pipelines.
* C++/Python interoperability.
* Local LLM integration.
* Model evaluation.
* Latency and throughput benchmarking.
* Production-style API design.
* Observability, reliability, and security.

This project should be suitable for a public GitHub portfolio and should be understandable by both technical recruiters and senior engineers.

---

## 2. Target Audience

Primary audience:

* AI Engineering hiring teams.
* Senior Backend Engineering hiring teams.
* ML Systems Engineering hiring teams.
* Quantitative infrastructure / trading systems teams.
* AI labs evaluating software engineering expertise.
* Technical recruiters looking for C++, Python, backend, AI, and performance experience.

Secondary audience:

* Developers studying market data systems.
* Developers learning how to combine C++ and Python for AI workloads.
* Engineers interested in local LLM-assisted analysis.

---

## 3. Positioning Statement

MarketMind is a high-performance C++ limit order book and AI signal evaluation platform with Python ML pipelines, ONNX inference, FastAPI serving, latency benchmarks, and local LLM-assisted analysis reports.

The project demonstrates how to build AI-powered systems where performance, reliability, evaluation, explainability, and software architecture matter.

---

## 4. Non-Goals

The project must explicitly avoid the following:

1. Do not market itself as a profitable trading system.
2. Do not provide investment advice.
3. Do not connect to live brokerage accounts.
4. Do not execute real trades.
5. Do not claim production trading readiness.
6. Do not optimize for financial profit as the main success metric.
7. Do not require proprietary market data.
8. Do not require GPU hardware for the initial version.
9. Do not require cloud infrastructure for the initial version.
10. Do not overcomplicate the first version with distributed systems before a strong local baseline exists.

The project should be framed as:

> A research and engineering platform for high-performance market data processing, AI signal evaluation, and local LLM-assisted technical analysis.

---

## 5. Core Use Cases

### Use Case 1 — Process Synthetic Market Events

As a developer, I want to generate synthetic market events and process them through a high-performance C++ limit order book so that I can benchmark throughput, latency, and feature extraction behavior without requiring proprietary datasets.

Acceptance criteria:

* The system can generate deterministic synthetic market events.
* The same seed produces the same event stream.
* Events include at least:

  * Add limit order.
  * Cancel order.
  * Execute order.
  * Optional: replace order.
* The C++ engine updates the book state correctly.
* The system exports feature snapshots to CSV or Parquet-compatible format.
* Benchmarks report events per second and latency distribution.

### Use Case 2 — Reconstruct Limit Order Book State

As a developer, I want to reconstruct top-of-book and multi-level book state so that I can compute market microstructure features.

Acceptance criteria:

* The engine maintains bid and ask sides.
* Bids are sorted descending by price.
* Asks are sorted ascending by price.
* The engine exposes:

  * Best bid.
  * Best ask.
  * Spread.
  * Mid price.
  * Depth at N levels.
  * Order count by level.
  * Total volume by side.
* The engine handles empty book states safely.
* Invalid events are rejected with structured errors.

### Use Case 3 — Extract Features for AI Models

As a data scientist or AI engineer, I want to extract deterministic features from book state so that I can train and evaluate predictive models.

Acceptance criteria:

* Feature extraction runs in C++.
* Python can call feature extraction through bindings.
* Features include:

  * Best bid.
  * Best ask.
  * Spread.
  * Mid price.
  * Microprice.
  * Bid volume at top N levels.
  * Ask volume at top N levels.
  * Order book imbalance.
  * Depth imbalance.
  * Short-horizon price movement label.
* Feature definitions are documented.
* Unit tests verify feature correctness on known book states.

### Use Case 4 — Train Baseline AI/ML Models

As an AI engineer, I want to train baseline models in Python so that I can evaluate whether extracted features contain predictive signal.

Acceptance criteria:

* The project includes at least three model baselines:

  * Logistic Regression or Linear Model.
  * Tree-based model, such as Random Forest or Gradient Boosting.
  * PyTorch MLP.
* The pipeline supports train/validation/test split.
* Metrics include:

  * Accuracy.
  * Precision.
  * Recall.
  * F1 score.
  * Confusion matrix.
  * Class distribution.
* Results are saved to `reports/`.
* The project includes a clear warning that model metrics are educational/research-oriented and not financial advice.

### Use Case 5 — Export and Serve a Model

As a backend engineer, I want to export a trained model and serve predictions through an API so that I can demonstrate production-style AI serving.

Acceptance criteria:

* A trained model can be serialized.
* Preferred path:

  * Export PyTorch or scikit-learn model to ONNX when feasible.
  * Use ONNX Runtime for inference.
* A FastAPI service exposes:

  * `GET /health`
  * `GET /version`
  * `POST /predict`
  * `POST /analyze`
  * `GET /metrics`
* Prediction request/response schemas are validated with Pydantic.
* The API returns structured errors.
* The API includes basic latency logging.
* The API can run locally with Docker Compose.

### Use Case 6 — Generate Local LLM Analysis Reports

As a portfolio reviewer, I want to see a local LLM generate structured analysis of benchmark and model evaluation results so that I can understand the system’s behavior without reading raw logs.

Acceptance criteria:

* The project integrates with Ollama as the default local LLM provider.
* The LLM receives only summarized benchmark/evaluation data, not arbitrary raw files.
* The LLM produces a structured report containing:

  * Performance summary.
  * Model quality summary.
  * Potential causes of model errors.
  * Limitations.
  * Suggested next experiments.
* The report must include a disclaimer:

  * “This analysis is educational and not financial advice.”
* LLM output is saved to `reports/llm_analysis.md`.
* The system must work even if Ollama is unavailable:

  * Return a clear warning.
  * Continue generating non-LLM reports.

### Use Case 7 — Benchmark C++ vs Python Components

As a senior engineer, I want to compare performance across implementations so that I can demonstrate why C++ is useful for latency-critical workloads.

Acceptance criteria:

* Benchmarks include:

  * C++ event processing throughput.
  * C++ feature extraction latency.
  * Python pipeline end-to-end runtime.
  * API prediction latency.
  * Optional: Python-only baseline comparison.
* Metrics include:

  * p50 latency.
  * p95 latency.
  * p99 latency.
  * max latency.
  * throughput events/sec.
  * memory usage when feasible.
* Benchmark results are reproducible.
* Benchmark methodology is documented.

---

## 6. MVP Scope

The MVP must be achievable locally on a modest laptop.

### MVP Must Include

1. C++ Limit Order Book engine.
2. Synthetic event generator.
3. Feature extraction in C++.
4. CSV export of features.
5. Python training pipeline.
6. At least one baseline model.
7. FastAPI prediction service.
8. Basic Docker Compose setup.
9. Benchmarks for event processing and feature extraction.
10. Ollama-based local LLM analysis report.
11. README with setup, usage, architecture, and results.
12. Unit tests for C++ and Python.
13. CI pipeline for build and tests.

### MVP Should Not Include

1. Real-time live exchange feeds.
2. Real trading execution.
3. Advanced order types.
4. Complex distributed architecture.
5. GPU-only requirements.
6. Cloud deployment.
7. Kubernetes.
8. Full backtesting framework.
9. Financial strategy optimization.

---

## 7. Version Roadmap

### Version 0.1 — Project Skeleton

Deliverables:

* Repository structure.
* CMake setup.
* Python project setup with `uv`.
* Docker Compose.
* Basic README.
* CI workflow.
* Basic C++ executable.
* Basic Python package.

Acceptance criteria:

* `make build` works.
* `make test` works.
* `make run-demo` works with placeholder output.
* CI passes on GitHub Actions.

### Version 0.2 — C++ Limit Order Book

Deliverables:

* Event model.
* Order model.
* Book side implementation.
* Order book engine.
* Synthetic data generator.
* Unit tests.

Acceptance criteria:

* Correct bid/ask ordering.
* Correct add/cancel/execute behavior.
* Deterministic synthetic event generation.
* Unit tests cover normal and edge cases.

### Version 0.3 — Feature Extraction and Benchmarking

Deliverables:

* Feature extractor.
* Snapshot export.
* Benchmark executable.
* Benchmark report format.

Acceptance criteria:

* Features are deterministic.
* CSV output is valid.
* Benchmarks report throughput and latency.
* Known book states produce expected feature values.

### Version 0.4 — Python ML Pipeline

Deliverables:

* Dataset loader.
* Train/validation/test split.
* Baseline model training.
* Evaluation report.
* Confusion matrix output.

Acceptance criteria:

* `make train` runs end-to-end.
* Reports are saved to `reports/`.
* Metrics are reproducible with fixed seed.
* The pipeline handles class imbalance reporting.

### Version 0.5 — Python/C++ Bindings

Deliverables:

* pybind11 module.
* Python wrapper around C++ engine.
* Python tests calling C++ code.

Acceptance criteria:

* Python can instantiate the order book.
* Python can process event batches.
* Python can retrieve features.
* Binding tests pass.

### Version 0.6 — Model Serving API

Deliverables:

* FastAPI app.
* `/health`, `/version`, `/predict`, `/metrics`.
* Pydantic schemas.
* Dockerfile.
* Docker Compose.

Acceptance criteria:

* API starts locally.
* Prediction endpoint validates input.
* Invalid input returns structured error.
* Latency is logged.
* Health endpoint returns status.

### Version 0.7 — Local LLM Analysis

Deliverables:

* Ollama client.
* Report summarizer.
* Prompt templates.
* LLM-generated report.
* Fallback mode when Ollama is unavailable.

Acceptance criteria:

* `make analyze` generates a markdown report.
* Report includes benchmark summary, model summary, limitations, and suggested experiments.
* Ollama connection errors are handled gracefully.
* The LLM does not receive secrets, environment variables, or unrestricted local file content.

### Version 1.0 — Portfolio Release

Deliverables:

* Polished README.
* Architecture diagram.
* Benchmark results.
* Example reports.
* API examples.
* Project limitations.
* Recruiter-friendly summary.
* Technical deep dive.

Acceptance criteria:

* A new developer can run the project following README instructions.
* The repository has screenshots or sample outputs.
* CI passes.
* No secrets committed.
* No misleading claims about trading profitability.
* Project clearly demonstrates C++, Python, AI, LLMs, performance, and backend engineering.

---

## 8. Proposed Repository Structure

```text
marketmind/
  README.md
  SPEC.md
  LICENSE
  Makefile
  docker-compose.yml
  .gitignore
  .env.example
  .github/
    workflows/
      ci.yml

  cpp/
    CMakeLists.txt
    include/
      marketmind/
        types.hpp
        order.hpp
        event.hpp
        book_side.hpp
        order_book.hpp
        feature_extractor.hpp
        synthetic_event_generator.hpp
        benchmark_timer.hpp
    src/
      order.cpp
      event.cpp
      book_side.cpp
      order_book.cpp
      feature_extractor.cpp
      synthetic_event_generator.cpp
    apps/
      marketmind_cli.cpp
      benchmark_order_book.cpp
    tests/
      test_order_book.cpp
      test_feature_extractor.cpp
      test_synthetic_generator.cpp
    bindings/
      pybind_module.cpp

  python/
    pyproject.toml
    src/
      marketmind/
        __init__.py
        data/
          load_features.py
          schemas.py
        ml/
          train.py
          evaluate.py
          export_onnx.py
          inference.py
        api/
          main.py
          schemas.py
          metrics.py
        llm/
          ollama_client.py
          prompts.py
          report_generator.py
        utils/
          logging.py
          config.py
    tests/
      test_data_loader.py
      test_training_pipeline.py
      test_api.py
      test_llm_report.py

  data/
    raw/
      .gitkeep
    synthetic/
      .gitkeep
    processed/
      .gitkeep

  models/
    .gitkeep

  reports/
    .gitkeep
    examples/
      benchmark_report.md
      model_evaluation_report.md
      llm_analysis_report.md

  docs/
    architecture.md
    performance.md
    model_evaluation.md
    security.md
    limitations.md
    diagrams/
      architecture.mmd
```

---

## 9. Technology Stack

### C++

Required:

* C++20.
* CMake.
* Catch2 or GoogleTest.
* Google Benchmark or custom benchmark implementation.
* pybind11 for Python bindings.

Optional:

* fmt.
* spdlog.
* nlohmann/json.
* clang-tidy.
* sanitizers.

### Python

Required:

* Python 3.12.
* uv for dependency management.
* NumPy.
* Pandas.
* scikit-learn.
* PyTorch CPU.
* FastAPI.
* Pydantic.
* pytest.
* httpx.
* python-dotenv.
* matplotlib for reports.
* ONNX / ONNX Runtime if feasible in MVP.

Optional:

* Polars.
* MLflow.
* Rich.
* Typer.
* Prometheus client.
* OpenTelemetry.
* Hugging Face Transformers.

### Local LLM

Default:

* Ollama.

Recommended initial models:

* A small instruct model that runs locally on CPU.
* The model must be configurable.
* Do not hardcode a single required model.

Configuration:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
OLLAMA_TIMEOUT_SECONDS=120
```

The implementation must allow changing the model through environment variables.

### Hugging Face

Use Hugging Face only where it adds clear value.

Potential uses:

* Feature extraction experiments.
* Text report classification.
* Optional local text generation fallback.
* Loading small local models for analysis experiments.

Do not make Hugging Face models mandatory for the MVP unless needed.

---

## 10. Domain Model

### Event Types

The system must support these event types:

```text
ADD
CANCEL
EXECUTE
REPLACE optional
```

### Core Event Fields

```text
event_id: uint64
timestamp_ns: uint64
type: enum
side: BID | ASK
order_id: uint64
price: int64
quantity: int64
new_price: optional int64
new_quantity: optional int64
```

Important design decision:

* Represent prices as integer ticks, not floating point.
* Example:

  * If tick size is 0.01, price 123.45 becomes 12345.
* Quantities must be integer.
* Timestamps must use nanoseconds as integer.

### Order

```text
order_id: uint64
side: BID | ASK
price: int64
quantity: int64
timestamp_ns: uint64
```

### Price Level

```text
price: int64
total_quantity: int64
order_count: int64
```

### Book Snapshot

```text
timestamp_ns
best_bid
best_ask
spread
mid_price
microprice
bid_depth_levels
ask_depth_levels
bid_total_quantity_top_n
ask_total_quantity_top_n
imbalance_top_1
imbalance_top_5
```

---

## 11. C++ Engineering Requirements

### Correctness

The order book must:

* Reject duplicate order IDs on add.
* Reject cancel for missing order IDs.
* Reject execute for missing order IDs.
* Reject negative or zero quantity.
* Reject invalid side.
* Reject invalid price.
* Remove orders when quantity reaches zero.
* Remove price levels when empty.
* Preserve deterministic behavior.

### Performance

The C++ engine must optimize for:

* Low allocation during event processing.
* Efficient order lookup by `order_id`.
* Efficient best bid/ask lookup.
* Efficient top-N depth extraction.
* Batch event processing.

Recommended data structures:

```text
unordered_map<order_id, Order>
std::map or custom ordered map for price levels
descending bids
ascending asks
```

For MVP, correctness and clarity are more important than premature micro-optimization.

For later optimization, consider:

* Flat hash maps.
* Memory pools.
* Custom allocators.
* Preallocated vectors for snapshots.
* Lock-free queues.
* Cache-friendly data structures.

### C++ API

Expose a clean API:

```cpp
class OrderBook {
public:
    explicit OrderBook(OrderBookConfig config);

    EventResult apply_event(const MarketEvent& event);
    std::vector<EventResult> apply_batch(std::span<const MarketEvent> events);

    BookSnapshot snapshot(std::size_t depth = 5) const;
    FeatureVector features(std::size_t depth = 5) const;

    std::optional<PriceLevel> best_bid() const;
    std::optional<PriceLevel> best_ask() const;

    void reset();
};
```

### Error Handling

Use structured result types instead of throwing exceptions in hot paths.

Example:

```cpp
enum class EventStatus {
    Ok,
    DuplicateOrderId,
    OrderNotFound,
    InvalidPrice,
    InvalidQuantity,
    InvalidSide,
    BookInvariantViolation
};

struct EventResult {
    EventStatus status;
    uint64_t event_id;
    std::string message;
};
```

Exceptions are allowed for initialization/configuration errors, but not for normal event processing flow.

---

## 12. Feature Engineering Requirements

### Mandatory Features

Implement the following features:

```text
best_bid_price
best_ask_price
spread
mid_price
microprice
bid_quantity_level_1
ask_quantity_level_1
bid_quantity_top_5
ask_quantity_top_5
imbalance_level_1
imbalance_top_5
book_depth_bid_levels
book_depth_ask_levels
event_type_encoded
last_trade_direction
```

### Label Generation

For supervised learning, implement labels based on future mid-price movement.

Example:

```text
label = 1 if mid_price[t + horizon] > mid_price[t] + threshold
label = -1 if mid_price[t + horizon] < mid_price[t] - threshold
label = 0 otherwise
```

Configurable:

```text
horizon_events
price_threshold_ticks
```

### Data Leakage Prevention

The system must prevent future leakage:

* Features at time `t` must not include future state.
* Labels may use future state but must be generated after features are frozen.
* Train/test split must preserve time ordering by default.
* Random splits are allowed only as an explicit option for experimentation.

---

## 13. Python ML Pipeline Requirements

### Training CLI

Provide:

```bash
uv run python -m marketmind.ml.train \
  --features data/processed/features.csv \
  --model logistic_regression \
  --output models/baseline.pkl
```

Supported models:

```text
logistic_regression
random_forest
mlp
```

### Evaluation CLI

Provide:

```bash
uv run python -m marketmind.ml.evaluate \
  --model models/baseline.pkl \
  --features data/processed/features.csv \
  --output reports/model_evaluation_report.md
```

### Metrics

Report:

* Accuracy.
* Macro F1.
* Weighted F1.
* Precision per class.
* Recall per class.
* Confusion matrix.
* Class distribution.
* Baseline comparison.
* Notes about limitations.

### Reproducibility

All ML scripts must support:

```text
--seed
--config
```

Default seed:

```text
42
```

---

## 14. Model Serving Requirements

### API Framework

Use FastAPI.

### Endpoints

#### GET /health

Returns:

```json
{
  "status": "ok",
  "service": "marketmind-api",
  "version": "0.1.0"
}
```

#### GET /version

Returns:

```json
{
  "version": "0.1.0",
  "git_commit": "optional",
  "model_version": "optional"
}
```

#### POST /predict

Input:

```json
{
  "features": {
    "best_bid_price": 10001,
    "best_ask_price": 10003,
    "spread": 2,
    "mid_price": 10002,
    "microprice": 10002.4,
    "imbalance_top_5": 0.18
  }
}
```

Output:

```json
{
  "prediction": "UP",
  "confidence": 0.62,
  "model_name": "baseline_mlp",
  "model_version": "0.1.0",
  "latency_ms": 2.4
}
```

#### POST /analyze

Generates an LLM-assisted analysis from a benchmark or evaluation report.

Input:

```json
{
  "report_type": "benchmark",
  "report_path": "reports/benchmark_report.md"
}
```

Output:

```json
{
  "status": "ok",
  "analysis_path": "reports/llm_analysis_report.md"
}
```

For security, this endpoint must not allow arbitrary file access. It may only read files from a safe allowlisted reports directory.

#### GET /metrics

Return Prometheus-compatible metrics if Prometheus integration is enabled.

Minimum metrics:

```text
request_count
request_latency_ms
prediction_count
prediction_latency_ms
llm_analysis_count
llm_analysis_failures
```

---

## 15. Local LLM Requirements

### Purpose

The local LLM is used for analysis, summarization, and technical reporting.

It must not:

* Make trading decisions.
* Recommend buying or selling assets.
* Claim profitability.
* Access arbitrary files.
* Access secrets.
* Execute code.
* Modify source files automatically.

### LLM Tasks

The LLM may:

* Summarize benchmark results.
* Explain latency trade-offs.
* Summarize model evaluation results.
* Suggest future experiments.
* Identify limitations.
* Generate human-readable portfolio report sections.

### Ollama Client

Implement a simple Ollama client in Python:

```python
class OllamaClient:
    def __init__(self, base_url: str, model: str, timeout_seconds: int): ...

    def chat(self, messages: list[dict]) -> str: ...
```

The client must:

* Use timeouts.
* Handle connection errors.
* Handle non-200 responses.
* Log failures.
* Avoid sending secrets.
* Support model configuration via environment variables.

### Prompt Requirements

All prompts must include:

1. The role:

   * “You are a technical analysis assistant for a software engineering portfolio project.”
2. Constraints:

   * “Do not provide financial advice.”
   * “Do not recommend trades.”
   * “Focus on software engineering, model evaluation, and system performance.”
3. Output format:

   * Markdown with sections.
4. Required sections:

   * Summary.
   * Performance Observations.
   * Model Evaluation Observations.
   * Risks and Limitations.
   * Suggested Engineering Improvements.
   * Disclaimer.

### Example LLM Prompt

```text
You are a technical analysis assistant for a software engineering portfolio project.

You will receive benchmark and model evaluation summaries from a high-performance C++ limit order book and AI signal evaluation platform.

Your task is to produce a technical report focused on:
- software engineering performance,
- model evaluation quality,
- possible failure modes,
- future engineering improvements.

Do not provide financial advice.
Do not recommend trades.
Do not claim profitability.

Return Markdown with these sections:
1. Summary
2. Performance Observations
3. Model Evaluation Observations
4. Risks and Limitations
5. Suggested Engineering Improvements
6. Disclaimer
```

---

## 16. Security Requirements

### Repository Security

* Never commit secrets.
* Provide `.env.example`.
* Add `.env` to `.gitignore`.
* Do not commit proprietary datasets.
* Do not commit large model files.
* Do not commit generated caches.

### API Security

Even though this is a local portfolio project, implement safe defaults:

* Validate all request bodies.
* Reject unknown fields where appropriate.
* Limit payload size.
* Use allowlisted file paths for report analysis.
* Do not expose arbitrary file reading.
* Do not execute user-supplied code.
* Do not pass raw user input directly into shell commands.
* Add clear error messages without leaking stack traces.

### LLM Security

* Treat LLM output as untrusted.
* Do not execute LLM-generated code.
* Do not let the LLM choose file paths.
* Do not let the LLM access environment variables.
* Sanitize report content before sending if needed.
* Keep prompts deterministic and constrained.
* Add disclaimers.

### Data Security

* Synthetic data is safe to commit if small.
* Large datasets should be excluded from Git.
* Provide scripts to regenerate synthetic data.
* If external datasets are used, document their license and source.
* Do not include licensed/proprietary market data.

---

## 17. Performance Requirements

### MVP Performance Targets

These are not hard promises; they are development targets.

On a modest local machine:

```text
Synthetic event generation: >= 100,000 events/sec
C++ event processing: >= 500,000 events/sec
Feature extraction: p95 under 1 ms for top-5 snapshot
API prediction latency: p95 under 50 ms excluding model loading
LLM analysis: best effort, no strict latency target
```

The system must report actual observed results.

Do not fake performance numbers.

### Benchmark Rules

Benchmarks must include:

* Hardware description.
* OS.
* Compiler version.
* Build type:

  * Debug or Release.
* Dataset size.
* Number of warmup runs.
* Number of measured runs.
* Random seed.

Report format:

```text
Benchmark: C++ event processing
Events: 1,000,000
Build: Release
Compiler: GCC x.y.z
Machine: local laptop
Throughput: X events/sec
Latency p50: X us
Latency p95: X us
Latency p99: X us
```

### Build Requirements

C++ release builds must use optimization flags.

Example:

```bash
cmake -S cpp -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j
```

### Profiling

Add optional profiling instructions:

* Linux `perf`.
* `valgrind` or `callgrind`.
* Python `cProfile`.
* FastAPI request timing.

---

## 18. Scalability Requirements

The MVP is local-first, but architecture should allow future growth.

### Local MVP

* Single process C++ engine.
* Python scripts for ML.
* FastAPI service.
* Ollama local.
* Docker Compose.

### Future Scalable Architecture

Potential future architecture:

```text
Market event ingestion service
C++ feature extraction service
Message queue
Model inference service
API gateway
Metrics service
LLM report generator
Dashboard
```

Future technologies:

* Kafka or Redpanda for event streams.
* Redis for caching.
* PostgreSQL for experiment metadata.
* Prometheus/Grafana for metrics.
* OpenTelemetry for traces.
* ONNX Runtime C++ inference.
* S3-compatible storage for reports.
* Cloud deployment.

Do not implement this in MVP unless core functionality is complete.

---

## 19. Observability Requirements

### Logs

Use structured logs for Python.

Log:

* Request ID.
* Endpoint.
* Latency.
* Model name.
* Error type.
* LLM availability.
* Report generation status.

Do not log:

* Secrets.
* Environment variables.
* Large payloads.
* Full raw datasets.

### Metrics

Minimum API metrics:

* Request count.
* Request latency.
* Prediction latency.
* Prediction count.
* Error count.
* LLM report generation count.
* LLM report generation failures.

### Reports

Generate markdown reports:

```text
reports/
  benchmark_report.md
  model_evaluation_report.md
  llm_analysis_report.md
```

The reports must be suitable for GitHub readers.

---

## 20. Testing Strategy

### C++ Tests

Test:

* Add order.
* Cancel order.
* Execute order.
* Duplicate order rejection.
* Missing order rejection.
* Empty book behavior.
* Best bid/ask calculation.
* Spread calculation.
* Mid-price calculation.
* Feature extraction.
* Deterministic synthetic generation.

### Python Tests

Test:

* Feature CSV loading.
* Schema validation.
* Train/test split.
* Metric calculation.
* API health endpoint.
* API prediction endpoint.
* Invalid prediction payload.
* Ollama unavailable fallback.
* LLM prompt construction.

### Integration Tests

Test:

* Generate synthetic events.
* Process through C++ engine.
* Export features.
* Train model.
* Evaluate model.
* Generate LLM report.

### CI Requirements

GitHub Actions must:

* Build C++.
* Run C++ tests.
* Install Python dependencies.
* Run Python tests.
* Run lint checks where feasible.

CI should not require Ollama.

LLM tests should mock the Ollama client.

---

## 21. Developer Commands

The project must expose convenient commands through `Makefile`.

Required commands:

```bash
make setup
make build
make test
make test-cpp
make test-python
make generate-data
make benchmark
make train
make evaluate
make serve
make analyze
make clean
```

Expected behavior:

### make setup

Installs or prepares local dependencies.

### make build

Builds the C++ project and Python bindings.

### make test

Runs all tests.

### make generate-data

Generates synthetic market events and feature files.

### make benchmark

Runs C++ benchmarks and writes report.

### make train

Trains baseline model.

### make evaluate

Evaluates trained model.

### make serve

Starts FastAPI service.

### make analyze

Generates local LLM report using Ollama if available.

---

## 22. Configuration

Use environment variables with `.env.example`.

Example:

```env
MARKETMIND_ENV=local
MARKETMIND_LOG_LEVEL=INFO

OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
OLLAMA_TIMEOUT_SECONDS=120

MODEL_PATH=models/baseline.pkl
REPORTS_DIR=reports
MAX_REPORT_BYTES=200000

API_HOST=0.0.0.0
API_PORT=8000
```

Configuration must be centralized in Python.

C++ configuration should support CLI flags and config files when useful.

---

## 23. Documentation Requirements

### README.md

Must include:

1. Project title.
2. Short pitch.
3. Disclaimer.
4. Architecture diagram.
5. Features.
6. Tech stack.
7. Quickstart.
8. Example commands.
9. Example benchmark output.
10. Example model evaluation output.
11. Example LLM report output.
12. Repository structure.
13. Roadmap.
14. Limitations.
15. License.

### docs/architecture.md

Explain:

* C++ engine.
* Python ML pipeline.
* API service.
* Ollama analysis.
* Data flow.

### docs/performance.md

Explain:

* Benchmark methodology.
* Hardware.
* Build mode.
* Results.
* Bottlenecks.
* Future optimizations.

### docs/model_evaluation.md

Explain:

* Feature definitions.
* Labeling strategy.
* Metrics.
* Baselines.
* Limitations.
* Avoiding data leakage.

### docs/security.md

Explain:

* No trading execution.
* No financial advice.
* LLM safety constraints.
* File access limitations.
* Secrets handling.

### docs/limitations.md

Explain honestly:

* Synthetic data limitations.
* Model limitations.
* No real trading.
* No profitability claims.
* Local hardware limitations.
* Educational purpose.

---

## 24. README Pitch Draft

Use this in the README:

```markdown
# MarketMind

MarketMind is a high-performance C++ limit order book and AI signal evaluation platform.

It combines a C++ market data engine, Python ML pipelines, ONNX-ready model serving, FastAPI APIs, benchmark reporting, and local LLM-assisted technical analysis through Ollama.

The project is designed as a portfolio-grade demonstration of high-performance software engineering, AI application development, model evaluation, and production-style backend practices.

> Disclaimer: This project is for software engineering and AI evaluation purposes only. It does not provide financial advice, does not execute trades, and does not claim trading profitability.
```

---

## 25. Architecture Overview

### Local MVP Architecture

```text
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

### Data Flow

1. Generate synthetic events.
2. Process events through C++ engine.
3. Extract features.
4. Generate labels.
5. Train baseline models.
6. Evaluate model quality.
7. Serve predictions through API.
8. Benchmark system performance.
9. Generate LLM-assisted report.

---

## 26. AI/ML Design

### Prediction Task

Initial task:

> Predict short-horizon mid-price movement based on order book features.

Classes:

```text
UP
DOWN
STABLE
```

### Why This Task

This task is suitable because:

* It is common in market microstructure research.
* It is easy to explain.
* It supports classification metrics.
* It connects naturally to feature extraction.
* It does not require real trading execution.

### Baseline First Principle

The first model must be simple.

The goal is not to achieve the highest possible accuracy. The goal is to show:

* Clean pipeline.
* Correct evaluation.
* No leakage.
* Reproducibility.
* Measurable model behavior.
* Clear limitations.

### Model Progression

Recommended order:

1. Rule-based baseline.
2. Logistic regression.
3. Random forest.
4. PyTorch MLP.
5. Optional ONNX export.
6. Optional sequence model.

---

## 27. Local LLM Design

### LLM Provider

Default provider:

```text
Ollama
```

Provider abstraction:

```python
class LLMProvider:
    def generate_report(self, input: ReportInput) -> ReportOutput:
        ...
```

This allows future providers:

* Ollama.
* Hugging Face local model.
* OpenAI-compatible API.
* Mock provider for tests.

### LLM Input

The LLM should receive summarized content only.

Allowed input:

* Benchmark summary.
* Model evaluation summary.
* Configuration summary.
* Known limitations.
* User-provided report notes.

Disallowed input:

* Raw full datasets.
* Secrets.
* `.env`.
* Arbitrary local files.
* Source code unless explicitly added later.
* Personal data.

### LLM Output Validation

The LLM report must be validated for:

* Required headings.
* Disclaimer presence.
* No explicit trade recommendations.
* No profitability claims.
* Reasonable maximum length.

If validation fails:

* Retry once with corrective prompt.
* If still invalid, save fallback report.

---

## 28. Error Handling Requirements

The project must handle these cases gracefully:

* Empty order book.
* Invalid event.
* Duplicate order ID.
* Missing order ID.
* Empty feature file.
* Missing model file.
* Corrupted model file.
* Invalid API payload.
* Ollama not running.
* Ollama timeout.
* LLM invalid output.
* Missing reports directory.
* Unsupported model type.
* Insufficient data for label horizon.

Every error should produce:

* Clear message.
* Suggested fix when possible.
* Non-zero exit code for CLI errors.
* Structured JSON error for API errors.

---

## 29. Coding Standards

### C++

* Use C++20.
* Prefer value types and clear ownership.
* Avoid global mutable state.
* Avoid exceptions in hot event-processing paths.
* Use const-correctness.
* Use explicit integer types.
* Use RAII.
* Keep public APIs small.
* Add unit tests for every core behavior.
* Prefer clarity before micro-optimization.
* Document performance-sensitive decisions.

### Python

* Use Python 3.12.
* Use type hints.
* Use Pydantic for API schemas.
* Use pytest.
* Use structured logging.
* Keep functions small and testable.
* Separate training, evaluation, serving, and LLM reporting.
* Do not mix notebooks with production code.
* Notebooks are allowed only for exploration.

---

## 30. GitHub Quality Requirements

The repository must look professional.

Required:

* Clear README.
* MIT or Apache-2.0 license.
* `.gitignore`.
* `.env.example`.
* CI badge.
* Sample reports.
* Architecture diagram.
* Reproducible commands.
* No broken links.
* No huge files committed.
* No secrets.
* No generated binary build artifacts.
* No misleading claims.

Suggested topics:

```text
cpp
python
ai
machine-learning
limit-order-book
market-data
high-performance-computing
fastapi
ollama
onnx
pybind11
benchmarking
portfolio-project
```

---

## 31. Definition of Done

The project reaches portfolio-ready status when:

1. A developer can clone the repository and run the demo.
2. C++ engine builds successfully.
3. C++ tests pass.
4. Python tests pass.
5. Synthetic data can be generated.
6. Features can be exported.
7. At least one model can be trained.
8. Model evaluation report is generated.
9. Benchmark report is generated.
10. FastAPI service can start.
11. Prediction endpoint works.
12. Ollama analysis works or fails gracefully.
13. README explains the project clearly.
14. Reports are included as examples.
15. No salary notes, private notes, or internal planning text are present.
16. No secrets are committed.
17. The project does not claim trading profitability.
18. The project is suitable to share with recruiters and hiring managers.

---

## 32. Suggested Initial GitHub Issues

Create these GitHub issues after initializing the repository.

### Issue 1 — Initialize repository structure

Create base directories, README, SPEC, Makefile, CMake, Python project, Docker Compose, and CI skeleton.

### Issue 2 — Implement C++ market event model

Define event types, sides, order IDs, price representation, quantity validation, and event parsing.

### Issue 3 — Implement C++ order book engine

Build add, cancel, execute, best bid/ask, snapshot, and invariant checks.

### Issue 4 — Implement synthetic event generator

Create deterministic event generation with configurable seed, event count, price range, and volatility.

### Issue 5 — Implement feature extractor

Extract top-of-book, spread, mid-price, microprice, depth, and imbalance features.

### Issue 6 — Add C++ unit tests

Cover order book behavior, invalid events, edge cases, and feature correctness.

### Issue 7 — Add benchmark executable

Measure event processing throughput and feature extraction latency.

### Issue 8 — Add Python data loader

Load generated features and prepare train/validation/test datasets.

### Issue 9 — Add baseline ML training

Train logistic regression baseline and save model artifact.

### Issue 10 — Add model evaluation report

Generate markdown report with metrics and confusion matrix.

### Issue 11 — Add pybind11 bindings

Expose C++ order book and feature extraction to Python.

### Issue 12 — Add FastAPI prediction service

Create health, version, predict, and metrics endpoints.

### Issue 13 — Add Ollama report generator

Generate local LLM analysis from benchmark and model evaluation reports.

### Issue 14 — Add Docker Compose

Run API and optional Ollama integration locally.

### Issue 15 — Polish README and docs

Add quickstart, architecture, limitations, sample results, and screenshots.

---

## 33. Suggested First Commit Plan

Commit 1:

```text
chore: initialize project structure
```

Commit 2:

```text
docs: add product specification and README draft
```

Commit 3:

```text
build: add CMake and Python project configuration
```

Commit 4:

```text
feat(cpp): add market event and order models
```

Commit 5:

```text
feat(cpp): implement initial order book engine
```

Commit 6:

```text
test(cpp): add order book unit tests
```

Commit 7:

```text
feat(cpp): add synthetic event generator
```

Commit 8:

```text
feat(cpp): add feature extraction and CSV export
```

Commit 9:

```text
feat(ml): add baseline training pipeline
```

Commit 10:

```text
feat(api): add FastAPI prediction service
```

Commit 11:

```text
feat(llm): add Ollama technical report generation
```

Commit 12:

```text
docs: add benchmark and model evaluation reports
```

---

## 34. Final Instruction to AI Developer Agent

You are acting as a senior software engineer building a public portfolio project.

Prioritize:

1. Correctness.
2. Clear architecture.
3. Reproducibility.
4. Tests.
5. Measured performance.
6. Honest documentation.
7. Security and safety.
8. Clean Git history.
9. Portfolio readability.
10. Avoiding overengineering before MVP completion.

Do not make unsupported claims.

Do not add real trading functionality.

Do not add external paid data dependencies.

Do not commit secrets.

Do not generate vague placeholder code unless explicitly marked as TODO.

Every implementation step must improve the project toward the portfolio-ready definition of done.
