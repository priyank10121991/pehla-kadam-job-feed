"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from datetime import date, datetime
from pathlib import Path

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    """Load job records from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city casing and common aliases."""
    if city is None:
        return ""
    c = " ".join(str(city).strip().split())
    if not c:
        return ""
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not experience:
        return None
    e = str(experience).casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    return float(nums[0]) if nums and "." in nums[0] else (int(nums[0]) if nums else None)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def _clean_key(value):
    return " ".join(str(value or "").split()).casefold()


def dedupe(jobs):
    """Remove duplicate posts by case-insensitive company, title and city."""
    seen, out = set(), []
    for job in jobs:
        key = (
            _clean_key(job.get("company")),
            _clean_key(job.get("title")),
            normalize_city(job.get("city")).casefold(),
        )
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out


def fresher_feed(jobs):
    """Return deduplicated fresher jobs with normalized city names."""
    return [dict(job, city=normalize_city(job.get("city")))
            for job in dedupe(jobs) if is_fresher(job)]


def _posted_sort_value(job):
    """Convert common ISO date strings to sortable values; missing dates go last."""
    value = job.get("posted_on") or job.get("posted_at") or job.get("date")
    if not value:
        return (0, 0.0)
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return (1, parsed.timestamp())
    except (TypeError, ValueError, OverflowError):
        try:
            return (1, float(date.fromisoformat(str(value)[:10]).toordinal()))
        except (TypeError, ValueError):
            return (0, 0.0)


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title substring, newest first.

    City matching is alias- and case-insensitive. Fresher filtering is enabled
    by default; pass fresher_only=False to include all experience levels.
    """
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city"))) for job in dedupe(jobs)
    ]
    if city and str(city).strip():
        wanted_city = normalize_city(city).casefold()
        results = [job for job in results
                   if normalize_city(job.get("city")).casefold() == wanted_city]
    if role_contains and str(role_contains).strip():
        query = str(role_contains).strip().casefold()
        results = [job for job in results
                   if query in str(job.get("title", "")).casefold()]
    return sorted(results, key=_posted_sort_value, reverse=True)
