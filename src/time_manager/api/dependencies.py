from fastapi import Depends
from sqlalchemy.orm import Session

from time_manager.application.logs import (
    CreateActivityLogUseCase,
    ListActivityLogsUseCase,
)
from time_manager.domain.ports import LogRepository
from time_manager.infrastructure.db.repositories import SqlAlchemyLogRepository
from time_manager.infrastructure.db.session import get_db


def get_log_repository(session: Session = Depends(get_db)) -> LogRepository:
    return SqlAlchemyLogRepository(session=session)


def get_create_log_use_case(
    repo: LogRepository = Depends(get_log_repository),
) -> CreateActivityLogUseCase:
    return CreateActivityLogUseCase(repo=repo)


def get_list_logs_use_case(
    repo: LogRepository = Depends(get_log_repository),
) -> ListActivityLogsUseCase:
    return ListActivityLogsUseCase(repo=repo)