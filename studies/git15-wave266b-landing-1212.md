# git15 wave266b landing 1212: audited row t_261213054408b71c13 done 06:14:47Z — fill17 replacement study for seat zeroed by the 06:14:37Z–06:16:07Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git15-wave266b-landing-1212` · Seat: git15 · Allocation row (this study): `t_2612130622206a0aae` (SL-GOAL fill17, cycle266 replacements; row-id decode filed 2026-12-13T06:22:20Z) · Subject row: `t_261213054408b71c13` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git15-wave263-landing-1212.md`; hub done 2026-12-13T06:14:47Z per this row's brief) · Landed squash: `be097ae9dc8b2385813bee8d85dceed151aa9789` (git-measured this run; committer 2026-12-13T06:11:18Z; ancestor of HEAD, of `origin/main` and of local `main`, all `7b204c92b2fc3cfe3efba6d22895582a66932f81` at this freeze)

FILES: studies/git15-wave266b-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git15-wave263-landing-1212.md`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git15-wave266b-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git15-wave266b-landing-1212.md` -> 0 lines;
`ls studies/*wave266b*` -> no git15 slug present at this freeze.
No row landed this slug first, so this file is written. No slug is reused: `studies/git15-wave263-landing-1212.md` (2026-12-13) is the subject artefact, not this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git15-wave263-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write.

- **ASKS:** One new file `studies/git15-wave266b-landing-1212.md` auditing seat git15's just-landed row `t_261213054408b71c13` (done 06:14:47Z, zeroing the seat with sixteen others; leader probes 06:16:59Z + 06:19:38Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's subject file `studies/git15-wave263-landing-1212.md` (2026-12-13) and the passing-relay form at `studies/git22-wave266b-landing-1212.md` (2026-12-13). What is new measured this cycle, against those predecessors: (1) this allocation quotes no SEEN+READY second and no READY sha for git15 at all (contrast the git21 line in the same brief, which relays SEEN+READY 05:57:42Z sha `ed529710291c`) — and the subject's own wave263 study already refuted the cohort's stale stated READY 03:59:46Z as not this row's own (it predates this row's filing by 2854 s); this cycle there is nothing to cross-check, so READY->LANDED is a bound, never a point; (2) the landed squash is git-anchored this cycle (`be097ae`, 2026-12-13T06:11:18Z), so the bound splits cleanly at the squash: freeze->squash 1297 s + squash->flip 209 s; (3) the row is 3rd of the 17 fill17 squashes in both commit order and hub order, +4 s into a 41 s sweep, with squash->hub 209 s near the sweep's low end (203–252 s) — pass position, not per-row speed.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z; `origin/main` and local `main` are the same sha this freeze). Git: landed squash `be097ae9dc8b2385813bee8d85dceed151aa9789` (author == committer B4L Fleet, 2026-12-13T01:11:18-05:00 = 2026-12-13T06:11:18Z; parent `06e132d59a94449e14fd73e0cddb4ca89677d90f`, the git32 wave263 squash at 06:11:16Z; 1 file +324; blob `e036f0b7c8b1a974b07f90c187387ce08f5913ef` equal on squash and HEAD; ancestor of HEAD, of `origin/main` and of local `main`; `git log --all --grep=t_261213054408b71c13` = exactly that 1 commit; no `origin/burst/t_261213054408b71c13` ref in this clone; the payload freeze HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` resolves as a Feed commit (committer 2026-12-13T05:46:54Z) that does not contain the subject file). Payload-quoted (tier P): subject wall freeze 2026-12-13T05:49:41Z at `studies/git15-wave263-landing-1212.md:41`; payload freeze HEAD `068963b` at `:38`; suite tail `5093 passed, 4 skipped, 312 xfailed in 87.57s` at `:307`; READY line at `:323` naming branch `burst/t_261213054408b71c13` sha `3d774df8653a9c2674c669b72a45d913a2ca16ce` (not an object in this clone, `cat-file` fatal). Brief relays (tier B): hub done 06:14:47Z; sweep window 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 (cycle266); this row filed 06:22:20Z (D). No SEEN+READY second or READY sha is quoted for git15 in the allocation. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD, builder-ref absence, freeze-HEAD containment); (3) decode both row ids and compute every leg with stdlib `datetime`, pricing READY->LANDED as a bound because no READY second is relayed; (4) position the row in the 17-squash sweep; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced as a bound with the missing relay named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git15's subject row `t_261213054408b71c13` — the fill22c row that wrote `studies/git15-wave263-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:14:47Z, the third flip of the seventeen-row 06:14:37Z–06:16:07Z tranche-2 sweep that zeroed the wave266b seats (leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set). Its allocation quotes a done second only: no SEEN+READY second, no READY sha, no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `be097ae9dc8b2385813bee8d85dceed151aa9789`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). With no READY second relayed, READY->LANDED is honestly a bound: `0 s < READY->LANDED <= 1839 s` from the filing decode, tightening to `<= 1506 s` if READY sits after the payload wall freeze 05:49:41Z (the payload already carries its SEEN tail and READY declaration, tier P), decomposing at the git-anchored squash into freeze->squash 1297 s + squash->flip 209 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against the tranche's own sweep, the row is 3rd of 17, +4 s into a 41 s sweep, with a 209 s squash->flip near the sweep's low end (203–252 s) — pass position, not per-row speed.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:08Z (D, row-id decode `t_261213054408b71c13`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:49:41Z (P, `studies/git15-wave263-landing-1212.md:41`); payload freeze HEAD `068963b` committer stamp 2026-12-13T05:46:54Z (P, `:38`)
- SEEN+READY relay: none quoted for git15 in this allocation (contrast git21 in the same brief: 05:57:42Z sha `ed529710291c`, B); content P at `studies/git15-wave263-landing-1212.md:307,323`, 2026-12-13
- Landed squash commit `be097ae`: 2026-12-13T06:11:18Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:14:47Z (B); 3rd of 17 flips in the window 06:14:37Z–06:16:07Z
- Wave266b sweep window: 2026-12-13T06:14:37Z–06:16:07Z, seventeen flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:22:20Z (D, row-id decode `t_2612130622206a0aae`)
- This worktree HEAD: `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T06:31:29Z); wall freeze by `date -u` see §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), payload freeze HEAD `068963b` exists as a Feed commit not containing the subject file, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git15-wave263-landing-1212.md:38,41,307,323`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:14:47Z, sweep window, probes, scoped landed >=1306 (cycle266). A fused second is never split; this cycle no fused second is quoted for git15 at all, so nothing is cross-checked and nothing is refuted — the missing relay is named, never invented.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own SEEN and READY seconds, READY byline, the READY sha as named on the hub note, the builder commit, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:08Z | D | The row existed by this instant; start of the filed->done clock | When git15 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:49:41Z at `studies/git15-wave263-landing-1212.md:41`; suite tail at `:307` | P | By this instant the payload's CHECK had run; filed->freeze = 333 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY | No second or sha quoted for git15 in the allocation; content: suite tail `5093 passed, 4 skipped, 312 xfailed in 87.57s` at `studies/git15-wave263-landing-1212.md:307`, READY line at `:323` naming branch `burst/t_261213054408b71c13` sha `3d774df8653a9c2674c669b72a45d913a2ca16ce` (not an object in this clone, `cat-file` fatal) | P + NIC | A checked READY existed by the squash (E5); the payload froze its green tail and its branch declaration | The subject's own SEEN/READY seconds, byline, or the sha the hub note named — all NIC; the wave263 study already refuted the cohort's stale stated READY 03:59:46Z as not this row's own (predates filing by 2854 s) |
| E5 | Landed squash commit `be097ae` | 2026-12-13T06:11:18Z; parent `06e132d5` (git32 squash, 06:11:16Z); 1 file, +324; blob `e036f0b7...` == HEAD blob; ancestor of HEAD; freeze->squash = 1297 s (P->M derived); 3rd of 17 squashes (commit order and hub order identical) | M | The content main carries, byte-identical to HEAD; the only commit naming the row; +4 s into the 41 s sweep | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:14:47Z; +10 s into the 90 s window 06:14:37Z–06:16:07Z (3rd of 17); squash->flip 209 s (M->B derived) | B | Flip instant; squash->flip 209 s; READY->LANDED bounded in Derived intervals | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `be097ae`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Count is 1 for this row | A clean first-run verdict over the NIC legs (E2, E4) — a board-side FIX with no git trace would not appear |
| E8 | Builder commit resolvability | Builder ref absent (exit 128); payload freeze HEAD `068963b` resolves but is a Feed commit not containing the subject file (`git rev-parse 068963b:studies/git15-wave263-landing-1212.md` -> fatal) | M + NIC | filed->freeze (333 s) cannot be split into claim/build/verify, and the freeze HEAD must not be mistaken for the builder commit this cycle | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:16:59Z + 06:19:38Z OPEN=0 identical; this row filed 06:22:20Z (`t_2612130622206a0aae` digits) | B + D | Seat zeroed; refill row filed 453 s after the flip, 162 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1–E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T05:44:08Z -> 2026-12-13T05:49:41Z | **333** | 18.11% of filed->done |
| payload wall freeze -> landed squash | 05:49:41Z -> 06:11:18Z | **1297** | 70.53% of filed->done |
| landed squash -> hub LANDED | 06:11:18Z -> 06:14:47Z | **209** | 11.36% of filed->done |
| filed -> landed squash | 05:44:08Z -> 06:11:18Z | **1630** | 88.64% of filed->done |
| filed -> LANDED (total) | 05:44:08Z -> 06:14:47Z | **1839** | 100% |
| payload freeze -> LANDED (bound basis) | 05:49:41Z -> 06:14:47Z | **1506** | — |
| READY->LANDED (strict bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 1839** | — |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1506** | — |
| LANDED -> probe 1 / probe 2 | 06:14:47Z -> 06:16:59Z / 06:19:38Z | **132 / 291** | — |
| probe 1 -> probe 2 | 06:16:59Z -> 06:19:38Z | **159** | — |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:20Z | **162** | — |
| LANDED -> this row filed | 06:14:47Z -> 06:22:20Z | **453** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC and no relay second is quoted for git15 this cycle (E4), so no point value is quoted. The unconditional bound is **0 s < READY->LANDED <= 1839 s** (READY cannot precede filing). The tighter **<= 1506 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git15-wave263-landing-1212.md:307`) and the READY declaration (`:323`). The git-anchored split at the squash is freeze->squash 1297 s + squash->flip 209 s = 1506 s (86.1% / 13.9% of the conditional bound); quoting the 209 s flip lag alone as "READY->LANDED" would understate the conditional bound 7.2x.

Position in the 17-squash sweep (M + B): first-parent git times run git42 `ab27b9c` 06:11:14Z … git15 `be097ae` 06:11:18Z (3rd, +4 s) … git22 `18ed46c` 06:11:55Z (17th); the brief's hub dones 06:14:37Z … git15 06:14:47Z (3rd, +10 s) … 06:16:07Z sort to the same seat order (verified by python sort this run; git21's study recorded identical commit/hub order for the same sweep). Immediate neighbours agree in both clocks (git32 −2 s git / −? hub; git23 +3 s git). Squash->hub is 203–252 s across the 17 — a recording sweep behind the commits, not seventeen independent delays (E5, E6).

## Findings

1. **PASS-EQUIV holds for the landed squash: `be097ae` blob == HEAD blob for `studies/git15-wave263-landing-1212.md`** (`e036f0b7c8b1a974b07f90c187387ce08f5913ef` both sides; squash ancestor of HEAD, of `origin/main` and of local `main`). The subject row wrote the wave263 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **No relay second exists to grade this cycle — missing, not refuted.** Last cycle (wave263) the cohort carried a fused SEEN+READY second that arithmetic refuted for the fill25 subject (03:59:46Z, 2854 s before filing, `studies/git15-wave263-landing-1212.md:116,161`, 2026-12-13). This cycle the git15 allocation line quotes only `done 06:14:47Z [fill22c]` — no second, no sha — while the git21 line in the same brief relays SEEN+READY 05:57:42Z sha `ed529710291c`. A missing relay cannot be cross-checked, split, or priced as a point; the bound in Derived intervals is the honest price (E4).

3. **The dominant leg is the lander wait, and it barely moves with position.** filed->done 1839 s splits 333 s (18.1%) filed->freeze + 1297 s (70.5%) freeze->squash + 209 s (11.4%) squash->flip. The row is 3rd of 17 with a 209 s flip lag near the sweep's low end (203–252 s); READY->squash is mostly queue wait for the pass to start, not per-row work. Reporting the 1839 s total or the 209 s flip alone as "landing latency" misattributes both (E3, E5, E6).

4. **The flip lag tracks sweep position, not a stable proportion.** Across the 17 seats, squash->hub runs 203–252 s increasing with position (git42 1st: 203 s; git22 17th: 252 s); git15 3rd sits at 209 s. No single proportion (earlier cycles quoted 18% or 23%) is a law; pass-start wait and within-pass position must be reported per row (E6, E9).

5. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one commit names `t_261213054408b71c13` — the squash `be097ae` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX). With the builder ref absent (E8), a pre-squash revision would leave exactly this trace; count alone does not decide it (E7).

6. **Zero->refill: detection and filing both sit inside the probe window.** Flip 06:14:47Z -> identical OPEN=0 probes at +132 s and +291 s -> this fill17 row filed at +453 s, with probe2->filing at 162 s. The filing leg stays tight (~2.7 min) while detection ranges with sweep position; pooling hides which half moved (E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN+READY second and READY sha12 in every allocation line.** This cycle git15's line carried only `done 06:14:47Z`, so READY->LANDED could only be bounded (`<= 1506 s` conditional), while the git21 line in the same brief carried SEEN+READY 05:57:42Z sha `ed529710291c` and could be priced as a point. The supervisor already writes both into the notes (`burst/supervisor.py:537-538`); copying them into the allocation costs one string and is decidable today (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the READY second is missing or refuted, price READY->LANDED as a freeze/squash-anchored bound, never a point.** Report `0 s < READY->LANDED <= 1506 s` (conditional on READY after the payload wall freeze, tier P) with the unconditional `<= 1839 s` from filing stated alongside, split at the squash as freeze->squash 1297 s + squash->flip 209 s. Quoting the 209 s flip lag alone understates the conditional bound 7.2x (F2, F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Keep the builder commit resolvable — or quote the builder sha+blob in the READY allocation — and never read the freeze HEAD as the builder.** The payload freeze HEAD `068963b` exists but is a Feed commit not containing the subject file, and the builder ref is absent (exit 128): 333 s filed->freeze still cannot be split into claim/build/verify (F5, E8). A named builder sha+blob survives ref pruning for one string. | 5 | 5 | 5 | 5 | 3 | **23** |
| 4 | **Measure pass-start wait and within-pass position per row; retire any fixed READY->LANDED split.** Splits on this seat now read 82/18, 82/18, 82/18, 53/47, 77/23 on git21 and 70.5/11.4 here; totals swing 329–2147 s; this row 3rd of 17 with +4 s into a 41 s sweep and a 203–252 s ordered recording sweep behind the commits. A proportion quoted without pass-start wait and position is not evidence (F3, F4). | 4 | 5 | 5 | 4 | 3 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** This cycle: flip->probe1 132 s, probe2->filing 162 s, flip->filing 453 s. The filing leg is consistently tight (~3 min) while detection swings with sweep position; pooling hides which half moved (E9, F6). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — quote the SEEN+READY second and READY sha in every allocation line.** It leads outright (25/25) and is the one change that converts a bound back into a priced point at the cost of one string, the same gap the git21 audit (2026-12-13) already flagged and that this cycle's git15 line still lacks.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git15 subject `t_261213054408b71c13` done 06:14:47Z [fill22c]; probes 06:16:59Z + 06:19:38Z OPEN=0; sweep window 06:14:37Z–06:16:07Z, seventeen flips; scoped landed >=1306 (cycle266) | 2026-12-13 | data (0d) | E5, E6, E9, F2, F3, F4 |
| S2 | Landing squash `be097ae9dc8b2385813bee8d85dceed151aa9789` (author/committer stamps, parent `06e132d5`, diff +324, blob id `e036f0b7...`, `merge-base --is-ancestor` vs HEAD and both mains, `cat-file`/`rev-parse` negatives for `3d774df8653a9c2674c669b72a45d913a2ca16ce` and the freeze HEAD, this clone) | 2026-12-13 | tool/git (0d) | E4, E5, E7, E8, F1 |
| S3 | Landed payload itself, `studies/git15-wave263-landing-1212.md` (freeze HEAD `:38`, wall freeze `:41`, suite tail `:307`, READY line `:323`, stated-READY refutation `:116,161`) | 2026-12-13 | tool (0d) | E3, E4, E8, F2, F4, F6 |
| S4 | First-parent neighbours in the same sweep: previous `06e132d5` (git32, 06:11:16Z), next `eb5e510` (git23, 06:11:21Z), sweep first `ab27b9c` (git42, 06:11:14Z), sweep last `18ed46c` (git22, 06:11:55Z); the other fifteen fill22c squash times read from the same first-parent run | 2026-12-13 | tool/git (0d) | E5, E6, F3, F4 |
| S5 | `superleader/land_gate.py:110,113,137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7 |
| S6 | `burst/supervisor.py:102-106,537-538` — `notes_of` keeps `by`/`note`, drops `at`; SEEN then READY writers (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, F1 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git21-wave266b-landing-1212.md` (landed squash `b7ca6f4c91933289eb893d43af86099b01b57c24`, committer 2026-12-13T06:11:45Z) — passing-relay form, sweep-order precedent and source table template | 2026-12-13 | tool (0d) | Method template, F3, F4 |
| S10 | `datetime` stdlib — leg decomposition, sweep-position and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1–S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git15-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054408b71c13 --oneline` (1 line: the squash); `git rev-parse be097ae9dc8b2385813bee8d85dceed151aa9789:studies/git15-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git15-wave263-landing-1212.md`; `git merge-base --is-ancestor be097ae9dc8b2385813bee8d85dceed151aa9789 HEAD`, `--is-ancestor be097ae9dc8b2385813bee8d85dceed151aa9789 origin/main` and `--is-ancestor be097ae9dc8b2385813bee8d85dceed151aa9789 main` (exit 0); `git cat-file -t 3d774df8653a9c2674c669b72a45d913a2ca16ce` -> fatal (READY-sha object absent in clone, E4); `git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git15-wave263-landing-1212.md` -> fatal (path not in that commit, E8)

## CHECK output (measured, not claimed; freeze by `date -u` this run, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave266b-landing-1212.md
39
# >= 5 dated sources verified (count on file state before this block was filled)

$ python3 tools/study_freshness_check.py studies/git15-wave266b-landing-1212.md
studies/git15-wave266b-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213054408b71c13 --oneline
be097ae SL-GOAL study git15-wave263-landing-1212 [fill22c] (burst agent git15, row t_261213054408b71c13)
# exactly one commit in clone -> builder tip NIC this cycle (E4, E7)

$ git rev-parse be097ae9dc8b2385813bee8d85dceed151aa9789:studies/git15-wave263-landing-1212.md ; git rev-parse HEAD:studies/git15-wave263-landing-1212.md
e036f0b7c8b1a974b07f90c187387ce08f5913ef
e036f0b7c8b1a974b07f90c187387ce08f5913ef
# PASS-EQUIV squash==HEAD (F1); merge-base --is-ancestor HEAD, origin/main and main all exit 0

$ git cat-file -t 3d774df8653a9c2674c669b72a45d913a2ca16ce
fatal: Not a valid object name 3d774df8653a9c2674c669b72a45d913a2ca16ce
# exit 128: allocation-quoted READY sha object absent in clone (E4)

$ git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git15-wave263-landing-1212.md
fatal: path 'studies/git15-wave263-landing-1212.md' exists on disk, but not in '068963b12fe7532eb4bdc3562a96d94d7c5e1f6a'
# exit 128: the payload freeze HEAD is a Feed commit not containing the study (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 104.85s (0:01:44)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130622206a0aae` @ `7b204c92b2fc3cfe3efba6d22895582a66932f81` (this worktree's freeze HEAD, == `origin/main` == local `main` at measurement; this file's own commit sha cannot appear inside itself and is reported in the row's RESULT line). Subject landed squash `be097ae9dc8b2385813bee8d85dceed151aa9789` (git-measured, ancestor of HEAD and of both mains, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git15-wave266b-landing-1212.md (new — this file only)