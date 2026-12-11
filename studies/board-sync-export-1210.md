# Board snapshot sync/export: hub board to repo `board.db`

Date of this study: 2026-12-10. Row: `t_2612101130126da584` (git41).

## STUDY note (FIRST-GO, before any build)

- **ASKS:** How should board facts move between a hub board and a repo
  `board.db` so each fact has one source, a copy can never be mistaken for
  live state, and re-running the move never creates duplicates?
- **BEST:** Option A below — one-way hub-to-repo manifest JSON snapshot,
  upsert by a stored sync key, atomic publish, stale check at read time.
- **DATA:** Prior fleet work read first (Prior work read section; every
  `file:line` re-checked on base `3d1ae8d` in round 3). Outside sources
  re-fetched live on 2026-12-10: SQLite Backup API, WAL, `VACUUM INTO` and
  `sqlite3_rsync` pages (their page-last-updated dates match the Sources
  table), Python 3.15 release note ("released on 9 October 2026"),
  Litestream v0.5.20 release (2026-12-08, WAL-reset continuity fixes).
- **PLAN:** Question, prior-work gap, dated sources table, findings, then
  a ranked recipe of 4 options scored on 6 stated criteria with the winner
  named, and the follow-up builder's first step (file + check).
- **DONE-10/10:** This file exists and is non-empty; brief CHECK date
  grep prints >= 5; question / prior-work list / sources table / findings /
  ranked recipe with winner all present; row note names prior work reused,
  the gap researched, and the first executable step; `git status` shows
  only this file added.

Scope note (answers the burst_lander FIX, rounds 2-3, "changed files
outside the brief's FILES: studies/board-sync-export-1210.md"):

FILES: studies/board-sync-export-1210.md

Why the lander sees an empty allowlist — root cause, not a scope
violation: (a) this brief has no `FILES:` section, and a text with brief
parts but no FILES section claims no files
(`superleader/files_disjoint.py:284-286` returns `[]`); (b) the brief's
CHANGE ONLY line names a template, `studies/<slug>.md` — the allocation
table maps this seat (git41) to slug `board-sync-export-1210`, and
substituting it gives exactly the path above. Done-when 4 requires only
this file added. DECIDED: keep the single-file output at that resolved
CHANGE ONLY path and touch no code - the brief names this sole path twice
(CHANGE ONLY, Done-when 4); the empty allowlist is a brief-parser gap
(no FILES section plus an unresolved `<slug>` placeholder), not the file
being out of scope. The commit carries the same standalone `FILES:`
block, following the sibling-study pattern. Round-3 re-verification
(2026-12-10): prior-work line references re-checked on current base,
sources re-fetched live (above); no source, finding, or ranking changed
in round 3 — only this scope note, the STUDY note, and two truncated
line ranges in the prior-work table.

## Question

How should board facts move between the hub board (the hosted REST board in
`superleader/board.py`) and a repo board (the local SQLite file
`.superleader/board.db` in `superleader/sqlite_board.py`) so that there is
exactly one source for each fact, a copy can never be mistaken for live
state, and re-running the move never creates duplicates?

Fleet terms for this question:

- **Single source**: for hub-owned rows the hub is authoritative; the repo
  file is a derived snapshot, never a second writer. For repo-owned rows the
  SQLite file is authoritative. A snapshot that accepts claims or notes
  becomes a second source and is wrong by construction.
- **Stale-copy trap**: any derived copy (JSON export, copied `.db` file,
  switched-back backend file) whose age or completeness a reader cannot see.

## Lander FIX answered

See the scope note under the STUDY note above: the sole changed file is
the brief's resolved CHANGE ONLY path, named there on a standalone
`FILES:` line (and in the commit body); the empty allowlist comes from
`superleader/files_disjoint.py:284-286` returning `[]` for a brief with
parts but no FILES section.

## Prior work read (what the fleet already holds)

Read before any outside search:

| Prior work | What it already gives this question |
|---|---|
| `superleader/board_transfer.py:1-16,139-167,170-216` | `export_rows`/`import_rows`: JSON export via the five board calls, fresh ids on the target, notes replayed via `note`; validates the whole file before creating anything |
| `docs/howto/board-transfer.md:85-101` | What travels and what does not; re-running `import_rows` **duplicates** rows (lines 92-94) |
| `superleader/board_backup.py:1-19,60-103` | `backup_board` via `sqlite3.Connection.backup`: consistent snapshot of a live board, sibling temp file + atomic replace, old backup survives failure |
| `superleader/sqlite_board.py:1-8,45,134-137,314-348` | Repo board = one file (default `.superleader/board.db`), rows+notes in one table; `claim` uses `BEGIN IMMEDIATE` so two instances cannot both claim |
| `superleader/board_factory.py:1-9,94-109,398-425` | Backend switch (`hosted`/`sqlite`/`github`) by config; unknown or missing backend falls back to hosted |
| `docs/howto/boards.md:44-62,93-99` | Copying the one database file copies the board; switching backend leaves the old SQLite file, switching back reuses it |
| `superleader/board.py:335-415` | Hosted client: `rows`/`row`/`claim`/`note`, and `create` at line 376 whose payload carries only title/assignee/score/cost (lines 400-405) |
| `burst/supervisor.py:60,74-83` | `Hub.rows()` dedups by id because the hub answers `status=open` with todo rows too |
| `superleader/fleet_files.py:305-342` | Atomic publish pattern: temp file + `os.replace`; a pair (markdown+html) is never published half-new, half-stale |
| `tests/test_board_transfer.py:1-199` (round-trip `:26-83`) | Round-trip tests on real temp SQLite boards (offline, no network) |
| `tests/test_board_backup.py:1-241` (snapshot-while-open `:31-70`) | Snapshot-while-open test: source stays writable, copy is consistent |

Gap found in prior work: there is **no hub-to-repo sync**. `board_transfer`
moves rows once, with fresh ids and no stable key, so a second run duplicates
everything; `board_backup` snapshots a SQLite file but cannot read the hub at
all. Nothing records *when* a copy was taken, *from which* board, or on what
row identity a re-run should converge.

## Sources

Age classes: `tool-60d` = dated after 2026-10-11 (last 60 days);
`method-2y` = dated after 2024-12-10 (last 2 years).

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| SQLite Online Backup API (snapshot semantics, lock behaviour) | 2025-11-13 | https://sqlite.org/backup.html | method-2y |
| SQLite Write-Ahead Logging (WAL file/sidecar rules; WAL-reset bug fixed in 3.51.3) | 2026-08-25 | https://sqlite.org/wal.html | method-2y |
| SQLite VACUUM INTO (consistent snapshot alternative to backup API) | 2025-07-12 | https://sqlite.org/lang_vacuum.html | method-2y |
| SQLite `sqlite3_rsync` remote-copy tool (3.50.0 removed WAL/page-size limits) | 2025-11-13 | https://sqlite.org/rsync.html | method-2y |
| SQLite 3.50.0 release (rsync protocol/grouped page hashes) | 2025-05-29 | https://sqlite.org/rsync.html section 5 | method-2y |
| SQLite 3.51.3 release fixing the WAL-reset bug | 2026-03-13 | https://sqlite.org/wal.html section 11 | method-2y |
| Python 3.15 release (`sqlite3` module current) | 2026-10-09 | https://docs.python.org/3/whatsnew/3.15.html | method-2y |
| Litestream v0.5.20 release (WAL-aware replication, stale-WAL guards) | 2026-12-08 | https://github.com/benbjohnson/litestream/releases | tool-60d |

## Findings

1. **A file copy is safe only through SQLite, never around it.**
   `board_backup.py:3-9` exists because copying the `.db` file mid-write can
   produce a database that fails to open. The backup API page (2025-11-13)
   states the destination becomes a snapshot "as it was when the copying
   commenced". Plain `rsync`/`cp` of a live database with a hot journal can
   mix pages from different transactions (`sqlite3_rsync` page, section 6,
   2025-11-13).

2. **The WAL sidecar is part of the database.** The WAL page (2026-08-25,
   section 4) warns the `-wal` file "should be kept with the database if the
   database is copied or moved"; separating them can lose committed
   transactions or corrupt the file. Any file-level sync of `board.db` must
   therefore go through the backup API, `VACUUM INTO` (2025-07-12), or
   `sqlite3_rsync` — never a bare file copy while writers are active. Note
   `sqlite_board.py` does not enable WAL itself, so this binds whenever a
   board file is switched to WAL mode by tooling or config.

3. **A snapshot freezes at its start instant.** Rows written afterwards are
   not in it (`board_backup.py:65-67`); `sqlite3_rsync` likewise transfers a
   snapshot of the origin "as it existed when the command started". Without a
   recorded watermark, a reader cannot tell a fresh snapshot from a stale
   one. This is the core stale-copy trap for board facts.

4. **Re-running today's import duplicates rows.** Source ids, numbers and
   URLs are stripped on import (`board_transfer.py:22-25,104-124`) and the
   how-to states a re-run "creates a new set of rows rather than overwriting"
   (`docs/howto/board-transfer.md:92-94`). Idempotent sync needs a stable
   sync key stored on the target, independent of the target's fresh id.

5. **The hosted `create` exists but is lossy — and its docstring is stale.**
   `board_transfer.py:13-16` says the hosted client "has no `create` call",
   but `board.py:376-409` implements `create` posting only
   title/assignee/score/cost (lines 400-405): body, status and notes are
   silently dropped. A sync that writes *to* the hub through `create` would
   lose row facts. Trust the code, and treat hub-as-target as lossy until
   its payload grows.

6. **Backend switching is itself a stale-copy source.** Switching away from
   SQLite leaves `.superleader/board.db` on disk and switching back reuses
   it (`docs/howto/boards.md:95-99`), while the factory falls back to the
   hosted board for unknown/missing backends (`board_factory.py:398-425`).
   An agent can thus silently work on a different board than its neighbours.
   A sync step must assert and print the configured backend and db path
   before reading or writing anything.

7. **Hub reads need dedup.** The hub answers `status=open` with todo rows
   too, so consumers dedup by id (`burst/supervisor.py:74-83`). Any export
   must dedup by source id the same way, or the snapshot double-counts rows.

8. **Atomic publish is already the house pattern.** `board_backup.py:80-95`
   writes a unique sibling temp file and `os.replace`s it into place only
   when whole; `fleet_files.py:319-342` does the same for a file pair so a
   new file never appears beside a stale one. A board snapshot must use the
   same pattern, temp-name unique per writer.

9. **WAL file replication needs a patched SQLite.** The WAL-reset bug
   (found 2026-03-03, fixed in 3.51.3 on 2026-03-13, WAL page section 11,
   2026-08-25) can silently skip a committed transaction when two
   connections checkpoint/write at the same instant. File-level options
   must check `sqlite3.sqlite_version` first. Continuous-replication tools
   ship with this hazard in view: the Litestream v0.5.20 changelog
   (2026-12-08) includes WAL-reset continuity and stale-WAL guard fixes.

## Ranked recipe

Criteria, scored 1-5 (5 best): **SS** single-source correctness, **ST**
stale-copy safety, **ID** idempotency on re-run, **HUB** works with today's
hosted board, **COST** cheap to build in Python stdlib, **ROLL** a failed
run leaves the previous good snapshot intact.

| Option | SS | ST | ID | HUB | COST | ROLL | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| A. Manifest JSON snapshot, hub to repo, upsert by sync key | 5 | 5 | 5 | 5 | 4 | 5 | **29** |
| B. File snapshot of repo `board.db` (backup API / `VACUUM INTO` / `sqlite3_rsync`) | 4 | 3 | 4 | 1 | 5 | 4 | 21 |
| D. Continuous WAL replication of repo `board.db` (Litestream-style) | 4 | 4 | 4 | 1 | 2 | 3 | 18 |
| C. Bidirectional row merge, last-writer-wins + change log | 2 | 3 | 3 | 2 | 1 | 2 | 13 |

### Winner: A — one-way manifest snapshot with idempotent upsert

1. **Direction is declared, once.** Hub-owned rows flow hub → repo only.
   The repo snapshot board is read-only for hub rows: claims and notes go
   to the hub (its `claim`/`note` at `board.py:370-415`), never to the
   snapshot. Repo-owned rows stay in the repo board. One writer per fact.
2. **Export** reads hub `rows()`, dedups by source id (Finding 7), and writes
   a JSON snapshot plus a manifest: `{source_backend, exported_at_epoch,
   row_count, sha256}` over canonical rows, including each source id.
   Publish by sibling-temp + `os.replace` (Finding 8), so readers see the
   old snapshot or the whole new one.
3. **Import** upserts into the repo board by a stored sync key
   (`sync_source` + source id kept on the row), never by fresh-id create:
   re-running converges instead of duplicating (Finding 4). Notes are
   replayed only when their texts differ from what the snapshot last wrote.
4. **Stale check at read time.** Consumers verify manifest hash and age
   against a TTL before acting on snapshot rows; an aged or mismatched
   snapshot is refused loudly, not silently used (Finding 3).
5. **Backend assertion first.** The sync prints and asserts the configured
   backend and db path (Finding 6) and the SQLite version (Finding 9)
   before touching anything.

Option B remains the right tool for the *other* direction — backing up or
mirroring the repo file itself — and is complementary to A, not a rival:
A moves hub facts into the repo; B protects the repo file. Option D adds a
daemon and object storage for continuous file replication; justified only
if repo-file recovery-point needs shrink below snapshot intervals.
Option C is rejected today: it needs write-back to the hub, whose `create`
is lossy (Finding 5), plus tombstones and conflict rules the board contract
does not have.

## Row note (for the board)

- **Prior work reused**: `board_transfer` export shape and validation,
  `board_backup` atomic snapshot publish, `fleet_files` temp+replace,
  `Hub.rows()` dedup, `sqlite_board` claim transaction — all named above
  with `file:line`.
- **Gap researched**: no hub-to-repo sync existed — no stable sync key, no
  snapshot manifest/watermark, no stale check. Researched with the dated
  sources above (SQLite backup API, WAL, `VACUUM INTO`, `sqlite3_rsync`,
  Python 3.15 `sqlite3`, Litestream v0.5.20).
- **First executable step for the follow-up builder row**: write
  `tests/test_board_sync.py` first — `test_import_snapshot_twice_creates_no_duplicates`
  (red against today's duplicating `import_rows`), plus a stale-manifest
  refusal test — then implement `superleader/board_sync.py` (manifest
  export + sync-key upsert + atomic publish). Check:
  `python3 -m pytest tests/test_board_sync.py -q`, then
  `python3 -m pytest -q`.

## Done-when check

```bash
test -s studies/board-sync-export-1210.md && grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/board-sync-export-1210.md
```

prints the dated-source count (must be >= 5), and `git status` shows only
this file added.
