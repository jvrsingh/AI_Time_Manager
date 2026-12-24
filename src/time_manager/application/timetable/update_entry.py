from time_manager.domain.entities import CategoryType, DayType, TimetableEntry
from time_manager.domain.ports import TimetableRepository


class UpdateTimetableEntryUseCase:
    def __init__(self, repo: TimetableRepository) -> None:
        self._repo = repo

    def execute(
        self,
        item_id: int,
        day_of_week: DayType,
        task_name: str,
        category: CategoryType,
        planned_minutes: int,
    ) -> TimetableEntry | None:
        entry = TimetableEntry(
            id=item_id,
            day_of_week=day_of_week,
            task_name=task_name.strip(),
            category=category,
            planned_minutes=planned_minutes,
        )
        return self._repo.update(entry)