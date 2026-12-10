# Notes

- **What broke:** `normalize_city` looked up aliases without lowercasing; `min_years` picked `nums[-1]` (max years instead of min, dropping `0-2 yrs`/`1-3 years`); `dedupe` used case-sensitive keys so uppercase titles, city variants, and `?utm_source=feed` duplicates slipped through.
- **What changed:** Fixed `jobfeed/feed.py` (`normalize_city`, `min_years`, `dedupe`) and added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest first; added FastAPI `GET /jobs` (`app.py`) and mobile-first `index.html` (uses `/jobs` or falls back to `data/jobs.json` for static hosting).
- **What was thrown away:** Excluded `__pycache__/`, `.pytest_cache/`, duplicate listings (by company, title, and normalized city), and non-fresher posts (`min_years > 1`) in the default fresher feed.
