"""Append one public GitHub profile snapshot per Riyadh calendar day."""

import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from daily_color import update_calendar

METRICS = ("public_repos", "public_gists", "followers", "following")
HEADER = ("date", *METRICS)


def record(profile, day, path):
    if profile.get("id") != 324696457:
        raise ValueError("Expected the duskvein1 profile")
    values = [profile.get(key) for key in METRICS]
    if any(type(value) is not int or value < 0 for value in values):
        raise ValueError("Missing or invalid public profile metrics")

    if path.exists() and path.stat().st_size:
        with path.open(newline="") as source:
            rows = csv.reader(source)
            if tuple(next(rows)) != HEADER:
                raise ValueError("Unexpected history.csv header")
            if any(row and row[0] == day for row in rows):
                return False

    with path.open("a", newline="") as target:
        writer = csv.writer(target, lineterminator="\n")
        if target.tell() == 0:
            writer.writerow(HEADER)
        writer.writerow([day, *values])
    return True


if __name__ == "__main__":
    today = datetime.now(ZoneInfo("Asia/Riyadh")).date().isoformat()
    record(json.load(sys.stdin), today, Path("history.csv"))
    update_calendar(today, Path("."))
