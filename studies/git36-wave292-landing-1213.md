# git36 wave292 landing 1213: audited row t_2612131131394b1534 done 11:57:54Z — SL-PLAN round 46 areas A B, commit 3362051 at 11:55:45Z, commit->flip 129 s in a 2-commit pass (base f2d599c, 11:55:43-11:55:45Z), READY->LANDED bracket (129, 1575] s, first-try bounded negative, no code or test landed

Study date: 2026-12-13

Slug: `git36-wave292-landing-1213` · Seat: git36 · This row: `t_261213121049a8cc01` (SL-GOAL fill19k audit; filed 2026-12-13T12:10:49Z by row-id decode) · Subject row: `t_2612131131394b1534` (SL-PLAN round 46 areas A B; filed 2026-12-13T11:31:39Z by row-id decode; hub done 2026-12-13T11:57:54Z per this row's brief) · Landed commit in clone: `3362051d32376e43098620045bd7827f59872d7f` (git-measured this run; parent `f2d599c`, the git45 round-46 squash; 1 file +25/-0; blob `e14254d4ec7613e29f6ddfc23c5ba17306680159`; ancestor of HEAD `8504377` and of `origin/main`).

FILES: studies/git36-wave292-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git36-wave292-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git36-wave292-landing-1213.md` -> 0 lines;
`git log --all --oneline -- 'studies/*wave292*'` -> 0 lines (no seat has landed any wave292 slug in this clone yet).
No row landed this slug first, so this file is written. The subject payload
`docs/next_rows/A-c12-door-price-before-first-call.md` (landed in `3362051`, later consumed by the feed commit `8504377`) is the file the audited row landed, not a collision on this slug. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at
`studies/git23-wave286-landing-1213.md:21-26` and `studies/git21-wave290-landing-1213.md:17-18`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git36-wave292-landing-1213.md` auditing seat git36's just-landed row `t_2612131131394b1534` (done 11:57:54Z, one of two seats zeroed by the 11:57:43-11:57:54Z landing sweep; brief dones 11:57:43Z and 11:57:54Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), the freeze-times block, blob-equality proof, bracket-not-point when READY is unquoted, sweep-position pricing and scored ranked lessons come from the same-seat predecessors `studies/git23-wave286-landing-1213.md` (landed `447e74c`) and `studies/git21-wave290-landing-1213.md` (landed `0949480`), plus the two-clock split measured at `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11: commit->LANDED lags [202 s, 473 s], median 263 s, n=11). What is new measured this cycle: (1) the subject is an SL-PLAN row rather than a fill row, so its deliverable is a plan document (`docs/next_rows/A-c12-door-price-before-first-call.md`, +25 lines) and no SEEN pytest line exists for it — the whole pre-artefact chain is NIC at per-row seconds, exactly as in the fill19d 24-seat wave; (2) the landing sweep is the smallest measured on this seat's scale: only two commits in the pass window (11:55:43Z and 11:55:45Z) and two flips (11:57:43Z and 11:57:54Z), both in FIFO squash order, with squash->flip lags 120 s and 129 s — the lag grew 9 s on a 2 s commit gap, the opposite of a constant offset; (3) the row filed 24 min 6 s before its commit (11:31:39Z -> 11:55:45Z), so READY->LANDED is bounded (129, 1575] s rather than a point; (4) no burst ref for the row survives in this clone and only one commit names the row id, so the READY sha is unrecoverable here and first-try is a bounded negative at row level.

- **DATA:** Measured 2026-12-13/14 in this worktree at freeze HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z = 2026-12-14T04:09:01Z; `date -u` 2026-12-14T04:34:17Z at first measurement). Git (tier M): subject landed commit `3362051` (committer 2026-12-13T11:55:45Z, author B4L Fleet, parent `f2d599c` the git45 round-46 squash at 11:55:43Z, 1 file +25/-0, blob `e14254d4`); exactly one commit in `--all` names the subject row id; no `burst/t_2612131131394b1534` ref survives in this clone (228 refs total, none matching); `git merge-base --is-ancestor 3362051 HEAD` and `... origin/main` exit 0; blob `e14254d4` is the file's blob at `3362051` and the same content was consumed by feed commit `8504377` (deleted). Brief relays (tier B): subject done 11:57:54Z; sibling git45 done 11:57:43Z; steady state 19 BURST-404 mirror-pending, 24 todo backlog, site AGENT-PULSE re-offered 20 former claimed, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git; open total not quoted per seat. Row-id decode (tier D): subject filed 2026-12-13T11:31:39Z (`t_2612131131394b1534`), this study row filed 2026-12-13T12:10:49Z (`t_261213121049a8cc01`). Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds are not quoted for this row or this wave (NIC, ordering only, per the fill19d 24-seat precedent where the same relay shape held). Intervals derived with stdlib `datetime`.

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob, ancestor checks, single-commit negative, ref negative); (3) price the two-row pass: two windows (commit 11:55:43Z-11:55:45Z, flip 11:57:43Z-11:57:54Z), per-row lags, order match; (4) decode the row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git36's subject row `t_2612131131394b1534` — the SL-PLAN round 46 areas A B row whose deliverable was the plan `docs/next_rows/A-c12-door-price-before-first-call.md` — was flipped done on the hub at 2026-12-13T11:57:54Z, one of two seats zeroed by the 11:57:43-11:57:54Z landing sweep. What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed plan is stable on the landed line (squash `3362051`, ancestor of HEAD and of `origin/main`, blob `e14254d4`, 1 file +25/-0). READY->LANDED is **not a point value for this row**: no per-row claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN or READY seconds are relayed for this wave, the row is an SL-PLAN row with no pytest line, and no burst ref or READY sha survives in this clone, so real READY is bounded by filing below and the squash above — READY->LANDED is **(129, 1575]** s. First-try is the same bounded negative at row level (one commit names the row id, no FIX in the chain) and the plan landed with no post-READY FIX. The lander landed 2 squashes in one pass: commits 2 s apart (11:55:43Z-11:55:45Z), flips 11 s apart (11:57:43Z-11:57:54Z) in the same push order, squash->flip lags 120 s and 129 s — the lag grew with commit position, so even a two-row pass shows push-order-dominated lag rather than a fixed offset.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:31:39Z (D, row-id decode `t_2612131131394b1534`; self-consistent with the commit message on `3362051`)
- Claim / BURST-404: no seconds quoted for this row or this wave (NIC); ordering only — the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7). Brief-relayed steady state at this burst run: 19 BURST-404 mirror-pending, 24 todo backlog, site AGENT-PULSE re-offered 20 former claimed, 0 blocked git, 2 landings since 11:51Z (cycle291 BASE) (B)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (NIC, same relay shape as the fill19d 24-seat wave)
- SEEN pytest line: none — the subject is an SL-PLAN row whose deliverable is a plan document (`docs/next_rows/A-c12-door-price-before-first-call.md`, +25 lines); no pytest is run for it (NIC at row level, M-negative in this clone: the commit touches no test or code path)
- READY at/by/sha: branch implied `burst/t_2612131131394b1534` by seat identity (B), **no READY second or sha relayed for this row in this wave**; no burst ref for the row in this clone; `git log --all --grep=t_2612131131394b1534` = 1 commit (the squash); real READY bounded [11:31:39Z, 11:55:45Z)
- Landed squash commit `3362051`: 2026-12-13T11:55:45Z (M; committer clock -05:00); parent `f2d599c` (git45 round-46 squash) at 11:55:43Z
- Subject hub LANDED note / `done_at`: 2026-12-13T11:57:54Z (B)
- Wave (this cycle's landing pass, git-measured on main): `f2d599c` (git45, subject `t_2612131131404a2c91`) 11:55:43Z -> subject `3362051` (hub done 11:57:54Z) 11:55:45Z; hub flips for the two subjects 11:57:43Z and 11:57:54Z in the same relative order (B); commit span 2 s, flip span 11 s; quiet gap before the pass: previous commit wave `06:40:47Z-06:41:17Z` (11:40:47Z-11:41:17Z) -> `f2d599c` 11:55:43Z = 866 s
- Leader work after the sweep: feed commit `8504377` "Feed: 2 planned briefs filed as board rows, 0 dropped" 2026-12-13T23:09:01Z (M, == HEAD this freeze); it consumed both plan files (`A-c12-door-price-before-first-call.md` and `G-c14-held-count-card.md`)
- This study row filed: 2026-12-13T12:10:49Z (D, row-id decode `t_261213121049a8cc01`)
- This worktree freeze HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main` this freeze); wall freeze by `date -u` 2026-12-14T04:34:17Z

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = payload interior.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:31:39Z | D | The row existed by this instant (self-consistent with the commit message on `3362051`) | When git36 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row or this wave; burst-run steady state 19 BURST-404 mirror-pending (B) | B/NIC | Ordering only (chain form named in the common audit spec); the fleet-wide BURST-404 pressure at this burst run | Claim instant; whether this row was itself among the 19; any per-row claim second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` (`burst/supervisor.py:102-106`) drops `at`, the standing reason (S7); the site AGENT-PULSE re-offer of 20 former claimed is an aggregate, not a per-row stamp |
| E4 | SEEN pytest line | none — SL-PLAN row, plan document only; no pytest run for it (NIC; M-negative: commit `3362051` touches no test or code path, 1 file +25/-0) | M + NIC | The deliverable is documentation, so no SEEN pytest leg exists for this row at any tier; the lander still landed it as a READY row | Any check output for the plan; whether a plan-level lint ran (not quoted) |
| E5 | READY at/by/sha | branch implied `burst/t_2612131131394b1534` by seat identity (B); **no READY second or sha relayed for this row in this wave**; no burst ref for the row in this clone; `git log --all --grep=t_2612131131394b1534` = 1 commit (the squash); real READY bounded [11:31:39Z, 11:55:45Z) | M + B + NIC | A checked READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | Any READY second, sha or artefact bytes — hence no READY->done point for the subject; builder-tip equivalence is NIC |
| E6 | Landed squash commit `3362051` | 2026-12-13T11:55:45Z; parent `f2d599c` (git45 round-46 squash, 11:55:43Z); 1 file +25/-0; blob `e14254d4` == the file's blob at `3362051`; ancestor of HEAD `8504377` and of `origin/main` | M | The content `origin/main` carried for `docs/next_rows/A-c12-door-price-before-first-call.md` at landing; `git log --all -- <path>` = `3362051` then `8504377` (deletion) | The hub READY/LANDED notes' text; any builder-side commit before the squash |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T11:57:54Z | B | Flip instant; squash->flip 129 s (derived M+B); READY->LANDED is (129, 1575] s under the honest bound (real READY in [11:31:39Z, 11:55:45Z)) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_2612131131394b1534` = exactly 1 commit; no FIX in the brief chain; the plan landed as a single +25 file with no post-READY FIX recorded | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:113-116, 132-135` holding on a post-READY FIX) | Builder-level first-try: the unrecoverable READY sha (E5) means a builder-side FIX round before the squash cannot be excluded; the hole persists on this seat |
| E9 | Sweep position (this pass) | 2 squashes in 2 s (11:55:43Z-11:55:45Z) + 2 hub flips 11 s apart (11:57:43Z-11:57:54Z) in the same relative order; per-row squash->flip 120 s (git45) and 129 s (git36); flip gaps 11 s; quiet gap 866 s after the 11:40:47Z-11:41:17Z commit wave | M + B | One lander pass recorded 2 rows: push order == flip order; the per-row lag grew 9 s on a 2 s commit gap, so lag is push-order dominated even at n=2 (compare the 24-row wave's strictly decreasing 326->181 s and the 4-row wave's near-constant 133-134 s on a 6 s commit span) | The SL-PLAN flip instants are relayed at second precision here, so no NIC gap for the flips; whether the lander's flip stamp started at 11:57:43Z for a reason other than FIFO; any per-row speed ranking |
| E10 | Zero->refill | two seats zeroed by the sweep (git36, git45) (B); git36 flip 11:57:54Z -> this study row filed 12:10:49Z (775 s, D); leader feed commit `8504377` 23:09:01Z (M) consumed both plan files | B + M + D | Seat zeroed; the zero->refill filing half is 775 s on this seat; the leader's consumption of the plan happened 11 h 11 min after the flip, on the same main line | Leader intent; which open-row total the two replacements reach (brief target: open >= 50, every seat >= 1, B) |
| E11 | Brief-vs-git counting | brief intent: "2 landings since 11:51 (cycle291 BASE)" and steady state 19 BURST-404 mirror-pending / 24 todo backlog / 0 blocked git; git measures 2 commits in the 11:55:43Z-11:55:45Z window and 2 flips at 11:57:43Z-11:57:54Z | M + B | The relayed summary counts landings since 11:51Z while git shows the only commits in the 11:47Z-11:56Z gap are these two at 11:55Z; the two sweeps are consistent (no commit is missing, none is extra) | Whether the "2 landings since 11:51Z" includes rows landed from the 11:40Z commit wave whose flips may have landed later; that count is not reconcilable from this clone |
| E12 | First-try / FIX (cross-row, this seat's own history) | this seat's prior audited rows `studies/git23-wave286-landing-1213.md` (landed `447e74c`) and `studies/git21-wave290-landing-1213.md` (landed `0949480`) both landed green first-try suites; this row lands no suite (SL-PLAN) | M + P | The seat's fill rows have been first-try; this SL-PLAN row cannot be tested by a suite, so its first-try claim is a bounded negative on FIX rounds only | Whether the plan's downstream builder row (the reworded cost-routing rule) will pass on first try — that is the next row's evidence, not this one's |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed squash | 11:31:39Z -> 11:55:45Z | **1446** |
| filed -> LANDED | 11:31:39Z -> 11:57:54Z | **1575** |
| landed squash -> LANDED | 11:55:45Z -> 11:57:54Z | **129** |
| git45 landed squash -> its LANDED | 11:55:43Z -> 11:57:43Z | **120** |
| READY->LANDED (honest bound) | real READY in [11:31:39Z, 11:55:45Z) -> 11:57:54Z | **(129, 1575]** |
| LANDED -> this study row filed | 11:57:54Z -> 12:10:49Z | **775** |
| LANDED -> leader feed consumed the plan | 11:57:54Z -> 23:09:01Z | **40267** |
| quiet gap before the pass | 11:41:17Z -> 11:55:43Z | **866** |

## Ranked conclusion (first = do first)

1. **Land SL-PLAN rows through the same READY->squash->flip path as fill rows, but do not expect a SEEN pytest leg for them** — an SL-PLAN row's deliverable is a plan document, so the SEEN pytest line is legitimately absent; the lander must not treat its absence as a missing check or a stuck row, and any audit of such a row must grade E4 as NIC-by-design rather than as a defect. Evidence: E4, E6, E12.
2. **Treat a missing READY sha as a bounded negative, not a failure, and keep quoting the bracket** — when no burst ref survives and only one commit names the row id, the READY instant is bracketed by filing below and squash above; quote (squash->LANDED, filing->LANDED] and never a point. Evidence: E5, E7, E11; precedent `studies/git21-wave290-landing-1213.md` (seventh consecutive unmeasurable cycle on that seat).
3. **Read the lander's lag as push-order dominated even at n=2** — the two-row pass shows squash->flip lags 120 s and 129 s on commits 2 s apart, so the lag grew with position; a constant 226 s offset is a property of a *single* pass shape (24 rows, 86 s commit span), not of the lander. Do not assume a fixed squash->done offset across passes of different sizes. Evidence: E9; compare `studies/git42-wave279b-landing-1213.md` (24/24 constant 226 s) and `studies/git21-wave290-landing-1213.md` (18 squashes, strictly decreasing 326->181 s).
4. **Keep the zero->refill filing half under 13 min when only two seats are zeroed** — 775 s here (585 s and 415 s on the fill waves for the same seat), so the refill half scales with how many seats the sweep zeroed; with two seats it is dominated by a single seat's claim time, not by queue depth. Evidence: E10; compare `studies/git21-wave290-landing-1213.md` (415 s, 16 seats) and `studies/git23-wave286-landing-1213.md`.
5. **A plan row that lands still counts toward the lander's pass accounting** — the two SL-PLAN rows at 11:55Z are the only commits in the 11:47Z-11:56Z window and both flipped in the 11:57Z sweep; they are not special-cased by the lander, and an audit must include them in sweep-position and pass-size numbers rather than drop them as "not code". Evidence: E6, E9, E11.
6. **Do not conflate the three clocks on a plan row** — filing (D, 11:31:39Z), squash (M, 11:55:45Z), and hub done (B, 11:57:54Z) are three different stamps from three different sources; the feed's later consumption (M, 23:09:01Z) is a fourth. A study that pools them misstates READY->LANDED. Evidence: freeze-times block above; `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19k brief allocation: git36 subject `t_2612131131394b1534` done 11:57:54Z (SL-PLAN round 46 areas A B); git45 sibling `t_2612131131404a2c91` done 11:57:43Z; steady state 19 BURST-404 mirror-pending, 24 todo backlog, site AGENT-PULSE re-offered 20 former claimed, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git | 2026-12-13 | data (0d) | E1, E2, E3, E7, E9, E10, E11 |
| S2 | Landed commit `3362051d32376e43098620045bd7827f59872d7f` and its parent `f2d599c10b5395322790cc00d34b03afbba805be`; `git show`/`rev-parse`/`merge-base`/`for-each-ref`/`log --all --grep` this run at freeze HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, E11 |
| S3 | Subject payload `docs/next_rows/A-c12-door-price-before-first-call.md` as landed in `3362051` (+25 lines, the SL-PLAN round 46 areas A B brief) and its consumption by feed commit `8504377` | 2026-12-13 | tool (0d) | E4, E6, E10, E12 |
| S4 | Sibling study `studies/git45`-wave292 (not yet landed at this freeze) is out of scope; instead the same-seat prior cuts `studies/git23-wave286-landing-1213.md` (landed `447e74c`, 2026-12-13) and `studies/git21-wave290-landing-1213.md` (landed `0949480`, 2026-12-13) — bracket-not-point discipline, tier discipline, sweep-position pricing | 2026-12-13 | tool (0d) | E5, E7, E8, E9, lessons 1-3 |
| S5 | `tests/test_own_ready_to_land_wait_1210.py:278-283` — the two-clock rule and the 2026-12-11 commit->LANDED lags [202 s, 473 s], median 263 s, n=11 | 2026-12-11 | tool (2d) | E7, E9, lesson 3 |
| S6 | `burst/supervisor.py:537-540` (SEEN then READY machine writers), `:102-106` (`notes_of` drops the event `at`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2, E3, E5 |
| S7 | `superleader/land_gate.py:113-116,132-135` (a post-READY FIX holds the row); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E8, lesson 1 |
| S8 | `superleader/landing_apply.py:664-665` (`_record_landed` writes the local queue file, not the hub) and `superleader/landing_events.py:128-130`; last commits 2026-12-10 and 2026-12-09 | 2026-12-10 | tool (3d) | E7, E11, lesson 6 |
| S9 | `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser); last commits 2026-12-09 and 2026-12-08 | 2026-12-09 | tool (4d) | lesson 6 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10 |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, line 30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound, sweep-order and distribution arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08, the `ready_note.py` last-change date quoted in S9); S12 is proven math, named and excluded per the brief.

## FILES

studies/git36-wave292-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave292-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave292-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612131131394b1534 --oneline` (1 line: `3362051` on main/HEAD); `git rev-parse 3362051:docs/next_rows/A-c12-door-price-before-first-call.md` (blob `e14254d4`); `git merge-base --is-ancestor 3362051 HEAD` and `... origin/main` (exit 0); `git for-each-ref | grep 2612131131394b1534` (0 refs); `git log --all --oneline -- studies/git36-wave292-landing-1213.md` (0 lines before this write); `git status --short` (one untracked `studies/` path plus the pre-existing harness `opencode.json`)

## CHECK output (measured, not claimed; freeze `date -u` see above, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave292-landing-1213.md
30

$ python3 tools/study_freshness_check.py studies/git36-wave292-landing-1213.md
studies/git36-wave292-landing-1213.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0 (no STALE line)

$ git log --all --grep=t_2612131131394b1534 --oneline
3362051 SL-PLAN round 46 (areas A B): plan the next 20 rows (burst agent git36, row t_2612131131394b1534)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 3362051:docs/next_rows/A-c12-door-price-before-first-call.md
e14254d4ec7613e29f6ddfc23c5ba17306680159
# PASS-EQUIV: landed blob is the plan (F1)

$ git merge-base --is-ancestor 3362051 HEAD && echo ancestor-of-HEAD
ancestor-of-HEAD
# exit 0

$ git merge-base --is-ancestor 3362051 origin/main && echo ancestor-of-origin-main
ancestor-of-origin-main
# exit 0
```
