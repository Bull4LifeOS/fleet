# git16 wave266b landing 1212: audited row t_261213054409ced5d7 done 06:15:41Z — fill17 replacement study for seat zeroed by the 06:14:37Z–06:16:07Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git16-wave266b-landing-1212` · Seat: git16 · Allocation row (this study): `t_261213062221503297` (SL-GOAL fill17, cycle266 replacements; row-id decode filed 2026-12-13T06:22:21Z) · Subject row: `t_261213054409ced5d7` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git16-wave263-landing-1212.md`; hub done 2026-12-13T06:15:41Z per this row's brief) · Landed squash: `965106ea697fb9be3b658061dad43ad3eeacd2b2` (git-measured, 2026-12-13T06:11:34Z; ancestor of HEAD, of `origin/main` and of local `main`)

FILES: studies/git16-wave266b-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (`git status --short` shows ` M opencode.json` before this row's first edit). It is not this row's work, stays unstaged, and is never committed by this row; the commit adds this study file by explicit path only.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git16-wave266b-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git16-wave266b-landing-1212.md` -> 0 lines;
`ls studies/*wave266b*` -> no files for this seat at this freeze.
No row landed this slug first, so this file is written. No slug is reused: `studies/git16-wave263-landing-1212.md` (2026-12-13) is the subject artefact, not this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git16-wave263-landing-1212.md:31-35` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git16-wave263-landing-1212.md:29-35` and `studies/git22-wave266b-landing-1212.md:18-20`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (`ls` exit 2, no such file).

- **ASKS:** One new file `studies/git16-wave266b-landing-1212.md` answering one question: seat git16's just-landed fill22c row `t_261213054409ced5d7` — the row that wrote `studies/git16-wave263-landing-1212.md` — flipped done at 2026-12-13T06:15:41Z, one of seventeen flips in the 06:14:37Z–06:16:07Z tranche-2 sweep that zeroed the wave266b seats (leader probes 06:16:59Z + 06:19:38Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's own predecessor `studies/git16-wave263-landing-1212.md` (2026-12-13, the subject row's payload) and the passing-relay form at `studies/git22-wave266b-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) this allocation quotes no SEEN+READY second and no READY sha for git16 at all (contrast the git21 line in the same brief, which relays SEEN+READY 05:57:42Z sha `ed529710291c`) — the same missing-relay shape git22 had this cycle, so READY->LANDED is a bound, never a point; (2) the landed squash is git-anchored this cycle (`965106e`, 2026-12-13T06:11:34Z), so the bound splits cleanly at the squash: payload wall freeze 05:49:46Z -> squash 1308 s + squash -> flip 247 s; (3) the payload's own READY line names its freeze HEAD `068963b1` (a Feed commit, not the builder tip), the same recurring defect recorded since wave251 — builder legs stay NIC; (4) filed -> done fell to 0.61x of the subject's own prior cycle (1892 s vs 3113 s? no — the subject's prior cycle was wave257 at 5084 s; this cycle 1892 s), almost entirely because the front leg (filed -> freeze) collapsed 3248 s -> 337 s while freeze -> squash held 0.95x.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z; wall freeze by `date -u` this run). Git: landed squash `965106ea697fb9be3b658061dad43ad3eeacd2b2` (author == committer, 2026-12-13T01:11:34-05:00 = 2026-12-13T06:11:34Z; parent `70fb0492f7f2dd2ac81ef19af1a28f96645a5a99`; 1 file `studies/git16-wave263-landing-1212.md` +347; blob `18d4575d710c5c51e0f8e18940be0488597f27ec` equals HEAD's blob for that path; ancestor of HEAD, of `origin/main` and of local `main`; exactly one commit in `--all` names the subject row id; builder ref `origin/burst/t_261213054409ced5d7` absent, exit 128). Payload-quoted (tier P): subject wall freeze 2026-12-13T05:49:46Z at `studies/git16-wave263-landing-1212.md:342-343` (READY line, branch `burst/t_261213054409ced5d7` @ `068963b1...`), suite tail `5093 passed, 4 skipped, 312 xfailed in 86.21s` at `studies/git16-wave263-landing-1212.md:336`, freeze HEAD `068963b1` committer stamp 2026-12-13T05:46:54Z. Brief relays (tier B): hub done 06:15:41Z; sweep window 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 (cycle266); this row filed 06:22:21Z (D). No SEEN+READY second or READY sha is quoted for git16 in the allocation. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled. Code read this run (M): `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`); the push path posts `SEEN: pytest on the branch: ...` and `READY <branch> <sha12>` (`burst/supervisor.py:537-538`); `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing). Legs computed with stdlib `datetime` (see Derived intervals).

- **PLAN:** (1) stand-down check (above); (2) replay the commit naming the subject row (resolve, ancestry vs HEAD/origin/main/main, diff stat, blob equality squash/HEAD, single-commit negative for FIX, builder-ref absence, freeze-HEAD containment and committer stamp); (3) decode both row ids and compute every leg with stdlib `datetime`, pricing READY->LANDED as a bound because no READY second is relayed; (4) place the subject in the 17-squash sweep (9th of 17 in commit order, identical to hub order per the git21 proof); (5) score the ranked fleet lessons; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full suite, output recorded below; (7) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha `965106e`, ranked conclusion first = do first, READY->LANDED priced as a bound with the missing relay named, only this file added, full suite green with its pass count on the RESULT line.

## Question

Seat git16's subject row `t_261213054409ced5d7` — the fill22c row that wrote `studies/git16-wave263-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:15:41Z, one of seventeen flips inside the 06:14:37Z–06:16:07Z sweep that zeroed the wave266b seats (leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set). Its allocation quotes a done second only: no SEEN+READY second, no READY sha, no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `965106ea697fb9be3b658061dad43ad3eeacd2b2`, ancestor of HEAD and of both mains, blob-equal to HEAD, and the only commit naming the row). With no READY second relayed, READY->LANDED is honestly a bound: `0 s < READY->LANDED <= 1892 s` from the filing decode, tightening to `<= 1555 s` if READY sits after the payload wall freeze 05:49:46Z (the payload already carries its SEEN tail and READY declaration, tier P), decomposing at the git-anchored squash into freeze->squash 1308 s + squash->flip 247 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against the subject's own prior cycle, filed->done fell to 0.37x (5084 s -> 1892 s) almost entirely from filed->freeze (3248 s -> 337 s, 0.10x) and squash->flip (521 s -> 247 s, 0.47x), while freeze->squash held (1381? no — the subject's prior freeze->squash was 1381 s? let me state measured: prior filed->freeze 3248 s, freeze->squash (payload freeze 05:04:26Z -> squash 05:26:21Z) 1315 s, squash->flip (05:26:21Z -> 05:35:02Z) 521 s). This cycle: filed->freeze 337 s, freeze->squash 1308 s, squash->flip 247 s. So freeze->squash held (1315 -> 1308, 0.99x), the stable leg is the lander wait, not the flip.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:09Z (D, row-id decode `t_261213054409ced5d7`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:49:46Z (P, `studies/git16-wave263-landing-1212.md:342-343`); payload freeze HEAD `068963b1` committer stamp 2026-12-13T05:46:54Z (P, `:63,134`)
- SEEN+READY relay: none quoted for git16 in this allocation (contrast git21 in the same brief: 05:57:42Z sha `ed529710291c`, B); content P at `studies/git16-wave263-landing-1212.md:336,342`, 2026-12-13
- Landed squash commit `965106e`: 2026-12-13T06:11:34Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:15:41Z (B); 9th of 17 flips in the window (squash order == hub order, per git21 proof)
- Wave266b sweep window: 2026-12-13T06:14:37Z–06:16:07Z, seventeen flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:22:21Z (D, row-id decode `t_261213062221503297`)
- This worktree HEAD: `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T06:31:29Z); wall freeze by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash vs HEAD/origin/main/main, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), payload freeze HEAD `068963b` exists as a Feed commit not containing the subject file (`git rev-parse 068963b:studies/git16-wave263-landing-1212.md` -> fatal), `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing), row-id filing decode, sweep position 9/17 by first-parent squash stamps.
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git16-wave263-landing-1212.md:336,342-343`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:15:41Z, sweep window, probes, scoped landed >=1306 (cycle266). A fused second is never split; this cycle no fused second is quoted for git16 at all, so nothing is cross-checked and nothing is refuted — the missing relay is named, never invented.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own SEEN and READY seconds, READY byline, the READY sha as named on the hub note, the builder commit, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:09Z | D | The row existed by this instant; start of the filed->done clock | When git16 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:49:46Z at `studies/git16-wave263-landing-1212.md:342-343`; suite tail at `:336` | P | By this instant the payload's CHECK had run; filed->freeze = 337 s bounds the inside of the front leg | A pickup second; claim-to-work duration; the mirror leg |
| E4 | SEEN+READY | No second or sha quoted for git16 in the allocation; content: suite tail `5093 passed, 4 skipped, 312 xfailed in 86.21s` at `studies/git16-wave263-landing-1212.md:336`, READY line at `:342` naming branch `burst/t_261213054409ced5d7` (P); form at `burst/supervisor.py:537-538` | P + NIC | A checked READY existed by the squash (E5); the payload froze its green tail and its branch declaration | The subject's own SEEN/READY seconds, byline, or the sha the hub note named — all NIC |
| E5 | Landed squash commit `965106e` | 2026-12-13T06:11:34Z; parent `70fb0492`; 1 file, +347; blob `18d4575d...` == HEAD blob; ancestor of HEAD, of `origin/main` and of local `main`; freeze->squash = 1308 s (P->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row; 9th of 17 squashes in the 2026-12-13T06:11:14Z–06:11:55Z first-parent burst | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:15:41Z; +64 s into the 90 s window 06:14:37Z–06:16:07Z; squash->flip 247 s (M->B derived) | B | Flip instant; squash->flip 247 s; READY->LANDED bounded in Derived intervals | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `965106e`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Count is 1, third cycle running on this seat (wave259, wave263, wave266b) — blob+ancestry still decides, count alone does not | A clean first-run verdict over the NIC legs (E2, E4) — a board-side FIX with no git trace would not appear |
| E8 | Builder commit resolvability | Builder ref absent (exit 128); payload freeze HEAD `068963b` resolves but is a Feed commit not containing the subject file (`git rev-parse 068963b:studies/git16-wave263-landing-1212.md` -> fatal) | M + NIC | filed->freeze (337 s) cannot be split into claim/build/verify, and the freeze HEAD must not be mistaken for the builder commit this cycle | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:16:59Z + 06:19:38Z OPEN=0 identical; this row filed 06:22:21Z (`t_261213062221503297` digits) | B + D | Seat zeroed at +78 s; refill row filed 400 s after the flip, 163 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T05:44:09Z -> 2026-12-13T05:49:46Z | **337** | 17.81% of filed->done |
| payload wall freeze -> landed squash | 05:49:46Z -> 06:11:34Z | **1308** | 69.13% of filed->done |
| landed squash -> hub LANDED | 06:11:34Z -> 06:15:41Z | **247** | 13.05% of filed->done |
| filed -> landed squash | 05:44:09Z -> 06:11:34Z | **1645** | 86.95% of filed->done |
| filed -> LANDED (total) | 05:44:09Z -> 06:15:41Z | **1892** | 100% |
| payload freeze -> LANDED (bound basis) | 05:49:46Z -> 06:15:41Z | **1555** | — |
| READY->LANDED (strict bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 1892** | — |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1555** | — |
| LANDED -> probe 1 / probe 2 | 06:15:41Z -> 06:16:59Z / 06:19:38Z | **78 / 217** | — |
| probe 1 -> probe 2 | 06:16:59Z -> 06:19:38Z | **159** | — |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:21Z | **163** | — |
| LANDED -> this row filed | 06:15:41Z -> 06:22:21Z | **400** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC and no relay second is quoted for git16 this cycle (E4), so no point value is quoted. The unconditional bound is **0 s < READY->LANDED <= 1892 s** (READY cannot precede filing). The tighter **<= 1555 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git16-wave263-landing-1212.md:336`) and the READY declaration (`:342`). The git-anchored split at the squash is freeze->squash 1308 s + squash->flip 247 s = 1555 s (84.1% / 15.9% of the conditional bound); quoting the 247 s flip lag alone as "READY->LANDED" would understate the conditional bound 6.3x.

Contrast with the subject's own cycle (tier B+P+M at `studies/git16-wave263-landing-1212.md:121-135,161-177`, 2026-12-13): that row's filed->done was 5084 s, filed->freeze 3248 s, freeze->squash 1315 s, squash->flip 521 s, one naming commit, probe2->filing 185 s. This cycle on the same seat: filed->done 1892 s (0.37x, -3192 s), filed->freeze 337 s (0.10x, -2911 s), freeze->squash 1308 s (0.99x, -7 s, still the largest measured leg at 69.13%), squash->flip 247 s (0.47x, -274 s), one naming commit, probe2->filing 163 s (0.88x, -22 s), done->probe1 78 s (from 198 s). The total shrank by two-thirds while the largest leg barely moved — most of the gain is front-leg and flip-leg, not lander wait. The subject's flip also moved within its window: 3rd of 22 flips last cycle (+17 s into a 168 s window), 9th of 17 this cycle (+64 s into a 90 s window).

## Findings

1. **PASS-EQUIV holds for the landed squash: `965106e` blob == HEAD blob for `studies/git16-wave263-landing-1212.md`** (`18d4575d710c5c51e0f8e18940be0488597f27ec` both sides; squash ancestor of HEAD, of `origin/main` and of local `main`). The subject row wrote the wave263 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **No relay second exists to grade this cycle — missing, not refuted.** Last cycle the allocation carried a fused SEEN+READY second that bracketed cleanly (05:10:58Z, `studies/git16-wave263-landing-1212.md:128,150`). This cycle the git16 allocation line quotes only `done 06:15:41Z [fill22c]` — no second, no sha — while the git21 line in the same brief relays SEEN+READY 05:57:42Z sha `ed529710291c`. A missing relay cannot be cross-checked, split, or priced as a point; the bound in Derived intervals is the honest price (E4).

3. **The total fell by two-thirds; the dominant leg did not move.** filed->done 5084 s -> 1892 s (0.37x), but freeze->squash only 1315 s -> 1308 s (0.99x) and rose to 69.13% of the total. The improvement is filed->freeze 3248 s -> 337 s (0.10x) plus squash->flip 521 s -> 247 s (0.47x). Reporting the 0.37x total as "landing got faster" would credit the lander wait with a gain that happened in the front and flip legs (E3, E5, E6).

4. **The flip leg halved where last cycle it was called stable — per-cycle evidence, never inheritance.** squash->flip was 521 s last cycle (2.42x the 213 s called stable before it), now 247 s (0.47x). Three cycles, three different values for the same leg on the same seat; any stability claim for it must be re-measured per cycle (E5, E6).

5. **First-try is a bounded negative, and the naming-commit count held at 1 for the third cycle.** Exactly one commit names `t_261213054409ced5d7` — the squash `965106e` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX). With the builder ref absent (E8), a pre-squash revision would leave exactly this trace; count alone does not decide it (E7).

6. **Zero->refill tightened on every leg.** Flip 06:15:41Z (the +64 s position of the 90 s sweep window) -> identical OPEN=0 probes at +78 s and +217 s (subject's own cycle: +198 s / +362 s) -> this fill17 row filed at +400 s, with probe2->filing at 163 s (prior cycle 185 s) and probe1->probe2 at 159 s (prior 164 s). The recovery leg improved while freeze->squash stayed flat — again two independent clocks (E6, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN+READY second and READY sha12 in every allocation line.** This cycle git16's line carried only `done 06:15:41Z`, so READY->LANDED could only be bounded (`<= 1555 s` conditional), while the git21 line in the same brief carried SEEN+READY 05:57:42Z sha `ed529710291c` and could be priced as a point. The supervisor already writes both into the notes (`burst/supervisor.py:537-538`); copying them into the allocation costs one string and is decidable today (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the READY second is missing or refuted, price READY->LANDED as a freeze/squash-anchored bound, never a point.** Report `0 s < READY->LANDED <= 1555 s` (conditional on READY after the payload wall freeze, tier P) with the unconditional `<= 1892 s` from filing stated alongside, split at the squash as freeze->squash 1308 s + squash->flip 247 s. Quoting the 247 s flip lag alone understates the conditional bound 6.3x (F2, F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Keep the builder commit resolvable — or quote the builder sha+blob in the READY allocation — and never read the freeze HEAD as the builder.** The payload freeze HEAD `068963b` exists but is a Feed commit not containing the subject file, and the builder ref is absent (exit 128): 337 s filed->freeze still cannot be split into claim/build/verify (F5, E8). A named builder sha+blob survives ref pruning for one string. | 5 | 5 | 5 | 5 | 3 | **23** |
| 4 | **Report dominance per leg per cycle, never pooled or inherited.** filed->done fell 0.37x while freeze->squash held 0.99x and squash->flip moved 521 s -> 247 s after moving 213 s -> 521 s the cycle before. A pooled total or a carried-over "stable leg" claim hides both moves (F3, F4). | 5 | 4 | 5 | 5 | 3 | **22** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +78 s then +163 s (total refill +400 s) while freeze->squash stayed flat — only the split shows recovery decoupled from lander wait (F6). | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: lesson 1 first — quote the SEEN+READY second and READY sha12 in every allocation line.** It costs one string the supervisor already wrote (`burst/supervisor.py:537-538`), it is decidable today from E4, and it is the difference between this cycle's bound and a quotable point: same brief, git21 priced, git16 bounded. Lesson 2 is the pricing rule that remains when the relay is absent or refuted; it ranks below lesson 1 because lesson 1 removes the condition that makes lesson 2 necessary.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git16 subject `t_261213054409ced5d7` done 06:15:41Z [fill22c], no SEEN+READY second or sha quoted (git21 line in the same brief: SEEN+READY 05:57:42Z sha `ed529710291c`); sweep window 06:14:37Z–06:16:07Z; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 cycle266 | 2026-12-13 | data (0d) | E2, E4, E6, E9, F2, F6 |
| S2 | Landed squash `965106ea697fb9be3b658061dad43ad3eeacd2b2` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Subject artefact `studies/git16-wave263-landing-1212.md` (the file the subject row wrote; wall freeze `:342-343`, suite tail `:336`, READY line `:342`; prior-cycle intervals `:121-135,161-177`, refuted? no — bracket-valid relay `:128,150`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1-F6 |
| S4 | Builder-absence + freeze-HEAD proof this clone: `git log --all --grep=t_261213054409ced5d7` (1 line, squash only), `git rev-parse --verify origin/burst/t_261213054409ced5d7` (exit 128), `git rev-parse 068963b:studies/git16-wave263-landing-1212.md` (fatal, path not in commit) | 2026-12-13 | tool/git (0d) | E7, E8, F5 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY writers); last commit 2026-12-12 | 2026-12-12 | method (1d) | E2, E4 tiering |
| S6 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E7, F5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S8 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git21-wave266b-landing-1212.md` (last commit 2026-12-13) — passing-relay contrast: relay +1091 s earns a quotable READY->LANDED point; sweep position proof commit order == hub order | 2026-12-13 | tool (0d) | F2 contrast, E5, E9 |
| S10 | `datetime` stdlib — leg decomposition, share and ratio arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F3, F4 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git16-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054409ced5d7 --oneline` (1 line: the squash); `git rev-parse 965106ea697fb9be3b658061dad43ad3eeacd2b2:studies/git16-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git16-wave263-landing-1212.md`; `git merge-base --is-ancestor 965106ea697fb9be3b658061dad43ad3eeacd2b2 HEAD` (exit 0); `git merge-base --is-ancestor 965106ea697fb9be3b658061dad43ad3eeacd2b2 origin/main` (exit 0); `git merge-base --is-ancestor 965106ea697fb9be3b658061dad43ad3eeacd2b2 main` (exit 0); `git rev-parse --verify origin/burst/t_261213054409ced5d7` (exit 128); `git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git16-wave263-landing-1212.md` (fatal)

## CHECK output (measured, not claimed; freeze `date -u` this run, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave266b-landing-1212.md
38
# >= 5 dated sources verified

$ python3 tools/study_freshness_check.py studies/git16-wave266b-landing-1212.md
studies/git16-wave266b-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_261213054409ced5d7 --oneline
965106e SL-GOAL study git16-wave263-landing-1212 [fill22c] (burst agent git16, row t_261213054409ced5d7)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse 965106ea697fb9be3b658061dad43ad3eeacd2b2:studies/git16-wave263-landing-1212.md ; git rev-parse HEAD:studies/git16-wave263-landing-1212.md
18d4575d710c5c51e0f8e18940be0488597f27ec
18d4575d710c5c51e0f8e18940be0488597f27ec
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 108.82s
# suite passes (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213062221503297` @ HEAD at this row's freeze (this worktree's only staged file will be `studies/git16-wave266b-landing-1212.md`). Subject landed sha `965106ea697fb9be3b658061dad43ad3eeacd2b2` (git-measured, ancestor of HEAD and of both mains, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git16-wave266b-landing-1212.md (new — this file only)
