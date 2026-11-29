#!/usr/bin/env python3
"""Validate a protocol-debt registry file (YAML list of entries).

Read-only: reads the given file and prints a report. No network access.
Exit codes: 0 = valid, 1 = errors found, 2 = usage or parse error.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schema" / "registry-entry.schema.json").read_text(encoding="utf-8"))
PROPS = SCHEMA["properties"]
REQUIRED = SCHEMA["required"]
DATE_RE = re.compile(PROPS["review_by"]["pattern"])
ID_RE = re.compile(PROPS["id"]["pattern"])


def check_entry(entry, today):
    errors, warnings = [], []
    if not isinstance(entry, dict):
        return ["entry is not a mapping"], warnings
    for field in REQUIRED:
        if field not in entry or entry[field] in (None, ""):
            errors.append(f"missing required field: {field}")
    for key in entry:
        if key not in PROPS:
            errors.append(f"unknown field: {key}")
    if "id" in entry and isinstance(entry["id"], str) and not ID_RE.match(entry["id"]):
        errors.append("id must match " + PROPS["id"]["pattern"])
    for key in ("status", "evidence_level", "ladder_rung", "criterion"):
        if key in entry and "enum" in PROPS[key] and entry[key] not in PROPS[key]["enum"]:
            errors.append(f"{key} must be one of {PROPS[key]['enum']}")
    for key in ("assumption", "boundary", "origin", "interpretation", "invoked_authority", "owner"):
        if key in entry and not isinstance(entry[key], str):
            errors.append(f"{key} must be a string")

    review_by = entry.get("review_by")
    if isinstance(review_by, datetime.date):
        review_by = review_by.isoformat()
    if review_by is not None:
        if not isinstance(review_by, str) or not DATE_RE.match(review_by):
            errors.append("review_by must be YYYY-MM-DD")
        else:
            try:
                due = datetime.date.fromisoformat(review_by)
                if due < today:
                    if entry.get("status") == "supported":
                        errors.append("review_by has passed: a supported entry past its review date must be re-reviewed or marked expired")
                    elif entry.get("status") != "expired":
                        warnings.append("review_by has passed: treat as unverified until re-reviewed")
            except ValueError:
                errors.append("review_by is not a real date")

    rung, level = entry.get("ladder_rung"), entry.get("evidence_level")
    if rung == "demonstrated":
        if not entry.get("oracle"):
            errors.append("ladder_rung demonstrated requires an oracle")
        if level != "A":
            errors.append("ladder_rung demonstrated requires evidence_level A")
    if rung == "attempt_observed" and level == "C":
        errors.append("attempt_observed needs real telemetry; evidence_level C is not enough")
    if entry.get("status") == "supported" and level == "C":
        errors.append("a supported entry cannot rest on evidence_level C")
    if "compensating_control" not in entry:
        warnings.append("compensating_control not stated: use null if there is none")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", help="path to a YAML file containing a list of entries")
    parser.add_argument("--today", help="override today's date (YYYY-MM-DD), for tests")
    args = parser.parse_args()

    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    try:
        data = yaml.safe_load(Path(args.registry).read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        print(f"cannot read registry: {exc}", file=sys.stderr)
        return 2
    if isinstance(data, dict) and "entries" in data:
        data = data["entries"]
    if not isinstance(data, list):
        print("registry must be a YAML list of entries (or a mapping with an 'entries' list)", file=sys.stderr)
        return 2

    seen, total_errors = set(), 0
    for index, entry in enumerate(data, 1):
        label = entry.get("id", f"#{index}") if isinstance(entry, dict) else f"#{index}"
        errors, warnings = check_entry(entry, today)
        if label in seen:
            errors.append("duplicate id")
        seen.add(label)
        for message in errors:
            print(f"ERROR   {label}: {message}")
        for message in warnings:
            print(f"WARNING {label}: {message}")
        total_errors += len(errors)
    print(f"{len(data)} entries checked, {total_errors} errors")
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
