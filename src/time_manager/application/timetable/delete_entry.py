from time_manager.domain.ports import TimetableRepository


class DeleteTimetableEntryUseCase:
    def __init__(self, repo: TimetableRepository) -> None:
        self._repo = repo

    def execute(self, item_id: int) -> bool:
        return self._repo.delete(item_id=item_id)