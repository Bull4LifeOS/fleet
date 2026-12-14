# git7 wave290 landing 1213: auditing seat git7's just-landed SL-G build row `t_261213104640b65536` (G-c14 held-breakthroughs) — landed commit `42e1c98` @ 11:14:11Z, hub-done 11:17:29Z, content position 13 of 16 in the 194 s sweep, 198 s content->done, first-try on main (one commit names the row), PASS-EQUIV holds for both changed files (blobs `f3b42b8` / `f161ac3` byte-equal to HEAD), READY sha not relayed (NIC)

Study date: 2026-12-13

Seat: git7 · This (fill19i, cycle290) row: `t_2612131123414c6038` · Slug: `git7-wave290-landing-1213` · File: `studies/git7-wave290-landing-1213.md` · Audited (just-landed) row: `t_261213104640b65536` (SL-GOAL SL-G, exam case C14, cycle281; its payload is the build commit `42e1c98` touching `skills/superleader/references/fleet-health-doctor.md` and `tests/test_exam_c14_held_breakthroughs.py`; done 2026-12-13T11:17:29Z per this row's brief allocation) · Landed commit in clone: `42e1c98bb533b66d84cecace3a52fd23dd02bf96` (git-measured this run; ancestor of HEAD and of `origin/main`; both changed-file blobs byte-equal to HEAD).

FILES: studies/git7-wave290-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git7-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git7-wave290-landing-1213.md` -> 0 lines;
`ls studies | grep -i wave290` -> other seats' slugs only. No row landed this slug first, so this
file is written. The audited payload is the build commit `42e1c98` (two files), not a collision.
The pre-existing harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged in this row's commit (explicit `studies/` path only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave290-landing-1213.md:21-26` and
`studies/git7-wave279b-landing-1213.md:20-24`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git7-wave290-landing-1213.md` auditing seat
  git7's just-landed row `t_261213104640b65536` (SL-G, exam case C14, cycle281;
  its build payload is commit `42e1c98` touching `skills/superleader/references/fleet-health-doctor.md`
  and `tests/test_exam_c14_held_breakthroughs.py`, landed 2026-12-13T11:14:11Z, hub-done
  11:17:29Z, one of sixteen seats zeroed by the 11:16:54-11:17:37Z lander sweep;
  leader probe OPEN=0 each, open total 34): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources + a ranked
  fleet lesson (first = do first). Done-when: stand-down measured; evidence table with
  row ids + timestamps + LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the freeze-times
  "never pooled" block, blob-equality proof, sweep-position pricing and the scored
  ranked lessons come from the same-seat predecessors
  `studies/git7-wave279b-landing-1213.md` (2026-12-13) and `studies/git7-wave269-landing-1213.md`
  (2026-12-13), plus the same-cycle cohort template `studies/git25-wave290-landing-1213.md`
  (2026-12-13). Gaps only this file fills, each measured this run against those
  predecessors' open legs: (1) the audited row is a **build** row, not a study row —
  its payload is two changed files, so PASS-EQUIV is per-file blob equality (both
  `f3b42b8` and `f161ac3` byte-equal to HEAD), and the "study bytes stay current"
  lesson from `git7-wave279b` does not transfer verbatim; (2) the allocation relays
  an exact hub-done second for git7 (11:17:29Z), so content-commit->hub-done is a
  point (198 s) while READY->done stays a bracket because no READY sha/second is
  relayed (NIC); (3) the audited row is 13th of 16 in the same 194-second content
  sweep and 13th of 16 in the 49-second flip sweep, so its 198 s is queue position,
  not seat speed; (4) the landed commit's own STUDY note (in `42e1c98`) records the
  measured defect it closed ("effort" four times in rule 16 and four times in the
  checklist line; "that is" restating held) — a build row's evidence is in its own
  commit message, not on the board.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main`; committer
  2026-12-13T11:31:35Z). Git (tier M): audited-row landed commit `42e1c98`
  (author == committer = B4L Fleet; 2026-12-13T06:14:11-05:00 = 11:14:11Z;
  parent `035e128`; 2 files, +38/-8; blobs `f3b42b8` for
  `skills/superleader/references/fleet-health-doctor.md` and `f161ac3` for
  `tests/test_exam_c14_held_breakthroughs.py`; ancestor of HEAD and `origin/main`
  both exit 0; blob equality to HEAD exit 0 for both; exactly one commit in `--all`
  names the row id; no `burst/t_261213104640b65536` ref survives). Brief relays
  (tier B): audited row done 11:17:29Z; sweep 11:16:54-11:17:37Z zeroing sixteen
  seats; leader probe OPEN=0 each, open total 34. In-commit (tier A): the landed
  commit's STUDY note names predecessor rows t_2612120753087884b8 .. t_261212141555c5c183
  and t_261213020106435711 .. t_261213093134263f79, the pin test baseline
  (4 passed, 5093 passed/4 skipped/312 xfailed) and the measured defect. Row-id
  decode (tier D): audited row -> 10:46:40Z; this row `t_2612131123414c6038` ->
  11:23:41Z. Intervals derived with stdlib `datetime`; no number is invented.
- **PLAN:** (1) stand-down check (above); (2) replay the audited-row commit
  (resolve, parent, diff stat, per-file blob equality at commit and at HEAD,
  ancestry, single-commit negative for FIX, no surviving burst ref); (3) decode row
  ids and compute every leg with stdlib `datetime`, bracketing READY (no sha/second
  relayed) rather than quoting a false point; (4) place the row in the 16-row
  content sweep and the 16-row flip sweep (position 13 both); (5) run the brief
  CHECK, the freshness tool on the audited row's changed md (a rule file, no
  freshness window) and the full suite; (6) score the ranked fleet lessons; (7)
  commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done as a labelled bracket/point split; ranked conclusion first = do
  first; only this file added; full suite green.

## Question

Seat git7's just-landed row `t_261213104640b65536` — the SL-G (exam case C14) build
row whose deliverable was the commit `42e1c98` rewording rule 16 of
`skills/superleader/references/fleet-health-doctor.md` and adding
`test_c14_rule_states_each_guarantee_once` to `tests/test_exam_c14_held_breakthroughs.py`
(landed 11:14:11Z, hub-done 11:17:29Z) — was one of sixteen seats zeroed by the
11:16:54-11:17:37Z lander sweep. What is its note chain, its READY->LANDED
latency, was it first-try or a FIX round, and what does the sixteen-row cohort say
about the lander and the flown build?

Answer: The landed build is stable on the landed line (squash `42e1c98`, ancestor of
HEAD and of `origin/main`, both changed-file blobs byte-equal to HEAD: `f3b42b8` and
`f161ac3`). The board is a remote API and the note reader drops each event's
second (`burst/supervisor.py:85-91`, `:102-106`), so claim/BURST-404,
BRIEF-MIRROR/AGENT-PULSE and SEEN are ordering only (NIC). No READY sha or second
is relayed for this row, so READY lies somewhere in [10:46:40Z (filing), 11:14:11Z
(content commit)); the commit `42e1c98` is 11:14:11Z (M) and the hub-done second is
11:17:29Z (B). That gives **READY->content-commit in [0, 1651] s**,
**content-commit -> hub-done 198 s**, and **READY->hub-done in [198, 1849] s**.
First-try is a bounded positive at row level: exactly one commit in `--all` names
the row, no FIX note in the chain, and the landed commit's own STUDY note records
red-first (`PLAN: Red first ...`). The audited row is **13th of 16** in one
194-second content sweep (11:11:22-11:14:36Z); the sixteen hub flips
(11:16:48-11:17:37Z, 49 s) reproduce the content order **exactly**, mean 3.27 s/row
— so content->done latency falls monotonically from 326 s to 181 s with queue
position and is not per-seat speed. The fleet lesson is sharper than a single-row
bracket: the flown build added a *second* pin (`test_c14_rule_states_each_guarantee_once`)
that fails while a guarantee is stated twice, turning a repeated prose diagnosis
into a red test — the thing study rows cannot do under CHANGE ONLY.

## Freeze times (stated once, never pooled)

- Audited row filed: 2026-12-13T10:46:40Z (D, row-id decode `t_261213104640b65536`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted (B/NIC; board is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_261213104640b65536` ref survives in this clone; the landed commit `42e1c98` (11:14:11Z) is the upper bound for READY
- Content-on-main (landed) commit `42e1c98`: 2026-12-13T11:14:11Z (M, committer 2026-12-13T06:14:11-05:00, parent `035e128`, 2 files +38/-8, blobs `f3b42b8` and `f161ac3`)
- Hub LANDED / `done_at`: 2026-12-13T11:17:29Z (B, exact second relayed by this row's allocation)
- Lander sweep: brief relays 15 READY rows 11:16:54Z - 11:17:37Z zeroing sixteen seats (B); the allocation's sixteen done times span 11:16:48Z - 11:17:37Z (B), git9 at 11:16:48Z lying 6 s before the relayed sweep start — both stated, neither reconciled
- Leader zero-open probe: OPEN=0 each, open total 34 (B)
- This (fill19i) row filed: 2026-12-13T11:23:41Z (D, row-id decode `t_2612131123414c6038`)
- Content sweep (16 row commits, 2026-12-13T11:11:22Z -> 11:14:36Z, span 194 s): git9 `9c0e1ae` 11:11:22 -> git21 `0949480` 11:11:54 -> git30 `d6f5c84` 11:12:13 -> git22 `c244d6f` 11:12:20 -> git33 `50b3323` 11:12:48 -> git28 `8aa0038` 11:12:58 -> git27 `e305ca3` 11:13:05 -> git5 `6fec698` 11:13:14 -> git31 `f76859f` 11:13:23 -> git12 `7135e27` 11:13:29 -> git24 `2a74a39` 11:13:42 -> git3 `035e128` 11:13:51 -> **git7 `42e1c98` 11:14:11 (position 13, +169 s)** -> git49 `706513b` 11:14:20 -> git25 `03f2342` 11:14:27 -> git46 `32b133b` 11:14:36 (M)
- Flip sweep (16 hub flips, 2026-12-13T11:16:48Z -> 11:17:37Z, span 49 s, same order, mean 3.27 s/row): git9 11:16:48 -> git21 11:16:51 -> git30 11:16:54 -> git22 11:16:57 -> git33 11:17:03 -> git28 11:17:06 -> git27 11:17:09 -> git5 11:17:12 -> git31 11:17:17 -> git12 11:17:20 -> git24 11:17:23 -> git3 11:17:26 -> **git7 11:17:29 (position 13)** -> git49 11:17:31 -> git25 11:17:34 -> git46 11:17:37 (B)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main`; committer 2026-12-13T11:31:35Z); wall freeze by `date -u` see §CHECK output
- Audited commit's own STUDY note (tier A, in `42e1c98`): predecessor rows t_2612120753087884b8 .. t_261212141555c5c183 and t_261213020106435711 .. t_261213093134263f79; pin test baseline 4 passed; suite baseline 5093 passed, 4 skipped, 312 xfailed; measured defect "effort" four times in rule 16 and four times in its checklist line; "that is" restating held.

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** = in-artefact text (instant/sha as its author states); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = quoted by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T10:46:40Z | D | The row existed by this instant | When git7 claimed it; the claim's own `at` |
| E2 | Claim / BURST-404 | no seconds quoted (hub remote, `burst/supervisor.py:85-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only | The claim instant; any BURST-404 leg second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted; the landed commit's STUDY note records the pin test baseline "4 passed" and the suite tail "5093 passed, 4 skipped, 312 xfailed" (tier A, in `42e1c98`) | B/A/NIC | Ordering only (SEEN fused before READY is the machine shape `:537-538`); the suite tail existed pre-READY | The SEEN note instant or its exact board text |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The bracket [filed, commit] is the only honest READY location; no `burst/t_261213104640b65536` ref survives in this clone; `superleader/ready_note.py:48-65` is the code form when a sha is present | Any READY->LANDED point; a builder-tip sha; branch==landed-head equality — there is no sha in this chain to check |
| E6 | Landed commit = content-on-main (this row) | `42e1c98bb533b66d84cecace3a52fd23dd02bf96` @ 11:14:11Z, parent `035e128`, 2 files +38/-8, blobs `f3b42b8` (md) and `f161ac3` (test), ancestor of HEAD and `origin/main`, PASS-EQUIV (both blobs == HEAD blobs) | M | The content `origin/main`/HEAD carry for this row; the build landed on main | The hub flip second (separately B); the builder's pre-squash bytes |
| E7 | First-try / FIX rounds | `git log --all --grep=t_261213104640b65536` = exactly 1 commit (`42e1c98`); no FIX note in the chain; the landed commit's STUDY note PLAN line reads "Red first ..." | M + A | Bounded positive at row level: landed first-try on main, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX, and the build's own note records red-first | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible in this clone |
| E8 | Audited commit's own pre-READY replay | landed commit STUDY note (tier A, in `42e1c98`): predecessor rows listed; pin test `tests/test_exam_c14_held_breakthroughs.py` passes (4 passed, run 2026-12-13 before this edit); suite 5093 passed, 4 skipped, 312 xfailed; measured defect "effort" four times in rule 16 and four times in the checklist line; "that is" restating held | A | The build ran its checks and recorded the outputs and the measured defect before landing; its own note is the evidence a study row cannot produce | That the recorded bytes are byte-identical after the later squash (the squash `42e1c98` carries blobs `f3b42b8`/`f161ac3`; E6 confirms both equal HEAD) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:29Z (B); content-commit -> flip 198 s (D) | B + D | The audited row was done at that second; the flip-drain leg is a point here, not a window | The flip's position among the sixteen (only inferred from order, E10) or the sha its LANDED note quotes |
| E10 | Sixteen-row cohort: content sweep vs FIFO flip | 16 content commits 11:11:22-11:14:36Z (194 s), audited 13th at +169 s; 16 hub flips 11:16:48-11:17:37Z (49 s) in **exactly the content order** (mean gap 3.27 s); content->done 181-326 s, mean 239 s, falling monotonically with content position | M + B + D | One serial lander pass committed sixteen rows in 194 s and flipped the same sixteen in the same order in 49 s: per-row content->done is queue position, not seat speed | Why the lander starts when it does; the flip order beyond the allocation's done times |
| E11 | PASS-EQUIV of the audited build | HEAD blob for `skills/superleader/references/fleet-health-doctor.md` = `f3b42b8` == landed blob; HEAD blob for `tests/test_exam_c14_held_breakthroughs.py` = `f161ac3` == landed blob; `git merge-base --is-ancestor 42e1c98 HEAD` and `... origin/main` both exit 0 | M | Both changed files are byte-stable on the landed line; the build's rule and pin test are still what HEAD carries | Whether a later row edits either file in a non-renewal way (only blob equality is measured) |
| E12 | Refill after the zero-set | audited done 11:17:29Z (B) -> this row filed 11:23:41Z (D) = 372 s; probe open total 34 (B) | B + D | The seat was refilled within 6m12s of the audited landing; leader intent (>=50 open, every seat >=1 per the brief header) | Other seats' refill rows (out of scope) |
| E13 | Build-row evidence location | The audited row's evidence lives in its commit message STUDY note (tier A) and in the changed files (tier M), not in board notes; `superleader/land_gate.py:140-143` checks only READY prefix-vs-head at gate time; `tests/test_exam_c14_held_breakthroughs.py` now carries 5 tests (4 baseline + `test_c14_rule_states_each_guarantee_once`) | M + A | A build row ships code + a pin test; its evidence is reproducible from the tree, not from the board | Whether the board's note chain for this row matches the commit (no claim/mirror/SEEN/READY/LANDED-sha legs are relayed, E1-E5) |

## Derived intervals (stdlib `datetime` from E1, E6, E9; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> content-commit (READY upper half) | 10:46:40Z -> 11:14:11Z | **1651** |
| content-commit -> hub-done (flip-drain) | 11:14:11Z -> 11:17:29Z | **198** |
| filed -> hub-done (total) | 10:46:40Z -> 11:17:29Z | **1849** (1651 + 198, identity closes) |
| READY -> content-commit (bracket) | (10:46:40Z, 11:14:11Z] -> 11:14:11Z | **[0, 1651]** |
| READY -> hub-done (bracket) | (10:46:40Z, 11:14:11Z] -> 11:17:29Z | **[198, 1849]** |
| content sweep: first row -> audited row | 11:11:22Z -> 11:14:11Z | **169** (position 13 of 16) |
| content sweep: first -> last row | 11:11:22Z -> 11:14:36Z | **194** (16 rows) |
| flip sweep: first -> last flip | 11:16:48Z -> 11:17:37Z | **49** (16 flips, mean 3.27 s/row) |
| last content-commit -> first flip | 11:14:36Z -> 11:16:48Z | **132** |
| audited content-commit -> hub-done | 11:14:11Z -> 11:17:29Z | **198** (13th of 16, 3rd-shortest; cohort 181-326, mean 239) |
| audited hub-done -> this row filing | 11:17:29Z -> 11:23:41Z | **372** (6m12s) |

filed->commit is 1651 / 1849 = 89.3% of filed->LANDED; commit->flip is 198 / 1849 = 10.7%.
READY is unquoted, so the 1849 s cannot be split into claim/mirror/SEEN/READY legs; the only
honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The audited build's files remain current to HEAD (blobs
`f3b42b8` and `f161ac3`), unlike renewal rows where each renewal re-stamps the
same file and breaks PASS-EQUIV.

## Cohort — the sixteen just-landed rows, content order vs flip order

Content time = the commit that names the row id (M); done time = this row's brief allocation (B). Latency = done - content (D).

| Content pos | Seat | Row id | Commit | Content (Z) | Done (Z) | Content->done (s) |
|---:|---|---|---|---:|---:|---:|
| 1 | git9 | `t_261213091914a9e71b` | `9c0e1ae` | 11:11:22 | 11:16:48 | 326 |
| 2 | git21 | `t_2612131007377ea1ea` | `0949480` | 11:11:54 | 11:16:51 | 297 |
| 3 | git30 | `t_261213095428f040c5` | `d6f5c84` | 11:12:13 | 11:16:54 | 281 |
| 4 | git22 | `t_261213100738100e5e` | `c244d6f` | 11:12:20 | 11:16:57 | 277 |
| 5 | git33 | `t_261213091932eb08a8` | `50b3323` | 11:12:48 | 11:17:03 | 255 |
| 6 | git28 | `t_2612130954259bc363` | `8aa0038` | 11:12:58 | 11:17:06 | 248 |
| 7 | git27 | `t_261213100742afc201` | `e305ca3` | 11:13:05 | 11:17:09 | 244 |
| 8 | git5 | `t_261213104638117db4` | `6fec698` | 11:13:14 | 11:17:12 | 238 |
| 9 | git31 | `t_261213091928db352b` | `f76859f` | 11:13:23 | 11:17:17 | 234 |
| 10 | git12 | `t_26121309313184cde9` | `7135e27` | 11:13:29 | 11:17:20 | 231 |
| 11 | git24 | `t_261213100740ded474` | `2a74a39` | 11:13:42 | 11:17:23 | 221 |
| 12 | git3 | `t_2612130931256c539b` | `035e128` | 11:13:51 | 11:17:26 | 215 |
| **13** | **git7** | **`t_261213104640b65536`** | **`42e1c98`** | **11:14:11** | **11:17:29** | **198** |
| 14 | git49 | `t_261213110006173a2b` | `706513b` | 11:14:20 | 11:17:31 | 191 |
| 15 | git25 | `t_2612130954228b470c` | `03f2342` | 11:14:27 | 11:17:34 | 187 |
| 16 | git46 | `t_261213110004a2e0af` | `32b133b` | 11:14:36 | 11:17:37 | 181 |

Order check (D): sorting the sixteen by done time gives the same seat order as sorting by content time — TRUE. The lander drains FIFO. Twelve rows are studies and four are kit/exam builds (git3 A-c12, git5 E-c6, git7 G-c14, git12 I-s03); the FIFO drain holds across both types.

## Findings

- **F1 (PASS-EQUIV, per-file):** `git rev-parse 42e1c98:skills/superleader/references/fleet-health-doctor.md` == `git rev-parse HEAD:...` == `f3b42b878c328404001bd3fc948336b03c129222`; the same holds for `tests/test_exam_c14_held_breakthroughs.py` at `f161ac32fb1f2dca8afbe8e58d081a2ecbda7d23`; `git merge-base --is-ancestor 42e1c98 HEAD` and `... origin/main` both exit 0. The audited build's rule and pin test are byte-stable on the landed line.
- **F2 (READY sha absent):** no READY sha or second is relayed for this row, so READY->LANDED is a bracket [198, 1849] s, not a point. The filing instant (10:46:40Z) and the content commit (11:14:11Z) bound it; quoting a neighbour's READY would invent a number. `superleader/ready_note.py:48-65` is the code form when a sha is present; none is present here.
- **F3 (two clocks + FIFO drain):** the sixteen content commits span 194 s (11:11:22-11:14:36Z) and the sixteen hub flips span 49 s (11:16:48-11:17:37Z); the flip order equals the content order exactly and averages 3.27 s/row. content->done latency is therefore queue position × drain rate, and it falls monotonically from 326 s (first) to 181 s (last). The audited row's 198 s is near the cohort minimum because it is 13th of 16.
- **F4 (first-try):** exactly one commit in `--all` names the audited row (`42e1c98`); no FIX in the chain; the landed commit's STUDY note records "Red first" in its PLAN line — a row-level first-try on main, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX.
- **F5 (build-row evidence is reproducible from the tree):** unlike a study row, this row ships code + a pin test. The landed commit's STUDY note (tier A) records the measured defect ("effort" four times in rule 16 and four times in its checklist line; "that is" restating held) and the baseline (4 passed; 5093 passed/4 skipped/312 xfailed). The pin test now carries 5 tests, the fifth (`test_c14_rule_states_each_guarantee_once`) being the red-first check this row added.
- **F6 (diagnosis turned into a check):** the flown build did not merely reword rule 16 again; it added a pin that fails while a guarantee is stated twice, so the repeated prose diagnosis (successive reword rows stating the same exclusion twice) became a red test. This is the thing study rows cannot do under CHANGE ONLY — a build row can ship code, and did.
- **F7 (pre-commit is the binding leg):** for the audited row, filed->content-commit is 1651 s and content-commit->hub-done is 198 s; for the cohort the whole flip pass is 49 s. The lander is not the bottleneck; the work+queue before the commit is.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — when a study ranks a build lesson #1, convert it into a build row in the same cycle, and make the build add a red-first pin, not another reword.** The flown build did exactly this: `test_c14_rule_states_each_guarantee_once` fails while a guarantee is stated twice, turning a repeated prose diagnosis into a test (F5, F6). Study rows cannot ship code under CHANGE ONLY, so the lead must allocate the build row; the build row's own STUDY note must record the measured defect and the baseline, as `42e1c98` does. First executable step: grep the rule and its checklist line for a duplicated guarantee word ("effort") and for "that is"; red on the duplicate, green once each guarantee is stated once. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Read content->hub-done as FIFO queue position, never as seat or builder speed; rank seats and waves by the pre-commit legs.** The sixteen flips reproduce the content order exactly (F3, E10), so the 198 s audited latency is "13th in a 3.27 s/row drain", not merit. A per-seat latency table invites the wrong optimisation; the actionable clock is filed->READY->commit (1651 s here). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Instrument the pre-commit leg as the binding leg and report it separately from the flip drain.** The whole 16-row flip pass is 49 s while one row's filed->commit leg is 1651 s (F7, derived table). Splitting the legs names the owner to shorten; pooling them again hides it. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Keep PASS-EQUIV as a per-file check for build rows, and state whether the payload is a study, a build, a renewal or a consumed planner.** This row's two blobs (`f3b42b8`, `f161ac3`) are unchanged in HEAD (F1); a study row's bytes stay current, a renewal row's do not, a consumed planner's are gone on purpose, and a build row's changed files must be checked one by one. Conflating the four would make PASS-EQUIV a false negative on renewals/consumed rows and a false positive on stale studies or partially reverted builds. | 3 | 4 | 5 | 4 | 4 | **20** |

**Winner: lesson 1 first — convert a #1 build lesson into a build row with a red-first pin in the same cycle.** The audited study-class predecessors (e.g. `git25-wave281`) ranked a durable check #1 and disclosed their own failing sha, but a study row is forbidden to ship code, so the fault survived one cycle. The flown build row did the conversion and added the pin, which is the only item that turns a repeated prose diagnosis into a red test; lessons 2-4 are zero-code scheduling/measurement rules that should ship with the next brief regardless. If a lead reads the cohort as "git7 was fast" (198 s, 13th) it will learn the opposite of F3.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: sixteen row ids + done times (git7 = `t_261213104640b65536`, done 11:17:29Z); lander swept 15 READY rows 11:16:54-11:17:37Z zeroing sixteen seats; leader probe OPEN=0 each, open total 34 | 2026-12-13 | data (0d) | E9, E10, E12, audit subject |
| S2 | Landed commit `42e1c98bb533b66d84cecace3a52fd23dd02bf96` + 16-row content-sweep neighbours `9c0e1ae`..`32b133b` + parent `035e128`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E5, E6, E10, E11, F1-F4 |
| S3 | Audited build's changed files at `42e1c98`: `skills/superleader/references/fleet-health-doctor.md` (blob `f3b42b8`, rule 16 + checklist reword) and `tests/test_exam_c14_held_breakthroughs.py` (blob `f161ac3`, 5 tests incl. `test_c14_rule_states_each_guarantee_once`); landed commit's own STUDY note (tier A) with predecessor rows, baseline (4 passed; 5093 passed/4 skipped/312 xfailed) and measured defect | 2026-12-13 | tool (0d) | E4, E6, E7, E8, E11, E13, F5, F6 |
| S4 | Same-seat predecessor `studies/git7-wave279b-landing-1213.md` (2026-12-13) — prior audit whose bracket/PASS-EQUIV/sweep-position method is reused | 2026-12-13 | tool (0d) | F2, F3, lessons 2-4, method |
| S5 | Same-seat predecessor `studies/git7-wave269-landing-1213.md` (2026-12-13) — earlier sha-hygiene baseline for this seat | 2026-12-13 | tool (0d) | F1, method |
| S6 | Same-cycle cohort template `studies/git25-wave290-landing-1213.md` (2026-12-13) — 16-row content/flip sweep table and FIFO proof reused | 2026-12-13 | tool (0d) | E10, cohort table, F3 |
| S7 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (1d) | E2-E5 tiering, F3 |
| S8 | `superleader/land_gate.py:132-137` (FIX-after-READY holds), `:140-143` (READY prefix-vs-head at gate time only); `superleader/ready_note.py:48-65` (READY grammar) | 2026-12-09 / 2026-12-08 | tool (4d / 5d) | E5, E7, E13, F4 |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` (5 tests, incl. the red-first pin added by this row) and `tests/test_fill23_claim_to_land_1210.py` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode) | 2026-12-11 / 2026-12-10 | method (2d / 3d) | E1, E12, E13, row-id dates |
| S10 | `tools/study_freshness_check.py` — 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bracket and cohort arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort |

Dated tally: S1-S10 are dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per the brief.

## FILES

studies/git7-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave290-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git7-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Stand-down: `test -e studies/git7-wave290-landing-1213.md` absent pre-write; `git log --all --oneline -- studies/git7-wave290-landing-1213.md` empty
- Replay proofs: `git log --all --grep=t_261213104640b65536 --oneline` (1 line: `42e1c98`); `git rev-parse 42e1c98:skills/superleader/references/fleet-health-doctor.md` == `git rev-parse HEAD:...` (`f3b42b8`); same for `tests/test_exam_c14_held_breakthroughs.py` (`f161ac3`); `git merge-base --is-ancestor 42e1c98 HEAD` and `... origin/main` (exit 0 each); `git for-each-ref | grep t_261213104640b65536` empty (no surviving burst ref); 16-row content-sweep and flip-order scripts (order equal TRUE)

## CHECK output (measured, not claimed; final file freeze `date -u` see below, this run in this worktree at HEAD `da0c705`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave290-landing-1213.md
35
# >= 5 dated sources verified on the final file state

$ python3 tools/study_freshness_check.py studies/git7-wave290-landing-1213.md
studies/git7-wave290-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213104640b65536 --oneline
42e1c98 SL-G G-c14-held-breakthroughs: the card carries the held count, never the shipped count (burst agent git7, row t_261213104640b65536)
# one commit names the audited row, on main/HEAD

$ git rev-parse 42e1c98:skills/superleader/references/fleet-health-doctor.md ; git rev-parse HEAD:skills/superleader/references/fleet-health-doctor.md
f3b42b878c328404001bd3fc948336b03c129222
f3b42b878c328404001bd3fc948336b03c129222
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git rev-parse 42e1c98:tests/test_exam_c14_held_breakthroughs.py ; git rev-parse HEAD:tests/test_exam_c14_held_breakthroughs.py
f161ac32fb1f2dca8afbe8e58d081a2ecbda7d23
f161ac32fb1f2dca8afbe8e58d081a2ecbda7d23
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 42e1c98 HEAD ; git merge-base --is-ancestor 42e1c98 origin/main ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 105.39s (0:01:45)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612131123414c6038` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`42e1c98bb533b66d84cecace3a52fd23dd02bf96` (git-measured, ancestor of HEAD and of
`origin/main`, both changed-file blobs byte-equal to HEAD). The pre-existing
`opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only. Stand-down check (done-when 0): the slug was absent on this base
(whole-tree scan for wave290 studies returns other seats' slugs, none named git7),
so no sibling row's landing stands this row down.