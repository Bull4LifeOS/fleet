# git27 wave263 landing 1212: subject row t_261213044730684f3d done 2026-12-13T05:37:17Z — READY->done bracketed 352-2987 s because the relayed SEEN+READY 03:55:16Z predates filing 04:47:30Z by 3134 s (commit->done 352 s is the one point leg), position 19 of 22 in both commit and flip order, and a cohort relay regression: 6 of 22 relayed seconds validate (>= filing), 16 predate filing, after wave259 measured 25 of 25 clean

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git27-wave263-landing-1212` · Seat: git27 · This row: `t_261213054426370cc0` (fill22c, cycle263 replacement, filed 2026-12-13T05:44:26Z by row-id decode) · Subject row: `t_261213044730684f3d` (SL-GOAL study git27-wave259-landing-1212 [fill25], filed 2026-12-13T04:47:30Z by row-id decode; hub done 2026-12-13T05:37:17Z per this row's fill22c brief) · Landed commit in clone: `d933058ee26e70f5ee62f0b18f6e153cfb99ec5f` (git-measured, parent `50e6bff` = git19 wave259 commit, ancestor of HEAD at this freeze, blob equal to HEAD's blob for its one file) · No READY sha relayed for git27 in the brief, and the sha embedded in the payload (`studies/git27-wave259-landing-1212.md:194`) does not resolve in this clone (E5, F5)

FILES: studies/git27-wave263-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git27-wave263-landing-1212.md` is absent from this worktree before this row's first write, and no `wave263` file of any seat was present in `studies/` (`glob studies/*263*` -> 0 files; repo-wide grep `wave263` -> 0 matches before this file). The fill22c brief allocates this slug to seat git27 alone, one distinct slug per seat for all twenty-two seats. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern the wave259 predecessor cut followed (`studies/git27-wave259-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git27-wave263-landing-1212.md` answering one question: seat git27's just-landed row `t_261213044730684f3d` (the wave259 study, [fill25]) flipped done at 2026-12-13T05:37:17Z inside the burst_lander sweep (done_at 05:34:45Z-05:37:33Z) that zeroed the twenty-two seats below (leader probes 05:38:20Z + 05:41:04Z identical zero-set: OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, is the relayed SEEN+READY valid, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tiered-evidence, row-id-pairing, tail+dwell+flush and stand-down form come from this seat's subject payload `studies/git27-wave259-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) the wave259 cohort relayed clean (25/25 validate) and this wave263 cohort does not (6/22 validate, 16 predate filing) — the regression is the finding, not a repeat of the wave259 clean-relay claim; (b) git27's own relayed second (03:55:16Z) is invalid for this row (-3134 s vs filing) and is exactly its predecessor subject's second, so READY->done here is a bracket, not the wave259 point; (c) git27 sits at position 19 of 22, not position 1 of 25, so its lag is mostly flush over the first flip, not tail+dwell.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, wall freeze `date -u` 2026-12-13 (this run). Subject landed commit `d933058` resolves, is an ancestor of HEAD, parent `50e6bff` (git19 wave259 commit), 1 file, 198 insertions, blob equal to HEAD's blob (`856f5736…`). Exactly one commit in `--all` names the subject row. All twenty-two allocated rows replayed the same way (one commit each, all ancestors of HEAD); only 6 relayed SEEN+READY seconds validate (>= filing, <= landed commit: git11, git16, git17, git23, git29, git42); 16 predate their filing by 2199-3134 s. Valid READY->commit legs run 874-932 s (n=6, median 910.5 s); commit->done lags run 314-536 s (n=22). The five brief-relayed builder shas (git11 `0cbf4469448c`, git12 `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebf41659158`, git23 `a90de686449d`) and the payload's embedded `f1d9ad39…` all fail resolution in this clone (measured).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-one cohort commits (resolve, ancestor, parent, diff, blob equality, single-commit negative for FIX); (3) decode each filing from its row id, validate each relayed SEEN+READY second against it, and compute filed->commit, commit->done, tail/dwell/flush with stdlib `datetime`, grading every READY latency as a point only where the relay validates and as a bracket otherwise, splitting by fill/validity before any pooled number; (4) audit the subject payload's own READY stanza against the clone; (5) score the fleet lesson with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded a bracket for git27 and a point only for the 6 validating seats; first-try stated as a bounded negative; cohort table complete 22/22 with validity split; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git27's subject row `t_261213044730684f3d` — the fill25 study that audited landing wave259 (`studies/git27-wave259-landing-1212.md`, 198 lines) — was flipped done on the hub at 2026-12-13T05:37:17Z, 19th of the twenty-two seats zeroed in this sweep in both commit and flip order. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and does the cohort's relayed READY evidence validate — one wave after wave259 measured it clean?

Answer: READY->done is a bracket, 352-2987 s, because this row's fill22c brief relays a SEEN+READY second for git27 (03:55:16Z) that predates this row's filing (04:47:30Z) by 3134 s and therefore cannot be this row's READY second. The one point leg is landed-commit->done: 352 s (05:31:25Z -> 05:37:17Z). The cohort relay regressed: 16 of 22 seconds predate filing this wave, against 0 of 25 in wave259. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:30Z (D, row-id decode `t_261213044730684f3d`)
- SEEN+READY relayed for git27: 2026-12-13T03:55:16Z (B, does not validate: 3134 s before filing; it is the predecessor subject's second, E5/E7)
- Landed commit `d933058`: 2026-12-13T05:31:25Z (M, committer 2026-12-13T00:31:25-05:00)
- Wave263 flip window (twenty-two allocated seats): 2026-12-13T05:34:45Z-05:37:33Z (B, twenty-two quoted `done_at` seconds; subject 05:37:17Z)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 05:41:04Z, OPEN=0 each, identical zero-set (B, this row's fill22c brief)
- This study row filed: 2026-12-13T05:44:26Z (D, row-id decode `t_261213054426370cc0`), 202 s after the second probe
- This worktree HEAD: `068963b` (committer 2026-12-13T05:46:54Z), freeze by `date -u` 2026-12-13 (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:30Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the validity check every relayed second must pass (E5, E7) | When git27 claimed it |
| E2 | Claim / BURST-404 origin | n/p for git27 | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git27 (it relays BURST-404 seconds 04:10:26Z-04:10:47Z for the fill7e seats git16/git17/git29/git42 only), and the subject branch `burst/t_261213044730684f3d` has no local ref in this clone (0 matches in `git show-ref --heads`, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The mirror leg's timing; the brief's mirror traffic names other rows' briefs, not this row |
| E4 | SEEN note (pytest line) | form only; relayed combined second 03:55:16Z does not validate (B) | M (code form) + B (second) | SEEN is machine-posted immediately before READY on green with the pytest tail (`burst/supervisor.py:537-538`), so a valid fused SEEN+READY second would have the code's normal shape | The SEEN second for this row; the relayed second predates filing (E5), its pytest tail text or duration for this row is NIC (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) | at: relayed 2026-12-13T03:55:16Z (B) — invalid for this row, 3134 s before filing (E1); by: git27 (seat, commit subject); sha: n/p in this brief for git27 (hub form would be `READY <branch> <sha12>`, `burst/supervisor.py:538`, `superleader/ready_note.py:48-65`) | B (relay, invalid) + D (decode) + M (code form) | The relay as stated cannot be this row's READY; the exact second 03:55:16Z is the SEEN+READY of the predecessor subject `t_261213034226c65250` (`studies/git27-wave259-landing-1212.md:1,31,73`), i.e. a predecessor's second carried under the successor row id; hence READY->done is a bracket (352-2987 s), not a point | The subject's true READY second or the sha it named; the payload's embedded sha `f1d9ad3925117e73d51d8ba87d16375b530a64ff` (`studies/git27-wave259-landing-1212.md:194`) does not resolve in this clone (`git cat-file -t` fails, measured) and is not the landed commit (F5) |
| E6 | Landed commit = pushed tip content | `d933058ee26e70f5ee62f0b18f6e153cfb99ec5f`, committer 2026-12-13T05:31:25Z, parent `50e6bff` (git19 wave259 commit), 1 file, 198 insertions, ancestor of HEAD, blob == HEAD blob (`856f5736ab0b742b9f236c79b6dadf9fe6e043e5`, measured equal this run) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes for `studies/git27-wave259-landing-1212.md`); position input for E8 | The push second; the builder's pre-squash bytes or commit split (branch tip absent, E2) |
| E7 | Cohort relay validity (22 seats) | 6 seconds validate (>= filing, <= landed commit; git11, git16, git17, git23, git29, git42); 16 predate filing by 2199-3134 s; 12 of the 16 invalid seconds are verbatim the predecessor payload's title-line SEEN+READY for the same seat (measured grep this run, e.g. git27 `studies/git27-wave259-landing-1212.md:1`, git13 `studies/git13-wave259-landing-1212.md:1`, git24 `studies/git24-wave259b-landing-1212.md:1`) | B (relay) + D (decode) + M (commits, titles) | The relay fault measured in wave255 (1 invalid + 1 missing of 23, `studies/git27-wave255-landing-1212.md:50,109`) and absent in wave259 (0 invalid, 0 missing of 25, `studies/git27-wave259-landing-1212.md:109`) is back at cohort scale: 16 invalid of 22; git27's own relay is among the invalid | Which generator step re-used predecessor seconds (NIC — no generator commit is named in the brief); the 4 invalid seconds whose predecessor titles use a different format are graded invalid by decode alone |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T05:37:17Z | B (brief) | Flip instant; commit->flip = 352 s (the bracket's lower bound); position 19 of 22 | The sha the LANDED note quotes (brief quotes none for git27; the only in-clone candidate carrying the file is `d933058`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213044730684f3d` -> 1 line); brief relays no FIX for git27; payload's own CHECK legs record a green suite (`studies/git27-wave259-landing-1212.md:187-189`) | M (bounded negative) + A (legs) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Zero->recover context | probes 05:38:20Z + 05:41:04Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 05:44:26Z (D), 202 s after probe 2 | B + D | Replacement-driven refill: the study row was filed 202 s after the second probe, 429 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY (relayed) | 04:47:30Z -> 03:55:16Z | **-3134 s — invalid, not a leg** | D (E1 + E5) |
| filed -> landed commit | 04:47:30Z -> 05:31:25Z | **2635 s = 43m55s** (88.2% of row life) | D (E1 + E6) |
| landed commit -> hub done | 05:31:25Z -> 05:37:17Z | **352 s = 5m52s** | D (E6 + E8) |
| READY -> LANDED (done) | **bracket 352-2987 s** (true READY unknown, bounded by filing and landed commit) | lower = commit->done; upper = filed->done | D (E1 + E6 + E8) |
| filed -> LANDED (row age) | 04:47:30Z -> 05:37:17Z | **2987 s = 49m47s** | D (E1 + E8) |

The naive relay->done subtraction (05:37:17Z - 03:55:16Z = 6121 s) is never quoted: it prices a predecessor row's READY against this row's flip. Both bracket legs are points (filed->commit and commit->done are measured/relayed endpoints); only the split at the true READY second is NIC, because the relayed second fails the filing check (E5) and hub note seconds are dropped in-tree (`burst/supervisor.py:102-106`).

## Cohort table — wave263 twenty-two allocated seats, one landed chain in this clone

Tier M commit columns replayed this run at HEAD `068963b`; tier B `done_at` and SEEN+READY seconds are this row's fill22c brief allocation (2026-12-13); filed is D (row-id decode); READY->commit, lag and validity derived (M+B+D). Pairs are matched by the row id inside each commit subject, never by time proximity. Sorted by landed commit; allocated commit order == flip order 22/22. The twenty-two are the allocated zeroed seats, not a claimed complete drain census; the same first-parent chain in this clone also carries the wave259b/wave257/wave255 predecessor commits replayed in §Cross-wave.

| Pos | Seat | Fill | Row id | Landed commit | Commit UTC (M) | Filed (D) | SEEN+READY relay (B) | Valid | R->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---|---|---|---:|---|---:|
| 1 | git11 | fill25 | `t_261213044712759cb2` | `b25942e` | 05:26:03 | 04:47:12 | 05:10:31 | yes | 932 | 05:34:45 | 522 |
| 2 | git29 | fill7e | `t_2612130410229683fc` | `5a0a422` | 05:26:14 | 04:10:22 | 05:10:47 | yes | 927 | 05:34:56 | 522 |
| 3 | git16 | fill7e | `t_261213041018441ccf` | `1adf4f9` | 05:26:21 | 04:10:18 | 05:10:58 | yes | 923 | 05:35:02 | 521 |
| 4 | git15 | fill25 | `t_261213044720171f78` | `c255ac3` | 05:26:26 | 04:47:20 | 03:59:46 | no (-2854) | — | 05:35:09 | 523 |
| 5 | git12 | fill23 | `t_26121304471483fad5` | `82e44d6` | 05:26:38 | 04:47:14 | 03:56:04 | no (-3070) | — | 05:35:14 | 516 |
| 6 | git20 | fill23 | `t_261213044725155f66` | `6176dfe` | 05:26:45 | 04:47:25 | 03:56:19 | no (-3066) | — | 05:35:19 | 514 |
| 7 | git23 | fill10b | `t_26121304545490f3ed` | `34b338c` | 05:26:48 | 04:54:54 | 05:11:51 | yes | 897 | 05:35:24 | 516 |
| 8 | git17 | fill7e | `t_261213041020ae708b` | `73d5dae` | 05:26:54 | 04:10:20 | 05:11:56 | yes | 898 | 05:35:32 | 518 |
| 9 | git22 | fill25 | `t_26121304472832f0a0` | `9034843` | 05:27:03 | 04:47:28 | 04:10:49 | no (-2199) | — | 05:35:38 | 515 |
| 10 | git32 | fill23 | `t_26121304473328c672` | `7cad736` | 05:27:05 | 04:47:33 | 03:55:51 | no (-3102) | — | 05:35:44 | 519 |
| 11 | git35 | fill23 | `t_261213044737377d65` | `ba6181b` | 05:27:18 | 04:47:37 | 03:57:05 | no (-3032) | — | 05:36:14 | 536 |
| 12 | git42 | fill7e | `t_261213041023703e1b` | `2ebede2` | 05:27:23 | 04:10:23 | 05:12:49 | yes | 874 | 05:36:19 | 536 |
| 13 | git14 | fill25 | `t_2612130447179f6f88` | `aaf15d8` | 05:27:28 | 04:47:17 | 04:01:54 | no (-2723) | — | 05:36:24 | 536 |
| 14 | git13 | fill25 | `t_2612130447168204c7` | `bbc1443` | 05:28:54 | 04:47:16 | 04:01:01 | no (-2775) | — | 05:36:36 | 462 |
| 15 | git26 | fill10b | `t_2612130454595bf942` | `d504b47` | 05:29:30 | 04:54:59 | 04:15:49 | no (-2350) | — | 05:36:43 | 433 |
| 16 | git28 | fill10b | `t_261213045501ebcfd6` | `da576c3` | 05:29:54 | 04:55:01 | 04:12:50 | no (-2531) | — | 05:36:52 | 418 |
| 17 | git25 | fill10b | `t_261213045457c532d1` | `56bdbbc` | 05:30:15 | 04:54:57 | 04:13:28 | no (-2489) | — | 05:37:00 | 405 |
| 18 | git19 | fill25 | `t_2612130447248789dc` | `50e6bff` | 05:31:01 | 04:47:24 | 03:55:34 | no (-3110) | — | 05:37:11 | 370 |
| 19 | **git27 (this seat)** | fill25 | **`t_261213044730684f3d`** | **`d933058`** | **05:31:25** | **04:47:30** | **03:55:16** | **no (-3134)** | **— bracket** | **05:37:17** | **352** |
| 20 | git30 | fill10b | `t_261213045502efdf77` | `c1b461f` | 05:31:41 | 04:55:02 | 04:12:25 | no (-2557) | — | 05:37:22 | 341 |
| 21 | git33 | fill23 | `t_261213044735117407` | `10c1512` | 05:32:06 | 04:47:35 | 03:56:32 | no (-3063) | — | 05:37:29 | 323 |
| 22 | git24 | fill10b | `t_261213045456e8f5b1` | `16f4ea0` | 05:32:19 | 04:54:56 | 04:14:44 | no (-2412) | — | 05:37:33 | 314 |

Derived cohort numbers (all stdlib, this run): allocated commit span **376 s** (05:26:03Z-05:32:19Z), flip span **168 s** (05:34:45Z-05:37:33Z), span difference **-208 s**; dwell (last allocated commit -> first flip) **146 s**; lags n=22, min 314 s, max 536 s, band 222 s = the span difference plus position arithmetic. Git27's tail+dwell+flush = 54 + 146 + 152 = 352 s (lag, verified: tail = last commit 05:32:19Z - own commit 05:31:25Z; flush = own flip 05:37:17Z - first flip 05:34:45Z). Valid READY->commit n=6, min 874 s, max 932 s, band 58 s, median 910.5 s — a tight cluster, but it is the validating minority only; the other 16 seats have no READY->commit point this wave. Validity by fill: fill25 1/7 (git11 only), fill23 0/5, fill7e 4/4, fill10b 1/6 (git23 only). All twenty-two landed commits: exactly one per row in `--all`, ancestors of HEAD (measured this run).

Cross-wave comparison (same decomposition): wave263/fill22c — commit span 376 s, flip span 168 s, dwell 146 s, lags 314-536 s on span difference -208 s, valid READY->commit 874-932 s (n=6 of 22); wave259/fill25 — commit span 110 s, flip span 73 s, dwell 139 s, lags 212-249 s on span difference -37 s, valid READY->commit 951-1817 s bimodal by fill (n=25 of 25, `studies/git27-wave259-landing-1212.md:99-101`); wave255/fill23 — commit span 216 s, flip span 79 s, dwell 152 s, lags 231-368 s, valid READY->commit 910-985 s (n=21 of 23). Dwell stays in a 139-152 s band across three waves while relay validity swings 21/23 -> 25/25 -> 6/22: the lander's post-commit wait is stable, the relay is not.

## Payload audit — what the subject commit actually changed

`git show d933058` (M, this run): one file, `studies/git27-wave259-landing-1212.md`, 198 insertions, no other path. The payload is itself a landing audit (of wave259's subject row `t_261213034226c65250`); this cut therefore audits a study of a study of a landing, and its subject row's own evidence legs are graded in E4/E9 above rather than re-derived. Its CHECK legs record the payload's suite tail `5093 passed, 4 skipped, 312 xfailed` (`studies/git27-wave259-landing-1212.md:187-189`, A-tier text inside the blob). Its READY stanza names branch `burst/t_261213044730684f3d` at sha `f1d9ad3925117e73d51d8ba87d16375b530a64ff` and states the line lands in a follow-up commit (`studies/git27-wave259-landing-1212.md:194`); measured this run, that object does not resolve in this clone and is not the landed commit `d933058` — the builder sha survives as a string, not as evidence (F5).

## Findings

**F1 — The cohort relay regressed to the worst validity in this seat's series: 6 of 22 validate, 16 predate filing.** Measured progression: wave250 2 invalid of 4 (`studies/git27-wave250-landing-1212.md:1`); wave255 1 invalid + 1 missing of 23 (`studies/git27-wave255-landing-1212.md:50,109`); wave259 0 invalid, 0 missing of 25 (`studies/git27-wave259-landing-1212.md:109`); wave263 16 invalid of 22, every one predating its row-id filing by 2199-3134 s. Git27's own relay is the cohort's most negative (-3134 s) and is verbatim its predecessor subject's second (`studies/git27-wave259-landing-1212.md:1,31`); 12 of the 16 invalid seconds match the same seat's predecessor payload title line exactly (E7). Validity splits cleanly by relay source, not by seat speed: the 6 validating seconds all sit in 05:10:31Z-05:12:49Z (own-wave cluster), the 16 invalid in 03:55:16Z-04:15:49Z (predecessor cluster). Wave259 ranked a coded generator assertion first (24/25, `studies/git27-wave259-landing-1212.md:127`); wave263 measures that no such gate held — the clean wave259 outcome was not locked in.

**F2 — Position 19 in both orders; git27's lag is position arithmetic, mostly flush.** Its commit (05:31:25Z) and flip (05:37:17Z) are both 19th of 22; commit order == flip order 22/22. Its 352 s lag = 54 s tail (to the last commit) + 146 s dwell + 152 s flush (after the first flip) — the flush, which wave259's position-1 subject paid 0 s of, is 43% of this lag. No per-seat speed reading survives: lags run 314-536 s on a -208 s span difference with a 146 s dwell common to all.

**F3 — READY->done for git27 is a bracket, and the naive number is a fabrication trap.** The relayed point would give 6121 s by pricing the predecessor subject's READY (03:55:16Z, valid for `t_261213034226c65250`) against this row's flip. The defensible statement is bracket 352-2987 s (commit->done point to filed->done point), filed->commit 2635 s (88.2% of row life) being the leg no headline quotes. The same grading removes 16 of 22 cohort seats from any READY->commit point this wave — a pooled median over the 6 survivors (910.5 s) describes the own-wave-relay minority only, not the cohort.

**F4 — The validating minority is tight; the invalid majority is the cohort.** Valid READY->commit legs span only 874-932 s (band 58 s, n=6) against filed->READY gaps of 1017-3746 s for those seats — the queue leg, where it can be measured at all, is the stable leg this wave, as in wave255 (910-985 s, n=21). By fill, validity is fill7e 4/4 and near-zero elsewhere (fill25 1/7, fill23 0/5, fill10b 1/6): the relay source, which the brief already tags per seat, predicts validity better than any timing leg. Reporting the pooled 910.5 s without the 6/22 denominator would invert that.

**F5 — First-try is a bounded negative; every checked builder sha is absent again.** Exactly one commit in `--all` names the subject row (and exactly one per cohort row, 22/22); the brief relays no FIX for git27. Consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here. Builder shas checked against this clone: the payload's embedded `f1d9ad39…` and the five brief-relayed shas for git11 (`0cbf4469448c`), git12 (`1fc2c0d5987f`), git16 (`10e01287ecf8`), git20 (`bebf41659158`), git23 (`a90de686449d`) — 6 of 6 absent (`git cat-file -t` fails, measured). A sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone.

**F6 — The zero->recover cycle measured again; refill latency is the stable number.** Last flip 05:37:33Z; probe 1 at 05:38:20Z (47 s after it) and probe 2 at 05:41:04Z (211 s after it, 164 s after probe 1), both OPEN=0 with the identical zero-set; this study row was filed 202 s after probe 2. Same shape as wave259 (filed 196 s after probe 2, `studies/git27-wave259-landing-1212.md:119`) and wave255 (196 s). Refill latency from second probe (196-202 s across three waves) is stable while relay validity swings underneath it; OPEN=0 between flip and refill is the pipeline's steady state, not a stall.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — put the filing-validity assertion in the relay generator and test it red/green: drop or flag any relayed SEEN+READY second predating its exact row id's filing decode, before the allocation line ships.** Wave259 measured a clean 25/25 and ranked this first at 24/25 (`studies/git27-wave259-landing-1212.md:127,132`); wave263 measures 16 of 22 invalid, 12 verbatim predecessor seconds (F1/E7) — the clean outcome evaporated in one cycle because it was never gated. The check is one decode compare per relay line, falsifiable next wave by the invalid count (wave263 baseline 16/22, wave259 baseline 0/25), with a red fixture (a predecessor second under a successor row id) that must fail before the fix. S07: a fault corrected twice (wave255 note, wave259 clean-but-ungated) becomes a check, not a third note. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Grade every READY latency point-or-bracket at the relay, and never pool the survivors silently: invalid relays give the bracket [commit->done, filed->done], and any valid-subgroup median carries its n/N denominator.** Wave263: git27's naive 6121 s relay->done is a predecessor's READY priced against this flip (F3); the valid READY->commit median 910.5 s covers 6 of 22 seats (F4). One validity flag per allocation line (the decode compare in lesson 1) makes the grading mechanical instead of per-study. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Stop relaying builder shas that do not survive in the clone; carry branch + suite legs in the blob and pin the landed sha from git.** Wave263 measures 6 of 6 checked shas absent: the payload's embedded `f1d9ad39…` plus git11/git12/git16/git20/git23 (F5), after wave259 measured 4 of 4. Relaying the string preserves no evidence; the landed commit `d933058` is recoverable from the row id alone. Same lesson as wave259 rank 3, re-measured live — hence the lower N. | 4 | 4 | 5 | 4 | 2 | **19** |
| 4 | **Carry the claim/BURST-404 second into the allocation line for every seat, not only the fill7e seats.** Filed->commit is 88.2% of this row's life (F3) with claim and mirror legs NIC (E2/E3); this brief relays BURST-404 seconds for git16/git17/git29/git42 only. Without the claim second that leg cannot split into claim wait vs build for the other 18 seats. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — gate the relay, do not re-note it.** The series has now measured the same fault three ways (wave250 invalid, wave255 invalid+missing, wave259 clean, wave263 invalid at cohort scale). Wave259's clean 25/25 proved the check is passable; wave263's 16/22 proves an ungated clean wave does not persist. S02 bars a fourth unchanged note-form retry and S07 requires the check built red-then-green, so the form is a generator assertion keyed on the exact row id, falsifiable next wave against the 16/22 baseline. Lesson 2 (23) is the reporting discipline that keeps brackets honest until lesson 1 lands; it does not substitute for it.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the subject's flip second (05:37:17Z), both probes and every cohort relay are brief-relayed (B-tier). If a relayed flip second is off, the 352 s point leg and bracket bounds move with it; no in-clone clock contradicts them, and commit->flip order is identical 22/22.
- The validity grading (F1) rests on the row-id filing decode; if the decode convention were wrong for burst rows, the grading falls — but the same decode is validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and used by every predecessor cut, and the predecessor-second matches (E7) corroborate it independently of the decode.
- The mechanism behind the invalid relays (predecessor-second reuse at generation time) is NIC beyond the verbatim matches measured (E7): no generator commit is named in the brief, so "reuse" is a measurement of the strings, not a code claim about the generator.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The cohort is the twenty-two allocated seats, not a complete drain census: the brief's own READY-remainder note (~28 claimed READY pending at last scan) is not allocated here and its flips are not relayed.
- Open counts are B-tier (per-seat OPEN=0 from two probes 164 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1264 (cycle263) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief: twenty-two-seat allocation with `done_at` seconds (git27 2026-12-13T05:37:17Z) and SEEN+READY relays (git27 03:55:16Z; git11 sha `0cbf4469448c`; git16 sha `10e01287ecf8`; git23 sha `a90de686449d`); BURST-404 seconds for fill7e seats; probes 05:38:20Z + 05:41:04Z OPEN=0 each; scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E4, E5, E7, E8, E10, cohort table, F1, F5, F6 |
| S2 | Landed commits replayed this run at HEAD `068963b`: `d933058` (git27, +198, parent `50e6bff`) and the twenty-one cohort commits in §Cohort — allocated chain 2026-12-13T05:26:03Z-05:32:19Z, all ancestors of HEAD, subject blob equal to HEAD blob | 2026-12-13 | tool (60d) | E6, E9, cohort table, F2, F5 |
| S3 | Subject payload at HEAD: `studies/git27-wave259-landing-1212.md` — title relay 03:55:16Z `:1`, validity note `:26`, freeze `:31`, cohort table `:73`, clean-relay finding `:109`, CHECK legs `:187-189`, READY stanza `:194` (sha `f1d9ad39…`, fails `git cat-file -t` this run), ranked lesson 1 `:127,132` | 2026-12-13 | tool (60d) | E5, E7, E9, Payload audit, F1, F5, F6, lesson baselines |
| S4 | Predecessor cuts for the relay-fault baseline: `studies/git27-wave255-landing-1212.md:50,109` (1 invalid + 1 missing of 23) and `studies/git27-wave250-landing-1212.md:1,26` (2 READY seconds predating filing) | 2026-12-13 | tool (60d) | E7, F1, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha12 from branch head) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:110-147` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match; `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, E9 form |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T04:47:30Z; this row -> 2026-12-13T05:44:26Z; cohort filings in §Cohort | 2026-12-10 | method (2y) | E1, E7, E10, lesson 1 |
| S8 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S8 = 8 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound and share (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git27-wave263-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave263-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044730684f3d --oneline` (1 line); `git rev-parse d933058:studies/git27-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git27-wave259-landing-1212.md`; `git cat-file -t f1d9ad3925117e73d51d8ba87d16375b530a64ff` (fails, F5); `git show-ref --heads` (subject branch absent)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `068963b`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave263-landing-1212.md
36
# >=5 dated sources verified (8 sources S1-S8 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git27-wave263-landing-1212.md
studies/git27-wave263-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 16 dated matches (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213044730684f3d --oneline
d933058 SL-GOAL study git27-wave259-landing-1212 [fill25] (burst agent git27, row t_261213044730684f3d)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse d933058:studies/git27-wave259-landing-1212.md ; git rev-parse HEAD:studies/git27-wave259-landing-1212.md
856f5736ab0b742b9f236c79b6dadf9fe6e043e5
856f5736ab0b742b9f236c79b6dadf9fe6e043e5
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t f1d9ad3925117e73d51d8ba87d16375b530a64ff
fatal: git cat-file: could not get object info
# payload-embedded builder sha absent in clone (F5)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 4 warnings in 150.06s (0:02:30)
# suite green (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213054426370cc0` @ `b22017c0d02aac66af87adcd3b6bc0247dbfef2b` — the first commit that carried this file alone; this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F5's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **36** >= 5; freshness exit 0 `dated=16 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed, 4 warnings in 150.06s` (checker sub-agent run, exit 0). Subject landed commit `d933058ee26e70f5ee62f0b18f6e153cfb99ec5f` (git-measured, ancestor of HEAD, blob-equal, single file +198). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git27-wave263-landing-1212.md (new — this file only)
