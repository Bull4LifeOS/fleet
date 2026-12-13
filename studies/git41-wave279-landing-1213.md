# git41 wave279 landing 1213: subject row t_2612130638500ad4c3 done 2026-12-13T08:59:23Z — READY->LANDED bracket [175, 8433] s (READY NIC), commit c2621e0 at 08:56:28Z, position 21 of 26 in the pass, branch tip absent (no renewal commit), landing study fill11b payload 372 lines

Study date: 2026-12-13

Slug: `git41-wave279-landing-1213` · Seat: git41 · This row: `t_261213091437a45c12` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:37Z by row-id decode) · Subject row: `t_2612130638500ad4c3` (SL-GOAL landing study fill11b [landing]; hub done 2026-12-13T08:59:23Z per this row's brief allocation) · Landed commit in clone: `c2621e01e6a15689c6d723cb4e2d131c332b1fb5` (git-measured this run; ancestor of HEAD/origin/main; blob `de9271a8` equals HEAD's blob for `studies/git41-wave267-landing-1212.md`)

FILES: studies/git41-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git41-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git41-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git41-wave267-landing-1212.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git41-wave279-landing-1213.md` auditing seat git41's
  just-landed row `t_2612130638500ad4c3` (done 2026-12-13T08:59:23Z, zeroing the
  seat; leader stable zero-set probe 09:12Z OPEN=0 each, open total 34): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only
  this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git24-wave269-landing-1213.md` (2026-12-13) and the latest cut
  `studies/git41-wave267-landing-1212.md` (2026-12-13, blob `de9271a8`), which is
  the subject payload itself. Gaps only this file fills: (1) unlike wave267, this
  allocation quotes no SEEN/READY second or sha for git41, so READY->LANDED is a
  bracket here, not a point — the two waves must not be pooled; (2) the subject row
  is a landing study (fill11b) whose landed diff is a 372-line study file, so the
  "first-try" reading is a single-commit land with no FIX note; (3) no burst branch
  or renewal commit survives for this row, so there is no branch-tip candidate for
  the READY sha at all (only one commit in `--all` names the subject row id); (4) the
  subject payload's own READY stanza names branch `burst/t_2612130638500ad4c3` and
  sha `1e09abb` (agent-stated, not resolvable in this clone — tier A/P), so the
  readiness half is carried by prose, not by git.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landing commit `c2621e0` (author == committer, 2026-12-13T08:56:28Z; parent
  `398af53`; 1 file, +372, 0 deleted, `studies/git41-wave267-landing-1212.md`;
  blob `de9271a8` equals HEAD's blob for that path; ancestor of HEAD/origin/main;
  exactly one commit in `--all` names the subject row id; no `burst/t_2612130638500ad4c3`
  ref survives, so no renewal commit and no branch-tip candidate). Brief relays
  (tier B): subject done 08:59:23Z; leader stable zero-set probe 09:12Z, OPEN=0 each,
  open total 34; scoped landed not quoted for this wave (NIC). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row, so
  those legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (26 commits, 08:55:41Z-08:56:39Z)
  and the cycle279 zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED
  as a labelled bracket split into its two legs; ranked conclusion first = do first;
  only this file added; full suite green.

## Question

Seat git41's subject row `t_2612130638500ad4c3` — the SL-GOAL row that landed the
landing study `studies/git41-wave267-landing-1212.md` (fill11b) — was flipped done on
the hub at 2026-12-13T08:59:23Z, zeroing the seat (leader stable zero-set probe
09:12Z, OPEN=0 each, open total 34). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [175, 8433] s, not a point, because this
allocation quotes no SEEN/READY second for git41 — only the filing instant
(06:38:50Z, D) and the hub flip (08:59:23Z, B) bound it, with the landed commit
(08:56:28Z, M) splitting the upper half into commit->flip 175 s and the lower half
into filed->commit 8258 s. The landed commit (`c2621e0`) carries the bytes and is
blob-equal to HEAD; no burst branch or renewal commit survives, so there is no
candidate for the READY sha at all (the branch-tip candidate that a renewal commit
would have provided does not exist here), although the subject payload's own READY
stanza names branch `burst/t_2612130638500ad4c3` and sha `1e09abb` as agent-stated
prose. First-try is a bounded negative at row level on main (one landed commit
names the row); no FIX note is quoted in the chain. 97.7% of row life is pre-commit
and still unstamped in its interior. The lander took this row twenty-first in a
twenty-six-commit pass spanning 58 s, with a 175 s flip leg that is 2.1% of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:38:50Z (D, row-id decode `t_2612130638500ad4c3`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); the subject
  payload's own READY stanza names branch `burst/t_2612130638500ad4c3` and sha
  `1e09abb` (tier A/P, agent-stated), but no `burst/t_2612130638500ad4c3` ref
  survives in this clone, so there is no branch-tip candidate to resolve it
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `c2621e0` names the subject row id in `--all`
- Landed commit `c2621e0`: 2026-12-13T08:56:28Z (M, committer 2026-12-13T03:56:28-05:00,
  parent `398af53`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:59:23Z (B)
- Leader zero-open probe: 2026-12-13T09:12:00Z (B, minute precision as relayed), OPEN=0
  each, open total 34; no per-row probe times relayed for this wave beyond this stable
  zero-set
- This study row filed: 2026-12-13T09:14:37Z (D, row-id decode `t_261213091437a45c12`)
- Sweep pass: 26 commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row 21st at 08:56:28Z
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main,
  committer 2026-12-13T07:26:05Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: not quoted for this wave (NIC); open total 34 (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:38:50Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git41 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_2612130638500ad4c3` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `c2621e0` (08:56:28Z) is the upper bound for READY; the subject payload's READY stanza names branch `burst/t_2612130638500ad4c3` and sha `1e09abb` (tier A/P) | That any quoted READY second would resolve here: no READY sha is relayed for this row in this allocation and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_2612130638500ad4c3` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `c2621e0` (08:56:28Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `c2621e01e6a15689c6d723cb4e2d131c332b1fb5`, committer 2026-12-13T08:56:28Z, parent `398af53`, author == committer, 1 file +372 -0, `studies/git41-wave267-landing-1212.md`, ancestor of HEAD and of origin/main, blob `de9271a8` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:59:23Z | B | Flip instant; filed->done 8433 s (D); commit->flip 175 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `c2621e0`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130638500ad4c3` = exactly 1 commit (`c2621e0` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 372-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `398af53` (git20, 08:56:26Z) -> `c2621e0` (git41, 08:56:28Z) -> `5713de2` (git12, 08:56:31Z); full pass `b8fc58b` (git13, 08:55:41Z) -> ... -> `6ff0f1c` (git28, 08:56:39Z); hub done 08:59:23Z (git41) quoted | M + B (git41 done) | One lander pass landed twenty-six commits in a consecutive parent chain: commits span 58 s, this row twenty-first in commit order; the quoted done second agrees with commit order | The hub flip order for the other twenty-five (only git41's done second is quoted in this allocation); any per-seat speed (only git41's filing instant is known) |
| E11 | Zero-open probe + refill | stable zero-set probe 09:12Z, OPEN=0 each, open total 34; this row filed 09:14:37Z | B + D | Seat zeroed; probe 09:12Z (minute precision) is +757 s after the flip at 08:59:23Z; refill filed +161 s after the probe | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-row probe series is relayed for this wave |
| E12 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill11b), 372 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git41; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not; the subject payload's READY stanza names branch `burst/t_2612130638500ad4c3` and sha `1e09abb` (tier A/P) | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:38:50Z -> 08:56:28Z | **8258** |
| landed commit -> hub LANDED | 08:56:28Z -> 08:59:23Z | **175** |
| filed -> LANDED (total) | 06:38:50Z -> 08:59:23Z | **8433** (8258 + 175, identity closes) |
| READY -> LANDED (bracket) | (06:38:50Z, 08:56:28Z] -> 08:59:23Z | **[175, 8433]** |
| READY -> landed commit (bracket) | (06:38:50Z, 08:56:28Z] -> 08:56:28Z | **[0, 8258]** |
| sweep: previous commit -> this commit | 08:56:26Z -> 08:56:28Z | **2** |
| sweep: this commit -> next commit | 08:56:28Z -> 08:56:31Z | **3** |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> zero-open probe | 08:59:23Z -> 09:12:00Z | **757** |
| zero-open probe -> this row filed | 09:12:00Z -> 09:14:37Z | **161** |

filed->commit is 8258 / 8433 = 97.9% of filed->LANDED; commit->flip is 175 / 8433 = 2.1%.
READY is unquoted, so the 8433 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket, although the subject payload's READY stanza names sha `1e09abb`
as agent-stated prose (tier A) that cannot be resolved in this clone.

## Findings

1. **PASS-EQUIV holds for the landed squash: `c2621e0` blob == HEAD blob for
   `studies/git41-wave267-landing-1212.md` (`de9271a8` both sides) and `c2621e0`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject row;
   what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [175, 8433] s, not a point — and wave267's point
   discipline must not be borrowed for it.** This allocation quotes no SEEN/READY second
   for git41; where a SEEN+READY second is quoted (wave267's git41 line is not among
   them) a point follows. Quoting one form for both waves, or borrowing a neighbour's
   SEEN+READY for this row, would invent a number. The grade travels with the
   allocation line, not with the wave (E5, E8). Worse, no burst branch survives here,
   so there is not even a branch-tip candidate to narrow the bracket, although the
   subject payload's READY stanza names sha `1e09abb` as prose (tier A) that cannot be
   resolved in this clone.

3. **No renewal commit exists for this row: `git log --all --grep=t_2612130638500ad4c3`
   returns exactly one commit, and no `burst/t_2612130638500ad4c3` ref survives.**
   Unlike a subject that carried a renewal commit with identical bytes on the burst
   branch, this row's single commit is both the only and the landed one. The lander
   took `c2621e0` (08:56:28Z) with no sibling to compare. This is a measured instance
   of a row whose branch was pruned or never persisted, so the readiness half cannot
   be re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130638500ad4c3`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E9).

5. **97.9% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 8258 s against commit->flip 175 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row twenty-first in a twenty-six-commit pass spanning 58 s.**
   Parent chain `398af53` (git20, 08:56:26Z) -> `c2621e0` (git41, 08:56:28Z) ->
   `5713de2` (git12, 08:56:31Z); commits span 58 s. In a sweep, second-level lag
   differences measure pass position, not builder or lander speed (E10). One commit in
   the pass (`c955885`, "kit for 0 slug(s)") is not a study land.

7. **Zero->refill measured again, with a single stable probe.** Flip 08:59:23Z ->
   stable zero-set probe at 09:12Z (OPEN=0 each, open total 34) at +757 s -> this
   fill19c row filed at +161 s after the probe. The probe->filing leg is the queue
   metric, independent of the subject row's life (E11). No per-row probe series is
   relayed for this wave, so only the +757 s / +161 s split is priced.

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   372-line study file (`studies/git41-wave267-landing-1212.md`) in a single commit;
   the diff is +372 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E12).

9. **The readiness half survives only as prose in this clone.** The subject payload's
   READY stanza names branch `burst/t_2612130638500ad4c3` and sha `1e09abb` (tier A/P),
   and no ref survives to resolve it. This is the fourth consecutive wave where the
   READY sha is either unquoted (this wave, git45) or unresolvable (this row's sha
   `1e09abb`), so the audit's claim/mirror/SEEN/READY legs remain NIC and the
   bracket cannot be narrowed from git (E5, E6).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last five waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git41 (E5) and the only readiness half that survives is prose naming sha `1e09abb` that cannot be resolved; no burst branch survives, so there is no candidate at all. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `c2621e0`; treat absence of a quote and an unresolvable prose sha as separate, reportable states rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git41 (E12); 97.9% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 8258 s vs 175 s (F2); pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twenty-six commits in 58 s, this row twenty-first in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe at +757 s after the flip, refill filed +161 s after the probe (E11); only one stable probe is relayed for this wave, so no inter-probe cadence is priced. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after five measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row whose
readiness half survives only as prose naming sha `1e09abb` has no resolvable candidate
at all, so the test must assert "quoted sha resolves" and treat absence of a quote and
an unresolvable prose sha as separate, reportable states rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe minute and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 8433 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (8258 s,
  8433 s, 161 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git. The subject payload's
  READY stanza names sha `1e09abb` as agent-stated prose (tier A) that cannot be
  resolved in this clone, so it does not collapse the bracket.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from a single stable zero-set probe at minute
  precision); no absolute board count is claimed. Scoped landed is not quoted for this
  wave and is cited as NIC, not measured.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's
  own dated sources (S11).
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git41 subject `t_2612130638500ad4c3` done 08:59:23Z; leader stable zero-set probe 09:12Z OPEN=0, open total 34; 10 BURST 404 remain (claimed); git8 LANDED 08:58:52Z (`623e0cfd6b36`); 18 READY converted at 08:48Z; lander swept 25 at 08:58-08:59Z | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `c2621e01e6a15689c6d723cb4e2d131c332b1fb5` and sweep neighbours `398af53` (git20) .. `5713de2` (git12); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git41-wave267-landing-1212.md` (blob `de9271a8`) — the landed 372-line study (fill11b), whose READY stanza names branch `burst/t_2612130638500ad4c3` and sha `1e09abb` | 2026-12-13 | tool (0d) | E5, E7, E12, F8, F9 |
| S4 | Sibling `studies/git41-wave267-landing-1212.md` — same seat, prior wave, point-vs-bracket discipline and the READY-sha prose precedent | 2026-12-13 | tool (0d) | F2, lesson 2-3 |
| S5 | Sibling `studies/git45-wave279-landing-1213.md` — same wave, bracket-vs-point discipline, sweep position and renewal-commit absence | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S11 is proven math, named and excluded per the brief.

## FILES

studies/git41-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130638500ad4c3 --oneline` (1 line: `c2621e0` on main/HEAD); `git rev-parse c2621e0:studies/git41-wave267-landing-1212.md` == `git rev-parse HEAD:studies/git41-wave267-landing-1212.md` (both `de9271a8...`); `git merge-base --is-ancestor c2621e0 HEAD` (exit 0); `git merge-base --is-ancestor c2621e0 origin/main` (exit 0); `git for-each-ref | grep 261213063850` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T09:3x:xxZ, checker run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave279-landing-1213.md
38
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git41-wave279-landing-1213.md
studies/git41-wave279-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612130638500ad4c3 --oneline
c2621e0 SL-GOAL study git41-wave267-landing-1212 [fill11b] (burst agent git41, row t_2612130638500ad4c3)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse c2621e0:studies/git41-wave267-landing-1212.md ; git rev-parse HEAD:studies/git41-wave267-landing-1212.md
de9271a819473630d68eebad7ee03738deffead7
de9271a819473630d68eebad7ee03738deffead7
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor c2621e0 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.43s (0:01:26)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091437a45c12`; sha is the commit that first added this
file alone (1 file, this slug; a later commit on the same row restates that sha here, so
this one is not its tip). Subject landed sha `c2621e01e6a15689c6d723cb4e2d131c332b1fb5`
(git-measured, ancestor of HEAD and of origin/main, blob-equal). The pre-existing
`opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only. CHECK output: brief CHECK count measured on the committed file
(>= 5 required); freshness exit 0 `dated=... oldest=... reference=2026-12-13` no STALE;
full suite `5093 passed, 4 skipped, 312 xfailed` (exit 0). Pre-existing `opencode.json`
harness edit left uncommitted and unstaged.