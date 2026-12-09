"""Tests for examples.howto_models with the model_filter step.

``python -m examples.howto_models`` now runs
``superleader.model_filter.filter_candidates`` before picking, so a free model
with too little context is dropped instead of winning outright. These tests run
the example the way a user does and pin the printed output: exit 0 with no
traceback, the filter step printed before the pick, a kept candidate named, a
rejected candidate named with the reason it lost, and the dropped model absent
from the picks.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _run():
    """Run the example as a user would: ``python -m examples.howto_models``."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_models"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


def _stdout():
    """Run the example and return its stdout, requiring a clean exit."""
    r = _run()
    assert r.returncode == 0, r.stderr
    assert "Traceback" not in r.stdout + r.stderr
    return r.stdout


def _filter_step(out):
    """The printed lines of the model_filter step, in order."""
    lines = out.splitlines()
    start = next(i for i, line in enumerate(lines) if "model_filter" in line)
    end = next(
        i for i, line in enumerate(lines) if "model_pick" in line and i > start
    )
    return lines[start + 1:end]


def test_exit_zero_with_no_traceback():
    r = _run()
    assert r.returncode == 0, r.stderr
    assert "Traceback" not in r.stdout + r.stderr


def test_filter_step_runs_before_the_pick():
    out = _stdout()
    assert "model_filter" in out
    assert out.index("model_filter") < out.index("model_pick")


def test_names_a_kept_candidate():
    out = _stdout()
    kept_line = next(line for line in _filter_step(out) if "kept" in line)
    # Paid models with enough context stay in the running.
    assert "model-paid-coder" in kept_line
    assert "model-pricey-chat" in kept_line


def test_names_a_rejected_candidate_with_its_reason():
    out = _stdout()
    rejected = [line for line in _filter_step(out) if line.strip().startswith("- ")]
    assert len(rejected) == 1
    line = rejected[0]
    assert "model-free-chat" in line
    assert "context_limit" in line
    assert "4096 below required minimum 8192" in line
    # The dropped model is free, so score per cost is inf: it would win.
    assert "free" in line
    assert "inf" in line


def test_says_the_free_candidate_would_have_won_the_pick():
    out = _stdout()
    step = "\n".join(_filter_step(out))
    assert "model-free-chat" in step
    assert "would win chat" in step


def test_dropped_model_is_not_the_picked_one():
    out = _stdout()
    assert "chat: model-free-chat" not in out
    assert "chat: model-cheap-chat" in out