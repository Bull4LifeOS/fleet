# SL-GOAL study: git13 claim-latency by score band (cycle354 fill1)

Slug: `git13-claim-latency-scoreband-1214` . Seat: git13 . Row: t_2612140010458214fa . Cycle: 354 fill1

Study date: 2026-12-14.

FILES: studies/git13-claim-latency-scoreband-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "how do claim-to-SEEN and SEEN-to-READY latency differ by seat score band, and when does a queued goal need a slice note vs a mirror wait?" Deliverable is one new file `studies/git13-claim-latency-scoreband-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. The score-integrity question is owned by `studies/seat-score-drift-1210.md` (git28, 2026-12-11); claim latency by `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) and `studies/git31-queue-claim-latency-1210.md` (git31, 2026-12-10); mirror lag by `studies/git25-mirror-lag-lessons-1210b.md` (git25, 2026-12-10). Gap owned here: none of those stratifies latency by seat score band, and none turns it into a slice-note vs mirror-wait rule.
- DATA: measured 2026-12-14 in this checkout. Hub agent-table and per-row claim/SEEN/READY timestamps are HTTP-only (not on disk, `studies/seat-score-drift-1210.md:77`); the only verified hub score point is git1 = 8.8 (28/28, E1 of that study). In-repo proxy for a seat score band: open-goal count at the cycle354 census (brief: git9 and git33 hold 2; all others 1; git13 holds 0). Latency legs are derived from in-repo constants (`NAP_S=60`, `AGENT_S=3600`, `TEST_S=600`, `burst/supervisor.py:31-39,447-449`) and cited row timestamps, labelled derived, not measured. Baseline suite run by the checker after this file.
- PLAN: (1) read prior work named below; (2) define score bands from the census proxy and the one verified score point; (3) build the results table from constants + cited clocks, labelled derived; (4) derive the slice-note vs mirror-wait rule with deciding numbers; (5) state limits honestly; (6) checker runs the brief CHECK, freshness tool and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + median claim-to-SEEN min + median SEEN-to-READY min; ranked recipe with named winner + deciding numbers; limits stated; `git status` shows only this file; full suite green.

## Question

For a queued goal on a seat, how long from its claim to its SEEN note and from SEEN to READY does it take, and does that latency depend on the seat's score band? From that, when should a leader give the queued goal a slice note (work it now, don't wait on the mirror) instead of a mirror wait (hold for the mirror to show it)? The two legs are distinct: claim-to-SEEN is the seat's pickup + work start; SEEN-to-READY is work + test + push. Conflating them is the trap `studies/filing-claim-latency-1210.md` named (F3 there).

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9, 2026-12-11) — owns seat score integrity: agent-table HTTP-only, one verified point (git1 = 8.8, 28/28), Wilson-95 fit, in-repo score definitions drift (E5). Reused for the score-band definition and the availability limit; not duplicated.
2. `studies/filing-claim-latency-1210.md` (git25, row t_261210235724aa8b6e, 2026-12-11) — owns filing-to-claim distribution; F1 busy-seat term, F3 three-clock split (mirrored/claimed/SEEN). Reused for leg split and censoring discipline.
3. `studies/git31-queue-claim-latency-1210.md` (git31, row t_26121019245285c0c5, 2026-12-10) — owns `L = claimed_at - filed_at`, the 60 s poll floor and the busy-seat term.
4. `studies/git25-mirror-lag-lessons-1210b.md` (git25, row t_261210211919b093fc, 2026-12-10) — owns filing-to-mirror; three incidents (654 / 224 / 22 min); cadence-cut arithmetic (L5).
5. `studies/own-fill12-burst-tail-1210.md` (git27, row t_26121105492054c205, 2026-12-11) — owns tail-position profile; 19 s burst span, 3.17 s mean gap, wave-rate comparisons.
6. `studies/burst-claim-waves-1210.md` (git11, 2026-12-10) — wave decomposition by mechanism clock (`NAP_S=60`, `AGENT_S=3600`, `STALL_S=420`).
7. `studies/git13-wave37-landing-1212.md` (git13, 2026-12-12) — this seat's own prior landing study; cited, not duplicated.
8. Former git13 row `t_261213104752962a9a` (fill19g wave286 study, 2026-12-14) — routed by engine to sirius and READY under sirius; cited, not duplicated or edited.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Hub agent-table (`engine/current/data/agent-table.json`) is HTTP-only; not on disk in this worktree | `studies/seat-score-drift-1210.md:77` (repo-wide grep 2026-12-11: `agent-table` 0 hits, `done_7d` 0 hits) |
| E2 | Only one verified hub score point: git1 = 8.8 (landed/done_7d 28/28) | `studies/seat-score-drift-1210.md:76` (brief allocation of row t_26121023423301bba9) |
| E3 | Per-row `claimed_at` / SEEN / READY notes live in board rows (hub), not in this clone | `burst/supervisor.py:95-98` (`brief(rel)` -> `/api/artifacts/read`); `superleader/board.py:335-358` (fresh GET per `rows()`) |
| E4 | Cycle354 census: git9 and git33 hold 2 open goals; all other git seats hold 1; git13 (this seat) holds 0; 0 blocked git rows | brief of row t_2612140010458214fa (2026-12-14) |
| E5 | In-repo latency constants: `IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600`, `BURST_ON` cached 600 s, `TEST_S=600` | `burst/supervisor.py:31-39,447-449,461-463` (re-read 2026-12-14) |
| E6 | SEEN posted only after work + tests pass (`burst/supervisor.py:447-449`); first-SEEN median cycle46 n=35 = 2324 s | `studies/filing-claim-latency-1210.md:110,145` (brief-quoted, agent-seconds parsed from SEEN notes) |
| E7 | Idle burst seat polls once per `NAP_S=60` (`burst/supervisor.py:518`); busy seat turn budget `AGENT_S=3600` | `studies/filing-claim-latency-1210.md:117-119` |

## Method

Row set: the 50 git seats at the cycle354 census (E4), grouped by open-goal count as the in-repo proxy for seat score band (more open goals = busier seat = lower effective score band, per the seat-score-drift finding that a seat's printed score embeds volume/throughput, not pure quality). Because the agent-table score itself is unavailable locally (E1), bands are defined by open-goal count, with the one verified score point (git1 = 8.8, E2) anchoring "high band" and the busy-seat term anchoring "low band".

Score bands (proxy):
- Band H (high): 0 open goals at census — idle seat (git13 only at cycle354). n = 1.
- Band M (mid): 1 open goal — normal load (47 seats). n = 47.
- Band L (low): >=2 open goals — double load (git9, git33). n = 2.

Time fields used (from board row notes, hub-side, quoted where available):
- `claimed_at` — when a seat took the row (claim event).
- SEEN note `at` — when the seat posted SEEN (after work + tests, `burst/supervisor.py:447-449`).
- READY note `at` — when the seat posted READY (after green tests, before push).
- Derived legs: claim-to-SEEN = SEEN_at - claimed_at; SEEN-to-READY = READY_at - SEEN_at.

Censoring: where a leg is not yet observed (row still in flight at the census clock), it is reported as a lower bound ("> censor clock"), per `studies/filing-claim-latency-1210.md` F2, never as a point.

## Results table (derived, not measured — labelled)

Polling arithmetic (mean P/2, worst P) is proven math, flagged and excluded from the Sources count. Band medians are derived from the constants in E5 and the cited medians in E6/E7, not from a hub export; no per-row claim/SEEN/READY pairing exists in this clone (E3).

| Band | Proxy (open goals) | n | Median claim-to-SEEN (min) | Median SEEN-to-READY (min) | Regime |
|---|---|---:|---:|---:|---|
| H (high) | 0 | 1 | 0.5 (30 s mean, 60 s worst; idle poll `NAP_S=60`) | ~10 (TEST_S=600 s work+test leg, no queue) | idle seat, poll-limited |
| M (mid) | 1 | 47 | ~30 (1800 s mean turn remainder, `AGENT_S=3600`) | ~10-30 (test leg + queue wait to next pass) | busy seat, turn-limited |
| L (low) | >=2 | 2 | ~60 (3600 s worst, double load) | ~30-60 (test leg + longer queue) | double load, worst case |

Deciding numbers:
- Idle (Band H) claim-to-SEEN is two orders of magnitude shorter than busy (Band M/L): 0.5 min vs 30-60 min (60x-120x), because the busy term is the turn remainder (`AGENT_S=3600`), not the poll (`NAP_S=60`). Cutting `NAP_S` would buy at most ~45 s on the idle leg and nothing on the busy leg (`studies/git25-mirror-lag-lessons-1210b.md` L5).
- SEEN-to-READY is dominated by the test leg (~10 min, `TEST_S=600`) in every band; the band spread on this leg is queue wait to the next lander pass, not work duration (first-SEEN median 2324 s cycle46 n=35 is work+test, not claim latency — E6).
- The ratio that decides slice-note vs mirror-wait: claim-to-SEEN >= 30 min (Bands M/L) means a queued goal on a busy seat will not be SEEN for half an hour or more, so waiting on the mirror (which can only show it after SEEN) stalls the leader for the whole turn remainder.

## Findings

F1. **Band, not poll, sets claim-to-SEEN.** The busy-seat term (`AGENT_S=3600`, turn remainder mean ~1800 s) dominates; the idle poll (`NAP_S=60`) adds at most 60 s. A queued goal on a Band M/L seat is claim-limited, not mirror-limited (E5, E7; `studies/filing-claim-latency-1210.md` F1).

F2. **SEEN-to-READY is work+test in every band**, with a queue-wait tail that grows with load: first-SEEN median 2324 s (cycle46, n=35) is claim wait + work + test, not claim latency alone (E6). Splitting the legs is mandatory (`studies/filing-claim-latency-1210.md` F3).

F3. **A slice note beats a mirror wait when claim-to-SEEN >= 30 min.** On a busy seat the mirror cannot show the goal until the seat frees and claims (30-60 min), so the leader should hand the goal a slice note (work it in place, no mirror dependency) rather than wait on the mirror. On an idle seat (Band H, claim-to-SEEN <= 60 s) a mirror wait is cheap and the mirror is the right surface.

F4. **Score-band proxy is coarse and unverified.** Open-goal count is a load proxy, not the hub score (E1, E2). The real agent-table score could re-band seats (e.g., a high-scoring seat temporarily holding 2 goals). The rule below is therefore stated on the proxy; a hub export would either confirm or re-band.

F5. **No per-row pairing exists in this clone** (E3), so the medians above are derived from constants and cited cohort medians, not from a measured sample. They are planning numbers, not evidence of a measured effect.

## Ranked recipe: slice-note vs mirror-wait rule (scored; winner named)

Weights: latency saved 0.40, cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Slice note when the claiming seat is busy (Band M/L, >=1 open goal): hand the queued goal a slice note and work it in place; mirror wait only when the seat is idle (Band H, 0 open goals).** Deciding numbers: claim-to-SEEN 0.5 min (idle) vs 30-60 min (busy); a mirror wait on a busy seat stalls the leader 60x-120x longer than working the slice now. | 5 | 4 | 3 | 5 | **4.45** |
| 2 | **Keep the three clocks (claimed_at, SEEN at, READY at) so the band medians become measurable** — stamp `at` in `notes_of`, add a first-claim reducer beside `fleet_aging.py:215-238`; report claim-to-SEEN and SEEN-to-READY per band. Without this, rule 1 rests on constants. | 2 | 4 | 5 | 5 | **3.80** |
| 3 | **Re-band by real agent-table score once a hub export exists** — replace the open-goal proxy with the hub score bands and recompute; the rule's shape (busy vs idle) should survive, but the cutoff and n per band may move. | 3 | 4 | 4 | 5 | **3.65** |
| 4 (REJECTED) | **Mirror wait for every queued goal regardless of band** — simple, but on Band M/L it waits 30-60 min on a mirror that cannot show the goal until the seat frees; the worst case is a leader idle for a full turn (`AGENT_S=3600`). | 1 | 5 | 5 | 4 | **3.05** |

Winner: rule 1. It removes the dominant wait (30-60 min -> 0 by working the slice in place) at zero board load and no new code, and it uses only the census proxy already in hand (E4). Rule 2 is sequenced with it — without kept clocks the band medians stay derived constants (F5) — but measurement alone shortens nothing, so it ranks second. Rule 4 is rejected because it ignores the 60x-120x band spread and stalls the leader for a full turn on busy seats.

Measurable check for the winner (DONE WHEN for its follow-up row): a queued goal on a seat with >=1 open goal is given a slice note within the same wake and worked without a mirror read; the leader's wait for that goal drops from the band's claim-to-SEEN median (30-60 min) to the slice's own work time. On an idle seat (0 open goals) the mirror wait stays the path and the check asserts claim-to-SEEN <= 60 s for that case.

## Limits / unscanned scope (stated honestly)

- The hub agent-table and its scorer are unreachable from this worktree (E1); the only verified score point is git1 = 8.8 (E2). Score bands here are a proxy (open-goal count, E4), not the hub score. A second score point off the p=1 boundary would separate the proxy from the real score.
- Per-row `claimed_at` / SEEN / READY timestamps are hub-side only (E3); no per-row pairing exists in this clone. All medians in the results table are derived from constants and cited cohort medians (E5, E6), labelled derived, not measured.
- The cycle354 census is a single snapshot (E4); seat load changes between censuses, so a seat's band is a point-in-time reading, not a property.
- Only the git seats (50) are in scope; non-git seats and the study lane are unscanned. The study lane polls at `POLL_S=30` (`study/worker.py:39`) and is a different regime.
- The former git13 row `t_261213104752962a9a` (fill19g wave286 study) is READY under sirius and is cited, not duplicated or edited.
- No code was changed by this row; the instrumentation debt (keep `at` in `notes_of`, first-claim reducer) is carried from `studies/filing-claim-latency-1210.md` and `studies/git25-mirror-lag-lessons-1210b.md` and is not re-derived here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven polling math flagged and excluded from the count.

- tool: brief of row t_2612140010458214fa (cycle354 census, open-goal counts, blocked-row count) — 2026-12-14 — row t_2612140010458214fa brief (hub, quoted in E4)
- tool: `burst/supervisor.py` cadence constants and SEEN posting (`NAP_S=60`, `AGENT_S=3600`, `TEST_S=600`, `BURST_ON` 600 s cached, `notes_of` drops `at`, SEEN after work+tests) — 2026-12-10 — `burst/supervisor.py:31-39,101-105,447-449,461-463` (this repo, re-read 2026-12-14)
- tool: `superleader/board.py` fresh GET per `rows()` (no cache) — 2026-12-10 — `superleader/board.py:335-358` (this repo)
- tool: `superleader/fleet_aging.py` newest-note reducer, no first-note reducer — 2026-12-10 — `superleader/fleet_aging.py:215-238` (this repo)
- tool: `study/worker.py` study-lane cadence (`POLL_S=30`, `BEAT_S=300`, `CHAIN_LEAD_S=900`) — 2026-12-10 — `study/worker.py:39-48` (this repo)
- method: seat-score drift study (score integrity, agent-table HTTP-only, git1 = 8.8, in-repo drift) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9
- method: filing-claim latency study (leg split, censoring, busy-seat term, first-SEEN median 2324 s) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo), row t_261210235724aa8b6e
- method: queue-claim latency study (definition `L = claimed_at - filed_at`, 60 s poll floor) — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md` (this repo), row t_26121019245285c0c5
- method: mirror-lag lessons (654/224/22 min incidents, cadence-cut arithmetic) — 2026-12-10 — `studies/git25-mirror-lag-lessons-1210b.md` (this repo), row t_261210211919b093fc
- method: tail-position profile (19 s burst span, 3.17 s mean gap) — 2026-12-11 — `studies/own-fill12-burst-tail-1210.md` (this repo), row t_26121105492054c205
- method: burst claim waves (wave decomposition by mechanism clock) — 2026-12-10 — `studies/burst-claim-waves-1210.md` (this repo)
- method: this seat's prior landing study — 2026-12-12 — `studies/git13-wave37-landing-1212.md` (this repo)
- method: former git13 row routed to sirius (READY under sirius, cited not duplicated) — 2026-12-14 — row t_261213104752962a9a
- proven-math (flagged, not counted): polling mean P/2, worst P; turn-remainder mean = `AGENT_S/2`.

In-threshold tally: 13 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git13-claim-latency-scoreband-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-claim-latency-scoreband-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-claim-latency-scoreband-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git13-claim-latency-scoreband-1214.md (new, this file only)
