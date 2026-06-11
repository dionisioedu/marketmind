"""Ollama client for local LLM analysis."""

import logging
import httpx

logger = logging.getLogger(__name__)


class OllamaClient:
    """Simple Ollama API client for generating technical analysis reports."""

    def __init__(self, base_url: str, model: str, timeout_seconds: int = 120):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout_seconds

    async def chat(self, messages: list[dict]) -> str:
        """Send a chat completion request to Ollama."""
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.post(url, json=payload)
                response.raise_for_status()
                data = response.json()
                return data.get("message", {}).get("content", "")
            except httpx.ConnectError:
                logger.warning("Could not connect to Ollama — is it running?")
                raise
            except httpx.HTTPStatusError as e:
                logger.error(f"Ollama returned {e.response.status_code}")
                raise


def check_ollama_available(base_url: str) -> bool:
    """Check if Ollama is reachable."""
    try:
        import httpx

        response = httpx.get(f"{base_url.rstrip('/')}/api/tags", timeout=5)
        return response.status_code == 200
    except Exception:
        return False
