#!/usr/bin/env python3
"""Generate docs/SKILLS.md from SKILL.md frontmatter metadata."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKILLS_DIR = ROOT / "plugins" / "cumcm" / "skills"
OUTPUT = ROOT / "docs" / "SKILLS.md"
FIELDS = ("name", "category", "status", "version", "workflow-stage")


def read_metadata(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"Missing YAML frontmatter: {path}")
    values: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.endswith(":") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        if key.strip() in FIELDS:
            values[key.strip()] = value.strip().strip('"\'')
    missing = [field for field in FIELDS if not values.get(field)]
    if missing:
        raise ValueError(f"Missing {', '.join(missing)} in {path}")
    return values


def render(rows: list[dict[str, str]]) -> str:
    lines = [
        "# Skill Registry", "",
        "Generated from `plugins/cumcm/skills/*/SKILL.md` by `build-skill-index.py`; do not edit the table manually.", "",
        "| Skill | Category | Status | Version | Workflow Stage |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in sorted(rows, key=lambda item: item["name"]):
        lines.append(f'| `{row["name"]}` | {row["category"]} | {row["status"]} | {row["version"]} | {row["workflow-stage"]} |')
    lines.extend(["", "## Lifecycle", "", "`Experimental` changes are hypotheses. `Candidate` changes have passed regression and held-out evaluation. `Stable` changes also require human review and a versioned release. The current entries are Alpha scaffolds and are not yet promoted to Stable.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if the registry is stale")
    args = parser.parse_args()
    content = render([read_metadata(path) for path in SKILLS_DIR.glob("*/SKILL.md")])
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            print(f"Registry is stale: {OUTPUT}")
            return 1
        return 0
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"Wrote registry to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
