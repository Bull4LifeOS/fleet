# Burst census instruments disagree: github `working=0` vs hub leases vs row_state

Study date: 2026-12-11
Row: `t_2612110222117166a9` (seat git28, SL-GOAL fill24). Slug: `burst-census-instruments-1210`.
FILES: studies/burst-census-instruments-1210.md (new; nothing else changed)

## STUDY note (FIRST-GO, before any edit — embedded, see DATA)

- ASKS: one dated study answering one question from the 2026-12-11 wave
  evidence: three live censuses disagreed at the same wave — the github
  agent-table census read `working=0` at 2026-12-11 01:33:37Z while hub
  leases held 4 claimed, then read `working49` at 02:03:34Z and `50` at
  02:13:35Z while row_state read `queued47/working3`. Which instrument does a
  leader trust, for which question, and in what order? Done when this file
  carries an evidence table (row ids + timestamps or artifact + at-time),
  >= 5 dated sources in the fleet classes, and a ranked conclusion whose
  first item is what to do first.
- BEST: reuse after audit. The per-seat hub reader (`burst/supervisor.py:36,74-83`),
  the github label vocabulary (`superleader/github_board.py:28,259-264`), the
  three in-repo held-work predicates (`superleader/status.py:405-412`,
  `superleader/zombie.py:61-64`, `superleader/fleet_orphans.py:35-36`), and
  the hub-snapshot / claim-lease / seat-score / git22 studies already exist.
  Research only the reconciliation of the three brief-relayed snapshots.
- DATA: measured 2026-12-11 in this worktree at base `5bda267`. The allocated
  slug was absent (`ls studies/burst-census-instruments-1210.md` -> no such
  file; RED check below), and it is not landed elsewhere:
  `git log origin/main --oneline -- studies/burst-census-instruments-1210.md`
  prints nothing, so no stand-down (a sent-back prior attempt `b01994e` sits
  only on `origin/burst/t_2612110222117166a9`, not on main). The census
  numbers themselves are brief-relayed live hub facts, not in this checkout:
  repo-wide grep for `working=49|queued47|01:33:37|02:03:34|02:13:35` finds
  no hits, and the agent-table artifact is not on disk (E11). Wave arithmetic
  below was recomputed 2026-12-11. FIX sent back addressed first: the commit
  stages only `studies/burst-census-instruments-1210.md` by path (never
  `git add -A`); the runner's pre-existing `opencode.json` harness change is
  left unstaged and uncommitted. `tools/test_study_door.py` does not exist in
  this tree (named only at `burst/KIT_PREAMBLE.txt:12`), so this note rides
  in the file, per the hub-snapshot-fidelity precedent.
- PLAN: evidence table with scan times; findings with the disagreement sized
  at each snapshot; dated sources; ranked leader checks; winner recipe;
  check line at the end.
- DONE-10/10: file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-census-instruments-1210.md`
  prints >= 5; `python3 tools/study_freshness_check.py` exits 0;
  `python3 -m pytest -q` passes; the staged diff touches only this path.

Scope, distinct neighbours (read first, not duplicated):
`hub-snapshot-fidelity-1210` settles bulk-cap and per-seat exact reading;
`claim-lease-lifecycle-1210` settles what a hub lease is; `seat-score-drift-1210`
settles that the agent-table artifact is hub-side, not on disk; git22 settles
the zero-open predicate. This study is only the reconciliation: at one wave,
when three instruments print three different "active" numbers, which one a
leader believes for claimed, for queued-vs-working, and for seat fill.

Age classes (fleet spec): tool/api dates after 2026-10-12 (60 days before
2026-12-11); method dates after 2024-12-11 (2 years); proven math any age,
named and not counted. Every source below is a tool-class in-repo artifact
dated 2026-12-08 to 2026-12-10.

## Evidence table

| # | Evidence (row id / artifact + at-time) | At-time | What it proves |
|---|---|---|---|
| E1 | Brief (this row's allocation): github agent census `working=0` live, hub leases 4 claimed | 2026-12-11 01:33:37Z | Same-instant disagreement: 0 vs 4 on claimed work |
| E2 | Same brief allocation: `git18` line — todo49+claimed4 counting is exact at 01:33:15Z, then claimed51+todo2 | 01:33:15Z -> 02:08:18Z | 22 s before E1 the hub itself read claimed=4, matching the leases; the census, not the hub, is the outlier at E1 |
| E3 | Brief allocation: agent census `working49`, then `working50` | 02:03:34Z -> 02:13:35Z | A 601 s gap; +1 net. 284 s after the first, the hub read claimed51+todo2 (E2) |
| E4 | Brief allocation: row_state `queued47/working3` (47+3=50; snapshot time and population — seats or rows — not stated in the allocation) | unstated, wave window 2026-12-11 02:03Z-02:13Z | Total 50 matches E3's second reading, but the split (3 working) contradicts a literal reading of `working50` |
| E5 | Brief allocation: `git39` line — claimed32+todo2 of 34 leader rows, all SEEN+READY in window | 2026-12-11 02:13:31Z | 4 s before E3's `working50`: a 34-row leader subset coexists with a 50 total, so population/scope differs between instruments |
| E6 | Brief intent: burst turned ON ~02:03Z; 25 lands 02:16:38Z-02:17:44Z (66 s) | 2026-12-11 02:03Z / 02:16:38Z | The 01:33Z->02:03Z census jump spans burst-ON, not reader error alone; land rate 25/66 = 0.379 lands/s afterwards sizes wave motion |
| E7 | Github board label set is `done/closed/claimed/in-progress/in_progress/open`; `in-progress` folds to `claimed`, unknown falls back to `open` — it never emits `working` | `superleader/github_board.py:28,259-264`, commit 0da74f3 2026-12-09 | A `working=0` reading off github labels is forced by vocabulary, whatever the board holds |
| E8 | In-repo has-work predicate knows only `open`/`claimed` plus 4 owner keys | `superleader/status.py:405-412`, commit 1d90de8 2026-12-08 | A `working` row reads as no-work to this reader |
| E9 | Canonical held set (8 spellings incl. `working`) vs fleet-orphans set (6, excludes `working`/`working_on`); `queued` is in the claimed-by-excluded set | `superleader/zombie.py:61-64,80-82` (53880c2, 2026-12-09); `superleader/fleet_orphans.py:35-36` (380fb80, 2026-12-08) | Even in-repo recomputes of "working" disagree by construction; queued != held in the canonical set |
| E10 | Per-seat hub reader: assignee queries `todo/open/claimed`, dedupe by id; claim posts only `{agent, by}` — no TTL/renew client-side | `burst/supervisor.py:36,92-93,74-83`, commit 491f63a 2026-12-10 | Hub leases/rows are the only in-tree exact source for claimed; the client cannot renew or extend them |
| E11 | Agent-table artifact is hub-side via `/api/artifacts/read`, not on disk; no in-tree scorer computes it | `studies/seat-score-drift-1210.md:34-35,77-78`, 2026-12-10; `burst/supervisor.py:95-98` | The census numbers (E1,E3,E4) cannot be recomputed in this clone; their stated scan times are the only calibration |
| E12 | Lease lifecycle: the hub lease ends the claim (rows flip to todo), distinct from stall/turn clocks; flip/re-claim is the pulse | `studies/claim-lease-lifecycle-1210.md:80-88,210-218`, 2026-12-10 | Lease count = claimed now, but claimed != work started and != work still running |

## Findings

1. **`working=0` at 01:33:37Z is not a board reading — sized at the whole
   active board.** At that instant the hub read todo49+claimed4 (E2, 22 s
   earlier) and leases confirmed claimed=4 (E1, same instant), so the census
   side is the outlier whatever its mechanism. Ranked mechanisms: (a) best —
   vocabulary: the github label set has no `working` value (E7), so any
   census reading those labels prints `working=0` by construction; (b) also
   possible — definition: `working` = turn-active, and all 4 claimed rows
   were between turns, since a lease proves a claim, not started work (E12);
   (c) weakest — pure lag: needs the census snapshot to predate all 4
   claims. Error if trusted under any mechanism: 4 claimed rows read as 0
   working, and 49 todo rows invisible to the same field. Leader rule is
   mechanism-independent: a `working` level from this census is never
   evidence against a hub claimed count.
2. **At burst-ON the instruments converge on the total and diverge on the
   split.** `working49` (02:03:34Z) -> `working50` (02:13:35Z) is +1 over
   601 s, and row_state's 47+3 = 50 (E4) matches the second total exactly.
   But row_state splits that 50 as 94% queued / 6% working, while the agent
   census labels all 50 `working`. Best-fit reading (row_state's own
   definition is not in this repo, grep 0 hits): per E9, `queued` sits in
   the claimed-by-excluded set — queued means filed/available, not held
   work — so the census counts held-or-queued seats as working while
   row_state counts only actually-running as working. Same total, different
   question. The conditional is stated again in Risks.
3. **The populations are not stated, and the totals prove they differ.**
   At 02:08:18Z the hub read claimed51+todo2 = 53 open rows (E2) — more
   rows than the 50 in either census total (E3/E4) — because seats can hold
   two rows (brief `git12` line: git1/git2/git48 held 2 open rows).
   Four seconds before `working50`, a 34-row leader subset read
   claimed32+todo2 (E5). Neither census allocation line names its population
   (seats vs rows vs leader subset), so `working50` vs `queued47/working3`
   vs `claimed51` cannot be reconciled row-for-row; only the 50=47+3 total
   identity is checkable, and it holds.
4. **Hub leases are exact for claimed, and only for claimed.** E1's 4
   leases match E2's claimed=4 across a 22 s gap — the one same-instant
   cross-check in this wave, and it passes. But a lease proves a claim, not
   started work (E12): a claimed-but-never-started row and a row mid-turn
   under a lapsed-and-reclaimed lease both count once. Leases also cannot
   be renewed client-side (E10), so lease count is a true instant reading
   that decays into pulses without any reader error.
5. **The 0 -> 49 jump is burst-ON motion, not an instrument fixing itself.**
   Between 01:33:37Z and 02:03:34Z lie 1797 s spanning burst ON ~02:03Z
   (E6); claimed went 4 -> 51 by 02:08:18Z (E2). Reading the jump as census
   error would misattribute ~47 claims to a reader. Conversely, comparing
   `working49` at 02:03:34Z with claimed51 at 02:08:18Z (284 s later) as if
   simultaneous repeats the same mistake in miniature: at the post-wave
   land rate of 0.379/s (E6), even 60 s of wave motion is ~23 transitions.
   Any cross-instrument comparison needs both scan stamps inside one
   motion bound, or it is not a comparison.
6. **Within one instrument, the trend is trustworthy; across instruments,
   only the total is.** `working49` -> `working50` over 601 s (E3) is a
   valid same-method trend (net +1 seat active while claimed churned
   underneath). `working50` vs row_state `working3` (E4) is not a
   contradiction once Finding 2's split is named. And `working=0` (E1) vs
   `working49` (E3) is not a trend at all, because E7 proves the first
   reading cannot have come from a vocabulary that expresses the value —
   or, under mechanism (b), because the definition changed with burst ON.
7. **No in-repo reader can recompute these censuses today.** The agent
   table is hub-side only (E11), row_state appears nowhere in this tree
   (grep 2026-12-11: 0 hits), and the three in-repo held predicates disagree
   on `working`/`queued` (E8/E9) — git22 measured the consequence earlier:
   2 of 3 false zero seats from status-vocabulary drift
   (`studies/git22-zero-open-seat-detector-1210.md:63,78`, 2026-12-10).
   A leader who recomputes "working" from repo rows with `status._has_work`
   will get E8's answer, with `zombie`'s set E9's — the disagreement
   reproduces locally unless the predicate is named with the number.

## Sources

| # | Kind | Source | Date | Identifier |
|---|---|---|---|---|
| S1 | tool | Per-seat hub reader, dedupe by id; claim posts `{agent, by}` only | 2026-12-10 | `burst/supervisor.py:36,74-83,92-93` (commit 491f63a) |
| S2 | tool | Github label vocabulary: no `working` value, fallback `open` | 2026-12-09 | `superleader/github_board.py:28,259-264` (commit 0da74f3) |
| S3 | tool | Has-work predicate: only `open`/`claimed`, 4 owner keys | 2026-12-08 | `superleader/status.py:405-412` (commit 1d90de8) |
| S4 | tool | Canonical held set incl. `working`; `queued` excluded from held | 2026-12-09 | `superleader/zombie.py:61-64,80-82` (commit 53880c2) |
| S5 | tool | Fleet-orphans held set excludes `working` spellings | 2026-12-08 | `superleader/fleet_orphans.py:35-36` (commit 380fb80) |
| S6 | tool | Hub-snapshot fidelity: per-seat exact reads, drift bound `rate x window` | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:51-60,93-102` (commit 2bd8709) |
| S7 | tool | Claim-lease lifecycle: lease ends claim, pulse = flip/re-claim | 2026-12-10 | `studies/claim-lease-lifecycle-1210.md:80-88,210-218` (commit 7943a8e) |
| S8 | tool | Agent-table artifact hub-side, not on disk, no in-tree scorer | 2026-12-10 | `studies/seat-score-drift-1210.md:34-35,77-78` (commit 6ef1f64) |
| S9 | tool | Zero-open detector: vocabulary drift makes running rows invisible | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:63,78` (commit e804506) |
| S10 | tool | Study freshness checker thresholds (60d tool / 2y method) | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit 1a4a4c6) |

Dated tally: 10 sources, all inside thresholds at the 2026-12-11 reference
date (S1-S10 tool class, 2026-12-08 to 2026-12-10, within 60 days). The
brief-relayed census snapshots (E1-E6) are evidence, not sources: their
numbers are hub-side and not recomputable in this clone (E11).

## Ranked leader checks

Criteria (1-5, 5 best): CLAIM exactness for claimed/todo per seat; SPLIT
separates queued / claimed / actually-working; TREND valid over time within
the instrument; COST cheap to run today; AUDIT a second reader can re-check
the pasted line from stamps alone.

| Rank | Check | CLAIM | SPLIT | TREND | COST | AUDIT | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Hub leases + per-seat hub rows (deduped, stamped window) | 5 | 3 | 5 | 3 | 5 | **21** |
| 2 | B. row_state, only with stated snapshot time + population | 3 | 5 | 4 | 4 | 3 | **19** |
| 3 | C. Agent census trend within itself (`working49`->`50`) | 2 | 1 | 5 | 5 | 2 | **15** |
| 4 | D. Github board labels as mirror-liveness only | 1 | 1 | 3 | 5 | 3 | **13** |
| 5 | E. Repo `_has_work` recompute of "working" | 1 | 2 | 2 | 4 | 4 | **13** |

**Winner: A first, B second for the queued-vs-working split, C only as a
same-instrument trend.** Why the losers lose: B outranks C on the split
question but its E4 line arrived without a snapshot time or population, so
it is usable only when those are stated with it. C's level (`working50`)
answers a different question than row_state's `working3` (Finding 2) and
its `working=0` reading was vocabulary- or definition-forced (Finding 1).
D can never emit `working` (E7) and folds unknowns to `open`, so it proves
mirror liveness, not activity. E reproduces the disagreement locally
(E8/E9, Finding 7).

## Winner recipe (what a lead does first, in order)

1. **Check claimed on the hub, stamped.** Read hub leases and per-seat hub
   rows (E10) in one window and record `t_first`/`t_last`. If leases and
   rows disagree on claimed beyond wave motion (`rate x window`, Finding 5:
   ~23 transitions per 60 s at the 02:16Z land rate), the reader is wrong —
   fix the reader before quoting either number. This is the E1/E2 pair
   (4 = 4 across 22 s) done deliberately.
2. **Ask row_state only the split question, and demand its stamp.**
   `queued47/working3` is the answer to "of the held total, how many are
   actually running" — valid only quoted with its snapshot time and its
   population (seats vs rows, Finding 3), because 53 open rows and 50
   census seats coexisted at 02:08:18Z-02:13:35Z (E2/E3).
3. **Never compare levels across instruments; trend within one.** A
   `working` delta is evidence only inside the instrument that produced
   both readings (49 -> 50 over 601 s, E3). Cross-instrument, compare
   totals only (50 = 47+3, E4), and name the split definitions when totals
   match but splits differ.
4. **Treat any github-labelled `working=0` as a vocabulary alarm, not a
   board reading.** Check the label set first (E7): if `working` is not
   in it, the zero is forced. Use the github board only to prove the
   mirror is live and landed rows left it.
5. **Name the predicate with every recomputed number.** A repo-side count
   must state which held set it used — `status` (E8), `zombie` (E9), or
   `fleet_orphans` (E9) — or it will silently disagree with the next
   reader's recompute (Finding 7).

First executable step (follow-up row, not this study): a test with a fake
hub opener (`burst/supervisor.py:60-63` injectable) serving a 50-seat
payload in github labels (no `working` value) plus hub rows with
queued47/working3/claimed51 shapes, asserting the reconciler prints the
total identity (50 = 47+3), flags the forced `working=0`, and refuses a
cross-instrument level comparison without both stamps. Check:
`python3 -m pytest -q` on that test file, then the full suite.

## Risks and limits

- The census snapshots E1-E6 are brief-relayed hub facts dated
  2026-12-11; none is recomputable in this checkout (E11, grep 0 hits
  measured 2026-12-11). If the hub later lands the agent table in-repo,
  re-score option C.
- E4's snapshot time and population are unstated in the allocation, and
  `row_state` is undefined in this repo; Finding 2's queued reading is the
  best fit to E9, not a proven definition. A row_state re-read with stamps
  would either confirm Finding 2 or refute it — that re-read is recipe
  step 2, deliberately not guessed here.
- Finding 1's mechanism is ranked, not proven: vocabulary (a) is provable
  for github labels in-repo, but which vocabulary the hub agent-table
  census actually read is hub-side and unstated.
- Wave rate 0.379 lands/s is measured on the 02:16:38Z-02:17:44Z land batch
  (E6), after the census window; it sizes motion bounds, it does not
  describe the 01:33Z-02:03Z flip dynamics (Finding 5).

## Check line

CHECK: `test -s studies/burst-census-instruments-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-census-instruments-1210.md`
(prints the dated-line count, must be >= 5), then
`python3 tools/study_freshness_check.py studies/burst-census-instruments-1210.md`
(exit 0), then `python3 -m pytest -q`, then `git status --porcelain` shows
only this file added (plus the unstaged runner `opencode.json` change) and
`git diff --cached --stat` names only this path.
