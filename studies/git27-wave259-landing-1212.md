# git27 wave259 landing 1212: subject row t_261213034226c65250 done 2026-12-13T04:29:42Z — READY->done 2066 s as a valid point (READY 03:55:16Z, 1817 s to landed commit c4d3a91 at 04:25:33Z, then 249 s to flip), position 1 of 25 in both commit and flip order, and the first clean relay cohort in this seat's series: 25 of 25 relayed READY seconds validate against filing, after 1 invalid + 1 missing of 23 in wave255

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git27-wave259-landing-1212` · Seat: git27 · This row: `t_261213044730684f3d` (fill25, cycle259 replacement, filed 2026-12-13T04:47:30Z by row-id decode) · Subject row: `t_261213034226c65250` (SL-GOAL study git27-wave255-landing-1212 [fill23], filed 2026-12-13T03:42:26Z by row-id decode; hub done 2026-12-13T04:29:42Z per this row's fill25 brief) · Landed commit in clone: `c4d3a9161f975a376b183893cc98ceadffb670ad` (git-measured, parent `b921d1c` = Feed commit, ancestor of HEAD at this freeze, blob equal to HEAD's blob for its one file) · No READY sha relayed for git27 in the brief, and the sha embedded in the payload (`studies/git27-wave255-landing-1212.md:192`) does not resolve in this clone (E5, F5)

FILES: studies/git27-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git27-wave259-landing-1212.md` is absent from this worktree before this row's first write, and no `wave259` file of any seat was present in `studies/` (`glob studies/*wave259*` -> 0 files; repo-wide grep `wave259` -> 0 matches before this file). The fill25 brief allocates this slug to seat git27 alone, one distinct slug per seat for all twenty-five seats. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern the wave255 predecessor cut followed (`studies/git27-wave255-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git27-wave259-landing-1212.md` answering one question: seat git27's just-landed row `t_261213034226c65250` (the wave255 study, [fill23]) flipped done at 2026-12-13T04:29:42Z inside the burst_lander sweep (flips 04:29:42Z-04:30:55Z) that zeroed the twenty-five allocated seats (leader probes 04:42:03Z + 04:44:14Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tiered-evidence, row-id-pairing, tail+dwell+flush and stand-down form come from this seat's subject payload `studies/git27-wave255-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) git27 sits at position 1 of 25 this wave, not 19 of 23, so its lag is pure tail+dwell with no flush; (b) the cohort relays are clean for the first time in the series (25/25 validate), closing the fault wave250 ranked first and wave255 measured still live; (c) the READY->commit leg is now bimodal by fill cohort, a shape no earlier wave showed.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`, wall freeze `date -u` 2026-12-13 (this run). Subject landed commit `c4d3a91` resolves, is an ancestor of HEAD, parent `b921d1c` (Feed commit), 1 file, 196 insertions, blob equal to HEAD's blob (`23af887f…`). Exactly one commit in `--all` names the subject row. All twenty-five allocated rows replayed the same way (one commit each, all ancestors of HEAD); all 25 relayed SEEN+READY seconds validate (>= filing, <= landed commit); READY->commit legs run 951-1817 s (median 1530 s pooled, but bimodal: fill23 1485-1817 s, fill22b 951-1078 s, gap 407 s with no seat inside); commit->flip lags run 212-249 s. The three brief-relayed builder shas (git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`) and the payload's embedded `62300f3c9382…` all fail resolution in this clone (measured).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-four cohort commits (resolve, ancestor, parent, diff, blob equality, single-commit negative for FIX); (3) decode each filing from its row id, validate each relayed SEEN+READY second against it, and compute READY->commit, commit->done, tail/dwell/flush with stdlib `datetime`, grading every latency as a point or a bracket and splitting by fill cohort before any pooled number; (4) audit the subject payload's own READY stanza against the clone; (5) score the fleet lesson with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED a point for git27 and for all 25 seats by the same validation; first-try stated as a bounded negative; cohort table complete 25/25 with fill split; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git27's subject row `t_261213034226c65250` — the fill23 study that audited landing wave255 (`studies/git27-wave255-landing-1212.md`, 196 lines) — was flipped done on the hub at 2026-12-13T04:29:42Z, first of the twenty-five seats zeroed in this sweep in both commit and flip order. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and does the cohort's relayed READY evidence now validate?

Answer: READY->done is a point, 2066 s, because this row's fill25 brief relays a SEEN+READY second for git27 (03:55:16Z) that validates against filing (03:42:26Z, +770 s). Of that 2066 s, 1817 s (87.9%) is READY->landed-commit queue and 249 s is commit->flip. This time the brief's cohort relays are clean: all 25 seconds validate, the first cohort in this seat's series with no invalid or missing relay. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:42:26Z (D, row-id decode `t_261213034226c65250`)
- SEEN+READY relayed for git27: 2026-12-13T03:55:16Z (B, validates: 770 s after filing)
- Landed commit `c4d3a91`: 2026-12-13T04:25:33Z (M, committer 2026-12-12T23:25:33-05:00)
- Wave259 flip window (twenty-five allocated seats): 2026-12-13T04:29:42Z-04:30:55Z (B, twenty-five quoted `done_at` seconds; subject 04:29:42Z)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 04:44:14Z, OPEN=0 each, identical zero-set (B, this row's fill25 brief)
- This study row filed: 2026-12-13T04:47:30Z (D, row-id decode `t_261213044730684f3d`), 196 s after the second probe
- This worktree HEAD: `aa0879d` (committer 2026-12-13T04:44:37Z), freeze by `date -u` 2026-12-13 (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:42:26Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the filed->READY leg's start; the validity check every relayed second must pass (E5, E7) | When git27 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git27, and the subject branch `burst/t_261213034226c65250` has no local ref in this clone (0 matches in `git show-ref --heads`, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The mirror leg's timing; the brief's mirror traffic names other rows' briefs, not this row |
| E4 | SEEN note (pytest line) | form only; second combined at 03:55:16Z (B) | M (code form) + B (second) | SEEN is machine-posted immediately before READY on green with the pytest tail (`burst/supervisor.py:537-538`), so the combined SEEN+READY second has the code's normal shape | The SEEN second separately from READY, its pytest tail text or duration for this row (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) | at: 2026-12-13T03:55:16Z (B); by: git27 (seat, commit subject); sha: n/p in this brief for git27 (hub form would be `READY <branch> <sha12>`, `burst/supervisor.py:538`, `superleader/ready_note.py:48-65`) | B + M (code form) | A READY existed at a second >= filing (validates, E1); hence READY->done is a point (2066 s), not a bracket; a READY preceded the landed commit (the gate's chain `superleader/land_gate.py:110-147`) | The sha the READY named; the payload's embedded sha `62300f3c9382…` (`studies/git27-wave255-landing-1212.md:192`) does not resolve in this clone (`git cat-file -t` fails, measured) and is not the landed commit (F5) |
| E6 | Landed commit = pushed tip content | `c4d3a9161f975a376b183893cc98ceadffb670ad`, committer 2026-12-13T04:25:33Z, parent `b921d1c` (Feed commit), 1 file, 196 insertions, ancestor of HEAD, blob == HEAD blob (`23af887f…`, measured equal this run) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes for `studies/git27-wave255-landing-1212.md`); position input for E8 | The push second; the builder's pre-squash bytes or commit split (branch tip absent, E2) |
| E7 | Cohort relay validity (25 seats) | 25 seconds validate (>= filing, <= landed commit; READY->commit legs all positive, 951-1817 s); no invalid predecessor relay and no missing second this wave | B (relay) + D (decode) + M (commits) | The relay fault ranked first in wave250 and measured still live in wave255 (1 invalid + 1 missing of 23, `studies/git27-wave255-landing-1212.md:50,109`) is absent from this cohort's relays: 0 invalid, 0 missing of 25; git27's own relay is among the 25 valid points | Which mechanism made this cohort clean (a generator validation vs this allocation's curation is NIC — no generator commit is named in the brief); git32's wave255 misattribution cannot recur-check itself here |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T04:29:42Z | B (brief) | Flip instant; commit->flip = 249 s; position 1 of 25 | The sha the LANDED note quotes (brief quotes none for git27; the only in-clone candidate carrying the file is `c4d3a91`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213034226c65250` -> 1 line); brief relays no FIX for git27; payload's own CHECK legs record a green suite (`studies/git27-wave255-landing-1212.md:185-187`) | M (bounded negative) + A (legs) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Zero->recover context | probes 04:42:03Z + 04:44:14Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 04:47:30Z (D), 196 s after probe 2 | B + D | Replacement-driven refill: the study row was filed 196 s after the second probe, 995 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY | 03:42:26Z -> 03:55:16Z | **770 s = 12m50s** (27.1% of row life) | D (E1 + E5) |
| SEEN+READY -> landed commit | 03:55:16Z -> 04:25:33Z | **1817 s = 30m17s** (87.9% of READY->done) | D (E5 + E6) |
| landed commit -> hub done | 04:25:33Z -> 04:29:42Z | **249 s = 4m09s** | D (E6 + E8) |
| READY -> LANDED (done) | **2066 s = 34m26s, a point** | 1817 + 249 | D (E5 + E6 + E8) |
| filed -> LANDED (row age) | 03:42:26Z -> 04:29:42Z | **2836 s = 47m16s** | D (E1 + E8) |

The two READY->done legs have different owners (pre-commit lander queue; post-commit flip drain) and are reported separately, never pooled into a single invented point. Both legs are points this wave: the relayed second validates (770 s after filing) and precedes the landed commit, for git27 and for every cohort seat (E7).

## Cohort table — wave259 twenty-five allocated seats, one contiguous first-parent chain

Tier M commit columns replayed this run at HEAD `aa0879d`; tier B `done_at` and SEEN+READY seconds are this row's fill25 brief allocation (2026-12-13); filed is D (row-id decode); READY->commit and lag derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. Sorted by landed commit; allocated commit order == flip order 25/25. The chain is the first-parent chain of HEAD: the twenty-five allocated commits are contiguous (positions 1-25, predecessor `b921d1c` Feed commit), followed by ten trailing non-allocated READY-remainder commits (git43, git30, git23, git28, git48, git34, git25, git24, git26, git37; 04:40:41Z-04:44:37Z) whose `done_at` seconds this brief does not relay. These twenty-five are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Fill | Row id | Landed commit | Commit UTC (M) | Filed (D) | SEEN+READY (B) | R->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---|---|---:|---|---:|
| 1 | **git27 (this seat)** | fill23 | **`t_261213034226c65250`** | **`c4d3a91`** | **04:25:33** | **03:42:26** | **03:55:16** | **1817** | **04:29:42** | **249** |
| 2 | git19 | fill23 | `t_26121303422396d9fa` | `bae3327` | 04:25:36 | 03:42:23 | 03:55:34 | 1802 | 04:29:45 | 249 |
| 3 | git47 | fill23 | `t_26121303424232a7ee` | `25ec8af` | 04:25:39 | 03:42:42 | 03:55:39 | 1800 | 04:29:48 | 249 |
| 4 | git32 | fill23 | `t_26121303422955e897` | `38e1ddd` | 04:25:45 | 03:42:29 | 03:55:51 | 1794 | 04:29:52 | 247 |
| 5 | git12 | fill23 | `t_261213034212d6f402` | `9ba8085` | 04:25:53 | 03:42:12 | 03:56:04 | 1789 | 04:30:00 | 247 |
| 6 | git20 | fill23 | `t_261213034224f58c3b` | `9bf31d6` | 04:26:01 | 03:42:24 | 03:56:19 | 1782 | 04:30:07 | 246 |
| 7 | git46 | fill23 | `t_2612130342410a8577` | `1988898` | 04:26:05 | 03:42:41 | 03:56:28 | 1777 | 04:30:11 | 246 |
| 8 | git33 | fill23 | `t_2612130342317024d2` | `ad849b2` | 04:26:14 | 03:42:31 | 03:56:32 | 1782 | 04:30:14 | 240 |
| 9 | git38 | fill23 | `t_2612130342344027c1` | `4bbdce5` | 04:26:20 | 03:42:34 | 03:56:37 | 1783 | 04:30:16 | 236 |
| 10 | git35 | fill23 | `t_261213034232478df8` | `1b0c9e2` | 04:26:22 | 03:42:32 | 03:57:05 | 1757 | 04:30:19 | 237 |
| 11 | git40 | fill23 | `t_2612130342360618f8` | `9cc5394` | 04:26:24 | 03:42:36 | 03:57:49 | 1715 | 04:30:21 | 237 |
| 12 | git15 | fill23 | `t_2612130342182daab9` | `d2c9db8` | 04:26:27 | 03:42:18 | 03:59:46 | 1601 | 04:30:23 | 236 |
| 13 | git13 | fill23 | `t_261213034215d90125` | `544e2e4` | 04:26:31 | 03:42:15 | 04:01:01 | 1530 | 04:30:25 | 234 |
| 14 | git45 | fill23 | `t_261213034239e2e9e1` | `834b6c4` | 04:26:35 | 03:42:39 | 04:01:50 | 1485 | 04:30:28 | 233 |
| 15 | git14 | fill23 | `t_261213034216627b2f` | `6268c63` | 04:26:43 | 03:42:16 | 04:01:54 | 1489 | 04:30:31 | 228 |
| 16 | git44 | fill22b | `t_261213035728cc0bf1` | `fa3c44a` | 04:26:52 | 03:57:28 | 04:08:54 | 1078 | 04:30:33 | 221 |
| 17 | git11 | fill22b | `t_26121303565971f03b` | `66df483` | 04:26:56 | 03:56:59 | 04:09:33 | 1043 | 04:30:35 | 219 |
| 18 | git36 | fill22b | `t_2612130357194f5aeb` | `bf40ec7` | 04:27:02 | 03:57:19 | 04:09:38 | 1044 | 04:30:38 | 216 |
| 19 | git18 | fill22b | `t_261213035701651619` | `050ff9d` | 04:27:06 | 03:57:01 | 04:10:14 | 1012 | 04:30:40 | 214 |
| 20 | git22 | fill22b | `t_261213035704648598` | `2b8bdf0` | 04:27:09 | 03:57:04 | 04:10:49 | 980 | 04:30:42 | 213 |
| 21 | git49 | fill22b | `t_261213035731573867` | `5b6183c` | 04:27:11 | 03:57:31 | 04:10:52 | 979 | 04:30:45 | 214 |
| 22 | git41 | fill22b | `t_261213035725c49fa1` | `e410888` | 04:27:13 | 03:57:25 | 04:10:52 | 981 | 04:30:47 | 214 |
| 23 | git21 | fill22b | `t_261213035702cce378` | `758ab55` | 04:27:16 | 03:57:02 | 04:11:20 | 956 | 04:30:49 | 213 |
| 24 | git31 | fill22b | `t_261213035716bda0c1` | `eb18fdc` | 04:27:18 | 03:57:16 | 04:11:24 | 954 | 04:30:51 | 213 |
| 25 | git39 | fill22b | `t_26121303572356c79e` | `d113644` | 04:27:23 | 03:57:23 | 04:11:32 | 951 | 04:30:55 | 212 |

Derived cohort numbers (all stdlib, this run): allocated commit span **110 s** (04:25:33Z-04:27:23Z), flip span **73 s** (04:29:42Z-04:30:55Z), span difference **-37 s**; dwell (last allocated commit -> first flip) **139 s**; lags n=25, min 212 s, max 249 s, band 37 s = the span difference, position arithmetic not seat speed. Git27's tail+dwell+flush = 110 + 139 + 0 = 249 s (lag, verified). READY seconds span **976 s** (03:55:16Z-04:11:32Z) against the 110 s commit span — the queue compresses a 976 s READY spread into 110 s of commits. Valid READY->commit n=25, min 951 s, max 1817 s, band 866 s, pooled median 1530 s; split by fill the leg is bimodal with an empty 407 s gap: fill23 (n=15) 1485-1817 s, median 1782 s; fill22b (n=10) 951-1078 s, median 981 s (980.5). The pooled median 1530 s describes neither cluster centre. All twenty-five landed commits: exactly one per row in `--all`, ancestors of HEAD (measured this run); all twenty-five payloads are `studies/<seat>-wave255-landing-1212.md` (fill23) or `studies/<seat>-wave256-landing-1212.md` (fill22b) single files.

Cross-wave comparison (same decomposition): wave259/fill25 — commit span 110 s, flip span 73 s, dwell 139 s, lags 212-249 s on span difference -37 s, valid READY->commit 951-1817 s bimodal by fill; wave255/fill23 — commit span 216 s, flip span 79 s, dwell 152 s, lags 231-368 s on -137 s, valid READY->commit 910-985 s (n=21, `studies/git27-wave255-landing-1212.md:69-99`); wave250/fill4e — commit span 12 s, flip span 9 s, dwell 115 s, lags 124-128 s on -3 s, no valid READY points. Dwell stays in a 115-152 s band across three waves while commit spans swing 12-216 s: the lander's post-commit wait is the stable pacing number at every size.

## Payload audit — what the subject commit actually changed

`git show c4d3a91` (M, this run): one file, `studies/git27-wave255-landing-1212.md`, 196 insertions, no other path. The payload is itself a landing audit (of wave255's subject row `t_2612130224106a01d5`); this cut therefore audits a study of a landing, and its subject row's own evidence legs are graded in E4/E9 above rather than re-derived. Its CHECK legs record the payload's suite tail `5093 passed, 4 skipped, 312 xfailed` (`studies/git27-wave255-landing-1212.md:185-187`, A-tier text inside the blob). Its READY stanza names branch `burst/t_261213034226c65250` at sha `62300f3c9382…` and states the line lands in a follow-up commit (`studies/git27-wave255-landing-1212.md:192`); measured this run, that object does not resolve in this clone and is not the landed commit `c4d3a91` — the builder sha survives as a string, not as evidence (F5).

## Findings

**F1 — The cohort relay is clean for the first time in this series: 25 of 25 seconds validate.** Every relayed SEEN+READY second is >= its row-id filing and <= its landed commit (READY->commit legs all positive). The measured progression is wave250: 2 invalid of 4, both predating filing (`studies/git27-wave250-landing-1212.md:1,26`); wave255: 1 invalid (git32, a predecessor row's second) + 1 missing of 23 (`studies/git27-wave255-landing-1212.md:50,109`); wave259: 0 invalid, 0 missing of 25. Git27's own relay validates at +770 s. Presence and keying both held this wave. What cannot be proved in-clone is the mechanism (E7): no brief-relayed or in-tree record names a generator change, so "fixed" is an outcome measurement, not a code claim.

**F2 — Position 1 in both orders; git27's maximum legs are position arithmetic, not seat slowness.** First commit (04:25:33Z) and first flip (04:29:42Z). Its READY->commit 1817 s is the cohort max and its lag 249 s ties the max (positions 1-3 all 249 s), because the earliest READY (03:55:16Z) waited longest for a 110 s commit burst and position 1 pays the full 110 s tail + 139 s dwell with 0 flush. No per-seat speed reading survives either leg.

**F3 — READY->commit is bimodal by fill cohort; the pooled median misleads.** The 976 s READY spread compresses into a 110 s commit span, and the two fill groups' READY waves (fill23 at 03:55:16Z-04:01:54Z; fill22b at 04:08:54Z-04:11:32Z) land in the same burst, producing two non-overlapping leg bands — fill23 1485-1817 s (median 1782 s), fill22b 951-1078 s (median 981 s) — separated by a 407 s gap containing no seat. Any single-number summary (pooled median 1530 s) describes neither group. The leg measures when a seat's READY wave met the lander burst, not how fast the seat built.

**F4 — Filed->READY is now only 27.1% of this row's life, and its claim/build split is still NIC.** 770 s from filing (03:42:26Z) to READY, against 2066 s READY->done — the reverse emphasis of wave255's subject (70.5% filed->READY, `studies/git27-wave255-landing-1212.md:59,113`). Inside the 770 s sit claim (E2 NIC), possible mirror recovery (E3 NIC), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second.

**F5 — First-try is a bounded negative; no FIX traffic is relayed for this row, and every checked builder sha is absent.** Exactly one commit in `--all` names the subject row (and exactly one per cohort row, 25/25); the brief relays no FIX for git27. Consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here. Builder shas checked against this clone: the payload's embedded `62300f3c9382…` and the three brief-relayed shas for git12 (`1fc2c0d5987f`), git20 (`bebf41659158`), git47 (`44840c12a075`) — 4 of 4 absent (`git cat-file -t` fails, measured). A sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** Probe 04:42:03Z read 668 s after the last flip (04:30:55Z) and probe 04:44:14Z 799 s after it (131 s after probe 1), both OPEN=0 with the identical zero-set; this study row was filed 196 s after the second probe. Same shape as wave255 (filed 196 s after probe 2, `studies/git27-wave255-landing-1212.md:117`) and wave250 (139 s). The refill latency from second probe (139-196 s across three waves) is stable; OPEN=0 between flip and refill is the pipeline's steady state, not a stall. The ten trailing READY-remainder commits (04:40:41Z-04:44:37Z, §Cohort) landed between the flips and HEAD in this clone, but their flips are not relayed in this brief, so no probe-to-flip leg is computed for them.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — lock the now-clean relay into code: a generator-side assertion (or test) that drops/flags any relayed SEEN+READY second predating its row-id filing decode, matched by exact row id.** Wave259 measures the outcome the wave250 winner asked for — 0 invalid, 0 missing of 25 (F1), against wave255's 1 invalid + 1 missing of 23 — but the mechanism is NIC (E7): nothing in-clone proves a generator change made it clean, so without the coded check the next dirty cohort is only catchable by a manual decode audit in a study. One decode compare per relay line, falsifiable next wave by the invalid/missing count (wave259 baseline 0/25, wave255 baseline 2/23). Form changed from note lesson (wave255 rank 1, 24/25) to an assertion with a red/green test, so this is the S07 build-a-check, not an unchanged repeat. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Never quote a pooled READY->commit median or a lag without its span structure: report commit span, flip span, dwell, and split READY->commit by fill/READY wave first.** Wave259: READY span 976 s compressed to a 110 s commit span; READY->commit bimodal (fill23 median 1782 s, fill22b median 981 s, 407 s empty gap) around a pooled median of 1530 s that describes neither (F3); lags 212-249 s on a -37 s span difference with dwell 139 s. The split is one grouping the brief already carries (fill tags per seat). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Stop relaying builder shas that do not survive in the clone; carry branch + suite legs in the blob and pin the landed sha from git.** Wave259 measures 4 of 4 checked shas absent: the payload's embedded `62300f3c9382…`, git12's `1fc2c0d5987f`, git20's `bebf41659158`, git47's `44840c12a075` (F5). Relaying the string preserves no evidence; the landed commit `c4d3a91` is recoverable from the row id alone. Same lesson as wave255 rank 3, re-measured live — hence the lower N. | 4 | 4 | 5 | 4 | 2 | **19** |
| 4 | **Carry the claim/BURST-404 second into the allocation line.** Filed->READY is 27.1% of this row's life (F4) with claim and mirror legs NIC (E2/E3); without the claim second that leg cannot split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — convert the clean outcome into a coded relay assertion.** Wave255 ranked the validation first at 24/25 and left its disposition as a note; wave259's clean 25/25 shows the outcome is achievable, but E7 records the mechanism as NIC, so the gain is unguarded. S02 bars a third unchanged retry of the note form and S07 requires a check for a twice-corrected fault, so the form changes from study-note lesson to generator assertion + test, falsifiable next wave by counting invalid relays against the wave259 baseline (0 of 25). Lesson 2 (23) is the reporting discipline that keeps the resulting points honest; it does not substitute for lesson 1.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the subject's READY second (03:55:16Z), flip second (04:29:42Z) and both probes are brief-relayed (B-tier). If either relayed second is off, the 1817 s / 249 s point legs move with it; no in-clone clock contradicts them, and both validate against filing and commit order.
- The clean-cohort claim (F1) validates relays against the row-id filing decode; if the decode convention were wrong for burst rows, the validation falls — but the same decode is validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and used by every predecessor cut. The mechanism behind the clean cohort remains NIC (E7) and is not claimed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The cohort is the twenty-five allocated seats, not a complete drain census: the first-parent chain also carries ten trailing READY-remainder commits (git43…git37, 04:40:41Z-04:44:37Z) whose rows this brief does not allocate and whose flips it does not relay.
- Open counts are B-tier (per-seat OPEN=0 from two probes 131 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1229 (cycle259) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief: twenty-five-seat allocation with `done_at` seconds (git27 2026-12-13T04:29:42Z) and SEEN+READY relays (git27 03:55:16Z; git12 sha `1fc2c0d5987f`; git20 sha `bebf41659158`; git47 sha `44840c12a075`); probes 04:42:03Z + 04:44:14Z OPEN=0 each; scoped landed >=1229 (cycle259) | 2026-12-13 | tool (60d) | E4, E5, E7, E8, E10, cohort table, F1, F5, F6 |
| S2 | Landed commits replayed this run at HEAD `aa0879d`: `c4d3a91` (git27, +196, parent `b921d1c`) and the twenty-four cohort commits in §Cohort — one contiguous first-parent chain 2026-12-13T04:25:33Z-04:27:23Z preceded by the Feed commit and followed by ten trailing READY-remainder commits (04:40:41Z-04:44:37Z), all ancestors of HEAD, subject blob equal to HEAD blob | 2026-12-13 | tool (60d) | E6, E9, cohort table, F2, F3, F5 |
| S3 | Subject payload at HEAD: `studies/git27-wave255-landing-1212.md` — STUDY note `:12-20`, READY->done point `:26`, cohort relay fault `:50,109`, lag decomposition `:97-99`, CHECK legs `:185-187`, READY stanza `:192` (sha `62300f3c9382…`, fails `git cat-file -t` this run) | 2026-12-13 | tool (60d) | E5, E7, E9, Payload audit, F1, F4-F6, lesson baselines |
| S4 | Predecessor cut for the relay-fault baseline: `studies/git27-wave250-landing-1212.md:1,26` (2 READY seconds predating filing; READY->done bracketed 128-700 s) | 2026-12-13 | tool (60d) | E7, F1, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha12 from branch head) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:110-147` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match; `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, E9 form |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T03:42:26Z; this row -> 2026-12-13T04:47:30Z; cohort filings in §Cohort | 2026-12-10 | method (2y) | E1, E7, E10, lesson 1 |
| S8 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S8 = 8 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound and share (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git27-wave259-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave259-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213034226c65250 --oneline` (1 line); `git rev-parse c4d3a91:studies/git27-wave255-landing-1212.md` == `git rev-parse HEAD:studies/git27-wave255-landing-1212.md`; `git cat-file -t 62300f3c938256eec327ecf0f66e72127da0e8e9` (fails, F5); `git show-ref --heads` (subject branch absent)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `aa0879d`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave259-landing-1212.md
36
# >=5 dated sources verified (8 sources S1-S8 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git27-wave259-landing-1212.md
studies/git27-wave259-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 16 dated matches (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213034226c65250 --oneline
c4d3a91 SL-GOAL study git27-wave255-landing-1212 [fill23] (burst agent git27, row t_261213034226c65250)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse c4d3a91:studies/git27-wave255-landing-1212.md ; git rev-parse HEAD:studies/git27-wave255-landing-1212.md
23af887f3b612169d479828e8e8507d045823007
23af887f3b612169d479828e8e8507d045823007
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t 62300f3c938256eec327ecf0f66e72127da0e8e9
fatal: git cat-file: could not get object info
# payload-embedded builder sha absent in clone (F5)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 176.81s (0:02:56)
# suite green (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213044730684f3d` @ `f1d9ad3925117e73d51d8ba87d16375b530a64ff` — the first commit that carried this file alone; this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F5's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **36** >= 5; freshness exit 0 `dated=16 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 176.81s` (checker sub-agent run, exit 0). Subject landed commit `c4d3a9161f975a376b183893cc98ceadffb670ad` (git-measured, ancestor of HEAD, blob-equal, single file +196). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git27-wave259-landing-1212.md (new — this file only)
