"""LLM prompt templates for MarketMind report generation."""

SYSTEM_PROMPT = """You are a technical analysis assistant for a software engineering portfolio project.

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
6. Disclaimer"""


DISCLAIMER = """
## Disclaimer

This analysis is educational and not financial advice. MarketMind is a software engineering
portfolio project designed to demonstrate C++, Python, AI/ML, and backend engineering skills.
It does not execute trades, provide investment recommendations, or claim trading profitability.
"""


def build_analysis_prompt(
    benchmark_summary: str = "",
    model_summary: str = "",
    limitations: str = "",
) -> list[dict]:
    """Build the message array for the LLM analysis request."""
    user_content = f"""Please analyze the following project results:

## Benchmark Summary
{benchmark_summary or 'No benchmark data available.'}

## Model Evaluation Summary
{model_summary or 'No model evaluation data available.'}

## Known Limitations
{limitations or 'No explicit limitations recorded.'}

Generate a technical report with the required sections."""
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]
