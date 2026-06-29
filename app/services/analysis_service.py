from sqlalchemy.orm import Session

from app.models.analysis_job import AnalysisJob


def create_analysis_job(
    db: Session,
    project_id: int,
):
    job = AnalysisJob(
        project_id=project_id,
        status="queued",
        progress=0,
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


def get_analysis_job(
    db: Session,
    job_id: int,
):
    return (
        db.query(AnalysisJob)
        .filter(AnalysisJob.id == job_id)
        .first()
    )