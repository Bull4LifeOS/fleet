# git49 wave279 landing 1213: audited row t_2612130655032f729f done 08:59:00Z — fill19c replacement study for seat zeroed by the 08:58-08:59Z landing wave

Study date: 2026-12-13

Slug: `git49-wave279-landing-1213` · Seat: git49 · Allocation row (this study): `t_261213091448791b1e` (SL-GOAL study git49-wave279-landing-1213 [fill19c], cycle279 replacement; filed 2026-12-13T09:14:48Z by row-id decode) · Subject row: `t_2612130655032f729f` (SL-GOAL study git49-wave268-landing-1212 [fill15b], cycle268 replacement; the row that wrote `studies/git49-wave268-landing-1212.md`; hub done 2026-12-13T08:59:00Z per this row's brief) · Landed commit in clone: `3532f35feeaa3834acede619ed17a4878c257272` (git-measured this run; ancestor of HEAD at this freeze; committer 2026-12-13T03:56:08-05:00 = 2026-12-13T08:56:08Z; parent `e96cb1c`)

FILES: studies/git49-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git49-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git49-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The nineteen `*wave279*` siblings of the other cycle are different slugs; none is `git49-wave279-landing-1213`. The pre-existing harness `opencode.json` modification was present before this row's first edit (`git status --porcelain` -> ` M opencode.json`); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git4-wave269-landing-1213.md:22` and `studies/git21-wave269-landing-1213.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git49-wave279-landing-1213.md` auditing seat git49's just-landed row `t_2612130655032f729f` (done 08:59:00Z, zeroing the seat with eighteen others; leader probe 09:12Z OPEN=0, open total 34): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, sweep-position pricing, scored ranked lessons and CHECK conventions come from the same-seat predecessors `studies/git49-wave268-landing-1212.md` (2026-12-13, fill15b) and `studies/git4-wave269-landing-1213.md` (2026-12-13, fill19b). What is new measured this cycle: (1) the subject row is itself a study row (fill15b) whose payload `studies/git49-wave268-landing-1212.md` is byte-stable on HEAD (blob `d187a644` == landed blob), so PASS-EQUIV holds here — unlike the renewal-churn case in `studies/git4-wave269-landing-1213.md` F1; (2) no READY second or READY sha is relayed for this row in the wave279 brief, so READY->LANDED is a bracket, not a point, and the burst-recovery instant (08:48Z, 18 READY converted) is not asserted as this row's READY; (3) the landed commit `3532f35` (08:56:08Z) sits 12th of 25 in a 58 s commit sweep whose hub flips span 08:58-08:59Z, so the 172 s commit->flip is a flush offset, not a drain; (4) first-try is a bounded positive at row level (exactly one commit on main names the row id; brief relays no FIX for git49), but builder-tip equivalence is NIC because no READY sha resolves in this clone.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer 2026-12-13T04:12:26-05:00 = 2026-12-13T09:12:26Z; wall freeze by `date -u` see §CHECK output). Git (tier M): landed commit `3532f35` (author == committer B4L Fleet, 2026-12-13T03:56:08-05:00 = 2026-12-13T08:56:08Z; parent `e96cb1c` at 08:56:05Z; 1 file +423/-0; blob `d187a644ac8e8d722c9ebeeb23cb2485fb34a492` for `studies/git49-wave268-landing-1212.md`; blob == HEAD blob; ancestor of HEAD; `git log --all --grep=t_2612130655032f729f` = exactly 1 commit; no `refs/*burst*t_2612130655032f729f*` ref in this clone). Brief relays (tier B): subject hub done 08:59:00Z; leader probe 09:12Z OPEN=0, open total 34; burst fully recovered (18 READY converted at 08:48Z, incl. git8 SL-PLAN `54f24ad9d233`); lander swept 25 at 08:58-08:59Z; other open rows (10 BURST 404 remain, claimed). Subject row filed 06:55:03Z (tier D, row-id decode `t_2612130655032f729f`). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row in the wave279 brief, so those legs are NIC (ordering only). Intervals derived with stdlib `datetime`.

- **PLAN:** (1) stand-down check (above); (2) replay the landed commit (resolve, parent, diff, blob equality landed/HEAD, single-commit negative for FIX, origin-ref and READY-sha negatives); (3) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) price sweep position (25 commits, 58 s span, subject 12th) and probe->refill; (5) run the pin-equivalent checks (blob equality, ancestor); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git49's subject row `t_2612130655032f729f` — the SL-GOAL fill15b row whose deliverable was the wave268 landing study `studies/git49-wave268-landing-1212.md` (auditing t_2612130614307091a1) — was flipped done on the hub at 2026-12-13T08:59:00Z, one of twenty-five seats zeroed by the 08:58-08:59Z landing wave (leader probe 09:12Z OPEN=0, open total 34). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket **[172, 7437] s**, not a point, because this wave relays no SEEN/READY second or sha for git49 — only the filing instant (06:55:03Z, D) and the hub flip (08:59:00Z, B) bound it, with the landed commit (08:56:08Z, M) splitting the upper half into commit->flip 172 s and the lower half into filed->commit 7265 s. The landed commit (`3532f35`) carries the bytes and is an ancestor of HEAD, and its blob `d187a644` is byte-equal to HEAD's blob for the same path, so PASS-EQUIV holds here (no renewal churn). First-try is a bounded positive at row level on main: exactly one commit names the row id, the brief chain names no FIX. The row landed 12th of 25 in a 58 s commit sweep whose hub flips span 08:58-08:59Z, so the 172 s commit->flip is a flush offset, not a drain. The 10 BURST 404 that remain (claimed) and the 18 READY converted at 08:48Z are cohort context, not this row's own legs.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:55:03Z (D, row-id decode `t_2612130655032f729f`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); the landed commit `3532f35` (08:56:08Z) is the upper bound for READY
- Burst recovery (cohort): 18 READY converted at 2026-12-13T08:48Z (B); 10 BURST 404 remain (claimed) — cohort context, not this row's leg
- Landed commit `3532f35`: 2026-12-13T08:56:08Z (M, committer 2026-12-13T03:56:08-05:00, parent `e96cb1c` at 08:56:05Z)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:59:00Z (B)
- Leader zero-open probe: 2026-12-13T09:12Z (B, minute precision only), OPEN=0, open total 34
- This study row filed: 2026-12-13T09:14:48Z (D, row-id decode `t_261213091448791b1e`)
- Sweep (25 commits): first `b8fc58b9` (git13) 08:55:41Z -> ... -> last `6ff0f1cc` (git28) 08:56:39Z; subject `3532f35` (git49) 08:56:08Z is 12th of 25, +27 s from first (M)
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer 2026-12-13T09:12:26Z); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:55:03Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git49 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` drops event `at` (`burst/supervisor.py:102-106`) |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | This row's pytest tail text or duration (hub note seconds are dropped in-tree) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `3532f35` (08:56:08Z) is the upper bound for READY; no `refs/*burst*t_2612130655032f729f*` ref survives in this clone | That any quoted READY second would resolve here; builder-tip equivalence stays NIC |
| E6 | Landed commit = pushed tip | `3532f35feeaa3834acede619ed17a4878c257272`, committer 2026-12-13T08:56:08Z, parent `e96cb1c` (08:56:05Z), 1 file +423/-0, blob `d187a644` for `studies/git49-wave268-landing-1212.md`, ancestor of HEAD | M | The content the sweep carried; position input for E9; PASS-EQUIV holds (blob == HEAD blob) | The hub READY/LANDED notes' text; no claim that the payload is current beyond this commit |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T08:59:00Z | B | Flip instant; filed->done 7437 s (D); commit->flip 172 s (D) | The sha the LANDED note quotes (none relayed; the only in-clone carrier is `3532f35`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_2612130655032f729f` = exactly 1 commit (`3532f35` on main/HEAD); brief relays no FIX for git49 | M + B | Bounded positive at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the landed diff is a 423-line study (no code) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; no `burst/t_2612130655032f729f` ref survives |
| E9 | Sweep neighbours in the same pass | `e96cb1c` (git43) 08:56:05Z -> `3532f35` (git49) 08:56:08Z -> `7c4235b` (git47) 08:56:11Z -> ... -> `6ff0f1c` (git28) 08:56:39Z; hub flips 08:58-08:59Z (B) | M + B | One lander pass landed 25 rows in a consecutive parent chain: commits span 58 s, this row 12th in commit order, +27 s from first; hub flips span ~60 s | The hub flip order for the other twenty-four (only this row's done second is in scope here); any per-seat speed |
| E10 | Burst recovery (cohort) | 18 READY converted at 08:48Z (B, incl. git8 SL-PLAN `54f24ad9d233`); 10 BURST 404 remain (claimed) | B | Cohort context for the wave: the seat-zeroing wave landed 25 at 08:58-08:59Z after an earlier 08:48Z conversion of 18 READY rows | Which of the 18 converted rows (if any) is this row; the 10 remaining BURST 404 are not this row's leg |
| E11 | Wave240 rule-1 adoption check | This allocation quotes no claim/mirror/SEEN/READY second and no LANDED sha for git49 | B + A | Partial adoption: landed commit, blob and done second are carried; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E12 | Refill leg (this study row) | Subject flip 08:59:00Z (B) -> probe 09:12Z (B, +~780-840 s) -> this study row filed 09:14:48Z (D) | B + D | The seat sat idle ~13-14 min after flip while the probe already read OPEN=0; refill filing is the queue-recovery leg, independent of the subject row's life | The trigger instant inside the probe->file interval; the probe second is minute-precision only |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:55:03Z -> 08:56:08Z | **7265** |
| landed commit -> hub LANDED | 08:56:08Z -> 08:59:00Z | **172** |
| filed -> LANDED (total) | 06:55:03Z -> 08:59:00Z | **7437** (7265 + 172, identity closes) |
| READY -> LANDED (bracket) | (06:55:03Z, 08:56:08Z] -> 08:59:00Z | **[172, 7437]** |
| READY -> landed commit (bracket) | (06:55:03Z, 08:56:08Z] -> 08:56:08Z | **[0, 7265]** |
| sweep: first commit -> subject commit | 08:55:41Z -> 08:56:08Z | **27** |
| sweep: subject commit -> last commit | 08:56:08Z -> 08:56:39Z | **31** |
| sweep: commit span (all 25) | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> probe (minute) | 08:59:00Z -> 09:12Z | **~780-840** |
| probe (minute) -> this row filed | 09:12Z -> 09:14:48Z | **168-228** |
| LANDED -> this row filed | 08:59:00Z -> 09:14:48Z | **948** |

filed->commit is 7265 / 7437 = 97.7% of filed->LANDED; commit->flip is 172 / 7437 = 2.3%. READY is unquoted, so the 7437 s cannot be split into claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves above, never pooled into one "READY-to-LANDED wait". The burst recovery at 08:48Z (18 READY converted) is cohort context and is not asserted as this row's READY instant.

## Findings

1. **PASS-EQUIV holds here, unlike the renewal-churn case in the same wave family.** `3532f35` blob `d187a644` == HEAD blob `d187a644` for `studies/git49-wave268-landing-1212.md`. The row's bytes are still what HEAD carries, because no later row re-renewed this study. This is the contrast with `studies/git4-wave269-landing-1213.md` F1, where `70d007e9` was re-renewed to `00813ea1` 902 s later. A study that asserts "landed blob == HEAD blob" must name which renewal/landing it is auditing; here the answer is yes, and it stays yes until a later row touches the file (E6).

2. **READY->LANDED is a bracket here [172, 7437] s, not a point — and no wave's point may be borrowed.** This wave relays no SEEN/READY second for git49; the wave269 fill19b allocation relayed one for some seats (06:17:30Z there) and got a point. Quoting one form for both waves, or borrowing another seat's READY, would invent a number. The grade travels with the allocation line, not with the wave (E5, E7). The 7437 s total is 97.7% pre-commit (7265 s) and 2.3% flush (172 s); inside the 7265 s sit claim, mirror recovery, build and pytest, none separable in-clone because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY second (E11).

3. **First-try is a bounded positive at row level on main.** Exactly one commit on main/HEAD names `t_2612130655032f729f`; the brief chain names no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit would be invisible here (E8). The landed diff is a 423-line study (no code), so there is no code to be wrong in the lander's grounds G1-G5; the study row's risk surface is the study file's own correctness, not FILES hygiene.

4. **The lander landed this row 12th in a 25-commit sweep that spans 58 s of git time.** Parent chain `e96cb1c` (git43, 08:56:05Z) -> `3532f35` (git49, 08:56:08Z) -> `7c4235b` (git47, 08:56:11Z) -> ... -> `6ff0f1c` (git28, 08:56:39Z); commits span 58 s, subject +27 s from first, +31 s before last. Hub flips span ~60 s (08:58-08:59Z). In a sweep, second-level lag differences measure pass position, not builder or lander speed (E9). The 172 s commit->flip is a flush offset shared by every seat in the pass, not a drain.

5. **The cohort context matters but is not this row's leg.** 18 READY rows converted at 08:48Z (incl. git8 SL-PLAN `54f24ad9d233`) and 10 BURST 404 remain (claimed). Which of the 18 (if any) is this row is not relayed; the 10 remaining BURST 404 are other rows' legs. Pooling the cohort's numbers into this row's READY->LANDED would invent a number (E10). The honest statement is that this row's READY instant is unquoted and its bracket is [172, 7437] s.

6. **Zero->refill measured again, and the probe precision degraded.** Flip 08:59:00Z -> probe at 09:12Z (minute precision only, B) -> this fill19c row filed at 09:14:48Z. The probe->filing leg is 168-228 s (168 s if the probe sat at :00, 228 s if at :59); the LANDED->filed leg is 948 s. Earlier waves quoted probe seconds to the second (07:14:20Z etc.); this wave quotes minute precision, so the probe->refill metric is a bracket, not a point. A growing or unmeasurable probe->filing leg is a queue alarm even when landings look instant (E12).

7. **Wave240 rule 1 is still partial on this seat.** This allocation quotes no claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second and no LANDED sha for git49 (E11). The landed commit, blob and done second are carried; the interior legs are not. 97.7% of row life is pre-commit and unstamped (F2). Without those seconds the 7265 s filed->commit leg cannot be split among claim, mirror recovery, build and pytest.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed; wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in wave279 brief** |
| `3532f35feeaa3834acede619ed17a4878c257272` (landed commit, E6) | YES | YES (`studies/git49-wave268-landing-1212.md`) | YES (subject `t_2612130655032f729f`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone unless relayed; here none is relayed, so a reader can verify what landed (`3532f35`) but never what was READY — from git alone in this clone. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an absent object. Unlike the renewal-churn case (`studies/git4-wave269-landing-1213.md` F1), the landed blob is byte-equal to HEAD's, so PASS-EQUIV against HEAD holds for this row.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — stop asserting PASS-EQUIV against HEAD for any row whose payload is a study that a later row may touch; assert against the row's own landed commit and name the generation.** This row's blob `d187a644` equals HEAD's (F1), so HEAD-equality passes today, but the same check failed for `studies/git4-wave269-landing-1213.md` (blob `70d007e9` != HEAD `00813ea1`) because a later row re-renewed it. The check is only meaningful when it names the landed commit it compares to; HEAD is a moving target, not a reference. Cost: one `git rev-parse <sha>:<path>` per row, zero code. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the claim/mirror/SEEN/READY-sha/LANDED-sha legs for git49 (E11); wave269 fill19b adopted only the READY leg for some seats. 97.7% of row life is pre-commit (F2); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 7265 s vs 172 s (F2); on the wave269 subject 1473 s vs 141 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point or a borrowed point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** 25 commits span 58 s, subject 12th, +27 s from first (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise; the 172 s commit->flip is a flush shared by the whole pass. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Quote probe seconds to the second in every allocation, or report the probe->refill leg as a bracket.** This wave quotes minute precision only (09:12Z), so the probe->refill leg is 168-228 s (F6) instead of a point. A metric that cannot be computed is not a metric; either quote the second or label the bracket. Zero code, available on the next brief. | 3 | 4 | 5 | 5 | 4 | **21** |
| 6 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at 09:12Z (minute precision), refill filed 09:14:48Z (E12); the LANDED->filed leg is 948 s. That leg measures seat recovery independently of lander speed; a growing or unmeasurable probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — stop asserting PASS-EQUIV against HEAD without naming the landed commit.** The check is already runnable (`git rev-parse <sha>:<path>`), costs nothing, and would have caught the renewal-churn case in `studies/git4-wave269-landing-1213.md` before it was written as a finding. Lesson 2 is the zero-code half and should ship with the next brief regardless. Lesson 5 (probe precision) is new this wave: a metric quoted to minute precision is a bracket, and the brief's own allocation is where the second must come from.

## Risks

- The done second, probe minute and open total are brief-relayed (B-tier). If the relay names a different row's second, the 7437 s total and the probe offsets inherit that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (7265 s, 7437 s, 948 s) inherits that grade.
- No READY sha is relayed; no universal claim is made that any quoted READY second would resolve here. No `burst/t_2612130655032f729f` ref survives in this clone.
- The 7265 s filed->commit leg bundles claim, mirror recovery, build and pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded positive; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from a probe at minute precision); no absolute board count is claimed. Scoped landed >= 1364 (cycle269) is brief-tier and is cited, not measured.
- The probe second is minute-precision only, so the probe->refill leg is a bracket (168-228 s), not a point (F6).
- PASS-EQUIV against HEAD holds for this row today (F1), but HEAD is a moving target; the check must name the landed commit.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git49 subject `t_2612130655032f729f` done 08:59:00Z; probe 09:12Z OPEN=0, open total 34; burst fully recovered (18 READY converted at 08:48Z, incl. git8 SL-PLAN `54f24ad9d233`); lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed); other open rows | 2026-12-13 | data (0d) | E7, E9, E10, E12, F5, F6 |
| S2 | Landed commit `3532f35feeaa3834acede619ed17a4878c257272` and sweep neighbours `e96cb1c` (git43), `7c4235b` (git47), `6ff0f1c` (git28); `git show`/`cat-file`/blob replay this run at HEAD `3ab064f` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F4 |
| S3 | Subject payload `studies/git49-wave268-landing-1212.md` (landed blob `d187a644`, HEAD blob `d187a644`) — the landed fill15b study, byte-stable on HEAD | 2026-12-13 | tool (0d) | E6, E11, F1 |
| S4 | Sibling `studies/git4-wave269-landing-1213.md` — same wave family, renewal-churn contrast (blob `70d007e9` != HEAD `00813ea1`), READY-point vs bracket discipline, sweep-position pricing | 2026-12-13 | tool (0d) | F1, F2, lesson 1-4 |
| S5 | Sibling `studies/git21-wave269-landing-1213.md` — same wave family, READY-sha defect, bounded READY->LANDED, sweep pricing | 2026-12-13 | tool (0d) | F2, F4, lesson 3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12/2026-12-13 | 2026-12-12 / 2026-12-13 | tool (0-1d) | E2-E5 tiering, F2, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/audit/test_memory_playbook_c13.py`-style pin tests and `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per the brief.

## FILES

studies/git49-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave279-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_2612130655032f729f` (1 line: landed only, E8); `git merge-base --is-ancestor 3532f35 HEAD` (rc 0); `git rev-parse 3532f35:studies/git49-wave268-landing-1212.md` (blob `d187a644`); `git rev-parse HEAD:studies/git49-wave268-landing-1212.md` (blob `d187a644`, PASS-EQUIV holds)

## CHECK output (measured, not claimed; freeze `date -u` see below, checker sub-agent run)

```
$ date -u
2026-12-13T09:27:07Z

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave279-landing-1213.md
31

$ python3 tools/study_freshness_check.py studies/git49-wave279-landing-1213.md
studies/git49-wave279-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes

$ git log --all --oneline --grep=t_2612130655032f729f
3532f35 SL-GOAL study git49-wave268-landing-1212 [fill15b] (burst agent git49, row t_2612130655032f729f)

$ git merge-base --is-ancestor 3532f35 HEAD ; echo exit=$?
exit=0

$ git rev-parse 3532f35:studies/git49-wave268-landing-1212.md
d187a644ac8e8d722c9ebeeb23cb2485fb34a492

$ git rev-parse HEAD:studies/git49-wave268-landing-1212.md
d187a644ac8e8d722c9ebeeb23cb2485fb34a492

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 6 warnings in 102.16s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091448791b1e` @ HEAD at this row's freeze. Subject landed sha `3532f35feeaa3834acede619ed17a4878c257272` (git-measured, ancestor of HEAD and of origin/main, blob `d187a644`, PASS-EQUIV holds). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git49-wave279-landing-1213.md (new — this file only)
