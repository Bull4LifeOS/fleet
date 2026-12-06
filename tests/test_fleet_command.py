import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_command


def test_rows_and_events_write_both_files(tmp_path, capsys):
    rows = [{"id": "r1", "status": "open"}, {"id": "r2", "status": "claimed", "claimed_by": "a"}]
    events = [{"t": 1, "agent": "a", "kind": "idle"}, {"t": 2, "agent": "a", "kind": "row_done", "row": "r2"}]
    rows_path = tmp_path / "rows.json"
    events_path = tmp_path / "events.json"
    rows_path.write_text(json.dumps(rows))
    events_path.write_text(json.dumps(events))
    out_dir = tmp_path / "out"
    rc = fleet_command.main([
        "--rows", str(rows_path),
        "--events", str(events_path),
        "--out", str(out_dir),
    ])
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert (out_dir / "fleet.md").is_file()
    assert (out_dir / "fleet.html").is_file()
    assert (out_dir / "fleet.md").read_text().strip() != ""
    assert (out_dir / "fleet.html").read_text().strip() != ""


def test_bad_input_exits_nonzero(tmp_path, capsys):
    rc = fleet_command.main([])
    out = capsys.readouterr()
    assert rc != 0
    assert out.err.strip() != ""


def test_bad_flag_exits_nonzero(tmp_path, capsys):
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    rc = fleet_command.main(["--rows", str(rows_path), "--bogus"])
    out = capsys.readouterr()
    assert rc != 0
    assert out.err.strip() != ""


def test_missing_rows_file_exits_nonzero(tmp_path, capsys):
    events_path = tmp_path / "events.json"
    events_path.write_text("[]")
    rc = fleet_command.main([
        "--rows", str(tmp_path / "nope.json"),
        "--events", str(events_path),
        "--out", str(tmp_path / "out"),
    ])
    out = capsys.readouterr()
    assert rc != 0
    assert out.err.strip() != ""


def test_board_mode_writes_both_files(tmp_path, capsys, monkeypatch):
    import json
    from examples.demo_board import serve
    monkeypatch.setenv("SUPERLEADER_TOKEN", "demo")
    server, base = serve(port=0)
    try:
        server.tasks.extend([
            {"id": "1", "status": "open", "notes": []},
            {"id": "2", "status": "claimed", "notes": [], "claimed_by": "agent-a"},
        ])
        cfg = tmp_path / "config.json"
        cfg.write_text(json.dumps({"board_url": base, "agent": "agent-a"}))
        events_path = tmp_path / "events.json"
        events_path.write_text(json.dumps([]))
        out_dir = tmp_path / "out"
        rc = fleet_command.main([
            "--board", "--config", str(cfg),
            "--events", str(events_path),
            "--out", str(out_dir),
        ])
        out = capsys.readouterr()
        assert rc == 0, out.err
        assert (out_dir / "fleet.md").is_file()
        assert (out_dir / "fleet.html").is_file()
    finally:
        server.shutdown()
        server.server_close()
