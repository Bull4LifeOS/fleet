# git44 wave256 landing 1212: audited row t_261213025247e1fada done 03:49:51Z — fill22b replacement study for seat zeroed by the 03:48-03:50Z sweep

Study date: 2026-12-13

Slug: `git44-wave256-landing-1212` · Seat: git44 · Allocation row: `t_261213035728cc0bf1` (SL-GOAL fill22b, cycle256 replacement; filed 2026-12-13T03:57:28Z by row-id decode) · Subject row: `t_261213025247e1fada` (SL-GOAL fill15, cycle252 replacement; the row that wrote `studies/git44-wave252-landing-1212.md`; hub done 2026-12-13T03:49:51Z per this row's brief) · Landed sha: `f1fac98c2152b5543d45016514b671bc0bc03bda` (git-measured; commit `f1fac98` on `origin/main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave256-landing-1212.md` -> absent before this write (exit 2);
no file in this worktree matched the allocated slug.
No row landed this slug first, so this file is written. (The other twenty-one fill22b seats write their own `git*-wave256-landing-1212.md` slugs; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in the predecessor study (2026-12-13): `ls tools/test_study_door.py` -> absent, recorded at `studies/git44-wave252-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git44-wave252-landing-1212.md`.

- **ASKS:** One new file `studies/git44-wave256-landing-1212.md` answering one question: seat git44's just-landed row `t_261213025247e1fada` — the fill15 subject that wrote `studies/git44-wave252-landing-1212.md` — flipped done at 2026-12-13T03:49:51Z in the burst sweep (done_at 03:48:50Z-03:50:09Z) that zeroed twenty-two seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY -> LANDED), its READY->LANDED latency priced by leg, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave252-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — following `studies/git44-wave249-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) this cycle has TWO commits naming the subject row — the builder commit `58a0115` (2026-12-13T03:17:34Z, on `origin/burst/t_261213025247e1fada`, not an ancestor of HEAD) and the landed squash `f1fac98` (2026-12-13T03:46:40Z, on `origin/main`, ancestor of HEAD) — with the identical blob for the wave252 file, so the pair is a builder->squash rewrite, not a FIX round; (2) the builder commit precedes SEEN+READY (03:19:02Z) by only 88 s, adding a git-anchored build->verify leg the predecessor cycle could not price; (3) READY->LANDED is again lander-wait dominated (1658 s of 1849 s, 89.7%) but the total grew from the predecessor's 819 s, so pooling across cycles now actively misleads.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z). Git: landed squash `f1fac98c2152b5543d45016514b671bc0bc03bda` (author == committer == fleet landing bot, 2026-12-12T22:46:40-05:00 = 2026-12-13T03:46:40Z; parent `6cdef9bf92e71ea7f5c8a225822c97100eca20f7`; 1 file `studies/git44-wave252-landing-1212.md` +169; blob `078d62715a3f7c00fe1418c09e0f79e56ceb7928` equals the builder commit's blob and HEAD's blob for that path; ancestor of HEAD). Builder commit `58a0115e5340a8179a37b71f954a1f7b9e033e0b` (2026-12-13T03:17:34Z; parent `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`; same 1 file +169, same blob; contained only in `origin/burst/t_261213025247e1fada`; NOT an ancestor of HEAD, exit 1). Brief relays (tier B): SEEN+READY 03:19:02Z (no sha quoted), hub done 03:49:51Z; sweep window done_at 03:48:50Z-03:50:09Z zeroing twenty-two seats; leader zero-open probes 03:51:09Z + 03:54:02Z identical zero-set, OPEN=0 each; scoped landed >=1192 (cycle256). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and will not be staged.

- **PLAN:** (1) stand-down check (above); (2) replay both subject commits (resolve, ancestor, diff stat, blob equality, builder-vs-squash distinction for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping build, verify, lander-wait and hub-flip legs separate; (4) mark READY-sha text and claim-leg seconds NIC where the allocation/hub clone cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced by leg, only this file added, full suite green.

## Question

Seat git44's subject row `t_261213025247e1fada` — the fill15 row that wrote `studies/git44-wave252-landing-1212.md` — was flipped done on the hub at 2026-12-13T03:49:51Z, inside the sweep window (done_at 03:48:50Z-03:50:09Z) that zeroed twenty-two seats (leader probes 03:51:09Z and 03:54:02Z, identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at 03:19:02Z but no claim, mirror or pulse seconds and no READY sha. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `f1fac98c2152b5543d45016514b671bc0bc03bda`, ancestor of HEAD, blob-equal to both the builder commit `58a0115` and HEAD). READY->LANDED is 1849 s at brief tier, decomposing into READY->squash-commit 1658 s (brief->git) + squash-commit->hub-flip 191 s (git->brief): 89.7% lander wait, 10.3% flip lag — the same wait-dominated shape as the predecessor (79.0% / 21.0% at `studies/git44-wave252-landing-1212.md:77`), but the total more than doubled (1849 s vs 819 s). The two commits naming the row are the builder original and its landed squash rewrite with the identical blob, not a FIX round; first-try remains a bounded negative for FIX. The READY sha text is not quoted in the allocation and hub note seconds are not carried into this clone, so READY->LANDED stays brief-tier while builder->READY (88 s) and squash->flip (191 s) are the git-anchored legs.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:52:47Z (D, row-id decode `t_261213025247e1fada`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC)
- Builder commit `58a0115` on `origin/burst/t_261213025247e1fada`: 2026-12-13T03:17:34Z (M)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T03:19:02Z (B)
- Landed squash commit `f1fac98`: 2026-12-13T03:46:40Z (M; git stores 2026-12-12T22:46:40-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:49:51Z (B)
- Sweep window: 2026-12-13T03:48:50Z-03:50:09Z, twenty-two seats zeroed (B)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T03:57:28Z (D, row-id decode `t_261213035728cc0bf1`)
- This worktree HEAD: `1d13db1c` (committer 2026-12-13T03:59:20Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:52:47Z | D | The row existed by this instant | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; filed->claim leg stays unpriced |
| E3 | Builder commit `58a0115` | 2026-12-13T03:17:34Z | M | The built content existed on the builder branch (parent `fead2d08`, 1 file +169); filed->builder 1487 s | The hub READY note's text or sha — hub seconds are not carried into this clone |
| E4 | SEEN+READY, no sha quoted | 2026-12-13T03:19:02Z | B | A checked READY existed 88 s after the builder commit, 1575 s after filing decode | The READY sha the note named — none quoted in this allocation |
| E5 | Landed squash commit `f1fac98c2152` | 2026-12-13T03:46:40Z | M | The content main carries; 1 file +169; blob `078d6271` equal to builder commit and HEAD; READY->squash 1658 s (derived B+M) | The hub READY note's text |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T03:49:51Z | B | Flip instant inside the 03:48:50Z-03:50:09Z sweep (61 s after window start, 18 s before its end); squash->flip 191 s (derived M+B); READY->LANDED 1849 s (B) | Per-seat landing order inside the window |
| E7 | First-try / FIX rounds | 2 commits in `--all` name the row (builder `58a0115` + squash `f1fac98`, same blob); no FIX in brief chain | M + B | The pair is one build plus its squash rewrite, not a FIX round; bounded negative: no FIX after READY in evidence | A clean first-run verdict — no stall is quoted either way in this allocation |
| E8 | READY-sha resolvability | No READY sha quoted; subject artefact's READY line names freeze HEAD `fead2d08` (the builder commit's parent) | M + B | builder->landed blob equivalence is proven (E3/E5); the READY note's own sha text still cannot be rechecked from this clone | Whether the unquoted READY note named `58a0115`, `fead2d08`, or a prefix of either |
| E9 | Zero-open probes + refill | 03:51:09Z + 03:54:02Z OPEN=0 identical; this row filed 03:57:28Z | B + D | Seat zeroed at +78 s; refill row filed 457 s after the flip, 206 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 03:49:51Z in 03:48:50Z-03:50:09Z window (79 s wide); scoped landed >=1192 cycle256 | B | This flip was one of twenty-two seat-zeroing landings in the same sweep | Per-seat landing order inside the window |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> builder commit | 02:52:47Z -> 03:17:34Z | **1487** |
| builder commit -> SEEN+READY | 03:17:34Z -> 03:19:02Z | **88** |
| filed -> SEEN+READY | 02:52:47Z -> 03:19:02Z | **1575** |
| SEEN+READY -> landed squash commit | 03:19:02Z -> 03:46:40Z | **1658** |
| landed squash commit -> hub LANDED | 03:46:40Z -> 03:49:51Z | **191** |
| READY->LANDED (brief clock) | 03:19:02Z -> 03:49:51Z | **1849** |
| filed -> LANDED (total) | 02:52:47Z -> 03:49:51Z | **3424** |
| LANDED -> probe 1 / probe 2 | 03:49:51Z -> 03:51:09Z / 03:54:02Z | **78 / 251** |
| probe 1 -> probe 2 | 03:51:09Z -> 03:54:02Z | **173** |
| probe 2 -> this row filed | 03:54:02Z -> 03:57:28Z | **206** |
| LANDED -> this row filed | 03:49:51Z -> 03:57:28Z | **457** |

READY->LANDED split: READY->squash 1658 / 1849 = 89.7% (lander wait), squash->flip 191 / 1849 = 10.3% (hub flip lag). The claim legs inside the 1575 s filed->READY span are not decomposable from this allocation (E2), but the builder commit splits that span into 1487 s build and 88 s build->READY verification (E3/E4) — the verify leg is 5.6% of filed->READY, so the span is build-dominated, not check-dominated. The predecessor's READY->LANDED total was 819 s (647 s wait + 172 s flip); this cycle's growth (+1030 s) sits almost entirely in the lander-wait leg (+1011 s), with the flip leg nearly unchanged (+19 s).

## Findings

1. **PASS-EQUIV holds three ways for the landed content: builder `58a0115` blob == landed `f1fac98` blob == HEAD blob for `studies/git44-wave252-landing-1212.md`** (`078d62715a3f7c00fe1418c09e0f79e56ceb7928` all three). The subject row wrote the wave252 study; this cut audits that audit, and the landed content is byte-for-byte what main carries through a squash rewrite onto a new parent (`6cdef9bf`) (E3, E5).

2. **READY->LANDED cost is again lander wait, now larger and not a builder stall.** READY->LANDED = 1849 s, of which READY->squash-commit = 1658 s (89.7%) and squash->flip = 191 s (10.3%). The predecessor cycle was the same shape at a smaller scale (647 s / 172 s, 79.0% / 21.0%). The flip leg barely moved (+19 s) while the wait leg grew +1011 s, so a pooled "READY->LANDED" trend line would blame the whole pipeline for what is specifically lander queue time (E4, E5, E6).

3. **The builder commit prices the pre-READY span this cycle: 1487 s build + 88 s verify.** Unlike the predecessor (no builder commit resolved — the allocation quoted no sha and only one commit named the row), this clone carries `58a0115` on `origin/burst/t_261213025247e1fada`, 88 s before SEEN+READY. Verification after the builder's own commit is a small, bounded leg (5.6% of filed->READY); the unpriced remainder is the claim/mirror leg hidden inside the 1487 s build span, not the check (E1, E2, E3, E4).

4. **Two commits naming the row is not a FIX round — it is build plus squash, and the distinction is blob identity.** `58a0115` (builder branch) and `f1fac98` (main) carry the identical blob and the identical +169 single-file diff. Counting commits would misread this as one revision; counting distinct blobs reads it correctly as zero revisions after READY, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). First-try stays a bounded negative, not a clean-run proof, because the allocation quotes no stall either way (E7).

5. **READY->LANDED stays brief-tier even though builder->landed is git-proven.** The subject artefact's READY line names freeze HEAD `fead2d08` (`studies/git44-wave252-landing-1212.md:165`), which is the builder commit's parent, not the builder commit. Hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-106`), so the READY note's text cannot be rechecked here. The honest form is "READY->LANDED 1849 s (B); builder->READY 88 s (M+B); squash->flip 191 s (M+B)" (E4, E8).

6. **Zero->refill is faster at the front leg, slower after probe 2 — measure both legs.** LANDED 03:49:51Z -> probe OPEN=0 at +78 s and +251 s (identical zero-set) -> this fill22b row filed at +457 s (206 s after probe 2). The predecessor recorded +194 s / +343 s probes and refill at +518 s (175 s after probe 2). This cycle recovered 61 s faster overall despite a slower probe-2->filing leg, because the first probe landed 116 s earlier (E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — price READY->LANDED as three legs anchored on the builder commit: builder->READY (verify), READY->squash (lander wait), squash->flip (hub lag).** This cycle: 88 s / 1658 s / 191 s. Counting only the pooled 1849 s would hide that verify is negligible and the growth (+1030 s vs predecessor) is lander wait (+1011 s), not builder or flip time (F2, F3). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Distinguish builder+squash pairs from FIX rounds by blob identity, not commit count.** Two commits named this row (`58a0115`, `f1fac98`) with one blob — zero content revisions. A dashboard counting commits would falsely report a revision round; count distinct blobs per row instead (F4). | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Quote claim / BRIEF-MIRROR / AGENT-PULSE seconds and the READY sha text in every allocation.** This cycle still quotes none of them: filed->READY is 1575 s with the claim leg unpriced inside the 1487 s build span, and the READY note's sha cannot be rechecked (F3, F5). One seconds stamp + sha per chain step makes next cycle's decomposition decidable. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle: +78 s then +206 s (total refill +457 s, faster than predecessor +518 s) — the total improved while the second leg worsened; only the split shows which queue stage to fix (F6). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Keep READY->LANDED at its measured tier when the READY text is absent.** Quote READY->LANDED as brief-tier (1849 s, B) and the git-anchored legs builder->READY (88 s) and squash->flip (191 s) as M+B, even when builder->landed blob equivalence is fully proven (F5). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — price READY->LANDED as three legs anchored on the builder commit** (verify 88 s, lander wait 1658 s, flip 191 s). It costs nothing (all four timestamps already exist in git + brief), it is decidable today from E3/E4/E5/E6, and it reverses the obvious wrong conclusion from the pooled 1849 s total and from the +1030 s cycle-over-cycle growth.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22b brief allocation: git44 subject `t_261213025247e1fada` done 03:49:51Z; SEEN+READY 03:19:02Z; sweep window 03:48:50Z-03:50:09Z; probes 03:51:09Z + 03:54:02Z identical OPEN=0; scoped landed >=1192 cycle256 | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10 |
| S2 | Landed squash `f1fac98c2152b5543d45016514b671bc0bc03bda` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor`, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Builder commit `58a0115e5340a8179a37b71f954a1f7b9e033e0b` on `origin/burst/t_261213025247e1fada` (`git show -s`, `--stat`, blob id, ancestor check exit 1, this clone) | 2026-12-13 | tool/git (0d) | E3, E7, F1, F3 |
| S4 | Subject artefact `studies/git44-wave252-landing-1212.md` (the file the subject row wrote; its Study date line) | 2026-12-13 | tool (0d) | Subject identity, F1, F2, F5, F6 |
| S5 | `studies/git44-wave249-landing-1212.md` at commit `1982a010` — the artefact the predecessor audited (squash 2026-12-13T02:41:17Z) | 2026-12-13 | tool (0d) | Predecessor legs, F2, F6 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S7 | `burst/supervisor.py:102-106` (last commit 2026-12-12) — `notes_of` drops `at`; hub note seconds are not carried into this clone | 2026-12-12 | method (1d) | E8 tiering |
| S8 | `superleader/land_gate.py:113-115,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F4 |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F3 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave256-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave256-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213025247e1fada --oneline` (2 lines: builder + squash, same blob); `git rev-parse 58a0115:studies/git44-wave252-landing-1212.md` == `git rev-parse f1fac98:studies/git44-wave252-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave252-landing-1212.md`; `git merge-base --is-ancestor f1fac98 HEAD` (exit 0); `git merge-base --is-ancestor 58a0115 HEAD` (exit 1, builder branch only)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T04:04:46Z at HEAD `1d13db1c`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave256-landing-1212.md
37
# >= 5 dated sources verified on final file state (checker run pre-fill read 34; the three date lines added in this block bring the final count to 37)

$ python3 tools/study_freshness_check.py studies/git44-wave256-landing-1212.md
studies/git44-wave256-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0 on final file state; 19 dated lines counted (60-day tool threshold), oldest 2026-12-09

$ git log --all --grep=t_261213025247e1fada --oneline
f1fac98 SL-GOAL study git44-wave252-landing-1212 [fill15] (burst agent git44, row t_261213025247e1fada)
58a0115 SL-GOAL study git44-wave252-landing-1212 [fill15] (burst agent git44, row t_261213025247e1fada)
# exactly two commits name the subject row: builder + landed squash, same blob -> no FIX round in evidence (E7)

$ git rev-parse <58a0115|f1fac98|HEAD>:studies/git44-wave252-landing-1212.md (three rev-parses)
078d62715a3f7c00fe1418c09e0f79e56ceb7928
078d62715a3f7c00fe1418c09e0f79e56ceb7928
078d62715a3f7c00fe1418c09e0f79e56ceb7928
# PASS-EQUIV three ways (F1); merge-base --is-ancestor: f1fac98 exit 0, 58a0115 exit 1
# independent datetime recomputation: 1487 / 88 / 1575 / 1658 / 191 / 1849 / 3424 / 78 / 251 / 173 / 206 / 457 s, all match Derived intervals

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 107.91s (0:01:47)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213035728cc0bf1` @ `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git44-wave256-landing-1212.md`). Subject landed sha `f1fac98c2152b5543d45016514b671bc0bc03bda` (git-measured, ancestor of HEAD, blob-equal to builder commit `58a0115`). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave256-landing-1212.md (new — this file only)
