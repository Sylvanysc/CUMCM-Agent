#!/usr/bin/env python3
"""Create an isolated CUMCM case from projects/_template."""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def create_case(case_id: str, title: str = "", root: Path = ROOT) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", case_id):
        raise ValueError("case-id must use lowercase letters, digits, and hyphens (max 64 characters)")
    template = root / "projects" / "_template"
    destination = root / "projects" / case_id
    if destination.exists():
        raise FileExistsError(f"case already exists: {destination}")
    shutil.copytree(template, destination)
    status_path = destination / "STATUS.yaml"
    status = status_path.read_text(encoding="utf-8")
    status = status.replace("case_id: TEMPLATE", f"case_id: {case_id}")
    escaped_title = title.replace("\\", "\\\\").replace('"', '\\"')
    status = status.replace('title: ""', f'title: "{escaped_title}"')
    created = datetime.now(timezone.utc).isoformat(timespec="seconds")
    status = status.replace("created_at: null", f'created_at: "{created}"')
    status_path.write_text(status, encoding="utf-8")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("case_id", help="Lowercase letters, digits, and hyphens")
    parser.add_argument("--title", default="")
    args = parser.parse_args()
    try:
        destination = create_case(args.case_id, args.title)
    except (ValueError, FileExistsError) as error:
        parser.error(str(error))
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
