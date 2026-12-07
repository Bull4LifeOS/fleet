"""Tests for examples.howto_fleet.

The example is exercised exactly as a user runs it -- as a subprocess via
``python -m examples.howto_fleet`` -- so these tests check the printed
fleet report: the markdown report (with its heading) and a self-contained
HTML document with no external script, both naming the sample agent and
sample row from the example data. Everything is in-memory and offline.
"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from examples import howto_fleet


@pytest.fixture(scope="module")
def example_run():
    """Run the example once as a subprocess and share its result."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_fleet"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


def test_exit_zero(example_run):
    """The example collects and prints both reports and exits 0."""
    assert example_run.returncode == 0, example_run.stderr


def test_markdown_heading_and_html_document(example_run):
    """Stdout has the markdown heading and a script-free HTML document."""
    out = example_run.stdout
    assert "# Fleet report" in out
    assert "<!DOCTYPE html>" in out
    assert "</html>" in out
    assert "<script src=" not in out
    # The markdown report is printed before the HTML document.
    assert out.index("# Fleet report") < out.index("<!DOCTYPE html>")


def test_output_names_sample_agent_and_row(example_run):
    """Stdout names the sample agent and sample row in both reports."""
    out = example_run.stdout
    assert howto_fleet.SAMPLE_AGENT in out
    assert howto_fleet.SAMPLE_ROW_ID in out
    markdown_part, _, html_part = out.partition("<!DOCTYPE html>")
    assert "# Fleet report" in markdown_part
    assert howto_fleet.SAMPLE_AGENT in markdown_part
    assert howto_fleet.SAMPLE_ROW_ID in markdown_part
    assert howto_fleet.SAMPLE_AGENT in html_part
    assert howto_fleet.SAMPLE_ROW_ID in html_part


def test_build_report_assigns_sample_row_to_sample_agent():
    """build_report() maps the sample agent to the sample row."""
    report = howto_fleet.build_report()
    assert howto_fleet.SAMPLE_ROW_ID in report["assignments"][howto_fleet.SAMPLE_AGENT]
    assert howto_fleet.WAITING_ROW_ID in report["lead_wait_ids"]


def test_no_traceback(example_run):
    """Neither stdout nor stderr contains a traceback."""
    combined = example_run.stdout + example_run.stderr
    assert "Traceback" not in combined
