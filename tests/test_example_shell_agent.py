"""Tests for examples.howto_shell_agent.

This test runs the example as a subprocess and checks its output shows:
- the built argv,
- the timeout, and
- a RESULT: done status from RESULT: done.

The example should run without a traceback, demonstrating the shell adapter
can be driven from a simple script.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest


# Path to the example module's directory
EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
SUPERLEADER_DIR = EXAMPLES_DIR.parent / "superleader"


def test_example_shell_agent_runs_as_subprocess():
    """The example script runs as a subprocess with no traceback.

    Running it as a subprocess proves the example is self-contained and
    can be copied by users who need to drive shell commands through the
    adapter.
    """
    result = subprocess.run(
        [sys.executable, "-m", "examples.howto_shell_agent"],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(EXAMPLES_DIR.parent),
    )
    # No traceback in stderr means success
    assert "Traceback" not in result.stderr, "Unexpected traceback in stderr: %s" % result.stderr
    assert result.returncode == 0, "Example exited with code %d: %s" % (result.returncode, result.stderr)


def test_example_shows_built_argv():
    """The output shows the argv built by build_command."""
    result = subprocess.run(
        [sys.executable, "-m", "examples.howto_shell_agent"],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(EXAMPLES_DIR.parent),
    )
    assert "argv built by build_command" in result.stdout
    # The argv should show ['sh', '-c', ...] shape
    assert "[" in result.stdout and "]" in result.stdout


def test_example_shows_timeout():
    """The output shows the timeout value used."""
    result = subprocess.run(
        [sys.executable, "-m", "examples.howto_shell_agent"],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(EXAMPLES_DIR.parent),
    )
    assert "Timeout:" in result.stdout
    assert "10 seconds" in result.stdout


def test_example_shows_result_done():
    """The output shows a done status from RESULT: done."""
    result = subprocess.run(
        [sys.executable, "-m", "examples.howto_shell_agent"],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(EXAMPLES_DIR.parent),
    )
    assert "status: done" in result.stdout
    assert "RESULT: done" in result.stdout