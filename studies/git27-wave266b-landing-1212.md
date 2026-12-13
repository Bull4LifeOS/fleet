# git27 wave266b landing 1212: subject row t_261213054426370cc0 done 2026-12-13T06:16:01Z — READY->done is a bracket 250-1895 s (no SEEN+READY second relayed for git27 in this brief; the only relayed second in the cohort, git21's 05:57:42Z, validates at 1091 s), commit->done point leg 250 s, position 15 of 17 allocated (16 of 18 in the parent segment, git12 ride-along), commit span 41 s / done span 90 s / dwell 162 s, and 16 of 17 seats relay no READY second at all — invalid predecessor seconds (wave263: 16 of 22) replaced by omission, not yet by validated points

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git27-wave266b-landing-1212` · Seat: git27 · This row: `t_2612130622348be315` (SL-GOAL study git27-wave266b-landing-1212 [fill17], filed 2026-12-13T06:22:34Z by row-id decode) · Subject row: `t_261213054426370cc0` (SL-GOAL study git27-wave263-landing-1212 [fill22c], filed 2026-12-13T05:44:26Z by row-id decode; hub done 2026-12-13T06:16:01Z per this row's fill17 brief) · Landed commit in clone: `f97f4b48b4eca21682780fc757529902bc8be65a` (git-measured, parent `d9b4414` = git13 wave263 commit, ancestor of HEAD at this freeze, blob equal to HEAD's blob for its one file) · No READY sha relayed for git27 in this brief, and the sha embedded in the payload (`studies/git27-wave263-landing-1212.md:192`, `b22017c0…`) does not resolve in this clone (E5, F5)

FILES: studies/git27-wave266b-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git27-wave266b-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> no such file; the brief CHECK `grep -cE` on the absent file is therefore the red run, exit 2), and no `wave266b` file of any seat was present in `studies/` (`glob studies/*wave266b*` -> 0 files; whole-tree grep `wave266b` -> 0 matches before this file). The fill17 brief allocates this slug to seat git27 alone, one distinct slug per seat for all seventeen seats. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern the wave263 predecessor cut followed (`studies/git27-wave263-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git27-wave266b-landing-1212.md` answering one question: seat git27's just-landed row `t_261213054426370cc0` (the wave263 study, [fill22c]) flipped done at 2026-12-13T06:16:01Z inside the burst_lander sweep (done_at 06:14:37Z-06:16:07Z) that zeroed the seventeen seats below (leader probes 06:16:59Z + 06:19:38Z identical zero-set: OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and does the cohort relay validate this wave? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tiered-evidence, bracket-grading, tail+dwell+flush and stand-down form come from this seat's subject payload `studies/git27-wave263-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) wave263's fault was 16 of 22 relayed seconds predating filing (invalid); wave266b's brief relays a second for exactly 1 of 17 seats (git21, validating) and none for the other 16 — omission replaces invalidity, and the denominators must not be pooled as one "clean" cohort; (b) git27 therefore has no READY point at all this wave (bracket 250-1895 s), where wave263 at least had 6 validating seats to bound the leg; (c) the 17 allocated commits sit in an 18-commit parent segment with one ride-along (git12), so allocated position (15/17) and segment position (16/18) differ and both must be named.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `7b204c9`, wall freeze `date -u` 2026-12-13 (this run). Subject landed commit `f97f4b4` resolves, is an ancestor of HEAD, parent `d9b4414` (git13 wave263 commit), 1 file, 196 insertions, blob equal to HEAD's blob (`12358395…`). Exactly one commit in `--all` names the subject row. All seventeen allocated rows replayed the same way (one commit each, 1 file each, all ancestors of HEAD, blob == HEAD blob); allocated commit order == done order 17/17 (0 inversions). Commit span 41 s (06:11:14Z-06:11:55Z), done span 90 s (06:14:37Z-06:16:07Z), dwell (last allocated commit -> first done) 162 s, lags 203-252 s. Filled->commit legs for the 16 fill22c seats run 1595-1664 s (git27 1645 s, the median); git21 (fill1l, filed 05:26:30Z) runs 2715 s and is the only seat whose full chain relays (BURST-404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`, which does not resolve in this clone). The payload's embedded `b22017c0…` likewise fails resolution (measured).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the sixteen cohort commits (resolve, ancestor, parent segment, diff, blob equality, single-commit negative for FIX); (3) decode each filing from its row id, validate the one relayed SEEN+READY second (git21) against filed/commit/done, and compute filed->commit, commit->done, tail/dwell/flush with stdlib `datetime`, grading git27's READY latency as a bracket (no relay) and git21's as a point, never pooling absent with invalid; (4) audit the subject payload's own READY stanza against the clone; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded a bracket for git27 and a point only for git21; first-try stated as a bounded negative; cohort table complete 17/17 with ride-along segment bound; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git27's subject row `t_261213054426370cc0` — the fill22c study that audited landing wave263 (`studies/git27-wave263-landing-1212.md`, 196 lines) — was flipped done on the hub at 2026-12-13T06:16:01Z, 15th of the seventeen allocated seats in both commit and done order. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and does the cohort's relay validate — one wave after wave263 measured 16 of 22 relayed seconds invalid and wave266 (fill20c) measured 2 of 18 relayed seconds failing validation?

Answer: READY->done for git27 is a bracket, 250-1895 s, because this row's fill17 brief relays no SEEN+READY second for git27 (nor for any fill22c seat; only git21 relays one). The one point leg is landed-commit->done: 250 s (06:11:51Z -> 06:16:01Z). The cohort relay did not regress further into invalidity — it thinned to a single validating relay (git21: filed 05:26:30Z < BURST-404 05:27:32Z < mirror 05:31:29Z < READY 05:57:42Z < commit 06:11:45Z < done 06:15:53Z, READY->done 1091 s as a point) — but a cohort of one point and sixteen brackets cannot carry a READY median. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:26Z (D, row-id decode `t_261213054426370cc0`)
- SEEN+READY relayed for git27: none in this brief (NIC — the sole relayed second in the cohort is git21's 2026-12-13T05:57:42Z, B)
- Landed commit `f97f4b4`: 2026-12-13T06:11:51Z (M, committer 2026-12-13T01:11:51-05:00)
- Wave266b flip window (seventeen allocated seats): 2026-12-13T06:14:37Z-06:16:07Z (B, seventeen quoted `done_at` seconds; subject 06:16:01Z)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set (B, this row's fill17 brief)
- This study row filed: 2026-12-13T06:22:34Z (D, row-id decode `t_2612130622348be315`), 176 s after the second probe
- This worktree HEAD: `7b204c9` (committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z), freeze by `date -u` 2026-12-13 (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:26Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the anchor for the bracket (E5) | When git27 claimed it |
| E2 | Claim / BURST-404 origin | n/p for git27 | NIC | — | The claim second; this brief relays no claim/BURST-404 second for any fill22c seat (the only BURST-404 leg relayed is git21's 05:27:32Z, E3). Hub note instants are dropped in-tree by design (`burst/supervisor.py:102-106`) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p for git27; git21 exception: BURST-404 2026-12-13T05:27:32Z -> mirror 2026-12-13T05:31:29Z (237 s), filed 05:26:30Z so 62 s filed->BURST-404 | B (git21) + D | The mirror leg is measurable where relayed: git21's chain validates end to end (filed < BURST-404 < mirror < READY < commit < done, F1) | git27's mirror leg, or that any fill22c seat waited on a mirror; the payload's own stand-down says its brief was readable (`studies/git27-wave263-landing-1212.md:8-10`, A) |
| E4 | SEEN note (pytest line) | form only; no second relayed for git27 | M (code form) | SEEN is machine-posted immediately before READY on green with the pytest tail (`burst/supervisor.py:537`), so a relayed fused SEEN+READY second would have the code's normal shape | The SEEN second, pytest tail text or duration for this row (NIC; hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) | at: n/p in this brief for git27; by: git27 (seat, commit subject); sha: n/p in this brief (hub form would be `READY <branch> <sha12>`, `burst/supervisor.py:538`, `superleader/ready_note.py:49-65`). The payload's embedded sha `b22017c0d02aac66af87adcd3b6bc0247dbfef2b` (`studies/git27-wave263-landing-1212.md:192`) does not resolve in this clone (`git cat-file -t` fails, measured) | B (absence) + D (decode) + M (code form, sha absence) | READY->done is a bracket [250, 1895] s (commit->done point to filed->done point), not a point: unlike wave263, no wrong second was relayed under this row id — no second was relayed at all | The subject's true READY second or the sha it named; the payload sha is a string in a blob, not the landed commit (F5) |
| E6 | Landed commit = pushed tip content | `f97f4b48b4eca21682780fc757529902bc8be65a`, committer 2026-12-13T06:11:51Z, parent `d9b4414` (git13 wave263 commit), 1 file, 196 insertions, ancestor of HEAD, blob == HEAD blob (`12358395b19349dd3164f63ab257d04b09e7fdc3`, measured equal this run) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes for `studies/git27-wave263-landing-1212.md`); position input for E8 | The push second; the builder's pre-squash bytes or commit split |
| E7 | Cohort relay completeness (17 seats) | 1 SEEN+READY second relayed (git21 05:57:42Z sha `ed529710291c` — validates temporally, sha does not resolve, measured); 16 seats relay none (the 16 fill22c allocations carry `done_at` only); 0 relayed seconds predate filing this wave, against wave263's 16 invalid of 22 (`studies/git27-wave263-landing-1212.md:96,106`) and wave266's 2 failures of 18 relayed (`studies/git41-wave266-landing-1212.md:191-200`) | B (relay) + D (decode) + M (commit, sha absence) | The fault changed form: invalid-predecessor-seconds (wave263) and mixed-validity (wave266) gave way to omission (16/17 absent). Absent is honest where invalid was false, but it still leaves 16 seats bracket-only | Which generator step stopped relaying seconds; whether omission is a relay choice or a brief-form change — no generator commit is named in the brief (NIC) |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T06:16:01Z | B (brief) | Flip instant; commit->flip = 250 s (the bracket's lower bound); position 15 of 17 allocated, 16 of 18 segment | The sha the LANDED note quotes (brief quotes none for git27; the only in-clone candidate carrying the file is `f97f4b4`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213054426370cc0` -> 1 line); brief relays no FIX for git27; payload's own CHECK legs record a green suite (`studies/git27-wave263-landing-1212.md:185-187`) | M (bounded negative) + A (legs) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Zero->recover context | probes 06:16:59Z + 06:19:38Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 06:22:34Z (D), 176 s after probe 2, 387 s after the last flip (06:16:07Z) | B + D | Replacement-driven refill: the study row was filed 176 s after the second probe | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E6, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 05:44:26Z -> 06:11:51Z | **1645 s = 27m25s** (86.8% of row life; the 16-fill22c median exactly) | D (E1 + E6) |
| landed commit -> hub done | 06:11:51Z -> 06:16:01Z | **250 s = 4m10s** | D (E6 + E8) |
| READY -> LANDED (done) | **bracket 250-1895 s** (true READY unknown, bounded by filing and landed commit; no second relayed, E5) | lower = commit->done; upper = filed->done | D (E1 + E6 + E8) |
| filed -> LANDED (row age) | 05:44:26Z -> 06:16:01Z | **1895 s = 31m35s** | D (E1 + E8) |

No naive relay->done subtraction exists this wave for git27 (there is no relayed second to subtract), which is the improvement over wave263's fabricated 6121 s trap (`studies/git27-wave263-landing-1212.md:110`): the bracket's endpoints are both points (filed->commit and commit->done are measured/relayed), only the split at the true READY second is NIC. For contrast, the cohort's sole validated point is git21: READY 05:57:42Z -> commit 06:11:45Z = 843 s, commit->done 248 s, READY->done 1091 s (D from E7 clocks).

## Cohort table — wave266b seventeen allocated seats, one landed chain in this clone

Tier M commit columns replayed this run at HEAD `7b204c9`; tier B `done_at` seconds are this row's fill17 brief allocation (2026-12-13); filed is D (row-id decode); filed->commit and lag derived (M+B+D). Pairs are matched by the row id inside each commit subject, never by time proximity. Sorted by landed commit; allocated commit order == done order 17/17 (0 inversions). The seventeen are the allocated zeroed seats, inside an 18-commit parent segment (`ab27b9c`..`18ed46c`, 06:11:14Z-06:11:55Z) whose one ride-along is git12 `0252f00` (06:11:37Z, between git16 and git19; its `done_at` is not allocated in this brief). Segment position therefore differs from allocated position from git19 onward (git27: 15/17 allocated, 16/18 segment).

| Pos | Seat | Fill | Row id | Landed commit | Commit UTC (M) | Filed (D) | Filed->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---|---:|---|---:|
| 1 | git42 | fill22c | `t_2612130544390ea60e` | `ab27b9c` | 06:11:14 | 05:44:39 | 1595 | 06:14:37 | 203 |
| 2 | git32 | fill22c | `t_2612130544342881a2` | `06e132d` | 06:11:16 | 05:44:34 | 1602 | 06:14:42 | 206 |
| 3 | git15 | fill22c | `t_261213054408b71c13` | `be097ae` | 06:11:18 | 05:44:08 | 1630 | 06:14:47 | 209 |
| 4 | git23 | fill22c | `t_261213054419e90d5d` | `eb5e510` | 06:11:21 | 05:44:19 | 1622 | 06:15:20 | 239 |
| 5 | git33 | fill22c | `t_261213054435982fe8` | `9dd54a9` | 06:11:25 | 05:44:35 | 1610 | 06:15:29 | 244 |
| 6 | git30 | fill22c | `t_26121305443165b1e8` | `44ecf3b` | 06:11:27 | 05:44:31 | 1616 | 06:15:32 | 245 |
| 7 | git35 | fill22c | `t_261213054437cb080d` | `4b95a73` | 06:11:29 | 05:44:37 | 1612 | 06:15:36 | 247 |
| 8 | git14 | fill22c | `t_261213054406c4f778` | `70fb049` | 06:11:32 | 05:44:06 | 1646 | 06:15:39 | 247 |
| 9 | git16 | fill22c | `t_261213054409ced5d7` | `965106e` | 06:11:34 | 05:44:09 | 1645 | 06:15:41 | 247 |
| — | git12 (ride-along, not allocated here) | fill22c | `t_2612130544033dd84e` | `0252f00` | 06:11:37 | 05:44:03 | 1654 | n/p this brief | n/p |
| 10 | git19 | fill22c | `t_261213054414da5034` | `fd454ad` | 06:11:39 | 05:44:14 | 1645 | 06:15:48 | 249 |
| 11 | git17 | fill22c | `t_261213054411bb445c` | `44e0a6c` | 06:11:41 | 05:44:11 | 1650 | 06:15:50 | 249 |
| 12 | git21 | fill1l | `t_261213052630304f92` | `b7ca6f4` | 06:11:45 | 05:26:30 | 2715 | 06:15:53 | 248 |
| 13 | git20 | fill22c | `t_2612130544165ae55a` | `752f521` | 06:11:47 | 05:44:16 | 1651 | 06:15:55 | 248 |
| 14 | git13 | fill22c | `t_261213054405ecf41d` | `d9b4414` | 06:11:49 | 05:44:05 | 1664 | 06:15:58 | 249 |
| 15 | **git27 (this seat)** | fill22c | **`t_261213054426370cc0`** | **`f97f4b4`** | **06:11:51** | **05:44:26** | **1645** | **06:16:01** | **250** |
| 16 | git25 | fill22c | `t_26121305442352469d` | `8ac2eb1` | 06:11:53 | 05:44:23 | 1650 | 06:16:04 | 251 |
| 17 | git22 | fill22c | `t_261213054418816914` | `18ed46c` | 06:11:55 | 05:44:18 | 1657 | 06:16:07 | 252 |

Derived cohort numbers (all stdlib, this run): allocated commit span **41 s** (06:11:14Z-06:11:55Z; segment span identical, ride-along inside it), flip span **90 s** (06:14:37Z-06:16:07Z), span difference **+49 s**; dwell (last allocated commit -> first flip) **162 s**; lags n=17, min 203 s, max 252 s, band 49 s = the span difference exactly, median 247 s (git27 250 s, +3 s). Git27's tail+dwell+flush = 4 + 162 + 84 = 250 s (lag, verified: tail = last allocated commit 06:11:55Z - own commit 06:11:51Z; flush = own flip 06:16:01Z - first flip 06:14:37Z). Filed->commit for the 16 fill22c seats: 1595-1664 s, band 69 s, median 1645 s (git27 sits on the median); git21 (fill1l) filed->commit 2715 s is the exception that proves the split — it was filed 05:26:30Z, 1071 s before the fill22c filings (05:44:03Z-05:44:39Z), and its extra age is the mirror wait relayed in E3, not seat time. Valid READY->commit points this wave: n=1 (git21, 843 s) — no median is quotable. All seventeen allocated landed commits: exactly one per row in `--all`, 1 file each, ancestors of HEAD (measured this run).

Cross-wave comparison (same decomposition): wave266b/fill22c+fill1l — commit span 41 s, flip span 90 s, dwell 162 s, lags 203-252 s on span difference +49 s, READY points n=1 of 17 (16 absent, 0 invalid); wave263/fill22c — commit span 376 s, flip span 168 s, dwell 146 s, lags 314-536 s on span difference -208 s, valid READY->commit 874-932 s (n=6 of 22, 16 invalid) (`studies/git27-wave263-landing-1212.md:96-98`); wave266/fill20c — squash span 387 s, done span 87 s, clean READY->done 2969-3045 s (n=16 of 18 relayed, 2 failures) (`studies/git41-wave266-landing-1212.md:179-200`). Dwell stays in a 138-162 s band across three waves (162 here; 146 wave263; ~138 wave266 by its table) while the relay form keeps changing underneath it: the lander's post-commit wait is stable, the relay is not.

## Payload audit — what the subject commit actually changed

`git show f97f4b4` (M, this run): one file, `studies/git27-wave263-landing-1212.md`, 196 insertions, no other path. The payload is itself a landing audit (of wave263's subject row `t_261213044730684f3d`); this cut therefore audits a study of a study of a landing, and its subject row's own evidence legs are graded in E4/E9 above rather than re-derived. Its CHECK legs record the payload's suite tail `5093 passed, 4 skipped, 312 xfailed` (`studies/git27-wave263-landing-1212.md:185-187`, A-tier text inside the blob). Its READY stanza names branch `burst/t_261213054426370cc0` at sha `b22017c0d02aac66af87adcd3b6bc0247dbfef2b` and states the line lands in a follow-up commit (`studies/git27-wave263-landing-1212.md:192`); measured this run, that object does not resolve in this clone and is not the landed commit `f97f4b4` — the builder sha survives as a string, not as evidence (F5). The cohort's one relayed builder sha fares identically: git21's `ed529710291c` does not resolve either (measured, E7).

## Findings

**F1 — The relay fault changed form twice in three waves; this wave it is omission, and the one relayed chain validates completely.** Progression measured for this seat's series: wave263 relayed 22 seconds, 16 invalid (predating filing by 2199-3134 s) and 6 valid (`studies/git27-wave263-landing-1212.md:96,106`); wave266 (neighbouring seats, same lander) relayed 18 seconds, 16 clean and 2 impossible (`studies/git41-wave266-landing-1212.md:191-200`); wave266b relays exactly 1 second — git21's — and it passes every clock check (filed 05:26:30Z < BURST-404 05:27:32Z < mirror 05:31:29Z < READY 05:57:42Z < commit 06:11:45Z < done 06:15:53Z, READY->done 1091 s as a point). The other 16 allocations carry `done_at` only. No false second was shipped this wave, which is strictly better than wave263's 16 fabrications-in-waiting; but the usable READY cohort fell from 6 to 1, so the wave cannot answer "what was READY->LANDED for the cohort" any better than it could in wave263 — the answer for 16 of 17 seats is a bracket. A relay that carries seconds for 1 of 17 seats has not solved the wave263 lesson (gate the generator, `studies/git27-wave263-landing-1212.md:124`); it has stopped attempting it for the fill22c seats while proving, via git21, that the full chain (even through a 404-mirror) is relayable when the brief chooses to relay it.

**F2 — Position 15 of 17 allocated (16 of 18 segment); git27's lag is dwell-dominated position arithmetic.** Its commit (06:11:51Z) and flip (06:16:01Z) are both 15th of 17 allocated; allocated commit order == done order 17/17. Its 250 s lag = 4 s tail (to the last allocated commit) + 162 s dwell + 84 s flush (after the first flip) — unlike wave263's position-19 subject (54 + 146 + 152 = 352 s), the flush share here is only a third because the whole allocated commit span collapsed to 41 s. No per-seat speed reading survives: lags run 203-252 s on a +49 s span difference with a 162 s dwell common to all, and git27 sits +3 s from the 247 s median.

**F3 — READY->done for git27 is a bracket with no fabrication trap left in it — and no point either.** Wave263's trap was a predecessor's READY priced against this flip (naive 6121 s). This wave there is no relayed second to misuse, and the defensible statement is bracket 250-1895 s (commit->done point to filed->done point), filed->commit 1645 s (86.8% of row life) being the leg no headline quotes. The cost of honesty-by-omission: the bracket is 1645 s wide and cannot split seat time from queue time at all, where git21's single validated relay splits cleanly (mirror->READY 1573 s of its 2963 s filed->done; READY->commit 843 s). The bracket is the correct grade; it is not a substitute for the missing second (lesson 1).

**F4 — The fill22c filed->commit leg is the tightest cohort leg measured in this series; git21 is the dated exception that locates the wait.** Sixteen fill22c filed->commit legs span only 1595-1664 s (band 69 s, median 1645 s = git27's exact value) against filed->done ages of 1798-1913 s — the seats were filed within 36 s of each other (05:44:03Z-05:44:39Z by decode, ride-along git12 included) and their commits landed within 41 s, so most of the 69 s band is filing spread, not building spread. Git21's 2715 s filed->commit (1066 s above the fill22c maximum) is fully accounted for by its earlier filing (05:26:30Z) and relayed mirror wait (237 s, E3): pooling it into a cohort "build time" would charge a brief-mirror wait to seat speed. Split by fill before any pooled number — the same discipline wave263 needed for validity (F1), here needed for age.

**F5 — First-try is a bounded negative; both checked builder shas are absent again.** Exactly one commit in `--all` names the subject row (and exactly one per cohort row, 17/17, 1 file each, blob == HEAD each, measured); the brief relays no FIX for git27. Consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here. Builder shas checked against this clone: the payload's embedded `b22017c0…` (E5) and the sole brief-relayed sha, git21's `ed529710291c` (E7) — 2 of 2 absent (`git cat-file -t` fails, measured this run). After wave263 measured 6 of 6 absent (`studies/git27-wave263-landing-1212.md:114`), the practice persists unchanged: a sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone. The landed commit `f97f4b4` remains recoverable from the row id alone.

**F6 — The zero->recover cycle measured again; refill latency moved, dwell did not.** Last flip 06:16:07Z; probe 1 at 06:16:59Z (52 s after it) and probe 2 at 06:19:38Z (151 s after it, 159 s after probe 1), both OPEN=0 with the identical zero-set; this study row was filed 176 s after probe 2. Against wave263 (filed 202 s after probe 2, `studies/git27-wave263-landing-1212.md:116`) and wave259 (196 s), the refill lag shortened by 20-26 s this wave while dwell lengthened to 162 s (146-152 s in the two prior cuts) — neither move is seat-attributable: refill is a lead/scheduler leg and dwell a lander leg, and both are stated here only as dated differences of lags, not speeds. OPEN=0 between flip and refill remains the pipeline's steady state, not a stall. Scoped landed >=1306 (cycle266, B-tier, this brief) continues the brief-tier sequence >=1264 (cycle263) -> >=1289 (cycle266 wave266 brief) -> >=1306 (cycle266 wave266b brief); no absolute count is measured in this clone.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the SEEN+READY second (or an explicit n/p) for every seat in the allocation line, validated `filed < READY < commit < done` before the brief ships.** Three waves, three relay forms, one lesson: wave263 shipped 16 invalid seconds of 22, wave266 shipped 2 impossible of 18, wave266b ships 1 valid second and 16 omissions (F1, E7). The omission form is safer than the invalid form but leaves 16 of 17 seats bracket-only and the cohort READY median unquotable (n=1). Git21's line proves the full chain is relayable even through a 404-mirror (BURST-404 -> mirror -> READY, all validating). The check is one decode compare per relay line plus a completeness count (relayed + n/p = allocated), falsifiable next wave against the 16/17 baseline, with red fixtures for both failure forms (a predecessor second under a successor row id; a missing second with no n/p marker). S07: a fault corrected twice (wave263 ranked the gate first at 24/25, `studies/git27-wave263-landing-1212.md:124`; wave266b measures it still ungated) becomes a check, not a fourth note. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Grade every READY latency point-or-bracket at the relay, and never pool absent with invalid or fill22c with fill1l: absent gives the bracket [commit->done, filed->done], a validating relay gives a point, and any subgroup median carries its n/N denominator split by fill.** Wave266b: git27's bracket is 250-1895 s (F3); the sole point cohort is git21's 1091 s READY->done (n=1 of 17); the fill22c filed->commit median 1645 s (n=16) must not pool git21's mirror-waited 2715 s (F4). One validity/completeness flag per allocation line (the compare in lesson 1) makes the grading mechanical instead of per-study. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Name the segment bound and its ride-alongs before quoting positions: allocated 15/17 is segment 16/18 this wave (git12 `0252f00` rides between git16 and git19), and its `done_at` is n/p in this brief.** Wave266 measured the same trap at larger scale (5 ride-alongs in 25, `studies/git41-wave266-landing-1212.md:229-237`); wave263's segment was exactly its allocation. Position claims without the bound silently change denominator between waves. | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Stop relaying builder shas that do not survive in the clone; carry branch + suite legs in the blob and pin the landed sha from git.** Wave266b measures 2 of 2 checked shas absent: git21's brief-relayed `ed529710291c` and git27's payload-embedded `b22017c0…` (F5), after wave263 measured 6 of 6 (`studies/git27-wave263-landing-1212.md:114`). Relaying the string preserves no evidence; the landed commit `f97f4b4` is recoverable from the row id alone. Same lesson as wave263 rank 3, re-measured live — hence the lower N. | 4 | 4 | 5 | 4 | 2 | **19** |

**Winner: lesson 1 first — complete and validate the relay, do not re-note it.** The series has now measured the relay fault in three forms across three waves (invalid, mixed, omitted) and the gate lesson has been ranked first twice without landing. Wave266b adds the decisive fact: the one seat whose full chain was relayed (git21, through a mirror) validates perfectly, so completeness is achievable with the data the hub already has — the allocation line simply does not carry it for the other 16 seats. S02 bars another unchanged note-form retry and S07 requires the check built red-then-green, so the form is a generator assertion keyed on the exact row id (validation) plus a completeness count (relayed + explicit n/p = allocated), falsifiable next wave against the 16/17-omission and 16/22-invalid baselines. Lesson 2 (23) is the reporting discipline that keeps brackets honest until lesson 1 lands; lesson 3 (21) is a one-line bound statement in every future cut and should land with the same edit.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the subject's flip second (06:16:01Z), both probes, git21's whole chain and every cohort `done_at` are brief-relayed (B-tier). If a relayed flip second is off, the 250 s point leg and bracket bounds move with it; no in-clone clock contradicts them, and commit->flip order is identical 17/17.
- The filing decode (F1, F4) rests on the row-id convention validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and used by every predecessor cut; if the convention were wrong for burst rows, the filed->commit legs and the git21 validation fall with it. Git21's relayed chain corroborates the decode independently (four relayed seconds all land after its decode and in order).
- The mechanism behind the omission (relay stopped carrying seconds for fill22c seats) is NIC beyond the allocation text measured (E7): no generator commit is named in the brief, so "workers stopped relaying" is a measurement of the brief, not a code claim about the generator.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The cohort is the seventeen allocated seats inside an 18-commit segment, not a complete drain census: the ride-along git12's flip is not relayed here, and any seat flipped by the same lander pass outside the segment bound would not be named by construction.
- Open counts are B-tier (per-seat OPEN=0 from two probes 159 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1306 (cycle266) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief: seventeen-seat allocation with `done_at` seconds (git27 2026-12-13T06:16:01Z), git21 full chain (BURST-404 05:27:32Z, mirror 05:31:29Z, SEEN+READY 05:57:42Z sha `ed529710291c`); probes 06:16:59Z + 06:19:38Z OPEN=0 each; scoped landed >=1306 (cycle266) | 2026-12-13 | tool (60d) | E2, E3, E5, E7, E8, E10, cohort table, F1, F6 |
| S2 | Landed commits replayed this run at HEAD `7b204c9`: `f97f4b4` (git27, +196, parent `d9b4414`) and the sixteen cohort commits in §Cohort — allocated segment 2026-12-13T06:11:14Z-06:11:55Z (18 commits incl. ride-along git12 `0252f00`), all ancestors of HEAD, subject blob equal to HEAD blob | 2026-12-13 | tool (60d) | E6, E9, cohort table, F2, F4, F5 |
| S3 | Subject payload at HEAD: `studies/git27-wave263-landing-1212.md` — stand-down `:8-10`, STUDY note `:12-20`, freeze `:30-36`, cohort table `:71-96`, invalid-relay finding `:106`, CHECK legs `:185-187`, READY stanza `:192` (sha `b22017c0…`, fails `git cat-file -t` this run), ranked lesson 1 `:124` | 2026-12-13 | tool (60d) | E3, E5, E7, E9, Payload audit, F1, F5, F6, lesson baselines |
| S4 | Neighbouring wave266 cut for the mixed-validity middle form: `studies/git41-wave266-landing-1212.md` — clean-16 medians and 2 validation failures `:191-200`, segment ride-alongs `:229-237`, sources `:300-316` | 2026-12-13 | tool (60d) | E7, F1, F6, lesson 4 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha12 from branch head) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:110-147` — `decide()`: newest READY decides, FIX-after-READY holds (`:134-137`), READY sha prefix-match (`:140-143`); `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, E9 form |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC; validated 2026-12-10) — subject -> 2026-12-13T05:44:26Z; this row -> 2026-12-13T06:22:34Z; cohort filings in §Cohort | 2026-12-10 | method (2y) | E1, E7, E10, lesson 1 |
| S8 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S8 = 8 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound and share (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git27-wave266b-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave266b-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054426370cc0 --oneline` (1 line); `git rev-parse f97f4b4:studies/git27-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git27-wave263-landing-1212.md`; `git cat-file -t b22017c0d02aac66af87adcd3b6bc0247dbfef2b` and `git cat-file -t ed529710291c` (both fail, F5)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `7b204c9`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave266b-landing-1212.md
36
# >=5 dated sources verified (8 sources S1-S8 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git27-wave266b-landing-1212.md
studies/git27-wave266b-landing-1212.md: dated=17 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 17 dated matches (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213054426370cc0 --oneline
f97f4b4 SL-GOAL study git27-wave263-landing-1212 [fill22c] (burst agent git27, row t_261213054426370cc0)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse f97f4b48b4eca21682780fc757529902bc8be65a:studies/git27-wave263-landing-1212.md ; git rev-parse HEAD:studies/git27-wave263-landing-1212.md
12358395b19349dd3164f63ab257d04b09e7fdc3
12358395b19349dd3164f63ab257d04b09e7fdc3
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t b22017c0d02aac66af87adcd3b6bc0247dbfef2b ; git cat-file -t ed529710291c
fatal: git cat-file: could not get object info
fatal: Not a valid object name ed529710291c
# both builder shas absent in clone (F5)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 100.01s (0:01:40)
# suite green (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130622348be315` @ sha 6dda2c8f3ff974ba3be86397abb9aa979b06191e — the first commit that carried this file alone; this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F5's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count 36 >= 5; freshness exit 0 dated=17 oldest=2026-12-10 reference=2026-12-13; full suite 5093 passed, 4 skipped, 312 xfailed in 100.01s (checker sub-agent run, exit 0). Subject landed commit `f97f4b48b4eca21682780fc757529902bc8be65a` (git-measured, ancestor of HEAD, blob-equal, single file +196). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git27-wave266b-landing-1212.md (new — this file only)
