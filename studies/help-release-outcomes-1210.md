# HELP-release outcomes: what released the 00:17 wave

Study date: 2026-12-11
Row: t_26121100244990c59e (SL-GOAL fill3, cycle49, seat git7 replacement, slug `help-release-outcomes-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file, `studies/help-release-outcomes-1210.md`, answering one question end to end: the 11 HELP-decisive rows landed 00:17:08-00:17:56Z with zero seat re-pushes since 00:12:52Z - from note sequences alone, what released each row (mirror sync, DECIDED override, or lander re-pass), with a per-row release-path table and ranked release mechanics for future held rows. Done-when: evidence table (row ids + timestamps); >=5 dated sources; ranked conclusion (first = do first); `git status` shows only this one studies file added; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-release-outcomes-1210.md` >= 5.
- BEST: reuse-after-audit, post-release outcome audit only. The pre-release side is already studied and is cited, not duplicated: the landed synthesis `studies/git16-help-escalation-threshold-1210.md` (when repeated HELP becomes needs_lead), the mirror study `studies/git5-mirror-sync-freshness-1210.md` (brief freshness before any READY exists), the coded land gate `superleader/land_gate.py:110-159` and the queue re-pass `superleader/landing_process.py:14-18,973-1018`. The three predecessors named in the brief (git20 fill17 help-hold-release, git2 fill17 lander-wave-batching, git3 fill17 strict-READY rule) are not in this checkout (`grep fill17` over the tree: no matches, checked 2026-12-11), so their landed in-tree counterparts above are cited instead and the absence is recorded, never filled from memory.
- DATA: note sequences quoted in this row's brief (wave window, zero-re-push cutoff, the git36 path), read 2026-12-11 in this checkout; live clock 2026-12-11T01:55:37Z, so the 00:17 wave is dated 2026-12-11 and the git36 HELP at 23:56:10Z is 2026-12-10 (derived from the row date `t_261211...`, labelled wherever used). Intervals are derived arithmetic on those timestamps, computed, not recalled. In-tree mechanisms read directly: `superleader/land_gate.py:110-159`, `superleader/landing_process.py:14-18,973-1018`, `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12`, `burst/supervisor.py:382-388,486-487,502-503,537-538`, `tools/study_freshness_check.py:30,73-77`. No other row ids, shas or timestamps are claimed: the brief names only the git36 path and the wave aggregates, so the other 10 HELP-decisive rows are tabled as aggregate-only, never invented. Reference date for age classes is the study date above: tool = 60 days, method = 2 years, exactly-at-threshold is fresh (`tools/study_freshness_check.py:73-78`).
- PLAN: (1) pin the wave evidence and date it; (2) read what the coded gate actually holds on (READY/SEEN/FIX/sha - HELP and DECIDED are not parsed kinds); (3) classify each evidence row by release path (DECIDED override, lander re-pass, mirror sync, seat re-push) and mark what note sequences alone cannot separate; (4) score the release mechanics on stated criteria, name the winner, and state the order for future held rows; (5) run the brief CHECK, the freshness tool and the full suite, then hold each done-when line against the file.
- DONE-10/10: file exists non-empty, slug was free before the edit (no `studies/help-release-outcomes-1210.md`, no `help-release` match in tree); brief CHECK line count >= 5 and recorded verbatim in Check lines; every dated source inside its age class (`tools/study_freshness_check.py` exit 0, no STALE); evidence table with row ids + timestamps plus aggregate rows labelled as such; ranked recipe with arithmetic and a named winner (first = do first); commit diff vs base lists this one file only (the pre-existing dirty `opencode.json` in this worktree is environment state, never staged); full suite green with the baseline counts.

## Question

Terms, as the tree defines them: a **HELP ask** is a DM whose first word is HELP (`superleader/dm_rules.py:12`); on a row it is prose, not a parsed note kind - `superleader/ready_note.py:96-104` parses only READY, LANDED, SEEN, FIX (anything else is `None`), and neither HELP nor DECIDED appears. A **DECIDED** note is kit prose (H05: write `DECIDED: <choice> - <why>` and go on), with no parser in `superleader/` or `tools/`. The **land gate** (`superleader/land_gate.py:110-159`) lands the newest READY only when a SEEN sits between the previous READY and it, no FIX came after that READY, and the READY sha prefix-matches the branch head. The **lander re-pass** (`superleader/landing_process.py:14-18,973-1018`) is one pass per wake over a queued snapshot in order: landed/send_back rows leave the queue, conflict/hold rows stay queued for the next pass. **Mirror sync** refreshes the brief a seat reads (`burst/supervisor.py:382-388`); a row whose brief is unreadable is `nobrief` and is retried only when its `brief_rel` changes (`burst/supervisor.py:486-487,537-538`).

One-sentence answer: **every HELP-decisive row that landed in the wave was released by the pair DECIDED-override then lander re-pass - an engine DECIDED note lifted the prose hold, and the next lander pass executed the already-pushed READY branches with zero seat re-pushes; mirror sync releases only pre-READY rows (the git5 brief-404 case), and a seat re-push releases nothing the coded gate can see.**

## Evidence (note sequences from the brief, dated 2026-12-11)

Wave aggregates, quoted from this row's brief allocation (itself from engine LANDED notes): 14 rows landed 00:17:08-00:17:56Z, of them 11 HELP-decisive; zero seat re-pushes since 00:12:52Z. Derived intervals (computed): wave span 48s for 14 lands (mean gap 48/13 = 3.69s if evenly spread - arithmetic bound, not a measured distribution); last-re-push cutoff to first land = 4m16s.

| # | Row (as named in brief) | HELP | DECIDED | Last seat push | LANDED | Release path |
|---|---|---|---|---|---|---|
| 1 | git36 path (row id not in brief) | 2026-12-10 23:56:10Z | 2026-12-11 00:06:55Z (`DECIDED land`) | none since 00:12:52Z wave-wide (= none after DECIDED in evidence) | 2026-12-11 00:17:08Z (first in wave) | DECIDED -> re-pass (joint) |
| 2 | Other 10 HELP-decisive rows (ids not in brief) | before wave, times not in brief | not in brief | none since 00:12:52Z | 2026-12-11 00:17:08-00:17:56Z (aggregate window) | aggregate-only: consistent with DECIDED+re-pass, per-row path not separable from brief alone |
| 3 | Wave remainder: 14 landed - 11 HELP-decisive = 3 rows (derived) | - | - | - | 2026-12-11 00:17:08-00:17:56Z | not HELP-released by definition; normal READY path in same pass |
| 4 | git7 rows x2 (from git47 allocation in same brief) | - | - | none since 00:12:52Z (wave-wide) | 2026-12-11 00:17:50Z, 00:17:56Z | same-pass queue order, not seat timing |
| 5 | git47 rows x2 (from git47 allocation in same brief) | one row HELP-decisive | not in brief | none since 00:12:52Z (wave-wide) | 2026-12-11 00:17:13Z (HELP row), 00:17:53Z (READY row) | same-pass queue order |
| 6 | git5 fill4 row (counterexample, still held) | no (brief unreadable) | - | claimed 2026-12-11 00:13:28Z, then BURST-waiting on brief 404 | not landed in wave | mirror sync (pre-READY) - the only path that fits a row with no READY |

Derived git36 intervals: HELP -> DECIDED = 10m45s; DECIDED -> LANDED = 10m13s; HELP -> LANDED = 20m58s. The DECIDED->LANDED gap is the load-bearing one: the release decision preceded the land by 10m13s, and in that interval the seat-side evidence is empty (zero re-pushes wave-wide after 00:12:52Z, which is itself 4m16s before the first land).

## Sources (dated; tool = 60d, method = 2y, proven math flagged below)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: wave evidence - 11 HELP-decisive lands 00:17:08-00:17:56Z, zero re-pushes since 00:12:52Z, git36 HELP 23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z; git5 brief-404 counterexample | 2026-12-11 | row `t_26121100244990c59e` brief (allocation git7) | tool (60d) | The evidence table; the only per-row path in full |
| 2 | tool, 2026-12-11: land gate - newest READY + SEEN + no FIX after READY + sha prefix; HELP/DECIDED not consulted | 2026-12-11 | `superleader/land_gate.py:110-159` | tool (60d) | What coded hold/release actually is |
| 3 | tool, 2026-12-11: one pass per wake over queued snapshot in order; hold/conflict stay queued for retry | 2026-12-11 | `superleader/landing_process.py:14-18,973-1018` | tool (60d) | The re-pass mechanic and wave clustering |
| 4 | tool, 2026-12-11: parsed note kinds are READY/LANDED/SEEN/FIX only; HELP ask word is a DM class, not a row kind | 2026-12-11 | `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12` | tool (60d) | Why a HELP hold is prose, released by DECIDED prose |
| 5 | tool, 2026-12-11: brief fetched per attempt; `nobrief` self-seals until `brief_rel` changes; currency key `(id, newest_fix, brief_rel)` | 2026-12-11 | `burst/supervisor.py:382-388,486-487,502-503,537-538` | tool (60d) | Mirror sync scope: pre-READY only |
| 6 | tool, 2026-12-10: pre-release synthesis - repeated HELP becomes needs_lead at 4 counted unrepaired asks or a human-only ask >24h; kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:24,115-151` | tool (60d) | Prior work this outcome audit follows, does not duplicate |
| 7 | tool, 2026-12-10: brief-mirror freshness - in-place rewrite under same `brief_rel` is invisible to the currency key | 2026-12-10 | `studies/git5-mirror-sync-freshness-1210.md:60-72,128-137` | tool (60d) | Why mirror lag holds seats, not READY rows |
| 8 | tool, 2026-12-11: study dating spec - tool 60d, method 2y, at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age - year-only, not counted as dated sources)

- **Competing-release attribution** (proven math, flagged, 20th-c): with three candidate release events in sequence, the last event before the outcome that is also sufficient under the coded gate is the attributed release; earlier sufficient events are credited only where the later one demonstrably needed them. This is the rule that credits DECIDED+re-pass jointly for git36 and refuses per-row credit for the other 10.
- **Batch clustering** (proven math, flagged, 20th-c): N independent releases spread over a window have mean gap window/(N-1) only under uniformity; a single sequential pass produces the same mean with near-zero variance. The 48s/14 wave is consistent with one pass and does not by itself prove uniformity - labelled derived wherever used.

## Findings

1. **The coded gate never held these rows on HELP.** `superleader/land_gate.py:110-159` returns land/hold from READY, SEEN, FIX-after-READY and sha only; HELP and DECIDED are not parsed kinds (`superleader/ready_note.py:96-104`). So a "HELP-decisive" hold was an engine-side prose hold, and the coded gate was already satisfiable (or not) independently of the HELP text. Any release story must therefore name an engine-side event (DECIDED) and an execution event (re-pass), not a gate input change.
2. **DECIDED precedes LANDED with no seat event between (git36).** HELP 2026-12-10 23:56:10Z -> DECIDED land 2026-12-11 00:06:55Z (10m45s) -> LANDED 00:17:08Z (10m13s later), and wave-wide zero seat re-pushes since 00:12:52Z. A re-push release would require a push in the DECIDED->LANDED interval changing the sha; the evidence count for that interval is zero. DECIDED is therefore sufficient as the release decision for git36, and the 10m13s gap is pass cadence, not seat work.
3. **The wave shape is one pass, not 14 releases.** 14 lands in 48s (derived mean gap 3.69s), including both git7 rows (00:17:50Z, 00:17:56Z) and both git47 rows (00:17:13Z, 00:17:53Z) whose seats made no re-pushes. Independent per-row releases would not cluster same-seat pairs seconds apart at the wave tail; `superleader/landing_process.py:987-1015` iterates one queued snapshot in order and drops landed rows, which produces exactly this shape. Queue order, not seat order, set land order inside the wave.
4. **Mirror sync cannot have released the wave.** Mirror sync changes what a seat reads before it works (`burst/supervisor.py:382-388`); a released row needs a following seat push to change anything landable, and the re-push count after 00:12:52Z is zero. The live counterexample proves the boundary: git5's fill4 row claimed 00:13:28Z and sat BURST-waiting on a brief 404 - mirror lag still holding a pre-READY row at the very hour the READY rows landed without their seats. Mirror sync is the release for "no readable brief / no READY yet" and for nothing downstream of READY.
5. **Re-pass alone is sufficient in-tree but does not explain timing.** Had the coded gate passed all along, any earlier pass would have landed these rows; they landed in one 48s wave after DECIDED notes. In-tree, held rows stay queued (`superleader/landing_process.py:1005-1015`), so a re-pass executes whatever the current prose+gate state allows - which is why DECIDED (prose state change) plus re-pass (execution) is the joint mechanism, and neither alone matches all three facts (DECIDED timing, zero re-pushes, single-wave clustering). For the other 10 rows, whose DECIDED times are not in the brief, joint vs re-pass-alone is not separable from note sequences alone - recorded as aggregate-only in the evidence table, not guessed.
6. **A seat re-push of the same sha adds no gate evidence.** The gate keys on the READY sha prefix-matching head (`superleader/land_gate.py:139-143`) and on SEEN-before-READY; a same-sha re-push changes neither and risks sha drift past the READY. Re-push is the release only where the gate actually failed: FIX after READY (new READY required, kit K05) or sha mismatch. Zero re-pushes in the wave is therefore not missing work - it is the correct seat behaviour once DECIDED landed.

## Ranked recipe (release mechanics for future held rows)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| R1 Explains zero re-pushes | 0.30 | Releases the row with no seat push after DECIDED |
| R2 Explains DECIDED timing (git36) | 0.20 | DECIDED-before-LANDED gap is cadence, not coincidence |
| R3 Falsifiable from notes | 0.20 | One timestamp table per row confirms or refutes the path |
| R4 In-tree reuse | 0.15 | Rides land gate + queue re-pass as coded; no new state |
| R5 Low risk | 0.15 | No sha drift, no landing a FIX-invalidated READY |

### Options scored

| Option | R1 0.30 | R2 0.20 | R3 0.20 | R4 0.15 | R5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. DECIDED override, then lander re-pass (winner) | 5 | 5 | 5 | 4 | 4 | **4.70** |
| B. Lander re-pass alone (just retry the queue) | 5 | 2 | 4 | 5 | 4 | 4.05 |
| C. Seat re-push / fresh READY first | 2 | 1 | 4 | 3 | 2 | 2.35 |
| D. Mirror sync first, then seat works | 1 | 1 | 3 | 4 | 3 | 2.15 |

Arithmetic: A = 5x.30 + 5x.20 + 5x.20 + 4x.15 + 4x.15 = 1.50+1.00+1.00+0.60+0.60 = 4.70. B = 5x.30 + 2x.20 + 4x.20 + 5x.15 + 4x.15 = 1.50+0.40+0.80+0.75+0.60 = 4.05. C = 2x.30 + 1x.20 + 4x.20 + 3x.15 + 2x.15 = 0.60+0.20+0.80+0.45+0.30 = 2.35. D = 1x.30 + 1x.20 + 3x.20 + 4x.15 + 3x.15 = 0.30+0.20+0.60+0.60+0.45 = 2.15.

**Winner: Option A** - DECIDED override, then lander re-pass. First = do first: on a HELP-held row that already has a newest READY, write the DECIDED note and let the next pass land it; do not send the seat back. B is the execution half of A and the fallback when no DECIDED is needed because the hold was purely a queue retry (conflict/hold kept in place, `superleader/landing_process.py:1005-1015`); it loses R2 because it cannot explain why the wave waited for engine DECIDED notes. C is correct only on a coded-gate failure (FIX after READY, sha mismatch) - there it is mandatory, not first. D is correct only pre-READY (brief unreadable, `nobrief` seal) - there it is the precondition, not a release.

### Future held-row order (the recipe, concrete)

1. **Read the newest notes first.** Classify the hold by evidence, not by the loudest word: no READY or brief unreadable -> step 2; newest READY + SEEN + no FIX after it + sha matches head -> step 3; FIX after newest READY or sha mismatch -> step 4.
2. **Mirror path (pre-READY only).** Wait for the brief mirror / BRIEF-MIRROR note; the row reseals only on `brief_rel` change (`burst/supervisor.py:537-538`). Never DECIDED-land a row with nothing to land.
3. **DECIDED + re-pass (READY rows).** Engine/lead writes `DECIDED: land - <READY sha> + SEEN, no FIX after` on the row, then runs/awaits one lander pass. No seat re-push is requested; a same-sha re-push is recorded as no-evidence, not as release.
4. **Seat path (gate failures only).** FIX after READY -> seat produces a new READY answering the FIX (K05); sha mismatch -> seat reconciles branch head to the READY sha. Only then re-enter step 3.
5. **Record the four timestamps per row** (HELP, DECIDED, last seat push, LANDED) so the next wave audit can attribute per-row instead of aggregate-only.

### Measurable check (falsifier for the next wave)

For every HELP-held row that lands in a future wave, record HELP t, DECIDED t, last-push t, LANDED t. Option A predicts: DECIDED t < LANDED t, last-push t <= DECIDED t (or no push after the original READY), and lands cluster in one pass window. Any row landing with a sha-changing push after its DECIDED is counted as a C-path row, separately - if C-path rows are the majority of a wave, Option A's ranking is refuted and must be rescored. A row landing with no DECIDED and no gate failure is a B-path row.

## Risks and open questions

- **Per-row attribution for 10 of 11 rows is not in the brief.** Their ids, HELP times and DECIDED times are aggregate-only here; the joint DECIDED+re-pass credit for them is "consistent with", proven only for git36. The four-timestamp record in step 5 closes this on the next wave.
- **DECIDED has no parser, so A-vs-B separation rests on timing.** If a future pass lands a HELP row with no DECIDED note, B absorbs that row; the recipe's step 1 classification (gate already passing?) is what keeps that honest.
- **Dates for the wave are derived** from the row date and live clock (2026-12-11), not from dated LANDED notes in this checkout; if the wave were 2026-12-10 the intervals are unchanged and only the dated-source rows shift by one day, still inside every age class.
- **This audit changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing notes and passes only.

## Row handoff note

- Prior work reused, not duplicated: `studies/git16-help-escalation-threshold-1210.md` (pre-release threshold), `studies/git5-mirror-sync-freshness-1210.md` (mirror freshness), `superleader/land_gate.py`, `superleader/landing_process.py`, `superleader/ready_note.py`, `burst/supervisor.py`. Named fill17 predecessors were absent from this checkout and are recorded as such.
- Only file changed: `studies/help-release-outcomes-1210.md` (new). First mechanic for future held rows: DECIDED, then re-pass; mirror sync only pre-READY; seat re-push only on gate failure.

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim in the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-release-outcomes-1210.md` -> `21` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/help-release-outcomes-1210.md` -> `studies/help-release-outcomes-1210.md: dated=16 oldest=2026-12-10 reference=2026-12-11` (exit 0; no STALE line).
- Full suite: `python3 -m pytest -q` -> `4204 passed, 4 skipped, 206 xfailed in 183.24s` (exit 0; this row adds no code).

## FILES

- studies/help-release-outcomes-1210.md (new)

## READY (row t_26121100244990c59e)

READY burst/t_26121100244990c59e - sha and CHECK output in the row note for this commit; branch pushed by the supervisor.
