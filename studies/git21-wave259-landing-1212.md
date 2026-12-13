# git21 wave259 landing 1212: audited row t_261213035702cce378 done 04:30:49Z — fill25 replacement study for seat zeroed by the 04:29-04:30Z sweep landing (fill22b wave256 study)

Study date: 2026-12-13

Slug: `git21-wave259-landing-1212` · Seat: git21 · Allocation row: `t_261213044727869065` (SL-GOAL fill25, cycle259 replacement; filed 2026-12-13T04:47:27Z by row-id decode) · Subject row: `t_261213035702cce378` (SL-GOAL fill22b, cycle256 replacement; filed 2026-12-13T03:57:02Z by row-id decode; its deliverable was `studies/git21-wave256-landing-1212.md`; hub done 2026-12-13T04:30:49Z per this row's brief allocation) · Landed squash: `758ab552492547aa11aa739defd6ec8be9e0f927` (git-measured this run; ancestor of HEAD, of `origin/main` and of local `main`, all `aa0879d1fec5106a736b54768d82127ce755d83f` at this freeze)

FILES: studies/git21-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave259-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave259-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (No `*wave259*` study exists in this worktree before this write.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave256-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave259-landing-1212.md` auditing seat git21's just-landed row `t_261213035702cce378` (done 04:30:49Z, zeroing the seat; leader probes 04:42:03Z + 04:44:14Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessor `studies/git21-wave256-landing-1212.md` (2026-12-13) — the very payload this cycle audits. What is new measured this cycle, against that predecessor's open legs: (1) the builder tip is NIC this cycle — `git log --all --grep=t_261213035702cce378` returns only the squash and no `refs/remotes/origin/burst/t_261213035702cce378` ref survives in this clone, where wave256 recovered tip `a7a26865` from its origin ref, so PASS-EQUIV is provable only squash==HEAD this cycle; (2) READY->LANDED is 1169 s splitting 956 s / 213 s = 82/18 at the squash — the third consecutive cycle at that split (1045 s in wave251's subject, 2147 s in wave256's subject); (3) this row is 23rd of the 25 allocated rows in both commit order (+103 s from the first allocated commit) and hub-done order (+67 s from the first allocated done), and the allocated commit order is identical to the hub order (110 s commit span vs 73 s hub span).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z; `origin/main` and local `main` are the same sha this freeze). Git: landed squash `758ab552492547aa11aa739defd6ec8be9e0f927` (author == committer B4L Fleet, 2026-12-12T23:27:16-05:00 = 2026-12-13T04:27:16Z; parent `e41088853e46efcc76270b8621c59105e22c29a4`, the git41 wave256 squash at 04:27:13Z; 1 file +186/-0; blob `e47759260c19ee024fa98a445b872f548a660397` equal on squash and HEAD; ancestor of HEAD and of both mains; `git log --all --grep=t_261213035702cce378` = exactly that 1 commit; no origin READY ref for the subject in this clone). Brief relays (tier B): hub done 04:30:49Z; SEEN+READY 04:11:20Z [fill22b]; sweep window dones 04:29:42Z-04:30:55Z; leader zero-open probes 04:42:03Z + 04:44:14Z, OPEN=0 each; scoped landed >=1229 (cycle259). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the squash (resolve, parent, diff, blob equality squash/HEAD, ancestry vs HEAD and both mains, builder-commit and origin-ref negatives); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the sweep position (23rd of 25 allocated in both orders; commit span vs hub span; sequence identity); (5) score the ranked fleet lessons, penalising the repeats the data shows; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED 1169 s split at the git-anchored squash; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_261213035702cce378` — the SL-GOAL fill22b row whose deliverable was the wave256 landing study `studies/git21-wave256-landing-1212.md` — was flipped done on the hub at 2026-12-13T04:30:49Z, zeroing the seat (leader probes 04:42:03Z and 04:44:14Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `758ab552492547aa11aa739defd6ec8be9e0f927`, ancestor of HEAD and of both mains, blob-equal to HEAD). READY->LANDED is **1169 s** (SEEN+READY 04:11:20Z tier B -> hub LANDED 04:30:49Z tier B), split at the git-anchored squash: 956 s READY->squash (81.8%) and 213 s squash->hub flip (18.2%) — the third consecutive same-seat cycle at ~82/18. First-try is weaker than last cycle: no builder commit and no origin READY ref survive in this clone, so builder->squash equivalence is NIC and only the single squash is measured; the brief chain names no FIX note. The row landed 23rd of the 25 allocated rows in both commit order and hub-done order, the two orders being identical sequences. The payload READY line again names the freeze HEAD `1d13db1c` (which does not contain the study file) — the third recurring occurrence of that defect, and this cycle the true tip is unrecoverable in-clone.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:02Z (D, row-id decode `t_261213035702cce378`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row in the allocation (B ordering only, NIC seconds)
- SEEN pytest line + READY (single quoted instant): 2026-12-13T04:11:20Z (B)
- READY sha named in the landed payload: branch `@ HEAD at this row's freeze` = `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (M; freeze HEAD of the wave256 payload, `studies/git21-wave256-landing-1212.md:182`; does not contain the study file, E5)
- Landed squash commit `758ab552`: 2026-12-13T04:27:16Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:30:49Z (B)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T04:47:27Z (D, row-id decode `t_261213044727869065`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-13T04:44:37Z, == `origin/main` == local `main` this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:02Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | quoted jointly with READY at 2026-12-13T04:11:20Z | B | The SEEN+READY instant the allocation names for this row | The SEEN line's text; any builder-commit->READY leg (builder commit NIC, E5) |
| E5 | READY at/by/sha | at/by: 2026-12-13T04:11:20Z (B); sha in payload READY line: branch `@ HEAD at freeze` = `1d13db1c` (M), a base commit that does not contain the study file; true builder tip NIC — `git log --all --grep=t_261213035702cce378` = squash only, no `refs/remotes/origin/burst/t_261213035702cce378` in this clone (M negative) | B + M | READY->LANDED computable (E7); squash==HEAD blob (`e4775926`) | That the payload READY line named the tip — it names the freeze HEAD, the same defect wave251 and wave256 recorded; builder-tip equivalence (no builder commit in clone) |
| E6 | Landed squash commit `758ab552` | 2026-12-13T04:27:16Z; parent `e4108885` (git41 squash); 1 file +186/-0; blob `e4775926` == HEAD; ancestor of HEAD, of `origin/main` and of local `main` (all `aa0879d1` this freeze); `git log --all -- <path>` = squash only | M | The content the landed line carries; unchanged since landing | The hub READY/LANDED notes' text; the builder commit that produced it |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T04:30:49Z | B | Flip instant; READY->LANDED 1169 s (B->B), split 956 s to the git squash + 213 s squash->hub (derived B+M) | READY->LANDED to the second on git clocks alone (both endpoints are hub clocks) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213035702cce378` = exactly 1 commit (the squash); no FIX in brief chain; builder commit count NIC (not in clone) | M + B | Bounded negative at squash level: one landed commit, brief names no FIX note after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here |
| E9 | Sweep position (25 allocated rows) | commit order: 23rd — git27 squash `c4d3a91` 04:25:33Z first, git21 `758ab552` 04:27:16Z (+103 s), git39 squash `d113644` 04:27:23Z last allocated; span 110 s. Hub order: git27 done 04:29:42Z first, git21 done 04:30:49Z (23rd, +67 s), git39 done 04:30:55Z last; span 73 s. The two sequences are identical row-for-row | M + B | One lander pass landed the 25 allocated rows: order preserved commit->hub exactly, flips compressed relative to commits; this row 23rd in both | Any per-row speed ranking — within-pass offsets are pass order, not builder speed |
| E10 | Zero-open probes + refill | probes 04:42:03Z + 04:44:14Z OPEN=0; this row filed 04:47:27Z | B + D | Seat zeroed; probes at +674 s / +805 s after the flip; refill filed +998 s after the flip, 193 s after probe 2 | Leader intent or other seats' rows (out of scope); hub status of the remainder squashes present in HEAD at 04:40:41Z-04:44:37Z (git43/git30/git23/git28/git48/git34/git25/git24/git26/git37) — git-measured commits, hub flips NIC here |
| E11 | Payload self-reference | The landed file is the wave256 study: it audits subject `t_26121302362995f3c4`, records its own CHECK freeze 2026-12-13T04:05:21Z and READY line `:182` (`studies/git21-wave256-landing-1212.md:149,182`); its freeze HEAD `1d13db1c` (`:182`) is the READY sha its own line names | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing | Whether the wave256 lessons were acted on (out of this row's chain; scored in lessons) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 03:57:02Z -> 04:11:20Z | **858** |
| SEEN+READY -> landed squash | 04:11:20Z -> 04:27:16Z | **956** |
| SEEN+READY -> LANDED (READY->LANDED) | 04:11:20Z -> 04:30:49Z | **1169** |
| landed squash -> hub LANDED | 04:27:16Z -> 04:30:49Z | **213** |
| filed -> landed squash | 03:57:02Z -> 04:27:16Z | **1814** |
| filed -> LANDED (total) | 03:57:02Z -> 04:30:49Z | **2027** |
| sweep: first allocated commit -> this commit | 04:25:33Z -> 04:27:16Z | **103** |
| sweep: this commit -> last allocated commit | 04:27:16Z -> 04:27:23Z | **7** |
| sweep: first allocated done -> this done | 04:29:42Z -> 04:30:49Z | **67** |
| sweep: this done -> last allocated done | 04:30:49Z -> 04:30:55Z | **6** |
| LANDED -> probe 1 / probe 2 | 04:30:49Z -> 04:42:03Z / 04:44:14Z | **674 / 805** |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:27Z | **193** |
| LANDED -> this row filed | 04:30:49Z -> 04:47:27Z | **998** |

READY->squash is 956 / 1169 = 81.8% of READY->LANDED; squash->hub is 213 / 1169 = 18.2%. The predecessor cycles split the same way at their commits: wave251's subject 856 / 1045 = 82% and 189 / 1045 = 18%, wave256's subject 1751 / 2147 = 82% and 396 / 2147 = 18% (`studies/git21-wave256-landing-1212.md:85`). Three cycles, same split, while READY->LANDED itself swings 1045 s -> 2147 s -> 1169 s, so the queue leg, not the flip leg, absorbs the variance.

## Findings

1. **PASS-EQUIV holds two ways this cycle: squash == HEAD blob for `studies/git21-wave256-landing-1212.md`** (`e47759260c19ee024fa98a445b872f548a660397` both sides) and the squash is an ancestor of HEAD, `origin/main` and local `main` (all `aa0879d1` this freeze — no stale-local-main trap this cycle, unlike wave256). No later commit touches that file. The builder side is NIC: no builder commit and no origin READY ref survive in this clone, where wave256's cycle recovered its tip from the origin ref (E5, E6, E8).

2. **The landed change is the wave256 study itself, one new file +186/-0.** Diff touches only `studies/git21-wave256-landing-1212.md`; no code, no rule text. Its content audits subject `t_26121302362995f3c4` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a measured 1169 s, and its split is the finding for the third cycle.** SEEN+READY 04:11:20Z (B) -> landed squash 04:27:16Z (M) is 956 s of queue/land wait; squash -> hub flip 04:30:49Z (B) is 213 s. The split (81.8% / 18.2%) matches wave251's subject (82/18 at 1045 s) and wave256's subject (82/18 at 2147 s): the proportion is stable while the total swings 2x, so the wait is post-READY queueing in a lander pass, not builder verify time (E4, E7).

4. **The READY sha in the payload still does not name the builder tip — the defect has now recurred three cycles, and this cycle it cost the tip.** The wave256 payload READY line (`:182`) names the branch `@ HEAD at this row's freeze`, and its freeze HEAD `1d13db1c` does not contain the study file (measured fatal this run). Wave256 ranked "READY names the builder-tip sha" 1st and "keep the origin READY ref" 2nd; neither happened — this cycle there is no builder commit and no origin ref in clone, so builder-tip equivalence is NIC where wave256 could prove it three ways (E5, F1).

5. **The lander landed this row 23rd of the 25 allocated rows, in the identical sequence in commit and hub order.** Commits: git27 04:25:33Z first, git21 04:27:16Z (+103 s, 23rd), git39 04:27:23Z last allocated — allocated span 110 s. Hub dones: git27 04:29:42Z first, git21 04:30:49Z (+67 s, 23rd), git39 04:30:55Z last — span 73 s, row-for-row the same sequence. Squash->hub lag is therefore a pass-position artifact (213 s at position 23 of 25), not a per-row speed signal (E9).

6. **First-try is a weaker bounded negative this cycle, and the interior legs stay NIC.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX); but with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here — wave256 could bound it (1 builder commit), this cycle cannot. Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds remain NIC in-clone: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, the same mechanism recorded in wave251 and wave256 (E2, E3, E8).

7. **Zero->refill filing leg is stable for the third cycle; the detection leg is not.** LANDED 04:30:49Z -> probe OPEN=0 at +674 s and +805 s -> this fill25 row filed at +998 s (193 s after probe 2). Wave251 measured flip->probe1 83 s, probe2->filing 189 s, flip->filing 433 s; wave256 measured 135 s / 180 s / 488 s (`studies/git21-wave256-landing-1212.md:101`). Probe2->filing is 189 s -> 180 s -> 193 s across three cycles while flip->probe1 swings 83 s -> 135 s -> 674 s: pooling hides which half moved. HEAD also carries a second squash pass at 04:40:41Z-04:44:37Z (the remainder rows git43/git30/git23/git28/git48/git34/git25/git24/git26/git37) whose hub flips are NIC in this clone — the slow detection leg overlaps that pass, stated as coincidence of clocks, not cause (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — READY must name the builder-tip sha, not "@ HEAD at freeze".** The defect recurred a third time verbatim: the wave256 payload's READY line names freeze HEAD `1d13db1c` (no file in it), and this cycle no builder commit or origin ref survives in clone, so the tip is NIC where wave256 proved it three ways. Wave251 asked, wave256 ranked it 1st; the allocation still quotes no READY sha. Fix at the source: the READY note (not payload text written before the commit exists) carries the tip sha, and allocation lines quote it. One field; closes the only leg that went NIC this cycle (E5, F4). | 5 | 5 | 5 | 5 | 2 | **22** |
| 2 | **Price sweep position before comparing seats.** 25 allocated rows landed in one pass (commits span 110 s, flips 73 s, identical row-for-row sequence; git21 23rd in both, +103 s / +67 s offsets). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves manufacture fake speed rankings from pass order — now proven across three cycles (E9). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Keep the origin READY ref until the audit cycle finishes.** This cycle's builder tip was NIC precisely because no `refs/remotes/origin/burst/t_261213035702cce378` survives in clone; wave256's cycle proved its tip only through that ref. Deleting READY branch refs at landing destroys the audit trail for exactly one cycle — the cycle that audits the landing (E5, E8). | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Attack the READY->squash queue, not the flip.** Three cycles now split ~82/18 (READY->squash vs squash->hub) while READY->LANDED swings 1045 s -> 2147 s -> 1169 s. The wait is post-READY queueing (lander pass cadence at 04:25:33Z-04:27:23Z), so measuring pass start/end times per sweep beats shaving builder verify time (E7, F3). | 4 | 5 | 4 | 4 | 3 | **20** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs.** Three cycles: flip->probe1 83 s -> 135 s -> 674 s, probe2->filing 189 s -> 180 s -> 193 s, flip->filing 433 s -> 488 s -> 998 s. The filing leg is stable while detection swings 8x — pooling hides which half moved (E10). | 3 | 5 | 5 | 4 | 3 | **20** |

**Winner: lesson 1 first — READY names the builder-tip sha.** It is the one lesson the data shows recurring unchanged for the third cycle, it now costs a whole evidence leg (builder tip NIC), and it costs one field in the READY note. Lessons 2 and 3 tie on points; lesson 1 wins the tie on **G**, lesson 2 beats lesson 3 on the same tiebreak.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief allocation: git21 subject `t_261213035702cce378` done 04:30:49Z (SEEN+READY 04:11:20Z) [fill22b]; sweep dones 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0; scoped landed >=1229 (cycle259) | 2026-12-13 | data (0d) | E4, E7, E9, E10 |
| S2 | Landing squash `758ab552492547aa11aa739defd6ec8be9e0f927` (author/committer stamps, parent `e4108885`, diff, blob id, `merge-base --is-ancestor` vs HEAD and both mains this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave256-landing-1212.md` (freeze/READY line `:182`, CHECK freeze `:149`) | 2026-12-13 | tool (0d) | E5, E11, F2, F4 |
| S4 | Sweep neighbours in the same pass: first allocated `c4d3a91` (git27, first commit 04:25:33Z), last allocated `d113644` (git39, last commit 04:27:23Z); second-pass remainder squashes 04:40:41Z-04:44:37Z in HEAD | 2026-12-13 | tool/git (0d) | E9, E10 |
| S5 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git11-wave256-landing-1212.md` — peer wave256 method in this tree (freeze-times split, provenance tiers; last commit 2026-12-12) | 2026-12-12 | tool (1d) | Method template |
| S10 | `datetime` stdlib — leg decomposition, sweep-offset and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave259-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213035702cce378 --oneline` (1 line: the squash); `git rev-parse 758ab552:studies/git21-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave256-landing-1212.md`; `git merge-base --is-ancestor 758ab552 HEAD`, `--is-ancestor 758ab552 origin/main` and `--is-ancestor 758ab552 main` (exit 0); `git rev-parse 1d13db1cf8d2bb3e50d01ff4877ab7eac604b889:studies/git21-wave256-landing-1212.md` -> fatal (path not in that commit)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:04:24Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave259-landing-1212.md
32
# >= 5 dated sources verified (count on checker-run file state, before this block)

$ python3 tools/study_freshness_check.py studies/git21-wave259-landing-1212.md
studies/git21-wave259-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213035702cce378 --oneline
758ab55 SL-GOAL study git21-wave256-landing-1212 [fill22b] (burst agent git21, row t_261213035702cce378)
# exactly one commit in clone -> builder tip NIC this cycle (E5, E8)

$ git rev-parse 758ab552492547aa11aa739defd6ec8be9e0f927:studies/git21-wave256-landing-1212.md ; git rev-parse HEAD:studies/git21-wave256-landing-1212.md
e47759260c19ee024fa98a445b872f548a660397
e47759260c19ee024fa98a445b872f548a660397
# PASS-EQUIV squash==HEAD (F1); merge-base --is-ancestor HEAD, origin/main and main all exit 0

$ git rev-parse 1d13db1cf8d2bb3e50d01ff4877ab7eac604b889:studies/git21-wave256-landing-1212.md
fatal: path 'studies/git21-wave256-landing-1212.md' exists on disk, but not in '1d13db1cf8d2bb3e50d01ff4877ab7eac604b889'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 82.27s (0:01:22)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213044727869065` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git21-wave259-landing-1212.md`). Subject landed squash `758ab552492547aa11aa739defd6ec8be9e0f927` (git-measured, ancestor of HEAD and of both mains, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave259-landing-1212.md (new — this file only)
