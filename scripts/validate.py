#!/usr/bin/env python3
"""Validate data/papers.yaml against data/taxonomy.yaml."""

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

REQUIRED_FIELDS = ["id", "title", "affiliation", "venue", "year", "date", "categories", "contributions"]
OPTIONAL_URLS = ["paper", "code", "project", "model", "data"]


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def main() -> int:
    taxonomy_path = DATA_DIR / "taxonomy.yaml"
    papers_path = DATA_DIR / "papers.yaml"
    if not taxonomy_path.exists() or not papers_path.exists():
        print("ERROR: Missing data/taxonomy.yaml or data/papers.yaml", file=sys.stderr)
        return 1

    taxonomy = load_yaml(taxonomy_path)
    valid_cats: set[str] = set()
    for cat in taxonomy["categories"]:
        for sub in cat["subcategories"]:
            valid_cats.add(f"{cat['id']}/{sub['id']}")

    entries = load_yaml(papers_path) or []
    errors: list[str] = []
    seen_ids: set[str] = set()

    for idx, item in enumerate(entries, start=1):
        loc = f"papers.yaml[#{idx} id={item.get('id', '?')}]"

        for field in REQUIRED_FIELDS:
            if field not in item or item[field] in (None, "", []):
                errors.append(f"{loc}: missing required field '{field}'")

        if not (item.get("paper") or item.get("code") or item.get("project")):
            errors.append(f"{loc}: entry needs at least one of paper/code/project")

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

        cats = item.get("categories", [])
        if not isinstance(cats, list) or not (1 <= len(cats) <= 3):
            errors.append(f"{loc}: 'categories' must be a list of 1 to 3 valid category paths")
        else:
            if len(cats) != len(set(cats)):
                errors.append(f"{loc}: duplicate entries in 'categories'")
            for c in cats:
                if c not in valid_cats:
                    errors.append(f"{loc}: unknown category '{c}'")

        for url_field in OPTIONAL_URLS:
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

    print(f"Validation PASSED: {len(entries)} papers across {len(taxonomy['categories'])} categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
