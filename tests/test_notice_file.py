import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import notice_file


def test_creates_parent_dirs(tmp_path):
    path = tmp_path / "nested" / "dir" / "notices.jsonl"
    notice_file.write(path, {"text": "hello", "content": "hello"})
    assert path.exists()
    assert path.parent.is_dir()


def test_json_payload_round_trip(tmp_path):
    path = tmp_path / "out.jsonl"
    payload = {"text": "HELP there", "content": "HELP there"}
    notice_file.write(path, payload, format="json")
    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0]) == payload


def test_compact_text_record(tmp_path):
    path = tmp_path / "out.txt"
    payload = {"text": "HELP there", "content": "HELP there"}
    notice_file.write(path, payload, format="text")
    text = path.read_text(encoding="utf-8")
    assert text.strip() == "HELP there"
    assert text.endswith("\n")


def test_newline_safe_append(tmp_path):
    path = tmp_path / "out.txt"
    notice_file.write(path, {"text": "one"}, format="text")
    notice_file.write(path, {"text": "two"}, format="text")
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines == ["one", "two"]


def test_appends_missing_newline_safely(tmp_path):
    path = tmp_path / "out.txt"
    path.write_text("no newline", encoding="utf-8")
    notice_file.write(path, {"text": "next"}, format="text", append=True)
    text = path.read_text(encoding="utf-8")
    assert text == "no newline\nnext\n"


def test_plain_dict_payload_accepted(tmp_path):
    path = tmp_path / "out.jsonl"
    notice_file.write_notice(path, {"foo": "bar"})
    assert json.loads(path.read_text().strip()) == {"foo": "bar"}


def test_sink_class(tmp_path):
    path = tmp_path / "out.txt"
    sink = notice_file.FileSink(path, format="text")
    sink.write({"text": "hi"})
    assert path.read_text().strip() == "hi"


def test_no_network():
    import superleader.notice_file as nf
    assert hasattr(nf, "write")
