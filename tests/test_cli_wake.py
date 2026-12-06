"""Tests for ``superleader wake`` against the demo board on 127.0.0.1.

Settings come from environment variables, exactly as a new user would set
them, and the demo board (token ``demo``) holds every row in memory, so
these tests need no network beyond loopback.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import cli, events, loop
from examples.demo_board import serve


def _seed(server):
    """Append two open rows for agent-a: a high-value one first by score."""
    with server.lock:
        server._next_id += 1
        high_id = str(server._next_id)
        server.tasks.append({
            "id": high_id,
            "title": "high value",
            "assignee": "agent-a",
            "score": 9,
            "cost": 1,
            "status": "open",
            "fits": ["agent-a"],
            "notes": [],
        })
        server._next_id += 1
        server.tasks.append({
            "id": str(server._next_id),
            "title": "low value",
            "assignee": "agent-a",
            "score": 1,
            "cost": 1,
            "status": "open",
            "fits": ["agent-a"],
            "notes": [],
        })
    return high_id


def _env(monkeypatch, base, token="demo"):
    """Point the kit at the demo board through environment variables."""
    monkeypatch.setenv("SUPERLEADER_BOARD_URL", base)
    monkeypatch.setenv("SUPERLEADER_AGENT", "agent-a")
    monkeypatch.setenv("SUPERLEADER_TOKEN", token)
    monkeypatch.delenv("SUPERLEADER_EVENTS", raising=False)
    monkeypatch.delenv("SUPERLEADER_CONFIG", raising=False)


def test_once_claims_top_row(tmp_path, capsys, monkeypatch):
    """--once runs one wake, claims the top row and prints it."""
    server, base = serve(port=0)
    try:
        top_id = _seed(server)
        _env(monkeypatch, base)
        rc = cli.main(["wake", "--once"])
        out = capsys.readouterr()
        assert rc == 0
        assert out.err == ""
        lines = out.out.strip().splitlines()
        assert len(lines) == 1
        # One wake line: a time, what was taken, answers and hand-ons.
        assert top_id in lines[0]
        assert "answers" in lines[0]
        assert "hand" in lines[0]
        claimed = [t for t in server.tasks if t["id"] == top_id]
        assert claimed and claimed[0]["status"] == "claimed"
    finally:
        server.shutdown()
        server.server_close()


def test_every_zero_max_wakes_two_runs_two(tmp_path, capsys, monkeypatch):
    """--every 0 --max-wakes 2 runs exactly two wakes, one line each."""
    server, base = serve(port=0)
    try:
        _seed(server)
        _env(monkeypatch, base)
        rc = cli.main(["wake", "--every", "0", "--max-wakes", "2"])
        out = capsys.readouterr()
        assert rc == 0
        assert out.err == ""
        assert len(out.out.strip().splitlines()) == 2
    finally:
        server.shutdown()
        server.server_close()


def test_idle_board_prints_idle(tmp_path, capsys, monkeypatch):
    """A board with no row for this agent prints an idle wake line."""
    server, base = serve(port=0)
    try:
        server.tasks.append({
            "id": "9", "title": "other", "assignee": None, "score": 1, "cost": 1,
            "status": "open", "fits": ["other-agent"], "notes": [],
        })
        _env(monkeypatch, base)
        rc = cli.main(["wake", "--once"])
        out = capsys.readouterr()
        assert rc == 0
        assert "idle" in out.out
    finally:
        server.shutdown()
        server.server_close()


def test_missing_board_url_exits_two_naming_env(tmp_path, capsys, monkeypatch):
    """Without SUPERLEADER_BOARD_URL, wake exits 2 naming that variable."""
    monkeypatch.delenv("SUPERLEADER_BOARD_URL", raising=False)
    monkeypatch.delenv("SUPERLEADER_CONFIG", raising=False)
    monkeypatch.setenv("SUPERLEADER_AGENT", "agent-a")
    monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
    rc = cli.main(["wake", "--once"])
    out = capsys.readouterr()
    assert rc == 2
    combined = out.out + out.err
    assert "SUPERLEADER_BOARD_URL" in combined
    assert combined.count("\n") == 1


def test_wrong_token_exits_two_and_never_prints_token(tmp_path, capsys, monkeypatch):
    """A board refusing the token makes wake exit 2 without leaking it."""
    secret = "super-secret-token-do-not-leak"
    server, base = serve(port=0)
    try:
        _seed(server)
        _env(monkeypatch, base, token=secret)
        rc = cli.main(["wake", "--once"])
        out = capsys.readouterr()
        assert rc == 2
        combined = out.out + out.err
        assert secret not in combined
        assert combined.strip() != ""
        assert combined.count("\n") == 1
    finally:
        server.shutdown()
        server.server_close()


def test_config_file_path_claims_top_row(tmp_path, capsys, monkeypatch):
    """--config PATH reads settings from that file instead of the env."""
    import json

    server, base = serve(port=0)
    try:
        top_id = _seed(server)
        cfg = tmp_path / "config.json"
        cfg.write_text(json.dumps({"board_url": base, "agent": "agent-a"}), encoding="utf-8")
        monkeypatch.delenv("SUPERLEADER_BOARD_URL", raising=False)
        monkeypatch.delenv("SUPERLEADER_AGENT", raising=False)
        monkeypatch.delenv("SUPERLEADER_CONFIG", raising=False)
        monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
        rc = cli.main(["wake", "--once", "--config", str(cfg)])
        out = capsys.readouterr()
        assert rc == 0
        assert top_id in out.out
    finally:
        server.shutdown()
        server.server_close()


def test_keyboard_interrupt_prints_stopped_and_exits_zero(capsys, monkeypatch):
    """Ctrl-C during a wake prints "stopped" and exits 0."""
    monkeypatch.setenv("SUPERLEADER_BOARD_URL", "http://127.0.0.1:9")
    monkeypatch.setenv("SUPERLEADER_AGENT", "agent-a")
    monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
    monkeypatch.delenv("SUPERLEADER_CONFIG", raising=False)

    def _boom(board, me, events_path=None):
        raise KeyboardInterrupt

    monkeypatch.setattr(loop, "run_once", _boom)
    rc = cli.main(["wake", "--every", "0"])
    out = capsys.readouterr()
    assert rc == 0
    assert "stopped" in out.out


def test_events_written_when_env_set(tmp_path, capsys, monkeypatch):
    """With SUPERLEADER_EVENTS set, a wake appends at least one event."""
    server, base = serve(port=0)
    try:
        _seed(server)
        ev = tmp_path / "events.jsonl"
        _env(monkeypatch, base)
        monkeypatch.setenv("SUPERLEADER_EVENTS", str(ev))
        rc = cli.main(["wake", "--once"])
        out = capsys.readouterr()
        assert rc == 0
        assert ev.exists()
        evs = events.read(str(ev))
        assert len(evs) >= 1
        assert any(e.get("kind") == "start" for e in evs)
    finally:
        server.shutdown()
        server.server_close()
