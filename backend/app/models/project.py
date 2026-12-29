from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


if TYPE_CHECKING:
    from app.models.project_section import ProjectSection


class Project(Base):
    __tablename__ = "projects"

    __table_args__ = (
        CheckConstraint(
            "end_date IS NULL OR end_date >= start_date",
            name="ck_projects_valid_date_range",
        ),
        CheckConstraint(
            "status IN ('draft', 'published', 'archived')",
            name="ck_projects_valid_status",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    slug: Mapped[str] = mapped_column(
        String(150),
        unique=True,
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

    role_en: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    role_ja: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    tagline_en: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )

    tagline_ja: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )

    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    end_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="draft",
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

    sections: Mapped[list["ProjectSection"]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
        order_by="ProjectSection.position",
    )
