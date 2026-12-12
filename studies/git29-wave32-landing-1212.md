# Wave32 landing audit (git29): 23rd of 25 commits, commit->note lag 161 s, READY second absent from the clone

Slug: `git29-wave32-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_261212035155d89d48 (SL-GOAL study git29-wave30-landing-1212
[fill5], done 2026-12-12T04:27:37Z per brief) ·
This row: t_261212043057e56542 (fill22 cycle138 replacements).

Freeze times (stated, never smoothed over): the 25-commit chunk
2026-12-12T04:24:18Z-04:25:00Z (42 s, git-measured) and the 22 allocated
LANDED notes 04:26:47Z-04:27:41Z (54 s, brief-relayed); leader probe
04:30:34Z with OPEN=0 for each allocated seat (brief); this clone's HEAD
is `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` at 2026-12-12T04:53:05Z.
Nothing after that HEAD is evidence here. The label "wave32" is
brief-supplied: no commit subject in the chunk's history carries it
(measured 2026-12-12; the chunk subjects are wave28/wave29/wave30
studies plus two SL-PLAN round-30 commits).

Stand-down (Done-when 0): `studies/git29-wave32-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file), so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave30-landing-1212.md:22-29`) the note ships inside
the deliverable and the operative checks are the freshness tool, the
brief CHECK and the full suite.

- ASKS: audit seat git29's own landed row `t_261212035155d89d48` from
  the 04:26Z-04:27Z flips - its full note chain as far as this clone
  carries it (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, >=5 dated sources, and a ranked fleet
  lesson (first = do first). One new file only, this slug. Note the
  separate HELP-blocked git29 row as board evidence only; do not touch
  it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-wave30-landing-1212.md`, added by
  `3035305c6ebf`); the two-clock method, the squash three-way test and
  the blocked-sibling framing are proven for this seat across the
  wave27 and wave30 cuts (`studies/git29-wave30-landing-1212.md:184-254`).
  The gap this file owns is the 04:27Z cut for git29: measured position
  23 of the 25-commit chunk, the 161 s commit->note lag against a
  149-161 s allocated-cohort band (n=22; against 198-217 s in wave27
  and 120-123 s in the 03:41Z cut), and the three interleaved
  non-allocated commits inside the chunk - all recomputed from git
  this session, no number invented where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill22 cycle138
  replacements): 25 rows landed 04:26:47Z-04:27:41Z, probe 04:30:34Z
  OPEN=0 each; 11 READY rows still await verdicts at freeze; HELP-
  blocked 7 still blocked incl. git29. (2) Git, measured this session:
  `3035305c6ebf` committer 2026-12-11T23:24:56-05:00 (= 04:24:56Z
  2026-12-12), single parent `3a34c2609f4d`, one file added
  `studies/git29-wave30-landing-1212.md` +358/-0; the same blob
  `a0306b148431` at that commit and at HEAD; 25-commit chunk
  04:24:18Z-04:25:00Z (42 s), subject at position 23. (3) Row-id filing
  decode (encoding at `tests/test_fill23_claim_to_land_1210.py`
  "Filing" definition): subject filed 2026-12-12T03:51:55Z (derived).
  (4) Negative result, verified 2026-12-12: grep for the subject row id
  in the pre-existing tree returns only hits inside the landed subject
  study (`studies/git29-wave30-landing-1212.md:6,304,337,340`), and its
  READY line (`:337-338`) carries no timestamp; the hub board and its
  SEEN/READY seconds are not in this clone. All intervals are stdlib
  `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs for the subject and the 21 other
  allocated rows, and place the allocated 22 inside the full 25-commit
  chunk; (4) bound READY->LANDED instead of inventing it; (5) rank
  fleet lessons; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full pytest, and its output goes in the
  Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-wave30-landing-1212.md:79-82,352-354`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212035155d89d48` was flipped done at
04:27:37Z on the hub-note clock, one of the 22 allocated flips
04:26:47Z-04:27:41Z that zeroed the allocated seats, leaving git29 at
OPEN=0 by the 04:30:34Z probe. Its landed commit `3035305c6ebf` carries
committer time 04:24:56Z. Which clock was this row actually on, how
tight is the commit->note lag across the 22 allocated rows compared
with the previous two cuts for this seat, and how long was
READY->LANDED when the READY second itself is nowhere in this clone?
Answer the stamps force: the landed commit is on main, blob-identical
at HEAD, squash equivalence verified (F1); the commit->note lag is
161 s for this row inside a 149-161 s allocated band (F2), between the
wave27 band (198-217 s) and the 03:41Z band (120-123 s), so the pooled
offset is wave-dependent, not a constant; and READY->LANDED is only
boundable (<=1981 s to commit from filing), not point-measurable,
because the clone carries no READY second for this row (F3). The
seat's separate HELP-blocked row is board evidence only and does not
park the seat (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill5), added by `3035305c`:
   `studies/git29-wave30-landing-1212.md` - its own READY line names
   only the branch (`:337-338`), its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing (`:335-336`), and
   its DONE-10/10 already records the unstaged-`opencode.json`
   precedent (`:79-82`). This file audits that landing in the 04:27Z
   cut; it does not re-measure the wave30 cohort.
2. The wave30 landing audit for this seat (previous cut),
   `studies/git29-wave30-landing-1212.md:166,199-214` - allocated band
   120-123 s (n=5, median 121 s) against wave27's 198-217 s, the same
   two-clock method reused here.
3. Fill19/fill27 landed-rate study (git19, fill8),
   `studies/fill19-fill27-landed-rate-1212.md:74-76` - the
   2026-12-12T01:27:04Z freeze listing git29 among the 7 HELP-blocked
   rows (git13/21/28/29/41/5/6).
4. Fill23 claim-to-land carrier (git27),
   `tests/test_fill23_claim_to_land_1210.py:147-149` - row-id filing
   encoding and the leg definitions (READY->commit, commit->LANDED
   note kept apart; the pooling trap).
5. HELP-blocked release carrier (git13 seat),
   `tests/test_help_blocked_release_1210.py:133-135` (E1/E2 snapshot
   2026-12-11T04:12:41Z): git13/git28/git29 fill24 rows were 3 blocked
   HELP rows while 12 landed 04:10:58Z-04:12:45Z - the earliest
   in-tree freeze naming git29's blocked sibling.
6. Code re-read this session: `notes_of` builds `{by, note}` and drops
   the `at` field (`burst/supervisor.py:102-106`) - the in-repo reason
   a READY second cannot be recovered from board consumers that use it.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill22 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `f4ea304727ec` at 2026-12-12T04:53:05Z; the brief's probe
04:30:34Z is the cohort-side freeze.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212035155d89d48` | 03:51:55Z | derived (row-id) | id digits `261212035155` as YYMMDDHHMMSS UTC |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree: subject row id occurs only at `studies/git29-wave30-landing-1212.md:6,304,337,340` |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_261212035155d89d48`) | absent (second) | `studies/git29-wave30-landing-1212.md:337-338`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | Landed commit `3035305c6ebfa59edcfefa52f3e3ed9a57332cfd` | 04:24:56Z (2026-12-11T23:24:56-05:00) | committer / git-measured | `git show 3035305c`: single parent `3a34c2609f4d`, `studies/git29-wave30-landing-1212.md` +358/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text done at 04:27:37Z) | 04:27:37Z | hub note / brief-relayed | this row's brief, git29 allocation (t_261212035155d89d48 done 04:27:37Z) |
| 6 | Chunk position | #23 of 25 commits, 04:24:18Z-04:25:00Z (42 s span); successor #24 git12 at 04:24:58Z (gap 2 s), predecessor #22 git35 at 04:24:55Z (gap 1 s) | git-measured | `git log --all` 2026-12-12 (n=25 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 04:30:34Z | hub / brief-relayed | this row's brief, Intent (leader probe 04:30:34Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for this row in brief or clone; no brief-404 recorded for this row in brief | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-wave30-landing-1212.md:335-336`); `git log --grep t_261212035155d89d48` returns only the landed commit (2026-12-12) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle138 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows; `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 22 allocated flips 04:26:47Z-04:27:41Z inside a 25-commit chunk; 11 READY rows still await verdicts at freeze (brief); Fill16-row brief-404 / BRIEF-MIRROR note in brief is cohort context, not this row's evidence (row 8) | hub / brief-relayed | this row's brief, Intent + Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 1981 s (33m01s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 161 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 2142 s (35m42s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=1981 s / <=2142 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=22 | 149-161 s, median 156.5 s, mean 155.32 s | committer -> hub note | measured (22 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 42 s (25 rows; allocated subset 04:24:18Z-04:25:00Z); allocated notes 54 s (04:26:47Z-04:27:41Z); note order == commit order 22/22 for allocated rows; lags in commit order are non-decreasing 149 -> 161 s | both | measured |

| Seat | Row | Filed (derived) | Commit (git) | Chunk # | Note (brief) | filed->commit | commit->note |
|---|---|---|---|---|---|---|---|
| git32 | t_261212034058a4668c | 03:40:58Z | 04:24:18Z `eef03fdc` | 1 | 04:26:47Z | 2600 s | 149 s |
| git28 | t_2612120340551d629f | 03:40:55Z | 04:24:20Z `8e9677b4` | 2 | 04:26:49Z | 2605 s | 149 s |
| git45 | t_261212031639b09eeb | 03:16:39Z | 04:24:23Z `54610a3a` | 3 | 04:26:52Z | 4064 s | 149 s |
| git38 | t_261212034109382733 | 03:41:09Z | 04:24:25Z `43a710ae` | 4 | 04:26:54Z | 2596 s | 149 s |
| git31 | t_261212032350e26cd6 | 03:23:50Z | 04:24:27Z `10432f78` | 5 | 04:26:57Z | 3637 s | 150 s |
| git39 | t_261212034110b27b45 | 03:41:10Z | 04:24:28Z `95fc788e` | 6 | 04:26:59Z | 2598 s | 151 s |
| git13 | t_2612120340424554d2 | 03:40:42Z | 04:24:30Z `dbef6232` | 7 | 04:27:01Z | 2628 s | 151 s |
| git43 | t_261212034114dec1d1 | 03:41:14Z | 04:24:31Z `cf96fd00` | 8 | 04:27:03Z | 2597 s | 152 s |
| git49 | t_261212034117ccb77c | 03:41:17Z | 04:24:33Z `ff3039e4` | 9 | 04:27:07Z | 2596 s | 154 s |
| git50 | t_2612120341191072d9 | 03:41:19Z | 04:24:35Z `4890b430` | 10 | 04:27:09Z | 2596 s | 154 s |
| git44 | t_26121203163756b585 | 03:16:37Z | 04:24:38Z `fad9ff4e` | 12 | 04:27:14Z | 4081 s | 156 s |
| git26 | t_26121203405299e613 | 03:40:52Z | 04:24:43Z `cad1420e` | 15 | 04:27:20Z | 2631 s | 157 s |
| git11 | t_26121203162220a405 | 03:16:22Z | 04:24:45Z `9b8a6fe7` | 16 | 04:27:22Z | 4103 s | 157 s |
| git40 | t_26121203411262ee7d | 03:41:12Z | 04:24:46Z `90e10493` | 17 | 04:27:25Z | 2614 s | 159 s |
| git30 | t_26121203405700a6ce | 03:40:57Z | 04:24:48Z `b08d92ba` | 18 | 04:27:27Z | 2631 s | 159 s |
| git27 | t_261212034054ccbf4f | 03:40:54Z | 04:24:50Z `b9cc0787` | 19 | 04:27:29Z | 2636 s | 159 s |
| git46 | t_26121203411518712e | 03:41:15Z | 04:24:52Z `e762be17` | 20 | 04:27:31Z | 2617 s | 159 s |
| git25 | t_261212034050ff8ec3 | 03:40:50Z | 04:24:53Z `f1afd6cc` | 21 | 04:27:33Z | 2643 s | 160 s |
| git35 | t_2612120341036bbef7 | 03:41:03Z | 04:24:55Z `3a34c260` | 22 | 04:27:35Z | 2632 s | 160 s |
| git29 | t_261212035155d89d48 | 03:51:55Z | 04:24:56Z `3035305c` | 23 | 04:27:37Z | 1981 s | 161 s |
| git12 | t_2612120316244d1f68 | 03:16:24Z | 04:24:58Z `e3556857` | 24 | 04:27:39Z | 4114 s | 161 s |
| git23 | t_261212034046e95c76 | 03:40:46Z | 04:25:00Z `8cf267b4` | 25 | 04:27:41Z | 2654 s | 161 s |

Chunk #11 (git8 SL-PLAN, `f3920975`, 04:24:37Z), #13 (git2 wave30
study, `cf2d5640`, 04:24:40Z) and #14 (git9 SL-PLAN, `ab61862c`,
04:24:41Z) are non-allocated commits interleaved inside the same 42 s
span (git-measured, same replay); the allocated 22 sit at positions
1-10, 12, 15-25 of 25.

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `3035305c6ebf` sits on main's linear chunk chain (single
parent `3a34c2609f4d`, the git35 commit of the same chunk), adds
exactly one file (`studies/git29-wave30-landing-1212.md`, +358/-0), is
an ancestor of HEAD (`merge-base --is-ancestor` exit 0, measured
2026-12-12), and its blob
`a0306b148431ddf2600a38e4139658af2ff0f991` is identical at HEAD.
The subject line carries seat + row id, the surviving join key after
a squash. Any future audit quoting a brief-relayed done time should
run this same ancestor+blob test before treating the sha as landed
content; here it passes exactly, so the subject study at HEAD is
byte-for-byte the study that landed.

F2. **Two clocks, a middle band: the hub note trails the commit by
149-161 s here, between the two previous cuts.** Subject lag 161 s
(04:24:56Z commit -> 04:27:37Z note) is the joint maximum of the
allocated band 149-161 s (n=22, median 156.5 s, mean 155.32 s,
computed 2026-12-12), tied at the top with git12 and git23 (brief
calls git32 "FIRST flip" and git23 "LAST flip" of the wave; git29 sits
third-from-last in both orderings). Lags in commit order read
149,149,149,149,150,151,151,152,154,154,156,157,157,159,159,159,159,
160,160,161,161,161 s - non-decreasing, with note order equal to
commit order 22/22, allocated commit gaps 1-5 s against note gaps
2-6 s. Against prior cuts for this seat the centre moves again:
wave27 median 212 s (198-217 s, n=20;
`studies/git29-wave27-landing-1212.md:169`), the 03:41Z cut median
121 s (120-123 s, n=5; `studies/git29-wave30-landing-1212.md:166`),
now 156.5 s (149-161 s, n=22). Width also moves (19 s -> 3 s -> 12 s),
partly an n effect. Two facts follow without any causal claim: the
pooled offset is not a constant of the lander and is not comparable
wave to wave, and within this chunk the lag grows monotonically
with chunk position - whether that is sequential note processing, a
single flush paced by the chunk, or timing luck cannot be separated
from this clone (labelled hypothesis, rank 4), and no cause is
asserted.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line
(`studies/git29-wave30-landing-1212.md:337-338`) names the branch but
no second, and `notes_of` drops `at` (`burst/supervisor.py:102-106`)
so board consumers cannot recover it either. What is measurable:
filed->commit 1981 s and filed->note 2142 s, which bound
READY->LANDED above (READY at the earliest precedes the commit).
Reporting a point READY latency for this row would invent a hub
second; the honest statement is the bound plus the 161 s
commit->note split (F2). This is the third consecutive cut for this
seat with the same absence (wave27 F3, wave30 F3), so it is a standing
instrumentation gap, not a one-off. Note also that git29's
filed->commit 1981 s is the shortest leg in the table only because
its row was filed at 03:51:55Z, ~10 min after the 03:40-03:41Z cohort
and ~35 min after the 03:16Z/03:23Z rows - filing time is not claim
time, so the leg must not be read as fastest work.

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone
(`git log --grep` on the row id returns only the landed commit), and
the subject study's own Check reporting a green full suite at landing
(`5069 passed`, `studies/git29-wave30-landing-1212.md:335-336`). No
brief-404 is recorded for this row: the brief-404/BRIEF-MIRROR context
in this row's brief names other (Fill16) rows, and this row's brief was
readable, so there is no mirror-lag leg to measure for the subject.
That is first-try by every artefact in the clone. The caveat: a FIX
round trip that never reached git or this brief would be invisible
here for the same reason F3's READY second is - hub notes are not in
the clone. "First-try" for this row means first-try-in-evidence,
stated as such. (Per-row verdicts, never a cohort verdict: the brief
records FIX/READY context for other rows at freeze, out of scope here.)

F5. **The blocked sibling never parked the seat.** Freeze evidence
names git29's separate HELP-blocked row at
2026-12-11T04:12:41Z (`tests/test_help_blocked_release_1210.py:133-135`),
at 2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and at the cycle138 freeze in this row's
brief (2026-12-12, same 7 still blocked). Across all three the seat
nevertheless took and landed the fill5 row audited here and now holds
this fill22 row - per-row routing, not seat-level verdicts. Blocked
is not OPEN and does not count against the seat's OPEN=0 reading at
the 04:30:34Z probe; the blocked row's own release is decided by its
own newest notes, evidence only, untouched here. Its row id is not in
this tree and is not invented.

F6. **The seat zeroed 177 s after its LANDED note.** Subject note
04:27:37Z, probe 04:30:34Z OPEN=0 for git29 (338 s after the subject
commit) - the brief's premise for this fill22 row. On either clock the
seat was empty before the probe, and this fill22 study is the
replacement work, not a continuation of the landed row. The three
interleaved non-allocated commits (#11, #13, #14) are a counting
warning: an audit that counted only the 22 allocated rows would get
the right span (42 s, by luck of git32-first/git23-last) but would
under-count the chunk denominator (22 vs 25) and mis-state positions
(F2 table). Chunk composition must be read from git, not from the
allocation list. This row itself was filed 2026-12-12T04:30:57Z
(derived from `t_261212043057e56542`), 200 s after the subject's note
and 23 s after the probe - the replacement cadence is inside the
probe's own shadow, so a probe that wanted a non-zero seat would need
to re-read after filing, not at probe time.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:102-106`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs - now observed absent in three consecutive cuts for this seat. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the note lag into latency, across waves least of all**: report filed->commit (git) and commit->note separately. The offset's median moved 212 s -> 121 s -> 156.5 s and its width 19 s -> 3 s -> 12 s across the wave27, 03:41Z and 04:27Z cuts (F2), so a pooled number is not comparable wave to wave. | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Read chunk composition from git, not the allocation list**: count all commits between the chunk's first parent and last commit (here 25, allocated positions 1-10, 12, 15-25), so denominators and positions are not allocation artefacts (F6); and report lag-vs-position shape (here non-decreasing 149 -> 161 s) before claiming a single pooled offset for a chunk (F2). | 4 | 5 | 4 | **4.30** | Do on every landing audit; one `git log` range |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset, whose centre and width both move between waves. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:102-106` (`notes_of` keeps `at` per event)
  and the lander note writer where the LANDED note is composed
  (external lander; in-repo dispatch surface is the burst workflow)
  to add `commit_at`.
- Red first, then green: a test with a fake board row carrying events
  at filed 2026-12-12T03:51:55Z, commit 04:24:56Z, note 04:27:37Z
  (labelled derived / git-measured / brief-relayed in the docstring)
  asserting (a) `notes_of` preserves `at`, (b) filed->commit computes
  1981 s and commit->note 161 s as separate legs, (c) a missing READY
  second reports the bound, never 0. Today `notes_of` drops `at`:
  red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days (after 2026-10-13), method
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - 25 flips 04:26:47Z-04:27:41Z, probe 04:30:34Z OPEN=0, HELP-blocked 7 incl. git29, 11 READY awaiting verdicts - 2026-12-12 - row t_261212043057e56542 brief (relayed)
- tool: landed subject commit `3035305c6ebf` (parent, stat, blob, chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:335-338` (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, median 212 s) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169` (this repo)
- tool: wave30 landing audit for this seat (120-123 s band, median 121 s, two-clock method) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:166,199-214` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-12 - `tools/study_freshness_check.py:2-8,73-77` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 04:27:37Z - 04:24:56Z = 161 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave32-landing-1212.md` -> 51 (checker run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-wave32-landing-1212.md` -> exit 0, `dated=12
  oldest=2026-10-13 reference=2026-12-12` (checker run 2026-12-12).
- Stand-down (Done-when 0): path absent at build start (measured
  2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `3035305c6ebf` is an
  ancestor of HEAD; blob
  `a0306b148431ddf2600a38e4139658af2ff0f991` identical at
  `3035305c6ebf` and HEAD; `git diff 3035305c..HEAD` on the subject
  file empty.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  03:51:55Z -> 04:24:56Z = 1981 s; 04:24:56Z -> 04:27:37Z = 161 s;
  03:51:55Z -> 04:27:37Z = 2142 s; chunk commit span 42 s, allocated
  note span 54 s; allocated lags 149-161 s (n=22, median 156.5 s, mean
  155.32 s); note->probe 177 s.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309
  xfailed, 1 warning in 311.99s` (checker run 2026-12-12).
- READY: branch `burst/t_261212043057e56542`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_261212043057e56542)

- STUDY (FIRST-GO): ASKS git29 landed-row 04:27Z audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed done 04:27:37Z vs git-measured
  commit 04:24:56Z, cohort lag band 149-161 s (n=22), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave32-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave32-landing-1212.md (new)
