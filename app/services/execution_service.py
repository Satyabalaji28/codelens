import zipfile
import os

from sqlalchemy.orm import Session

from app.models.repository import Repository


def get_code(project_id: int, db: Session):

    repo = (
        db.query(Repository)
        .filter(
            Repository.project_id == project_id
        )
        .first()
    )

    if not repo:
        return ""

    # ZIP upload
    if repo.type == "zip":

        extract_dir = f"uploads/extracted_{project_id}"

        os.makedirs(
            extract_dir,
            exist_ok=True,
        )

        with zipfile.ZipFile(
            repo.path,
            "r",
        ) as zip_ref:
            zip_ref.extractall(
                extract_dir
            )

        code = ""

        for root, dirs, files in os.walk(
            extract_dir
        ):
            for file in files:

                if file.endswith(".py"):

                    path = os.path.join(
                        root,
                        file,
                    )

                    with open(
                        path,
                        encoding="utf-8",
                        errors="ignore",
                    ) as f:

                        code += f.read()
                        code += "\n"

        return code

    return ""