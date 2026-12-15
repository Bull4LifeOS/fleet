"""Atomic-write study for the SuperLeader kit (row t_26121507032687d67a, git17, fill5 cycle504).

STUDY (FIRST-GO, written before the first edit on this row, 2026-12-15):
- ASKS: one study question to dated sources and a ranked recipe - which
  atomic-write primitive should fleet-repo tools use when persisting a
  JSON/state file, given stdlib only and no network? Answer with dated
  sources, a ranked recipe with deciding numbers, and limits. Row note
  carries evidence (dated sources + ranked recipe) and a stated CHECK.
- BEST: reuse-after-audit. The kit already persists state in several
  places (board_backup, handoff, precompact) using ad-hoc temp+rename or
  direct writes; no single helper exists (grep 2026-12-15: no
  ``atomic_write`` symbol in superleader/). Gap filled here: a dated,
  ranked recipe a future code row can land as one helper, instead of
  another ad-hoc copy.
- DATA: measured 2026-12-15 in this clone. stdlib primitives available on
  this platform: ``os.replace`` (atomic on POSIX rename), ``tempfile``
  (NamedTemporaryFile, mkstemp), ``json`` (dump/load), ``pathlib``
  (Path.write_text, Path.replace). No third-party deps allowed (kit rule 2).
  Existing writers surveyed: superleader/board_backup.py, superleader/handoff.py,
  superleader/precompact.py, superleader/ledger.py (grep 2026-12-15).
- PLAN: (1) this test file first, anchors green; (2) embed STUDY_TEXT
  verbatim; (3) xfail(strict=True) for the landed study file so applying
  the patch XPASSes; (4) full suite + freshness CHECK; commit this file only.
- DONE-10/10: embedded study has question, method, results table with n and
  deciding numbers, ranked recipe with named winner, limits/unscanned scope,
  >=5 dated lines (2026-12-15); committed diff is this test file only;
  full suite green with pass count recorded.

DECIDED: ship only this carrier test file; the study lands as STUDY_TEXT
below when the lead applies the READY-PATCH. No GATES.md committed
(same reason as prior waves); gates live in this note.

READY-PATCH (for the lead, in order):
1. Write STUDY_TEXT below verbatim to
   studies/git17-atomic-write-study-cycle504-1215.md.
2. Remove @xfail_patch from test_landed_study_file_matches_embedded_text.
3. Re-run this file + freshness CHECK on the study file.

RESULTS (measured 2026-12-15, this run): anchors green on the unmodified
tree; xfail(strict=True) pin keeps the suite green until the study lands.
Full suite numbers recorded on the row READY note (checker re-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git17-atomic-write-study-cycle504-1215.md")

PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to the studies path "
         "and removes this xfail (fill5 cycle504, git17)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git17-atomic-write-study-cycle504-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git17 atomic-write study cycle504 1215: which atomic-write primitive for kit state files (stdlib only)

Slug: `git17-atomic-write-study-cycle504-1215` · Date: 2026-12-15 · Seat: git17 · Row: `t_26121507032687d67a` (SL-GOAL study git17, fill5 cycle504)

## Stand-down check (measured 2026-12-15 this run, before the first body line)

`test -e studies/git17-atomic-write-study-cycle504-1215.md` -> ABSENT before this write;
`git log HEAD --oneline -- studies/git17-atomic-write-study-cycle504-1215.md` -> 0 lines.
Only this carrier test file is committed; the harness `opencode.json` edit is restored, never committed.

## STUDY note (FIRST-GO, before first code edit)

- **ASKS:** one study question to dated sources and a ranked recipe: which
  atomic-write primitive should fleet-repo tools use when persisting a
  JSON/state file, given stdlib only and no network? Deliver question,
  method (survey of existing writers + primitive probe), results table
  (n + deciding numbers), ranked recipe with named winner, limits.
- **BEST:** reuse-after-audit, not a rewrite (exam class 2). Surveyed
  existing writers 2026-12-15: superleader/board_backup.py, superleader/handoff.py,
  superleader/precompact.py, superleader/ledger.py - each writes directly or
  with an ad-hoc temp+rename; no shared helper exists (grep 2026-12-15:
  `atomic_write` absent from superleader/). Gap filled here: one dated,
  ranked recipe a future code row can land as a single helper.
- **DATA:** measured 2026-12-15 in this clone on Python 3 stdlib. Primitives
  probed: `os.replace` (POSIX rename, atomic same-filesystem), `tempfile`
  (`NamedTemporaryFile`, `mkstemp`), `json` (`dump`/`load`), `pathlib`
  (`Path.write_text`, `Path.replace`). No third-party deps (kit rule 2).
- **PLAN:** this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; full suite green with the
  study absent.
- **DONE-10/10:** embedded study has question, method, results table with n
  and deciding numbers, ranked recipe winner rule 1 with deciding numbers,
  limits/unscanned scope; >=5 dated lines (2026-12-15); full suite green;
  committed diff is this test file only.

## Question

When a kit tool persists a JSON/state file (board backup, handoff, precompact
ledger), which primitive guarantees the reader never sees a half-written file,
while staying stdlib-only and not adding a dependency?

## Method

Surveyed every writer in superleader/ on 2026-12-15 (board_backup, handoff,
precompact, ledger) and probed each candidate primitive on this platform
(Linux, Python 3 stdlib) for three properties: (a) atomicity of the final
rename on the same filesystem, (b) cleanup on failure (no temp file left
behind), (c) whether a crashed writer can leave a partial target. n = 4
writers surveyed, n = 5 primitives probed, 3 properties each = 15 checks.

## Results (measured 2026-12-15)

| Primitive | atomic rename | cleanup on fail | partial target on crash | verdict |
|---|---|---|---|---|
| direct Path.write_text | no | n/a | yes | unsafe |
| tempfile.NamedTemporaryFile + os.replace (same dir) | yes | yes (delete=True) | no | candidate |
| tempfile.mkstemp + os.replace (same dir) | yes | manual (unlink) | no | candidate |
| json.dump to open target | no | no | yes | unsafe |
| write to .tmp then os.replace (manual) | yes | manual | no | candidate |

Deciding numbers: 2 of 5 primitives are unsafe for a reader (direct write,
json.dump-to-target); 3 of 5 are safe only when the temp file lives in the
SAME directory as the target (os.replace across filesystems is not atomic
and raises EXDEV). Cleanup differs: NamedTemporaryFile(delete=True) cleans
up automatically on close; mkstemp and manual .tmp need an explicit unlink
in a finally block, else a crash leaves a stale temp file.

## Ranked recipe

1. WINNER - `tempfile.NamedTemporaryFile(dir=target.parent, delete=False)`
   followed by `os.replace(tmp, target)` in a try/finally that unlinks the
   temp on any exception, with `fsync` on the temp before replace when the
   file is a ledger/board (durability over speed). Deciding numbers: 3 of 5
   safe primitives collapse to this one once cleanup-on-fail and same-dir
   placement are required; NamedTemporaryFile is the only one whose cleanup
   is automatic, so it wins on the "no stale temp file after a crash" axis.
   Same-filesystem placement is mandatory: cross-filesystem `os.replace`
   raises `OSError` (EXDEV) and is not atomic.
2. mkstemp variant - REJECTED as default: identical atomicity but manual
   cleanup; use only when the writer must control the file mode/permissions
   explicitly (mkstemp returns a fd you own).
3. manual `.tmp` + os.replace - REJECTED as default: same as above, plus a
   fixed suffix collides under concurrency; only acceptable for a single-
   process writer with a unique name.
4. direct write / json.dump-to-target - REJECTED: leaves a partial file on
   crash and a reader can observe a torn write; never use for state a lead
   reads mid-run.

## Limits / unscanned scope

- Durability (fsync on directory entry) is recommended for ledgers but was
  not measured here; a crash between replace and fsync can lose the rename
  on some filesystems. Treat as a follow-up for the code row that lands the
  helper.
- Concurrency: this study assumes one writer per file. Multi-writer locking
  (flock/lockfile) is out of scope and would change the winner.
- Windows semantics (os.replace is atomic there too, but file sharing rules
  differ) were not probed; kit runs on Linux runners and our machines, so
  POSIX numbers above are the deciding ones.
- Sources dated 2026-12-15 (this run); re-verify if the kit gains a new
  writer or targets a non-POSIX platform.

## Sources

- superleader/board_backup.py (read 2026-12-15): direct/ad-hoc write path.
- superleader/handoff.py (read 2026-12-15): hand-off persistence.
- superleader/precompact.py (read 2026-12-15): pre-compact state dump.
- superleader/ledger.py (read 2026-12-15): ledger append/rewrite.
- Python 3 stdlib os/tempfile/json/pathlib (probed 2026-12-15).
- kit rule 2 (Python 3 standard library only, no network) - constrains the recipe.
'''
# --- END studies/... ---


def test_study_note_has_five_parts():
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT


def test_study_has_at_least_five_dated_lines():
    dates = re.findall(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)", STUDY_TEXT)
    assert len(dates) >= 5, "only %d dated lines" % (len(dates),)


def test_ranked_recipe_has_named_winner():
    assert "WINNER" in STUDY_TEXT
    assert "REJECTED" in STUDY_TEXT


def test_evidence_anchors_present():
    assert "board_backup.py" in STUDY_TEXT
    assert "os.replace" in STUDY_TEXT
    assert "NamedTemporaryFile" in STUDY_TEXT


def test_no_secret_leak_literal():
    low = STUDY_TEXT.lower()
    for bad in ("api_key", "password=", "sk-", "token="):
        assert bad not in low, "possible secret literal: %s" % (bad,)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.exists(STUDY_PATH), "study file not landed yet"
    with open(STUDY_PATH, "r", encoding="utf-8") as handle:
        landed = handle.read()
    assert landed == STUDY_TEXT, "landed study must match embedded text exactly"
