"""Centralized configuration. No hardcoded keys — everything via env."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    anthropic_api_key: str
    model_name: str = "claude-opus-4-7"
    chroma_path: str = "./buddhist_memory"
    embedding_model: str = "all-MiniLM-L6-v2"
    max_tokens_short: int = 300
    max_tokens_medium: int = 600
    max_tokens_long: int = 1200
    harm_threshold: float = 0.6   # Above this, mindfulness layer blocks
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Config":
        key = os.getenv("ANTHROPIC_API_KEY")
        if not key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY missing. Copy .env.example to .env and set it."
            )
        return cls(
            anthropic_api_key=key,
            model_name=os.getenv("MODEL_NAME", cls.model_name),
            chroma_path=os.getenv("CHROMA_PATH", cls.chroma_path),
            log_level=os.getenv("LOG_LEVEL", cls.log_level),
        )
