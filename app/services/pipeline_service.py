from sqlalchemy.orm import Session

from app.services.execution_service import get_code
from app.services.security_analyzer import analyze_security
from app.services.quality_analyzer import analyze_quality
from app.services.complexity_analyzer import analyze_complexity
from app.services.ai_analyzer import analyze_ai
from app.services.report_service import *
from app.models.analysis_job import AnalysisJob


def execute_analysis(
    project_id,
    job_id,
    db,
):
    code = get_code(
        project_id,
        db,
    )

    security = analyze_security(code)

    quality = analyze_quality(code)

    complexity = analyze_complexity(code)

    ai = analyze_ai(
        code[:10000]
    )

    save_security(
        db,
        job_id,
        security,
    )

    save_quality(
        db,
        job_id,
        quality,
    )

    save_complexity(
        db,
        job_id,
        complexity,
    )

    save_ai(
        db,
        job_id,
        ai,
    )

    job = db.query(
        AnalysisJob
    ).filter(
        AnalysisJob.id == job_id
    ).first()

    job.status = "completed"
    job.progress = 100

    db.commit()

    return {
        "status": "completed"
    }