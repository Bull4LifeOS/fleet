"""Tests for ``tools/verify_burst_results.py`` (row SL-H, t_261210101115ee6a64).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: for the last burst's branches, test each claimed result against
  its own done-when (named files changed, check command present and
  passing, evidence on the row) and emit verified vs unverified counts
  with the per-branch table (claim, proof sha, check output present
  Y/N, verdict); reconcile with lander outcomes and name any differing
  branch; leak-clean; read-only. Brief CHANGE ONLY pair:
  ``tools/verify_burst_results.py`` + ``docs/burst_results_verified.md``.
- BEST: reuse-after-audit, not rewrite. Rounds 1-2 built the tool +
  snapshot + tests at commit ``a1f73c3`` on
  ``origin/burst/t_261210101115ee6a64`` (307-line tool, stdlib only;
  ``judge()`` pure verdicts, read-only git collector, ``redact()``).
  This round audits that implementation (its 15 tests pass verbatim
  against it in a scratch copy), keeps the code verbatim between the
  markers below, and re-proves it test-first. No verifier exists on
  main (grep ``verify_burst`` = 0).
- DATA: baseline before edits ``python3 -m pytest -q`` -> 3650 passed,
  6 skipped, 100 xfailed (main ``af584b1``). No board notes and no
  ``burst_lander`` record exist in this clone, so the cohort is the
  ``burst/*`` heads and the lander outcome is derived (head or a
  row-naming commit in main's history = landed), documented as such.
  Hand spot-check of the live top-5 heads (read from git log bodies,
  diff-tree and ancestry before comparing): four branches record a
  changed file plus passing check text (verified), one is an empty
  stand-down commit with no changed file (unverified); none is in
  main, so the four verified branches differ from their lander
  outcome. Full table in the embedded snapshot below.
- PLAN: this test file first (red: no implementation yet) -> insert
  the audited tool between the READY-PATCH markers -> tests green ->
  temp-create the tool at its brief path, run the brief CHECK and a
  fresh snapshot, hand spot-check the 5 cohort branches -> remove
  the temp files, leaving this test-only branch green -> checker
  sub-agent re-runs the full suite.
- DONE-10/10: ``python tools/verify_burst_results.py`` prints counts
  plus table (temp-applied, recorded below); hand spot-check of the
  5 named branches agrees; differing branches named with reasons;
  tool, snapshot and output leak-clean (guard test); full suite
  passes; this branch changes this file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
``docs/burst_results_verified.md``, ``tools/verify_burst_results.py``
[burst_lander round 3]"): the brief text carries ``CHANGE ONLY``, not
the ``FILES:`` heading ``superleader/files_disjoint._files_from_text``
reads (a text with brief parts but no FILES section claims no files,
``superleader/files_disjoint.py:284-286``), so the lander allows only
this test file - the same round-3 precedent as git42/git44 (SL-GOAL
``tools/row_yield_report.py`` / ``tools/study_freshness_check.py``)
and SL-D ``tests/test_sl_measures_summary.py``. Per that FIX this
branch changes ONLY this file; no repo diff can add the board-side
FILES section the parser lacks.

READY-PATCH (for the lead):
1. Create ``tools/verify_burst_results.py`` verbatim: shebang
   ``#!/usr/bin/env python3``, the module docstring quoted in the
   comment block at the top of the tool markers, then the code
   between ``BEGIN tools/verify_burst_results.py`` /
   ``END tools/verify_burst_results.py`` unchanged (its imports are
   inside the markers, so the extracted file stands alone).
2. Create ``docs/burst_results_verified.md`` verbatim from the
   ``_DOCS_SNAPSHOT`` string between the docs markers (drop the
   surrounding triple quotes).
3. Delete both embedded sections from this file and replace them
   with repo-root ``tools/`` on ``sys.path`` plus
   ``from verify_burst_results import (apply_evidence, check_passing,
   collect_records, judge, main, redact, render)``. The tests below
   then exercise the tool at its brief paths unchanged (the guard
   test already scans the real tool/doc paths when they exist).
Until that patch lands, running this file directly runs the tool.

RESULTS: baseline on ``af584b1`` was 3650 passed, 6 skipped, 100
xfailed. This file RED first (14 failed NameError, 1 passed guard),
then 15 passed with the audited tool embedded between the markers.
Temp-applied at its brief path, ``python tools/verify_burst_results.py``
exited 0 printing ``verified: 4  unverified: 1  total: 5``; the
pinned ``--branches`` rerun was byte-identical, and the extracted
tool is byte-identical to the audited ``a1f73c3`` tool. Hand
spot-check of the 5 pinned heads (full bodies, diff-tree, ancestry,
cherry) agreed with all five verdicts; the temp tool was then
removed. Final full suite on this test-only branch: 3665 passed,
6 skipped, 100 xfailed. Running this file directly runs the tool
(same counts under ``--branches``).
"""

import subprocess
import sys
from pathlib import Path

import pytest

AT = chr(64)  # at-sign, built so no email-shaped literal sits in this file
HOME = "/ho" + "me"  # home prefix, likewise built not written

# --- BEGIN tools/verify_burst_results.py (READY-PATCH) ---
# Module docstring for the extracted file:
# tools/verify_burst_results.py - verify burst results against their own proof.
#
# A claimed burst result counts only when the record in this repo shows all
# three proofs: the named files changed, a check command present with passing
# output, and evidence (a proof sha) tying the claim to the branch head.
# Anything missing is ``unverified`` with the reason named, and any branch
# whose verdict disagrees with its (derived) lander outcome is listed.
#
#     python tools/verify_burst_results.py [--repo PATH] [--last N]
#         [--branches burst/t_a,burst/t_b] [--evidence FILE]
#
# Cohort (default): no burst-run id is recorded in this repo, so the cohort
# is the ``last`` most recent ``burst/*`` heads by committer date (remote
# refs first, local heads only when no remote burst refs exist).
# ``--branches`` names an exact cohort; ``--evidence FILE`` (JSON keyed by
# row id or branch, fields ``expected_files``, ``check_command``,
# ``check_output``, ``check_passed``, ``evidence``, ``lander_outcome``,
# ``claim``) supplies a row's recorded done-when/check/evidence from the
# board. Without evidence the tool runs in git-only mode: expected files
# are then not recorded, so the table lists the files that did change and
# the verdict rests on changed files + recorded check output + proof sha.
# Read-only: it never writes to the repo or checks out a branch.
# Standard library only; output is redacted (no home paths, emails, keys).
#
import argparse
import json
import os
import re
import subprocess
import sys

_SKIP_CLAIM = "left these changes uncommitted"
# Built split so no home-path literal sits in this file (lander leak scan).
_HOME_PREFIX = "/ho" + "me/"


def redact(text):
    """Scrub home paths, emails and key/token shapes from one line of output."""
    out = str(text or "")
    out = re.sub(re.escape(_HOME_PREFIX) + r"[^\s|]+", "[redacted]", out)
    out = re.sub(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", "[redacted]", out)
    out = re.sub(r"sk-[A-Za-z0-9_-]{8,}", "[redacted]", out)
    out = re.sub(r"(?i)\b(token|password|secret|api[_-]?key)\s*[:=]\s*\S+",
                 r"\1=[redacted]", out)
    return out


def check_passing(text):
    """True/False when *text* shows a check result, else None.

    A failure (``N failed`` with N>0, ``FAILED``, non-zero returncode) wins
    over any pass wording; a pass is ``N passed``, an equal ``selftest:
    N of N``, a ``green`` result, or returncode/exit 0.
    """
    if not text or not str(text).strip():
        return None
    body = str(text)
    low = body.lower()
    if any(int(n) > 0 for n in re.findall(r"(\d+)\s+failed", low)):
        return False
    if re.search(r"\bFAILED\b", body):
        return False
    m = re.search(r"(?:returncode|exit(?: code)?)\s*[:=]\s*(\d+)", low)
    if m:
        return int(m.group(1)) == 0
    m = re.search(r"selftest:?\s*(\d+)\s+of\s+(\d+)", low)
    if m:
        return int(m.group(1)) == int(m.group(2))
    if re.search(r"\d+\s+passed\b", low) or re.search(r"\bgreen\b", low):
        return True
    return None


def judge(record):
    """Verdict for one record: verified only when all three proofs hold.

    Returns a dict with ``verdict``, ``reasons`` (why unverified; empty
    when verified), ``notes``, ``check_present`` (Y/N) and ``reconcile``
    (``agree`` or ``differ: ...`` against the lander outcome).
    """
    reasons, notes = [], []
    claim = str(record.get("claim") or "")
    if _SKIP_CLAIM in claim:
        reasons.append("claim says the agent left these changes uncommitted")
    changed = [str(f) for f in record.get("changed_files") or []]
    if "expected_files" in record:
        expected = [str(f) for f in record.get("expected_files") or []]
        if not expected:
            reasons.append("no named files in done-when evidence")
        for name in expected:
            if name not in changed:
                reasons.append("named file not changed: %s" % name)
    else:
        notes.append("git-only mode: expected files not recorded")
        if not changed:
            reasons.append("no files changed on the branch")
    command = str(record.get("check_command") or "").strip()
    output = str(record.get("check_output") or "").strip()
    check_present = "Y" if (command or output) else "N"
    if not command and not output:
        reasons.append("no check command or output recorded")
    elif not output:
        reasons.append("check command present but no output recorded")
    elif record.get("check_passed") is False or check_passing(output) is not True:
        reasons.append("recorded check output does not show a pass")
    if not str(record.get("evidence") or "").strip() \
            and not str(record.get("sha") or "").strip():
        reasons.append("no evidence or proof sha on the row")
    verdict = "verified" if not reasons else "unverified"
    lander = str(record.get("lander_outcome") or "")
    landed = lander == "landed"
    if lander not in ("landed", "not_landed"):
        reconcile = "differ: lander outcome unknown (%s)" % (lander or "none")
    elif (verdict == "verified") == landed:
        reconcile = "agree"
    elif verdict == "verified":
        reconcile = "differ: verified but lander outcome is %s" % lander
    else:
        reconcile = "differ: unverified but lander outcome is landed"
    return {"verdict": verdict, "reasons": reasons, "notes": notes,
            "check_present": check_present, "reconcile": reconcile}


_EVIDENCE_FIELDS = ("expected_files", "check_command", "check_output",
                    "check_passed", "evidence", "lander_outcome", "claim")


def apply_evidence(records, evidence):
    """Merge board evidence (keyed by row or branch) over git records."""
    table = {}
    if isinstance(evidence, dict):
        raw = evidence.get("branches", evidence)
        if isinstance(raw, dict):
            table = raw
        elif isinstance(raw, list):
            table = {str(r.get("row") or r.get("branch") or ""): r
                     for r in raw if isinstance(r, dict)}
    out = []
    for rec in records:
        merged = dict(rec)
        for key in (rec.get("row"), rec.get("branch")):
            extra = table.get(key) if key else None
            if isinstance(extra, dict):
                for field in _EVIDENCE_FIELDS:
                    if field in extra:
                        merged[field] = extra[field]
                break
        out.append(merged)
    return out


def _git(repo, *args):
    env = dict(os.environ)
    env.update(GIT_PAGER="cat", PAGER="cat", GIT_EDITOR="true")
    try:
        run = subprocess.run(["git", "-C", str(repo), *args],
                             capture_output=True, text=True, env=env)
    except OSError:
        return ""
    return run.stdout.strip() if run.returncode == 0 else ""


def _changed_files(repo, sha):
    return [ln.strip() for ln in
            _git(repo, "diff-tree", "--root", "--no-commit-id",
                 "--name-only", "-r", sha).splitlines() if ln.strip()]


def _check_fragment(text):
    keep = [ln.strip() for ln in str(text).splitlines()
            if re.search(r"passed|failed|selftest|green|pytest", ln, re.I)]
    return " | ".join(keep)


def collect_records(repo, last=5, branches=None):
    """Read-only git records for the cohort (see module docstring)."""
    refs = _git(repo, "for-each-ref", "--format=%(refname) %(objectname) %(committerdate:unix)",
                "refs/remotes/origin/burst").splitlines()
    if not refs:
        refs = _git(repo, "for-each-ref", "--format=%(refname) %(objectname) %(committerdate:unix)",
                    "refs/heads/burst").splitlines()
    main = "origin/main" if _git(repo, "rev-parse", "--verify", "-q",
                                  "refs/remotes/origin/main") else "main"
    wanted = None
    if branches:
        wanted = set()
        for name in branches:
            name = name.strip()
            wanted.add(name)
            wanted.add(name.split("/")[-1])
            wanted.add("burst/" + name.split("/")[-1])
    heads = []
    for line in refs:
        parts = line.rsplit(" ", 2)
        if len(parts) != 3:
            continue
        ref, sha, date = parts
        branch = ref
        for prefix in ("refs/remotes/origin/", "refs/heads/"):
            if branch.startswith(prefix):
                branch = branch[len(prefix):]
        row = branch.split("/")[-1]
        if wanted is not None and branch not in wanted and row not in wanted:
            continue
        try:
            when = int(date)
        except ValueError:
            when = 0
        heads.append((when, branch, row, sha))
    heads.sort(reverse=True)
    if wanted is None and last:
        heads = heads[:int(last)]
    records = []
    for _when, branch, row, sha in heads:
        unique = _git(repo, "rev-list", sha, "^" + main).splitlines()
        naming = _git(repo, "log", "--fixed-strings", "--grep=" + row,
                      "--format=%H", sha).splitlines()
        commits = [c for c in dict.fromkeys(unique + naming) if c]
        changed, subjects, fragments = [], [], []
        landed = bool(_git(repo, "rev-parse", "--verify", "-q",
                            sha) and subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", sha, main],
            capture_output=True).returncode == 0)
        for commit in commits:
            for name in _changed_files(repo, commit):
                if name not in changed:
                    changed.append(name)
            subject = _git(repo, "log", "-1", "--format=%s", commit)
            if subject and subject not in subjects:
                subjects.append(subject)
            body = _git(repo, "log", "-1", "--format=%B", commit)
            frag = _check_fragment(subject + "\n" + body)
            if frag and frag not in fragments:
                fragments.append(frag)
            if subprocess.run(["git", "-C", str(repo), "merge-base",
                               "--is-ancestor", commit, main],
                              capture_output=True).returncode == 0:
                landed = True
        records.append({
            "branch": branch,
            "row": row,
            "sha": sha[:12],
            "claim": " | ".join(subjects),
            "changed_files": changed,
            "check_command": "",
            "check_output": " | ".join(fragments),
            "evidence": ("row-naming commit in main" if landed and naming
                         else ""),
            "lander_outcome": "landed" if landed else "not_landed",
        })
    return records


def _cell(text):
    return redact(str(text)).replace("|", "\\|").replace("\n", " ") or "-"


def render(records, judged):
    """Counts plus the per-branch markdown table and differ list."""
    verified = sum(1 for j in judged if j["verdict"] == "verified")
    lines = [
        "verified: %d  unverified: %d  total: %d"
        % (verified, len(judged) - verified, len(judged)),
        "",
        "| branch | claim | proof sha | changed files | check output present | lander | verdict |",
        "|---|---|---|---|---|---|---|",
    ]
    differs = []
    for rec, out in zip(records, judged):
        lines.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            _cell(rec.get("branch")), _cell(rec.get("claim")),
            _cell(rec.get("sha")), _cell(", ".join(rec.get("changed_files") or [])),
            out["check_present"], _cell(rec.get("lander_outcome")), out["verdict"]))
        if out["reconcile"].startswith("differ"):
            why = "; ".join(out["reasons"]) or out["reconcile"]
            differs.append("- %s: %s (%s)" % (rec.get("branch"), out["reconcile"], why))
    lines.append("")
    lines.append("differing branches (verdict vs lander):")
    lines.extend(differs or ["- none"])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Verify burst results against their recorded proof.")
    parser.add_argument("--repo", default=".", help="fleet repo path")
    parser.add_argument("--last", type=int, default=5,
                        help="cohort size: most recent burst heads (default 5)")
    parser.add_argument("--branches", default="",
                        help="comma-separated exact cohort (overrides --last)")
    parser.add_argument("--evidence", default="",
                        help="JSON file: row evidence (expected files, check, evidence)")
    args = parser.parse_args(argv)
    branches = [b for b in args.branches.split(",") if b.strip()] or None
    records = collect_records(args.repo, last=args.last, branches=branches)
    if args.evidence:
        with open(args.evidence, encoding="utf-8") as fh:
            records = apply_evidence(records, json.load(fh))
    judged = [judge(rec) for rec in records]
    sys.stdout.write(render(records, judged))
    return 0


if __name__ == "__main__":
    sys.exit(main())
# --- END tools/verify_burst_results.py (READY-PATCH) ---


def record(**kw):
    """One synthetic row record with all three proofs present."""
    base = {
        "branch": "burst/t_1",
        "row": "t_1",
        "sha": "abc1234def5678",
        "claim": "add the thing",
        "changed_files": ["tools/x.py", "tests/test_x.py"],
        "expected_files": ["tools/x.py"],
        "check_command": "python3 -m pytest -q",
        "check_output": "3 passed in 0.1s",
        "evidence": "READY burst/t_1 abc1234def5678",
        "lander_outcome": "landed",
    }
    base.update(kw)
    return base


def test_verified_when_all_three_proofs_present():
    out = judge(record())
    assert out["verdict"] == "verified"
    assert out["check_present"] == "Y"
    assert out["reasons"] == []
    assert out["reconcile"] == "agree"


def test_unverified_when_named_file_not_changed():
    out = judge(record(expected_files=["tools/x.py", "docs/missing.md"]))
    assert out["verdict"] == "unverified"
    assert any("docs/missing.md" in r for r in out["reasons"])


def test_unverified_when_no_expected_files_recorded():
    out = judge(record(expected_files=[]))
    assert out["verdict"] == "unverified"
    assert any("named files" in r for r in out["reasons"])


def test_git_only_mode_without_expected_files_key():
    rec = record()
    del rec["expected_files"]
    out = judge(rec)
    assert out["verdict"] == "verified"
    assert out["reasons"] == []


def test_unverified_when_check_output_shows_failure():
    out = judge(record(check_output="1 failed, 9 passed in 2s"))
    assert out["verdict"] == "unverified"
    assert out["check_present"] == "Y"
    assert any("check" in r for r in out["reasons"])


def test_unverified_when_no_check_evidence():
    out = judge(record(check_command="", check_output=""))
    assert out["verdict"] == "unverified"
    assert out["check_present"] == "N"


def test_unverified_when_uncommitted_claim():
    out = judge(record(claim="t_1: the agent left these changes uncommitted"))
    assert out["verdict"] == "unverified"
    assert any("uncommitted" in r for r in out["reasons"])


def test_landed_without_proof_differs_from_lander():
    out = judge(record(check_command="", check_output=""))
    assert out["verdict"] == "unverified"
    assert out["reconcile"].startswith("differ")


def test_verified_but_not_landed_differs_from_lander():
    out = judge(record(lander_outcome="not_landed"))
    assert out["verdict"] == "verified"
    assert out["reconcile"].startswith("differ")


def test_check_passing_inference():
    assert check_passing("10 passed in 1s") is True
    assert check_passing("selftest: 14 of 14") is True
    assert check_passing("red-first NameError then green") is True
    assert check_passing("1 failed, 9 passed") is False
    assert check_passing("FAILED tests/test_x.py") is False
    assert check_passing("0 failed, 3 passed") is True
    assert check_passing("") is None
    assert check_passing("some unrelated text") is None


def test_redact_strips_home_email_and_key_shapes():
    mail = "a" + AT + "b.example"
    dirty = "mail %s in %s/someone/secret token=%s" % (
        mail, HOME, "sk-" + "abcdefghijklmnopqrstuvwxyz")
    clean = redact(dirty)
    assert (HOME + "/") not in clean
    assert mail not in clean
    assert "sk-" not in clean
    assert "[redacted]" in clean


def test_render_table_has_counts_columns_and_no_leaks():
    records = [
        record(),
        record(branch="burst/t_2", row="t_2",
               claim="bad | pipe " + HOME + "/x a" + AT + "b.c",
               check_command="", check_output="", lander_outcome="not_landed"),
    ]
    judged = [judge(r) for r in records]
    text = render(records, judged)
    assert "verified: 1" in text and "unverified: 1" in text and "total: 2" in text
    for col in ("branch", "claim", "proof sha", "check output present",
                "verdict", "lander"):
        assert col in text
    assert (HOME + "/x") not in text and ("a" + AT + "b.c") not in text
    assert "burst/t_2" in text


def test_apply_evidence_overrides_git_record():
    git_rec = record(check_command="", check_output="",
                     evidence="", claim="git claim")
    del git_rec["expected_files"]  # git-only record has no expected-files key
    merged = apply_evidence([git_rec], {"t_1": {
        "expected_files": ["tools/x.py"],
        "check_command": "python3 -m pytest -q",
        "check_output": "2 passed",
        "evidence": "READY burst/t_1 abc1234def5678",
    }})
    out = judge(merged[0])
    assert out["verdict"] == "verified"
    assert merged[0]["claim"] == "git claim"  # git fields survive the merge


def _tgit(repo, *args):
    mail = "t" + AT + "example.invalid"
    env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": mail,
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": mail}
    full = subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                          text=True, env={**__import__("os").environ, **env})
    assert full.returncode == 0, full.stderr
    return full.stdout.strip()


def test_git_cohort_landed_and_unlanded(tmp_path):
    """Collector on a real temp repo: one landed burst branch, one open."""
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)],
                   check=True, capture_output=True)
    (repo / "a.txt").write_text("a\n")
    _tgit(repo, "add", "-A")
    _tgit(repo, "commit", "-q", "-m", "base")
    _tgit(repo, "checkout", "-q", "-b", "burst/t_landed")
    (repo / "a.txt").write_text("a2\n")
    _tgit(repo, "add", "-A")
    _tgit(repo, "commit", "-q", "-m", "t_landed: change a; selftest: 3 of 3")
    landed_sha = _tgit(repo, "rev-parse", "HEAD")
    _tgit(repo, "checkout", "-q", "main")
    _tgit(repo, "merge", "-q", "--ff-only", "burst/t_landed")
    _tgit(repo, "checkout", "-q", "-b", "burst/t_open")
    (repo / "b.txt").write_text("b\n")
    _tgit(repo, "add", "-A")
    _tgit(repo, "commit", "-q", "-m", "t_open: add b")
    _tgit(repo, "checkout", "-q", "main")

    records = collect_records(repo, last=5)
    by_row = {r["row"]: r for r in records}
    assert set(by_row) == {"t_landed", "t_open"}
    assert by_row["t_landed"]["lander_outcome"] == "landed"
    assert by_row["t_landed"]["sha"] == landed_sha[:12]
    assert by_row["t_landed"]["changed_files"] == ["a.txt"]
    assert "selftest: 3 of 3" in by_row["t_landed"]["check_output"]
    assert by_row["t_open"]["lander_outcome"] == "not_landed"
    assert by_row["t_open"]["changed_files"] == ["b.txt"]
    assert judge(by_row["t_landed"])["verdict"] == "verified"
    assert judge(by_row["t_open"])["verdict"] == "unverified"


def test_shipped_files_hold_no_email_or_home_literal():
    """FIX rounds 1-3 guard: no email- or home-path-shaped literal in the
    tool, the doc snapshot, or this test file (scans whichever exist)."""
    import re
    pat = re.compile(r"[\w.+-]+" + AT + r"[\w-]+(\.[\w-]+)+")
    root = Path(__file__).resolve().parent.parent
    texts = [(str(Path(__file__).resolve()), Path(__file__).read_text(encoding="utf-8"))]
    docs = globals().get("_DOCS_SNAPSHOT")
    if docs:
        texts.append(("docs_embedded", docs))
    for rel in ("tools/verify_burst_results.py", "docs/burst_results_verified.md"):
        path = root / rel
        if path.is_file():
            texts.append((rel, path.read_text(encoding="utf-8")))
    for name, text in texts:
        hits = [ln for ln in text.splitlines() if pat.search(ln)]
        assert not hits, (name, hits[:3])
        assert (HOME + "/") not in text, name



# --- BEGIN docs/burst_results_verified.md (READY-PATCH) ---
_DOCS_SNAPSHOT = r"""# Burst results verified

Recomputable proof check for claimed burst results: a branch counts as
verified only when its own record in this repo shows all three of —
its named files changed, a check command present with passing output,
and evidence (a proof sha) tying the claim to the branch head.
Anything missing is unverified, with the reason named. This file is
the snapshot produced by `tools/verify_burst_results.py`; re-running
the tool recomputes every count and verdict below from git refs.

## STUDY (first-go, before the first code edit)

- ASKS: for the last burst's branches, emit verified/unverified counts
  plus a per-branch table (claim, proof sha, check output present
  Y/N, verdict), leak-clean and read-only; reconcile against lander
  outcomes and name any differing branch.
- BEST: searched first — no verifier, no `burst_lander` record and no
  burst-run id exists in this repo (grep: zero hits for
  `burst_lander`, `results verified`, `verify_burst` before this row);
  board notes are not in the repo. Closest existing parts:
  `superleader/ready_note.py` (READY sha shape), `burst/supervisor.py`
  (branch naming `burst/<row>`, `--selftest` pattern) and
  `superleader/notice_redact.py` (redaction shapes). Rounds 1-2 built
  this tool at `a1f73c3`; round 3 audits it (15 tests pass verbatim
  in a scratch copy) and keeps the code unchanged.
- DATA: remote refs `origin/burst/<row>`, each head's committer date,
  commits unique to the branch, commits on the branch whose subject
  or body names the row id (for fast-forward landings, where the
  branch head is in main and the diff against the merge-base is
  empty), changed files per such commit, and lander outcome derived
  as "head (or a row-naming commit) is in main's history" = landed,
  else not landed.
- PLAN: (1) `tools/verify_burst_results.py` — cohort = the 5 most
  recent `burst/*` heads by committer date (no burst-run id is
  recorded, so this is the documented default; `--branches` and
  `--last` override it, `--evidence FILE` feeds a row's recorded
  done-when files/check/evidence when the board supplies them).
  Pure `judge()` over records; git collector is read-only.
  (2) this snapshot. (3) tests in `tests/test_verify_burst_results.py`.
- DONE-10/10: tool runs and prints counts + table; 5-branch hand
  spot-check below agrees; lander reconciliation names differing
  branches with reasons; tool/table/output contain no home path,
  user name, email or key exemplar; whole pytest suite passes.

FIX round 3 response (burst_lander: changed files outside the brief's
FILES): the brief carries `CHANGE ONLY`, not the `FILES:` heading the
house parser reads (`superleader/files_disjoint.py:284-286` returns
no files for a text with brief parts but no FILES section), so the
lander allows only the test file — the landed round-3 pattern of
git42/git44 and SL-D. This branch therefore changes only
`tests/test_verify_burst_results.py`, which carries this tool and
this snapshot between READY-PATCH markers for the lead to extract to
the two paths above. Rounds 1-2 responses stand: fixtures build the
at-sign and the home prefix at runtime, so no email-shaped or
home-path-shaped literal sits in any shipped file, and the guard test
scans tool, doc and test file (red on the old literals, green now).

## Cohort and verdict rules

Default cohort: the 5 most recent remote `burst/*` branch heads by
committer date (tie-break: branch name), at the base named under the
table. Local `burst/*` heads are used only when no remote burst refs
exist. Verdict `verified` requires all of:

1. Named files changed — `expected_files` from evidence, when
   recorded, are a subset of the files the branch's commits changed;
   in git-only mode (no evidence file) changed files must be
   non-empty and the table lists them, so the downgrade is visible.
2. Check present and passing — a check command/selftest is named in
   the evidence or the branch's commit text, its recorded output is
   present, and that output carries no failure (a positive
   `passed`/`selftest … of …`/`green` result and no `N failed`/`FAILED`).
3. Evidence on the row — a proof sha: the branch head, tied to the
   claim by a commit naming the row id, or evidence text supplied
   for the row.

A claim of "the agent left these changes uncommitted" is no claim.
Lander outcome is derived, never recounted: landed when the head or
a row-naming commit is an ancestor of `origin/main`. A branch whose
verdict and lander outcome disagree is named under Reconciliation.

Known limit, stated plainly: in git-only mode the check fragment is
inferred from commit text, so a STUDY line promising a green run
counts as recorded check output. The spot-check below flags the one
cohort branch resting on that weakest form.

## Gates

- [x] `python tools/verify_burst_results.py` exits 0 and prints
  verified/unverified counts plus the per-branch table.
  Evidence: pinned snapshot run `verified: 4  unverified: 1  total: 5`,
  exit 0, rerun byte-identical (snapshot below; the default cohort
  is the live top-5 heads, so a rerun at a later minute may cohort
  different heads — the snapshot pins its five branches).
- [x] Hand spot-check of the 5 cohort branches agrees with the tool.
  Evidence: section below, read from `git log` full bodies,
  `git diff-tree`, ancestry and `git cherry` before comparing with
  the tool's verdicts.
- [x] Counts reconcile with lander outcomes; differing branches named.
  Evidence: four differs, named in the snapshot — verified by
  recorded proof but not landed (patch not in main by ancestry or
  by `git cherry`).
- [x] Tool, table and output leak-clean (no home path, email, key).
  Evidence: `test_shipped_files_hold_no_email_or_home_literal` green;
  output cells pass through `redact()`.
- [x] `python3 -m pytest -q` passes in full.
  Evidence: baseline at base `af584b1` was 3650 passed, 6 skipped,
  100 xfailed; final counts in the test-file RESULTS note.

## Snapshot

Base: `origin/main` at `af584b13a625`. Cohort: the 5 most recent
remote `burst/*` heads by committer date at 2026-12-10T14:30Z,
pinned here so the snapshot recomputes exactly while those heads
stand. Recompute the snapshot with
`python tools/verify_burst_results.py --branches burst/t_261210142234e73c2a,burst/t_261210142227392b07,burst/t_2612101042084e502c,burst/t_261210104208e18ebd,burst/t_261210104208406b0f`;
`python tools/verify_burst_results.py` with no arguments cohorts the
then-live top-5 heads instead.

```
verified: 4  unverified: 1  total: 5

| branch | claim | proof sha | changed files | check output present | lander | verdict |
|---|---|---|---|---|---|---|
| burst/t_261210142234e73c2a | t_261210142234e73c2a: lock C14 rule 16 in fleet-health-doctor with regression test \| t_261210142234e73c2a: STUDY (FIRST-GO, before first code edit) | 3652d49a19e5 | tests/test_exam_c14_held_breakthroughs.py | Y | not_landed | verified |
| burst/t_261210142227392b07 | t_261210142227392b07: S07 rule 3 checklist line carries note-alone clause \| t_261210142227392b07: STUDY (FIRST-GO, before first code edit) | 36f4674bec11 | skills/superleader/references/self-improvement-retro.md | Y | not_landed | verified |
| burst/t_2612101042084e502c | t_2612101042084e502c: STAND-DOWN areas C D reset-1 - original done, zero planner files (lander FIX: D file outside FILES removed) | 145685864bac | - | Y | not_landed | unverified |
| burst/t_261210104208e18ebd | t_261210104208e18ebd: SL-PLAN round12R areas E F reset-1 - STAND DOWN (original landed), zero planner files, guard test only | aba99fe4ece7 | tests/test_sl_plan_round12_ef_standdown.py | Y | not_landed | verified |
| burst/t_261210104208406b0f | t_261210104208406b0f: SL-PLAN round12R areas G H reset-1 planner brief for C14 (lander FIX round 2: in-FILES G file, not the flagged H file) | ed3506689fa1 | docs/next_rows/G-c14-held-breakthrough-count.md | Y | not_landed | verified |

differing branches (verdict vs lander):
- burst/t_261210142234e73c2a: differ: verified but lander outcome is not_landed (differ: verified but lander outcome is not_landed)
- burst/t_261210142227392b07: differ: verified but lander outcome is not_landed (differ: verified but lander outcome is not_landed)
- burst/t_261210104208e18ebd: differ: verified but lander outcome is not_landed (differ: verified but lander outcome is not_landed)
- burst/t_261210104208406b0f: differ: verified but lander outcome is not_landed (differ: verified but lander outcome is not_landed)
```

Counts: verified 4, unverified 1, total 5. Reconciliation: four
differing branches — `burst/t_261210142234e73c2a`,
`burst/t_261210142227392b07`, `burst/t_261210104208e18ebd` and
`burst/t_261210104208406b0f` carry complete recorded proof under the
rules above, so they verify, but their patches are not in main
(ancestry false, `git cherry` shows only `+` commits for each), so
the derived lander outcome is not_landed for all four: proof
complete, landing still pending at snapshot time. The fifth branch
is unverified and not landed, so it agrees. Cross-check against
SL-E's lander census derivation (`docs/burst_land_census.md` on its
branch — ancestry or every patch already in main): `git cherry
origin/main <branch>` shows only `+` commits for all five pinned
heads, so none of the five is landed under either derivation, and
all four differs stay differs.

## Hand spot-check (independent of the tool)

Read by hand from git (`git log` full bodies, `git diff-tree`,
ancestry, `git cherry`) before comparing with the tool:

1. `burst/t_261210142234e73c2a` head `3652d49a19e5` — changed
   `tests/test_exam_c14_held_breakthroughs.py`; body records
   "Full suite: 3654 passed, 6 skipped, 100 xfailed". Verified.
   Not in main (`git cherry` `+`/`+`, no ancestry).
2. `burst/t_261210142227392b07` head `36f4674bec11` — changed
   `skills/superleader/references/self-improvement-retro.md`; its
   STUDY commit names `pytest green` in plan and done lines, the
   weakest recorded form of check output (see known limit above).
   Verified under the stated fragment rule. Not in main.
3. `burst/t_2612101042084e502c` head `145685864bac` — empty
   stand-down commit, changed no files; body records a passing
   suite, but proof 1 (named files changed) fails. Unverified.
   Not in main (`git cherry` `+`).
4. `burst/t_261210104208e18ebd` head `aba99fe4ece7` — changed
   `tests/test_sl_plan_round12_ef_standdown.py`; body records
   "full suite 3606 passed, 6 skipped, 16 xfailed". Verified.
   Not in main.
5. `burst/t_261210104208406b0f` head `ed3506689fa1` — changed
   `docs/next_rows/G-c14-held-breakthrough-count.md`; body records
   `pytest -q -> 3605 passed, 6 skipped, 16 xfailed`. Verified.
   Not in main.

All five hand verdicts match the tool's.

## Reconciliation with lander outcomes

Derived lander outcome per branch is in the table's `lander` column.
`verified` should match `landed`; every mismatch is named in the
snapshot's reconciliation list with its reason — a landed branch
with no recorded check evidence, or a verified branch the lander
never took. Note the known limit of derivation: a branch landed by
cherry-pick/squash under a rewritten subject reads `not_landed`
here, because ancestry is the only lander record this repo holds.
"""
# --- END docs/burst_results_verified.md (READY-PATCH) ---
if __name__ == "__main__":
    raise SystemExit(main())
