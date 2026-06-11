# MarketMind Makefile
# ── Quick commands for development workflow ─────────────────────────────────

.PHONY: setup build test test-cpp test-python generate-data benchmark train evaluate serve analyze clean run-demo

# ── Default target ──────────────────────────────────────────────────────────
help:
	@echo "MarketMind v0.1.0"
	@echo ""
	@echo "make setup          Install dependencies"
	@echo "make build          Build C++ project"
	@echo "make test           Run all tests"
	@echo "make test-cpp       Run C++ tests only"
	@echo "make test-python    Run Python tests only"
	@echo "make run-demo       Run C++ demo"
	@echo "make generate-data  Generate synthetic market events"
	@echo "make benchmark      Run C++ benchmarks"
	@echo "make train          Train baseline ML model"
	@echo "make evaluate       Evaluate trained model"
	@echo "make serve          Start FastAPI service"
	@echo "make analyze        Generate LLM analysis report"
	@echo "make clean          Clean build artifacts"

# ── Setup ───────────────────────────────────────────────────────────────────
setup:
	@echo "Installing Python dependencies..."
	cd python && uv sync --extra dev
	@echo "Done."

# ── Build ───────────────────────────────────────────────────────────────────
cpp/build/Makefile:
	cmake -S cpp -B cpp/build -DCMAKE_BUILD_TYPE=Release

build: cpp/build/Makefile
	cmake --build cpp/build -j $$(nproc)

# ── Run demo ────────────────────────────────────────────────────────────────
run-demo: build
	@echo "Running MarketMind CLI demo..."
	./cpp/build/marketmind_cli

# ── Tests ───────────────────────────────────────────────────────────────────
test-cpp: build
	cd cpp/build && ctest --output-on-failure

test-python:
	cd python && uv run pytest tests/ -v

test: test-cpp test-python

# ── Data generation ─────────────────────────────────────────────────────────
generate-data: build
	@echo "Generating synthetic market events..."
	mkdir -p data/synthetic
	./cpp/build/marketmind_cli --generate --output data/synthetic/events.csv 2>/dev/null || \
		echo "Generation not yet implemented (coming in v0.2)"

# ── Benchmark ───────────────────────────────────────────────────────────────
benchmark: build
	@echo "Running benchmarks..."
	mkdir -p reports
	./cpp/build/benchmark_order_book 2>/dev/null || \
		echo "Benchmarks not yet implemented (coming in v0.3)"

# ── ML ──────────────────────────────────────────────────────────────────────
train: generate-data
	@echo "Training baseline model..."
	mkdir -p models
	cd python && uv run python -m marketmind.ml.train \
		--features data/synthetic/features.csv \
		--model logistic_regression \
		--output ../models/baseline.pkl 2>/dev/null || \
		echo "Training not yet implemented (coming in v0.4)"

evaluate: train
	@echo "Evaluating model..."
	mkdir -p reports
	cd python && uv run python -m marketmind.ml.evaluate \
		--model ../models/baseline.pkl \
		--features ../data/synthetic/features.csv \
		--output ../reports/model_evaluation_report.md 2>/dev/null || \
		echo "Evaluation not yet implemented (coming in v0.4)"

# ── Serve ───────────────────────────────────────────────────────────────────
serve:
	cd python && uv run uvicorn marketmind.api.main:app --host 0.0.0.0 --port 8000 --reload

# ── LLM analysis ────────────────────────────────────────────────────────────
analyze:
	@echo "Generating LLM analysis report..."
	mkdir -p reports
	cd python && uv run python -c "\
from marketmind.llm.report_generator import generate_report; \
import asyncio; \
asyncio.run(generate_report())" 2>/dev/null || \
		echo "LLM analysis not yet available (coming in v0.7)"

# ── Clean ───────────────────────────────────────────────────────────────────
clean:
	rm -rf cpp/build
	rm -rf python/.venv python/__pycache__ python/src/**/__pycache__
	rm -rf python/tests/__pycache__
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@echo "Cleaned."
