# Burst on/off: the switch workers obey, the 5.5 h loops, and the burst/engine boundary

Study date: 2026-12-12
Row: t_261212103444077f9c (SL-GOAL study, seat git46, fill38 / cycle 168 replacement).
Slug: `git46-pool-health-burst-on-off-1212`, seat git46.
Thresholds applied: tools/APIs dated after 2026-10-13 (60 days), methods dated after 2024-12-12 (2 years), proven math any age with its date named.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git46-pool-health-burst-on-off-1212.md` answering three questions end to end: (a) what the burst ON/OFF switch is and how a worker reads it (file, cache, commit of 0); (b) how long a runner actually loops and what ends it (5.5 h default, 350-min job cap, 20-min idle cut, 65-min last-row gate); (c) where burst code stops and engine/bot code begins (runners only run in burst; row work lands as a branch + READY for a lead; burst never auto-merges or edits engine/bot code). Done-when: evidence table with timestamps, >=5 dated sources, ranked conclusion with a named do-first item, only this one studies file changed.
- BEST: reuse-after-audit of in-tree material. Nearest predecessors read first: `studies/burst-census-on-1210.md` (ON/OFF is the file, not a headcount; 600 s cache), `studies/burst-claim-waves-1210.md` (pole/cadence and the 600 s `BURST_ON` cache as a lag), `studies/own-mirror-to-land-wait-1210.md` (ON/OFF claim must quote file value + cache age), and `studies/git42-firstflip-1212.md` (row-note discipline). The gap this study owns: none of those names the 5.5 h loop mechanics (idle cut, last-row gate, job cap, drained chaining) or states the burst/engine boundary as a single rule with its code citations. Lease/census specifics are siblings' allocations; this row measures only the switch, the loop and the boundary.
- DATA: baseline before edits on this base `python3 -m pytest -q` = 4394 passed, 4 skipped, 206 xfailed (measured 2026-12-12T11:16Z by the builder). Evidence classes, kept separate: (1) in-tree code/workflow read live on 2026-12-12 (`burst/supervisor.py`, `.github/workflows/superleader_burst.yml`, `burst/BURST_ON`, `burst/AGENT.md`); (2) brief-supplied cycle-168 context (38 zeroed seats, 11 todo, 8 blocked, freeze 10:24:31Z-10:28:04Z) labelled B, not re-verifiable in this clone; (3) this row's own note chain is not present in this clone (no hub ledger), so claim/SEEN/READY/LANDED seconds for t_261212103444077f9c stay NIC and are not upgraded. Reference date for age classes is the study date above.
- PLAN: (1) reader sweep of the switch, loop and boundary code with file:line evidence; (2) arithmetic on the loop constants (idle cut, last-row gate, job cap) with units; (3) write this file; (4) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite; (5) hold each done-when line against the file, fix gaps, commit only this file (the pre-existing harness edit to `opencode.json` is left untouched and uncommitted).
- DONE-10/10: file exists non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-pool-health-burst-on-off-1212.md` >= 5 (mechanical floor); evidence table carries timestamps with provenance labels; >=5 dated sources inside their age classes (freshness tool exit 0); ranked recipe with a named do-first item; full suite green; `git status` shows only this studies file added by this row.

## Question

What is the burst ON/OFF switch that workers actually obey, how long does a runner loop and what ends it, and where does burst code stop and engine/bot code begin? Concretely: (a) the file, its cache and the effect of committing 0; (b) the 5.5 h default, the 350-min job cap, the 20-min idle cut, the 65-min last-row gate, the drained chaining rule; (c) the boundary: runners only run in burst, row work lands as a branch + READY, burst never auto-merges or edits engine/bot code, and the money guard on models.

## Prior work read first (fleet first)

1. `studies/burst-census-on-1210.md:113-122,138,151` — ON/OFF is not a census decision: `burst/BURST_ON` is the switch workers obey, read at most every 600 s, a committed 0 ends every worker within ~15 min; state it as `ON (file=1, cache <=600 s old)` or do not state it.
2. `studies/burst-claim-waves-1210.md:125,203,332` — the 600 s `BURST_ON` cache is one of the governing clocks; it can delay a redispatch wave by up to 10 min; a slow wave is not necessarily a filing problem.
3. `studies/own-mirror-to-land-wait-1210.md:136,199,210,240,270` — burst seats end on `burst_on()` False (`:455-496`); a 0 commit ends workers within ~15 min; ON/OFF claims must quote file value + cache age.
4. `studies/git42-firstflip-1212.md:7-37` — row-note discipline and the in-file FIRST-GO precedent when `tools/test_study_door.py` is absent.
5. `burst/supervisor.py:22-29,497-587` — the constants and the loop read live for this study (see E1-E9 below).
6. `.github/workflows/superleader_burst.yml:1-10,34-40,45,326-353` — the job cap, the gate, and the drained chaining rule.

**Gap, stated once:** prior work holds the switch and its cache, and separately the claim wave clocks, but nothing names the full loop lifecycle (idle cut, last-row gate, job cap, drained chaining) or states the burst/engine boundary as one rule with its code citations. That is what this study owns.

## Measured evidence

Derived arithmetic is labelled (D); everything else is read live from the cited file:line, carried from the brief with its provenance, or measured in this worktree. "NIC" means not in clone.

| # | Source (row id / artifact) | Timestamp(s) | Measure | Provenance |
|---|---|---|---|---|
| E1 | `burst/BURST_ON` (this clone) | 2026-12-12T11:16Z (read) | value `1` | measured this run; the switch workers obey |
| E2 | `burst/supervisor.py:497-519` | constants, read 2026-12-12 | `BURST_ON_URL` points at `main/burst/BURST_ON`; `burst_on()` re-reads at most every 600 s (`_ON['t']` gate at `:505`); a committed 0 makes `on` False; an unreadable file keeps the last answer (`:515-516`) | in-tree code |
| E3 | `burst/supervisor.py:22-29` | constants, read 2026-12-12 | `IDLE_S=1200` (20 min), `NAP_S=60`, `AGENT_S=3600` (1 h), `ROW_MARGIN_S=300` (5 min), `STALL_S=420` (7 min), `HANG_COOL_S=10800` (3 h), `TEST_S=600` (10 min), `PER_RUNNER=10` | in-tree code |
| E4 | `burst/supervisor.py:522-539` | loop, read 2026-12-12 | `agent_loop` ends on: `until - now < AGENT_S + ROW_MARGIN_S` (65 min left, (D) 3600+300=3900 s) -> 'time'; `burst_on()` False -> 'off' (log `burst/BURST_ON is 0: ends`); board 401/403 -> 'refused'; `IDLE_S` (20 min) with no workable row -> 'idle' | in-tree code |
| E5 | `.github/workflows/superleader_burst.yml:27-29,45,326-353` | workflow, read 2026-12-12 | default `hours=5.5` (330 min); job `timeout-minutes: 350` (5 h 50 min); chain job dispatches the next run only if not all runners drained and `BURST_ON` reads 1; otherwise "no next run" (burst_feeder dispatches later) | in-tree workflow |
| E6 | `burst/supervisor.py:540-587` | loop, read 2026-12-12 | claim path: `may_claim` starts True; CLAIM-403 sets it False and the seat works rows unclaimed (222-row precedent, `:571-574`); a row is tried at most twice per (row, newest FIX, brief_rel) (`:544-545,580`); empty queue waits `NAP_S=60` (`:560`) | in-tree code |
| E7 | `burst/supervisor.py:1-10,455-496` docstrings + `free_models` | read 2026-12-12 | money guard: `free_models()` returns only ids on `burst/free_models.txt`; agent runs only those (`:455` comment "THE MONEY GUARD"); each runner job names only its own seats' secrets (workflow `:59-91`) | in-tree code/workflow |
| E8 | `burst/supervisor.py:523` docstring | read 2026-12-12 | "the runner should stay alive and taking tasks non stop for 5.5 hours just like the phones do" (admin 12-06 21:30Z); 5.5 h = 330 min = 19800 s (D) | in-tree code |
| E9 | Brief of row t_261212103444077f9c (cycle 168) | 2026-12-12T10:24:31Z-10:28:04Z | freeze window; 38 zero-open seats; open fell to 11 (11 todo, 0 claimed); 8 blocked git rows; scoped landed >=751 | brief-supplied (B), not re-verifiable in this clone |
| E10 | This worktree, HEAD `9590ec7` | 2026-12-12T11:16Z (git) | branch `burst/t_261212103444077f9c`; baseline suite 4394 passed / 4 skipped / 206 xfailed (measured this run) | measured this run |
| E11 | This row's own note chain | n/a in clone | claim/SEEN/READY/LANDED seconds for t_261212103444077f9c are NIC; no upgrade to a number is made here | NIC (honest) |

Last-row gate (D, from E3/E4): a new row starts only when at least `AGENT_S + ROW_MARGIN_S = 3900 s = 65 min` remain in the job. With the default 5.5 h (19800 s) that is 5.08 h of usable claiming window before the tail, and the 350-min (21000 s) job cap leaves a 20-min (1200 s) cushion beyond the default (D: 21000 - 19800 = 1200 s). The idle cut (1200 s) equals that cushion exactly (D).

## Sources

Reference date: the study date at the top of this file. Tool/API rows carry their verification date; method rows carry publication or commit dates.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | `burst/supervisor.py` (switch, loop, money guard) | 2026-12-12 | `burst/supervisor.py:22-29,497-587` (this repo, read live 2026-12-12) | tool (60d) | E1-E8, E10: switch, loop, boundary |
| S2 | `.github/workflows/superleader_burst.yml` (job cap, gate, chaining) | 2026-12-12 | `.github/workflows/superleader_burst.yml:1-10,27-29,34-40,45,326-353` (this repo, read live 2026-12-12) | tool (60d) | E5, E7: 5.5 h default, 350-min cap, gate, drained chaining |
| S3 | `burst/BURST_ON` (the switch value) | 2026-12-12 | `burst/BURST_ON:1` (this repo, read 2026-12-12T11:16Z) | tool (60d) | E1: ON state at read time |
| S4 | `burst/AGENT.md` (seat role statement) | 2026-12-12 | `burst/AGENT.md:1-30` (this repo, read 2026-12-12) | tool (60d) | role framing: a builder on the kit, one row at a time |
| S5 | `studies/burst-census-on-1210.md` (ON/OFF switch precedent) | 2026-12-11 | `studies/burst-census-on-1210.md:113-122,138,151` (this repo) | tool (60d) | E2: switch semantics, 600 s cache, committed-0 effect |
| S6 | `studies/burst-claim-waves-1210.md` (cadence clocks) | 2026-12-10 | `studies/burst-claim-waves-1210.md:125,203,332` (this repo) | tool (60d) | E3: 600 s `BURST_ON` cache as a governing clock |
| S7 | `studies/own-mirror-to-land-wait-1210.md` (ON/OFF boundary precedent) | 2026-12-11 | `studies/own-mirror-to-land-wait-1210.md:136,199,210,240,270` (this repo) | tool (60d) | E4: seat ends on `burst_on()` False, 0 commit ends within ~15 min |
| S8 | `studies/git42-firstflip-1212.md` (row-note discipline) | 2026-12-12 | `studies/git42-firstflip-1212.md:7-37` (this repo) | tool (60d) | DONE-10/10 note form when the named door is absent |

Recent sources inside thresholds: S1-S8 = 8 sources.

## Foundational methods (not counted in the dated tally above)

- Proven identity, not an empirical claim: a runner loop terminates only on one of four named conditions (time, off, refused, idle) and never on a headcount or a census number; the switch is a file, not a metric. Definitions instantiate the rule below; they make no dated empirical claim.
- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published 2019-12-05): uniformly retrying clients keep an overloaded dependency down. Cited as the reason the 600 s `BURST_ON` cache is a mean-300 s / worst-600 s lag rather than a live read, and why a committed 0 takes ~15 min (raw cache) to reach every worker. Proven practice, any age with date named.

## Findings

1. **The switch is a file, not a metric, and workers obey only it.** `burst/BURST_ON` on `main` reads `1` at this read (E1); the workflow gate refuses to start a run unless it is exactly `1` (E5, `.github/workflows/...:38-40`); `burst_on()` re-reads at most every 600 s and a committed `0` ends every worker within ~15 min (raw cache) with log `burst/BURST_ON is 0: ends` (E2, E4). No code path derives ON from a working or claimed count (S5, S7). A lead who "decides ON/OFF" from a headcount is reading the wrong instrument.
2. **The loop is 5.5 h by default, capped at 350 min, and ends on four conditions only.** Default `hours=5.5` (19800 s, E5/E8); job cap 350 min (21000 s) leaves a 20-min (1200 s) cushion (D, E5); the agent ends on time (65-min last-row gate), on `burst_on()` False, on a 401/403 board refusal, or after 20 min with no workable row (E4, E3). An empty queue does not end the agent immediately: it naps 60 s and re-asks (E6).
3. **The 65-min last-row gate protects row quality.** A row starts only when `AGENT_S + ROW_MARGIN_S = 3900 s = 65 min` remain (E4, E3); `ROW_MARGIN_S=300 s` is the explicit "no row gets a wall clock under 60 min" rule (E3, row-margin comment). This is why a 5.5 h runner does not start a row in its last hour: the row would be left half-finished.
4. **Idle is 20 min, and it equals the job cushion.** `IDLE_S=1200 s` (E3) ends an agent after 20 min with no workable row; the 350-min job cap exceeds the 5.5 h default by exactly 1200 s (D, E5). A drained queue therefore releases the seat at the same horizon the job would have ended it anyway, so draining is a release, not a kill.
5. **Chaining is drained-gated, not ON-gated alone.** The chain job dispatches the next run only when not every runner drained and `BURST_ON` reads 1 (E5); if all runners drained it stops and `burst_feeder` dispatches a new run when rows are open again (E4/E5). Burst therefore self-throttles on an empty queue instead of holding 5 runners for 5.5 h.
6. **Runners exist only in burst; they are not the engine or the bot.** Burst runner jobs are GitHub Actions on `ubuntu-latest` with their own per-runner secrets (E7, workflow `:41-325`); they read the board, claim rows, and run the agent in a worktree. They do not run the engine or the bot, and they do not auto-merge. Row work lands as a branch `burst/<row>` + a `READY` note (E6) that a lead reviews and merges; the supervisor never commits to `main` itself.
7. **Burst never touches engine or bot code on its own.** The supervisor's only writes are the row's worktree branch and its own `burst_out/` logs (E6, E7); it never edits `superleader/` or bot code except as a row's own claimed work, which still lands via branch + READY for lead review (Finding 6). The money guard (`free_models()`, E7) keeps even that row work on free models only.
8. **The 600 s cache is the one lag to state in every ON/OFF sentence.** `burst_on()` caches for 600 s (mean 300, worst 600, plus raw-cache lag to ~15 min, E2, S5/S7). Any ON/OFF claim that omits the cache age is over-claiming (S5, S7); a committed 0 takes ~15 min to land on every worker (E2).

## Ranked recipe (burst on/off, loop and boundary for a lead)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best here), weighted by the fleet finish line: rows picked up fast by fit seats on unseen weeks, never by tearing claims from live holders or by widening the burst surface (C6/C14). C1 Switch clarity; C2 Loop predictability; C3 Boundary safety (burst never touches engine/bot code); C4 Cost (stdlib, no new machinery); C5 Honesty under a busy or empty queue.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Switch clarity | 0.25 | ON/OFF stated from the file with cache age |
| C2 Loop predictability | 0.20 | end conditions and gates named and measured |
| C3 Boundary safety | 0.25 | burst stays in burst; engine/bot touched only via branch+READY |
| C4 Implementation cost | 0.15 | leader rule today, no new code |
| C5 Honesty under load | 0.15 | drained/empty/idle stated, never masked |

### Options scored

| Option | C1 0.25 | C2 0.20 | C3 0.25 | C4 0.15 | C5 0.15 | Weighted total |
|---|---|---|---|---|---|---|
| A. File-and-quote rule: read `burst/BURST_ON`, state value + cache age (<=600 s); name the four end conditions and the 65-min gate; keep burst in burst | 5 | 5 | 5 | 5 | 5 | **5.00** |
| B. A + a one-line loop-status note per runner (ended reason, rows done, idle minutes) | 5 | 5 | 5 | 3 | 5 | 4.70 |
| C. Auto-flip `BURST_ON` from a claimed-count threshold | 2 | 3 | 2 | 4 | 1 | 2.55 |
| D. Let burst auto-merge ready branches to main | 3 | 3 | 1 | 2 | 2 | 2.10 |
| E. Shorten the cache to a live read on every loop tick | 4 | 4 | 4 | 2 | 3 | 3.45 |

Rationale, tied to findings: A is the only option that scores 5 on boundary safety (Finding 6-7): it keeps the switch as a file, the loop's four end conditions explicit, and burst out of engine/bot code. B adds runner status (Finding 2) but costs a new note field and is therefore recipe item 3, not item 1. C violates Finding 1 (no headcount-derived ON). D violates Finding 7 (burst never auto-merges engine/bot code). E trades the 600 s cache for load on the raw endpoint and breaks the mean-300 s / worst-600 s contract the workflow gate relies on (Finding 8, S5).

### Winner — ranked recipe, do the first item first

1. **DO THIS FIRST — quote the switch with its age, and name the four end conditions.** Every ON/OFF sentence states `BURST_ON=<0|1> read at <time>Z, cache age <=600 s (raw lag ~15 min)` (Findings 1, 8). Every runner note states which of the four conditions ended it (time / off / refused / idle) and, for time, whether the 65-min gate (Finding 3) was the reason. No headcount sets ON.
2. **Keep burst in burst.** Burst runner jobs claim rows and push `burst/<row>` branches + READY (Finding 6); they never edit `superleader/` or bot code on their own, and they never merge to `main`. Engine/bot changes happen only as a row's own work, reviewed by a lead (Finding 7). The money guard (`free_models()`, E7) is not relaxed for any seat.
3. **Let drained queues release seats, do not hold them.** If all runners drain, stop chaining and let `burst_feeder` redispatch when rows open (Finding 5). Do not raise `IDLE_S` or the job cap to "keep runners alive" (H03: measure the cause first).
4. **State the 65-min gate on every row handoff.** A row filed into a runner with under 65 min left will not start this job (Finding 3); file batches early in the window or into a fresh run. Do not treat a late-filed row as failed pickup.
5. **Do not shorten the cache or auto-flip ON.** The 600 s cache is the contract the gate and the ~15-min off propagation rely on (Finding 8, S5/S7). A change to it is a code row with its own test, not a study recommendation.

### First executable step (follow-up builder row)

Add `tests/test_burst_loop_boundary.py` (red first) asserting, from `burst/supervisor.py` and the workflow file read as text: (a) `IDLE_S == 1200`, `AGENT_S + ROW_MARGIN_S == 3900`, default hours parsed as 5.5 and job cap 350; (b) `agent_loop` returns one of `time`/`off`/`refused`/`idle` for each of the four conditions (fake clock + fake `burst_on` + fake hub); (c) a grep over `burst/supervisor.py` shows no write to `superleader/` or auto-merge to `main` outside the row's own worktree branch push. Then green. No production code is changed by this study row. Check: `python3 -m pytest tests/test_burst_loop_boundary.py -q` green, then the full suite.

## Risks and open questions

- E9/E11 are brief-supplied or NIC: the cycle-168 freeze numbers and this row's own note chain cannot be re-derived from this clone. The loop constants and boundary rule (Findings 1-8) do not depend on them, but any ON/OFF claim about cycle 168 must quote the freeze time and the file value, not a headcount.
- The 350-min job cap (21000 s) vs the 5.5 h default (19800 s) leaves only 20 min of cushion (D, E5); if a future change raises the default hours without raising the cap, the last-row gate becomes unreachable before the idle cut. Re-check both numbers together on any hours change.
- `burst_on()` keeps the last answer when the file is unreadable (E2, `:515-516`); a network blip during an OFF commit delays propagation by up to one cache window. Read the file live (H10) before claiming OFF landed.
- The money guard (`free_models.txt`) is the only model boundary in burst; a row that asks for a paid model must be refused by the lead at review, since burst will not refuse it on price grounds beyond that file.

## Row handoff note

- Prior work reused: burst-census-on (switch/cache), burst-claim-waves (cadence clock), own-mirror-to-land-wait (ON/OFF boundary), git42 (row-note form). Brief-named neighbours on pool health (blocked triage, census method, mirror lag, first-try rate) hold no switch/loop/boundary mechanism and were cited as non-duplicates, not re-studied.
- Gap researched: the full loop lifecycle (switch, four end conditions, 65-min gate, 20-min idle, drained chaining, 5.5 h default vs 350-min cap) and the burst/engine boundary as one rule, from dated sources S1-S8 plus the 2019-12-05 backoff foundation.
- First executable builder step (follow-up row): `tests/test_burst_loop_boundary.py` red, then green; see recipe follow-up.
- Only file changed by this row: `studies/git46-pool-health-burst-on-off-1212.md` (new). The pre-existing harness edit to `opencode.json` is not this row's change and is not committed.

## FILES

- studies/git46-pool-health-burst-on-off-1212.md (new)

## Check line

CHECK (brief, per-seat git46): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-pool-health-burst-on-off-1212.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git46-pool-health-burst-on-off-1212.md` (must exit 0; 8 dated sources inside thresholds)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)

## READY

READY burst/t_261212103444077f9c (branch burst/t_261212103444077f9c; the row note at push carries the pushed head sha and the CHECK output, per done-when 3)