# Board export step, hub to fleet: one export that cannot publish half a board

Study date: 2026-12-10
Row: `t_2612102047534f0b65` (git38 replacement, cycle 41)

## STUDY note (FIRST-GO, before any build)

- **ASKS:** What should the single hub-to-fleet export step guarantee —
  exactly which rows, in what order, published how, and provable how —
  so a fleet reader never consumes a partial, duplicated, reordered or
  silently stale export?
- **BEST:** Option B below — keep today's top-level JSON list format,
  but export it deduped by row id, sorted canonically, published from
  staged sibling temps, with a sidecar manifest (row count, duplicate
  count, SHA-256 over the rows payload, export time) that readers verify
  before use.
- **DATA:** Prior fleet work read first (Prior work read; every
  `file:line` below re-checked in this tree). Outside sources fetched
  live on 2026-12-10: SQLite 3.55.0 release, Litestream v0.5.20/v0.5.19
  releases, SQLite Online Backup and WAL pages, Python 3.15 release
  notes (Sources table). Local version measured live:
  Python 3.14.4 with `sqlite3.sqlite_version` 3.46.1.
- **PLAN:** Question narrowed to the export step only (import/upsert is
  the prior study's row), prior-work gap, dated sources, findings, a
  ranked recipe of 5 options scored on 6 stated criteria with the
  winner named, and the follow-up builder's first executable step.
- **DONE-10/10:** This file exists and is non-empty; brief CHECK
  (`grep -c "202"`) prints >= 3; freshness tool exits 0 on this file;
  question / prior-work list / sources table / findings / ranked recipe
  with winner present; row note names the first builder step (file +
  check); the commit contains only this file added.

FILES: studies/git38-board-sync-export-step-1210.md

## Question

The hub-to-fleet board export step is the one move that turns live hub
rows into a file a fleet seat can read. Today's implementation is
`export_rows(board, path)` in `superleader/board_transfer.py`. What
must that one step guarantee?

1. **Declared row set.** Which rows are in the file is explicit (the
   filter, if any), not whatever a backend happened to return.
2. **Each row once.** A row the hub reports twice (alias statuses, see
   Finding 2) appears once, and the dropped-duplicate count is recorded,
   not silent.
3. **Deterministic bytes.** The same board state exports to the same
   bytes, so a hash can prove "nothing changed" and a reader can prove
   "this file is the file the manifest describes".
4. **Atomic publish.** A concurrent reader, or a reader after a crash
   mid-write, sees the previous whole export or the new whole export —
   never a truncated JSON list.
5. **Verifiable on read.** The file carries (or sits beside) a count and
   a hash a reader checks before acting, so a mismatched pair fails
   loudly instead of being consumed as board truth.

Scope: this study decides the export step only. Turning an export into
live rows without duplicates (sync key, upsert) was decided by the
prior study (`studies/board-sync-export-1210.md`) and is not re-decided
here; the export format chosen below must stay readable by today's
importer unless the recipe pays that migration cost explicitly.

## Prior work read (what the fleet already holds)

Read before any outside search (`grep export_rows`: 39 hits, all in
`board_transfer`, its tests, docs and studies; no `board_sync.py`
exists; `tools/` holds only `study_freshness_check.py`):

| Prior work | What it already gives this question |
|---|---|
| `superleader/board_transfer.py:139-167` | `export_rows`: `board.rows()` with no args (`:147`), no dedup/sort/filter; direct `write_text` (`:166`); encode-before-open guard (`:162-165`); `TypeError` on str/bytes/dict rows (`:150-155`); count returned, not persisted (`:167`) |
| `superleader/board_transfer.py:170-216` | `import_rows` contract: top-level JSON list (`:182-184`), whole file validated before anything is created (`:186-207`) — any new export format must satisfy or migrate this |
| `superleader/board_backup.py:73-103` | House atomic-publish pattern: unique sibling temp (`:80-82`), whole-copy, then `os.replace` (`:95`); failure leaves the old destination byte-for-byte (`:69-71,96-102`) |
| `superleader/fleet_files.py:305-342` | `_atomic_write` (stage temp + `os.replace`, `:305-316`) and `_atomic_write_both` (stage a pair before replacing either, `:319-342`) |
| `burst/supervisor.py:36,74-83` | Hub alias trap: `open` is the hub's alias for `todo`; `Hub.rows()` dedups by id across status queries (`:74-83`) — the export step does not do this itself |
| `superleader/board.py:335` | Hosted `rows(assignee=None, status=None)` — the filter surface an export could declare |
| `tests/test_board_transfer.py:26-58` | Round-trip test asserts exported order equals creation order (`:58`) — backend order currently leaks into the file format |
| `studies/board-sync-export-1210.md:93-97,189-223` | Prior study: no hub-to-repo sync existed; manifest snapshot + sync-key upsert won for the sync question. This study narrows to the export step inside that design |
| `tools/study_freshness_check.py:4-8,17-20` | Freshness rule for dated sources: tool sources <= 60 days, method sources <= 2 years at the file's `Study date:` |

Gap found in prior work: the export step itself is the weakest link in
the chain the prior study designed. It publishes non-atomically, in
backend order, with possible duplicate ids, and records nothing a
reader can verify. A manifest computed over that output would hash
whatever order and duplicates the backend produced — verification
would prove consistency with a bad extraction, not correctness.

## Sources

Age classes: `tool` = dated within the last 60 days of the study date;
`method` = dated within the last 2 years. Each row's class word is the
first word of the source cell, so the freshness tool classifies the
row's date by that word.

| Source | Date | What it proves for this recipe | Identifier |
|---|---|---|---|
| tool: SQLite 3.55.0 release | 2026-12-07 | Current release line: faster integrity checking and tightened remote-command escaping in the file-copy path — a version floor exists and moves; check the running version, do not assume it | https://sqlite.org/changes.html |
| tool: Litestream v0.5.20 release | 2026-12-08 | WAL-reset continuity preserved across checkpoints and restarts; stale-WAL guards — file-level replication still treats torn/stale sidecars as a live hazard in December 2026 | https://github.com/benbjohnson/litestream/releases |
| tool: Litestream v0.5.19 release | 2026-12-02 | Checksum-tracked replica files and a guard against replicating past the WAL end mark — verifiable staged outputs (hashes) are the current practice, not bare copies | https://github.com/benbjohnson/litestream/releases |
| method: SQLite Online Backup page | 2025-11-13 | A backup destination becomes a snapshot "as it was when the copying commenced" — snapshot-at-a-stated-instant is the semantics an export manifest must record | https://sqlite.org/backup.html |
| method: SQLite Write-Ahead Logging page | 2026-08-25 | The WAL sidecar is part of the database; separating them can lose committed transactions — and the WAL-reset fix (present in current releases) is a version-floor condition for any file-level option | https://sqlite.org/wal.html |
| method: Python 3.15 release notes | 2026-10-09 | UTF-8 becomes the default encoding in 3.15, with explicit `encoding=` still recommended for compatibility — an export must name its encoding, not inherit a locale | https://docs.python.org/3/whatsnew/3.15.html |

## Findings

1. **Today's publish is not atomic.** `export_rows` serialises in
   memory, encodes before opening (so a lone surrogate cannot truncate
   the old file at open, `board_transfer.py:162-165`), then calls
   `write_text` directly on the destination (`:166`). The encode guard
   covers exactly one failure (bad text at open). A crash, disk-full
   or concurrent reader during the write itself can still observe a
   truncated JSON list and no copy of the previous export survives.
   The house pattern already exists twice — `board_backup.py:80-95`
   (unique sibling temp + `os.replace`) and
   `fleet_files.py:305-316` — the export step simply does not use it.

2. **Duplicates and backend order leak into the file.** `export_rows`
   calls `board.rows()` with no arguments and writes rows "as the
   backend reports them" (`board_transfer.py:143-147`). The hub
   answers `status=open` with todo rows too, which is why
   `Hub.rows()` dedups by id (`burst/supervisor.py:74-83`); a hub
   export that loops statuses without that dedup double-counts rows.
   And because order is backend order (asserted in
   `tests/test_board_transfer.py:58`), the same board state can
   serialise differently between runs — any hash over the file then
   changes without any row changing, defeating change detection.

3. **Nothing on disk proves completeness.** The row count exists only
   as the return value (`board_transfer.py:167`). Once the step
   returns, a reader of the file cannot tell how many rows the hub
   had, when the file was taken, from which board/filter, or whether
   the bytes on disk are the bytes the exporter wrote. The prior
   study's manifest (`studies/board-sync-export-1210.md:200-204`) was
   specified for the sync design; the export step produces no such
   record today.

4. **The format contract is a top-level list, and it is load-bearing.**
   `import_rows` requires a JSON list and validates every row before
   creating anything (`board_transfer.py:182-207`). An envelope
   format (`{"manifest": ..., "rows": [...]}`) is cleaner for atomic
   pair publication but breaks every current consumer of an export
   file until the importer learns both shapes — a real cost the
   ranking below charges explicitly, rather than assuming it away.

5. **Atomic rename and durability are different claims.** `os.replace`
   (house pattern, `board_backup.py:95`) makes readers see old-or-new,
   never partial. It does not by itself survive power loss; that
   needs `fsync` of the file before the rename and of the directory
   after it. Current replication practice treats exactly this as
   load-bearing: Litestream's December 2026 releases are built around
   WAL continuity, stale-sidecar guards and checksum-tracked staged
   files (Sources, 2026-12-08 and 2026-12-02). The recipe claims
   reader-atomicity from the rename and records hashes for
   verification; it does not claim power-loss durability unless the
   builder adds the two `fsync` calls, which the recipe names as the
   optional hardening step with its cost stated.

6. **A JSON-rows export sidesteps the WAL hazard entirely — a file
   export does not.** Measured live on this seat: SQLite 3.46.1,
   which predates the WAL-reset fix carried by current releases
   (WAL page, Sources). Exporting hub rows through `rows()` never
   touches a WAL file, so the version floor is irrelevant to the JSON
   options. A `board.db` file snapshot (Option D) is safe only
   through the backup path (`board_backup.py:92`), never a bare copy,
   and only the hosted board is unreachable by it — `HUB` in the
   scoring below.

7. **An export is a listing, not a transaction.** The Online Backup
   snapshot semantics (Sources, method dated within 2 years) freeze
   a database at its commencement instant. A hub `rows()` listing
   across statuses has no such freeze: rows can change between the
   first and last query (`burst/supervisor.py:77-82` loops
   statuses). The export therefore cannot claim a consistent instant;
   it must stamp `exported_at_epoch`, the declared filter and the row
   count so a reader knows it holds a timed listing, and dedup keeps
   the listing's own overlaps from inflating it (Finding 2).

8. **Encoding is already handled correctly — keep it, name it.**
   `export_rows` encodes to UTF-8 before opening the destination
   (`board_transfer.py:161-165`) and writes with explicit
   `encoding="utf-8"`. Python 3.15's UTF-8 default (Sources) makes
   the explicit argument more, not less, worth keeping: exports must
   be byte-identical across interpreters and locales, which is also
   what makes the manifest hash meaningful.

## Ranked recipe

Criteria, scored 1-5 (5 best): **ATOM** reader sees old-or-new whole
export, never partial; **VER** a reader can verify count+hash before
use; **DET** same board state gives same bytes; **COMPAT** readable by
today's `import_rows` (top-level list) with no consumer change;
**COST** cheap in Python stdlib, no daemon or object store; **HUB**
works from hub `rows()`, not only from a local SQLite file.

| Option | ATOM | VER | DET | COMPAT | COST | HUB | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| B. List file + sidecar manifest, staged pair publish | 3 | 5 | 5 | 5 | 4 | 5 | **27** |
| A. Single-file envelope {manifest, rows} | 5 | 5 | 5 | 1 | 3 | 5 | 24 |
| E. JSON Lines rows + sidecar manifest | 2 | 4 | 4 | 1 | 4 | 5 | 20 |
| C. Today's `export_rows` unchanged | 1 | 1 | 1 | 5 | 5 | 5 | 18 |
| D. SQLite backup-API file as the export | 5 | 4 | 2 | 1 | 3 | 1 | 16 |

### Winner: B — canonical list file plus sidecar manifest, staged before publish

1. **Declare the row set.** `export_rows` gains an explicit filter
   rendered into the manifest (`assignee`, `status` — both already on
   `board.py:335`); the default stays "all rows" for compatibility,
   but the manifest records which default was used.
2. **Dedup, then sort.** Dedup by row `id` keeping the first
   occurrence (the `Hub.rows()` rule, `burst/supervisor.py:80-82`);
   rows without an `id` are kept and counted separately. Sort by a
   total order over `json.dumps(row_id, sort_keys=True)` so mixed
   int/str ids still order deterministically. Counts:
   `row_count`, `duplicates_dropped`, `rows_without_id`.
3. **Canonical bytes.** Serialise the sorted rows once with
   `json.dumps(..., ensure_ascii=False, sort_keys=True)` (keeping the
   current `default=str` fallback, Finding 8) and hash exactly those
   bytes with SHA-256. The rows file is that byte string: a top-level
   list, still importable today (`board_transfer.py:182-184`).
4. **Stage the pair, then publish.** Following
   `fleet_files.py:319-342`, write both the rows file and the manifest
   (`<dest>.manifest.json`: format version, source backend label,
   filter, `exported_at_epoch`, the three counts, `sha256`) to unique
   sibling temps (`board_backup.py:80-82` naming), then `os.replace`
   rows, then manifest. A reader verifies the manifest hash against
   the rows file before use; between the two replaces a mismatched
   pair is detectable and refused, never silently consumed
   (Finding 1, Finding 5). Optional hardening, stated cost: `fsync`
   each temp before its replace and the directory after — needed
   only for power-loss durability, not reader atomicity.
5. **Verify before success.** After publishing, the step re-reads the
   rows file, recomputes count and hash, and compares with the
   manifest; a mismatch raises and leaves neither file claimed-good.
   This read-back is the measurable check below, not a print-out.

Why B beats A (the envelope, 24) on this row's criteria: A wins
ATOM outright (one file, one replace) but breaks the load-bearing
list contract (Finding 4) — every existing export consumer, importer
and test must change before the first fleet reader benefits. B keeps
the contract, pays one detectable mismatch window (refused by
verification, Finding 5), and its manifest is the same record the
prior study's sync design needs. If a future row migrates
`import_rows` to accept envelopes, A becomes the better export; that
migration is a separate, named cost, not assumed free here.

E (JSON Lines) loses on COMPAT and on ATOM: boards here are already
materialised as one list (`board_transfer.py:147`), so streaming buys
nothing, and a truncated last line is only detectable via the
manifest anyway. C is the status quo measured: cheap and compatible,
but publishes partial files, duplicates and backend order with no
verifiable record. D remains the right tool for backing up a local
SQLite board (`board_backup.py` already does it) and is rejected as
*the hub export*: it cannot read the hub at all (HUB 1) and its bytes
change with page layout, not row truth (DET 2).

### Measurable check (the winner's acceptance numbers)

A builder proves B with a synthetic hub board, offline:

- **Dedup:** 1,000 rows with 50 injected duplicate ids (status-alias
  simulation) export to `row_count == 1000`,
  `duplicates_dropped == 50`, 1,000 unique ids in the file.
- **Determinism:** exporting the unchanged board twice yields
  byte-identical rows files and identical manifest `sha256`.
- **Failure atomicity:** with the manifest `os.replace` forced to
  raise, the previous rows+manifest pair on disk is byte-identical
  to before the run; with the rows replace forced to raise, likewise.
- **No silent mismatch:** a reader loop during 20 consecutive exports
  of the 1,000-row board observes only hash-matching pairs or a
  hash mismatch it refuses — silent mismatches consumed: **0**.
- **Compatibility:** `import_rows` into a fresh SQLite board creates
  1,000 rows whose titles match the exported order, with no format
  change.

### First executable step for the follow-up builder row

Write `tests/test_board_export_step.py` first (red against today's
`export_rows`): dedup count, byte-identical re-export, manifest hash
verification, and both forced-failure atomicity cases above. Then
harden `export_rows` in `superleader/board_transfer.py` per steps
1-5 (keep signature and list format; add the manifest sidecar and a
`verify_export(path)` reader helper). Check:
`python3 -m pytest tests/test_board_export_step.py tests/test_board_transfer.py -q`,
then `python3 -m pytest -q`.

## Row note (for the board)

- **Prior work reused:** `board_transfer` list format, validation and
  encode-before-open; `board_backup` unique-temp + `os.replace`;
  `fleet_files` staged-pair publish; `Hub.rows()` dedup-by-id rule —
  all named above with `file:line`.
- **Gap researched:** the export step published non-atomically, in
  backend order, with hub-alias duplicates possible and no persisted
  count/hash/time — researched against SQLite 3.55.0, Litestream
  v0.5.20/v0.5.19, the SQLite backup/WAL pages and Python 3.15 notes
  (Sources). The prior study decided hub-to-repo sync; this study
  decides only the export step inside it and does not re-decide
  upsert.
- **First executable step:** `tests/test_board_export_step.py` (red),
  then the hardened `export_rows` in `superleader/board_transfer.py`,
  per the check above.

## Done-when check

```bash
test -s studies/git38-board-sync-export-step-1210.md && grep -c "202" studies/git38-board-sync-export-step-1210.md
python3 tools/study_freshness_check.py studies/git38-board-sync-export-step-1210.md
python3 -m pytest -q
```

The first command prints the dated-line count (must be >= 3), the
second exits 0 with no STALE lines, the third passes the full suite,
and the commit contains only this file added.
