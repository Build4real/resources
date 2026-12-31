"""Validate and read Build4Real's curated opportunity and resource catalog."""

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.json"
GROUPS = ("resources", "opportunities", "roadmaps")
COMMON = ("id", "name", "category", "summary", "source_url", "source_checked_at",
          "eligibility", "limitations")
ACCESS = {"open-source", "public-domain", "free-tier", "student-benefit"}


def utc_datetime(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        raise ValueError("timestamps must end in Z (UTC)")
    return dt.datetime.fromisoformat(value[:-1] + "+00:00")


def as_of_status(event, now):
    if now >= utc_datetime(event["deadline_utc"]):
        return "expired"
    start = event.get("submission_start_utc")
    if event["status"] == "closed":
        return "closed"
    if start:
        return "upcoming" if now < utc_datetime(start) else "open"
    # No start should be invented when the source does not provide an exact time.
    return event["status"]


def load_catalog(path=CATALOG):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(catalog, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    errors = []
    if not isinstance(catalog, dict) or catalog.get("schema_version") != 1:
        return ["unsupported or missing schema_version"]
    seen = set()
    def required(item, key, where):
        value = item.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{where}: missing or invalid {key}")
        return value
    def check_url(value, where):
        try:
            parsed = urlparse(value)
            if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError("expected HTTPS URL without credentials")
        except (ValueError, TypeError, AttributeError):
            errors.append(f"{where}: invalid HTTPS source or registration URL")
    def check_date(value, where):
        try:
            if dt.date.fromisoformat(value) > now.date():
                errors.append(f"{where}: source_checked_at is in the future")
        except (ValueError, TypeError):
            errors.append(f"{where}: invalid source_checked_at")
    check_date(catalog.get("source_checked_at"), "catalog")
    for name in GROUPS:
        rows = catalog.get(name)
        if not isinstance(rows, list) or not rows:
            errors.append(f"{name}: expected a non-empty array")
            continue
        for index, row in enumerate(rows):
            where = f"{name}[{index}]"
            if not isinstance(row, dict):
                errors.append(f"{where}: expected object")
                continue
            for key in COMMON:
                required(row, key, where)
            ident = row.get("id")
            if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident):
                errors.append(f"{where}: invalid slug")
            elif ident in seen:
                errors.append(f"{where}: duplicate slug {ident}")
            else:
                seen.add(ident)
            check_url(row.get("source_url"), where)
            check_date(row.get("source_checked_at"), where)
            if name == "resources":
                if row.get("access") not in ACCESS:
                    errors.append(f"{where}: invalid access class")
                if row.get("access") in {"open-source", "public-domain"}:
                    required(row, "license", where)
                required(row, "next_step", where)
            elif name == "opportunities":
                for key in ("deadline_original", "deadline_utc", "format", "registration_url", "suggested_build"):
                    required(row, key, where)
                check_url(row.get("registration_url"), where)
                if row.get("status") not in {"open", "upcoming", "closed"}:
                    errors.append(f"{where}: invalid declared status")
                try:
                    deadline = utc_datetime(row.get("deadline_utc"))
                    if row.get("submission_start_utc"):
                        if utc_datetime(row["submission_start_utc"]) >= deadline:
                            errors.append(f"{where}: submission window must end after it starts")
                except (TypeError, ValueError):
                    errors.append(f"{where}: invalid UTC timestamp")
            else:
                steps = row.get("steps")
                if not isinstance(steps, list) or len(steps) < 3 or any(not isinstance(s, str) or not s.strip() for s in steps):
                    errors.append(f"{where}: expected at least three roadmap steps")
                required(row, "deliverable", where)
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "opportunities"))
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--at", help="Override current time using ISO UTC timestamp ending in Z")
    args = parser.parse_args(argv)
    try:
        now = utc_datetime(args.at) if args.at else dt.datetime.now(dt.timezone.utc)
        catalog = load_catalog(args.catalog)
        errors = validate(catalog, now)
    except (ValueError, OSError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    if args.command == "validate":
        print("Valid catalog: " + ", ".join(f"{len(catalog[key])} {key}" for key in GROUPS))
    else:
        for event in sorted(catalog["opportunities"], key=lambda row: utc_datetime(row["deadline_utc"])):
            status = as_of_status(event, now)
            print(f"{status:8} {event['deadline_utc']} {event['name']} — {event['source_url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
