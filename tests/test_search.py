from jobfeed.feed import search


def test_search_filters_city_and_title_and_sorts_newest_first():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "Fresher", "posted_on": "2026-01-01"},
        {"company": "B", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-02-01"},
        {"company": "C", "title": "Designer", "city": "Pune", "experience": "Fresher", "posted_on": "2026-03-01"},
        {"company": "D", "title": "Data Analyst", "city": "Mumbai", "experience": "Fresher", "posted_on": "2026-04-01"},
    ]
    results = search(jobs, city="pune", role_contains="analyst")
    assert [job["company"] for job in results] == ["B", "A"]


def test_search_can_include_non_fresher_jobs():
    jobs = [
        {"company": "A", "title": "Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-01-01"}
    ]
    assert len(search(jobs, fresher_only=False)) == 1
    assert search(jobs) == []


def test_search_handles_missing_dates():
    jobs = [
        {"company": "A", "title": "Analyst", "city": "Pune", "experience": "Fresher"},
        {"company": "B", "title": "Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-01-01"},
    ]
    assert [job["company"] for job in search(jobs)] == ["B", "A"]
