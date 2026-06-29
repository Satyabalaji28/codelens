import os
import shutil

from sqlalchemy.orm import Session

from app.models.repository import Repository
from app.models.project import Project


UPLOAD_DIR = "uploads"


def save_uploaded_repo(
    db: Session,
    project_id: int,
    file,
):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    filepath = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    repo = Repository(
        project_id=project_id,
        path=filepath,
        type="zip",
    )

    db.add(repo)
    db.commit()
    db.refresh(repo)

    return repo


def save_github_repo(
    db: Session,
    project_id: int,
    repo_url: str,
):
    repo = Repository(
        project_id=project_id,
        path=repo_url,
        type="github",
    )

    db.add(repo)
    db.commit()
    db.refresh(repo)

    return repo