from datetime import datetime

from time_manager.domain.entities import ActivityLog, CategoryType
from time_manager.domain.ports import LogRepository


class CreateActivityLogUseCase:
    def __init__(self, repo: LogRepository) -> None:
        self._repo = repo

    def execute(
        self,
        task_name: str,
        category: CategoryType,
        duration_minutes: int,
        focus_score: int,
        notes: str = "",
    ) -> ActivityLog:
        now = datetime.now()
        log = ActivityLog(
            logged_at=now.strftime("%Y-%m-%d %H:%M:%S"),
            date=now.strftime("%Y-%m-%d"),
            task_name=task_name.strip(),
            category=category,
            duration_minutes=duration_minutes,
            focus_score=focus_score,
            notes=notes.strip(),
        )
        return self._repo.create(log)