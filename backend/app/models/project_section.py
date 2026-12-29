from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


if TYPE_CHECKING:
    from app.models.project import Project

class ProjectSection(Base):
    __tablename__ = "project_sections"

    __table_args__ = (
        UniqueConstraint(
            "project_id",
            "position",
            name="uq_project_sections_project_position",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    project_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("projects.id"),
        nullable=False,
    )

    title_en: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    title_ja: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    description_en: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    description_ja: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    position: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    project: Mapped["Project"] = relationship(
        back_populates="sections",
    )
