import os
import httpx
from dotenv import load_dotenv

load_dotenv()

class GitHubClient:
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github.v3+json",
        }
        token = os.getenv("GITHUB_TOKEN")
        if token:
            self.headers["Authorization"] = f"token {token}"

    async def get_repo_details(self, owner: str, repo: str) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.base_url}/repos/{owner}/{repo}", headers=self.headers)
            response.raise_for_status()
            return response.json()

    async def get_repo_commits(self, owner: str, repo: str, per_page: int = 100) -> list:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.base_url}/repos/{owner}/{repo}/commits", headers=self.headers, params={{"per_page": per_page}})
            response.raise_for_status()
            return response.json()

    async def get_repo_languages(self, owner: str, repo: str) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.base_url}/repos/{owner}/{repo}/languages", headers=self.headers)
            response.raise_for_status()
            return response.json()
