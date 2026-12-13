# git25 wave269 landing 1213: auditing my own fill17 row t_26121306223373f831 — filed 06:22:33Z, landed commit `04b6b1f` 06:55:53Z, done 06:58:31Z — filed->landed 2000 s + landed->done 158 s = filed->done 2158 s, position 1 of 9 by both landed and done in the early cluster (landed span 40 s -> done span 25 s, 0 inversions), own READY second NIC (payload quotes builder sha `8891f93b` absent in this clone), 1 landed commit naming the row, no FIX in evidence

Study date: 2026-12-13

Seat: git25 · Audited row: `t_26121306223373f831` (SL-GOAL fill17 study row, cycle266 replacement; its payload is `studies/git25-wave266b-landing-1212.md`) · This (fill19b) row: `t_261213071748803d08` · Slug: `git25-wave269-landing-1213` · File: `studies/git25-wave269-landing-1213.md`

Vehicle landed by the audited row: `studies/git25-wave266b-landing-1212.md` (landed commit `04b6b1fc52fa0e427f76df1204a4eb9f06529163`, 1 file +350 -0, blob `e2aa7ff58214535d16a11177f922cfcdcb25dd52`).

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git25-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git25-wave266b-landing-1212.md` is the landed payload being audited,
not a collision; its blob `e2aa7ff5` equals HEAD's blob for that path. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17`
and `studies/git10-wave266-landing-1212.md:37`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git25-wave269-landing-1213.md` auditing seat
  git25's just-landed row `t_26121306223373f831` (done 2026-12-13T06:58:31Z,
  zeroing the seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0
  each, open total 31): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from the sibling `studies/git1-wave269-landing-1213.md` (2026-12-13) and
  this seat's own prior audit `studies/git25-wave266b-landing-1212.md`
  (2026-12-13). Same-seat precedent is the subject payload itself,
  `studies/git25-wave266b-landing-1212.md` (blob `e2aa7ff5`). Gaps only this
  file fills: (1) this row is the earliest done (06:58:31Z) in the cycle269
  sweep, so its landed->done leg (158 s) is the largest in the early cluster
  and must be read as position 1 of 9, not speed; (2) the subject row is itself
  a landing study (fill17) whose payload quotes a builder sha `8891f93b`
  absent in this clone, so the builder leg stays NIC for the second audit
  running on this seat's chain; (3) the landed commit's parent is the Feed
  commit `9a5f642`, not a study commit, so the lander replayed this payload
  onto a different base — worth naming; (4) the sweep is split into two
  clusters (early 06:58:31-06:58:56, late 07:13:03-07:13:36) and git25 is in
  the early one; the two must not be pooled into one filed->done span.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z). Git (tier M): landing commit `04b6b1fc` (author ==
  committer landing bot, 2026-12-13T01:55:53-05:00 = 2026-12-13T06:55:53Z;
  parent `9a5f6427`; 1 file +350, `studies/git25-wave266b-landing-1212.md`;
  blob `e2aa7ff5` equals HEAD's blob for that path; ancestor of HEAD and of
  origin/main; exactly one commit in `--all` names the subject row id).
  Renewal/payload-quoted builder sha `8891f93b731c2b0a34a9bf33e35fb664cc58e170`
  is NOT in this clone (`git cat-file -t` exit 128). Brief relays (tier B):
  subject done 06:58:31Z; leader zero-open probes 07:14:20Z + 07:15:17Z +
  07:16:27Z, OPEN=0 each, open total 31; scoped landed >=1364 (cycle269, 21
  landed since 06:57:13Z BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN or READY second/sha is quoted for this row, so those legs are NIC
  (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob equality, single-commit
  negative for FIX on main, builder-sha resolve test NIC); (3) decode both row
  ids and compute every leg with stdlib `datetime`; (4) price sweep position
  (early cluster of 9, git25 position 1 by both clocks) and the cycle269
  zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief
  CHECK, the freshness tool and the full suite; (7) commit only this file by
  explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git25's subject row `t_26121306223373f831` — the SL-GOAL fill17 row that
landed `studies/git25-wave266b-landing-1212.md` (the wave266b audit of this
seat's own fill22c row) — was flipped done on the hub at 2026-12-13T06:58:31Z,
zeroing the seat (leader probes 07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0
each, open total 31). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the
fleet?

Answer: READY->LANDED is a bracket [158, 2000] s, not a point, because this
allocation quotes no SEEN/READY second for git25 — only the filing instant
(06:22:33Z, D) and the hub flip (06:58:31Z, B) bound it, with the landed
commit (06:55:53Z, M) splitting the upper half into commit->flip 158 s and the
lower half into filed->commit 2000 s. The landed commit (`04b6b1f`) carries the
bytes and is blob-equal to HEAD; the payload-quoted builder sha `8891f93b` is
absent in this clone, so the builder leg stays NIC. First-try is a bounded
negative at row level on main (one landed commit names the row); the payload
reports two builder commits with no FIX. 2000 s of row life is pre-done and
its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is
invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:22:33Z (D, row-id decode `t_26121306223373f831`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds quoted for this row (B/NIC); payload-quoted
  builder sha `8891f93b731c2b0a34a9bf33e35fb664cc58e170` (tier P, absent in
  this clone, E5); the landed commit `04b6b1f` (06:55:53Z) is the upper bound
  for READY
- Payload READY stanza (tier P): branch `burst/t_26121306223373f831` @ sha
  `8891f93b731c2b0a34a9bf33e35fb664cc58e170` "the commit that first added
  this file alone", plus a second commit restating it with measured CHECK
  outputs (`studies/git25-wave266b-landing-1212.md:333-343`)
- Landed commit `04b6b1f`: 2026-12-13T06:55:53Z (M, committer 2026-12-13T01:55:53-05:00,
  parent `9a5f6427`)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:58:31Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z,
  OPEN=0 each, open total 31 (B)
- This study row filed: 2026-12-13T07:17:48Z (D, row-id decode `t_261213071748803d08`)
- Sweep neighbours in the same pass (early cluster, landed 06:55:53-06:56:35Z):
  git25 `04b6b1f` 06:55:53Z, git23 `6b60bb6` 06:56:05Z, git21 `eb74e16`
  06:56:10Z, git27 `a631b04` 06:56:15Z, git30 `5335e88` 06:56:17Z, git7
  `6a66083` 06:56:21Z, git29 `8df9442` 06:56:25Z, git22 `4a1e97d`
  06:56:30Z, git9 `59eb6f1` 06:56:33Z (M, nine commits in 40 s); done
  06:58:31Z-06:58:56Z (B, 0 inversions)
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main,
  committer 2026-12-13T07:26:05Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds; **P** = quoted
by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:33Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git25 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC + P (payload sha) + M (absence) | The payload's READY stanza names builder sha `8891f93b` (tier P) and a second restating commit; `git cat-file -t 8891f93b` exits 128, so the builder object is absent here, as in the wave266b audit where `5c416856` was likewise absent | This row's READY second, its `by`, or that `8891f93b` was the branch head the gate saw |
| E6 | Payload READY stanza (tier P) | branch `burst/t_26121306223373f831` @ sha `8891f93b731c2b0a34a9bf33e35fb664cc58e170` "the commit that first added this file alone", plus a second commit restating it with measured CHECK outputs | P | The row was READY with a named builder sha in the payload's own terms; the gate's shape (SEEN fused before READY) is the code's normal form (`burst/supervisor.py:537-538`); payload spells the row id at header, branch freeze, source table and READY stanza | The READY second, the `by`, or any builder commit count/clock (objects NIC, E5) |
| E7 | Builder commits | payload-quoted only: first commit `8891f93b` added the file alone (350 insertions), a second commit restated it with measured CHECK outputs (`studies/git25-wave266b-landing-1212.md:333-343`); measured in this clone (M): `8891f93b` absent (exit 128), 0 builder commits naming the row in `--all` (the 1 matching commit is the landed commit, E8) | P + M (absence) | The clone cannot verify any builder commit, parent, clock or count for this row — the builder->READY sub-leg is NIC, as in the wave266b audit where the payload sha `5c416856` was likewise absent | The builder commit count, its clock, or a builder->READY gap; any pre-commit work seconds (E2) |
| E8 | Landed commit = pushed tip | `04b6b1fc52fa0e427f76df1204a4eb9f06529163`, committer 2026-12-13T06:55:53Z, parent `9a5f6427`, author == committer landing bot, 1 file +350 (`studies/git25-wave266b-landing-1212.md`), ancestor of HEAD and of origin/main, blob `e2aa7ff5` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (the branch tip is `8891f93b`, NIC) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T06:58:31Z | B | Flip instant; filed->done 2158 s (D); commit->flip 158 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `04b6b1f`, E8) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_26121306223373f831` = exactly 1 commit (`04b6b1f` on main/HEAD); `git log main..HEAD` for the row = 0 FIX notes; payload reports 2 builder commits (tier P, E7) and no FIX | M + P + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the two builder commits exist here only as the payload's own READY stanza | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here |
| E11 | Sweep neighbours in the same pass (early cluster) | git25 `04b6b1f` 06:55:53Z (position 1), git23 `6b60bb6` 06:56:05Z, git21 `eb74e16` 06:56:10Z, git27 `a631b04` 06:56:15Z, git30 `5335e88` 06:56:17Z, git7 `6a66083` 06:56:21Z, git29 `8df9442` 06:56:25Z, git22 `4a1e97d` 06:56:30Z, git9 `59eb6f1` 06:56:33Z; hub dones 06:58:31Z (git25) ... 06:58:56Z (git9) | M + B (git25 done) | One lander pass landed nine rows in a consecutive parent chain: commits span 40 s, this row first in commit order and first by done time; landed order equals done order (0 inversions) | The hub flip order for the eight neighbours (only git25's done second is the anchor quoted here for its own row); any per-seat speed |
| E12 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:48Z | B + D | Seat zeroed; probes at +949 s / +1006 s / +1076 s after the flip; refill filed 81 s after probe 3, 1157 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E13 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill17) whose landed diff is +350 lines (a full study), not a rule renewal; this allocation quotes no claim/mirror/SEEN/READY second and no LANDED sha; the payload quotes a builder sha that is absent as an object here | B + A + M (absence) | Partial adoption: the landed commit, blob and done second are carried for git25; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not; the builder leg stays NIC for the second audit running on this seat's chain | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:22:33Z -> 06:55:53Z | **2000** |
| landed commit -> hub LANDED | 06:55:53Z -> 06:58:31Z | **158** |
| filed -> LANDED (total) | 06:22:33Z -> 06:58:31Z | **2158** (2000 + 158, identity closes) |
| READY -> LANDED (bracket) | (06:22:33Z, 06:55:53Z] -> 06:58:31Z | **[158, 2158]** |
| READY -> landed commit (bracket) | (06:22:33Z, 06:55:53Z] -> 06:55:53Z | **[0, 2000]** |
| sweep: git25 commit -> git9 commit (early cluster) | 06:55:53Z -> 06:56:33Z | **40** |
| LANDED -> probe 1 / probe 2 / probe 3 | 06:58:31Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **949 / 1006 / 1076** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:48Z | **81** |
| LANDED -> this row filed | 06:58:31Z -> 07:17:48Z | **1157** |
| early cluster: landed->done per seat | git25 158, git23 149, git21 146, git27 143, git30 145, git7 147, git29 146, git22 143, git9 143 | 143-158 |

filed->commit is 2000 / 2158 = 92.7% of filed->LANDED; commit->flip is 158 / 2158 = 7.3%.
READY is unquoted, so the 2158 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The payload-quoted builder sha `8891f93b` (06:? , NIC) sits
inside the filed->commit half; if it were the READY sha the bracket would collapse,
but that is a candidate, not a measurement, and is not asserted.

## Findings

1. **PASS-EQUIV holds for the landed squash: `04b6b1f` blob == HEAD blob for
   `studies/git25-wave266b-landing-1212.md` (`e2aa7ff5` both sides) and
   `04b6b1f` is an ancestor of HEAD/origin/main.** One commit on main names the
   subject row; what HEAD carries is what this row landed (E8, E9).

2. **READY->LANDED is a bracket here [158, 2158] s, not a point — and wave266b's
   point (831 s, git21 only) must not be borrowed for it.** This allocation
   quotes no SEEN/READY second for git25; wave266b quoted one (05:57:42Z) and got
   a point. Quoting one form for both waves, or borrowing wave266b's READY for
   this row, would invent a number. The grade travels with the allocation line,
   not with the wave (E5, E9).

3. **The builder sha `8891f93b` is absent in this clone for the second audit
   running on this seat's chain.** The wave266b payload quoted `5c416856`
   (absent); this fill17 payload quotes `8891f93b` (absent, E5/E7). The landed
   commit's parent is the Feed commit `9a5f6427`, not a study commit, i.e. the
   lander replayed this payload onto a different base — so the builder leg is NIC
   and the landed bytes are provable only against HEAD, not against the builder's
   committed bytes (E7, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_26121306223373f831`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E10).

5. **92.7% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 2000 s against commit->flip 158 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable
   in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/
   READY second (E13).

6. **The lander landed this row first in a nine-commit consecutive pass.**
   Parent chain `04b6b1f` (git25, 06:55:53Z) -> `6b60bb6` (git23, 06:56:05Z)
   -> ... -> `59eb6f1` (git9, 06:56:33Z); commits span 40 s. Done order
   06:58:31Z-06:58:56Z, 0 inversions, so git25 (position 1 by both clocks)
   carries the maximum landed->done leg (158 s) by position, not speed (E11).

7. **Zero->refill measured again, faster than wave266b.** Flip 06:58:31Z ->
   probes OPEN=0 at +949 s / +1006 s / +1076 s -> this fill19b row filed at
   +1157 s (81 s after probe 3). The probe->filing leg is the queue metric,
   independent of the subject row's life (E12).

8. **The subject row is a full study, not a renewal.** It landed
   `studies/git25-wave266b-landing-1212.md` (+350 lines), a complete audit, so
   the freshness window applies to its own dated sources; this file's sources are
   all within 60 days (S1-S12). The payload's READY stanza names a builder sha
   absent as an object, so the land gate could not verify the builder head even
   though the landed bytes survive at HEAD (E5, E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git25 (E5); the fill17 payload's builder sha `8891f93b` fails `cat-file` (E7); the wave266b payload's `5c416856` failed the same way. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `8891f93b`, green on `04b6b1f`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git25 (E13); wave269 adopted only the landed commit + done second. 92.7% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 2000 s vs 158 s (F2); on the wave266b subject 1650 s vs 251 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Nine commits in 40 s, this row first by both clocks (E11). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +949 s / +1006 s / +1076 s, refill filed 81 s after probe 3 (E12); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing;
only the resolve+tree+row check makes the chain falsifiable in CI instead of in
studies. Lesson 2 is the zero-code half and should ship with the next brief
regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 2158 s total and the probe
  offsets inherit that bias; the landed commit second (M) is the only hard
  anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (2000 s, 2158 s, 1157 s) inherits that grade.
- `8891f93b` is a candidate for the READY sha, not a measurement; no universal
  claim is made that it resolves any particular READY note. No
  `burst/t_26121306223373f831` ref survives in this clone.
- The 2000 s filed->commit leg bundles claim, mirror recovery, build and
  pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s
  apart); no absolute board count is claimed. Scoped landed >=1364 (cycle269)
  is brief-tier and is cited, not measured.
- The subject row's content is a full study, not a wording rule, so its own
  dated sources are subject to the freshness window; the freshness check on this
  study file applies to this file's own dated sources (S1-S12).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git25 subject `t_26121306223373f831` done 06:58:31Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E9, E11, E12, E13 |
| S2 | Landed commit `04b6b1fc52fa0e427f76df1204a4eb9f06529163` and sweep neighbours `6b60bb6` (git23), `eb74e16` (git21), `a631b04` (git27), `5335e88` (git30), `6a66083` (git7), `8df9442` (git29), `4a1e97d` (git22), `59eb6f1` (git9); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E7, E8, E10, E11, F1, F3, F6 |
| S3 | Subject payload `studies/git25-wave266b-landing-1212.md` (landed commit `04b6b1f`, 350 lines, blob `e2aa7ff5`) — the fill17 audit of this seat's own fill22c row, incl. its READY stanza naming builder sha `8891f93b` at lines 333-343 | 2026-12-13 | tool (0d) | E5, E6, E7, E10, E13, F2, F8 |
| S4 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, fill19b template, READY-point vs bracket discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S5 | Sibling `studies/git25-wave266b-landing-1212.md` — this seat's prior audit, READY-relay denominator 1 of 17 and cohort-split method | 2026-12-13 | tool (0d) | E11, E12, F1, F3, F6, F7, lesson 2 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9, E10 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (context for the kit-build siblings in this sweep) | 2026-12-13 | tool (0d) | E13 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git25-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave269-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121306223373f831 --oneline` (1 line: `04b6b1f` on main/HEAD); `git rev-parse 04b6b1f:studies/git25-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git25-wave266b-landing-1212.md` (both `e2aa7ff5...`); `git merge-base --is-ancestor 04b6b1f HEAD` (exit 0); `git merge-base --is-ancestor 04b6b1f origin/main` (exit 0); `git cat-file -t 8891f93b731c2b0a34a9bf33e35fb664cc58e170` (exit 128, absent)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:42:00Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave269-landing-1213.md
35
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git25-wave269-landing-1213.md
studies/git25-wave269-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121306223373f831 --oneline
04b6b1f SL-GOAL study git25-wave266b-landing-1212 [fill17] (burst agent git25, row t_26121306223373f831)
# one commit names the subject row, on main/HEAD

$ git rev-parse 04b6b1f:studies/git25-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git25-wave266b-landing-1212.md
e2aa7ff58214535d16a11177f922cfcdcb25dd52
e2aa7ff58214535d16a11177f922cfcdcb25dd52
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 04b6b1f HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 140.43s (0:02:20)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213071748803d08` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `04b6b1fc52fa0e427f76df1204a4eb9f06529163` (git-measured,
ancestor of HEAD and of origin/main, blob-equal). The pre-existing
`opencode.json` modification (present before this row's first edit) is
harness-written environment config outside this row's brief; it is not staged —
commit by explicit `studies/` path only.

## FILES

studies/git25-wave269-landing-1213.md (new — this file only)