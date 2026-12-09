"""Tests for examples.howto_models_csv."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from examples import howto_models_csv


def _run():
    """Run the example as a user would: ``python -m examples.howto_models_csv``."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_models_csv"],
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


def test_parse_sample_csv_reads_the_file_through_leaderboard_csv(tmp_path):
    path, scores = howto_models_csv.parse_sample_csv(tmp_path)

    assert Path(path).is_file()
    assert scores == {
        "model-free-coder": {"coding": 60},
        "model-paid-coder": {"coding": 90, "chat": 70},
        "model-cheap-chat": {"coding": 70, "chat": 85},
        "model-pricey-chat": {"coding": 95, "chat": 96},
    }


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
    coding_line = next(
        line for line in out.splitlines() if line.strip().startswith("coding:")
    )
    chat_line = next(
        line for line in out.splitlines() if line.strip().startswith("chat:")
    )
    assert "score=60" in coding_line
    assert "cost=0" in coding_line
    assert "score=85" in chat_line
    assert "cost=2" in chat_line


def test_uses_the_csv_reader_and_shows_the_parsed_rows():
    r = _run()
    out = r.stdout
    assert "leaderboard_csv" in out
    assert "model-pricey-chat" in out
    # The raw CSV score survives parsing, so the example is not quietly
    # falling back to an in-memory dict.
    assert "chat=96" in out
