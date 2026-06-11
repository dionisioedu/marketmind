"""API metrics collector."""

import time
from collections import defaultdict
from threading import Lock


class APIMetrics:
    """Thread-safe metrics collector."""

    def __init__(self):
        self._lock = Lock()
        self._counts: dict[str, int] = defaultdict(int)
        self._latencies: dict[str, list[float]] = defaultdict(list)

    def record(self, name: str, latency_ms: float) -> None:
        with self._lock:
            self._counts[name] += 1
            self._latencies[name].append(latency_ms)

    def snapshot(self) -> dict:
        with self._lock:
            return {
                "request_count": self._counts.get("request", 0),
                "prediction_count": self._counts.get("prediction", 0),
                "llm_analysis_count": self._counts.get("llm_analysis", 0),
                "llm_analysis_failures": self._counts.get("llm_analysis_failure", 0),
            }


# Global metrics instance
metrics = APIMetrics()
