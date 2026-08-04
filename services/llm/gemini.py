from __future__ import annotations

import os


class GeminiProvider:
    @property
    def name(self) -> str:
        return "gemini"

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.getenv("GEMINI_API_KEY")
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    def is_available(self) -> bool:
        return bool(self.api_key)

    def infer(self, prompt: str) -> str:
        if not self.is_available():
            raise RuntimeError("Gemini API key is not configured")

        import google.generativeai as genai

        genai.configure(api_key=self.api_key)
        model = genai.GenerativeModel(self.model)
        response = model.generate_content(prompt)
        response_text = getattr(response, "text", None)

        if not response_text:
            raise RuntimeError("Gemini returned an empty response")

        return response_text.strip()
