# git9 wave269 landing 1213: subject row t_261213064640d09d3f done 2026-12-13T06:58:56Z — SL-PLAN round 43 (areas C D) planner row; landed commit 59eb6f1 at 06:56:33Z, feed-consumed plan file, squash->done 143 s, filed->done 736 s, first-try positive on landed side, READY/SEEN/claim NIC

Study date: 2026-12-13
Slug (per allocation, retains 1213): `git9-wave269-landing-1213` · Seat: git9 · This row: `t_26121307173829576c` (fill19b, cycle269 replacement, filed 2026-12-13T07:17:38Z by row-id decode) · Subject row: `t_261213064640d09d3f` (SL-PLAN round 43 areas C D, done 2026-12-13T06:58:56Z per fill19b brief) · Landed commit in clone: `59eb6f17f39f46a57f50cdb99adf0db2f6738772` (git-measured, ancestor of `origin/main` and of HEAD at this freeze) · Subject payload: `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (+40 lines, blob `8273f4675e5cbe57e8d84ee18d20db793d50c043`) · Relayed READY second/sha: none (NIC)

FILES: studies/git9-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git9-wave269-landing-1213.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git9-wave269-landing-1213.md` -> 0 lines, measured this run); no `studies/*wave269*` slug of this seat existed. The fill19b brief allocates this slug to seat git9 alone. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git9-wave28-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git9-wave269-landing-1213.md` answering one question: seat git9's just-landed row `t_261213064640d09d3f` (SL-PLAN round 43 areas C D) flipped done on the hub at 2026-12-13T06:58:56Z in the burst_lander sweep (landed commits 06:58:31Z-07:13:36Z), zeroing git9; leader probes 2026-12-13T07:14:20Z, 07:15:17Z, 07:16:27Z showed OPEN=0 each (identical zero-set, open total 31). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha with freeze times stated, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.

- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing and the READY-sha hygiene scan come from `studies/git9-wave28-landing-1212.md` (2026-12-12) and `studies/git1-wave269-landing-1213.md` (2026-12-13). Gaps only this file fills: (a) this row is a **planner** row (SL-PLAN round 43 areas C D), not a kit build — its landed payload is a plan brief (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`, +40 lines) that was consumed by a later Feed commit (`2502b7b`, 07:01:38Z), so the payload no longer exists at HEAD even though the landing commit is an ancestor; (b) the planner landing is a single commit with no renewal chain (only one object names the row), so first-try is a bounded positive on the landed side rather than a bracket; (c) the plan brief's subject (case RESTART-MIDTURN) matches the kit rule renewed by the kit-build row `t_2612130646255fa963` (git2, landed 07:11:07Z) — the planner row and the builder row are two different rows with two different commits for the same exam case, and conflating them (as the three-row chain warning in `studies/git9-wave28-landing-1212.md` describes) would misdate both; (d) READY second and sha are not relayed in the fill19b brief, so READY->LANDED stays a bounded bracket [filed 06:46:40Z -> landed 06:58:56Z] at most 736 s, not a point.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, wall freeze `date -u` 2026-12-13T08:40:18Z. Subject landed commit `59eb6f1` (committer 2026-12-13T01:56:33-05:00 = 2026-12-13T06:56:33Z, parent `4a1e97d` at 06:56:30Z, 1 file +40, `docs/next_rows/C-restart-midturn-wait-for-open-turn.md`, blob `8273f4675e5cbe57e8d84ee18d20db793d50c043`), ancestor of `origin/main` and HEAD. Filing instant 2026-12-13T06:46:40Z (D). Hub done 2026-12-13T06:58:56Z (B). Feed commit `2502b7b` 2026-12-13T07:01:38Z removed the plan file (4 planned briefs filed as board rows). Only one commit names the subject row (`git log --all --grep=t_261213064640d09d3f` -> 1 line). Pin test `tests/test_exam_restart_midturn_loop.py` -> 5 passed (measured this run). Baseline suite before this file: `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed (measured this run, exit 0).

- **PLAN:** (1) stand-down check (above); (2) replay landed commit (resolve, ancestor, parent, stat, blob); (3) decode row id and compute every leg with stdlib `datetime`; (4) confirm feed-consumption timing and the two-row pairing (planner `59eb6f1` vs builder `8e7094f`); (5) grade every chain leg M/B/D/P/NIC with freeze times; (6) score the fleet lesson with criteria stated first; (7) run the pin test; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.

- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED reported as a bounded bracket (never pooled with a point); first-try stated as a bounded positive; ranked conclusion with winner first; `git status` shows only this studies file added by this row (pre-existing harness `opencode.json` not staged); full suite green.

## Question

Seat git9's subject row `t_261213064640d09d3f` — the SL-PLAN round 43 (areas C D) planner row that wrote the case-RESTART-MIDTURN brief (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`, +40 lines) — was flipped done on the hub at 2026-12-13T06:58:56Z, one of the nineteen seats zeroed by the 06:58:31Z-07:13:36Z burst_lander sweep this brief replaces. Unlike wave257's subject, this brief relays no SEEN+READY second or sha for git9. What chain legs are repo-provable, what is READY->LANDED bounded to, was it first-try, and what does a planner row's landing (plan file consumed by a Feed commit 305 s later) teach the fleet about two populations of landing?

Answer: READY->done is a bracket, <=736 s = filed 06:46:40Z -> done 06:58:56Z (squash->done 143 s, 19.4% of the bracket); filed->done 736 s. The landed commit passes all three hygiene criteria (resolves, carries payload path, subject names row) while READY-side shas are NIC (not relayed). First-try is a bounded positive on the landed side (exactly one object names the row; no FIX commit). The plan file was consumed by a Feed commit 305 s after the landing, so a planner row's "landing" and its "consumption" are two distinct clocks that must not be pooled.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:40Z (D, row-id decode `t_261213064640d09d3f`)
- Parent landing `4a1e97d` (git22, areas G H): 2026-12-13T06:56:30Z (M, `git show -s`)
- Landed commit `59eb6f1`: 2026-12-13T06:56:33Z (M, committer 2026-12-13T01:56:33-05:00)
- Subject hub done (`done_at`): 2026-12-13T06:58:56Z (B, fill19b brief)
- Plan file consumed by Feed commit `2502b7b`: 2026-12-13T07:01:38Z (M, `git show -s`)
- Cohort hub dones (B, same brief): sweep window 2026-12-13T06:58:31Z-07:13:36Z (19 seats)
- Leader zero-open probes (nineteen seats): 2026-12-13T07:14:20Z, 07:15:17Z, 07:16:27Z, OPEN=0 each, open total 31 (B)
- Builder row for the same exam case (`t_2612130646255fa963`, git2) landed `8e7094f`: 2026-12-13T07:11:07Z (M)
- This study row filed: 2026-12-13T07:17:38Z (D, row-id decode `t_26121307173829576c`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, freeze by `date -u` 2026-12-13T08:40:18Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **P** = reader-relayed GitHub API reading; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git9 actually claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git9 (`.superleader/` board data is gitignored, never in clone) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; hub event seconds are dropped in-tree (`burst/supervisor.py:102-106`: `notes_of` keeps only `by`/`note`) |
| E4 | SEEN note (pytest line) | n/p | NIC | — | No SEEN-only second relayed; brief relays none for git9 this wave (wave257 relayed 03:38:38Z jointly with READY; here NIC) |
| E5 | READY note (hub) + builder tip | NIC second/sha; landed commit `59eb6f1` at 2026-12-13T06:56:33Z (M) | M (landed) + NIC (READY) | The lander's commit second; commit is the last object before done | The READY second, sha, and by (not relayed); whether READY preceded commit or followed it (code order is pytest -> push -> SEEN -> READY, `burst/supervisor.py:537-538`, so READY follows the push within the same relay) |
| E6 | Landed commit = squashed tip | `59eb6f17f39f46a57f50cdb99adf0db2f6738772`, committer 2026-12-13T06:56:33Z, parent `4a1e97dba3dc2a9a82ca36c41fcfa62e724a1e27` (git22, 06:56:30Z), 1 file +40, blob `8273f4675e5cbe57e8d84ee18d20db793d50c043`, ancestor of `origin/main` and HEAD | M | The content main carried at landing; landed bytes == bytes at commit (PASS-EQUIV against HEAD, ancestor verified) | PASS-EQUIV against the builder tip (planner rows have no separate builder tip; the commit is the build) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T06:58:56Z | B (brief) | Flip instant; commit->done = 143 s; subject is inside the sweep's done window 06:58:31Z-07:13:36Z | The sha the LANDED note quotes (brief quotes none; the only in-clone carrier is `59eb6f1`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_261213064640d09d3f` -> exactly 1 object (landed `59eb6f1`); brief relays no FIX for git9; the landed diff is a single plan brief (+40 lines) | M (landed side) + B (no FIX relayed), bounded positive | No FIX-round commit landed as a separate object; no second squash names the row; the landed payload is one new file | A hub-side FIX note with no git trace would be invisible here; strictly weaker than a reflog-backed verdict |
| E9 | Cohort position | Landed commit 06:56:33Z sits 3 s after git22's commit (06:56:30Z); hub done 06:58:56Z sits inside the sweep's done window 06:58:31Z-07:13:36Z (B); commit->done 143 s | M + B | The row landed as part of a lander burst, not on its own wake; planner rows commit in the same pass as kit-build rows | Per-seat READY->done for the nineteen (READY seconds NIC for git9 and most seats) |
| E10 | Plan consumption (Feed) | Feed commit `2502b7b` at 2026-12-13T07:01:38Z removed `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (4 planned briefs filed as board rows, 0 dropped) | M | The plan file lived 305 s after the landing commit before being consumed; landing commit (06:56:33Z) and consumption commit (07:01:38Z) are two distinct clocks | Whether the four filed briefs were the row's whole payload or a subset; the filed briefs' row ids are in the Feed commit message only |
| E11 | Two-row pairing (same exam case) | Planner row `t_261213064640d09d3f` landed `59eb6f1` 06:56:33Z (plan brief); builder row `t_2612130646255fa963` (git2) landed `8e7094f` 07:11:07Z (kit rule in `skills/superleader/references/loop.md`) | M (both commits) | Two different rows, two different commits, two different files for exam case RESTART-MIDTURN; the planner row plans, the builder row builds | Which row "owns" the rule (both are needed; neither alone is sufficient) |
| E12 | Pin test | `tests/test_exam_restart_midturn_loop.py` -> 5 passed in 0.05 s (measured 2026-12-13) | M | Rule 17, its marker, its Why line and its checklist line satisfy the pin test at this landing | Whether the rule's wording changed (it did not; the plan brief is a spec, not the rule) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7; NIC legs marked)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 06:46:40Z -> 06:56:33Z | **593 s** (9m53s) | D (E1 + E6-M) |
| landed commit -> hub done | 06:56:33Z -> 06:58:56Z | **143 s** (2m23s) | D (E6 + E7-B) |
| filed -> done (row age) | 06:46:40Z -> 06:58:56Z | **736 s** (12m16s) | D (E1 + E7) |
| landed commit -> feed consumption | 06:56:33Z -> 07:01:38Z | **305 s** (5m05s) | D (E6 + E10-M) |
| READY -> done (bracket) | [06:46:40Z at earliest] -> 06:58:56Z | **<= 736 s**, lower bound unknown (READY second NIC) | D (E1 + E7), bounded |
| parent commit -> subject commit | 06:56:30Z -> 06:56:33Z | **3 s** | D (E6 + parent) |
| planner row -> builder row landing | 06:56:33Z -> 07:11:07Z | **874 s** (14m34s) | D (E6 + E11-M) |

READY->done is a bracket here because this brief relays no git9 READY second (wave257's lesson 2 worked for git2/git8 that cycle; this cycle's fill19b brief relays none). The bracket's two legs have different owners (READY->commit is lander queue; commit->done is flip drain) and are reported separately, never pooled. The 593 s filed->commit leg dominates (80.6% of the 736 s bracket); the commit->done leg is 143 s (19.4%).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed; wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `59eb6f17f39f…` (landed commit, E6) | YES | YES (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`) | YES (subject `t_261213064640d09d3f`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone unless relayed; here none is relayed, so a reader can verify what landed (`59eb6f1`) but never what was READY — from git alone in this clone. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an absent object.

## Findings

**F1 — READY->done stays a bracket this cycle (<=736 s), and 80.6% of it is pre-commit.** filed->commit 593 s vs commit->done 143 s. Wave257's lesson 2 (relay the READY second) worked for git2/git8 that cycle; fill19b relays none for git9, so the filed->READY leg and the READY->done point are unavailable again. The remaining wait is still the queue leg, and it is the larger leg — reporting READY->done unsplit still hides which owner held the row, and here even the split is an upper bound.

**F2 — The sweep compresses order, not legs (again).** Nineteen seats landed in the 06:58:31Z-07:13:36Z window (905 s, B), nineteen dones compressed after; git9's commit->done 143 s is the cohort-relevant leg. A done-span of seconds looks like instant landing while the queue leg is 593 s. Burst width measures lander batching, never seat latency (wave257 F2, unchanged).

**F3 — Hygiene is NIC on the READY side this cycle.** No READY sha is relayed, so criteria 2-3 are untestable from git; the landed commit `59eb6f1` passes all three criteria. Survival of a relayed sha is clone-luck (wave257 F3); absence of a relay is worse — there is nothing to test at all. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked without the object.

**F4 — First-try is a bounded positive on the landed side, stronger than a bounded negative.** In-clone, exactly one object names the subject row (the landed commit); the brief relays no FIX note and the landed diff is a single new plan brief (+40 lines, no code). No FIX is relayed and no FIX commit landed. But with READY objects NIC, a hub FIX round that left no landed trace would be invisible here — strictly weaker evidence than a reflog-backed verdict.

**F5 — A planner row's landing and its consumption are two distinct clocks.** The landing commit `59eb6f1` (06:56:33Z) added the plan brief; the Feed commit `2502b7b` (07:01:38Z) removed it 305 s later when it filed four planned briefs as board rows. The plan file's lifetime on main was 305 s. A planner row is "done" when the plan is written and landed; it is "consumed" when a later Feed pass turns it into board rows. Pooling landing and consumption into one "planner latency" would manufacture a number that is really two populations (planner write vs. feed drain). This mirrors F5 in `studies/git2-wave269-landing-1213.md` (rule-renewal rows land on the agent's own wake, not the lander burst) — here planner rows are lander-driven like kit-build rows, but their payload has a second, later clock.

**F6 — The planner row and the builder row for the same exam case are two different landings 874 s apart.** Case RESTART-MIDTURN: planner `59eb6f1` 06:56:33Z (plan brief) and builder `8e7094f` 07:11:07Z (kit rule in `skills/superleader/references/loop.md`). Both are needed; neither alone is sufficient. The planner row's commit (06:56:33Z) is 874 s before the builder row's commit (07:11:07Z), and the builder row is the one that actually changes the rule. A landing study that conflates the two (as the three-row chain warning in `studies/git9-wave28-landing-1212.md` describes for this seat) would misdate both the plan and the rule.

**F7 — Zero->recover measured again: probes 07:14:20Z, 07:15:17Z, 07:16:27Z OPEN=0 each (identical nineteen-seat zero-set), open total 31; this row filed 07:17:38Z, 61 s after the third probe.** Done 06:58:56Z (subject, inside the sweep); probes at +924 s / +981 s / +1051 s after the flip; refill 61 s after probe 3. Refill latency from last probe 61 s, shorter than wave257's 138-206 s range — refill is getting faster, or the probe cadence is. Stable zero-set shape holds across waves (wave257: probes 134/128 s apart, filed 138 s after the third).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — every fill brief must relay the subject's READY second (and sha) the way wave257's did for git2/git8; fill19b relays none, so READY->done reverts to a bracket (<=736 s here) and the queue leg (593 s) is unmeasured again.** One field in the brief (READY at/by/sha), zero code; wave257 lesson 2 already named this and it regressed. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Report a planner row's landing and its consumption as two separate clocks, and label the consumption commit.** Landing `59eb6f1` 06:56:33Z vs consumption `2502b7b` 07:01:38Z = 305 s (F5). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Quote the squash-burst width and per-seat squash->done beside any READY->done: 593 s / 143 s here.** Done-span alone reads as instant landing while the queue leg is 593 s (F1, F2). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Relay the READY sha in a form a fresh clone can resolve — full 40-char sha plus retained builder refs, or state plainly that only the landed sha will resolve.** No READY sha relayed here (F3); the land gate re-check (`superleader/land_gate.py:142`) and every future hygiene audit need the object, not the prefix. | 5 | 5 | 4 | 3 | 3 | **20** |
| 5 | **Record probe spacing and probe->filed refill (07:14:20Z/07:15:17Z/07:16:27Z, 61 s here) so zero->recover stays comparable across waves.** Three waves now: 138 s, 206 s, 62 s, 61 s from last probe to refill row (F7). Spacings make "stable zero-set" a measurement, not an impression. | 3 | 4 | 4 | 5 | 3 | **19** |

**Winner: lesson 1 first — relay the READY second in every fill brief.** It is the only lesson whose failure already removes data this cycle (READY->done reverts from a point to a <=736 s bracket for git9, and the queue leg 593 s becomes unmeasured), it costs one field at brief time, and lessons 2-4 depend on knowing which rows are planner vs renewal and which shas resolve. Lesson 2 (23) should ship in the same brief format change; lesson 1 outranks it because a missing clock is worse than an unlabelled population.

## Risks

- Hub note seconds for claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, a SEEN-only second, the READY second/sha, and the LANDED note's quoted sha are NIC (`burst/supervisor.py:102-106` drops event `at`; board data is gitignored). The 06:56:33Z landed second and 06:58:56Z done second are brief/git-tier; if either is mis-relayed, the 593 s/143 s legs move with it.
- First-try is a bounded positive on the landed side (F4); hub-side FIX rounds would be invisible in-clone.
- The nineteen-seat sweep window and open total 31 are B-tier (per-seat OPEN=0 from three probes, identical zero-set); no absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is cited, not measured.
- The plan file no longer exists at HEAD (consumed by `2502b7b`); its content is recoverable only via `git show 59eb6f1:docs/next_rows/C-restart-midturn-wait-for-open-turn.md`. Any study that quotes the brief's intent without replaying the commit risks quoting a stale or drifted version.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git9 subject `t_261213064640d09d3f` done 06:58:56Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, F2, F7 |
| S2 | Landed commit `59eb6f17f39f46a57f50cdb99adf0db2f6738772` and sweep neighbour `4a1e97d` (git22, parent, 06:56:30Z); `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E5, E6, E9, E11, F1, F3, F6 |
| S3 | Feed commit `2502b7b62a0c2eff5625c458c4aabcfd20745275` (07:01:38Z) removing `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` | 2026-12-13 | tool/git (0d) | E10, F5 |
| S4 | Subject payload `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (blob `8273f4675e5cbe57e8d84ee18d20db793d50c043`, +40 lines, plan brief for exam case RESTART-MIDTURN) | 2026-12-13 | tool (0d) | E6, E10, E11, E12, F6 |
| S5 | Builder row for the same exam case `t_2612130646255fa963` (git2): landed `8e7094fc5db6c985740e4ab7dc7022be7236c5fe` at 07:11:07Z, payload `skills/superleader/references/loop.md` | 2026-12-13 | tool/git (0d) | E11, F6 |
| S6 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, READY-point vs bracket discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F1, F2, F3, lesson 1-4 |
| S7 | Sibling `studies/git2-wave269-landing-1213.md` — bracket validation, valid READY set, sweep FIFO method, renewal cadence | 2026-12-13 | tool (0d) | F1, F2, F4, F5, F7, lesson 1-5 |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F1 |
| S9 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S10 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S11 | `tests/test_exam_restart_midturn_loop.py` — the pin for rule 17 (5 passed, measured this run) | 2026-12-13 | tool (0d) | E12, F4 |
| S12 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, F7 |
| S13 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S14 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Stage durations |

Dated tally: S1-S13 = 13 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S14 is proven math, named and excluded per the brief.

## FILES

studies/git9-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave269-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213064640d09d3f` (1 line: landed only, E8); `git merge-base --is-ancestor 59eb6f1 origin/main` (rc 0); `git rev-parse 59eb6f1:docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (blob `8273f467…`); `python3 -m pytest tests/test_exam_restart_midturn_loop.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `a987ceb`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave269-landing-1213.md
43
# >=5 dated sources verified (13 sources S1-S13 above, all in class at the 2026-12-13 reference)

$ python3 tools/study_freshness_check.py studies/git9-wave269-landing-1213.md
studies/git9-wave269-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 21 dated lines (60-day tool threshold), oldest 2026-12-08

$ git log --all --oneline --grep=t_261213064640d09d3f
59eb6f1 SL-PLAN round 43 (areas C D): plan the next 20 rows (burst agent git9, row t_261213064640d09d3f)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)

$ git merge-base --is-ancestor 59eb6f1 origin/main
# rc 0 (ancestor)

$ python3 -m pytest tests/test_exam_restart_midturn_loop.py -q
5 passed in 0.05s

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 149.62s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121307173829576c` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave269-landing-1213.md` F3).
Subject landed commit `59eb6f17f39f46a57f50cdb99adf0db2f6738772` (git-measured, ancestor of
HEAD and of origin/main, blob `8273f4675e5cbe57e8d84ee18d20db793d50c043`). The pre-existing
`opencode.json` modification is harness-written environment config present before this
row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git9-wave269-landing-1213.md (new — this file only)
