# Wave38 landing audit (git29): 8th of 21 commits, commit->note lag 246 s inside a 182-284 s band falling across the chunk

Slug: `git29-wave38-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_261212054934f3dbc2 (SL-GOAL study git29-wave35-landing-1212
[fill23], done 2026-12-12T06:29:41Z per brief) ·
This row: t_2612120648021de7cf (fill21c cycle151 replacements).

Freeze times (stated, never smoothed over): the 21-commit chunk
2026-12-12T06:24:38Z-06:27:21Z (163 s, git-measured) and the 21 allocated
LANDED notes 06:29:22Z-06:30:23Z (61 s, brief-relayed); leader probe
06:47:42Z with OPEN=0 for each allocated seat (brief); this clone's HEAD
is `406e28280acdd68a4f510f0145e637b0b03983a1` at 2026-12-12T06:53:20Z.
Nothing after that HEAD is evidence here. The label "wave38" is
brief-supplied: no commit subject in the chunk's history carries it
(measured 2026-12-12; the chunk subjects are wave34/wave35 studies).

Stand-down (Done-when 0): `studies/git29-wave38-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check returned
no such file), so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/` holds
only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave35-landing-1212.md:23-30`) the note ships inside
the deliverable and the operative checks are the freshness tool, the
brief CHECK and the full suite.

- ASKS: audit seat git29's own landed row `t_261212054934f3dbc2` from
  the 06:29Z-06:30Z flips - its full note chain as far as this clone
  carries it (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, >=5 dated sources, and a ranked fleet
  lesson (first = do first). One new file only, this slug. Note the
  separate HELP-blocked git29 row as board evidence only; do not touch
  it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-wave35-landing-1212.md`, added by
  `6655a05dd287`); the two-clock method, the squash three-way test and
  the blocked-sibling framing are proven for this seat across the
  wave27, wave30, wave32 and wave35 cuts
  (`studies/git29-wave35-landing-1212.md:136-148`). The gap this file
  owns is the 06:29Z cut for git29: measured position 8 of the
  21-commit chunk, the 246 s commit->note lag against a 182-284 s
  allocated-cohort band (n=21, median 235 s; against 188-245 s in the
  05:44Z wave35 cut, 149-161 s in wave32, 198-217 s in wave27 and
  120-123 s in the 03:41Z cut), and the fact that this chunk is exactly
  the 21 allocated commits with no interleaves - all recomputed from
  git this session, no number invented where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill21c cycle151
  replacements): 21 rows landed 06:29:22Z-06:30:23Z, probe 06:47:42Z
  OPEN=0 each; claimed pool is mirror-lag BURST rows (fill16b/fill5b
  brief-404s) per the brief's Other-open-rows; HELP-blocked 7 still
  blocked incl. git29. (2) Git, measured this session:
  `6655a05dd287` committer 2026-12-12T01:25:35-05:00 (= 06:25:35Z
  2026-12-12), single parent `144e7b7de584`, one file added
  `studies/git29-wave35-landing-1212.md` +398/-0; the same blob
  `ff4da4fb2d5e` at that commit and at HEAD; 21-commit chunk
  06:24:38Z-06:27:21Z (163 s), subject at position 8. (3) Row-id filing
  decode (encoding at `tests/test_fill23_claim_to_land_1210.py`
  "Filing" definition): subject filed 2026-12-12T05:49:34Z (derived).
  (4) Negative result, verified 2026-12-12: grep for the subject row id
  in the pre-existing tree returns only hits inside the landed subject
  study (`studies/git29-wave35-landing-1212.md:6,301,342,377,380`), and
  its READY line (`:377-378`) carries no timestamp; the hub board and
  its SEEN/READY seconds are not in this clone. All intervals are
  stdlib `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note
  text; (3) compute both clocks' legs for the subject and the 20 other
  allocated rows, and place the allocated 21 inside the full commit
  range; (4) bound READY->LANDED instead of inventing it; (5) rank
  fleet lessons; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full pytest, and its output goes in the
  Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with
  freeze times stated; >=5 dated sources inside thresholds (freshness
  tool exits 0); ranked conclusion winner first; `git status` shows
  only this one studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent,
  `studies/git29-wave35-landing-1212.md:392-394`); full
  `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212054934f3dbc2` was flipped done at
06:29:41Z on the hub-note clock, one of the 21 allocated flips
06:29:22Z-06:30:23Z that zeroed the allocated seats, leaving git29 at
OPEN=0 by the 06:47:42Z probe. Its landed commit `6655a05dd287` carries
committer time 06:25:35Z. Which clock was this row actually on, how
tight is the commit->note lag across the 21 allocated rows compared
with the previous four cuts for this seat, and how long was
READY->LANDED when the READY second itself is nowhere in this clone?
Answer the stamps force: the landed commit is on main, blob-identical
at HEAD, squash equivalence verified (F1); the commit->note lag is
246 s for this row inside a 182-284 s allocated band (F2) - the widest
and highest-centred band yet for this seat, with lags falling across
the chunk in the same direction as the previous cut - and
READY->LANDED is only boundable (<=2407 s filed->note), not
point-measurable, because the clone carries no READY second for this
row (F3). The seat's separate HELP-blocked row is board evidence only
and does not park the seat (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill23), added by `6655a05`:
   `studies/git29-wave35-landing-1212.md` - its own READY line names
   only the branch (`:377-378`), its Check section reports
   `5069 passed, 4 skipped, 309 xfailed` at landing (`:375-376`), and
   its DONE-10/10 already records the unstaged-`opencode.json`
   precedent (`:392-394`). This file audits that landing in the 06:29Z
   cut; it does not re-measure the wave35 cohort.
2. The wave35 landing audit for this seat (previous cut),
   `studies/git29-wave35-landing-1212.md:170-172` - allocated band
   188-245 s (n=23, median 227 s, lags falling 245 -> 188 s with one
   1 s uptick), the same two-clock method reused here.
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

Every cell is labelled **brief-relayed** (this row's fill21c brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze:
clone HEAD `406e28280acd` at 2026-12-12T06:53:20Z; the brief's probe
06:47:42Z is the cohort-side freeze.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212054934f3dbc2` | 05:49:34Z | derived (row-id) | id digits `261212054934` as YYMMDDHHMMSS UTC; same decode at `tests/test_fill23_claim_to_land_1210.py:147-149` |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree: subject row id occurs only at `studies/git29-wave35-landing-1212.md:6,301,342,377,380` |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_261212054934f3dbc2`) | absent (second) | `studies/git29-wave35-landing-1212.md:377-378`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | Landed commit `6655a05dd2872072571f969d7732b1bf8146e3ed` | 06:25:35Z (2026-12-12T01:25:35-05:00) | committer / git-measured | `git show 6655a05`: single parent `144e7b7de584`, `studies/git29-wave35-landing-1212.md` +398/-0; subject carries seat + row id |
| 5 | LANDED (hub note, brief text done at 06:29:41Z) | 06:29:41Z | hub note / brief-relayed | this row's brief, git29 allocation (t_261212054934f3dbc2 done 06:29:41Z) |
| 6 | Chunk position | #8 of 21 commits, 06:24:38Z-06:27:21Z (163 s span); predecessor #7 git31 at 06:25:27Z (gap 8 s), successor #9 git30 at 06:25:44Z (gap 9 s) | git-measured | `git log --all` 2026-12-12 (n=21 replayed this session) |
| 7 | Seat state after landing | OPEN=0 at probe 06:47:42Z | hub / brief-relayed | this row's brief, Intent (leader probe 06:47:42Z OPEN=0 each) |
| 8 | First-try? | one mainline commit; no FIX note for this row in brief or clone; no brief-404 recorded for this row in brief | brief-relayed + git-measured | subject study Check `5069 passed` (`studies/git29-wave35-landing-1212.md:375-376`); `git log --grep t_261212054934f3dbc2` returns only the landed commit (2026-12-12) |
| 9 | Separate blocked row (not this row; evidence only) | still HELP-blocked at cycle151 freeze (brief); listed among 7 HELP-blocked at 01:27:04Z freeze; one of 3 blocked HELP rows at 2026-12-11T04:12:41Z | brief-relayed + carrier in-tree | brief Other-open-rows; `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:133-135`. Row id not in tree - never invented |
| 10 | Cohort context at freeze | 21 allocated flips 06:29:22Z-06:30:23Z in a 21-commit chunk (git-measured, F6); claimed pool is mirror-lag BURST rows (fill16b/fill5b brief-404s) per brief Other-open-rows - cohort context, not this row's evidence (row 8) | hub / brief-relayed | this row's brief, Intent + Other open rows |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 2161 s (36m01s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 246 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 2407 s (40m07s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=2161 s / <=2407 s from filing | hub note absent | bounded only (F3) |
| allocated cohort commit->note lag, n=21 | 182-284 s, median 235 s, mean 237.24 s | committer -> hub note | measured (21 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 163 s; notes 61 s; note order == commit order 21/21 for allocated rows; lags in commit order fall 284 -> 182 s, non-increasing (one tie, 228 s / 228 s) | both | measured |

| Seat | Row | Filed (derived) | Commit (git) | Chunk # | Note (brief) | filed->commit | commit->note |
|---|---|---|---|---|---|---|---|
| git24 | t_26121205492559b054 | 05:49:25Z | 06:24:38Z `8a57cfb3` | 1 | 06:29:22Z | 2113 s | 284 s |
| git18 | t_26121205491507893f | 05:49:15Z | 06:24:42Z `3d096327` | 2 | 06:29:24Z | 2127 s | 282 s |
| git38 | t_26121205211374c3ed | 05:21:13Z | 06:24:50Z `dd541743` | 3 | 06:29:27Z | 3817 s | 277 s |
| git21 | t_2612120549205a0bf6 | 05:49:20Z | 06:24:59Z `b0d29177` | 4 | 06:29:29Z | 2139 s | 270 s |
| git27 | t_2612120549306893b9 | 05:49:30Z | 06:25:10Z `d76f22ab` | 5 | 06:29:32Z | 2140 s | 262 s |
| git35 | t_26121205494265e245 | 05:49:42Z | 06:25:15Z `399f508b` | 6 | 06:29:35Z | 2133 s | 260 s |
| git31 | t_261212054937248079 | 05:49:37Z | 06:25:27Z `144e7b7d` | 7 | 06:29:37Z | 2150 s | 250 s |
| git29 | t_261212054934f3dbc2 | 05:49:34Z | 06:25:35Z `6655a05d` | 8 | 06:29:41Z | 2161 s | 246 s |
| git30 | t_2612120549352223b6 | 05:49:35Z | 06:25:44Z `8c88275d` | 9 | 06:29:43Z | 2169 s | 239 s |
| git47 | t_2612120521251a5872 | 05:21:25Z | 06:25:50Z `b89baef3` | 10 | 06:29:46Z | 3865 s | 236 s |
| git41 | t_2612120521155bb0d6 | 05:21:15Z | 06:25:55Z `7a3ba490` | 11 | 06:29:50Z | 3880 s | 235 s |
| git48 | t_2612120521279bdfbd | 05:21:27Z | 06:26:01Z `924e5ad6` | 12 | 06:29:52Z | 3874 s | 231 s |
| git49 | t_261212052128134594 | 05:21:28Z | 06:26:09Z `45865bad` | 13 | 06:29:57Z | 3881 s | 228 s |
| git43 | t_261212052118cf7e6c | 05:21:18Z | 06:26:13Z `29be3404` | 14 | 06:30:01Z | 3895 s | 228 s |
| git45 | t_26121205212245949b | 05:21:22Z | 06:26:22Z `97d7b835` | 15 | 06:30:05Z | 3900 s | 223 s |
| git44 | t_261212052120cf9b6e | 05:21:20Z | 06:26:28Z `e2dd1ff6` | 16 | 06:30:08Z | 3908 s | 220 s |
| git46 | t_2612120521236e8736 | 05:21:23Z | 06:26:34Z `085d5c1b` | 17 | 06:30:12Z | 3911 s | 218 s |
| git50 | t_261212052130502363 | 05:21:30Z | 06:26:39Z `bcaef9f8` | 18 | 06:30:15Z | 3909 s | 216 s |
| git42 | t_261212052117de5310 | 05:21:17Z | 06:26:54Z `c3fe99be` | 19 | 06:30:18Z | 3937 s | 204 s |
| git3 | t_261212054905446b27 | 05:49:05Z | 06:27:09Z `e6349b83` | 20 | 06:30:20Z | 2284 s | 191 s |
| git6 | t_2612120549078f2d47 | 05:49:07Z | 06:27:21Z `3ac874c7` | 21 | 06:30:23Z | 2294 s | 182 s |

The chunk's first parent is `1bea9e646745` (git40 wave35 study,
06:15:43Z, git-measured) - outside the allocated 21; the range from
that parent to the last allocated commit holds exactly 21 commits,
every one allocated (git-measured, same replay). Unlike the previous
cut there are no interleaved non-allocated commits inside the range.

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways.** `6655a05dd287` sits on main's linear chunk chain (single
parent `144e7b7de584`, the git31 commit of the same chunk), adds
exactly one file (`studies/git29-wave35-landing-1212.md`, +398/-0), is
an ancestor of HEAD (`merge-base --is-ancestor` exit 0, measured
2026-12-12), and its blob
`ff4da4fb2d5e6bdbfd427ae9505fab2d0543cc9b` is identical at HEAD.
The subject line carries seat + row id, the surviving join key after
a squash. Any future audit quoting a brief-relayed done time should
run this same ancestor+blob test before treating the sha as landed
content; here it passes exactly, so the subject study at HEAD is
byte-for-byte the study that landed.

F2. **Two clocks, a falling band: the hub note trails the commit by
182-284 s here, the widest band yet for this seat.** Subject lag 246 s
(06:25:35Z commit -> 06:29:41Z note) sits inside the allocated band
182-284 s (n=21, median 235 s, mean 237.24 s, computed 2026-12-12);
git29 is 8th of 21 in both orderings (chunk #8 of 21). Lags in commit
order read 284,282,277,270,262,260,250,246,239,236,235,231,228,228,223,
220,218,216,204,191,182 s - non-increasing across all 21 (one tie at
228 s, no uptick), note order equal to commit order 21/21, allocated
commit span 163 s against a 61 s note span, so notes were flushed
roughly 2.7x as fast as commits arrived in this chunk. Against prior
cuts for this seat the centre and width move again, past their
previous extremes: wave27 median 212 s (198-217 s, n=20;
`studies/git29-wave27-landing-1212.md:169`), the 03:41Z cut median
121 s (120-123 s, n=5; `studies/git29-wave30-landing-1212.md:166`),
the 04:27Z cut median 156.5 s (149-161 s, n=22;
`studies/git29-wave32-landing-1212.md:170`), the 05:44Z cut median
227 s (188-245 s, n=23; `studies/git29-wave35-landing-1212.md:171`),
now 235 s (182-284 s, n=21). Width: 19 s -> 3 s -> 12 s -> 57 s ->
102 s. The lag-vs-position shape also stays falling for a second
consecutive cut (245 -> 188 s in wave35, 284 -> 182 s here, having
risen 149 -> 161 s in wave32). Two facts follow without any causal
claim: the pooled offset is not a constant of the lander and is not
comparable wave to wave, and within a chunk its shape is a per-chunk
property - whether that is batched note flushing, sequential
processing of a landed queue, or timing luck cannot be separated from
this clone (labelled hypothesis, rank 4), and no cause is asserted.

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line
(`studies/git29-wave35-landing-1212.md:377-378`) names the branch but
no second, and `notes_of` drops `at` (`burst/supervisor.py:102-106`)
so board consumers cannot recover it either. What is measurable:
filed->commit 2161 s and filed->note 2407 s, which bound
READY->LANDED above (READY at the earliest precedes the commit).
Reporting a point READY latency for this row would invent a hub
second; the honest statement is the bound plus the 246 s
commit->note split (F2). This is the fifth consecutive cut for this
seat with the same absence (wave27 F3, wave30 F3, wave32 F3, wave35
F3), so it is a standing instrumentation gap, not a one-off. Note also
that filed->commit legs in the cohort table mix two filing waves
(05:21Z, n=11, legs 3817-3937 s; 05:49Z, n=10, legs 2113-2294 s):
filing time is not claim time, so the leg must not be read as work
time for any row.

F4. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone
(`git log --grep` on the row id returns only the landed commit), and
the subject study's own Check reporting a green full suite at landing
(`5069 passed`, `studies/git29-wave35-landing-1212.md:375-376`). No
brief-404 is recorded for this row: the brief-404/BRIEF-MIRROR context
in this row's brief names the claimed pool (fill16b/fill5b mirror-lag
BURST rows), and this row's brief was readable, so there is no
mirror-lag leg to measure for the subject. That is first-try by every
artefact in the clone. The caveat: a FIX round trip that never
reached git or this brief would be invisible here for the same reason
F3's READY second is - hub notes are not in the clone. "First-try"
for this row means first-try-in-evidence, stated as such. (Per-row
verdicts, never a cohort verdict: the brief records FIX/READY context
for other rows at freeze, out of scope here.)

F5. **The blocked sibling never parked the seat.** Freeze evidence
names git29's separate HELP-blocked row at
2026-12-11T04:12:41Z (`tests/test_help_blocked_release_1210.py:133-135`),
at 2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and at the cycle151 freeze in this row's
brief (2026-12-12, same 7 still blocked). Across all three the seat
nevertheless took and landed the fill23 row audited here and now holds
this fill21c row - per-row routing, not seat-level verdicts. Blocked
is not OPEN and does not count against the seat's OPEN=0 reading at
the 06:47:42Z probe; the blocked row's own release is decided by its
own newest notes, evidence only, untouched here. Its row id is not in
this tree and is not invented.

F6. **The seat zeroed 1081 s before the probe, and this chunk has no
interleaves.** Subject note 06:29:41Z, probe 06:47:42Z OPEN=0 for
git29 (1327 s after the subject commit) - the brief's premise for this
fill21c row. On either clock the seat was empty before the probe, and
this fill21c study is the replacement work, not a continuation of the
landed row. The chunk composition itself is the counting lesson in
the other direction from wave35: the 21-commit range from first
parent `1bea9e646745` holds exactly the 21 allocated commits - no
interleaved non-allocated commits (wave35 had 2 inside its 25) - so
allocation-list order and git order coincide here, but only a git
range read proves that; an audit that assumed it from the brief alone
would be right by luck, not by measurement. This row itself was filed
2026-12-12T06:48:02Z (derived from `t_2612120648021de7cf`), 20 s after
the probe - the replacement cadence is inside the probe's own shadow,
so a probe that wanted a non-zero seat would need to re-read after
filing, not at probe time.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:102-106`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs - now observed absent in five consecutive cuts for this seat. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the note lag into latency, across waves least of all**: report filed->commit (git) and commit->note separately. The offset's median moved 212 s -> 121 s -> 156.5 s -> 227 s -> 235 s and its width 19 s -> 3 s -> 12 s -> 57 s -> 102 s across the wave27, 03:41Z, 04:27Z, 05:44Z and 06:29Z cuts (F2), so a pooled number is not comparable wave to wave. | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Read chunk composition and lag shape from git, not the allocation list**: count all commits in the range from the chunk's first parent (here exactly 21, no interleaves, F6 - wave35 had 2 in 25), so denominators and positions are measured, not allocation artefacts; and report lag-vs-position shape before claiming a single pooled offset for a chunk - it rose 149 -> 161 s in wave32 and fell 284 -> 182 s here (F2). | 4 | 5 | 4 | **4.30** | Do on every landing audit; one `git log` range |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset, whose centre, width and shape all move between chunks. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:102-106` (`notes_of` keeps `at` per event)
  and the lander note writer where the LANDED note is composed
  (external lander; in-repo dispatch surface is the burst workflow)
  to add `commit_at`.
- Red first, then green: a test with a fake board row carrying events
  at filed 2026-12-12T05:49:34Z, commit 06:25:35Z, note 06:29:41Z
  (labelled derived / git-measured / brief-relayed in the docstring)
  asserting (a) `notes_of` preserves `at`, (b) filed->commit computes
  2161 s and commit->note 246 s as separate legs, (c) a missing READY
  second reports the bound, never 0. Today `notes_of` drops `at`:
  red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the
brief: tool/data sources within 60 days (after 2026-10-13), method
sources within 2 years; proven date arithmetic flagged in prose and
excluded from the count.

- tool: this row's brief - 21 flips 06:29:22Z-06:30:23Z, probe 06:47:42Z OPEN=0, HELP-blocked 7 incl. git29, mirror-lag claimed pool - 2026-12-12 - row t_2612120648021de7cf brief (relayed)
- tool: landed subject commit `6655a05dd287` (parent, stat, blob, chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output) - 2026-12-12 - `studies/git29-wave35-landing-1212.md:375-378` (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, median 212 s) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169` (this repo)
- tool: wave30 landing audit for this seat (120-123 s band, median 121 s, two-clock method) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:166` (this repo)
- tool: wave32 landing audit for this seat (149-161 s band, median 156.5 s, rising shape) - 2026-12-12 - `studies/git29-wave32-landing-1212.md:170-171` (this repo)
- tool: wave35 landing audit for this seat (188-245 s band, median 227 s, falling shape) - 2026-12-12 - `studies/git29-wave35-landing-1212.md:171-172` (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze, HELP-blocked 7) - 2026-12-12 - `studies/fill19-fill27-landed-rate-1212.md:74-76` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot, git13/git28/git29) - 2026-12-11 - `tests/test_help_blocked_release_1210.py:133-135` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-12 - `tools/study_freshness_check.py:2-8` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 06:29:41Z - 06:25:35Z = 246 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave38-landing-1212.md` -> PENDING (checker run).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-wave38-landing-1212.md` -> PENDING (checker run).
- Stand-down (Done-when 0): path absent at build start (measured
  2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `6655a05dd287` is an
  ancestor of HEAD; blob
  `ff4da4fb2d5e6bdbfd427ae9505fab2d0543cc9b` identical at
  `6655a05dd287` and HEAD (`406e28280acd`).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  05:49:34Z -> 06:25:35Z = 2161 s; 06:25:35Z -> 06:29:41Z = 246 s;
  05:49:34Z -> 06:29:41Z = 2407 s; chunk commit span 163 s, allocated
  note span 61 s; allocated lags 182-284 s (n=21, median 235 s, mean
  237.24 s); note->probe 1081 s.
- Full suite: `python3 -m pytest -q` -> PENDING (checker run).
- READY: branch `burst/t_2612120648021de7cf`, sha = tip commit adding
  this file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_2612120648021de7cf)

- STUDY (FIRST-GO): ASKS git29 landed-row 06:29Z audit (chain,
  READY->LANDED, squash, ranked lesson; blocked sibling evidence only)
  -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed done 06:29:41Z vs git-measured
  commit 06:25:35Z, cohort lag band 182-284 s (n=21), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave38-landing-1212.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-wave38-landing-1212.md (new)
