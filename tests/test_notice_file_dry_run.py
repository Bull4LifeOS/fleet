"""Tests for the notice file sink dry-run promise.

A dry run must return the line a real write would append while touching
no filesystem entry, including the parent directory a real write would
create. A real write or ``dry_run=False`` must keep the old behaviour.
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import notice_file


@pytest.mark.parametrize("fmt", ["json", "text"])
@pytest.mark.parametrize(
    "payload",
    ["HELP there", {"text": "HELP there", "content": "HELP there"}],
)
def test_dry_run_matches_a_real_write_line(tmp_path, fmt, payload):
    """The returned line is exactly the line a real write appends."""
    real_path = tmp_path / "real" / "notices.out"
    dry_path = tmp_path / "dry" / "notices.out"

    notice_file.write(real_path, payload, format=fmt)
    expected = real_path.read_text(encoding="utf-8").rstrip("\r\n")

    returned = notice_file.write(dry_path, payload, format=fmt, dry_run=True)

    assert returned == expected
    assert not dry_path.exists()
    assert not dry_path.parent.exists()


def test_dry_run_creates_no_parent_directory(tmp_path):
    """The nested tmp_path directory stays absent after a dry run."""
    path = tmp_path / "nested" / "dir" / "notices.jsonl"
    returned = notice_file.write(path, {"text": "HELP there"}, dry_run=True)

    assert returned == '{"text": "HELP there"}'
    assert not path.exists()
    assert not path.parent.exists()


def test_file_sink_dry_run_then_real_write_round_trips(tmp_path):
    """FileSink dry run writes nothing, and a real write still works."""
    path = tmp_path / "deep" / "notices.jsonl"
    payload = {"text": "HELP there", "content": "HELP there"}
    sink = notice_file.FileSink(path, format="json")

    returned = sink.write(payload, dry_run=True)

    assert returned == '{"text": "HELP there", "content": "HELP there"}'
    assert not path.exists()
    assert not path.parent.exists()

    sink.write(payload)
    assert notice_file.read_notices(path) == [payload]


def test_false_and_missing_dry_run_keep_the_real_write(tmp_path):
    """dry_run=False and no keyword still write and return None."""
    explicit = tmp_path / "explicit.txt"
    implicit = tmp_path / "implicit.txt"

    assert notice_file.write(explicit, {"text": "one"}, format="text",
                             dry_run=False) is None
    assert notice_file.write(implicit, {"text": "two"}, format="text") is None

    assert explicit.read_text(encoding="utf-8") == "one\n"
    assert implicit.read_text(encoding="utf-8") == "two\n"
