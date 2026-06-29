from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.users import router as users_router

from app.api.projects import router as project_router
from app.api.repositories import router as repo_router
from app.api.analysis import router as analysis_router


app = FastAPI(title="CodeLens")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(project_router)
app.include_router(repo_router)
app.include_router(analysis_router)

@app.get("/")
def root():
    return {"message": "CodeLens API"}