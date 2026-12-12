# Wave27 landing audit (git29): #17 of 25 on both clocks, commit->note lag 215 s, READY second absent from the clone

Slug: `git29-wave27-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Row (subject): t_261212015035c975ec (SL-GOAL study, fill21 cycle121
replacements, landed 2026-12-12T02:28:19Z per brief) ·
This row: t_261212023510d028a7 (fill20 cycle125 replacements).

Freeze times (stated, never smoothed over): wave commits
2026-12-12T02:24:12Z-02:25:20Z (68 s, git-measured) and LANDED notes
02:27:41Z-02:28:38Z (57 s, brief-relayed); leader probe 02:34:33Z with
OPEN=0 for this seat (brief); 5 READY rows still awaiting verdicts at
the cycle125 freeze - git1/git3/git4/git5/git6, READYs 02:11-02:14Z
(brief); this clone's HEAD is `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`
at 2026-12-12T02:53:28Z. Nothing after that HEAD is evidence here.

Stand-down (Done-when 0): `studies/git29-wave27-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file, and no `*wave27*` slug existed under `studies/`), so no
sibling row landed this slug first and nothing is stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-mirrorcohort-landing-1212.md:22-26`) the note ships
inside the deliverable and the operative checks are the freshness tool
and the brief CHECK.

- ASKS: audit seat git29's own landed row `t_261212015035c975ec` from
  the 02:28Z wave - its full note chain as far as this clone carries it
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency or an honest bound, first-try or FIX-rounds, squash
  equivalence of the brief's LANDED landing verified rather than
  assumed, >=5 dated sources, and a ranked fleet lesson
  (first = do first). One new file only, this slug. Note the separate
  HELP-blocked git29 row as board evidence only; do not touch it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-mirrorcohort-landing-1212.md`,
  added by `38f2a4e12634`); the squash-verification three-way test and
  the blocked-sibling framing are proven for sibling seats
  (`studies/git28-tworow-landing-1212.md:84-114,148-149`). The gap this
  file owns is the wave27 cut for git29: measured position 17 of 25 in
  the wave chain, the 215 s commit->note lag against a 198-217 s
  allocated-cohort band, and the 19 s lander pause immediately after
  the pre-gap chunk - all recomputed from git this session, no number
  invented where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill20 cycle125):
  subject LANDED 02:28:19Z; wave of 25 LANDED 02:27:41Z-02:28:38Z;
  probe 02:34:33Z OPEN=0 per seat; 5 READY rows awaiting verdicts
  (git1/git3/git4/git5/git6, READYs 02:11-02:14Z); HELP-blocked 7
  still blocked incl. git29. (2) Git, measured this session:
  `38f2a4e1263403471e35c02798d4b10a1fb9a8f6`, committer
  2026-12-11T21:24:44-05:00 (= 02:24:44Z 2026-12-12), single parent
  `1868a780efce`, one file added
  `studies/git29-mirrorcohort-landing-1212.md` +298/-0; the same blob
  `1c01da2b394c` at that commit and at HEAD; wave of 25 commits
  spanning 02:24:12Z-02:25:20Z (68 s), subject at #17. (3) Row-id
  filing decode (encoding at
  `tests/test_fill23_claim_to_land_1210.py:147-149` in the subject
  study's reading): subject filed 2026-12-12T01:50:35Z (derived).
  (4) Negative result, verified 2026-12-12: grep for the subject row
  id in the pre-existing tree (before this file) returns only 4 hits,
  all inside the landed subject study
  (`:5,247,279,282`), and its READY line (`:279-280`) carries no
  timestamp; the hub board and its SEEN/READY seconds are not in this
  clone. All intervals are stdlib `datetime` arithmetic computed
  2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs and the allocated-cohort lag
  band for all 20 rows named in the brief; (4) bound READY->LANDED
  instead of inventing it; (5) rank fleet lessons; (6) checker
  sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output goes in the Check section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-mirrorcohort-landing-1212.md:67-69,292-294`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212015035c975ec` landed in the wave that
flushed 25 rows between 02:24:12Z and 02:25:20Z on the commit clock
(02:27:41Z-02:28:38Z on the hub-note clock), leaving the seat at OPEN=0
by the 02:34:33Z probe. Which clock was this row actually on, was the
landing ever a separate branch tip needing squash proof, and how long
was READY->LANDED when the READY second itself is nowhere in this
clone? Answer the stamps force: the landed commit is on main,
blob-identical at HEAD, squash equivalence verified (F1); the
commit->note lag is 215 s inside a 198-217 s allocated-cohort band
with a visible break after a 19 s lander pause (F2), so any note-clock
latency overstates git landing time by ~3.5 min for every row in the
wave; and READY->LANDED is only boundable (<=2049 s to commit from
filing), not point-measurable, because the clone carries no READY
second for this row (F3). The seat's separate HELP-blocked row is
board evidence only and does not park the seat (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill21), added by `38f2a4e`:
   `studies/git29-mirrorcohort-landing-1212.md` - its own READY line
   names only the branch (`:279-280`), its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing (`:277-278`), and
   its DONE-10/10 already records the unstaged-`opencode.json`
   precedent (`:67-69`). This file audits that landing in wave27; it
   does not re-measure the 01:42Z cohort.
2. Two-row landing study (git28, fill21),
   `studies/git28-tworow-landing-1212.md:84-114` - the squash
   three-way test (subject row key, ancestry, blob) and, at
   `:148,178-185`, the blocked-sibling framing reused in F5 here.
3. Fill19/fill27 landed-rate study (git19, fill8),
   `studies/fill19-fill27-landed-rate-1212.md:74-76,80-91` - the
   2026-12-12T01:27:04Z freeze listing git29 among the 7 HELP-blocked
   rows (git13/21/28/29/41/5/6), and the G/B/D clock discipline this
   file follows.
4. Fill23 claim-to-land carrier (git27),
   `tests/test_fill23_claim_to_land_1210.py:140-149` - row-id filing
   encoding and the leg definitions (READY->commit, commit->LANDED
   note kept apart; the pooling trap).
5. HELP-blocked release carrier (git13 seat),
   `tests/test_help_blocked_release_1210.py:133-135` (E1/E2 snapshot
   2026-12-11T04:12:41Z): git13/git28/git29 fill24 rows were 3 blocked
   HELP rows while 12 landed 04:10:58Z-04:12:45Z - the earliest
   in-tree freeze naming git29's blocked sibling.
6. Code re-read this session: `notes_of` builds `{by, note}` and drops
   the `at` field (`burst/supervisor.py:101-105`) - the in-repo reason
   a READY second cannot be recovered from board consumers that use it.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill20 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `a6c08562` at 2026-12-12T02:53:28Z; the brief's cycle125
freeze and the 02:34:33Z probe are the cohort-side freezes.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212015035c975ec` | 01:50:35Z | derived (row-id) | id digits `261212015035` as YYMMDDHHMMSS UTC |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree (before this file): subject row id occurs only at `studies/git29-mirrorcohort-landing-1212.md:5,247,279,282` |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_261212015035c975ec`) | absent (second) | `studies/git29-mirrorcohort-landing-1212.md:279-280`; `notes_of` drops `at` (`burst/supervisor.py:101-105`) |
| 4 | Landed commit `38f2a4e1263403471e35c02798d4b10a1fb9a8f6` | 02:24:44Z (2026-12-11T21:24:44-05:00) | committer / git-measured | `git show 38f2a4e`: single parent `1868a780efce`, `studies/git29-mirrorcohort-landing-1212.md` +298/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text `LANDED` at 02:28:19Z) | 02:28:19Z | hub note / brief-relayed | this row's brief, git29 allocation (t_261212015035c975ec done 02:28:19Z) |
| 6 | Wave position | #17 of 25 commits, 02:24:12Z-02:25:20Z (68 s span); #14 of the 20 brief-allocated rows; predecessor #16 git22 at 02:24:42Z (gap 2 s), successor #18 git25 at 02:24:46Z (gap 2 s) | git-measured | `git log main` 2026-12-12 over the wave window (n=25 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 02:34:33Z | hub / brief-relayed | this row's brief, Intent (leader probe 02:34:33Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for git29 in brief or clone | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-mirrorcohort-landing-1212.md:277-278`); grep 2026-12-12: `FIX` hits in the subject study name only the earlier git5/git14/git41 cohort (`:45,142,191,247`) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle125 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows; `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 5 READY rows awaiting verdicts (git1/git3/git4/git5/git6, READYs 02:11-02:14Z); fill24's 23 todo rows unclaimed at cycle125 freeze - not duplicated here | hub / brief-relayed | this row's brief, Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 2049 s (34m09s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 215 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 2264 s (37m44s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=2049 s / <=2264 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=20 | 198-217 s, median 212 s, mean 210.6 s | committer -> hub note | measured (20 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 68 s (25 rows); allocated notes 57 s (02:27:41Z-02:28:38Z); note order == commit order 20/20 for allocated rows | both | measured |

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `38f2a4e12634` sits on main's linear wave chain (single parent
`1868a780efce`, git22's commit), adds exactly one file
(`studies/git29-mirrorcohort-landing-1212.md`, +298/-0), is an ancestor
of HEAD (`merge-base --is-ancestor` exit 0, measured 2026-12-12), and
its blob `1c01da2b394c21c6023863f0fd7447be34b9f2c9` is identical at
HEAD (the path diff vs HEAD is empty). The subject line carries seat +
row id, the surviving join key after a squash
(`studies/git28-tworow-landing-1212.md:90-98`). There is no second,
branch-side commit to diff against - the committer is the lander
(`B4L Fleet`, measured on the commit), as on all 25 wave commits. Any
future audit quoting a brief-relayed LANDED sha should run this same
ancestor+blob test before treating the sha as landed content; here it
passes exactly, so the subject study at HEAD is byte-for-byte the
study that landed.

F2. **Two clocks, one lag with a break: the hub note trails the commit
by 198-217 s, and the lag resets after a 19 s pause.** Subject lag
215 s (02:24:44Z commit -> 02:28:19Z note) sits inside the
allocated-cohort band 198-217 s (n=20, median 212 s, mean 210.6 s,
computed 2026-12-12). Reading the lag in commit order: the first
allocated chunk climbs 209 s -> 217 s through wave #20 (git23), then
a 19 s inter-commit gap (the wave's maximum; all other gaps 1-3 s)
precedes git8 at #21, and the three post-gap allocated lags drop to
198-199 s (git8/git30/git2). A lag that climbs ~8 s across a chunk
then resets ~19 s lower after the longest pause is consistent with
two lander flush chunks (the note pass trails the commit pass and
re-syncs at the pause), but the lander log is not in the clone, so
chunk identity stays a labelled hypothesis (rank 4 below), not a
finding of cause. Either way, READY->LANDED quoted on the note clock
overstates git landing time by ~210 s on average here - a systematic
offset, not noise, and it must be split out before per-row latencies
are compared across waves.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line
(`:279-280`) names the branch but no second, and `notes_of` drops
`at` (`burst/supervisor.py:101-105`) so board consumers cannot recover
it either. What is measurable: filed->commit 2049 s and
filed->note 2264 s, which bound READY->LANDED above (READY at the
earliest precedes the commit). Reporting a point READY latency for
this row would invent a hub second; the honest statement is the bound
plus the 215 s commit->note split (F2).

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for git29 in this brief or in the clone (the only FIX
hits in the subject study name the earlier git5/git14/git41 cohort),
and the subject study's own Check reporting a green full suite at
landing (`5069 passed`, `studies/git29-mirrorcohort-landing-1212.md:277-278`).
That is first-try by every artefact in the clone. The caveat: a FIX
round trip that never reached git or this brief would be invisible
here for the same reason F3's READY second is - hub notes are not in
the clone. "First-try" for this row means first-try-in-evidence,
stated as such.

F5. **The blocked sibling never parked the seat.** Three freezes name
git29's separate HELP-blocked row: 2026-12-11T04:12:41Z snapshot
(`tests/test_help_blocked_release_1210.py:133-135`, git13/git28/git29),
2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and the cycle125 freeze in this row's
brief (2026-12-12, same 7). Across all three the seat nevertheless
took and landed the fill21 row audited here and now holds this fill20
row - per-row routing, not seat-level verdicts (the prediction at
`studies/git28-tworow-landing-1212.md:178-185`, next data point).
Blocked is not OPEN and does not count against the seat's OPEN=0
reading at the 02:34:33Z probe; the blocked row's own release is
decided by its own newest notes, evidence only, untouched here.

F6. **The seat zeroed 374 s after its LANDED note.** Subject note
02:28:19Z, probe 02:34:33Z OPEN=0 for git29 (589 s after the subject
commit) - the brief's premise for this fill20 row. On either clock the
seat was empty before the probe, and this fill20 study is the
replacement work, not a continuation of the landed row. The 5 READY
rows still awaiting verdicts at the freeze (git1/3/4/5/6, READYs
02:11-02:14Z, brief) are cited as context only; git5 among them is
the round-2 FIX recovery, so its verdict path differs from the other
four - one more reason verdicts stay per-row (row 10).

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:101-105`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the ~210 s note lag into latency**: report filed->commit (git) and commit->note separately; a pooled READY->LANDED number carries a uniform ~3.5 min board offset whose size drifts 198-217 s inside one wave (F2). | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Log lander chunk boundaries**: stamp flush-chunk id per commit so a lag break like F2's (climb 209->217 s, 19 s pause, reset to 198 s) is labelled in the log, not inferred from gaps. | 3 | 4 | 4 | **3.60** | Do after ranks 1-3; F2 is one observation |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset and drift. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:101-105` (`notes_of` keeps `at` per event)
  and the lander note writer where the LANDED note is composed
  (external `burst_lander`; in-repo dispatch surface is the burst
  workflow) to add `commit_at`.
- Red first, then green: a test with a fake board row carrying events
  at filed 2026-12-12T01:50:35Z, commit 02:24:44Z, note 02:28:19Z
  (labelled git-measured / brief-relayed in the docstring) asserting
  (a) `notes_of` preserves `at`, (b) filed->commit computes 2049 s and
  commit->note 215 s as separate legs, (c) a missing READY second
  reports the bound, never 0. Today `notes_of` drops `at`: red. Land
  the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days (after 2026-10-13), method
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - wave LANDED times, probe 02:34:33Z OPEN=0, 5 READY rows awaiting verdicts, HELP-blocked 7 incl. git29 - 2026-12-12 - row t_261212023510d028a7 brief (relayed)
- tool: landed subject study `38f2a4e12634` (READY line, Check output) - 2026-12-12 - `studies/git29-mirrorcohort-landing-1212.md:45,191,247,277-280` (this repo)
- tool: git wave measurement - 25 commits 02:24:12Z-02:25:20Z, `38f2a4e12634` parent/stat/blob/ancestor - 2026-12-12 - git object read this session (this repo)
- tool: two-row landing study (squash test, blocked-sibling framing) - 2026-12-12 - `studies/git28-tworow-landing-1212.md:84-114,148-149,178-185` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76,80-91` (this repo)
- tool: HELP-blocked release carrier (04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: fill23 claim-to-land carrier (row-id encoding, leg definitions, pooling trap) - 2026-12-11 - `tests/test_fill23_claim_to_land_1210.py:140-149` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 02:28:19Z - 02:24:44Z = 215 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave27-landing-1212.md` -> 48 (>= 5 required; checker
  run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-wave27-landing-1212.md` -> exit 0, no STALE line
  (`dated=10 oldest=2026-10-13 reference=2026-12-12`; checker run
  2026-12-12).
- Stand-down (Done-when 0): path absent and no `*wave27*` slug at build
  start (measured 2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `38f2a4e12634` is an
  ancestor of HEAD; blob
  `1c01da2b394c21c6023863f0fd7447be34b9f2c9` identical at
  `38f2a4e12634` and HEAD; `git diff 38f2a4e..HEAD` on the subject
  file empty.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  01:50:35Z -> 02:24:44Z = 2049 s; 02:24:44Z -> 02:28:19Z = 215 s;
  01:50:35Z -> 02:28:19Z = 2264 s; wave commit span 68 s, allocated
  note span 57 s; allocated lags 198-217 s (n=20, median 212 s, mean
  210.6 s); note->probe 374 s.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309
  xfailed in 258.34s` (checker run 2026-12-12).
- READY: branch `burst/t_261212023510d028a7`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_261212023510d028a7)

- STUDY (FIRST-GO): ASKS git29 landed-row wave27 audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed LANDED 02:28:19Z vs git-measured
  commit 02:24:44Z, cohort lag band 198-217 s (n=20), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:101-105` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave27-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave27-landing-1212.md (new)
