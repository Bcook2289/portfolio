from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.db.dependencies import get_db
from app.models.project import Project
from app.schemas.pagination import PaginatedResponse
from app.schemas.project import ProjectDetail, ProjectSummary
from app.services.project_mapper import (
    map_project_detail,
    map_project_summary,
)


router = APIRouter(
    prefix="/api/projects",
    tags=["Projects"],
)


@router.get("", response_model=PaginatedResponse[ProjectSummary])
def get_projects(
    locale: Literal["en", "ja"] = Query(default="en"),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
) -> PaginatedResponse[ProjectSummary]:
    count_statement = (
        select(func.count(Project.id)).where(Project.status == "published")
    )
    total = db.scalar(count_statement) or 0

    offset = (page - 1) * limit

    project_statement = (
        select(Project)
        .where(Project.status == "published")
        .order_by(Project.start_date.desc(), Project.id.desc())
        .offset(offset)
        .limit(limit)
    )
    projects = db.scalars(project_statement).all()

    items = [map_project_summary(project, locale) for project in projects]

    total_pages = (total + limit - 1) // limit

    return PaginatedResponse[ProjectSummary](
        items=items,
        total=total,
        page=page,
        limit=limit,
        total_pages=total_pages,
    )

@router.get("/{slug}", response_model=ProjectDetail)
def get_project(
    slug: str,
    locale: Literal["en", "ja"] = Query(default="en"),
    db: Session = Depends(get_db),
) -> ProjectDetail:
    statement = (
        select(Project)
        .options(selectinload(Project.sections))
        .where(
            Project.slug == slug,
            Project.status == "published",
        )
    )
    project = db.scalars(statement).one_or_none()

    if project is None: 
        raise HTTPException(
            status_code=404,
            detail="Project not found",
        )

    return map_project_detail(project, locale)
