"""Builds index.html from Indeed Hiring Lab's AI Tracker CSV. Run: python build.py"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
CHATGPT = "2022-11-30"


def load(path=ROOT / "data" / "AI_posting.csv"):
    """Weekly points (ending on the latest day): {"dates": [...], "series": {country: [...]}}."""
    table = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            table.setdefault(row["date"], {})[row["jobcountry"]] = round(float(row["AI_share_postings"]), 2)
    dates = sorted(table)[::-7][::-1]
    countries = sorted({c for day in table.values() for c in day})
    return {"dates": dates, "chatgpt": CHATGPT,
            "series": {c: [table[d].get(c) for d in dates] for c in countries}}


if __name__ == "__main__":
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    (ROOT / "index.html").write_text(page.replace("__DATA__", json.dumps(load(), separators=(",", ":"))), encoding="utf-8")
    print("index.html written")
