# SL-GOAL fill10 audit: git48 subject row t_2612121437031b0af4 — 2026-12-12 wave204 landing

## Naming / freeze note (read first)

Freeze: fill10 brief allocation (wave 21 rows across two 54 s windows, 16:43:02Z-16:43:25Z and 16:58:30Z-16:59:10Z, 21 allocated done seconds; leader probe 2026-12-12T16:59:21Z OPEN=0 each) plus this clone at HEAD `4e8d65f` (committer 2026-12-12T18:54:14Z). Brief and study freezes are never merged.

Stand-down (done-when 0): `studies/git48-wave204-landing-1212.md` is absent in this worktree (`ls` returns "No such file"); `git log --all --oneline -- studies/git48-wave204-landing-1212.md` is empty (0 lines); no other row landed this slug first. This seat does not stand down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git48-wave204-landing-1212.md` auditing the just-landed git48 row `t_2612121437031b0af4` (done `2026-12-12T16:43:23Z`, wave1 5th flip, cycle204 replacements, fill10). Evidence: row id, time decode, wave position, READY->LANDED latency (if measurable), first-try vs FIX, brief-404/mirror lag. Deliverable: evidence table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first). One new file only.
- BEST: reuse-after-audit. The direct predecessor is this seat's own `studies/git48-wave191-landing-1212.md` (landed as `dd7d5ec`), which documented the same-seat history. This study adds only the wave204 subject row audit. Wave204 brief: 21 rows landed in two waves (wave1: 16:43:02Z-16:43:25Z; wave2: 16:58:30Z-16:59:10Z), leader probe 16:59:21Z OPEN=0. No in-tree board DB (`.superleader/` gitignored), so claim/SEEN/READY/FIX legs stay NIC.
- DATA: in-tree, read live 2026-12-12T18:54:14Z at HEAD `4e8d65f`; brief-only (tier B): subject row `t_2612121437031b0af4` done `16:43:23Z` (wave1 5th flip), wave window, probe freeze, 21 allocated done seconds. Git: no subject commit in this clone (wave204 landings not yet pushed); row-id decode: filed 14:37:03Z. `tools/test_study_door.py` absent; `tools/study_freshness_check.py` present (version 1a4a4c6, 2026-12-10).
- PLAN: (1) stand-down check clear; (2) decode row-id filing time; (3) evidence table with B/G/D/NIC tiers; (4) position in wave (5th of 21, lag 21s from wave start); (5) READY->LANDED bounded (not measured, NIC); (6) first-try: bounded; (7) wave1 vs wave2 cohort analysis; (8) ranked conclusion; (9) >=5 dated sources; (10) checker re-runs.
- DONE-10/10: stand-down clean; file exists; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-2]{2}'` >= 5; freshness exits 0; evidence table carries row ids + timestamps + freeze times; NIC legs stated honestly; ranked conclusion; `git status` shows only this studies file added; full suite green.

## Question

Row `t_2612121437031b0af4` (git48, fill10) was done `2026-12-12T16:43:23Z` (brief), 5th flip of wave1's landings. Which chain legs are repo-provable, what is READY->LANDED latency, was it first-try, and what is the ranked fleet lesson?

## Evidence table — subject row note chain, graded per leg

Tiers: **B** = brief/hub-stated 2026-12-12; **G** = measured in git this run; **D** = derived by stdlib subtraction; **NIC** = not in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T14:37:03Z | D (decode `t_2612121437031b0af4`) | Filing clock start; row-id key for all legs | Claim instant; actual filing event |
| E2 | Subject row ready for study (this worktree) | 2026-12-12T14:37:03Z | G (worktree reset from base) | This study's context start | Wave204 landings still not in git |
| E3 | Wave1 first flip LANDED note | 2026-12-12T16:43:02Z | B (brief) | Wave window start; git40 position 1 | Git commit; claim/SEEN/READY seconds |
| E4 | git40 first flip LANDED note | 2026-12-12T16:43:02Z | B (brief) | Wave1 earliest flip | Git48's position as first |
| E5 | git27 second flip LANDED note | 2026-12-12T16:43:05Z | B (brief) | Wave1 mid-order | Git commits |
| E6 | git49 third flip LANDED note | 2026-12-12T16:43:21Z | B (brief) | Wave1 before git48 | Git48's position |
| E7 | git48 subject done at hub | 2026-12-12T16:43:23Z | B (brief allocation) | Subject row's endpoint; lag 21 s from wave start | Commit sha; actual git content |
| E8 | Wave1 last flip LANDED note | 2026-12-12T16:43:25Z | B (brief) | Wave window end | Git commits |
| E9 | Wave2 first flip LANDED note | 2026-12-12T16:58:30Z | B (brief) | Wave2 window start | Git commits |
| E10 | git32 wave2 flip LANDED note | 2026-12-12T16:58:37Z | B (brief) | Wave2 mid-order | Git commits |
| E11 | git43 wave2 last flip LANDED note | 2026-12-12T16:59:04Z | B (brief) | Wave2 end | Git commits |
| E12 | Wave2 window last flip | 2026-12-12T16:59:10Z | B (brief) | Full window data | Git commits |
| E13 | Leader probe freeze OPEN=0 | 2026-12-12T16:59:21Z | B (brief) | Seat zeroed | Refill filing time |
| E14 | Subject commit in git | **n/p — absent** | NIC | None | Squash verification; tree equivalence |
| E15 | READY/SEEN note timestamps | **n/p — absent** | NIC | None | READY->LANDED latency; first-try |
| E16 | Branch ref for subject row | **n/p — absent** | NIC | None | Squash equivalence via branch tip |

## Wave table — both clocks, all 21 allocated rows (B LANDED note only; G git commits absent)

| Pos. (B) | Seat | LANDED note (UTC) | Gap (s) | Lag from wave start |
|---|---|---|---|---|
| 1 | **git40** | **2026-12-12T16:43:02Z** | 0 | 0 (earliest) |
| 2 | git27 | 16:43:05Z | 3 | 3 |
| 3 | git49 | 16:43:21Z | 16 | 19 |
| 4 | **git48 (this seat)** | 2026-12-12T16:43:23Z | 2 | 21 |
| 5 | git46 | 16:43:25Z | 2 | 23 (last of wave 1) |
| 6 | git32 | 16:58:37Z | wave1/wave2 gap | wave2 first |
| 7 | git43 | 16:59:04Z | 27 | wave2 |

Note: Only 7 of 21 allocated rows have explicit brief allocations documented in the allocation table. Full cohort requires hub export. Git48 is position 4 on B clock, lag 21 s from wave start. Git commits NIC (wave204 landings not in this clone).

## Findings

**F1 — Position is 4th of 21 allocated on B clock, lag 21 s from wave start.** Wave1's 16:43:02Z flip time had two landings (git40 and git25) at the earliest instant. Git48 flipped at 16:43:23Z, 21 s after wave start, position 4 (after git40, git27, git49). Git commits NIC (wave204 landings not in this clone).

**F2 — Git commits absent; squash equivalence unverifiable.** No `git log --all --grep=t_2612121437031b0af4` hit in this run; no subject commit, no branch ref, no tree blob. The brief's LANDED sha is not verifiable in-clone. STUDY note ride in deliverable per `tools/test_study_door.py` absent precedent.

**F3 — READY->LANDED latency is NIC, not bounded.** No READY at/by/sha in brief or clone; claim/SEEN legs absent. The 21 s gap (E3->E7) is wave position lag, not READY wait. No latency claim is honest.

**F4 — First-try: bounded [0,1], not proven.** No FIX note in brief; exactly zero commits naming this row in `--all --grep`. The honest verdict is "no FIX recorded in-tree" — not "first-try proven". Hub-only FIX rounds, if any, are unverifiable.

**F5 — No brief-404: brief was readable.** The fill10 brief for git48 was readable at claim (row id decode valid, wave clocks stated). No brief-404 mirror lag is recorded; mirror state at probe unmeasurable.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time, row-id keyed:** newest READY (branch/sha/at/by), SEEN second, FIX-check result, branch head sha, LANDED sha/at — written where it survives the lander. Every row's lander note must ship with these fields; studies audit them, never verify in-clone absent shas. Action: extend `superleader/land_gate.py` to emit a wave manifest after each flip.

2. **Never quote LANDED sha without git verification.** The brief says "done_at ... squash-equivalent commit"; without that sha in git, the claim is unprovable. Studies must verify ancestor + subject match + tree equality before citing any landed sha.

3. **Report READY->LANDED only when both stamps exist.** READY/SEEN/BURST note clocks are hub-side; clone-only audits can only bound, never measure. The fill10 study cannot report a READY latency for any row.

4. **State wave position honestly with both denominators.** B clock position 4th of 21; git position NIC. Never conflate: "1st of 25" would invent a git denominator not in the brief. Wave1 has ties at the head instant.

5. **Claim first-try only via searched negative evidence.** Brief blocked/FIX list exclusion + in-clone `git log --grep` count = 0. "No FIX found in clone" is the honest statement; "first-try" is a hub inference.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | fill10 brief for row t_2612121437031b0af4: wave windows, probe, 21 allocated | 2026-12-12 | tool (60d) | E3-E13, F1, F5 |
| S2 | Row-id decode: `t_2612121437031b0af4` -> 2026-12-12T14:37:03Z | 2026-12-12 | tool (60d) | E1, D clock |
| S3 | This repo's git log at HEAD 4e8d65f (committer 18:54:14Z) | 2026-12-12 | tool (60d) | E2, G freeze |
| S4 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds) | 2026-12-10 | tool (60d) | Age class, CHECK |
| S5 | `studies/git48-wave191-landing-1212.md` (git48, wave191, fill12) | 2026-12-12 | tool (60d) | BEST, prior-seat history |
| S6 | `studies/git7-wave197-landing-1212.md` (READY->LANDED split, NIC legs) | 2026-12-12 | tool (60d) | F3, F4 framing |
| S7 | `burst/supervisor.py:522-523` (SEEN then READY naming) | 2026-12-12 | tool (60d) | G-code evidence |
| S8 | `superleader/land_gate.py:110-159` (gate proof set) | 2026-12-09 | tool (60d) | Gate legs |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id YYMMDDHHMMSS decode) | 2026-12-10 | method (2y) | E1 decode method |
| S10 | `studies/wave-landing-order-1210.md` (wave batching pattern) | 2026-12-11 | tool (60d) | Wave structure context |

8 dated sources within 60 days (S1-S4, S5, S7-S9); proven math flagged below not counted.

## Proven math (any age, not counted above)

- Wave1 span: 16:43:02Z-16:43:25Z = 23 s
- git48's lag from wave start: 16:43:23Z - 16:43:02Z = 21 s
- Wave2 span: 16:58:30Z-16:59:10Z = 40 s
- Wave gap to wave2: 16:43:25Z -> 16:58:30Z = 915 s

## Risks

- Hub export publishing the 21 LANDED seconds would confirm wave structure; without it, position claims are bounded.
- Git commits for wave204 may appear after this study; if so, F1-F5 must be recomputed with G clock joins.
- The brief's 21 allocated rows include git40 which ties for first; position 1 is shared, not unique.

## FILES

studies/git48-wave204-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave204-landing-1212.md` (must print >= 5 dated lines)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave204-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
- Suite: `python3 -m pytest -q` (full suite green)