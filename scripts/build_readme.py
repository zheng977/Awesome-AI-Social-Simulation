#!/usr/bin/env python3
"""Generate README.md (navigation hub) and docs/*.md (per-category pages) from data/*.yaml."""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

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
ASSETS_DIR = ROOT / "assets"
DOCS_DIR = ROOT / "docs"
README_PATH = ROOT / "README.md"


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def escape_pipe(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def badge_escape(text: str) -> str:
    return quote(text.replace("-", "--").replace("_", "__"), safe="'")


def venue_badge(venue: str, year: int) -> str:
    v_lower = venue.lower()
    if "nature" in v_lower or "science" in v_lower:
        color = "8A2BE2"
    elif "open-source" in v_lower:
        color = "0e8a16"
    elif "arxiv" in v_lower:
        color = "b31b1b"
    elif year >= 2026:
        color = "2ea44f"
    elif year == 2025:
        color = "1f883d"
    elif year == 2024:
        color = "0969da"
    else:
        color = "57606a"
    label = badge_escape(venue)
    return f"![{venue}](https://img.shields.io/badge/{label}-{color}?style=flat-square)"


def stars_badge(github_repo: str) -> str:
    return (
        f"[![Stars](https://img.shields.io/github/stars/{github_repo}"
        f"?style=social)](https://github.com/{github_repo})"
    )


def format_resources(item: dict) -> str:
    links: list[str] = []
    if item.get("paper"):
        links.append(f"[Paper]({item['paper']})")
    if item.get("code"):
        links.append(f"[Code]({item['code']})")
    if item.get("model"):
        links.append(f"[Model]({item['model']})")
    if item.get("data"):
        links.append(f"[Data]({item['data']})")
    if item.get("project"):
        links.append(f"[Project]({item['project']})")
    return " · ".join(links) if links else "-"


def format_labels_bullets(item: dict, big_labels: dict[str, str], link_docs: bool = True) -> str:
    seen: list[tuple[str, str]] = []
    seen_ids: set[str] = set()
    for c in item["categories"]:
        big_id = c.split("/", 1)[0]
        if big_id not in seen_ids:
            seen_ids.add(big_id)
            seen.append((big_id, big_labels[big_id]))
    if link_docs:
        return "<br/>".join(f"• [{lbl}]({bid}.md)" for bid, lbl in seen)
    return "<br/>".join(f"• {lbl}" for _, lbl in seen)


def format_labels_inline(item: dict, big_labels: dict[str, str]) -> str:
    seen: list[tuple[str, str]] = []
    seen_ids: set[str] = set()
    for c in item["categories"]:
        big_id = c.split("/", 1)[0]
        if big_id not in seen_ids:
            seen_ids.add(big_id)
            seen.append((big_id, big_labels[big_id]))
    return " ".join(f"[`{lbl}`](docs/{bid}.md)" for bid, lbl in seen)


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda x: (x["date"], x["title"].lower()), reverse=True)


def format_contributions(item: dict) -> str:
    pts = item.get("contributions") or []
    if pts:
        return "<br/>".join(f"{i}. {escape_pipe(p)}" for i, p in enumerate(pts, start=1))
    return escape_pipe(item.get("takeaway", ""))


def render_standard_table(entries: list[dict], big_labels: dict[str, str]) -> list[str]:
    lines = [
        "| Paper / Project | Key Contributions | Categories | Date | Resources |",
        "| :--- | :--- | :--- | :---: | :---: |",
    ]
    for item in sort_entries(entries):
        badges = [venue_badge(item["venue"], int(item["year"]))]
        if item.get("github_repo"):
            badges.append(stars_badge(item["github_repo"]))
        badge_line = " ".join(badges)
        primary_url = item.get("paper") or item.get("code") or item.get("project")
        aff = escape_pipe(item.get("affiliation", ""))
        aff_part = f"<br/><sub>{aff}</sub>" if aff else ""
        title_cell = (
            f"{badge_line}<br/>"
            f"**[{escape_pipe(item['title'])}]({primary_url})**"
            f"{aff_part}"
        )
        contrib_cell = format_contributions(item)
        labels_cell = format_labels_bullets(item, big_labels, link_docs=True)
        date_cell = f"`{item['date']}`"
        res_cell = format_resources(item)
        lines.append(f"| {title_cell} | {contrib_cell} | {labels_cell} | {date_cell} | {res_cell} |")
    return lines


def render_infra_table(entries: list[dict], big_labels: dict[str, str]) -> list[str]:
    lines = [
        "| Platform & Venue | Key Contributions | Scale & Categories | Date | Resources |",
        "| :--- | :--- | :--- | :---: | :---: |",
    ]
    for item in sort_entries(entries):
        badges = [venue_badge(item["venue"], int(item["year"]))]
        if item.get("github_repo"):
            badges.append(stars_badge(item["github_repo"]))
        badge_line = " ".join(badges)
        primary_url = item.get("code") or item.get("paper") or item.get("project")
        aff = escape_pipe(item.get("affiliation", ""))
        aff_part = f"<br/><sub>{aff}</sub>" if aff else ""
        title_cell = (
            f"{badge_line}<br/>"
            f"**[{escape_pipe(item['title'])}]({primary_url})**"
            f"{aff_part}"
        )
        contrib_cell = format_contributions(item)
        labels_str = format_labels_bullets(item, big_labels, link_docs=True)
        if item.get("scale") and item.get("environment"):
            scale_cell = f"**{escape_pipe(item['scale'])}**<br/><sub>{escape_pipe(item['environment'])}</sub><br/>{labels_str}"
        else:
            scale_cell = labels_str
        date_cell = f"`{item['date']}`"
        res_cell = format_resources(item)
        lines.append(f"| {title_cell} | {contrib_cell} | {scale_cell} | {date_cell} | {res_cell} |")
    return lines


def build_category_page(
    cat: dict,
    categories: list[dict],
    by_sub: dict[str, list[dict]],
    by_big_ids: dict[str, set[str]],
    big_labels: dict[str, str],
) -> str:
    # Top navigation bar across all category pages
    nav_links = []
    for c in categories:
        if c["id"] == cat["id"]:
            nav_links.append(f"**{c['label']}**")
        else:
            nav_links.append(f"[{c['label']}]({c['id']}.md)")
    nav_bar = "[← Home](../README.md) &nbsp;|&nbsp; " + " · ".join(nav_links)

    total_count = len(by_big_ids[cat["id"]])
    out: list[str] = [
        nav_bar,
        "",
        f"# {cat['label']}: {cat['title']} ({total_count})",
        "",
        cat["description"],
        "",
        "**Key Challenges**",
    ]
    for ch in cat.get("challenges", []):
        out.append(f"- {ch}")
    out.append("")

    fig_path = ASSETS_DIR / f"taxonomy_{cat['id']}.jpg"
    if fig_path.exists():
        out.append(f"![{cat['label']} Taxonomy](../assets/taxonomy_{cat['id']}.jpg)")
        out.append("")

    # Subcategory quick jump
    out.append("## Subcategories")
    out.append("")
    for sub in cat["subcategories"]:
        key = f"{cat['id']}/{sub['id']}"
        cnt = len(by_sub[key])
        if cnt:
            out.append(f"- [{sub['title']}](#{sub['id']}) ({cnt})")
    out.append("")

    for sub in cat["subcategories"]:
        key = f"{cat['id']}/{sub['id']}"
        entries = by_sub[key]
        if not entries:
            continue
        out.extend(
            [
                "---",
                "",
                f'<a id="{sub["id"]}"></a>',
                f"## {sub['title']} ({len(entries)})",
                "",
            ]
        )
        if cat["id"] == "infra":
            out.extend(render_infra_table(entries, big_labels))
        else:
            out.extend(render_standard_table(entries, big_labels))
        out.append("")

    out.extend(["---", "", nav_bar, ""])
    return "\n".join(out)


def build_all() -> dict[Path, str]:
    taxonomy = load_yaml(DATA_DIR / "taxonomy.yaml")
    repo = taxonomy["repo"]
    categories = taxonomy["categories"]
    papers = load_yaml(DATA_DIR / "papers.yaml") or []

    big_labels = {cat["id"]: cat["label"] for cat in categories}

    by_sub: dict[str, list[dict]] = defaultdict(list)
    by_big_ids: dict[str, set[str]] = defaultdict(set)
    by_year: dict[int, list[dict]] = defaultdict(list)

    for p in papers:
        by_year[int(p["year"])].append(p)
        for c in p["categories"]:
            big_id = c.split("/", 1)[0]
            by_big_ids[big_id].add(p["id"])
            by_sub[c].append(p)

    # 1. Build main README.md as a clean navigation hub
    out: list[str] = [
        f"# {repo['title']} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        f"{repo['subtitle']} ({len(papers)} unique works.)",
        "",
        "Each paper is tagged with 1–3 contribution categories (`Training`, `Infra`, `Dataset`, `Evaluation`, `Domain`, `Failure`, `Survey`) based on its original paper and organized into independent category pages below.",
        "",
        "## Category Directory",
        "",
        "| # | Category | Subcategories | Works | Full List |",
        "| :---: | :--- | :--- | :---: | :---: |",
    ]

    for idx, cat in enumerate(categories, start=1):
        count = len(by_big_ids[cat["id"]])
        sub_links = " · ".join(
            f"[{sub['title']}](docs/{cat['id']}.md#{sub['id']})"
            for sub in cat["subcategories"]
            if by_sub[f"{cat['id']}/{sub['id']}"]
        )
        out.append(
            f"| {idx} | **[{cat['label']}](#cat-{cat['id']})**<br/><sub>{escape_pipe(cat['title'])}</sub> | "
            f"{sub_links} | `{count}` | **[Browse →](docs/{cat['id']}.md)** |"
        )
    out.append("")

    # Chronological Index (collapsible, right under directory)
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
            tags = format_labels_inline(it, big_labels)
            out.append(f"- `{it['date']}` [{it['title']}]({link}) ({it['venue']}) {tags}")
        out.append("")
    out.extend(["</details>", ""])

    # Visual Overview Cards for all 7 Categories (linking into docs/<id>.md)
    for idx, cat in enumerate(categories, start=1):
        count = len(by_big_ids[cat["id"]])
        out.extend(
            [
                "---",
                "",
                f'<a id="cat-{cat["id"]}"></a>',
                f"## {idx}. {cat['label']}: {cat['title']} ({count})",
                "",
                cat["description"],
                "",
                "**Key Challenges**",
            ]
        )
        for ch in cat.get("challenges", []):
            out.append(f"- {ch}")
        out.append("")

        fig_path = ASSETS_DIR / f"taxonomy_{cat['id']}.jpg"
        if fig_path.exists():
            out.append(f"[![{cat['label']} Taxonomy](assets/taxonomy_{cat['id']}.jpg)](docs/{cat['id']}.md)")
            out.append("")

        sub_items = [
            f"[{sub['title']}](docs/{cat['id']}.md#{sub['id']}) ({len(by_sub[cat['id'] + '/' + sub['id']])})"
            for sub in cat["subcategories"]
            if by_sub[f"{cat['id']}/{sub['id']}"]
        ]
        out.append(f"**Full Table ({count} works)**: **[Open `docs/{cat['id']}.md` →](docs/{cat['id']}.md)**")
        out.append("")
        out.append("Subcategories: " + " · ".join(sub_items))
        out.append("")

    outputs: dict[Path, str] = {README_PATH: "\n".join(out)}

    # 2. Build independent docs/<id>.md pages
    for cat in categories:
        doc_path = DOCS_DIR / f"{cat['id']}.md"
        outputs[doc_path] = build_category_page(cat, categories, by_sub, by_big_ids, big_labels)

    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Build README.md and docs/*.md from data/papers.yaml")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit with non-zero status if README.md or any docs/*.md file is out of date.",
    )
    args = parser.parse_args()

    outputs = build_all()
    if args.check:
        stale = [
            p for p, content in outputs.items()
            if not p.exists() or p.read_text(encoding="utf-8") != content
        ]
        if stale:
            print(
                f"ERROR: Out of date files: {', '.join(str(p.relative_to(ROOT)) for p in stale)}. "
                "Run `python3 scripts/build_readme.py`.",
                file=sys.stderr,
            )
            return 1
        print(f"OK: README.md and {len(outputs) - 1} docs/*.md pages are up to date.")
        return 0

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    print(f"Generated README.md and {len(outputs) - 1} category pages in {DOCS_DIR}/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
