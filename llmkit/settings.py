"""Runtime settings. Secrets are read only from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str
    model: str
    force_mock: bool

    @property
    def use_mock(self) -> bool:
        return self.force_mock or not self.api_key


def get_settings() -> Settings:
    return Settings(
        api_key=os.environ.get("OPENAI_API_KEY", "").strip(),
        base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/"),
        model=os.environ.get("LLM_MODEL", "gpt-4.1-mini").strip() or "gpt-4.1-mini",
        force_mock=os.environ.get("LLM_FORCE_MOCK", "").strip() in {"1", "true", "TRUE", "yes"},
    )
