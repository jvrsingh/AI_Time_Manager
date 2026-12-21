from typing import Protocol

from time_manager.domain.entities import ActivityLog


class LogRepository(Protocol):
    def create(self, log: ActivityLog) -> ActivityLog: ...

    def list_by_date_range(
        self,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[ActivityLog]: ...