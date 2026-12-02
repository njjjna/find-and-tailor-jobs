#!/usr/bin/env python3
"""Update a private vacancy ledger and report observed changes; no network calls."""

import argparse
import json
import os
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

REQUIRED = ("company", "role", "location", "source_url", "source_type", "checked_at", "open_status")
SOURCES = {"official_jd", "verified_partner_jd", "index_only", "campaign_only", "aggregator"}
TRACKED = ("deadline", "salary", "eligibility", "duties", "open_status", "graduation_year", "location", "source_type", "source_url", "publication_date")
DATE_FIELDS = ("deadline", "publication_date")


def canonical_url(url):
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc:
        raise ValueError("source_url must be an absolute HTTP(S) URL")
    query = urlencode(sorted((k, v) for k, v in parse_qsl(parts.query) if not k.lower().startswith("utm_") and k.lower() not in {"fbclid", "gclid"}))
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/") or "/", query, ""))


def identity(job):
    if job.get("posting_id"):
        return "id:" + str(job["posting_id"]).casefold().strip() + "|" + job["company"].casefold().strip()
    return "url:" + canonical_url(job["source_url"]) + "|" + job["company"].casefold().strip() + "|" + job["role"].casefold().strip() + "|" + job["location"].casefold().strip()


def read_jobs(path, missing_ok=False):
    if missing_ok and not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    jobs = raw.get("jobs") if isinstance(raw, dict) else raw
    if not isinstance(jobs, list):
        raise ValueError(f"{path}: expected an array or an object with jobs array")
    seen = set()
    for i, job in enumerate(jobs, 1):
        if not isinstance(job, dict):
            raise ValueError(f"{path} record {i}: expected object")
        for key in REQUIRED:
            if not isinstance(job.get(key), str) or not job[key].strip():
                raise ValueError(f"{path} record {i}: missing nonempty {key}")
        if job["source_type"] not in SOURCES:
            raise ValueError(f"{path} record {i}: invalid source_type")
        timestamp = datetime.fromisoformat(job["checked_at"].replace("Z", "+00:00"))
        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            raise ValueError(f"{path} record {i}: checked_at needs timezone offset")
        for key in DATE_FIELDS:
            if job.get(key) is not None:
                if not isinstance(job[key], str):
                    raise ValueError(f"{path} record {i}: {key} must be a date or null")
                date.fromisoformat(job[key])
        key = identity(job)
        if key in seen:
            raise ValueError(f"{path} record {i}: duplicate vacancy {key}")
        seen.add(key)
    return jobs


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".job-ledger-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def update(old, current):
    prior = {identity(job): job for job in old}
    fresh = {identity(job): job for job in current}
    changes = []
    for key, job in fresh.items():
        if key not in prior:
            changes.append({"type": "new", "key": key, "job": job})
            continue
        before = prior[key]
        delta = {field: {"old": before.get(field), "new": job.get(field)} for field in TRACKED if before.get(field) != job.get(field)}
        changes.append({"type": "changed" if delta else "unchanged", "key": key, "changes": delta})
    for key in prior.keys() - fresh.keys():
        changes.append({"type": "not_seen_this_run", "key": key})
    changes.sort(key=lambda x: (x["type"], x["key"]))
    merged = {**prior, **fresh}
    counts = {kind: sum(item["type"] == kind for item in changes) for kind in ("new", "changed", "unchanged", "not_seen_this_run")}
    return list(merged.values()), {"counts": counts, "changes": changes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True, help="Private JSON history path")
    parser.add_argument("--input", type=Path, required=True, help="This scan's JSON records")
    parser.add_argument("--changes", type=Path, required=True, help="Output diff JSON path")
    args = parser.parse_args()
    resolved = [p.resolve() for p in (args.ledger, args.input, args.changes)]
    if len(set(resolved)) != 3:
        parser.error("ledger, input, and changes must be different paths")
    try:
        old = read_jobs(args.ledger, missing_ok=True)
        current = read_jobs(args.input)
        merged, report = update(old, current)
        atomic_json(args.changes, report)
        atomic_json(args.ledger, {"jobs": merged})
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(report["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
