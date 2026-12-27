from dataclasses import dataclass


@dataclass
class CoachReport:
    summary: str
    wins: list[str]
    gaps: list[str]
    action_plan: list[str]
    model_used: str


# FLOW:
# 1. Created by infrastructure/llm/gemini_client.py after parsing Gemini's JSON response.
# 2. Returned by application/ai/ai_coach_service.py to api/v1/ai_router.py.
# 3. Serialized into CoachResponse JSON by FastAPI.