# Wave30 landing audit (git29): first of 7 commits, commit->note lag 120 s, READY second absent from the clone

Slug: `git29-wave30-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_261212023510d028a7 (SL-GOAL study git29-wave27-landing-1212
[fill20], done 2026-12-12T03:41:14Z per brief) ·
This row: t_261212035155d89d48 (fill5 cycle134 replacements).

Freeze times (stated, never smoothed over): the 7-commit chunk
2026-12-12T03:39:14Z-03:39:26Z (12 s, git-measured) and the 5 allocated
LANDED notes 03:41:14Z-03:41:29Z (15 s, brief-relayed); leader probe
03:51:38Z with OPEN=0 for git2/git5/git7/git8/git29 (brief); this
clone's HEAD is `a6574fd0790296ab6ce0027754260338c5213d8e` at
2026-12-12T03:53:11Z. Nothing after that HEAD is evidence here. The
label "wave30" is brief-supplied: no commit subject in the chunk's
history carries it (measured 2026-12-12, git log below).

Stand-down (Done-when 0): `studies/git29-wave30-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file), so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave27-landing-1212.md:21-28`) the note ships inside
the deliverable and the operative checks are the freshness tool and
the brief CHECK.

- ASKS: audit seat git29's own landed row `t_261212023510d028a7` from
  the 03:41Z flips - its full note chain as far as this clone carries
  it (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->
  LANDED latency or an honest bound, first-try or FIX-rounds, squash
  equivalence of the brief's LANDED landing verified rather than
  assumed, >=5 dated sources, and a ranked fleet lesson (first = do
  first). One new file only, this slug. Note the separate HELP-blocked
  git29 row as board evidence only; do not touch it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-wave27-landing-1212.md`, added by
  `29401354e39b`); the two-clock method, the squash three-way test and
  the blocked-sibling framing are proven for sibling seats
  (`studies/git29-wave27-landing-1212.md:134-146,174-188`). The gap
  this file owns is the 03:41Z cut for git29: measured position 1 of
  the 7-commit chunk, the 120 s commit->note lag against a 120-123 s
  allocated-cohort band (against 198-217 s in the wave27 cut), and the
  two interleaved non-allocated commits inside the chunk - all
  recomputed from git this session, no number invented where the hub
  second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill5 cycle134): five
  flips done 03:41:14Z-03:41:29Z zeroing git2/git5/git7/git8/git29;
  probe 03:51:38Z OPEN=0 each; HELP-blocked 7 still blocked incl.
  git29. (2) Git, measured this session: `29401354e39b` committer
  2026-12-11T22:39:14-05:00 (= 03:39:14Z 2026-12-12), single parent
  `405c3d3cb493`, one file added
  `studies/git29-wave27-landing-1212.md` +345/-0; the same blob
  `4c8d0cc4faf0` at that commit and at HEAD; 7-commit chunk
  03:39:14Z-03:39:26Z (12 s), subject first. (3) Row-id filing decode
  (encoding at `tests/test_fill23_claim_to_land_1210.py:147-149`):
  subject filed 2026-12-12T02:35:10Z (derived). (4) Negative result,
  verified 2026-12-12: grep for the subject row id in the pre-existing
  tree (before this file) returns only hits inside the landed subject
  study (`studies/git29-wave27-landing-1212.md:6,289,324,327`), and
  its READY line (`:324-325`) carries no timestamp; the hub board and
  its SEEN/READY seconds are not in this clone. All intervals are
  stdlib `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs for the subject and the four
  other allocated rows, and place the allocated five inside the full
  7-commit chunk; (4) bound READY->LANDED instead of inventing it;
  (5) rank fleet lessons; (6) checker sub-agent runs the brief CHECK,
  the freshness tool and the full pytest, and its output goes in the
  Check section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-wave27-landing-1212.md:80-83,339-341`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212023510d028a7` was flipped done at
03:41:14Z on the hub-note clock, first of the five flips
03:41:14Z-03:41:29Z that zeroed git2/git5/git7/git8/git29, leaving the
seat at OPEN=0 by the 03:51:38Z probe. Its landed commit
`29401354e39b` carries committer time 03:39:14Z. Which clock was this
row actually on, how tight is the commit->note lag across the five
allocated rows compared with the previous wave's cut, and how long was
READY->LANDED when the READY second itself is nowhere in this clone?
Answer the stamps force: the landed commit is on main, blob-identical
at HEAD, squash equivalence verified (F1); the commit->note lag is
120 s for this row inside a 120-123 s allocated band (F2), roughly
half the 198-217 s band measured for wave27, so the pooled offset is
wave-dependent, not a constant; and READY->LANDED is only boundable
(<=3844 s to commit from filing), not point-measurable, because the
clone carries no READY second for this row (F3). The seat's separate
HELP-blocked row is board evidence only and does not park the seat
(F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill20), added by `29401354`:
   `studies/git29-wave27-landing-1212.md` - its own READY line names
   only the branch (`:324-325`), its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing (`:322-323`), and
   its DONE-10/10 already records the unstaged-`opencode.json`
   precedent (`:80-83`). This file audits that landing in the 03:41Z
   cut; it does not re-measure the wave27 cohort.
2. Fill19/fill27 landed-rate study (git19, fill8),
   `studies/fill19-fill27-landed-rate-1212.md:74-76,80-91` - the
   2026-12-12T01:27:04Z freeze listing git29 among the 7 HELP-blocked
   rows (git13/21/28/29/41/5/6), and the git/brief/derived clock
   discipline this file follows.
3. Fill23 claim-to-land carrier (git27),
   `tests/test_fill23_claim_to_land_1210.py:140-149` - row-id filing
   encoding and the leg definitions (READY->commit, commit->LANDED
   note kept apart; the pooling trap).
4. HELP-blocked release carrier (git13 seat),
   `tests/test_help_blocked_release_1210.py:133-135` (E1/E2 snapshot
   2026-12-11T04:12:41Z): git13/git28/git29 fill24 rows were 3 blocked
   HELP rows while 12 landed 04:10:58Z-04:12:45Z - the earliest
   in-tree freeze naming git29's blocked sibling.
5. Code re-read this session: `notes_of` builds `{by, note}` and drops
   the `at` field (`burst/supervisor.py:102-106`) - the in-repo reason
   a READY second cannot be recovered from board consumers that use it.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill5 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `a6574fd07902` at 2026-12-12T03:53:11Z; the brief's probe
03:51:38Z is the cohort-side freeze.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212023510d028a7` | 02:35:10Z | derived (row-id) | id digits `261212023510` as YYMMDDHHMMSS UTC |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree (before this file): subject row id occurs only at `studies/git29-wave27-landing-1212.md:6,289,324,327` |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_261212023510d028a7`) | absent (second) | `studies/git29-wave27-landing-1212.md:324-325`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | Landed commit `29401354e39b233b92c99d151624456421dd6536` | 03:39:14Z (2026-12-11T22:39:14-05:00) | committer / git-measured | `git show 29401354`: single parent `405c3d3cb493`, `studies/git29-wave27-landing-1212.md` +345/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text done at 03:41:14Z) | 03:41:14Z | hub note / brief-relayed | this row's brief, git29 allocation (t_261212023510d028a7 done 03:41:14Z) |
| 6 | Chunk position | #1 of 7 commits, 03:39:14Z-03:39:26Z (12 s span); successor #2 git8 at 03:39:16Z (gap 2 s) | git-measured | `git log 405c3d3..387d5f0` 2026-12-12 (n=7 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 03:51:38Z | hub / brief-relayed | this row's brief, Intent (leader probe 03:51:38Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for this row in brief or clone | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-wave27-landing-1212.md:322-323`); parent `405c3d3` is the FIX for a different row (t_261212021054a428f4, 03:33:12Z) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle134 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows; `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 5 flips 03:41:14Z-03:41:29Z (git2/git5/git7/git8/git29); 20 seat-rows claimed-stuck BURST brief-404 noted in brief, out of scope here | hub / brief-relayed | this row's brief, Intent + Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 3844 s (64m04s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 120 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 3964 s (66m04s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=3844 s / <=3964 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=5 | 120-123 s, median 121 s, mean 121.4 s | committer -> hub note | measured (5 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 12 s (7 rows; allocated subset 03:39:14Z-03:39:26Z); allocated notes 15 s (03:41:14Z-03:41:29Z); note order == commit order 5/5 for allocated rows | both | measured |

| Seat | Row | Filed (derived) | Commit (git) | Chunk # | Note (brief) | filed->commit | commit->note |
|---|---|---|---|---|---|---|---|
| git29 | t_261212023510d028a7 | 02:35:10Z | 03:39:14Z `29401354` | 1 | 03:41:14Z | 3844 s | 120 s |
| git8 | t_2612120234465420f1 | 02:34:46Z | 03:39:16Z `bd291cc0` | 2 | 03:41:17Z | 3870 s | 121 s |
| git2 | t_26121202532583d7e3 | 02:53:25Z | 03:39:20Z `3fbb10af` | 4 | 03:41:21Z | 2755 s | 121 s |
| git7 | t_2612120224157b21d3 | 02:24:15Z | 03:39:24Z `7741dbfb` | 6 | 03:41:26Z | 4509 s | 122 s |
| git5 | t_261212004828d58736 | 00:48:28Z | 03:39:26Z `387d5f09` | 7 | 03:41:29Z | 10258 s | 123 s |

Chunk #3 (git3, `b450b8da`, 03:39:18Z) and #5 (git4, `e748c8fa`,
03:39:21Z) are non-allocated commits interleaved inside the same 12 s
span (git-measured, same replay); the allocated five sit at positions
1, 2, 4, 6, 7 of 7.

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `29401354e39b` sits on main's linear chunk chain (single
parent `405c3d3cb493`, the 03:33:12Z supervisor FIX), adds exactly one
file (`studies/git29-wave27-landing-1212.md`, +345/-0), is an ancestor
of HEAD (`merge-base --is-ancestor` exit 0, measured 2026-12-12), and
its blob `4c8d0cc4faf0bf898e4fcfdb0441bf5bc9a5df03` is identical at
HEAD (the path diff vs HEAD is empty). The subject line carries seat +
row id, the surviving join key after a squash. There is no second,
branch-side commit to diff against - the committer is the lander
(`B4L Fleet`, measured on the commit), as on all 7 chunk commits. Any
future audit quoting a brief-relayed done time should run this same
ancestor+blob test before treating the sha as landed content; here
it passes exactly, so the subject study at HEAD is byte-for-byte the
study that landed.

F2. **Two clocks, a tighter lag: the hub note trails the commit by
120-123 s here, against 198-217 s in the wave27 cut.** Subject lag
120 s (03:39:14Z commit -> 03:41:14Z note) is the minimum of the
allocated band 120-123 s (n=5, median 121 s, mean 121.4 s, computed
2026-12-12), and the lags in commit order read 120, 121, 121, 122,
123 s - note order equals commit order 5/5, with allocated commit
gaps 2, 4, 4, 2 s against note gaps 3, 4, 5, 3 s. The wave27 cut
measured the same quantity at 198-217 s (median 212 s, n=20;
`studies/git29-wave27-landing-1212.md:169,190-206`). Two facts follow
without any causal claim: the median offset moved by ~91 s between
cuts (212 -> 121), and the width shrank from 19 s to 3 s on a
smaller n (20 -> 5), so cross-wave pooling of READY->LANDED on the
note clock is unsound in both centre and spread. Whether the tighter
band is one lander flush, a smaller chunk, or timing luck cannot be
separated from this clone - the lander log is not in it (labelled
hypothesis, rank 4), and no cause is asserted.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line
(`:324-325`) names the branch but no second, and `notes_of` drops
`at` (`burst/supervisor.py:102-106`) so board consumers cannot
recover it either. What is measurable: filed->commit 3844 s and
filed->note 3964 s, which bound READY->LANDED above (READY at the
earliest precedes the commit). Reporting a point READY latency for
this row would invent a hub second; the honest statement is the
bound plus the 120 s commit->note split (F2). This is the second
consecutive cut for this seat with the same absence (wave27, F3
there), so it is a standing instrumentation gap, not a one-off.

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone, and the
subject study's own Check reporting a green full suite at landing
(`5069 passed`, `studies/git29-wave27-landing-1212.md:322-323`). The
FIX commit immediately before the chunk (`405c3d3`, 03:33:12Z) names
a different row (`t_261212021054a428f4`) and is parent context, not
this row's FIX round. That is first-try by every artefact in the
clone. The caveat: a FIX round trip that never reached git or this
brief would be invisible here for the same reason F3's READY second
is - hub notes are not in the clone. "First-try" for this row means
first-try-in-evidence, stated as such. (Contrast git5 in the same
five, whose brief allocation records two FIX rounds before landing;
per-row verdicts, never a cohort verdict.)

F5. **The blocked sibling never parked the seat.** Three freezes name
git29's separate HELP-blocked row: 2026-12-11T04:12:41Z snapshot
(`tests/test_help_blocked_release_1210.py:133-135`, git13/git28/git29),
2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and the cycle134 freeze in this row's
brief (2026-12-12, same 7 still blocked). Across all three the seat
nevertheless took and landed the fill20 row audited here and now
holds this fill5 row - per-row routing, not seat-level verdicts.
Blocked is not OPEN and does not count against the seat's OPEN=0
reading at the 03:51:38Z probe; the blocked row's own release is
decided by its own newest notes, evidence only, untouched here. Its
row id is not in this tree and is not invented.

F6. **The seat zeroed 624 s after its LANDED note.** Subject note
03:41:14Z, probe 03:51:38Z OPEN=0 for git29 (744 s after the subject
commit) - the brief's premise for this fill5 row. On either clock
the seat was empty before the probe, and this fill5 study is the
replacement work, not a continuation of the landed row. The
interleaved git3/git4 commits (#3, #5) are a counting warning: an
audit that counted only the five allocated rows would still get the
right span (12 s) by luck of git29-first/git5-last, but would
under-count the chunk denominator (5 vs 7) and mis-state positions
(F2 table). Chunk composition must be read from git, not from the
allocation list.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:102-106`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs - now observed absent in two consecutive cuts for this seat. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the note lag into latency, across waves least of all**: report filed->commit (git) and commit->note separately. The offset's median moved 212 s -> 121 s and its width 19 s -> 3 s between the wave27 and 03:41Z cuts (F2), so a pooled number is not comparable wave to wave. | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Read chunk composition from git, not the allocation list**: count all commits between the chunk's first parent and last commit (here 7, allocated positions 1,2,4,6,7), so denominators and positions are not allocation artefacts (F6). | 4 | 5 | 4 | **4.30** | Do on every landing audit; one `git log` range |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset, whose centre and width both move between waves. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:102-106` (`notes_of` keeps `at` per event)
  and the lander note writer where the LANDED note is composed
  (external `burst_lander`; in-repo dispatch surface is the burst
  workflow) to add `commit_at`.
- Red first, then green: a test with a fake board row carrying events
  at filed 2026-12-12T02:35:10Z, commit 03:39:14Z, note 03:41:14Z
  (labelled git-measured / brief-relayed in the docstring) asserting
  (a) `notes_of` preserves `at`, (b) filed->commit computes 3844 s and
  commit->note 120 s as separate legs, (c) a missing READY second
  reports the bound, never 0. Today `notes_of` drops `at`: red. Land
  the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days (after 2026-10-13), method
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - five flips 03:41:14Z-03:41:29Z, probe 03:51:38Z OPEN=0, HELP-blocked 7 incl. git29 - 2026-12-12 - row t_261212035155d89d48 brief (relayed)
- tool: landed subject commit `29401354e39b` (parent, stat, blob, chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:322-325` (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, two-clock method) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169,190-206` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76,80-91` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-10 - `tools/study_freshness_check.py:2-8,73-77` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 03:41:14Z - 03:39:14Z = 120 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave30-landing-1212.md` -> 47 (checker run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-wave30-landing-1212.md` -> exit 0, `dated=11
  oldest=2026-10-13 reference=2026-12-12` (checker run 2026-12-12).
- Stand-down (Done-when 0): path absent at build start (measured
  2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `29401354e39b` is an
  ancestor of HEAD; blob
  `4c8d0cc4faf0bf898e4fcfdb0441bf5bc9a5df03` identical at
  `29401354e39b` and HEAD; `git diff 29401354..HEAD` on the subject
  file empty.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  02:35:10Z -> 03:39:14Z = 3844 s; 03:39:14Z -> 03:41:14Z = 120 s;
  02:35:10Z -> 03:41:14Z = 3964 s; chunk commit span 12 s, allocated
  note span 15 s; allocated lags 120-123 s (n=5, median 121 s, mean
  121.4 s); note->probe 624 s.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309
  xfailed in 221.79s` (checker run 2026-12-12).
- READY: branch `burst/t_261212035155d89d48`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_261212035155d89d48)

- STUDY (FIRST-GO): ASKS git29 landed-row 03:41Z audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed done 03:41:14Z vs git-measured
  commit 03:39:14Z, cohort lag band 120-123 s (n=5), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave30-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave30-landing-1212.md (new)
