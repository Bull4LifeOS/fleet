# git22 wave256 landing 1212: audited row t_2612130236304f10c9 done 03:49:54Z — fill22b replacement study for seat zeroed by the 03:48-03:50Z sweep wave

Study date: 2026-12-13

Slug: `git22-wave256-landing-1212` · Seat: git22 · Allocation row: `t_261213035704648598` (SL-GOAL fill22b, cycle256 replacement; row-id decode filed 2026-12-13T03:57:04Z) · Subject row: `t_2612130236304f10c9` (SL-GOAL fill22, cycle251 replacement; the row that wrote `studies/git22-wave251-landing-1212.md`; hub done 2026-12-13T03:49:54Z per this row's brief) · Landed sha: `d0a3d95997efc4be46a76816a745378f6436a3c6` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave256-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave251-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; `git status` at freeze shows only that harness line plus this study file once written.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave256-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave256-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave256*` file exists in this worktree at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave251-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave256-landing-1212.md` answering one question: seat git22's just-landed row `t_2612130236304f10c9` — the fill22 row that wrote `studies/git22-wave251-landing-1212.md` — flipped done at 2026-12-13T03:49:54Z, inside the twenty-two-row 03:48:50Z–03:50:09Z sweep (leader probes 03:51:09Z + 03:54:02Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git22-wave251-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave251 audited wave247, so this is a fourth-generation audit (wave228 <- wave247 <- wave251 <- wave256); (2) this cycle two commits name the subject row (builder commit + landed squash), unlike wave251's one, so the FIX-negative test must be blob equality across the pair, not a one-commit count; (3) its READY->LANDED bound (1819 s) is 1.78x its own subject's (1022 s) on the same seat, so pooling either front or lander leg across cycles would misprice the seat.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z), wall freeze 2026-12-13T04:04:16Z. Git: landed squash `d0a3d95997efc4be46a76816a745378f6436a3c6` (committer 2026-12-12T22:46:42-05:00 = 2026-12-13T03:46:42Z; parent `f1fac98c2152b5543d45016514b671bc0bc03bda`; 1 file `studies/git22-wave251-landing-1212.md` +183; blob `f716ed14e0a891e2b94188634d940afe3531fd61` equals HEAD's blob for that path; ancestor of HEAD). Builder commit `3e0ad3dbbf59df371b05ffefbb24bd8b6ac278a9` (committer 2026-12-13T03:18:04Z; parent `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`; same 1 file +183; same blob; not an ancestor of the squash — the squash re-creates the change on a new parent). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 86.20s` at `studies/git22-wave251-landing-1212.md:173` and its READY line at `:179`, plus its own wall freeze 2026-12-13T03:12:22Z at `:48`. Brief relays (tier B): fused SEEN+READY 03:19:35Z, LANDED/done 03:49:54Z; sweep window 03:48:50Z–03:50:09Z; probes 03:51:09Z + 03:54:02Z OPEN=0; scoped landed >=1192 (cycle256). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay both commits naming the subject row (resolve, ancestry, diff stat, blob equality across builder/squash/HEAD); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the fused-relay bound honest; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its bound, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_2612130236304f10c9` — the fill22 row that wrote `studies/git22-wave251-landing-1212.md` — was flipped done on the hub at 2026-12-13T03:49:54Z, inside the twenty-two-row sweep window 03:48:50Z–03:50:09Z that zeroed the wave256 seats (leader probes 03:51:09Z and 03:54:02Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (03:19:35Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `d0a3d95997efc4be46a76816a745378f6436a3c6`, ancestor of HEAD, blob-equal to both the builder commit and HEAD). READY->LANDED is at most 1819 s at brief tier (the fused relay second bounds it: `0 s < READY->LANDED <= 1819 s`), decomposing at the relay point into relay->squash 1627 s (89.4%, git-anchored by committer stamp) + squash->flip 192 s (10.6%). First-try is a bounded negative for FIX: two commits name the row (builder + squash) but carry the identical blob and diff, and the brief chain names no FIX note. Unlike its own subject's pattern of one naming commit, the pair must be read by blob equality, not by count. The filed->READY leg is the majority of the total (2585 s, 58.70% of 4404 s) but still unattributed inside: claim, mirror, pulse and pickup seconds are NIC, bounded only by the payload's own wall freeze (2026-12-13T03:12:22Z).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:30Z (D, row-id decode `t_2612130236304f10c9`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T03:12:22Z (P, `studies/git22-wave251-landing-1212.md:48`)
- Builder commit `3e0ad3d`: 2026-12-13T03:18:04Z (M, committer stamp)
- Fused SEEN+READY: 2026-12-13T03:19:35Z (B relay second; content P at `studies/git22-wave251-landing-1212.md:173,179`, 2026-12-13)
- Landed squash commit `d0a3d95`: 2026-12-13T03:46:42Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:49:54Z (B)
- Wave256 sweep window: 2026-12-13T03:48:50Z–03:50:09Z, twenty-two flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T03:57:04Z (D, row-id decode `t_261213035704648598`)
- This worktree HEAD: `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-13T03:59:20Z); wall freeze 2026-12-13T04:04:16Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, builder sha/parent/committer stamp, diff stats, blob identity across builder/squash/HEAD, ancestor-of-HEAD for the squash (and its failure for the builder), the two-commit `--all --grep` set for the subject row id, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110-115,134` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git22-wave251-landing-1212.md:48,173,179`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** fused SEEN+READY second 03:19:35Z, hub done 03:49:54Z, sweep window, probes, scoped landed >=1192 (cycle256). A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-11 at `tests/test_fill23_claim_to_land_1210.py:147`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commits naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:30Z | D | The row existed by this instant; start of the filed->done clock | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T03:12:22Z at `studies/git22-wave251-landing-1212.md:48`; suite tail at `:173` | P | By this instant the payload's CHECK had run; filed->freeze = 2152 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | Builder commit `3e0ad3d` | 2026-12-13T03:18:04Z; parent `fead2d0`; 1 file, +183; blob `f716ed14...`; 91 s before the fused relay (B) | M + B | A commit naming the row, with content identical to the squash, existed just before the relay — consistent with (not proof of) the READY sha; filed->builder = 2494 s | That the hub READY note named this sha (the note text is NIC; the payload READY line at `studies/git22-wave251-landing-1212.md:179` names no sha) |
| E5 | SEEN+READY (fused) | 2026-12-13T03:19:35Z (B); content: suite tail `5093 passed, 4 skipped, 312 xfailed in 86.20s` at `studies/git22-wave251-landing-1212.md:173`, READY line at `:179` (P) | B + P | A checked READY existed by the fused second; the payload froze its green tail and its branch declaration | The separate SEEN/READY seconds, byline, or the sha the note named |
| E6 | Landed squash commit `d0a3d95` | 2026-12-13T03:46:42Z; parent `f1fac98c`; 1 file, +183; blob `f716ed14...` == builder blob == HEAD blob; ancestor of HEAD; builder commit is NOT its ancestor | M | The content main carries, byte-identical to the builder commit; relay->squash = 1627 s (B->M derived) | The hub READY/LANDED note texts |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T03:49:54Z; +64 s into the 79 s window 03:48:50Z–03:50:09Z | B | Flip instant; squash->flip 192 s (M->B derived); READY->LANDED <= 1819 s (B bound) | The LANDED note's text/byline |
| E8 | First-try / FIX rounds | 2 commits in `--all` name the row (builder `3e0ad3d`, squash `d0a3d95`), identical blob +183 diff; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:110-115,134` holds on a post-READY FIX). The count is 2, not 1 — builder+squash, distinguished by ancestry + blob, not by count alone | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear; the builder->squash step is a re-parenting, not a content commit |
| E9 | Zero-open probes | 03:51:09Z + 03:54:02Z, OPEN=0 each, identical zero-set | B | The seat stayed zeroed across both probes (+75 s / +248 s after the flip) | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T03:57:04Z (`t_261213035704648598` digits) | D | This fill22b row existed 430 s after the flip, 182 s after probe 2; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, unstaged | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T02:36:30Z -> 2026-12-13T03:12:22Z | **2152** | 48.87% of filed->done |
| filed -> builder commit | 2026-12-13T02:36:30Z -> 2026-12-13T03:18:04Z | **2494** | 56.66% of filed->done |
| filed -> fused SEEN+READY relay | 2026-12-13T02:36:30Z -> 2026-12-13T03:19:35Z | **2585** | 58.70% of filed->done |
| builder commit -> fused relay | 03:18:04Z -> 03:19:35Z | **91** | — |
| relay -> landed squash | 03:19:35Z -> 03:46:42Z | **1627** | 89.4% of READY->done point |
| landed squash -> hub LANDED | 03:46:42Z -> 03:49:54Z | **192** | 10.6% of READY->done point |
| READY->LANDED (brief clock, fused bound) | 03:19:35Z -> 03:49:54Z | **<= 1819** | — |
| filed -> LANDED (total) | 02:36:30Z -> 03:49:54Z | **4404** | 100% |
| LANDED -> probe 1 / probe 2 | 03:49:54Z -> 03:51:09Z / 03:54:02Z | **75 / 248** | — |
| probe 2 -> this row filed | 03:54:02Z -> 03:57:04Z | **182** | — |
| LANDED -> this row filed | 03:49:54Z -> 03:57:04Z | **430** | — |

READY->LANDED latency, honestly graded: the relay second is fused SEEN+READY, so the point value **1819 s (30 m 19 s)** holds only if the relay names the READY second; if it names the SEEN second the true wait is strictly smaller. Bound: **0 s < READY->LANDED <= 1819 s**. The git-anchored split at the relay point is relay->squash 1627 s + squash->flip 192 s = 1819 s; quoting the 192 s flip lag alone as "READY->LANDED" would understate the bound 9.5x. The sweep window itself spans 79 s (03:48:50Z–03:50:09Z, twenty-two flips, tier B from the allocation list), and the subject's flip sits +64 s into it — late in the window, 15 s before it closes, not an outlier beyond the window.

Contrast with the subject's own subject cycle (tier B+P+M at `studies/git22-wave251-landing-1212.md:78-92`, 2026-12-13): that row's filed->done was 2235 s with filed->READY 1213 s (54.27%) and READY->LANDED <= 1022 s split 843 s + 179 s, and exactly one commit named it. This cycle on the same seat: filed->READY 2585 s (58.70%, 2.13x longer), READY->LANDED bound 1819 s (1.78x longer, 1627 s + 192 s), filed->done 4404 s (1.97x). Both legs lengthened; neither share is stable enough to pool across cycles.

## Findings

1. **PASS-EQUIV holds for the landed squash: `d0a3d95` blob == builder blob == HEAD blob for `studies/git22-wave251-landing-1212.md`** (`f716ed14e0a891e2b94188634d940afe3531fd61` all three sides; squash ancestor of HEAD). The subject row wrote the wave251 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E6).

2. **The READY->LANDED wait sits almost entirely before the squash, more so than last cycle.** At the relay point: 1627 s to the squash (89.4%) vs 192 s from squash to flip (10.6%). The lander's queue/commit leg, not the flip leg, dominates — the same split shape as the wave251 cycle (82.5% / 17.5%) but sharper, so a metric that reads only squash->flip understates the builder's wait ~9.5x here vs ~5.7x last cycle (E5-E7).

3. **The front leg is again the majority and again unattributed inside.** filed->READY = 2585 s (58.70% of filed->done) vs 1213 s (54.27%) for the subject's subject. The payload freezes a wall instant (filed->freeze 2152 s, tier P) and git stamps the builder commit (filed->builder 2494 s, tier M), but claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE and pickup seconds remain NIC (E2, E3). Pooling either row's front leg into "builder time" would misprice the seat; the 2.13x difference between cycles is queue/pickup variance, in unknown proportions.

4. **First-try is a bounded negative, and the test itself changed form.** Two commits name `t_2612130236304f10c9` — builder `3e0ad3d` (not an ancestor of the squash) and squash `d0a3d95` — with identical blob and identical +183 diff, and the brief chain names no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:110-115,134` holding on a post-READY FIX). A naive "one commit names the row" test (true in wave251) would false-alarm here; the correct test is blob equality across the naming set. The verdict stays bounded to git + brief + payload carriers over NIC early legs (E2, E8).

5. **The builder->relay gap (91 s) is the tightest git-to-relay anchor this seat has produced.** Builder commit 03:18:04Z (M) sits 91 s before the fused relay 03:19:35Z (B), with freeze->relay = 433 s. That ordering is consistent with the builder commit being the READY sha, but the payload READY line names no sha (`studies/git22-wave251-landing-1212.md:179`), so the claim stays graded M+B consistency, never M proof (E4, E5).

6. **Zero->refill stays fast and measurable.** Flip 03:49:54Z (+64 s into the 79 s sweep window) -> identical OPEN=0 probes at +75 s and +248 s -> this fill22b row filed at +430 s (182 s after probe 2). The probe->filing leg (182 s) measures seat-recovery speed independently of lander speed (E7, E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — decompose READY->LANDED at the squash and quote the fused bound.** Report relay->squash and squash->flip as separate legs and, for a fused SEEN+READY relay, `0 s < READY->LANDED <= 1819 s` as the bound. This cycle: 1627 s (89.4%) sat in the lander queue before the squash; the 192 s flip lag alone understates the builder's wait 9.5x (F2, F5). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Test first-try by blob equality across the naming commits, not by commit count.** Wave251 had one naming commit (the squash); wave256 has two (builder `3e0ad3d` + squash `d0a3d95`, identical blob `f716ed14...`, builder not an ancestor of the squash). A count-based FIX detector false-alarms on every re-parented squash; blob+ancestry decides it from records today (F1, F4). | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Capture a pickup second in every payload.** The subject payload freezes a wall instant (filed->freeze 2152 s) and git stamps the builder commit (2494 s), but no claim/pickup second leaves the inside of the 2585 s front leg (58.70% of filed->done) unattributed. One pickup line at READY time makes the next cycle's largest leg decidable (F3). | 4 | 5 | 5 | 4 | 5 | **23** |
| 4 | **Keep front-leg and lander-leg shares per-cycle, never pooled across waves.** On the same seat, filed->READY went 1213 s -> 2585 s (2.13x) and the READY->LANDED bound 1022 s -> 1819 s (1.78x) in one cycle; a pooled average describes neither cycle and hides queue variance. Report each cycle's share with its NIC caveat attached (F2, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Identical OPEN=0 probes at +75 s/+248 s and the refill row filed at +430 s (182 s after probe 2) measure seat-recovery speed independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — decompose READY->LANDED at the squash and quote the fused bound.** It costs nothing (the three timestamps already exist on the row), it is decidable today from E5-E7, and it reverses the obvious wrong conclusion from the 192 s flip lag alone. Lesson 2 ties lesson 1 on total; lesson 1 ranks above it on the stated tie-break (higher G: it prices the wait every builder feels, where lesson 2 corrects an audit-side detector).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22b brief allocation: git22 subject `t_2612130236304f10c9` done 03:49:54Z, SEEN+READY 03:19:35Z [fill22]; sweep window 03:48:50Z–03:50:09Z; probes 03:51:09Z + 03:54:02Z OPEN=0 identical; scoped landed >=1192 cycle256 | 2026-12-13 | data (0d) | E5, E7, E9, F6 |
| S2 | Landed squash `d0a3d95997efc4be46a76816a745378f6436a3c6` and builder commit `3e0ad3dbbf59df371b05ffefbb24bd8b6ac278a9` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry this clone) | 2026-12-13 | tool/git (0d) | E4, E6, E8, F1, F4, F5 |
| S3 | Subject artefact `studies/git22-wave251-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall freeze `:48`, suite tail `:173`, READY line `:179`) | 2026-12-13 | tool (0d) | Subject identity, E3, E5, F1, F3 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E5 |
| S5 | `superleader/land_gate.py:110-115,134` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E8, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validation) | 2026-12-11 | method (2d) | E1, E10 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave251-landing-1212.md:78-92` (prior cycle's derived intervals: filed->READY 1213 s, READY->LANDED bound 1022 s, one naming commit) | 2026-12-13 | tool (0d) | Contrast, F2, F3, F4 |
| S9 | `datetime` stdlib — leg decomposition and share arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F3 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave256-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave256-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130236304f10c9 --oneline` (2 lines: builder + squash); `git rev-parse d0a3d95:studies/git22-wave251-landing-1212.md` == `git rev-parse 3e0ad3d:studies/git22-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave251-landing-1212.md`; `git merge-base --is-ancestor d0a3d95 HEAD` (exit 0); `git merge-base --is-ancestor 3e0ad3d d0a3d95` (exit 1; E8)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13 at HEAD `1d13db1`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave256-landing-1212.md
46
# >= 5 dated sources verified (checker measured pre-append file at 46; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave256-landing-1212.md
studies/git22-wave256-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_2612130236304f10c9 --oneline
d0a3d95 SL-GOAL study git22-wave251-landing-1212 [fill22] (burst agent git22, row t_2612130236304f10c9)
3e0ad3d SL-GOAL study git22-wave251-landing-1212 [fill22] (burst agent git22, row t_2612130236304f10c9)
# exactly two commits name the subject row (builder + squash); identical blob -> no FIX round (E8)

$ git rev-parse d0a3d95:studies/git22-wave251-landing-1212.md ; git rev-parse 3e0ad3d:studies/git22-wave251-landing-1212.md ; git rev-parse HEAD:studies/git22-wave251-landing-1212.md
f716ed14e0a891e2b94188634d940afe3531fd61
f716ed14e0a891e2b94188634d940afe3531fd61
f716ed14e0a891e2b94188634d940afe3531fd61
# PASS-EQUIV: landed blob == builder blob == HEAD blob (F1); merge-base --is-ancestor d0a3d95 HEAD exit 0; 3e0ad3d not ancestor of d0a3d95 (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 136.96s (0:02:16)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213035704648598` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git22-wave256-landing-1212.md`). Subject landed sha `d0a3d95997efc4be46a76816a745378f6436a3c6` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git22-wave256-landing-1212.md (new — this file only)
