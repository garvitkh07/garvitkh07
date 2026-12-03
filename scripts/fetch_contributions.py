#!/usr/bin/env python3
"""Refresh public GitHub contribution-calendar data for the profile cards."""
from __future__ import annotations
import json, re, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGIN = os.environ.get("GH_LOGIN", "garvitkh07")
OUT = ROOT / "data" / "contributions.json"
UA = "garvit-profile-cards/1.0"

def get(url: str, accept: str = "application/vnd.github+json") -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read().decode("utf-8", "replace")

def contribution_days(login: str) -> list[dict]:
    html = get(f"https://github.com/users/{login}/contributions", "text/html")
    cells = re.findall(r"<td\\b[^>]*>", html)
    attrs_re = re.compile(r'([a-zA-Z-]+)="([^"]*)"')
    id_to_date = {}
    for tag in cells:
        attrs = dict(attrs_re.findall(tag))
        cell_id, day = attrs.get("id", ""), attrs.get("data-date", "")
        if cell_id.startswith("contribution-day-component-") and day:
            id_to_date[cell_id] = day
    if not id_to_date:
        raise RuntimeError("Could not parse GitHub contribution cells; keeping previous data.")
    tooltips = re.findall(r'<tool-tip\\b[^>]*\\bfor="([^"]+)"[^>]*>(.*?)</tool-tip>', html, re.S)
    count_re = re.compile(r"([\\d,]+)\\s+contribution")
    counts = {}
    for target, label in tooltips:
        day = id_to_date.get(target)
        if day:
            match = count_re.search(label)
            counts[day] = int(match.group(1).replace(",", "")) if match else 0
    return [{"date": day, "count": counts.get(day, 0)} for day in sorted(id_to_date.values())]

def repositories(login: str) -> list[dict]:
    try:
        raw = json.loads(get(f"https://api.github.com/users/{login}/repos?per_page=100&sort=pushed"))
        return [{"name": r.get("name"), "language": r.get("language"), "stars": r.get("stargazers_count", 0), "description": r.get("description") or ""} for r in raw if not r.get("private")]
    except Exception:
        return []

def main() -> None:
    days = contribution_days(LOGIN)
    payload = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "source": "GitHub contribution calendar",
        "range": {"from": days[0]["date"], "to": days[-1]["date"]},
        "days": days,
        "profile": {"login": LOGIN},
        "repos": repositories(LOGIN),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\\n", encoding="utf-8")
    print(f"Updated {len(days)} daily contribution records for {LOGIN}")

if __name__ == "__main__":
    main()
