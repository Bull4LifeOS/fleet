"""READY-PATCH carrier for the wave-18 non-fill remainder study (git30, fill27).

STUDY (written before the first content edit this round, per FIRST-GO):
- ASKS: fill27 git30 allocation: wave-18 non-fill remainder - the 9 beyond
  fill47 (SL-X/SL-PLAN/SL-A/C/F + fill12/fill7) land times + SEEN durations
  from notes; ranked composition rules. Deliverable
  studies/wave18-nonfill-rest-1210.md, evidence table (row ids +
  timestamps), >=5 dated sources, ranked conclusion first = do first.
- BEST: reuse the landed carrier form for this seat's wave-18 composition
  study (tests/test_wave18_nonfill_composition_1210.py, commit 02aa311)
  and the drain-18 git-block identification (tests/test_drain18_order_1210.py):
  measure the 18 landing commits' subjects/times in this clone, tabulate
  hub LANDED + SEEN agent-seconds per seat from the brief-supplied notes,
  keep the three clocks separate, mark unknowns unknown.
- DATA: measured 2026-12-12 in this clone: git show subjects/committer
  times for all 18 evid commits; brief-supplied hub LANDED for 12/18 and
  SEEN durations for 5/18 (git20 SEEN-note clock separate); stand-down
  `git log --all` on the slug empty. No board DB in clone (0 hits re-checked
  by predecessor carriers). Freeze: wave 2026-12-11T05:27:27Z-05:28:19Z,
  checker END 2026-12-11T05:30:33Z.
- PLAN: (1) stand-down check; (2) carrier tests vs empty STUDY_TEXT, watch
  red; (3) embed study; (4) temp-apply READY-PATCH, run brief CHECK +
  freshness on real path, confirm xfail pin XPASSes, remove temp file;
  (5) checker sub-agent full suite; (6) restore opencode.json, remove
  GATES.md, commit carrier only.
- DONE-10/10: carrier diff only; dated lines >=5 on temp-applied file;
  >=5 dated Sources in threshold; evidence tables with row ids +
  timestamps and freeze times; remainder-9 arithmetic recomputed; ranked
  rules with do-first named; full suite green, pass count on RESULT line.

DECIDED (delivery form, before any FIX): the brief's FILES section is
prose ("One file per seat as allocated above.") and its allocation line
is seat-prefixed ("- git30 -> studies/..."), so files_of can never return
the study path (measured below, superleader/files_disjoint.py). The two
landed precedents for this exact ground on this seat/wave - the wave-18
composition carrier (02aa311) and the 04:24 composition carrier
(d4de2fa) - change only a tests/ carrier embedding the study verbatim as
a READY-PATCH for the lead. This branch does the same; no finding,
number or ranking is changed by the form.

RESULTS: red first on empty STUDY_TEXT (7 failed, 1 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=31; freshness exit 0 (dated=9, oldest=2026-12-11,
reference=2026-12-12); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "wave18-nonfill-rest-1210.md")
PATCH = ("READY-PATCH pending: studies/wave18-nonfill-rest-1210.md "
         "embedded below, not yet landed (carrier delivery form)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/wave18-nonfill-rest-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Wave-18 non-fill remainder: the 9 beyond fill47 — land times and SEEN durations per seat

Slug: `wave18-nonfill-rest-1210` · Date: 2026-12-12 · Seat: git30 · Row: t_2612120045381a6e6a

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source
(`tools/study_freshness_check.py`).

Scope note (delivery form, DECIDED before any FIX): this brief's FILES section
is prose ("One file per seat as allocated above.") and its allocation line is
seat-prefixed (`- git30 -> studies/wave18-nonfill-rest-1210.md`), so the
lander's parser returns `["One"]` / `["git30"]`, never the study path —
measured live this round with `files_of` and pinned in the carrier tests
(`superleader/files_disjoint.py` first-token rule). The landed precedent for
this seat on this wave (commit `02aa311`, 2026-12-11) and for the 04:24 wave
(commit `d4de2fa`, 2026-12-11) is a tests/ carrier embedding the study verbatim
as this READY-PATCH; the lead writes it to the studies path above. This branch
changes only `tests/test_wave18_nonfill_rest_1210.py`; the harness
`opencode.json` edit is restored, never committed. Stand-down checked first:
`git log --all -- studies/wave18-nonfill-rest-1210.md` is empty (2026-12-12);
if the same file lands first from another row, this row writes nothing
further and says so.

## STUDY note (5 parts, FIRST-GO)

- ASKS: Wave-18 (18 lands, 2026-12-11T05:27:27Z–05:28:19Z) ran 9 of 18 beyond
  fill47 per the brief aggregate (SL-X/SL-PLAN/SL-A/C/F + fill12/fill7). For
  that remainder: what are the per-seat land times and SEEN durations from
  the notes, what does the remainder actually consist of seat by seat, and
  what ranked composition rules follow (first = do first)? One file, no code.
- BEST: Extend the two landed same-wave carriers (composition, this seat,
  `02aa311`; drain-18 order, git32) with the one measurement they did not
  make: the landed commits' own subjects and committer times, read in this
  clone with `git show` (2026-12-12). Channel from the subject prefix, cohort
  from the subject tag, brief segment tags kept on their own axis; three
  clocks (git push, hub LANDED, SEEN agent-seconds) never pooled; unknowns
  stated, never estimated. Gap owned here: the composition study left the
  9-of-18 aggregate brief-asserted and unmapped seat by seat; no prior study
  tabulates the remainder seats' SEEN coverage or tests the aggregate
  against commit subjects.
- DATA: (a) Measured in this clone 2026-12-12: subjects, committer times and
  row ids of all 18 wave-18 landing commits (evid hashes in E1), the
  stand-down slug check, and the `files_of` parser shapes. (b) Brief-supplied
  (labelled B wherever used): hub LANDED times for 12 of 18 seats, SEEN
  agent-seconds for 5 of 18 (git46 274s, git9 296s, git1 408s, git31 626s,
  git33 628s), git20's SEEN-note clock 2026-12-11T05:01:12Z, READY times for
  git2/git43, the 9-of-18 aggregate and its sub-mix, freeze 2026-12-11T05:30:33Z
  (38 landed). No board DB in this clone (predecessor carriers re-measured
  0 hits for wave-18 clocks, 2026-12-11), so every hub/SEEN figure below is
  brief-supplied arithmetic on labelled inputs, recomputed with `python3`
  this run. `tools/test_study_door.py` (FIRST-GO's named check) is absent in
  this clone; this embedded note is the house substitute, per the landed
  carriers.
- PLAN: (1) stand-down slug check; (2) rebuild the 18-seat roster from git
  subjects/times (drain-18 identification: count + seat set + proximity);
  (3) join hub LANDED and SEEN durations per seat, keep clocks separate;
  (4) test the brief's 9-of-18 aggregate and its SL-X/SL-PLAN/SL-A/C/F
  sub-mix against the measured subject channels, and tabulate the candidate
  remainder partition seat by seat with per-seat coverage counts; (5) rank
  composition rules. DONE-10/10 decides.
- DONE-10/10: carrier diff is this test file only; temp-applied READY-PATCH
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 (count recorded in
  the carrier RESULTS line); ≥5 dated Sources in threshold
  (`python3 tools/study_freshness_check.py` exit 0 on the temp-applied file);
  evidence tables carry row ids + timestamps with freeze times stated;
  remainder arithmetic recomputed; ranked rules with rule 1 = do first;
  full suite `python3 -m pytest -q` green with its pass count on the RESULT
  line; one xfail(strict=True) pin (XPASS = patch landed).

## Question

Wave-18 landed 18 rows in 52 seconds, and the brief asserts half of them rode
beyond the fill47 cohort: SL-X ×3, SL-PLAN, SL-A/C/F, fill12/fill7 and
others. Which nine seats are those, at what times did the remainder land,
how long were their SEEN legs, and what should the leader publish so the
next wave's remainder is recomputable instead of asserted?

## Prior work read

- **Wave-18 non-fill composition** (this seat, fill17 round 2, commit
  `02aa311`, 2026-12-11; `tests/test_wave18_nonfill_composition_1210.py`):
  timed roster of 13, READY ages n=2, and the 9-of-18 aggregate reported as
  brief-asserted under two readings (cohort R1 / ledger R2), seat mapping
  for SL-X/SL-PLAN/SL-C/SL-F unpublished. Boundary: it never read the
  landing commits' subjects; this study's E3 is the new measurement.
- **Drain-18 order** (git32, 2026-12-11; `tests/test_drain18_order_1210.py`):
  the 18-commit git block identified with the hub wave by count + seat set +
  proximity; git→hub lags on the 12 stated rows fall monotonically 317s→189s.
  Reused here for the roster and lags; order statistics not duplicated.
- **Wave-18 feeder rows** (git1, 2026-12-11;
  `tests/test_wave18_feeder_rows_1210.py`): the SL-A + git2/git6/git3/git30
  sibling subset lands inside the same 52s window; SEEN legs 274–1606s are
  the wide leg. Boundary: feeder subset defined by brief tags, no
  subject-channel census.
- **Fastest SEEN→LANDED** (git9, 2026-12-11;
  `tests/test_fastest_seen_to_land_1210.py`): explicit SEEN agent-seconds
  n=5 (274/296/408/626/628s, median 408s), note-to-land intervals n=3
  (1315/1318/1606s), Spearman −0.90 between SEEN duration and land order.
  Reused for the SEEN-clock separation; coverage per subgroup is new here.
- **Wave-18 proof sample** (git42, 2026-12-11;
  `tests/test_wave18_proof_sample_1210.py`): checker-named six pass
  evidence==LANDED checks at the 2026-12-11T05:30:33Z freeze. Cited for
  the freeze, not re-verified (sibling fill27 rows git19/git42 own that).

## Method

Mixing axes is the failure this study measures, so three axes are kept
apart throughout. **Channel** = subject prefix of the landed commit,
measured with `git show` this run. **Cohort tag** = the bracketed fillN in
the same subject. **Brief segment tag** = the label in the checker/reader
allocations (SL-X, fill12, overlap…). A seat can carry three different
labels on the three axes; any headline count must name its axis.

Three clocks kept separate: git committer time (push), hub LANDED note time
(brief-supplied where stated), SEEN duration (agent-seconds in the SEEN
note; git20's SEEN-note timestamp is a fourth, note-to-land clock). Derived
SEEN clocks (LANDED − agent-seconds) are labelled derived, never note
timestamps. Freeze times: wave window 2026-12-11T05:27:27Z–05:28:19Z;
checker END freeze 2026-12-11T05:30:33Z. All arithmetic recomputed with
`python3` on 2026-12-12 from the inputs printed in the tables.

## Evidence

### E1 — All 18 seats: subjects measured in clone, hub/SEEN brief-supplied

Git committer time and subject are measured (`git show`, 2026-12-11 commit
times shown in UTC). Hub LANDED and SEEN agent-seconds are brief-supplied
(B); `—` means not published for that seat.

| Pos (git) | Seat | Row id | Evid | Git UTC | Subject channel [tag] | Hub LANDED 2026-12-11 (B) | SEEN agent-s (B) |
|---|---|---|---|---|---|---|---|
| 1 | git42 | t_261211024617830869 | `35a7c6c049ea` | 05:22:04Z | SL-GOAL study [fill23] | — | — |
| 2 | git30 | t_261211035246a07b1e | `86ad3417d729` | 05:22:10Z | SL-E [—] | — | — |
| 3 | git45 | t_26121102462067bbfa | `82d9db332b11` | 05:22:16Z | SL-GOAL study [fill23] | 05:27:33Z | — |
| 4 | git22 | t_2612110245541a8597 | `d7269a02f7c2` | 05:22:22Z | SL-GOAL study [fill23] | 05:27:36Z | — |
| 5 | git31 | t_2612110222142f56eb | `c69387c647de` | 05:22:29Z | SL-GOAL study [fill24] | 05:27:38Z | 626s |
| 6 | git33 | t_2612110222166a1850 | `7cddfc8923ef` | 05:23:00Z | SL-GOAL study [fill24] | 05:27:42Z | 628s |
| 7 | git32 | t_2612110246035fc617 | `80ec263e8a87` | 05:23:06Z | SL-GOAL study [fill23] | — | — |
| 8 | git6 | t_261211035309e5cc7e | `96f58023c54d` | 05:23:18Z | SL-PLAN round 18 | — | — |
| 9 | git3 | t_261211024547bd6711 | `5079630224ba` | 05:23:46Z | SL-GOAL study [fill23] | — | — |
| 10 | git2 | t_2612110245452c6780 | `15dabf307f82` | 05:23:51Z | SL-GOAL study [fill23] | 05:27:52Z | — |
| 11 | git1 | t_26121103524335eef9 | `c3b24d4e65de` | 05:24:15Z | SL-A CHECK | 05:27:55Z | 408s |
| 12 | git20 | t_261211043036b78c08 | `b611e8fd7d1d` | 05:24:30Z | SL-GOAL study [fill12] | 05:27:58Z | — (note clock, E2) |
| 13 | git16 | t_261211044944703753 | `3656c7f03914` | 05:24:35Z | SL-GOAL study [fill7] | 05:28:01Z | — |
| 14 | git8 | t_261211044939d9018b | `544c901c76fc` | 05:24:39Z | SL-GOAL study [fill7] | 05:28:04Z | — |
| 15 | git9 | t_2612110449412f3649 | `2112788faa06` | 05:24:52Z | SL-GOAL study [fill7] | 05:28:08Z | 296s |
| 16 | git43 | t_261211022222e57a69 | `2d5da756a510` | 05:25:00Z | SL-GOAL study [fill24] | 05:28:13Z | — |
| 17 | git44 | t_261211043047ea501a | `03972a1c5f92` | 05:25:05Z | SL-GOAL study [fill12] | — | — |
| 18 | git46 | t_261211043049eaec7d | `aaacd3c21385` | 05:25:10Z | SL-GOAL study [fill12] | 05:28:19Z | 274s |

Channel census over the 18 subjects (measured): SL-GOAL ×15, SL-A ×1
(git1), SL-E ×1 (git30), SL-PLAN ×1 (git6). Cohort tags: fill23 ×6 (incl.
git45, the overlap row counted once), fill24 ×3, fill12 ×3, fill7 ×3,
untagged SL rows ×3. 15 + 1 + 1 + 1 = 18.

### E2 — The remainder-9 candidate partition, per-seat times and SEEN coverage

The brief asserts 9 of 18 beyond fill47 (50.0%). One partition of the
measured subjects fits that count exactly — fill12 ×3 + fill7 ×3 +
non-SL-GOAL-channel ×3 (git30 SL-E, git6 SL-PLAN, git1 SL-A) = 9, leaving
fill23 ×6 + fill24 ×3 = 9 on the other side. This is a **derived candidate**
(labelled as such, not brief-stated seat by seat); what is measured is that
it is the only subject-based partition of these 18 that sums to the brief's
9 with whole cohort/tag groups. Per-seat remainder clocks:

| Seat | Group | Row id | Git UTC | Hub LANDED (B) | Offset from 05:27:27Z | Git→hub lag | SEEN agent-s (B) |
|---|---|---|---|---|---|---|---|
| git30 | SL-E channel | t_261211035246a07b1e | 05:22:10Z | — bounded in window | (0s, 52s) | — | — |
| git6 | SL-PLAN channel | t_261211035309e5cc7e | 05:23:18Z | — bounded in window | (0s, 52s) | — | — |
| git1 | SL-A channel | t_26121103524335eef9 | 05:24:15Z | 05:27:55Z | +28s | 220s | 408s |
| git20 | fill12 | t_261211043036b78c08 | 05:24:30Z | 05:27:58Z | +31s | 208s | — |
| git16 | fill7 | t_261211044944703753 | 05:24:35Z | 05:28:01Z | +34s | 206s | — |
| git8 | fill7 | t_261211044939d9018b | 05:24:39Z | 05:28:04Z | +37s | 205s | — |
| git9 | fill7 | t_2612110449412f3649 | 05:24:52Z | 05:28:08Z | +41s | 196s | 296s |
| git44 | fill12 | t_261211043047ea501a | 05:25:05Z | — bounded in window | (0s, 52s) | — | — |
| git46 | fill12 | t_261211043049eaec7d | 05:25:10Z | 05:28:19Z | +52s | 189s | 274s |

Coverage of the remainder-9: hub LANDED stated 6/9, git committer time
9/9, explicit SEEN agent-seconds 3/9 (git1 408s, git9 296s, git46 274s;
median 296s, mean 326.0s, n=3 — quoted with its n or not at all). The
remainder's timed lands sit at offsets +28s, +31s, +34s, +37s, +41s, +52s:
the whole back half of the wave window, interleaved with fill-side lands at
2–6s gaps in the timed roster. Git→hub lags of the six timed remainder
seats fall monotonically 220s, 208s, 206s, 205s, 196s, 189s — the same
sweep signature drain-18 measured over all 12 stated rows (317s→189s); the
remainder occupies the late, fast end of it. Two remainder clocks must not
be pooled into the SEEN column: git20 carries a SEEN-note timestamp
2026-12-11T05:01:12Z, giving a note-to-land interval of 1606s (a different
clock from agent-seconds, cf. fastest-SEEN study), and the three untimed
remainder seats (git30, git6, git44) have hub LANDED bounded by the window
(2026-12-11T05:27:27Z–05:28:19Z) but never assigned an instant. Derived
SEEN clocks for the three explicit remainder legs: git1 05:21:07Z
(408s before 05:27:55Z), git9 05:23:12Z (296s), git46 05:23:45Z (274s) —
derived, labelled, not note timestamps.

### E3 — The brief sub-mix tested against subjects: two phantom channels

Brief-asserted sub-mix of the beyond-fill47 half: SL-X ×3, SL-PLAN ×1,
SL-A/C/F, fill12/fill7. Against the measured subjects (E1): **SL-PLAN ×1
matches channel-for-channel (git6). SL-X, SL-C and SL-F occur 0 times as
subject channels in wave-18.** The standing example is git2: its allocation
calls its land an "SL-X LANDED" (brief segment tag), while its commit
subject is `SL-GOAL study second drain wave queue order [fill23]` — channel
SL-GOAL, cohort fill23, which under the E2 candidate partition sits on the
fill47 side, not in the remainder at all. Conversely git30's subject is
`SL-E …` (channel SL-E), a channel the brief's shorthand "SL-A/C/F" never
names. So the brief sub-mix is a checker segment-tag tally, not a channel
tally, and adding its SL-X ×3 to measured channel counts double-counts
git2/git3-class rows on two axes at once. The composition study's R1/R2
ambiguity (cohort reading vs ledger reading of "beyond fill47") is exactly
this axis collision surfacing in print; E2 shows the cohort reading is
arithmetically satisfiable from subjects, but the brief never states the
reading, so the candidate is reported as derived and the choice left to the
leader (rule 1/2 below).

### E4 — READY ages of the remainder: still n=0 publishable, stated plainly

No remainder-9 seat publishes both a READY timestamp and its hub LANDED
time in the supplied notes, so the remainder's READY-age distribution is
unknown (0/9 computable) — worse coverage than the wave as a whole (2/18:
git43 553s, git2 1149s, both on the fill side under E2). SEEN agent-seconds
(3/9, E2) answer the work-leg question and must not be averaged into a
READY-age claim for the remainder, per the composition study's rule 4 and
the fastest-SEEN study's clock separation.

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill27, git30): remainder allocation, 9-of-18 aggregate, freeze context | 2026-12-12 | row `t_2612120045381a6e6a` brief (hub) | Question, aggregate, E3 labels |
| S2 | Wave-18 non-fill composition carrier (git30, fill17) | 2026-12-11 | `tests/test_wave18_nonfill_composition_1210.py` (commit `02aa311`) | Timed roster, R1/R2 readings, READY ages (E3/E4) |
| S3 | Drain-18 order carrier (git32) | 2026-12-11 | `tests/test_drain18_order_1210.py` | Git-block identification, git→hub lags (E1/E2) |
| S4 | Wave-18 feeder rows carrier (git1) | 2026-12-11 | `tests/test_wave18_feeder_rows_1210.py` | Feeder subset, wide-leg finding (E2) |
| S5 | Fastest SEEN→LANDED carrier (git9) | 2026-12-11 | `tests/test_fastest_seen_to_land_1210.py` | SEEN n=5 stats, clock separation (E2/E4) |
| S6 | Wave-18 landing commits, subjects + committer times measured with `git show` | 2026-12-11 | evid hashes in E1 (e.g. `86ad3417d729`, `96f58023c54d`) | Channel census, candidate partition (E1–E3) |

Six dated sources, all 2026-12-11/2026-12-12, inside the 60-day tool class
at the 2026-12-12 study date. Hub LANDED times, SEEN durations and the
9-of-18 aggregate are brief-supplied (B) in the tables, not in-tree
sources; git subjects/times in E1 are measured in this clone.

## Findings: ranked composition rules for the remainder (first = do first)

1. **Publish at freeze the channel × cohort cross-tab, keyed by row id**
   (seat, row id, subject channel, cohort tag, brief segment tag, READY
   time, hub LANDED time, evid), and name the axis of every headline count.
   Wave-18's remainder was reconstructable only after the fact and only
   because the git block survived; its brief sub-mix names SL-X/SL-C/SL-F
   channels that occur 0 times in subjects (E3) while omitting the measured
   SL-E channel. A cross-tab at freeze makes the next remainder a lookup,
   not a reconstruction. **Do this first.**
2. **Never add counts across axes.** Segment-tag tallies (git2 "SL-X"),
   subject channels (git2 SL-GOAL [fill23]) and cohort tags are three
   different partitions of the same 18 rows; the E2 candidate partition
   (fill12/fill7/SL-channel = 9) is valid only because it stays on measured
   axes. State "9 of 18 (cohort reading)" or "9 of 18 (ledger reading)" —
   the composition study's R1/R2 — never an unlabelled 9.
3. **Report subgroup coverage before subgroup statistics.** Remainder-9:
   hub LANDED 6/9, git time 9/9, explicit SEEN 3/9, READY ages 0/9 (E2/E4).
   Quote "SEEN median 296s, n=3 of 9" or quote nothing; a remainder median
   over 3 published legs presented as a 9-seat property is the wave-level
   n=2 READY-age trap (composition E4) one level down.
4. **Keep the four clocks in separate columns** — git push, hub LANDED,
   SEEN agent-seconds, SEEN-note→land (git20: 1606s). Derived clocks
   (LANDED − agent-seconds) labelled derived. The remainder's late-window
   position (+28s…+52s) and short git→hub lags (189–220s) are sweep
   artefacts (drain-18), not remainder speed; pooling clocks manufactures
   both illusions.
5. **Dedup overlap rows by row id, once, in every axis.** git45's row sits
   in both fill23 and fill24 sets (its subject says [fill23]); E1/E2 count
   it once. Cohort sums keyed on (seat, cohort) pairs inflate two totals
   from one land.
6. **Compose the remainder READY-deep before the sweep, or hold it out.**
   The remainder landed at the wave's fast end (lags 189–220s, offsets
   +28s…+52s) because all nine pushes preceded the pass by ≥189s; nothing
   in the remainder's clocks shows a cohort penalty. Depth, not mix, is the
   lever the evidence supports (composition rule 5, inherited).

**Winner: rule 1 first** — it is the only step that makes rules 2–5
checkable next wave from the freeze note alone, and it costs one table at
freeze time instead of one reconstruction per seat afterwards.

Honest negatives: the E2 partition is a derived candidate consistent with
the brief's 9-of-18, not a brief-stated seat mapping; which reading of
"beyond fill47" the checker used remains unstated in the supplied notes.
SL-C/SL-F seat mapping: not found anywhere in clone or briefs supplied.
Hub LANDED instants for git30/git6/git44 (and git42/git32/git3 on the fill
side) are bounded by the window, never assigned. SEEN agent-seconds for
6 of the remainder-9 seats are unpublished; no remainder READY age is
computable (0/9). Causality (remainder-ness causing late offsets or short
lags) is not claimed — sweep position explains both (rule 4).

## First builder step

None in code. Leader action (rule 1): attach the channel × cohort × tag
cross-tab with READY/LANDED times to the next wave-freeze note, keyed by
row id; the check is that a reader seat can recompute the remainder count
and its SEEN coverage (the E2 table) from that freeze note alone.

## Check

- Brief CHECK (on the temp-applied READY-PATCH, then removed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-nonfill-rest-1210.md`
  (must be >=5; output recorded in the carrier test's RESULTS line).
- Freshness (temp-applied):
  `python3 tools/study_freshness_check.py studies/wave18-nonfill-rest-1210.md`
  (must exit 0, no STALE line).
- Carrier tests: `python3 -m pytest tests/test_wave18_nonfill_rest_1210.py -q`
  (red on empty text first, green embedded; one xfail-strict pin).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only the carrier changed: `git status --short` shows only
  `tests/test_wave18_nonfill_rest_1210.py` added (harness `opencode.json`
  edit restored before commit, not committed; local GATES.md removed).

## FILES

studies/wave18-nonfill-rest-1210.md (new)
'''
# --- END studies/wave18-nonfill-rest-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_sources():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    for marker in ("| S1 |", "| S2 |", "| S3 |", "| S4 |", "| S5 |", "| S6 |"):
        assert marker in section, marker


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_rows_and_timestamps():
    for needle in ("t_2612120045381a6e6a", "t_261211035246a07b1e",
                   "t_261211035309e5cc7e", "t_26121103524335eef9",
                   "t_261211043036b78c08", "t_261211044944703753",
                   "t_261211044939d9018b", "t_2612110449412f3649",
                   "t_261211043047ea501a", "t_261211043049eaec7d",
                   "86ad3417d729", "96f58023c54d", "c3b24d4e65de",
                   "b611e8fd7d1d", "3656c7f03914", "544c901c76fc",
                   "2112788faa06", "03972a1c5f92", "aaacd3c21385",
                   "05:27:27Z", "05:28:19Z", "05:30:33Z", "05:01:12Z",
                   "9 of 18", "3/9", "6/9"):
        assert needle in STUDY_TEXT, needle


def test_remainder_arithmetic_recomputed():
    day = "2026-12-11T"
    # remainder-9 candidate (commit-subject partition): timed-6 hub offsets
    timed = ["05:27:55", "05:27:58", "05:28:01", "05:28:04", "05:28:08", "05:28:19"]
    offsets = [_delta(day + "05:27:27Z", day + t + "Z") for t in timed]
    assert offsets == [28, 31, 34, 37, 41, 52]
    # git->hub lags of the timed remainder seats (git times measured in clone)
    git_times = ["05:24:15", "05:24:30", "05:24:35", "05:24:39", "05:24:52", "05:25:10"]
    lags = [_delta(day + g + "Z", day + t + "Z") for g, t in zip(git_times, timed)]
    assert lags == [220, 208, 206, 205, 196, 189]
    # explicit SEEN agent-seconds in remainder: git1/git9/git46 only
    seen = [408, 296, 274]
    assert statistics.median(seen) == 296
    assert round(sum(seen) / len(seen), 1) == 326.0
    # git20 separate clock: SEEN note -> LANDED
    assert _delta(day + "05:01:12Z", day + "05:27:58Z") == 1606
    # derived SEEN clocks (LANDED - agent-s), labelled derived in study
    assert _delta(day + "05:21:07Z", day + "05:27:55Z") == 408
    assert _delta(day + "05:23:12Z", day + "05:28:08Z") == 296
    assert _delta(day + "05:23:45Z", day + "05:28:19Z") == 274
    # candidate partition counts: fill12 x3 + fill7 x3 + SL-channel x3 = 9;
    # channel census over all 18 subjects: SL-GOAL 15, SL-A/SL-E/SL-PLAN 1 ea
    assert 3 + 3 + 3 == 9 and 15 + 1 + 1 + 1 == 18
    for value in ("+28s", "+31s", "+52s", "220s", "189s", "296s", "326.0s",
                  "1606s", "3/9", "6/9", "9/9"):
        assert value in STUDY_TEXT, value


def test_ranked_rules_do_first_named():
    assert "first = do first" in STUDY_TEXT
    assert "1. **Publish at freeze" in STUDY_TEXT
    assert "**Winner" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git30 -> studies/wave18-nonfill-rest-1210.md\n") == ["git30"]
    assert files_of("## FILES\nstudies/wave18-nonfill-rest-1210.md (new)\n") == [
        "studies/wave18-nonfill-rest-1210.md"]
    assert files_of(STUDY_TEXT) == ["studies/wave18-nonfill-rest-1210.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
