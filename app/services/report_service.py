from app.models.security_report import SecurityReport
from app.models.quality_report import QualityReport
from app.models.complexity_report import ComplexityReport
from app.models.ai_report import AIReport


def save_security(
    db,
    job_id,
    findings,
):
    for finding in findings:

        report = SecurityReport(
            job_id=job_id,
            severity=finding["severity"],
            issue=finding["issue"],
            file="unknown",
            line=0,
        )

        db.add(report)

    db.commit()


def save_quality(
    db,
    job_id,
    findings,
):
    for finding in findings:

        report = QualityReport(
            job_id=job_id,
            issue=finding["issue"],
            severity=finding["severity"],
            file="unknown",
            line=0,
        )

        db.add(report)

    db.commit()


def save_complexity(
    db,
    job_id,
    data,
):
    report = ComplexityReport(
        job_id=job_id,
        complexity=data["complexity"],
        maintainability=data["maintainability"],
        file="project",
    )

    db.add(report)
    db.commit()


def save_ai(
    db,
    job_id,
    result,
):
    report = AIReport(
        job_id=job_id,
        summary=result,
        recommendations=result,
    )

    db.add(report)
    db.commit()