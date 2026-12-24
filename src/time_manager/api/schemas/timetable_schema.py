from pydantic import BaseModel, ConfigDict, Field

from time_manager.domain.entities import CategoryType, DayType


class TimetableCreateRequest(BaseModel):
    day_of_week: DayType
    task_name: str = Field(..., min_length=1, max_length=100)
    category: CategoryType
    planned_minutes: int = Field(..., gt=0, le=1440)


class TimetableUpdateRequest(TimetableCreateRequest):
    pass


class TimetableResponse(BaseModel):
    id: int
    day_of_week: DayType
    task_name: str
    category: CategoryType
    planned_minutes: int

    model_config = ConfigDict(from_attributes=True)