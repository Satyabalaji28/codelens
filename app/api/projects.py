from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

from app.schemas.project import *
from app.services.project_service import *

router = APIRouter(
    prefix="/projects",
    tags=["Projects"],
)


@router.post("/")
def create(
    project: ProjectCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return create_project(
        db,
        user,
        project.name,
        project.language,
    )


@router.get("/")
def get_all(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return get_projects(
        db,
        user,
    )