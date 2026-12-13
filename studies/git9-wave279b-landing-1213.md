# git9 wave279b landing 1213: subject row t_26121307173829576c done 2026-12-13T09:15:33Z — SL-GOAL study git9-wave269-landing-1213 [fill19b] (cycle279b replacement) landed commit 0dcb0d5 at 09:11:34Z, commit->done 239 s, filed->done 7075 s, first-try on landed side (one commit names the row), PASS-EQUIV holds (blob 82c782a unchanged to HEAD)

Study date: 2026-12-13

Slug: `git9-wave279b-landing-1213` · Seat: git9 · This row: `t_261213091914a9e71b` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:14Z by row-id decode) · Subject row: `t_26121307173829576c` (SL-GOAL study git9-wave269-landing-1213, fill19b; hub done 2026-12-13T09:15:33Z per this row's brief allocation) · Landed commit in clone: `0dcb0d570d1a1a14fa7ed12577053daec3baeb66` (git-measured this run; ancestor of HEAD and of origin/main; landed blob `82c782ab7c0f6b50adc754ae9ed294e23fc7d3b7` for `studies/git9-wave269-landing-1213.md`, unchanged in HEAD) · Relayed READY second/sha: none (NIC)

FILES: studies/git9-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git9-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git9-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The siblings
`studies/git21-wave279b-landing-1213.md`, `studies/git22-wave279b-landing-1213.md`,
`studies/git23-wave279b-landing-1213.md`, `studies/git25-wave279b-landing-1213.md`,
`studies/git26-wave279b-landing-1213.md`, `studies/git29-wave279b-landing-1213.md`,
`studies/git30-wave279b-landing-1213.md` and `studies/git42-wave279b-landing-1213.md`
already landed from their own fill19d rows (git-measured at HEAD this run); those
are other seats' slugs, not this one. The pre-existing harness-written
`opencode.json` modification was present before this row's first edit
(`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> no such file (exit 2),
the same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17`,
`studies/git4-wave269-landing-1213.md:17` and `studies/git22-wave279b-landing-1213.md:22-27`.
Per that precedent the note ships inside the deliverable and the operative checks
are the brief CHECK, the freshness tool and the full suite; no claim is made
that the named door test passes.

- **ASKS:** One new file `studies/git9-wave279b-landing-1213.md` auditing seat
  git9's just-landed row `t_26121307173829576c` (done 2026-12-13T09:15:33Z,
  one of the twenty-four seats zeroed by the 09:14-09:16Z landing wave: leader
  probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha with freeze times stated; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  bracket labelling, sweep-position pricing and scored ranked lessons come from
  the sibling `studies/git4-wave269-landing-1213.md` (2026-12-13),
  `studies/git22-wave269-landing-1213.md` (2026-12-13) and the landed sibling of
  this same fill19d round, `studies/git22-wave279b-landing-1213.md`
  (2026-12-13); the subject payload here is the previous wave's study file
  `studies/git9-wave269-landing-1213.md` (blob `82c782a`, +199 lines). Gaps only
  this file fills: (1) the subject payload is itself a landing study of a
  planner row (its subject `t_261213064640d09d3f`, SL-PLAN round 43 areas C D,
  landed commit `59eb6f1` at 06:56:33Z, payload consumed by Feed commit
  `2502b7b` 305 s later), so this row audits a second-hop object and the
  provenance chain is three hops tall; (2) the subject's total filed->done
  (7075 s) is byte-for-byte equal to the git22 sibling's total (7075 s)
  although the two rows were filed and flipped 5 s apart — an equality of
  totals that hides a 5 s filing offset and must not be read as a wave
  invariant; (3) PASS-EQUIV holds here (blob `82c782a` byte-identical in
  HEAD), so this row's bytes are still what the tree carries; (4) 96.6% of row
  life (6836 / 7075 s) sits before the landed commit, so the pre-commit
  interior dominates.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== origin/main, committer
  2026-12-13T09:55:43Z); wall freeze by `date -u` 2026-12-13T10:47:09Z. Git
  (tier M): landing commit `0dcb0d5` (author == committer,
  2026-12-13T04:11:34-05:00 = 09:11:34Z, parent `edb905f`; 1 file, +199,
  blob `82c782a`; ancestor of HEAD and origin/main; exactly one commit in
  `--all` names the subject row id). Sweep neighbours `edb905f` (git4)
  09:11:31Z and `07e9774` (git10) 09:11:37Z (M). Brief relays (tier B):
  subject done 09:15:33Z; leader zero-open probes 09:16:27Z + 09:16:45Z +
  09:17:02Z, OPEN=0 each, open total 26-27. No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row,
  so those legs are NIC (ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob, ancestry, single-commit
  negative for FIX on main); (3) decode both row ids and compute every leg with
  stdlib `datetime`; (4) price sweep position and the study-row shape (no pin
  test, freshness applies); (5) run the freshness tool on the subject file;
  (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness
  tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git9's subject row `t_26121307173829576c` — the SL-GOAL study row that
landed `studies/git9-wave269-landing-1213.md` (the cycle269 replacement study
of the SL-PLAN round 43 areas C D planner row) — was flipped done on the hub at
2026-12-13T09:15:33Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land
teach the fleet?

Answer: READY->LANDED is a bracket [239, 7075] s, not a point, because this
allocation quotes no SEEN/READY second for git9 — only the filing instant
(07:17:38Z, D) and the hub flip (09:15:33Z, B) bound it, with the landed
commit (09:11:34Z, M) splitting the upper half into commit->flip 239 s and the
lower half into filed->commit 6836 s. The landed commit (`0dcb0d5`) carries the
bytes and is an ancestor of HEAD/origin/main, and its blob `82c782a` is
byte-identical in HEAD (PASS-EQUIV holds), so this row's study bytes are still
what the tree carries. First-try is a bounded positive at row level on main
(one landed commit names the row; no FIX commit and no FIX note is relayed).
The subject row is a study row, not a code build, so there is no pin test and
no rule to re-stamp; the freshness window does apply to its payload and that
payload passes it (dated=23, oldest 2026-12-08).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:38Z (D, row-id decode `t_26121307173829576c`; the payload itself records the same decode at `studies/git9-wave269-landing-1213.md:4`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_26121307173829576c` ref survives in this clone (`git for-each-ref | grep 26121307173829576c` -> 0 lines, M); the landed commit `0dcb0d5` (09:11:34Z) is the upper bound for READY
- Landed commit `0dcb0d5`: 2026-12-13T09:11:34Z (M, committer 2026-12-13T04:11:34-05:00, parent `edb905f`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:33Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:14Z (D, row-id decode `t_261213091914a9e71b`)
- Sweep neighbours in the same pass: `edb905f` (git4) 09:11:31Z -> `0dcb0d5` (git9, subject) 09:11:34Z -> `07e9774` (git10) 09:11:37Z (M, three commits in 6 s); commit->done for the three: 239 / 239 / 238 s (git4 done 09:15:30Z, git9 done 09:15:33Z, git10 done 09:15:35Z — B dones)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== origin/main, committer 2026-12-13T09:55:43Z); wall freeze by `date -u` 2026-12-13T10:47:09Z
- Subject payload freshness: `studies/git9-wave269-landing-1213.md` dated=23, oldest=2026-12-08, reference=2026-12-13, exit 0 (M, this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:38Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`; same decode recorded in the payload at `studies/git9-wave269-landing-1213.md:4`) | Filing instant; the filed->done leg below | When git9 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `0dcb0d5` (09:11:34Z) is the upper bound for READY | That any quoted READY second would resolve here; no `burst/t_26121307173829576c` ref survives in this clone |
| E6 | Landed commit = pushed tip | `0dcb0d570d1a1a14fa7ed12577053daec3baeb66`, committer 2026-12-13T09:11:34Z, parent `edb905f`, 1 file +199, blob `82c782a` for `studies/git9-wave269-landing-1213.md`, ancestor of HEAD and of origin/main | M | The content the sweep carried; position input for E9; subject of the study payload | The push second itself; the builder's pre-rebase bytes |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:33Z | B | Flip instant; filed->done 7075 s (D); commit->flip 239 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `0dcb0d5`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_26121307173829576c` = exactly 1 commit (`0dcb0d5`); brief relays no FIX for git9 | M (landed side) + B (no FIX relayed), bounded positive | One landed object names the row; no second squash or FIX-shaped subject exists in the clone; the landed diff is a 199-line study (no code) | A per-row first-try verdict for the hub chain: builder objects for READY are NIC, so a hub FIX with no git trace would be invisible here |
| E9 | Sweep neighbours in the same pass | `edb905f` (git4) 09:11:31Z -> `0dcb0d5` (git9) 09:11:34Z -> `07e9774` (git10) 09:11:37Z; hub dones 09:15:30Z (git4) / 09:15:33Z (git9) / 09:15:35Z (git10) | M (commits) + B (dones) | One lander pass landed three study rows in a consecutive commit chain: commits span 6 s, this row second in commit order; commit->done 239 / 239 / 238 s | The hub flip order beyond these three (only these dones are quoted in this allocation); any per-seat speed (only git9's filing instant is known) |
| E10 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27; this row filed 09:19:14Z | B + D | Seat zeroed; probes at +54 s / +72 s / +89 s after this row's flip (cohort context, not this row's life); refill filed +221 s after the flip, +132 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | PASS-EQUIV of the payload | HEAD blob for `studies/git9-wave269-landing-1213.md` = `82c782a`, byte-identical to the landed blob | M | This row's bytes are still what HEAD carries; no later renewal re-stamped the file | Whether any later row edited the file in a non-renewal way (only the blob equality is measured) |
| E12 | Subject payload freshness | `studies/git9-wave269-landing-1213.md`: dated=23, oldest=2026-12-08, reference 2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Method sources older than 2 years (none here); whether the payload's conclusions remain valid |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:38Z -> 09:11:34Z | **6836** |
| landed commit -> hub LANDED | 09:11:34Z -> 09:15:33Z | **239** |
| filed -> LANDED (total) | 07:17:38Z -> 09:15:33Z | **7075** (6836 + 239, identity closes) |
| READY -> LANDED (bracket) | (07:17:38Z, 09:11:34Z] -> 09:15:33Z | **[239, 7075]** |
| READY -> landed commit (bracket) | (07:17:38Z, 09:11:34Z] -> 09:11:34Z | **[0, 6836]** |
| sweep: git4 commit -> subject commit | 09:11:31Z -> 09:11:34Z | **3** |
| sweep: subject commit -> git10 commit | 09:11:34Z -> 09:11:37Z | **3** |
| commit->done: git4 / git9 / git10 | 09:11:31/34/37Z -> 09:15:30/33/35Z | **239 / 239 / 238** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:33Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **54 / 72 / 89** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:14Z | **132** |
| LANDED -> this row filed | 09:15:33Z -> 09:19:14Z | **221** |

filed->commit is 6836 / 7075 = 96.6% of filed->LANDED; commit->flip is 239 /
7075 = 3.4%. READY is unquoted, so the 7075 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". The subject payload
remains current to HEAD (blob `82c782a`), unlike the C13 renewal rows where each
renewal re-stamps the same file and breaks PASS-EQUIV.

## Findings

1. **PASS-EQUIV holds for this row: `0dcb0d5` blob `82c782a` == HEAD blob
   `82c782a` for `studies/git9-wave269-landing-1213.md`.** The row's bytes are
   still what the tree carries, and `0dcb0d5` is an ancestor of HEAD and
   origin/main, so what HEAD carried at land time is what this row landed. This
   is the positive counterpart to the renewal-churn case (git4's
   `70d007e9` -> `00813ea1`): a study row's payload is not re-stamped by a later
   row, so its blob stays current (E6, E11).

2. **READY->LANDED is a bracket here [239, 7075] s, not a point.** This
   allocation quotes no SEEN/READY second for git9; the filing instant
   (07:17:38Z) and the hub flip (09:15:33Z) bound it, with the landed commit
   (09:11:34Z) splitting the upper half into commit->flip 239 s and the lower
   half into filed->commit 6836 s. Quoting wave246's READY for this row, or
   borrowing a neighbour's READY, would invent a number. The grade travels with
   the allocation line, not with the wave (E5, E7).

3. **First-try is a bounded positive on the landed side.** Exactly one commit in
   the clone names `t_26121307173829576c`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E8).

4. **96.6% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6836 s against commit->flip 239 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/
   SEEN/READY second (E12).

5. **The total 7075 s equals the git22 sibling's total 7075 s, and the equality
   is a coincidence of a 5 s-shifted pair, not a wave invariant.** git22 was
   filed 07:17:43Z and flipped 09:15:38Z; git9 was filed 07:17:38Z and flipped
   09:15:33Z. Both differ by exactly 5 s at each end, so both totals close at
   7075 s while their interiors differ (filed->commit 6836 s here vs 6838 s
   there; the landing commits differ by 7 s: 09:11:34Z vs 09:11:41Z). Reading
   equal totals as a shared wait would hide a per-row offset that the
   two-leg split exposes (E6, E7, E9).

6. **The lander landed this row second in a three-commit consecutive pass.**
   Parent chain `edb905f` (git4, 09:11:31Z) -> `0dcb0d5` (git9, 09:11:34Z) ->
   `07e9774` (git10, 09:11:37Z); commits span 6 s, 3 s apart each, commit->done
   239 / 239 / 238 s — a 1 s spread across the three flips. In a sweep,
   seconds-level lag differences measure pass position, not builder or lander
   speed (E9).

7. **Zero->refill is short here: flip 09:15:33Z -> probes OPEN=0 at +54 s /
   +72 s / +89 s -> this fill19d row filed at +221 s (+132 s after probe 3).**
   The probe->filing leg is the queue metric, independent of the subject row's
   life (E10). Probe spacings 18 s and 17 s; three probes, not two.

8. **The subject payload passes the freshness tool, so the study's own sources
   are inside the 60-day window.** dated=23, oldest=2026-12-08, reference
   2026-12-13, exit 0. A study row's payload is a dated artefact, not a rule,
   so the freshness window applies to it; this one clears it (E12, E11).

9. **The provenance chain is three hops tall, and each hop was landed by a
   different row.** This row (fill19d study) audits the payload
   `studies/git9-wave269-landing-1213.md` (fill19b study, landed `0dcb0d5`
   09:11:34Z), whose own subject is the SL-PLAN round 43 areas C D planner row
   `t_261213064640d09d3f` (landed `59eb6f1` 06:56:33Z, payload
   `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` consumed by Feed
   commit `2502b7b` 305 s later) — all recorded in-tree at
   `studies/git9-wave269-landing-1213.md:4,36,38,71`. Each hop keeps its own row
   id, its own commit and its own freeze; pooling them into one "git9 landing"
   would misdate every hop (E6, E8).

10. **A study row has no pin test and no rule to re-stamp.** Its "build" is a
    markdown file; first-try is a row-level verdict on main only, and the
    freshness + full-suite checks are the only automated guards. The suite
    cannot tell whether the study's conclusions are right, only that its
    sources are dated and its file parses (E8, E12).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads
passed; wave254's SL-PLAN subject passed all three,
`studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `0dcb0d570d1a1a14fa7ed12577053daec3baeb66` (landed commit, E6) | YES | YES (`studies/git9-wave269-landing-1213.md`) | YES (subject `t_26121307173829576c`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh
clone, while the landed commit always does. This row cannot even be graded on
the READY side because no sha was relayed; the landed commit is the only
machine-checkable object, and it is not the READY sha.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M**
= measurable for the next similar wave; **D** = decidable from records today; **C**
= cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break
on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — finish wave240 rule 1 on the legs still missing for every study row: relay claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY at/by/sha, and the LANDED sha/at in every allocation line.** This allocation adopted none of those legs for git9 (E1-E5); wave246 adopted only the READY leg; wave249 adopted none. 96.6% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 6836 s vs 239 s (F2). Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State sweep position and the span difference before any per-seat lag comparison — and never equate two totals that differ only by an offset at both ends.** Three commits in 6 s, this row second in commit order, commit->done spread 1 s (E9). This row's total 7075 s equals git22's 7075 s only because both ends shifted by 5 s (F5); the interiors differ (6836 vs 6838 s, commits 7 s apart). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep PASS-EQUIV as a row-level check, and state whether the payload is a study or a renewal.** This row's blob `82c782a` is unchanged in HEAD (F1); git4's `70d007e9` was re-renewed to `00813ea1`. A study row's bytes stay current; a renewal row's do not. Conflating the two would make PASS-EQUIV a false negative on renewals and a false positive on stale studies. | 3 | 4 | 5 | 4 | 4 | **20** |
| 5 | **Track probe->refill as a queue metric, separate from any subject row's life.** Flip 09:15:33Z -> probes at +54/+72/+89 s -> refill filed +221 s; probe spacings 18 s and 17 s (F7). The probe->filing leg measures the queue, not the row; reporting it as row life would misattribute 3% of the work. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — finish wave240 rule 1 on the legs still missing.**
This wave relays no claim/mirror/SEEN/READY/LANDED-sha seconds at all for git9
(E1-E5); without them 96.6% of row life stays one opaque pre-commit block.
Lesson 2 is the reporting discipline that makes lesson 1's legs usable; lesson 3
is the comparison guard (offset-shifted totals and sweep position). Lessons 4
and 5 are measurement hygiene for study rows and queue timing respectively.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 7075 s total and the probe
  offsets inherit that error. Mitigation: every interval above is labelled by
  tier and the bracket is shown as a range, not a point.
- First-try is a row-level verdict on main only. A hub-side FIX note with no
  new commit, or a retry inside a pruned branch, would be invisible to
  `git log --all --grep`. Mitigation: the verdict is stated as bounded, and
  the READY sha (if relayed later) is the object that would falsify it.
- The subject row is a study row, so there is no pin test and no rule to
  re-stamp. The only automated guards are the freshness tool (exit 0 here) and
  the full suite; neither checks whether the study's conclusions are correct.
  Mitigation: the ranked winner (lesson 1) is about making the chain
  falsifiable, not about validating conclusions.
- The pre-existing `opencode.json` modification is harness-written environment
  config present before this row's first edit; it is outside this row's brief
  and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git9 subject `t_26121307173829576c` done 09:15:33Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; other open rows listed in brief | 2026-12-13 | data (0d) | E7, E9, E10, E12 |
| S2 | Landed commit `0dcb0d570d1a1a14fa7ed12577053daec3baeb66` and sweep neighbours `edb905f` (git4), `07e9774` (git10); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F5 |
| S3 | Subject payload `studies/git9-wave269-landing-1213.md` (landed blob `82c782a`, +199 lines) and its freshness result (dated=23, oldest 2026-12-08, exit 0) | 2026-12-13 | tool (0d) | E1, E6, E11, E12, F1, F8 |
| S4 | Sibling `studies/git22-wave279b-landing-1213.md` (2026-12-13, landed fill19d) — same-round bracket discipline, sweep-position pricing, READY-sha hygiene scan | 2026-12-13 | tool (0d) | F2, F5, lessons 1-5 |
| S5 | Sibling `studies/git4-wave269-landing-1213.md` (2026-12-13) — same wave, tier discipline, offset pricing | 2026-12-13 | tool (0d) | F2, lessons 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit `d5cdeba` 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit `2bc5454` 2026-12-09 | 2026-12-09 | tool (4d) | E8, Risks |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit `ba08c52` 2026-12-11 | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit `1a4a4c6` 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | Nested subject chain recorded in the payload: SL-PLAN row `t_261213064640d09d3f`, landed `59eb6f1` 06:56:33Z, payload consumed by Feed commit `2502b7b` 305 s later (`studies/git9-wave269-landing-1213.md:4,36,38,71`) | 2026-12-13 | tool (0d) | F9 |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest dated line 2026-12-08, the payload's freshness `oldest=`
relay in E12/F8/S3); S11 is proven math, named and excluded per the brief.

## CHECK output

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave279b-landing-1213.md
41
$ python3 tools/study_freshness_check.py studies/git9-wave279b-landing-1213.md
studies/git9-wave279b-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
exit=0
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 105.69s (0:01:45)
```