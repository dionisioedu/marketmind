"""LLM report generator."""

import logging
from pathlib import Path

from marketmind.llm.ollama_client import OllamaClient, check_ollama_available
from marketmind.llm.prompts import build_analysis_prompt, DISCLAIMER
from marketmind.utils.config import get_config

logger = logging.getLogger(__name__)


REQUIRED_HEADINGS = [
    "Summary",
    "Performance Observations",
    "Model Evaluation Observations",
    "Risks and Limitations",
    "Suggested Engineering Improvements",
    "Disclaimer",
]


def validate_report(content: str) -> bool:
    """Check that the LLM output has required sections and no forbidden claims."""
    lower = content.lower()
    forbidden = ["buy ", "sell ", "profit ", "guaranteed profit", "invest now"]
    for phrase in forbidden:
        if phrase in lower:
            logger.warning(f"Report contains forbidden phrase: {phrase}")
            return False

    missing = [h for h in REQUIRED_HEADINGS if h not in content]
    if missing:
        logger.warning(f"Report missing headings: {missing}")
        return False

    return True


async def generate_report(
    benchmark_path: str | None = None,
    evaluation_path: str | None = None,
) -> str:
    """Generate an LLM analysis report. Falls back gracefully if Ollama is unavailable."""
    cfg = get_config()

    # Collect summaries
    benchmark_summary = ""
    model_summary = ""
    if benchmark_path and Path(benchmark_path).exists():
        benchmark_summary = Path(benchmark_path).read_text()
    if evaluation_path and Path(evaluation_path).exists():
        model_summary = Path(evaluation_path).read_text()

    # Check Ollama availability
    if not check_ollama_available(cfg.ollama_base_url):
        logger.warning("Ollama is not available — generating fallback report")
        return _fallback_report(benchmark_summary, model_summary)

    # Generate with LLM
    client = OllamaClient(cfg.ollama_base_url, cfg.ollama_model, cfg.ollama_timeout)
    messages = build_analysis_prompt(benchmark_summary, model_summary)

    try:
        content = await client.chat(messages)
        if not validate_report(content):
            logger.warning("LLM output failed validation — retrying once")
            messages.append({"role": "assistant", "content": content})
            messages.append({
                "role": "user",
                "content": "Your report is missing required sections or contains forbidden content. Please regenerate with all required sections and no financial advice.",
            })
            content = await client.chat(messages)

        if not validate_report(content):
            logger.warning("LLM output still invalid after retry — using fallback")
            return _fallback_report(benchmark_summary, model_summary)

        return content

    except Exception as e:
        logger.error(f"LLM report generation failed: {e}")
        return _fallback_report(benchmark_summary, model_summary)


def _fallback_report(benchmark_text: str = "", model_text: str = "") -> str:
    """Generate a fallback report when Ollama is unavailable."""
    report = f"""# MarketMind Analysis Report (Fallback)

> ⚠️ Local LLM (Ollama) was not available during report generation.
> This is an automated fallback report.

## Summary

No LLM analysis could be generated. Below are the raw summaries that would
have been provided to the LLM for analysis.

## Performance Observations

{benchmark_text or 'No benchmark data available.'}

## Model Evaluation Observations

{model_text or 'No model evaluation data available.'}

## Risks and Limitations

- This is a fallback report generated without LLM analysis.
- Results are based on synthetic (not real) market data.
- All performance numbers are from a local development machine.

## Suggested Engineering Improvements

- Run with Ollama available for full AI-assisted analysis.
- Compare multiple model architectures.
- Use larger synthetic datasets.
- Profile the C++ engine for further optimizations.

## Disclaimer

This analysis is educational and not financial advice. MarketMind is a software
engineering portfolio project and does not provide investment recommendations.
"""
    return report
