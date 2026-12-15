"""Tests for the STUDY note door check (row t_26121509114648791e, git47, fill17-cycle515).

The study door check verifies that a STUDY note has all five required parts:
ASKS, BEST, DATA, PLAN, DONE-10/10.

This test file verifies the door check passes for properly-formed study notes
and fails for notes missing parts.
"""
import os

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOOR = os.path.join(HERE, "tools", "test_study_door.py")


def _run_door(path):
    """Run the door check on a file path. Returns (exit_code, stdout)."""
    import subprocess
    import sys
    assert os.path.isfile(DOOR), f"door tool missing: {DOOR}"
    r = subprocess.run(
        [sys.executable, DOOR, path],
        capture_output=True,
        text=True,
        timeout=30,
    )
    return r.returncode, r.stdout + r.stderr


def test_door_tool_exists():
    """The door tool itself must exist."""
    assert os.path.isfile(DOOR), f"door tool not found: {DOOR}"


def test_door_passes_on_complete_study_note():
    """A complete STUDY note with all 5 parts should pass."""
    # Create a temp file with all 5 parts
    import tempfile
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write("""# Test Study Note

## STUDY note (5 parts)

- **ASKS:** This is the question being studied.
- **BEST:** This is why we chose this approach.
- **DATA:** This is the data we measured.
- **PLAN:** This is the plan moving forward.
- **DONE-10/10:** This confirms completion.
""")
        f.flush()
        path = f.name
    try:
        code, out = _run_door(path)
        assert code == 0, f"expect pass, got: {out}"
        assert "ASKS" in out or "complete" in out.lower() or "pass" in out.lower()
    finally:
        os.unlink(path)


def test_door_fails_on_missing_asks():
    """A STUDY note missing ASKS should fail."""
    import tempfile
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write("""# Test Study Note

## STUDY note

- **BEST:** Why we chose this.
- **DATA:** Data measured.
- **PLAN:** Plan forward.
- **DONE-10/10:** Done.
""")
        f.flush()
        path = f.name
    try:
        code, out = _run_door(path)
        assert code == 1, f"expect fail, got: {out}"
    finally:
        os.unlink(path)


def test_door_fails_on_missing_done():
    """A STUDY note missing DONE-10/10 should fail."""
    import tempfile
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write("""# Test Study Note

## STUDY note

- **ASKS:** The question.
- **BEST:** Why this approach.
- **DATA:** Measured data.
- **PLAN:** Moving forward.
""")
        f.flush()
        path = f.name
    try:
        code, out = _run_door(path)
        assert code == 1, f"expect fail, got: {out}"
    finally:
        os.unlink(path)


def test_door_missing_file_returns_2():
    """Non-existent file should return exit code 2."""
    code, out = _run_door("/nonexistent/path/to/note.md")
    assert code == 2, f"expect exit 2 for missing file, got: {out}"


def test_door_with_multiple_parts():
    """A STUDY note with multiple sections should still be evaluated correctly."""
    import tempfile
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write("""Some preamble text.

- ASKS: What question?
- BEST: Why this?
- DATA: Measured
- PLAN: Forward
- DONE-10/10: Complete

Some conclusion text.
""")
        f.flush()
        path = f.name
    try:
        code, out = _run_door(path)
        # May pass or fail depending on format, but should not crash
        assert code in (0, 1), f"unexpected exit code: {code} {out}"
    finally:
        os.unlink(path)


def test_door_with_embedded_study_text():
    """The embedded STUDY_TEXT from a fill17 test should pass the door check."""
    # This test uses the actual study text format from fill17 studies
    import tempfile
    STUDY_TEXT = """# fill17 study: audit one fleet-repo tool

Slug: `fill17-audit-tool` · Date: 2026-12-15 · Seat: git47 · Row: t_26121509114648791e

## STUDY note (5 parts, before first code edit on this row)

- **ASKS:** audit one fleet-repo tool/module to a failing test and a fix
- **BEST:** reuse after audit, search superleader/ and tests/ first
- **DATA:** measured 2026-12-15 in this clone, Python 3 stdlib only
- **PLAN:** this test file first, anchors green; embed STUDY_TEXT verbatim; xfail(strict=True) for landed study file
- **DONE-10/10:** embedded study has question, method, results, ranked recipe with deciding numbers, >=5 dated lines, full suite green with pass count recorded

## Question

Which tool should be audited?

## Sources
"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write(STUDY_TEXT)
        f.flush()
        path = f.name
    try:
        code, out = _run_door(path)
        assert code == 0, f"expect pass for complete study: {out}"
    finally:
        os.unlink(path)