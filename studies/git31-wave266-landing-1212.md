# git31 wave266 landing 1212: audited row t_261213044732c52273 done 06:06:14Z — fill20c replacement study for seat zeroed by the 06:05:43Z-06:07:10Z sweep wave

Study date: 2026-12-13

Slug: `git31-wave266-landing-1212` · Seat: git31 · Allocation row: `t_261213061407860e74` (SL-GOAL fill20c, cycle266 replacement; row-id decode filed 2026-12-13T06:14:07Z) · Subject row: `t_261213044732c52273` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git31-wave259-landing-1212.md`; hub done 2026-12-13T06:06:14Z per this row's brief) · Landed sha: `d2daec81fbe61fabe353413a214fdb8b26ec2e80` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git31-wave266-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git31-wave259-landing-1212.md:20-26`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git31-wave266-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git31-wave266-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave266*` file exists in this worktree at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git31-wave259-landing-1212.md:39-46` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git31-wave266-landing-1212.md` answering one question: seat git31's just-landed row `t_261213044732c52273` — the fill25 row that wrote `studies/git31-wave259-landing-1212.md` — flipped done at 2026-12-13T06:06:14Z, inside the twenty-row 06:05:43Z–06:07:10Z sweep (leader probes 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git31-wave259-landing-1212.md` (2026-12-13) and the wave263 audit form `studies/git22-wave263-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave259 audited wave256's row, so this is a seventh-generation audit at this seat (wave252 <- wave256 <- wave259 <- wave266, with wave263's cross-seat audit as the form); (2) unlike wave263 git22, this cycle's fused SEEN+READY relay (05:15:51Z) *validates* against the filing decode (+1699 s after 04:47:32Z filing), so READY->LANDED is quotable as a point (3023 s) rather than a bound — the decode cross-check must be run either way, and this cycle it passes; (3) every leg roughly doubled against the same seat's prior cycle (filed->READY 848 s -> 1699 s, READY->squash 954 s -> 2596 s, squash->flip 213 s -> 427 s), so no single-leg "lander queue" story survives without the decomposition; (4) the payload-quoted READY sha `a260fd12` does not resolve in this clone (exit 128) — the retention regression recorded at `studies/git31-wave259-landing-1212.md:297-305` for `9b0a2560` repeats for the second cycle.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T01:16:26-05:00 = 06:16:26Z), wall freeze 2026-12-13T06:20:29Z. Git: landed squash `d2daec81fbe61fabe353413a214fdb8b26ec2e80` (committer 2026-12-13T00:59:07-05:00 = 05:59:07Z converted; parent `7820c6b3b8f68e44e15a2be23a4ea0b23bc18376`; 1 file `studies/git31-wave259-landing-1212.md` +445; blob `a314aa9fbdc215bfe5ba65d8b0a4b7b18f99302c` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213044732c52273`). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed` at `studies/git31-wave259-landing-1212.md:396`, its READY line naming sha `a260fd12a977d9a92b5f92dc486425a1ab9b0c80` at `:411`, and its evidence wall freeze 2026-12-13T05:05:15Z at `:132`. Brief relays (tier B): hub done 06:06:14Z; SEEN+READY 05:15:51Z; sweep window 06:05:43Z–06:07:10Z, twenty flips; probes 06:08:09Z + 06:11:06Z OPEN=0 identical; scoped landed >=1289 (cycle266). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids, cross-check the brief relay second against the filing decode, and compute every leg with stdlib `datetime`; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced as a point with its decomposition, only this file added, full suite green with its last line carried into the result.

## Question

Seat git31's subject row `t_261213044732c52273` — the fill25 row that wrote `studies/git31-wave259-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:06:14Z, inside the twenty-row sweep window 06:05:43Z–06:07:10Z that zeroed the wave266 seats (leader probes 06:08:09Z and 06:11:06Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (05:15:51Z) with no sha, and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `d2daec81fbe61fabe353413a214fdb8b26ec2e80`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). This cycle the brief's fused relay second *validates*: 05:15:51Z is +1699 s after the row-id filing decode 04:47:32Z, so READY->LANDED is a point at 3023 s (READY->squash 2596 s + squash->flip 427 s), not a bound — the opposite outcome to wave263 git22, where the same check refuted the relay (see `studies/git22-wave263-landing-1212.md:35`, 2026-12-13). Against this seat's prior cycle every leg roughly doubled (filed->done 2015 s -> 4722 s, 2.34x), with READY->squash the largest single leg at 54.98% of filed->done and 85.87% of READY->LANDED. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Probe1 landed only 59 s after the cohort's last flip (06:07:10Z) — inside the safety margin wave259 enjoyed (668 s) — while probe2->refill-filing held near its prior value (181 s vs 198 s prior cycle, 194 s at wave263 git22).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:32Z (D, row-id decode `t_261213044732c52273`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload evidence freeze: 2026-12-13T05:05:15Z (P, `studies/git31-wave259-landing-1212.md:132`)
- Brief-relayed fused SEEN+READY: 2026-12-13T05:15:51Z (B; validates against filing, +1699 s — not split; content P at `studies/git31-wave259-landing-1212.md:396,411`, 2026-12-13)
- Landed squash commit `d2daec81`: 2026-12-13T05:59:07Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:06:14Z (B)
- Wave266 sweep window: 2026-12-13T06:05:43Z–06:07:10Z, twenty flips (B, this row's brief allocation list); subject flip +31 s into the 87 s window, 6th of 20 by brief done order
- Leader zero-open probes: 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z, OPEN=0 each, identical zero-set (B); +59 s / +236 s after the cohort's last flip
- This study row filed: 2026-12-13T06:14:07Z (D, row-id decode `t_261213061407860e74`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T06:20:29Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, `git cat-file -t a260fd12...` exit 128, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and evidence freeze as captured in its landed file (`studies/git31-wave259-landing-1212.md:132,396,411`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:06:14Z, SEEN+READY 05:15:51Z, sweep window, probes, scoped landed >=1289 (cycle266). A fused second is never split. This cycle's fused second carries B provenance and *passes* the tier-D decode cross-check (+1699 s after filing), so READY->LANDED may be quoted as a point with its tier named — never as tier M.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:32Z | D | The row existed by this instant; start of the filed->done clock; validation anchor for E4 | When git31 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload evidence freeze (last self-stated instant in the landed file) | 2026-12-13T05:05:15Z at `studies/git31-wave259-landing-1212.md:132`; suite tail at `:396` | P | By this instant the payload's CHECK had run; filed->freeze = 1063 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused relay) | Brief relay 2026-12-13T05:15:51Z VALIDATES (+1699 s after E1); content: suite tail `5093 passed, 4 skipped, 312 xfailed` at `studies/git31-wave259-landing-1212.md:396`, READY line at `:411` naming branch `burst/t_261213044732c52273` and sha `a260fd12...` (P) | B + P | A checked READY existed at the relay second; the payload froze its green tail and its branch declaration | The subject's own separate SEEN/READY seconds, byline, or the sha the hub note named — all NIC |
| E5 | Landed squash commit `d2daec81` | 2026-12-13T05:59:07Z; parent `7820c6b3`; 1 file, +445; blob `a314aa9f...` == HEAD blob; ancestor of HEAD; READY->squash = 2596 s (B->M derived) | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:06:14Z; +31 s into the 87 s window 06:05:43Z–06:07:10Z, 6th of 20 by brief done order | B | Flip instant; squash->flip 427 s (M->B derived); READY->LANDED point 3023 s (B->B) | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `d2daec81`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Blob+ancestry decides it — count alone does not | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E8 | READY-sha retention | Payload READY sha `a260fd12a977d9a92b5f92dc486425a1ab9b0c80` at `studies/git31-wave259-landing-1212.md:411`; `git cat-file -t` exit 128 this run | P + M | The READY link is unresolvable in this clone — second cycle running after `9b0a2560` at `studies/git31-wave259-landing-1212.md:297-305` | Which ref, if any, carries the object elsewhere |
| E9 | Zero-open probes | 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set; +59 s / +236 s after the cohort's last flip (06:07:10Z) | B | The seats stayed zeroed across both probes; probe1 margin over cohort end is thin | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T06:14:07Z (`t_261213061407860e74` digits); 181 s after probe 2, 473 s after the flip | D | This fill20c row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload evidence freeze | 2026-12-13T04:47:32Z -> 2026-12-13T05:05:15Z | **1063** | 22.51% of filed->done |
| payload evidence freeze -> SEEN+READY relay | 05:05:15Z -> 05:15:51Z | **636** | — |
| filed -> SEEN+READY | 04:47:32Z -> 05:15:51Z | **1699** | 35.98% of filed->done |
| SEEN+READY -> landed squash | 05:15:51Z -> 05:59:07Z | **2596** | 54.98% of filed->done; 85.87% of READY->LANDED |
| landed squash -> hub LANDED | 05:59:07Z -> 06:06:14Z | **427** | 9.04% of filed->done |
| filed -> landed squash | 04:47:32Z -> 05:59:07Z | **4295** | 90.96% of filed->done |
| filed -> LANDED (total) | 04:47:32Z -> 06:06:14Z | **4722** | 100% |
| READY->LANDED (point, B->B) | 05:15:51Z -> 06:06:14Z | **3023** | 64.02% of filed->done; = 2596 + 427 |
| LANDED -> probe 1 / probe 2 | 06:06:14Z -> 06:08:09Z / 06:11:06Z | **115 / 292** | — |
| probe 1 / probe 2 after cohort last flip | 06:07:10Z -> 06:08:09Z / 06:11:06Z | **59 / 236** | — |
| probe 2 -> this row filed | 06:11:06Z -> 06:14:07Z | **181** | — |
| LANDED -> this row filed | 06:06:14Z -> 06:14:07Z | **473** | — |

READY->LANDED latency, honestly graded: the subject's fused SEEN+READY second is tier B and *validates* against the tier-D filing decode (+1699 s, so the naive point cannot predate filing), therefore READY->LANDED is quoted as the point **3023 s = 2596 s READY->squash (B->M) + 427 s squash->flip (M->B)** — with the tier named, and never upgraded to M. The subject's separate SEEN second remains NIC (`burst/supervisor.py:537-538` writes SEEN immediately before READY on green, so the fused second bounds SEEN to a near-coincident instant, but no split is quoted). Quoting the 427 s flip lag alone as "READY->LANDED" would understate the point 7.1x. The sweep window itself spans 87 s (06:05:43Z–06:07:10Z, twenty flips, tier B from the allocation list), and the subject's flip sits +31 s into it, 6th of 20 by brief done order — early in the window, not an outlier beyond it.

Contrast with the subject's own cycle (tier B+P+M at `studies/git31-wave259-landing-1212.md:162-178`, 2026-12-13): that row's filed->done was 2015 s with filed->READY 848 s (42.1%), READY->LANDED 1167 s split 954 s + 213 s, one naming commit, and probe2->filing 198 s. This cycle on the same seat: filed->done 4722 s (2.34x), filed->READY 1699 s (2.00x), READY->squash 2596 s (2.72x; the largest leg and the largest growth, +1642 s), squash->flip 427 s (2.00x; share 9.04% vs 10.57% prior — 213/2015), one naming commit, probe2->filing 181 s (0.91x). Every clock leg grew; the front leg (builder-side, filed->READY) doubled too, so the wait cannot be laid on the lander queue alone, and the READY->squash share of READY->LANDED rose 81.7% -> 85.87% while the flip leg's share of the *total* fell — pooling the two cycles' READY->LANDED points (1167 s, 3023 s) into a "typical wait" would describe neither cycle.

## Findings

1. **PASS-EQUIV holds for the landed squash: `d2daec81` blob == HEAD blob for `studies/git31-wave259-landing-1212.md`** (`a314aa9fbdc215bfe5ba65d8b0a4b7b18f99302c` both sides; squash ancestor of HEAD). The subject row wrote the wave259 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The decode cross-check passes this cycle — and that is the finding.** The fused relay 05:15:51Z sits +1699 s after the tier-D filing 04:47:32Z, so READY->LANDED is a quotable point (3023 s, tier B). One cycle earlier at git22 the identical check *refuted* the relay (2199 s before filing; `studies/git22-wave263-landing-1212.md:100`, 2026-12-13). The check costs one subtraction against a number the allocation itself carries and decides, per cycle, whether a point or a bound may be quoted — it must be run every cycle, never assumed to pass because it passed last cycle (E1, E4).

3. **The wait grew on every leg; READY->squash grew most.** filed->READY 848 s -> 1699 s (2.00x), READY->squash 954 s -> 2596 s (2.72x, +1642 s), squash->flip 213 s -> 427 s (2.00x). A headline "READY->LANDED nearly tripled" (1167 s -> 3023 s, 2.59x) laid on the lander alone would misattribute the builder-side front leg's doubling; leg-level growth factors, not the pooled point, are the reportable unit (E3-E6).

4. **Probe1's margin over the cohort end collapsed.** Wave259's probes landed 668 s / 799 s after the last done (lag ceiling 249 s, `studies/git31-wave259-landing-1212.md:287-295`, 2026-12-13); wave266's probe1 is only +59 s after the cohort's last flip (06:07:10Z) and probe2 +236 s. Against a 20-flip/87 s window the identical-zero-set claim at probe1 rests on a margin thinner than this cycle's own 427 s flip lag. The probes read OPEN=0 (tier B), but the schedule that produced them is no longer provably outside the flip band (E6, E9).

5. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one commit names `t_261213044732c52273` — the squash `d2daec81` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX) (E7).

6. **READY-sha retention regressed again: unresolvable in-clone, second cycle running.** The payload READY sha `a260fd12` (`studies/git31-wave259-landing-1212.md:411`, 2026-12-13) exits 128 here, as its predecessor `9b0a2560` did last cycle. The landed chain proves the payload (F1); the READY-sha link proves the posting only while a ref carrying that object is fetched. Retention is per-ref-fetch luck, not a property of the landed chain — an audit that needs the READY link must record which ref carries it at READY time, or accept NIC (E8).

7. **Zero->refill: filing lag held while probes tightened onto the flip.** Flip 06:06:14Z (+31 s into the 87 s sweep window) -> identical OPEN=0 probes at +115 s and +292 s after the subject flip (last cycle +672 s / +803 s) -> this fill20c row filed at +473 s, with probe2->filing at 181 s vs 198 s last cycle on this seat and 194 s at `studies/git22-wave263-landing-1212.md:108` (2026-12-13). The probe->filing leg measures seat-recovery speed independently of lander speed, and it is the leg that held (E6, E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg, every cycle.** One subtraction (relay minus filing) decides point-vs-bound: this cycle +1699 s validates READY->LANDED as a 3023 s point; wave263 git22 the same check refuted the relay by 2199 s. A check that is skipped because it passed last cycle prices a wait that may never have existed (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Report READY->LANDED decomposed at the squash, with per-leg growth vs the same seat's prior cycle.** 3023 s = 2596 s (85.87%) + 427 s this cycle vs 1167 s = 954 s + 213 s last cycle; every leg ~2.0-2.7x. The pooled point laid on the lander alone misattributes the front leg's doubling (F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Schedule zero-open probes after the cohort's last flip plus a margin outside the flip-lag band, then measure the margin.** Probe1 at +59 s after the last flip (06:07:10Z) is inside this cycle's 427 s flip lag; wave259's +668 s was provably outside its 249 s ceiling. Report probe-minus-cohort-end per cycle, never probe-minus-subject-flip alone (F4, F7). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Test first-try by blob equality across the naming commits, not by commit count.** One commit names this row (`d2daec81`, blob == HEAD, ancestor) and one named the prior cycle's row; blob+ancestry decides it from records today, count alone does not (F1, F5). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Verify a READY sha's resolution route at READY time, not at audit time.** `a260fd12` exits 128 in-clone this cycle, as `9b0a2560` did last cycle — record which ref carries it and keep that ref fetched until the flip posts; a resolve-only test at audit time overclaims (F6). | 4 | 5 | 5 | 4 | 3 | **21** |

(Ties break on G: lessons 2 and 3 tie at 23, lesson 2 first on G=5; lessons 4 and 5 tie on G=4, lesson 4 first on total 22 > 21.)

**Winner: lesson 1 first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg.** It costs one subtraction against a number the allocation itself carries, it is decidable today from E1/E4, and it is the only rule that distinguishes this cycle's quotable 3023 s point from wave263's fabricated 5089 s. Lesson 2 is the pricing rule that remains once the relay is validated; it ranks below lesson 1 because lesson 1 decides whether lesson 2's point may be quoted at all.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill20c brief allocation: git31 subject `t_261213044732c52273` done 06:06:14Z, SEEN+READY relay 05:15:51Z [fill25]; sweep window 06:05:43Z–06:07:10Z; probes 06:08:09Z + 06:11:06Z OPEN=0 identical; scoped landed >=1289 cycle266 | 2026-12-13 | data (0d) | E4, E6, E9, F2-F4, F7 |
| S2 | Landed squash `d2daec81fbe61fabe353413a214fdb8b26ec2e80` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry, `cat-file -t a260fd12` exit 128, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, E8, F1, F5, F6 |
| S3 | Subject artefact `studies/git31-wave259-landing-1212.md` (the file the subject row wrote; evidence freeze `:132`, stage durations `:162-178`, suite tail `:396`, READY line `:411`, retention finding `:297-305`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, E8, F3, F6 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E7, F5 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4(validation), E10 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave263-landing-1212.md:35,100,108` (prior audit form: decode refutation at git22, probe->filing 194 s, ranked-lesson scoring) | 2026-12-13 | tool (0d) | Form, F2 contrast, F7 |
| S9 | `datetime` stdlib — leg decomposition, share and validation arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F4 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git31-wave266-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave266-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git31-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044732c52273 --oneline` (1 line: the squash); `git rev-parse d2daec81:studies/git31-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git31-wave259-landing-1212.md`; `git merge-base --is-ancestor d2daec81 HEAD` (exit 0); `git cat-file -t a260fd12a977d9a92b5f92dc486425a1ab9b0c80` (exit 128, E8)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave266-landing-1212.md
45
# >= 5 dated sources verified (checker measured pre-append file at 45; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git31-wave266-landing-1212.md
studies/git31-wave266-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_261213044732c52273 --oneline
d2daec8 SL-GOAL study git31-wave259-landing-1212 [fill25] (burst agent git31, row t_261213044732c52273)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E7)

$ git rev-parse d2daec81:studies/git31-wave259-landing-1212.md ; git rev-parse HEAD:studies/git31-wave259-landing-1212.md
a314aa9fbdc215bfe5ba65d8b0a4b7b18f99302c
a314aa9fbdc215bfe5ba65d8b0a4b7b18f99302c
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor d2daec81 HEAD exit 0 (E5, E7)

$ git cat-file -t a260fd12a977d9a92b5f92dc486425a1ab9b0c80
fatal: git cat-file: could not get object info (exit 128)
# EXPECTED FAIL = the finding (E8/F6): payload READY sha unresolvable in-clone, second cycle running

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 95.69s (0:01:35) (checker sub-agent run 2026-12-13)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213061407860e74` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git31-wave266-landing-1212.md`). Subject landed sha `d2daec81fbe61fabe353413a214fdb8b26ec2e80` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git31-wave266-landing-1212.md (new — this file only)
