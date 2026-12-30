from app.schemas.base import APIResponse


class ProjectSectionResponse(APIResponse):
    title: str
    description: str
    position: int
