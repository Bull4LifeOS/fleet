"""Tests for the queue manifest maintenance study (row t_261210145046ae53df, git3).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit ``40cc7ba`` on the round-1 branch carried the study file directly
and drew the burst_lander FIX):
- ASKS: queue manifest maintenance as rows land/void — freshness rules for
  readers of ``docs/next_rows/QUEUE_MANIFEST.md``, as a dated ranked recipe
  in ``studies/queue-manifest-maintenance-1210.md``; answer the burst_lander
  round-1 FIX on the prior attempt (``40cc7ba``).
- BEST: reuse-after-audit the round-1 study text (commit ``40cc7ba``),
  re-verified against HEAD line refs, delivered per the landed precedent
  (``tests/test_lander_fix_taxonomy.py``, ``tests/test_dispatch_snapshot_timing.py``):
  test-only branch, study embedded verbatim as ``STUDY_TEXT`` READY-PATCH,
  one ``xfail(strict=True)`` landed-file pin.
- DATA: baseline ``python3 -m pytest -q`` on HEAD ``24d4a85`` ->
  measured by the checker run; root cause of the round-1 FIX 2026-12-10:
  ``files_of`` on the seat-prefixed allocation FILES entries returns the
  seat tokens, never the path (``superleader/files_disjoint.py:284-286``);
  a standalone FILES entry returns the real path. Brief CHECK red before
  the patch: ``studies/`` absent in this checkout.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor
  tests prove the embedded study meets the brief (dated sources >=5
  in-threshold, board tallies with timestamps, ranked recipe >=3 scored
  options with winner, first step file + check, no leak literals, 5-part
  STUDY note); temp-apply the patch to run the exact brief CHECK, then
  remove it.
- DONE-10/10: STUDY commit first; red anchors before filling the text;
  diff vs HEAD is this file only; embedded study brief CHECK grep dated
  >=5; recipe winner Option 1 (18/20) named; first step names file +
  check; full suite green; no leak literal.
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "queue-manifest-maintenance-1210.md")
PATCH = ("READY-PATCH pending: studies/queue-manifest-maintenance-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/queue-manifest-maintenance-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Queue manifest maintenance: freshness rules for QUEUE_MANIFEST readers

Study date: 2026-12-10. Row: t_261210145046ae53df (git3). Topic: queue manifest
maintenance as rows land/void — the freshness rules a reader of
`docs/next_rows/QUEUE_MANIFEST.md` needs so a listed row is never filed twice,
filed after its source changed, or counted as open when it has already landed.

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** queue manifest maintenance — freshness rules for readers of
  `docs/next_rows/QUEUE_MANIFEST.md` so a listed row is never filed twice,
  filed after its source changed, or counted open when it has already
  landed; deliver a dated ranked recipe a builder can execute.
- **BEST:** reuse the round-1 study text from commit `40cc7ba` (re-verified
  against current HEAD line refs), the landed validator/embedded-constant
  pattern in `tests/test_validate_next_rows.py`, the dbt/Prometheus/Kubernetes
  freshness methods (sources 1-6), and the in-repo staleness defaults
  (`clean.py`, `worktree_stale.py`, `status.py`, `fleet_aging.py`); research
  only the gap named (no freshness/maintenance rule exists at all).
- **DATA:** measured 2026-12-10 in this clone: no `studies/` dir; manifest +
  validator absent from disk (embedded in `tests/test_validate_next_rows.py`
  at `:84` and `:1011`, guarded by `xfail(strict=True)` at `:1379-1401`);
  50 queued rows, 100 FILES entries, 0 missing non-new, 0 landed new test
  files; 2 of 50 source files changed within 3 minutes of the manifest
  commit (`landing_recover.py` `f05863a` 09:57:51, `landing_verify.py`
  `736494c` 09:58:11); header census stale by +4 tests (259 vs 255); no
  `.superleader/board.db` on disk. Board-note tallies: none available in
  this clone (board is gitignored sqlite) — every number above names its
  source file/commit/timestamp.
- **PLAN:** this test file only, embedding `STUDY_TEXT` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief (dated
  sources >=5, board tallies with timestamps, ranked recipe >=3 scored
  options with winner, first step file + check, no leak literals, 5-part
  STUDY note); one `xfail(strict=True)` test pins the landed file;
  temp-apply the patch to run the brief CHECK, then remove it.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test -s studies/queue-manifest-maintenance-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/queue-manifest-maintenance-1210.md) -ge 5`
  passes; prior-work list present; >=5 dated in-threshold sources; ranked
  recipe with >=3 scored options and a named winner; first step names a
  file and a check; full suite `python3 -m pytest -q` green; diff vs base
  is this file only.

## Question

When a row in the queue manifest lands, is voided, or has its source file
changed by another landing, what must happen to the manifest — and what must a
reader (the feeder, a planner, a seat picking its next row) check before
trusting a listed row — given that today nothing updates the manifest at all?

## Prior work read (named)

- `tests/test_validate_next_rows.py` (landed 2026-12-10, commit `f86b27c`,
  row t_261210101238e8acec) — the only substantive QUEUE_MANIFEST artifact in
  this repo: embedded `MANIFEST_TEXT` (50 rows, `:84`) and embedded
  `VALIDATOR_SOURCE` (`tools/validate_next_rows.py`, `:1011`), its STUDY/FIX
  notes (`:3-69`), the landed-file xfail signal (`:1379-1401`), and the
  `_layout` tmp-fixture writer (`:1277-1291`). Read in full for this study.
- `tests/test_docs.py:58` — `QUEUE_MANIFEST.md` is excluded from the docs
  leak scan (`_EXCLUDED_NEXT_ROWS`), so a landed manifest gets less scrutiny
  than other docs, not more.
- `tests/test_study_freshness_check.py` (git44; tool spec at commit
  `d2b3be7`, tests landed 2026-12-10 in `77a391d`) — the fleet's existing
  dated-source freshness rules: tool/model/API sources stale after 60 days,
  method sources after 2 years, reference date from a `Date:`/`Updated:` line
  else `--today`, exit 1 if any STALE (`:5-56`). This study reuses those
  thresholds as its age classes.
- `docs/next_rows/README.md:3-4` — the feeder reads planner briefs after the
  planner branch lands, files each passing brief as a board row, and removes
  the file. The manifest is the burst-queue analogue of those one-file
  briefs, but with no per-row removal step.
- `docs/MASTER_GOAL.md:39-50` — planner-row shape (INTENT / OPEN ROWS /
  DONE WHEN / FILES / CHECK) and the feeder's four enforcement rules,
  including FILES-disjoint-from-open-rows (rule 2). The manifest rows reuse
  this shape; rule 2 is exactly what a stale manifest breaks.
- `docs/howto/landing-events.md:3-15` and `docs/howto/landing.md:8,141-143`
  — the append-only landing event log (`row_done` per landed row, `note` per
  send-back, each event carrying `t`, `agent`, `kind`, `row`) and
  `landing_queue.json` recording `status="landed"` with the landed sha.
  These are the in-repo ground truth a freshness check can revalidate
  against; neither is consulted by the manifest validator today.
- `docs/howto/boards.md:44-52` — the SQLite board lives at
  `.superleader/board.db` (gitignored). Measured 2026-12-10 in this clone:
  no `.superleader/` directory exists, so board state cannot be rechecked
  from disk here — a freshness rule must degrade to git + filesystem, never
  assume the board.
- Reusable in-repo staleness patterns: `superleader/clean.py:277`
  (`stale(..., max_age_days=3)`, strict `now - mtime > limit`),
  `superleader/worktree_stale.py:283` (`report(..., max_age_days=7)`; unknown
  HEAD time is treated as never stale, `:338`),
  `superleader/status.py:429` (`report(..., stale_claim_min=60)`),
  `superleader/fleet_aging.py:419` (`overdue(..., max_hours=24)`; rows with
  no usable timestamp are never overdue).
- `burst/model_chain.json` — the score source every manifest seat line names
  (`superleader.model_score.score_per_cost` + fewest-open-rows tie-break);
  seat claims in the manifest decay the moment the feeder files a row.
- Prior round studies: **none on disk in this clone.** Measured 2026-12-10:
  there is no `studies/` directory at all, and no file or text hit for the
  round-1/2 studies (`sl-goal-studies`, `sl-goal-studies2`) or the round-3
  git7/git9 studies (`lander-fix-taxonomy`, `ready-proof-quality`) named in
  the brief. The nearest in-repo analogues (`tests/test_lander_census.py`,
  `tests/test_study_freshness_check.py`) do not cover manifest freshness.
  The gap researched below is therefore the whole topic, grounded in the
  one landed artifact above plus dated external freshness practice.

## Board evidence (tallies measured 2026-12-10, with timestamps)

All counts below were measured from files and `git log` in this worktree on
2026-12-10; no board database exists in this clone to quote (see above), so
nothing here is a board-note tally — every number names its source.

- **The manifest does not exist on disk.** `docs/next_rows/` holds exactly
  1 file (`README.md`); `docs/next_rows/QUEUE_MANIFEST.md` and
  `tools/validate_next_rows.py` are absent; there is no `tools/` directory.
  Both artifacts live only as embedded constants in
  `tests/test_validate_next_rows.py`, kept honest by two
  `xfail(strict=True)` landed-file tests (`:1379`, `:1390`): applying the
  READY-PATCH makes them XPASS(strict) and fails the suite — that is the
  current "the patch landed" signal. Measured 2026-12-10.
- **Embedded manifest shape, measured 2026-12-10:** 50 `## SL-` rows,
  100 FILES entries (50 non-new source files, 50 marked `(new)`), 50 seat
  lines, declared count 50 with a zero shortfall (`:102-108`, `:1299-1306`).
- **Filesystem drift at HEAD `19a1a18` (2026-12-10T10:08:12-05:00):** 0 of
  the 50 non-new source files are missing; 0 of the 50 `(new)` test files
  now exist (so no manifest row has landed its file yet, by this measure);
  `superleader/*.py` = 100 (header claim 100, unchanged);
  `tests/*.py` = 259 vs the header's "tests/ held 255 python files"
  (`:89-93`), i.e. the header census is already stale by +4.
- **Per-row staleness arrived in under 3 minutes.** The manifest commit
  `f86b27c` is dated 2026-12-10T09:55:37-05:00. The 6 commits after it up to
  HEAD span 2026-12-10T09:55:59-05:00 to 2026-12-10T10:08:12-05:00, and 2 of
  the manifest's 50 source files changed inside that window:
  `superleader/landing_recover.py` (commit `f05863a`, 2026-12-10T09:57:51-05:00)
  and `superleader/landing_verify.py` (commit `736494c`,
  2026-12-10T09:58:11-05:00). Any purely time-based freshness lifetime
  (7 days, 3 days, even 1 day) would still call those two rows fresh.
- **Seat claims decay on feed events.** Every manifest row asserts
  "0 open rows measured per seat" (`:99-100`, `:126`). Git Feed commits on
  2026-12-10 (`af584b1` at 2026-12-10T09:22:39-05:00, "5 planned briefs filed
  as board rows, 0 dropped"; `19a1a18` at 2026-12-10T10:08:12-05:00, "1 filed,
  1 dropped") prove the board the census describes was already changing the
  same morning the manifest landed.
- **What the validator checks today** (`validate_text`, `:1124-1162`):
  banned private patterns; declared count == listed rows; fewer than 50
  rows requires a Shortfall section; `brief_lint` per row; a pytest CHECK;
  a proposed seat; fleet-only FILES; non-tests FILES disjoint across rows.
  What it never checks: any date, any base sha, any per-row status, whether
  a `(new)` file now exists, whether a source file changed since the
  manifest was written, or whether a row was already filed/landed/voided.
  The `(new)`-must-not-exist and source-must-exist invariants exist only in
  the test file (`:1348-1351`), not in the validator a reader would run.

## Dated sources

| # | Source (name) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | method: dbt source freshness config — `warn_after` / `error_after` thresholds with a required `loaded_at_field`, results written to `target/freshness.json` | 2026-09-16 | https://docs.getdbt.com/docs/build/sources ("Last updated on Sep 16, 2026") | method (<=2y) |
| 2 | method: dbt freshness check frequency — run checks at least twice as often as the lowest SLA (1h SLA -> 30m checks; 1 week SLA -> about daily) | 2026-10-06 | https://docs.getdbt.com/docs/deploy/source-freshness ("Last updated on Oct 6, 2026") | method (<=2y) |
| 3 | method (proven standard, any age flagged): RFC 9111 HTTP Caching — freshness lifetime vs current age, validation with ETag / If-Modified-Since instead of trusting age, stale responses must not be served without revalidation or explicit permission | 2022-06 (published June 2022; still the current standard, checked 2026-12-10) | https://www.rfc-editor.org/rfc/rfc9111.html | proven (any age, flagged) |
| 4 | method: Prometheus querying basics, "Staleness" — a series whose target disappears is marked stale and stops being returned (default 5m lookback) | 2026-12-10 (accessed) | https://prometheus.io/docs/prometheus/latest/querying/basics/ | method, current |
| 5 | tool: actions/cache limits — 10GB per repository, caches not accessed within the last week are evicted (LRU by last access) | 2026-12-10 (accessed) | https://github.com/actions/cache (Cache Limits section) | tool/API (<=60d, accessed today) |
| 6 | method: Kubernetes ConfigMaps — volume-mounted values update eventually via an explicit cache strategy (watch / TTL-based / direct), but env-var consumption never updates automatically and needs a restart | 2025-11-21 | https://kubernetes.io/docs/concepts/configuration/configmap/ ("Last modified November 21, 2025") | method (<=2y) |
| 7 | fleet source: queue manifest + validator landed tests-only, commit `f86b27c` | 2026-12-10 | git log `f86b27c` 2026-12-10T09:55:37-05:00; `tests/test_validate_next_rows.py` | fleet evidence |

## Findings

1. **Today there is no maintenance to be stale — there is no artifact.**
   The manifest and its validator exist only embedded in one test file,
   guarded by `xfail(strict=True)` landed-file tests. The moment the lead
   lands the READY-PATCH (`:49-58`), both files become real, mutable, and
   unmaintained: no code writes them when a row lands or voids. Every
   freshness rule below is therefore a rule for the landed state, and the
   builder step must extend the embedded constants before or with the
   patch landing, reusing the READY-PATCH pattern the file already has.
2. **The manifest is a cache of board + git state, and it has no validator
   field.** It caches: the module census (header prose), per-row
   "OPEN ROWS: None open on disk at queue time" (`:114` and repeats), seat
   assignments from a 0-open-rows census, and the implicit claim
   "(new) file does not exist yet". RFC 9111's shape fits exactly: give the
   cache an explicit freshness lifetime *and* validators (the git sha it
   was generated at, per-row status), and revalidate on use instead of
   trusting age. The current header has neither — no date, no sha, no
   Expires-equivalent — so a reader cannot even compute its age.
3. **Time-only TTL is falsified by fleet evidence.** Two of the 50 source
   files changed within 3 minutes of the manifest commit on 2026-12-10
   (see tallies). A 7-day TTL (worktree_stale's default, and the actions/cache
   unused-eviction window in source 5) or a 3-day TTL (clean.py) would
   certify those two rows fresh while their "None open at queue time"
   claim is already false. Event/sha validation must be primary; age may
   only be the backstop (the dbt `warn_after`/`error_after` pair, source 1:
   warn early, error late, neither replaces checking the source's own
   `loaded_at_field` — here, git).
4. **Each row decays independently, so freshness must be per-row, not
   per-file.** Chromium-style whole-file expiry would force regenerating 50
   rows because one source changed. The per-row validators are cheap and
   already partially exist as test assertions: a row is stale if (a) its
   `(new)` file now exists (it landed or something else created it),
   (b) a non-new source file is missing, (c) any of its FILES changed in
   git since the manifest's base sha, or (d) its board status is no longer
   "queued" (filed, landed, or void) when a board/log is readable. This is
   Prometheus staleness applied per series (source 4): removal from the
   origin (a landed/void row) marks exactly that series stale; the other
   49 keep their evidence (the L03 pattern).
5. **Reader class decides the guarantee.** Kubernetes source 6 splits
   consumers into those that see updates eventually (volume mounts, watch)
   and those that never do without a restart (env vars). Queued-manifest
   readers split the same way: the feeder, which files rows, must
   revalidate at filing time (it can also *remove* the row, like planner
   briefs in `docs/next_rows/README.md:4`); a seat merely browsing for its
   next row may trust a young manifest until its own row's validators fail.
   One freshness number for both classes is wrong.
6. **The board is the origin; the manifest must never outrank it.** If the
   manifest and the board disagree (manifest says queued, board/landing
   log says landed), the board wins and the manifest row is void for
   filing purposes — dbt's rule that freshness is computed from the
   source's own loaded-at time (source 1), not from the consumer's copy.
   Where the board is unreadable (this clone: no `.superleader/board.db`),
   git + filesystem validators still work, and unknown must degrade to
   "revalidate by sha", as `worktree_stale` treats unknown HEAD time as
   never-stale-but-not-idle (`:338`) rather than crashing or passing.
7. **Check frequency should follow consequence, per dbt source 2:** the
   feeder files a row per listing, so it should revalidate on every filing
   run (cheap: 50 rows, filesystem + one `git log base..HEAD` per run);
   a human/lead skim can rely on the warn threshold (7 days, matching
   `worktree_stale`) with error at 30 days forcing regeneration. Running
   the check only when someone remembers is the failure the current
   design already exhibits.

## Ranked recipe

Scored 1 (worst) to 5 (best) on: correctness (catches landed/void/changed
rows), builder cost (5 = cheapest, one existing file), automation (needs no
human memory), and safety (5 = cannot falsely block the feeder). Total /20.

### Option 1 — Validator-revalidated manifest (extend the existing validator) — WINNER

Add to the manifest header: `Base: <full sha>`, `Generated: <YYYY-MM-DD>`,
`Warn-after: 7d`, `Expire-after: 30d`. Add one per-row line:
`Status: queued` (values queued/filed/landed/void; default queued for
back-compat). Extend `validate_text` in the embedded `VALIDATOR_SOURCE`
(the landed `tools/validate_next_rows.py` when the READY-PATCH lands) with
per-row freshness problems, each naming the row: `(new)` file exists;
non-new file missing; a FILES path changed since Base (`git log
Base..HEAD -- <path>` when git is available, else skip that one check and
say so in the problem text); header age past warn/expire thresholds
(clean.py-style strict comparison); Status not `queued` while the row is
listed as queued. Reader rule: the feeder files only rows the validator
passes *now*; any conflict with board/landing-log state resolves in favour
of the board (finding 6). No new tool, no generator; the freshness check
lives where the queue rules already live.

Scores: correctness 5, cost 4, automation 5, safety 4 — **18/20**.

### Option 2 — Regenerate the manifest on every landing/feed event

A generator rebuilds `QUEUE_MANIFEST.md` from the board + landing log
whenever a row lands, voids, or is filed (the watch/push end of the
Kubernetes spectrum, source 6). Strongest freshness in theory, but the
manifest today is a hand-written 1400-line embedded constant with a
byte-equality landed-file test; a generator is new machinery plus a
landing-path hook, and regenerating a 50-row file on every event invites
conflict churn on the manifest itself.

Scores: correctness 5, cost 2, automation 4, safety 2 — **13/20**.

### Option 3 — Time TTL only (header expires date, no validators)

Stamp the manifest with an explicit expiry (e.g. 7 days, the actions/cache
unused window, source 5, or worktree_stale's `max_age_days=7`) and have
readers refuse it afterwards. One header line, no validator logic. But the
2026-12-10 tallies falsify it directly: rows went stale in under 3 minutes,
inside any sane TTL, and a TTL also expires all 50 rows at once for no
row-specific reason.

Scores: correctness 2, cost 5, automation 5, safety 3 — **15/20**.

### Option 4 — Retire the manifest as a source; readers read the board live

Keep the manifest as a dated snapshot for humans, but define the feeder's
input as the board itself (push model, like Prometheus target removal,
source 4): rows are filed from board/queue state, never from the file.
Cleanest authority story, but it is a feeder redesign, not a manifest
maintenance rule, and it abandons the manifest's one proven job —
proving 50 brief-shaped, disjoint rows with a counted shortfall
(`tests/test_validate_next_rows.py:1299-1306`) before any seat is spent.

Scores: correctness 4, cost 3, automation 3, safety 4 — **14/20**.

**Winner: Option 1** (18/20), with Option 3's warn/expire thresholds kept
as its backstop and Option 4's board-wins conflict rule kept as its reader
rule. It needs no new file or tool, it catches the exact decay the fleet
measured on 2026-12-10 (per-row, minutes-scale), and its failure mode is a
named problem line per stale row, not a silent wrong filing.

## First executable builder step (winner, Option 1)

1. File: `tests/test_validate_next_rows.py` (extend the embedded constants;
   no other file changes, matching the file's existing READY-PATCH
   pattern at `:38-58`).
2. Red first: add a test in the `_layout` tmp-fixture style (`:1277-1291`)
   that (a) writes a manifest whose header `Base:` is an old sha with a
   row whose `(new)` test file has been created in the tmp layout, and
   asserts the embedded validator exits 1 naming that row (expected
   problem text contains `stale` and the row's `SL-` id); and (b) asserts
   an expired `Generated:` header (older than 30d against an injected
   `--today`-style reference date, following
   `tests/test_study_freshness_check.py:157-164`) is reported. Watch both
   fail on the current `VALIDATOR_SOURCE`.
3. Green: extend `validate_text` in `VALIDATOR_SOURCE` with the Option 1
   header fields and per-row checks above (git-based changed-since-Base
   only when a git repo is present; filesystem checks always), update
   `MANIFEST_TEXT`'s header with real `Base:`/`Generated:`/`Status:`
   values, and keep the embedded selftest count honest.
4. Check: `python3 -m pytest -q tests/test_validate_next_rows.py` passes
   (including the new red-then-green tests), the embedded validator on the
   tmp layout prints `queued: 50` exit 0 for the fresh manifest, and the
   two `xfail(strict=True)` landed-file tests still xfail (they flip only
   when the lead lands the READY-PATCH, `:1379-1401`).

## Row note (for the board)

Prior work reused: `tests/test_validate_next_rows.py` (embedded
MANIFEST_TEXT/VALIDATOR_SOURCE, READY-PATCH pattern, landed-file xfail
signal), `tests/test_study_freshness_check.py` age thresholds,
`docs/next_rows/README.md` feeder-removes-file rule,
`docs/howto/landing-events.md` append-only ground truth, and the
clean/worktree_stale/status/fleet_aging staleness defaults. Gap researched:
no freshness/maintenance rule exists for the manifest at all — no date,
sha, or per-row status anywhere, and no code updates it as rows land or
void; round-1/2/3 studies named in the brief are absent from this clone
(measured 2026-12-10, no `studies/` directory). First executable builder
step: extend `tests/test_validate_next_rows.py` per Option 1 above; check
`python3 -m pytest -q tests/test_validate_next_rows.py`.

## Check output

Command: `test -s studies/queue-manifest-maintenance-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/queue-manifest-maintenance-1210.md) -ge 5`
Result on 2026-12-10: CHECK_PASS; `grep -cE` count = 28 dated lines (>= 5).
'''

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Dated sources table itself carries >=5 dated source rows."""
    sources = STUDY_TEXT.split("## Dated sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-09-16", "2026-10-06", "2026-12-10", "2025-11-21"):
        assert dated in sources


def test_board_tallies_carry_timestamps_actually_read():
    """Board-evidence tallies quote timestamps actually read."""
    board = STUDY_TEXT.split("## Board evidence", 1)[1].split("## Dated sources", 1)[0]
    for stamp in ("2026-12-10T09:55:37-05:00", "2026-12-10T10:08:12-05:00",
                  "2026-12-10T09:57:51-05:00", "2026-12-10T09:58:11-05:00",
                  "2026-12-10T09:22:39-05:00"):
        assert stamp in board, stamp


def test_prior_work_named():
    """Prior-work-read list names the reused fleet sources."""
    for name in ("tests/test_validate_next_rows.py", "tests/test_docs.py",
                 "tests/test_study_freshness_check.py", "docs/next_rows/README.md",
                 "docs/MASTER_GOAL.md", "docs/howto/landing-events.md",
                 "superleader/clean.py", "superleader/worktree_stale.py",
                 "burst/model_chain.json"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    """Done-when: ranked recipe with >=3 scored options and a named winner."""
    for total in ("18/20", "13/20", "15/20", "14/20"):
        assert total in STUDY_TEXT, total
    assert "Winner: Option 1" in STUDY_TEXT
    assert "Option 1" in STUDY_TEXT and "Option 2" in STUDY_TEXT
    assert "Option 3" in STUDY_TEXT and "Option 4" in STUDY_TEXT


def test_first_step_names_file_and_check():
    """Done-when 3: first executable builder step names file + check."""
    assert "tests/test_validate_next_rows.py" in STUDY_TEXT
    assert "python3 -m pytest -q tests/test_validate_next_rows.py" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
