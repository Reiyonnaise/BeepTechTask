from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"
INDEX_PATH = BASE_DIR / "index.html"

app = FastAPI(title="Fresher Job Feed API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    """Return cleaned jobs filtered by city and role query, sorted newest first."""
    jobs = load(DATA_PATH)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/")
def serve_home():
    """Serve the mobile-first job feed frontend."""
    if INDEX_PATH.exists():
        return FileResponse(INDEX_PATH)
    return {"status": "ok", "endpoint": "/jobs"}


if (BASE_DIR / "data").is_dir():
    app.mount("/data", StaticFiles(directory=BASE_DIR / "data"), name="data")
