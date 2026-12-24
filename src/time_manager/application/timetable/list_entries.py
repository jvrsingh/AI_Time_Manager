from time_manager.domain.entities import TimetableEntry
from time_manager.domain.ports import TimetableRepository


class ListTimetableEntriesUseCase:
    def __init__(self, repo: TimetableRepository) -> None:
        self._repo = repo

    def execute(self, day_of_week: str | None = None) -> list[TimetableEntry]:
        return self._repo.list_all(day_of_week=day_of_week)