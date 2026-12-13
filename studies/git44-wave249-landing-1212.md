# git44 wave249 landing 1212: audited row t_261213011743380874 done 02:00:55Z — fill20b replacement study for seat zeroed by the tranche-2 sweep

Study date: 2026-12-13

Slug: `git44-wave249-landing-1212` · Seat: git44 · Allocation row: `t_2612130210479b2e88` (SL-GOAL fill20b, cycle249 replacement; filed 2026-12-13T02:10:47Z by row-id decode) · Subject row: `t_261213011743380874` (SL-GOAL fill1k, cycle244 replacement; the row that wrote `studies/git44-wave244-landing-1212.md`; hub LANDED note 2026-12-13T02:00:55Z per this row's brief) · Landed sha: `828c859ca4a14163f49ae7c5c901b2e17f0aa502` (git-measured; commit `828c859` on `main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave249-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave249-landing-1212.md` -> absent before this write;
`glob studies/*wave249*` -> no file in this worktree.
No row landed this slug first, so this file is written. (Other fill20b seats write their own `git*-wave249-landing-1212.md` slugs; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git44-wave244-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave249-landing-1212.md` answering one question: seat git44's just-landed row `t_261213011743380874` — the fill1k subject that wrote `studies/git44-wave244-landing-1212.md` — flipped done at 2026-12-13T02:00:55Z in the tranche-2 sweep (02:00:00Z-02:01:02Z) that zeroed twenty seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY 01:39:39Z sha `7ed91e35ec08` -> LANDED 02:00:55Z fleet `828c859ca4a1`), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave244-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — and the wave240 studies `studies/git1-wave240-landing-1212.md` / `studies/git4-wave240-landing-1212.md` (2026-12-13 in this tree). The gaps only this file fills: (1) this cycle's READY->LANDED leg decomposes as lander-wait vs hub-flip with no stall leg quoted, the opposite shape from the subject artefact's 80.1% stall-dominated cycle; (2) the allocation quotes no claim/BRIEF-MIRROR/AGENT-PULSE seconds, so filed->READY (1316 s) cannot be decomposed here; (3) the READY sha `7ed91e35ec08` is not resolvable in this clone (`git cat-file -t` fails), the second consecutive git44 cycle in that state, so READY->LANDED stays brief-tier while squash->flip is git-anchored.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `5134f49` (committer 2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z). Git: landing squash `828c859ca4a14163f49ae7c5c901b2e17f0aa502` (author == committer == landing bot, 2026-12-12T20:57:32-05:00 = 2026-12-13T01:57:32Z; parent `95b3f32`; 1 file `studies/git44-wave244-landing-1212.md` +174; blob `0a3f7b7542abd909c760a6afd28206b010fd622f` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id). `git cat-file -t 7ed91e35ec08` -> "Not a valid object name" in this clone. Brief relays (tier B): SEEN+READY 01:39:39Z sha `7ed91e35ec08`, hub done 02:00:55Z; tranche-2 window done_at 02:00:00Z-02:01:02Z zeroing twenty seats; leader zero-open probes 02:04:48Z + 02:07:27Z, OPEN=0 each; scoped landed >=1098 (cycle249). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no seconds in the allocation, so those legs are ordering-only (NIC seconds).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, diff stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping lander-wait separate from hub-flip; (4) mark READY-sha and claim-leg seconds NIC where the clone/allocation cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced by leg, only this file added, full suite green.

## Question

Seat git44's subject row `t_261213011743380874` — the fill1k row that wrote `studies/git44-wave244-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:00:55Z, inside the tranche-2 window (done_at 02:00:00Z-02:01:02Z) that zeroed twenty seats (leader probes 02:04:48Z and 02:07:27Z, OPEN=0 each). Its allocation quotes SEEN+READY at 01:39:39Z but no claim, mirror, pulse or stall seconds. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `828c859ca4a14163f49ae7c5c901b2e17f0aa502`, ancestor of HEAD, blob-equal). READY->LANDED is 1276 s at brief tier, decomposing into READY->squash-commit 1073 s (brief->git) + squash-commit->hub-flip 203 s (git->brief): 84.1% lander wait, 15.9% flip lag. Unlike the subject artefact's own cycle (80.1% stall-dominated), no stall leg is quoted here and the filed->READY leg (1316 s) cannot be decomposed from the allocation. First-try is a bounded negative for FIX: exactly one commit names the row and the brief chain names no FIX note, but the abbreviated allocation proves neither a clean first run nor the absence of a stall. The READY sha `7ed91e35ec08` is not in this clone, so its blob cannot be re-proven here.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:17:43Z (D, row-id decode `t_261213011743380874`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- SEEN+READY, sha `7ed91e35ec08`: 2026-12-13T01:39:39Z (B)
- Landed squash commit `828c859`: 2026-12-13T01:57:32Z (M; git stores 2026-12-12T20:57:32-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:00:55Z (B)
- Leader zero-open probes: 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T02:10:47Z (D, row-id decode `t_2612130210479b2e88`)
- This worktree HEAD: `5134f49` (committer 2026-12-13T02:16:05Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:17:43Z | D | The row existed by this instant | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; filed->claim leg stays unpriced |
| E3 | SEEN+READY, sha `7ed91e35ec08` | 2026-12-13T01:39:39Z | B | A checked READY existed 1316 s after filing decode | The sha's tree/blob — object absent in this clone (E7) |
| E4 | Landed squash commit `828c859ca4a1` | 2026-12-13T01:57:32Z | M | The content main carries; 1 file, +174; blob-equal to HEAD | The hub READY note's text |
| E5 | Hub LANDED flip (`done_at`), tranche-2 window | 2026-12-13T02:00:55Z | B | Flip instant inside the 02:00:00Z-02:01:02Z sweep; squash->flip 203 s (derived M+B); READY->LANDED 1276 s (B) | — |
| E6 | First-try / FIX rounds | 1 commit in `--all` names the row; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY in evidence | A clean first-run verdict — no stall is quoted either way in this allocation |
| E7 | READY sha resolvability | `git cat-file -t 7ed91e35ec08` fails in this clone | M | READY->LANDED blob equivalence cannot be re-proven here; leg stays B-tier (same state as `f5801d559b57` in the subject artefact) | Whether the sha exists on the hub / a pruned branch |
| E8 | Zero-open probes + refill | 02:04:48Z + 02:07:27Z OPEN=0; this row filed 02:10:47Z | B + D | Seat zeroed at +233 s; refill row filed 592 s after the flip, 200 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E9 | Tranche context | done_at 02:00:55Z in 02:00:00Z-02:01:02Z window; scoped landed >=1098 cycle249 | B | This flip was one of twenty seat-zeroing landings in the same sweep | Per-seat landing order inside the window |

## Derived intervals (stdlib `datetime` from E1-E9; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 01:17:43Z -> 01:39:39Z | **1316** |
| SEEN+READY -> landed squash commit | 01:39:39Z -> 01:57:32Z | **1073** |
| landed squash commit -> hub LANDED | 01:57:32Z -> 02:00:55Z | **203** |
| READY->LANDED (brief clock) | 01:39:39Z -> 02:00:55Z | **1276** |
| filed -> LANDED (total) | 01:17:43Z -> 02:00:55Z | **2592** |
| LANDED -> probe 1 / probe 2 | 02:00:55Z -> 02:04:48Z / 02:07:27Z | **233 / 392** |
| probe 1 -> probe 2 | 02:04:48Z -> 02:07:27Z | **159** |
| probe 2 -> this row filed | 02:07:27Z -> 02:10:47Z | **200** |
| LANDED -> this row filed | 02:00:55Z -> 02:10:47Z | **592** |

READY->LANDED split: READY->squash 1073 / 1276 = 84.1% (lander wait), squash->flip 203 / 1276 = 15.9% (hub flip lag). The claim legs inside the 1316 s filed->READY span are not decomposable from this allocation (E2), so no stall share is quoted for this cycle.

## Findings

1. **PASS-EQUIV holds for the landed squash: `828c859` blob == HEAD blob for `studies/git44-wave244-landing-1212.md`** (`0a3f7b7542abd909c760a6afd28206b010fd622f` both sides). The subject row wrote the wave244 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E4).

2. **This cycle's READY->LANDED cost is lander wait, not a stall.** READY->LANDED = 1276 s, of which READY->squash-commit = 1073 s (84.1%) and squash->flip = 203 s (15.9%). The subject artefact's own cycle was the opposite shape (484 s READY->LANDED after an 7621 s stall leg, 80.1% of its total). A pooled "READY->LANDED" or "claim->LANDED" metric across cycles hides which leg — builder, lander wait, or hub flip — actually consumed the time (E3, E5).

3. **The claim leg is unpriced in this allocation.** filed->READY is 1316 s, but no claim, BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted, so filing->claim vs claim->READY vs any stall inside that span cannot be separated. The longest un-decomposed leg is the one before the first quoted timestamp (E1, E2).

4. **First-try is a bounded negative, not a clean-run proof.** Exactly one commit in `--all` names `t_261213011743380874` and the brief chain names no FIX note, so there is no FIX round after READY in evidence (consistent with `superleader/land_gate.py` holding on a post-READY FIX). But the allocation is abbreviated and quotes no stall either way — unlike the subject artefact's cycle, which carried an rc0 stall + 2 s reclaim — so "clean first-try" stays unproven here, not disproven (E6).

5. **READY->LANDED is brief-tier for the second consecutive git44 cycle because the READY sha is not in this clone.** `7ed91e35ec08` fails `git cat-file -t`, exactly as `f5801d559b57` did in the subject artefact. READY->squash 1073 s and squash->flip 203 s can be derived, but blob equivalence of the READY sha cannot be re-proven from this worktree. The honest form is "READY->LANDED 1276 s (B); squash->flip 203 s (M+B)" (E3, E5, E7).

6. **Zero->refill is measurable and slower than the predecessor cycle's.** LANDED 02:00:55Z -> probe OPEN=0 at +233 s and +392 s -> this fill20b row filed at +592 s (200 s after probe 2). The subject artefact recorded LANDED->refill-filing at +318 s for its cycle; this cycle's 592 s leg is the queue metric H01 cares about, and at n=2 cycles it is a tracking signal, not an alarm (E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — split READY->LANDED into lander-wait and hub-flip legs.** Report READY->squash-commit and squash->hub-flip separately, never one pooled READY->LANDED time. This cycle: 1073 s wait (84.1%) vs 203 s flip (15.9%); pooling sends optimization at the wrong leg (F2). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote claim / BRIEF-MIRROR / AGENT-PULSE seconds in every allocation.** This cycle's filed->READY span is 1316 s with no quoted claim instant, so the pre-READY legs cannot be priced or stall-checked. One seconds stamp per chain step makes next cycle's decomposition decidable (F3). | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Keep clean first-try, FIX-round and stall-recovered as three buckets.** "No FIX after READY" (one commit names the row) is a bounded negative, not a clean-run proof; the subject artefact's cycle needed a stall-recovery bucket this cycle's allocation cannot price (F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +233 s/+392 s and refill filed at +592 s (vs +318 s in the predecessor cycle) measure seat-recovery speed independently of lander speed; a growing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Keep READY->LANDED at its measured tier when the READY sha is absent.** Second consecutive git44 cycle with an unresolvable READY sha (`7ed91e35ec08` here, `f5801d559b57` in the subject artefact): quote READY->LANDED as brief-tier and squash->flip (203 s) as the git-anchored leg (F5). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — split READY->LANDED into lander-wait and hub-flip legs.** It costs nothing (all three timestamps already exist), it is decidable today from E3/E4/E5, and it reverses the obvious wrong conclusion from the pooled 1276 s total.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill20b brief allocation: git44 subject `t_261213011743380874` done 02:00:55Z; chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY 01:39:39Z sha `7ed91e35ec08` -> LANDED 02:00:55Z; tranche-2 window 02:00:00Z-02:01:02Z; probes 02:04:48Z + 02:07:27Z OPEN=0; scoped landed >=1098 cycle249 | 2026-12-13 | data (0d) | E2, E3, E5, E8, E9 |
| S2 | Landing squash `828c859ca4a14163f49ae7c5c901b2e17f0aa502` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E4, E6, F1 |
| S3 | Subject artefact `studies/git44-wave244-landing-1212.md` (the file the subject row wrote; its Study date line) | 2026-12-13 | tool (0d) | Subject identity, F1, F5 |
| S4 | `studies/git1-wave240-landing-1212.md` and `studies/git4-wave240-landing-1212.md` — wave240 freeze/provenance method in this tree | 2026-12-13 | tool (0d) | Method template |
| S5 | `studies/git48-wave232-landing-1212.md` — sibling wave232 method (READY-stanza scan, push-wait band) | 2026-12-12 | tool (1d) | Method template |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` drops `at`; hub note seconds are not carried into this clone | 2026-12-13 | method (0d) | E7 tiering |
| S8 | `superleader/land_gate.py:110-149` — newest READY decides; a FIX after READY holds the landing | 2026-12-13 | tool (0d) | E6, F4 |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S10 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave249-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave249-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave249-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213011743380874 --oneline` (1 line); `git rev-parse 828c859ca4a1:studies/git44-wave244-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave244-landing-1212.md`; `git merge-base --is-ancestor 828c859ca4a1 HEAD` (exit 0); `git cat-file -t 7ed91e35ec08` (fails in this clone, E7)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:21:54Z at HEAD `5134f49`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave249-landing-1212.md
34
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git44-wave249-landing-1212.md
studies/git44-wave249-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; 16 dated lines counted (60-day tool threshold), oldest 2026-12-10

$ git log --all --grep=t_261213011743380874 --oneline
828c859 SL-GOAL study git44-wave244-landing-1212 [fill1k] (burst agent git44, row t_261213011743380874)
# exactly one commit names the subject row -> no FIX round in evidence (E6)

$ git rev-parse 828c859ca4a1:studies/git44-wave244-landing-1212.md ; git rev-parse HEAD:studies/git44-wave244-landing-1212.md
0a3f7b7542abd909c760a6afd28206b010fd622f
0a3f7b7542abd909c760a6afd28206b010fd622f
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 7ed91e35ec08 -> fatal: Not a valid object name (E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 4 warnings in 177.37s (0:02:57)
# suite passes on the final file state; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130210479b2e88` @ `5134f49` (HEAD at this row's freeze; this worktree's only staged file is `studies/git44-wave249-landing-1212.md`). Subject landed sha `828c859ca4a14163f49ae7c5c901b2e17f0aa502` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave249-landing-1212.md (new — this file only)
