from datetime import date

from app.schemas.base import APIResponse
from app.schemas.project_section import ProjectSectionResponse


class ProjectSummary(APIResponse):
    slug: str
    title: str
    role: str
    start_date: date
    end_date: date | None = None
    tagline: str


class ProjectDetail(ProjectSummary):
    sections: list[ProjectSectionResponse]
