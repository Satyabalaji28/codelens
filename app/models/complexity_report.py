from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base


class ComplexityReport(Base):
    __tablename__ = "complexity_reports"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("analysis_jobs.id")
    )

    complexity = Column(Integer)
    maintainability = Column(String)
    file = Column(String)