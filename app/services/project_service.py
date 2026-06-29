from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.user import User


def create_project(
    db: Session,
    user: User,
    name: str,
    language: str,
):
    project = Project(
        user_id=user.id,
        name=name,
        language=language,
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return project


def get_projects(
    db: Session,
    user: User,
):
    return (
        db.query(Project)
        .filter(Project.user_id == user.id)
        .all()
    )