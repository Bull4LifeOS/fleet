# git45 wave279 landing 1213: subject row t_2612130654586c3a1a done 2026-12-13T08:58:44Z — READY->LANDED bracket [170, 7426] s (READY NIC), commit 7a0b0a9 at 08:55:54Z, position 7 of 26 in the pass, branch tip absent (no renewal commit), landing study fill15b payload 342 lines

Study date: 2026-12-13

Slug: `git45-wave279-landing-1213` · Seat: git45 · This row: `t_2612130914411192c4` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:41Z by row-id decode) · Subject row: `t_2612130654586c3a1a` (SL-GOAL landing study fill15b [landing]; hub done 2026-12-13T08:58:44Z per this row's brief allocation) · Landed commit in clone: `7a0b0a9af3e6f0cd41917d2dd2f13fc8b879925e` (git-measured this run; ancestor of HEAD/origin/main; blob `13ca4623` equals HEAD's blob for `studies/git45-wave268-landing-1212.md`)

FILES: studies/git45-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git45-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git45-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git45-wave268-landing-1212.md` is the subject payload being audited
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

- **ASKS:** One new file `studies/git45-wave279-landing-1213.md` auditing seat git45's
  just-landed row `t_2612130654586c3a1a` (done 2026-12-13T08:58:44Z, zeroing the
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
  `studies/git45-wave268-landing-1212.md` (2026-12-13, blob `13ca4623`), which is
  the subject payload itself. Gaps only this file fills: (1) unlike wave268, this
  allocation quotes no SEEN/READY second or sha for git45, so READY->LANDED is a
  bracket here, not a point — the two waves must not be pooled; (2) the subject row
  is a landing study (fill15b) whose landed diff is a 342-line study file, so the
  "first-try" reading is a single-commit land with no FIX note; (3) no burst branch
  or renewal commit survives for this row, so there is no branch-tip candidate for
  the READY sha at all (only one commit in `--all` names the subject row id).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landing commit `7a0b0a9` (author == committer, 2026-12-13T08:55:54Z; parent
  `849c47d`; 1 file, +342, 0 deleted, `studies/git45-wave268-landing-1212.md`;
  blob `13ca4623` equals HEAD's blob for that path; ancestor of HEAD/origin/main;
  exactly one commit in `--all` names the subject row id; no `burst/t_2612130654586c3a1a`
  ref survives, so no renewal commit and no branch-tip candidate). Brief relays
  (tier B): subject done 08:58:44Z; leader stable zero-set probe 09:12Z, OPEN=0 each,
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

Seat git45's subject row `t_2612130654586c3a1a` — the SL-GOAL row that landed the
landing study `studies/git45-wave268-landing-1212.md` (fill15b) — was flipped done on
the hub at 2026-12-13T08:58:44Z, zeroing the seat (leader stable zero-set probe
09:12Z, OPEN=0 each, open total 34). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [170, 7426] s, not a point, because this
allocation quotes no SEEN/READY second for git45 — only the filing instant
(06:54:58Z, D) and the hub flip (08:58:44Z, B) bound it, with the landed commit
(08:55:54Z, M) splitting the upper half into commit->flip 170 s and the lower half
into filed->commit 7256 s. The landed commit (`7a0b0a9`) carries the bytes and is
blob-equal to HEAD; no burst branch or renewal commit survives, so there is no
candidate for the READY sha at all (the branch-tip candidate that git1's subject
carried does not exist here). First-try is a bounded negative at row level on main
(one landed commit names the row); no FIX note is quoted in the chain. 97.7% of row
life is pre-commit and still unstamped in its interior. The lander took this row
seventh in a twenty-six-commit pass spanning 58 s, with a 170 s flip leg that is
2.3% of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:54:58Z (D, row-id decode `t_2612130654586c3a1a`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_2612130654586c3a1a` ref survives in this clone, so there is no
  branch-tip candidate for the READY sha
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `7a0b0a9` names the subject row id in `--all`
- Landed commit `7a0b0a9`: 2026-12-13T08:55:54Z (M, committer 2026-12-13T03:55:54-05:00,
  parent `849c47d`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:58:44Z (B)
- Leader zero-open probe: 2026-12-13T09:12:00Z (B, minute precision as relayed), OPEN=0
  each, open total 34; no per-row probe times relayed for this wave beyond this stable
  zero-set
- This study row filed: 2026-12-13T09:14:41Z (D, row-id decode `t_2612130914411192c4`)
- Sweep pass: 26 commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row 7th at 08:55:54Z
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
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:58Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git45 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_2612130654586c3a1a` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `7a0b0a9` (08:55:54Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_2612130654586c3a1a` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `7a0b0a9` (08:55:54Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `7a0b0a9af3e6f0cd41917d2dd2f13fc8b879925e`, committer 2026-12-13T08:55:54Z, parent `849c47d`, author == committer, 1 file +342 -0, `studies/git45-wave268-landing-1212.md`, ancestor of HEAD and of origin/main, blob `13ca4623` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:58:44Z | B | Flip instant; filed->done 7426 s (D); commit->flip 170 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `7a0b0a9`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130654586c3a1a` = exactly 1 commit (`7a0b0a9` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 342-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `b8fc58b` (git13, 08:55:41Z) -> `775d657` (git44, 08:55:44Z) -> `a472512` (git15, 08:55:47Z) -> `c955885` (kit, 08:55:47Z) -> `9bc9bc0` (git16, 08:55:49Z) -> `849c47d` (git24, 08:55:51Z) -> `7a0b0a9` (git45, 08:55:54Z) -> `3f926ba` (git18, 08:55:56Z) -> ... -> `6ff0f1c` (git28, 08:56:39Z); hub dones 08:58:44Z (git45) quoted | M + B (git45 done) | One lander pass landed twenty-six commits in a consecutive parent chain: commits span 58 s, this row seventh in commit order; the quoted done second agrees with commit order | The hub flip order for the other twenty-five (only git45's done second is quoted in this allocation); any per-seat speed (only git45's filing instant is known) |
| E11 | Zero-open probe + refill | stable zero-set probe 09:12Z, OPEN=0 each, open total 34; this row filed 09:14:41Z | B + D | Seat zeroed; probe 09:12Z (minute precision) is +796 s after the flip at 08:58:44Z; refill filed +161 s after the probe | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-row probe series is relayed for this wave |
| E12 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill15b), 342 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git45; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:54:58Z -> 08:55:54Z | **7256** |
| landed commit -> hub LANDED | 08:55:54Z -> 08:58:44Z | **170** |
| filed -> LANDED (total) | 06:54:58Z -> 08:58:44Z | **7426** (7256 + 170, identity closes) |
| READY -> LANDED (bracket) | (06:54:58Z, 08:55:54Z] -> 08:58:44Z | **[170, 7426]** |
| READY -> landed commit (bracket) | (06:54:58Z, 08:55:54Z] -> 08:55:54Z | **[0, 7256]** |
| sweep: previous commit -> this commit | 08:55:51Z -> 08:55:54Z | **3** |
| sweep: this commit -> next commit | 08:55:54Z -> 08:55:56Z | **2** |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> zero-open probe | 08:58:44Z -> 09:12:00Z | **796** |
| zero-open probe -> this row filed | 09:12:00Z -> 09:14:41Z | **161** |

filed->commit is 7256 / 7426 = 97.7% of filed->LANDED; commit->flip is 170 / 7426 = 2.3%.
READY is unquoted, so the 7426 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket.

## Findings

1. **PASS-EQUIV holds for the landed squash: `7a0b0a9` blob == HEAD blob for
   `studies/git45-wave268-landing-1212.md` (`13ca4623` both sides) and `7a0b0a9`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject row;
   what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [170, 7426] s, not a point — and wave268's point
   discipline must not be borrowed for it.** This allocation quotes no SEEN/READY second
   for git45; where a SEEN+READY second is quoted (wave268's git45 line is not among
   them) a point follows. Quoting one form for both waves, or borrowing a neighbour's
   SEEN+READY for this row, would invent a number. The grade travels with the
   allocation line, not with the wave (E5, E8). Worse, no burst branch survives here,
   so there is not even a branch-tip candidate to narrow the bracket.

3. **No renewal commit exists for this row: `git log --all --grep=t_2612130654586c3a1a`
   returns exactly one commit, and no `burst/t_2612130654586c3a1a` ref survives.**
   Unlike a subject that carried a renewal commit with identical bytes on the burst
   branch, this row's single commit is both the only and the landed one. The lander
   took `7a0b0a9` (08:55:54Z) with no sibling to compare. This is a measured instance
   of a row whose branch was pruned or never persisted, so the readiness half cannot
   be re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130654586c3a1a`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E9).

5. **97.7% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 7256 s against commit->flip 170 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row seventh in a twenty-six-commit pass spanning 58 s.**
   Parent chain `b8fc58b` (git13, 08:55:41Z) -> ... -> `7a0b0a9` (git45, 08:55:54Z)
   -> ... -> `6ff0f1c` (git28, 08:56:39Z); commits span 58 s. In a sweep,
   second-level lag differences measure pass position, not builder or lander speed
   (E10). One commit in the pass (`c955885`, "kit for 0 slug(s)") is not a study land.

7. **Zero->refill measured again, with a longer flip->probe leg.** Flip 08:58:44Z ->
   stable zero-set probe at 09:12Z (OPEN=0 each, open total 34) at +796 s -> this
   fill19c row filed at +161 s after the probe. The probe->filing leg is the queue
   metric, independent of the subject row's life (E11). No per-row probe series is
   relayed for this wave, so only the +796 s / +161 s split is priced.

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   342-line study file (`studies/git45-wave268-landing-1212.md`) in a single commit;
   the diff is +342 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last four waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git45 (E5); no burst branch survives, so there is no candidate at all. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `7a0b0a9`; treat absence of a quote as a separate, reportable state rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git45 (E12); 97.7% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 7256 s vs 170 s (F2); pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twenty-six commits in 58 s, this row seventh in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe at +796 s after the flip, refill filed +161 s after the probe (E11); only one probe is relayed for this wave, so no inter-probe cadence is priced. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row with no
surviving branch has no candidate at all, so the test must assert "quoted sha resolves"
and treat absence of a quote as a separate, reportable state rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe minute and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 7426 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (7256 s,
  7426 s, 161 s) inherits that grade.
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
| S1 | This row's fill19c brief allocation: git45 subject `t_2612130654586c3a1a` done 08:58:44Z; stable zero-set probe 09:12Z OPEN=0, open total 34; burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 54f24ad9d233; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `7a0b0a9af3e6f0cd41917d2dd2f13fc8b879925e` and sweep neighbours `b8fc58b` (git13) .. `6ff0f1c` (git28); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git45-wave268-landing-1212.md` (blob `13ca4623`) — the landed 342-line study (fill15b) | 2026-12-13 | tool (0d) | E7, E12, F8 |
| S4 | Sibling `studies/git45-wave268-landing-1212.md` — same seat, prior wave, SEEN+READY point discipline and sweep-FIFO method | 2026-12-13 | tool (0d) | F2, lesson 2-3 |
| S5 | Sibling `studies/git24-wave269-landing-1213.md` — same template, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (cross-check for the kit-build sibling, not this row) | 2026-12-13 | tool (0d) | E12 scope |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git45-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130654586c3a1a --oneline` (1 line: `7a0b0a9` on main/HEAD); `git rev-parse 7a0b0a9:studies/git45-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git45-wave268-landing-1212.md` (both `13ca4623...`); `git merge-base --is-ancestor 7a0b0a9 HEAD` (exit 0); `git merge-base --is-ancestor 7a0b0a9 origin/main` (exit 0); `git for-each-ref | grep 261213065458` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T09:14:41Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave279-landing-1213.md
39
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git45-wave279-landing-1213.md
studies/git45-wave279-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130654586c3a1a --oneline
7a0b0a9 SL-GOAL study git45-wave268-landing-1212 [fill15b] (burst agent git45, row t_2612130654586c3a1a)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 7a0b0a9:studies/git45-wave268-landing-1212.md ; git rev-parse HEAD:studies/git45-wave268-landing-1212.md
13ca46237800cd3a42d8c11ad9616b3dab00c37a
13ca46237800cd3a42d8c11ad9616b3dab00c37a
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 7a0b0a9 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 113.52s (0:01:53)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130914411192c4` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `7a0b0a9af3e6f0cd41917d2dd2f13fc8b879925e` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git45-wave279-landing-1213.md (new — this file only)