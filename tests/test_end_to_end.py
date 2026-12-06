import json
import subprocess
import sys
from pathlib import Path

TIMEOUT = 30


def run(*args):
    return subprocess.run(
        [sys.executable, "-m", "superleader", *args],
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )


def test_help_lists_exactly_the_commands(tmp_path):
    result = run("--help")
    assert result.returncode == 0
    assert result.stdout == "rank\nlint\nretro\ndm\nstatus\n"
    assert result.stderr == ""


def test_rank_valid_input(tmp_path):
    items = [{"id": "a", "score": 10, "cost": 10}, {"id": "b", "score": 4, "cost": 1}]
    path = tmp_path / "queue.json"
    path.write_text(json.dumps(items))
    result = run("rank", str(path))
    assert result.returncode == 0
    assert result.stdout == "b 4.0\na 1.0\n"
    assert result.stderr == ""


def test_lint_clean_exits_zero(tmp_path):
    text = (
        "INTENT: build the thing now because users need a working brief lint module today\n"
        "OPEN: SL-KIT-1 is in progress\n"
        "DONE WHEN:\n"
        "- tests pass in tests/test_brief_lint.py\n"
        "- review finds nothing wrong\n"
        "FILES: superleader/brief_lint.py\n"
    )
    path = tmp_path / "clean.txt"
    path.write_text(text)
    result = run("lint", str(path))
    assert result.returncode == 0
    assert result.stdout == ""
    assert result.stderr == ""


def test_lint_problems_exit_one(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("INTENT: build the thing now because users need it\nOPEN: x\n")
    result = run("lint", str(path))
    assert result.returncode == 1
    assert "missing:" in result.stdout


def test_retro_valid_input(tmp_path):
    records = [
        {"rule": "a", "minutes_lost": 3, "ignored": False, "check": ""},
        {"rule": "b", "minutes_lost": 2, "ignored": False, "check": ""},
    ]
    path = tmp_path / "retro.json"
    path.write_text(json.dumps(records))
    result = run("retro", str(path))
    assert result.returncode == 0
    assert result.stdout == "check 3.0 a\ncheck 2.0 b\n"
    assert result.stderr == ""


def test_dm_valid_input():
    result = run("dm", "HELP need a hand")
    assert result.returncode == 0
    assert json.loads(result.stdout.strip())["ok"] is True
    assert result.stdout.count("\n") == 1
    assert result.stderr == ""


def test_status_valid_input(tmp_path):
    now = 1000
    rows = [{"id": "r1", "status": "open", "notes": [{"note": "READY b sha", "at": now - 45 * 60}]}]
    path = tmp_path / "rows.json"
    path.write_text(json.dumps(rows))
    result = run("status", "--rows", str(path), "--now", str(now))
    assert result.returncode == 0
    assert "r1" in result.stdout
    assert result.stderr == ""


def test_unknown_command_exits_two_with_usage():
    result = run("frobnicate")
    assert result.returncode == 2
    assert result.stderr == "usage: superleader COMMAND [ARGS]\n"
    assert result.stdout == ""


def test_missing_file_one_line_message(tmp_path):
    path = tmp_path / "nope.json"
    result = run("rank", str(path))
    assert result.returncode != 0
    assert result.stderr == "error: file not found: %s\n" % path
    assert "Traceback" not in result.stderr
    assert "Traceback" not in result.stdout


def test_unreadable_file_no_traceback(tmp_path):
    path = tmp_path / "unreadable.txt"
    path.write_bytes(b"\xff\xfe")
    result = run("lint", str(path))
    assert result.returncode != 0
    assert str(path) in result.stderr
    assert "Traceback" not in result.stderr
    assert "Traceback" not in result.stdout
    assert result.stderr.count("\n") == 1
