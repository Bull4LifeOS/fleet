"""Tests for the runnable worktree lifecycle example.

The example is exercised exactly as a user runs it -- as a subprocess via
``python -m examples.howto_worktrees`` -- so these tests check the printed
walkthrough (clean, then dirty naming the scratch file, then a would-remove
dry run and a real removal) rather than internal helpers.
"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRATCH_NAME = "scratch.txt"


@pytest.fixture(scope="module")
def example_run():
    """Run the example once as a subprocess and share its result."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_worktrees"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=ROOT,
    )


def test_exit_zero(example_run):
    """The example walks the whole lifecycle and exits 0."""
    assert example_run.returncode == 0, example_run.stderr


def test_clean_and_dirty_statuses(example_run):
    """Stdout reports first a clean status and later a dirty one."""
    out = example_run.stdout.lower()
    assert "clean" in out
    assert "dirty" in out
    assert out.find("clean") < out.find("dirty")


def test_dirty_status_names_scratch_file(example_run):
    """The dirty status line names the untracked scratch file."""
    dirty_lines = [
        line for line in example_run.stdout.splitlines() if "dirty" in line.lower()
    ]
    assert any(SCRATCH_NAME in line for line in dirty_lines), example_run.stdout


def test_prune_would_remove_then_removed(example_run):
    """Stdout shows a would-remove dry run before the real removal."""
    out = example_run.stdout
    assert "would remove" in out
    assert "removed" in out
    assert out.find("would remove") < out.find("removed")


def test_no_traceback(example_run):
    """Neither stdout nor stderr contains a traceback."""
    combined = example_run.stdout + example_run.stderr
    assert "Traceback" not in combined
