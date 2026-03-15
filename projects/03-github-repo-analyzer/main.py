from fastapi import FastAPI, HTTPException, Query
from src.github_client import GitHubClient
from src.analyzer import analyze_repository
from typing import Optional

app = FastAPI(title="GitHub Repo Analyzer API")

client = GitHubClient()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/analyze")
async def get_analysis(repo_url: str = Query(..., description="The full URL of the GitHub repository")):
    try:
        # Extract owner and repo name from URL
        parts = repo_url.rstrip("/").split("/")
        if len(parts) < 2:
            raise HTTPException(status_code=400, detail="Invalid GitHub URL")
        
        owner, repo = parts[-2], parts[-1]
        
        # Fetch data
        repo_data = await client.get_repo_details(owner, repo)
        commits = await client.get_repo_commits(owner, repo)
        languages = await client.get_repo_languages(owner, repo)
        
        # Analyze
        report = analyze_repository(repo_data, commits, languages)
        return report
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
