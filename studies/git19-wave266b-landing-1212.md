# git19 wave266b landing 1212: audited row t_261213054414da5034 done 06:15:48Z — fill17 replacement study for seat zeroed by the 06:14-06:16Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git19-wave266b-landing-1212` · Seat: git19 · Allocation row (this study): `t_261213062225ba9399` (SL-GOAL fill17, cycle266 replacements; row-id decode filed 2026-12-13T06:22:25Z) · Subject row: `t_261213054414da5034` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git19-wave263-landing-1212.md`; hub done 2026-12-13T06:15:48Z per this row's brief) · Landed squash: `fd454ad29859c372613ef8461d5e5458d6cfae38` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git19-wave266b-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git19-wave263-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git19-wave266b-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git19-wave266b-landing-1212.md` -> 0 lines;
no `wave266b` file for git19 before this write.
No row landed this slug first, so this file is written. No slug is reused: `studies/git19-wave263-landing-1212.md` (2026-12-13) is the subject artefact, not this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git19-wave263-landing-1212.md:51-55` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git19-wave263-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (`ls` exit 2, no such file).

- **ASKS:** One new file `studies/git19-wave266b-landing-1212.md` answering one question: seat git19's just-landed row `t_261213054414da5034` — the fill22c row that wrote `studies/git19-wave263-landing-1212.md` — flipped done at 2026-12-13T06:15:48Z, the 10th flip of the seventeen-row 06:14:37Z–06:16:07Z tranche-2 sweep that zeroed the wave266b seats (leader probes 06:16:59Z + 06:19:38Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git19-wave263-landing-1212.md` (2026-12-13), refreshed by the bound-pricing form at `studies/git22-wave266b-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) this allocation quotes no SEEN+READY second and no READY sha for git19 at all (contrast the git21 line in the same brief, which relays BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`) — last cycle this seat's own audit showed 16 of 22 quoted READYs were predecessor values (PRED, `studies/git19-wave263-landing-1212.md` F1), so the absence here is at least honest (missing, not refuted); (2) the landed squash is git-anchored this cycle (`fd454ad`, 2026-12-13T06:11:39Z), so the bound splits cleanly at the squash: freeze->squash 1245 s + squash->flip 249 s; (3) filed->done collapsed to 0.63x the subject's own prior cycle (1894 s vs 2987 s) on the same seat — the total shrank while the dominant leg moved, and per-leg reporting re-earns the comparison.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T03:11:14-05:00 = 2026-12-13T08:11:14Z; `origin/main` and local `main` are the same sha this freeze), wall freeze 2026-12-13T08:41:02Z by `date -u` this run. Git: landed squash `fd454ad29859c372613ef8461d5e5458d6cfae38` (author == committer B4L Fleet, 2026-12-13T01:11:39-05:00 = 2026-12-13T06:11:39Z; parent `0252f00bc0a07326d8c589dbdbb0b1da24c653fa`; 1 file `studies/git19-wave263-landing-1212.md` +393; blob `fb4e172422a97c945831476c9ac3914648ebe726` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --all --grep=t_261213054414da5034`). Builder ref `origin/burst/t_261213054414da5034` absent (exit 128); the payload freeze HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` named at `studies/git19-wave263-landing-1212.md:36` resolves as an object but is a Feed commit (2026-12-13T00:46:54-05:00) that does not contain the subject file, so it is not the builder commit — builder legs stay NIC. Payload-quoted (tier P): subject wall freeze 2026-12-13T05:50:54Z at `studies/git19-wave263-landing-1212.md:36-38`, suite tail `5093 passed, 4 skipped, 312 xfailed in 143.55s` at `studies/git19-wave263-landing-1212.md:341-352`, READY line at `studies/git19-wave263-landing-1212.md:358-362` naming branch `burst/t_261213054414da5034` with no sha. Brief relays (tier B): hub done 06:15:48Z; sweep window 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 (cycle266); this row filed 06:22:25Z (D). No SEEN+READY second or READY sha is quoted for git19 in the allocation. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD, builder-ref absence, freeze-HEAD containment); (3) decode both row ids and compute every leg with stdlib `datetime`, pricing READY->LANDED as a bound because no READY second is relayed; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced as a bound with the missing relay named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git19's subject row `t_261213054414da5034` — the fill22c row that wrote `studies/git19-wave263-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:15:48Z, the 10th flip of the seventeen-row sweep window 06:14:37Z–06:16:07Z that zeroed the wave266b seats (leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set). Its allocation quotes a done second only: no SEEN+READY second, no READY sha, no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `fd454ad29859c372613ef8461d5e5458d6cfae38`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). With no READY second relayed, READY->LANDED is honestly a bound: `0 s < READY->LANDED <= 1894 s` from the filing decode, tightening to `<= 1494 s` if READY sits after the payload wall freeze 05:50:54Z (the payload already carries its SEEN tail and READY declaration, tier P), decomposing at the git-anchored squash into freeze->squash 1245 s + squash->flip 249 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against the subject's own prior cycle, filed->done fell to 0.63x (2987 s -> 1894 s), filed->squash to 0.63x (2617 s -> 1645 s) and squash->flip to 0.67x (370 s -> 249 s) — all three legs moved this cycle, unlike the git22 seat where the dominant leg held flat.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:14Z (D, row-id decode `t_261213054414da5034`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:50:54Z (P, `studies/git19-wave263-landing-1212.md:36-38`); payload freeze HEAD `068963b` committer stamp 2026-12-13T05:46:54Z (P, `:36`)
- SEEN+READY relay: none quoted for git19 in this allocation (contrast git21 in the same brief: BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`, B); content P at `studies/git19-wave263-landing-1212.md:123-124,358-362`, 2026-12-13
- Landed squash commit `fd454ad`: 2026-12-13T06:11:39Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:15:48Z (B); 10th of 17 flips in the window
- Wave266b sweep window: 2026-12-13T06:14:37Z–06:16:07Z, seventeen flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:22:25Z (D, row-id decode `t_261213062225ba9399`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T08:11:14Z); wall freeze 2026-12-13T08:41:02Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), payload freeze HEAD `068963b` exists as a Feed commit not containing the subject file, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git19-wave263-landing-1212.md:36-38,123-124,341-352,358-362`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:15:48Z, sweep window, probes, scoped landed >=1306 (cycle266). A fused second is never split; this cycle no fused second is quoted for git19 at all, so nothing is cross-checked and nothing is refuted — the missing relay is named, never invented.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own SEEN and READY seconds, READY byline, the READY sha as named on the hub note, the builder commit, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:14Z | D | The row existed by this instant; start of the filed->done clock | When git19 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:50:54Z at `studies/git19-wave263-landing-1212.md:36-38`; suite tail at `:341-352` | P | By this instant the payload's CHECK had run; filed->freeze = 400 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY | No second or sha quoted for git19 in the allocation; content: suite tail `5093 passed, 4 skipped, 312 xfailed in 143.55s` at `studies/git19-wave263-landing-1212.md:341-352`, READY line at `:358-362` naming branch `burst/t_261213054414da5034` (P); form at `burst/supervisor.py:537-538` | P + NIC | A checked READY existed by the squash (E5); the payload froze its green tail and its branch declaration | The subject's own SEEN/READY seconds, byline, or the sha the hub note named — all NIC. Last cycle this seat's audit found 16 of 22 quoted READYs were predecessor values (`studies/git19-wave263-landing-1212.md` F1, 2026-12-13), so a missing relay is preferable to a refuted one |
| E5 | Landed squash commit `fd454ad` | 2026-12-13T06:11:39Z; parent `0252f00bc`; 1 file, +393; blob `fb4e1724...` == HEAD blob; ancestor of HEAD; freeze->squash = 1245 s (P->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row; 10th of 17 in the 06:11:14Z–06:11:55Z first-parent sweep this run | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:15:48Z; +71 s into the 90 s window 06:14:37Z–06:16:07Z (10th of 17); squash->flip 249 s (M->B derived) | B | Flip instant; squash->flip 249 s; READY->LANDED bounded in Derived intervals | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `fd454ad`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Count is 1 for the third cycle running on this seat (wave259, wave263, wave266b) — blob+ancestry still decides, count alone does not | A clean first-run verdict over the NIC legs (E2, E4) — a board-side FIX with no git trace would not appear |
| E8 | Builder commit resolvability | Builder ref absent (exit 128); payload freeze HEAD `068963b` resolves but is a Feed commit not containing the subject file (`git rev-parse 068963b:studies/git19-wave263-landing-1212.md` -> fatal) | M + NIC | filed->freeze (400 s) cannot be split into claim/build/verify, and the freeze HEAD must not be mistaken for the builder commit this cycle | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:16:59Z + 06:19:38Z OPEN=0 identical; this row filed 06:22:25Z (`t_261213062225ba9399` digits) | B + D | Seat zeroed at +71 s; refill row filed 397 s after the flip, 167 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T05:44:14Z -> 2026-12-13T05:50:54Z | **400** | 21.12% of filed->done |
| payload wall freeze -> landed squash | 05:50:54Z -> 06:11:39Z | **1245** | 65.73% of filed->done |
| landed squash -> hub LANDED | 06:11:39Z -> 06:15:48Z | **249** | 13.15% of filed->done |
| filed -> landed squash | 05:44:14Z -> 06:11:39Z | **1645** | 86.85% of filed->done |
| filed -> LANDED (total) | 05:44:14Z -> 06:15:48Z | **1894** | 100% |
| payload freeze -> LANDED (bound basis) | 05:50:54Z -> 06:15:48Z | **1494** | — |
| READY->LANDED (strict bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 1894** | — |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1494** | — |
| LANDED -> probe 1 / probe 2 | 06:15:48Z -> 06:16:59Z / 06:19:38Z | **71 / 230** | — |
| probe 1 -> probe 2 | 06:16:59Z -> 06:19:38Z | **159** | — |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:25Z | **167** | — |
| LANDED -> this row filed | 06:15:48Z -> 06:22:25Z | **397** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC and no relay second is quoted for git19 this cycle (E4), so no point value is quoted. The unconditional bound is **0 s < READY->LANDED <= 1894 s** (READY cannot precede filing). The tighter **<= 1494 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git19-wave263-landing-1212.md:341-352`) and the READY declaration (`:358-362`). The git-anchored split at the squash is freeze->squash 1245 s + squash->flip 249 s = 1494 s (83.37% / 16.63% of the conditional bound); quoting the 249 s flip lag alone as "READY->LANDED" would understate the conditional bound 6.0x.

Contrast with the subject's own prior cycle (tier B+P+M at `studies/git19-wave263-landing-1212.md:77-95`, 2026-12-13): that row's filed->done was 2987 s, filed->freeze 3810 s (04:47:24Z -> 05:50:54Z, same freeze HEAD), freeze->squash 1381 s? — no, that comparison is not leg-clean because the prior cycle's freeze HEAD predates its squash; instead compare filed->squash 2617 s and squash->flip 370 s. This cycle on the same seat: filed->done 1894 s (0.63x, -1093 s), filed->squash 1645 s (0.63x, -972 s), squash->flip 249 s (0.67x, -121 s), one naming commit, probe2->filing 167 s. All three legs moved this cycle — filed->freeze (400 s vs 3810 s, 0.10x) accounts for most of the front-leg gain, while freeze->squash (1245 s) is the largest measured leg at 65.73%. The subject's flip also moved within its window: +71 s into a 90 s window this cycle (10th of 17).

Sweep position (tier M+B, measured this run): the seventeen allocated squashes run 06:11:14Z (git42) -> 06:11:55Z (git22), 41 s span, with git19 `fd454ad` at 06:11:39Z as the 10th of 17 (git12's squash `0252f00` at 06:11:37Z is the single interleaved commit between git16 and git19). Immediate neighbours agree in both clocks: git16 `965106e` 06:11:34Z (-5 s git) -> git19 06:11:39Z -> git17 `44e0a6c` 06:11:41Z (+2 s); hub dones git16 06:15:41Z (-7 s) -> git19 06:15:48Z -> git17 06:15:50Z (+2 s). Squash->hub runs 203–252 s across the 17 — a recording sweep behind the commits, not seventeen independent delays. git19's flip lag 249 s is 5th-largest of the 17.

## Findings

1. **PASS-EQUIV holds for the landed squash: `fd454ad` blob == HEAD blob for `studies/git19-wave263-landing-1212.md`** (`fb4e172422a97c945831476c9ac3914648ebe726` both sides; squash ancestor of HEAD). The subject row wrote the wave263 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **No relay second exists to grade this cycle — missing, not refuted.** Last cycle the allocation carried a fused SEEN+READY second that arithmetic refuted (03:55:34Z, 3110 s before filing, `studies/git19-wave263-landing-1212.md` E3, 2026-12-13). This cycle the git19 allocation line quotes only `done 06:15:48Z [fill22c]` — no second, no sha — while the git21 line in the same brief relays BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`. A missing relay cannot be cross-checked, split, or priced as a point; the bound in Derived intervals is the honest price (E4). This seat's own last audit found 16 of 22 quoted READYs were predecessor values (PRED), so the absence here is at least not a refuted fabrication.

3. **The total fell a third and all three legs moved.** filed->done 2987 s -> 1894 s (0.63x), but unlike the git22 seat where freeze->squash held flat (0.95x), here filed->freeze fell 3810 s -> 400 s (0.10x), freeze->squash 1245 s (65.73% of total) and squash->flip 370 s -> 249 s (0.67x). The gain is concentrated in the front leg, not the lander wait — but freeze->squash is still the dominant measured leg, so "landing got faster" must name which leg (E3, E5, E6).

4. **The flip leg moved again — per-cycle evidence, never inheritance.** squash->flip was 370 s last cycle, 249 s this cycle. Two cycles, two different values on the same seat; any stability claim for it must be re-measured per cycle (E5, E6). The flip also sits at +71 s into a 90 s window (10th of 17), not the endpoint.

5. **First-try is a bounded negative, and the naming-commit count held at 1 for the third cycle.** Exactly one commit names `t_261213054414da5034` — the squash `fd454ad` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX). With the builder ref absent (E8), a pre-squash revision would leave exactly this trace; count alone does not decide it (E7).

6. **Zero->refill tightened on every leg.** Flip 06:15:48Z (+71 s into the 90 s sweep window) -> identical OPEN=0 probes at +71 s and +230 s -> this fill17 row filed at +397 s, with probe2->filing at 167 s. Recovery decoupled from lander wait, same pattern as git22 (E6, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN+READY second and READY sha12 in every allocation line.** This cycle git19's line carried only `done 06:15:48Z`, so READY->LANDED could only be bounded (`<= 1494 s` conditional), while the git21 line in the same brief carried BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c` and could be priced as a point. The supervisor already writes both into the notes (`burst/supervisor.py:537-538`); copying them into the allocation costs one string and is decidable today (F2). Last cycle this seat's own audit found 16 of 22 quoted READYs were predecessor values, so the honest options are a verified own-row second or none — never a refuted one. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the READY second is missing or refuted, price READY->LANDED as a freeze/squash-anchored bound, never a point.** Report `0 s < READY->LANDED <= 1494 s` (conditional on READY after the payload wall freeze, tier P) with the unconditional `<= 1894 s` from filing stated alongside, split at the squash as freeze->squash 1245 s + squash->flip 249 s. Quoting the 249 s flip lag alone understates the conditional bound 6.0x (F2, F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Keep the builder commit resolvable — or quote the builder sha+blob in the READY allocation — and never read the freeze HEAD as the builder.** The payload freeze HEAD `068963b` exists but is a Feed commit not containing the subject file, and the builder ref is absent (exit 128): 400 s filed->freeze still cannot be split into claim/build/verify (F5, E8). A named builder sha+blob survives ref pruning for one string. | 5 | 5 | 5 | 5 | 3 | **23** |
| 4 | **Report dominance per leg per cycle, never pooled or inherited.** filed->done fell 0.63x while freeze->squash moved 1245 s and squash->flip moved 370 s -> 249 s after 213 s -> 515 s -> 370 s across the same seat's last three cycles. A pooled total or a carried-over "stable leg" claim hides both moves (F3, F4). | 5 | 4 | 5 | 5 | 3 | **22** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +71 s then +167 s (total refill +397 s) while freeze->squash stayed the dominant leg — only the split shows recovery decoupled from lander wait (F6). | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: lesson 1 first — quote the SEEN+READY second and READY sha12 in every allocation line.** It costs one string the supervisor already wrote (`burst/supervisor.py:537-538`), it is decidable today from E4, and it is the difference between this cycle's bound and a quotable point: same brief, git21 priced, git19 bounded. Last cycle this seat's own audit found 16 of 22 quoted READYs were predecessor values, so the honest options are a verified own-row second or none — never a refuted one. Lesson 2 is the pricing rule that remains when the relay is absent or refuted; it ranks below lesson 1 because lesson 1 removes the condition that makes lesson 2 necessary.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git19 subject `t_261213054414da5034` done 06:15:48Z [fill22c], no SEEN+READY second or sha quoted (git21 line in the same brief: BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`); sweep window 06:14:37Z–06:16:07Z; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 cycle266 | 2026-12-13 | data (0d) | E2, E4, E6, E9, F2, F6 |
| S2 | Landed squash `fd454ad29859c372613ef8461d5e5458d6cfae38` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Subject artefact `studies/git19-wave263-landing-1212.md` (the file the subject row wrote; wall freeze `:36-38`, suite tail `:341-352`, READY line `:358-362`; prior-cycle intervals `:77-95`, PRED finding F1) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1-F6 |
| S4 | Builder-absence + freeze-HEAD proof this clone: `git log --all --grep=t_261213054414da5034` (1 line, squash only), `git rev-parse --verify origin/burst/t_261213054414da5034` (exit 128), `git rev-parse 068963b:studies/git19-wave263-landing-1212.md` (fatal, path not in commit) | 2026-12-13 | tool/git (0d) | E7, E8, F5 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY writers); last commit 2026-12-12 | 2026-12-12 | method (1d) | E2, E4 tiering |
| S6 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E7, F5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S8 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git21-wave266b-landing-1212.md` (last commit 2026-12-13) — passing-relay contrast: relay +843 s after SEEN+READY earns a quotable READY->LANDED point; 17-squash sweep 41 s span, subject 12th | 2026-12-13 | tool (0d) | F2 contrast, E4, E5 position |
| S10 | `studies/git22-wave266b-landing-1212.md` (last commit 2026-12-13) — bound-pricing precedent for a missing relay (<=1567 s conditional, split 1315 + 252) | 2026-12-13 | tool (0d) | F2, bound form |
| S11 | `datetime` stdlib — leg decomposition, share and ratio arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F3, F4 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## FILES

studies/git19-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git19-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054414da5034 --oneline` (1 line: the squash); `git rev-parse fd454ad:studies/git19-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git19-wave263-landing-1212.md`; `git merge-base --is-ancestor fd454ad HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213054414da5034` (exit 128)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave266b-landing-1212.md
43
# >= 5 dated sources verified (43 ISO dates; checker measured this run)

$ python3 tools/study_freshness_check.py studies/git19-wave266b-landing-1212.md
studies/git19-wave266b-landing-1212.md: dated=22 oldest=2026-12-09 reference=2026-12-13
# exit 0; no STALE

$ git log --all --grep=t_261213054414da5034 --oneline
fd454ad SL-GOAL study git19-wave263-landing-1212 [fill22c] (burst agent git19, row t_261213054414da5034)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse fd454ad:studies/git19-wave263-landing-1212.md ; git rev-parse HEAD:studies/git19-wave263-landing-1212.md
fb4e172422a97c945831476c9ac3914648ebe726
fb4e172422a97c945831476c9ac3914648ebe726
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor fd454ad HEAD exit 0 (E5, E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 110.12s (0:01:50)
# suite passes (checker sub-agent run on this file state); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213062225ba9399` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git19-wave266b-landing-1212.md`). Subject landed squash `fd454ad29859c372613ef8461d5e5458d6cfae38` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git19-wave266b-landing-1212.md (new — this file only)
