from app.workers.celery_app import celery

from app.db.database import SessionLocal

from app.services.pipeline_service import (
    execute_analysis,
)


@celery.task
def run_analysis(
    project_id,
    job_id,
):
    db = SessionLocal()

    execute_analysis(
        project_id,
        job_id,
        db,
    )

    db.close()

    return "done"