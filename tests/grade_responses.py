#!/usr/bin/env python3
"""Grade saved agent responses against the checks embedded in tests/cases/*.md.

Usage:
  python tests/grade_responses.py RESPONSES_DIR            # one run
  python tests/grade_responses.py WITH_DIR --baseline WITHOUT_DIR
  python tests/grade_responses.py DIR --expect pass|fail   # used by the fixture self-test

RESPONSES_DIR holds one file per case, named like the case (e.g. 01-settings-screen.md).
Exit code is 0 when every graded case passes (or, with --expect fail, when every case fails).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CASES = Path(__file__).resolve().parent / "cases"


def load_checks(case: Path) -> dict:
    m = re.search(r"```json\n(.*?)\n```", case.read_text(encoding="utf-8"), re.S)
    if not m:
        raise ValueError(f"{case.name}: no JSON checks block")
    return json.loads(m.group(1))


def grade(text: str, checks: dict) -> list[tuple[str, bool]]:
    results = []
    for item in checks["must_match"]:
        ok = any(re.search(p, text, re.I) for p in item["any"])
        results.append((f"must: {item['id']}", ok))
    for item in checks["must_not_match"]:
        ok = not re.search(item["pattern"], text, re.I)
        results.append((f"must-not: {item['id']}", ok))
    return results


def run(directory: Path) -> dict[str, list[tuple[str, bool]]]:
    out = {}
    for case in sorted(CASES.glob("*.md")):
        resp = directory / case.name
        if not resp.is_file():
            continue
        out[case.stem] = grade(resp.read_text(encoding="utf-8"), load_checks(case))
    return out


def score(results: list[tuple[str, bool]]) -> tuple[int, int]:
    return sum(ok for _, ok in results), len(results)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("responses", type=Path)
    ap.add_argument("--baseline", type=Path, help="responses produced without the skill")
    ap.add_argument("--expect", choices=["pass", "fail"], default="pass")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    main_res = run(args.responses)
    base_res = run(args.baseline) if args.baseline else {}
    if not main_res:
        print("No responses matched any case file name.", file=sys.stderr)
        return 2

    print(f"{'case':28} {'score':>8}" + (f" {'baseline':>9}" if base_res else ""))
    all_pass = True
    all_fail = True
    for case, res in main_res.items():
        ok, total = score(res)
        passed = ok == total
        all_pass &= passed
        all_fail &= not passed
        line = f"{case:28} {ok:>3}/{total:<4}"
        if base_res and case in base_res:
            b_ok, b_total = score(base_res[case])
            line += f" {b_ok:>4}/{b_total:<4}"
        print(line + ("" if passed else "  FAIL"))
        if args.verbose or not passed:
            for name, good in res:
                if not good:
                    print(f"    - {name}")
    if args.expect == "pass":
        return 0 if all_pass else 1
    return 0 if all_fail else 1


if __name__ == "__main__":
    sys.exit(main())
