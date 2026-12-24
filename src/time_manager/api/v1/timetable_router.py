from fastapi import APIRouter, Depends, HTTPException, Response, status

from time_manager.api.dependencies import (
    get_create_timetable_use_case,
    get_delete_timetable_use_case,
    get_list_timetable_use_case,
    get_update_timetable_use_case,
)
from time_manager.api.schemas.timetable_schema import (
    TimetableCreateRequest,
    TimetableResponse,
    TimetableUpdateRequest,
)
from time_manager.application.timetable import (
    CreateTimetableEntryUseCase,
    DeleteTimetableEntryUseCase,
    ListTimetableEntriesUseCase,
    UpdateTimetableEntryUseCase,
)
from time_manager.domain.entities import DayType

router = APIRouter(prefix="/api/v1/timetable", tags=["Timetable"])


@router.post(
    "",
    response_model=TimetableResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_timetable_entry(
    payload: TimetableCreateRequest,
    use_case: CreateTimetableEntryUseCase = Depends(get_create_timetable_use_case),
):
    return use_case.execute(
        day_of_week=payload.day_of_week,
        task_name=payload.task_name,
        category=payload.category,
        planned_minutes=payload.planned_minutes,
    )


@router.get("", response_model=list[TimetableResponse])
def list_timetable_entries(
    day_of_week: DayType | None = None,
    use_case: ListTimetableEntriesUseCase = Depends(get_list_timetable_use_case),
):
    return use_case.execute(day_of_week=day_of_week)


@router.put("/{item_id}", response_model=TimetableResponse)
def update_timetable_entry(
    item_id: int,
    payload: TimetableUpdateRequest,
    use_case: UpdateTimetableEntryUseCase = Depends(get_update_timetable_use_case),
):
    updated = use_case.execute(
        item_id=item_id,
        day_of_week=payload.day_of_week,
        task_name=payload.task_name,
        category=payload.category,
        planned_minutes=payload.planned_minutes,
    )
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Timetable entry {item_id} not found",
        )
    return updated


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_timetable_entry(
    item_id: int,
    use_case: DeleteTimetableEntryUseCase = Depends(get_delete_timetable_use_case),
) -> Response:
    deleted = use_case.execute(item_id=item_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Timetable entry {item_id} not found",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)