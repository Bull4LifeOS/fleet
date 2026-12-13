# git22 wave259 landing 1212: audited row t_261213035704648598 done 04:30:42Z — fill25 replacement study for seat zeroed by the 04:29-04:30Z sweep wave

Study date: 2026-12-13

Slug: `git22-wave259-landing-1212` · Seat: git22 · Allocation row: `t_26121304472832f0a0` (SL-GOAL fill25, cycle259 replacement; row-id decode filed 2026-12-13T04:47:28Z) · Subject row: `t_261213035704648598` (SL-GOAL fill22b, cycle256 replacement; the row that wrote `studies/git22-wave256-landing-1212.md`; hub done 2026-12-13T04:30:42Z per this row's brief) · Landed sha: `2b8bdf02d5ead26c94af5cfc471318cfd750ed6c` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave259-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave256-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; `git status` at freeze shows only that harness line plus this study file once written (restored before commit so the commit holds only this file).

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave259-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave259-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave259*` file exists in this worktree at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave256-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave259-landing-1212.md` answering one question: seat git22's just-landed row `t_261213035704648598` — the fill22b row that wrote `studies/git22-wave256-landing-1212.md` — flipped done at 2026-12-13T04:30:42Z, inside the twenty-five-row 04:29:42Z–04:30:55Z sweep (leader probes 04:42:03Z + 04:44:14Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git22-wave256-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave256 audited wave251's row, so this is a fifth-generation audit (wave228 <- wave247 <- wave251 <- wave256 <- wave259); (2) leg dominance flips this cycle — filed->READY was the majority leg last cycle (2585 s, 58.70%) and is the minority leg this cycle (825 s, 40.88%), so pooling either leg across cycles would misprice the seat in opposite directions; (3) exactly one commit names the subject row this cycle (the squash alone), where last cycle two did (builder + squash, identical blob) — so the first-try test must stay blob-equality based, never count based.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z), wall freeze 2026-12-13T05:04:02Z. Git: landed squash `2b8bdf02d5ead26c94af5cfc471318cfd750ed6c` (committer 2026-12-12T23:27:09-05:00 = 2026-12-13T04:27:09Z; parent `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c`; 1 file `studies/git22-wave256-landing-1212.md` +187; blob `3b467a7181b7c1245efce3f73b614116643fc140` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213035704648598`). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 136.96s` at `studies/git22-wave256-landing-1212.md:177`, its READY line at `:183`, and its wall freeze 2026-12-13T04:04:16Z at `:49`. Brief relays (tier B): fused SEEN+READY 04:10:49Z, LANDED/done 04:30:42Z; sweep window 04:29:42Z–04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0; scoped landed >=1229 (cycle259). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the fused-relay bound honest; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the index/worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its bound, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_261213035704648598` — the fill22b row that wrote `studies/git22-wave256-landing-1212.md` — was flipped done on the hub at 2026-12-13T04:30:42Z, inside the twenty-five-row sweep window 04:29:42Z–04:30:55Z that zeroed the wave259 seats (leader probes 04:42:03Z and 04:44:14Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (04:10:49Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `2b8bdf02d5ead26c94af5cfc471318cfd750ed6c`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). READY->LANDED is at most 1193 s at brief tier (the fused relay second bounds it: `0 s < READY->LANDED <= 1193 s`), decomposing at the relay point into relay->squash 980 s (82.15%, git-anchored by committer stamp) + squash->flip 213 s (17.85%). First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Unlike last cycle's majority front leg (58.70% of filed->done), this cycle the front leg is the minority (825 s, 40.88%) and relay->squash alone is the largest single leg (980 s, 48.56% of filed->done) — dominance flipped in one cycle on the same seat, so no pooled leg share survives.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:04Z (D, row-id decode `t_261213035704648598`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T04:04:16Z (P, `studies/git22-wave256-landing-1212.md:49`)
- Fused SEEN+READY: 2026-12-13T04:10:49Z (B relay second; content P at `studies/git22-wave256-landing-1212.md:177,183`, 2026-12-13)
- Landed squash commit `2b8bdf0`: 2026-12-13T04:27:09Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:30:42Z (B)
- Wave259 sweep window: 2026-12-13T04:29:42Z–04:30:55Z, twenty-five flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T04:47:28Z (D, row-id decode `t_26121304472832f0a0`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-13T04:44:37Z); wall freeze 2026-12-13T05:04:02Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:113,131-137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git22-wave256-landing-1212.md:49,177,183`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** fused SEEN+READY second 04:10:49Z, hub done 04:30:42Z, sweep window, probes, scoped landed >=1229 (cycle259). A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:04Z | D | The row existed by this instant; start of the filed->done clock | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T04:04:16Z at `studies/git22-wave256-landing-1212.md:49`; suite tail at `:177` | P | By this instant the payload's CHECK had run; filed->freeze = 432 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused) | 2026-12-13T04:10:49Z (B); content: suite tail `5093 passed, 4 skipped, 312 xfailed in 136.96s` at `studies/git22-wave256-landing-1212.md:177`, READY line at `:183` (P); freeze->relay = 393 s | B + P | A checked READY existed by the fused second; the payload froze its green tail and its branch declaration | The separate SEEN/READY seconds, byline, or the sha the note named |
| E5 | Landed squash commit `2b8bdf0` | 2026-12-13T04:27:09Z; parent `050ff9d`; 1 file, +187; blob `3b467a71...` == HEAD blob; ancestor of HEAD; relay->squash = 980 s (B->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T04:30:42Z; +60 s into the 73 s window 04:29:42Z–04:30:55Z | B | Flip instant; squash->flip 213 s (M->B derived); READY->LANDED <= 1193 s (B bound) | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `2b8bdf0`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,131-137` holds on a post-READY FIX). The count is 1 this cycle vs 2 last cycle — blob+ancestry decides, count alone does not | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E8 | Zero-open probes | 04:42:03Z + 04:44:14Z, OPEN=0 each, identical zero-set; +681 s / +812 s after the flip | B | The seat stayed zeroed across both probes | Leader intent or other seats' rows (out of scope) |
| E9 | Refill row filed | 2026-12-13T04:47:28Z (`t_26121304472832f0a0` digits); 194 s after probe 2, 1006 s after the flip | D | This fill25 row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored unstaged before commit | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T03:57:04Z -> 2026-12-13T04:04:16Z | **432** | 21.41% of filed->done |
| payload wall freeze -> fused SEEN+READY relay | 04:04:16Z -> 04:10:49Z | **393** | — |
| filed -> fused SEEN+READY relay | 2026-12-13T03:57:04Z -> 2026-12-13T04:10:49Z | **825** | 40.88% of filed->done |
| relay -> landed squash | 04:10:49Z -> 04:27:09Z | **980** | 82.15% of READY->done point |
| landed squash -> hub LANDED | 04:27:09Z -> 04:30:42Z | **213** | 17.85% of READY->done point |
| READY->LANDED (brief clock, fused bound) | 04:10:49Z -> 04:30:42Z | **<= 1193** | — |
| filed -> landed squash | 03:57:04Z -> 04:27:09Z | **1805** | 89.44% of filed->done |
| filed -> LANDED (total) | 03:57:04Z -> 04:30:42Z | **2018** | 100% |
| LANDED -> probe 1 / probe 2 | 04:30:42Z -> 04:42:03Z / 04:44:14Z | **681 / 812** | — |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:28Z | **194** | — |
| LANDED -> this row filed | 04:30:42Z -> 04:47:28Z | **1006** | — |

READY->LANDED latency, honestly graded: the relay second is fused SEEN+READY, so the point value **1193 s (19 m 53 s)** holds only if the relay names the READY second; if it names the SEEN second the true wait is strictly smaller. Bound: **0 s < READY->LANDED <= 1193 s**. The git-anchored split at the relay point is relay->squash 980 s + squash->flip 213 s = 1193 s; quoting the 213 s flip lag alone as "READY->LANDED" would understate the bound 5.6x. The sweep window itself spans 73 s (04:29:42Z–04:30:55Z, twenty-five flips, tier B from the allocation list), and the subject's flip sits +60 s into it — late in the window, 13 s before it closes, not an outlier beyond the window.

Contrast with the subject's own cycle (tier B+P+M at `studies/git22-wave256-landing-1212.md:77-95`, 2026-12-13): that row's filed->done was 4404 s with filed->READY 2585 s (58.70%, the majority leg) and READY->LANDED <= 1819 s split 1627 s + 192 s, and two commits named it. This cycle on the same seat: filed->READY 825 s (40.88%, 0.32x the seconds and minority share), READY->LANDED bound 1193 s (0.66x, split 980 s + 213 s), filed->done 2018 s (0.46x), one naming commit. Both legs shortened in seconds, but the dominance order reversed — neither leg's share is stable enough to pool across cycles.

## Findings

1. **PASS-EQUIV holds for the landed squash: `2b8bdf0` blob == HEAD blob for `studies/git22-wave256-landing-1212.md`** (`3b467a7181b7c1245efce3f73b614116643fc140` both sides; squash ancestor of HEAD). The subject row wrote the wave256 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **Leg dominance flipped in one cycle on the same seat.** Last cycle filed->READY was the majority leg (2585 s, 58.70% of filed->done); this cycle it is the minority (825 s, 40.88%) and relay->squash alone (980 s, 48.56%) is the largest single leg. Any pooled "typical builder time" or "typical lander wait" averaged over these two cycles describes neither cycle (E4-E6).

3. **The front leg is again unattributed inside, but tighter-bounded.** filed->freeze 432 s (tier P) and freeze->relay 393 s bound the 825 s front leg from the payload side, yet claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE and pickup seconds remain NIC (E2, E3). The bound shrank (last cycle filed->freeze was 2152 s inside a 2585 s leg); the unattributed hole did not close, it narrowed.

4. **First-try is a bounded negative, and the naming-commit count moved again.** Exactly one commit names `t_261213035704648598` — the squash `2b8bdf0` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,131-137` holding on a post-READY FIX). Last cycle the count was 2 (builder + squash, identical blob); a count-based detector would read 1 vs 2 as a behaviour change where blob equality reads both as no-FIX. The verdict stays bounded to git + brief + payload carriers over NIC early legs (E2, E7).

5. **The squash->flip leg is the stable leg; the queue leg is the volatile one.** squash->flip moved 192 s -> 213 s across cycles (+21 s) while relay->squash moved 1627 s -> 980 s (-647 s) and filed->READY moved 2585 s -> 825 s (-1760 s). Stability claims, if any, belong to the flip leg only; the two queue legs carry the variance (E4-E6).

6. **Zero->refill stays fast and measurable, at a similar scale.** Flip 04:30:42Z (+60 s into the 73 s sweep window) -> identical OPEN=0 probes at +681 s and +812 s -> this fill25 row filed at +1006 s (194 s after probe 2; last cycle probe->filing was 182 s). The probe->filing leg measures seat-recovery speed independently of lander speed, and unlike the internal legs it barely moved between cycles (E6, E8, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — report every leg per-cycle, never pooled, and name the dominant leg each cycle.** This cycle the dominant leg flipped (front leg 58.70% majority last cycle -> 40.88% minority; relay->squash 48.56% of total now the largest single leg). A pooled average hides the flip and misprices both builder and lander queues; per-cycle shares with NIC caveats attached decide today's records (F2, F5). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Decompose READY->LANDED at the squash and quote the fused bound.** Report relay->squash and squash->flip as separate legs and, for a fused SEEN+READY relay, `0 s < READY->LANDED <= 1193 s` as the bound. This cycle: 980 s (82.15%) sat in the lander queue before the squash; the 213 s flip lag alone understates the builder's wait 5.6x (F2, F5). | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Test first-try by blob equality across the naming commits, not by commit count.** Last cycle two commits named the row (builder + squash, identical blob); this cycle one (the squash alone, blob == HEAD). A count-based FIX detector false-alarms or false-clears on every re-parented squash; blob+ancestry decides it from records today (F1, F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Capture a pickup second in every payload.** The subject payload freezes a wall instant (filed->freeze 432 s) and the relay bounds the front leg at 825 s (40.88% of filed->done), but no claim/pickup second leaves the inside of that leg attributed. One pickup line at READY time makes the next cycle's front leg — majority or minority — decidable (F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Identical OPEN=0 probes at +681 s/+812 s and the refill row filed at +1006 s (194 s after probe 2; 182 s last cycle) measure seat-recovery speed independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — report every leg per-cycle, never pooled, and name the dominant leg each cycle.** It costs nothing (the timestamps already exist on the row), it is decidable today from E1-E10, and this cycle it reverses last cycle's obvious conclusion: the builder front leg is no longer where the wait sits. Lesson 2 is the arithmetic that makes lesson 1 possible; it ranks below lesson 1 only on novelty (N=3, it won last cycle), not on importance.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief allocation: git22 subject `t_261213035704648598` done 04:30:42Z, SEEN+READY 04:10:49Z [fill22b]; sweep window 04:29:42Z–04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0 identical; scoped landed >=1229 cycle259 | 2026-12-13 | data (0d) | E4, E6, E8, F6 |
| S2 | Landed squash `2b8bdf02d5ead26c94af5cfc471318cfd750ed6c` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1, F4 |
| S3 | Subject artefact `studies/git22-wave256-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall freeze `:49`, suite tail `:177`, READY line `:183`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1, F3 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:113,131-137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E7, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E9 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave256-landing-1212.md:77-95` (prior cycle's derived intervals: filed->READY 2585 s 58.70%, READY->LANDED bound 1819 s split 1627 s + 192 s, two naming commits, probe->filing 182 s) | 2026-12-13 | tool (0d) | Contrast, F2, F4, F5, F6 |
| S9 | `datetime` stdlib — leg decomposition and share arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F5 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave259-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213035704648598 --oneline` (1 line: the squash); `git rev-parse 2b8bdf0:studies/git22-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave256-landing-1212.md`; `git merge-base --is-ancestor 2b8bdf0 HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13 at HEAD `aa0879d`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave259-landing-1212.md
40
# >= 5 dated sources verified (checker measured pre-append file at 40; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave259-landing-1212.md
studies/git22-wave259-landing-1212.md: dated=18 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_261213035704648598 --oneline
2b8bdf0 SL-GOAL study git22-wave256-landing-1212 [fill22b] (burst agent git22, row t_261213035704648598)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse 2b8bdf0:studies/git22-wave256-landing-1212.md ; git rev-parse HEAD:studies/git22-wave256-landing-1212.md
3b467a7181b7c1245efce3f73b614116643fc140
3b467a7181b7c1245efce3f73b614116643fc140
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor 2b8bdf0 HEAD exit 0 (E5, E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 110.51s (0:01:50)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121304472832f0a0` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git22-wave259-landing-1212.md`). Subject landed sha `2b8bdf02d5ead26c94af5cfc471318cfd750ed6c` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored before commit, and never staged.

## FILES

studies/git22-wave259-landing-1212.md (new — this file only)
