from fastapi import APIRouter, Depends, Query, status

from time_manager.api.dependencies import (
    get_create_log_use_case,
    get_list_logs_use_case,
)
from time_manager.api.schemas.activity_log_schema import (
    ActivityLogCreateRequest,
    ActivityLogResponse,
)
from time_manager.application.logs import (
    CreateActivityLogUseCase,
    ListActivityLogsUseCase,
)

router = APIRouter(prefix="/api/v1/logs", tags=["Activity Logs"])


@router.post(
    "",
    response_model=ActivityLogResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_log(
    payload: ActivityLogCreateRequest,
    use_case: CreateActivityLogUseCase = Depends(get_create_log_use_case),
):
    return use_case.execute(
        task_name=payload.task_name,
        category=payload.category,
        duration_minutes=payload.duration_minutes,
        focus_score=payload.focus_score,
        notes=payload.notes,
    )


@router.get("", response_model=list[ActivityLogResponse])
def list_logs(
    start_date: str | None = Query(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$"),
    end_date: str | None = Query(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$"),
    use_case: ListActivityLogsUseCase = Depends(get_list_logs_use_case),
):
    return use_case.execute(start_date=start_date, end_date=end_date)