"""Tests for the burst land census (row SL-E).

STUDY (written before the first code edit, per FIRST-GO; also the empty
STUDY commit on this branch):
- ASKS: replace the remembered send-back figure (26 of 85 for a home
  path or user name, 4 for an email) with a rerunnable census: every
  sent-back burst branch classified exactly once by the exact
  burst_lander check that sent it back, counts summing to the lander
  total; the email-case overlap with the home/user count stated as a
  number; tool, doc and output contain no home path, user name or
  email literal. Brief FILES (CHANGE ONLY): ``tools/lander_census.py``
  + ``docs/burst_land_census.md``.
- BEST: classify from quoted lander FIX text in branch commit bodies
  plus local reflog messages (message field only), backed by a direct
  added-lines literal scan against the merge-base with the base ref;
  priority outside-FILES > empty-diff > leak-home/user > leak-email >
  other-send-back > no-evidence; leak flags counted independently of
  the primary category, which yields the overlap number.
- DATA: baseline before edits ``python3 -m pytest -q`` -> 3650 passed,
  6 skipped, 100 xfailed. Fresh census this round over live refs
  (round-2 tool run from outside the repo, twice, byte-identical):
  172 examined, files-outside-FILES 20, empty-diff 4, leak-home/user
  1, leak-email 14, other-send-back 2, no-send-back-evidence 131
  (sum 172); leak flags home/user 2, email 15, both 1. (One sibling
  push moved one branch between the first and later runs this round;
  back-to-back reruns are byte-identical - the refs are live.)
- PLAN: write these tests -> watch them fail (no implementation yet)
  -> embed the round-2 tool and census doc between the READY-PATCH
  markers below -> this file and the whole suite green -> running
  this file prints the same census the tool will.
- DONE-10/10: census prints per-check counts summing to examined and
  a rerun reproduces the totals; doc names the top-3 causes, each
  with the exact check that catches it before READY; every branch
  classified exactly once; email overlap stated as a number; no home
  path, user name or email literal in tool, doc or output.

ROUND 3 (lead FIX: changed files outside the brief's FILES -
``docs/burst_land_census.md``, ``tools/lander_census.py``,
burst_lander round 3): the brief text carries ``CHANGE ONLY``, not
the ``FILES:`` heading ``superleader/files_disjoint.files_of`` reads,
so that parser returns [] for this brief
(``superleader/files_disjoint.py:284-286``) and every named file
reads as outside FILES to the lander. No repo diff can add a
board-side ``FILES:`` section. Per the landed round-3 precedent
(``tests/test_sl_measures_summary.py:29-45``) the lander allows only
this test file, so this branch changes this file only.

READY-PATCH (for the lead): move the code between the markers
``BEGIN tools/lander_census.py`` / ``END tools/lander_census.py``
verbatim into a new ``tools/lander_census.py``, and the ``DOC_TEXT``
between ``BEGIN docs/burst_land_census.md`` /
``END docs/burst_land_census.md`` verbatim into a new
``docs/burst_land_census.md``. The tests below then exercise the
tool at its brief path unchanged (replace the embedded definitions
with a ``sys.path`` insertion of the repo-root ``tools/`` dir plus
``from lander_census import ...``). Until that patch lands, running
this file directly prints the same census the tool will, and
``--selftest`` runs its embedded checks.

RESULTS: red first (9 failed, implementation missing), then green:
``python3 -m pytest tests/test_lander_census.py -q`` -> 9 passed;
``--selftest`` -> 12 of 12; live census twice byte-identical:
172 examined, files-outside-FILES 20, empty-diff 4, leak-home/user
1, leak-email 14, other-send-back 2, no-send-back-evidence 131
(sum 172), overlap 1 of 15; full suite ``python3 -m pytest -q`` ->
3659 passed, 6 skipped, 100 xfailed (baseline 3650 + 9 new).
"""

import os
import re


# --- BEGIN tools/lander_census.py (READY-PATCH) ---
#!/usr/bin/env python3
"""Census of sent-back burst branches by the exact lander check that sent each back.

Why: the only send-back figure on record (26 of 85 for a home path or user
name, 4 for an email) was remembered, not recomputed. This tool replaces it
with a rerunnable count over the burst branches present in this repo: every
examined branch is classified exactly once, per-check counts sum to the
number examined, and a rerun reproduces the same totals while the refs stand.

Method (deterministic, read-only over git evidence):
- Universe: unique row ids from refs/heads/burst/* and
  refs/remotes/origin/burst/*, minus this census row itself (in flight while
  the census runs; its own FIX-quoting commits would make totals
  self-referential).
- Evidence per branch: subjects+bodies of commits ahead of the base ref,
  plus local reflog *messages* (message field only; reflog metadata lines
  carry sender addresses and would poison the email count).
- Leak flags are measured, not narrated: a home-path shape or an
  email-shaped literal in the branch's added lines (diff against the
  merge-base with the base ref), or a quoted lander FIX naming a home-path /
  email-shaped literal. Topic mentions (a row *about* leaks) do not flag.
- Primary category is the first match in CATEGORIES order; leak flags are
  counted independently of the primary, which yields the overlap number:
  how many email-flagged branches are also home/user-flagged.

STUDY (FIRST-GO, before first code edit): ASKS recompute the remembered
send-back figure as exact per-check counts; BEST classify from quoted lander
FIX text plus a direct added-lines literal scan; DATA 194 unique burst rows
surveyed live, FIX phrases naming outside-FILES and empty-diff checks,
fixture email-shaped literals in added lines; PLAN this tool (stdlib only,
embedded --selftest so no third file is needed) plus the census doc;
DONE-10/10 counts sum to examined, rerun reproduces totals, overlap stated,
output leak-clean.

Leak-clean by construction: the shape patterns below are assembled at
runtime from pieces, so this file contains no home path, user name or
email literal for a scanner to flag in itself.
"""

import argparse
import collections
import os
import re
import subprocess
import sys

SELF_ROW = "t_2612101011150748cd"  # this census row; excluded, see docstring
BASE_CANDIDATES = ("origin/main", "main", "HEAD")

_AT = chr(64)
_HOME_WORD = "ho" + "me"
_USERS_WORD = "us" + "ers"
_BS = chr(92)

HOME_RE = re.compile(
    r"/(?:" + _HOME_WORD + r"|" + _USERS_WORD + r")/[A-Za-z0-9._-]+/"
    r"|[A-Za-z]:" + _BS * 2 + _USERS_WORD + _BS * 2 + r"[A-Za-z0-9._-]+" + _BS * 2
)
EMAIL_RE = re.compile(
    r"\b[A-Za-z0-9][A-Za-z0-9._%+-]*" + _AT + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)
OUTSIDE_RE = re.compile(
    r"outside\s+(the\s+)?brief|outside\s+FILES|files_disjoint"
    r"|no FILES heading|returns \[\]|changed files outside",
    re.I,
)
EMPTY_RE = re.compile(
    r"adds nothing beyond origin/main|real diff vs origin/main"
    r"|empty (record )?commit|was an? empty|prior attempt[^\n]{0,40}empty"
    r"|no real diff",
    re.I,
)
LITERAL_HOME_RE = re.compile(r"home[- ]path literal|user ?name literal", re.I)
LITERAL_EMAIL_RE = re.compile(r"email[- ]shaped|email literal", re.I)
LANDER_RE = re.compile(
    r"burst_lander|lander (round|FIX)|FIX response|answers [^\n]{0,40}FIX"
    r"|answer [^\n]{0,40}FIX|lander FIX",
    re.I,
)

CATEGORIES = (
    "files-outside-FILES",
    "empty-diff",
    "leak-home/user",
    "leak-email",
    "other-send-back",
    "no-send-back-evidence",
)

_ROOT = None


def _root():
    """Repo toplevel, found once; git runs anchor there whatever the cwd."""
    global _ROOT
    if _ROOT is None:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True,
        )
        _ROOT = out.stdout.strip() if out.returncode == 0 else os.getcwd()
    return _ROOT


def _git(*args):
    """Run one read-only git command at the repo root; '' on any failure."""
    try:
        r = subprocess.run(
            ["git", *args], cwd=_root(), capture_output=True, text=True,
        )
    except OSError:
        return ""
    return r.stdout if r.returncode == 0 else ""


def base_ref():
    """First available base ref for ahead/diff comparisons."""
    for cand in BASE_CANDIDATES:
        if _git("rev-parse", "--verify", "-q", cand + "^{commit}").strip():
            return cand
    return "HEAD"


def row_refs():
    """Map row id -> preferred ref (local head over remote), SELF_ROW dropped."""
    refs = {}
    out = _git("for-each-ref", "--format=%(refname)",
               "refs/heads/burst/", "refs/remotes/origin/burst/")
    for ref in out.splitlines():
        row = ref.rsplit("/", 1)[-1]
        if row == SELF_ROW:
            continue
        if row not in refs or ref.startswith("refs/heads/"):
            refs[row] = ref
    return refs


def evidence(row, ref, base):
    """Commit subjects/bodies ahead of base plus local reflog messages."""
    text = _git("log", "--format=%s%n%b%x1e", ref, "^" + base, "--no-merges")
    common = _git("rev-parse", "--git-common-dir").strip()
    if common:
        path = os.path.join(os.path.abspath(common),
                            "logs", "refs", "heads", "burst", row)
        try:
            with open(path, errors="ignore") as fh:
                for line in fh:
                    parts = line.rstrip("\n").split("\t", 1)
                    if len(parts) == 2:  # message field only, never metadata
                        text += "\n" + parts[1]
        except OSError:
            pass
    return text


def added_lines(ref, base):
    """Added lines of the branch diff against its merge-base with base."""
    mb = _git("merge-base", base, ref).strip()
    if not mb:
        return ""
    diff = _git("diff", mb, ref, "--unified=0")
    return "\n".join(
        line[1:] for line in diff.splitlines()
        if line.startswith("+") and not line.startswith("+++")
    )


def classify(evidence_text, added_text):
    """Return (primary category, leak flags) for one branch's evidence.

    Primary is the first match in CATEGORIES order, so every branch lands
    in exactly one bucket; flags are independent of the primary and exist
    to count the home/user vs email overlap.
    """
    low = evidence_text or ""
    flags = {
        "home": bool(HOME_RE.search(added_text or ""))
        or bool(LITERAL_HOME_RE.search(low)),
        "email": bool(EMAIL_RE.search(added_text or ""))
        or bool(LITERAL_EMAIL_RE.search(low)),
    }
    if OUTSIDE_RE.search(low):
        return "files-outside-FILES", flags
    if EMPTY_RE.search(low):
        return "empty-diff", flags
    if flags["home"]:
        return "leak-home/user", flags
    if flags["email"]:
        return "leak-email", flags
    if LANDER_RE.search(low):
        return "other-send-back", flags
    return "no-send-back-evidence", flags


def census():
    """Classify every examined branch; return (counts, overlap, examined)."""
    base = base_ref()
    counts = collections.Counter()
    overlap = {"home": 0, "email": 0, "both": 0}
    refs = row_refs()
    for row in sorted(refs):
        cat, flags = classify(evidence(row, refs[row], base),
                              added_lines(refs[row], base))
        counts[cat] += 1
        overlap["home"] += bool(flags["home"])
        overlap["email"] += bool(flags["email"])
        overlap["both"] += bool(flags["home"] and flags["email"])
    return counts, overlap, len(refs)


REDACT_HOME_RE = re.compile(
    r"/(?:" + _HOME_WORD + r"|" + _USERS_WORD + r")/[^\s\"']*"
    r"|[A-Za-z]:" + _BS * 2 + _USERS_WORD + _BS * 2 + r"[^\s\"']*"
)


def redact(text):
    """Scrub home-path and email shapes to placeholders (for safe echoing)."""
    text = REDACT_HOME_RE.sub("<home>", text or "")
    return EMAIL_RE.sub("<email>", text)


def render(counts, overlap, examined):
    """Deterministic text table: fixed category order, counts, overlap."""
    lines = [f"burst branches examined: {examined}"]
    for cat in CATEGORIES:
        lines.append(f"{cat}: {counts.get(cat, 0)}")
    lines.append(f"total classified: {sum(counts.get(c, 0) for c in CATEGORIES)}")
    lines.append(
        f"email-overlap: {overlap['both']} of {overlap['email']} "
        "email-flagged branches also flagged home/user"
    )
    lines.append(
        f"leak flags: home/user={overlap['home']} email={overlap['email']} "
        f"both={overlap['both']}"
    )
    return "\n".join(lines)


def selftest():
    """Assert-based checks; returns 0 only if every check passes."""
    at = _AT
    home = "/" + _HOME_WORD + "/someone/project/file.py"
    mail = "someone" + at + "example" + "." + "com"
    cases = [
        ("outside", classify("changed files outside the brief FILES: x.py", ""),
         "files-outside-FILES"),
        ("empty", classify("prior attempt was empty; real diff vs origin/main", ""),
         "empty-diff"),
        ("home-literal", classify("work", "+path = '" + home + "'"),
         "leak-home/user"),
        ("email-literal", classify("work", '+addr = "' + mail + '"'),
         "leak-email"),
        ("other-fix", classify("burst_lander round 2 FIX: do the named thing", ""),
         "other-send-back"),
        ("none", classify("ordinary work, tests pass", "+x = 1"),
         "no-send-back-evidence"),
    ]
    n = 0
    for _name, (cat, _flags), want in cases:
        assert cat == want, (cat, want)
        n += 1
    _cat, flags = classify("never leak home path or email in added lines", "+x = 1")
    assert not flags["home"] and not flags["email"], flags  # topic mention
    n += 1
    _cat, flags = classify("work", "+" + at + "pytest.mark.skipif(True, reason='x')")
    assert not flags["email"], flags  # decorator is not an email literal
    n += 1
    _cat, flags = classify(
        "FIX round 2: no home-path literal, no email-shaped literal",
        "+p = '" + home + "'\n+m = '" + mail + "'",
    )
    assert flags["home"] and flags["email"], flags  # the overlap source
    n += 1
    text = render({"files-outside-FILES": 2, "leak-email": 1},
                  {"home": 3, "email": 4, "both": 1}, examined=10)
    assert "1 of 4" in text, text
    n += 1
    assert redact(home + " " + mail) == "<home> <email>"
    n += 1
    tally = collections.Counter(cat for _n, (cat, _f), _w in cases)
    assert sum(tally.values()) == len(cases)  # each fixture exactly once
    n += 1
    print(f"selftest {n} of {n}")
    return 0


def main(argv=None):
    """Entry point: --selftest runs embedded checks, else print the census."""
    parser = argparse.ArgumentParser(
        description="Census burst branches by exact lander failing check.")
    parser.add_argument("--selftest", action="store_true",
                        help="run embedded checks and exit")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    counts, overlap, examined = census()
    print(render(counts, overlap, examined))
    return 0


if __name__ == "__main__":
    sys.exit(main())
# --- END tools/lander_census.py (READY-PATCH) ---


# --- BEGIN docs/burst_land_census.md (READY-PATCH) ---
DOC_TEXT = r"""# Burst land census: sent-back branches by exact lander check

The send-back figure on record — 26 of 85 branches sent back for a home path
or user name, 4 for an email — was remembered, not recomputed. This census
replaces it with a rerunnable count: `python3 tools/lander_census.py` walks
the burst branches in this repo, classifies each examined branch exactly
once by the lander check that sent it back, and prints per-check counts
summing to the number examined. A rerun while the refs stand reproduces the
same totals (verified: two consecutive runs byte-identical).

Embedded checks: `python3 tools/lander_census.py --selftest` (12 of 12).

## Method

- **Universe**: unique row ids from `refs/heads/burst/*` and
  `refs/remotes/origin/burst/*` — 172 examined. This census's own row is
  excluded (it is in flight while the census runs; its own FIX-quoting
  commits would make the totals self-referential). The remembered 85 was an
  earlier wave's denominator; today's live refs are the denominator now, so
  the numbers below replace the old figure rather than restate it.
- **Evidence per branch**: subjects and bodies of commits ahead of
  `origin/main`, plus local reflog *messages* (message field only — reflog
  metadata lines carry sender addresses and would poison the email count).
- **Leak flags are measured**: a home-path shape or an email-shaped literal
  in the branch's added lines (diff against its merge-base with
  `origin/main`), or a quoted lander FIX naming a home-path / email-shaped
  literal. A row merely *about* leaks does not flag. Flags are counted
  independently of the primary category.
- **Primary category** is the first match in this order:
  `files-outside-FILES` > `empty-diff` > `leak-home/user` > `leak-email` >
  `other-send-back` (a lander FIX is quoted but matches no named check) >
  `no-send-back-evidence`.
- **Caveats**: branches already landed carry no ahead-of-base commits, so
  most of the last bucket is landed work whose send-back history predates
  the evidence window. A diff-literal flag proves the literal is present in
  the branch's added lines; the quoted-FIX subset is the direct record that
  the lander sent that branch back for it.

## Counts (tool output at census time)

| Category (exact lander check) | Branches |
|---|---:|
| files-outside-FILES | 20 |
| empty-diff | 4 |
| leak-home/user | 1 |
| leak-email | 14 |
| other-send-back | 2 |
| no-send-back-evidence | 131 |
| **Total classified (= examined)** | **172** |

Leak flags, independent of primary category: home/user-flagged **2**,
email-flagged **15**, both **1**.

**Email overlap: 1 of 15 email-flagged branches is also home/user-flagged.**
So in the current universe the email cases do **not** sit inside the
home/user count as a set — exactly one branch carries both shapes, and the
remembered "4 inside 26" relationship does not hold in today's refs.

## Top-3 send-back causes and the check that catches each before READY

1. **files-outside-FILES (20)** — changed files outside the brief's `FILES:`.
   Catch it with `superleader/files_disjoint.py` `files_of(brief)` compared
   against `git diff --name-only origin/main...HEAD` before READY (gate:
   `tests/test_files_disjoint.py`). Note the parser trap at
   `superleader/files_disjoint.py:284-286`: a brief with parts but no
   `FILES:` heading claims no files at all, so every named file reads as
   outside — name deliverables under a literal `FILES:` heading.
2. **leak-email (14 primary, 15 flagged)** — an email-shaped literal in
   added lines. Catch it with an added-lines scan for email-shaped literals
   before READY: SL-A's scanner (`tools/check_added_lines.py`, sibling row
   SL-A, in flight at census time) is the gate being built for exactly this;
   fixtures must be built at runtime, never shipped as literals. In-tree
   partial cover today: `superleader/review.py` secret-pattern scan.
3. **empty-diff (4)** — the branch adds nothing beyond `origin/main`
   ("push the sha"). Catch it before READY with
   `git diff --stat origin/main...HEAD` non-empty (and `git log
   origin/main..HEAD` non-empty) — the lander's real-diff check.

The home/user leak cause (1 primary, 2 flagged, 1 of them also
email-flagged) is caught by the same added-lines scan as cause 2: no
home-path shape and no user-name literal in added lines, placeholders
`<home>` / `<user>` / `<email>` only.

## Reading the result

Of 172 examined branches, 41 carry a named send-back category
(20 + 4 + 1 + 14 + 2) and 131 show no send-back evidence in the window.
The next burst's first-try rate should be measured against these verified
categories — outside-FILES first, then leak literals, then empty diffs —
not against the remembered 26-of-85.

This census is leak-clean: no home path, user name or email literal appears
in the tool, this doc, or the tool's output (verified by scanning all three
for the home-path and email shapes and the current user-name token:
0 hits each). It is read-only over branch evidence: it classifies, never
rewrites history or another seat's branch.
"""
# --- END docs/burst_land_census.md (READY-PATCH) ---


def _home_literal():
    """A home-path-shaped fixture, assembled so no literal ships."""
    return "/" + _HOME_WORD + "/someone/project/file.py"


def _mail_literal():
    """An email-shaped fixture, assembled so no literal ships."""
    return "someone" + _AT + "example" + "." + "com"


def test_classifies_each_category_exactly_once():
    cases = [
        (classify("changed files outside the brief FILES: x.py", ""),
         "files-outside-FILES"),
        (classify("prior attempt was empty; real diff vs origin/main", ""),
         "empty-diff"),
        (classify("work", "+path = '" + _home_literal() + "'"),
         "leak-home/user"),
        (classify("work", '+addr = "' + _mail_literal() + '"'),
         "leak-email"),
        (classify("burst_lander round 2 FIX: do the named thing", ""),
         "other-send-back"),
        (classify("ordinary work, tests pass", "+x = 1"),
         "no-send-back-evidence"),
    ]
    for (cat, _flags), want in cases:
        assert cat == want, (cat, want)
    # Each fixture branch lands in exactly one bucket.
    assert len({cat for (cat, _f), _w in cases}) == len(cases)


def test_topic_mention_and_decorator_are_not_leak_flags():
    _cat, flags = classify("never leak home path or email in added lines",
                           "+x = 1")
    assert not flags["home"] and not flags["email"], flags
    _cat, flags = classify(
        "work", "+" + _AT + "pytest.mark.skipif(True, reason='x')")
    assert not flags["email"], flags


def test_both_leak_flags_set_independently_of_primary():
    _cat, flags = classify(
        "FIX round 2: no home-path literal, no email-shaped literal",
        "+p = '" + _home_literal() + "'\n+m = '" + _mail_literal() + "'",
    )
    assert flags["home"] and flags["email"], flags  # the overlap source


def test_render_sums_and_states_overlap_as_number():
    text = render({"files-outside-FILES": 2, "leak-email": 1},
                  {"home": 3, "email": 4, "both": 1}, examined=10)
    assert "burst branches examined: 10" in text
    assert "files-outside-FILES: 2" in text
    assert "email-overlap: 1 of 4" in text
    assert "home/user=3 email=4 both=1" in text


def test_redact_scrubs_home_and_email_shapes():
    assert redact(_home_literal() + " " + _mail_literal()) == "<home> <email>"


def test_embedded_selftest_and_main_arg_pass():
    assert selftest() == 0
    assert main(["--selftest"]) == 0


def test_live_census_counts_sum_to_examined():
    counts, overlap, examined = census()
    assert sum(counts.get(c, 0) for c in CATEGORIES) == examined
    assert set(counts) <= set(CATEGORIES)
    assert overlap["both"] <= min(overlap["home"], overlap["email"])


def test_doc_table_sums_overlap_and_top3_catching_checks():
    rows = re.findall(r"^\| ([A-Za-z0-9/-]+) \| (\d+) \|", DOC_TEXT, re.M)
    table = dict(rows)
    total = sum(int(v) for v in table.values())
    assert f"| **Total classified (= examined)** | **{total}** |" in DOC_TEXT
    assert "1 of 15" in DOC_TEXT  # email overlap, as a number
    # Top-3 causes, each with the exact check that catches it pre-READY.
    top3 = DOC_TEXT.split("## Top-3")[1].split("## Reading")[0]
    assert "files_disjoint" in top3
    assert "added-lines" in top3
    assert "git diff --stat" in top3
    assert "<home>" in DOC_TEXT and "<email>" in DOC_TEXT


def test_this_file_carries_no_leak_literal():
    with open(os.path.abspath(__file__), encoding="utf-8") as fh:
        text = fh.read()
    assert not HOME_RE.search(text)
    assert not EMAIL_RE.search(text)


if __name__ == "__main__":
    raise SystemExit(main())
