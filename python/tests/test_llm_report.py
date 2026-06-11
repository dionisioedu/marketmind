"""Tests for LLM report generator."""

import pytest

from marketmind.llm.prompts import build_analysis_prompt, SYSTEM_PROMPT, DISCLAIMER
from marketmind.llm.report_generator import validate_report


def test_build_analysis_prompt():
    messages = build_analysis_prompt(
        benchmark_summary="Benchmark: 500K events/sec",
        model_summary="Accuracy: 0.55",
        limitations="Synthetic data only",
    )
    assert len(messages) == 2
    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    assert "500K events/sec" in messages[1]["content"]


def test_validate_report_valid():
    content = """
# Summary
Things happened.

## Performance Observations
Fast.

## Model Evaluation Observations
Okay.

## Risks and Limitations
None.

## Suggested Engineering Improvements
More.

## Disclaimer
Not financial advice.
"""
    assert validate_report(content) is True


def test_validate_report_missing_headings():
    content = "# Summary\n\nJust a summary."
    assert validate_report(content) is False


def test_validate_report_forbidden_phrase():
    content = """
# Summary
Buy now for profit!

## Performance Observations
...

## Model Evaluation Observations
...

## Risks and Limitations
...

## Suggested Engineering Improvements
...

## Disclaimer
...
"""
    assert validate_report(content) is False


def test_disclaimer_present():
    assert "financial advice" in DISCLAIMER.lower()
    assert "educational" in DISCLAIMER.lower()
