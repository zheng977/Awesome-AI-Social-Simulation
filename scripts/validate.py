#!/usr/bin/env python3
"""Validate all YAML data files in data/ against data/taxonomy.yaml."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:
    sys.stderr.write(
        "Error: PyYAML is required. Install it via `pip install -r requirements.txt` "
        "or run with system python3.\n"
    )
    raise SystemExit(1) from exc

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

DATE_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
URL_RE = re.compile(r"^https?://\S+$")
GITHUB_SLUG_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

REQUIRED_COMMON = [
    "id",
    "title",
    "authors",
    "venue",
    "year",
    "date",
    "takeaway",
    "domains",
    "tags",
    "paper",
]
OPTIONAL_URLS = ["code", "project", "model", "data"]


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def main() -> int:
    taxonomy_path = DATA_DIR / "taxonomy.yaml"
    if not taxonomy_path.exists():
        print(f"ERROR: Missing {taxonomy_path}", file=sys.stderr)
        return 1

    taxonomy = load_yaml(taxonomy_path)
    valid_domains = set(taxonomy["social_science_domains"])

    errors: list[str] = []
    seen_ids: set[str] = set()
    total_entries = 0

    for section in taxonomy["sections"]:
        sec_file = DATA_DIR / section["file"]
        if not sec_file.exists():
            errors.append(f"Missing section data file: {sec_file}")
            continue

        entries = load_yaml(sec_file) or []
        if not isinstance(entries, list):
            errors.append(f"{section['file']}: expected a YAML list of entries")
            continue

        subsections = section.get("subsections", [])
        valid_subsections = {sub["id"] for sub in subsections}

        for idx, item in enumerate(entries, start=1):
            total_entries += 1
            loc = f"{section['file']}[#{idx} id={item.get('id', '?')}]"

            for field in REQUIRED_COMMON:
                if field == "paper" and section.get("layout") == "platform":
                    if not (item.get("paper") or item.get("code") or item.get("project")):
                        errors.append(
                            f"{loc}: platform entry needs at least one of paper/code/project"
                        )
                    continue
                if field not in item or item[field] in (None, "", []):
                    errors.append(f"{loc}: missing required field '{field}'")

            entry_id = item.get("id")
            if isinstance(entry_id, str):
                if entry_id in seen_ids:
                    errors.append(f"{loc}: duplicate entry id '{entry_id}'")
                seen_ids.add(entry_id)

            date_val = str(item.get("date", ""))
            if not DATE_RE.match(date_val):
                errors.append(f"{loc}: invalid date '{date_val}' (expected YYYY-MM)")

            if not isinstance(item.get("year"), int):
                errors.append(f"{loc}: 'year' must be an integer")

            if valid_subsections:
                sub = item.get("subsection")
                if sub not in valid_subsections:
                    errors.append(
                        f"{loc}: invalid subsection '{sub}' (valid: {sorted(valid_subsections)})"
                    )

            if section.get("layout") == "platform":
                for pfield in ("scale", "environment"):
                    if not item.get(pfield):
                        errors.append(f"{loc}: platform entry missing '{pfield}'")

            for domain in item.get("domains", []):
                if domain not in valid_domains:
                    errors.append(f"{loc}: unknown domain '{domain}'")

            for url_field in ["paper", *OPTIONAL_URLS]:
                val = item.get(url_field)
                if val and not URL_RE.match(str(val)):
                    errors.append(f"{loc}: invalid URL in '{url_field}': {val}")

            gh_repo = item.get("github_repo")
            if gh_repo and not GITHUB_SLUG_RE.match(str(gh_repo)):
                errors.append(f"{loc}: invalid github_repo slug '{gh_repo}'")

    if errors:
        print(f"Validation FAILED with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validation PASSED: {total_entries} entries across {len(taxonomy['sections'])} sections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
