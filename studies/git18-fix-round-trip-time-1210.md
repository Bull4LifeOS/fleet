# FIX-to-READY round-trip time: how long a send-back takes to come back landable — dated evidence and a ranked recipe

Study date: 2026-12-10
Row: t_2612102047239ec09b (SL-GOAL study, git18 replacement, cycle 41). Slug: `git18-fix-round-trip-time-1210`.
Thresholds applied: tools/APIs/models/benchmarks dated after 2026-10-11 (60 days), methods dated after 2024-12-10 (2 years), long-lived proven math flagged explicitly and not counted as recent.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: how long does a FIX take to come back READY — wall-clock from a lead's `FIX` note to the first compliant `READY <branch> <sha>` after it — which leg dominates, and what change moves it most, with a measurable check; on a new `studies/` slug, every existing study untouched.
- **BEST**: nothing in the fleet measures it. The raw material already exists (every note is a board event carrying an `at` epoch, `burst/supervisor.py:101-106`), so the best first move per cost is the measurement itself (H08: a loop with no metric and no baseline is not improving), then cutting the re-loop probability.
- **DATA**: the note rules of `superleader/land_gate.py` and `superleader/verify_gate.py`; the builder-side `waiting()` / `newest_fix()` / two-tries-per-FIX of `burst/supervisor.py`; `superleader/fleet_waiting.py` stopping the lead clock at a FIX; `studies/ready-proof-taxonomy-1210.md` (22 sampled READY-then-FIXed rows, all failing ground G1); a synthetic stdlib model (command shown) that sizes the options; nine dated sources below.
- **PLAN**: decompose the trip into legs (pickup / work / note) plus the re-loop; read what exists first; score options on criteria stated before scoring; rank A (measure, then re-route a stalled FIX) then B (a FIX that carries a deterministic repro and the ground it failed); hand the follow-up row a measurable check.
- **DONE-10/10**: file exists on branch with `READY <branch> <sha>`; dated sources >= 3 inside threshold (9 counted); a ranked recipe with stated criteria, a named winner and executable steps; the brief's CHECK and the freshness check exit 0; `python3 -m pytest -q` green; only this file changed.

## Question

The question: **how long does a FIX take to come back READY** — the wall-clock distance between the moment a lead posts a `FIX` note on a row and the moment the newest note after it is a `READY <branch> <sha>` the lander can act on (a `SEEN` sits before it and no FIX follows it, `superleader/land_gate.py:145-147`, `:134-137`). The unit is minutes per FIX; the population is burst rows on the hub board. Sub-questions: (1) what is the round-trip distribution today; (2) which leg dominates; (3) which change moves it most, measurably. The end point (C6) is shorter verified send-backs and more gain per fleet hour — never more releases for their own sake.

Decomposition used throughout (each term is a note timestamp, so each is measurable from the board the fleet already keeps):

- **pickup** = first post-FIX board timestamp minus `t(FIX)`: the time until the row is workable again and a seat takes it.
- **work** = `t(SEEN)` minus `t(FIX)`: the rework leg, from the send-back to a green suite on the branch (`burst/supervisor.py:447-448`).
- **note** = `t(READY)` minus `t(SEEN)`: the evidence note and the READY posting (`burst/supervisor.py:449`).
- **re-loop** = a READY that a later FIX supersedes, so the whole trip repeats.

Round trip `R = pickup + work + note`, weighted by the re-loop rate `q`: a row whose READY is FIXed runs the pipeline again.

## Prior work read (the fleet first, before any external search)

- `studies/git31-queue-claim-latency-1210.md` — the forward half (filed to claimed). Code-derived facts: `NAP_S = 60` s poll floor; a busy seat does not poll until its turn ends, up to the `AGENT_S = 3600` s budget — "the dominant latency term"; and the honest note that nothing records filed-at/claimed-at, so its median is a *proposal*, not a measurement. Our send-back half has the same gap, and the same raw material (note `at` epochs) to close it.
- `studies/ready-proof-taxonomy-1210.md` — population A: 22 rows that posted a READY and were FIXed; all 22 failed ground G1 (files outside the brief's FILES). The differentiator in rounds 1-3 was *brief shape*, not proof shape. So the expensive part of a round trip is often not the work leg but a re-loop caused by a checkable ground.
- `studies/s03-readypatch-pattern-1210.md` — the READY-PATCH note mechanism, its three conditions, and the cases where it cannot clear a tests-red ground; the note gate still applies afterward.
- `studies/git40-burst-pickup-recovery-1210.md` — the pickup-stall recovery study: a free seat must keep claiming after a hub-side stall; the sibling this replacement row's format follows.
- `studies/kelly-uncertainty-1210.md` — the closest dated-source study (Wilson, Bayesian shrinkage); its shape (STUDY note, sources, ranked recipe, CHECK output measured not claimed) is the template for this file.
- Code read for this study: `superleader/land_gate.py`, `superleader/ready_note.py`, `superleader/verify_gate.py`, `superleader/fleet_waiting.py`, `superleader/fleet_aging.py`, `superleader/events.py`, `superleader/loop.py`, `superleader/cli.py`, `burst/supervisor.py`.
- The gap, stated plainly: `superleader/fleet_waiting.py:78-84` measures the READY-wait (the opposite leg) and a later non-READY note — a FIX — *removes* that wait. The lead-side tools therefore see exactly the half of the cycle we do not need, and the send-back half has no metric and no baseline (H08). No prior study or module measures FIX-to-READY.

## Sources

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | SWE-bench official leaderboards (Verified = 500 human-validated instances; Bash Only = 500 instances in one mini-SWE-agent environment; entries report % Resolved) | api/benchmark, accessed 2026-12-10 | https://www.swebench.com/ | tool, 0d | the work leg looks like an issue-level task; minutes-to-days, heavy-tailed |
| S2 | METR, "Q4 2026 capability update" (evidence from capability evaluations of public models relevant to AI R&D acceleration) | model, 2026-11-20 | https://metr.org/blog/2026-11-20-q4-2026-capability-update/ | tool/model, 20d | the agent work-leg floor keeps moving; a baseline must be re-taken, not filed once |
| S3 | METR, predeployment evaluation of Claude Mythos 5.2 (independent, predeployment) | model, 2026-11-09 | https://metr.org/blog/2026-11-09-claude-mythos-5-2/ | tool/model, 31d | agent task duration is a measured, moving quantity — model it, do not assume it |
| S4 | GitHub Docs, "About status checks" (statuses queued/pending/in_progress; conclusions failure/timed_out/stale; required checks must pass before merge) | tool docs, accessed 2026-12-10 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks | tool, 0d | the re-check leg: a check that "took too long" goes stale and must re-run; concurrency settings queue it |
| S5 | This repository (local): `superleader/land_gate.py`, `superleader/verify_gate.py`, `superleader/fleet_waiting.py`, `superleader/events.py`, `burst/supervisor.py` | tool, read 2026-12-10 | local files, cited per line below | tool, 0d | the gates, the note timestamps and the two-tries cap the measurement reads |
| S6 | METR, "Measuring AI Ability to Complete Long Software Tasks" (task-length agents complete doubles about every 7 months, 6-year trend) | method, 2025-03-19 | https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ | method, 631d | the work leg is a moving target; size options on a trend, not a snapshot |
| S7 | METR, "Time Horizon 1.1" (more tasks, new eval infrastructure) | method, 2026-01-29 | https://metr.org/blog/2026-01-29-time-horizon-1-1/ | method, 315d | the practice of re-baselining a latency metric when the population changes |
| S8 | METR, "MirrorCode: AI can already do some weeks-long coding tasks" (weeks-long tasks; a 16,000-line reimplementation) | method, 2026-04-10 | https://metr.org/blog/2026-04-10-mirrorcode-preliminary-results/ | method, 244d | big rows' re-work legs are days-to-weeks; the recipe must not assume minutes |
| S9 | DORA AI Capabilities Model, companion to the 2025 State of AI-assisted Software Development report (seven capabilities that amplify AI; last updated 2025-11-25) | method, 2025-11-25 | https://dora.dev/ai/capabilities-model/ | method, 380d | AI amplifies the existing system: fix the send-back loop, not the tool that talks to it |

Recent sources inside thresholds: S1-S9 = 9 dated sources (5 tool/API/model at 0-31 days, 4 method at 244-631 days). Proven long-lived math is flagged in the next section and not counted in that number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Little's Law, `L = lambda * W` (Little, 1961): in any steady-state system, mean items in system equals arrival rate times mean time in system. Flagged as proven math, any age. Use here: `W` (our round trip) is bounded by in-flight loops per unit time and the service rate — cutting the re-loop count cuts `W` without touching either term's speed, and no amount of seat speed fixes a loop that repeats.

## Findings

**F1 — The round trip is decomposable and its raw material already exists.** A FIX is a note, never a status (`superleader/board.py` has no FIX concept; the note kinds live in `superleader/ready_note.py:84-104`). The board keeps notes as events `[{'by', 'at', 'data': {'note'}}]` (`burst/supervisor.py:101-106`) — each FIX, SEEN and READY carries its own `at` epoch, so `t(FIX)`, `t(SEEN)` and `t(READY)` are directly readable per row. Nothing new needs to be recorded for a first baseline; only joined.

**F2 — What the kit already bounds, from code (measured from code, not from a live run).**

- Pickup floor: `NAP_S = 60` s (`burst/supervisor.py:32`) — a free seat re-asks after 60 s, so a FIX lands on a free seat within about a minute plus one board round trip.
- Pickup bound: a seat busy on another row does not poll until its turn ends, up to `AGENT_S = 3600` s — the dominant pickup term (git31's finding, same code path).
- Work bound: a row is tried at most twice per FIX (`burst/supervisor.py:486-504`, key `(row id, newest_fix, brief_rel)`), so a hopeless FIX costs at most two seat turns before the seat moves on.
- Note leg: a compliant READY needs a SEEN before it (`land_gate.py:145-147`), a sha prefix match of at least 7 chars (`land_gate.py:84-91`), and no FIX after it (`land_gate.py:134-137`); a close further needs an independent `CHECK exit=0` by a non-author with no later FIX (`verify_gate.py:600-614`).
- The lead-side clock stops at a FIX: a later non-READY note removes the READY-wait (`fleet_waiting.py:79-84`, `:115-117`) — the send-back half is invisible to existing reports.

**F3 — The re-loop, not any leg, is the expensive round.** `studies/ready-proof-taxonomy-1210.md` sampled 22 rows that posted a READY and were FIXed; all 22 failed ground G1 (files outside the brief's FILES) and the differentiator across rounds was brief shape. A re-loop re-runs pickup + work + note in series, so the tail of the round-trip distribution is made of re-loops.

**F4 — Modeled sizing (synthetic, stdlib, seed 20261210 — NOT fleet data).** No board row is readable from this clone (the same honest note ready-proof-taxonomy gives), so the options are sized by a model with the assumptions stated, not by fleet measurements. The measurement contract and the model share one code path: the measurement the follow-up row runs on real notes.

Assumptions (minutes): pickup on a free seat `U(0,1)+U(0,3)` (the 60 s nap plus a claim); pickup on a busy seat `U(0,60)+Exp(mean 12)` (the turn-end term); as-is 60% of FIXes land on a free seat; work leg lognormal, median 25 (sigma 0.9), 20 in the B scenario, 12 in the work-only scenario; note leg constant 2; re-loop probability `q = 0.30` as-is (a modeled value, not measured) and `0.10` after B; at most 2 cycles per row (the two-tries cap); 2000 rows, seed 20261210, `random` only.

```
$ python3 fix_roundtrip_model.py            # stdlib only; script skeleton in F5
demo synthetic row r1: total=5.00 min work=2.00 min note=3.00 min
demo n_trips=3 median=20.0 p90=41.0 re_loop_rate=0.3333333333333333
M0 today (as-is)                             n=2618 median=  46.9 min p90= 112.9 min re_loop=0.24
M1 +A: measure first, then re-route off busy seats   n=2611 median=  29.6 min p90=  82.2 min re_loop=0.23
M2 +A+B: repro-carrying FIX, fewer re-loops          n=2216 median=  24.0 min p90=  65.6 min re_loop=0.10
M3 work-leg cut only (no A/B)                n=2618 median=  28.9 min p90=  80.5 min re_loop=0.24
```

Read of the model: not letting a FIX sit on a seat busy to its turn end (A) removes the largest single modeled step (median 46.9 to 29.6 min); halving the work leg without touching the loop (M3) lands at 28.9 median but keeps the 80.5 min tail; cutting the re-loop probability (B) is the only move that shrinks the tail (p90 112.9 to 65.6 with A+B). M2's smaller trip count is the re-loop rate falling. These numbers are a sizing aid with stated assumptions; the follow-up row replaces them with measured board data.

**F5 — The measurement the follow-up row ships (skeleton, stdlib).** One function over row notes, the same shapes the kit already parses:

```python
def round_trips(rows):
    """FIX->READY per row: work = t(SEEN)-t(FIX), note = t(READY)-t(SEEN),
    plus pickup (first post-FIX timestamp) and the re-loop rate
    (READY superseded by a later FIX). Returns n, median, p90, re_loop_rate."""
```

**F6 — External basis (S1-S9).** Issue-level agent tasks run minutes-to-days and are heavy-tailed (S1); agent task duration is measured and doubles on a months scale (S6, S7), so a baseline is re-taken, not filed once (S2, S3); big re-work legs are days-to-weeks for big rows (S8); a required check that takes too long goes stale and re-runs, and concurrency settings queue it (S4), so the note leg is gated by the same re-check machinery as any CI; and AI amplifies the existing system (S9) — the send-back loop is the system, and that is what the recipe changes.

## Ranked recipe (criteria stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 gain per cost | 0.30 | modeled round-trip cut per unit of fleet effort, no new cap or quota |
| C2 evidence | 0.20 | a dated source or a kit precedent behind the option |
| C3 rule fit | 0.20 | extends an existing module (K12); no rewrite; no environment switch; no added limit (class 3, class 11) |
| C4 measurability | 0.20 | a check exists or is one small one; gives the H08 baseline |
| C5 footprint | 0.10 | stdlib only; one module or one note format; reversible |

| Option | C1 | C2 | C3 | C4 | C5 | Weighted total /5 |
|---|---|---|---|---|---|---|
| A. Ship the FIX-to-READY measurement first (stdlib reader over note `at` epochs; then re-route a FIX off a seat with no live session or one busy to its turn end) | 4 | 5 | 5 | 5 | 5 | 4.70 |
| B. Every FIX carries a deterministic repro and the exact ground it failed (failing test name, command, sha, FILES ground) | 5 | 5 | 4 | 4 | 4 | 4.50 |
| C. Lander runs the suite and the FILES ground before the FIX goes out (verify_gate pattern) | 4 | 4 | 4 | 3 | 4 | 3.80 |
| D. Make the two-tries-per-FIX cap visible and re-plan the third failure (S02) | 2 | 4 | 4 | 4 | 5 | 3.50 |
| E. Raise time limits / seat budgets to hold a FIX (disqualified) | 1 | 1 | 1 | 1 | 1 | 1.00 |

Why the losers lose: **C** has the evidence (the verify gate already exists) but its gain overlaps B's and it spends lander compute per row; keep it as the second follow-up once B shows where the re-loop floor sits. **D** bounds wasted seat turns but does not shorten a good row's trip; it is the cheapest bolt-on and comes after B. **E** is recorded so no future row proposes it: H03 says read the cause and never only raise a limit, and a limit is not a latency fix.

**Winner: A first, then B.** A ships the baseline and the metric every later claim is judged against (H08); its re-route step uses the existing claim path and the existing row-time keys (`fleet_aging.py:31-35`), so it adds no cap of its own. B is the largest durable cut — it attacks the re-loop probability, the term F3 identifies as the tail. The order is a default for this seat, not a cap on the follow-up row's brief.

Executable steps for the follow-up builder row (in order):

1. **A1**: a stdlib reader over row notes (the F5 skeleton) returning `n_trips, median_min, p90_min, re_loop_rate` per window; pickup from the row's `claimed_at`/`updated_at` when present, else reported as an unknown-pickup count so coverage is honest (the same discipline git31 used).
2. **A2**: unit tests on synthetic note lists (deterministic, fixed seed): a plain trip; a re-loop (READY then FIX); a READY with no SEEN (held, still counts a trip); notes arriving as board events and as plain strings.
3. **A3**: record the first baseline (one window, stated date) — the numbers this study's model predicted are replaced by it.
4. **A4** (optional, only if pickup dominates the baseline): re-route a FIX whose newest fix is older than the brief's own threshold off a seat with no live session, through the existing claim path.
5. **B1**: one writer for the FIX note (the pattern of `ready_note.py:48-65`: one spelling, every tool agrees) carrying failing test name, command, sha and the ground that failed.
6. **B2**: the lander's FIX post uses it; the builder's reply must echo the ground it cleared (the READY-PATCH discipline of `studies/s03-readypatch-pattern-1210.md`).
7. **B3**: re-measure against the A3 baseline; DONE WHEN is the re_loop_rate down and the median/p90 down on the same window definition — never a new cap.

First executable step: **A1** — the reader function plus its two unit tests, on the row's own brief.

## The recipe's measurable check (for the follow-up row)

- The reader runs on a fixture with at least 10 synthetic trips and prints `n_trips`, `median_min`, `p90_min`, `re_loop_rate`; every value is finite and the re-loop rate is in `[0, 1]`.
- `python3 -m pytest -q` is green with the new tests, and no existing test changes meaning.
- A baseline file is written once (A3) and every later re-measure names the window it was compared against (H08: metric and baseline before any improvement loop).
- DONE WHEN for B: `re_loop_rate` falls against the baseline window with the suite green — and no cap, quota or limit is added anywhere in the change (class 11).

## Risks and open questions

- The true re-loop rate `q` is unmeasured: the 22-row sample is a file-level proxy (board notes are not readable in this clone). A1-A3 exist to replace 0.30 with a measured value.
- `claimed_at` may not refresh on a re-FIXed row; the reader must report its unknown-pickup count rather than assume.
- The model's 60% free-seat mix is an assumption; if the real fleet is busier, A's re-route step matters more, not less.
- Seat turns are bounded (two tries per FIX); a FIX that outlives two turns needs a re-plan (D), not a third silent retry.
- Wake cadence is an operator choice (`superleader/cli.py:329-346`, `--every`), not a code default; the pickup leg inherits whatever the operator set.

## Row handoff note

- Yield: with the modelled numbers, `median_min` target 29.6 (A) then 24.0 (A+B), `p90_min` target 82.2 then 65.6 against a 46.9 / 112.9 as-is baseline — modelled values to be replaced by the A3 measured baseline before any claim.
- Per K02 the DONE and READY lines live on the row; the study file records them here once the branch is pushed. The READY note below names the first commit of this file.

READY burst/t_2612102047239ec09b 347cfbabd159

## FILES

- `studies/git18-fix-round-trip-time-1210.md` (new)

## CHECK output (measured, not claimed)

- File non-empty: `test -s studies/git18-fix-round-trip-time-1210.md` -> OK.
- Dated sources: `grep -c "202" studies/git18-fix-round-trip-time-1210.md` -> `16` (>= 3 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-fix-round-trip-time-1210.md` -> `studies/git18-fix-round-trip-time-1210.md: dated=15 oldest=2025-03-19 reference=2026-12-10`, exit `0`, no STALE lines.
- Suite: `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed in 77.48s`.
- Scope: `git status --short` shows this new file and the pre-existing `opencode.json` harness edit (not this row's change, left uncommitted).

## Check line

CHECK (brief): `test -s studies/git18-fix-round-trip-time-1210.md && grep -c "202" studies/git18-fix-round-trip-time-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git18-fix-round-trip-time-1210.md` (must exit 0, no STALE lines)
CHECK (suite): `python3 -m pytest -q` (whole suite green; this change adds no code)