# git2 cycle274 landing 1213: subject row t_26121307172907cf7a done 2026-12-13T07:59:49Z — partial burst recovery, READY->LANDED bracket [216, 2540] s, landed commit ef0371e (blob 10d187c2), first-try on landed side, 6 BURST-404 remain

Study date: 2026-12-13

Slug: `git2-cycle274-landing` · Seat: git2 · This row: `t_261213080433f960fc` (SL-GOAL fill1b, cycle274; filed 2026-12-13T08:04:33Z by row-id decode) · Subject row: `t_26121307172907cf7a` (SL-GOAL fill19b study row, done 2026-12-13T07:59:49Z per this brief) · Landed commit in clone: `ef0371e581364d21ac2f228bcf762e1e214ca985` (git-measured this run; ancestor of `origin/main` and of HEAD at this freeze; blob `10d187c266382835fc8bd3500fe0861419d16358` for `studies/git2-wave269-landing-1213.md`) · Sweep neighbour: `f05f43aecf1655dad34d6411a8c3536ee44e1723` (git1, 07:56:44Z) · READY second/sha: none relayed (NIC) · Builder tip: NIC (pruned on landing)

FILES: studies/git2-cycle274-landing.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git2-cycle274-landing.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git2-cycle274-landing.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same
absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git2-cycle274-landing.md` auditing seat git2's
  just-landed row `t_26121307172907cf7a` (SL-GOAL fill19b study row; done
  2026-12-13T07:59:49Z per this brief, zeroing the seat; a partial recovery with
  only 2 READY landed — git1 07:59:53Z and git2 07:59:49Z — and 6 BURST-404
  remaining: git5, git32, git33, git35, git42, rebrief-git1; git8 SL-PLAN silent,
  todo, AGENT-PULSE). Its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green. Freeze times
  stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, bracket discipline and scored ranked lessons come from the sibling
  `studies/git2-wave269-landing-1213.md` (2026-12-13) and the rebrief cut
  `studies/git1-rebrief-cycle272.md` (2026-12-13); same-seat precedent is the
  subject payload itself, `studies/git2-wave269-landing-1213.md` (blob
  `10d187c2`). Gaps only this file fills: (1) this is a partial-recovery sweep of
  2 seats, not a 19-seat burst, so sweep width (31 s commits, 4 s hub dones) and
  per-seat squash->done (216 s / 189 s) are the honest measures and must not be
  pooled with the 905 s / 19-seat sweep; (2) the subject row is itself a study row
  (fill19b) whose landed diff is a 177-line study file, so "first-try" is a
  bounded positive on the landed side with no renewal commit (unlike wave257's
  renewal chain); (3) no claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or
  READY second/sha is relayed for this row, so READY->done is a wide bracket
  [216, 2540] s and the filed->commit leg (2324 s) is the largest single
  unstamped block.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T08:11:14Z). Git (tier M): landing commit `ef0371e` (author ==
  committer, 2026-12-13T07:56:13Z; parent `be38de1c`; 1 file, +177, path
  `studies/git2-wave269-landing-1213.md`; blob `10d187c2`; ancestor of HEAD and
  of origin/main; exactly one commit in `--all` names the subject row id — landed
  only). Sweep neighbour `f05f43a` (git1, 07:56:44Z, +177, same path family).
  Brief relays (tier B): subject done 07:59:49Z; git1 done 07:59:53Z; partial
  recovery — 2 READY landed, 6 BURST-404 remain (git5, git32, git33, git35,
  git42, rebrief-git1); git8 SL-PLAN silent (todo, AGENT-PULSE). No
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted
  for this row, so those legs are NIC (ordering only). No probe seconds are
  relayed for this partial sweep. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbour (resolve, parent chain, diff, blob, single-commit negative for FIX on
  main, READY-sha resolve test NIC); (3) decode both row ids and compute every leg
  with stdlib `datetime`; (4) price sweep position (git2 first, git1 second, 31 s
  apart) and the partial-recovery shape; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket split into its two legs; ranked conclusion
  first = do first; only this file added; full suite green.

## Question

Seat git2's subject row `t_26121307172907cf7a` — the SL-GOAL fill19b study row
that produced `studies/git2-wave269-landing-1213.md` (a 177-line study of the
SL-C restart-midturn landing) — was flipped done on the hub at
2026-12-13T07:59:49Z, zeroing the seat, in a partial recovery that landed only
2 READY rows (git1 07:59:53Z and git2 07:59:49Z) while 6 BURST-404 remain and
git8 is silent. What is its note chain, what is its READY->LANDED latency, was it
first-try or a FIX round, and what does this partial landing teach the fleet?

Answer: READY->LANDED is a bracket [216, 2540] s, not a point, because this
allocation quotes no SEEN/READY second for git2 — only the filing instant
(07:17:29Z, D) and the hub flip (07:59:49Z, B) bound it, with the landed commit
(07:56:13Z, M) splitting the upper half into commit->flip 216 s and the lower
half into filed->commit 2324 s. The landed commit (`ef0371e`) carries the bytes
(blob `10d187c2`) and is an ancestor of HEAD/origin/main; the branch tip is
pruned, so no renewal candidate exists. First-try is a bounded positive at row
level on main (one landed commit names the row); no FIX is relayed and no FIX
commit landed. 2540 s of row life is pre-done and its interior legs
(claim, mirror, SEEN, READY) are NIC, so no split is invented from neighbours.
The partial recovery (2 seats, commits 31 s apart, hub dones 4 s apart) is a
different population from the 19-seat burst sweep and must not be pooled with it.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:29Z (D, row-id decode `t_26121307172907cf7a`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); the landed
  commit `ef0371e` (07:56:13Z) is the upper bound for READY (READY <= landed
  commit, since READY is posted by the builder before the lander squashes); the
  filing instant 07:17:29Z is the lower bound
- Builder tip: NIC (pruned on landing; no `burst/t_26121307172907cf7a` ref
  survives in this clone)
- Landed commit `ef0371e`: 2026-12-13T07:56:13Z (M, committer
  2026-12-13T02:56:13-05:00, parent `be38de1c`, 1 file +177,
  `studies/git2-wave269-landing-1213.md`, blob `10d187c2`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:59:49Z (B, this brief)
- Sweep neighbour landed commit `f05f43a` (git1): 2026-12-13T07:56:44Z (M)
- Sweep neighbour hub done (git1): 2026-12-13T07:59:53Z (B, this brief)
- Partial recovery shape: 2 READY landed (git1, git2); 6 BURST-404 remain
  (git5, git32, git33, git35, git42, rebrief-git1); git8 SL-PLAN silent (todo,
  AGENT-PULSE) (B)
- Probes: none relayed for this partial sweep (B/NIC)
- This study row filed: 2026-12-13T08:04:33Z (D, row-id decode
  `t_261213080433f960fc`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  (origin/main, committer 2026-12-13T08:11:14Z); wall freeze by `date -u`
  2026-12-13T08:47:32Z (M)
- Scoped landed: >=1364 (cycle269) (B, cited not measured)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:29Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git2 claimed it (E2) |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `ef0371e` (07:56:13Z) is the upper bound for READY; the filing instant (07:17:29Z) is the lower bound; the builder tip is pruned so no candidate exists | That any quoted READY second would resolve here: no `burst/t_26121307172907cf7a` ref survives in this clone, and no READY sha is relayed for this row |
| E6 | Landed commit = pushed tip | `ef0371e581364d21ac2f228bcf762e1e214ca985`, committer 2026-12-13T07:56:13Z, parent `be38de1c182986bcb7f65cc9506657e61df59173`, author == committer, 1 file +177, path `studies/git2-wave269-landing-1213.md`, blob `10d187c266382835fc8bd3500fe0861419d16358`, ancestor of HEAD and of origin/main | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for the sweep | The push second itself; the builder's pre-rebase bytes (the branch tip is pruned) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:59:49Z | B | Flip instant; filed->done 2540 s (D); commit->flip 216 s (D) | The sha the LANDED note quotes (this brief quotes none; the only in-clone carrier is `ef0371e`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121307172907cf7a` = exactly 1 commit (`ef0371e` on main/HEAD); `git log main..HEAD` for the row = 0 FIX notes | M + B | Bounded positive on the landed side: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the landed diff is a 177-line study file | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; the builder tip is pruned so its role is NIC |
| E9 | Sweep position (partial recovery) | git2 `ef0371e` 07:56:13Z -> git1 `f05f43a` 07:56:44Z = 31 s (M); hub dones 07:59:49Z -> 07:59:53Z = 4 s (B) | M + B | One partial pass landed two study rows in a consecutive parent chain: commits span 31 s, this row first in commit order; hub dones compressed to 4 s | The hub flip order for any other seat; any per-seat speed (only git2's filing instant is known for this row) |
| E10 | Partial-recovery shape | 2 READY landed (git1, git2); 6 BURST-404 remain (git5, git32, git33, git35, git42, rebrief-git1); git8 SL-PLAN silent (todo, AGENT-PULSE) | B | The sweep recovered only 2 of many seats; the lander is not clearing the queue at sweep scale this cycle | Absolute board counts (B-tier); the claim/READY timing of the 6 remaining seats |
| E11 | Refill latency | This row filed 08:04:33Z, 284 s after the git2 hub flip 07:59:49Z | D | A new study row was filed 284 s after the flip; refill is happening, but no probes are relayed for this partial sweep to bound zero->recover | Leader intent or other seats' rows (out of scope); whether a zero-open probe occurred between flip and filing |

## Derived intervals (stdlib `datetime` from E1, E5, E6, E7; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:29Z -> 07:56:13Z | **2324** |
| landed commit -> hub LANDED | 07:56:13Z -> 07:59:49Z | **216** |
| filed -> LANDED (total) | 07:17:29Z -> 07:59:49Z | **2540** (2324 + 216, identity closes) |
| READY -> LANDED (bracket) | (07:17:29Z, 07:56:13Z] -> 07:59:49Z | **[216, 2540]** |
| READY -> landed commit (bracket) | (07:17:29Z, 07:56:13Z] -> 07:56:13Z | **[0, 2324]** |
| sweep: git2 commit -> git1 commit | 07:56:13Z -> 07:56:44Z | **31** |
| sweep: git2 done -> git1 done | 07:59:49Z -> 07:59:53Z | **4** |
| git1 commit -> git1 done | 07:56:44Z -> 07:59:53Z | **189** |
| flip -> this row filed | 07:59:49Z -> 08:04:33Z | **284** |

filed->commit is 2324 / 2540 = 91.5% of filed->LANDED; commit->flip is 216 / 2540 = 8.5%.
READY is unquoted, so the 2540 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The landed commit `ef0371e` (07:56:13Z) sits 2324 s after
filing and 216 s before the flip; if a READY second were relayed it would collapse
the bracket to a point, but none is, and no candidate is asserted (the builder tip
is pruned).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed;
wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in this brief** |
| `ef0371e58136…` (landed commit, E6) | YES | YES (`studies/git2-wave269-landing-1213.md`) | YES (subject `t_26121307172907cf7a`) | pass as landed sha (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone
unless relayed; here none is relayed, so a reader can verify what landed
(`ef0371e`) — never what was READY — from git alone in this clone. The land gate's
prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an
absent object. Unlike wave269 (where the builder tip `eb469c3` survived) and
rebrief-cycle272 (where the renewal commit `805e340` survived), this row's branch
tip is pruned, so no candidate READY sha exists at all — strictly weaker evidence.

## Findings

**F1 — READY->done is a wide bracket [216, 2540] s, and 91.5% of it is pre-commit.**
filed->commit 2324 s vs commit->flip 216 s. Wave269's lesson 2 (relay the READY
second) worked for git2/git8 that cycle; this cycle's fill1b brief relays none for
git2, so READY->done reverts from a point to a [216, 2540] s bracket. The
remaining wait is still the pre-commit leg, and it is the larger leg — reporting
READY->done unsplit still hides which owner held the row, and here even the split
is an upper bound.

**F2 — The partial sweep compresses order, not legs (again, smaller scale).**
Two seats landed in a 31 s commit window (07:56:13Z-07:56:44Z) and hub dones
compressed to 4 s (07:59:49Z-07:59:53Z); git2's commit->flip 216 s is the
cohort-relevant leg. A done-span of seconds looks like instant landing while the
pre-commit leg is 2324 s. Burst width measures lander batching, never seat latency
(wave269 F2, unchanged). This partial sweep is a different population from the
19-seat sweep (905 s window) and must not be pooled with it.

**F3 — Hygiene is NIC on the READY side this cycle, and no candidate exists.**
No READY sha is relayed, and the branch tip is pruned, so criteria 2-3 are
untestable from git; the landed commit `ef0371e` passes all three criteria. Survival
of a relayed sha is clone-luck (wave269 F3); absence of a relay is worse — there
is nothing to test at all; absence of a pruned branch removes even the candidate.
The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked
without the object.

**F4 — First-try is a bounded positive on the landed side, stronger than
wave269's bounded negative.** In-clone, exactly one object names the subject row
(the landed commit); the landed diff is a 177-line study file. No FIX is relayed
and no FIX commit landed. But with READY objects NIC and the branch tip pruned, a
hub FIX round that left no landed trace would be invisible here — strictly weaker
evidence than a reflog-backed verdict. The row's own STUDY note in the diff states
the rule was studied, not re-fixed.

**F5 — Partial recovery is not a sweep.** Only 2 of many seats landed while 6
BURST-404 remain and git8 is silent. A 2-seat pass with a 31 s commit window and
4 s done span looks like a healthy landing but leaves most of the queue untouched.
The refill (this row filed 284 s after the flip) is happening, but no probes are
relayed for this partial sweep to bound zero->recover. Counting landed seats, not
sweep width, is the honest measure of recovery.

**F6 — The subject row is a study, and its 2324 s filed->commit leg is unstamped.**
Inside it sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build
and pytest — none separable in this clone, because `notes_of` drops the event `at`
(`burst/supervisor.py:102-106`) and this brief relays no claim/mirror/SEEN/READY
second (E11). A 177-line study file is the payload; the "build" is writing, not
code, so the pin-test leg is replaced by the freshness check.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — every fill brief must relay the subject's READY second (and sha) the way wave269's did for git2/git8; this fill1b brief relays none, so READY->done reverts to a bracket ([216, 2540] s here) and the pre-commit leg (2324 s) is unmeasured again.** One field in the brief (READY at/by/sha), zero code; wave269 lesson 1 already named this and it regressed again. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Report a partial-recovery sweep by seats landed, not by sweep width.** This sweep landed 2 seats in a 31 s commit window while 6 BURST-404 remain (F5); calling it a "landing" hides that most of the queue is untouched. One count in the brief (landed N of M queued) kills the misreading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Quote the squash-burst width and per-seat squash->done beside any READY->done: 31 s / 216 s here.** Done-span alone reads as instant landing while the pre-commit leg is 2324 s (F1, F2). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Retain the builder branch (or its tip sha) so a READY sha survives landing; here the branch is pruned and no candidate exists (F3).** No READY sha relayed here (F3); the land gate re-check (`superleader/land_gate.py:142`) and every future hygiene audit need the object, not the prefix. Retaining the branch costs one ref. | 5 | 5 | 4 | 3 | 3 | **20** |
| 5 | **Record probe spacing and probe->refill-filing (284 s here, but no probes relayed for this partial sweep) so zero->recover stays comparable across waves.** Three waves now: 138 s, 206 s, 62 s from last probe to refill row (wave269 F6); this sweep relays none, so the series has a gap. Spacings make "stable zero-set" a measurement, not an impression. | 3 | 4 | 4 | 5 | 3 | **19** |

**Winner: lesson 1 first — relay the READY second in every fill brief.** It is the only
lesson whose failure already removes data this cycle (READY->done reverts from a
point to a [216, 2540] s bracket for git2, and the pre-commit leg 2324 s becomes
unmeasured again), it costs one field at brief time, and lessons 2-4 depend on
knowing which rows are partial vs full and which shas resolve. Lesson 2 (23)
should ship in the same brief format change; lesson 1 outranks it because a missing
clock is worse than an unlabelled population.

## Risks

- Hub note seconds for claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, a SEEN-only
  second, the READY second/sha, and the LANDED note's quoted sha are NIC
  (`burst/supervisor.py:102-106` drops event `at`; board data is gitignored). The
  07:56:13Z landed second and 07:59:49Z done second are brief/git-tier; if either
  is mis-relayed, the 2324 s/216 s legs move with it.
- First-try is a bounded positive on the landed side (F4); hub-side FIX rounds
  would be invisible in-clone.
- The 2-seat partial sweep and the 4 s done span are B-tier (per-seat OPEN=0 not
  relayed for this sweep); no absolute board count is claimed. Scoped landed
  >=1364 (cycle269) is brief-tier and is cited, not measured.
- The 2324 s filed->commit leg bundles claim, mirror recovery, build and pytest;
  the split among those is not observable in-clone and is not guessed.
- The builder tip is pruned, so no READY-sha candidate exists; the land gate's
  prefix-match (`superleader/land_gate.py:142`) cannot be re-checked without the
  object. No `burst/t_26121307172907cf7a` ref survives in this clone.
- No probe seconds are relayed for this partial sweep, so zero->recover cannot be
  measured here; the 284 s flip->filed leg is the only recovery measure available.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill1b brief: git2 subject `t_26121307172907cf7a` done 2026-12-13T07:59:49Z; git1 done 07:59:53Z; partial recovery 2 READY landed, 6 BURST-404 remain (git5, git32, git33, git35, git42, rebrief-git1); git8 SL-PLAN silent (todo, AGENT-PULSE) | 2026-12-13 | data (0d) | E7, E9, E10, F2, F5 |
| S2 | Landed commit `ef0371e581364d21ac2f228bcf762e1e214ca985` replayed this run: committer 2026-12-13T07:56:13Z, parent `be38de1c`, 1 file +177 in `studies/git2-wave269-landing-1213.md`, blob `10d187c2`, ancestor of `origin/main` and HEAD; sweep neighbour `f05f43a` 07:56:44Z | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F4 |
| S3 | Subject payload `studies/git2-wave269-landing-1213.md` (blob `10d187c266382835fc8bd3500fe0861419d16358`) — the landed 177-line study of the SL-C restart-midturn landing, +177 in the landed commit | 2026-12-13 | tool (0d) | E6, E8, F4, F6 |
| S4 | Sibling `studies/git2-wave269-landing-1213.md` — same seat, prior wave, READY-point vs bracket discipline, sha-hygiene scan, renewal cadence | 2026-12-13 | method (0d) | §BEST, hygiene, F1, F2, F3, F4 |
| S5 | Sibling `studies/git1-rebrief-cycle272.md` — bracket validation, valid READY set, sweep FIFO method, partial-recovery framing | 2026-12-13 | method (0d) | F1, F5, lesson 1-4 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2, E3, E4, E5, F6 |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, hygiene |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at the
2026-12-13 reference (oldest 2026-12-08); S11 is proven math, named and
excluded per the brief.

## FILES

studies/git2-cycle274-landing.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-cycle274-landing.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git2-cycle274-landing.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_26121307172907cf7a` (1 line: landed only, E8); `git merge-base --is-ancestor ef0371e origin/main` (rc 0); `git rev-parse ef0371e:studies/git2-wave269-landing-1213.md` (blob `10d187c2…`); `git cat-file -t ef0371e` (commit)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:47:32Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-cycle274-landing.md
40
# >=5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git2-cycle274-landing.md
studies/git2-cycle274-landing.md: dated=22 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 22 dated lines (60-day tool threshold), oldest 2026-12-08

$ git log --all --oneline --grep=t_26121307172907cf7a
ef0371e SL-GOAL study git2-wave269-landing-1213 [fill19b] (burst agent git2, row t_26121307172907cf7a)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)

$ git merge-base --is-ancestor ef0371e origin/main
# rc 0 (ancestor)

$ git rev-parse ef0371e:studies/git2-wave269-landing-1213.md
10d187c266382835fc8bd3500fe0861419d16358
# PASS-EQUIV: landed blob == HEAD blob for this path

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 96.66s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213080433f960fc` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `ef0371e581364d21ac2f228bcf762e1e214ca985` (git-measured, ancestor of
HEAD and of origin/main, blob `10d187c266382835fc8bd3500fe0861419d16358` for
`studies/git2-wave269-landing-1213.md`). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git2-cycle274-landing.md (new — this file only)
""", "path">
studies/git2-cycle274-landing.md