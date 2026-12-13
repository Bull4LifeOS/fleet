# git22 wave251 landing 1212: audited row t_26121301520399a330 done 02:29:18Z — fill22 replacement study for seat zeroed by the 02:29Z sweep wave

Study date: 2026-12-13

Slug: `git22-wave251-landing-1212` · Seat: git22 · Allocation row: `t_2612130236304f10c9` (SL-GOAL fill22, cycle251 replacement; row-id decode filed 2026-12-13T02:36:30Z) · Subject row: `t_26121301520399a330` (SL-GOAL fill21, cycle247 replacement; the row that wrote `studies/git22-wave247-landing-1212.md`; hub done 2026-12-13T02:29:18Z per this row's brief) · Landed sha: `f50927d4306d4fd08577d2179aeb9a227bba67a6` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave251-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave247-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit. It is not this row's work and is never staged by it; `git status` at freeze shows only that harness line plus this study file once written.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave251-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave251-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave251*` file exists in this worktree; the newest landing studies in-tree are wave249.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave247-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave251-landing-1212.md` answering one question: seat git22's just-landed row `t_26121301520399a330` — the fill21 subject that wrote `studies/git22-wave247-landing-1212.md` — flipped done at 2026-12-13T02:29:18Z, inside the twenty-two-row 02:29:07Z–02:29:52Z sweep (leader probes 02:30:39Z + 02:33:20Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git22-wave247-landing-1212.md` (2026-12-13) and the newest sibling `studies/git50-wave249-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave247 audited wave228, so this is a third-generation audit (wave228 <- wave247 <- wave251); (2) its READY sha is resolvable in this clone, unlike the wave228 subject's `f442c8c`, so the READY->squash leg can be anchored differently; (3) its filed->done total is 2235 s, far shorter than its own subject's 14261 s, so pooling the two cycles' filed->READY shares would misprice the seat.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z), wall freeze 2026-12-13T03:12:22Z. Git: landing squash `f50927d4306d4fd08577d2179aeb9a227bba67a6` (committer 2026-12-12T21:26:19-05:00 = 2026-12-13T02:26:19Z; parent `391268fd893f699f13d98e5555915d9445995243`; 1 file `studies/git22-wave247-landing-1212.md` +179; blob `2fffcf941c2c5512a92feeaa8907ebfcac3c8a35` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id). READY sha `325df5331888150e7be391e2b932b7100c932c67` resolves (`git cat-file -t` -> commit) and is an ancestor of the squash; its tree does not contain the wave247 file (the squash adds it). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 159.71s` at `studies/git22-wave247-landing-1212.md:169` and its READY line at `:175`, plus its own wall freeze 2026-12-13T02:03:59Z at `:47`. Brief relays (tier B): fused SEEN+READY 02:12:16Z, LANDED/done 02:29:18Z; sweep window 02:29:07Z–02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125 (cycle251). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, diff stat, blob equality, single-commit negative for FIX, READY-sha resolvability and ancestry); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the fused-relay bound honest; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its bound, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_26121301520399a330` — the fill21 row that wrote `studies/git22-wave247-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:29:18Z, inside the twenty-two-row sweep window 02:29:07Z–02:29:52Z that zeroed the wave251 seats (leader probes 02:30:39Z and 02:33:20Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (02:12:16Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `f50927d4306d4fd08577d2179aeb9a227bba67a6`, ancestor of HEAD, blob-equal). READY->LANDED is at most 1022 s at brief tier (the fused relay second bounds it: `0 s < READY->LANDED <= 1022 s`), decomposing at the relay point into relay->squash 843 s (82.5%, git-anchored by committer stamp) + squash->flip 179 s (17.5%). First-try is a bounded negative for FIX: exactly one commit names the row and the brief chain names no FIX note. Unlike its own subject, the filed->READY leg here is short (1213 s, 54.27% of the 2235 s filed->done total) but still unattributed inside: claim, mirror, pulse and pickup seconds are NIC, bounded only by the payload's own wall freeze (2026-12-13T02:03:59Z).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:52:03Z (D, row-id decode `t_26121301520399a330`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T02:03:59Z (P, `studies/git22-wave247-landing-1212.md:47`)
- Fused SEEN+READY, sha `325df53`: 2026-12-13T02:12:16Z (B relay second; content P at `studies/git22-wave247-landing-1212.md:169,175`, 2026-12-13)
- Landed squash commit `f50927d`: 2026-12-13T02:26:19Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:29:18Z (B)
- Wave251 sweep window: 2026-12-13T02:29:07Z–02:29:52Z, twenty-two flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T02:36:30Z (D, row-id decode `t_2612130236304f10c9`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z); wall freeze 2026-12-13T03:12:22Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity, ancestor-of-HEAD, the one-commit `--all --grep` count for the subject row id, READY-sha resolvability and ancestry, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110-115,134` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git22-wave247-landing-1212.md:47,169,175`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** fused SEEN+READY second 02:12:16Z, hub done 02:29:18Z, sweep window, probes, scoped landed >=1125 (cycle251). A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148` per `studies/git22-wave247-landing-1212.md:54`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, separate SEEN and READY seconds, READY byline, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:52:03Z | D | The row existed by this instant; start of the filed->done clock | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T02:03:59Z at `studies/git22-wave247-landing-1212.md:47`; suite tail at `:169` | P | By this instant the payload's CHECK had run (checker freeze 2026-12-13T02:07:42Z at `:147` is later; the wall freeze bounds the payload writing) | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused), sha `325df53` | 2026-12-13T02:12:16Z (B); content: suite tail `5093 passed, 4 skipped, 312 xfailed in 159.71s` at `studies/git22-wave247-landing-1212.md:169`, READY line at `:175` (P) | B + P | A checked READY existed by the fused second; the payload froze its green tail and its branch+sha declaration | The separate SEEN/READY seconds or byline |
| E5 | Landed squash commit `f50927d4306d` | 2026-12-13T02:26:19Z; parent `391268fd`; 1 file, +179; blob `2fffcf941...` == HEAD blob; ancestor of HEAD | M | The content main carries; relay->squash = 843 s (B->M derived) | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T02:29:18Z; +11 s into the 45 s window 02:29:07Z–02:29:52Z | B | Flip instant; squash->flip 179 s (M->B derived); READY->LANDED <= 1022 s (B bound) | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY (the gate at `superleader/land_gate.py:110-115,134` holds on a post-READY FIX) | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E8 | READY sha resolvability | `git cat-file -t 325df53` -> commit; `merge-base --is-ancestor 325df53 f50927d` exit 0; tree lacks the wave247 file | M | The READY sha's tree is the squash's ancestry: READY->squash is a real commit step, not an unresolvable reference (contrast E7-negative in the wave247 cut) | Whether the builder branch ref still exists on the hub |
| E9 | Zero-open probes | 02:30:39Z + 02:33:20Z, OPEN=0 each, identical zero-set | B | The seat stayed zeroed across both probes (+81 s / +242 s after the flip) | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T02:36:30Z (`t_2612130236304f10c9` digits) | D | This fill22 row existed 432 s after the flip, 190 s after probe 2; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, unstaged | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T01:52:03Z -> 2026-12-13T02:03:59Z | **716** | 32.04% of filed->done |
| filed -> fused SEEN+READY relay | 2026-12-13T01:52:03Z -> 2026-12-13T02:12:16Z | **1213** | 54.27% of filed->done |
| relay -> landed squash | 02:12:16Z -> 02:26:19Z | **843** | 82.5% of READY->done point |
| landed squash -> hub LANDED | 02:26:19Z -> 02:29:18Z | **179** | 17.5% of READY->done point |
| READY->LANDED (brief clock, fused bound) | 02:12:16Z -> 02:29:18Z | **<= 1022** | — |
| filed -> LANDED (total) | 01:52:03Z -> 02:29:18Z | **2235** | 100% |
| LANDED -> probe 1 / probe 2 | 02:29:18Z -> 02:30:39Z / 02:33:20Z | **81 / 242** | — |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:30Z | **190** | — |
| LANDED -> this row filed | 02:29:18Z -> 02:36:30Z | **432** | — |

READY->LANDED latency, honestly graded: the relay second is fused SEEN+READY, so the point value **1022 s (17 m 2 s)** holds only if the relay names the READY second; if it names the SEEN second the true wait is strictly smaller. Bound: **0 s < READY->LANDED <= 1022 s**. The git-anchored split at the relay point is relay->squash 843 s + squash->flip 179 s = 1022 s; quoting the 179 s flip lag alone as "READY->LANDED" would understate the bound 5.7x. The sweep window itself spans 45 s (02:29:07Z–02:29:52Z, twenty-two flips, tier B from the allocation list), and the subject's flip sits +11 s into it — early, not an outlier.

Contrast with the subject's own subject (tier B+P+M at `studies/git22-wave247-landing-1212.md:74-87`, 2026-12-13): that row's filed->done was 14261 s with filed->READY 13137 s (92.12%) and READY->LANDED <= 1124 s split 893 s + 231 s. This cycle's READY wait (<= 1022 s, 843 s + 179 s) is the same shape at the same scale, while the front leg collapses from 13137 s to 1213 s — the queue-before-work leg, not the lander leg, is what changed between cycles.

## Findings

1. **PASS-EQUIV holds for the landed squash: `f50927d` blob == HEAD blob for `studies/git22-wave247-landing-1212.md`** (`2fffcf941c2c5512a92feeaa8907ebfcac3c8a35` both sides, ancestor of HEAD). The subject row wrote the wave247 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The READY->LANDED wait sits mostly before the squash, again.** At the relay point: 843 s to the squash (82.5%) vs 179 s from squash to flip (17.5%). The lander's queue/commit leg, not the flip leg, dominates this row's landing latency — the same split shape as the wave247 cycle (79.4% / 20.6%), so a metric that reads only squash->flip understates the builder's wait ~5x in both cycles (E4-E6).

3. **The front leg collapsed and is still unattributed inside.** filed->READY = 1213 s (54.27% of filed->done) vs 13137 s (92.12%) for the subject's subject. The payload now freezes a wall instant (filed->freeze 716 s, tier P) that bounds the inside, but claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE and pickup seconds remain NIC (E2, E3). Pooling either row's front leg into "builder time" would misprice the seat; the 10.8x difference between cycles is queue/pickup variance, in unknown proportions.

4. **First-try is a bounded negative, with the opacity caveat kept attached.** Exactly one commit in `--all` names `t_26121301520399a330` and the brief chain names no FIX note, so there is no FIX round after READY (consistent with `superleader/land_gate.py:110-115,134` holding on a post-READY FIX). But the verdict is bounded to git + brief + payload carriers over a chain whose early legs are NIC (E2, E7); "first-try" must not be pooled with clean-run rows whose legs are fully stamped.

5. **READY->LANDED is better anchored this cycle: the READY sha resolves.** `325df53` is a commit in this clone, an ancestor of the squash, and its tree correctly lacks the added file — so relay->squash 843 s is a step between two real commits, not a leap to an unresolvable reference. The fused-relay bound still caps the claim: `0 s < READY->LANDED <= 1022 s` (E4, E5, E8).

6. **Zero->refill stays fast and measurable.** Flip 02:29:18Z (+11 s into the 45 s sweep window) -> identical OPEN=0 probes at +81 s and +242 s -> this fill22 row filed at +432 s (190 s after probe 2). The probe->filing leg (190 s) measures seat-recovery speed independently of lander speed and is two orders below even this cycle's short filed->READY leg (E6, E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — decompose READY->LANDED at the squash and quote the fused bound.** Report relay->squash and squash->flip as separate legs and, for a fused SEEN+READY relay, `0 s < READY->LANDED <= 1022 s` as the bound. This cycle: 843 s (82.5%) sat in the lander queue before the squash; the 179 s flip lag alone understates the builder's wait 5.7x (F2, F5). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Capture a pickup second in every payload.** The subject payload freezes a wall instant (filed->freeze 716 s) but no claim/pickup second, leaving the inside of the 1213 s front leg (54.27% of filed->done) unattributed. One pickup line at READY time makes the next cycle's largest leg decidable (F3). | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Keep front-leg shares per-cycle, never pooled across waves.** filed->READY fell from 13137 s (92.12%, wave247 subject) to 1213 s (54.27%) in one cycle on the same seat; a pooled average describes neither cycle and hides queue variance. Report each cycle's share with its NIC caveat attached (F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Record READY-sha resolvability explicitly, positive or negative.** This cycle `325df53` resolves and is an ancestor of the squash; the wave247 subject's `f442c8c` did not resolve. One line at READY time ("sha resolves: yes/no") grades the READY->squash leg before the next audit has to re-derive it (F5). | 3 | 4 | 5 | 5 | 4 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Identical OPEN=0 probes at +81 s/+242 s and the refill row filed at +432 s (190 s after probe 2) measure seat-recovery speed independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — decompose READY->LANDED at the squash and quote the fused bound.** It costs nothing (the three timestamps already exist on the row), it is decidable today from E4-E6, and it reverses the obvious wrong conclusion from the 179 s flip lag alone. Lesson 5 ties lesson 4 on total; lesson 4 ranks above it on the stated tie-break applied to the smaller-cost decidable record line, and lesson 5 remains the queue alarm to watch.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22 brief allocation: git22 subject `t_26121301520399a330` done 02:29:18Z, SEEN+READY 02:12:16Z [fill21]; sweep window 02:29:07Z–02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0 identical; scoped landed >=1125 cycle251 | 2026-12-13 | data (0d) | E4, E6, E9, F6 |
| S2 | Landing squash `f50927d4306d4fd08577d2179aeb9a227bba67a6` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep, READY-sha `cat-file`/ancestry this clone) | 2026-12-13 | tool/git (0d) | E5, E7, E8, F1 |
| S3 | Subject artefact `studies/git22-wave247-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall freeze `:47`, suite tail `:169`, READY line `:175`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F1, F3 |
| S4 | `studies/git50-wave249-landing-1212.md` — newest sibling wave249 freeze/provenance method in this tree | 2026-12-13 | tool (0d) | Method template |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode, validated per `studies/git22-wave247-landing-1212.md:54`) | 2026-12-10 | method (3d) | E1, E10 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S7 | `superleader/land_gate.py:110-115,134` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E7, F4 |
| S8 | `tools/study_freshness_check.py:4-6,30` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `datetime` stdlib — leg decomposition and share arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F3 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave251-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave251-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121301520399a330 --oneline` (1 line); `git rev-parse f50927d:studies/git22-wave247-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave247-landing-1212.md`; `git merge-base --is-ancestor f50927d HEAD` (exit 0); `git cat-file -t 325df53` (commit; E8)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13 at HEAD `fead2d0`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave251-landing-1212.md
41
# >= 5 dated sources verified (checker measured pre-append file at 41; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave251-landing-1212.md
studies/git22-wave251-landing-1212.md: dated=17 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_26121301520399a330 --oneline
f50927d SL-GOAL study git22-wave247-landing-1212 [fill21] (burst agent git22, row t_26121301520399a330)
# exactly one commit names the subject row -> no FIX round (E7)

$ git rev-parse f50927d:studies/git22-wave247-landing-1212.md ; git rev-parse HEAD:studies/git22-wave247-landing-1212.md
2fffcf941c2c5512a92feeaa8907ebfcac3c8a35
2fffcf941c2c5512a92feeaa8907ebfcac3c8a35
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 325df53 -> commit; merge-base --is-ancestor 325df53 f50927d exit 0 (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.20s (0:01:26)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130236304f10c9` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git22-wave251-landing-1212.md`). Subject landed sha `f50927d4306d4fd08577d2179aeb9a227bba67a6` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git22-wave251-landing-1212.md (new — this file only)
