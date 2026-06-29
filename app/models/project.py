from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    name = Column(String, nullable=False)

    language = Column(
        String,
        default="python"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )