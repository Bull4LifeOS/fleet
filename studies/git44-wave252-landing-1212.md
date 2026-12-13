# git44 wave252 landing 1212: audited row t_2612130210479b2e88 done 02:44:09Z — fill15 replacement study for seat zeroed by the 02:43-02:44Z sweep

Study date: 2026-12-13

Slug: `git44-wave252-landing-1212` · Seat: git44 · Allocation row: `t_261213025247e1fada` (SL-GOAL fill15, cycle252 replacement; filed 2026-12-13T02:52:47Z by row-id decode) · Subject row: `t_2612130210479b2e88` (SL-GOAL fill20b, cycle249 replacement; the row that wrote `studies/git44-wave249-landing-1212.md`; hub done 2026-12-13T02:44:09Z per this row's brief) · Landed sha: `1982a010c60e33e4cc47dc2cd2dcf4ebb3f34c71` (git-measured; commit `1982a01` on `main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave252-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave252-landing-1212.md` -> absent before this write (exit 2, `grep -cE` on the absent path likewise exit 2);
`glob studies/*wave252*` (reader sub-agent) -> no file in this worktree.
No row landed this slug first, so this file is written. (Other fill15 seats write their own `git*-wave252-landing-1212.md` slugs; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git44-wave249-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave252-landing-1212.md` answering one question: seat git44's just-landed row `t_2612130210479b2e88` — the fill20b subject that wrote `studies/git44-wave249-landing-1212.md` — flipped done at 2026-12-13T02:44:09Z in the burst sweep (done_at 02:43:41Z-02:44:22Z) that zeroed fifteen seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY 02:30:30Z -> LANDED 02:44:09Z fleet `1982a010c60e`), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave249-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — following `studies/git44-wave244-landing-1212.md` (2026-12-13) and the sibling `studies/git48-wave249-landing-1212.md` (2026-12-13 in this tree). The gaps only this file fills: (1) this cycle's READY->LANDED leg again decomposes as lander-wait vs hub-flip (647 s vs 172 s), the same dominant-wait shape as the predecessor's 1073 s vs 203 s; (2) the allocation quotes no claim/BRIEF-MIRROR/AGENT-PULSE seconds and no READY sha, so filed->READY (1183 s) cannot be decomposed and READY->LANDED stays brief-tier; (3) the subject artefact's READY freeze HEAD `5134f49` resolves in this clone but predates its own file, so no READY-sha blob equivalence can be claimed from it.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z). Git: landing squash `1982a010c60e33e4cc47dc2cd2dcf4ebb3f34c71` (author == committer == burst landing bot, 2026-12-12T21:41:17-05:00 = 2026-12-13T02:41:17Z; parent `9bb3b6e795b84458d1e9899be98b817b6e265de5`; 1 file `studies/git44-wave249-landing-1212.md` +168; blob `f35ef81f094ade30af3b9faa577c4ca9618b4892` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id). Brief relays (tier B): SEEN+READY 02:30:30Z (no sha quoted), hub done 02:44:09Z; sweep window done_at 02:43:41Z-02:44:22Z zeroing fifteen seats; leader zero-open probes 02:47:23Z + 02:49:52Z identical zero-set, OPEN=0 each; scoped landed >=1140 (cycle252). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, diff stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping lander-wait separate from hub-flip; (4) mark READY-sha and claim-leg seconds NIC where the allocation cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced by leg, only this file added, full suite green.

## Question

Seat git44's subject row `t_2612130210479b2e88` — the fill20b row that wrote `studies/git44-wave249-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:44:09Z, inside the sweep window (done_at 02:43:41Z-02:44:22Z) that zeroed fifteen seats (leader probes 02:47:23Z and 02:49:52Z, identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at 02:30:30Z but no claim, mirror, pulse seconds and no READY sha. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `1982a010c60e33e4cc47dc2cd2dcf4ebb3f34c71`, ancestor of HEAD, blob-equal). READY->LANDED is 819 s at brief tier, decomposing into READY->squash-commit 647 s (brief->git) + squash-commit->hub-flip 172 s (git->brief): 79.0% lander wait, 21.0% flip lag — the same wait-dominated shape as the predecessor cycle (84.1% / 15.9% at `studies/git44-wave249-landing-1212.md:76`). First-try is a bounded negative for FIX: exactly one commit names the row and the brief chain names no FIX note, but the abbreviated allocation (no claim seconds, no READY sha) proves neither a clean first run nor the absence of a stall. The READY sha is not quoted this cycle, so READY->LANDED blob equivalence cannot be re-proven here; squash->flip is the git-anchored leg.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:10:47Z (D, row-id decode `t_2612130210479b2e88`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T02:30:30Z (B)
- Landed squash commit `1982a01`: 2026-12-13T02:41:17Z (M; git stores 2026-12-12T21:41:17-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:44:09Z (B)
- Sweep window: 2026-12-13T02:43:41Z-02:44:22Z, fifteen seats zeroed (B)
- Leader zero-open probes: 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T02:52:47Z (D, row-id decode `t_261213025247e1fada`)
- This worktree HEAD: `fead2d08` (committer 2026-12-13T02:41:29Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:10:47Z | D | The row existed by this instant | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; filed->claim leg stays unpriced |
| E3 | SEEN+READY, no sha quoted | 2026-12-13T02:30:30Z | B | A checked READY existed 1183 s after filing decode | The READY sha's tree/blob — none quoted in this allocation |
| E4 | Landed squash commit `1982a010c60e` | 2026-12-13T02:41:17Z | M | The content main carries; 1 file, +168; blob-equal to HEAD | The hub READY note's text |
| E5 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T02:44:09Z | B | Flip instant inside the 02:43:41Z-02:44:22Z sweep; squash->flip 172 s (derived M+B); READY->LANDED 819 s (B) | — |
| E6 | First-try / FIX rounds | 1 commit in `--all` names the row; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY in evidence | A clean first-run verdict — no stall is quoted either way in this allocation |
| E7 | READY-sha resolvability | No READY sha quoted; artefact freeze HEAD `5134f49` resolves but its tree lacks the wave249 path | M + B | READY->LANDED blob equivalence cannot be re-proven here; leg stays B-tier, squash->flip stays M+B | Whether an unquoted READY sha exists on the hub / a pruned branch |
| E8 | Zero-open probes + refill | 02:47:23Z + 02:49:52Z OPEN=0 identical; this row filed 02:52:47Z | B + D | Seat zeroed at +194 s; refill row filed 518 s after the flip, 175 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E9 | Sweep context | done_at 02:44:09Z in 02:43:41Z-02:44:22Z window; scoped landed >=1140 cycle252 | B | This flip was one of fifteen seat-zeroing landings in the same sweep | Per-seat landing order inside the window |

## Derived intervals (stdlib `datetime` from E1-E9; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 02:10:47Z -> 02:30:30Z | **1183** |
| SEEN+READY -> landed squash commit | 02:30:30Z -> 02:41:17Z | **647** |
| landed squash commit -> hub LANDED | 02:41:17Z -> 02:44:09Z | **172** |
| READY->LANDED (brief clock) | 02:30:30Z -> 02:44:09Z | **819** |
| filed -> LANDED (total) | 02:10:47Z -> 02:44:09Z | **2002** |
| LANDED -> probe 1 / probe 2 | 02:44:09Z -> 02:47:23Z / 02:49:52Z | **194 / 343** |
| probe 1 -> probe 2 | 02:47:23Z -> 02:49:52Z | **149** |
| probe 2 -> this row filed | 02:49:52Z -> 02:52:47Z | **175** |
| LANDED -> this row filed | 02:44:09Z -> 02:52:47Z | **518** |

READY->LANDED split: READY->squash 647 / 819 = 79.0% (lander wait), squash->flip 172 / 819 = 21.0% (hub flip lag). The claim legs inside the 1183 s filed->READY span are not decomposable from this allocation (E2), so no stall share is quoted for this cycle.

## Findings

1. **PASS-EQUIV holds for the landed squash: `1982a01` blob == HEAD blob for `studies/git44-wave249-landing-1212.md`** (`f35ef81f094ade30af3b9faa577c4ca9618b4892` both sides). The subject row wrote the wave249 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E4).

2. **This cycle's READY->LANDED cost is again lander wait, not a stall.** READY->LANDED = 819 s, of which READY->squash-commit = 647 s (79.0%) and squash->flip = 172 s (21.0%). The predecessor cycle was the same shape (1073 s / 203 s, 84.1% / 15.9%, at `studies/git44-wave249-landing-1212.md:76`). A pooled "READY->LANDED" metric across cycles hides which leg — builder, lander wait, or hub flip — actually consumed the time (E3, E5).

3. **The claim leg is unpriced in this allocation, and this cycle omits the READY sha too.** filed->READY is 1183 s, but no claim, BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted, and unlike the predecessor allocation (sha `7ed91e35ec08` quoted at `studies/git44-wave249-landing-1212.md:19`) no READY sha is quoted here. Filing->claim vs claim->READY vs any stall inside that span cannot be separated, and the READY blob cannot be checked (E1, E2, E3, E7).

4. **First-try is a bounded negative, not a clean-run proof.** Exactly one commit in `--all` names `t_2612130210479b2e88` and the brief chain names no FIX note, so there is no FIX round after READY in evidence (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). But the allocation is abbreviated and quotes no stall either way, so "clean first-try" stays unproven here, not disproven (E6).

5. **READY->LANDED stays brief-tier because no READY sha is quoted.** The subject artefact's own READY line names freeze HEAD `5134f49` (`studies/git44-wave249-landing-1212.md:164`); that object resolves in this clone (committer 2026-12-13T02:16:05Z) but its tree predates the wave249 file, so it proves no READY blob equivalence. The honest form is "READY->LANDED 819 s (B); squash->flip 172 s (M+B)" (E3, E5, E7).

6. **Zero->refill is measurable and faster than the predecessor cycle's.** LANDED 02:44:09Z -> probe OPEN=0 at +194 s and +343 s (identical zero-set) -> this fill15 row filed at +518 s (175 s after probe 2). The predecessor recorded LANDED->refill-filing at +592 s (`studies/git44-wave249-landing-1212.md:74,90`); this cycle's 518 s leg is the queue metric H01 cares about, and at n=2 cycles it is a tracking signal, not an alarm (E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — split READY->LANDED into lander-wait and hub-flip legs.** Report READY->squash-commit and squash->hub-flip separately, never one pooled READY->LANDED time. This cycle: 647 s wait (79.0%) vs 172 s flip (21.0%); pooling sends optimization at the wrong leg (F2). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote claim / BRIEF-MIRROR / AGENT-PULSE seconds and the READY sha in every allocation.** This cycle's filed->READY span is 1183 s with no quoted claim instant and no READY sha (the predecessor quoted sha `7ed91e35ec08`), so the pre-READY legs cannot be priced and the READY blob cannot be checked. One seconds stamp + sha per chain step makes next cycle's decomposition decidable (F3, F5). | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Keep clean first-try, FIX-round and stall-recovered as three buckets.** "No FIX after READY" (one commit names the row) is a bounded negative, not a clean-run proof; an abbreviated allocation quoting no stall cannot price the stall bucket either way (F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +194 s/+343 s and refill filed at +518 s (vs +592 s in the predecessor cycle) measure seat-recovery speed independently of lander speed; a growing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Keep READY->LANDED at its measured tier when the READY sha is absent.** This cycle quotes no sha at all and the artefact's freeze HEAD `5134f49` predates its file: quote READY->LANDED as brief-tier and squash->flip (172 s) as the git-anchored leg (F5). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — split READY->LANDED into lander-wait and hub-flip legs.** It costs nothing (all three timestamps already exist), it is decidable today from E3/E4/E5, and it reverses the obvious wrong conclusion from the pooled 819 s total.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill15 brief allocation: git44 subject `t_2612130210479b2e88` done 02:44:09Z; chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY 02:30:30Z -> LANDED 02:44:09Z; sweep window 02:43:41Z-02:44:22Z; probes 02:47:23Z + 02:49:52Z identical OPEN=0; scoped landed >=1140 cycle252 | 2026-12-13 | data (0d) | E2, E3, E5, E8, E9 |
| S2 | Landing squash `1982a010c60e33e4cc47dc2cd2dcf4ebb3f34c71` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E4, E6, F1 |
| S3 | Subject artefact `studies/git44-wave249-landing-1212.md` (the file the subject row wrote; its Study date line) | 2026-12-13 | tool (0d) | Subject identity, F2, F5, F6 |
| S4 | `studies/git44-wave244-landing-1212.md` at commit `828c859` — the artefact the predecessor audited | 2026-12-13 | tool (0d) | Chain precedent |
| S5 | `studies/git48-wave249-landing-1212.md` at commit `f6a58f5` — sibling wave249 method in this tree | 2026-12-13 | tool (0d) | Method template |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E8 |
| S7 | `burst/supervisor.py:102-106` (last commit 2026-12-12) — `notes_of` drops `at`; hub note seconds are not carried into this clone | 2026-12-12 | method (1d) | E7 tiering |
| S8 | `superleader/land_gate.py:113-115,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E6, F4 |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave252-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave252-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave252-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130210479b2e88 --oneline` (1 line); `git rev-parse 1982a010c60e:studies/git44-wave249-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave249-landing-1212.md`; `git merge-base --is-ancestor 1982a010c60e HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:15:37Z at HEAD `fead2d08`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave252-landing-1212.md
36
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git44-wave252-landing-1212.md
studies/git44-wave252-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0; 18 dated lines counted (60-day tool threshold), oldest 2026-12-09

$ git log --all --grep=t_2612130210479b2e88 --oneline
1982a01 SL-GOAL study git44-wave249-landing-1212 [fill20b] (burst agent git44, row t_2612130210479b2e88)
# exactly one commit names the subject row -> no FIX round in evidence (E6)

$ git rev-parse 1982a010c60e:studies/git44-wave249-landing-1212.md ; git rev-parse HEAD:studies/git44-wave249-landing-1212.md
f35ef81f094ade30af3b9faa577c4ca9618b4892
f35ef81f094ade30af3b9faa577c4ca9618b4892
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# independent datetime recomputation: 1183 / 647 / 172 / 819 / 2002 / 194 / 343 / 149 / 175 / 518 s, all match Derived intervals

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 84.05s (0:01:24)
# suite passes on the final file state; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213025247e1fada` @ `fead2d08` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git44-wave252-landing-1212.md`). Subject landed sha `1982a010c60e33e4cc47dc2cd2dcf4ebb3f34c71` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave252-landing-1212.md (new — this file only)
