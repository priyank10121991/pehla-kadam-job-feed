"""HTTP API for the job feed. Run with: uvicorn app:app --reload"""
from pathlib import Path

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
JOBS_FILE = ROOT / "data" / "jobs.json"

app = FastAPI(title="Pehla Kadam Job Feed", version="1.0.0")


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city"),
    q: str | None = Query(default=None, description="Search job titles"),
    fresher_only: bool = Query(default=True),
):
    jobs = load(JOBS_FILE)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/health")
def health():
    return {"status": "ok"}
