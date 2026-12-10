"""Tests for ``tools/slice_overlap_check.py`` (row t_261210113012da17a2, git43).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: build ``tools/slice_overlap_check.py`` + tests per the brief's
  git43 line: input brief .md paths (argv); output per-brief headings
  present/missing and territory overlaps parsed from CHANGE ONLY lines
  (shared path prefixes claimed by 2+ briefs listed by file); exit 1 if
  any overlap, else 0. Done-when 3 (planted two-brief overlap exits 1,
  disjoint pair exits 0) and 5 (one real-shape run, synthetic-but-
  realistic input, said so) apply to this tool; 2 and 4 name the sibling
  tools git42/git44, not this row.
- BEST: reuse-after-audit, not rewrite. Rounds 1-2 built the tool at
  commit ``cc4c28e15e74`` (``origin/burst/t_261210113012da17a2``:
  ``tools/slice_overlap_check.py``, 306 lines, stdlib only, argparse CLI
  with ``--selftest``). Searched first: no slice/overlap brief checker
  exists in this clone (reader sub-agent; ``superleader/files_disjoint.py``
  compares a brief's FILES claims to a diff, it does not compare briefs
  to each other or report heading gaps). This round audits that
  implementation, keeps it verbatim as the READY-PATCH below, and
  re-proves it test-first through the CLI only (no direct import, so the
  tests collect and xfail cleanly while the tool is absent).
- DATA: hand-recomputed values named on this row. Brief A claims exactly
  ``{tools/slice_overlap_check.py, tools/test_slice_overlap_check.py}``
  and brief B claims exactly ``{tools/slice_overlap_check.py,
  tools/other_tool.py}`` -> exactly one overlap record whose path is
  ``tools/slice_overlap_check.py``; sibling files ``tools/alpha.py`` /
  ``tools/beta.py`` share a directory but no path, so no overlap. This
  clone has no ``tools/`` directory and ``pytest.ini`` collects
  ``tests/`` only, so the brief's CHECK (explicit
  ``tools/test_slice_overlap_check.py`` path) is re-proved here by path
  against ``tests/`` plus, with the patch temporarily applied, the
  literal brief CHECK lines.
- PLAN: this test file first (red without the tool: tool tests fail on
  the missing-file guard under ``--runxfail``, anchor passes) -> apply
  the READY-PATCH tool temporarily from ``cc4c28e``, watch every test
  pass and ``--selftest`` 15 of 15 -> remove ``tools/`` again, leaving
  this test-only branch green via ``xfail(strict=True)`` marks ->
  real-shape synthetic umbrella-brief run -> checker sub-agent re-runs
  the brief CHECK equivalents plus the full suite.
- DONE-10/10: hand values asserted exactly below; planted overlap exits
  1 and the disjoint pair exits 0 (DW3, both in tests); one
  synthetic-but-realistic umbrella-shaped run recorded (DW5); full
  suite green on the test-only branch; final diff lists this file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
``tools/slice_overlap_check.py``, ``tools/test_slice_overlap_check.py``
[burst_lander round 3]"): the brief text carries no ``FILES:`` heading
the house parser can read (``superleader/files_disjoint.py:284-286``
returns no files without one), so the lander rejects both ``tools/``
paths - as it did in rounds 1-2, including the round-2 resubmission at
``cc4c28e`` which changed only those two files. Per that FIX, and the
landed pattern of git42 (``tests/test_row_yield_report.py``) and git44
(``tests/test_study_freshness_check.py``), this branch changes ONLY
this test file. The tool itself is the READY-PATCH for the lead to
land at ``tools/slice_overlap_check.py``:

- Create ``tools/slice_overlap_check.py`` verbatim from commit
  ``cc4c28e15e74`` (``git show
  cc4c28e15e74:tools/slice_overlap_check.py``): stdlib argparse CLI,
  ``--selftest`` (15 checks); required headings Intent / Other open
  rows / EXISTING / KEEP / CHANGE ONLY / Done when / CHECK, recognised
  as ``##`` headings, ``**bold:**`` labels, or colon labels
  (``INTENT:`` / ``OPEN ROWS:`` / ``DONE WHEN:`` / ``FILES:`` /
  ``CHECK:``); claims parsed from the CHANGE ONLY section (plus FILES
  when present) with token rules that reject prose (a claim is a
  stem+extension file, a trailing-slash directory, or a glob's
  directory prefix, so ``.md`` in "brief .md paths" and
  ``present/missing`` never claim territory); two claims overlap when
  equal or one is a directory prefix of the other, reported path is
  the more specific; output per brief ``headings present:`` /
  ``headings missing:`` / ``claims:`` lines, then ``overlaps: <n>``
  and one ``OVERLAP <path>: <a>, <b>`` line per record; exit 1 on any
  overlap else 0, 2 on usage/read errors; missing headings are
  reported but do not affect the exit code.
- Remove the ``xfail(strict=True)`` marks below (each then passes;
  with the marks still on, applying the patch makes them
  XPASS(strict) and the suite fails until the marks go - that is the
  signal the patch landed). Optionally also copy this file to
  ``tools/test_slice_overlap_check.py`` (same content minus the marks)
  so the brief's CHECK line ``python tools/test_slice_overlap_check.py``
  runs there too; the ``__main__`` runner at the bottom delegates to
  pytest with ``--runxfail`` and supports script mode.

RESULTS (this branch, tool not landed): this file 1 passed (anchor),
13 xfailed; full suite ``3651 passed, 6 skipped, 113 xfailed`` (checker
sub-agent re-run). With the READY-PATCH tool temporarily created
verbatim from ``cc4c28e``: ``--selftest`` 15 of 15, all 14 tests pass
(``--runxfail``; without it the 13 tool tests XPASS(strict) - the
patch-landed signal), script mode 14 of 14; then the temporary
``tools/`` files were removed, restoring the test-only branch. Red
first: without the tool all 13 tool tests fail on the missing-file
guard under ``--runxfail`` (1 anchor passes). Real-shape run
(synthetic-but-realistic umbrella-shaped briefs built at
``/tmp/opencode/slice43/realshape``, said so per Done-when 5):
git42-shaped + git43-shaped briefs are disjoint -> exact claims
``tools/row_yield_report.py, tools/test_row_yield_report.py`` vs
``tools/slice_overlap_check.py, tools/test_slice_overlap_check.py``,
overlaps 0, exit 0; the same pair with brief43b also claiming
``tools/row_yield_report.py`` -> ``OVERLAP tools/row_yield_report.py``,
overlaps 1, exit 1 (DW3 recorded both ways).
"""

import os
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'slice_overlap_check.py')
PATCH = "READY-PATCH pending: tools/slice_overlap_check.py not yet landed (burst_lander FIX round 3)"

xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

REQUIRED = ("Intent", "Other open rows", "EXISTING", "KEEP",
            "CHANGE ONLY", "Done when", "CHECK")


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the interpreter's
    # own "can't open file" rc=2 before the READY-PATCH tool lands.
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args],
                          capture_output=True, text=True, timeout=60)


def write(tmp, name, text):
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    return p


def _brief(change_only_lines, headings=REQUIRED):
    """Build a synthetic brief with the given headings and CHANGE ONLY lines."""
    text = "# Synthetic brief\n"
    for heading in headings:
        text += f"\n## {heading}\n"
        if heading == "CHANGE ONLY":
            text += "\n".join(change_only_lines) + "\n"
        else:
            text += "Synthetic body text.\n"
    return text


BRIEF_A = _brief([
    "- tools/slice_overlap_check.py",
    "- tools/test_slice_overlap_check.py — its tests",
])
BRIEF_B = _brief([
    "- tools/slice_overlap_check.py (new)",
    "- tools/other_tool.py",
])


def run_cli(texts):
    """Write synthetic briefs to a temp dir and run the tool CLI on them."""
    with tempfile.TemporaryDirectory() as tmp:
        paths = [write(tmp, f"brief_{i}.md", t) for i, t in enumerate(texts)]
        return run_tool(*paths)


def test_hand_recomputed_overlap_anchor():
    """Anchor (passes without the tool): the hand values the tool tests
    assert, recomputed with plain set/prefix logic."""
    claims_a = {"tools/slice_overlap_check.py", "tools/test_slice_overlap_check.py"}
    claims_b = {"tools/slice_overlap_check.py", "tools/other_tool.py"}
    assert claims_a & claims_b == {"tools/slice_overlap_check.py"}
    assert not ({"tools/alpha.py", "tests/test_alpha.py"}
                & {"tools/beta.py", "tests/test_beta.py"})
    # Directory prefix: "tools" is a prefix of "tools/alpha.py", reported
    # path is the more specific (longer) claim.
    assert "tools/alpha.py".startswith("tools" + "/")


@xfail_patch
def test_selftest():
    r = run_tool('--selftest')
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'slice_overlap_check selftest: 15 of 15' in r.stdout


@xfail_patch
def test_headings_and_claims_hand_recomputed():
    r = run_cli([BRIEF_A])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'headings present: ' + ', '.join(REQUIRED) in r.stdout
    assert 'headings missing: (none)' in r.stdout
    assert ('claims: tools/slice_overlap_check.py, '
            'tools/test_slice_overlap_check.py') in r.stdout


@xfail_patch
def test_missing_headings_hand_recomputed():
    # Only Intent, CHANGE ONLY, Done when, CHECK present -> the other
    # three missing, in required order; exit stays 0 (single brief).
    truncated = _brief(["- tools/alpha.py"],
                       headings=("Intent", "CHANGE ONLY", "Done when", "CHECK"))
    r = run_cli([truncated])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'headings present: Intent, CHANGE ONLY, Done when, CHECK' in r.stdout
    assert 'headings missing: Other open rows, EXISTING, KEEP' in r.stdout


@xfail_patch
def test_overlap_exact_path_exit_1():
    # DW3 planted overlap: exactly one shared claim -> exit 1.
    r = run_cli([BRIEF_A, BRIEF_B])
    assert r.returncode == 1, r.stdout + r.stderr
    assert 'overlaps: 1' in r.stdout
    assert 'OVERLAP tools/slice_overlap_check.py' in r.stdout


@xfail_patch
def test_disjoint_pair_exit_0():
    # DW3 disjoint pair: sibling files, no shared path -> exit 0.
    a = _brief(["- tools/alpha.py", "- tests/test_alpha.py"])
    b = _brief(["- tools/beta.py", "- tests/test_beta.py"])
    r = run_cli([a, b])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'overlaps: 0' in r.stdout


@xfail_patch
def test_directory_claim_overlaps_file_under_it():
    a = _brief(["- tools/"])
    b = _brief(["- tools/alpha.py"])
    r = run_cli([a, b])
    assert r.returncode == 1, r.stdout + r.stderr
    assert 'OVERLAP tools/alpha.py' in r.stdout


@xfail_patch
def test_path_token_shapes():
    text = _brief(["- `tools/gamma.py` + tools/delta.py.",
                   "- ./tools/epsilon.py, plain words here"])
    r = run_cli([text])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'claims: tools/gamma.py, tools/delta.py, tools/epsilon.py' in r.stdout


@xfail_patch
def test_colon_label_shape_and_files_section():
    # superleader colon briefs (superleader/brief.py) use INTENT:/OPEN ROWS:/FILES:
    text = ("INTENT: build a thing\nOPEN ROWS: none\nDONE WHEN: tests pass\n"
            "FILES: tools/alpha.py, tests/test_alpha.py\nCHECK: python -m pytest -q\n")
    r = run_cli([text])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'claims: tools/alpha.py, tests/test_alpha.py' in r.stdout
    assert 'headings missing: EXISTING, KEEP, CHANGE ONLY' in r.stdout


@xfail_patch
def test_glob_claim_is_its_directory_prefix():
    # Module docstring promise: tools/*.py claims tools, which overlaps
    # any file under tools/.
    glob_brief = _brief(["- tools/*.py", "- studies/*.md"])
    r = run_cli([glob_brief])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'claims: tools, studies' in r.stdout
    other = _brief(["- tools/alpha.py"])
    r = run_cli([glob_brief, other])
    assert r.returncode == 1, r.stdout + r.stderr
    assert 'OVERLAP tools/alpha.py' in r.stdout


@xfail_patch
def test_bold_label_brief_shape():
    # MASTER_GOAL: brief parts appear as level-2 headings or bold labels.
    text = ("# Brief\n"
            "**Intent:** build the thing for the fleet today now please\n"
            "**Other open rows:** none\n"
            "**EXISTING:** nothing yet\n"
            "**KEEP:** fleet repo only\n"
            "**CHANGE ONLY:** tools/bold_tool.py\n"
            "**Done when:** tests pass\n"
            "**CHECK:** python -m pytest -q\n")
    r = run_cli([text])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'headings present: ' + ', '.join(REQUIRED) in r.stdout
    assert 'headings missing: (none)' in r.stdout
    assert 'claims: tools/bold_tool.py' in r.stdout


def _realistic_brief(path, test_path):
    """Umbrella-shaped brief: long CHANGE ONLY prose line mentioning .md paths."""
    return (
        "# SL-GOAL tools: build one fleet tool\n"
        "## Intent\nBuild ONE new fleet tool end to end with tests.\n"
        "## Other open rows\nSiblings own their named tools.\n"
        "## EXISTING\n- Leader brief markdown files for this tool.\n"
        "## KEEP\n- Fleet repo only; synthetic fixtures only.\n"
        "## CHANGE ONLY\n"
        f"- gitNN: {path} + {test_path} — input: brief .md paths "
        "(argv); output: per-brief headings present/missing.\n"
        "## Done when\n1. --selftest proves the computation.\n"
        "## CHECK\npython tools/x.py --selftest\n"
    )


@xfail_patch
def test_realistic_disjoint_pair_has_no_prose_claims():
    # Hand-recomputed: the only claims are the two named paths per brief;
    # ".md" and "present/missing" are prose, not territory (the defect
    # round 2 fixed: counting them faked an overlap between siblings).
    a = _realistic_brief("tools/alpha_tool.py", "tools/test_alpha_tool.py")
    b = _realistic_brief("tools/beta_tool.py", "tools/test_beta_tool.py")
    r = run_cli([a, b])
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'claims: tools/alpha_tool.py, tools/test_alpha_tool.py' in r.stdout
    assert 'claims: tools/beta_tool.py, tools/test_beta_tool.py' in r.stdout
    assert 'overlaps: 0' in r.stdout


@xfail_patch
def test_no_files_is_usage_exit_2():
    r = run_tool()
    assert r.returncode == 2, r.stdout + r.stderr


@xfail_patch
def test_unreadable_brief_exit_2():
    with tempfile.TemporaryDirectory() as tmp:
        missing = os.path.join(tmp, 'nope.md')
        r = run_tool(missing)
    assert r.returncode == 2, r.stdout + r.stderr
    assert 'cannot read' in r.stderr


if __name__ == '__main__':
    raise SystemExit(pytest.main(
        [__file__, '-q', '--runxfail', '-p', 'no:cacheprovider']))
