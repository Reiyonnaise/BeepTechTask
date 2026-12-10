import pytest

from jobfeed.feed import load, search


SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1",
    },
    {
        "id": "2",
        "title": "DATA ANALYST",
        "company": "Acme Labs",
        "city": "pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1?utm_source=feed",
    },
    {
        "id": "3",
        "title": "Junior Business Analyst",
        "company": "Beta Corp",
        "city": "Pune",
        "experience": "1-3 years",
        "posted_on": "2026-11-25",
        "url": "https://x/3",
    },
    {
        "id": "4",
        "title": "Senior Data Analyst",
        "company": "Gamma Inc",
        "city": "Pune",
        "experience": "3-5 years",
        "posted_on": "2026-11-28",
        "url": "https://x/4",
    },
    {
        "id": "5",
        "title": "Frontend Developer",
        "company": "Delta Tech",
        "city": "bangalore",
        "experience": "Fresher",
        "posted_on": "2026-11-20",
        "url": "https://x/5",
    },
]


def test_search_filters_and_sorts_newest_first():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="analyst")
    assert [j["id"] for j in res] == ["3", "1"]


def test_search_normalizes_city_filter_alias():
    res = search(SAMPLE_JOBS, city="Bengaluru")
    assert len(res) == 1
    assert res[0]["city"] == "Bengaluru"


def test_search_fresher_only_false_includes_senior_roles():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["4", "3", "1"]


def test_search_on_dataset():
    jobs = load("data/jobs.json")
    res = search(jobs, city="Pune", role_contains="analyst")
    assert len(res) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in res)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_endpoint():
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient
    from app import app

    client = TestClient(app)
    res = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)
