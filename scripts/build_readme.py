#!/usr/bin/env python3
"""Render catalog.json into the generated sections of README.md.

Usage:
  python scripts/build_readme.py                  rewrite README.md in place
  python scripts/build_readme.py --check          exit 1 if README.md is out of date (CI gate)
  python scripts/build_readme.py --verify-remote  check that every listed repo exists on GitHub

Standard library only, Python 3.9+.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
README = ROOT / "README.md"

MARKERS = {
    "COUNTS": ("<!-- COUNTS:START -->", "<!-- COUNTS:END -->"),
    "STAGES": ("<!-- STAGES:START -->", "<!-- STAGES:END -->"),
    "CATALOG": ("<!-- CATALOG:START -->", "<!-- CATALOG:END -->"),
}


class CatalogError(ValueError):
    pass


def load_catalog(path: Path = CATALOG) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    validate(data)
    return data


def validate(data: dict) -> None:
    projects = {p["id"] for p in data["projects"]}
    stages = set(data["stages"])
    seen = set()
    for tool in data["tools"]:
        name = tool["name"]
        if name in seen:
            raise CatalogError(f"duplicate tool: {name}")
        seen.add(name)
        if tool["project"] not in projects:
            raise CatalogError(f"{name}: unknown project {tool['project']!r}")
        if tool["stage"] not in stages:
            raise CatalogError(f"{name}: unknown stage {tool['stage']!r}")
        if not tool.get("summary", "").strip():
            raise CatalogError(f"{name}: empty summary")


def short_title(project: dict) -> str:
    return project["title"].split(" (")[0]


def repo_url(owner: str, name: str) -> str:
    return f"https://github.com/{owner}/{name}"


def render_counts(data: dict) -> str:
    parts = []
    for p in data["projects"]:
        n = sum(1 for t in data["tools"] if t["project"] == p["id"])
        parts.append(f"**{n}** {short_title(p)}")
    return (
        f"**{len(data['tools'])} open-source tools** across {len(data['projects'])} AAIF projects: "
        + " · ".join(parts)
        + "\n"
    )


def render_stages(data: dict) -> str:
    projects = data["projects"]
    out = [
        "| Stage | " + " | ".join(short_title(p) for p in projects) + " |",
        "|---|" + "---|" * len(projects),
    ]
    for stage in data["stages"]:
        row = [f"**{stage}**"]
        for p in projects:
            names = sorted(
                t["name"] for t in data["tools"] if t["project"] == p["id"] and t["stage"] == stage
            )
            row.append("<br>".join(f"`{n}`" for n in names) if names else " ")
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out) + "\n"


def render_catalog(data: dict) -> str:
    owner = data["owner"]
    order = {s: i for i, s in enumerate(data["stages"])}
    out = []
    for p in data["projects"]:
        tools = sorted(
            (t for t in data["tools"] if t["project"] == p["id"]),
            key=lambda t: (order[t["stage"]], t["name"]),
        )
        out.append(f"### {p['title']} ({len(tools)})\n")
        out.append(f"{p['blurb']}\n")
        out.append("| Tool | Stage | What it does | Activity |")
        out.append("|---|---|---|---|")
        for t in tools:
            badge = (
                f"![last commit](https://img.shields.io/github/last-commit/{owner}/{t['name']}?label=)"
            )
            out.append(
                f"| [`{t['name']}`]({repo_url(owner, t['name'])}) | {t['stage']} | {t['summary']} | {badge} |"
            )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def splice(text: str, key: str, body: str) -> str:
    start, end = MARKERS[key]
    i, j = text.find(start), text.find(end)
    if i == -1 or j == -1 or j < i:
        raise CatalogError(f"README is missing markers for {key}")
    return text[: i + len(start)] + "\n" + body + text[j:]


def build(readme_text: str, data: dict) -> str:
    text = splice(readme_text, "COUNTS", render_counts(data))
    text = splice(text, "STAGES", render_stages(data))
    text = splice(text, "CATALOG", render_catalog(data))
    return text


def verify_remote(data: dict, timeout: float = 10.0) -> list:
    missing = []
    for t in data["tools"]:
        url = repo_url(data["owner"], t["name"])
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "aaif-agentic-toolkit"})
        try:
            with urllib.request.urlopen(req, timeout=timeout):
                pass
        except urllib.error.HTTPError as e:
            if e.code == 404:
                missing.append(url)
        except urllib.error.URLError:
            missing.append(url + " (unreachable)")
    return missing


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    ap.add_argument("--verify-remote", action="store_true", help="check every repo exists on GitHub")
    args = ap.parse_args(argv)

    data = load_catalog()
    if args.verify_remote:
        missing = verify_remote(data)
        for m in missing:
            print(f"MISSING  {m}")
        print(f"{len(data['tools']) - len(missing)}/{len(data['tools'])} repositories found")
        return 1 if missing else 0

    current = README.read_text(encoding="utf-8")
    updated = build(current, data)
    if args.check:
        if updated != current:
            print("README.md is out of date. Run: python scripts/build_readme.py")
            return 1
        print("README.md is up to date")
        return 0
    README.write_text(updated, encoding="utf-8")
    print(f"README.md rendered ({len(data['tools'])} tools)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
