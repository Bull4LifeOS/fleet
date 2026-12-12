# git17 wave206 landing (2026-12-12): fill17 study row t_261212134753e60e5b -> squash 42a2d59 17:10:49Z -> LANDED 17:14:24Z — #8/19 overall, #6/17 allocated, 215 s commit->flip; the seat's own "quote both windows" winner was not carried into the next brief

Study date: 2026-12-12
Seat: git17 · Audited row: `t_261212134753e60e5b` · This (fill17) row: `t_261212172205fd7e2b`
Slug: `git17-wave206-landing-1212` · File: `studies/git17-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave186-landing-1212.md` (commit
`42a2d59af878ec6f07f5772a1a64a315d260ecd2`, 1 file +173 -0, lander-rewritten)

Provenance tiers: **M** measured in git/code this run (2026-12-12) · **B** brief-supplied /
hub-stated 2026-12-12, not re-measurable in this clone · **D** derived by stdlib `datetime` from
quoted clocks · **C** computed from M values · **NIC** not in clone. No number below rests on an
invented timestamp; every derived value names its two inputs.

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git17-wave206-landing-1212.md` -> absent; `git log --all --
studies/git17-wave206-landing-1212.md` -> 0 lines; `ls studies/ | grep -c 'git17-wave206'` -> 0.
No other row has landed this file, so this row writes it rather than standing down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_261212134753e60e5b` (fill18 study
  `git17-wave186-landing-1212`): its note chain claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX rounds, and any brief-404/mirror lag; verify the
  landed commit myself, never from note text alone. Deliverable: evidence table with row ids,
  timestamps and the LANDED sha, >= 5 dated sources, a ranked conclusion (first = do first), only
  this one file added, CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, READY with branch/sha
  and CHECK output.
- **BEST**: Every identity leg is measurable in git (one commit names the row, is an ancestor of
  HEAD, adds one file whose blob is byte-identical at the landed commit and at HEAD, absent at its
  parent), and every timing leg is bracketable without invention. The wave is a clean 19-commit
  linear chain, so apply order, spans and per-row flip lags can all be recomputed rather than
  relayed. The hub instants (claim/SEEN/READY/FIX) stay board-only, so READY->LANDED stays a
  labelled bracket; the 215 s commit->flip leg must never be relabelled as that wait.
- **DATA**: Brief clocks (B): audited row done 2026-12-12T17:14:24Z; hub flip window
  2026-12-12T17:14:03Z-17:14:53Z (19 rows landed); leader probe 2026-12-12T17:21:00Z, OPEN=0 per
  seat; other open rows: 1 READY (git1), 7 BURST mirror-404, 7 HELP7-released todo, scoped landed
  >= 901. Git clocks (M, this run): subject commit `42a2d59` at 2026-12-12T17:10:49Z (committer
  `2026-12-12T12:10:49-05:00`), parent `5666ee5`; 19 applies 2026-12-12T17:09:59Z-17:11:49Z with
  18/18 parent links linear behind feed commit `1fd5ca5` (17:00:48Z); blob
  `0a05bc1161487a62b7f8a201636bca83ccc8efff` identical at landed commit and HEAD `1e04f00`
  (committed 2026-12-12T18:40:28Z). Code (M): `notes_of` keeps `by`+`note` and drops the event
  `at` (`burst/supervisor.py:102-106`); board DB is gitignored (`.gitignore:8`) and absent.
- **PLAN**: (1) stand-down check; (2) pin filing from the row-id digits, apply order from git
  parents, done from the brief; (3) verify ancestry, blob identity landed-vs-HEAD, absence at the
  parent, single-commit file log, branch-ref absence; (4) sequence-compare apply order against the
  17 brief flip stamps; (5) compute every leg with stdlib `datetime` and bracket READY->LANDED;
  (6) first-try by `git log --all --grep` over all refs; (7) test whether the audited row's own
  winning lesson was carried into this fill17 brief; (8) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); READY->LANDED an
  explicit bracket with both bounds named, never a point value; first-try verdict with its search
  stated and scoped; >= 5 dated sources; ranked conclusion; CHECK grep measured; one file only in
  git status (the pre-existing harness-owned `opencode.json` edit is not mine, untouched and
  unstaged).

`tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this checkout (`tools/`
holds `study_freshness_check.py` only, measured 2026-12-12), so per house precedent on this seat
(`studies/git17-wave186-landing-1212.md:12`, 2026-12-12) the STUDY note lives in this, the row's
only file, before the edit it governs — the door is not claimed to pass.

## Question

The burst_lander flipped 19 git rows on 2026-12-12 (done_at 17:14:03Z-17:14:53Z, B), zeroing the
seventeen seats this fill17 brief lists, and the leader probed OPEN=0 on each at 17:21:00Z (B).
The common audit for this seat: reconstruct row `t_261212134753e60e5b`'s chain from filing to
LANDED, measure READY->LANDED, price any brief-404/mirror leg this checkout allows, and say whether
it landed first-try. This row is one link deeper than the usual recursion: the audited row is
itself the study that audited the previous landing (`studies/git17-wave174-landing-1212.md`,
2026-12-12), which in turn audited `t_261212103356cbd682` (done 11:27:34Z). So the audited row's
own winning lesson can now be tested against the very brief that replaced it.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed; row-id digits `261212134753` parsed YYMMDDHHMMSS (house encoding) | `t_261212134753e60e5b` | 2026-12-12T13:47:53Z | D | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `42a2d59af878ec6f07f5772a1a64a315d260ecd2`: subject `SL-GOAL study git17-wave186-landing-1212 [fill18] (burst agent git17, row t_261212134753e60e5b)`, committer `2026-12-12T12:10:49-05:00`, single parent `5666ee5`, author == committer, 1 file +173/-0 (`studies/git17-wave186-landing-1212.md`) | audited row | 2026-12-12T17:10:49Z | M (`git show -s --stat` this run) | commit instant; squash shape keeps seat + row id in the subject |
| E3 | Blob identity: `git rev-parse 42a2d59:studies/git17-wave186-landing-1212.md` == HEAD's blob == `0a05bc1161487a62b7f8a201636bca83ccc8efff` (31,840 bytes, 173 lines); path absent at parent `5666ee5`; `git log --all --diff-filter=D -- <path>` = 0 commits | main chain | measured 2026-12-12 | M (this run) | landed-vs-HEAD content equivalence holds; nothing removed it |
| E4 | Ancestry: `git merge-base --is-ancestor 42a2d59 HEAD` exits 0 | main chain | measured 2026-12-12 | M (this run) | the landed sha is on main, an ancestor of HEAD `1e04f00` |
| E5 | Git-visible attempt count: `git log --all --oneline --grep=t_261212134753e60e5b` = 1 commit (E2); `git log --all --oneline -- studies/git17-wave186-landing-1212.md` = 1 commit | all refs | measured 2026-12-12 | M (this run) | first-try at the git-visible level: no re-land, no second landed commit, no FIX-shaped subject |
| E6 | Branch ref for the audited row: `git for-each-ref` matching `261212134753e60e5b` = 0 (10 other `refs/heads/burst/*` refs exist) | all refs | measured 2026-12-12 | M (this run) | patch equivalence against the builder's original tip is NIC, not claimed |
| E7 | Claim/SEEN/mirror/READY/FIX instants: absent — the board DB is gitignored and absent (`.gitignore:8`), and `notes_of` keeps `by`+`note` while dropping each event's `at` epoch (`burst/supervisor.py:102-106`, read 2026-12-12) | `t_261212134753e60e5b` | code read 2026-12-12 | M/C | hub legs cannot be point values here; bracket only (below). No brief-404 is named for this row |
| E8 | Done/LANDED for the audited row | `t_261212134753e60e5b` | 2026-12-12T17:14:24Z | B (fill17 brief, git17 allocation line) | commit -> done = 215 s (D, E2/E8); 8th of 19 commits, 6th of the 17 allocated flips |
| E9 | Apply window: 19 first-parent commits 2026-12-12T17:09:59Z-17:11:49Z, 18/18 parent links verified linear, first parent `1fd5ca5` (feed, 17:00:48Z); payload mix 17 study + 1 rule (git8) + 1 code (git9) | main chain | 2026-12-12T17:09:59Z-17:11:49Z | M (`git rev-list` + parent check, this run) | 110 s apply span; apply order is the sequencing clock |
| E10 | Allocation cross-check: the 17 seat -> row-id pairs in this brief match 17 subject commits exactly; the two other window commits are `git5` `d5a2a32` (17:10:24Z) and `git29` `19572f1` (17:10:43Z), rows outside this brief's 17-seat allocation | 19 rows | 2026-12-12 | M (commits) + B (brief) | no transcription drift; denominator is 19 commits = 17 allocated + 2 interleaved |
| E11 | Flip window and order: hub done stamps 2026-12-12T17:14:03Z (git33, first) .. 17:14:53Z (git9, last), 50 s span; executed sequence comparison of the 17 allocated commits against the 17 brief stamps gives the same order, no inversion | 17 allocated rows | 2026-12-12T17:14:03Z-17:14:53Z | B (stamps) + M (order) + D (spans) | apply order == flip order on all 17 |
| E12 | Refill legs: leader probe 2026-12-12T17:21:00Z OPEN=0 on each zeroed seat (B); this row filed 2026-12-12T17:22:05Z (D, decode of `t_261212172205fd7e2b`) | git17 seat / this row | 2026-12-12T17:21:00Z / 17:22:05Z | B + D | LANDED -> probe 396 s; probe -> replacement 65 s; LANDED -> replacement 461 s |
| E13 | HEAD at replay: `1e04f00098d9a48c3425fa082a5c8f1c335973d5`, committed 2026-12-12T18:40:28Z (`2026-12-12T13:40:28-05:00`); replay freeze 2026-12-12T19:06:15Z (`date -u`, this run); working tree carries one pre-existing harness `opencode.json` edit, not this row's | this checkout | 2026-12-12T19:06:15Z | M (this run) | every M cell above is read at this HEAD, before this file existed |
| E14 | Audited row's payload self-claims re-run: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave186-landing-1212.md` -> 72 (claimed 72); `tools/study_freshness_check.py ... --today 2026-12-12` -> dated=14, exit 0 (claimed dated=14). The payload's `pytest 5093 passed` is a claim not re-run on that tree | audited row's payload | measured 2026-12-12 | M/C (grep, freshness) + P (pytest) | the audited row's two cheap CHECK claims are true; its suite count is relayed, not re-proven |
| E15 | Study chain depth: this row audits `t_261212134753e60e5b` (payload wave186, `42a2d59`) -> wave186 audits `t_261212113758523fe6` (payload wave174, `c3f1fb6`) -> wave174 audits `t_261212103356cbd682` (done 11:27:34Z) | 4 rows / 3 links | measured 2026-12-12 | M (git) + B | the recursion is three links deep; each link is evidence work, not a code ship |

## Wave position — 19 git commits in a 110-second window, 17 allocated flips in a 50-second window

All git stamps tier M (committer UTC, executed this run); all hub stamps tier B (fill17 brief);
gaps and lags tier D (executed arithmetic, stdlib `datetime`, 2026-12-12). Positions marked n/19
(full window) and n/17 (allocated).

| Pos /19 | Pos /17 | Fill | Seat | Landed commit (M, UTC) | Gap git (s) | LANDED hub (B) | Gap hub (s) | Commit->flip lag (s) |
|---:|---:|---|---|---|---:|---|---:|---:|
| 1 | 1 | fill23 | git33 | 2026-12-12T17:09:59Z `110cb07` | — | 2026-12-12T17:14:03Z | — | 244 |
| 2 | — | fill18 | git5 | 2026-12-12T17:10:24Z `d5a2a32` | 25 | n/p (outside brief) | — | n/p |
| 3 | 2 | fill18 | git35 | 2026-12-12T17:10:29Z `e773421` | 5 | 2026-12-12T17:14:09Z | 6 | 220 |
| 4 | 3 | fill18 | git44 | 2026-12-12T17:10:35Z `e52b0c2` | 6 | 2026-12-12T17:14:11Z | 2 | 216 |
| 5 | 4 | fill18 | git23 | 2026-12-12T17:10:39Z `5003bf2` | 4 | 2026-12-12T17:14:14Z | 3 | 215 |
| 6 | — | fill18 | git29 | 2026-12-12T17:10:43Z `19572f1` | 4 | n/p (outside brief) | — | n/p |
| 7 | 5 | fill12 | git39 | 2026-12-12T17:10:46Z `5666ee5` | 3 | 2026-12-12T17:14:22Z | 8 | 216 |
| **8** | **6** | **fill18** | **git17 (audited)** | **2026-12-12T17:10:49Z `42a2d59`** | **3** | **2026-12-12T17:14:24Z** | **2** | **215** |
| 9 | 7 | fill12 | git31 | 2026-12-12T17:10:53Z `334e33a` | 4 | 2026-12-12T17:14:26Z | 2 | 213 |
| 10 | 8 | fill8 | git42 | 2026-12-12T17:10:58Z `16303ce` | 5 | 2026-12-12T17:14:29Z | 3 | 211 |
| 11 | 9 | fill12 | git37 | 2026-12-12T17:11:02Z `a751192` | 4 | 2026-12-12T17:14:31Z | 2 | 209 |
| 12 | 10 | rule (SL-C) | git8 | 2026-12-12T17:11:04Z `e86303c` | 2 | 2026-12-12T17:14:34Z | 3 | 210 |
| 13 | 11 | fill18 | git38 | 2026-12-12T17:11:13Z `7fc2774` | 9 | 2026-12-12T17:14:37Z | 3 | 204 |
| 14 | 12 | fill18 | git26 | 2026-12-12T17:11:21Z `e98ef91` | 8 | 2026-12-12T17:14:40Z | 3 | 199 |
| 15 | 13 | fill12 | git18 | 2026-12-12T17:11:25Z `a95762c` | 4 | 2026-12-12T17:14:42Z | 2 | 197 |
| 16 | 14 | fill1b | git7 | 2026-12-12T17:11:31Z `70dbbeb` | 6 | 2026-12-12T17:14:45Z | 3 | 194 |
| 17 | 15 | fill4 | git10 | 2026-12-12T17:11:39Z `610f1eb` | 8 | 2026-12-12T17:14:48Z | 3 | 189 |
| 18 | 16 | fill16 | git24 | 2026-12-12T17:11:44Z `a487ff9` | 5 | 2026-12-12T17:14:50Z | 2 | 186 |
| 19 | 17 | code (SL-A) | git9 | 2026-12-12T17:11:49Z `6ff5f36` | 5 | 2026-12-12T17:14:53Z | 3 | 184 |

Executed this run: git span 110 s, gaps median 4 s, range 2-25 s; hub span 50 s, gaps median 3 s;
allocated commit->flip lags n=17, min 184 s, max 244 s, mean **207.18 s**, median **210 s**,
spread **60 s** = 110 - 50 (D). The lag falls monotonically 244 -> 184 s because the commit
cadence is about twice the flip cadence. The audited row is 8th of 19 commits and 6th of the 17
allocated flips, with neighbours git39 (216 s) and git31 (213 s).

## Stage durations (audited row; stdlib `datetime` from E1/E2/E8/E12)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T13:47:53Z -> unknown, inside [filed, commit] | bracket inside 12,176 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 12,176 s above | D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit, gate order, `superleader/land_gate.py:108-159`) -> 17:10:49Z | inside [0, 12,176] s | D (E2/E7) |
| **READY -> LANDED W** | unknown (>= filed, <= commit) -> 17:14:24Z | **bracket 215-12,391 s** (215 s iff READY sat at squash time; 12,391 s iff READY at filing) | D (E1/E2/E7/E8) |
| filed -> commit | 2026-12-12T13:47:53Z -> 17:10:49Z | **12,176 s = 3h22m56s** | D (E1/E2) |
| commit -> done | 2026-12-12T17:10:49Z -> 17:14:24Z | **215 s = 3m35s** | D (E2/E8) |
| filed -> done (total) | 2026-12-12T13:47:53Z -> 17:14:24Z | **12,391 s = 3h26m31s** | D (E1/E8) |
| LANDED -> probe | 2026-12-12T17:14:24Z -> 17:21:00Z | **396 s = 6m36s** | D (E8/E12) |
| probe -> this row filed | 2026-12-12T17:21:00Z -> 17:22:05Z | **65 s = 1m05s** | D (E12) |
| LANDED -> this row filed | 2026-12-12T17:14:24Z -> 17:22:05Z | **461 s = 7m41s** | D (E8/E12) |

Note chain as far as this checkout proves it: filed 2026-12-12T13:47:53Z (E1, decoded) ->
[claim / SEEN / mirror / READY / FIX instants not in checkout, E7; all inside the 12,176 s
filed->commit bracket] -> lander squash applied 2026-12-12T17:10:49Z as `42a2d59` (E2) -> done /
LANDED 2026-12-12T17:14:24Z (E8). Commit -> done is 215 s = 1.735% of filed -> done, so **98.265%**
of this row's life is pre-commit wait-for-drain.

## Findings

**F1 — 98.265% of this row's life is pre-commit; the commit->flip leg is short and inside the
wave band.** Filed -> commit is 12,176 s of the 12,391 s total; commit -> done is 215 s (D). Across
the 17 allocated rows the same leg runs 184-244 s (median 210 s, mean 207.18 s), so this row sits
5 s above the wave median. The pre-commit leg, not seat pace or lander speed, dominates the row's
life — the same shape as this seat's wave174 (3.44% commit share) and wave186 (2.75%) audits.

**F2 — Apply order == flip order on all 17 allocated rows, with two interleaved commits.** Executed
sequence comparison this run: filtering the 19-commit first-parent window to the 17 allocated row
ids yields exactly the brief's flip order, and each of the 17 parent links is verified (E9/E10/E11).
The two interleaved commits are git5 `d5a2a32` and git29 `19572f1`, both rows for other fills that
this brief does not allocate. Position claims must carry the denominator: 17 allocated inside a
19-commit window; the audited row is 8/19 and 6/17, not "8 of 17".

**F3 — The lag spread is exactly the span difference, and it is the diagnostic.** Apply span 110 s
vs flip span 50 s; with order preserved, lag spread = 110 - 50 = **60 s**, and the measured spread
(244 - 184 s) is exactly 60 s (E9/E11, D). This has now held on four measured waves on this seat:
wave174 (43 vs 40 s, spread 6), wave37 (348 vs 129 s, spread 219), wave186 (91 vs 57 s, spread 34),
and this wave (110 vs 50 s, spread 60). Any future wave where the identity breaks is an ordering
inversion, and that is the signal worth alerting on — not per-row lander speed.

**F4 — READY->LANDED is still a bracket, one wave after this seat asked for the point value.** The
audited row's own study closed with "write `ready_at` and `ready_sha` into the LANDED note at flip
time" (`studies/git17-wave186-landing-1212.md:121`, 2026-12-12). The fill17 brief one wave later
still relays only `done_at`, and the LANDED note still carries no READY second or sha (E7). So W is
**215 s <= W <= 12,391 s** — conditioned on READY falling after filing and at/before the squash
(gate order, M code). Quoting 215 s as a READY wait would repeat the fabrication this seat's
wave174 audit already censored.

**F5 — First-try at the evidence-available level; attempt count n/p beyond git.** Exactly one
commit ever introduced the audited row's file, and exactly one commit named its row id at measure
time (E5); no second landing, no FIX-shaped or rebase commit in the clone. "First-try" is scoped to
git-visible history — a board-only FIX that left no commit would be invisible here and is not
claimed absent. Kit K05 has no evidenced FIX to answer for this row.

**F6 — The landed content survived; no Feed commit removed it.** Blob `0a05bc11` is byte-identical
at the landed commit and at HEAD `1e04f00`, absent at the parent `5666ee5`, and no deletion commit
exists for the path (E3). This is the wave175 git8 failure mode not repeating
(`studies/git8-wave175-landing-1212.md`, 2026-12-12). Landed-object equivalence is proven;
landed-vs-original-tip is NIC because no `burst/t_261212134753e60e5b` ref survives (E6).

**F7 — The refill's volatile leg is still the census, and probe->filed is the fastest yet.** This
seat's LANDED -> probe series is 535 s (wave174), 124 s (wave175 git8), 40 s (wave186), now
**396 s**; the probe -> replacement series is 89, 150, 186, now **65 s** (E12; D). The 396 s census
leg dominates the 461 s LANDED -> filed total, so the optimisation target is the probe cadence, not
the filing step. Single observation per wave (n=1 each), stated as a trend to meter, not a fleet
rate. No brief-404/mirror leg is named for this row and its brief was readable at freeze, so none is
priced (E7).

**F8 — The seat's own winning lesson was not carried into the next brief.** The audited row's
study ranked "quote both windows in the brief allocation — the git apply window (first/last commit
sha + UTC) and the hub flip window (first/last done stamp)" as its winner
(`studies/git17-wave186-landing-1212.md:121`, 2026-12-12). The fill17 brief that replaced it quotes
the hub window and per-seat `done_at` but **not** the git apply window (17:09:59Z-17:11:49Z, 19
commits), and it still carries no READY at/sha. The same git archaeology this study had to perform
is therefore paid again. A study winner has no force unless the next brief is generated by a tool
that enforces it; prose in a landed study is not a carry mechanism.

**F9 — A relayed statistic in the same wave was wrong by 5 s until recomputed.** The sibling study
for this wave prints the allocated band as "184-244 s (mean 207.18 s, n=17)" and its median as
215 s (`studies/git26-wave206-landing-1212.md:192,266`, 2026-12-12), but sorting the same 17 lags
gives **[184, 186, 189, 194, 197, 199, 204, 209, 210, 211, 213, 215, 215, 216, 216, 220, 244]**,
whose median is **210 s** (D, this run). Mean, min and max agree, so the slip is median-only —
but it is exactly the class of relayed number that a lead quotes downstream. Every number in this
file is recomputed from its two inputs; where a sibling's number disagrees, the recomputation is
named.

## Ranked fleet lessons (first = do first)

Criteria, stated before scoring: (1) recoverable seconds on the next similar wave, weight 0.30;
(2) measurability of the claim, 0.25; (3) no added landing latency, 0.15; (4) false-block safety,
0.15; (5) cost, 0.10; (6) coverage of the measured gaps (E7, E10, E12, F8, F9), 0.05. A lesson
this evidence cannot support scores last. Every prior winner is re-checked for adoption; a rule
that failed 3+ cuts unchanged is re-formed rather than repeated (S02).

| Rank | Lesson | Rec. | Meas. | Lat. | Safe | Cost | Cov. | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Make the brief generator carry the prior winner: per allocated seat emit row id, `done_at`, READY `at`/sha (when present), and the wave's git apply window (first/last commit sha + UTC); a test goes red if any allocated line lacks the git window while a commit window exists.** The wave186 winner was not adopted one wave later (F8), and READY->LANDED stayed a 12,176 s-wide bracket (F4). This converts a repeated archaeology run into one generated line and one red/green test — the only mechanism that has actually held on this seat | 5 | 5 | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Write `ready_at` + `ready_sha` into the LANDED note at flip time (lander change).** The lander holds the row and its note events when it flips; appending the READY event's `at` and the pushed builder sha turns every future W from a bracket into a point value and preserves the carrier the rewrite destroys. This is the wave186 #1 ask re-formed as "do it in the lander, not the brief", because the brief route has now failed twice (F4) | 5 | 5 | 5 | 5 | 4 | 4 | **4.85** |
| 3 | **Report study-class and code/rule-class landings as two classes, parsed from the subject prefix.** This brief's 17 allocated rows are 15 studies + 1 rule (git8) + 1 code (git9); ages run 850 s (git9) to 20,203 s (git24), a 23.8x spread inside one 50 s flip window (E9/E10; wave table). Action: split the existing wave report by the prefix already in every subject (`SL-GOAL` vs `SL-C`/`SL-A`); zero new tool, and no pooled rate can hide the study backlog again | 4 | 4 | 5 | 5 | 5 | 4 | **4.40** |
| 4 | **Meter the refill census leg (LANDED -> probe -> replacement filed) as its own series.** 396 s + 65 s here vs 40 s + 186 s (wave186), 124 s + 150 s (wave175), 535 s + 89 s (wave174): the census leg, not probe->filed, is the volatile part (F7). Action: compute both legs from the probe and the replacement row's id at each freeze; alert on the census leg | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** |
| 5 | **Recompute relayed statistics before quoting them.** The sibling study's median is 215 s; the same 17 lags recompute to 210 s, while mean/min/max agree (F9). Action: any brief or study that quotes a band re-derives it from the raw per-row table, and a mismatch is reported as a finding, not smoothed | 3 | 4 | 5 | 5 | 5 | 3 | **3.95** |
| 6 | **Enumerate the whole git window and attach the denominator.** 19 commits = 17 allocated + 2 interleaved (git5, git29; E10). Position claims without the interleaved count mislead a later audit; the audited row is 8/19 and 6/17, never "8/17" | 3 | 5 | 3 | 5 | 5 | 3 | **3.75** |
| 7 | **Keep pointer-before-removal for landed bytes.** It did not bite this wave (F6), but the failure mode is on record (git8 wave175), so the rule stays until removal stops happening without an index pointer | 2 | 3 | 4 | 3 | 4 | 3 | **2.85** |
| 8 | **Never invent the LANDED or READY second.** The only evidence class that failed on prior waves on this seat: assuming the probe window misdates a row by minutes (F4, E7). It is the practice every lesson above replaces | 1 | 2 | 2 | 2 | 5 | 1 | **1.70** |

**Winner: lesson 1 first — make the brief generator carry the prior winner, with a red/green test.**
First executable step: add to the brief generator a per-seat block that emits row id, `done_at`,
READY `at`/sha when the hub has one, and the wave's git apply window (first and last commit sha +
UTC); then add a test that fails when an allocated seat line lacks the git window while the window
exists. Baseline this wave (git span 110 s, hub span 50 s, lag band 184-244 s, median 210 s,
measured 2026-12-12) and compare the next wave's generated fields against the same numbers. Lesson
2 is the fallback if the brief route stays manual: the lander already has the READY event, so it
can write the point value at flip time. Lessons 3-8 keep the gain visible and the numbers honest.

## Risks

- Hub instants (`done_at`, probe, other-open-rows, scoped landed) are brief-relayed board facts, not
  in this clone; if the hub clock moves, the 215 s flip and the 461 s refill move together, while
  filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (E1); every age and cohort leg inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is the bound 215-12,391 s, and any point value would be
  invented. The audited row's READY sha is not in the clone and not claimed.
- `git fsck --no-reflogs --unreachable` being empty bounds only unreachable *commits*; it does not
  prove the builder branch never existed — absence is lifecycle, not error.
- The wave206 study-cohort statistics use the 17 allocated `done_at` values; git5 and git29 are
  outside the brief and are never interpolated.
- F9's correction compares this run's sorted list with a sibling study's printed median; if the
  sibling used a different 17-value set, the disagreement is about set membership, not arithmetic.
  The raw 17 values are printed above so the comparison can be re-executed.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present at
  freeze) is not this row's work and is excluded from the commit.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (`t_261212172205fd7e2b`): git17 allocation `t_261212134753e60e5b` done 17:14:24Z; wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >= 901 cycle206); one git1 READY row; 7 BURST mirror-404; 7 HELP7-released todo | 2026-12-12 | data (0d) | E8, E12, F7, F8; other-open-rows section |
| S2 | Squash `42a2d59af878ec6f07f5772a1a64a315d260ecd2` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `5666ee5`, 1 file +173, blob `0a05bc11` == HEAD | 2026-12-12T17:10:49Z | tool/git (0d) | E2-E6; F1, F6 |
| S3 | Wave-206 batch replay: `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each, all ancestors of HEAD `1e04f00`; 17 study + 1 rule + 1 code | 2026-12-12 | tool/git (0d) | wave table; F2, F3, F8 |
| S4 | Landed payload `studies/git17-wave186-landing-1212.md` (this row's own study): winner line 121, F4 line 98, self-claims grep 72 and freshness dated=14 re-run, STUDY note lines 14-20 | 2026-12-12 | tool (0d) | E14, E15; F4, F8 |
| S5 | Same-seat predecessor studies: wave174 (hub LANDED/flip rows 122-123, READY bracket lines 203-208), wave186 (refill 40 s + 186 s, band centre 202.5 s), wave37 (348 vs 129 s, spread 219) | 2026-12-12 | tool (0d) | F3, F7; ranked criteria |
| S6 | Cross-seat sibling, same wave: `studies/git26-wave206-landing-1212.md` (batch table line 136, band/median lines 192-193, 266; pre-commit 98.4% lines 114-116) | 2026-12-12 | tool (0d) | F1, F9; ranked rule 5 |
| S7 | Cross-seat precedent: `studies/git8-wave175-landing-1212.md` (Feed removal failure mode; refill 124 s + 150 s) | 2026-12-12 | tool (0d) | F6, F7 |
| S8 | Code read: `notes_of` drops note `at` (`burst/supervisor.py:102-106`); land-gate READY/SEEN/FIX rules (`superleader/land_gate.py:108-159`); board DB gitignored (`.gitignore:8`) | 2026-12-09 (last touch) | tool (0d) | E7; F4 |
| S9 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F7 |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method class at
the 2026-12-12 reference. Proven math (not counted as a source): duration arithmetic, spans,
ratios, medians, means.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured: one
READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed (mirrors
arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for BRIEF-MIRROR or
a leader slice rather than rebuilding the brief; 7 HELP7-released rows are todo-unclaimed with
pickup pending ~3 h — evidence only; scoped landed >= 901 (cycle206). None of these is this row's
work and none is re-counted here.

## FILES

studies/git17-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave206-landing-1212.md
  --today 2026-12-12`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave206-landing-1212.md`
  -> **78**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave206-landing-1212.md
  --today 2026-12-12` -> `dated=12 oldest=2026-12-09 reference=2026-12-12`, exit 0.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 151.90s
  (0:02:31)**, exit 0.
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) and
  `?? studies/git17-wave206-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_261212172205fd7e2b`; the tip sha of the commit that adds only
`studies/git17-wave206-landing-1212.md` is the commit that carries this file (the supervisor push
records it; the lander rewrites it on landing). The brief CHECK, freshness tool and full-suite
outputs above go on the row note with the READY, per Done-when 3.

## FILES

studies/git17-wave206-landing-1212.md (new — this file only)
