from sqlalchemy import select
from sqlalchemy.orm import Session

from time_manager.domain.entities import TimetableEntry
from time_manager.infrastructure.db.models import TimetableModel


class SqlAlchemyTimetableRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def _to_entity(self, model: TimetableModel) -> TimetableEntry:
        return TimetableEntry(
            id=model.id,
            day_of_week=model.day_of_week,  # type: ignore[arg-type]
            task_name=model.task_name,
            category=model.category,  # type: ignore[arg-type]
            planned_minutes=model.planned_minutes,
        )

    def create(self, entry: TimetableEntry) -> TimetableEntry:
        model = TimetableModel(
            day_of_week=entry.day_of_week,
            task_name=entry.task_name,
            category=entry.category,
            planned_minutes=entry.planned_minutes,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return self._to_entity(model)

    def list_all(self, day_of_week: str | None = None) -> list[TimetableEntry]:
        stmt = select(TimetableModel)
        if day_of_week:
            stmt = stmt.where(TimetableModel.day_of_week == day_of_week)
        stmt = stmt.order_by(TimetableModel.id.asc())

        rows = self._session.scalars(stmt).all()
        return [self._to_entity(row) for row in rows]

    def update(self, entry: TimetableEntry) -> TimetableEntry | None:
        if entry.id is None:
            return None

        model = self._session.get(TimetableModel, entry.id)
        if model is None:
            return None

        model.day_of_week = entry.day_of_week
        model.task_name = entry.task_name
        model.category = entry.category
        model.planned_minutes = entry.planned_minutes

        self._session.commit()
        self._session.refresh(model)
        return self._to_entity(model)

    def delete(self, item_id: int) -> bool:
        model = self._session.get(TimetableModel, item_id)
        if model is None:
            return False

        self._session.delete(model)
        self._session.commit()
        return True