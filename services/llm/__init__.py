from services.llm.base import LLMProvider
from services.llm.gemini import GeminiProvider
from services.llm.groq import GroqProvider

class FallbackLLMProvider(LLMProvider):
    @property
    def name(self) -> str:
        return "fallback"

    def __init__(self, providers: list[LLMProvider]) -> None:
        self.providers = providers
        self.last_used_provider: LLMProvider | None = None

    def is_available(self) -> bool:
        return any(provider.is_available() for provider in self.providers)

    def infer(self, prompt: str) -> str:
        errors = []
        for provider in self.providers:
            if provider.is_available():
                try:
                    res = provider.infer(prompt)
                    self.last_used_provider = provider
                    return res
                except Exception as e:
                    errors.append(f"{provider.name}: {str(e)}")
        raise RuntimeError(f"All LLM providers failed: {', '.join(errors)}")

__all__ = ["LLMProvider", "GeminiProvider", "GroqProvider", "FallbackLLMProvider"]
