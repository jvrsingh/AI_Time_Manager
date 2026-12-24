from dataclasses import dataclass

from time_manager.domain.entities.types import CategoryType


@dataclass
class ActivityLog:
    logged_at: str
    date: str
    task_name: str
    category: CategoryType
    duration_minutes: int
    focus_score: int
    notes: str = ""
    id: int | None = None