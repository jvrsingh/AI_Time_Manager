from typing import Protocol

from time_manager.domain.entities import TimetableEntry


class TimetableRepository(Protocol):
    def create(self, entry: TimetableEntry) -> TimetableEntry: ...

    def list_all(self, day_of_week: str | None = None) -> list[TimetableEntry]: ...

    def update(self, entry: TimetableEntry) -> TimetableEntry | None: ...

    def delete(self, item_id: int) -> bool: ...


