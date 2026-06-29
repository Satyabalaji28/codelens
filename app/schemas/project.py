from pydantic import BaseModel


class ProjectCreate(BaseModel):
    name: str
    language: str = "python"


class ProjectResponse(BaseModel):
    id: int
    name: str
    language: str

    class Config:
        from_attributes = True