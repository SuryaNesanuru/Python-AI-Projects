# GitHub Repo Analyzer

Analytic tool for extracting and visualizing repository insights using the GitHub API and Pandas.

## Features
- Enter GitHub repository URL
- Fetch repo details (languages, commits, activity)
- Data analysis with Pandas
- Generate a structured summary report via API

## Setup
1. Create a `.env` file from `.env.example` and add your `GITHUB_TOKEN` (optional but recommended for higher rate limits).
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `uvicorn main:app --reload`
