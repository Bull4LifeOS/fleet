import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.request

from pathlib import Path

import superleader.cli as cli
from examples.demo_board import serve

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "QUICKSTART.md"


def _free_port_server():
    # Start in-process? For seed test we need CLI; use subprocess instead.
    pass


def _start_demo_proc(port=0, seed=False):
    args = [sys.executable, "-m", "examples.demo_board", "--port", str(port)]
    if seed:
        args.append("--seed")
    proc = subprocess.Popen(
        args,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=str(ROOT),
    )
    # Wait for listening line.
    deadline = time.time() + 10
    base_url = None
    while time.time() < deadline:
        line = proc.stdout.readline()
        if not line:
            if proc.poll() is not None:
                break
            time.sleep(0.05)
            continue
        m = re.search(r"http://127\.0\.0\.1:(\d+)", line)
        if m:
            base_url = "http://127.0.0.1:%s" % m.group(1)
            break
    assert base_url is not None, proc.stderr.read()
    return proc, base_url


def test_seed_rows_exist_after_start():
    proc, base_url = _start_demo_proc(port=0, seed=True)
    try:
        # Query rows via board client.
        from superleader import board

        b = board.Board(base_url, "a1", "demo")
        deadline = time.time() + 10
        rows = []
        while time.time() < deadline:
            try:
                rows = b.rows()
                if len(rows) >= 4:
                    break
            except Exception:
                time.sleep(0.1)
                continue
            time.sleep(0.1)
        assert len(rows) == 4
        assignees = {r.get("assignee") for r in rows}
        assert assignees <= {"a1", "a2"}
        assert "a1" in assignees and "a2" in assignees
        for r in rows:
            assert r.get("title")
            assert r.get("score") is not None
            assert r.get("cost") is not None
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def _bash_blocks(text):
    blocks = []
    in_block = False
    current = []
    for line in text.splitlines():
        if line.strip().startswith("```"):
            if in_block:
                blocks.append("\n".join(current))
                current = []
                in_block = False
            else:
                in_block = True
            continue
        if in_block:
            current.append(line)
    if in_block and current:
        blocks.append("\n".join(current))
    return blocks


def test_quickstart_superleader_lines_exit_zero():
    text = DOC.read_text(encoding="utf-8")
    blocks = _bash_blocks(text)
    lines = []
    for block in blocks:
        for line in block.splitlines():
            s = line.strip()
            if s.startswith("superleader "):
                lines.append(s)
    assert lines, "no superleader lines found"

    proc, base_url = _start_demo_proc(port=0, seed=True)
    try:
        env = os.environ.copy()
        env["SUPERLEADER_BOARD_URL"] = base_url
        env["SUPERLEADER_AGENT"] = "a1"
        env["SUPERLEADER_TOKEN"] = "demo"
        env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")

        # Temp working dir with input files the doc creates.
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            (tdir / "queue.json").write_text(
                json.dumps([{"id": "a", "score": 10, "cost": 10}, {"id": "b", "score": 4, "cost": 1}])
            )
            (tdir / "brief.txt").write_text(
                "INTENT: add a READY note parser to ready_note.py so every tool agrees on spelling and behavior\n"
                "OPEN: SL-KIT-99 is in progress; land_gate.py already reads READY lines\n"
                "DONE WHEN:\n"
                "- tests/test_ready_note.py passes\n"
                "- review finds nothing\n"
                "FILES: superleader/ready_note.py, tests/test_ready_note.py\n"
            )
            (tdir / "retro.json").write_text(
                json.dumps([
                    {"rule": "a", "minutes_lost": 3, "ignored": False, "check": ""},
                    {"rule": "b", "minutes_lost": 2, "ignored": False, "check": ""},
                ])
            )

            for line in lines:
                cmd = [sys.executable, "-m", "superleader"] + shlex.split(line)[1:]
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=30,
                    cwd=str(tdir),
                    env=env,
                )
                assert result.returncode == 0, (line, result.returncode, result.stdout, result.stderr)
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def test_quickstart_word_count_in_range():
    text = DOC.read_text(encoding="utf-8")
    words = len(text.split())
    assert 400 <= words <= 900, words


def test_quickstart_names_only_cli_commands():
    text = DOC.read_text(encoding="utf-8")
    blocks = _bash_blocks(text)
    cmds = set()
    for block in blocks:
        for line in block.splitlines():
            s = line.strip()
            if s.startswith("superleader "):
                parts = s.split()
                if len(parts) > 1 and not parts[1].startswith("-"):
                    cmds.add(parts[1])
    allowed = {"rank", "lint", "retro", "dm", "status"}
    assert cmds <= allowed
    # all five commands are shown
    assert cmds == allowed