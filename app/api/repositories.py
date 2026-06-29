from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.repository import *
from app.services.repository_service import *

router = APIRouter(
    prefix="/repositories",
    tags=["Repositories"],
)


@router.post("/upload/{project_id}")
def upload_repo(
    project_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return save_uploaded_repo(
        db,
        project_id,
        file,
    )


@router.post("/github/{project_id}")
def github_repo(
    project_id: int,
    repo: GithubRepo,
    db: Session = Depends(get_db),
):
    return save_github_repo(
        db,
        project_id,
        repo.repo_url,
    )