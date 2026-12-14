"""Round-49 filing pace study, READY-PATCH carrier (git36, row t_2612140657174c5c31).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated cycle372 study - engine round-49 filing pace
  across seats (git1-9 seen 06:22-06:38Z, 2026-12-14, brief-relayed) vs
  earlier SL-PLAN rounds; which clock sets a round's pace; ranked rule.
  Answering the burst_lander round-1 FIX on this row ("changed files outside
  the brief's FILES: studies/git36-round49-filing-pace-1214.md").
- BEST: reuse-after-audit, not rewrite. Round-1 study text carried verbatim
  apart from the round-2 Scope note and delivery wording; recomputed live
  2026-12-14 at HEAD 0b83f09 (filed-spread 30x1s/6x2s/1x3s over 37 rounds;
  rounds 44-48 landed spreads 0.2/31.4/14.8/23.1/30.5 min). Delivered per
  landed precedents tests/test_own_fix_to_land_0524_1210.py and
  tests/test_signal_calibration_1210.py.
- DATA: files_of on this brief's prose ## FILES = ['One']; seat allocation
  line = []; plain-path ## FILES = [path] (superleader/files_disjoint.py:79-106
  first-token cleaning, :405 files_of). Round-1 numbers tier M/D/B as in text.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH; tests
  prove dated lines >= 5, five-part STUDY note, deciding numbers, ranked
  winner, limits, files_of shapes; temp-apply patch to run brief CHECK and
  freshness, then remove; checker sub-agent runs full suite.
- DONE-10/10: committed diff is this test file only (harness opencode.json
  edit left unstaged); embedded study brief CHECK grep >= 5 when
  temp-applied; full suite green; landed-file pin xfails until lead applies.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git36-round49-filing-pace-1214.md [burst_lander round 1]"):
round 1 changed only that study file and drew this FIX because the brief's
## FILES section is prose and files_disjoint.files_of keeps only the first
token. No repo diff can add a board-side FILES section. Per the landed
precedents this branch therefore changes ONLY
tests/test_git36_round49_filing_pace_1214.py, which carries the study text
embedded verbatim as the READY-PATCH the lead writes to
studies/git36-round49-filing-pace-1214.md. Touch no parser code.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git36-round49-filing-pace-1214.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git36-round49-filing-pace-1214.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git36-round49-filing-pace-1214.md, then removes this "
         "xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git36-round49-filing-pace-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''
# git36 round49-filing-pace: round-49 filing pace (git1-9 seen 06:22-06:38Z, 2026-12-14) vs earlier SL-PLAN rounds — filed in ~1 s, landed in ~23 min, round-49 verdict censored at n=1 of 5 areas

Slug: `git36-round49-filing-pace-1214` · Study date: 2026-12-14 · Seat: git36 ·
Row: t_2612140657174c5c31 (SL-GOAL fillB cycle372). Censor clock for round 49:
clone HEAD `0b83f09` at 2026-12-14T07:07:28Z. Deciding numbers: filed spread
median 1 s over 37 complete rounds vs landed spread median 23.1 min in rounds
44-48 (n=25 rows); round-49 first landed 60.2 min after round-48 first landed
(median 76.0 min, rounds 39-48), but only 1 of 5 expected areas is in the clone.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree
(seat model/mcp/agent config, read 2026-12-14). It is not row work: this row
neither commits nor reverts it (in-tree precedent
`studies/filing-claim-latency-1210.md:11-14`). After this round's commit, the
branch diff vs base lists exactly one path, the carrier test file
`tests/test_git36_round49_filing_pace_1214.py` (round-2 delivery, below).

## Scope note (round 2; answers the burst_lander round-1 FIX on this row)

Round 1 changed only `studies/git36-round49-filing-pace-1214.md` and drew the
lead FIX: "changed files outside the brief's FILES:
studies/git36-round49-filing-pace-1214.md [burst_lander round 1]". Root cause
re-measured live 2026-12-14 at HEAD `0b83f09` with the lander's parser: this
brief's prose `## FILES` entry ("One new file per seat: ...") parses via
`files_of` to `['One']` (first-token cleaning,
`superleader/files_disjoint.py:79-106`), and its seat allocation line parses
to `[]` — never the path — while a plain-path `## FILES` entry parses to the
path. No repo diff can edit the board-side brief the lander reads, so
re-pushing the identical studies-only diff redraws the identical FIX (landed
precedents: `tests/test_own_fix_to_land_0524_1210.py`,
`tests/test_signal_calibration_1210.py`). DECIDED: keep the deliverable
content at the brief's named path, touch no parser code (the parser
seat-strip is a separate lead-owned follow-up), and ship only
`tests/test_git36_round49_filing_pace_1214.py`, which carries this text
verbatim (delivery wording only changed) as the READY-PATCH the lead writes
to `studies/git36-round49-filing-pace-1214.md`; the `xfail(strict=True)` pin
there turns XPASS(strict) the moment the patch lands. Evidence and rankings
are the round-1 measurements, recomputed unchanged 2026-12-14 (filed-spread
counter 30 x 1 s / 6 x 2 s / 1 x 3 s over 37 complete rounds; rounds 44-48
landed spreads 0.2 / 31.4 / 14.8 / 23.1 / 30.5 min; round-49 filed->landed
19.9 min, n=1).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (measured 2026-12-14: no such file), so per in-tree
precedent (`studies/filing-claim-latency-1210.md:18-20`) the note ships inside
the deliverable and no door pass is claimed.

- ASKS: one new file `studies/git36-round49-filing-pace-1214.md` answering one
  question: engine round-49 filing pace across seats (git1-9 seen
  06:22-06:38Z on 2026-12-14, brief-relayed) versus earlier SL-PLAN rounds —
  which clock (filing batch, SEEN window, landed spread) actually sets the
  pace, and the ranked rule for reporting and acting on the next round.
  Done-when: question, method (row set + time fields, bands), results table
  (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope; >=5 dated citations; `git status` shows only this
  one new study file (harness edit above excepted); full suite green.
- BEST: reuse-after-audit. The three-clock split (filing-to-visible /
  -to-claim / -to-SEEN, never pooled) and the censoring discipline already
  exist (`studies/filing-claim-latency-1210.md:142-148,133-140`); quantile
  form and linear interpolation follow `studies/git16-mirror-lag-quantiles-1214.md:91-110`.
  The gap this file owns is the per-round filing pace itself: no round-49,
  round-48, round-47 or filing-pace study exists in-tree (measured 2026-12-14:
  slug free, zero `round[- ]49` hits in `studies/`).
- DATA: measured 2026-12-14 in this checkout from `git log --all` SL-PLAN
  commits (tier M, committer timestamps), row-id filing decode (tier D,
  `tests/test_fill23_claim_to_land_1210.py:147-148`), and the brief-relayed
  SEEN window for round 49 (tier B, this row's brief: git1-9 seen
  2026-12-14 06:22-06:38Z). No board export, `*.jsonl` or database is in the
  clone, so per-seat SEEN instants for round 49 are endpoints-only (Limits).
- PLAN: (1) extract every `SL-PLAN round N (areas ...)` commit with seat and
  row id; (2) compute filed spread, landed spread, filed->landed and
  inter-land gaps per round, banded; (3) place round 49 (n=1 landed) against
  those bands with its censor clock; (4) rank reporting/acting rules with
  deciding numbers; (5) checker runs the brief CHECK, freshness tool, suite.
- DONE-10/10: carrier test file exists carrying this text; >=5 dated
  lines; freshness tool exits 0 on the temp-applied patch; full suite green;
  only the carrier test file in the branch diff; every number traces to a
  row id + timestamp or a dated source, unscanned scope stated.

## Question

How fast was engine round 49 filed and seen across seats git1-9
(2026-12-14 06:22-06:38Z, brief-relayed), how does that pace compare with
earlier SL-PLAN rounds, and which of the three clocks — the filing batch,
the SEEN window, or the landed spread — decides a round's pace? Given that
comparison, what is the ranked rule for reporting a round's pace and for
acting on a slow round?

Terms, exactly as measured here. *Filed* = a row's filing instant decoded
from its row id (first 12 digits `YYMMDDHHMMSS` UTC,
`t_261214063757f83bb1` -> 2026-12-14T06:37:57Z for the one round-49 row in
the clone; convention at `tests/test_fill23_claim_to_land_1210.py:147-148`).
*Landed* = the committer timestamp of the row's `SL-PLAN` commit (tier M).
*Seen* = the hub SEEN window relayed in this row's brief (tier B); per-seat
SEEN instants are not in this clone and are never imputed from the window.

## Method

Row set. Every commit in `git log --all` at HEAD `0b83f09`
(2026-12-14T07:07:28Z) matching `SL-PLAN round <N> (areas <...>): plan the
next 20 rows (burst agent <seat>, row <t_...>)`, measured 2026-12-14. The
20-row era (rounds 11-49) files 5 area rows per round (A B / C D / E F /
G H / I). Complete rounds (5 of 5 areas landed in the clone): 37 rounds,
185 rows (rounds 11-37 and 39-48). Excluded: round 38 (4 of 5 areas in the
clone; G H missing, no matching commit), round 49 (1 of 5 landed, censored
below), and rounds 3-10 (8-row era, 3 area groups, different filing unit).

Time fields and bands. Per round: `filed spread` = last minus first decoded
filing instant across its 5 rows; `landed spread` = last minus first landed
commit; `filed->landed` per row = landed minus filed; `inter-land gap` =
consecutive landed commits within the round. Quantiles by linear
interpolation between order statistics (the git16 form,
`studies/git16-mirror-lag-quantiles-1214.md:93-106`), computed with stdlib
`datetime`/`statistics` in this session. Bands are non-overlapping round
ranges (11-20, 21-30, 31-37, 39-46, 47-48) plus one overlapping recent band
(44-48) because round 49 is judged against the rounds immediately before it.
Round-49 SEEN pace uses only the brief window endpoints (tier B): nominal
span 16 min for 9 seats (git1-9).

## Results table (n + medians/rates)

| Band | Rounds n | Rows n | Filed spread med (range) | Landed spread Q1/med/Q3, min | Filed->landed pooled Q1/med/Q3, min | Inter-land gap med / mean, min |
|---|---|---|---|---|---|---|
| 11-20 | 10 | 50 | 1 s (1-3 s) | 7.4 / 32.7 / 100.2 (min 0.8, max 570.4) | 30.8 / 124.6 / 327.2 (min 14.5, max 832.3) | 0.72 / 24.3 |
| 21-30 | 10 | 50 | 1 s (1-2 s) | 4.4 / 15.2 / 60.5 (min 0.1, max 219.2) | 24.5 / 37.5 / 97.3 (min 7.4, max 226.6) | 0.13 / 10.8 |
| 31-37 | 7 | 35 | 1 s (1-1 s) | 12.7 / 29.6 / 45.6 (min 0.8, max 165.9) | 18.5 / 90.2 / 109.9 (min 16.2, max 188.1) | 0.68 / 11.2 |
| 39-46 | 8 | 40 | 1 s (1-1 s) | 13.6 / 23.6 / 53.1 (min 0.2, max 119.7) | 21.0 / 24.4 / 69.6 (min 9.2, max 129.3) | 0.45 / 9.7 |
| 47-48 | 2 | 10 | 1-2 s (range) | 24.9 / 26.8 / 28.6 (min 23.1, max 30.5) | 34.8 / 35.2 / 53.4 (min 32.5, max 65.2) | 1.65 / 6.7 |
| 44-48 (recent, overlaps) | 5 | 25 | 1 s (1-2 s) | 14.8 / 23.1 / 30.5 (min 0.2, max 31.4) | 24.1 / 34.8 / 55.5 (min 9.3, max 100.9) | 0.44 / 5.0 |
| 11-48 complete (excl. 38, 49) | 37 | 185 | 1 s (1-3 s) | 9.9 / 20.3 / 72.8 (min 0.1, max 570.4) | 24.0 / 37.5 / 100.1 (min 7.4, max 832.3) | 0.47 / 14.1 |

Filed spread over all 37 complete rounds: 30 rounds spread 1 s, 6 rounds
2 s, 1 round 3 s (measured 2026-12-14). Filing is one batched pass; it has
never been the variable leg in 185 rows.

Recent rounds in detail (tier M landed, tier D filed):

| Round | Rows | Filed (UTC, 2026-12-13/14) | Landed first-last | Landed spread | Per-row filed->landed med (range) |
|---|---|---|---|---|---|
| 44 | 5 | 12-13 09:01:40-41Z | 09:25:39-09:25:51Z | 0.2 min | 24.1 min (24.0-24.2) |
| 45 | 5 | 12-13 09:31:37-38Z | 10:41:08-11:12:32Z | 31.4 min | 70.3 min (69.5-100.9) |
| 46 | 5 | 12-13 11:31:39-40Z | 11:40:58-11:55:45Z | 14.8 min | 9.6 min (9.3-24.1) |
| 47 | 5 | 12-14 04:09:10-12Z | 04:41:41-05:04:44Z | 23.1 min | 35.5 min (32.5-55.5) |
| 48 | 5 | 12-14 05:23:01-02Z | 05:57:42-06:28:12Z | 30.5 min | 34.9 min (34.7-65.2) |
| 49 | 1 of 5 | 12-14 06:37:57Z (E F only) | 06:57:52Z | >= 9.6 min at censor | 19.9 min (n=1) |

Round-49 placements (each labelled by tier; nothing pooled across clocks):

- SEEN window (tier B, brief for row `t_2612140657174c5c31`, 2026-12-14):
  git1-9 seen 06:22-06:38Z. Nominal rate 9 seats / 16 min = 0.56 seats/min;
  if the endpoints are the first and last SEEN, mean spacing = 960 s / 8 =
  120 s per seat. Minute precision on both endpoints, so the true span is
  15-17 min; a median SEEN gap is not computable from endpoints and is not
  reported. Seat-to-area mapping for round 49 is not in the clone.
- In-clone commits inside that window (tier M, 2026-12-14 06:22-06:38Z):
  exactly 4 — Feed `6e0c915` 06:22:42Z (2 briefs filed), round-48 G H landed
  `21e8288` 06:28:12Z, SL-X `61d02b1` 06:28:16Z, Feed `7949ceb` 06:37:44Z
  (1 brief filed). The window is a SEEN/claim window, not a Feed filing
  burst in git.
- The one landed round-49 row (tier M/D): git8, areas E F, row
  `t_261214063757f83bb1`, filed 2026-12-14T06:37:57Z (inside the SEEN
  window's last minute), landed `a71188a` 2026-12-14T06:57:52Z, filed->landed
  19.9 min — below the rounds 44-48 pooled Q1 of 24.1 min, n=1. Same seat,
  previous round: git8 round-48 G H (`t_261214052302cf7603`) took 65.2 min;
  git8 round-44 A B took 24.1 min. Within-seat variance (19.9-65.2 min)
  swamps any seat ranking from n=1.
- Inter-round cadence (tier M): first-landed to first-landed, rounds 39-48
  (n=9 gaps): med 76.0 min, Q1 73.5, Q3 109.3, range 30.6-1020.7 min (the max
  is 46->47, 2026-12-13T11:40:58Z -> 2026-12-14T04:41:41Z). Excluding that
  one overnight gap: med 75.8 min (n=8). Round 48->49: 05:57:42Z ->
  06:57:52Z = 60.2 min — faster than Q1, well inside the observed range, not
  a record (min 30.6 min, round 42->43). Filed-first to filed-first
  48->49 = 74.9 min (E F row only) vs med 90.5 min for rounds 39-46 excl.
  46->47 (n=7): also normal.
- Censoring (tier M at HEAD `0b83f09`, 2026-12-14T07:07:28Z): areas A B,
  C D, G H, I of round 49 have no landed commit in the clone. If they were
  filed in the usual 1-2 s batch (~06:37:57Z, derived prediction from
  37/37 complete rounds, not a measurement), their filed->landed latency at
  the censor exceeds 29.5 min — already slower than E F's 19.9 min and near
  the 44-48 pooled median 34.8 min. Round 49's landed spread is therefore
  >= 9.6 min at censor and its final value is unobserved.

Findings, in deciding-number order:

F1. **Filing pace is a constant, not a variable.** 37 of 37 complete rounds
filed their 5 rows within 3 s (median 1 s). The fastest possible filing
improvement is 1-3 s against a recent landed spread median of 23.1 min
(1386 s) — a 1386:1 ratio. Any round-49 pace claim stated in filing terms
("filed faster/slower") is measuring a constant.

F2. **Landed pace is bimodal: a cluster, then a straggler.** Rounds 44-48
inter-land gaps (n=20, sorted): 15 gaps <= 2.42 min and 5 gaps in
[14.43, 29.28] min; median 0.44 min, mean 5.0 min. Round 48 is the shape:
three areas landed within 10 s of 05:57:42Z on 2026-12-14, the fourth
14.8 min after the third, the fifth at +30.5 min from the first. Round pace = straggler latency, and the
straggler area varies (round 47 last: git4 A B, 55.5 min; round 48 last:
git8 G H, 65.2 min; round 45 last: git3 C D, 100.9 min).

F3. **The SEEN window and the landed spread measure different legs.** The
round-49 SEEN window runs at a nominal 120 s per seat (tier B, endpoints
only); the recent landed leg runs at a pooled filed->landed median of
34.8 min per row (tier M/D, n=25). Quoting the 16-min SEEN window as
"round-49 pace" understates round pace by the whole work leg — the same
pooling trap as filing-to-SEEN in `studies/filing-claim-latency-1210.md:142-148`.

F4. **Inter-round cadence is stable at ~76 min and round 49 is inside it.**
First-to-first medians barely move when the 1020.7-min 46->47 overnight gap
is excluded (76.0 -> 75.8 min; medians are outlier-robust here, which is
why the median and not the mean carries the cadence). Round 49 at 60.2 min
is a fast-normal round, evidence of nothing structural at n=1 of 5 areas.

F5. **Round 49 cannot be judged yet — by the study's own censor rule.** At
the censor clock 2026-12-14T07:07:28Z only E F (1 of 5) has landed. A
complete-only pace verdict from E F's 19.9 min would repeat the censoring
fault measured in-tree (`studies/filing-claim-latency-1210.md:133-140`):
the 4 unlanded areas are exactly the rows a complete-only median excludes.

## Ranked recipe: reporting and acting on a round's filing pace

Weights: latency cut 0.35, cost/risk 0.25, measurability 0.25, board load
0.15. Scores 1-5, justified by F1-F5.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Report three clocks + censor clock per round, never one pace number:** filed spread (s), SEEN window per seat (tier-labelled), landed spread and pooled filed->landed median with n, plus the censor clock and areas landed x/5. Act only on the landed leg: a round is slow when it exceeds the recent landed-spread Q3 (30.5 min, rounds 44-48) with areas still unlanded — then chase the straggler area's seat, do not re-file (filing took 1 s, F1) | 3 | 5 | 5 | 5 | **4.30** |
| 2 | **Assign the 5 areas to free seats first** (batch filing unchanged): the filed->landed leg (med 34.8 min, rounds 44-48) is seat-freeing plus work, and within-seat variance is huge (git8: 19.9 min round 49 E F vs 65.2 min round 48 G H, 2026-12-14), so a busy seat holding a straggler area costs more than any filing change can save | 5 | 3 | 3 | 4 | **3.85** |
| 3 | **Keep Feed batch filing exactly as-is, change nothing:** filed spread median 1 s over 37 rounds / 185 rows is already at the floor; the remaining variance is entirely in the landed leg (F1, F2) | 2 | 5 | 4 | 5 | **3.70** |
| 4 (REJECTED) | **Judge/file rounds by the SEEN window or speed up filing and polling:** the 06:22-06:38Z window (tier B) cannot yield a median (endpoints only), filing gains at most 3 s (F1), and harder polling attacks a <=60 s leg against a 34.8-min work leg (F3) | 1 | 2 | 2 | 1 | **1.50** |

Winner: rule 1. Deciding numbers: filed spread 1 s vs landed spread median
23.1 min (rounds 44-48) — a 1386:1 ratio (F1) — so the only pace lever that
exists is the landed leg, and it is bimodal (15 of 20 gaps <= 2.42 min, then
gaps of 14.43-29.28 min, F2): rule 1 names the straggler area and its seat
instead of averaging it away. Rule 2 is the first true latency lever and is
sequenced with rule 1 (without kept clocks per round, a free-seat
assignment's effect is unmeasurable — round 49 today is n=1 of 5 at censor,
F5). Rule 3 is correct but inert: it protects a 1 s constant. Rule 4 is
rejected because its deciding number does not exist: no per-seat SEEN
instants are in the clone for round 49 (tier B endpoints only).

First executable step (rule 1, as its own builder row, no code in this study
row): at each round filing, post a per-round pace note carrying filed
batch spread, per-seat SEEN instants from the hub export (not the window),
landed spread and x/5 areas landed with the censor clock. Reproduction
check: the note for rounds 47-48 must regenerate this file's table rows
(filed 2026-12-14T04:09:10-12Z / 05:23:01-02Z, landed spreads 23.1 / 30.5 min)
from `git log --all` SL-PLAN commits alone; round 49's row must read
"1/5 landed at 2026-12-14T07:07:28Z" until the clone shows the other areas.

## Limits / unscanned scope

- **Hub data limitation (load-bearing).** No board export, event log, JSONL
  or database is in this clone (measured 2026-12-14), so round-49 SEEN times
  rest on the brief's tier-B window (git1-9, 2026-12-14 06:22-06:38Z) for
  row `t_2612140657174c5c31`. Per-seat SEEN instants, the git1-9 seat-to-area
  mapping, and any median SEEN gap for round 49 are unscanned — stated,
  never imputed.
- **Round 49 is right-censored.** Only 1 of 5 expected areas (E F, git8) has
  a landed commit in the clone at censor clock 2026-12-14T07:07:28Z. Its
  landed spread and pooled filed->landed median are unobserved (bounds in
  Results); its other filed times are a derived prediction from the
  37-round batch pattern, not measurements.
- Round 38 is incomplete in the clone (4 of 5 areas; G H absent) and is
  excluded from every complete-round band; rounds 3-10 (8-row era) are
  excluded by the 20-row row-set definition. Both exclusions are scope, not
  findings about those rounds.
- Filing instants are row-id decodes (convention validated 2026-12-10,
  `tests/test_fill23_claim_to_land_1210.py:147-148`), and landed instants
  are committer timestamps — proxies for the board's `created_at` and
  LANDED note times, which are not exported in-tree. A decode-convention
  change would move every tier-D number here.
- Band 47-48 has n=2 rounds; its quantiles are interpolations over two
  points and are reported for continuity with the recent band, not as a
  distribution. The 44-48 band (n=5 rounds, 25 rows) is the thinnest band
  that carries a deciding number (landed-spread Q3 30.5 min).
- Unscanned: rounds >= 50, any SL-PLAN commit landed after the censor clock,
  claim/SEEN instants for rounds < 49 (not quoted in-tree for planner rows),
  and Feed commits' brief contents (Feed subjects count briefs filed
  generally, not SL-PLAN rows specifically; used only as window context).

## Sources

Reference date: the Study date above (2026-12-14). Tool sources <= 60 days,
method sources <= 2 years, per `tools/study_freshness_check.py:30,73-77`
(read 2026-12-14). Tier B = brief-relayed hub clock; tier M = git commit
timestamp in this clone; tier D = row-id decode / stdlib arithmetic.

- tool: SL-PLAN commit timestamps, seats, row ids and Feed subjects for
  rounds 11-49 and the 2026-12-14 window — `git log --all` at HEAD
  `0b83f09` (2026-12-14T07:07:28Z), measured 2026-12-14 (tier M).
- tool: round-49 SEEN window, git1-9 seen 2026-12-14 06:22-06:38Z, and this
  row's identity — brief for row `t_2612140657174c5c31` (2026-12-14, tier B).
- tool: row-id filing decode (first 12 digits `YYMMDDHHMMSS` UTC, validated
  2026-12-10) — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-10).
- method: three-clock split and pooling trap, censoring discipline for
  complete-only medians — `studies/filing-claim-latency-1210.md:133-148`
  (2026-12-11).
- method: quantile table form with linear interpolation and censored bound
  kept beside the median — `studies/git16-mirror-lag-quantiles-1214.md:91-110`
  (2026-12-14).
- method: dated-source freshness classes (tool 60 days, method 2 years) —
  `tools/study_freshness_check.py:30,73-77` (2026-12-14).

Polling/queueing mean-wait arithmetic is proven math, flagged here and
excluded from the count above. Dated lines in this file (brief CHECK):
counted by the checker run (see CHECK section); >= 5 required.

## FILES

studies/git36-round49-filing-pace-1214.md (new, this file only)

## CHECK

- Brief CHECK: `test -f studies/git36-round49-filing-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-round49-filing-pace-1214.md) -ge 5`
- Freshness: `python3 tools/study_freshness_check.py studies/git36-round49-filing-pace-1214.md`
- Scope: `git status --porcelain` shows only the carrier test file
  `tests/test_git36_round49_filing_pace_1214.py` added (plus the pre-existing
  unstaged harness `opencode.json` edit, Scope note above); the lead applies
  STUDY_TEXT from that carrier to this path
- Suite: `python3 -m pytest -q`
'''
# --- END studies/git36-round49-filing-pace-1214.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("23.1", "60.2 min", "19.9 min", "34.8 min", "1386",
                  "0b83f09", "t_261214063757f83bb1", "WINNER"):
        assert token in STUDY_TEXT, token


def test_results_and_limits_present():
    assert "## Results table" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "right-censored" in STUDY_TEXT


def test_files_of_shapes_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\n- studies/git36-round49-filing-pace-1214.md\n"
    assert files_of(plain) == ["studies/git36-round49-filing-pace-1214.md"]
    alloc = ("## Allocation (seat: slug - question facet; file "
             "studies/<seat>-<slug>-1214.md)\n"
             "- git36 round49-filing-pace: engine round-49 filing pace\n")
    assert files_of(alloc) == []


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT
