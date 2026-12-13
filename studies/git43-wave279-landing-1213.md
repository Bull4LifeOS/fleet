# git43 wave279 landing 1213: subject row t_2612130654566460b4 done 2026-12-13T08:58:57Z — READY->LANDED bracket [172, 7441] s (READY NIC), commit e96cb1c at 08:56:05Z, position 12 of 26 in the pass, branch tip absent (no renewal commit), landing study fill15b payload 432 lines

Study date: 2026-12-13

Slug: `git43-wave279-landing-1213` · Seat: git43 · This row: `t_26121309143865a4de` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:38Z by row-id decode) · Subject row: `t_2612130654566460b4` (SL-GOAL landing study fill15b [landing]; hub done 2026-12-13T08:58:57Z per this row's brief allocation) · Landed commit in clone: `e96cb1c7309bffd0d6e5e29efd847cb8ec70f8b7` (git-measured this run; ancestor of HEAD/origin/main; blob `c9fae3b7` equals HEAD's blob for `studies/git43-wave268-landing-1212.md`)

FILES: studies/git43-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git43-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git43-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git43-wave268-landing-1212.md` is the subject payload being audited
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

- **ASKS:** One new file `studies/git43-wave279-landing-1213.md` auditing seat git43's
  just-landed row `t_2612130654566460b4` (done 2026-12-13T08:58:57Z, zeroing the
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
  `studies/git43-wave268-landing-1212.md` (2026-12-13, blob `c9fae3b7`), which is
  the subject payload itself. Gaps only this file fills: (1) unlike wave268, this
  allocation quotes no SEEN/READY second or sha for git43, so READY->LANDED is a
  bracket here, not a point — the two waves must not be pooled; (2) the subject row
  is a landing study (fill15b) whose landed diff is a 432-line study file, so the
  "first-try" reading is a single-commit land with no FIX note; (3) no burst branch
  or renewal commit survives for this row, so there is no branch-tip candidate for
  the READY sha at all (only one commit in `--all` names the subject row id).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (origin/main, committer
  2026-12-13T09:30:54Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landing commit `e96cb1c` (author == committer, 2026-12-13T08:56:05Z; parent
  `34b0001`; 1 file, +432, 0 deleted, `studies/git43-wave268-landing-1212.md`;
  blob `c9fae3b7` equals HEAD's blob for that path; ancestor of HEAD/origin/main;
  exactly one commit in `--all` names the subject row id; no `burst/t_2612130654566460b4`
  ref survives, so no renewal commit and no branch-tip candidate). Brief relays
  (tier B): subject done 08:58:57Z; leader stable zero-set probe 09:12Z, OPEN=0 each,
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

Seat git43's subject row `t_2612130654566460b4` — the SL-GOAL row that landed the
landing study `studies/git43-wave268-landing-1212.md` (fill15b) — was flipped done on
the hub at 2026-12-13T08:58:57Z, zeroing the seat (leader stable zero-set probe
09:12Z, OPEN=0 each, open total 34). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [172, 7441] s, not a point, because this
allocation quotes no SEEN/READY second for git43 — only the filing instant
(06:54:56Z, D) and the hub flip (08:58:57Z, B) bound it, with the landed commit
(08:56:05Z, M) splitting the upper half into commit->flip 172 s and the lower half
into filed->commit 7269 s. The landed commit (`e96cb1c`) carries the bytes and is
blob-equal to HEAD; no burst branch or renewal commit survives, so there is no
candidate for the READY sha at all (the branch-tip candidate that git1's subject
carried does not exist here). First-try is a bounded negative at row level on main
(one landed commit names the row); no FIX note is quoted in the chain. 97.6% of row
life is pre-commit and still unstamped in its interior. The lander took this row
twelfth in a twenty-six-commit pass spanning 58 s, with a 172 s flip leg that is
2.3% of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:54:56Z (D, row-id decode `t_2612130654566460b4`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_2612130654566460b4` ref survives in this clone, so there is no
  branch-tip candidate for the READY sha
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `e96cb1c` names the subject row id in `--all`
- Landed commit `e96cb1c`: 2026-12-13T08:56:05Z (M, committer 2026-12-13T03:56:05-05:00,
  parent `34b0001`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:58:57Z (B)
- Leader zero-open probe: 2026-12-13T09:12:00Z (B, minute precision as relayed), OPEN=0
  each, open total 34; no per-row probe times relayed for this wave beyond this stable
  zero-set
- This study row filed: 2026-12-13T09:14:38Z (D, row-id decode `t_26121309143865a4de`)
- Sweep pass: 26 commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row 12th at 08:56:05Z
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (origin/main,
  committer 2026-12-13T09:30:54Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: not quoted for this wave (NIC); open total 34 (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:56Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git43 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_2612130654566460b4` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `e96cb1c` (08:56:05Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_2612130654566460b4` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `e96cb1c` (08:56:05Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `e96cb1c7309bffd0d6e5e29efd847cb8ec70f8b7`, committer 2026-12-13T08:56:05Z, parent `34b0001`, author == committer, 1 file +432 -0, `studies/git43-wave268-landing-1212.md`, ancestor of HEAD and of origin/main, blob `c9fae3b7` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:58:57Z | B | Flip instant; filed->done 7441 s (D); commit->flip 172 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `e96cb1c`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130654566460b4` = exactly 1 commit (`e96cb1c` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 432-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `34b0001` (git5, 08:56:03Z) -> `e96cb1c` (git43, 08:56:05Z) -> `3532f35` (git49, 08:56:08Z); full chain `b8fc58b` (git13, 08:55:41Z) -> ... -> `6ff0f1c` (git28, 08:56:39Z); hub done 08:58:57Z (git43) quoted | M + B (git43 done) | One lander pass landed twenty-six commits in a consecutive parent chain: commits span 58 s, this row twelfth in commit order; the quoted done second agrees with commit order | The hub flip order for the other twenty-five (only git43's done second is quoted in this allocation); any per-seat speed (only git43's filing instant is known) |
| E11 | Zero-open probe + refill | stable zero-set probe 09:12Z, OPEN=0 each, open total 34; this row filed 09:14:38Z | B + D | Seat zeroed; probe 09:12Z (minute precision) is +783 s after the flip at 08:58:57Z; refill filed +158 s after the probe | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-row probe series is relayed for this wave |
| E12 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill15b), 432 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git43; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:54:56Z -> 08:56:05Z | **7269** |
| landed commit -> hub LANDED | 08:56:05Z -> 08:58:57Z | **172** |
| filed -> LANDED (total) | 06:54:56Z -> 08:58:57Z | **7441** (7269 + 172, identity closes) |
| READY -> LANDED (bracket) | (06:54:56Z, 08:56:05Z] -> 08:58:57Z | **[172, 7441]** |
| READY -> landed commit (bracket) | (06:54:56Z, 08:56:05Z] -> 08:56:05Z | **[0, 7269]** |
| sweep: previous commit -> this commit | 08:56:03Z -> 08:56:05Z | **2** |
| sweep: this commit -> next commit | 08:56:05Z -> 08:56:08Z | **3** |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> zero-open probe | 08:58:57Z -> 09:12:00Z | **783** |
| zero-open probe -> this row filed | 09:12:00Z -> 09:14:38Z | **158** |

filed->commit is 7269 / 7441 = 97.7% of filed->LANDED; commit->flip is 172 / 7441 = 2.3%.
READY is unquoted, so the 7441 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket.

## Findings

1. **PASS-EQUIV holds for the landed squash: `e96cb1c` blob == HEAD blob for
   `studies/git43-wave268-landing-1212.md` (`c9fae3b7` both sides) and `e96cb1c`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject row;
   what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [172, 7441] s, not a point — and wave268's point
   discipline must not be borrowed for it.** This allocation quotes no SEEN/READY second
   for git43; where a SEEN+READY second is quoted (wave268's git43 line is not among
   them) a point follows. Quoting one form for both waves, or borrowing a neighbour's
   SEEN+READY for this row, would invent a number. The grade travels with the
   allocation line, not with the wave (E5, E8). Worse, no burst branch survives here,
   so there is not even a branch-tip candidate to narrow the bracket.

3. **No renewal commit exists for this row: `git log --all --grep=t_2612130654566460b4`
   returns exactly one commit, and no `burst/t_2612130654566460b4` ref survives.**
   Unlike a subject that carried a renewal commit with identical bytes on the burst
   branch, this row's single commit is both the only and the landed one. The lander
   took `e96cb1c` (08:56:05Z) with no sibling to compare. This is a measured instance
   of a row whose branch was pruned or never persisted, so the readiness half cannot
   be re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130654566460b4`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E9).

5. **97.7% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 7269 s against commit->flip 172 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row twelfth in a twenty-six-commit pass spanning 58 s.**
   Parent chain `34b0001` (git5, 08:56:03Z) -> `e96cb1c` (git43, 08:56:05Z) ->
   `3532f35` (git49, 08:56:08Z); commits span 58 s. In a sweep,
   second-level lag differences measure pass position, not builder or lander speed
   (E10). One commit in the pass (`c955885`, "kit for 0 slug(s)") is not a study land.

7. **Zero->refill measured again, with a longer flip->probe leg.** Flip 08:58:57Z ->
   stable zero-set probe at 09:12Z (OPEN=0 each, open total 34) at +783 s -> this
   fill19c row filed at +158 s after the probe. The probe->filing leg is the queue
   metric, independent of the subject row's life (E11). No per-row probe series is
   relayed for this wave, so only the +783 s / +158 s split is priced.

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   432-line study file (`studies/git43-wave268-landing-1212.md`) in a single commit;
   the diff is +432 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last four waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git43 (E5); no burst branch survives, so there is no candidate at all. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `e96cb1c`; treat absence of a quote as a separate, reportable state rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git43 (E12); 97.7% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 7269 s vs 172 s (F2); pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twenty-six commits in 58 s, this row twelfth in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe at +783 s after the flip, refill filed +158 s after the probe (E11); only one probe is relayed for this wave, so no inter-probe cadence is priced. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row with no
surviving branch has no candidate at all, so the test must assert "quoted sha resolves"
and treat absence of a quote as a separate, reportable state rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe minute and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 7441 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (7269 s,
  7441 s, 158 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git.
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
| S1 | This row's fill19c brief allocation: git43 subject `t_2612130654566460b4` done 08:58:57Z; stable zero-set probe 09:12Z OPEN=0, open total 34; burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 54f24ad9d233; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `e96cb1c7309bffd0d6e5e29efd847cb8ec70f8b7` and sweep neighbours `34b0001` (git5) .. `6ff0f1c` (git28); `git show`/`cat-file`/blob replay this run at HEAD `3ab064f` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git43-wave268-landing-1212.md` (blob `c9fae3b7`) — the landed 432-line study (fill15b) | 2026-12-13 | tool (0d) | E7, E12, F8 |
| S4 | Sibling `studies/git43-wave268-landing-1212.md` — same seat, prior wave, stamp-validation method and sweep-FIFO method | 2026-12-13 | tool (0d) | F2, lessons 2-3 |
| S5 | Sibling `studies/git24-wave269-landing-1213.md` — same template, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, F3, lessons 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — cross-check for the kit-build sibling, not this row | 2026-12-13 | tool (0d) | E12 scope |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git43-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130654566460b4 --oneline` (1 line: `e96cb1c` on main/HEAD); `git rev-parse e96cb1c:studies/git43-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git43-wave268-landing-1212.md` (both `c9fae3b7...`); `git merge-base --is-ancestor e96cb1c HEAD` (exit 0); `git merge-base --is-ancestor e96cb1c origin/main` (exit 0); `git for-each-ref | grep 261213065456` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` see below, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave279-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git43-wave279-landing-1213.md
studies/git43-wave279-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130654566460b4 --oneline
e96cb1c SL-GOAL study git43-wave268-landing-1212 [fill15b] (burst agent git43, row t_2612130654566460b4)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse e96cb1c:studies/git43-wave268-landing-1212.md ; git rev-parse HEAD:studies/git43-wave268-landing-1212.md
c9fae3b784662d44acda369fded00be679458c24
c9fae3b784662d44acda369fded00be679458c24
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor e96cb1c HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 88.30s (0:01:28)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121309143865a4de` @ `3ab064fe872e41e08d0103517c9f25ce1c3247c9`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `e96cb1c7309bffd0d6e5e29efd847cb8ec70f8b7` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git43-wave279-landing-1213.md (new — this file only)