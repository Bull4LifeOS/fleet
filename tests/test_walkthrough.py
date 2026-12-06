import subprocess
import sys


def _run():
    return subprocess.run(
        [sys.executable, "-m", "examples.walkthrough"],
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_exit_zero():
    r = _run()
    assert r.returncode == 0, r.stderr


def test_section_titles_in_order():
    r = _run()
    out = r.stdout
    titles = ["1. Rank", "2. Lint", "3. Wake", "4. Notes"]
    positions = [out.index(t) for t in titles]
    assert positions == sorted(positions)


def test_two_claimed_rows_named():
    r = _run()
    assert r.stdout.count("claimed row") >= 2


def test_bad_brief_problems_printed():
    r = _run()
    assert "missing:" in r.stdout or "empty:" in r.stdout


def test_no_traceback():
    r = _run()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined