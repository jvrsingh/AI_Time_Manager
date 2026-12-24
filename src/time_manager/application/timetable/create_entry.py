from time_manager.domain.entities import CategoryType, DayType, TimetableEntry
from time_manager.domain.ports import TimetableRepository


class CreateTimetableEntryUseCase:
    def __init__(self, repo: TimetableRepository) -> None:
        self._repo = repo

    def execute(
        self,
        day_of_week: DayType,
        task_name: str,
        category: CategoryType,
        planned_minutes: int,
    ) -> TimetableEntry:
        entry = TimetableEntry(
            day_of_week=day_of_week,
            task_name=task_name.strip(),
            category=category,
            planned_minutes=planned_minutes,
        )
        return self._repo.create(entry)