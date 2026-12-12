# Wave35 landing audit (git29): 20th of 25 commits, commit->note lag 206 s inside a 188-245 s band falling across the chunk

Slug: `git29-wave35-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_261212043057e56542 (SL-GOAL study git29-wave32-landing-1212
[fill22], done 2026-12-12T05:44:15Z per brief) ·
This row: t_261212054934f3dbc2 (fill23 cycle146 replacements).

Freeze times (stated, never smoothed over): the 25-commit chunk
2026-12-12T05:39:23Z-05:41:18Z (115 s, git-measured) and the 23 allocated
LANDED notes 05:43:28Z-05:44:26Z (58 s, brief-relayed); leader probe
05:48:55Z with OPEN=0 for each allocated seat (brief); this clone's HEAD
is `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` at 2026-12-12T05:52:54Z.
Nothing after that HEAD is evidence here. The label "wave35" is
brief-supplied: no commit subject in the chunk's history carries it
(measured 2026-12-12; the chunk subjects are wave31/wave32/wave33 studies
plus one SL-E, one SL-X CHECK and one SL-PLAN round-31 commit).

Stand-down (Done-when 0): `studies/git29-wave35-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file), so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave32-landing-1212.md:23-30`) the note ships inside
the deliverable and the operative checks are the freshness tool, the
brief CHECK and the full suite.

- ASKS: audit seat git29's own landed row `t_261212043057e56542` from
  the 05:43Z-05:44Z flips - its full note chain as far as this clone
  carries it (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, >=5 dated sources, and a ranked fleet
  lesson (first = do first). One new file only, this slug. Note the
  separate HELP-blocked git29 row as board evidence only; do not touch
  it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-wave32-landing-1212.md`, added by
  `7c4146401d92`); the two-clock method, the squash three-way test and
  the blocked-sibling framing are proven for this seat across the
  wave27, wave30 and wave32 cuts (`studies/git29-wave32-landing-1212.md:135-148`).
  The gap this file owns is the 05:44Z cut for git29: measured position
  20 of the 25-commit chunk, chunk #20, the 206 s commit->note lag
  against a 188-245 s allocated-cohort band (n=23, median 227 s; against
  149-161 s in the 04:27Z cut, 198-217 s in wave27 and 120-123 s in the
  03:41Z cut), and the two interleaved non-allocated commits inside the
  chunk - all recomputed from git this session, no number invented
  where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill23 cycle146
  replacements): 25 rows landed 05:43:28Z-05:44:26Z, probe 05:48:55Z
  OPEN=0 each; ~10 READY rows still await verdicts at freeze; HELP-
  blocked 7 still blocked incl. git29. (2) Git, measured this session:
  `7c4146401d92` committer 2026-12-12T00:40:49-05:00 (= 05:40:49Z
  2026-12-12), single parent `4f75c7b01818`, one file added
  `studies/git29-wave32-landing-1212.md` +395/-0; the same blob
  `0f768a357c22` at that commit and at HEAD; 25-commit chunk
  05:39:23Z-05:41:18Z (115 s), subject at position 20. (3) Row-id filing
  decode (encoding at `tests/test_fill23_claim_to_land_1210.py`
  "Filing" definition): subject filed 2026-12-12T04:30:57Z (derived).
  (4) Negative result, verified 2026-12-12: grep for the subject row id
  in the pre-existing tree returns only hits inside the landed subject
  study (`studies/git29-wave32-landing-1212.md:6,298-300,340,374-377`),
  and its READY line (`:374-375`) carries no timestamp; the hub board
  and its SEEN/READY seconds are not in this clone. All intervals are
  stdlib `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs for the subject and the 22 other
  allocated rows, and place the allocated 23 inside the full 25-commit
  chunk; (4) bound READY->LANDED instead of inventing it; (5) rank
  fleet lessons; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full pytest, and its output goes in the
  Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-wave32-landing-1212.md:389-391`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212043057e56542` was flipped done at
05:44:15Z on the hub-note clock, one of the 23 allocated flips
05:43:28Z-05:44:26Z that zeroed the allocated seats, leaving git29 at
OPEN=0 by the 05:48:55Z probe. Its landed commit `7c4146401d92` carries
committer time 05:40:49Z. Which clock was this row actually on, how
tight is the commit->note lag across the 23 allocated rows compared
with the previous three cuts for this seat, and how long was
READY->LANDED when the READY second itself is nowhere in this clone?
Answer the stamps force: the landed commit is on main, blob-identical
at HEAD, squash equivalence verified (F1); the commit->note lag is
206 s for this row inside a 188-245 s allocated band (F2) - the widest
and highest-centred band yet for this seat, with lags falling across
the chunk in mirror image of the previous cut - and READY->LANDED is
only boundable (<=4398 s filed->note), not point-measurable, because
the clone carries no READY second for this row (F3). The seat's
separate HELP-blocked row is board evidence only and does not park
the seat (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill22), added by `7c41464`:
   `studies/git29-wave32-landing-1212.md` - its own READY line names
   only the branch (`:374-375`), its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing (`:372-373`), and
   its DONE-10/10 already records the unstaged-`opencode.json`
   precedent (`:389-391`). This file audits that landing in the 05:44Z
   cut; it does not re-measure the wave32 cohort.
2. The wave32 landing audit for this seat (previous cut),
   `studies/git29-wave32-landing-1212.md:170-196` - allocated band
   149-161 s (n=22, median 156.5 s) against wave27's 198-217 s, the same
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

Every cell is labelled **brief-relayed** (this row's fill23 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `7b37e40f2c6d` at 2026-12-12T05:52:54Z; the brief's probe
05:48:55Z is the cohort-side freeze.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212043057e56542` | 04:30:57Z | derived (row-id) | id digits `261212043057` as YYMMDDHHMMSS UTC; same decode at `studies/git29-wave32-landing-1212.md:298-300` |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree: subject row id occurs only at `studies/git29-wave32-landing-1212.md:6,298-300,340,374-377` |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_261212043057e56542`) | absent (second) | `studies/git29-wave32-landing-1212.md:374-375`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | Landed commit `7c4146401d92d0b9e5bfe352b582424f6aa4c513` | 05:40:49Z (2026-12-12T00:40:49-05:00) | committer / git-measured | `git show 7c41464`: single parent `4f75c7b01818`, `studies/git29-wave32-landing-1212.md` +395/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text done at 05:44:15Z) | 05:44:15Z | hub note / brief-relayed | this row's brief, git29 allocation (t_261212043057e56542 done 05:44:15Z) |
| 6 | Chunk position | #20 of 25 commits, 05:39:23Z-05:41:18Z (115 s span); successor #21 git30 at 05:40:54Z (gap 5 s), predecessor #19 git6 at 05:40:41Z (gap 8 s) | git-measured | `git log --all` 2026-12-12 (n=25 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 05:48:55Z | hub / brief-relayed | this row's brief, Intent (leader probe 05:48:55Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for this row in brief or clone; no brief-404 recorded for this row in brief | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-wave32-landing-1212.md:372-373`); `git log --grep t_261212043057e56542` returns only the landed commit (2026-12-12) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle146 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows; `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 23 allocated flips 05:43:28Z-05:44:26Z inside a 25-commit chunk; ~10 READY rows still await verdicts at freeze (brief); Fill16b-row brief-404 / BRIEF-MIRROR note in brief is cohort context, not this row's evidence (row 8) | hub / brief-relayed | this row's brief, Intent + Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 4192 s (1h09m52s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 206 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 4398 s (1h13m18s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=4192 s / <=4398 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=23 | 188-245 s, median 227 s, mean 221.91 s | committer -> hub note | measured (23 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 115 s (25 rows; allocated subset 05:39:23Z-05:41:18Z); allocated notes 58 s (05:43:28Z-05:44:26Z); note order == commit order 23/23 for allocated rows; lags in commit order fall 245 -> 188 s with one 1 s uptick (234 -> 235 s) | both | measured |

| Seat | Row | Filed (derived) | Commit (git) | Chunk # | Note (brief) | filed->commit | commit->note |
|---|---|---|---|---|---|---|---|
| git34 | t_2612120418497750a6 | 04:18:49Z | 05:39:23Z `627154fd` | 1 | 05:43:28Z | 4834 s | 245 s |
| git18 | t_261212041839354b2a | 04:18:39Z | 05:39:27Z `d090a739` | 2 | 05:43:32Z | 4848 s | 245 s |
| git32 | t_261212043102c6fab2 | 04:31:02Z | 05:39:36Z `75bc166a` | 3 | 05:43:34Z | 4114 s | 238 s |
| git13 | t_261212043047170d4e | 04:30:47Z | 05:39:39Z `c4052dd5` | 4 | 05:43:36Z | 4132 s | 237 s |
| git20 | t_261212041842da1097 | 04:18:42Z | 05:39:42Z `de7b0646` | 5 | 05:43:39Z | 4860 s | 237 s |
| git35 | t_261212043104c9fd64 | 04:31:04Z | 05:39:49Z `61db0bab` | 7 | 05:43:43Z | 4125 s | 234 s |
| git39 | t_261212043107b24334 | 04:31:07Z | 05:39:51Z `126f4062` | 8 | 05:43:46Z | 4124 s | 235 s |
| git26 | t_26121204305219550d | 04:30:52Z | 05:39:54Z `f2f0a79` | 9 | 05:43:48Z | 4142 s | 234 s |
| git24 | t_261212041845df29ee | 04:18:45Z | 05:39:58Z `4f2a28dd` | 10 | 05:43:51Z | 4873 s | 233 s |
| git19 | t_261212041840d98f3e | 04:18:40Z | 05:40:06Z `7f60ab7a` | 12 | 05:43:56Z | 4886 s | 230 s |
| git31 | t_2612120431014ddc95 | 04:31:01Z | 05:40:09Z `572c534e` | 13 | 05:43:58Z | 4148 s | 229 s |
| git12 | t_261212043045716596 | 04:30:45Z | 05:40:13Z `164373f1` | 14 | 05:44:00Z | 4168 s | 227 s |
| git40 | t_261212043109b7c98f | 04:31:09Z | 05:40:18Z `dd679f09` | 15 | 05:44:03Z | 4149 s | 225 s |
| git3 | t_26121204525855e141 | 04:52:58Z | 05:40:22Z `8d7799b2` | 16 | 05:44:06Z | 2844 s | 224 s |
| git17 | t_2612120418372ef9cd | 04:18:37Z | 05:40:26Z `e84fd84` | 17 | 05:44:08Z | 4909 s | 222 s |
| git27 | t_261212043054f5c433 | 04:30:54Z | 05:40:34Z `55a39e8` | 18 | 05:44:10Z | 4180 s | 216 s |
| git6 | t_261212045305afbb35 | 04:53:05Z | 05:40:41Z `4f75c7b0` | 19 | 05:44:12Z | 2856 s | 211 s |
| git29 | t_261212043057e56542 | 04:30:57Z | 05:40:49Z `7c414640` | 20 | 05:44:15Z | 4192 s | 206 s |
| git30 | t_2612120430593333dc | 04:30:59Z | 05:40:54Z `616c8241` | 21 | 05:44:17Z | 4195 s | 203 s |
| git21 | t_2612120418442d629b | 04:18:44Z | 05:41:01Z `4bc3a2fb` | 22 | 05:44:19Z | 4937 s | 198 s |
| git22 | t_261212044811b7290d | 04:48:11Z | 05:41:06Z `0dc8334c` | 23 | 05:44:21Z | 3175 s | 195 s |
| git23 | t_261212043049106796 | 04:30:49Z | 05:41:12Z `3f18963f` | 24 | 05:44:24Z | 4223 s | 192 s |
| git28 | t_261212043055e00a7c | 04:30:55Z | 05:41:18Z `e5288750` | 25 | 05:44:26Z | 4223 s | 188 s |

Chunk #6 (git4 wave33 study, `1ef064a`, 05:39:45Z) and #11 (git9 SL-PLAN
round 31, `5cdc6a2`, 05:40:02Z) are non-allocated commits interleaved
inside the same 115 s span (git-measured, same replay); the allocated
23 sit at positions 1-5, 7-10, 12-25 of 25.

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `7c4146401d92` sits on main's linear chunk chain (single
parent `4f75c7b01818`, the git6 commit of the same chunk), adds
exactly one file (`studies/git29-wave32-landing-1212.md`, +395/-0), is
an ancestor of HEAD (`merge-base --is-ancestor` exit 0, measured
2026-12-12), and its blob
`0f768a357c221a610cd957f86b0b85f1253d4c20` is identical at HEAD.
The subject line carries seat + row id, the surviving join key after
a squash. Any future audit quoting a brief-relayed done time should
run this same ancestor+blob test before treating the sha as landed
content; here it passes exactly, so the subject study at HEAD is
byte-for-byte the study that landed.

F2. **Two clocks, a falling band: the hub note trails the commit by
188-245 s here, the widest band yet for this seat.** Subject lag 206 s
(05:40:49Z commit -> 05:44:15Z note) sits inside the allocated band
188-245 s (n=23, median 227 s, mean 221.91 s, computed 2026-12-12);
git29 is 18th of 23 in both orderings (chunk #20 of 25). Lags in commit
order read 245,245,238,237,237,234,235,234,233,230,229,227,225,224,
222,216,211,206,203,198,195,192,188 s - falling with one 1 s uptick
(git35 234 s -> git39 235 s), note order equal to commit order 23/23,
allocated commit span 115 s against a 58 s note span, so notes were
flushed roughly twice as fast as commits arrived in this chunk.
Against prior cuts for this seat the centre and width move again,
past their previous extremes: wave27 median 212 s (198-217 s, n=20;
`studies/git29-wave27-landing-1212.md:169`), the 03:41Z cut median
121 s (120-123 s, n=5; `studies/git29-wave30-landing-1212.md:166`),
the 04:27Z cut median 156.5 s (149-161 s, n=22;
`studies/git29-wave32-landing-1212.md:170`), now 227 s (188-245 s,
n=23). Width: 19 s -> 3 s -> 12 s -> 57 s. The lag-vs-position shape
also flips sign: rising 149 -> 161 s in the 04:27Z cut, falling
245 -> 188 s here. Two facts follow without any causal claim: the
pooled offset is not a constant of the lander and is not comparable
wave to wave, and within a chunk its shape is a per-chunk property -
whether that is batched note flushing, sequential processing of a
landed queue, or timing luck cannot be separated from this clone
(labelled hypothesis, rank 4), and no cause is asserted.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line
(`studies/git29-wave32-landing-1212.md:374-375`) names the branch but
no second, and `notes_of` drops `at` (`burst/supervisor.py:102-106`)
so board consumers cannot recover it either. What is measurable:
filed->commit 4192 s and filed->note 4398 s, which bound
READY->LANDED above (READY at the earliest precedes the commit).
Reporting a point READY latency for this row would invent a hub
second; the honest statement is the bound plus the 206 s
commit->note split (F2). This is the fourth consecutive cut for this
seat with the same absence (wave27 F3, wave30 F3, wave32 F3), so it
is a standing instrumentation gap, not a one-off. Note also that
filed->commit legs in the cohort table mix filing waves (04:18Z,
04:30Z, 04:48Z-04:53Z cohorts): filing time is not claim time, so
the leg must not be read as work time for any row.

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone
(`git log --grep` on the row id returns only the landed commit), and
the subject study's own Check reporting a green full suite at landing
(`5069 passed`, `studies/git29-wave32-landing-1212.md:372-373`). No
brief-404 is recorded for this row: the brief-404/BRIEF-MIRROR context
in this row's brief names other (Fill16b) rows, and this row's brief was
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
7 HELP-blocked incl. git29), and at the cycle146 freeze in this row's
brief (2026-12-12, same 7 still blocked). Across all three the seat
nevertheless took and landed the fill22 row audited here and now holds
this fill23 row - per-row routing, not seat-level verdicts. Blocked
is not OPEN and does not count against the seat's OPEN=0 reading at
the 05:48:55Z probe; the blocked row's own release is decided by its
own newest notes, evidence only, untouched here. Its row id is not in
this tree and is not invented.

F6. **The seat zeroed 280 s after its LANDED note.** Subject note
05:44:15Z, probe 05:48:55Z OPEN=0 for git29 (486 s after the subject
commit) - the brief's premise for this fill23 row. On either clock the
seat was empty before the probe, and this fill23 study is the
replacement work, not a continuation of the landed row. The two
interleaved non-allocated commits (#6, #11) are a counting
warning: an audit that counted only the 23 allocated rows would get
the right span (115 s, by luck of git34-first/git28-last) but would
under-count the chunk denominator (23 vs 25) and mis-state positions
(F2 table). Chunk composition must be read from git, not from the
allocation list. This row itself was filed 2026-12-12T05:49:34Z
(derived from `t_261212054934f3dbc2`), 39 s after the probe -
the replacement cadence is inside the probe's own shadow, so a probe
that wanted a non-zero seat would need to re-read after filing, not
at probe time.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:102-106`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs - now observed absent in four consecutive cuts for this seat. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the note lag into latency, across waves least of all**: report filed->commit (git) and commit->note separately. The offset's median moved 212 s -> 121 s -> 156.5 s -> 227 s and its width 19 s -> 3 s -> 12 s -> 57 s across the wave27, 03:41Z, 04:27Z and 05:44Z cuts (F2), so a pooled number is not comparable wave to wave. | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Read chunk composition and lag shape from git, not the allocation list**: count all commits between the chunk's first parent and last commit (here 25, allocated positions 1-5, 7-10, 12-25), so denominators and positions are not allocation artefacts (F6); and report lag-vs-position shape before claiming a single pooled offset for a chunk - it rose 149 -> 161 s last cut and fell 245 -> 188 s here (F2). | 4 | 5 | 4 | **4.30** | Do on every landing audit; one `git log` range |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset, whose centre, width and shape all move between chunks. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:102-106` (`notes_of` keeps `at` per event)
  and the lander note writer where the LANDED note is composed
  (external lander; in-repo dispatch surface is the burst workflow)
  to add `commit_at`.
- Red first, then green: a test with a fake board row carrying events
  at filed 2026-12-12T04:30:57Z, commit 05:40:49Z, note 05:44:15Z
  (labelled derived / git-measured / brief-relayed in the docstring)
  asserting (a) `notes_of` preserves `at`, (b) filed->commit computes
  4192 s and commit->note 206 s as separate legs, (c) a missing READY
  second reports the bound, never 0. Today `notes_of` drops `at`:
  red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days (after 2026-10-13), method
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - 25 flips 05:43:28Z-05:44:26Z, probe 05:48:55Z OPEN=0, HELP-blocked 7 incl. git29, ~10 READY awaiting verdicts - 2026-12-12 - row t_261212054934f3dbc2 brief (relayed)
- tool: landed subject commit `7c4146401d92` (parent, stat, blob, chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output) - 2026-12-12 - `studies/git29-wave32-landing-1212.md:372-375` (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, median 212 s) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169` (this repo)
- tool: wave30 landing audit for this seat (120-123 s band, median 121 s, two-clock method) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:166` (this repo)
- tool: wave32 landing audit for this seat (149-161 s band, median 156.5 s, rising shape) - 2026-12-12 - `studies/git29-wave32-landing-1212.md:170-171` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-12 - `tools/study_freshness_check.py:2-8` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 05:44:15Z - 05:40:49Z = 206 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave35-landing-1212.md` -> 52 (checker run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-wave35-landing-1212.md` -> exit 0, `dated=13
  oldest=2026-10-13 reference=2026-12-12` (checker run 2026-12-12).
- Stand-down (Done-when 0): path absent at build start (measured
  2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `7c4146401d92` is an
  ancestor of HEAD; blob
  `0f768a357c221a610cd957f86b0b85f1253d4c20` identical at
  `7c4146401d92` and HEAD (`7b37e40f2c6d`); `git diff 7c41464..7b37e40`
  on the subject file empty.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  04:30:57Z -> 05:40:49Z = 4192 s; 05:40:49Z -> 05:44:15Z = 206 s;
  04:30:57Z -> 05:44:15Z = 4398 s; chunk commit span 115 s, allocated
  note span 58 s; allocated lags 188-245 s (n=23, median 227 s, mean
  221.91 s); note->probe 280 s.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309
  xfailed in 186.03s` (checker run 2026-12-12).
- READY: branch `burst/t_261212054934f3dbc2`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_261212054934f3dbc2)

- STUDY (FIRST-GO): ASKS git29 landed-row 05:44Z audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed done 05:44:15Z vs git-measured
  commit 05:40:49Z, cohort lag band 188-245 s (n=23), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave35-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave35-landing-1212.md (new)
