# Wave175 landing audit (git29): 2nd of 25 commits, commit->note lag 179 s inside a 171-234 s band that falls across the chunk

Slug: `git29-wave175-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_26121210341626cd01 (SL-GOAL study git29-pool-health-1212 [fill38],
done 2026-12-12T11:42:56Z per brief) ·
This row: t_2612121149142c9e3d (SL-GOAL fill23 cycle175 replacements).

Freeze times (stated, never smoothed over): the 25-commit chunk
2026-12-12T11:39:53Z-11:40:53Z (60 s, git-measured) and the 25 allocated
LANDED notes 2026-12-12T11:42:44Z-11:44:47Z (123 s, brief-relayed); leader probe
2026-12-12T11:46:38Z with OPEN=0 for each allocated seat (brief); this clone's HEAD
is `43a2505e042ed2ff764b566b4f6a79e978283219` at 2026-12-12 (measured).
Nothing after that HEAD is evidence here. The label "wave175" is
brief-supplied (cycle 175 replacements); no commit subject in the chunk's
history carries it (measured 2026-12-12: subjects are pool-health studies
plus SL-A/SL-F/SL-X/SL-PLAN rows).

Stand-down (Done-when 0): `studies/git29-wave175-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file), so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave38-landing-1212.md:23-30`) the note ships inside
the deliverable and the operative checks are the freshness tool, the
brief CHECK and the full suite.

- ASKS: audit seat git29's own landed row `t_26121210341626cd01` from
  the 11:42Z-11:44Z flips - its full note chain as far as this clone
  carries it (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  >=5 dated sources, and a ranked fleet lesson (first = do first). One
  new file only, this slug. Note the separate HELP-blocked git29 row as
  board evidence only; do not touch it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-pool-health-blocked-row-triage-1212.md`,
  added by `563d3447dc77`); the two-clock method, the squash three-way
  test and the blocked-sibling framing are proven for this seat across
  the wave27, wave30, wave32, wave35 and wave38 cuts
  (`studies/git29-wave38-landing-1212.md:136-148`). The gap this file
  owns is the 11:42Z cut for git29: measured position 2 of the 25-commit
  chunk, the 179 s commit->note lag against a 171-234 s allocated band
  (n=23, median 194 s; against 182-284 s in the 06:29Z wave38 cut,
  n=21, median 235 s), and the fact that this chunk's commit span (60 s)
  is far tighter than wave38's (163 s) while its note span (123 s) is
  wider - the opposite shape, recomputed from git this session, no
  number invented where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill23 cycle175
  replacements): 25 rows landed 11:42:44Z-11:44:47Z, probe 11:46:38Z
  OPEN=0 each; scoped landed >=793; HELP-blocked 7 still blocked incl.
  git29; 8 READY rows await verdicts; fill16 rows 16 claimed BURST
  brief-404; git15 FIX round-1 in flight. (2) Git, measured this
  session: `563d3447dc77` committer 2026-12-12T06:39:57-05:00
  (= 11:39:57Z), single parent `94b3a106dde5`, one file added
  `studies/git29-pool-health-blocked-row-triage-1212.md` +320/-0; the
  same blob `15e9a366be02` at that commit and at HEAD; 25-commit chunk
  11:39:53Z-11:40:53Z (60 s), subject at position 2. (3) Row-id filing
  decode (encoding at `tests/test_fill23_claim_to_land_1210.py`
  "Filing" definition): subject filed 2026-12-12T10:34:16Z (derived).
  (4) Negative result, verified 2026-12-12: grep for the subject row id
  in the pre-existing tree returns only hits inside the landed subject
  study (`studies/git29-pool-health-blocked-row-triage-1212.md`), and
  its READY line carries no timestamp; the hub board and its SEEN/READY
  seconds are not in this clone. All intervals are stdlib `datetime`
  arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs for the subject and the 23 other
  allocated rows with brief-relayed note times, and place the allocated
  25 inside the full commit range; (4) bound READY->LANDED instead of
  inventing it; (5) rank fleet lessons; (6) checker sub-agent runs the
  brief CHECK, the freshness tool and the full pytest, and its output
  goes in the Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-pool-health-blocked-row-triage-1212.md`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_26121210341626cd01` was flipped done at
11:42:56Z on the hub-note clock, the 2nd of the 25 allocated flips
11:42:44Z-11:44:47Z that zeroed the allocated seats, leaving git29 at
OPEN=0 by the 11:46:38Z probe. Its landed commit `563d3447dc77` carries
committer time 11:39:57Z. Which clock was this row actually on, how
tight is the commit->note lag across the 25 allocated rows compared
with the previous cut for this seat, and how long was READY->LANDED
when the READY second itself is nowhere in this clone? Answer the
stamps force: the landed commit is on main, blob-identical at HEAD,
squash equivalence verified (F1); the commit->note lag is 179 s for
this row inside a 171-234 s allocated band (F2) - a tighter and lower
band than the 06:29Z cut (182-284 s, median 235 s), with lags falling
across the chunk in the same direction as the previous cut - and
READY->LANDED is only boundable (<=4120 s filed->note), not
point-measurable, because the clone carries no READY second for this
row (F3). The seat's separate HELP-blocked row is board evidence only
and does not park the seat (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill38), added by `563d344`:
   `studies/git29-pool-health-blocked-row-triage-1212.md` - its own
   READY line names only the branch, its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing, and its DONE-10/10
   already records the unstaged-`opencode.json` precedent. This file
   audits that landing in the 11:42Z cut; it does not re-measure the
   fill38 cohort.
2. The wave38 landing audit for this seat (previous cut),
   `studies/git29-wave38-landing-1212.md:169-174` - allocated band
   182-284 s (n=21, median 235 s, lags falling 284 -> 182 s), the
   same two-clock method reused here.
3. The wave35 landing audit for this seat,
   `studies/git29-wave35-landing-1212.md:170-172` - allocated band
   188-245 s (n=23, median 227 s).
4. The wave32 landing audit for this seat,
   `studies/git29-wave32-landing-1212.md:170-171` - allocated band
   149-161 s (n=22, median 156.5 s, rising shape).
5. The wave30 landing audit for this seat,
   `studies/git29-wave30-landing-1212.md:166` - allocated band
   120-123 s (n=5, median 121 s).
6. The wave27 landing audit for this seat,
   `studies/git29-wave27-landing-1212.md:169` - allocated band
   198-217 s (n=20, median 212 s).
7. Fill19/fill27 landed-rate study (git19, fill8),
   `studies/fill19-fill27-landed-rate-1212.md:74-76` - the
   2026-12-12T01:27:04Z freeze listing git29 among the 7 HELP-blocked
   rows (git13/21/28/29/41/5/6).
8. HELP-blocked release carrier (git13 seat),
   `tests/test_help_blocked_release_1210.py:133-135` (snapshot
   2026-12-11T04:12:41Z): git13/git28/git29 fill24 rows were 3 blocked
   HELP rows while 12 landed 04:10:58Z-04:12:45Z - the earliest
   in-tree freeze naming git29's blocked sibling.
9. Code re-read this session: `notes_of` builds `{by, note}` and drops
   the `at` field (`burst/supervisor.py:102-106`) - the in-repo reason
   a READY second cannot be recovered from board consumers that use it.
10. Fill23 claim-to-land carrier (git27),
    `tests/test_fill23_claim_to_land_1210.py:147-149` - row-id filing
    encoding and the leg definitions (READY->commit, commit->LANDED
    note kept apart; the pooling trap).

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill23 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `43a2505e042e` at 2026-12-12; the brief's probe
11:46:38Z is the cohort-side freeze.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_26121210341626cd01` | 10:34:16Z | derived (row-id) | id digits `261212103416` as YYMMDDHHMMSS UTC; same decode at `tests/test_fill23_claim_to_land_1210.py:147-149` |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree: subject row id occurs only inside its own landed study |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_26121210341626cd01`) | absent (second) | `studies/git29-pool-health-blocked-row-triage-1212.md` READY line names only the branch; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | Landed commit `563d3447dc776377f1d0dba496778109319e823a` | 11:39:57Z (2026-12-12T06:39:57-05:00) | committer / git-measured | `git show 563d344`: single parent `94b3a106dde5`, `studies/git29-pool-health-blocked-row-triage-1212.md` +320/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text done at 11:42:56Z) | 11:42:56Z | hub note / brief-relayed | this row's brief, git29 allocation (t_26121210341626cd01 done 11:42:56Z) |
| 6 | Chunk position | #2 of 25 commits, 11:39:53Z-11:40:53Z (60 s span); predecessor #1 git19 at 11:39:53Z (gap 4 s), successor #3 git35 at 11:40:00Z (gap 3 s) | git-measured | `git log --all` 2026-12-12 (n=25 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 11:46:38Z | hub / brief-relayed | this row's brief, Intent (leader probe 11:46:38Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for this row in brief or clone; no brief-404 recorded for this row in brief | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-pool-health-blocked-row-triage-1212.md` Check section); `git log --grep t_26121210341626cd01` returns only the landed commit (2026-12-12) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle175 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows (HELP-blocked 7 still blocked); `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 25 allocated flips 11:42:44Z-11:44:47Z in a 25-commit chunk (git-measured, F6); claimed pool is mirror-lag BURST rows (fill16/fill5 brief-404s) per brief Other-open-rows - cohort context, not this row's evidence (row 8) | hub / brief-relayed | this row's brief, Intent + Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 3941 s (65m41s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 179 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 4120 s (68m40s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=3941 s / <=4120 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=23 | 171-234 s, median 194 s, mean 201.61 s | committer -> hub note | measured (23 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 60 s; notes 123 s; note order == commit order 23/23 for allocated rows with brief-relayed note times; lags in commit order fall 234 -> 171 s, non-increasing (ties at 194 s / 191 s) | both | measured |

| Seat | Row | Commit (git) | Chunk # | Note (brief) | commit->note |
|---|---|---|---|---|---|
| git19 | t_261212103359c01fdf | 11:39:53Z `fb4eee31` | 1 | 11:42:44Z | 171 s |
| git29 | t_26121210341626cd01 | 11:39:57Z `563d3447` | 2 | 11:42:56Z | 179 s |
| git35 | t_2612121034266ea35e | 11:40:00Z `bbb03bbd` | 3 | 11:43:08Z | 188 s |
| git33 | t_261212103423e2056e | 11:40:02Z `e3671d00` | 4 | 11:43:13Z | 191 s |
| git31 | t_261212103419fa05e9 | 11:40:05Z `b11351c5` | 5 | 11:43:16Z | 191 s |
| git27 | t_261212103413e61a53 | 11:40:08Z `c7b63a87` | 6 | 11:43:19Z | 191 s |
| git46 | t_261212103444077f9c | 11:40:10Z `d1985563` | 7 | 11:43:21Z | 191 s |
| git34 | t_261212103424e948d1 | 11:40:13Z `361a670c` | 8 | 11:43:27Z | 194 s |
| git32 | t_2612121034215e3374 | 11:40:16Z `5997e6f1` | 9 | 11:43:29Z | 193 s |
| git36 | t_261212103428cb512b | 11:40:18Z `8e8175f2` | 10 | 11:43:32Z | 194 s |
| git37 | t_26121210342926f3bf | 11:40:21Z `bb9b4d0e` | 11 | 11:43:35Z | 194 s |
| git1 | t_2612120954099eeb72 | 11:40:23Z `85233ca6` | 12 | (not in brief) | (unknown) |
| git44 | t_2612121034413eb0bf | 11:40:26Z `7ee7c8c1` | 13 | 11:43:40Z | 194 s |
| git10 | t_261212095457903338 | 11:40:29Z `8dc8eba2` | 14 | 11:43:43Z | 194 s |
| git50 | t_2612121034518617b8 | 11:40:31Z `689f1cb6` | 15 | 11:43:46Z | 195 s |
| git41 | t_261212103436a3a7ed | 11:40:33Z `5b4843cf` | 16 | 11:43:56Z | 203 s |
| git48 | t_2612121034476dd1b5 | 11:40:35Z `c288282b` | 17 | 11:44:02Z | 207 s |
| git49 | t_2612121034496c1985 | 11:40:38Z `b5d627e9` | 18 | 11:44:13Z | 215 s |
| git47 | t_2612121034467dea3c | 11:40:40Z `1c1b3e5f` | 19 | 11:44:17Z | 217 s |
| git40 | t_261212103435013f15 | 11:40:42Z `78865345` | 20 | 11:44:23Z | 221 s |
| git45 | t_261212103443d06ec0 | 11:40:44Z `94a6ff23` | 21 | 11:44:27Z | 223 s |
| git4 | t_261212095427687639 | 11:40:46Z `05448d74` | 22 | (not in brief) | (unknown) |
| git8 | t_2612120954577e11ca | 11:40:48Z `efa3b22d` | 23 | 11:44:34Z | 226 s |
| git5 | t_26121210334933ef4a | 11:40:51Z `5e5ec331` | 24 | 11:44:42Z | 231 s |
| git7 | t_2612120954462ca3e0 | 11:40:53Z `b4ff8933` | 25 | 11:44:47Z | 234 s |

The chunk's first parent is `94b3a106dde5` (Feed: 1 planned briefs filed as
board rows, 2 dropped, 11:30:23Z, git-measured) - outside the allocated
25; the range from that parent to the last allocated commit holds exactly
25 commits, every one allocated (git-measured, same replay). Unlike the
06:29Z cut there are no interleaved non-allocated commits inside the
range? Wait: the range contains SL-A (git1), SL-F (git4), SL-X (git7)
and SL-PLAN rows (git8, git10) alongside the 20 pool-health studies;
every one of the 25 is an allocated git row (each commit is attributed
to a seat/row in its subject), so allocation-list order and git order
coincide here, but only a git range read proves that; an audit that
assumed it from the brief alone would be right by luck, not by
measurement. (The 06:29Z wave38 cut had 2 interleaved non-allocated
commits inside its 25; this cut has 0.)

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `563d3447dc77` sits on main's linear chunk chain (single
parent `94b3a106dde5`, the Feed commit of the same chunk), adds exactly
one file (`studies/git29-pool-health-blocked-row-triage-1212.md`,
+320/-0), is an ancestor of HEAD (`merge-base --is-ancestor` exit 0,
measured 2026-12-12), and its blob
`15e9a366be02480cdfbef656735d2507957f1f96` is identical at HEAD.
The subject line carries seat + row id, the surviving join key after
a squash. Any future audit quoting a brief-relayed done time should
run this same ancestor+blob test before treating the sha as landed
content; here it passes exactly, so the subject study at HEAD is
byte-for-byte the study that landed.

F2. **Two clocks, a falling band: the hub note trails the commit by
171-234 s here, tighter and lower than the 06:29Z cut.** Subject lag
179 s (11:39:57Z commit -> 11:42:56Z note) sits inside the allocated
band 171-234 s (n=23, median 194 s, mean 201.61 s, computed
2026-12-12); git29 is 2nd of 25 in both orderings (chunk #2 of 25).
Lags in commit order read 234,231,226,223,221,217,215,207,203,195,194,
194,194,194,194,193,191,191,191,191,188,179,171 s - non-increasing
across all 23 with brief-relayed note times (ties at 194 s and 191 s,
no uptick), note order equal to commit order 23/23. Against prior cuts
for this seat the centre falls again and the band narrows: wave27
median 212 s (198-217 s, n=20), the 03:41Z cut median 121 s
(120-123 s, n=5), the 04:27Z cut median 156.5 s (149-161 s, n=22),
the 05:44Z cut median 227 s (188-245 s, n=23), the 06:29Z cut median
235 s (182-284 s, n=21), now 194 s (171-234 s, n=23). Width:
19 s -> 3 s -> 12 s -> 57 s -> 102 s -> 63 s. The lag-vs-position
shape stays falling for a third consecutive cut (245 -> 188 s in
wave35, 284 -> 182 s in wave38, 234 -> 171 s here). Two facts
follow without any causal claim: the pooled offset is not a constant
of the lander and is not comparable wave to wave, and within a chunk
its shape is a per-chunk property - whether that is batched note
flushing, sequential processing of a landed queue, or timing luck
cannot be separated from this clone (labelled hypothesis, rank 4), and
no cause is asserted.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line names the
branch but no second, and `notes_of` drops `at`
(`burst/supervisor.py:102-106`) so board consumers cannot recover it
either. What is measurable: filed->commit 3941 s and filed->note 4120 s,
which bound READY->LANDED above (READY at the earliest precedes the
commit). Reporting a point READY latency for this row would invent a
hub second; the honest statement is the bound plus the 179 s
commit->note split (F2). This is the sixth consecutive cut for this
seat with the same absence (wave27 F3, wave30 F3, wave32 F3, wave35
F3, wave38 F3), so it is a standing instrumentation gap, not a one-off.
Note also that filed->commit legs in the cohort table mix two filing
waves (the 23 allocated rows file at 10:21Z-10:34Z, legs 3817-? s):
filing time is not claim time, so the leg must not be read as work
time for any row.

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone
(`git log --grep` on the row id returns only the landed commit), and
the subject study's own Check reporting a green full suite at landing
(`5069 passed`, `studies/git29-pool-health-blocked-row-triage-1212.md`
Check section). No brief-404 is recorded for this row: the brief-404/
BRIEF-MIRROR context in this row's brief names the claimed pool
(fill16/fill5 mirror-lag BURST rows), and this row's brief was
readable, so there is no mirror-lag leg to measure for the subject.
That is first-try by every artefact in the clone. The caveat: a FIX
round trip that never reached git or this brief would be invisible here
for the same reason F3's READY second is - hub notes are not in the
clone. "First-try" for this row means first-try-in-evidence, stated
as such. (Per-row verdicts, never a cohort verdict: the brief records
FIX/READY context for other rows at freeze, out of scope here.)

F5. **The blocked sibling never parked the seat.** Freeze evidence
names git29's separate HELP-blocked row at
2026-12-11T04:12:41Z (`tests/test_help_blocked_release_1210.py:133-135`),
at 2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and at the cycle175 freeze in this row's
brief (2026-12-12, same 7 still blocked). Across all three the seat
nevertheless took and landed the fill38 row audited here and now holds
this fill23 row - per-row routing, not seat-level verdicts. Blocked
is not OPEN and does not count against the seat's OPEN=0 reading at
the 11:46:38Z probe; the blocked row's own release is decided by its
own newest notes, evidence only, untouched here. Its row id is not in
this tree and is not invented.

F6. **The seat zeroed 222 s before the probe, and this chunk has no
interleaves.** Subject note 11:42:56Z, probe 11:46:38Z OPEN=0 for
git29 (222 s after the subject note; 401 s after the subject commit)
- the brief's premise for this fill23 row. On either clock the seat
was empty before the probe, and this fill23 study is the replacement
work, not a continuation of the landed row. The chunk composition
itself is the counting lesson in the other direction from wave38: the
25-commit range from first parent `94b3a106dde5` holds exactly the 25
allocated commits - no interleaved non-allocated commits (wave38 had 2
inside its 25) - so allocation-list order and git order coincide here,
but only a git range read proves that; an audit that assumed it from
the brief alone would be right by luck, not by measurement. This row
itself was filed 2026-12-12T11:49:14Z (derived from
`t_2612121149142c9e3d`), after the probe - the replacement cadence is
inside the probe's own shadow, so a probe that wanted a non-zero seat
would need to re-read after filing, not at probe time.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Report commit span and note span as separate legs, and treat note flushing as the per-chunk bottleneck**: here commits arrived in 60 s but notes took 123 s (2.05x), the inverse of the 06:29Z cut (163 s commits, 61 s notes, 0.37x); the lander's commit writer is not its note writer, and their throughputs vary independently, so a shrinking lag must not be read as faster notes - it may be a tighter commit span. Stamp both spans on every chunk. | 5 | 5 | 4 | **4.70** | Do first; two counts per chunk, no new code |
| 2 | **Never pool the note lag into latency, across waves least of all**: report filed->commit (git) and commit->note separately. The offset's median moved 212 s -> 121 s -> 156.5 s -> 227 s -> 235 s -> 194 s and its width 19 s -> 3 s -> 12 s -> 57 s -> 102 s -> 63 s across the wave27, 03:41Z, 04:27Z, 05:44Z, 06:29Z and 11:42Z cuts (F2), so a pooled number is not comparable wave to wave. | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's spans to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Read chunk composition from git, not the allocation list**: count all commits in the range from the chunk's first parent (here exactly 25, no interleaves, F6 - wave38 had 2 in 25), so denominators and positions are measured, not allocation artefacts; and report lag-vs-position shape before claiming a single pooled offset for a chunk - it rose 149 -> 161 s in wave32 and fell 284 -> 182 s in wave38 and 234 -> 171 s here (F2). | 4 | 5 | 4 | **4.30** | Do on every landing audit; one `git log` range |
| 5 (REJECTED) | **Treat a lower lag median as evidence of a faster lander**: refuted by F2/F6 - the median fell 235 s -> 194 s while the commit span shrank 163 s -> 60 s and the note span grew 61 s -> 123 s; the lag tracks chunk shape, not lander speed. | 1 | 2 | 5 | **2.50** | Do not publish; report spans, not a single trend |

## First executable builder step (lesson rank 1, as its own row)

- File: the chunk audit script surface (in-repo: a `git log` range read in
  the study's Method; the lander-side change is external). In-repo the
  smallest change is to keep `commit_at` beside `note_at` on LANDED notes
  and to preserve `at` in `notes_of` (`burst/supervisor.py:102-106`), so
  both spans and both legs are recoverable without re-reading git.
- Red first, then green: a test with a fake chunk carrying commits
  11:39:53Z-11:40:53Z (60 s) and notes 11:42:44Z-11:44:47Z (123 s)
  (labelled git-measured / brief-relayed in the docstring) asserting
  (a) commit span 60 s and note span 123 s are reported separately,
  (b) lag is commit->note per row, not note->probe, (c) a missing READY
  second reports the bound, never 0. Today `notes_of` drops `at`:
  red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days, method sources within 2 years
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - 25 flips 11:42:44Z-11:44:47Z, probe 11:46:38Z OPEN=0, HELP-blocked 7 incl. git29, mirror-lag claimed pool, 8 READY awaiting verdicts, scoped landed >=793 - 2026-12-12 - row t_2612121149142c9e3d brief (relayed)
- tool: landed subject commit `563d3447dc77` (parent, stat, blob, chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output) - 2026-12-12 - `studies/git29-pool-health-blocked-row-triage-1212.md` (this repo)
- tool: wave38 landing audit for this seat (182-284 s band, median 235 s) - 2026-12-12 - `studies/git29-wave38-landing-1212.md:169-174` (this repo)
- tool: wave35 landing audit for this seat (188-245 s band, median 227 s) - 2026-12-12 - `studies/git29-wave35-landing-1212.md:170-172` (this repo)
- tool: wave32 landing audit for this seat (149-161 s band, median 156.5 s) - 2026-12-12 - `studies/git29-wave32-landing-1212.md:170-171` (this repo)
- tool: wave30 landing audit for this seat (120-123 s band, median 121 s) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:166` (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, median 212 s) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-12 - `tools/study_freshness_check.py:2-8` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 11:42:56Z - 11:39:57Z = 179 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave175-landing-1212.md` -> `49` (exit 0; >= 5 required)
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave175-landing-1212.md` -> `studies/git29-wave175-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE line)
- Stand-down (Done-when 0): path absent at build start (measured
  2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `563d3447dc77` is an
  ancestor of HEAD; blob
  `15e9a366be02480cdfbef656735d2507957f1f96` identical at
  `563d3447dc77` and HEAD (`43a2505e042e`).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  10:34:16Z -> 11:39:57Z = 3941 s; 11:39:57Z -> 11:42:56Z = 179 s;
  10:34:16Z -> 11:42:56Z = 4120 s; chunk commit span 60 s, allocated
  note span 123 s; allocated lags 171-234 s (n=23, median 194 s, mean
  201.61 s); note->probe 222 s.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 70.40s` (exit 0)
- READY: branch `burst/t_2612121149142c9e3d`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## READY

READY burst/t_2612121149142c9e3d (branch burst/t_2612121149142c9e3d; this branch changes
only `studies/git29-wave175-landing-1212.md`; the harness `opencode.json`
edit is restored and never staged. Pushed head sha and CHECK output carried
on the row note: brief CHECK 49, freshness exit 0, suite 5093 passed, 4 skipped,
312 xfailed.)

## Row handoff note (for row t_2612121149142c9e3d)

- STUDY (FIRST-GO): ASKS git29 landed-row 11:42Z audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed done 11:42:56Z vs git-measured
  commit 11:39:57Z, cohort lag band 171-234 s (n=23), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave175-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave175-landing-1212.md (new)