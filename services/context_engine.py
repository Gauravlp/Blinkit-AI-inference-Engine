from __future__ import annotations

import json
import logging
import re
from dataclasses import asdict, dataclass
from typing import Any

from services.llm import LLMProvider, GeminiProvider, GroqProvider, FallbackLLMProvider
from utils.data_loader import load_contexts
from utils.prompt_loader import load_prompt

logger = logging.getLogger(__name__)

SIGNAL_WEIGHTS = {
    "searches": 3,
    "purchases": 2,
    "views": 1,
}


@dataclass
class ContextInferenceResult:
    context: str
    context_id: str
    confidence: float
    reason: str
    source: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


_SENTINEL = object()


class ContextEngine:
    """Infers a user's life context from behavioural signals."""

    def __init__(
        self,
        contexts: list[dict[str, Any]] | None = None,
        prompt_template: str | None = None,
        llm_provider: LLMProvider | None = None,
        gemini_api_key: str | None = _SENTINEL,
        gemini_provider: GeminiProvider | None = None,
        groq_provider: GroqProvider | None = None,
    ) -> None:
        self.contexts = contexts or load_contexts()
        self.prompt_template = prompt_template or load_prompt("context_prompt.md")

        if llm_provider is not None:
            self.llm = llm_provider
        else:
            if gemini_api_key is None:
                gemini = GeminiProvider(api_key="")
                groq = GroqProvider(api_key="")
            else:
                api_key = None if gemini_api_key is _SENTINEL else gemini_api_key
                gemini = gemini_provider or GeminiProvider(api_key=api_key)
                groq = groq_provider or GroqProvider()
            self.llm = FallbackLLMProvider([gemini, groq])

        self._context_by_name = {context["name"]: context for context in self.contexts}
        self._context_by_id = {context["id"]: context for context in self.contexts}

    def infer_context(self, behaviour: dict[str, Any]) -> ContextInferenceResult:
        normalized_behaviour = self._normalize_behaviour(behaviour)
        return self.infer(normalized_behaviour)

    def infer(self, behaviour: dict[str, list[str]]) -> ContextInferenceResult:
        if self.llm.is_available():
            try:
                prompt = self._build_prompt(behaviour)
                response_text = self.llm.infer(prompt)
                payload = self._parse_json_response(response_text)

                source = "llm"
                if isinstance(self.llm, FallbackLLMProvider):
                    if self.llm.last_used_provider:
                        source = self.llm.last_used_provider.name
                else:
                    source = self.llm.name

                logger.info("Context inferred via LLM (%s): %s", source, payload.get("context"))
                return self._build_result_from_payload(payload, source=source)
            except Exception as error:
                logger.warning("LLM inference failed: %s", error)

        result = self.infer_with_rules(behaviour)
        logger.info("Context inferred via rules fallback: %s", result.context)
        return result


    def infer_with_rules(self, behaviour: dict[str, list[str]]) -> ContextInferenceResult:
        scores: dict[str, float] = {}
        matched_terms: dict[str, set[str]] = {}

        for context in self.contexts:
            context_id = context["id"]
            score = 0.0
            matched_terms[context_id] = set()

            for signal_type, items in behaviour.items():
                weight = SIGNAL_WEIGHTS[signal_type]
                for item in items:
                    item_lower = item.lower()
                    for keyword in context.get("keywords", []):
                        keyword_lower = keyword.lower()
                        if keyword_lower in item_lower:
                            score += weight
                            matched_terms[context_id].add(keyword)

            scores[context_id] = score

        best_context_id = max(scores, key=scores.get)
        best_score = scores[best_context_id]
        total_score = sum(scores.values()) or 1.0

        if best_score == 0:
            fallback = self.contexts[0]
            return ContextInferenceResult(
                context=fallback["name"],
                context_id=fallback["id"],
                confidence=0.35,
                reason=(
                    "Behaviour signals were limited, so the system applied a low-confidence "
                    "default context. Try adding more searches, purchases, or views."
                ),
                source="heuristic",
            )

        confidence = min(0.95, max(0.55, best_score / total_score + (best_score * 0.05)))
        best_context = self._context_by_id[best_context_id]
        terms = sorted(matched_terms[best_context_id])
        term_phrase = ", ".join(terms[:4])

        reason = (
            f"Recent activity includes cues such as {term_phrase}, which align with "
            f"{best_context['description'].lower()}"
        )

        return ContextInferenceResult(
            context=best_context["name"],
            context_id=best_context_id,
            confidence=round(confidence, 2),
            reason=reason,
            source="heuristic",
        )

    def _normalize_behaviour(self, behaviour: dict[str, Any]) -> dict[str, list[str]]:
        return {
            "searches": [str(item).strip() for item in behaviour.get("searches", []) if str(item).strip()],
            "purchases": [str(item).strip() for item in behaviour.get("purchases", []) if str(item).strip()],
            "views": [str(item).strip() for item in behaviour.get("views", []) if str(item).strip()],
        }

    def _build_prompt(self, behaviour: dict[str, list[str]]) -> str:
        supported_contexts = "\n".join(
            f"- {context['name']}: {context['description']}" for context in self.contexts
        )
        behaviour_json = json.dumps(behaviour, indent=2)

        return (
            self.prompt_template.replace("{{SUPPORTED_CONTEXTS}}", supported_contexts)
            .replace("{{USER_BEHAVIOUR}}", behaviour_json)
        )

    def _parse_json_response(self, response_text: str) -> dict[str, Any]:
        cleaned = response_text.strip()

        if cleaned.startswith("```"):
            cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
            cleaned = re.sub(r"\s*```$", "", cleaned)

        payload = json.loads(cleaned)

        if not isinstance(payload, dict):
            raise ValueError("LLM response was not a JSON object")

        return payload

    def _build_result_from_payload(
        self,
        payload: dict[str, Any],
        source: str,
    ) -> ContextInferenceResult:
        context_name = str(payload.get("context", "")).strip()
        confidence = float(payload.get("confidence", 0))
        reason = str(payload.get("reason", "")).strip()

        if not context_name:
            raise ValueError("LLM response missing context")

        if context_name not in self._context_by_name:
            matched = self._match_context_name(context_name)
            if not matched:
                raise ValueError(f"Unsupported context returned by LLM: {context_name}")
            context_name = matched["name"]

        context = self._context_by_name[context_name]
        confidence = min(max(confidence, 0.0), 1.0)

        if not reason:
            raise ValueError("LLM response missing reason")

        return ContextInferenceResult(
            context=context["name"],
            context_id=context["id"],
            confidence=round(confidence, 2),
            reason=reason,
            source=source,
        )

    def _match_context_name(self, context_name: str) -> dict[str, Any] | None:
        normalized = context_name.lower().strip()

        for context in self.contexts:
            if context["name"].lower() == normalized or context["id"].replace("_", " ") == normalized:
                return context

        return None
