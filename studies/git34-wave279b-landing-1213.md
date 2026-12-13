# git34 wave279b landing 1213: subject row t_26121306384704584b done 2026-12-13T09:16:02Z — READY->LANDED bracket [227, 9435] s (READY NIC), commit 1987c9a at 09:12:15Z, green-check freeze 08:41:10Z, landing study fill11b payload 391 lines, builder sha d4ac7bb unresolved

Study date: 2026-12-13

Slug: `git34-wave279b-landing-1213` · Seat: git34 · This row: `t_2612130919335c06a7` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:33Z by row-id decode) · Subject row: `t_26121306384704584b` (SL-GOAL fill11b; hub done 2026-12-13T09:16:02Z per this row's brief allocation) · Landed commit in clone: `1987c9a373547cf1ea2f24d7fe61767907a2d162` (git-measured this run; ancestor of HEAD and of origin/main; blob `86ed7f05` equals HEAD's blob for `studies/git34-wave267-landing-1212.md`)

FILES: studies/git34-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git34-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git34-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject
payload `studies/git34-wave267-landing-1212.md` (blob `86ed7f05`) is
the landed work being audited, not a collision. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git30-wave279b-landing-1213.md:22`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git34-wave279b-landing-1213.md` auditing seat git34's
  just-landed row `t_26121306384704584b` (done 2026-12-13T09:16:02Z, zeroing the
  seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git34-wave267-landing-1212.md` (2026-12-13, the landed payload of this row)
  and the latest cut `studies/git30-wave279b-landing-1213.md` (2026-12-13). Gaps only
  this file fills: (1) this allocation quotes no claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN or READY second for git34, so READY->LANDED is a bracket [227, 9435] s here, not
  a point — the wave267 study's validated stamp (06:25:16Z) belongs to the *audited* row
  (t_261213061408ef4e01), not to this subject row, and must not be borrowed; (2) the
  landed study quotes a green CHECK output freeze at 08:41:10Z (tier A/P) but no red-check
  freeze, so the red-check leg is NIC and the green freeze is a separate tier-A freeze,
  never pooled into a red-check claim; (3) the landed study's READY section names a
  candidate READY sha `d4ac7bb` that does *not* resolve in this clone (exit 128) and no
  `burst/t_26121306384704584b` ref survives, so there is no branch-tip candidate at all —
  distinct from git30's resolving `a987ceb`; (4) the subject row is a landing study
  (fill11b) whose landed diff is one new studies file (+391), so first-try is a bounded
  negative at row level on main and no FIX round is named in the brief.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main, committer
  2026-12-13T09:55:43Z). Git (tier M): landing commit `1987c9a`
  (author == committer, 2026-12-13T09:12:15Z; parent `609e971`; 1 file, +391, file
  `studies/git34-wave267-landing-1212.md`; blob `86ed7f05` equals HEAD's blob for that
  path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the
  subject row id; no `burst/t_26121306384704584b` ref survives). Brief relays (tier B):
  subject done 09:16:02Z; leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z,
  OPEN=0 each, open total 26-27; scoped landed (cycle279b context) as relayed. In-blob
  (tier A/P, text inside the landed blob): green CHECK output freeze 08:41:10Z; READY
  section names branch `burst/t_26121306384704584b` and candidate sha
  `d4ac7bb2505e00781781c97a745e47e3141068f9` (does not resolve, exit 128), subject
  landed sha `53716bfe10f7d4d3a696a2be3481b0c418c67fe7` (resolves, exit 0), suite
  `5093 passed, 4 skipped, 312 xfailed`. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN or READY second is quoted for this row, so those legs are NIC (ordering only).
  Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (mixed pass 09:11:51-09:12:26Z)
  and the zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief
  CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git34's subject row `t_26121306384704584b` — the SL-GOAL row that landed the
fill11b study `studies/git34-wave267-landing-1212.md` — was flipped done on the hub at
2026-12-13T09:16:02Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach
the fleet?

Answer: READY->LANDED is a bracket [227, 9435] s, not a point, because this
allocation quotes no SEEN/READY second for git34 — only the filing instant
(06:38:47Z, D) and the hub flip (09:16:02Z, B) bound it, with the landed commit
(09:12:15Z, M) splitting the upper half into commit->flip 227 s and the lower half
into filed->commit 9208 s. The landed commit (`1987c9a`) carries the bytes and is
blob-equal to HEAD; the in-blob green CHECK freeze sits at 08:41:10Z (A/P), 7343 s
after filing and 1865 s before the landed commit, but it is a green check, not a READY
note and not a red check. The in-blob READY candidate sha `d4ac7bb` does not resolve in
this clone (exit 128) and no `burst/t_26121306384704584b` ref survives, so there is
no branch-tip candidate to narrow the bracket. First-try is a bounded negative at row
level on main (one landed commit names the row); no FIX note is quoted in the chain.
97.7% of row life is pre-commit and still unstamped in its interior. The lander took
this row 8th in a mixed twelve-commit pass spanning 35 s, with a 227 s flip leg that is
2.4% of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:38:47Z (D, row-id decode `t_26121306384704584b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row in the brief (B/NIC); the
  landed study's own READY section names branch `burst/t_26121306384704584b` and
  candidate sha `d4ac7bb2505e00781781c97a745e47e3141068f9`, which does not resolve in
  this clone (exit 128); no `burst/t_26121306384704584b` ref survives, so there is no
  branch-tip candidate for the READY sha
- In-blob red CHECK of landed study: no red-check freeze quoted (stand-down check records
  only "absent (exit 1)" with no timestamp) (B/NIC)
- In-blob CHECK output (green) freeze of landed study: 2026-12-13T08:41:10Z (A/P, text
  inside the landed blob, `studies/git34-wave267-landing-1212.md` §CHECK output; suite
  `5093 passed, 4 skipped, 312 xfailed`)
- Landed commit `1987c9a`: 2026-12-13T09:12:15Z (M, committer 2026-12-13 04:12:15 -0500,
  parent `609e971`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:16:02Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each,
  open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:33Z (D, row-id decode `t_2612130919335c06a7`)
- Mixed pass: 12 commits, 2026-12-13T09:11:51Z-09:12:26Z (M); this row's subject is 8th
  at 09:12:15Z
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main,
  committer 2026-12-13T09:55:43Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: cycle279b context as relayed in the brief (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **P** = quoted by a landed file in this clone;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled; **V** = validation of a B relay
against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:38:47Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git34 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row in the brief | B/NIC + A candidate + M negative | The landed study's own READY section names branch `burst/t_26121306384704584b` and candidate sha `d4ac7bb` (does not resolve, exit 128); no `burst/t_26121306384704584b` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `1987c9a` (09:12:15Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row in the brief and no burst branch survives |
| E6 | In-blob red CHECK of landed study | no red-check freeze quoted (stand-down check records only "absent (exit 1)") | B/NIC | Ordering only | A red-check freeze; no red-check second is carried for this row |
| E7 | In-blob CHECK output (green) freeze of landed study | 2026-12-13T08:41:10Z (`studies/git34-wave267-landing-1212.md` §CHECK output) | A/P | Work (green CHECK before commit) had completed by 08:41:10Z; filed->freeze 7343 s; suite `5093 passed, 4 skipped, 312 xfailed` | The red-check freeze; the exact READY second; the freeze is a green check, not a red check |
| E8 | Landed commit = pushed tip | `1987c9a373547cf1ea2f24d7fe61767907a2d162`, committer 2026-12-13T09:12:15Z, parent `609e971`, author == committer, 1 file +391, ancestor of HEAD and of origin/main, blob `86ed7f05` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T09:16:02Z | B | Flip instant; filed->done 9435 s (D); commit->flip 227 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `1987c9a`, E8) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_26121306384704584b` = exactly 1 commit (`1987c9a` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single new studies file (+391) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E11 | Sweep neighbours in the same pass (mixed, 09:11-09:12 window) | git1 `14da9bf` 09:11:51Z, git2 `be12e18` 09:11:53Z, git37 `2317cfb` 09:12:01Z, git35 `fdd0a65` 09:12:04Z, git39 `6c58881` 09:12:07Z, git32 `0daa7d5` 09:12:09Z, git36 `609e971` 09:12:11Z, git34 `1987c9a` 09:12:15Z, git31 `e5f6861` 09:12:18Z, git38 `8777239` 09:12:21Z, git2 rebrief `93f1a63` 09:12:24Z, git33 `3ab064f` 09:12:26Z | M | Twelve commits in 35 s, this row 8th in commit order; git order is the pass order over the mixed window | The hub flip order for the other eleven (only git34's done second is quoted in this allocation); any per-seat speed (only git34's filing instant is known); the window mixes fill11b, fill15b, fill1b and rebrief rows, so it is not a single allocated sweep |
| E12 | Zero-open probe + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27; this row filed 09:19:33Z | B + D | Seat zeroed; probes at +25 s / +43 s / +60 s after the flip; refill filed +211 s after the flip, +151 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E13 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill11b), 391 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git34; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> in-blob green CHECK freeze | 06:38:47Z -> 08:41:10Z | **7343** |
| in-blob green CHECK freeze -> landed commit | 08:41:10Z -> 09:12:15Z | **1865** |
| filed -> landed commit | 06:38:47Z -> 09:12:15Z | **9208** |
| landed commit -> hub LANDED | 09:12:15Z -> 09:16:02Z | **227** |
| filed -> LANDED (total) | 06:38:47Z -> 09:16:02Z | **9435** (9208 + 227, identity closes) |
| READY -> LANDED (bracket) | (06:38:47Z, 09:12:15Z] -> 09:16:02Z | **[227, 9435]** |
| READY -> landed commit (bracket) | (06:38:47Z, 09:12:15Z] -> 09:12:15Z | **[0, 9208]** |
| sweep: git34 commit -> next commit (git31) | 09:12:15Z -> 09:12:18Z | **3** |
| sweep: previous commit (git36) -> git34 commit | 09:12:11Z -> 09:12:15Z | **4** |
| pass span: first -> last commit | 09:11:51Z -> 09:12:26Z | **35** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:16:02Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **25 / 43 / 60** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:33Z | **151** |
| LANDED -> this row filed | 09:16:02Z -> 09:19:33Z | **211** |

filed->commit is 9208 / 9435 = 97.6% of filed->LANDED; commit->flip is 227 / 9435 = 2.4%.

READY is unquoted, so the 9435 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket. The in-blob green CHECK freeze (08:41:10Z) sits 7343 s after
filing and 1865 s before the landed commit; it is a green check, not a red check and
not a READY note, and is not asserted as either. The wave267 study's validated stamp
(06:25:16Z) prices the *audited* row (t_261213061408ef4e01), not this subject row,
and is not borrowed for it.

## Findings

1. **PASS-EQUIV holds for the landed squash: `1987c9a` blob == HEAD blob for
   `studies/git34-wave267-landing-1212.md` (`86ed7f05` both sides) and
   `1987c9a` is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E8, E9).

2. **READY->LANDED is a bracket here [227, 9435] s, not a point — and the wave267
   study's point discipline must not be borrowed for it.** That study's validated stamp
   (06:25:16Z) belongs to the audited row `t_261213061408ef4e01`, not to this subject
   row; this allocation quotes no SEEN/READY second for git34. Quoting one form for both
   rows, or borrowing a neighbour's SEEN+READY for this row, would invent a number. The
   grade travels with the allocation line, not with the wave (E5, E9). Worse, no burst
   branch survives here, so there is not even a branch-tip candidate to narrow the bracket.

3. **No renewal commit exists for this row: `git log --all --grep=t_26121306384704584b`
   returns exactly one commit, and no `burst/t_26121306384704584b` ref survives.**
   Unlike a subject that carried a renewal commit with identical bytes on the burst
   branch, this row's single commit is both the only and the landed one. The lander
   took `1987c9a` (09:12:15Z) with no sibling to compare. This is a measured instance
   of a row whose branch was pruned or never persisted, so the readiness half cannot
   be re-derived from git at all (E5, E8).

4. **The in-blob READY candidate sha `d4ac7bb` does not resolve in this clone (exit 128),
   unlike git30's `a987ceb` (exit 0).** This is a measured instance where the landed
   study names a READY sha that is absent from the clone: no `burst/t_26121306384704584b`
   ref survives and `cat-file -t d4ac7bb` fails. A resolve failure is not a disproof of
   the sha's role, but it does mean the sha cannot be tested here, and the bracket
   cannot be narrowed from git (E5, E8). This is a new failure mode for lesson 1's scope:
   a row with no surviving branch has no candidate at all, and a row whose named candidate
   does not resolve has a candidate that cannot be tested.

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_26121306384704584b`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E10).

6. **97.6% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 9208 s against commit->flip 227 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E13). The in-blob
   green CHECK freeze (08:41:10Z) is 7343 s into that leg and is a green check, not a
   READY note.

7. **The lander took this row 8th in a mixed twelve-commit pass spanning 35 s.**
   Commits 09:11:51Z to 09:12:26Z span 35 s; this row at 09:12:15Z. The window mixes
   fill11b (git34, git37), fill15b (git31, git32, git33, git35, git36, git38, git39),
   fill1b (git1, git2) and a rebrief (git2), so it is not a single allocated sweep
   and second-level lag differences measure pass position, not builder or lander speed
   (E11).

8. **Zero->refill measured again, with a flip->probe leg of 25 s.** Flip 09:16:02Z ->
   probes OPEN=0 at +25 s / +43 s / +60 s -> this fill19d row filed at +211 s
   (+151 s after probe 3). The probe->filing leg is the queue metric, independent of
   the subject row's life (E12). The probe spacing here is 18 s and 17 s, tighter than
   the 57 s / 70 s of the 07:14-07:16 wave but matching the 09:14-09:16 wave.

9. **The subject row is a landing study, not a kit build or a planner.** It landed a
   391-line study file (`studies/git34-wave267-landing-1212.md`) in a single commit;
   the diff is +391 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E13).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last six waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave's named candidate sha `d4ac7bb` does not resolve (exit 128) and no burst branch survives, so there is no candidate to test at all for this row (E5, F4); prior waves' `4f2bf92` (exit 128), `2574ac4` (exit 128) and wave249's 0 of 20 honest would be red; git30's `a987ceb` (exit 0) would be green. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; green on `a987ceb`/`1987c9a`, red on `d4ac7bb`/`4f2bf92`; treat absence of a quote and a non-resolving named sha as separate, reportable states, never as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git34 (E13); wave269 adopted only the READY leg; wave249 adopted none. 97.6% of row life is pre-commit (F6); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 9208 s vs 227 s (F2); on the wave269 subject 6784 s vs 226 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twelve commits in 35 s, this row 8th in commit order (E11). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. Note the window mixes four task families, so position is within the pass, not within one allocated sweep. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +25 s / +43 s / +60 s, refill filed +151 s after probe 3 (E12); three probes 18 s and 17 s apart. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after six measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing, never
quoted, or named but unresolvable; only the resolve+tree+row check makes the chain
falsifiable in CI instead of in studies. This wave adds a new failure mode to lesson 1's
scope: a row whose named candidate does not resolve (`d4ac7bb`, exit 128) has a candidate
that cannot be tested, and a row with no surviving branch has no candidate at all. Lesson 2
is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 9435 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (9208 s,
  9435 s, 211 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git. The named candidate
  `d4ac7bb` does not resolve (exit 128) and cannot be tested here.
- The landed study quotes no red-check freeze for itself; the only in-blob freeze is the
  green CHECK output at 08:41:10Z (E7). The filed->green-check leg (7343 s) and the
  green-check->commit leg (1865 s) inherit that limit (F6).
- The 9208 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s apart); no
  absolute board count is claimed. Scoped landed is brief-tier and is cited, not
  measured.
- The mixed 09:11-09:12 window is not a single allocated sweep; position is priced
  inside that pass only, and the window mixes four task families.
- The wave267 study's validated stamp (06:25:16Z) prices the audited row, not this
  subject row, and is deliberately not borrowed (F2).
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources (S11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git34 subject `t_26121306384704584b` done 09:16:02Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; other open rows (burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 623e0cfd6b36; lander swept 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain claimed) | 2026-12-13 | data (0d) | E9, E11, E12, E13 |
| S2 | Landed commit `1987c9a373547cf1ea2f24d7fe61767907a2d162` and mixed-pass neighbours `14da9bf` (git1), `be12e18` (git2), `2317cfb` (git37), `fdd0a65` (git35), `6c58881` (git39), `0daa7d5` (git32), `609e971` (git36), `e5f6861` (git31), `8777239` (git38), `93f1a63` (git2 rebrief), `3ab064f` (git33); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E8, E10, E11, F1, F3, F4, F7 |
| S3 | In-blob READY section and §CHECK output of `studies/git34-wave267-landing-1212.md` (blob `86ed7f05`): green CHECK output freeze 08:41:10Z (§CHECK output), branch `burst/t_26121306384704584b`, candidate sha `d4ac7bb2505e00781781c97a745e47e3141068f9` (does not resolve, exit 128), subject landed sha `53716bfe10f7d4d3a696a2be3481b0c418c67fe7` (resolves, exit 0), suite `5093 passed, 4 skipped, 312 xfailed`, READY note (§READY) | 2026-12-13 | tool (0d) | E5, E7, E10, F4, F6, F9 |
| S4 | Subject payload `studies/git34-wave267-landing-1212.md` (blob `86ed7f05`) — the landed fill11b study, +391 | 2026-12-13 | tool (0d) | E8, E13, F9 |
| S5 | Sibling `studies/git34-wave267-landing-1212.md` — same seat, the landed payload this row audits; validated-stamp discipline and two-leg decomposition | 2026-12-13 | tool (0d) | F2, F3, F5, lesson 3 |
| S6 | Sibling `studies/git30-wave279b-landing-1213.md` — same wave, bracket-vs-point discipline, resolving candidate sha `a987ceb`, sweep-FIFO method | 2026-12-13 | tool (0d) | F2, F4, lesson 1, lesson 3 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F6, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E9, E10 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git34-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave279b-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121306384704584b --oneline` (1 line: `1987c9a` on main/HEAD); `git rev-parse 1987c9a:studies/git34-wave267-landing-1212.md` == `git rev-parse HEAD:studies/git34-wave267-landing-1212.md` (both `86ed7f05...`); `git merge-base --is-ancestor 1987c9a HEAD` (exit 0); `git for-each-ref | grep 261213063847` (empty — no burst branch survives); `git cat-file -t d4ac7bb2505e00781781c97a745e47e3141068f9` (exit 128 — does not resolve)

## CHECK output (measured, not claimed; freeze `date -u` after this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave279b-landing-1213.md
(PENDING)

$ python3 tools/study_freshness_check.py studies/git34-wave279b-landing-1213.md
(PENDING)

$ git log --all --grep=t_26121306384704584b --oneline
1987c9a SL-GOAL study git34-wave267-landing-1212 [fill11b] (burst agent git34, row t_26121306384704584b)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 1987c9a:studies/git34-wave267-landing-1212.md ; git rev-parse HEAD:studies/git34-wave267-landing-1212.md
86ed7f05933e68fe7aff523cf0595f5dfe35a9c6
86ed7f05933e68fe7aff523cf0595f5dfe35a9c6
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 1987c9a HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 261213063847 || echo "none"
none
# no burst branch survives

$ git cat-file -t d4ac7bb2505e00781781c97a745e47e3141068f9 2>&1; echo exit=$?
fatal: git cat-file: could not get object info
exit=128
# in-blob candidate READY sha does not resolve (exit 128)

$ python3 -m pytest -q
(PENDING)
```

## READY

READY: branch `burst/t_2612130919335c06a7` @ (HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `1987c9a373547cf1ea2f24d7fe61767907a2d162` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git34-wave279b-landing-1213.md (new — this file only)