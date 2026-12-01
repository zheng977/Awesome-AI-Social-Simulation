#!/usr/bin/env python3
"""Generate README.md deterministically from data/taxonomy.yaml and data/papers.yaml."""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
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
README_PATH = ROOT / "README.md"


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda x: (x["date"], x["title"].lower()), reverse=True)


def format_resources(item: dict, primary_url: str) -> str:
    links: list[str] = []
    if item.get("paper") and item["paper"] != primary_url:
        links.append(f"[Paper]({item['paper']})")
    if item.get("code") and item["code"] != primary_url:
        links.append(f"[Code]({item['code']})")
    if item.get("model"):
        links.append(f"[Model]({item['model']})")
    if item.get("data"):
        links.append(f"[Data]({item['data']})")
    if item.get("project") and item["project"] != primary_url:
        links.append(f"[Project]({item['project']})")
    return " · ".join(links)


def format_entry(item: dict, big_labels: dict[str, str]) -> str:
    primary_url = item.get("paper") or item.get("code") or item.get("project")
    # Deduplicated big-category labels in order
    seen: list[str] = []
    for c in item["categories"]:
        big_id = c.split("/", 1)[0]
        lbl = big_labels[big_id]
        if lbl not in seen:
            seen.append(lbl)
    label_str = " ".join(f"`{lbl}`" for lbl in seen)

    meta_parts = [f"*{item['venue']}, {item['date']}*", label_str]
    res_str = format_resources(item, primary_url)
    if res_str:
        meta_parts.append(res_str)

    header = f"- **[{item['title']}]({primary_url})** · " + " · ".join(meta_parts)

    extra = []
    if item.get("scale") and item.get("environment"):
        extra.append(f"*{item['scale']} / {item['environment']}*")
    authors = item["authors"].rstrip(".")
    detail = f"{authors}. {item['takeaway']}"
    if extra:
        detail = f"{extra[0]} — {detail}"
    return f"{header}\n  <br/><sub>{detail}</sub>"


def build_readme() -> str:
    taxonomy = load_yaml(DATA_DIR / "taxonomy.yaml")
    repo = taxonomy["repo"]
    categories = taxonomy["categories"]
    papers = load_yaml(DATA_DIR / "papers.yaml") or []

    big_labels = {cat["id"]: cat["label"] for cat in categories}

    # Index papers into every category/subcategory they belong to
    by_sub: dict[str, list[dict]] = defaultdict(list)
    by_big_ids: dict[str, set[str]] = defaultdict(set)
    by_year: dict[int, list[dict]] = defaultdict(list)

    for p in papers:
        by_year[int(p["year"])].append(p)
        for c in p["categories"]:
            big_id = c.split("/", 1)[0]
            by_big_ids[big_id].add(p["id"])
            by_sub[c].append(p)

    out: list[str] = []

    # Header
    out.extend(
        [
            f"# {repo['title']} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
            "",
            f"{repo['subtitle']} ({len(papers)} unique works.)",
            "",
            "Each paper is tagged with 1–3 contribution categories (`Survey`, `Training`, `Infra`, `Dataset`, `Evaluation`, `Domain`, `Failure`) based on its original abstract and indexed independently under every category it contributes to.",
            "",
        ]
    )

    # Table of Contents
    out.extend(["## Contents", ""])
    for idx, cat in enumerate(categories, start=1):
        count = len(by_big_ids[cat["id"]])
        out.append(f"- [{idx}. {cat['label']}: {cat['title']}](#cat-{cat['id']}) ({count})")
        for sub in cat["subcategories"]:
            key = f"{cat['id']}/{sub['id']}"
            sub_count = len(by_sub[key])
            out.append(f"  - [{sub['title']}](#cat-{cat['id']}-{sub['id']}) ({sub_count})")
    out.append(f"- [Chronological Index](#sec-by-year) ({len(papers)})")
    out.append("")

    # Independent Category Indexes
    for idx, cat in enumerate(categories, start=1):
        out.extend(
            [
                "---",
                "",
                f'<a id="cat-{cat["id"]}"></a>',
                f"## {idx}. {cat['label']}: {cat['title']}",
                "",
                cat["description"],
                "",
                "**Key Challenges**",
            ]
        )
        for ch in cat.get("challenges", []):
            out.append(f"- {ch}")
        out.append("")

        for sub in cat["subcategories"]:
            key = f"{cat['id']}/{sub['id']}"
            entries = sort_entries(by_sub[key])
            if not entries:
                continue
            out.extend(
                [
                    f'<a id="cat-{cat["id"]}-{sub["id"]}"></a>',
                    f"### {sub['title']} ({len(entries)})",
                    "",
                ]
            )
            for item in entries:
                out.append(format_entry(item, big_labels))
            out.append("")

    # Chronological Index (collapsible)
    out.extend(
        [
            "---",
            "",
            '<a id="sec-by-year"></a>',
            "## Chronological Index",
            "",
            "<details>",
            f"<summary>Browse all {len(papers)} unique papers by year</summary>",
            "",
        ]
    )
    for yr in sorted(by_year.keys(), reverse=True):
        entries = sort_entries(by_year[yr])
        out.append(f"#### {yr} ({len(entries)})")
        for it in entries:
            link = it.get("paper") or it.get("code") or it.get("project")
            seen = []
            for c in it["categories"]:
                lbl = big_labels[c.split("/", 1)[0]]
                if lbl not in seen:
                    seen.append(lbl)
            tags = " ".join(f"`{lbl}`" for lbl in seen)
            out.append(f"- `{it['date']}` [{it['title']}]({link}) ({it['venue']}) {tags}")
        out.append("")
    out.extend(["</details>", ""])

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build README.md from data/papers.yaml")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit with non-zero status if README.md is out of date.",
    )
    args = parser.parse_args()

    rendered = build_readme()
    if args.check:
        if not README_PATH.exists() or README_PATH.read_text(encoding="utf-8") != rendered:
            print(
                "ERROR: README.md is out of date. Run `python3 scripts/build_readme.py`.",
                file=sys.stderr,
            )
            return 1
        print("OK: README.md is up to date.")
        return 0

    README_PATH.write_text(rendered, encoding="utf-8")
    print(f"Generated {README_PATH} successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
