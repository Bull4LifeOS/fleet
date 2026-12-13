# git22 wave266b landing 1212: audited row t_261213054418816914 done 06:16:07Z — fill17 replacement study for seat zeroed by the 06:14-06:16Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git22-wave266b-landing-1212` · Seat: git22 · Allocation row (this study): `t_26121306223037aefe` (SL-GOAL fill17, cycle266 replacements; row-id decode filed 2026-12-13T06:22:30Z) · Subject row: `t_261213054418816914` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git22-wave263-landing-1212.md`; hub done 2026-12-13T06:16:07Z per this row's brief) · Landed sha: `18ed46c5a1686f2ea8047f279969c3668952f48e` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave266b-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave263-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave266b-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave266b-landing-1212.md` -> 0 lines;
`ls studies/*wave266b*` -> no files in this worktree at this freeze.
No row landed this slug first, so this file is written. No slug is reused: `studies/git22-wave263-landing-1212.md` (2026-12-13) is the subject artefact, not this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave263-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git22-wave263-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (`ls` exit 2, no such file).

- **ASKS:** One new file `studies/git22-wave266b-landing-1212.md` answering one question: seat git22's just-landed row `t_261213054418816914` — the fill22c row that wrote `studies/git22-wave263-landing-1212.md` — flipped done at 2026-12-13T06:16:07Z, the last flip of the seventeen-row 06:14:37Z–06:16:07Z tranche-2 sweep that zeroed the wave266b seats (leader probes 06:16:59Z + 06:19:38Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git22-wave263-landing-1212.md` (2026-12-13), refreshed by the passing-relay form at `studies/git44-wave266-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) this allocation quotes no SEEN+READY second and no READY sha for git22 at all (contrast the git21 line in the same brief, which relays SEEN+READY 05:57:42Z sha `ed529710291c`) — last cycle the relay existed but was refuted (predated filing by 2199 s, `studies/git22-wave263-landing-1212.md:42,87`); this cycle there is nothing to cross-check, so READY->LANDED is a bound, never a point; (2) the landed squash is git-anchored this cycle (`18ed46c`, 2026-12-13T06:11:55Z), so the bound splits cleanly at the squash: freeze->squash 1315 s + squash->flip 252 s; (3) filed->freeze collapsed to 342 s (0.34x the subject's own prior cycle) while freeze->squash held at 0.95x — the total 0.66x hides opposite leg moves, so per-leg reporting is re-earned this cycle too.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z), wall freeze 2026-12-13T06:33:49Z by `date -u` this run. Git: landed squash `18ed46c5a1686f2ea8047f279969c3668952f48e` (author == committer, 2026-12-13T01:11:55-05:00 = 2026-12-13T06:11:55Z; parent `8ac2eb1c470de482ac74ed737138d90ec7fe1740`; 1 file `studies/git22-wave263-landing-1212.md` +184; blob `a674e8fbc22f22bb538d21efa167c161cb5e835e` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213054418816914`). Builder ref `origin/burst/t_261213054418816914` absent (exit 128); the payload freeze HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` named at `studies/git22-wave263-landing-1212.md:48,180` resolves as an object but is a Feed commit (2026-12-13T00:46:54-05:00) that does not contain the subject file, so it is not the builder commit — builder legs stay NIC. Payload-quoted (tier P): subject wall freeze 2026-12-13T05:50:00Z at `studies/git22-wave263-landing-1212.md:25,48`, suite tail `5093 passed, 4 skipped, 312 xfailed in 100.83s` at `:173-174`, READY line at `:180` naming branch `burst/t_261213054418816914`. Brief relays (tier B): hub done 06:16:07Z; sweep window 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 (cycle266); this row filed 06:22:30Z (D). No SEEN+READY second or READY sha is quoted for git22 in the allocation. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD, builder-ref absence, freeze-HEAD containment); (3) decode both row ids and compute every leg with stdlib `datetime`, pricing READY->LANDED as a bound because no READY second is relayed; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced as a bound with the missing relay named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_261213054418816914` — the fill22c row that wrote `studies/git22-wave263-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:16:07Z, the final flip of the seventeen-row sweep window 06:14:37Z–06:16:07Z that zeroed the wave266b seats (leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set). Its allocation quotes a done second only: no SEEN+READY second, no READY sha, no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `18ed46c5a1686f2ea8047f279969c3668952f48e`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). With no READY second relayed, READY->LANDED is honestly a bound: `0 s < READY->LANDED <= 1909 s` from the filing decode, tightening to `<= 1567 s` if READY sits after the payload wall freeze 05:50:00Z (the payload already carries its SEEN tail and READY declaration, tier P), decomposing at the git-anchored squash into freeze->squash 1315 s + squash->flip 252 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against the subject's own prior cycle, filed->done fell to 0.66x (2890 s -> 1909 s) almost entirely from filed->freeze (994 s -> 342 s, 0.34x) and squash->flip (515 s -> 252 s, 0.49x), while freeze->squash held (1381 s -> 1315 s, 0.95x) — the stable leg this cycle is the lander wait, not the flip.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:18Z (D, row-id decode `t_261213054418816914`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:50:00Z (P, `studies/git22-wave263-landing-1212.md:25,48`); payload freeze HEAD `068963b` committer stamp 2026-12-13T05:46:54Z (P, `:48`)
- SEEN+READY relay: none quoted for git22 in this allocation (contrast git21 in the same brief: 05:57:42Z sha `ed529710291c`, B); content P at `studies/git22-wave263-landing-1212.md:173-174,180`, 2026-12-13
- Landed squash commit `18ed46c`: 2026-12-13T06:11:55Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:16:07Z (B); last of 17 flips in the window
- Wave266b sweep window: 2026-12-13T06:14:37Z–06:16:07Z, seventeen flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:22:30Z (D, row-id decode `t_26121306223037aefe`)
- This worktree HEAD: `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T06:31:29Z); wall freeze 2026-12-13T06:33:49Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), payload freeze HEAD `068963b` exists as a Feed commit not containing the subject file, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git22-wave263-landing-1212.md:25,48,173-174,180`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:16:07Z, sweep window, probes, scoped landed >=1306 (cycle266). A fused second is never split; this cycle no fused second is quoted for git22 at all, so nothing is cross-checked and nothing is refuted — the missing relay is named, never invented.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own SEEN and READY seconds, READY byline, the READY sha as named on the hub note, the builder commit, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:18Z | D | The row existed by this instant; start of the filed->done clock | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:50:00Z at `studies/git22-wave263-landing-1212.md:25,48`; suite tail at `:173-174` | P | By this instant the payload's CHECK had run; filed->freeze = 342 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY | No second or sha quoted for git22 in the allocation; content: suite tail `5093 passed, 4 skipped, 312 xfailed in 100.83s` at `studies/git22-wave263-landing-1212.md:173-174`, READY line at `:180` naming branch `burst/t_261213054418816914` (P); form at `burst/supervisor.py:537-538` | P + NIC | A checked READY existed by the squash (E5); the payload froze its green tail and its branch declaration | The subject's own SEEN/READY seconds, byline, or the sha the hub note named — all NIC; contrast the refuted relay last cycle (`studies/git22-wave263-landing-1212.md:42,87`, 2026-12-13), where a wrong second existed to discard |
| E5 | Landed squash commit `18ed46c` | 2026-12-13T06:11:55Z; parent `8ac2eb1c`; 1 file, +184; blob `a674e8fb...` == HEAD blob; ancestor of HEAD; freeze->squash = 1315 s (P->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row; last study squash in the 2026-12-13T06:11:12Z–06:11:55Z first-parent burst this run | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:16:07Z; +90 s into the 90 s window 06:14:37Z–06:16:07Z (the endpoint, last of 17); squash->flip 252 s (M->B derived) | B | Flip instant; squash->flip 252 s; READY->LANDED bounded in Derived intervals | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `18ed46c`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Count is 1 for the third cycle running on this seat (wave259, wave263, wave266b) — blob+ancestry still decides, count alone does not | A clean first-run verdict over the NIC legs (E2, E4) — a board-side FIX with no git trace would not appear |
| E8 | Builder commit resolvability | Builder ref absent (exit 128); payload freeze HEAD `068963b` resolves but is a Feed commit not containing the subject file (`git rev-parse 068963b:studies/git22-wave263-landing-1212.md` -> fatal) | M + NIC | filed->freeze (342 s) cannot be split into claim/build/verify, and the freeze HEAD must not be mistaken for the builder commit this cycle | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:16:59Z + 06:19:38Z OPEN=0 identical; this row filed 06:22:30Z (`t_26121306223037aefe` digits) | B + D | Seat zeroed at +52 s; refill row filed 383 s after the flip, 172 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T05:44:18Z -> 2026-12-13T05:50:00Z | **342** | 17.92% of filed->done |
| payload wall freeze -> landed squash | 05:50:00Z -> 06:11:55Z | **1315** | 68.88% of filed->done |
| landed squash -> hub LANDED | 06:11:55Z -> 06:16:07Z | **252** | 13.20% of filed->done |
| filed -> landed squash | 05:44:18Z -> 06:11:55Z | **1657** | 86.80% of filed->done |
| filed -> LANDED (total) | 05:44:18Z -> 06:16:07Z | **1909** | 100% |
| payload freeze -> LANDED (bound basis) | 05:50:00Z -> 06:16:07Z | **1567** | — |
| READY->LANDED (strict bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 1909** | — |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1567** | — |
| LANDED -> probe 1 / probe 2 | 06:16:07Z -> 06:16:59Z / 06:19:38Z | **52 / 211** | — |
| probe 1 -> probe 2 | 06:16:59Z -> 06:19:38Z | **159** | — |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:30Z | **172** | — |
| LANDED -> this row filed | 06:16:07Z -> 06:22:30Z | **383** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC and no relay second is quoted for git22 this cycle (E4), so no point value is quoted. The unconditional bound is **0 s < READY->LANDED <= 1909 s** (READY cannot precede filing). The tighter **<= 1567 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git22-wave263-landing-1212.md:173-174`) and the READY declaration (`:180`). The git-anchored split at the squash is freeze->squash 1315 s + squash->flip 252 s = 1567 s (83.9% / 16.1% of the conditional bound); quoting the 252 s flip lag alone as "READY->LANDED" would understate the conditional bound 6.2x.

Contrast with the subject's own cycle (tier B+P+M at `studies/git22-wave263-landing-1212.md:77-95`, 2026-12-13): that row's filed->done was 2890 s, filed->freeze 994 s, freeze->squash 1381 s, squash->flip 515 s, one naming commit, probe->filing 194 s. This cycle on the same seat: filed->done 1909 s (0.66x, -981 s), filed->freeze 342 s (0.34x, -652 s), freeze->squash 1315 s (0.95x, -66 s, still the largest measured leg at 68.88%), squash->flip 252 s (0.49x, -263 s), one naming commit, probe2->filing 172 s (0.89x, -22 s), done->probe1 52 s (from 162 s). The total shrank by a third while the largest leg barely moved — most of the gain is front-leg and flip-leg, not lander wait. The subject's flip also moved within its window: +53 s into a 168 s window last cycle, the +90 s endpoint of a 90 s window this cycle (last of 17, tier B).

## Findings

1. **PASS-EQUIV holds for the landed squash: `18ed46c` blob == HEAD blob for `studies/git22-wave263-landing-1212.md`** (`a674e8fbc22f22bb538d21efa167c161cb5e835e` both sides; squash ancestor of HEAD). The subject row wrote the wave263 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **No relay second exists to grade this cycle — missing, not refuted.** Last cycle the allocation carried a fused SEEN+READY second that arithmetic refuted (04:10:49Z, 2199 s before filing, `studies/git22-wave263-landing-1212.md:42,100`, 2026-12-13). This cycle the git22 allocation line quotes only `done 06:16:07Z [fill22c]` — no second, no sha — while the git21 line in the same brief relays SEEN+READY 05:57:42Z sha `ed529710291c`. A missing relay cannot be cross-checked, split, or priced as a point; the bound in Derived intervals is the honest price (E4).

3. **The total fell a third; the dominant leg did not move.** filed->done 2890 s -> 1909 s (0.66x), but freeze->squash only 1381 s -> 1315 s (0.95x) and rose to 68.88% of the total. The improvement is filed->freeze 994 s -> 342 s (0.34x) plus squash->flip 515 s -> 252 s (0.49x). Reporting the 0.66x total as "landing got faster" would credit the lander wait with a gain that happened in the front and flip legs (E3, E5, E6).

4. **The flip leg halved where last cycle it doubled — per-cycle evidence, never inheritance.** squash->flip was called stable at 213 s, then measured 515 s (2.42x) in the subject's cycle, now 252 s (0.49x). Three cycles, three different values for the same leg on the same seat; any stability claim for it must be re-measured per cycle (E5, E6).

5. **First-try is a bounded negative, and the naming-commit count held at 1 for the third cycle.** Exactly one commit names `t_261213054418816914` — the squash `18ed46c` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX). With the builder ref absent (E8), a pre-squash revision would leave exactly this trace; count alone does not decide it (E7).

6. **Zero->refill tightened on every leg.** Flip 06:16:07Z (the +90 s endpoint of the 90 s sweep window) -> identical OPEN=0 probes at +52 s and +211 s (subject's own cycle: +162 s / +326 s) -> this fill17 row filed at +383 s, with probe2->filing at 172 s (prior cycle 194 s) and probe1->probe2 at 159 s (prior 164 s). The recovery leg improved while freeze->squash stayed flat — again two independent clocks (E6, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN+READY second and READY sha12 in every allocation line.** This cycle git22's line carried only `done 06:16:07Z`, so READY->LANDED could only be bounded (`<= 1567 s` conditional), while the git21 line in the same brief carried SEEN+READY 05:57:42Z sha `ed529710291c` and could be priced as a point. The supervisor already writes both into the notes (`burst/supervisor.py:537-538`); copying them into the allocation costs one string and is decidable today (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the READY second is missing or refuted, price READY->LANDED as a freeze/squash-anchored bound, never a point.** Report `0 s < READY->LANDED <= 1567 s` (conditional on READY after the payload wall freeze, tier P) with the unconditional `<= 1909 s` from filing stated alongside, split at the squash as freeze->squash 1315 s + squash->flip 252 s. Quoting the 252 s flip lag alone understates the conditional bound 6.2x (F2, F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Keep the builder commit resolvable — or quote the builder sha+blob in the READY allocation — and never read the freeze HEAD as the builder.** The payload freeze HEAD `068963b` exists but is a Feed commit not containing the subject file, and the builder ref is absent (exit 128): 342 s filed->freeze still cannot be split into claim/build/verify (F5, E8). A named builder sha+blob survives ref pruning for one string. | 5 | 5 | 5 | 5 | 3 | **23** |
| 4 | **Report dominance per leg per cycle, never pooled or inherited.** filed->done fell 0.66x while freeze->squash held 0.95x and squash->flip moved 515 s -> 252 s after moving 213 s -> 515 s the cycle before. A pooled total or a carried-over "stable leg" claim hides both moves (F3, F4). | 5 | 4 | 5 | 5 | 3 | **22** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +52 s then +172 s (total refill +383 s) while freeze->squash stayed flat — only the split shows recovery decoupled from lander wait (F6). | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: lesson 1 first — quote the SEEN+READY second and READY sha12 in every allocation line.** It costs one string the supervisor already wrote (`burst/supervisor.py:537-538`), it is decidable today from E4, and it is the difference between this cycle's bound and a quotable point: same brief, git21 priced, git22 bounded. Lesson 2 is the pricing rule that remains when the relay is absent or refuted; it ranks below lesson 1 because lesson 1 removes the condition that makes lesson 2 necessary.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git22 subject `t_261213054418816914` done 06:16:07Z [fill22c], no SEEN+READY second or sha quoted (git21 line in the same brief: SEEN+READY 05:57:42Z sha `ed529710291c`); sweep window 06:14:37Z–06:16:07Z; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 cycle266 | 2026-12-13 | data (0d) | E2, E4, E6, E9, F2, F6 |
| S2 | Landed squash `18ed46c5a1686f2ea8047f279969c3668952f48e` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Subject artefact `studies/git22-wave263-landing-1212.md` (the file the subject row wrote; wall freeze `:25,48`, suite tail `:173-174`, READY line `:180`; prior-cycle intervals `:77-95`, refuted relay `:42,87,100`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1-F6 |
| S4 | Builder-absence + freeze-HEAD proof this clone: `git log --all --grep=t_261213054418816914` (1 line, squash only), `git rev-parse --verify origin/burst/t_261213054418816914` (exit 128), `git rev-parse 068963b:studies/git22-wave263-landing-1212.md` (fatal, path not in commit) | 2026-12-13 | tool/git (0d) | E7, E8, F5 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY writers); last commit 2026-12-12 | 2026-12-12 | method (1d) | E2, E4 tiering |
| S6 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E7, F5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S8 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git44-wave266-landing-1212.md` (last commit 2026-12-13) — passing-relay contrast: relay +1651 s after filing earns a quotable READY->LANDED point | 2026-12-13 | tool (0d) | F2 contrast, E4 |
| S10 | `datetime` stdlib — leg decomposition, share and ratio arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F3, F4 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054418816914 --oneline` (1 line: the squash); `git rev-parse 18ed46c:studies/git22-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave263-landing-1212.md`; `git merge-base --is-ancestor 18ed46c HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213054418816914` (exit 128)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave266b-landing-1212.md
42
# >= 5 dated sources verified (checker measured pre-append file at 42; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave266b-landing-1212.md
studies/git22-wave266b-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_261213054418816914 --oneline
18ed46c SL-GOAL study git22-wave263-landing-1212 [fill22c] (burst agent git22, row t_261213054418816914)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse 18ed46c:studies/git22-wave263-landing-1212.md ; git rev-parse HEAD:studies/git22-wave263-landing-1212.md
a674e8fbc22f22bb538d21efa167c161cb5e835e
a674e8fbc22f22bb538d21efa167c161cb5e835e
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor 18ed46c HEAD exit 0 (E5, E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 102.74s (0:01:42)
# suite passes (checker sub-agent run on this file state); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121306223037aefe` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git22-wave266b-landing-1212.md`). Subject landed sha `18ed46c5a1686f2ea8047f279969c3668952f48e` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git22-wave266b-landing-1212.md (new — this file only)
