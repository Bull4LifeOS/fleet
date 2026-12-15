#!/usr/bin/env python3
"""Test the STUDY note door check.

The STUDY note door verifies that a build row has a properly-formed STUDY note
with all five required parts: ASKS, BEST, DATA, PLAN, DONE-10/10.

This is the FIRST-GO check (KIT_PREAMBLE line 17):
"Before the first code edit on a claimed build row: write the 5-part STUDY note
on the row (ASKS, BEST, DATA, PLAN, DONE-10/10). | check: tools/test_study_door.py"

Usage:
    python tools/test_study_door.py <path-to-study-file.md>

Exit codes:
    0 - STUDY note has all 5 parts (pass)
    1 - STUDY note is missing one or more required parts (fail)
    2 - File not found or other error (error)
"""
import argparse
import os
import re
import sys

# Patterns for the five required STUDY note parts (MULTILINE for ^ per line)
# Bold markers are optional: 0, 1, or 2 asterisks on each side
# Matches: - **ASKS:**, - ASKS:, - **ASKS:**, - *ASKS:* etc.
def _make_pattern(part):
    """Build regex to match bullet + optional bold + part + colon + optional trailing asterisks.
    
    Pattern matches formats like:
    - ASKS:, - **ASKS:**, - *ASKS:* etc.
    """
    # Pattern: start-of-line + optional bullet + optional asterisks + PART + optional asterisks + colon + whitespace
    # (?:\*\*?)? matches 0, 1, or 2 asterisks (each \*? is one char, \*\*? is 1-2 chars, whole group is optional)
    return re.compile(
        rf"^\s*[-*]?\s*(?:\*\*?)?{part}(?:\*\*?)?\s*:\s*",
        re.MULTILINE
    )

STUDY_PARTS = ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10")
PART_PATTERNS = tuple(_make_pattern(part) for part in STUDY_PARTS)


def check_study_door(text):
    """Check that text contains all 5 STUDY note parts.
    
    Returns (passed, missing_parts, found_parts)
    """
    missing = []
    found = []
    for part, pattern in zip(STUDY_PARTS, PART_PATTERNS):
        if pattern.search(text):
            found.append(part)
        else:
            missing.append(part)
    return len(missing) == 0, missing, found


def main(argv=None):
    """CLI entry point. Returns exit code."""
    ap = argparse.ArgumentParser(description="Check STUDY note has all 5 parts (ASKS, BEST, DATA, PLAN, DONE-10/10)")
    ap.add_argument("path", help="path to the study note file")
    args = ap.parse_args(argv)
    
    if not os.path.isfile(args.path):
        print(f"error: no such file: {args.path}", file=sys.stderr)
        return 2
    
    try:
        with open(args.path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"error: cannot read {args.path}: {e}", file=sys.stderr)
        return 2
    
    passed, missing, found = check_study_door(text)
    
    if passed:
        print(f"STUDY door passes: all 5 parts found ({', '.join(found)})")
        return 0
    else:
        print(f"STUDY door fails: missing parts = {missing}", file=sys.stderr)
        return 1


def selftest():
    """Run internal checks."""
    tests = [
        (True, "## STUDY note (5 parts)\n- **ASKS:** question\n- **BEST:** reason\n- **DATA:** data\n- **PLAN:** plan\n- **DONE-10/10:** done"),
        (True, "- ASKS: q\n- BEST: r\n- **DATA:** d\n- *PLAN:* p\n- DONE-10/10: x"),
        (False, "## STUDY note\n- **ASKS:** question\n- **BEST:** reason"),  # missing DATA, PLAN, DONE
        (True, "# Study\nStudy date: 2026-12-15\n\n## STUDY note\n\n- ASKS: What?\n- BEST: Why?\n- DATA: How?\n- PLAN: Then?\n- DONE-10/10: Done?"),
    ]
    
    passed = 0
    for expected, text in tests:
        result, _, _ = check_study_door(text)
        if result == expected:
            passed += 1
        else:
            print(f"selftest FAIL: expected {expected}, got {result}")
    
    print(f"selftest: {passed} of {len(tests)}")
    return 0 if passed == len(tests) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(main())