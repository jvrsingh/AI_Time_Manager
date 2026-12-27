from pydantic import BaseModel, ConfigDict, Field


class CoachRequest(BaseModel):
    start_date: str | None = Field(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    end_date: str | None = Field(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    user_question: str = Field(default="", max_length=300)


class CoachResponse(BaseModel):
    summary: str
    wins: list[str]
    gaps: list[str]
    action_plan: list[str]
    model_used: str

    model_config = ConfigDict(from_attributes=True)


# FLOW:
# 1. CoachRequest validates incoming POST /api/v1/ai/coach JSON body (ISO dates & question length).
# 2. CoachResponse serializes the CoachReport dataclass returned by AiCoachService into HTTP JSON.