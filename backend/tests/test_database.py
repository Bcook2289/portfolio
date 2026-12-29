import pytest

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app.db.session import engine


def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        assert result.scalar_one() == 1


def test_project_slug_must_be_unique(db_session):
    from datetime import date

    from app.models import Project

    project = Project(
        slug="duplicate-test",
        title_en="First Project",
        title_ja="最初のプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="First test project",
        tagline_ja="最初のテストプロジェクト",
        start_date=date(2026, 1, 1),
    )

    db_session.add(project)
    db_session.flush()

    duplicate = Project(
        slug="duplicate-test",
        title_en="Second Project",
        title_ja="2番目のプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="Second test project",
        tagline_ja="2番目のテストプロジェクト",
        start_date=date(2026, 1, 1),
    )

    db_session.add(duplicate)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()


def test_project_is_not_persisted_after_test(db_session):
    from sqlalchemy import select

    from app.models import Project

    project = db_session.scalar(
        select(Project).where(Project.slug == "duplicate-test")
    )

    assert project is None


def test_project_end_date_cannot_precede_start_date(db_session):
    from datetime import date

    from app.models import Project

    project = Project(
        slug="invalid-date-test",
        title_en="Invalid Date Project",
        title_ja="無効な日付のプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="Testing date constraints.",
        tagline_ja="日付制約のテスト。",
        start_date=date(2026, 12, 1),
        end_date=date(2026, 11, 1),
    )

    db_session.add(project)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()


def test_project_status_must_be_valid(db_session):
    from datetime import date

    from app.models import Project

    project = Project(
        slug="invalid-status-test",
        title_en="Invalid Status Project",
        title_ja="無効なステータスのプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="Testing status constraints.",
        tagline_ja="ステータス制約のテスト。",
        start_date=date(2026, 1, 1),
        status="in-progress",
    )

    db_session.add(project)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()

def test_project_section_positions_must_be_unique(db_session):
    from datetime import date

    from app.models import Project, ProjectSection

    project = Project(
        slug="section-position-test",
        title_en="Section Position Test",
        title_ja="セクション位置テスト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="Testing section position constraints.",
        tagline_ja="セクション位置制約のテスト。",
        start_date=date(2026, 1, 1),
    )

    project.sections = [
        ProjectSection(
            title_en="First Section",
            title_ja="最初のセクション",
            description_en="First section.",
            description_ja="最初のセクション。",
            position=1,
        ),
        ProjectSection(
            title_en="Second Section",
            title_ja="2番目のセクション",
            description_en="Second section.",
            description_ja="2番目のセクション。",
            position=1,
        ),
    ]

    db_session.add(project)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()


def test_different_projects_can_share_section_positions(db_session):
    from datetime import date

    from app.models import Project, ProjectSection

    first_project = Project(
        slug="first-position-test",
        title_en="First Project",
        title_ja="最初のプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="First project.",
        tagline_ja="最初のプロジェクト。",
        start_date=date(2026, 1, 1),
        sections=[
            ProjectSection(
                title_en="Overview",
                title_ja="概要",
                description_en="First overview.",
                description_ja="最初の概要。",
                position=1,
            ),
        ],
    )

    second_project = Project(
        slug="second-position-test",
        title_en="Second Project",
        title_ja="2番目のプロジェクト",
        role_en="Developer",
        role_ja="開発者",
        tagline_en="Second project.",
        tagline_ja="2番目のプロジェクト。",
        start_date=date(2026, 1, 1),
        sections=[
            ProjectSection(
                title_en="Overview",
                title_ja="概要",
                description_en="Second overview.",
                description_ja="2番目の概要。",
                position=1,
            ),
        ],
    )

    db_session.add_all([first_project, second_project])
    db_session.flush()
