from fastapi import Depends
from sqlalchemy.orm import Session
from time_manager.application.analytics import GetAnalyticsSummaryUseCase
from time_manager.application.ai.ai_coach_service import AiCoachService
from time_manager.core.config import settings
from time_manager.domain.ports.llm_port import LLMProvider
from time_manager.infrastructure.llm.gemini_client import GeminiLLMClient
from time_manager.application.logs import (
    CreateActivityLogUseCase,
    ListActivityLogsUseCase,
)
from time_manager.application.timetable import (
    CreateTimetableEntryUseCase,
    DeleteTimetableEntryUseCase,
    ListTimetableEntriesUseCase,
    UpdateTimetableEntryUseCase,
)
from time_manager.domain.ports import LogRepository, TimetableRepository
from time_manager.infrastructure.db.repositories import (
    SqlAlchemyLogRepository,
    SqlAlchemyTimetableRepository,
)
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


def get_timetable_repository(session: Session = Depends(get_db)) -> TimetableRepository:
    return SqlAlchemyTimetableRepository(session=session)


def get_create_timetable_use_case(
    repo: TimetableRepository = Depends(get_timetable_repository),
) -> CreateTimetableEntryUseCase:
    return CreateTimetableEntryUseCase(repo=repo)


def get_list_timetable_use_case(
    repo: TimetableRepository = Depends(get_timetable_repository),
) -> ListTimetableEntriesUseCase:
    return ListTimetableEntriesUseCase(repo=repo)


def get_update_timetable_use_case(
    repo: TimetableRepository = Depends(get_timetable_repository),
) -> UpdateTimetableEntryUseCase:
    return UpdateTimetableEntryUseCase(repo=repo)


def get_delete_timetable_use_case(
    repo: TimetableRepository = Depends(get_timetable_repository),
) -> DeleteTimetableEntryUseCase:
    return DeleteTimetableEntryUseCase(repo=repo)

def get_analytics_summary_use_case(log_repo: LogRepository = Depends(get_log_repository), timetable_repo: TimetableRepository = Depends(get_timetable_repository)) -> GetAnalyticsSummaryUseCase:
    return GetAnalyticsSummaryUseCase(log_repo=log_repo, timetable_repo=timetable_repo)


def get_llm_provider() -> LLMProvider:
    return GeminiLLMClient(api_key=settings.gemini_api_key, model_name=settings.gemini_model)


def get_ai_coach_service(log_repo: LogRepository = Depends(get_log_repository), timetable_repo: TimetableRepository = Depends(get_timetable_repository), llm_provider: LLMProvider = Depends(get_llm_provider)) -> AiCoachService:
    return AiCoachService(log_repo=log_repo, timetable_repo=timetable_repo, llm_provider=llm_provider)
