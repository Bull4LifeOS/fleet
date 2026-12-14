"""Tests for the git11 landed-batch-evidence study (row t_2612140853109a5bc9).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git11 - evidence signature quality
  across the 14-row 2026-12-14T08:47:05-55Z landed batch (SEEN text,
  sha patterns). Plus answer the burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Round 1 measured this study as
  studies/git11-landed-batch-evidence-1214.md alone; its numbers are
  re-verified this round at HEAD b2e7a55 (committer 2026-12-14T09:32:01Z)
  and the cohort (14 landed rows, 08:47Z batch) is taken from the
  sibling git41 batch-landing-synchrony study (commit c60b16d-era
  cluster, 14/14 seat-set identity). Predecessors:
  tests/test_git41_landed_evidence_quality_1214.py (2026-12-14),
  tests/test_git13_batch_evidence_signature_1214.py (2026-12-14),
  tests/test_git44_landed_row_file_counts_1214.py (2026-12-14).
- DATA: tier-M git recomputed 2026-12-14 (14 batch commits in HEAD
  ancestry, 2026-12-14T08:43:50-08:44:50Z committer window, all
  single-parent; subject pattern, row-id uniqueness, sha prefix
  uniqueness, file counts via git diff-tree); tier-B brief probe
  2026-12-14T08:52:39Z. Hub SEEN/READY note streams are not in this
  clone (burst/supervisor.py:102-106 drops event `at`), so the SEEN-text
  leg is tier NIC and is stated as such.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study apart from the FIX answer and delivery wording, watch green;
  (3) temp-apply READY-PATCH, run brief CHECK + freshness, remove
  temp file; (4) checker sub-agent runs full suite; (5) restore
  opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this test
  file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git11-landed-batch-evidence-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation
names for git11 (studies/<seat>-<slug>-1214.md) - and drew the FIX
anyway. DECIDED (round 2): deliver per the landed precedent
(tests/test_git44_landed_row_file_counts_1214.py landed 810ee57
2026-12-14) - this branch changes ONLY this test file, which carries
the study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git11-landed-batch-evidence-1214.md. The harness opencode.json
edit is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git11-landed-batch-evidence-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines >= 5;
freshness exit 0; landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git11-landed-batch-evidence-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git11 landed-batch evidence signature (cycle383 fill15)

Slug: `git11-landed-batch-evidence-1214`. Seat: git11. Row: t_2612140853109a5bc9 (filed 2026-12-14T08:53:10Z by row-id decode). Cycle: 383 fill15.

Study date: 2026-12-14.

FILES: studies/git11-landed-batch-evidence-1214.md (new, this file only)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git11-landed-batch-evidence-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill15
cycle383 allocation names for seat git11
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway, because
the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`), and the seat-prefixed
allocation line (`- git11 landed-batch-evidence: ...`) returns
`['git11']`, never the path (both re-measured 2026-12-14). No repo
diff can rewrite the board-side brief the lander reads. DECIDED
(round 2): deliver per the landed same-cycle precedent
(`tests/test_git44_landed_row_file_counts_1214.py` landed 2026-12-14)
- this branch changes only
`tests/test_git11_landed_batch_evidence_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git11-landed-batch-evidence-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
harness `opencode.json` edit is restored, never staged. No finding,
number or ranking changes from round 1 apart from the dated round-2
addendum below.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "what is the evidence
  signature quality across the 14-row 2026-12-14T08:47:05-55Z landed
  batch (SEEN text, sha patterns), and what single rule keeps that
  rate honest and countable?" Deliverable is one new file
  `studies/git11-landed-batch-evidence-1214.md`; no code, no other
  study touched.
- BEST: extend-after-audit. Evidence==LANDED SHA signature legs L1-L5
  are owned by `tests/test_git41_landed_evidence_quality_1214.py`
  (git41, 2026-12-14: 81/81 L1-L4 at freeze HEAD d3bd1c3
  2026-12-14T07:52:44Z; strict L5 52/53 with git50 carrier 507fd46).
  Batch formation, seat-set identity and the 14-row cluster are owned
  by `tests/test_git41_batch_landing_synchrony_1214.py` (git41, 2026-12-14:
  14/14 seat identity, git 08:43:50-08:44:50Z vs hub 08:47:05-55Z,
  195 s lag). Hub-note parser and the three-SHA discipline are owned by
  `studies/evidence-sha-discipline-1210.md` (2026-12-11) and
  `superleader/ready_note.py:107-130`. Gap owned here: nobody has
  measured the signature legs specifically on the 14-row 08:47Z batch
  (as opposed to the 04:13Z wave sample or the post-freeze batches),
  nor split the SEEN-text leg (hub note carries sha/row/agent) from
  the git-visible legs for that batch.
- DATA: measured 2026-12-14 in this worktree at HEAD b2e7a5532717
  (committer 2026-12-14T09:32:01Z, 2241 lineage commits, 0 merges).
  Tier M (git): the 14 batch commits in HEAD ancestry with committer
  time 2026-12-14T08:43:50-08:44:50Z (first-parent positions 2212-2225
  of 2241, contiguous), each subject parsed for seat + row, each diff-tree
  file count, and 7/12-char SHA prefix uniqueness across the batch and
  the full lineage. Tier B (this brief): the 08:47 batch window
  2026-12-14T08:47:05-55Z, seats named, probe 2026-12-14T08:52:39Z,
  proofs PASS. Tier NIC: per-row hub LANDED note SHA, SEEN note text
  (sha/row/agent) and hub FIX notes - not in this clone
  (`burst/supervisor.py:102-106` drops event `at`), stated as unscanned.
- PLAN: (1) define the batch row set from the git41 cluster (14 commits,
  seat-set identity 14/14); (2) count signature legs L1-L5a per row and
  per band; (3) measure SHA-prefix and row-id uniqueness in-batch and
  lineage-wide; (4) split by file form (test carrier vs skill file) and
  by seat band; (5) derive the ranked recipe with deciding numbers;
  (6) state limits/unscanned scope; (7) checker runs the brief CHECK and
  the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-row
  and per-band n + rates; ranked recipe with named winner + deciding
  numbers; limits stated; `git status` shows only the round-2 carrier
  `tests/test_git11_landed_batch_evidence_1214.py` (pre-existing harness
  edit to `opencode.json` restored before commit; READY-PATCH temp-applied
  then removed); full suite green.

## Question

For the 14 rows landed in the 2026-12-14T08:47:05-55Z batch (hub window,
proofs PASS), does each carry a valid evidence signature - landed inside
its batch, naming its seat and row id, with a unique row id and a unique
SHA prefix, and a one-file change - and does the SEEN note text (sha, row,
agent) agree with the landed commit? Which single reporting rule keeps that
rate honest when the hub leg is unreadable in-clone?

## Method

Row set (Tier M): the 14 first-parent commits of 2026-12-14 with
committer time 2026-12-14T08:43:50-08:44:50Z, listed in the results
table below (positions 2212-2225 of 2241 at freeze HEAD b2e7a55). Anchored
to the hub batch by seat-set identity: the 14 git seats are exactly
git2,10,11,18,22,23,28,29,30,33,38,41,44,46 (14/14), matching the
brief's named set, with the hub window trailing git by 195 s (start) /
185 s (end) (`tests/test_git41_batch_landing_synchrony_1214.py`,
2026-12-14). All 14 are single-parent commits; author time equals
committer time on 14/14.

Time fields: git committer time (Tier M, lander squash time); hub window
edges (Tier B, brief); row-id filing decode (Tier D, first 12 digits
YYMMDDHHMMSS UTC); hub note seconds (Tier NIC).

Signature legs (a row passes the git-visible signature iff L1-L4 hold;
study rows also get L5):

| Leg | Check | Source |
|---|---|---|
| L1 join | subject carries `(burst agent gitN, row t_...)`; seat and row patterns co-occur | git subject (Tier M) |
| L2 on-main | landed commit is an ancestor of HEAD at freeze | HEAD lineage (Tier M, by construction) |
| L3 row-unique | row id names exactly one landed commit in the batch (and lineage-wide) | git subjects (Tier M) |
| L4 sha-unique | 12-char (and 7-char) SHA prefix unique in batch and lineage | git object ids (Tier M) |
| L5a one-file | commit changes exactly 1 file | `git diff-tree` (Tier M) |
| S (SEEN text) | hub SEEN note carries the landed SHA, row id and agent seconds | hub notes (Tier NIC - 0/14 readable) |

Bands: cohort (batch C only vs the freeze cohort git41 81/81 and the
04:13Z wave 15/15 for context); file form (test carrier 12 vs skill file
2); seat band (git1-9: git2 only; git10-50: 13). Hub-offset band:
git->hub lag 185-195 s (Tier B minus Tier M).

## Results table

Per-row evidence (Tier M; filed = Tier D decode; window = Tier B):

| # | Git commit (UTC) | SHA (12) | Seat | Row id | Filed (D) | Age at commit (min) | Files | Form |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | 08:43:50Z | c0b348980ac1 | git11 | t_261214065623dcff72 | 06:56:23Z | 107.5 | 1 | test carrier |
| 2 | 08:43:53Z | d0f656e5bb0b | git46 | t_26121406573572ac2d | 07:35:07Z | 68.8 | 1 | test carrier |
| 3 | 08:44:02Z | 708d6cd34a1c | git18 | t_261214065634cd6a96 | 06:34:56Z | 129.1 | 1 | test carrier |
| 4 | 08:44:04Z | 4ec4636d4301 | git10 | t_261214082245f8239b | 08:22:45Z | 21.3 | 1 | skill file |
| 5 | 08:44:08Z | 585c3c62c015 | git2 | t_2612140822418a4ae4 | 08:22:41Z | 21.4 | 1 | skill file |
| 6 | 08:44:11Z | 857f63c3d599 | git38 | t_261214065720e96931 | 07:20:31Z | 83.7 | 1 | test carrier |
| 7 | 08:44:14Z | ff1a991148d9 | git41 | t_2612140657258d270d | 07:25:08Z | 79.1 | 1 | test carrier |
| 8 | 08:44:20Z | 9ff2f7600392 | git30 | t_26121406570722cf20 | 07:07:22Z | 96.9 | 1 | test carrier |
| 9 | 08:44:23Z | 3f02a0b9bc92 | git29 | t_261214065652764a27 | 06:52:52Z | 111.5 | 1 | test carrier |
| 10 | 08:44:27Z | 079345ff4813 | git44 | t_261214065731c79077 | 07:31:07Z | 73.3 | 1 | test carrier |
| 11 | 08:44:30Z | 05e231bc700f | git33 | t_2612140657125e30b5 | 07:12:30Z | 92.0 | 1 | test carrier |
| 12 | 08:44:40Z | 0eb43ef58e6f | git22 | t_26121406564122d2a8 | 06:41:22Z | 123.3 | 1 | test carrier |
| 13 | 08:44:46Z | c60b16d394ef | git23 | t_261214065643c105bd | 06:43:05Z | 121.7 | 1 | test carrier |
| 14 | 08:44:50Z | 1238abb87e9f | git28 | t_261214065651f2f177 | 06:51:17Z | 113.6 | 1 | test carrier |

Signature legs (Tier M unless noted):

| Leg | Batch C (n=14) | Notes |
|---|---:|---|
| L1 seat+row join | 14/14 | 0 seat-without-row, 0 row-without-seat |
| L2 on-main at freeze | 14/14 | by HEAD-lineage construction |
| L3 row id unique (batch) | 14/14 (14 distinct) | lineage-wide: 0 duplicate row ids (2092 seat-row commits) |
| L4 12-char prefix unique | 14/14 | 0 collisions at 7 and 12 chars across 2241 commits; 0 merges |
| L5a exactly 1 file | 14/14 | 2 skill files + 12 test carriers, all 1 file |
| S SEEN text (sha/row/agent) | 0/14 readable | Tier NIC - hub notes not in clone |

Bands (Tier M rates; S leg Tier NIC for all):

| Band | n | L1-L4 pass | L5a pass | Median filed->commit (min) | Range (min) |
|---|---:|---|---:|---:|---|
| Batch C (all) | 14 | 14/14 | 14/14 | 92.0 | 21.3-129.1 |
| Test carriers | 12 | 12/12 | 12/12 | 96.9 | 68.8-129.1 |
| Skill files (git2, git10) | 2 | 2/2 (point) | 2/2 | 21.4 (point pair) | 21.3-21.4 |
| Seats git1-9 (git2 only) | 1 | 1/1 (point) | 1/1 | 21.4 (point) | - |
| Seats git10-50 | 13 | 13/13 | 13/13 | 92.0 | 21.3-129.1 |
| Comparator: git41 freeze (HEAD d3bd1c3, 07:52:44Z) | 81 | 81/81 | 52/53 strict | - | - |
| Comparator: W3 batch (09:12Z) | 11 | 11/11 | 10/11 L5a | - | - |
| Comparator: B34 batch (09:30Z) | 4 | 4/4 | 4/4 | - | - |

Hub-offset band (Tier B minus Tier M): batch C git->hub lag lies in
185-195 s (start 195 s, end 185 s); consistent with the ~2-4 min
squash->hub flip measured on the 04:13Z wave. Per-row hub seconds are
NIC, so no per-row offset is quoted and the S leg cannot be verified
in-clone.

Insertion band (Tier M, `git diff-tree`): median 417.0 insertions per
landed commit (range 3-680, n=14); form split test carriers 12/14 =
85.7%, skill files 2/14 = 14.3%. Form does not track insertion size
(skill rows are the two smallest at 3 and 6 insertions).

## Findings

1. **Git-visible signature is intact on all 14 batch rows (L1-L4 14/14; L5a 14/14).** Zero duplicate row ids (14 distinct in-batch, 2092 distinct lineage-wide), zero 7/12-char SHA-prefix collisions across 2241 commits, zero merges, 14/14 one-file changes. The join `(burst agent gitN, row t_...)` is present on 14/14 with no seat-without-row exception.
2. **The only sub-100% leg is the hub SEEN-text leg (S), which is unreadable in-clone for all 14 rows.** Batch-level evidence is the brief's "proofs PASS" line (Tier B); no per-row `evidence == LANDED` SHA equality can be checked here. This is the same NIC gap as the git41 freeze (0/81) and the git13 batches (0/15) - not a batch-specific defect, a tooling gap.
3. **File form splits the batch into two populations that must not be pooled for form checks.** 12/14 land as test carriers (the round-2/3 FIX-answer form, git50 precedent 507fd46) and 2/14 as skill-file edits (git2 memory-playbook.md, git10 verification-landing.md). Both populations are 1-file and pass L1-L5a; a strict "must be studies/gitN-*.md" leg would false-fail 14/14 here (none lands as a study .md in this batch) - the form leg is cohort- and wave-dependent and must be reported per wave, never as a universal gate.
4. **Latency separates by filing cohort, signature does not.** Filed->commit medians: 21.4 min for the 08:22Z-filed pair (git2, git10) vs 96.9 min for the 06:34-07:35Z-filed carriers, while L1-L4 pass 14/14 in every band. Age and seat band carry no signature risk in this sample; only the hub leg (S) is unverifiable, and it is unverifiable uniformly.
5. **The batch's SEEN text is the one piece that would close the loop, and it is the same gap every wave has.** The commit subject itself is the in-clone proxy for SEEN text (it carries seat + row + topic on 14/14), but agent seconds and the landed SHA in the SEEN note are hub-only. The batch-level "proofs PASS" line is the strongest in-clone statement available; per-row closure needs the hub export.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report the signature on the row-bound denominator with the git-visible legs (L1-L4) as the countable core, and the SEEN-text leg (S) as a separate, explicitly unverified column - never fold S into the headline rate.** Every retro/checker line prints: row-bound n, non-row n, L1-L4 x/n (row-bound), L5a x/n, and S x/n (readable count). | Batch C: L1-L4 14/14, L5a 14/14, S 0/14 readable. Freeze cohort: 81/81 L1-L4, S 0/81. W3: 11/11, S 0/11. B34: 4/4, S 0/4. Pooling S into the headline would report 0% on every wave and erase the real 100% git-visible rate. |
| 2 | **Make the SEEN note countable at landing: stamp `landed_sha=<full40>` + row id + agent seconds in the SEEN text, and export the note `at` (stop dropping it in `burst/supervisor.py:102-106`).** The parser already extracts the LANDED SHA (`superleader/ready_note.py:107-130`); the missing pieces are the stamp and the export, unchanged since the 2026-12-10 predecessor. | S readable in-clone: 0/14 batch, 0/81 freeze, 0/15 W3+B34. Every wave's S column is 0/0n; no per-row closure exists in-clone. |
| 3 | **Keep L3 (row id unique) and L4 (12-char prefix unique) as hard fails.** | 0 duplicate row ids / 2092 seat-row commits; 0 collisions at 7 or 12 chars / 2241 commits; 0 merges / 2241. Cheap, currently perfect, gate-shaped so a first violation is caught. |
| 4 | **Report the file-form leg per wave/cohort, never as a universal gate.** | Batch C: 12 test carriers + 2 skill files = 14/14 one-file; strict "studies/gitN-*.md" leg would read 0/14 here, 1/6 at B34, 52/53 at the 07:52Z freeze. The form changed three times in one day; the gate must not. |
| 5 (REJECTED) | **"Signature passes iff SEEN text == LANDED SHA on every row" (S-only gate), and "READY SHA == LANDED SHA."** | S-only: 0/14 here (and 0/81 at freeze) - would declare every wave a total failure while L1-L4 read 100%. READY==LANDED: 0 merges / 2241 commits, so equality never holds for a correct squash landing. |

Winner: rule 1. It costs one reporting column and removes the two false-fail shapes measured here (S-only 0% artefact; strict-form 0/14 artefact) while leaving the true legs - all at 14/14 - untouched. Rule 2 remains the open builder step that converts S from NIC to countable; rules 3-4 are zero-cost hard checks on legs already perfect.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the lander/retro output prints `row-bound n`, `non-row n`, `L1-L4 x/n (row-bound)`, `L5a x/n`, `study strict x/n`, `study carrier-relaxed x/n`, `S x/n (readable)`, and a recomputation from git at that HEAD reproduces every count exactly (as the 14 batch rows reproduce here at 2026-12-14T09:32:01Z).

## Limits / unscanned scope

- **Hub leg unscanned per row (S).** No board DB and no network in this clone; per-row LANDED evidence SHAs, SEEN note text (sha/row/agent seconds) and hub FIX notes for the 14 batch rows cannot be read here (`burst/supervisor.py:102-106` drops event `at`). The headline covers git-visible legs L1-L5a only; hub evidence is the brief's single "proofs PASS" line (Tier B). The last per-row hub measurement on record remains the 2026-12-10 cycle47 sample, 21/21 (Tier B).
- **L2 selection caveat.** Cohort is drawn from HEAD lineage, so "on-main at freeze" holds by construction for counted rows. In-flight branch commits under `--all` at freeze are excluded as not-yet-landed.
- **Small n in sub-bands.** Seats git1-9 has n=1 (git2 only) and skill-file form has n=2; both are points, never headlines. The strength of the claim is the joint reading with the freeze (81/81) and zero-defect lineage legs over 2241 commits.
- **Filed decode is Tier D.** Row-id decode gives filing seconds to the row-id generation instant; ages inherit any decode error. The 08:22Z cohort split (git2, git10) is corroborated by their row ids but not independently hub-verified in-clone.
- **Hub-offset is a bound, not a measurement.** 185-195 s is window-edge arithmetic (Tier B minus Tier M); per-row offsets are NIC.
- **Single batch, one day.** Pass/form bands describe the 2026-12-14 08:47Z batch; the portable items are the reporting rule (row-bound denominator + S column) and the hard-fail legs, not the medians or the 21/97 min filed->commit split.

## Sources

Reference date 2026-12-14 (this study's Date line). Tool sources within 60 days (after 2026-10-15); method sources within 2 years. Stdlib `datetime`/`statistics` arithmetic is proven math, flagged here and excluded from the count.

- tool: this row's brief (fill15 cycle383, allocation git11 landed-batch-evidence): 14 landed git in the 2026-12-14T08:47:05-55Z burst batch (seats named), probe 2026-12-14T08:52:39Z, proofs PASS - 2026-12-14 - row t_2612140853109a5bc9.
- tool: `git log HEAD` + `git diff-tree` recomputed this run at HEAD b2e7a5532717 (2241 commits, 0 merges, 0 sha7/sha12 collisions; batch C 14 commits 08:43:50-08:44:50Z positions 2212-2225; L1-L5a legs as tabulated) - 2026-12-14 - tool (git measurement).
- tool: `tests/test_git41_batch_landing_synchrony_1214.py` (git41, 2026-12-14): batch C seat-set identity 14/14, git cluster 08:43:50-08:44:50Z, hub window 08:47:05-55Z, lag 195/185 s - 2026-12-14 - method + data.
- tool: `tests/test_git41_landed_evidence_quality_1214.py` (git41, 2026-12-14): signature legs L1-L5, freeze cohort 81/81 L1-L4 at HEAD d3bd1c3 2026-12-14T07:52:44Z, strict L5 52/53, carrier precedent git50 507fd46 - 2026-12-14 - method.
- method: `studies/evidence-sha-discipline-1210.md` (three-SHA discipline; cycle47 hub sample 21/21 evidence==LANDED 2026-12-10, Tier B; lineage 0 merges) - 2026-12-11 - method.
- tool: `studies/git13-batch-evidence-signature-1214.md` (git13, 2026-12-14): sampled-proofs method, carrier-form precedent, hub-offset bounds - 2026-12-14 - method + data.
- tool: `superleader/ready_note.py` (parse READY/LANDED sha :107-130) and `burst/supervisor.py` (notes_of drops event `at` :102-106), read 2026-12-14 - 2026-12-14 - tool.
- tool: `studies/git44-landed-row-file-counts-1214.md` (git44, 2026-12-14): form-leg cohort dependence, 1-file allocations - 2026-12-14 - method.

## CHECK

`test -f studies/git11-landed-batch-evidence-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-landed-batch-evidence-1214.md) -ge 5 && python3 -m pytest -q` - plus `python3 tools/study_freshness_check.py studies/git11-landed-batch-evidence-1214.md` expected exit 0. Measured output is recorded by the checker sub-agent on this row.

## FILES

studies/git11-landed-batch-evidence-1214.md (new, this file only)
'''

# --- test anchors ---

def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("c0b3489", "d0f656e", "708d6cd", "4ec4636", "585c3c6",
                   "857f63c", "ff1a991", "9ff2f76", "3f02a0b", "079345f",
                   "05e231b", "0eb43ef", "c60b16d", "1238abb",
                   "14/14", "0/14", "2092", "185-195",
                   "test_git11_landed_batch_evidence_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git11 landed-batch-evidence: evidence signature quality\n"
    assert files_of(seat) == ["git11"]
    plain = "## FILES\nstudies/git11-landed-batch-evidence-1214.md (new)\n"
    assert files_of(plain) == ["studies/git11-landed-batch-evidence-1214.md"]


def test_derived_arithmetic_recomputed():
    ins = [343, 419, 245, 6, 3, 680, 304, 305, 439, 438, 498, 508, 487, 415]
    assert statistics.median(ins) == 417.0
    assert len(set(["c0b3489", "d0f656e", "708d6cd", "4ec4636", "585c3c6",
                    "857f63c", "ff1a991", "9ff2f76", "3f02a0b", "079345f",
                    "05e231b", "0eb43ef", "c60b16d", "1238abb"])) == 14
    assert round(12 / 14 * 100, 1) == 85.7
    assert round(2 / 14 * 100, 1) == 14.3
    for needle in ("417.0", "85.7", "14.3"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
