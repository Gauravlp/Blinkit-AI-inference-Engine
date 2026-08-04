from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any

from services.context_engine import ContextEngine
from services.experience_generator import ExperienceGenerator

router = APIRouter()

# Initialize services
engine = ContextEngine()
generator = ExperienceGenerator()

class BehaviourPayload(BaseModel):
    searches: list[str] = []
    purchases: list[str] = []
    views: list[str] = []

@router.post("/context")
def get_inferred_context(payload: BehaviourPayload) -> Any:
    try:
        behaviour = {
            "searches": payload.searches,
            "purchases": payload.purchases,
            "views": payload.views,
        }
        result = engine.infer_context(behaviour)
        return result.to_dict()
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to infer user context. Please verify the supplied behavioural data. Error: {str(e)}"
        )

@router.post("/experience")
def get_personalized_experience(payload: BehaviourPayload) -> Any:
    try:
        behaviour = {
            "searches": payload.searches,
            "purchases": payload.purchases,
            "views": payload.views,
        }
        inference_result = engine.infer_context(behaviour)
        experience = generator.generate_experience(inference_result.context)
        return {
            "inferred": inference_result.to_dict(),
            "experience": experience
        }
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to generate personalized experience. Error: {str(e)}"
        )

@router.get("/contexts")
def get_supported_contexts() -> Any:
    try:
        return generator.contexts
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to load supported contexts. Error: {str(e)}"
        )
