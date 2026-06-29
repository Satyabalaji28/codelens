from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base


class QualityReport(Base):
    __tablename__ = "quality_reports"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("analysis_jobs.id")
    )

    issue = Column(String)
    severity = Column(String)
    file = Column(String)
    line = Column(Integer)