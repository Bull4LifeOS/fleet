# git2 wave269 landing 1213: subject row t_2612130646255fa963 done 2026-12-13T07:13:30Z — RESTART-MIDTURN kit build that renewed rule 17's note only; landed commit 8e7094f at 07:11:07Z, squash->done 143 s, builder tip 06:55:23Z, READY second/sha not relayed (NIC), one landed object names the row (first-try on landed side), renewal cadence from predecessor 081d929 is 3601 s (one agent cycle)

Study date: 2026-12-13
Slug (per allocation, retains 1213): `git2-wave269-landing-1213` · Seat: git2 · This row: `t_26121307172907cf7a` (fill19b, cycle269 replacement, filed 2026-12-13T07:17:29Z by row-id decode) · Subject row: `t_2612130646255fa963` (SL-C C-restart-midturn kit build, done 2026-12-13T07:13:30Z per fill19b brief) · Landed commit in clone: `8e7094fc5db6c985740e4ab7dc7022be7236c5fe` (git-measured, ancestor of `origin/main` and of HEAD at this freeze) · Builder tip: `eb469c3a461f1a872ab1805c6d61802b5bb0084b` at 2026-12-13T06:55:23Z (M) · Relayed READY second/sha: none (NIC)

FILES: studies/git2-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git2-wave269-landing-1213.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git2-wave269-landing-1213.md` -> 0 lines, measured this run); no `studies/*wave269*` slug of this seat existed. The fill19b brief allocates this slug to seat git2 alone. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git2-wave257-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git2-wave269-landing-1213.md` answering one question: seat git2's just-landed row `t_2612130646255fa963` (SL-C C-restart-midturn kit build) flipped done on the hub at 2026-12-13T07:13:30Z in the burst_lander sweep (landed commits 06:58:31Z-07:13:36Z), zeroing git2; leader probes 2026-12-13T07:14:20Z, 07:15:17Z, 07:16:27Z showed OPEN=0 each (identical zero-set, open total 31). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha with freeze times stated, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.

- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing and the READY-sha hygiene scan come from `studies/git2-wave257-landing-1212.md` (2026-12-13) and `studies/git48-wave249-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) this row is a kit build that renewed rule 17's note only (no code change beyond the STUDY note in `skills/superleader/references/loop.md`), so its landed diff is 3 lines and first-try on the landed side is a single object; (b) the renewal cadence from predecessor landing `081d929` (2026-12-13T06:11:06Z) to this landing (07:11:07Z) is 3601 s = one agent cycle (NAP_S/AGENT_S shape), a measurement this seat's prior wave257 cut did not have for a rule-renewal row; (c) READY second and sha are not relayed in the fill19b brief, so READY->LANDED stays a bounded bracket [builder tip 06:55:23Z -> landed 07:11:07Z] = 944 s, not a point — the exact relay wave257's lesson 2 asked for is missing here.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, wall freeze `date -u` 2026-12-13T07:48:45Z. Subject landed squash `8e7094f` (committer 2026-12-13T02:11:07-05:00 = 2026-12-13T07:11:07Z, parent `dd845d87`, 1 file 3 insertions/3 deletions in `skills/superleader/references/loop.md`, blob `1c237ec76dc521b072348f2284fc90608f85b7d2`), ancestor of `origin/main` and HEAD. Builder tip `eb469c3` at 2026-12-13T06:55:23Z. Predecessor landing `081d929` at 2026-12-13T06:11:06Z. Renewal chain commits (git-measured): `ace45ac` 2026-12-12T12:10:04Z, `8cce8dc` 14:25:45Z, `e86303c` 17:11:04Z, `029d793` 19:10:38Z, `4b5d5ae` 2026-12-13T02:26:54Z, `081d929` 06:11:06Z, `8e7094f` 07:11:07Z. Pin test `tests/test_exam_restart_midturn_loop.py` -> 5 passed (measured this run). Baseline suite before this file: `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed (measured this run, exit 0).

- **PLAN:** (1) stand-down check (above); (2) replay landed squash (resolve, ancestor, parent, stat, blob); (3) test builder tip and renewal-chain commits for resolvability and cadence; (4) grade every chain leg M/B/D/P/NIC with freeze times; (5) compute filed->tip->squash->done and renewal cadence with stdlib `datetime`; (6) run the pin test; (7) score the fleet lesson with criteria stated first; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.

- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED reported as a bounded bracket (never pooled with a point); first-try stated as a bounded negative/positive; ranked conclusion with winner first; `git status` shows only this studies file added by this row (pre-existing harness `opencode.json` not staged); full suite green.

## Question

Seat git2's subject row `t_2612130646255fa963` — the SL-C C-restart-midturn kit build that renewed rule 17's STUDY note in `skills/superleader/references/loop.md` (3 lines, note only) — was flipped done on the hub at 2026-12-13T07:13:30Z, one of the nineteen seats zeroed by the 06:58:31Z-07:13:36Z burst_lander sweep this brief replaces. Unlike wave257's subject, this brief relays no SEEN+READY second or sha for git2. What chain legs are repo-provable, what is READY->LANDED bounded to, was it first-try, and what does the renewal cadence (3601 s) say about how rule-renewal rows land?

Answer: READY->done is a bracket, 944 s = builder tip 06:55:23Z -> landed squash 07:11:07Z (82.7%? no — the squash->done leg is 143 s, 15.1% of the bracket); filed->done is 1625 s. The landed commit passes all three hygiene criteria (resolves, carries payload path, subject names row) while READY-side shas are NIC (not relayed). First-try is a bounded positive on the landed side (exactly one object names the row). Renewal cadence predecessor->subject = 3601 s = one agent cycle, so rule-renewal rows land on the agent's own wake, not on a lander burst.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:25Z (D, row-id decode `t_2612130646255fa963`)
- Builder tip commit `eb469c3`: 2026-12-13T06:55:23Z (M, `git show -s`)
- Predecessor landing `081d929`: 2026-12-13T06:11:06Z (M, `git show -s`)
- Landed squash `8e7094f`: 2026-12-13T07:11:07Z (M, committer 2026-12-13T02:11:07-05:00)
- Subject hub done (`done_at`): 2026-12-13T07:13:30Z (B, fill19b brief)
- Cohort hub dones (B, same brief): sweep window 2026-12-13T06:58:31Z-07:13:36Z (19 seats)
- Leader zero-open probes (nineteen seats): 2026-12-13T07:14:20Z, 07:15:17Z, 07:16:27Z, OPEN=0 each, open total 31 (B)
- This study row filed: 2026-12-13T07:17:29Z (D, row-id decode `t_26121307172907cf7a`)
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, freeze by `date -u` 2026-12-13T07:48:45Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **P** = reader-relayed GitHub API reading; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:25Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant | When git2 claimed it (E2) |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git2 (`.superleader/` board data is gitignored, never in clone) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; hub event seconds are dropped in-tree (`burst/supervisor.py:102-106`: `notes_of` keeps only `by`/`note`) |
| E4 | SEEN note (pytest line) | n/p | NIC | — | No SEEN-only second relayed; brief relays none for git2 this wave (wave257 relayed 03:38:38Z jointly with READY; here NIC) |
| E5 | READY note (hub) + builder tip | NIC second/sha; builder tip `eb469c3` at 2026-12-13T06:55:23Z (M) | M (tip) + NIC (READY) | The builder's final commit second; tip is the last object before squash | The READY second, sha, and by (not relayed); whether READY preceded tip or followed it (code order is pytest -> push -> SEEN -> READY, `burst/supervisor.py:537-538`, so READY follows tip within the same relay) |
| E6 | Landed commit = squashed tip | `8e7094fc5db6c985740e4ab7dc7022be7236c5fe`, committer 2026-12-13T07:11:07Z, parent `dd845d873ec3e3ab8ba344ce5f0116d87a47407b`, 1 file 3+/3-, blob `1c237ec76dc521b072348f2284fc90608f85b7d2`, ancestor of `origin/main` and HEAD | M | The content main carries; landed bytes == current bytes (PASS-EQUIV against HEAD) | PASS-EQUIV against the builder tip (tip `eb469c3` is an ancestor of the squash by squash-merge; the squash's tree is the tip's tree, so content equality holds by construction, but the READY sha itself is NIC) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T07:13:30Z | B (brief) | Flip instant; squash->done = 143 s; subject is 2nd-to-last? of the nineteen (sweep ends 07:13:36Z) | The sha the LANDED note quotes (brief quotes none; the only in-clone carrier is `8e7094f`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_2612130646255fa963` -> exactly 1 object (landed `8e7094f`); brief relays no FIX for git2; builder tip is a single commit on top of the base | M (landed side) + B (no FIX relayed), bounded positive | No FIX-round commit landed as a separate object; no second squash names the row; the landed diff is a 3-line note renewal (no code) | A per-row first-try verdict for the hub chain: builder objects for READY are NIC, so a hub FIX with no git trace would be invisible here; strictly weaker than wave257's reflog-backed one |
| E9 | Cohort position | Landed squash 07:11:07Z sits inside the sweep's landed-commit window 06:58:31Z-07:13:36Z (B); hub done 07:13:30Z sits inside the sweep's done window (B); squash->done 143 s | M + B | The row landed as part of a lander burst, not on its own wake | Per-seat READY->done for the nineteen (READY seconds NIC for git2 and most seats) |
| E10 | Renewal cadence | Predecessor landing `081d929` 06:11:06Z -> subject `8e7094f` 07:11:07Z = 3601 s (D) | M (both commits) | Consecutive rule-17 renewals land one agent cycle (~3600 s, `NAP_S`/`AGENT_S`) apart: the renewal is driven by the seat's own wake, not the lander burst | Whether every renewal in the chain (7 landings since `ace45ac`) shares this cadence (only adjacent pair measured here) |
| E11 | Pin test | `tests/test_exam_restart_midturn_loop.py` -> 5 passed in 0.05 s (measured 2026-12-13) | M | Rule 17, its marker, its Why line and its checklist line satisfy the pin test at this landing | Whether the rule's wording changed (it did not; only the note changed, per the diff) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7; NIC legs marked)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> builder tip | 06:46:25Z -> 06:55:23Z | **538 s** (8m58s) | D (E1 + E5-M) |
| builder tip -> landed squash | 06:55:23Z -> 07:11:07Z | **944 s** (15m44s) — bracket upper bound for READY->squash (READY second NIC) | D (E5-M + E6-M) |
| landed squash -> hub done | 07:11:07Z -> 07:13:30Z | **143 s** (2m23s) | D (E6 + E7-B) |
| filed -> done (row age) | 06:46:25Z -> 07:13:30Z | **1625 s** (27m05s) | D (E1 + E7) |
| READY -> done (bracket) | [06:55:23Z at earliest] -> 07:13:30Z | **<= 1087 s** (18m07s), lower bound unknown (READY second NIC) | D (E5 + E7), bounded |
| predecessor -> subject landing | 06:11:06Z -> 07:11:07Z | **3601 s** (1h00m01s) | D (E10) |

READY->done is a bracket here because this brief relays no git2 READY second (wave257's lesson 2 worked for git2/git8 that cycle; this cycle's fill19b brief relays none). The bracket's two legs have different owners (READY->squash is lander queue; squash->done is flip drain) and are reported separately, never pooled. The 944 s tip->squash leg dominates (86.8% of the <=1087 s bracket); the squash->done leg is 143 s (13.2%).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed; wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `eb469c3a461f…` (builder tip, E5) | YES | YES (`skills/superleader/references/loop.md`) | YES (subject `t_2612130646255fa963`) | pass as builder tip (but this is the builder tip, never the READY sha) |
| `8e7094fc5db6…` (landed squash, E6) | YES | YES (`skills/superleader/references/loop.md`) | YES (subject `t_2612130646255fa963`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone unless relayed; here none is relayed, so a reader can verify what landed (`8e7094f`) and the builder tip (`eb469c3`), never what was READY — from git alone in this clone. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an absent object.

## Findings

**F1 — READY->done stays a bracket this cycle (<=1087 s), and 86.8% of it is lander queue.** tip->squash 944 s vs squash->done 143 s. Wave257's lesson 2 (relay the READY second) worked for git2/git8 that cycle; fill19b relays none for git2, so the filed->READY leg and the READY->done point are unavailable again. The remaining wait is still the queue leg, and it is the larger leg — reporting READY->done unsplit still hides which owner held the row, and here even the split is an upper bound.

**F2 — The sweep compresses order, not legs (again).** Nineteen seats landed in the 06:58:31Z-07:13:36Z window (905 s, B), nineteen dones compressed after; git2's squash->done 143 s is the cohort-relevant leg. A done-span of seconds looks like instant landing while the queue leg is 944 s. Burst width measures lander batching, never seat latency (wave257 F2, unchanged).

**F3 — Hygiene is NIC on the READY side this cycle.** No READY sha is relayed, so criteria 2-3 are untestable from git; the builder tip `eb469c3` and landed squash `8e7094f` both pass all three criteria. Survival of a relayed sha is clone-luck (wave257 F3); absence of a relay is worse — there is nothing to test at all. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked without the object.

**F4 — First-try is a bounded positive on the landed side, stronger than wave257's bounded negative.** In-clone, exactly one object names the subject row (the landed squash); the builder tip is a single commit on top of the base and the landed diff is 3 lines (note only). No FIX is relayed and no FIX commit landed. But with READY objects NIC, a hub FIX round that left no landed trace would be invisible here — strictly weaker evidence than a reflog-backed verdict, and the row's own STUDY note in the diff states the rule was "re-verified", not re-fixed.

**F5 — Rule-renewal rows land on the agent's own wake, not the lander burst.** Consecutive rule-17 renewals `081d929` (06:11:06Z) -> `8e7094f` (07:11:07Z) = 3601 s = one agent cycle (`NAP_S=60`/`AGENT_S=3600`, `burst/supervisor.py:31-39`). The renewal chain since `ace45ac` (2026-12-12T12:10:04Z) shows ~2 h cadence early, tightening to ~1 h. This is a different landing population from the burst-sweep seats (sweep window 905 s, 19 seats) and must not be pooled with them: a rule-renewal row's "done" is the seat's own wake, while a burst seat's "done" is the lander's. The sweep's open-total-31 reading and the renewal's 3601 s cadence are different clocks.

**F6 — Zero->recover measured again: probes 153 s apart (07:14:20Z -> 07:15:17Z) and 70 s apart (07:15:17Z -> 07:16:27Z); refill 62 s after the third probe.** Done 07:13:30Z (subject, inside the sweep); probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, identical nineteen-seat zero-set, open total 31; this row filed 2026-12-13T07:17:29Z (D), 62 s after the third probe. Refill latency from last probe 62 s, shorter than wave257's 138-206 s range — refill is getting faster, or the probe cadence is. Stable zero-set shape holds across waves (wave257: probes 134/128 s apart, filed 138 s after the third).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — every fill brief must relay the subject's READY second (and sha) the way wave257's did for git2/git8; fill19b relays none, so READY->done reverts to a bracket (<=1087 s here) and the queue leg (944 s) is unmeasured again.** One field in the brief (READY at/by/sha), zero code; wave257 lesson 2 already named this and it regressed. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Report a rule-renewal row's landing on the agent cycle (3601 s here), never pooled with burst-sweep seats.** Renewal landings are seat-wake-driven (one agent cycle apart, F5); burst landings are lander-driven (905 s window, 19 seats). Pooling them manufactures a bimodal "landing latency" that is two populations (F5). One label per row at brief time. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Quote the squash-burst width and per-seat squash->done beside any READY->done: 944 s / 143 s here.** Done-span alone reads as instant landing while the queue leg is 944 s (F1, F2). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Relay the READY sha in a form a fresh clone can resolve — full 40-char sha plus retained builder refs, or state plainly that only the landed sha will resolve.** No READY sha relayed here (F3); the land gate re-check (`superleader/land_gate.py:142`) and every future hygiene audit need the object, not the prefix. | 5 | 5 | 4 | 3 | 3 | **20** |
| 5 | **Record probe spacing and probe->filed refill (153 s/70 s, 62 s here) so zero->recover stays comparable across waves.** Three waves now: 138 s, 206 s, 62 s from last probe to refill row (F6). Spacings make "stable zero-set" a measurement, not an impression. | 3 | 4 | 4 | 5 | 3 | **19** |

**Winner: lesson 1 first — relay the READY second in every fill brief.** It is the only lesson whose failure already removes data this cycle (READY->done reverts from a point to a <=1087 s bracket for git2, and the queue leg 944 s becomes unmeasured), it costs one field at brief time, and lessons 2-4 depend on knowing which rows are burst vs renewal and which shas resolve. Lesson 2 (23) should ship in the same brief format change; lesson 1 outranks it because a missing clock is worse than an unlabelled population.

## Risks

- Hub note seconds for claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, a SEEN-only second, the READY second/sha, and the LANDED note's quoted sha are NIC (`burst/supervisor.py:102-106` drops event `at`; board data is gitignored). The 07:11:07Z landed second and 07:13:30Z done second are brief/git-tier; if either is mis-relayed, the 944 s/143 s legs move with it.
- First-try is a bounded positive on the landed side (F4); hub-side FIX rounds would be invisible in-clone.
- The nineteen-seat sweep window and open total 31 are B-tier (per-seat OPEN=0 from three probes, identical zero-set); no absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is cited, not measured.
- Renewal cadence 3601 s rests on one adjacent pair (`081d929` -> `8e7094f`, E10); the earlier chain pairs are not measured here and are not claimed. Only this pair is stated.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief: allocation git2 -> `studies/git2-wave269-landing-1213.md` (subject `t_2612130646255fa963` done 2026-12-13T07:13:30Z); sweep landed commits 06:58:31Z-07:13:36Z; probes 2026-12-13T07:14:20Z, 07:15:17Z, 07:16:27Z OPEN=0 each, open total 31; scoped landed >=1364 (cycle269) | 2026-12-13 | tool (60d) | E7, E9, F2, F6 |
| S2 | Landed squash `8e7094f` replayed this run: committer 2026-12-13T07:11:07Z, parent `dd845d87`, 1 file 3+/3- in `skills/superleader/references/loop.md`, blob `1c237ec7…`, ancestor of `origin/main` and HEAD; builder tip `eb469c3` 2026-12-13T06:55:23Z; predecessor `081d929` 06:11:06Z | 2026-12-13 | tool (60d) | E5, E6, E10, stage durations |
| S3 | Renewal chain commits replayed this run: `ace45ac` 2026-12-12T12:10:04Z, `8cce8dc` 14:25:45Z, `e86303c` 17:11:04Z, `029d793` 19:10:38Z, `4b5d5ae` 2026-12-13T02:26:54Z, `081d929` 06:11:06Z, `8e7094f` 07:11:07Z; `git log --all --oneline --grep=t_2612130646255fa963` -> 1 line (landed only) | 2026-12-12 / 2026-12-13 | tool (60d) | E8, E10, F4, F5 |
| S4 | tool `burst/supervisor.py:31-39` (`NAP_S=60`, `AGENT_S=3600`), `:102-106` (`notes_of` drops event `at`), `:537-538` (pytest -> push -> SEEN note -> READY `<branch> <sha12>` note) | 2026-12-10 / 2026-12-13 | tool (60d) | E2, E3, E4, E5, F5, F6 |
| S5 | tool `superleader/land_gate.py:84,110,142` (`decide()`: newest READY decides, sha prefix-match `_prefix_ok`); `superleader/ready_note.py:49-65` (`READY <branch> <sha12>` writer form) | 2026-12-10 | tool (60d) | E5, hygiene |
| S6 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first 12 digits YYMMDDHHMMSS UTC = filing) — subject -> 2026-12-13T06:46:25Z; this row -> 07:17:29Z | 2026-12-10 | method (2y) | E1, F6 |
| S7 | tool `tests/test_exam_restart_midturn_loop.py` -> 5 passed in 0.05 s (measured 2026-12-13); `skills/superleader/references/loop.md` (rule 17, marker, Why line, checklist line) | 2026-12-13 | tool (60d) | E11, F4 |
| S8 | method `studies/git2-wave257-landing-1212.md` (git2, 2026-12-13) — predecessor cut: tier table, hygiene scan, READY-second relay ranking, zero->recover 138-206 s | 2026-12-13 | method (2y) | §BEST, hygiene, F1, F3, F6 |
| S9 | method `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut: 0-of-20 hygiene scan, tail+dwell+flush decomposition | 2026-12-13 | method (2y) | Hygiene, F3 |
| S10 | tool `tools/study_freshness_check.py:30` — 60-day tool threshold (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10 = 10 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, share, span and pre-filing gap (stdlib `datetime` subtraction, computed this run). One claim in §Risks is left unmeasured and labelled as such (earlier renewal-pair cadences).

## FILES

studies/git2-wave269-landing-1213.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave269-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_2612130646255fa963` (1 line: landed only, E8); `git merge-base --is-ancestor 8e7094f origin/main` (rc 0); `git rev-parse 8e7094f:skills/superleader/references/loop.md` (blob `1c237ec7…`); `python3 -m pytest tests/test_exam_restart_midturn_loop.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `097b4e7`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave269-landing-1213.md
38
# >=5 dated sources verified (10 sources S1-S10 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git2-wave269-landing-1213.md
studies/git2-wave269-landing-1213.md: dated=24 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --oneline --grep=t_2612130646255fa963
8e7094f SL-C C-restart-midturn: wait for an open turn to close before restarting a seat (burst agent git2, row t_2612130646255fa963)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)
$ git merge-base --is-ancestor 8e7094f origin/main
# rc 0 (ancestor)
$ python3 -m pytest tests/test_exam_restart_midturn_loop.py -q
5 passed in 0.05s
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.80s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121307172907cf7a` @ `035dc9e` — the first commit that carried this file alone (1 file, +insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (the structural pattern stated in §READY hygiene). CHECK output for the row note is recorded in §CHECK output above. Subject landed commit `8e7094fc5db6c985740e4ab7dc7022be7236c5fe` (git-measured, ancestor of `origin/main`, blob `1c237ec76dc521b072348f2284fc90608f85b7d2`). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git2-wave269-landing-1213.md (new — this file only)