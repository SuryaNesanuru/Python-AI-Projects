# Python AI Projects Portfolio

A collection of 5 real-world AI projects built with Python, FastAPI, Streamlit, and modern AI frameworks.

## Repository Overview

This portfolio showcases 5 real-world AI applications built using professional Python standards. Each project is contained in its own directory with its own dependencies and documentation.

### 1. [AI Code Reviewer](projects/01-ai-code-reviewer/)
An automated code review system built with **FastAPI**. It supports Python and JavaScript, providing feedback on code quality, security, and complexity.
- **Tech**: FastAPI, OpenAI, Pydantic.

### 2. [AI Resume Analyzer](projects/02-resume-analyzer/)
A **Streamlit** application that extracts text from PDF resumes and provides a quality score, improvement suggestions, and high-impact rewritten bullet points.
- **Tech**: Streamlit, PyPDF2, OpenAI.

### 3. [GitHub Repo Analyzer](projects/03-github-repo-analyzer/)
A data-driven analyzer that uses the **GitHub API** and **Pandas** to extract insights from any public repository, including language distribution and commit patterns.
- **Tech**: FastAPI, Pandas, GitHub API.

### 4. [AI Meeting Notes Summarizer](projects/04-meeting-notes-summarizer/)
Uses **OpenAI Whisper** for local or API-based transcription and GPT-4 for generating executive summaries, action items, and key decisions.
- **Tech**: Streamlit, Whisper, OpenAI.

### 5. [AI Web Research Agent](projects/05-ai-research-agent/)
An autonomous agent built with **LangChain** that searches the web for any topic and synthesizes a comprehensive research report.
- **Tech**: LangChain, DuckDuckGo Search, OpenAI.

## Global Setup

1. **Environment**: Ensure you have Python 3.11+ installed.
2. **LLM Support**: Most projects require an `OPENAI_API_KEY`. Create a `.env` file in each project folder using the provided `.env.example`.
3. **Installation**: You can install all requirements globally or per project:
   ```bash
   pip install -r requirements.txt
   ```
4. **Formatting**: All code follows the Black formatter standards.

## Project Structure

Each project follows this production-ready structure:
- `main.py`: Entry point.
- `src/`: Core logic and models.
- `tests/`: Unit and integration tests.
- `README.md`: Project-specific setup and details.
- `requirements.txt`: Project-specific dependencies.
- `.env.example`: Template for environment variables.
