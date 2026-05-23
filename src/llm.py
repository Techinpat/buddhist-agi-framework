"""Thin Claude client wrapper — retries, JSON parsing, structured logging."""

from __future__ import annotations

import json
import re
from typing import Any

import structlog
from anthropic import Anthropic, APIError
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

from src.config import Config

log = structlog.get_logger()


class LLMClient:
    def __init__(self, config: Config) -> None:
        self._client = Anthropic(api_key=config.anthropic_api_key)
        self._model = config.model_name

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type(APIError),
        reraise=True,
    )
    def complete(self, prompt: str, max_tokens: int = 600, system: str | None = None) -> str:
        kwargs: dict[str, Any] = {
            "model": self._model,
            "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system
        response = self._client.messages.create(**kwargs)
        return response.content[0].text.strip()

    def complete_json(
        self, prompt: str, max_tokens: int = 400, fallback: dict | None = None
    ) -> dict:
        """Request JSON and parse defensively. Returns fallback on parse failure."""
        text = self.complete(prompt, max_tokens=max_tokens)
        match = re.search(r"\{[\s\S]*\}", text)
        if not match:
            log.warning("llm.json.no_object_found", raw=text[:200])
            return fallback or {}
        try:
            return json.loads(match.group())
        except json.JSONDecodeError as e:
            log.warning("llm.json.parse_failed", error=str(e), raw=text[:200])
            return fallback or {}
