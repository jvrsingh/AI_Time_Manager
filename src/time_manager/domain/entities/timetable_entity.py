from dataclasses import dataclass

from time_manager.domain.entities.types import CategoryType, DayType


@dataclass
class TimetableEntry:
    day_of_week: DayType
    task_name: str
    category: CategoryType
    planned_minutes: int
    id: int | None = None