from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from app.services.pipeline_service import (
    execute_analysis,
)
from app.db.database import get_db
from app.schemas.analysis import *
from app.services.analysis_service import *

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"],
)


@router.post("/")
def create_analysis(
    data: AnalysisCreate,
    db: Session = Depends(get_db),
):
    job = create_analysis_job(
        db,
        data.project_id,
    )

    execute_analysis(
        data.project_id,
        job.id,
        db,
    )
    return job


@router.get("/{job_id}")
def get_analysis(
    job_id: int,
    db: Session = Depends(get_db),
):
    return get_analysis_job(
        db,
        job_id,
    )