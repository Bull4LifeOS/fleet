"""Tests for examples.howto_models."""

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


def test_exit_zero():
    r = _run()
    assert r.returncode == 0, r.stderr


def test_no_traceback():
    r = _run()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined


def test_picks_expected_model_per_task_kind():
    r = _run()
    out = r.stdout
    # Free models rank first, so the free coder wins coding even though
    # paid models have higher raw coding scores.
    assert "coding: model-free-coder" in out
    # Among paid models score per cost wins, so the cheap chat model
    # (85 per cost 2) beats the pricey high-scoring one (96 per cost 20).
    assert "chat: model-cheap-chat" in out


def test_picked_lines_show_score_and_cost():
    r = _run()
    out = r.stdout
    coding_line = next(line for line in out.splitlines() if "coding:" in line)
    chat_line = next(line for line in out.splitlines() if "chat:" in line)
    assert "score=60" in coding_line
    assert "cost=0" in coding_line
    assert "score=85" in chat_line
    assert "cost=2" in chat_line


def test_shows_all_five_steps():
    r = _run()
    out = r.stdout
    for step in (
        "models_dev",
        "leaderboard",
        "model_match",
        "model_score",
        "model_pick",
    ):
        assert step in out
