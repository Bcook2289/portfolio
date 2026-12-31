from typing import Literal

from app.models.project import Project
from app.models.project_section import ProjectSection
from app.schemas.project_section import ProjectSectionResponse
from app.schemas.project import ProjectDetail, ProjectSummary


def map_project_summary(
    project: Project,
    locale: Literal["en", "ja"],
) -> ProjectSummary:
    if locale == "en":
        title = project.title_en
        role = project.role_en
        tagline = project.tagline_en
    else:
        title = project.title_ja
        role = project.role_ja
        tagline = project.tagline_ja

    return ProjectSummary(
        slug=project.slug,
        title=title,
        role=role,
        start_date=project.start_date,
        end_date=project.end_date,
        tagline=tagline,
    )


def map_project_section(
    section: ProjectSection,
    locale: Literal["en", "ja"],
) -> ProjectSectionResponse:
    if locale == "en":
        title = section.title_en
        description = section.description_en
    else:
        title = section.title_ja
        description = section.description_ja

    return ProjectSectionResponse(
        position=section.position,
        title=title,
        description=description,
    )


def map_project_detail(
    project: Project,
    locale: Literal["en", "ja"],
) -> ProjectDetail:
    summary = map_project_summary(project=project, locale=locale)
    mapped_sections = [map_project_section(section, locale) for section in project.sections]

    return ProjectDetail(
        **summary.model_dump(),
        sections=mapped_sections,
    )
