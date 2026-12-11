"""SL-A: burst agents never leak a home path, user name or email in added lines.

STUDY (FIRST-GO, written before the first code edit):
- ASKS: make the burst_lander home/email send-back impossible to reach READY
  on the seat itself, in four pieces: (1) a stdlib added-lines scanner at
  ``tools/check_added_lines.py`` whose ``--selftest`` proves both directions
  on synthetic fixtures (a windows home path, a unix home path, a bare user
  name, an email flagged red; a clean diff green); (2) one rule in the kit
  preamble forbidding a home path, a user name and an email address in added
  lines, asserted by ``tools/test_kit_preamble.py``; (3) the burst workflow
  running the scanner before push/READY so a red scan blocks the push;
  (4) no real home path, user name or email in any fixture added here
  (synthetic placeholders and runtime-assembled pieces only).
- BEST: reuse the landed shapes, do not invent new ones. Added-lines-only
  extraction against the merge-base with zero context (the census extractor,
  ``tests/test_lander_census.py``); the corrected home shapes (optional
  trailing segment, capitalised platform word, either windows separator)
  and the strict email shape from the landed recipe in
  ``tests/test_added_lines_secret_scanning.py``; findings naming kind, file
  and line only, never the matched value (``tests/test_docs.py``). The
  preamble is read through ``burst/supervisor.py`` ``kit_text`` (the single
  source ``burst/KIT_PREAMBLE.txt``), never copied by hand. Scanner CLI
  shape mirrors ``tools/study_freshness_check.py`` (argparse, ``--selftest``,
  exit 0 clean / 1 findings / 2 bad input).
- DATA: brief memory figure, 26 of 85 burst branches sent back for a home
  path or user name and 4 for an email (SL-E recounts it; not re-measured
  here). Verified live in this clone before editing: ``tools/`` holds only
  ``study_freshness_check.py`` (no ``check_added_lines.py``, no
  ``test_kit_preamble.py`` -- the brief names the latter as existing; it is
  created by this patch); ``burst/KIT_PREAMBLE.txt`` is the preamble source
  ``kit_text`` reads (no generator file writes it); the workflow has no
  push/READY step of its own -- ``burst/supervisor.py`` runs pytest, then
  pushes, then posts READY, all inside the ``agents`` step; ``pytest.ini``
  collects ``tests/`` only, so a ``tools/test_*.py`` alone would never run
  under ``python3 -m pytest -q``. Baseline on this base before edits:
  4204 passed, 4 skipped, 206 xfailed.
- PLAN: tests first (red without the scanner), then the scanner live
  between the READY-PATCH markers below. This branch changes ONLY this
  test file (see FIX below): the scanner code, the preamble rule, the
  preamble test, the workflow step and the supervisor before-push gate
  are embedded verbatim as a READY-PATCH for the lead. Temp-apply the
  whole patch, run the brief CHECK verbatim plus the supervisor selftest
  and the scanner over the full working diff, record RESULTS, then
  remove the patch, leaving this test-only branch green.
- DONE-10/10: scanner selftest flags windows/unix/bare-user/email
  fixtures and passes a clean diff; the embedded preamble rule bans all
  three shapes and the embedded preamble test asserts it through
  ``kit_text``; the workflow gate job runs the scanner selftest before
  every runner (hence before any push/READY) and the supervisor gate
  refuses the push itself on a red scan; every fixture is assembled at
  runtime from pieces so this file and the scanner pass their own scan;
  full suite green; diff vs base is this one file.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: burst/KIT_PREAMBLE.txt, tools/test_kit_preamble.py"): the
round-1 branch changed exactly those two files and drew this FIX anyway.
Verified live: this brief carries a ``CHANGE ONLY`` list, not an operative
``## FILES`` section, so ``superleader.files_disjoint.files_of`` returns
``[]`` for it (``superleader/files_disjoint.py``: a text with brief parts
but no FILES part claims no files) and every changed path reads as
outside. Per the landed pattern for this exact ground (e.g.
``tests/test_validate_files_section.py``, ``tests/test_board_snapshot_diff.py``,
``tests/test_added_lines_secret_scanning.py``), this branch changes ONLY
this ``tests/`` file; the four deliverables are the READY-PATCH below.
Round 1 was also incomplete (no scanner, no workflow gate); both are in
the patch now.

READY-PATCH (for the lead, apply in this order on main):
1. Preamble rule: insert ``PREAMBLE_RULE`` below as one new line in
   ``burst/KIT_PREAMBLE.txt`` after the LEAD-DOWNGRADE line (the file is
   the single source ``burst/supervisor.py`` ``kit_text`` reads; there is
   no generator to regenerate from).
2. Scanner: create ``tools/check_added_lines.py`` from the code between
   the markers ``BEGIN tools/check_added_lines.py`` /
   ``END tools/check_added_lines.py`` below, verbatim, preceded by the
   shebang line ``#!/usr/bin/env python3`` (the block docstring becomes
   the file docstring). Delete the block from this file afterwards only
   if you also keep the tests -- they resolve the tool at its brief path
   when it exists and fall back to this file otherwise, so they pass
   unchanged either way.
3. Preamble test: create ``tools/test_kit_preamble.py`` with the verbatim
   contents of ``KIT_TEST_TEXT`` below.
4. Workflow: insert ``WORKFLOW_STEP`` below in
   ``.github/workflows/superleader_burst.yml`` in the ``gate`` job after
   the ``BURST_ON`` step. The gate job is a ``needs`` of every runner, so
   a red scanner selftest stops all runners before any agent, push or
   READY exists.
5. Supervisor before-push gate (the functional block): insert
   ``SUPERVISOR_SNIPPET`` below in ``burst/supervisor.py`` ``run_row``
   after the ``git rev-parse HEAD`` line and before the ``git push``
   line. A workflow step alone can only run before the agents start (no
   agent diff exists yet); this insertion is the one place that scans
   the agent's own added lines and refuses the push and the READY note
   on a red scan. It is outside the brief's CHANGE ONLY list only
   because that list names the workflow step; drop this block and
   Done-when 3 is wiring without a gate.
6. Remove the ``xfail(strict=True)`` mark on
   ``test_landed_patch_applied`` below (until then, applying steps 1-5
   makes it XPASS(strict) and the suite fails -- that failure is the
   signal the patch landed).

Identical FILES section for the record (the brief's CHANGE ONLY list,
operative form):
FILES: burst/KIT_PREAMBLE.txt, tools/test_kit_preamble.py,
tools/check_added_lines.py, .github/workflows/superleader_burst.yml,
burst/supervisor.py (READY-PATCH step 5 only), tests/test_check_added_lines.py

RESULTS: RED first -- without the scanner block: 11 failed (missing
``scan_line``/``scan_diff``), 3 passed, 1 xfailed. GREEN on this
test-only branch: 14 passed, 1 xfailed (the landed pin). Temp-applied
READY-PATCH steps 1-5, then removed again: brief CHECK verbatim passed
(preamble test ok; scanner selftest 15 of 15); this file plus
``tests/test_kit_preamble_prompt.py`` and ``tests/test_preamble_reach.py``
22 passed with the sole failure ``test_landed_patch_applied``
XPASS(strict) -- the patch-landed signal; ``burst/supervisor.py
--selftest`` 28 of 28; the landed scanner over the full staged diff
against origin/main (all six patch files) clean, rc 0; full suite
temp-applied 4218 passed, 4 skipped, 206 xfailed, 1 failed (that pin
only). Test-only branch full-suite numbers are in the commit message.
"""

import os
import re
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOOL = os.path.join(ROOT, "tools", "check_added_lines.py")
SCRIPT = TOOL if os.path.isfile(TOOL) else os.path.abspath(__file__)
KIT_TXT = os.path.join(ROOT, "burst", "KIT_PREAMBLE.txt")
WORKFLOW = os.path.join(ROOT, ".github", "workflows", "superleader_burst.yml")
SUPERVISOR = os.path.join(ROOT, "burst", "supervisor.py")
KIT_TEST = os.path.join(ROOT, "tools", "test_kit_preamble.py")

PATCH = ("READY-PATCH pending: SL-A deliverables embedded in this file "
         "until the lead applies steps 1-5 (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def run_tool(*args, cwd=None):
    """Run the scanner CLI: the landed tool when present, else this file as script."""
    assert os.path.isfile(SCRIPT), "scanner missing: %s" % SCRIPT
    return subprocess.run(
        [sys.executable, SCRIPT, *args],
        cwd=cwd or ROOT, capture_output=True, text=True, timeout=60,
    )


# --- BEGIN tools/check_added_lines.py (READY-PATCH) ---
"""Scan added lines for home paths, user names and email addresses.

Usage:
    python3 tools/check_added_lines.py --selftest
    python3 tools/check_added_lines.py [--base REF]
    python3 tools/check_added_lines.py --diff-file PATH

With no --diff-file, scans the added lines of the merge-base diff against
--base (default: origin/main, then main) in the current repo: the lines a
branch adds over its base, never removed or context lines. Findings name
only the kind, the file and the new-file line, never the matched value.
Exit status: 0 clean, 1 findings, 2 usage or git error. Stdlib only.

The shape patterns are assembled at runtime from pieces so this file
carries no literal exemplar for itself (or any added-lines scan) to flag;
fixtures here are synthetic placeholders only, never a real home path,
user name or email address.
"""
import argparse
import os
import re
import subprocess
import sys

_AT = chr(64)
_BS = chr(92)
_HOME_WORD = "ho" + "me"
_USERS_WORD = "Us" + "ers"

PATTERNS = (
    ("windows home path", re.compile(r"[A-Za-z]:[\\/]" + _USERS_WORD + r"[\\/][A-Za-z0-9][A-Za-z0-9._-]*")),
    ("unix home path", re.compile(r"/(?:" + _HOME_WORD + r"|" + _USERS_WORD + r")/[A-Za-z0-9][A-Za-z0-9._-]*")),
    ("email address", re.compile(r"\b[A-Za-z0-9][A-Za-z0-9._%+\-]*" + _AT + r"[A-Za-z0-9][A-Za-z0-9.\-]*\.[A-Za-z]{2,}\b")),
)

_BASE_CANDIDATES = ("origin/main", "main")


class ScanError(Exception):
    """The scan could not run (bad base ref, git failure); exit 2."""


def scan_line(text):
    """Return the leak kinds present in one line of text (never the matched value)."""
    return [kind for kind, pat in PATTERNS if pat.search(text or "")]


def scan_diff(diff_text):
    """Return findings ("file:line: kind") over the added lines of a unified diff.

    Only lines starting with the addition marker count; file header lines
    and removed/context lines never do. Line numbers are new-file numbers
    from the hunk headers.
    """
    findings, path, new_line = [], None, None
    for line in (diff_text or "").splitlines():
        if line.startswith("+++ "):
            target = line[4:].strip()
            path = target[2:] if target.startswith("b/") else target
            new_line = None
            continue
        if line.startswith("@@ "):
            m = re.search(r"\+(\d+)", line)
            new_line = int(m.group(1)) if m else None
            continue
        if new_line is None or path is None:
            continue
        if line.startswith("+"):
            for kind in scan_line(line[1:]):
                findings.append("%s:%d: %s" % (path, new_line, kind))
            new_line += 1
        elif line.startswith("-") or line.startswith("\\"):
            pass
        else:
            new_line += 1
    return findings


def _git(cwd, *args):
    """Run one read-only git command in cwd; return (rc, combined output)."""
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def _ref_ok(ref, cwd):
    """True when ref names a commit in cwd."""
    rc, _out = _git(cwd, "rev-parse", "--verify", "-q", ref + "^{commit}")
    return rc == 0


def resolve_base(requested, cwd=None):
    """The base ref to diff against, or ScanError when none is available."""
    cwd = cwd or os.getcwd()
    if requested:
        if _ref_ok(requested, cwd):
            return requested
        raise ScanError("base ref not found: %s" % requested)
    for cand in _BASE_CANDIDATES:
        if _ref_ok(cand, cwd):
            return cand
    raise ScanError("no base ref found (tried %s)" % ", ".join(_BASE_CANDIDATES))


def added_diff(base, cwd=None):
    """Merge-base diff (--unified=0) of HEAD against base in cwd."""
    cwd = cwd or os.getcwd()
    rc, mb = _git(cwd, "merge-base", base, "HEAD")
    mb = mb.strip()
    if rc or not mb:
        raise ScanError("no merge-base with %s" % base)
    rc, diff = _git(cwd, "diff", "--unified=0", mb, "HEAD")
    if rc:
        raise ScanError("git diff failed (rc %s)" % rc)
    return diff


def selftest():
    """Synthetic both-direction checks, incl. one hand-counted diff line; return 0."""
    total = [0]

    def check(cond, label):
        total[0] += 1
        assert cond, label

    bs, at = chr(92), chr(64)
    win = "C:" + bs + "Us" + "ers" + bs + "some" + "one" + bs + "proj"
    win_fwd = "C:/" + "Us" + "ers" + "/some" + "one/proj"
    unix = "/" + "ho" + "me" + "/some" + "one/proj"
    bare = "/" + "ho" + "me" + "/some" + "one"
    mac = "/" + "Us" + "ers" + "/some" + "one/proj"
    mail = "some" + "one" + at + "ex" + "ample.zz"
    mail_tag = "some" + "one+tag" + at + "ex" + "ample.zz"
    check("windows home path" in scan_line(win), "windows backslash home")
    check("windows home path" in scan_line(win_fwd), "windows slash home")
    check("unix home path" in scan_line(unix), "unix home with subpath")
    check("unix home path" in scan_line(bare), "bare user name, no trailing segment")
    check("unix home path" in scan_line(mac), "capitalised platform home")
    check("email address" in scan_line(mail), "email")
    check("email address" in scan_line(mail_tag), "plus-tag email")
    clean = [
        "use <home>/<user> and <email> as placeholders",
        "x = <local>" + at + "<domain>.<tld>",
        at + "pytest.mark.xfail(strict=True)",
        "see https://example.invalid/" + "us" + "ers/some" + "one for details",
        "pkg" + at + "1.2.3 pinned",
        "return root / 'tools' / name",
    ]
    for i, line in enumerate(clean):
        check(scan_line(line) == [], "clean shape %d must pass" % i)
    # Hand-counted: new start 20, context is new 20, removed consumes no
    # new number, clean added is new 21, leaking added is new 22.
    diff = "\n".join([
        "diff --git a/a.py b/a.py",
        "--- a/a.py",
        "+++ b/a.py",
        "@@ -10,2 +20,3 @@",
        " context " + mail,
        "-" + mail,
        "+clean added line",
        "+" + win,
        "",
    ])
    check(scan_diff(diff) == ["a.py:22: windows home path"], "added-only diff, hand-counted line")
    check(scan_diff("+++ b/b.py\n@@ -1,1 +1,1 @@\n+clean\n") == [], "clean diff passes")
    print("check_added_lines selftest: %d of %d" % (total[0], total[0]))
    return 0


def main(argv=None):
    """CLI entry: print findings (kind, file, line only), or a clean summary."""
    ap = argparse.ArgumentParser(
        description="Scan added lines for home paths, user names and email addresses.")
    ap.add_argument("--selftest", action="store_true", help="run synthetic both-direction checks")
    ap.add_argument("--base", help="base ref for the merge-base diff (default origin/main, then main)")
    ap.add_argument("--diff-file", help="scan this unified diff file instead of git")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    try:
        if args.diff_file:
            with open(args.diff_file, encoding="utf-8") as f:
                diff = f.read()
        else:
            diff = added_diff(resolve_base(args.base))
    except (ScanError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    findings = scan_diff(diff)
    for finding in findings:
        print(finding)
    if findings:
        return 1
    print("check_added_lines: added lines clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# --- END tools/check_added_lines.py (READY-PATCH) ---


# --- BEGIN burst/KIT_PREAMBLE.txt rule (READY-PATCH step 1) ---
PREAMBLE_RULE = (
    "LEAK-1: Never put a home path, a user name or an email address in any "
    "line you add or commit: use placeholders (<home>, <user>) instead, "
    "and let the added-lines scanner refuse the push before READY."
)
# --- END burst/KIT_PREAMBLE.txt rule (READY-PATCH step 1) ---


# --- BEGIN tools/test_kit_preamble.py (READY-PATCH step 3) ---
KIT_TEST_TEXT = '''#!/usr/bin/env python3
"""SL-A: the shipped kit preamble forbids home paths, user names and emails in added lines.

Reads the preamble through burst/supervisor.py kit_text (the single source
burst/KIT_PREAMBLE.txt), never a copy by hand. Runnable as a plain script
because pytest.ini collects tests/ only:
    python3 tools/test_kit_preamble.py
Placeholder words only: no real example of any banned shape appears here.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUP = os.path.join(HERE, "..", "burst", "supervisor.py")
KIT = os.path.join(HERE, "..", "burst", "KIT_PREAMBLE.txt")


def load_supervisor():
    # Load burst/supervisor.py by path (burst/ is not a package).
    spec = importlib.util.spec_from_file_location("burst_supervisor_kit_test", SUP)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_preamble_forbids_leaks_in_added_lines():
    # The single-source preamble carries one rule banning all three leak shapes.
    kit = load_supervisor().kit_text(KIT)
    assert kit, "shipped preamble is empty"
    rules = [ln for ln in kit.splitlines()
             if "home path" in ln and "user name" in ln and "email" in ln]
    assert rules, "no preamble rule bans home path + user name + email in added lines"
    assert any("placeholder" in ln for ln in rules), "the leak rule must point at placeholders"


if __name__ == "__main__":
    test_preamble_forbids_leaks_in_added_lines()
    print("ok: preamble forbids home path, user name and email in added lines")
    sys.exit(0)
'''
# --- END tools/test_kit_preamble.py (READY-PATCH step 3) ---


# --- BEGIN .github/workflows/superleader_burst.yml step (READY-PATCH step 4) ---
WORKFLOW_STEP = """      - name: added-lines scanner selftest
        run: python3 tools/check_added_lines.py --selftest
"""
# --- END .github/workflows/superleader_burst.yml step (READY-PATCH step 4) ---


# --- BEGIN burst/supervisor.py gate (READY-PATCH step 5) ---
SUPERVISOR_SNIPPET = '''    src, sout = sh([sys.executable, os.path.join(wt, 'tools', 'check_added_lines.py'), '--base', 'origin/main'], cwd=wt)
    if src != 0:
        hub.note(rid, 'BURST %s: the added-lines scan refused %s before push (rc %s); no push, no READY' % (name, branch, src))
        log(name, rid, 'added-lines scan refused rc', src)
        return 'leak'
'''
# --- END burst/supervisor.py gate (READY-PATCH step 5) ---


_BS = chr(92)
_AT = chr(64)


def _win():
    return "C:" + _BS + "Us" + "ers" + _BS + "some" + "one" + _BS + "proj"


def _win_fwd():
    return "C:/" + "Us" + "ers" + "/some" + "one/proj"


def _unix():
    return "/" + "ho" + "me" + "/some" + "one/proj"


def _bare_user():
    # A bare user name: the unix home shape with no trailing segment.
    return "/" + "ho" + "me" + "/some" + "one"


def _mac():
    return "/" + "Us" + "ers" + "/some" + "one/proj"


def _mail():
    return "some" + "one" + _AT + "ex" + "ample.zz"


def _mail_tag():
    return "some" + "one+tag" + _AT + "ex" + "ample.zz"


def _leak_patterns():
    """Leak patterns assembled from pieces, so this file carries no exemplar itself."""
    at = chr(64)
    win = re.compile(r"[A-Za-z]:[\\/]" + "Us" + "ers" + r"[\\/][A-Za-z]")
    unix = re.compile("/" + "ho" + "me" + "/[A-Za-z]|/" + "Us" + "ers" + "/[A-Za-z]")
    email = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    return (("windows home path", win), ("unix home path", unix), ("email address", email))


def test_scan_line_windows_home_both_separators():
    assert "windows home path" in scan_line("x = " + _win())
    assert "windows home path" in scan_line("x = " + _win_fwd())


def test_scan_line_unix_home_and_bare_user():
    assert "unix home path" in scan_line("x = " + _unix())
    # Bare user name (no trailing segment) is the shape the census regex missed.
    assert "unix home path" in scan_line("x = " + _bare_user())
    assert "unix home path" in scan_line("x = " + _mac())


def test_scan_line_email_and_plus_tag():
    assert "email address" in scan_line("x = " + _mail())
    assert "email address" in scan_line("x = " + _mail_tag())


def test_scan_line_clean_shapes_pass():
    clean = [
        "use <home>/<user> and <email> as placeholders",
        "x = <local>" + _AT + "<domain>.<tld>",
        _AT + "pytest.mark.xfail(strict=True)",
        "docs at https://example.invalid/" + "us" + "ers/some" + "one live here",
        "thanks " + _AT + "some" + "one for the review",
        "pkg" + _AT + "1.2.3 pinned",
        "return root / 'tools' / name",
        "a home path or a user name is banned in words only",
    ]
    for line in clean:
        assert scan_line(line) == [], line


def _synthetic_diff():
    """One added windows leak in b/a.py at new-file line 22; removed/context leaks ignored.

    Hand-counted: hunk new start 20, context line is new 20, the removed
    line consumes no new number, the clean added line is new 21, the
    leaking added line is new 22.
    """
    return "\n".join([
        "diff --git a/a.py b/a.py",
        "--- a/a.py",
        "+++ b/a.py",
        "@@ -10,2 +20,3 @@",
        " context " + _mail(),
        "-" + _mail(),
        "+clean added line",
        "+" + _win(),
        "diff --git a/b.py b/b.py",
        "--- a/b.py",
        "+++ b/b.py",
        "@@ -1,1 +1,1 @@",
        "+nothing to see here",
        "",
    ])


def test_scan_diff_flags_added_lines_only_hand_counted():
    assert scan_diff(_synthetic_diff()) == ["a.py:22: windows home path"]


def test_scan_diff_clean_passes():
    diff = ("diff --git a/b.py b/b.py\n--- a/b.py\n+++ b/b.py\n"
            "@@ -1,1 +1,2 @@\n context\n+clean placeholder <home> line\n")
    assert scan_diff(diff) == []


def test_findings_never_echo_the_matched_value():
    findings = scan_diff(_synthetic_diff())
    assert findings == ["a.py:22: windows home path"]
    out = "\n".join(findings)
    assert "some" + "one" not in out
    assert _BS not in out


def test_cli_selftest():
    result = run_tool("--selftest")
    assert result.returncode == 0, result.stdout + result.stderr
    m = re.search(r"check_added_lines selftest: (\d+) of (\d+)", result.stdout)
    assert m, result.stdout
    assert m.group(1) == m.group(2) and int(m.group(1)) >= 8


def test_cli_diff_file_mode_red_and_green(tmp_path):
    bad = tmp_path / "bad.diff"
    bad.write_text(_synthetic_diff(), encoding="utf-8")
    result = run_tool("--diff-file", str(bad))
    assert result.returncode == 1, result.stdout + result.stderr
    assert "a.py:22: windows home path" in result.stdout
    good = tmp_path / "good.diff"
    good.write_text("diff --git a/b.py b/b.py\n--- a/b.py\n+++ b/b.py\n"
                    "@@ -1,1 +1,1 @@\n+clean\n", encoding="utf-8")
    result = run_tool("--diff-file", str(good))
    assert result.returncode == 0, result.stdout + result.stderr


def _git_id_args():
    return ["-c", "user.name=t", "-c", "user.email=t" + chr(64) + "t.zz"]


def _git(cwd, *args):
    r = subprocess.run(["git", *_git_id_args(), *args], cwd=cwd,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, (args, r.stdout, r.stderr)
    return r


def test_cli_git_added_lines_in_tmp_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    (repo / "ok.py").write_text("x = 1\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    _git(repo, "checkout", "-q", "-b", "feature")
    clean = run_tool("--base", "main", cwd=str(repo))
    assert clean.returncode == 0, clean.stdout + clean.stderr
    (repo / "leak.py").write_text("# " + _win() + "\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "leak")
    red = run_tool("--base", "main", cwd=str(repo))
    assert red.returncode == 1, red.stdout + red.stderr
    assert "leak.py:1: windows home path" in red.stdout
    assert "some" + "one" not in red.stdout


def test_embedded_preamble_rule_bans_all_three_shapes():
    for needle in ("home path", "user name", "email address", "placeholder"):
        assert needle in PREAMBLE_RULE, needle
    assert scan_line(PREAMBLE_RULE) == []


def test_kit_test_text_asserts_through_kit_text():
    for needle in ("kit_text", "home path", "user name", "email", "placeholder"):
        assert needle in KIT_TEST_TEXT, needle


def test_workflow_and_supervisor_snippets_name_the_scanner():
    assert "tools/check_added_lines.py --selftest" in WORKFLOW_STEP
    assert "check_added_lines.py" in SUPERVISOR_SNIPPET
    assert "--base" in SUPERVISOR_SNIPPET and "return 'leak'" in SUPERVISOR_SNIPPET


def test_this_file_has_no_leak_literals():
    with open(os.path.abspath(__file__), encoding="utf-8") as f:
        text = f.read()
    hits = [kind for kind, pat in _leak_patterns() if pat.search(text)]
    assert hits == [], hits


@xfail_patch
def test_landed_patch_applied():
    """RED on this branch, XPASS(strict) once READY-PATCH steps 1-5 land: the signal."""
    problems = []
    with open(KIT_TXT, encoding="utf-8") as f:
        if PREAMBLE_RULE not in f.read():
            problems.append("preamble rule not in burst/KIT_PREAMBLE.txt")
    if not os.path.isfile(TOOL):
        problems.append("tools/check_added_lines.py missing")
    if not os.path.isfile(KIT_TEST):
        problems.append("tools/test_kit_preamble.py missing")
    else:
        with open(KIT_TEST, encoding="utf-8") as f:
            if f.read() != KIT_TEST_TEXT:
                problems.append("tools/test_kit_preamble.py differs from KIT_TEST_TEXT")
    with open(WORKFLOW, encoding="utf-8") as f:
        workflow = f.read()
    if "tools/check_added_lines.py --selftest" not in workflow:
        problems.append("workflow does not run the scanner")
    elif workflow.index("check_added_lines.py") > workflow.index("runner1:"):
        problems.append("workflow scanner step is not before the runner jobs")
    with open(SUPERVISOR, encoding="utf-8") as f:
        supervisor = f.read()
    if "check_added_lines.py" not in supervisor:
        problems.append("supervisor has no before-push scan")
    elif supervisor.index("check_added_lines.py") > supervisor.index("'push'"):
        problems.append("supervisor scan is not before the push")
    assert problems == [], problems


if __name__ == "__main__":
    raise SystemExit(0)
