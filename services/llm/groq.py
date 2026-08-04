from __future__ import annotations

import os


class GroqProvider:
    @property
    def name(self) -> str:
        return "groq"

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.getenv("GROQ_API_KEY")
        self.model = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    def is_available(self) -> bool:
        return bool(self.api_key)

    def infer(self, prompt: str) -> str:
        if not self.is_available():
            raise RuntimeError("Groq API key is not configured")

        from groq import Groq

        client = Groq(api_key=self.api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        message = response.choices[0].message.content

        if not message:
            raise RuntimeError("Groq returned an empty response")

        return message.strip()
