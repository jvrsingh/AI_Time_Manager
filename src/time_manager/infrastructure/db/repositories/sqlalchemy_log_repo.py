from sqlalchemy import select
from sqlalchemy.orm import Session

from time_manager.domain.entities import ActivityLog
from time_manager.infrastructure.db.models import ActivityLogModel


class SqlAlchemyLogRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def _to_entity(self, model: ActivityLogModel) -> ActivityLog:
        return ActivityLog(
            id=model.id,
            logged_at=model.logged_at,
            date=model.date,
            task_name=model.task_name,
            category=model.category,  # type: ignore[arg-type]
            duration_minutes=model.duration_minutes,
            focus_score=model.focus_score,
            notes=model.notes,
        )

    def create(self, log: ActivityLog) -> ActivityLog:
        model = ActivityLogModel(
            logged_at=log.logged_at,
            date=log.date,
            task_name=log.task_name,
            category=log.category,
            duration_minutes=log.duration_minutes,
            focus_score=log.focus_score,
            notes=log.notes,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return self._to_entity(model)

    def list_by_date_range(
        self,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[ActivityLog]:
        stmt = select(ActivityLogModel)
        if start_date:
            stmt = stmt.where(ActivityLogModel.date >= start_date)
        if end_date:
            stmt = stmt.where(ActivityLogModel.date <= end_date)
        stmt = stmt.order_by(ActivityLogModel.logged_at.desc())

        rows = self._session.scalars(stmt).all()
        return [self._to_entity(row) for row in rows]