import json
from pathlib import Path

from superleader import config, events


def _dir(tmp_path):
    d = tmp_path / "dir with space" / "üñí"
    d.mkdir(parents=True, exist_ok=True)
    return d


def test_events_write_read_str_and_path(tmp_path):
    d = _dir(tmp_path)
    p_str = str(d / "events.jsonl")
    p_path = d / "events.jsonl"
    events.append(p_str, "note", "a", row=None, t=1)
    assert events.read(p_path) == [{"t": 1, "agent": "a", "kind": "note", "row": None}]
    events.append(p_path, "note", "b", row=None, t=2)
    assert len(events.read(p_str)) == 2


def test_events_crlf_same_as_lf(tmp_path):
    d = _dir(tmp_path)
    line = '{"t": 1, "agent": "a", "kind": "note", "row": null}\n'
    lf = d / "lf.jsonl"
    crlf = d / "crlf.jsonl"
    lf.write_text(line, encoding="utf-8", newline="\n")
    crlf.write_text(line.replace("\n", "\r\n"), encoding="utf-8", newline="")
    assert events.read(lf) == events.read(crlf)


def test_config_load_str_and_path(tmp_path):
    d = _dir(tmp_path)
    data = {"board_url": "http://example.com", "agent": "agent-a"}
    p = d / "cfg.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    assert config.load(path=str(p)).agent == "agent-a"
    assert config.load(path=p).agent == "agent-a"


def test_config_crlf_same_as_lf(tmp_path):
    d = _dir(tmp_path)
    data = {"board_url": "http://example.com", "agent": "agent-a"}
    text = json.dumps(data) + "\n"
    lf = d / "lf.json"
    crlf = d / "crlf.json"
    lf.write_text(text, encoding="utf-8", newline="\n")
    crlf.write_text(text.replace("\n", "\r\n"), encoding="utf-8", newline="")
    assert config.load(path=lf).agent == config.load(path=crlf).agent



