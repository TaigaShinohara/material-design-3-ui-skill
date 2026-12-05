#!/usr/bin/env python3
"""Regenerate skill-files.sha256 from skill-files.txt (run after editing any package file)."""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def package_files() -> list[str]:
    return [
        line.strip()
        for line in (ROOT / "skill-files.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def render() -> str:
    lines = []
    for rel in package_files():
        digest = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        lines.append(f"{digest}  {rel}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    (ROOT / "skill-files.sha256").write_text(render(), encoding="utf-8", newline="\n")
    print(f"Wrote skill-files.sha256 ({len(package_files())} files)")
