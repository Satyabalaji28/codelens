from sqlalchemy import Column, Integer, Text, ForeignKey
from app.db.database import Base


class AIReport(Base):
    __tablename__ = "ai_reports"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("analysis_jobs.id")
    )

    summary = Column(Text)
    recommendations = Column(Text)