"""Runtime configuration, read from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True, slots=True)
class Settings:
    provider: str
    model: str
    timeout_seconds: float
    max_input_chars: int
    prompt_version: str
    api_key: str | None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        provider=os.getenv("AI_PROVIDER", "mock").strip().lower(),
        model=os.getenv("AI_MODEL", "mock-extractor-v1").strip(),
        timeout_seconds=float(os.getenv("AI_TIMEOUT_SECONDS", "20")),
        max_input_chars=int(os.getenv("MAX_INPUT_CHARS", "4000")),
        prompt_version=os.getenv("PROMPT_VERSION", "v1").strip(),
        api_key=os.getenv("AI_API_KEY") or None,
    )
