"""Tests for examples.howto_notify.

The example is exercised exactly as a user runs it -- as a subprocess via
``python -m examples.howto_notify`` -- so these tests check the printed
tell-people walkthrough: an allowed HELP ask written to a file sink as a
JSON line, a refused DONE status naming the ``dm_rules`` reason, and a
dry-run webhook payload. The example uses a temporary directory and a
loopback URL string only in dry-run mode, so nothing here touches the
network and only the standard library is used.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

HELP_ASK = "HELP please review the stuck row"
DONE_STATUS = "DONE the row is finished"
DONE_REASON = "status goes on the row"


@pytest.fixture(scope="module")
def example_run():
    """Run the example once as a subprocess and share its result."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_notify"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


def _parsed_json_lines(stdout):
    """Return every stdout line that parses as a standalone JSON object."""
    parsed = []
    for line in stdout.splitlines():
        try:
            value = json.loads(line)
        except ValueError:
            continue
        if isinstance(value, dict):
            parsed.append(value)
    return parsed


def test_exit_zero(example_run):
    """The example walks the whole tell-people path and exits 0."""
    assert example_run.returncode == 0, example_run.stderr


def test_help_ask_and_json_line(example_run):
    """Stdout shows the HELP ask and a pure JSON line carrying it."""
    out = example_run.stdout
    assert HELP_ASK in out
    payloads = _parsed_json_lines(out)
    assert any(
        payload.get("text") == HELP_ASK and payload.get("content") == HELP_ASK
        for payload in payloads
    ), out


def test_done_status_rejected_with_dm_rules_reason(example_run):
    """Stdout says the DONE status was rejected/not sent, with its reason."""
    out = example_run.stdout
    lower = out.lower()
    assert DONE_STATUS in out
    assert "rejected" in lower or "not sent" in lower
    # The reason is dm_rules.classify(DONE...)["why"] for a status word.
    assert DONE_REASON in out
    # The refused status must never appear as a sent/file JSON payload.
    payloads = _parsed_json_lines(out)
    assert all(
        payload.get("text") != DONE_STATUS
        and payload.get("content") != DONE_STATUS
        for payload in payloads
    )


def test_dry_run_payload_line(example_run):
    """Stdout shows a dry-run payload line for a never-contacted loopback URL."""
    out = example_run.stdout
    lower = out.lower()
    assert "dry-run" in lower
    # The loopback URL string is shown, but dry-run means it is not contacted.
    assert "http://127.0.0.1" in out
    lines = out.splitlines()
    label_index = next(
        index for index, line in enumerate(lines) if "dry-run" in line.lower()
    )
    following = [line for line in lines[label_index + 1:] if line.strip()]
    assert following, out
    payload = json.loads(following[0])
    assert payload["text"] == HELP_ASK
    assert payload["content"] == HELP_ASK


def test_no_traceback(example_run):
    """Neither stdout nor stderr contains a traceback."""
    combined = example_run.stdout + example_run.stderr
    assert "Traceback" not in combined
