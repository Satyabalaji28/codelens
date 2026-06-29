from pydantic import BaseModel


class AnalysisCreate(BaseModel):
    project_id: int