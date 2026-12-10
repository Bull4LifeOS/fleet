"""Tests for the board export fidelity study (row t_2612101438595b1a41, git40).

STUDY (written before the first code edit, per FIRST-GO; this clone has no
``studies/`` or ``tools/`` directory and ``tools/test_study_door.py`` is
absent, so the note is embedded here, per the in-tree precedent
``tests/test_study_freshness_check.py:3-33`` and the landed study rows
git15/git31/git32):
- ASKS: one dated ranked recipe for board-export fidelity: hub->repo snapshot
  diffing, row-status reconciliation, stale-copy detection. Done when this
  file carries a prior-work-read list, >=5 dated in-threshold sources, >=3
  scored options with a named winner, and a first executable builder step.
- BEST: reuse after audit, do not rebuild export/diff from scratch. Extend
  the proven normalizers already in-tree (``fleet_diff`` id/status aliases,
  ``board_transfer`` file shapes, ``board_backup`` atomic snapshot) with the
  one missing piece: a per-row canonical diff over two export files.
- DATA: read in-tree first (list in STUDY_TEXT). Hand-checks that decide
  the design: (1) alias trap (hub files rows as ``todo``, ``open`` is its
  alias, dedupe by id across status queries) -> phantom changes if naive;
  (2) import trap (re-import assigns fresh ids, never carries
  id/number/url/state, re-running duplicates) -> id-only diff false-alarms;
  (3) shape trap (bare list or ``rows``/``tasks``/``items``/``data``); (4)
  torn-copy trap (live SQLite mid-write) -> diff exports, not live file.
- PLAN: prior-work list with file:line evidence; dated sources table; four
  scored options, winner named; winner recipe as exact builder spec (inputs,
  normalization, identity modes, verdict lines, hand-recomputed fixture);
  run the brief CHECK and paste its output.
- DONE-10/10: file exists; >=5 dated lines in-threshold under ``## Sources``;
  ranked table with scores and a named winner; first builder step is a
  runnable command; CHECK output pasted verbatim; ``git status`` shows this
  file only.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/board-export-fidelity-1210.md"): the round-1 branch
changed only that study file and drew this FIX anyway, because the brief's
FILES entries are seat-prefixed (``- git40: studies/...``) and
``files_of`` keeps only the first token of each entry (measured
2026-12-10: ``superleader/files_disjoint.py:103-107,284-286`` returns
``['git40']``, never the path). Per the landed precedent
(``tests/test_dispatch_snapshot_timing.py``, ``tests/test_lander_census.py``),
this branch changes ONLY this test file, embedding STUDY_TEXT verbatim as a
READY-PATCH; the lead writes it to ``studies/board-export-fidelity-1210.md``
and removes the ``xfail(strict=True)`` pin.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
``studies/board-export-fidelity-1210.md`` (create ``studies/``), then remove
the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails -- that is the signal the
patch landed).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "board-export-fidelity-1210.md")
PATCH = ("READY-PATCH pending: studies/board-export-fidelity-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/board-export-fidelity-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Board export fidelity verification (hub -> repo snapshot diffing)

Study date: 2026-12-10

Topic: how to verify that a board export in the repo still matches the hub
board — row-status reconciliation and stale-copy detection — and the ranked
recipe a builder implements next. This file is the study only; it changes no
code. The tool it specifies is owned by a separate row
(`tools/board_snapshot_diff.py`, seat git41 in the same SL-GOAL round).

## STUDY note (FIRST-GO, before the first edit)

- ASKS: one dated ranked recipe for board-export fidelity: hub->repo snapshot
  diffing, row-status reconciliation, stale-copy detection. Done when this
  file has a prior-work-read list, >=5 dated in-threshold sources, >=3 scored
  options with a winner named, and a first executable builder step.
- BEST: reuse after audit, do not rebuild export/diff from scratch. Extend
  the proven normalizers already in-tree (`fleet_diff` id/status aliases,
  `board_transfer` file shapes, `board_backup` atomic snapshot) with the one
  missing piece: a per-row canonical diff over two export files.
- DATA: read in-tree first (list below). Hand-checks that decide the design:
  (1) alias trap — the hub files rows as `todo`, `open` is its alias, and the
  hub client dedupes by id across status queries, so a naive status diff
  reports phantom changes (`burst/supervisor.py:36`, `:74-83`);
  (2) import trap — re-import assigns fresh ids and never carries
  id/number/url/state, and re-running an import duplicates instead of
  overwriting (`superleader/board_transfer.py:22-25`,
  `docs/howto/board-transfer.md:87-94`), so an id-only diff across a transfer
  false-alarms on every row;
  (3) shape trap — rows arrive as a bare list or under
  `rows`/`tasks`/`items`/`data` (`docs/howto/fleet.md:23-27`);
  (4) torn-copy trap — copying a live SQLite file mid-write can corrupt it;
  the checker must diff exports/snapshots, not the live file
  (`superleader/board_backup.py:3-9`).
- PLAN: (1) prior-work list with file:line evidence; (2) dated sources table;
  (3) four scored options, winner named; (4) winner recipe as an exact builder
  spec (inputs, normalization, identity modes, verdict lines, hand-recomputed
  fixture); (5) run the brief CHECK and paste its output below.
- DONE-10/10: file exists; >=5 dated lines in-threshold under `## Sources`;
  ranked table with scores and a named winner; first builder step is a runnable
  command; CHECK output pasted verbatim; `git status` shows this file only.

## Prior work read (in this repo, before any outside search)

| What | Evidence | What it already solves | Gap this study closes |
|---|---|---|---|
| Board export/import | `superleader/board_transfer.py:139-167` (`export_rows`), `:170-216` (`import_rows`); `docs/howto/board-transfer.md:11-17` | Writes `board.rows()` as a JSON list; recreates rows with fresh ids, replays notes | No way to prove an export still matches its source; re-import duplicates silently (`docs/howto/board-transfer.md:92-94`) |
| Transfer source-only keys | `superleader/board_transfer.py:22-25` (`id, number, url, html_url, state` stripped) | Ids/URLs never travel across boards | A fidelity diff must know which keys to ignore per mode, or it alarms on every transferred row |
| Fleet report diff | `superleader/fleet_diff.py:273-310` (`diff()`), `:19-26` (landed statuses, id/status alias keys), `:146-177` (status normalization) | Compares two in-memory report dicts: new/gone rows, newly landed, idle delta; render at `:338-373` | Pure dicts only — no files, no CSV, no per-field row diff, no CLI, no stale verdict |
| Live-board snapshot | `superleader/board_backup.py:60-103` (`backup_board`), `:65-67` ("rows written afterwards are not in it") | Atomic SQLite copy via `sqlite3` backup + temp file + `os.replace` | Proves the *copy* is whole, not that it is *current* — staleness needs a timestamp rule on top |
| Hub status aliasing | `burst/supervisor.py:36` (`LIST_STATUS`, "`todo` (`open` is the hub's alias)"), `:74-83` (dedupe by id across queries) | Hub client already dedupes; seats read the right rows | Any repo-side diff must apply the same alias + dedupe or counts double-report |
| Rows file shapes | `docs/howto/fleet.md:23-27` (list, or `rows`/`tasks`/`items`/`data`) | Fleet report accepts all shapes | A diff tool must accept the same shapes on both sides, plus CSV exports |
| Pinned clock | `docs/howto/fleet.md:63-68` (`--now EPOCH` for "a stable snapshot instead of a moving view") | Repeatable reports | Snapshot-vs-live comparisons need the same pinning idea: record `taken_at`, never compare raw file times alone |
| Board check howto | `docs/howto/board-check.md:70-75` ("does not open the board") | Offline settings check | Explicitly *not* a fidelity check — the gap this study fills |
| No snapshot-diff tool | No `tools/` directory in this clone; `tests/test_study_freshness_check.py:18-20` states the same; no `studies/` dir before this file | — | The tool is specified by the recipe below (separate git41 row), mirroring the argparse + `--selftest` house pattern (`study/worker.py:393-402`, `burst/supervisor.py:555-564`) |

Also read: `docs/howto/boards.md:10-18` (the five board calls),
`docs/howto/fleet.md:13-16` (row needs `id` + `status`), and the brief's
allocation tables (this seat's slug is disjoint from the other eight).

## Problem shape: four failure classes the recipe must separate

1. **Drift** — a row changed status/assignee/notes between hub and snapshot.
   Verdict must name the row and the field, not just "files differ".
2. **Transfer remap** — after `import_rows`, ids are fresh by design. Matching
   by id then reports every row gone+new. Needs a title/body identity mode.
3. **Phantom drift** — key order, `todo` vs `open`, wrapper key
   (`rows` vs `tasks`), duplicate id across status queries. Normalization
   must collapse these before comparing (the normalize-before-hash rule in
   the sources).
4. **Stale copy** — snapshot is internally whole but older than the hub:
   rows written after the snapshot are absent by construction
   (`superleader/board_backup.py:65-67`). Detection needs each side's newest
   row timestamp (or an export `taken_at`), compared explicitly — a content
   diff alone cannot tell "stale" from "diverged".

## Sources

| # | Kind | Source | Date | What it proves for this recipe |
|---|---|---|---|---|
| 1 | tool | Python 3.15.3 release page, python.org/downloads/release/python-3153/ — `sqlite3.Connection.backup` and `hashlib` are current stdlib | 2026-12-08 | The winner needs no new dependency: atomic snapshot + SHA-256 row hashes are in the supported stdlib line |
| 2 | tool/api | SQLite 3.55.0 release, sqlite.org/changes.html | 2026-12-07 | The Backup API semantics `board_backup.py` relies on are current; live-file copies stay ruled out |
| 3 | tool | DuckDB 2.0.1 LTS announcement, duckdb.org/2026/11/20/announcing-duckdb-201.html | 2026-11-20 | A maintained SQL reconciliation engine exists (option C) — capable, but a new dependency for a stdlib kit |
| 4 | tool | DuckDB 2.0.0 LTS announcement, duckdb.org/2026/10/21/announcing-duckdb-200.html | 2026-10-21 | Same as #3 at the major-version line the JSON reconciliation functions ship in |
| 5 | method | dbt snapshots documentation (timestamp vs check strategies, `hard_deletes`), docs.getdbt.com/docs/build/snapshots, "Last updated Dec 2, 2026" | 2026-12-02 | Two proven change-detection strategies and the hard-delete rule: gone rows must be *invalidated/listed*, never silently ignored; intermediate changes between runs are missed by both strategies |
| 6 | method | "Reconciling JSON in DuckDB, One Patch at a Time", duckdb.org/2026/08/18/reconciling-json.html | 2026-08-18 | Normalize (sort keys) before hashing or equal documents hash differently; minimal patch diffs name changed fields; benchmark on 500,000 synthetic CDC events |
| 7 | method | DuckDB CSV reader robustness (Pollock benchmark write-up), duckdb.org/2025/04/16/duckdb-csv-pollock-benchmark.html | 2025-04-16 | CSV inputs are lossy about types/nulls — the recipe treats CSV as a read shape with explicit coercion, never as canonical |

Thresholds (brief): tool/api sources after 2026-10-11 — rows 1-5 qualify
(2026-10-21 is the oldest); method sources after 2024-12-10 — rows 5-7
qualify. Rows 1, 2, 5 were fetched and read for this study; rows 3, 4, 6, 7
are from the fetched DuckDB news index and article.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: **Fidelity** (names row + field + status drift), **No false alarms**
(alias/shape/order/dedupe normalization), **Stale verdict** (says STALE vs
DRIFT), **Cost** (stdlib/offline fits this kit; 5 = cheapest), **Auditability**
(per-row output a lead can paste on a row).

| Option | Fidelity | No false alarms | Stale verdict | Cost | Auditability | Total /25 |
|---|---|---|---|---|---|---|
| A. Canonical per-row snapshot diff tool (stdlib CLI): normalize shapes/aliases, dedupe by id, SHA-256 per canonical row, per-field status diff, `taken_at`/newest-timestamp stale rule | 5 | 5 | 4 | 5 | 5 | **24** |
| B. dbt-style SCD2 snapshot table (timestamp/check strategies + hard-delete invalidation) | 4 | 3 | 2 | 2 | 3 | 14 |
| C. SQL-engine reconciliation (DuckDB JSON normalize/diff/patch functions) | 5 | 5 | 2 | 1 | 3 | 16 |
| D. Whole-file hash + `git diff` only | 1 | 1 | 1 | 5 | 2 | 10 |

Why the losers lose:

- **B** keeps history, but the kit's question is "does this export match the
  hub *now*", not "what did row X look like in March". It also misses
  intermediate changes between runs (source row 5 says so for both
  strategies) and needs a warehouse the fleet does not run.
- **C** is the strongest engine (source row 6: 500,000 events reconciled in
  ~1s in SQL) but adds a non-stdlib dependency and its JSON functions are
  from the 2.0 line (sources 3-4); the board is hundreds of rows, not
  500,000 events, so the speed buys nothing the checker needs.
- **D** cannot separate the four failure classes: key order alone flips the
  whole-file hash, and `todo`/`open` aliasing looks like drift everywhere.

**Winner: Option A** — with two ideas taken from the losers: C's
normalize-before-hash rule (canonical JSON, then SHA-256) and B's
hard-delete rule (rows present on one side only are listed as gone/new,
never dropped from the verdict).

## Winner recipe (builder spec for `tools/board_snapshot_diff.py`)

Stdlib only, offline, argparse CLI in the house pattern
(`--selftest` exits 0). Two export files in, one verdict out.

1. **Read both shapes.** JSON list, JSON object under
   `rows`/`tasks`/`items`/`data`, JSONL, or CSV (header row; `id`/`status`
   columns read directly). Row id keys and status keys follow
   `fleet_diff` order (`superleader/fleet_diff.py:23-26`); status is
   lowercased/stripped (`:146-172`).
2. **Normalize.** `todo` and `open` are the same status (hub alias,
   `burst/supervisor.py:36`). Dedupe repeated ids keeping the last row,
   matching `fleet_diff._rows_by_id` (`:125-143`) and the hub client's own
   dedupe (`burst/supervisor.py:74-83`); count duplicates and report them.
   Labels given as `{name}` objects flatten to names
   (`superleader/board_transfer.py:125-135`).
3. **Canonical row form.** JSON with sorted keys, compact separators;
   list order preserved (it is meaningful); notes reduced to their texts in
   order (`superleader/board_transfer.py:37-72` shapes). Row hash =
   SHA-256 of that canonical form. Equal rows hash equal regardless of key
   order or wrapper (source row 6's rule).
4. **Identity modes.** Default `--match id`: same-board snapshots, ids
   stable. `--match title`: cross-board/transfer comparison — match on
   normalized title (strip, collapse whitespace, casefold) because import
   assigns fresh ids (`superleader/board_transfer.py:22-25`); id pairs are
   then reported as a remap, not as gone+new.
5. **Per-row diff.** For matched rows compare field by field over
   `status, assignee/claimed_by/owner, title, body, labels, notes` (body and
   notes compared by hash, reported as `body-changed`/`notes-changed:N->M`,
   never dumping full text). Unmatched rows are `new`/`gone` (B's hard-delete
   rule). Duplicate id on either side is its own line.
6. **Counts line.** Per-status row counts before/after plus
   `added/gone/changed/unchanged/duplicates` totals — the reconciliation a
   lead checks first (`docs/howto/fleet.md:13-16` status vocabulary).
7. **Stale rule.** Each side reports its newest row timestamp (max of
   `updated_at`/`at` event times when present, else file `taken_at`/mtime
   only as a labelled fallback). If hashes match but one side's newest
   timestamp is strictly older than the other's, verdict is `STALE`
   (whole-but-old copy, `superleader/board_backup.py:65-67`), distinct from
   `DRIFT` (content differs) and `MATCH`. Exit codes: 0 match, 1 drift or
   stale, 2 usage/shape error — same convention as the freshness-check tool
   (`tests/test_study_freshness_check.py:44-56`).
8. **Hand-recomputed fixture (the builder's anchor).** Left: row `r1`
   status `todo`, row `r2` status `claimed`, row `r3` status `open`.
   Right: `r1` status `open` (alias — unchanged), `r2` status `landed`
   (changed), `r4` new, `r3` absent (gone). Expected verdict, computed by
   hand before any code: added=1 (`r4`), gone=1 (`r3`), changed=1 (`r2`
   claimed->landed), unchanged=1 (`r1`), duplicates=0, exit 1. The
   `--selftest` must reproduce exactly these counts.

## First executable builder step

On the tool row (git41), before writing the tool:

```
python3 -m pytest -q tools/test_board_snapshot_diff.py -k fixture
```

Red first: a test encoding the hand-recomputed fixture above (expected
counts added=1, gone=1, changed=1, unchanged=1, exit 1) plus the alias case
(`todo` vs `open` counts unchanged) and a title-mode transfer case
(fresh ids, same titles -> remap lines, not gone+new). Then implement
`tools/board_snapshot_diff.py` (argparse CLI, `--selftest` mirroring
`study/worker.py:393-402`) until the fixture is green and
`python3 tools/board_snapshot_diff.py --selftest` exits 0.

## Risks and limits

- Timestamps on exported rows are backend-dependent; when a side has none,
  the stale rule degrades to the labelled mtime fallback — the verdict must
  say which one it used, never silently pick one.
- Title-mode matching can collide on duplicate titles; the tool must report
  title duplicates as their own error line instead of guessing a pairing.
- Notes bodies can be large; hashing avoids dumping them, but a notes-only
  change still needs the count delta to stay actionable.

## CHECK output

Brief CHECK (run verbatim; output pasted after the final run):

```
$ test -s studies/board-export-fidelity-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/board-export-fidelity-1210.md) -ge 5 && echo PASS
PASS
$ grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/board-export-fidelity-1210.md
10
```
'''
# --- END studies/board-export-fidelity-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_prior_work_named():
    for name in ("superleader/board_transfer.py", "superleader/fleet_diff.py",
                 "superleader/board_backup.py", "burst/supervisor.py",
                 "docs/howto/fleet.md", "docs/howto/board-transfer.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for token in ("**24**", "14 |", "16 |", "10 |"):
        assert token in STUDY_TEXT, token
    assert "**Winner: Option A**" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tools/board_snapshot_diff.py" in STUDY_TEXT
    assert "--selftest" in STUDY_TEXT
    assert "python3 -m pytest" in STUDY_TEXT


def test_hand_recomputed_fixture_counts_present():
    for token in ("added=1", "gone=1", "changed=1", "unchanged=1"):
        assert token in STUDY_TEXT, token


def test_four_failure_classes_named():
    for name in ("Drift", "Transfer remap", "Phantom drift", "Stale copy"):
        assert name in STUDY_TEXT, name


def test_no_leak_literals():
    at = chr(64)
    email = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home = re.compile(chr(47) + "home" + chr(47))
    assert not email.search(STUDY_TEXT)
    assert not home.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT