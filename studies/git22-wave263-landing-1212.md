# git22 wave263 landing 1212: audited row t_26121304472832f0a0 done 05:35:38Z — fill25 replacement study for seat zeroed by the 05:34-05:37Z sweep wave

Study date: 2026-12-13

Slug: `git22-wave263-landing-1212` · Seat: git22 · Allocation row: `t_261213054418816914` (SL-GOAL fill22c, cycle263 replacement; row-id decode filed 2026-12-13T05:44:18Z) · Subject row: `t_26121304472832f0a0` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git22-wave259-landing-1212.md`; hub done 2026-12-13T05:35:38Z per this row's brief) · Landed sha: `9034843d333991d20bb3e184dd26fe0e49f21a0e` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave263-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave259-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave263-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave263-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave263*` file exists in this worktree at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave259-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave263-landing-1212.md` answering one question: seat git22's just-landed row `t_26121304472832f0a0` — the fill25 row that wrote `studies/git22-wave259-landing-1212.md` — flipped done at 2026-12-13T05:35:38Z, inside the twenty-two-row 05:34:45Z–05:37:33Z sweep (leader probes 05:38:20Z + 05:41:04Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git22-wave259-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave259 audited wave256's row, so this is a sixth-generation audit (wave228 <- wave247 <- wave251 <- wave256 <- wave259 <- wave263); (2) the allocation's fused SEEN+READY second (04:10:49Z) is refuted by row-id arithmetic this cycle — it predates the subject's filing (04:47:28Z) by 2199 s and exactly equals the predecessor row's relay second at `studies/git22-wave259-landing-1212.md:42`, so READY->LANDED must be priced as a freeze/squash-anchored bound, never as a point from that relay; (3) the squash->flip leg, called the stable leg last cycle (213 s), is 515 s this cycle (2.42x) while probe->filing repeats at exactly 194 s, so stability claims must be re-earned per leg per cycle, never carried over.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (committer 2026-12-13T05:46:54Z), wall freeze 2026-12-13T05:50:00Z. Git: landed squash `9034843d333991d20bb3e184dd26fe0e49f21a0e` (committer 2026-12-13T05:27:03Z, converted from offset -05:00; parent `73d5dae191275cf1b0cefa69a57e345b180e18c7`; 1 file `studies/git22-wave259-landing-1212.md` +183; blob `eec5cca3ad8782c8aef7680ecf988ee6f5bf5dd9` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_26121304472832f0a0`). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 110.51s` at `studies/git22-wave259-landing-1212.md:173`, its READY line at `:179`, and its wall freeze 2026-12-13T05:04:02Z at `:25,48`. Brief relays (tier B): hub done 05:35:38Z; sweep window 05:34:45Z–05:37:33Z, twenty-two flips; probes 05:38:20Z + 05:41:04Z OPEN=0 identical; scoped landed >=1264 (cycle263). The allocation's fused SEEN+READY relay second 04:10:49Z is graded refuted (see Evidence boundary): it cannot be the subject's own READY second. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids, cross-check the brief relay second against the filing decode, and compute every leg with stdlib `datetime`, keeping the fused/invalid-relay bound honest; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its bound and the refuted relay named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_26121304472832f0a0` — the fill25 row that wrote `studies/git22-wave259-landing-1212.md` — was flipped done on the hub at 2026-12-13T05:35:38Z, inside the twenty-two-row sweep window 05:34:45Z–05:37:33Z that zeroed the wave263 seats (leader probes 05:38:20Z and 05:41:04Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (04:10:49Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `9034843d333991d20bb3e184dd26fe0e49f21a0e`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). The brief's fused relay second is refuted for this row: 04:10:49Z predates the subject filing 04:47:28Z by 2199 s and is second-for-second the predecessor row's relay (`studies/git22-wave259-landing-1212.md:42`), so the naive READY->LANDED point of 5089 s (176% of the whole filed->done clock) is impossible and is discarded. Honestly graded, `0 s < READY->LANDED <= 2890 s` from the filing decode, tightening to `<= 1896 s` if READY sits after the payload wall freeze 05:04:02Z (the payload already carries its SEEN tail and READY declaration, tier P), decomposing at the git-anchored squash into freeze->squash 1381 s + squash->flip 515 s = 1896 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against last cycle, filed->done grew 1.43x (2018 s -> 2890 s) and squash->flip 2.42x (213 s -> 515 s) — the leg called stable last cycle moved most — while probe2->refill-filing repeated at exactly 194 s.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:28Z (D, row-id decode `t_26121304472832f0a0`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:04:02Z (P, `studies/git22-wave259-landing-1212.md:25,48`)
- Brief-relayed fused SEEN+READY: 2026-12-13T04:10:49Z (B provenance, REFUTED as this row's own second — predates filing by 2199 s; exactly equals the predecessor row's relay at `studies/git22-wave259-landing-1212.md:42`); content P at `studies/git22-wave259-landing-1212.md:173,179`, 2026-12-13
- Landed squash commit `9034843`: 2026-12-13T05:27:03Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T05:35:38Z (B)
- Wave263 sweep window: 2026-12-13T05:34:45Z–05:37:33Z, twenty-two flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T05:44:18Z (D, row-id decode `t_261213054418816914`)
- This worktree HEAD: `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (committer 2026-12-13T05:46:54Z); wall freeze 2026-12-13T05:50:00Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git22-wave259-landing-1212.md:25,48,173,179`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 05:35:38Z, sweep window, probes, scoped landed >=1264 (cycle263). A fused second is never split. The allocation's fused SEEN+READY second 04:10:49Z carries B provenance but is **refuted as this row's own READY second** by tier-D arithmetic (it predates the tier-D filing instant, and matches the predecessor's relay second-for-second); a refuted relay is named and discarded, never averaged in.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run), including the refutation bound 2199 s.
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no valid seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:28Z | D | The row existed by this instant; start of the filed->done clock; also the refutation anchor for E4 | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:04:02Z at `studies/git22-wave259-landing-1212.md:25,48`; suite tail at `:173` | P | By this instant the payload's CHECK had run; filed->freeze = 994 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused relay) | Brief relay 2026-12-13T04:10:49Z REFUTED (B provenance; predates E1 by 2199 s; equals predecessor relay at `studies/git22-wave259-landing-1212.md:42`); content: suite tail `5093 passed, 4 skipped, 312 xfailed in 110.51s` at `studies/git22-wave259-landing-1212.md:173`, READY line at `:179` naming branch `burst/t_26121304472832f0a0` (P) | B(refuted) + P | A checked READY existed by the squash (E5); the payload froze its green tail and its branch declaration | The subject's own SEEN/READY seconds, byline, or the sha the hub note named — all NIC |
| E5 | Landed squash commit `9034843` | 2026-12-13T05:27:03Z; parent `73d5dae1`; 1 file, +183; blob `eec5cca3...` == HEAD blob; ancestor of HEAD; freeze->squash = 1381 s (P->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T05:35:38Z; +53 s into the 168 s window 05:34:45Z–05:37:33Z | B | Flip instant; squash->flip 515 s (M->B derived); READY->LANDED bounded in Derived intervals | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `9034843`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Count is 1 for the second cycle running — blob+ancestry still decides, count alone does not | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E8 | Zero-open probes | 05:38:20Z + 05:41:04Z, OPEN=0 each, identical zero-set; +162 s / +326 s after the flip | B | The seat stayed zeroed across both probes | Leader intent or other seats' rows (out of scope) |
| E9 | Refill row filed | 2026-12-13T05:44:18Z (`t_261213054418816914` digits); 194 s after probe 2, 520 s after the flip | D | This fill22c row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T04:47:28Z -> 2026-12-13T05:04:02Z | **994** | 34.39% of filed->done |
| payload wall freeze -> landed squash | 05:04:02Z -> 05:27:03Z | **1381** | 47.79% of filed->done |
| landed squash -> hub LANDED | 05:27:03Z -> 05:35:38Z | **515** | 17.82% of filed->done |
| filed -> landed squash | 04:47:28Z -> 05:27:03Z | **2375** | 82.18% of filed->done |
| filed -> LANDED (total) | 04:47:28Z -> 05:35:38Z | **2890** | 100% |
| payload freeze -> LANDED (bound basis) | 05:04:02Z -> 05:35:38Z | **1896** | — |
| READY->LANDED (strict bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 2890** | — |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1896** | — |
| brief relay -> LANDED (naive, REFUTED) | 04:10:49Z -> 05:35:38Z | **5089 — invalid** | 176% of filed->done; relay predates filing by 2199 s |
| LANDED -> probe 1 / probe 2 | 05:35:38Z -> 05:38:20Z / 05:41:04Z | **162 / 326** | — |
| probe 2 -> this row filed | 05:41:04Z -> 05:44:18Z | **194** | — |
| LANDED -> this row filed | 05:35:38Z -> 05:44:18Z | **520** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC, and the allocation's fused relay second is refuted (E4), so no point value is quoted. The unconditional bound is **0 s < READY->LANDED <= 2890 s** (READY cannot precede filing). The tighter **<= 1896 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git22-wave259-landing-1212.md:173`) and the READY declaration (`:179`). The git-anchored split at the squash is freeze->squash 1381 s + squash->flip 515 s = 1896 s; quoting the 515 s flip lag alone as "READY->LANDED" would understate the conditional bound 3.7x. The sweep window itself spans 168 s (05:34:45Z–05:37:33Z, twenty-two flips, tier B from the allocation list), and the subject's flip sits +53 s into it — early in the window, not an outlier beyond it.

Contrast with the subject's own cycle (tier B+P+M at `studies/git22-wave259-landing-1212.md:77-95`, 2026-12-13): that row's filed->done was 2018 s with filed->READY 825 s (40.88%), READY->LANDED <= 1193 s split 980 s + 213 s, one naming commit, and probe->filing 194 s. This cycle on the same seat: filed->done 2890 s (1.43x), filed->freeze 994 s (2.30x the prior filed->freeze 432 s), freeze->squash 1381 s (the largest single measured leg, 47.79% — but a P->M anchored leg containing the READY note and the lander queue, not the prior cycle's B-relayed relay->squash 980 s at 48.56%), squash->flip 515 s (2.42x; 17.82% of total vs 10.56% prior), one naming commit, probe->filing 194 s (identical). The headline share (~48%) looks stable while its anchor tier, its contents, and the flip leg all moved — pooling the two cycles' "pre-squash wait" equates different legs.

## Findings

1. **PASS-EQUIV holds for the landed squash: `9034843` blob == HEAD blob for `studies/git22-wave259-landing-1212.md`** (`eec5cca3ad8782c8aef7680ecf988ee6f5bf5dd9` both sides; squash ancestor of HEAD). The subject row wrote the wave259 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The brief's fused SEEN+READY relay second is refuted for this row, and the refutation is arithmetic, not judgement.** 04:10:49Z predates the tier-D filing instant 04:47:28Z by 2199 s, exceeds the whole filed->done clock when used naively (5089 s = 176% of 2890 s), and is second-for-second identical to the predecessor row's relay second at `studies/git22-wave259-landing-1212.md:42`. A relay generator that carries a predecessor's second into a successor's allocation prices a wait that never existed; the decode cross-check (one subtraction against the row id the allocation itself names) catches it from records today (E1, E4).

3. **Leg dominance by share looks stable; by anchor it changed.** The largest measured pre-squash leg is 47.79% of filed->done this cycle (freeze->squash, P->M anchored, contains the READY note) vs 48.56% last cycle (relay->squash, B anchored). Any pooled "typical lander queue" averaged over these two cycles describes neither leg's contents or evidence quality (E3-E5).

4. **The squash->flip leg, called stable last cycle, is the leg that moved most this cycle.** 213 s -> 515 s (+302 s, 2.42x) while filed->done grew only 1.43x; its share rose 10.56% -> 17.82% of total. Last cycle's stability claim for this leg (`studies/git22-wave259-landing-1212.md:105`, 2026-12-13) does not survive contact with this cycle — stability is per-cycle evidence, never an inheritance (E5, E6).

5. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one commit names `t_26121304472832f0a0` — the squash `9034843` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX). The count was 2 at wave256 and 1 at wave259 and wave263; blob equality reads all three as no-FIX where a count detector reads a behaviour change (E7).

6. **Zero->refill: probes moved closer, filing lag repeated exactly.** Flip 05:35:38Z (+53 s into the 168 s sweep window) -> identical OPEN=0 probes at +162 s and +326 s (last cycle +681 s / +812 s) -> this fill22c row filed at +520 s, with probe2->filing at 194 s — the identical value to last cycle (`studies/git22-wave259-landing-1212.md:88`, 2026-12-13). Probe cadence tightened; the filing lag after probe 2 did not move. The probe->filing leg measures seat-recovery speed independently of lander speed (E6, E8, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg.** One subtraction (relay minus filing) refutes this cycle's allocation relay: 04:10:49Z is 2199 s before the 04:47:28Z filing it names a READY for, duplicates the predecessor's relay second-for-second, and would price READY->LANDED at 5089 s — 176% of the entire filed->done clock. A relay that fails the decode check is discarded and named refuted in the study, never averaged in (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the READY second is missing or refuted, price READY->LANDED as a freeze/squash-anchored bound, never a point.** Report `0 s < READY->LANDED <= 1896 s` (conditional on READY after the payload wall freeze, tier P) with the unconditional `<= 2890 s` from filing stated alongside, split at the squash as freeze->squash 1381 s + squash->flip 515 s. Quoting the 515 s flip lag alone understates the conditional bound 3.7x (F2, F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Report dominance per cycle with its anchor tier attached, never pooled.** The largest pre-squash leg reads ~48% in both cycles (47.79% P->M-anchored containing the READY note; 48.56% B-anchored last cycle) — same share, different leg, different evidence quality. A pooled share hides both the anchor change and the flip leg's 2.42x move underneath it (F3, F4). | 5 | 4 | 5 | 5 | 3 | **22** |
| 4 | **Test first-try by blob equality across the naming commits, not by commit count.** Two commits named the wave256 row; one named the wave259 row; one names this row (`9034843`, blob == HEAD, ancestor). A count-based FIX detector false-alarms on every re-parented squash; blob+ancestry decides it from records today (F1, F5). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, per cycle.** Probes tightened to +162 s/+326 s after the flip (from +681 s/+812 s) while probe2->filing repeated at exactly 194 s and flip->filing fell to 520 s (from 1006 s). A growing probe->filing leg is a queue alarm even when landings look fast; a repeated 194 s is evidence the recovery leg, unlike the flip leg, held (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg.** It costs one subtraction against a number the allocation itself carries, it is decidable today from E1/E4, and this cycle it prevents a fabricated 5089 s lander wait (176% of the real total clock) from entering any fleet record. Lesson 2 is the pricing rule that remains once the bad relay is discarded; it ranks below lesson 1 because lesson 1 decides whether lesson 2's bound is even needed.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief allocation: git22 subject `t_26121304472832f0a0` done 05:35:38Z, SEEN+READY relay 04:10:49Z [fill25]; sweep window 05:34:45Z–05:37:33Z; probes 05:38:20Z + 05:41:04Z OPEN=0 identical; scoped landed >=1264 cycle263 | 2026-12-13 | data (0d) | E4(refuted), E6, E8, F2, F6 |
| S2 | Landed squash `9034843d333991d20bb3e184dd26fe0e49f21a0e` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1, F5 |
| S3 | Subject artefact `studies/git22-wave259-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall freeze `:25,48`, suite tail `:173`, READY line `:179`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E7, F5 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4(refutation), E9 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave259-landing-1212.md:77-95,105` (prior cycle's derived intervals: filed->done 2018 s, relay->squash 980 s 48.56%, squash->flip 213 s called stable, probe->filing 194 s; predecessor relay second at `:42`) | 2026-12-13 | tool (0d) | Contrast, E4(refutation), F2-F6 |
| S9 | `datetime` stdlib — leg decomposition, share and refutation arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F4 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave263-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave263-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121304472832f0a0 --oneline` (1 line: the squash); `git rev-parse 9034843:studies/git22-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave259-landing-1212.md`; `git merge-base --is-ancestor 9034843 HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave263-landing-1212.md
42
# >= 5 dated sources verified (checker measured pre-append file at 42; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave263-landing-1212.md
studies/git22-wave263-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_26121304472832f0a0 --oneline
9034843 SL-GOAL study git22-wave259-landing-1212 [fill25] (burst agent git22, row t_26121304472832f0a0)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse 9034843:studies/git22-wave259-landing-1212.md ; git rev-parse HEAD:studies/git22-wave259-landing-1212.md
eec5cca3ad8782c8aef7680ecf988ee6f5bf5dd9
eec5cca3ad8782c8aef7680ecf988ee6f5bf5dd9
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor 9034843 HEAD exit 0 (E5, E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 100.83s (0:01:40)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213054418816914` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git22-wave263-landing-1212.md`). Subject landed sha `9034843d333991d20bb3e184dd26fe0e49f21a0e` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git22-wave263-landing-1212.md (new — this file only)
