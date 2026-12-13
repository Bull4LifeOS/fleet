# git27 wave255 landing 1212: subject row t_2612130224106a01d5 done 2026-12-13T03:32:51Z — READY->done 1215 s as a valid point (READY 03:12:36Z, 963 s to landed commit 121bf44 at 03:28:39Z, then 252 s to flip), position 19 of 23 in commit and flip order, and the wave250 lesson-1 relay fault still present in the cohort: 1 of 23 relayed READY seconds (git32) predates its row's filing and is its predecessor row's second, 1 (git6) is missing

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git27-wave255-landing-1212` · Seat: git27 · This row: `t_261213034226c65250` (fill23, cycle255 replacement, filed 2026-12-13T03:42:26Z by row-id decode) · Subject row: `t_2612130224106a01d5` (SL-GOAL study git27-wave250-landing-1212 [fill4e], filed 2026-12-13T02:24:10Z by row-id decode; hub done 2026-12-13T03:32:51Z per this row's fill23 brief) · Landed commit in clone: `121bf4472ae254827d6eaf431052b92014f59164` (git-measured, parent `33bf11e` = git6, ancestor of HEAD at this freeze, blob equal to HEAD's blob for its one file) · No READY sha relayed for git27 in the brief, and the sha embedded in the payload (`studies/git27-wave250-landing-1212.md:182`) does not resolve in this clone (E5, F5)

FILES: studies/git27-wave255-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git27-wave255-landing-1212.md` is absent from this worktree before this row's first write, and no `wave255` file of any seat was present in `studies/` (`glob studies/*wave255*` -> 0 files; repo-wide grep `wave255` -> 0 matches before this file). The fill23 brief allocates this slug to seat git27 alone, one distinct slug per seat for all twenty-three seats. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern the wave250 predecessor cut followed (`studies/git27-wave250-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git27-wave255-landing-1212.md` answering one question: seat git27's just-landed row `t_2612130224106a01d5` (the wave250 study, [fill4e]) flipped done at 2026-12-13T03:32:51Z inside the burst_lander sweep (flips 03:31:45Z-03:33:04Z) that zeroed the twenty-three allocated seats (leader probes 03:36:21Z + 03:39:10Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tiered-evidence, row-id-pairing, tail+dwell+flush and stand-down form come from this seat's subject payload `studies/git27-wave250-landing-1212.md` (2026-12-13) and the wave252 cuts. Gaps only this file fills: (a) git27's own relay this wave is valid, so its READY->done is a point where wave250 could only bracket; (b) the cohort is twenty-three seats, and its relay fault moved from 2 of 4 seats (wave250) to 1 of 23 — with the missing leg now the second failure mode; (c) the allocated commits are one first-parent chain with exactly one interleaved non-allocated commit.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`, wall freeze `date -u` 2026-12-13 (this run). Subject landed commit `121bf44` resolves, is an ancestor of HEAD, parent `33bf11e` (git6), 1 file, 186 insertions, blob equal to HEAD's blob (`32da5534…`). Exactly one commit in `--all` names the subject row. All twenty-three allocated rows replayed the same way (one commit each); valid READY->commit legs run 910-985 s (n=21, median 947 s); commit->flip lags run 231-368 s. The git32 relay (02:27:17Z, sha `8051b83c575f`) predates its filing (02:52:32Z) by 1515 s and matches git32's predecessor row's READY (`studies/git32-wave252-landing-1212.md:119,163`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-two cohort commits (resolve, ancestor, parent, diff, blob equality, single-commit negative for FIX); (3) decode each filing from its row id, validate each relayed SEEN+READY second against it, and compute READY->commit, commit->done, tail/dwell/flush with stdlib `datetime`, grading every latency as a point or a bracket; (4) audit the subject payload's own READY stanza against the clone; (5) score the fleet lesson with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED a point for git27, brackets only where the relay is missing or invalid, never pooled; first-try stated as a bounded negative; cohort table complete 23/23; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git27's subject row `t_2612130224106a01d5` — the fill4e study that audited landing wave250 (`studies/git27-wave250-landing-1212.md`, 186 lines) — was flipped done on the hub at 2026-12-13T03:32:51Z, nineteenth of the twenty-three seats zeroed in this sweep in both commit and flip order. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and does the cohort's relayed READY evidence now validate?

Answer: READY->done is a point, 1215 s, because this row's fill23 brief relays a SEEN+READY second for git27 (03:12:36Z) that validates against filing (02:24:10Z, +2906 s). Of that 1215 s, 963 s (79.3%) is READY->landed-commit queue and 252 s is commit->flip. The same brief's cohort relays are not clean: git32's second belongs to its predecessor row, and git6's is missing. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:24:10Z (D, row-id decode `t_2612130224106a01d5`)
- SEEN+READY relayed for git27: 2026-12-13T03:12:36Z (B, validates: 2906 s after filing)
- Landed commit `121bf44`: 2026-12-13T03:28:39Z (M, committer 2026-12-12T22:28:39-05:00)
- Wave255 flip window (twenty-three allocated seats): 2026-12-13T03:31:45Z-03:33:04Z (B, twenty-three quoted `done_at` seconds; subject 03:32:51Z)
- Leader zero-open probes: 2026-12-13T03:36:21Z and 03:39:10Z, OPEN=0 each, identical zero-set (B, this row's fill23 brief)
- This study row filed: 2026-12-13T03:42:26Z (D, row-id decode `t_261213034226c65250`), 196 s after the second probe
- This worktree HEAD: `d55de4e` (committer 2026-12-13T03:29:21Z), freeze by `date -u` 2026-12-13 (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:24:10Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the filed->READY leg's start; the validity check every relayed second must pass (E5, E7) | When git27 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git27, and the subject branch `burst/t_2612130224106a01d5` has no local ref in this clone (0 matches in `git show-ref --heads`, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The mirror leg's timing; the brief's mirror traffic names other seats (fill2 seats git2/git8, fill20b/fill15 mirrors), not this row |
| E4 | SEEN note (pytest line) | form only; second combined at 03:12:36Z (B) | M (code form) + B (second) | SEEN is machine-posted immediately before READY on green with the pytest tail (`burst/supervisor.py:537-538`), so the combined SEEN+READY second has the code's normal shape | The SEEN second separately from READY, its pytest tail text or duration for this row (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) | at: 2026-12-13T03:12:36Z (B); by: git27 (seat, commit subject); sha: n/p in this brief for git27 (hub form would be `READY <branch> <sha12>`, `burst/supervisor.py:538`, `superleader/ready_note.py:48-65`) | B + M (code form) | A READY existed at a second >= filing (validates, E1); hence READY->done is a point (1215 s), not a bracket; a READY preceded the landed commit (the gate's chain `superleader/land_gate.py:110-147`) | The sha the READY named; the payload's embedded sha `7a72b5efe8b5…` (`studies/git27-wave250-landing-1212.md:182`) does not resolve in this clone (`git cat-file -t` fails, measured) and is not the landed commit (F5) |
| E6 | Landed commit = pushed tip content | `121bf4472ae254827d6eaf431052b92014f59164`, committer 2026-12-13T03:28:39Z, parent `33bf11e` (git6), 1 file, 186 insertions, ancestor of HEAD, blob == HEAD blob (`32da5534…`, measured equal this run) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes for `studies/git27-wave250-landing-1212.md`); position input for E8 | The push second; the builder's pre-squash bytes or commit split (branch tip absent, E2) |
| E7 | Cohort relay validity (23 seats) | 21 seconds validate (>= filing, <= landed commit); git32's 02:27:17Z predates its filing 02:52:32Z by 1515 s and is its predecessor row's second (`t_261213021032a8729c`, `studies/git32-wave252-landing-1212.md:119,163`, same sha `8051b83c575f`); git6 relays none | B (relay) + D (decode) + M (commits) | The relay fault wave250 ranked first persists at cohort scale, now 1 invalid + 1 missing of 23 instead of 2 invalid of 4; git27's own relay is among the 21 valid points | Git32's or git6's true READY seconds (NIC); therefore no READY->commit point is computed for those two seats this cut |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T03:32:51Z | B (brief) | Flip instant; commit->flip = 252 s; position 19 of 23 | The sha the LANDED note quotes (brief quotes none for git27; the only in-clone candidate carrying the file is `121bf44`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130224106a01d5` -> 1 line); brief relays no FIX for git27; payload's own CHECK legs record a green suite (`studies/git27-wave250-landing-1212.md:172-177`) | M (bounded negative) + A (legs) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Zero->recover context | probes 03:36:21Z + 03:39:10Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 03:42:26Z (D), 196 s after probe 2 | B + D | Replacement-driven refill: the study row was filed 196 s after the second probe, 562 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY | 02:24:10Z -> 03:12:36Z | **2906 s = 48m26s** (70.5% of row life) | D (E1 + E5) |
| SEEN+READY -> landed commit | 03:12:36Z -> 03:28:39Z | **963 s = 16m03s** (79.3% of READY->done) | D (E5 + E6) |
| landed commit -> hub done | 03:28:39Z -> 03:32:51Z | **252 s = 4m12s** | D (E6 + E8) |
| READY -> LANDED (done) | **1215 s = 20m15s, a point** | 963 + 252 | D (E5 + E6 + E8) |
| filed -> LANDED (row age) | 02:24:10Z -> 03:32:51Z | **4121 s = 68m41s** | D (E1 + E8) |

The two READY->done legs have different owners (pre-commit lander queue; post-commit flip drain) and are reported separately, never pooled into a single invented point. Unlike the subject's own wave250 audit — where no READY second was relayed and READY->done could only be bracketed 128-700 s (`studies/git27-wave250-landing-1212.md:26,54-64`) — the relayed second here validates, so both legs are points.

## Cohort table — wave255 twenty-three allocated seats, one first-parent chain with one interleaved commit

Tier M commit columns replayed this run at HEAD `d55de4e`; tier B `done_at` and SEEN+READY seconds are this row's fill23 brief allocation (2026-12-13); filed is D (row-id decode); READY->commit and lag derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. Sorted by landed commit; allocated commit order == flip order 23/23. The chain is the first-parent chain of HEAD with exactly one interleaved non-allocated commit (`34ddc68`, git1-wave246, 03:27:17Z) between git33 and git45, and one trailing non-allocated commit (`d55de4e`, git5-wave251) after git46 at HEAD. These twenty-three are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Filed (D) | SEEN+READY (B) | R->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---|---:|---|---:|
| 1 | git17 | `t_26121302362283bc2d` | `3eb76d1` | 03:25:37 | 02:36:22 | 03:10:24 | 913 | 03:31:45 | 368 |
| 2 | git10 | `t_2612130151474f1cc0` | `edb311b` | 03:25:54 | 01:51:47 | 03:10:44 | 910 | 03:31:48 | 354 |
| 3 | git50 | `t_261213023645615af2` | `637148c` | 03:26:03 | 02:36:45 | 03:10:49 | 914 | 03:31:51 | 348 |
| 4 | git47 | `t_261213025252467e73` | `60cdbf8` | 03:26:34 | 02:52:52 | 03:11:07 | 927 | 03:31:55 | 321 |
| 5 | git33 | `t_2612130224126ac4c5` | `96ff4f9` | 03:26:59 | 02:24:12 | 03:11:22 | 937 | 03:31:59 | 300 |
| 6 | git45 | `t_26121302524961211b` | `9d92690` | 03:27:23 | 02:52:49 | 03:11:33 | 950 | 03:32:09 | 286 |
| 7 | git35 | `t_261213022413839ccb` | `6d68496` | 03:27:33 | 02:24:13 | 03:11:37 | 956 | 03:32:12 | 279 |
| 8 | git12 | `t_261213023614e7ef3e` | `2a6e468` | 03:27:39 | 02:36:14 | 03:11:39 | 960 | 03:32:16 | 277 |
| 9 | git32 | `t_2612130252325b7b8f` | `e54b0c1` | 03:27:45 | 02:52:32 | 02:27:17 invalid (E7) | — | 03:32:24 | 279 |
| 10 | git42 | `t_261213023642a74a90` | `18d0a95` | 03:27:52 | 02:36:42 | 03:11:57 | 955 | 03:32:26 | 274 |
| 11 | git19 | `t_2612130236266b5924` | `8886378` | 03:27:57 | 02:36:26 | 03:12:10 | 947 | 03:32:29 | 272 |
| 12 | git29 | `t_261213023639c72a1a` | `38e8a5b` | 03:28:03 | 02:36:39 | 03:12:17 | 946 | 03:32:31 | 268 |
| 13 | git13 | `t_261213023616f1752f` | `22c681c` | 03:28:07 | 02:36:16 | 03:12:21 | 946 | 03:32:33 | 266 |
| 14 | git20 | `t_2612130236270402dd` | `0dcf97b` | 03:28:11 | 02:36:27 | 03:12:26 | 945 | 03:32:35 | 264 |
| 15 | git16 | `t_2612130236216edeba` | `ee25ab8` | 03:28:15 | 02:36:21 | 03:12:29 | 946 | 03:32:38 | 263 |
| 16 | git40 | `t_2612130252416a2ccb` | `087ed4d` | 03:28:17 | 02:52:41 | 03:12:30 | 947 | 03:32:40 | 263 |
| 17 | git9 | `t_261213015145173538` | `aeb8f92` | 03:28:24 | 01:51:45 | 03:12:32 | 952 | 03:32:43 | 259 |
| 18 | git6 | `t_261213021025507b66` | `33bf11e` | 03:28:35 | 02:10:25 | — missing (E7) | — | 03:32:48 | 253 |
| 19 | **git27 (this seat)** | **`t_2612130224106a01d5`** | **`121bf44`** | **03:28:39** | **02:24:10** | **03:12:36** | **963** | **03:32:51** | **252** |
| 20 | git38 | `t_261213025238934b96` | `d006acb` | 03:28:50 | 02:52:38 | 03:12:37 | 973 | 03:32:56 | 246 |
| 21 | git15 | `t_261213023619b25dba` | `ca592ce` | 03:28:57 | 02:36:19 | 03:12:41 | 976 | 03:32:59 | 242 |
| 22 | git14 | `t_261213023618b28966` | `8cbbe92` | 03:29:07 | 02:36:18 | 03:12:42 | 985 | 03:33:02 | 235 |
| 23 | git46 | `t_261213025250de4eea` | `d3a85a9` | 03:29:13 | 02:52:50 | 03:12:49 | 984 | 03:33:04 | 231 |

Derived cohort numbers (all stdlib, this run): allocated commit span **216 s** (03:25:37Z-03:29:13Z), flip span **79 s** (03:31:45Z-03:33:04Z), span difference **-137 s**; dwell (last allocated commit -> first flip) **152 s**; lags n=23, min 231 s, max 368 s, band 137 s = the span difference, position arithmetic not seat speed. Valid READY->commit n=21, min 910 s, max 985 s, band 75 s, median 947 s; valid READY seconds span 145 s (03:10:24Z-03:12:49Z). Git27's tail+dwell+flush = 34 + 152 + 66 = 252 s (lag, verified). Git6's READY->done is the bracket [253, 4943] s (commit->flip point + filed->done); git32's is [279, 2392] s on the same construction. All twenty-three landed commits: exactly one per row in `--all`, ancestors of HEAD (measured this run); all twenty-three payloads are `studies/<seat>-wave24x/25x-landing-1212.md` single files.

Cross-wave comparison (same decomposition): wave255/fill23 — commit span 216 s, flip span 79 s, dwell 152 s, lags 231-368 s on span difference -137 s, valid READY->commit 910-985 s; wave250/fill4e — commit span 12 s, flip span 9 s, dwell 115 s, lags 124-128 s on -3 s, no valid READY points (`studies/git27-wave250-landing-1212.md:77-79`). Dwell stays in a 115-152 s band across waves while commit spans swing 12-216 s: the lander's post-commit wait is the stable pacing number; the lag band is span construction, not seat speed, at every size.

## Payload audit — what the subject commit actually changed

`git show 121bf44` (M, this run): one file, `studies/git27-wave250-landing-1212.md`, 186 insertions, no other path. The payload is itself a landing audit (of wave250's subject row `t_2612130201046558f1`); this cut therefore audits a study of a landing, and its subject row's own evidence legs are graded in E4/E9 above rather than re-derived. Its CHECK legs record the payload's suite tail `5093 passed, 4 skipped, 312 xfailed` (`studies/git27-wave250-landing-1212.md:172-177`, A-tier text inside the blob). Its READY stanza names branch `burst/t_2612130224106a01d5` at sha `7a72b5efe8b5…` and states the line lands in a follow-up commit (`studies/git27-wave250-landing-1212.md:182`); measured this run, that object does not resolve in this clone and is not the landed commit `121bf44` — the builder sha survives as a string, not as evidence (F5).

## Findings

**F1 — Git27's READY relay validates this wave, so its latency is a point — the first point this seat has measured for its own row.** READY 03:12:36Z is 2906 s after filing and 963 s before the landed commit; READY->done = 1215 s, split 963 s queue + 252 s flip. In wave250 the same seat could only bracket (128-700 s) because no second was relayed (`studies/git27-wave250-landing-1212.md:26`). Presence improved; keying, per F2, did not finish improving.

**F2 — The wave250 lesson-1 fault persists in the cohort: 1 invalid predecessor relay + 1 missing, of 23.** Git32's relayed second and sha (02:27:17Z, `8051b83c575f`) predate its filing (02:52:32Z) by 1515 s and are exactly the SEEN+READY/sha of git32's previous row (`t_261213021032a8729c`, `studies/git32-wave252-landing-1212.md:119,163,414`). Git6 relays no second at all. Wave250 measured 2 invalid of 4 and ranked the row-id validation (READY >= filing decode) first at 25/25 (`studies/git27-wave250-landing-1212.md:109,115`); two waves later the brief generator still posts a predecessor's second under a new row id. The other 21 relays validate — so the check would now be a one-line filter with a 21/23 pass rate to show for it, not a rewrite.

**F3 — The READY->commit leg is a queue, tight and seat-independent; the lag band is span arithmetic, again.** Valid READY->commit runs 910-985 s (band 75 s, median 947 s) across seats whose filings span 01:51:45Z-02:52:52Z and whose payloads differ in kind; git27's 963 s sits inside the band. Commit->flip lags run 231-368 s, band exactly the -137 s span difference (flip span 79 s - commit span 216 s); position 1 pays the 216 s tail, position 23 pays none, dwell (152 s) is identical for all by construction. No per-seat speed reading survives either leg.

**F4 — Filed->READY is 70.5% of this row's life and its claim/build split is NIC.** 2906 s from filing (02:24:10Z) to READY, against 1215 s READY->done. Inside the 2906 s sit claim (E2 NIC), possible mirror recovery (E3 NIC), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second.

**F5 — First-try is a bounded negative; no FIX traffic is relayed for this row, and the embedded READY sha does not resolve.** Exactly one commit in `--all` names the subject row (and exactly one per cohort row, 23/23); the brief relays no FIX for git27. Consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here. The payload's own READY sha `7a72b5efe8b5…` fails `git cat-file -t` in this clone (measured), as do both shas this brief relays for cohort seats (git10 `b099be323ab1`, git32 `8051b83c575f` — the latter being the predecessor row's sha, E7). A sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** Probe 03:36:21Z read 197 s after the last flip (03:33:04Z) and probe 03:39:10Z 366 s after it (169 s after probe 1), both OPEN=0 with the identical zero-set; this study row was filed 196 s after the second probe. Same shape as wave250 (filed 139 s after probe 2, `studies/git27-wave250-landing-1212.md:99`). The refill latency from second probe (139-196 s across these two waves) is stable; OPEN=0 between flip and refill is the pipeline's steady state, not a stall.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the relay validation wave250 ranked first into the brief generator, as code: drop or flag any relayed SEEN+READY second that predates its row-id filing decode, matched by exact row id.** Wave255 measures the fault still live: git32's relayed 02:27:17Z/`8051b83c575f` belongs to its predecessor row and predates filing by 1515 s (F2), exactly the wave250 fault (2 of 4 then, 1 invalid + 1 missing of 23 now). One decode compare per line in the generator, not in a study note, and the next wave's READY latencies are points or honest brackets — never a predecessor's second under a new row id. Form changed from note to generator code, so N is not the unchanged-repeat 2 wave250 gave its scanner. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote the span difference and dwell before any lag comparison; report READY->commit and commit->flip as separate legs.** Wave255: -137 s (79 - 216), dwell 152 s, lags 231-368 s (F3); valid READY->commit 910-985 s is the lander queue, not build time. One subtraction kills the per-seat speed reading at every cohort size. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Stop relaying builder shas that do not survive in the clone; carry branch + suite legs in the blob and pin the landed sha from git.** Wave255 measures 3 of 3 checked shas absent: the payload's embedded `7a72b5efe8b5…`, git10's relayed `b099be323ab1`, git32's relayed `8051b83c575f` (F5, E7). Relaying the string preserves no evidence; the landed commit `121bf44` is recoverable from the row id alone. | 4 | 4 | 5 | 4 | 3 | **20** |
| 4 | **Carry the claim/BURST-404 second into the allocation line.** The subject's filed->READY leg is 70.5% of its life (F4) with claim and mirror legs NIC (E2/E3); without the claim second that leg cannot split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — implement the relay validation in the generator.** Wave250's disposition of it (ranked first, left as a note) is precisely why F2 still measures it live two waves later; S02 bars a third unchanged retry, so the form changes from study-note lesson to generator code with the decode compare, falsifiable next wave by counting invalid relays (wave255 baseline: 1 invalid + 1 missing of 23). Lesson 2 (23) is the reporting discipline that keeps the resulting points honest; it does not substitute for lesson 1.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the subject's READY second (03:12:36Z), flip second (03:32:51Z) and both probes are brief-relayed (B-tier). If either relayed second is off, the 963 s / 252 s point legs move with it; no in-clone clock contradicts them, and both validate against filing and commit order.
- The git32 predecessor-attribution (E7/F2) rests on payload-internal statements (`studies/git32-wave252-landing-1212.md:119,163,414`) plus the decode inequality; if the decode convention were wrong for burst rows, the attribution falls — but the same decode is validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and used by every predecessor cut.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The cohort is the twenty-three allocated seats, not a complete drain census: the first-parent chain also carries git1 (`34ddc68`, interleaved) and git5 (`d55de4e`, trailing at HEAD), whose rows this brief does not allocate.
- Open counts are B-tier (per-seat OPEN=0 from two probes 169 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1167 (cycle255) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill23 brief: twenty-three-seat allocation with `done_at` seconds (git27 2026-12-13T03:32:51Z) and SEEN+READY relays (git27 03:12:36Z; git10 sha `b099be323ab1`; git32 02:27:17Z sha `8051b83c575f`); probes 03:36:21Z + 03:39:10Z OPEN=0 each; scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E4, E5, E7, E8, E10, cohort table, F1, F2, F6 |
| S2 | Landed commits replayed this run at HEAD `d55de4e`: `121bf44` (git27, +186, parent `33bf11e`) and the twenty-two cohort commits in §Cohort — one first-parent chain 2026-12-13T03:25:37Z-03:29:13Z with one interleaved non-allocated commit (`34ddc68` git1) and one trailing (`d55de4e` git5), all ancestors of HEAD, subject blob equal to HEAD blob | 2026-12-13 | tool (60d) | E6, E9, cohort table, F3, F5 |
| S3 | Subject payload at HEAD: `studies/git27-wave250-landing-1212.md` — STUDY note `:12-20`, READY->done bracket `:26,54-64`, cohort method `:77-79`, CHECK legs `:172-177`, READY stanza `:182` (sha `7a72b5efe8b5…`, fails `git cat-file -t` this run) | 2026-12-13 | tool (60d) | E5, E9, Payload audit, F1, F5, lesson 1 baseline |
| S4 | Predecessor-row evidence for git32's misattributed relay: `studies/git32-wave252-landing-1212.md:119,163,414` (subject `t_261213021032a8729c`, SEEN+READY 02:27:17Z, builder sha `8051b83c575f`, done 02:43:41Z) | 2026-12-13 | tool (60d) | E7, F2, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha12 from branch head) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:110-147` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match; `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, E9 form |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:24:10Z; this row -> 2026-12-13T03:42:26Z; git32 row -> 02:52:32Z | 2026-12-10 | method (2y) | E1, E7, E10, lesson 1 |
| S8 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S8 = 8 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound and share (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git27-wave255-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave255-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave255-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130224106a01d5 --oneline` (1 line); `git rev-parse 121bf44:studies/git27-wave250-landing-1212.md` == `git rev-parse HEAD:studies/git27-wave250-landing-1212.md`; `git cat-file -t 7a72b5efe8b54005da00a5092ad7b69035dae32b` (fails, F5); `git show-ref --heads` (subject branch absent)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `d55de4e`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave255-landing-1212.md
36
# >=5 dated sources verified (8 sources S1-S8 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git27-wave255-landing-1212.md
studies/git27-wave255-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 16 dated matches (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_2612130224106a01d5 --oneline
121bf44 SL-GOAL study git27-wave250-landing-1212 [fill4e] (burst agent git27, row t_2612130224106a01d5)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse 121bf44:studies/git27-wave250-landing-1212.md ; git rev-parse HEAD:studies/git27-wave250-landing-1212.md
32da5534a5d14aca422a00a2165689658a3711d7
32da5534a5d14aca422a00a2165689658a3711d7
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t 7a72b5efe8b54005da00a5092ad7b69035dae32b
fatal: git cat-file: could not get object info
# payload-embedded builder sha absent in clone (F5)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.80s (0:01:26)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213034226c65250` @ `62300f3c938256eec327ecf0f66e72127da0e8e9` — the first commit that carried this file alone; this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F5's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **36** >= 5; freshness exit 0 `dated=16 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 86.80s` (checker sub-agent run, exit 0). Subject landed commit `121bf4472ae254827d6eaf431052b92014f59164` (git-measured, ancestor of HEAD, blob-equal, single file +186). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git27-wave255-landing-1212.md (new — this file only)
