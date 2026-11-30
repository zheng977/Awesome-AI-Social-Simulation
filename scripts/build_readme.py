#!/usr/bin/env python3
"""Generate README.md deterministically from data/*.yaml."""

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


def format_domain_tags(item: dict) -> str:
    domains = [d for d in item.get("domains", []) if d != "General"]
    domain_str = " ".join(f"`{d}`" for d in domains) if domains else "`General`"
    tags = item.get("tags", [])[:2]
    tag_str = " · ".join(escape_pipe(t) for t in tags)
    return f"{domain_str}<br/><sub>{tag_str}</sub>" if tag_str else domain_str


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda x: (x["date"], x["title"].lower()), reverse=True)


def render_standard_table(entries: list[dict]) -> list[str]:
    lines = [
        "| Paper / Project | Core Takeaway | Domain & Focus | Date | Resources |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for item in sort_entries(entries):
        badges = [venue_badge(item["venue"], int(item["year"]))]
        if item.get("github_repo"):
            badges.append(stars_badge(item["github_repo"]))
        badge_line = " ".join(badges)
        primary_url = item.get("paper") or item.get("code") or item.get("project")
        title_cell = (
            f"{badge_line}<br/>"
            f"**[{escape_pipe(item['title'])}]({primary_url})**<br/>"
            f"<sub>{escape_pipe(item['authors'])}</sub>"
        )
        takeaway_cell = escape_pipe(item["takeaway"])
        tags_cell = format_domain_tags(item)
        date_cell = f"`{item['date']}`"
        res_cell = format_resources(item)
        lines.append(f"| {title_cell} | {takeaway_cell} | {tags_cell} | {date_cell} | {res_cell} |")
    return lines


def render_platform_table(entries: list[dict]) -> list[str]:
    lines = [
        "| Platform & Venue | Core Capabilities | Scale & Environment | Date | Resources |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for item in sort_entries(entries):
        badges = [venue_badge(item["venue"], int(item["year"]))]
        if item.get("github_repo"):
            badges.append(stars_badge(item["github_repo"]))
        badge_line = " ".join(badges)
        primary_url = item.get("code") or item.get("paper") or item.get("project")
        title_cell = (
            f"{badge_line}<br/>"
            f"**[{escape_pipe(item['title'])}]({primary_url})**<br/>"
            f"<sub>{escape_pipe(item['authors'])}</sub>"
        )
        takeaway_cell = escape_pipe(item["takeaway"])
        scale_cell = f"**{escape_pipe(item['scale'])}**<br/><sub>{escape_pipe(item['environment'])}</sub>"
        date_cell = f"`{item['date']}`"
        res_cell = format_resources(item)
        lines.append(f"| {title_cell} | {takeaway_cell} | {scale_cell} | {date_cell} | {res_cell} |")
    return lines


def build_readme() -> str:
    taxonomy = load_yaml(DATA_DIR / "taxonomy.yaml")
    repo = taxonomy["repo"]
    sections = taxonomy["sections"]

    section_entries: dict[str, list[dict]] = {}
    all_entries: list[tuple[dict, dict]] = []

    for sec in sections:
        entries = load_yaml(DATA_DIR / sec["file"]) or []
        section_entries[sec["id"]] = entries
        for item in entries:
            all_entries.append((sec, item))

    total_count = len(all_entries)
    out: list[str] = []

    # Header
    out.extend(
        [
            "<!-- AUTO-GENERATED FILE: Edit data/*.yaml and run `python3 scripts/build_readme.py` -->",
            '<div align="center">',
            f"  <h1>{repo['title']}</h1>",
            f"  <p><strong>{repo['subtitle']}</strong></p>",
            "  <p>",
            '    <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"/></a>',
            f'    <img src="https://img.shields.io/badge/Curated%20Works-{total_count}-2ea44f?style=flat-square" alt="Curated Works"/>',
            '    <img src="https://img.shields.io/badge/Focus-Human--Like%20%26%20Multi--Agent%20Simulation-0969da?style=flat-square" alt="Focus"/>',
            '    <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome"/></a>',
            "  </p>",
            "</div>",
            "",
            "---",
            "",
            "## Scope & Curation Standards",
            "",
            "This repository tracks **high-signal, rigorously grounded works** across the full stack of **AI Social Simulation**:",
            "- **Human-Like Foundation Models & Training**: Open behavioral foundation models, midtraining corpora, behavioral RL, and persona grounding methods that move beyond assistant-style prompting.",
            "- **Multi-Agent Simulation Platforms**: High-engineering-quality open-source engines and sandboxes spanning small-group social experiments to society-scale populations.",
            "- **Social Science Domains**: Empirical applications across **Sociology**, **Economics**, **Psychology**, **Political Science & Law**, and **Education, Healthcare & User Behavior**.",
            "- **Evaluation & Reliability Diagnostics**: Benchmarks for individual realism, population distributional alignment, social intelligence, emergent dynamics, and critical failure-mode audits.",
            "",
            "> **Quality over Quantity**: Every entry satisfies at least one of: (1) validated against real human data, behavioral experiments, or established social science phenomena; (2) reproducible open-source models, corpora, or simulation engines; or (3) landmark methodological breakthroughs or failure-mode diagnostics.",
            "",
        ]
    )

    # Table of Contents
    out.extend(["## Table of Contents", ""])
    for idx, sec in enumerate(sections, start=1):
        heading = f"{idx}. {sec['title']}"
        anchor = f"sec-{sec['id']}"
        count = len(section_entries[sec["id"]])
        out.append(f"- [{sec['emoji']} {heading}](#{anchor}) ({count})")
        for sub in sec.get("subsections", []):
            sub_count = sum(1 for x in section_entries[sec["id"]] if x.get("subsection") == sub["id"])
            sub_anchor = f"sec-{sec['id']}-{sub['id']}"
            out.append(f"  - [{sub['title']}](#{sub_anchor}) ({sub_count})")
    out.append("- [🗂️ Quick Index by Social Science Discipline & Year](#sec-cross-index)")
    out.append("- [🤝 Contributing & Maintenance](#sec-contributing)")
    out.append("")

    # Main sections
    for idx, sec in enumerate(sections, start=1):
        heading = f"{sec['emoji']} {idx}. {sec['title']}"
        out.extend(["---", "", f'<a id="sec-{sec["id"]}"></a>', f"## {heading}", "", sec["description"], ""])
        entries = section_entries[sec["id"]]
        subsections = sec.get("subsections", [])

        if subsections:
            for sub in subsections:
                sub_entries = [x for x in entries if x.get("subsection") == sub["id"]]
                if not sub_entries:
                    continue
                out.extend([f'<a id="sec-{sec["id"]}-{sub["id"]}"></a>', f"### {sub['title']}", ""])
                if sec["layout"] == "platform":
                    out.extend(render_platform_table(sub_entries))
                else:
                    out.extend(render_standard_table(sub_entries))
                out.append("")
        else:
            if sec["layout"] == "platform":
                out.extend(render_platform_table(entries))
            else:
                out.extend(render_standard_table(entries))
            out.append("")

    # Cross-index by Social Science Domain & Year
    out.extend(
        [
            "---",
            "",
            '<a id="sec-cross-index"></a>',
            "## 🗂️ Quick Index by Social Science Discipline & Year",
            "",
            "Use the collapsible indexes below to browse all curated works across sections by discipline or publication year.",
            "",
        ]
    )

    by_domain: dict[str, list[dict]] = defaultdict(list)
    by_year: dict[int, list[dict]] = defaultdict(list)
    for _, item in all_entries:
        for dom in item["domains"]:
            by_domain[dom].append(item)
        by_year[int(item["year"])].append(item)

    out.append("<details>")
    out.append("<summary><strong>Browse by Social Science Discipline</strong></summary>")
    out.append("")
    for dom in taxonomy["social_science_domains"]:
        items = sort_entries(by_domain[dom])
        if not items:
            continue
        out.append(f"#### {dom} ({len(items)})")
        for it in items:
            link = it.get("paper") or it.get("code") or it.get("project")
            out.append(f"- `{it['date']}` **[{it['title']}]({link})** — {it['venue']}")
        out.append("")
    out.append("</details>")
    out.append("")

    out.append("<details>")
    out.append("<summary><strong>Browse by Year</strong></summary>")
    out.append("")
    for yr in sorted(by_year.keys(), reverse=True):
        items = sort_entries(by_year[yr])
        out.append(f"#### {yr} ({len(items)})")
        for it in items:
            link = it.get("paper") or it.get("code") or it.get("project")
            out.append(f"- `{it['date']}` **[{it['title']}]({link})** — {it['venue']}")
        out.append("")
    out.append("</details>")
    out.append("")

    # Contributing & Maintenance
    out.extend(
        [
            "---",
            "",
            '<a id="sec-contributing"></a>',
            "## 🤝 Contributing & Maintenance",
            "",
            "This list is **data-driven**: do not hand-edit the tables in `README.md`.",
            "",
            "1. Add or update an entry in the appropriate `data/*.yaml` file (see [CONTRIBUTING.md](CONTRIBUTING.md) for the schema and quality bar).",
            "2. Run the validator and README generator:",
            "   ```bash",
            "   python3 scripts/validate.py",
            "   python3 scripts/build_readme.py",
            "   ```",
            "3. Open a Pull Request!",
            "",
        ]
    )

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build README.md from data/*.yaml")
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
