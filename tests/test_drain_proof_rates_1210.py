"""Tests for the drain proof rates by wave study (row t_261211043047ea501a, git44).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: proof rates by wave by cycle63 — checker-verified samples per wave
  and drain subset (02:16 wave 17/25, drains named subsets), what pass rate
  each sample actually supports, unverified-residue risk, ranked sampling
  allocation — answering the burst_lander round-1 FIX on this row.
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  ``02e7fb8`` (281 lines, Rank 1 winner, total 23) is carried verbatim apart
  from the Scope-note patch, the stated generic-proof definition
  (``\\d{3,} passed``), the stated five-wave frame selection, and two
  re-verified corrections (Finding 3 percentage/overlap wording; see the
  Scope note). Delivered per the landed test-only precedent
  (``tests/test_wave_verification_sampling_1210.py``,
  ``tests/test_evidence_wave_speed_1210.py``).
- DATA: baseline on this base (HEAD ``a7b087c``) ``python3 -m pytest -q``
  -> 4344 passed, 4 skipped, 223 xfailed (76.14s, measured before edits).
  Measured root cause of the round-1 FIX (2026-12-11, this clone):
  ``files_of`` on this brief's seat-prefixed allocation snippet returns
  ``['git7', 'git44', 'git47']`` and on its "One file per seat" FILES shape
  returns ``['One']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``; no-FILES-head claims ``[]``
  at ``:284-286``), never the path. Round-1 clone census re-verified
  2026-12-11 on HEAD ``a7b087c`` with the definition stated in the study:
  per-wave ``CHECK exit=0`` / generic / ``STUDY note`` / ``## Sources``
  counts match the round-1 table exactly (14/88 pooled row-specific).
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps + snapshot times, >=5
  in-threshold dated sources, ranked recipe winner, first step file +
  check, five-part STUDY note, no leak literal, recomputed arithmetic,
  measured files_of root cause); one ``xfail(strict=True)`` test pins the
  landed file; temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted, not committed); embedded study brief CHECK
  grep >=5 when temp-applied; recipe >=3 scored options with winner
  Rank 1 (23); first step names ``tests/test_wave_sampling_tally.py`` +
  its check; full suite green; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/drain-proof-rates-1210.md [burst_lander round 1]"): the round-1
branch (``02e7fb8``) changed only that study file and drew this FIX
anyway, because the brief's ``## FILES`` entries are seat-prefixed
(``- git44 -> studies/...``) and ``files_disjoint.files_of`` keeps only
the first token — measured 2026-12-11 it claims ``['git7', 'git44',
'git47']`` on a three-seat snippet of this brief's shape and ``['One']``
on its "One file per seat" shape, never the path. No repo diff can add a
board-side FILES section. Per the landed precedent
(``tests/test_wave_verification_sampling_1210.py``,
``tests/test_evidence_wave_speed_1210.py``) this branch therefore changes
ONLY ``tests/test_drain_proof_rates_1210.py``, which carries this text
embedded verbatim as the READY-PATCH the lead writes to the path above.
The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain-proof-rates-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS: baseline 4344 passed, 4 skipped, 223 xfailed; red first on the
placeholder text (10 failed, 2 passed, 1 xfailed pin), green after the
round-1 text plus Scope-note patch (12 passed, 1 xfailed pin).
Temp-applied READY-PATCH (``STUDY_TEXT`` written to
``studies/drain-proof-rates-1210.md``): exact brief CHECK -> grep=37;
freshness check exit 0 (dated=28, oldest=2024-12-11,
reference=2026-12-11); landed test -> XPASS(strict) FAILED (the
patch-landed signal), anchors still pass (12 passed); temp ``studies/``
file then removed, restoring the test-only branch. Full-suite numbers
are in the commit message (checker-run).
"""

import math
import os
import re
from math import comb

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "drain-proof-rates-1210.md")
PATCH = ("READY-PATCH pending: studies/drain-proof-rates-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/drain-proof-rates-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Drain proof rates by wave: what 17/25 checked proves across five waves, and where the checks go next

Slug: `drain-proof-rates-1210` · Date: 2026-12-11 · Seat: git44 · Row: t_261211043047ea501a

FILES: studies/drain-proof-rates-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One question: by cycle63, which waves have a checker-verified
  sample, what pass rate (if any) each sample actually supports, what the
  unverified residue of each wave risks, and how the next checker hours
  should be allocated wave by wave? Deliverable: this one file (evidence
  table with row ids + timestamps, >=5 dated sources in class, ranked
  recipe, first = do first). Extends the git37 fill23 sampling study with
  drain data; nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor is git37's fill23
  sampling study, landed as `54ea73c` 2026-12-11T03:44:28Z and carried in
  `tests/test_wave_verification_sampling_1210.py:93-383` (17/25 at cycle58,
  Wilson/hypergeometric tables, ranked Rule 1 census-cheap). Its gaps are
  exactly this row's: it sized one wave (N=25), assumed the frame was the
  wave, and had no drain data. This study reuses its arithmetic, adds the
  clone census of all five waves to HEAD, and adds the two drain frames
  the predecessor never sized (a named 15-of-25 subset, and a 12-row wave).
  The drain clocks come from the landed cadence study
  (`tests/test_lander_drain_cadence_1210.py:181-223`, commit `2c58c5d`,
  2026-12-11).
- **DATA:** Two provenances, kept separate. (a) Brief/hub-supplied,
  snapshot cycle63 freeze 2026-12-11T04:12:41Z and cycle58 scans
  2026-12-11 ~02:38Z: the 02:16 wave verified 17/25 (leader 3 + checker
  6+5+3), passes among the 17 not stated; the 04:10:58-04:12:45Z wave of
  12 lands (9 fill + 3 SL-PLAN). No board DB in this clone, so hub checks
  are not re-measurable here. (b) Measured in this clone 2026-12-11
  ~04:55Z on HEAD `a7b087c` (committer 2026-12-11T04:52:47Z): five
  committer-time clusters (gap>180 s), `git show` census of every commit
  (row id, files, carrier), and in-file proof shape at each landed commit
  (literal `CHECK exit=0`, generic `\d{3,} passed`, `STUDY note`,
  `## Sources`, dated-line count). Snapshot times stated wherever a
  number is used; no number invented.
- **PLAN:** (1) table every wave's three numbers separately — checked
  `a/N`, passed `b/a`, unchecked `N-a` — marking unstated hub values as
  unstated; (2) measure the clone census and in-file proof shape per
  wave; (3) extend the predecessor's tables to the drain frames (N=12,
  named 15-of-25 subset); (4) rank the sampling allocation by false-pass
  cost, marginal cost, selection-bias robustness, recomputability, and
  pass-rate support.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-proof-rates-1210.md`
  >= 5 dated-source lines) passes; evidence table carries row ids +
  timestamps and snapshot times; ranked recipe with winner first; `git
  status` on the round-2 branch shows only the READY-PATCH carrier
  `tests/test_drain_proof_rates_1210.py` added by this row (the harness
  `opencode.json` edit is reverted, not committed); after the lead applies
  the patch, the landed diff is exactly this studies file.

## Scope note (round 2, answering the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/drain-proof-rates-1210.md [burst_lander round 1]")

The round-1 branch (commit `02e7fb8`) changed only this file and drew that FIX anyway. Measured live on
this base 2026-12-11 (HEAD `a7b087c`): `superleader.files_disjoint.files_of` on a seat-prefixed allocation snippet
of this brief's shape (`- git7 -> studies/...`, `- git44 -> studies/drain-proof-rates-1210.md`,
`- git47 -> studies/...` under a `## FILES` heading) returns `['git7', 'git44', 'git47']` —
`_clean_entry` keeps only the first token of each entry (`superleader/files_disjoint.py:103-107`) —
never the path; the brief's "One file per seat as allocated above" shape returns `['One']`; a brief with
parts but no FILES heading claims `[]` (`superleader/files_disjoint.py:284-286`); the same path as a plain
entry under `## FILES` returns `['studies/drain-proof-rates-1210.md']`. No repo diff can add
a board-side FILES section, so per the landed precedent (`tests/test_wave_verification_sampling_1210.py`,
`tests/test_evidence_wave_speed_1210.py`) this round changes ONLY
`tests/test_drain_proof_rates_1210.py`, which carries this text
embedded verbatim as the READY-PATCH the lead writes to the path above.
A standalone `## FILES` section is therefore also carried at the end of
this file. The harness `opencode.json` edit is reverted, not committed.

Round-2 re-verification corrections (recomputed 2026-12-11 on HEAD `a7b087c`, stdlib only;
round-1 text otherwise verbatim): the generic-proof column is now defined explicitly as a regex
`\d{3,} passed` (a full-suite-scale count line) — under that definition every round-1 census
count reproduces exactly (per-wave `CHECK exit=0` 4/4/5/1/0, generic 14/8/14/5/2, pooled
43/88 generic and 14/88 row-specific); Finding 3's percentage is corrected to 49% and its
overlap claim dropped (43/88 carry the generic line and 74/88 lack the literal, overlap not
claimed); the five-wave frame selection is stated in the Evidence table intro. No finding,
ranking or winner changes.


## Question

"Verified 17/25" is one wave's coverage count, reported once. By cycle63
there are five landed waves in this clone's recent history, two drains
with named subsets, and three different things all called "proof":
hub coverage (checked `a/N`), hub passes (`b/a`), and whatever proof
shape the landed file itself carries. Which waves have which numbers,
what does each one prove, what sits in the unverified residue of each
wave, and where should the next checker sample go?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `tests/test_wave_verification_sampling_1210.py:93-383` (git37 fill23, landed `54ea73c` 2026-12-11T03:44:28Z) | 17/25 is coverage not a pass rate; Wilson clean-sample bounds (n=17 -> 0.816) and hypergeometric detection at N=25; ranked Rule 1 = census cheap checks (22/25). | Sized only N=25's wave; assumed the sampling frame was the wave; no drain subset, no per-wave tracking, no in-file proof census. |
| `tests/test_lander_drain_cadence_1210.py:181-223` (landed `2c58c5d` 2026-12-11T04:22:09Z) | The 02:37Z drain-15 is the last 15 of a 25-commit git cluster (02:26:59-02:34:02Z); hub span 90 s vs git span 238 s; endpoint lags +432 s/+284 s; order preserved. | It times the drain; it never asks what a sample drawn from the named drain list proves about the wave the drain was cut from. |
| `studies/evidence-sha-discipline-1210.md:39-40,96-97` (2026-12-11) | Cycle47 checker samples found evidence==LANDED 21/21 in the 2026-12-10T23:49:23-23:51:54Z wave of 21; equality proves *landed*, not *tested*. | Names the only other wave with a stated checked count; never put on the same tracking line as 17/25. |
| `studies/ready-proof-taxonomy-1210.md:25-32` (2026-12-10) | 22 FIXed rows (rounds 1-3): 22/22 generic `NNNN passed`, 1/22 mentions `CHECK exit=0`; landed and FIXed rows carried the same generic shape. | Proof *shape* in notes; not the landed files' own proof shape by wave, which is measurable here. |
| `studies/git34-fill-14-outcome-lessons-1210.md:126-127` (2026-12-11) | One wave (n=22): 4/22 row-specific `CHECK exit=0` in file, 17/22 generic only. | One wave, one snapshot; the by-wave series is the tracking this row adds. |
| `studies/verify-gate-evidence-1210.md:58-61,85` (2026-12-10); `superleader/verify_gate.py` (`3c9a389`, 2026-12-08) | The close bar is independence: author's own CHECK, preview, and CHECK-then-FIX all refused; a qualifying CHECK is another actor's exit 0 on this tree. | Defines what a hub "pass" would have to be; no wave record states `b` against it. |

## Evidence table

Brief/hub rows are labelled B; clone-measured rows are labelled M.
Snapshot B: cycle58 scans 2026-12-11 ~02:38Z and cycle63 freeze
2026-12-11T04:12:41Z (this row's brief). Snapshot M: 2026-12-11 ~04:55Z,
HEAD `a7b087c`. Waves are committer-time clusters (gap >180 s); hub
windows are the brief's LANDED-note windows. The 180 s rule is the
census rule of this study, stated so the cluster counts recompute. Frame = the five hub-named waves (a brief or carrier gives a hub window for W21/W25a/W25b/W12, and W5 is the named post-freeze cluster); other committer clusters in the same span (2026-12-11T00:03:33Z n=5, 2026-12-11T00:11:39Z n=14, 2026-12-11T02:41:37Z n=2, 2026-12-11T03:15:07Z n=4) are out of frame — no hub checked/passed count is named for them in the sources read, which is itself Finding 1's point. The generic-proof column counts a touched file carrying regex `\d{3,} passed`.

| # | Wave (git cluster, UTC) | N | Hub window | Checked `a` (hub) | Passed `b` (hub) | Source |
|---|---|---|---|---|---|---|
| W21 | 2026-12-10T23:44:39-23:47:04Z (145 s) | 21 | 2026-12-10T23:49:23-23:51:54Z (lags +284/+290 s) | 21/21 evidence==LANDED (cycle47 sample) | not stated — landed-check, not a test pass | B: `evidence-sha-discipline-1210.md:39-40,96-97`; M: git cluster, HEAD `a7b087c` |
| W25a | 2026-12-11T02:11:44-02:14:28Z (164 s) | 25 | ~02:16Z, 25 lands/66 s (tail 02:17:44Z conditional) | 17/25 = leader 3 + checker 6+5+3 (cycle58) | **not stated in brief** | B: git37 study B1-B3; M: git cluster |
| W25b | 2026-12-11T02:26:59-02:34:02Z (423 s) | 25 | drain-15 subset 02:37:16-02:38:46Z (90 s; lags +432/+284 s) | not stated for the wave or the drain subset | not stated | B+M: `test_lander_drain_cadence_1210.py:181-223` |
| W12 | 2026-12-11T04:06:17-04:08:37Z (140 s) | 12 | 2026-12-11T04:10:58-04:12:45Z (107 s; lags +281/+248 s) | not stated | not stated | B: this row's brief Intent (9 fill + 3 SL-PLAN); M: git cluster |
| W5 | 2026-12-11T04:21:27-04:22:18Z (51 s) | 5 | not stated (after the 04:12:41Z freeze) | not stated | not stated | M: git cluster, HEAD `a7b087c` |

Clone census per wave (M, measured 2026-12-11 ~04:55Z; carrier = any-file
per commit, so a 2-file commit counts once per touched kind):

| Wave | Row id in subject | Exactly 1 file | Carrier mix | In-file `CHECK exit=0` | In-file generic `NNNN passed` | `STUDY note` | `## Sources` |
|---|---|---|---|---|---|---|---|
| W21 (N=21) | 21/21 | 21/21 | studies 19, tests 1, skills 1 | 4/21 (19%) | 14/21 (67%) | 19/21 | 18/21 |
| W25a (N=25) | 25/25 | 24/25 | studies 22, docs 2, skills 1 | 4/25 (16%) | 8/25 (32%) | 21/25 | 19/25 |
| W25b (N=25) | 25/25 | 25/25 | studies 24, skills 1 | 5/25 (20%) | 14/25 (56%) | 24/25 | 21/25 |
| W12 (N=12) | 12/12 | 11/12 | tests 9, docs 3 | 1/12 (8%) | 5/12 (42%) | 10/12 | 9/12 |
| W5 (N=5) | 5/5 | 5/5 | tests 5 | 0/5 (0%) | 2/5 (40%) | 5/5 | 5/5 |
| Pooled (N=88) | 88/88 | 86/88 | studies 65, tests 15, docs 5, skills 3 | 14/88 (16%) | 43/88 (49%) | 79/88 (90%) | 72/88 (82%) |

Named drain rows, for the join: W25b's hub drain-15 in git order is
git7 `1224c70` (02:30:04Z) through git2 `73c9ce9` (02:34:02Z), the last
15 of the 25-commit cluster (`test_lander_drain_cadence_1210.py:197-213`);
the first 10 (02:26:59-02:29:46Z, git24 `5317a3d` through git2 `0cbf4e2`)
are the same wave's earlier segment, landed before the drain segment
began. W12's evidences named in sibling briefs resolve in clone: git24
`d29ba3a`, git25 `6faaba8` (this brief's allocation list), git27
`d9e2829` — all inside the 04:06:17-04:08:37Z cluster above.

## The arithmetic (recomputed 2026-12-11, stdlib only)

Reused from the predecessor, extended to the drain frames. All rows
assume the labelled scenario; hub pass counts are unstated (B3 above),
so "clean sample" still means *if* the checked rows all passed.

**Wilson 95% lower bound, clean sample of size n** (formula n/(n+1.96²)
at p̂=1; predecessor Table 1 plus the two drain sizes):

| n | 12 (W12 census) | 15 (drain subset) | 17 (W25a checked) | 21 (W21 sample) | 25 (census) |
|---|---:|---:|---:|---:|---:|
| Lower | 0.757 | 0.796 | 0.816 | 0.845 | 0.867 |

**Finite-population miss probability** (hypergeometric, random sample):

| Frame | Singleton-defect escape | n for 95% singleton detection |
|---|---|---|
| N=25, n=17 (W25a as reported) | 0.320 | 24 |
| N=25, n=14 (if leader 3 overlap checker 14) | 0.440 | 24 |
| N=12, n=9 (W12 with 3 unchecked) | 0.250 | 12 |
| N=15 drain subset drawn from W25b's 25 | **1.000 for a defect in the first-10 segment** | 24 of 25 for the wave; 15 of 15 settles only the subset |

The last row is this study's addition. A sample whose frame is the
named drain list is not a sample of the wave: the first-10 segment
(40% of W25b) is outside the frame by construction, so no sample size
inside the drain bounds the wave. The same applies in miniature to any
"named subset" batch (a seat's rows, a checker's first batch): the
frame, not the sample size, decides what is proved.

**Unchecked-residue counts, stated plainly:** W25a 8/25 unchecked as
reported (11/25 if the batches overlap — the unique set is not in the
record). W21 0 unchecked for the *landed* claim (21 sampled), all 21
unverified for a *tested-pass* claim, because evidence==LANDED is not
a CHECK. W25b, W12, W5: hub `a` unstated, so the hub-verified residue
is the whole wave on this record — while the clone cheap-shape residue
for all five waves is now 0 (shape claims census-settled
above: row id 88/88, single-file 86/88).

## Findings

1. **Across five waves, exactly two have a stated checked count, and
   none has a stated pass count.** W21: 21/21 landed-checked, passed
   unstated (`evidence-sha-discipline-1210.md:96-97`). W25a: 17/25
   verified, passed unstated. W25b, W12, W5: neither number is in the
   brief, the landed studies, or the tests that timed them. A
   "pass rate by wave" series therefore does not exist yet — what
   exists is a coverage series with two points and three blanks. Any
   rate quoted for the blank waves would be invented.
2. **The drains change the frame, and the frame beats the sample
   size.** W25b's hub drain names 15 of 25 rows — the last segment,
   in git order, at sweep speed (90 s against the git span of 238 s).
   A checker sample taken from that named list can be perfect and
   still prove nothing about the first 10 rows (02:26:59-02:29:46Z),
   the segment immediately before the drain segment in git order,
   whose hub notes preceded the 02:37:16Z sweep segment
   (`test_lander_drain_cadence_1210.py:187-190,256-258`). Tracking must name the frame
   (wave, drain subset, or batch) or the rate is about an unnamed set.
3. **Cheap-shape proof is now census-settled for all 88 rows;
   test-pass proof is settled for none of them by this record.**
   Row-id join key 88/88 and single-file 86/88 are measured here at
   census cost, closing the squash-join residue the evidence-SHA
   study left open (`evidence-sha-discipline-1210.md:98-99`). But the
   landed file's own proof line is generic in 49% of rows (43/88 carry
   a generic `\d{3,} passed` line; 74/88 lack a literal `CHECK exit=0`),
   and an
   author's in-file line is not the independent CHECK the verify gate
   requires (`superleader/verify_gate.py`, `verify-gate-evidence-1210.md:58-61`).
   Landed is proved; independently tested is, on this record, asserted.
4. **The carrier shift changed what the suite enforces, wave by wave.**
   W21-W25b are studies-files (65 of 71 rows): their proof lives in
   board notes, and nothing in the suite re-asserts a landed study's
   contents. W12 (9 tests-carried, 3 docs) and W5 (5 tests-carried)
   embed the study as `STUDY_TEXT` behind assertions (dated lines,
   sources, arithmetic — e.g. `tests/test_wave_verification_sampling_1210.py:419-522`),
   so shape proof for those rows is suite-enforced and re-runs every
   gate, until the lead writes the standalone file (strict-xfail).
   The 3 docs rows in W12 (SL-PLAN) carry no study proof at all and
   dilute any study-proof rate computed over N=12 unstratified.
5. **In-file row-specific `CHECK exit=0` is flat-to-falling while the
   waves grow test-carried:** 19%, 16%, 20%, 8%, 0% by wave (pooled
   14/88, 16%). This measures what authors embed, not what the hub
   checker did — the two must never be summed into one "proof rate".
   The fill-14 wave measured the same shape earlier (4/22 = 18%,
   `git34-fill-14-outcome-lessons-1210.md:126`), so the pool is
   consistent: roughly one row in six embeds the row-specific line.
6. **Batch reporting still hides the unique set.** W25a's 3+6+5+3=17
   is the only checked count with its batches named, and even it does
   not state disjointness on the record available here; if the
   leader's 3 sit inside the checker's 14, coverage is 14/25 and the
   singleton escape rises from 0.320 to 0.440. Every later wave
   reports not even the batch sum.

## Ranked sampling allocation (first = do first; scored 1-5, 5 best)

Criteria: **C1** false-pass cost prevented · **C2** marginal checker
cost (5 = cheapest) · **C3** robust to selection/frame bias (5 =
frame-independent) · **C4** recomputable from the record later ·
**C5** supports a pass-rate claim (5 = bounds `b/a` and the residue).

| Rank | Allocation | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Census the cheap shape on 100% of every wave, then spend expensive re-runs risk-stratified:** row-id/single-file/carrier/in-file-shape census first (seconds per wave, this study's M table); independent re-runs allocated to code-touching rows (tests-carried rows can break the merged suite) and generic-proof rows first, random within each stratum, frame + draw recorded. | 5 | 4 | 5 | 5 | 4 | **23** |
| 2 | **Pre-registered random sample of the whole wave:** frame = the git cluster (both clocks stated), n from the hypergeometric table (24/25 for a singleton at N=25; N for N≤15). Valid inference, but at these wave sizes n≈census. | 4 | 3 | 5 | 5 | 4 | **21** |
| 3 | **Full census re-run (every row, every wave):** decisive for each wave touched; still bounds only that wave, and costs a suite run per row unless the merged-tree run is counted once. | 5 | 1 | 5 | 5 | 3 | **19** |
| 4 | **Named-subset / convenience batches summed as coverage (status quo):** drain lists, first-ready batches, leader picks. Frame excludes rows by construction (Finding 2); overlap unrecorded (Finding 6). | 1 | 5 | 1 | 1 | 1 | **9** |

**Winner: Rank 1, executed first.** It extends the predecessor's Rule 1
with the drain lesson: the expensive half is allocated by stratum
(claim kind × carrier), never by the hub's named subset. For the
current residue concretely: the 74/88 rows lacking a literal row-specific `CHECK exit=0` are the
expensive-sample frame; inside it, tests-carried rows (W12's 9, W5's
5, W21's 1) go first because a defect there is suite-visible, then a
recorded random draw of studies-carried rows. Rule 2 governs whenever
a rate (not a residue hunt) is the claim. Rule 4 is named so it stops:
its arithmetic is how 17/25 became a quality story.

### Winner spec (exact per-wave proof line for wave notes)

- `wave=<git cluster start-end>/<hub window> frame=<wave|drain-subset|batch> N=<n> checked=<unique rows, listed> passed=<b> unchecked=<n-a>`
- If any check is sampled: `draw=<seed or row list> rule=cheap-census|stratified-random|random`
- Claim line: never "wave passed at p̂"; state the bound, e.g.
  `clean n=17/25 -> Wilson95 lower 0.82 (future); singleton escape 0.32 if random, 1.00 for rows outside a drain frame`
- Stratify by claim kind before any rate: studies rows, tests-carried
  rows, and docs/PLAN rows are separate strata; a rate over mixed
  kinds states the mix.

### First builder step (follow-up row, not this row)

- **File:** the tally helper the predecessor named, extended with the
  drain fields: `tests/test_wave_sampling_tally.py` (new) — given a
  wave's frame, listed checked row ids + outcomes and N, assert the
  proof line carries a unique count, a pass count, an unchecked
  count, the frame/clock, and (if random) the recomputed Wilson lower
  bound; red on a drain-subset sample reported as a wave rate, green
  after the helper writes the line.
- **Check:** `python3 -m pytest tests/test_wave_sampling_tally.py -q`
  red before the helper exists, green after; full gate
  `python3 -m pytest -q`.

## Sources

Age classes per brief KEEP rule: tools/data after 2026-10-12 (60 days
before 2026-12-11); methods after 2024-12-11 (2 years); proven math any
age, flagged and not counted. Internal artifacts are dated by their
commit or study date and read 2026-12-11.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | `tests/test_wave_verification_sampling_1210.py` — git37 fill23 sampling study (17/25, Wilson/hypergeometric tables, Rule 1) | 2026-12-11 | landed `54ea73c` (2026-12-11T03:44:28Z), read 2026-12-11 | Tool/data, within 60d |
| 2 | `tests/test_lander_drain_cadence_1210.py` — drain-15 two clocks, endpoint lags, first-10/last-15 split | 2026-12-11 | landed `2c58c5d` (2026-12-11T04:22:09Z), read 2026-12-11 | Tool/data, within 60d |
| 3 | `studies/evidence-sha-discipline-1210.md` — cycle47 evidence==LANDED 21/21, proves landed not tested | 2026-12-11 | landed `66d6aa5` (2026-12-11T02:12:05Z), read 2026-12-11 | Tool/data, within 60d |
| 4 | `studies/ready-proof-taxonomy-1210.md` — 22 FIXed rows generic-only proof shape | 2026-12-10 | landed `6287d94` (2026-12-11T02:13:29Z), read 2026-12-11 | Tool/data, within 60d |
| 5 | `studies/git34-fill-14-outcome-lessons-1210.md` — fill-14 wave proof shape 4/22 vs 17/22 | 2026-12-11 | landed `a505094` (2026-12-11T02:33:46Z), read 2026-12-11 | Tool/data, within 60d |
| 6 | `studies/verify-gate-evidence-1210.md` + `superleader/verify_gate.py` — independence bar for a qualifying CHECK | 2026-12-10 | gate built `3c9a389` (2026-12-08), read 2026-12-11 | Tool, within 60d |
| 7 | Wilson, L. B. — "Probable inference, the law of succession, and statistical inference" | 1927 | JASA 22(158):209-212 | Proven math, any age — flagged, not counted |
| 8 | Brown, L. D., Cai, T. T. & DasGupta, A. — "Interval Estimation for a Binomial Proportion" | 2001 | Statistical Science 16(2) | Proven math, any age — flagged, not counted |

In-threshold count (sources 1-6): 6 dated sources — tool/data sources
1-5 dated 2026-12-11 (within 60d of 2026-12-11), source 4 dated
2026-12-10, and tool source 6 dated 2026-12-08 to 2026-12-10 (within
60d). Sources 7-8 are flagged proven math and are not counted.
Cycle58/cycle63 counts (17/25, W12's 9+3) are brief-stated hub
evidence dated 2026-12-11, labelled B wherever used.

CHECK (this row): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-proof-rates-1210.md`
path: studies/drain-proof-rates-1210.md

## FILES

studies/drain-proof-rates-1210.md (new, this file only)
'''

# --- END studies/drain-proof-rates-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def _wilson_clean_lower(n, z):
    """Wilson lower bound for a clean sample (k=n, p_hat=1)."""
    p = 1.0
    denom = 1 + z * z / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - margin) / denom


def _miss_all_prob(n_pop, defective, n_sample):
    """P(a random sample of n_sample misses every defective row)."""
    if n_sample > n_pop - defective:
        return 0.0
    return comb(n_pop - defective, n_sample) / comb(n_pop, n_sample)


def _n_for_detection(n_pop, defective, conf=0.95):
    """Smallest sample size detecting at least one defective w.p. >= conf."""
    for n in range(n_pop + 1):
        if 1 - _miss_all_prob(n_pop, defective, n) >= conf:
            return n
    return None


def test_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_in_threshold_dated_rows():
    assert "## Sources" in STUDY_TEXT
    sources = STUDY_TEXT.split("## Sources", 1)[1]
    assert "In-threshold count (sources 1" in STUDY_TEXT
    assert len([ln for ln in sources.splitlines()
                if "2026-12-" in ln]) >= 6


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_row_ids_timestamps_and_snapshots():
    for label in ("W21", "W25a", "W25b", "W12", "W5"):
        assert label in STUDY_TEXT, label
    assert "t_261211043047ea501a" in STUDY_TEXT
    assert "2026-12-11T04:12:41Z" in STUDY_TEXT
    assert "2026-12-11 ~02:38Z" in STUDY_TEXT
    assert "a7b087c" in STUDY_TEXT
    assert "`1224c70`" in STUDY_TEXT
    assert "d29ba3a" in STUDY_TEXT
    assert "6faaba8" in STUDY_TEXT
    assert "d9e2829" in STUDY_TEXT
    assert "not stated" in STUDY_TEXT


def test_wilson_table_matches_recomputation():
    expected_95 = {12: "0.757", 15: "0.796", 17: "0.816",
                   21: "0.845", 25: "0.867"}
    for n, want in expected_95.items():
        got = "%.3f" % _wilson_clean_lower(n, 1.96)
        assert got == want, (n, got, want)
    assert abs(_wilson_clean_lower(17, 1.96) - 17 / (17 + 1.96 ** 2)) < 1e-12
    assert "| Lower | 0.757 | 0.796 | 0.816 | 0.845 | 0.867 |" in STUDY_TEXT


def test_hypergeometric_anchors_match_recomputation():
    assert abs(_miss_all_prob(25, 1, 17) - 0.320) < 1e-9
    assert abs(_miss_all_prob(25, 1, 14) - 0.440) < 1e-9
    assert abs(_miss_all_prob(12, 1, 9) - 0.250) < 1e-9
    assert _n_for_detection(25, 1) == 24
    assert _n_for_detection(12, 1) == 12
    assert "| N=25, n=17 (W25a as reported) | 0.320 | 24 |" in STUDY_TEXT
    assert "1.000 for a defect in the first-10 segment" in STUDY_TEXT


def test_census_percentages_match_counts():
    counts = [(4, 21, 19), (14, 21, 67), (8, 25, 32), (14, 25, 56),
              (5, 12, 42), (2, 5, 40), (43, 88, 49), (14, 88, 16)]
    for num, den, pct in counts:
        assert round(100 * num / den) == pct, (num, den, pct)
    assert 88 - 14 == 74
    for anchor in ("4/21 (19%)", "14/21 (67%)", "8/25 (32%)", "14/25 (56%)",
                   "5/12 (42%)", "2/5 (40%)", "43/88 (49%)",
                   "| Pooled (N=88) | 88/88 | 86/88 |", "74/88"):
        assert anchor in STUDY_TEXT, anchor


def test_ranked_recipe_totals_and_winner():
    totals = [(5, 4, 5, 5, 4, 23), (4, 3, 5, 5, 4, 21),
              (5, 1, 5, 5, 3, 19), (1, 5, 1, 1, 1, 9)]
    for c1, c2, c3, c4, c5, total in totals:
        assert c1 + c2 + c3 + c4 + c5 == total
        assert "**%d**" % total in STUDY_TEXT
    assert "**Winner: Rank 1" in STUDY_TEXT
    assert "first = do first" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tests/test_wave_sampling_tally.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_wave_sampling_tally.py -q" in STUDY_TEXT


def test_files_of_seat_prefix_root_cause():
    seat_brief = ("## FILES\n"
                  "- git7 -> studies/ready-todo-second-case-1210.md\n"
                  "- git44 -> studies/drain-proof-rates-1210.md\n"
                  "- git47 -> studies/help-to-fix-to-land-1210.md\n")
    assert files_of(seat_brief) == ["git7", "git44", "git47"]
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    plain = "## FILES\nstudies/drain-proof-rates-1210.md (new)\n"
    assert files_of(plain) == ["studies/drain-proof-rates-1210.md"]
    assert files_of("## CHANGE ONLY\nyour one file\n") == []


def test_scope_note_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "02e7fb8" in STUDY_TEXT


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
