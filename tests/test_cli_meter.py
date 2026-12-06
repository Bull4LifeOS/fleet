import json
import os
import subprocess
import sys
import tempfile

from superleader import cli, events


def _tmp_events():
    fd, path = tempfile.mkstemp()
    os.close(fd)
    os.remove(path)
    return path


def test_meter_idle_minutes_and_order(tmp_path, capsys):
    p = tmp_path / "events"
    now = 1000
    events.append(str(p), "idle", "a", t=0)
    events.append(str(p), "start", "a", t=600)
    events.append(str(p), "idle", "b", t=0)
    events.append(str(p), "start", "b", t=120)
    rc = cli.main(["meter", "--events", str(p), "--now", str(now)])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out == "a: idle 10m, rows 0\nb: idle 2m, rows 0\nbusy with no landed row in the last 2 h: a, b\n"
    assert out.err == ""


def test_meter_busy_no_gain_names_agent(tmp_path, capsys):
    p = tmp_path / "events"
    now = 1000
    events.append(str(p), "start", "a", t=now - 100)
    events.append(str(p), "end", "a", t=now - 50)
    events.append(str(p), "start", "b", t=now - 200)
    events.append(str(p), "row_done", "b", t=now - 150, row="r1")
    rc = cli.main(["meter", "--events", str(p), "--now", str(now)])
    out = capsys.readouterr()
    assert rc == 0
    assert "busy with no landed row in the last 2 h: a" in out.out


def test_meter_hours_changes_window(tmp_path, capsys):
    p = tmp_path / "events"
    now = 1000
    events.append(str(p), "start", "a", t=now - 3 * 3600)
    events.append(str(p), "end", "a", t=now - 3 * 3600 + 10)
    rc = cli.main(["meter", "--events", str(p), "--now", str(now), "--hours", "4"])
    out = capsys.readouterr()
    assert rc == 0
    assert "busy with no landed row in the last 4 h: a" in out.out
    # with a 2h window the same activity is outside
    rc2 = cli.main(["meter", "--events", str(p), "--now", str(now), "--hours", "2"])
    out2 = capsys.readouterr()
    assert rc2 == 0
    assert "every busy agent landed a row in the last 2 h" in out2.out


def test_meter_missing_file(tmp_path, capsys):
    p = tmp_path / "nope"
    rc = cli.main(["meter", "--events", str(p)])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out == "no events yet at %s\n" % p
    assert out.err == ""


def test_meter_subprocess(tmp_path):
    p = tmp_path / "events"
    now = 1000
    events.append(str(p), "idle", "a", t=0)
    events.append(str(p), "start", "a", t=600)
    r = subprocess.run(
        [sys.executable, "-m", "superleader", "meter", "--events", str(p), "--now", str(now)],
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0
    assert "a: idle 10m, rows 0" in r.stdout
    assert "busy with no landed row in the last 2 h: a" in r.stdout
