# Wave186 landing audit (git29): 14th of 19 commits, commit->note lag 194 s inside a 190-224 s band, and the span shape flips the previous cut (notes 0.63x commits vs 2.05x)

Slug: `git29-wave186-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: t_2612121149142c9e3d (SL-GOAL fill23 cycle175 replacements;
its landed deliverable is `studies/git29-wave175-landing-1212.md`, done
2026-12-12T13:44:30Z per this row's brief) ·
This row: t_26121213475988846a (SL-GOAL fill18 cycle186 replacements).

Freeze times, each stated on the line that uses it (never smoothed):
the burst_lander's 19-commit chunk 2026-12-12T13:40:06Z-13:41:37Z
(91 s, git-measured, single-parent chain from `43a2505e042e`) and the
18 brief-relayed LANDED notes 2026-12-12T13:43:50Z-13:44:47Z (57 s);
leader probe 2026-12-12T13:44:47Z with OPEN=0 for each allocated seat
(brief). This clone's HEAD is `a578f34023ba` at 2026-12-12 (measured),
and this row itself was filed 2026-12-12T13:47:59Z (derived from
`t_26121213475988846a`). Nothing after that HEAD is evidence here. The
board is not in this clone, so no board clock is recomputed; every hub
second below is labelled brief-relayed. The label "wave186" is
brief-supplied (cycle 186 replacements); no commit subject in the
chunk carries it - the chunk's subjects name wave174/wave175/wave176/
wave181 studies from fills 23, 16, 8 and 2b (measured 2026-12-12).

Stand-down (Done-when 0): `studies/git29-wave186-landing-1212.md` was
absent at build start - a direct path check returned no such file, a
`studies/git29-wave*.md` glob returned only wave27/30/32/35/38/175, and
a history check of the exact path returned no commit (all measured
2026-12-12) - so no sibling row landed this slug first and nothing is
stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
it does not exist in this checkout (measured 2026-12-12: `tools/`
holds only `study_freshness_check.py`), so per in-tree precedent
(`studies/git29-wave175-landing-1212.md:23-30`,
`studies/git7-wave196-landing-1212.md:18-25`) the note ships inside the
deliverable and the operative checks are the freshness tool, the brief
CHECK and the full suite.

- ASKS: audit seat git29's own just-landed row `t_2612121149142c9e3d`
  from the 13:43Z-13:44Z flip window - its full note chain as far as
  this clone carries it (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency or an honest bound, first-try or
  FIX-rounds, >=5 dated sources, and a ranked fleet lesson (first = do
  first). One new file only, this slug. Note the separate
  HELP-blocked git29 row as board evidence only; do not touch it.
- BEST: reuse-after-audit. The landed subject study itself is the
  primary artefact (`studies/git29-wave175-landing-1212.md`, added by
  `a46a9a7447cf`); the two-clock method, the squash three-way test and
  the blocked-sibling framing are proven for this seat across the
  wave27, wave30, wave32, wave35, wave38 and wave175 cuts
  (`studies/git29-wave38-landing-1212.md:172-184`), the standing leg
  vocabulary is `tests/test_fill23_claim_to_land_1210.py:145-153`, and
  the newest sibling format is `studies/git7-wave196-landing-1212.md`.
  The gap this file owns is the 13:43Z cut for git29: measured
  position 14 of the 19-commit chunk, a 194 s commit->note lag inside
  a 190-224 s band (n=18, median 202.5 s), the span shape flipping the
  previous cut (notes 57 s vs commits 91 s = 0.63x here; notes 123 s vs
  commits 60 s = 2.05x at the 11:42Z cut), the READY second still
  absent (bounds only), the blocked sibling still blocked at a third
  named freeze, and the replacement-row-after-probe cadence now 2/2
  cuts - no number invented where the hub second is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill18 cycle186
  replacements): 19 git rows landed 13:43:50Z-13:44:47Z, probe
  13:44:47Z OPEN=0 each, scoped landed >=827, READY rows git20 and
  git11-plan still landing at brief time, git15 row rc125 doors failed
  13:43:35Z (stays claimed/open), HELP-blocked 7 still blocked (incl.
  git29) plus git4's READY-flipped blocked row, 10 fill16 rows claimed
  BURST brief-404. (2) Git, measured this session: the 19-commit chunk
  13:40:06Z-13:41:37Z sits directly on `43a2505e042e` (the SL-X I-s03
  row, 12:40:05Z); subject commit `a46a9a7447cf64d57fb134e22082eef7395a6b08`
  at position 14, parent `2a0621a7e56a`, one file added
  `studies/git29-wave175-landing-1212.md` +431/-0, ancestor of HEAD,
  blob `9d86298a0a3b0717ac99d6899cea32ca2e7cefb5` identical at HEAD, and
  zero FIX or later commits on the row id or the path; git20's
  post-window commit `eca83e91e434` at 13:54:57Z (+336/-0). (3) Row-id
  filing decode: subject filed 2026-12-12T11:49:14Z (derived), the
  same second the subject study derives for this row id at its F6 -
  an in-tree cross-check of the decode. (4) Negative result, verified
  2026-12-12: grep for the subject row id in the pre-existing tree
  returns only hits inside the landed subject study, whose READY line
  carries branch `burst/t_2612121149142c9e3d` and no second; the hub
  board and its SEEN/READY seconds are not in this clone, and
  `notes_of` drops `at` (`burst/supervisor.py:102-106`). All intervals
  are stdlib `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, never by trust in the note
  text; (3) compute both clocks' legs for the subject and the 18 other
  allocated rows with brief-relayed note times, and place the 19 inside
  the full chunk range; (4) bound READY->LANDED instead of inventing
  it; (5) count both spans and the lag-vs-position shape; (6) rank
  fleet lessons; (7) the checker sub-agent runs the brief CHECK, the
  freshness tool and the full pytest, and its output goes in the Check
  section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with
  freeze times stated; >=5 dated in-threshold sources (freshness tool
  exits 0); ranked conclusion winner first; `git status` shows only
  this one studies file added (`opencode.json` is harness seat config,
  left uncommitted per landed precedent,
  `studies/git29-wave175-landing-1212.md` DONE-10/10); full
  `python3 -m pytest -q` green with the pass count on the RESULT line.

## Question

Seat git29's subject row `t_2612121149142c9e3d` was flipped done at
13:44:30Z on the hub-note clock, the 14th of the 19 allocated flips
13:43:50Z-13:44:47Z that zeroed the allocated seats, leaving git29 at
OPEN=0 by the 13:44:47Z probe. Its landed commit `a46a9a7447cf`
carries committer time 13:41:16Z. Which clock was this row actually
on, how tight is the commit->note lag across the 19 allocated rows
compared with the previous cuts for this seat, and how long was
READY->LANDED when the READY second itself is nowhere in this clone?
Answer the stamps force: the landed commit is on main, blob-identical
at HEAD, squash equivalence verified (F1); the commit->note lag is
194 s for this row inside a 190-224 s allocated band (n=18, median
202.5 s, mean 202.28 s) whose span shape is the inverse of the 11:42Z
cut - commits 91 s but notes 57 s (0.63x) here versus commits 60 s and
notes 123 s (2.05x) there (F2, F3) - and READY->LANDED is only
boundable (<=6722 s from the commit, <=6916 s from filing), not
point-measurable, because the clone carries no READY second for this
row (F4). The seat's separate HELP-blocked row is board evidence only
and does not park the seat (F6).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill23), added by `a46a9a74`:
   `studies/git29-wave175-landing-1212.md` - its READY line names only
   the branch, its Check reports `5093 passed, 4 skipped, 312 xfailed`
   at landing, its F6 derives this row's own filed time 11:49:14Z (the
   in-tree cross-check of my decode), and its DONE-10/10 already
   records the unstaged-`opencode.json` precedent. This file audits
   that landing in the 13:43Z cut; it does not re-measure the 11:42Z
   cohort.
2. The wave38 landing audit for this seat (previous-previous cut),
   `studies/git29-wave38-landing-1212.md:172-184` - allocated band
   182-284 s (n=21, median 235 s, mean 237.24 s), git29's own row
   246 s, the same two-clock method reused here.
3. The wave35 landing audit for this seat,
   `studies/git35... ` see `studies/git29-wave35-landing-1212.md:170-172`
   - allocated band 188-245 s (n=23, median 227 s).
4. The wave32 landing audit for this seat,
   `studies/git29-wave32-landing-1212.md:170-171` - allocated band
   149-161 s (n=22, median 156.5 s, rising shape).
5. The wave30 landing audit for this seat,
   `studies/git29-wave30-landing-1212.md:166` - allocated band
   120-123 s (n=5, median 121 s).
6. The wave27 landing audit for this seat,
   `studies/git29-wave27-landing-1212.md:169` - allocated band
   198-217 s (n=20, median 212 s).
7. Fill19/fill27 landed-rate study,
   `studies/fill19-fill27-landed-rate-1212.md:74-76` - the
   2026-12-12T01:27:04Z freeze listing git29 among the 7 HELP-blocked
   rows (git13/21/28/29/41/5/6) and git4's blocked READY row.
8. HELP-blocked release carrier (git13 seat),
   `tests/test_help_blocked_release_1210.py:127-135` (checker freeze
   2026-12-11T04:12:41Z): git13/git28/git29 fill24 rows were the 3
   blocked HELP rows while 12 rows landed 04:10:58Z-04:12:45Z - the
   earliest in-tree freeze naming git29's blocked sibling.
9. Code re-read this session: `notes_of` builds `{by, note}` and drops
   the `at` field (`burst/supervisor.py:102-106`) - the in-repo reason
   a READY second cannot be recovered from board consumers that use it.
10. Fill23 claim-to-land carrier (git27),
    `tests/test_fill23_claim_to_land_1210.py:145-153` - row-id filing
    encoding, the leg definitions (claim->READY, READY->commit,
    commit->LANDED note kept apart) and the rule that filing time is
    not claim time.
11. Newest sibling study (format + weighting),
    `studies/git7-wave196-landing-1212.md` - the freeze block, the
    stand-down three-way check, the ranked-lesson weights
    (latency truth 0.40, measurability 0.30, cost 0.30) and the READY
    line wording reused here.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill18 brief; the
hub board is not in this clone, measured 2026-12-12), **git-measured**
(commit objects read this session), **derived** (row-id first 12
digits as YYMMDDHHMMSS UTC, or stdlib `datetime` subtraction), or
**absent** (searched for, not found; never interpolated). Two clocks
are kept apart throughout: `commit_at` (committer UTC) and `note_at`
(hub LANDED note). Squash equivalence is tested three ways: `git show`
(parent, stat), `git merge-base --is-ancestor`, and blob hash at the
sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze: clone HEAD
`a578f34023ba` at 2026-12-12; the brief's probe 13:44:47Z is the
cohort-side freeze; the chunk boundaries are the git-side freeze.

## Evidence table (subject row chain; all UTC, 2026-12-12, clocks labelled)

| # | Stamp / event | Time | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_2612121149142c9e3d` | 11:49:14Z | derived (row-id) | id digits `261212114914` as YYMMDDHHMMSS UTC; same decode at `tests/test_fill23_claim_to_land_1210.py:147-148`; cross-checked against the subject study's own derivation (`studies/git29-wave175-landing-1212.md` F6) |
| 2 | Claim / SEEN | absent in clone | absent | grep 2026-12-12 on the pre-existing tree: the row id occurs only inside its own landed study; hub board not in this clone |
| 3 | READY (at/by/sha) | no second in clone (position only: branch `burst/t_2612121149142c9e3d`) | absent (second) | `studies/git29-wave175-landing-1212.md` READY line names only the branch; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 4 | LANDED commit `a46a9a7447cf64d57fb134e22082eef7395a6b08` | 13:41:16Z (2026-12-12T08:41:16-05:00) | committer / git-measured | `git show a46a9a74`: single parent `2a0621a7e56a`, `studies/git29-wave175-landing-1212.md` +431/-0; subject carries seat + row id; chunk position 14 of 19 |
| 5 | LANDED note (brief text done at 13:44:30Z; sha carried by the note is the commit above, joined by the row id in the subject line) | 13:44:30Z | hub note / brief-relayed | this row's brief, git29 allocation (`t_2612121149142c9e3d done 13:44:30Z`) |
| 6 | Seat state after landing | OPEN=0 at probe 13:44:47Z | hub / brief-relayed | this row's brief, Intent (leader probe 13:44:47Z: OPEN=0 each) |
| 7 | First-try? | one mainline commit; zero FIX or later commits on the row id or the path; subject Check at READY `5093 passed, 4 skipped, 312 xfailed` | brief-relayed + git-measured | `git log --grep t_2612121149142c9e3d` and `git log -- studies/git29-wave175-landing-1212.md` each return only `a46a9a7` (2026-12-12); subject study Check section |
| 8 | Separate blocked row (not this row; evidence only) | still HELP-blocked at the cycle186 freeze (brief); listed among the 7 HELP-blocked at the 2026-12-12T01:27:04Z freeze; one of 3 blocked HELP rows at the 2026-12-11T04:12:41Z snapshot | brief-relayed + carriers in-tree | brief Other-open-rows (HELP-blocked 7 still blocked, git29 seat named); `studies/fill19-fill27-landed-rate-1212.md:74-76`; `tests/test_help_blocked_release_1210.py:127-135`. Row id not in tree - never invented |
| 9 | Replacement cadence (this row) | filed 13:47:59Z, 192 s after the probe; scoped landed >=827 at the cycle186 freeze | derived + brief-relayed | id digits `261212134759` as YYMMDDHHMMSS UTC; brief Intent (scoped landed >=827) |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 6722 s (1h52m02s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 194 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 6916 s (1h55m16s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=6722 s / <=6916 s from filing | hub note absent | bounded only (F4) |
| LANDED note -> probe (row 5 -> 6) | 17 s | hub note -> hub | measured (mixed: brief-relayed note, brief-relayed probe) |
| commit -> probe (row 4 -> 6) | 211 s | committer -> hub | measured |
| allocated cohort commit->note lag, n=18 | 190-224 s, median 202.5 s, mean 202.28 s | committer -> hub note | measured (18 brief note times vs git committer times, 2026-12-12) |
| cohort spans and order | commits 91 s (19 commits); notes 57 s (18 rows); note order == commit order 18/18; lags in commit order fall 224 -> 190 s with one 1 s uptick (git4: 193 -> 194 -> 191) | both | measured |

| Seat | Row | Commit (git) | Chunk # | Note (brief) | commit->note |
|---|---|---|---|---|---|
| git2 | t_261212125247110ab5 | 13:40:06Z `f13d8bc` | 1 | 13:43:50Z | 224 s |
| git11 | t_26121212021398c545 | 13:40:13Z `2f2cec3` | 2 | (not in brief) | (unknown) |
| git23 | t_2612121138067e11d0 | 13:40:22Z `b469c96` | 3 | 13:43:56Z | 214 s |
| git32 | t_261212114918db4f1a | 13:40:28Z `207a33e` | 4 | 13:43:59Z | 211 s |
| git41 | t_261212114929bf8c72 | 13:40:33Z `031f743` | 5 | 13:44:02Z | 209 s |
| git8 | t_261212114908b5b020 | 13:40:36Z `1147bc7` | 6 | 13:44:05Z | 209 s |
| git17 | t_261212113758523fe6 | 13:40:39Z `c3f1fb6` | 7 | 13:44:07Z | 208 s |
| git26 | t_261212113811076a63 | 13:40:43Z `ec65d0a` | 8 | 13:44:11Z | 208 s |
| git5 | t_261212114904b04e94 | 13:40:47Z `875e7ef` | 9 | 13:44:13Z | 206 s |
| git44 | t_2612121149310a3e9b | 13:40:52Z `344ac1f` | 10 | 13:44:17Z | 205 s |
| git50 | t_261212114941a28f36 | 13:40:59Z `7a5cb77` | 11 | 13:44:19Z | 200 s |
| git14 | t_2612121137557bb7b2 | 13:41:05Z `e6c34ab` | 12 | 13:44:22Z | 197 s |
| git38 | t_261212113816b96d15 | 13:41:11Z `2a0621a` | 13 | 13:44:26Z | 195 s |
| git29 | t_2612121149142c9e3d | 13:41:16Z `a46a9a7` | 14 | 13:44:30Z | 194 s |
| git35 | t_261212114923ae23d0 | 13:41:20Z `406be38` | 15 | 13:44:33Z | 193 s |
| git47 | t_261212114936a804f7 | 13:41:24Z `7437969` | 16 | 13:44:37Z | 193 s |
| git4 | t_2612121252487a69e8 | 13:41:28Z `63ba517` | 17 | 13:44:42Z | 194 s |
| git43 | t_261212120218c71036 | 13:41:33Z `1829908` | 18 | 13:44:44Z | 191 s |
| git25 | t_2612121138098e087e | 13:41:37Z `a963a12` | 19 | 13:44:47Z | 190 s |

The chunk's first parent is `43a2505e042e` (the SL-X I-s03 row,
committed 12:40:05Z, git-measured) - outside the allocated 19; the
range from that parent to the last allocated commit holds exactly 19
commits, every one allocated (git-measured,
`git rev-list --count 43a2505e..a963a122` -> 19; single-parent chain
read this session). Allocation-list order and git order coincide here,
but only the range read proves that. Composition: fill23 x9
(wave175), fill16 x6 (wave174), fill8 x2 (wave176), fill2b x2
(wave181) - four fill cycles landed inside one 91 s chunk, so the
"wave" is a landing batch, not a fill cycle. The 20th study commit in
the day, git20's `eca83e91e434` (13:54:57Z, row `t_261212113801a266a3`,
+336/-0), lands 10m10s after the window and is the resolution of the
brief's "READY rows may still be landing (git20, git11-plan)" - see F9.

## Squash equivalence - ancestor + blob, not trust (measured 2026-12-12)

`a46a9a7447cf` sits on main's linear chunk chain (single parent
`2a0621a7e56a`), adds exactly one file
(`studies/git29-wave175-landing-1212.md`, +431/-0), is an ancestor of
HEAD (`git merge-base --is-ancestor` exit 0), and its blob
`9d86298a0a3b0717ac99d6899cea32ca2e7cefb5` is identical at HEAD
(`git rev-parse a46a9a74:studies/git29-wave175-landing-1212.md` ==
`git rev-parse HEAD:studies/git29-wave175-landing-1212.md`). The
subject line carries seat + row id, the surviving join key after a
squash, so the brief-relayed note time and the git-measured sha refer
to the same artefact. Any future audit quoting a brief-relayed done
time should run this same ancestor+blob test before treating the sha
as landed content; here it passes exactly.

## Findings

F1. **The landing is on main: squash equivalence verified, three
ways** (see the section above). The subject study at HEAD is
byte-for-byte the study that landed at 13:41:16Z.

F2. **Two clocks, a falling band with one 1 s uptick; no stable
offset across cuts.** Subject lag 194 s (13:41:16Z commit ->
13:44:30Z note) sits inside the allocated band 190-224 s (n=18, median
202.5 s, mean 202.28 s, width 34 s, computed 2026-12-12); git29 is
14th of 19 in both orderings. Lags in commit order read
224,214,211,209,209,208,208,206,205,200,197,195,194,193,193,194,191,
190 s - falling with one 1 s uptick at git4 (193 -> 194 -> 191), note
order equal to commit order 18/18. Against prior cuts for this seat
the band narrows while its centre moves again: wave27 median 212 s
(198-217 s, n=20), the 03:41Z cut 121 s (120-123 s, n=5), the 04:27Z
cut 156.5 s (149-161 s, n=22), the 05:44Z cut 227 s (188-245 s,
n=23), the 06:29Z cut 235 s (182-284 s, n=21), the 11:42Z cut 194 s
(171-234 s, n=23), now 202.5 s (190-224 s, n=18). The subject row's
own lag sequence: 246 s (06:29Z cut), 179 s (11:42Z cut), 194 s
(here). Two facts follow without any causal claim: the pooled offset
is not a constant of the lander and is not comparable wave to wave,
and within a chunk its shape is a per-chunk property - batched note
flushing, sequential processing of a landed queue, or timing luck
cannot be separated from this clone (labelled hypothesis, rank 6),
and no cause is asserted.

F3. **The span shape flipped between consecutive cuts - neither writer
is stably the bottleneck.** The 11:42Z cut for this seat: commits
60 s (25 rows), notes 123 s (25 rows), notes 2.05x commits. This cut:
commits 91 s (19 rows), notes 57 s (18 rows), notes 0.63x commits.
Per-row pace moves the same way: commit pace 2.5 s -> 4.8 s per row,
note pace 5.6 s -> 3.4 s per row. A shrinking or growing lag therefore
tracks chunk shape, not a fixed slow writer - which refutes one half
of the 11:42Z cut's own rank-1 framing ("note flushing as the
per-chunk bottleneck") while confirming its other half (stamp both
spans). This is the new measurement this cut owns.

F4. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-3 of the evidence table are absent: the subject row id occurs
in-tree only inside its own landed study, whose READY line names the
branch but no second, and `notes_of` drops `at`
(`burst/supervisor.py:102-106`) so board consumers cannot recover it
either. What is measurable: filed->commit 6722 s and filed->note
6916 s, which bound READY->LANDED above (a READY at the earliest
precedes its commit). Reporting a point READY latency for this row
would invent a hub second; the honest statement is the bound plus the
194 s commit->note split (F2). This is the seventh consecutive cut for
this seat with the same absence (wave27 F3, wave30 F3, wave32 F3,
wave35 F3, wave38 F3, wave175 F3), so it is a standing
instrumentation gap, not a one-off. Note also that filed->commit legs
for the cohort mix three filing waves (11:37:55-11:38:16Z for the six
fill16 rows, 11:49:04-11:49:41Z for the nine fill23 rows,
12:02:13-12:52:48Z for the fill8 and fill2b rows), legs 2839-6828 s:
filing time is not claim time
(`tests/test_fill23_claim_to_land_1210.py:147-149`), so the leg must
not be read as work time for any row.

F5. **First-try landing, with the caveat labelled.** One mainline
commit, no FIX for this row in this brief or in the clone
(`git log --grep` on the row id and `git log` on the path each return
only the landed commit), and the subject study's own Check reporting a
green full suite at READY (`5093 passed, 4 skipped, 312 xfailed`,
`studies/git29-wave175-landing-1212.md` Check section). No brief-404
for this row: the brief-404/BRIEF-MIRROR context in this row's brief
names the claimed pool (10 fill16 BURST rows), and this row's brief
was readable, so there is no mirror-lag leg for the subject. That is
first-try by every artefact in the clone. The caveat: a FIX round trip
that never reached git or this brief would be invisible here for the
same reason F4's READY second is - hub notes are not in the clone.
"First-try" for this row means first-try-in-evidence, stated as such.
(Per-row verdicts, never a cohort verdict: the brief records FIX/READY
context for other rows at freeze, out of scope here.)

F6. **The blocked sibling never parked the seat.** Freeze evidence
names git29's separate HELP-blocked row at 2026-12-11T04:12:41Z
(`tests/test_help_blocked_release_1210.py:127-135`), at
2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
7 HELP-blocked incl. git29), and at the cycle186 freeze in this row's
brief (same 7 still blocked; git4's READY-flipped blocked row named
separately). Across all three freezes the seat nevertheless took and
landed the fill23 row audited here and now holds this fill18 row:
per-row routing, not seat-level verdicts. Blocked is not OPEN and does
not count against the seat's OPEN=0 reading at the 13:44:47Z probe;
the blocked row's own release is decided by its own newest notes,
evidence only, untouched here. Its row id is not in this tree and is
not invented.

F7. **The replacement is filed inside the probe's shadow - OPEN=0
reads the wave, not the restored fleet.** This row was filed
13:47:59Z, 192 s after the 13:44:47Z probe; the fill23 row it
replaces was filed 11:49:14Z, 156 s after the 11:46:38Z probe - 2 of 2
replacement rows for this seat filed after the probe that zeroed it.
A probe taken at the flip-window end can never see the replacement
work: the leader's "open >=50, every-seat >=1" goal needs a re-probe
after the replacement filing cadence, or the OPEN=0 reading must be
published as "zeroed by wave N, replacements in filing". On either
clock the seat was empty before the probe (note->probe 17 s,
commit->probe 211 s), so this fill18 study is replacement work, not a
continuation of the landed row.

F8. **Three filing waves converged into one 91 s commit chunk.** The
19 rows file across 11:37:55Z-12:52:48Z (three waves: the six fill16
rows at 11:37-11:38Z, the nine fill23 rows at 11:49Z, the fill8 and
fill2b rows at 12:02Z and 12:52Z) and land in one 91 s chunk whose
note window is 57 s - filed->commit legs 2839-6828 s, none of them
work time (F4). An audit that read filing order as landing order, or
one fill cycle as one wave, would mis-state the chunk; only the git
range read gives the real denominators.

F9. **The READY row at brief time was not a lost row.** git20's study
commit `eca83e91e434` (row `t_261212113801a266a3`, +336/-0) carries
committer time 13:54:57Z, 10m10s after the note window closed and
after this row's own filing second - the resolution of the brief's
"READY rows may still be landing (git20, git11-plan)". A READY awaiting
verdict at freeze time is in-flight work, not a failure; the audit's
job is to re-read it at its own freeze, which git makes possible here
(the hub note time for git20 is still absent from the brief and is not
invented).

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores
1-5, justified by F1-F9.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both spans on every chunk - commit span and note span measured separately - and let neither be named the bottleneck.** This cut flips the 11:42Z cut exactly: notes 2.05x commits there (123 s vs 60 s), notes 0.63x commits here (57 s vs 91 s), with per-row pace moving the other way too (F3). Two counts per chunk, one `git log` range read plus the brief's note span; no new code. | 5 | 5 | 5 | **5.00** | Do first; the flip is now measured on consecutive cuts, which is the strongest evidence the shape is per-chunk |
| 2 | **Never pool the note lag into one latency, and never compare it across waves.** The offset's median for this seat moved 212 -> 121 -> 156.5 -> 227 -> 235 -> 194 -> 202.5 s and its width 19 -> 3 -> 12 -> 57 -> 102 -> 63 -> 34 s across seven cuts (F2), so a pooled number is not comparable wave to wave. Report filed->commit (git) and commit->note per row, each cell labelled by clock. | 5 | 4 | 5 | **4.70** | Needs rank 1's two spans to be cheap everywhere; then per-row legs are one subtraction each |
| 3 | **A zeroed-seat probe is not a fleet-idle reading: re-probe after the replacement filing cadence.** Replacement rows for this seat filed 156 s and 192 s after their probes, 2/2 (F7), so a probe at flip-window end measures the wave, never the restored fleet - directly on the leader's open >=50, every-seat >=1 goal. Cost is one re-probe. | 4 | 5 | 5 | **4.60** | Do on every wave-zeroing cycle; publish "zeroed by wave N, replacements in filing" when no re-probe ran |
| 4 | **Verify a brief-relayed LANDED sha by ancestor + blob identity before quoting it as content** (F1): ancestor check exit 0, blob at sha == blob at HEAD, single parent with a one-file stat; a sha failing either check is a branch tip, not landed content. The row id in the subject line is the join key between the hub note and the git object. | 4 | 5 | 5 | **4.60** | Tie-broken to rank 4 (same weighted score as rank 3, acts after it); cheap, do on every landing audit |
| 5 | **A blocked sibling row never parks its seat - route per row, not per seat.** git29's HELP-blocked row is named at three dated freezes while the seat landed two studies in the same span (F6); blocked is not OPEN. | 4 | 4 | 5 | **4.30** | Do on every multi-row seat reading; report blocked rows as separate evidence lines |
| 6 (REJECTED) | **"Note flushing is the per-chunk bottleneck of the lander"** (the 11:42Z cut's own rank-1 framing, half of it): refuted by F3 - note span shrank 123 s -> 57 s and note pace 5.6 -> 3.4 s per row while commit pace slowed 2.5 -> 4.8 s per row. Neither writer is stably the slow one. | 1 | 2 | 5 | **2.50** | Do not publish; keep only the measurable half of it inside rank 1 |

## First executable builder step (lesson rank 1, as its own row)

- File: the chunk audit surface (in-repo: a `git log` range read in
  this study's Method; the lander-side change is external). In-repo the
  smallest change is to keep `commit_at` beside `note_at` on LANDED
  notes and to preserve `at` in `notes_of`
  (`burst/supervisor.py:102-106`), so both spans and both legs are
  recoverable without re-reading git.
- Red first, then green: a test with a fake chunk carrying commits
  13:40:06Z-13:41:37Z (91 s) and notes 13:43:50Z-13:44:47Z (57 s)
  (labelled git-measured / brief-relayed in the docstring) asserting
  (a) commit span 91 s and note span 57 s are reported separately,
  (b) lag is commit->note per row, not note->probe and not a pooled
  wave offset, (c) a missing READY second reports the bound, never 0.
  Today `notes_of` drops `at`: red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then
  `python3 -m pytest -q` full.

## Sources (dated; reference date 2026-12-12)

Age classes per the brief: tool/data sources within 60 days, method
sources within 2 years; proven date arithmetic flagged below and
excluded from the count. In-threshold dated sources: 15 bullets
(>= 5 required); the freshness tool reads 16 dated lines in this
section - the reference-date line above plus the 15.

- tool: this row's brief - 19 flips 13:43:50Z-13:44:47Z, probe
  13:44:47Z OPEN=0 each, scoped landed >=827, READY git20/git11-plan
  still landing, git15 rc125 doors failed 13:43:35Z, HELP-blocked 7
  incl. git29, git4 READY-flipped blocked, 10 fill16 BURST brief-404 -
  2026-12-12 - row t_26121213475988846a brief (relayed)
- tool: landed subject commit `a46a9a7447cf` (parent, stat, blob,
  chunk replay) - 2026-12-12 - git object read this session (this repo)
- tool: landed subject study (READY line, Check output, its own
  filed-decode for this row id) - 2026-12-12 -
  `studies/git29-wave175-landing-1212.md` (this repo)
- tool: git20's post-window commit `eca83e91e434` (13:54:57Z, +336/-0,
  row t_261212113801a266a3) - 2026-12-12 - git object read this session
  (this repo)
- tool: wave38 landing audit for this seat (band 182-284 s n=21 median
  235 s mean 237.24 s; subject row 246 s) - 2026-12-12 -
  `studies/git29-wave38-landing-1212.md:172-184` (this repo)
- tool: wave35 landing audit for this seat (188-245 s band, median
  227 s) - 2026-12-12 - `studies/git29-wave35-landing-1212.md:170-172`
  (this repo)
- tool: wave32 landing audit for this seat (149-161 s band, median
  156.5 s) - 2026-12-12 - `studies/git29-wave32-landing-1212.md:170-171`
  (this repo)
- tool: wave30 landing audit for this seat (120-123 s band, median
  121 s) - 2026-12-12 - `studies/git29-wave30-landing-1212.md:166`
  (this repo)
- tool: wave27 landing audit for this seat (198-217 s band, median
  212 s) - 2026-12-12 - `studies/git29-wave27-landing-1212.md:169`
  (this repo)
- tool: fill19/fill27 landed-rate study (01:27:04Z freeze,
  HELP-blocked 7 incl. git29; git4's blocked READY row) - 2026-12-12 -
  `studies/fill19-fill27-landed-rate-1212.md:74-76` (this repo)
- tool: HELP-blocked release carrier (2026-12-11T04:12:41Z snapshot,
  git13/git28/git29 fill24 blocked) - 2026-12-11 -
  `tests/test_help_blocked_release_1210.py:127-135` (this repo)
- tool: `notes_of` drops `at` (the instrumentation gap behind F4) -
  2026-12-12 - `burst/supervisor.py:102-106` (this repo)
- tool: study freshness checker (60-day tool / 2-year method
  thresholds) - 2026-12-12 - `tools/study_freshness_check.py:30,65-77`
  (this repo)
- tool: newest sibling study (section format, rank weights, READY
  wording) - 2026-12-12 - `studies/git7-wave196-landing-1212.md`
  (this repo)
- method: row-id filing encoding + leg definitions - first 12 digits
  YYMMDDHHMMSS UTC; filing is not claim time - 2026-12-10 -
  `tests/test_fill23_claim_to_land_1210.py:145-153` (this repo)

Date subtraction (e.g. 13:44:30Z - 13:41:16Z = 194 s) is proven
arithmetic, any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave186-landing-1212.md` -> `55` (exit 0; >= 5 required
  by Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave186-landing-1212.md` ->
  `studies/git29-wave186-landing-1212.md: dated=16 oldest=2026-12-10
  reference=2026-12-12` (exit 0; no STALE line; the reference date is
  this file's own Study date line).
- Stand-down (Done-when 0): path absent at build start - direct path
  check, `studies/git29-wave*.md` glob and exact-path history check all
  returned nothing (measured 2026-12-12).
- Squash spot-check (measured 2026-12-12): `a46a9a7447cf` is an
  ancestor of HEAD; blob `9d86298a0a3b0717ac99d6899cea32ca2e7cefb5`
  identical at `a46a9a7447cf` and HEAD (`a578f34023ba`).
- Chunk spot-check (measured 2026-12-12):
  `git rev-list --count 43a2505e..a963a122` -> 19, single-parent chain
  13:40:06Z-13:41:37Z, subject at position 14.
- Arithmetic spot-checks (stdlib `datetime`, recomputed 2026-12-12):
  filed 11:49:14Z -> commit 13:41:16Z = 6722 s; commit -> note
  13:44:30Z = 194 s; filed -> note = 6916 s; note -> probe = 17 s;
  commit -> probe = 211 s; chunk commit span 91 s; allocated note span
  57 s; allocated lags 190-224 s (n=18, median 202.5 s, mean
  202.28 s); my row filed 13:47:59Z -> 192 s after the probe; the
  fill23 replacement filed 11:49:14Z -> 156 s after its probe.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped,
  312 xfailed in 81.46s` (exit 0; measured 2026-12-12 after this file
  was written).
- `git status --short` after the commit: only
  `studies/git29-wave186-landing-1212.md` added; the harness
  `opencode.json` edit left uncommitted per landed precedent (verified
  with the commit below and by the checker sub-agent).

## READY

READY burst/t_26121213475988846a (branch `burst/t_26121213475988846a`; this branch changes
only `studies/git29-wave186-landing-1212.md`; the head sha is the tip
commit that adds only this file - verify with `git log -1 --oneline`
after committing. The harness `opencode.json` edit is left uncommitted,
not staged, per landed precedent `studies/git29-wave175-landing-1212.md`.
Pushed head sha and CHECK output carried on the row note: brief CHECK
55, freshness exit 0 (dated=16 oldest=2026-12-10
reference=2026-12-12), suite 5093 passed, 4 skipped, 312 xfailed.)

## Row handoff note (for row t_26121213475988846a)

- STUDY (FIRST-GO): ASKS git29 landed-row 13:43Z audit (chain,
  READY->LANDED bound, squash, ranked lesson; blocked sibling evidence
  only) -> BEST reuse-after-audit of the landed subject study + git
  measurement; DATA brief-relayed note 13:44:30Z vs git-measured commit
  13:41:16Z, cohort band 190-224 s (n=18, median 202.5 s), spans
  flipped vs the 11:42Z cut (notes 0.63x commits vs 2.05x), READY second
  absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in
  `burst/supervisor.py:102-106` and stamp `commit_at` on LANDED notes,
  red-then-green (lesson rank 1).
- Only file changed: `studies/git29-wave186-landing-1212.md` (new).
  The `opencode.json` modification is harness seat configuration,
  left uncommitted, not this row's work.

## FILES

studies/git29-wave186-landing-1212.md (new)