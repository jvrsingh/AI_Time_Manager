from pydantic import BaseModel, ConfigDict, Field

from time_manager.domain.entities import CategoryType


class ActivityLogCreateRequest(BaseModel):
    task_name: str = Field(..., min_length=1, max_length=150)
    category: CategoryType
    duration_minutes: int = Field(..., gt=0, le=720)
    focus_score: int = Field(..., ge=1, le=5)
    notes: str = Field(default="", max_length=500)


class ActivityLogResponse(BaseModel):
    id: int
    logged_at: str
    date: str
    task_name: str
    category: CategoryType
    duration_minutes: int
    focus_score: int
    notes: str

    model_config = ConfigDict(from_attributes=True)