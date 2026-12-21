from time_manager.domain.entities import ActivityLog
from time_manager.domain.ports import LogRepository


class ListActivityLogsUseCase:
    def __init__(self, repo: LogRepository) -> None:
        self._repo = repo

    def execute(
        self,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[ActivityLog]:
        return self._repo.list_by_date_range(
            start_date=start_date,
            end_date=end_date,
        )