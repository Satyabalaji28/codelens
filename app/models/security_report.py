from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base


class SecurityReport(Base):
    __tablename__ = "security_reports"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("analysis_jobs.id")
    )

    severity = Column(String)
    issue = Column(String)
    file = Column(String)
    line = Column(Integer)