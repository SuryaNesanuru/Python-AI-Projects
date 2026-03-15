import pandas as pd
from datetime import datetime

def analyze_repository(repo_data: dict, commits: list, languages: dict) -> dict:
    """Analyzes repository data using Pandas."""
    
    # 1. Language Analysis
    lang_df = pd.Series(languages)
    lang_percentages = (lang_df / lang_df.sum() * 100).round(2).to_dict()
    
    # 2. Commit Analysis
    commit_data = []
    for c in commits:
        commit_data.append({
            "sha": c["sha"],
            "author": c["commit"]["author"]["name"],
            "date": pd.to_datetime(c["commit"]["author"]["date"])
        })
    
    df = pd.DataFrame(commit_data)
    
    # Commit frequency by day
    df['day'] = df['date'].dt.day_name()
    commit_freq = df['day'].value_counts().to_dict()
    
    # Activity metrics
    first_commit = df['date'].min()
    last_commit = df['date'].max()
    days_span = (last_commit - first_commit).days or 1
    frequency = len(df) / days_span
    
    report = {
        "name": repo_data["name"],
        "full_name": repo_data["full_name"],
        "description": repo_data["description"],
        "stars": repo_data["stargazers_count"],
        "forks": repo_data["forks_count"],
        "languages": lang_percentages,
        "activity": {
            "total_commits_analyzed": len(df),
            "commit_frequency_per_day": round(frequency, 2),
            "top_commits_by_day": commit_freq,
            "last_commit_date": last_commit.isoformat()
        }
    }
    
    return report
