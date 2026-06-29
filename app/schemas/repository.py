from pydantic import BaseModel


class GithubRepo(BaseModel):
    repo_url: str