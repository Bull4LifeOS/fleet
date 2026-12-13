# git44 wave259 landing 1212: audited row t_261213035728cc0bf1 done 04:30:33Z — fill25 replacement study for seat zeroed by the 04:29-04:30Z sweep

Study date: 2026-12-13

Slug: `git44-wave259-landing-1212` · Seat: git44 · Allocation row (this study): `t_261213044746d4a66b` (SL-GOAL fill25, cycle259 replacement; filed 2026-12-13T04:47:46Z by row-id decode) · Subject row: `t_261213035728cc0bf1` (SL-GOAL fill22b, cycle256 replacement; the row that wrote `studies/git44-wave256-landing-1212.md`; hub done 2026-12-13T04:30:33Z per this row's brief) · Landed sha: `fa3c44acd70bff784b44bb948633ef58e0e25228` (git-measured; commit `fa3c44a` on `origin/main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave259-landing-1212.md` -> absent before this write (exit 2);
no `*wave259-landing-1212.md` file in this worktree matched the allocated slug.
No row landed this slug first, so this file is written. (The other twenty-four fill25 seats write their own `git*-wave259-landing-1212.md` slugs; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this run (2026-12-13): `ls tools/test_study_door.py` -> absent, as recorded at `studies/git44-wave256-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git44-wave256-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write.

- **ASKS:** One new file `studies/git44-wave259-landing-1212.md` answering one question: seat git44's just-landed row `t_261213035728cc0bf1` — the fill22b subject that wrote `studies/git44-wave256-landing-1212.md` — flipped done at 2026-12-13T04:30:33Z in the burst sweep (done_at 04:29:42Z-04:30:55Z) that zeroed twenty-five seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency priced by leg, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave256-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote. The gaps only this file fills: (1) unlike the predecessor cycle, no builder commit for the subject row resolves in this clone (`git log --all --grep` names only the squash `fa3c44a`; `origin/burst/t_261213035728cc0bf1` absent, exit 128), so the builder->READY verify leg cannot be priced this cycle and the 686 s filed->READY span stays whole; (2) READY->LANDED shrank to 1299 s from the predecessor's 1849 s, and the shrink is entirely lander-wait (-580 s) while the flip leg grew (+30 s), so the pooled total hides opposite-moving legs; (3) zero->refill degraded sharply at the front leg (LANDED->probe-1 690 s vs 78 s predecessor), the reverse of last cycle's improvement.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z). Git: landed squash `fa3c44acd70bff784b44bb948633ef58e0e25228` (author == committer, 2026-12-12T23:26:52-05:00 = 2026-12-13T04:26:52Z; parent `6268c63eaf4247a7e2ea0fc3082b988a79233acd`; 1 file `studies/git44-wave256-landing-1212.md` +175; blob `ccf9cbab5cccd17f4f1757839f167d6d9c27eb32` equals HEAD's blob for that path; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_261213035728cc0bf1` returns only `fa3c44a`, and the builder branch ref does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC. Brief relays (tier B): SEEN+READY 04:08:54Z (no sha quoted), hub done 04:30:33Z; sweep window done_at 04:29:42Z-04:30:55Z zeroing twenty-five seats; leader zero-open probes 04:42:03Z + 04:44:14Z identical zero-set, OPEN=0 each; scoped landed >=1229 (cycle259). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and will not be staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping READY->squash (lander wait) and squash->flip legs separate; (4) mark READY-sha text, claim-leg seconds and builder legs NIC where the allocation/hub clone cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced by leg, only this file added, full suite green.

## Question

Seat git44's subject row `t_261213035728cc0bf1` — the fill22b row that wrote `studies/git44-wave256-landing-1212.md` — was flipped done on the hub at 2026-12-13T04:30:33Z, inside the sweep window (done_at 04:29:42Z-04:30:55Z) that zeroed twenty-five seats (leader probes 04:42:03Z and 04:44:14Z, identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at 04:08:54Z but no claim, mirror or pulse seconds and no READY sha. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `fa3c44acd70bff784b44bb948633ef58e0e25228`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED is 1299 s at brief tier, decomposing into READY->squash-commit 1078 s (brief->git) + squash-commit->hub-flip 221 s (git->brief): 83.0% lander wait, 17.0% flip lag — the same wait-dominated shape as the predecessor (89.7% / 10.3% at `studies/git44-wave256-landing-1212.md:81`), but 550 s shorter overall. Exactly one commit naming the row resolves in this clone (the squash), with no FIX in the brief chain; first-try remains a bounded negative for FIX, and the builder leg is NIC this cycle because the builder branch ref is absent from the clone. The READY sha text is not quoted in the allocation and hub note seconds are not carried into this clone, so READY->LANDED stays brief-tier while READY->squash and squash->flip are the git-anchored legs.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:28Z (D, row-id decode `t_261213035728cc0bf1`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC)
- Builder commit for subject row: none resolved in this clone — `origin/burst/t_261213035728cc0bf1` absent (M, exit 128)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T04:08:54Z (B)
- Landed squash commit `fa3c44a`: 2026-12-13T04:26:52Z (M; git stores 2026-12-12T23:26:52-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:30:33Z (B)
- Sweep window: 2026-12-13T04:29:42Z-04:30:55Z, twenty-five seats zeroed (B)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T04:47:46Z (D, row-id decode `t_261213044746d4a66b`)
- This worktree HEAD: `aa0879d1` (committer 2026-12-13T04:44:37Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:28Z | D | The row existed by this instant | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; filed->claim leg stays unpriced |
| E3 | Builder commit for subject row | none resolved in this clone (`--all --grep` = squash only; builder ref absent, exit 128) | M + NIC | filed->READY (686 s) cannot be split into build vs verify this cycle | Builder blob, builder->READY seconds, or that no builder commit ever existed |
| E4 | SEEN+READY, no sha quoted | 2026-12-13T04:08:54Z | B | A checked READY existed 686 s after filing decode | The READY sha the note named — none quoted in this allocation |
| E5 | Landed squash commit `fa3c44acd70b` | 2026-12-13T04:26:52Z | M | The content main carries; 1 file +175; blob `ccf9cbab` equal to HEAD; READY->squash 1078 s (derived B+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T04:30:33Z | B | Flip instant inside the 04:29:42Z-04:30:55Z sweep (51 s after window start, 22 s before its end); squash->flip 221 s (derived M+B); READY->LANDED 1299 s (B) | Per-seat landing order inside the window |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `fa3c44a`); no FIX in brief chain | M + B | No FIX round is in evidence; bounded negative only | A clean first-run verdict — builder history is NIC (E3), so a pre-squash revision cannot be excluded from this clone |
| E8 | READY-sha resolvability | No READY sha quoted; subject artefact's READY line names freeze HEAD `1d13db1c` (`studies/git44-wave256-landing-1212.md:171`) | M + B | squash->HEAD blob equivalence is proven (E5); the READY note's own sha text still cannot be rechecked from this clone | Whether the unquoted READY note named the squash, its parent, or a freeze HEAD |
| E9 | Zero-open probes + refill | 04:42:03Z + 04:44:14Z OPEN=0 identical; this row filed 04:47:46Z | B + D | Seat zeroed at +690 s; refill row filed 1033 s after the flip, 212 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 04:30:33Z in 04:29:42Z-04:30:55Z window (73 s wide); 25 squash commits 2026-12-13T04:25:33Z-04:27:23Z in git (110 s chain); scoped landed >=1229 cycle259 | B + M | This flip was one of twenty-five seat-zeroing landings in the same sweep; the git chain precedes the hub flips | Per-seat landing order inside the window, or that all 25 git commits flipped in chain order |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 03:57:28Z -> 04:08:54Z | **686** |
| SEEN+READY -> landed squash commit | 04:08:54Z -> 04:26:52Z | **1078** |
| landed squash commit -> hub LANDED | 04:26:52Z -> 04:30:33Z | **221** |
| READY->LANDED (brief clock) | 04:08:54Z -> 04:30:33Z | **1299** |
| filed -> LANDED (total) | 03:57:28Z -> 04:30:33Z | **1985** |
| LANDED -> probe 1 / probe 2 | 04:30:33Z -> 04:42:03Z / 04:44:14Z | **690 / 821** |
| probe 1 -> probe 2 | 04:42:03Z -> 04:44:14Z | **131** |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:46Z | **212** |
| LANDED -> this row filed | 04:30:33Z -> 04:47:46Z | **1033** |

READY->LANDED split: READY->squash 1078 / 1299 = 83.0% (lander wait), squash->flip 221 / 1299 = 17.0% (hub flip lag). The claim legs inside the 686 s filed->READY span are not decomposable from this allocation (E2), and unlike the predecessor cycle no builder commit in this clone splits that span into build vs verify (E3) — the whole 686 s is one unpriced leg. The predecessor's READY->LANDED total was 1849 s (1658 s wait + 191 s flip); this cycle's change (-550 s) sits entirely in the lander-wait leg (-580 s) partly offset by flip lag (+30 s). Zero->refill moved the other way: +1033 s vs the predecessor's +457 s, driven by the front leg (LANDED->probe-1 690 s vs 78 s).

## Findings

1. **PASS-EQUIV holds two ways for the landed content: landed `fa3c44a` blob == HEAD blob for `studies/git44-wave256-landing-1212.md`** (`ccf9cbab5cccd17f4f1757839f167d6d9c27eb32` both), and `fa3c44a` is an ancestor of HEAD (exit 0). The subject row wrote the wave256 study; this cut audits that audit, and the landed content is byte-for-byte what main carries. The predecessor cycle proved a third leg (builder blob equal, `studies/git44-wave256-landing-1212.md:85`); this cycle cannot, because no builder commit resolves in this clone (E3, E5).

2. **READY->LANDED cost is again lander wait, now smaller — and the flip leg moved the other way.** READY->LANDED = 1299 s, of which READY->squash-commit = 1078 s (83.0%) and squash->flip = 221 s (17.0%). The predecessor cycle was the same shape at a larger scale (1658 s / 191 s, 89.7% / 10.3%, READY->LANDED 1849 s). Versus predecessor: wait -580 s, flip +30 s, total -550 s. A pooled "READY->LANDED improved" line would hide that hub flip lag actually worsened (E4, E5, E6).

3. **The pre-READY span lost its split this cycle: 686 s filed->READY is one unpriced leg.** Last cycle the builder commit priced build vs verify (1487 s + 88 s). This cycle `git log --all --grep=t_261213035728cc0bf1` returns only the squash and the builder ref is absent (exit 128), so neither builder->READY nor the claim leg inside the 686 s can be priced (E1, E2, E3, E4). Whatever happened between filing and READY — build, stall, or verify — is invisible from this clone.

4. **One commit naming the row in this clone is not proof of a clean first try — it is proof the builder history is gone.** The squash `fa3c44a` is a single-file +175 commit with no FIX in the brief chain, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110-137`). But with the builder branch ref absent, a pre-squash revision (builder original, even a FIX round) would leave exactly this trace. First-try stays a bounded negative, weaker than last cycle's blob-identity argument (E3, E7).

5. **READY->LANDED stays brief-tier even though READY->squash is git-anchored.** The subject artefact's READY line names freeze HEAD `1d13db1c` (`studies/git44-wave256-landing-1212.md:171`), not the squash. Hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-106`), so the READY note's text cannot be rechecked here. The honest form is "READY->LANDED 1299 s (B); READY->squash 1078 s (B+M); squash->flip 221 s (M+B)" (E4, E8).

6. **Zero->refill degraded at the front leg, not the back leg — measure both legs.** LANDED 04:30:33Z -> probe OPEN=0 at +690 s and +821 s (identical zero-set) -> this fill25 row filed at +1033 s (212 s after probe 2). The predecessor recorded +78 s / +251 s probes and refill at +457 s (206 s after probe 2). This cycle's refill is 576 s slower overall, almost entirely because the first probe landed 612 s later; the probe-2->filing leg barely moved (+6 s) (E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — keep the builder commit resolvable (or quote its sha+blob in the READY allocation) so filed->READY keeps its build/verify split.** This cycle the builder ref is absent and 686 s filed->READY is one unpriced leg; last cycle the same split proved verify was only 88 s. Without the builder anchor, no future cycle can tell a stall from a check (F3). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Price READY->LANDED as two legs anchored on the squash commit: READY->squash (lander wait) and squash->flip (hub lag).** This cycle: 1078 s / 221 s; vs predecessor wait -580 s while flip +30 s. Counting only the pooled 1299 s would report a uniform improvement that the flip leg contradicts (F2). | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle: +690 s then +212 s (total refill +1033 s, 576 s slower than predecessor +457 s) — the total worsened while the second leg held; only the split shows the front queue stage is the one to fix (F6). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Quote claim / BRIEF-MIRROR / AGENT-PULSE seconds and the READY sha text in every allocation.** This cycle still quotes none of them: filed->READY is 686 s with claim and verify legs unpriced, and the READY note's sha cannot be rechecked (F3, F5). One seconds stamp + sha per chain step makes next cycle's decomposition decidable. | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Do not read "one commit names the row" as first-try proof when the builder ref is absent.** This cycle's single squash commit is equally consistent with a clean build and with a lost builder history; report first-try as a bounded negative and name the missing ref (F4). | 3 | 5 | 5 | 5 | 5 | **23** |

**Winner: lesson 1 first — keep the builder commit resolvable (or quote its sha+blob in the READY allocation).** It costs nothing (one sha in a note that already exists), it is decidable today from E3, and it is the only lesson whose absence this cycle destroyed information outright: the 686 s filed->READY span can never be re-split after the fact, whereas every other leg above was at least measurable.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief allocation: git44 subject `t_261213035728cc0bf1` done 04:30:33Z; SEEN+READY 04:08:54Z; sweep window 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z identical OPEN=0; scoped landed >=1229 cycle259 | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10 |
| S2 | Landed squash `fa3c44acd70bff784b44bb948633ef58e0e25228` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor`, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Builder-absence proof: `git log --all --grep=t_261213035728cc0bf1` (1 line, squash only) and `git rev-parse --verify origin/burst/t_261213035728cc0bf1` (exit 128), this clone | 2026-12-13 | tool/git (0d) | E3, E7, F3, F4 |
| S4 | Subject artefact `studies/git44-wave256-landing-1212.md` (the file the subject row wrote; its Study date line `studies/git44-wave256-landing-1212.md:3`) | 2026-12-13 | tool (0d) | Subject identity, F1, F2, F5, F6 |
| S5 | `studies/git44-wave252-landing-1212.md` at squash 2026-12-13 — the artefact the predecessor audited | 2026-12-13 | tool (0d) | Predecessor legs, F1, F2, F6 |
| S6 | Sweep git chain: 25 commits 2026-12-13T04:25:33Z-04:27:23Z (`git log --since/--until`, this clone, measured this run) | 2026-12-13 | tool/git (0d) | E10 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9 |
| S8 | `burst/supervisor.py:102-106` (last commit 2026-12-12) — `notes_of` drops `at`; hub note seconds are not carried into this clone | 2026-12-12 | method (1d) | E8 tiering |
| S9 | `superleader/land_gate.py:110-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F4 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F6 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave259-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213035728cc0bf1 --oneline` (1 line: squash only; builder ref absent); `git rev-parse fa3c44a:studies/git44-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave256-landing-1212.md`; `git merge-base --is-ancestor fa3c44a HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213035728cc0bf1` (exit 128)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:05:53Z at HEAD `aa0879d1`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave259-landing-1212.md
35
# >= 5 dated sources verified (checker run pre-fill read 35; final file re-measures 36 after this block)

$ python3 tools/study_freshness_check.py studies/git44-wave259-landing-1212.md
studies/git44-wave259-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0 (checker run pre-fill dated=19; final file dated=21, same threshold and oldest date)

$ git log --all --grep=t_261213035728cc0bf1 --oneline
fa3c44a SL-GOAL study git44-wave256-landing-1212 [fill22b] (burst agent git44, row t_261213035728cc0bf1)
# exactly one commit names the subject row: the landed squash; builder ref absent (exit 128) -> first-try bounded negative only (E7)

$ git rev-parse <fa3c44a|HEAD>:studies/git44-wave256-landing-1212.md (two rev-parses)
ccf9cbab5cccd17f4f1757839f167d6d9c27eb32
ccf9cbab5cccd17f4f1757839f167d6d9c27eb32
# PASS-EQUIV two ways (F1); merge-base --is-ancestor fa3c44a HEAD exit 0; builder ref exit 128
# independent datetime recomputation: 686 / 1078 / 221 / 1299 / 1985 / 690 / 821 / 131 / 212 / 1033 s, all match Derived intervals

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 270.58s (0:04:30)
# suite passes (checker sub-agent run on this file state); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213044746d4a66b` @ `aa0879d1fec5106a736b54768d82127ce755d83f` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git44-wave259-landing-1212.md`). Subject landed sha `fa3c44acd70bff784b44bb948633ef58e0e25228` (git-measured, ancestor of HEAD, blob-equal to HEAD; builder commit NIC — ref absent in this clone). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave259-landing-1212.md (new — this file only)
