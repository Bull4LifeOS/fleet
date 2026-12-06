import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import cli
from examples.demo_board import serve


def _cfg(tmp_path, base_url):
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"board_url": base_url, "agent": "agent-a"}))
    return path


def test_counts_match_demo_rows(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
    server, base = serve(port=0)
    try:
        server.tasks.extend([
            {"id": "1", "status": "open", "notes": []},
            {"id": "2", "status": "open", "notes": []},
            {"id": "3", "status": "claimed", "notes": [], "claimed_by": "agent-a"},
        ])
        cfg = _cfg(tmp_path, base)
        rc = cli.main(["status", "--board", "--config", str(cfg)])
        out = capsys.readouterr()
        assert rc == 0
        assert "open 2" in out.out
        assert "claimed 1" in out.out
    finally:
        server.shutdown()
        server.server_close()


def test_claimed_row_shows_as_claimed(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
    server, base = serve(port=0)
    try:
        server.tasks.append({"id": "c1", "status": "claimed", "notes": [], "claimed_by": "agent-a"})
        cfg = _cfg(tmp_path, base)
        rc = cli.main(["status", "--board", "--config", str(cfg)])
        out = capsys.readouterr()
        assert rc == 0
        assert "claimed 1" in out.out
    finally:
        server.shutdown()
        server.server_close()


def test_rows_still_works(tmp_path, capsys):
    rows = [{"id": "r1", "status": "open"}]
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(rows))
    rc = cli.main(["status", "--rows", str(p)])
    out = capsys.readouterr()
    assert rc == 0
    assert "open 1" in out.out


def test_both_flags_exit_two(tmp_path, capsys):
    p = tmp_path / "rows.json"
    p.write_text("[]")
    rc = cli.main(["status", "--board", "--rows", str(p)])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""