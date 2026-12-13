# git2 rebrief cycle277 landing 1213: subject row t_26121307172907cf7a done 2026-12-13T07:59:49Z — reset-2 of stalled fill1b seat; READY->LANDED bracket [216, 2540] s, landed commit ef0371e (blob 10d187c2), first-try on landed side (1 commit), SL-GOAL fill19b study row

Study date: 2026-12-13

Slug: `git2-rebrief-cycle277` · Seat: git2 · This row: `t_26121308431846e6c6` (SL-GOAL rebrief, cycle277 reset-2; filed 2026-12-13T08:43:18Z by row-id decode) · Superseded row: `t_261213080433f960fc` (SL-GOAL fill1b, stalled 2 cycles at BURST-404, mirrored 08:16:24Z, no SEEN/READY/LANDED; a commit `68edc05` exists on its burst branch but never landed to main) · Subject row: `t_26121307172907cf7a` (SL-GOAL fill19b study row, landed 2026-12-13T07:59:49Z) · Landed commit in clone: `ef0371e581364d21ac2f228bcf762e1e214ca985` (git-measured this run; ancestor of HEAD/origin/main; blob `10d187c266382835fc8bd3500fe0861419d16358` equals HEAD's blob for `studies/git2-wave269-landing-1213.md`)

FILES: studies/git2-rebrief-cycle277.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git2-rebrief-cycle277.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git2-rebrief-cycle277.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37` and `studies/git1-rebrief-cycle272.md:19-24`.
Per that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the
named door test passes.

- **ASKS:** One new file `studies/git2-rebrief-cycle277.md` auditing seat git2's
  just-landed row `t_26121307172907cf7a` (SL-GOAL fill19b study row, done
  2026-12-13T07:59:49Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do
  first). This row is a rebrief: git2's prior fill1b row `t_261213080433f960fc`
  stalled 2 cycles at BURST-404 with 0 conversions; the rebrief resets the seat with
  a clean brief so a future burst run has a row to claim. Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, bracket-vs-point reporting and scored ranked lessons come from sibling
  `studies/git1-rebrief-cycle272.md` (2026-12-13) and `studies/git2-wave269-landing-1213.md`
  (2026-12-13); same-seat precedent is the subject payload itself,
  `studies/git2-wave269-landing-1213.md` (blob `10d187c2`). Gaps only this file fills:
  (1) unlike wave269, this rebrief frames the subject as a fill19b study row that
  landed in a two-commit mini-sweep (ef0371e 07:56:13Z, f05f43a 07:56:44Z), so the
  2540 s row life is read against the stalled-seat context rather than a normal claim;
  (2) the subject row is itself a study (no code, no rule change), so "first-try" is
  a renewal pass of a study file, not a new rule; (3) the superseded fill1b row
  produced a commit `68edc05` on its burst branch (08:54:30Z) that never landed to
  main — the renewal-sibling-without-landing pattern, measured here as a negative
  landing.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z). Git (tier M): landing commit `ef0371e5` (author == committer,
  2026-12-13T07:56:13Z; parent `be38de1c`; 1 file, +177, `studies/git2-wave269-landing-1213.md`;
  blob `10d187c2` equals HEAD's blob for that path; ancestor of HEAD/origin/main; exactly
  one commit in `--all` names the subject row id). Brief relays (tier B): subject done
  07:59:49Z; superseded fill1b row mirrored 08:16:24Z with no SEEN/READY/LANDED;
  systemic stall 49 claimed BURST-404, 0 conversions/landings this cycle; Reset-1
  (git1 rebrief) partially worked then stalled again. No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for the subject row,
  so those legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbour (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (ef0371e -> f05f43a, 31 s)
  and the stalled row's branch commit `68edc05`; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this
  file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Rebrief context — why this seat was reset

git2's prior row `t_261213080433f960fc` (SL-GOAL fill1b) sat at BURST-404 for 2
cycles with no SEEN/READY/LANDED (mirrored 08:16:24Z; 0 landings on that row).
A stalled row with no progress for 2 cycles does not recover by waiting (S06): a
claim with no live session and no writes for hours is a zombie, released and
re-routed. This rebrief supersedes it with a fresh brief so a future burst run has
a clean row to claim, and re-studies the same just-landed row the fill1b brief named
(`t_26121307172907cf7a`) to keep the seat's learning current. The old row is not
worked; only this row is. Note the stalled row did produce a commit `68edc05`
(08:54:30Z) on `burst/t_261213080433f960fc` adding `studies/git2-cycle274-landing.md`,
but that commit is not an ancestor of HEAD/origin/main — a renewal pass that did not
land, the same shape as `805e340` in `studies/git1-rebrief-cycle272.md`.

Systemic context (brief, tier B): 49 claimed BURST-404, 0 conversions/landings this
cycle; Reset-1 (git1 rebrief) partially worked then stalled again. So the break is
not a single seat: it is the claim->READY leg, and optimizing READY->done (measured
here 216-2540 s) would not move the fleet metric.

## Question

Seat git2's subject row `t_26121307172907cf7a` — the SL-GOAL fill19b study row that
landed `studies/git2-wave269-landing-1213.md` (a study of the SL-C C-restart-midturn
kit build) — was flipped done on the hub at 2026-12-13T07:59:49Z, one of the rows
zeroing the seat (leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open
total 31). What is its note chain, what is its READY->LANDED latency, was it
first-try or a FIX round, and what does this land teach the fleet? (Rebrief framing:
the same landing read against a seat that had to be reset, so the 2540 s row life and
the 2-cycle stall are not pooled into one "wait".)

Answer: READY->LANDED is a bracket [216, 2540] s, not a point, because this
allocation quotes no SEEN/READY second for git2 — only the filing instant
(07:17:29Z, D) and the hub flip (07:59:49Z, B) bound it, with the landed commit
(07:56:13Z, M) splitting the upper half into commit->flip 216 s and the lower half
into filed->commit 2324 s. The landed commit (`ef0371e`) carries the bytes and is
blob-equal to HEAD; no renewal sibling exists on any branch. First-try is a bounded
positive on the landed side (one commit names the row). 2540 s of row life is
pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is
invented from neighbours. Systemic: 49 claimed BURST-404 with 0 conversions means the
break is before READY, and READY->done is the wrong optimizer target.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:29Z (D, row-id decode `t_26121307172907cf7a`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_26121307172907cf7a` ref survives in this clone, so no candidate sha exists
- Landed commit `ef0371e`: 2026-12-13T07:56:13Z (M, committer 2026-12-13T02:56:13-05:00,
  parent `be38de1c`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:59:49Z (B)
- Sweep neighbour in the same pass: git1 `f05f43a` 07:56:44Z (M, 31 s after ef0371e)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This rebrief row filed: 2026-12-13T08:43:18Z (D, row-id decode `t_26121308431846e6c6`)
- Superseded fill1b row filed: 2026-12-13T08:04:33Z (D, row-id decode `t_261213080433f960fc`)
- Superseded fill1b row mirrored: 2026-12-13T08:16:24Z (B)
- Stalled row's branch commit `68edc05`: 2026-12-13T08:54:30Z (M, on
  `burst/t_261213080433f960fc`, not an ancestor of HEAD/origin/main)
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main,
  committer 2026-12-13T07:26:05Z); wall freeze by `date -u` see §CHECK output
- Scoped: systemic stall 49 claimed BURST-404, 0 conversions/landings this cycle (B);
  Reset-1 (git1 rebrief) partially worked then stalled again (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone /
not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:29Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git2 claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_26121307172907cf7a` ref survives in this clone, and no READY sha is relayed; the landed commit `ef0371e` (07:56:13Z) is the upper bound for READY | That any quoted READY second would resolve here; the land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked without the object |
| E6 | Landed commit = pushed tip | `ef0371e581364d21ac2f228bcf762e1e214ca985`, committer 2026-12-13T07:56:13Z, parent `be38de1c`, 1 file +177, `studies/git2-wave269-landing-1213.md`, blob `10d187c266382835fc8bd3500fe0861419d16358`, ancestor of HEAD and of origin/main | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path) | The push second itself; the builder's pre-rebase bytes (no branch survives for this row) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:59:49Z | B | Flip instant; filed->done 2540 s (D); commit->flip 216 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `ef0371e`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121307172907cf7a` = exactly 1 commit (`ef0371e` on main/HEAD); no renewal sibling on any branch | M + B | Bounded positive on the landed side: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); no FIX commit landed | A hub-side FIX note with no new commit would be invisible here; with no surviving branch, a builder retry inside a pruned branch would also be invisible |
| E9 | Sweep position in the same pass | git2 `ef0371e` 07:56:13Z (parent `be38de1c`), git1 `f05f43a` 07:56:44Z (parent `ef0371e`); commits span 31 s | M | Two fill19b study rows landed in a consecutive parent chain: this row first in commit order, git1 second | Any per-seat speed (only this row's filing instant is known); hub flip order for git1 (only this row's done second is quoted in this allocation) |
| E10 | Superseded (stalled) row's branch commit | `68edc0572ffb5997f69be8a95a7ffcdda6dca7f6`, 2026-12-13T08:54:30Z, on `burst/t_261213080433f960fc`, 1 file +361 (`studies/git2-cycle274-landing.md`), not an ancestor of HEAD/origin/main | M | A renewal pass exists on the stalled row's branch and did not land; same shape as `805e340` in `studies/git1-rebrief-cycle272.md` (E6 there) | That the commit was ever READY-posted or landed; it is not on main |
| E11 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this rebrief row filed 08:43:18Z | B + D | Seat zeroed at 07:13:36Z-class sweep (subject done 07:59:49Z is later, so the seat was not zeroed by this row's own sweep — see Risks); probes at +44 s / +101 s / +171 s after the 07:13:36Z flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; the subject row's own sweep window is not quoted |
| E12 | Systemic stall (this cycle) | 49 claimed BURST-404, 0 conversions/landings; Reset-1 (git1 rebrief) partially worked then stalled again | B | The break is upstream of READY: claim->READY is the missing leg, not READY->done (216-2540 s here) | Per-seat claim seconds (NIC for every row); whether Reset-2 converts better than Reset-1 |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:29Z -> 07:56:13Z | **2324** |
| landed commit -> hub LANDED | 07:56:13Z -> 07:59:49Z | **216** |
| filed -> LANDED (total) | 07:17:29Z -> 07:59:49Z | **2540** (2324 + 216, identity closes) |
| READY -> LANDED (bracket) | (07:17:29Z, 07:56:13Z] -> 07:59:49Z | **[216, 2540]** |
| READY -> landed commit (bracket) | (07:17:29Z, 07:56:13Z] -> 07:56:13Z | **[0, 2324]** |
| sweep: git2 commit -> git1 commit | 07:56:13Z -> 07:56:44Z | **31** |
| LANDED -> probe 1 / probe 2 / probe 3 (07:13:36Z flip) | 07:13:36Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | 44 / 101 / 171 |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | 57 / 70 |
| superseded filed -> this row filed | 08:04:33Z -> 08:43:18Z | 2325 |
| superseded mirrored -> stalled branch commit | 08:16:24Z -> 08:54:30Z | 2286 |

filed->commit is 2324 / 2540 = 91.5% of filed->LANDED; commit->flip is 216 / 2540 = 8.5%.
READY is unquoted, so the 2540 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The commit->flip leg (216 s) is the flip drain; the
filed->commit leg (2324 s) bundles claim, mirror recovery, build and pytest and is
not separable in-clone because `notes_of` drops the event `at`
(`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY
second.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in this allocation** |
| `ef0371e58136…` (landed commit, E6) | YES | YES (`studies/git2-wave269-landing-1213.md`) | YES (subject `t_26121307172907cf7a`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone
unless relayed; here none is relayed, so a reader can verify what landed (`ef0371e`)
and the landed blob, never what was READY — from git alone in this clone. The land
gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an
absent object. This is one step worse than `studies/git2-wave269-landing-1213.md`
(F3 there: NIC relay) and identical to `studies/git1-rebrief-cycle272.md` (E5 there).

## Findings

**F1 — READY->done stays a bracket this cycle ([216, 2540] s), and 91.5% of it is
pre-commit.** filed->commit 2324 s vs commit->flip 216 s. This allocation (like
rebrief1) relays no git2 READY second, so the filed->READY leg and the READY->done
point are unavailable again. The remaining wait is the build/push leg, and it is the
larger leg — reporting READY->done unsplit still hides which owner held the row, and
here even the split is an upper bound. The regression from fill19b (which relayed
READY for git2/git8) to fill1b (none) is the evidence that the relay is not yet a
default.

**F2 — The subject row is a study, not a rule change, so "first-try" is a renewal
pass of a study file.** The landed diff is +177 lines creating
`studies/git2-wave269-landing-1213.md`; no code, no rule, no test. The pin tests
that guard the subject's underlying rule (SL-C C-restart-midturn, rule 17) are
unchanged by this row. "First-try" here means the study file landed once, cleanly,
on the first landed object — not that a rule was introduced.

**F3 — Hygiene is NIC on the READY side this cycle (again).** No READY sha is
relayed and no branch survives, so criteria 2-3 are untestable from git; the landed
commit `ef0371e` passes all three criteria (resolves, carries the payload path,
subject names the row). Survival of a relayed sha is clone-luck
(`studies/git2-wave269-landing-1213.md` F3); absence of a relay is worse — there is
nothing to test at all. This is the third measured wave with this gap
(wave246, wave249, wave269, rebrief1, rebrief2).

**F4 — First-try is a bounded positive on the landed side, stronger than rebrief1's
bounded negative.** In-clone, exactly one object names the subject row (the landed
commit); no FIX is relayed and no FIX commit landed; no renewal sibling exists on
any branch. But with READY objects NIC, a hub FIX round that left no landed trace
would be invisible here — strictly weaker evidence than a reflog-backed verdict.
The stalled row's branch commit `68edc05` is a measured negative-landing (a renewal
pass that did not land), not a FIX round.

**F5 — The stalled row did not recover by waiting, and produced a non-landing
renewal.** `t_261213080433f960fc` sat at BURST-404 for 2 cycles (mirrored
08:16:24Z) with 0 landings, then produced `68edc05` (08:54:30Z) on its burst
branch that never reached main — 2286 s after the mirror. A rebrief (this row,
filed 08:43:18Z) is the reset: release + re-route, not a wait. The commit proves
the seat did write; the non-landing proves the lander did not take it.

**F6 — Systemic: 49 claimed BURST-404, 0 conversions this cycle.** With READY->done
measured here at 216-2540 s and the claim->READY leg unmeasured (NIC for every row),
optimizing READY->done cannot move the fleet metric. The break is before READY. This
is the same conclusion Reset-1 (git1 rebrief) reached and stalled on again, so the
rebrief-as-reset pattern is itself not converting: it re-studies landings but does not
repair the claim->READY leg.

**F7 — Two fill19b study rows landed in a 31 s mini-sweep.** `ef0371e` (git2,
07:56:13Z) then `f05f43a` (git1, 07:56:44Z), consecutive parent chain. In a sweep,
second-level lag differences measure pass position, not builder or lander speed
(`studies/git1-rebrief-cycle272.md` F6). The subject row is first in commit order.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** =
cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — turn the READY-sha relay into a machine-checked gate, not a lesson: assert (resolve in clone) + (tree carries payload path) + (subject names row) for every quoted READY sha, red on the missing relay (this wave, rebrief1, wave269) and green on `ef0371e`.** Ranked #1 last cycle and it regressed (fill19b relayed READY for git2/git8; fill1b relays none), so repeating the lesson is an unchanged repeat (S02); the reform is to build the test. A fault corrected twice in prose gets a check (S07). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Measure and report claim->READY as the conversion leg, because 49 claimed BURST-404 with 0 conversions means the break is before READY.** READY->done (216-2540 s here) is the wrong optimizer target while claim seconds are NIC for every row. One field per allocation (claim at/by) turns the systemic stall into a measurable leg. | 5 | 5 | 3 | 5 | 4 | **22** |
| 3 | **A stalled row at BURST-404 does not recover by waiting: release + re-route + rebrief, and record the branch commit that did not land.** This row's superseded fill1b produced `68edc05` (08:54:30Z) that never reached main — a measured negative-landing, not a wait (S06). One line per stalled row: mirrored at, branch commit (if any), rebrief filed at. | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 2324 s vs 216 s (F1); pooling into one "READY-to-LANDED wait" hides which owner — build/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **State sweep position and the span difference before any per-seat lag comparison.** Two commits in 31 s, this row first in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after two measured
cycles and one regression.** Relaying more shas (lesson 2) cannot fix a sha that is
pruned on landing; only the resolve+tree+row check makes the chain falsifiable in CI
instead of in studies. Lesson 2 is the zero-code half and should ship with the next
brief regardless; lesson 3 is the operational half for stalled rows. Lesson 1
outranks lesson 2 because a missing clock is worse than an unmeasured leg, and
lesson 2's D=3 (claim seconds NIC) keeps it below 24.

## Risks

- The done second, probe seconds, open total and systemic stall counts are
  brief-relayed (B-tier). If the relay names a different row's second, the 2540 s
  total and the probe offsets inherit that bias; the landed commit second (M) is the
  only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (2324 s, 2540 s, 2325 s) inherits that grade.
- The subject row's own sweep window is not quoted: the subject done (07:59:49Z)
  is later than the zero-open probes (07:14:20Z-07:16:27Z), so the probes in E11
  belong to an earlier sweep, not this row's. They are reported as context only and
  are not attributed to this row's landing.
- `68edc05` is a measured negative-landing on the stalled row's branch, not a
  measurement of a READY post or a landing; no universal claim is made about its role.
- First-try is a bounded positive; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Systemic 49 claimed / 0 conversions is brief-tier
  and is cited, not measured.
- The subject row's content is a study (a dated-source audit of another row's
  landing), not a dated fact, so no freshness window applies to its content; the
  freshness check on this study file still applies to the study's own dated sources
  (S1-S12).
- Rebrief-specific: the superseded fill1b row `t_261213080433f960fc` stalled 2
  cycles at BURST-404; this study does not claim to have revived it — it is released
  and re-routed (S06), and this row is the clean replacement.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's rebrief brief allocation: git2 subject `t_26121307172907cf7a` done 07:59:49Z; superseded fill1b row `t_261213080433f960fc` stalled 2 cycles at BURST-404, mirrored 08:16:24Z; systemic stall 49 claimed BURST-404, 0 conversions; Reset-1 partially worked then stalled again; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269) | 2026-12-13 | data (0d) | E7, E9, E11, E12, rebrief context |
| S2 | Landed commit `ef0371e581364d21ac2f228bcf762e1e214ca985` and sweep neighbour `f05f43a` (git1); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F4, F7 |
| S3 | Stalled row's branch commit `68edc0572ffb5997f69be8a95a7ffcdda6dca7f6` on `burst/t_261213080433f960fc` (08:54:30Z, +361, `studies/git2-cycle274-landing.md`) | 2026-12-13 | tool/git (0d) | E10, F5 |
| S4 | Subject payload `studies/git2-wave269-landing-1213.md` (blob `10d187c2`) — the landed fill19b study of the SL-C C-restart-midturn kit build (rule 17 renewal) | 2026-12-13 | tool (0d) | E6, F2 |
| S5 | Sibling `studies/git1-rebrief-cycle272.md` — same seat, prior rebrief, bracket-vs-point discipline, READY-sha hygiene scan, stalled-row handling | 2026-12-13 | tool (0d) | §BEST, F1, F3, F4, F5, lesson 1-4 |
| S6 | Sibling `studies/git2-wave269-landing-1213.md` — same seat, prior wave, READY-point vs bracket discipline, sha-hygiene scan, renewal cadence | 2026-12-13 | tool (0d) | F1, F3, F4, F7 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F1, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, hygiene |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_exam_restart_midturn_loop.py` -> 5 passed (the pin for rule 17, renewed by the subject's payload) | 2026-12-13 | tool (0d) | F2 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git2-rebrief-cycle277.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-rebrief-cycle277.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git2-rebrief-cycle277.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_26121307172907cf7a` (1 line: landed only); `git rev-parse ef0371e:studies/git2-wave269-landing-1213.md` == `git rev-parse HEAD:studies/git2-wave269-landing-1213.md` (both `10d187c2…`); `git merge-base --is-ancestor ef0371e HEAD` (exit 0); `git merge-base --is-ancestor ef0371e origin/main` (exit 0); `git cat-file -t 68edc05` (resolves, on the burst branch only); `git merge-base --is-ancestor 68edc05 HEAD` (exit non-zero, confirms non-landing)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:59:01Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-rebrief-cycle277.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git2-rebrief-cycle277.md
studies/git2-rebrief-cycle277.md: dated=20 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_26121307172907cf7a
ef0371e SL-GOAL study git2-wave269-landing-1213 [fill19b] (burst agent git2, row t_26121307172907cf7a)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)

$ git rev-parse ef0371e:studies/git2-wave269-landing-1213.md ; git rev-parse HEAD:studies/git2-wave269-landing-1213.md
10d187c266382835fc8bd3500fe0861419d16358
10d187c266382835fc8bd3500fe0861419d16358
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor ef0371e HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git merge-base --is-ancestor 68edc05 HEAD ; echo exit=$?
exit=1
# stalled row's branch commit is NOT an ancestor of HEAD (confirms non-landing)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 80.39s
# suite green; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121308431846e6c6` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `ef0371e581364d21ac2f228bcf762e1e214ca985` (git-measured, ancestor
of HEAD and of origin/main, blob-equal `10d187c2`). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written environment
config outside this row's brief; it is not staged — commit by explicit
`studies/` path only.

## FILES

studies/git2-rebrief-cycle277.md (new — this file only)
