from __future__ import annotations

from typing import Protocol


class LLMProvider(Protocol):
    """Minimal interface for text-generation providers."""

    @property
    def name(self) -> str:
        ...

    def is_available(self) -> bool:
        ...

    def infer(self, prompt: str) -> str:
        ...

