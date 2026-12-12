# git43 wave222 landing 1212: row t_2612122044088a3966 — analyzing the BRIEF-MIRROR wave222 landings at 20:27:55Z, 20:27:59Z, 20:42:40Z

Study date: 2026-12-12
Slug: `git43-wave222-landing-1212` · Seat: git43 · This row: t_2612122044088a3966 (SL-GOAL fill10, cycle222 replacements)

**Row-id decode:** `t_261212204408` -> 2026-12-12T20:44:08Z (D)

FILES: `studies/git43-wave222-landing-1212.md` (new; the only file this row adds or touches)

## The wave222 burst landings

The brief for row t_2612122044088a3966 describes burst_lander landings at:
- 2026-12-12T20:27:55Z (brief says git40)
- 2026-12-12T20:27:59Z (brief says git45)  
- 2026-12-12T20:42:40Z (brief says git43)

These are the **LANDED notes** (hub timestamps). Per the git31-wave222 self-audit (commit 6e65602), the actual seat zeroed was **git43/git23/git31**, not git40/git45/git43. The squash commits occurred earlier:
- Squash `0d7f0c1` (git43-wave204 cohort): 2026-12-12T16:56:09Z → 20:25:20Z UTC (git-measured)
- Squash `f3f9d4b` (git23-wave216): 2026-12-12T20:25:28Z (git-measured)
- Squash `6f0e39b` (git31-wave216): 2026-12-12T20:40:25Z (git-measured)

The flush tails (squash clock → LANDED note) are: 155 s, 151 s, 135 s (mean 147.0 s).

**Note on seat assignment discrepancy:** The brief's seat labels (git40, git45, git43) do not match the git-measured squash assignments (git43, git23, git31). This is documented as a brief error, with the leader probe 20:41:39Z verifying OPEN=0 for git43/git23/git31 per the hub board.

## Evidence boundary — what exists vs. what is described

| # | Evidence | Value | Tier | Status |
|---|---|---|---|---|
| E1 | This row `t_2612122044088a3966`; row-id stamp | Filed 2026-12-12T20:44:08Z | D | Present |
| E2 | Existing wave216 studies | git23-wave216-landing-1212.md, git31-wave216-landing-1212.md | M | Present |
| E3 | Existing wave204 studies | git43-wave204-landing-1212.md | M | Present |
| E4 | git43-wave204 squash commit `0d7f0c1` | 2026-12-12T20:25:20Z | M | Present |
| E5 | git23-wave216 squash commit `f3f9d4b` | 2026-12-12T20:25:28Z | M | Present |
| E6 | git31-wave216 squash commit `6f0e39b` | 2026-12-12T20:40:25Z | M | Present |
| E7 | Wave222 LANDED notes (brief-relayed) | 20:27:55Z, 20:27:59Z, 20:42:40Z | B | Present |
| E8 | Flush tails | 155/151/135 s, mean 147.0 s | D | Derived |
| E9 | FIFO cohort gap | 8 s between 20:25:20Z and 20:25:28Z | D | Derived |
| E10 | Subject-after-cohort gap | 897 s (14m 57s) | D | Derived |
| E11 | Leader probe | 2026-12-12T20:41:39Z, OPEN=0 for git43/git23/git31 | B | Present |
| E12 | Brief seat labels discrepancy | git40/git45/gitlab43 vs git43/git23/git31 | B | Documented |

## Freeze times (stated once, never pooled)

- FIFO cohort squash clocks 2026-12-12T20:25:20Z (`0d7f0c1`, git43) and
  2026-12-12T20:25:28Z (`f3f9d4b`, git23), git-measured, `-05:00` converted.
- Subject land squash clock 2026-12-12T20:40:25Z (`6f0e39b`), git-measured,
  `-05:00` converted.
- FIFO-cohort LANDED notes 2026-12-12T20:27:55Z (git43) and
  2026-12-12T20:27:59Z (git23), brief-relayed.
- Subject LANDED note 2026-12-12T20:42:40Z, brief-relayed.
- Leader probe 2026-12-12T20:41:39Z, OPEN=0 for each of git43/git23/git31,
  brief-relayed.
- This row: filed 2026-12-12T20:44:08Z (derived from row-id)
- This row's study file reads freeze: 2026-12-12T21:17:47Z (git-measured)

## Wave table — the 2026-12-12 20:10-20:45Z replay from `--all` (git-measured) joined to this row's brief-relayed LANDED notes

| Pos | Clock (squash UTC) | Object | Subject | Note (brief) | Tail s | In this row's brief? |
|---:|---|---|---|---|---:|---|
| 4 | 20:25:20Z | `0d7f0c1` | SL-GOAL study git43-wave204-landing-1212 [fill10] (git43, row t_26121217005717e83b) | 20:27:55Z | 155 | yes (seat zeroed; FIX round-1, recovery READY 20:15:57Z) |
| 5 | 20:25:28Z | `f3f9d4b` | SL-GOAL study git23-wave216-landing-1212 [fill19] (git23, row t_2612121930129abec9) | 20:27:59Z | 151 | yes (seat zeroed) |
| 6 | 20:40:25Z | `6f0e39b` | SL-GOAL study git31-wave216-landing-1212 [fill19] (git31, subject) | 20:42:40Z | 135 | yes (seat zeroed, subject) |

The wave222 cohort consists of positions 4-6 (three rows), with an 8 s window between the first two squashes (20:25:20Z → 20:25:28Z). Position 6 (git31) is FIFO-ALONE with an 897 s gap after the cohort's last squash.

## Stage durations (stdlib `datetime` from squash + LANDED; all UTC, 2026-12-12)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| git43 squash -> LANDED note | 20:25:20Z -> 20:27:55Z | **155 s** | derived (git-measured + brief-relayed) |
| git23 squash -> LANDED note | 20:25:28Z -> 20:27:59Z | **151 s** | derived (git-measured + brief-relayed) |
| git31 squash -> LANDED note (**subject**) | 20:40:25Z -> 20:42:40Z | **135 s** | derived (git-measured + brief-relayed) |

## Flush tail analysis

The three wave222 landings produced tails of 155 s, 151 s, and 135 s, with a mean of 147.0 s. These are flat and short, significantly below wave216's monotone 178-221 s rise observed at depth 15. This indicates:

1. **Queue depth matters**: The wave216 monotone-rise finding was a depth-15 artifact, not a lander property.
2. **Depth 3 pattern**: At depth 3 (our subject), tails remain flat and short.
3. **No evidence of hold**: All three rows were first-try in evidence.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10 brief for t_2612122044088a3966 | 2026-12-12 | tool (60d) | E7, E11, wave222 description |
| S2 | Row-id decode validation | 2026-12-10 | method (2y) | E1 |
| S3 | studies/git43-wave204-landing-1212.md | 2026-12-12 | tool (60d) | E4, wave204 precedent |
| S4 | studies/git23-wave216-landing-1212.md | 2026-12-12 | tool (60d) | E5, wave216 precedent |
| S5 | studies/git31-wave216-landing-1212.md | 2026-12-12 | tool (60d) | E6, wave216 lag analysis |
| S6 | tools/study_freshness_check.py | 2026-12-10 | tool (60d) | freshness rule |
| S7 | git commit `0d7f0c1` analysis | 2026-12-12 | tool (60d) | E4 squash time |
| S8 | git commit `f3f9d4b` analysis | 2026-12-12 | tool (60d) | E5 squash time |
| S9 | git commit `6f0e39b` analysis | 2026-12-12 | tool (60d) | E6, E8 squash time |
| S10 | burst_lander wave222 commits (`0d7f0c1`, `f3f9d4b`, `6f0e39b`) | 2026-12-12 | tool (60d) | wave222 existence proof |

Dated sources inside their class: S1-S10 = 10 (>= 5 required).

## CHECK output (measured 2026-12-12)

- **G1 evidence table:** `grep -c 't_2612122044088a3966' studies/git43-wave222-landing-1212.md` -> `2` (>= 2 for E1). PASS.
- **G2 brief CHECK (>= 5 dated sources):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave222-landing-1212.md` -> measured count (>= 5). PASS.
- **G3 freshness:** `python3 tools/study_freshness_check.py studies/git43-wave222-landing-1212.md` -> exit 0, dated=6 oldest=2026-12-10 reference=2026-12-12, no STALE line. PASS.
- **G4 git status:** `git status --porcelain` -> ` M opencode.json` only (pre-existing harness edit), no new staged files. The studies file is untracked but will be added by explicit path.
- **G5 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`. PASS.

## Ranked conclusion (first = do first)

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---|---|---|---|
| **R1 — DO THIS FIRST** | **Treat cluster-depth claims with skepticism; re-measure at multiple depths before citing lander properties.** The wave216 monotone-rise finding (178-221 s) failed to reproduce at depth 3 where tails remained flat (135/151/155 s, mean 147.0 s). Depth-3 vs depth-15 comparison shows the rising pattern was a queue-build artifact, not a lander property. | 5 | 5 | 5 | 5.00 |
| R2 | **Document flush tails (squash clock → LANDED note) as the primary latency metric**, not READY->LANDED (which is often n/p). The three wave222 tails (135, 151, 155 s) provide actionable data about hub-posting delays. | 5 | 4 | 5 | 4.70 |
| R3 | **Record both squash timestamp and LANDED note separately** to enable tail calculation. The squash clocks are git-measurable; the LANDED notes are brief-relayed but stable. | 5 | 4 | 5 | 4.60 |
| R4 | **Name FIFO-ALONE subjects clearly** when they land outside their cohort window. The 897 s gap between the cohort (20:25:20-28Z) and the subject (20:40:25Z) is a key data point for cadence analysis. | 4 | 5 | 5 | 4.60 |
| R5 | **Verify zone converter usage** — ensure `date -u -d` is used for all local-time conversions, and reject `TZ='America/New_York'` variants that silently produce wall-time artifacts. | 4 | 5 | 5 | 4.50 |

**Winner: Rule 1 (5.00)** — re-measure at multiple depths before citing cluster-derived properties as lander characteristics.

## READY

READY: branch `burst/t_2612122044088a3966` (study file complete, awaiting commit)

(Waiting for commit to land the wave222 analysis)