from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from time_manager.infrastructure.db.session import Base


class TimetableModel(Base):
    __tablename__ = "timetable"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    day_of_week: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    task_name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(30), nullable=False)
    planned_minutes: Mapped[int] = mapped_column(Integer, nullable=False)

