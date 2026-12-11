# Void stickiness: why a duplicate row's first void does not stick, and the re-void protocol

Date: 2026-12-10
Row: `t_261210235726aca975` (git26, SL-GOAL fill17)

## STUDY note (FIRST-GO, before any build)

- **ASKS:** When a duplicate board row is voided and the work later
  reappears (brief-supplied cases: seats git20/git49/git21-23, cycles
  15-20), why did the first void not stick, how is a re-void verified,
  and what ranked protocol makes a void stick?
- **BEST:** Option A below — a void is a state change plus a note naming
  the canonical surviving row, removal from every derived index, and a
  timed read-back (plus a re-check after the next feed/mirror cycle)
  that proves the row stayed void; a reappearance is voided under its
  new id citing the first void, and the feeder input is fixed, not
  only the row.
- **DATA:** In-tree evidence read first (Prior work read; every
  `file:line` below re-checked on base `2804a73` on 2026-12-10).
  Measured absence: the cycle15-20 git20/git49/git21-23 void history is
  **not in repo files** (grep, 2026-12-10 — see Evidence table), so those
  ids are used as brief-supplied inputs and no count, date, or note text
  is invented for them. Outside method source re-fetched live on
  2026-12-10: Prometheus querying basics, Staleness section.
- **PLAN:** Question, evidence table, dated sources, findings, then a
  ranked protocol of 5 options scored on 5 stated criteria with the
  winner named, and the follow-up builder's first step (file + check).
- **DONE-10/10:** This file exists and is non-empty; brief CHECK date
  grep prints >= 5; question / evidence table / sources table /
  findings / ranked protocol with winner all present; `git status`
  shows only this file added.

FILES: studies/void-stickiness-1210.md

Scope note: this seat studies **post-void reappearance** (a void that
did not stick). It does not study the separate fill17 question of two
duplicates racing to READY (allocated to git27,
`studies/duplicate-race-outcomes-1210.md`); where the two touch, this
file cites the race only as a boundary. Stand-down (Done-when 0):
`studies/void-stickiness-1210.md` did not exist at writing time
(measured 2026-12-10, `ls` before writing), so no earlier landing on
this path exists in this clone.

## Question

A duplicate row is voided once, the surviving original continues — and
later the voided work is open again under a live row. What mechanism
lets a void fail to stick, what read-back proves a re-void worked, and
which ranked protocol should a leader run so the second void is the
last one?

Fleet terms for this question:

- **Void**: a declaration that a row must never be claimed, filed from,
  or landed — the row is a duplicate of a named canonical row, or is
  otherwise dead. In this repo `void` is a *status word in a manifest
  taxonomy* (`queued/filed/landed/void`,
  `tests/test_queue_manifest_maintenance.py:284`), not a board
  operation (Finding 1).
- **Sticks**: after the void, every reader that could resurrect the
  work — the live board, the landing queue, any manifest or mirror
  list, and the feeder that files rows — agrees the row is dead, and
  the next feed/mirror cycle does not recreate it.
- **Re-void**: voiding the reappeared row (under whatever id it now
  carries) with a note that cites the first void, after fixing the
  input that recreated it.

## Evidence table

Row ids + artifact timestamps. "Brief-supplied" rows are inputs from
this row's brief; they are flagged unverified-in-tree and no numbers
are taken from them.

| # | Evidence (row id / artifact) | At-time / identifier | What it proves |
|---|---|---|---|
| E1 | Brief-supplied: seats git20/git49/git21-23, cycles 15-20, "duplicate rows whose first void did not stick" | brief for `t_261210235726aca975`, 2026-12-10 | The incident class exists per the brief. Unverified in-tree: repo-wide grep for `cycle 15`..`cycle 20` and `re-void` returned no void-history hits on 2026-12-10, so no case count, note text, or duration is claimed here |
| E2 | `t_2612101042084e502c` STAND-DOWN areas C D reset-1, head `145685864bac`, verdict unverified — "proof 1 (named files changed) fails" | `tests/test_verify_burst_results.py:729,769-772`; file commit `4b413df` 2026-12-10 | A stand-down (the branch-side cousin of a void) without a verifiable artifact does not count as done |
| E3 | `t_261210104208e18ebd` SL-PLAN round12R areas E F reset-1 STAND DOWN, head `aba99fe4ece7`, verdict verified, guard test only, zero planner files | `tests/test_verify_burst_results.py:730`; file commit `4b413df` 2026-12-10 | The same stand-down *with* an empty diff + guard test is verified — the verification pattern a re-void must copy |
| E4 | Re-running `import_rows` "creates a new set of rows rather than overwriting" | `docs/howto/board-transfer.md:92-94`; commit `834d842` 2026-12-09 | The known recreation mechanism: a feeder/mirror re-run after a void creates the duplicate again under a fresh id |
| E5 | Void taxonomy exists only on paper: per-row status values `queued/filed/landed/void` are proposed, and "no code writes them when a row lands or voids" | `tests/test_queue_manifest_maintenance.py:216,245-247,259-261,284`; commit `c18d780` 2026-12-10 | Today nothing transitions a row to void anywhere; a void is text, not state |
| E6 | Duplicate explicit-id `create` refused (BoardError 409), original row byte-for-byte unchanged — SQLite backend only | `tests/test_sqlite_board_duplicate_id.py:13-24,27-52`; commit `e7f6cc3` 2026-12-09 | An id-level guard exists, but only for the same id on one backend; it cannot stop a fresh-id recreation (E4) |
| E7 | Landing queue removes any existing record for the row/branch before enqueue, retrying the remove-then-enqueue sequence | `superleader/landing_branch.py:861-880`; commit `b7b1da4` 2026-12-10 | The house pattern for making a state change stick in a derived index: remove-then-write, in every index, not one |
| E8 | Measured in-tree footprint of the word `void`: `grep -rn -i void superleader/ burst/ docs/` = 2 lines (the E7 comment and a landing-doc reset note), 2026-12-10 | this study, base `2804a73` | There is no VOID note format, no void endpoint, and no re-void pattern anywhere in product code or docs to copy — the protocol below is built from E2/E3/E7 analogues, stated as such |

## Prior work read

| Prior work | What it already gives this question |
|---|---|
| `superleader/board.py:335-415` | The whole hub-board surface: `rows`/`row`/`claim`/`create`/`note`. No void, close, or delete operation exists to call |
| `superleader/sqlite_board.py:268,295-307` | Repo board rows carry status `open`; `rows`/`row` readers. Again no void transition |
| `tests/test_queue_manifest_maintenance.py:91-94,192-194,216,245-261,284,302` | The only substantive `void` treatment in-tree: a proposed manifest status, the board-wins conflict rule, and the admission that no code writes the status when a row voids |
| `docs/howto/board-transfer.md:85-101` | Import strips source id/number/URL; a re-run duplicates rows (E4) — the recreation path a void must survive |
| `studies/board-sync-export-1210.md:75-97,140-144,162-164` | Nearest predecessor (fleet study, 2026-12-10): no stable sync key exists, so re-runs duplicate; consumers dedup by id on read. Gap it leaves: it prevents *sync* duplicates, it does not say how a *void* survives re-feeding |
| `tests/test_sqlite_board_duplicate_id.py:1-60` | Same-id collision guard and its exact scope (E6) |
| `superleader/landing_branch.py:855-880,929-933` | Record-level dedup by remove-then-enqueue; branch/worktree `duplicate=True` detection (E7) |
| `tests/test_verify_burst_results.py:729-730,769-776` | Stand-down verified/unverified pair (E2, E3) — the only in-tree example of a "this duplicate is dead" claim being checked |

Gap found in prior work: **no void operation and no re-void
verification exist.** The board API cannot void, the manifest status
that would record a void is proposed-only and unwritten, and the
feeder path that recreates duplicates (E4) has no stable key (board-sync
study). A first void written as a note therefore changes no state in
any index — which is sufficient to explain E1 without inventing any
case detail: the next reader, queue, or feeder run simply never sees
a dead row.

## Sources

Age classes: `tool-60d` = dated after 2026-10-11 (last 60 days from
the 2026-12-10 reference date); `method-2y` = dated after 2024-12-10
(last 2 years). Fleet artifacts are dated by their latest commit.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | fleet tool: queue-manifest maintenance study — void status taxonomy, board-wins rule, "no code writes them when a row lands or voids" | 2026-12-10 | `tests/test_queue_manifest_maintenance.py:216,245-261,284`, commit `c18d780` | tool-60d |
| 2 | fleet data: board-transfer how-to — re-running `import_rows` duplicates rows under fresh ids | 2026-12-09 | `docs/howto/board-transfer.md:92-94`, commit `834d842` | tool-60d |
| 3 | fleet tool: SQLite duplicate-id refusal test — same-id guard, original row unchanged | 2026-12-09 | `tests/test_sqlite_board_duplicate_id.py:13-52`, commit `e7f6cc3` | tool-60d |
| 4 | fleet tool: landing-queue record dedup — remove existing record before enqueue | 2026-12-10 | `superleader/landing_branch.py:861-880`, commit `b7b1da4` | tool-60d |
| 5 | fleet data: board-sync-export study — no stable sync key, re-runs duplicate, read-side dedup by id | 2026-12-10 | `studies/board-sync-export-1210.md:93-97,140-144`, commit `56f11da` | tool-60d |
| 6 | fleet tool: dated-source checker rules (60d tool / 2y method) used to date this table | 2026-12-10 | `tools/study_freshness_check.py:4-8,30,73-77`, commit `1a4a4c6` | tool-60d |
| 7 | method: Prometheus staleness — a removed target's series is marked stale and stops being returned; new samples after removal are returned as expected | 2026-12-10 (accessed live) | https://prometheus.io/docs/prometheus/latest/querying/basics/ ("Staleness") | method-2y |
| 8 | method: dbt source-freshness `warn_after`/`error_after` thresholds keyed to the source's own `loaded_at_field`, as dated in the in-tree queue-manifest study | 2026-09-16 | `tests/test_queue_manifest_maintenance.py:202` (citing https://docs.getdbt.com/docs/build/sources, "Last updated on Sep 16, 2026") | method-2y |

Foundational method, proven and flagged any-age, **not** counted in
the dated tally above: HTTP cache validation (RFC 9111, published
2022-06) — a cached/stale copy must be revalidated against the origin
rather than trusted by age. This is the same shape as the board-wins
rule in source 1: the board is the origin, every derived list is a
cache, and a void is only real once revalidated at the origin.

## Findings

1. **A first void cannot stick because there is nothing to stick to.**
   The hub client exposes `rows`/`row`/`claim`/`create`/`note` and
   nothing else (`superleader/board.py:335-415`); the SQLite board has
   status `open` and no void transition
   (`superleader/sqlite_board.py:268,295-307`). The word `void` in
   product code is one comment about landing-queue records (E8).
   A "void" today is therefore a note's prose — and a note changes no
   state that a claim, a queue scan, or a feeder run consults.
2. **The resurrection path is already documented.** Re-running the
   import/feeder creates fresh-id rows instead of converging (E4,
   `docs/howto/board-transfer.md:92-94`), because source identity is
   stripped on import and no stable sync key is stored
   (`studies/board-sync-export-1210.md:93-97`). Any void that does not
   also fix the feeder input will be undone by the next run that
   re-reads the same source list — mirror, transfer, or re-filing.
3. **The existing duplicate guard fires on the wrong axis.** The
   SQLite backend refuses a second `create` with the *same* explicit
   id and leaves the original byte-for-byte unchanged (E6,
   `tests/test_sqlite_board_duplicate_id.py:13-52`). Recreation (E4)
   arrives under a *fresh* id on the *hub*, where `create` carries
   only title/assignee/score/cost — so the guard never sees the
   collision. Identity, not id, is the missing key.
4. **Derived indexes each need their own removal.** The landing queue
   already solved its copy of this problem: delete the existing
   record for the row/branch, then enqueue, retrying the pair
   (E7, `superleader/landing_branch.py:861-880`). A void that updates
   the board note but leaves the queue record, a manifest row, or a
   mirror entry alive has not stuck in that index — the Prometheus
   rule (source 7): removal from the origin marks the series stale,
   but only for consumers that re-read the origin.
5. **A dead-duplicate claim only counts when it is verifiable.**
   The reset-1 stand-down pair splits exactly on this: verified when
   the artifact is an empty diff plus a guard test (E3,
   `t_261210104208e18ebd`), unverified when "proof 1 (named files
   changed) fails" (E2, `t_2612101042084e502c`,
   `tests/test_verify_burst_results.py:729-730,769-772`). A re-void
   needs the same shape: a read-back (row status from the board, not
   the note just written) as its guard artifact.
6. **The board outranks every copy, including the void note.**
   Source 1's rule — board/landing-log state beats manifest state,
   the manifest row is void for filing purposes when they disagree
   (`tests/test_queue_manifest_maintenance.py:259-261`) — cuts both
   ways: if the board still shows the duplicate open after a void
   note, the void lost, whatever the note says. Read-back at the
   origin is the only verdict.
7. **Case-level evidence for E1 cannot be reconstructed in-tree, and
   the protocol must not pretend otherwise.** The cycle15-20
   git20/git49/git21-23 history named in the brief has no row ids,
   timestamps, or note texts in this clone (E1, E8). The ranked
   protocol below is therefore ordered by mechanism (Findings 1-6),
   not by case frequency, and its first step creates the missing
   evidence format so the next reappearance is measurable.

## Ranked recipe

Criteria, scored 1-5 (5 best): **STICK** survives the next
feed/mirror/transfer run, **PROOF** verifiable by read-back at the
origin, **COST** cheap (5 = notes + existing readers, no new API),
**SAFE** cannot kill the canonical row or lose audit trail,
**INDEX** clears every derived index (queue, manifest, mirror).

| Option | STICK | PROOF | COST | SAFE | INDEX | Total |
|---|---:|---:|---:|---:|---:|---:|
| A. State + note + index removal + timed read-back, feeder fixed | 5 | 5 | 4 | 5 | 5 | **24** |
| D. Stand-down proof artifact (empty diff + guard test) for branch duplicates | 3 | 5 | 4 | 5 | 2 | 19 |
| E. Idempotent feeder (stable sync key, upsert instead of duplicate) | 5 | 4 | 1 | 4 | 3 | 17 |
| B. Note-only void (status quo ante) | 1 | 1 | 5 | 3 | 1 | 11 |
| C. Delete the row | 2 | 1 | 1 | 1 | 2 | 7 |

B and C are rejected outright, whatever their totals: B is the
failure being studied, and C has no API to call — Finding 1 — and
would destroy the audit trail Finding 5 requires. D outscores E
because it is cheap and provable today; E is the fleet-wide cure but
is a feeder build, not a leader's void-day protocol.

### Winner: A — a void with read-back, in this order

1. **Name the canonical row in the void note.** `VOID: duplicate of
   <canonical row id> - <why> - supersedes <voided row id>`. A void
   that does not name the survivor (or, for a dead row with no
   survivor, says so) cannot be re-checked and must be treated as
   B — note-only.
2. **Change state everywhere state exists.** Board status where the
   backend allows it; manifest `Status: void` where a manifest lists
   the row (source 1 taxonomy); landing-queue record removed with the
   remove-then-write pattern of E7. One index updated = not voided.
3. **Fix the recreation input before declaring done.** Remove or
   de-duplicate the source entry that produced the duplicate (feeder
   list, transfer file, mirror source) — Finding 2. Voiding the row
   while the input still lists it schedules the reappearance.
4. **Read back at the origin, twice.** Immediately: re-read the row
   from the board (not from the note) and record
   `status + at-time + reader` on the canonical row. After the next
   feed/mirror cycle: re-list open rows and confirm no row carrying
   the voided work (same title/source identity) is open. The second
   read-back is the one that proves STICK; the first only proves the
   write landed.
5. **Re-void under the new id, citing the first void.** If the work
   reappears anyway: void the new row id with `VOID (re-void):
   recreation of <first voided id>, first void at <at-time>, canonical
   <row id>`, fix the input that recreated it (step 3, now with the
   recreation as proof of which input), and restart the two
   read-backs. Two recreations from the same input stop being a row
   problem: escalate the input, not the row.

Option D remains the right proof shape when the duplicate also has a
branch/worktree (E2/E3): empty-diff/guard-test evidence that nothing
landed from the dead side. Option E is the fleet-wide cure and the
board-sync study's winner; A is what a leader runs today, with the
board API that exists.

## Row note (for the board)

- **Prior work reused:** board-sync-export study (duplicate-on-rerun,
  no stable key), queue-manifest study (void taxonomy, board-wins
  rule, no-writer admission), landing-queue dedup pattern, SQLite
  duplicate-id guard scope, reset-1 stand-down verified/unverified
  pair — all named above with `file:line`.
- **Gap researched:** no void operation, note format, or re-void
  verification exists in-tree (E8), and the brief's cycle15-20
  git20/git49/git21-23 cases are absent from this clone (E1) — stated
  as a limitation, with the protocol ordered by mechanism instead of
  invented case counts.
- **First executable step for the follow-up builder row:** add
  `tests/test_void_stickiness_1210.py` first — a tmp-layout test in
  the queue-manifest style asserting that a manifest/board row marked
  void but still listed open (or still present as a queue record) is
  reported as a named problem (red today: no such check exists) —
  then extend the manifest validator with the per-row
  void-vs-open check. Check:
  `python3 -m pytest tests/test_void_stickiness_1210.py -q`, then
  `python3 -m pytest -q`.

## Done-when check

```bash
grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/void-stickiness-1210.md
```

prints the dated-line count (must be >= 5), and `git status` shows
only this file added.
