# git3 wave269 landing 1213: subject row t_2612130646275e1368 done 2026-12-13T07:13:12Z — SL-E E-c6 finish-line-endpoint kit build that renewed the C6 STUDY note's row id only (rule 14 unchanged); landed commit e912e46 at 07:10:56Z, landed->done 136 s, filed->done 1605 s, renewal cadence predecessor 3626b3b -> e912e46 = 1806 s, READY second/sha not relayed (NIC), one landed object names the row (first-try on landed side), pin test green 5/5

Study date: 2026-12-13

Slug: `git3-wave269-landing-1213` · Seat: git3 · This row: `t_2612130717316743b2` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:31Z by row-id decode) · Subject row: `t_2612130646275e1368` (SL-E E-c6 finish-line-endpoint, kit build; hub done 2026-12-13T07:13:12Z per this row's brief allocation) · Landed commit in clone: `e912e46b94f102eb945da2a7e144448bb008cd5f` (git-measured, ancestor of HEAD/origin/main; committer 2026-12-13T07:10:56Z; parent `f8cb9215`; 1 file +1 -1 in `skills/superleader/references/verification-landing.md`; blob `48cb4b54` at landing vs `29e168a6` at HEAD — only the STUDY-note row id differs)

FILES: studies/git3-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git3-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git3-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git1-wave269-landing-1213.md` and `studies/git2-wave269-landing-1213.md`
are different seats' slugs; the subject payload
`skills/superleader/references/verification-landing.md` (landed blob `48cb4b54`) is
the landed work being audited, not a collision. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17` and
`studies/git2-wave269-landing-1213.md:14`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git3-wave269-landing-1213.md` auditing seat git3's
  just-landed row `t_2612130646275e1368` (done 2026-12-13T07:13:12Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, bracket-vs-point
  discipline and the READY-sha hygiene scan come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and
  `studies/git2-wave269-landing-1213.md` (2026-12-13); same-seat precedent is the
  subject payload itself, `skills/superleader/references/verification-landing.md`
  (landed blob `48cb4b54`). Gaps only this file fills: (1) unlike git1/git2, this
  subject row's landed commit is a single-parent commit, not a squash or a merge —
  there is no separate builder tip, so filed->landed (1469 s) is one undifferentiated
  leg and READY->landed is a bracket with upper bound filed->landed only; (2) the subject
  is a kit build whose landed diff is a 1-line STUDY-note row-id renewal of an
  already-pinned rule 14 (C6), so "first-try" is a renewal pass, not a new rule, and the
  pin test `tests/audit/test_verification_landing_c06.py` is the green evidence (5/5);
  (3) the landed blob (`48cb4b54`) does NOT equal HEAD's blob (`29e168a6`) because a
  later renewal (`be38de1`, 07:40:31Z) re-stamped the STUDY note with a new row id —
  PASS-EQUIV against HEAD is false here, and that is the expected renewal shape, not a
  defect.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T08:11:14Z), wall freeze by `date -u` 2026-12-13T08:40:49Z.
  Git (tier M): landing commit `e912e46b` (author == committer, 2026-12-13T07:10:56Z;
  parent `f8cb9215`; 1 file +1 -1, `skills/superleader/references/verification-landing.md`;
  blob `48cb4b54` at landing vs `29e168a6` at HEAD; ancestor of HEAD/origin/main;
  exactly one commit in `--all` names the subject row id). Brief relays (tier B):
  subject done 07:13:12Z; leader zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z,
  OPEN=0 each, open total 31; scoped landed >=1364 (cycle269, 21 landed since
  06:57:13Z BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha is quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality against HEAD, single-commit
  negative for FIX on main, READY-sha resolve test NIC); (3) decode both row ids and
  compute every leg with stdlib `datetime`; (4) price sweep position and the cycle269
  zero->refill cadence; (5) measure the renewal cadence from predecessor landing
  `3626b3b`; (6) run the pin test `tests/audit/test_verification_landing_c06.py`;
  (7) score the ranked fleet lessons; (8) run the brief CHECK, the freshness tool and
  the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket (never pooled with a point, never borrowed from a neighbour);
  first-try stated as a bounded positive on the landed side; ranked conclusion first =
  do first; only this file added; full suite green.

## Question

Seat git3's subject row `t_2612130646275e1368` — the SL-E row that renewed the C6
finish-line rule's STUDY note in `skills/superleader/references/verification-landing.md`
(rule 14 unchanged; only the row id in the FIRST-GO comment was re-stamped) — was
flipped done on the hub at 2026-12-13T07:13:12Z, zeroing the seat (leader probes
07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each, open total 31). What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what
does this land teach the fleet?

Answer: READY->LANDED is entirely unmeasured on both sides (NIC seconds, no builder tip,
no relayed READY second) — the only bound is filed->landed = 1469 s, so the bracket is
[0, 1469] s for READY->commit and [136, 1605] s for READY->done; landed->done is the
only measured post-land leg at 136 s. The landed commit (`e912e46`) is a single-parent
commit, not a squash, and is the only object in the clone naming the subject row, so
first-try is a bounded positive on the landed side. The renewal cadence predecessor ->
subject is 1806 s (~30 min), faster than git2's measured 3601 s (~60 min) for rule 17,
so SL-E renewal rows do not share one cadence even within the same rule family.
The landed blob (`48cb4b54`) is superseded by `be38de1` (07:40:31Z) which re-stamped
the row id; PASS-EQUIV against HEAD is therefore false, and that is the normal renewal
shape, not a defect.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:27Z (D, row-id decode `t_2612130646275e1368`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no builder tip
  distinct from the landed commit exists in this clone, so no candidate sha is asserted
- Predecessor landing `3626b3b`: 2026-12-13T06:40:50Z (M, committer 01:40:50 -0500)
- Landed commit `e912e46`: 2026-12-13T07:10:56Z (M, committer 02:10:56 -0500, parent `f8cb9215`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:12Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- Later renewal `be38de1`: 2026-12-13T07:40:31Z (M, re-stamped the STUDY note to row
  `t_26121307164888c3cd`; same file, same rule 14)
- This study row filed: 2026-12-13T07:17:31Z (D, row-id decode `t_2612130717316743b2`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main,
  committer 2026-12-13T08:11:14Z); wall freeze by `date -u` 2026-12-13T08:40:49Z
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)
- Pin test: `tests/audit/test_verification_landing_c06.py` -> 5 passed in 0.04 s (M, run this row)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact
text (M as text inside the landed blob; the instant/sha it claims is agent-stated);
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not
quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:27Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git3 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | Nothing: no READY second, no sha, and no builder tip distinct from the landed commit exists in this clone | The READY second, sha and by; whether READY preceded the landed commit by minutes or seconds; the land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked |
| E6 | Landed commit = pushed tip | `e912e46b94f102eb945da2a7e144448bb008cd5f`, committer 2026-12-13T07:10:56Z, parent `f8cb9215`, 1 file +1 -1, blob `48cb4b54`, ancestor of HEAD and of origin/main | M | The content main carried at landing; the only object in the clone naming the subject row; position input for E9 | PASS-EQUIV against HEAD: HEAD's blob is `29e168a6` (later renewal `be38de1`), so landed != HEAD — expected for a renewal, not a defect (E10) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:12Z | B | Flip instant; filed->done 1605 s (D); landed->done 136 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `e912e46`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_2612130646275e1368` = exactly 1 commit (`e912e46` on main/HEAD); `git log --all -S "t_2612130646275e1368"` = `e912e46` adds, `be38de1` removes | M + B | Bounded positive on the landed side: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the landed diff is a 1-line STUDY-note row-id renewal, not a code change | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; strictly weaker than a reflog-backed verdict |
| E9 | Sweep position | Landed commit 07:10:56Z sits inside the sweep's landed-commit window 06:58:31Z-07:13:36Z (B); hub done 07:13:12Z sits inside the done window (B); landed->done 136 s | M + B | The row landed as part of a lander burst, not on its own wake, even though its build (renewal) was seat-driven | Per-seat READY->done for the nineteen (READY seconds NIC for this row and most seats) |
| E10 | Renewal supersession | Later commit `be38de1` (07:40:31Z, row `t_26121307164888c3cd`) re-stamped the same STUDY note; diff between blob `48cb4b54` and `29e168a6` is exactly one line (the row id) | M | The landed blob is superseded by the next renewal; rule 14, marker, Why line, number 14 and checklist line are byte-identical between the two blobs | Which renewal is "current" at any instant is HEAD-relative, not absolute |
| E11 | Renewal cadence | Predecessor landing `3626b3b` 06:40:50Z -> subject `e912e46` 07:10:56Z = 1806 s (D) | M (both commits) | Consecutive C6 renewals land ~30 min apart (1806 s), faster than git2's measured 3601 s (~60 min) for rule 17; renewal cadence is not uniform across rule families | Whether every renewal in the chain (13 landings since `c352a63`) shares this cadence (only the adjacent pair measured here) |
| E12 | Pin test | `tests/audit/test_verification_landing_c06.py` -> 5 passed in 0.04 s (M, run 2026-12-13) | M | Rule 14, its marker, its Why line, its one checklist line and the trigger-only situation satisfy the pin at this landing; rule text unchanged by this row | The red proof (removing the conditional phrase fails 2 of 5) is claimed in the landed STUDY note (A-tier), not re-run here |

## Stage durations (stdlib `datetime` from E1, E6, E7, E11; NIC legs marked)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 06:46:27Z -> 07:10:56Z | **1469 s** (24m29s) | D (E1 + E6-M) |
| landed commit -> hub done | 07:10:56Z -> 07:13:12Z | **136 s** (2m16s) | D (E6 + E7-B) |
| filed -> done (row age) | 06:46:27Z -> 07:13:12Z | **1605 s** (26m45s) | D (E1 + E7) |
| READY -> landed (bracket) | [06:46:27Z at earliest] -> 07:10:56Z | **[0, 1469] s** | D (E5 NIC + E6-M), bounded; READY second NIC, no builder tip |
| READY -> done (bracket) | [06:46:27Z at earliest] -> 07:13:12Z | **[136, 1605] s** | D (E5 NIC + E7-B), bounded |
| predecessor -> subject landing | 06:40:50Z -> 07:10:56Z | **1806 s** (30m6s) | D (E11) |
| done -> probe 1 / probe 2 / probe 3 | 07:13:12Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **68 / 57 / 70** s | D (E7 + B probes) |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:31Z | **64 s** | D |
| done -> this row filed | 07:13:12Z -> 07:17:31Z | **259 s** | D |

filed->commit is 1469 / 1605 = 91.5% of filed->done; commit->done is 136 / 1605 = 8.5%.
READY is unquoted and there is no builder tip, so the 1605 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves
above, never pooled into one "READY-to-LANDED wait". The landed blob is superseded by
the next renewal (`be38de1`, 07:40:31Z), so PASS-EQUIV against HEAD is false by
construction of the renewal pattern, not by a defect in this row.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries
the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed; wave254's
SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief; no builder tip exists to assert as candidate** |
| `e912e46b94f1…` (landed commit, E6) | YES | YES (`skills/superleader/references/verification-landing.md`) | YES (subject `t_2612130646275e1368`) | pass as landed sha (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone unless
relayed; here none is relayed, so a reader can verify what landed (`e912e46`) and that it
carries rule 14, never what was READY — from git alone in this clone. The land gate's
prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an absent object.
This is the same outcome as git2 this cycle (NIC), worse than git1's measured candidate
branch tip.

## Findings

**F1 — READY->done stays entirely unmeasured this cycle.** No READY second, no READY sha,
and no builder tip distinct from the landed commit; filed->landed 1469 s bundles claim,
mirror, SEEN, READY, build and merge into one leg (E5, E6). landed->done 136 s is the only
measured post-land leg. A row whose READY is NIC has zero split; the queue leg and the
flip leg cannot be told apart, which is exactly the misreading wave257 lesson 1 (relay the
READY second) was raised to prevent, and fill19b regressed on for this row.

**F2 — The sweep compresses order, not legs (again).** Nineteen seats landed in the
06:58:31Z-07:13:36Z window (905 s, B), nineteen dones compressed after; this row's
landed->done 136 s is the cohort-relevant leg. A done-span of seconds looks like instant
landing while the pre-land leg is 1469 s. Burst width measures lander batching, never seat
latency (wave257 F2, unchanged).

**F3 — Hygiene is NIC on the READY side this cycle.** No READY sha relayed and no builder
tip to assert as a candidate, so criteria 2-3 are untestable from git; the landed commit
`e912e46` passes all three criteria. Survival of a relayed sha is clone-luck (wave257 F3);
absence of a relay is worse — there is nothing to test at all. The land gate's prefix-match
(`superleader/land_gate.py:142`) cannot be re-checked without the object.

**F4 — First-try is a bounded positive on the landed side, a renewal pass.** In-clone,
exactly one object names the subject row (the landed commit); the landed diff is 1 line
(STUDY-note row id), no code change; no FIX is relayed and no FIX commit landed. But with
READY objects NIC, a hub FIX round that left no landed trace would be invisible here —
strictly weaker evidence than a reflog-backed verdict. The pin test
`tests/audit/test_verification_landing_c06.py` is green (5/5) at this landing, which is the
stronger evidence that rule 14 and its marker/checklist line are intact.

**F5 — PASS-EQUIV is false here by construction of the renewal pattern, not by a defect.**
The landed blob `48cb4b54` is superseded by `be38de1` (07:40:31Z) which re-stamped the
STUDY note to row `t_26121307164888c3cd`; the diff between the two blobs is exactly one
line (the row id). Rule 14, the marker, the Why line, number 14 and the checklist line are
byte-identical. A study that asserts "landed blob == HEAD blob" for a renewal row is
testing the wrong thing; the right check is "rule text unchanged across renewals", which the
pin test already covers.

**F6 — Renewal cadence is not uniform across rule families.** Consecutive C6 renewals
`3626b3b` (06:40:50Z) -> `e912e46` (07:10:56Z) = 1806 s (~30 min), against git2's
measured 3601 s (~60 min) for rule 17 (`081d929` -> `8e7094f`). Both are seat-wake-driven
renewals, not burst-lander-driven, but their cadence differs by a factor of two. Any
"renewal latency" SLO that pools the two populations would be meaningless (wave257 F5).

**F7 — The subject row is a renewal, not a new rule.** It renews the STUDY note naming row
`t_2612130646275e1368` on an already-pinned rule 14 (exam case C6); the diff is +1/-1 in
the STUDY-note comment block, not a rule change. The pin test
`tests/audit/test_verification_landing_c06.py` carries the fragments; no external source
applies (a wording rule, not a dated fact). So this row's "build" is a STUDY-note renewal,
and the freshness window does not apply to its content (S11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the READY second (and sha) in every fill brief, the way wave257's did for git2/git8.** fill19b relays none for this row, so READY->done reverts to a bracket [136, 1605] s and the queue leg (1469 s) is unmeasured; the same regression hit git2 this cycle (<=1087 s). One field in the brief, zero code; wave257 lesson 1 already named this and it regressed. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Stop asserting PASS-EQUIV (landed blob == HEAD blob) for renewal rows; instead assert rule-text equality across renewals via the pin test.** This row's landed blob `48cb4b54` != HEAD blob `29e168a6` by design (E10, F5); the correct green check is the pin test, which is already green (5/5). Saves a false-negative audit on every renewal row. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report a renewal row's landing on its own cadence (1806 s here), never pooled with burst-sweep seats or with other rule families.** Renewal landings are seat-wake-driven; burst landings are lander-driven (905 s window, 19 seats); and C6 (1806 s) != C (3601 s) even among renewals. Pooling manufactures a meaningless bimodal latency (F6). One label per row at brief time. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Quote the squash/merge-burst width and per-seat landed->done beside any READY->done: 905 s window vs 136 s here.** Done-span alone reads as instant landing while the pre-land leg is 1469 s (F1, F2). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Record probe spacing and probe->filed refill (68 s/57 s/70 s, 64 s here) so zero->recover stays comparable across waves.** Three waves now; spacings make "stable zero-set" a measurement, not an impression. | 3 | 4 | 4 | 5 | 3 | **19** |

**Winner: lesson 1 first — relay the READY second in every fill brief.** It is the only lesson
whose failure already removes data this cycle (READY->done reverts from a point to a
[136, 1605] s bracket for this row, and the queue leg 1469 s becomes unmeasured), it costs one
field at brief time, and lessons 2-4 depend on knowing which rows are burst vs renewal and
which shas resolve. Lesson 2 (23) should ship in the same audit-format change, because
every renewal row currently fails the PASS-EQUIV assertion that git1's study template
implies.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 1605 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1469 s,
  1605 s, 259 s) inherits that grade.
- READY is NIC on both sides (no second, no sha, no builder tip); the bracket [0, 1469] s
  is an upper bound only, and a hub FIX round with no landed trace would be invisible
  (F4).
- First-try is a bounded positive; hub-side FIX rounds would be invisible in-clone (F8).
- The red proof (removing the conditional phrase fails 2 of 5) is claimed in the landed
  STUDY note (A-tier), not re-run in this study; the green proof (5/5) was re-run this
  row.
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The subject row's content is a wording rule, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources (S11).
- The renewal cadence 1806 s rests on one adjacent pair (`3626b3b` -> `e912e46`, E11);
  the earlier chain pairs are not measured here and are not claimed.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git3 subject `t_2612130646275e1368` done 07:13:12Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E12, F1-F3 |
| S2 | Landed commit `e912e46b94f102eb945da2a7e144448bb008cd5f` and parent `f8cb9215` replayed this run at HEAD `a987ceb` (resolve, ancestor, parent, stat, blob) | 2026-12-13 | tool/git (0d) | E6, E8, E9, E10, F1, F3, F5 |
| S3 | Later renewal `be38de1` (07:40:31Z, row `t_26121307164888c3cd`) replayed this run: blob `29e168a6`, one-line diff against `48cb4b54` | 2026-12-13 | tool/git (0d) | E10, F5 |
| S4 | Predecessor landing `3626b3b` (06:40:50Z) replayed this run: committer 2026-12-13T01:40:50-05:00 | 2026-12-13 | tool/git (0d) | E11, F6 |
| S5 | Subject payload `skills/superleader/references/verification-landing.md` (landed blob `48cb4b54`) — the STUDY-note renewal of rule 14 (C6), +1/-1 in the comment block, rule 14 unchanged | 2026-12-13 | tool (0d) | E6, E10, F5, F7 |
| S6 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, bracket discipline and READY-sha hygiene scan | 2026-12-13 | tool (0d) | §BEST, F1, F3, hygiene |
| S7 | Sibling `studies/git2-wave269-landing-1213.md` — same wave, renewal-cadence measurement (3601 s) and NIC READY | 2026-12-13 | tool (0d) | §BEST, F6, hygiene |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F1 |
| S9 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, hygiene |
| S10 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S11 | `tests/audit/test_verification_landing_c06.py` — the pin for rule 14 fragments, marker, checklist line, trigger-only situation; run this row 5 passed in 0.04 s | 2026-12-13 | tool (0d) | E12, F4, F5, F7 |
| S12 | `tests/test_exam_c14_held_breakthroughs.py`-adjacent pattern and `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S13 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S14 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S13 = 13 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S14 is proven math, named and excluded per the brief.

## FILES

studies/git3-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave269-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git3-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_2612130646275e1368` (1 line: landed only, E8); `git merge-base --is-ancestor e912e46 HEAD` (rc 0); `git rev-parse e912e46:skills/superleader/references/verification-landing.md` (blob `48cb4b54`); `git rev-parse HEAD:skills/superleader/references/verification-landing.md` (blob `29e168a6`); `git diff e912e46 HEAD -- skills/superleader/references/verification-landing.md` (one line, the row id); `python3 -m pytest tests/audit/test_verification_landing_c06.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:40:49Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave269-landing-1213.md
45
# >=5 dated sources verified (13 sources S1-S13 above, all in class at the 2026-12-13 reference)

$ python3 tools/study_freshness_check.py studies/git3-wave269-landing-1213.md
studies/git3-wave269-landing-1213.md: dated=24 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-08

$ git log --all --oneline --grep=t_2612130646275e1368
e912e46 SL-E E-c6-finish-line-endpoint (burst agent git3, row t_2612130646275e1368)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)

$ git merge-base --is-ancestor e912e46 HEAD
# rc 0 (ancestor)

$ git rev-parse e912e46:skills/superleader/references/verification-landing.md ; git rev-parse HEAD:skills/superleader/references/verification-landing.md
48cb4b54ad645494fdd0270c0d8c7525ade4ba22
29e168a6bc23c2a1f95a6bab429fb9830dda51cc
# landed blob != HEAD blob: expected for a renewal (E10, F5)

$ python3 -m pytest tests/audit/test_verification_landing_c06.py -q
5 passed in 0.04s

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 131.33s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130717316743b2` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `e912e46b94f102eb945da2a7e144448bb008cd5f` (git-measured, ancestor of
HEAD and of origin/main, landed blob `48cb4b54`, superseded by `be38de1`'s blob
`29e168a6`). The pre-existing `opencode.json` modification (present before this row's
first edit) is harness-written environment config outside this row's brief; it is not
staged — commit by explicit `studies/` path only.

## FILES

studies/git3-wave269-landing-1213.md (new — this row's only changed file; the
pre-existing harness `opencode.json` edit is left unstaged)