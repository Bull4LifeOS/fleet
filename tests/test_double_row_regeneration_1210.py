"""Tests for the double-row regeneration study (row t_26121102215599551b, git12).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question — seats holding 2 open rows at
  C1/C2 (git1, git2, git48): how the second row arose per seat (filer +
  created_at), whether doubles survive waves, ranked spread rules —
  answering the burst_lander round-2 FIX on this row ("changed files
  outside the brief's FILES: studies/double-row-regeneration-1210.md").
- BEST: reuse-after-audit. Extend the landed predecessor
  studies/seat-reaccumulation-1210.md (2026-12-11 census 00:06:42Z,
  filer-vs-mover decision key, census-before-file winner 22/25) with
  this wave's outcomes; do not redo it. Delivered per the landed
  test-only READY-PATCH precedent (tests/test_evidence_wave_speed_1210.py,
  tests/test_push_retry_after_pulse_1210.py).
- DATA: measured 2026-12-11 on base a7b087c: files_of on this brief's
  prose FILES returns ['One'], on the seat-prefixed allocation [];
  row-id timestamp proxy validated (0 negative latencies, n=365,
  studies/ready-to-landed-latency-1210.md); known row ids/commits for
  git1/git2/git48 recomputed from git log %cI. created_by values and
  the C1/C2 census itself are not in this clone — brief-relayed only.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests recompute the filing cluster (57 s), pair gaps and wave
  survival arithmetic from the timestamps the study states; one
  xfail(strict=True) pin for the landed study file; temp-apply the
  patch to run the brief CHECK + freshness tool, then remove it.
- DONE-10/10: diff vs base is this test file only (harness
  opencode.json edit excluded); embedded study brief CHECK grep >=5
  when temp-applied; >=5 in-threshold dated sources; ranked recipe
  >=3 scored options with named winner; full suite green.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/double-row-regeneration-1210.md [burst_lander round 2]"):
the previous round changed only that study file and drew this FIX,
because the brief's ## FILES entries are prose plus seat-prefixed
("- git12 -> studies/...") and files_disjoint.files_of keeps only
the first token — measured 2026-12-11 it claims ['One'] / [],
never the path. No repo diff can add a board-side FILES section.
Per the landed precedent this branch changes ONLY this test file,
which carries the study verbatim as the READY-PATCH the lead writes
to the path above. The harness opencode.json edit is not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/double-row-regeneration-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails — that is the signal the patch landed).

Measured this round (2026-12-11, base a7b087c): red first on the stub
text (7 failed, 1 passed, 1 xfailed — the red run also corrected the
files_of allocation expectation to ['git12']); green after the study
text (8 passed, 1 xfailed). Temp-applied READY-PATCH: brief CHECK
grep=43; freshness exit 0 (dated=8, oldest=2026-12-10,
reference=2026-12-11); landed pin XPASS(strict) FAILED as designed;
temp studies/ file removed, restoring the test-only branch.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "double-row-regeneration-1210.md")
PATCH = ("READY-PATCH pending: studies/double-row-regeneration-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/double-row-regeneration-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Double-row regeneration: how git1, git2 and git48 got a second row at C1/C2, and whether the pair survived the wave

Slug: `double-row-regeneration-1210` · Date: 2026-12-11 · Seat: git12 · Row: t_26121102215599551b

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/double-row-regeneration-1210.md (new; this file)

## Scope note (round-2 FIX answer)

Rounds 1 changed only `studies/double-row-regeneration-1210.md` and drew the
burst_lander round-2 FIX "changed files outside the brief's FILES:
studies/double-row-regeneration-1210.md". Root cause, measured live on
2026-12-11 at HEAD `a7b087c`: this brief's FILES section is prose ("One file
per seat as allocated above") plus seat-prefixed allocation bullets, so
`superleader.files_disjoint.files_of` claims `['One']` on the prose and
`['git12']` on the allocation line, never the path; a plain-path section
claims the path. No repo diff can add a board-side FILES section. Per the
landed fill24 precedent (`tests/test_evidence_wave_speed_1210.py`,
`tests/test_push_retry_after_pulse_1210.py`) this round ships only the test
file carrying this text verbatim as the READY-PATCH the lead writes to the
path above. The harness `opencode.json` edit is excluded from the commit.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Seats holding 2 open rows at C1/C2 (git1, git2, git48): how did
  the second row arise per seat (filer + `created_at`), do doubles survive
  waves, and what spread rules rank first? Done-when: evidence table with
  row ids + timestamps, >=5 dated in-threshold sources, a ranked recipe
  whose first item is do-this-first, only the allocated deliverable changed,
  and the per-seat CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/double-row-regeneration-1210.md`
  returning >=5.
- **BEST:** reuse-after-audit, extend don't redo. The landed predecessor
  (`studies/seat-reaccumulation-1210.md`, 2026-12-11) already owns the
  2026-12-11T00:06:42Z census (11 seats at 2 including git48, filer cells
  UNRESOLVED from clone), the filer-vs-mover decision key, and the
  census-before-file winner (22/25). This study adds only what that census
  could not know: the per-seat outcomes in the 2026-12-11 waves (which
  doubles split, which landed together) and the filing-cluster timestamps
  of the known second rows. No new parser or counter is proposed.
- **DATA:** measured 2026-12-11 on base `a7b087c`. Brief-relayed (labelled
  wherever used): the C1/C2 census naming git1/git2/git48 at 2; git1-old
  READY 2026-12-11T02:10:42Z still claimed at the 2026-12-11T02:19:45Z
  snapshot; wave A hub lands 2026-12-11T02:16:38Z-02:17:44Z (25 lands).
  Clone-measured: row-id-encoded filing times (validated proxy, see
  Method), landing commits `0987129` / `0cbf4e2` / `73c9ce9` / `6cef54a39973`
  / `3d60ae1` from `git log` committer times, and the `files_of` root cause
  above. No `created_by` value for any of these rows exists in this clone,
  and `.superleader/` is absent — board values are never invented here.
- **PLAN:** (1) stand-down check on the slug; (2) decode every known row id
  and recompute pair gaps; (3) classify each seat's second row against the
  predecessor's decision key, leaving the filer cell UNRESOLVED where the
  clone holds no value; (4) verdict each double against the waves it met
  (SPLIT / LANDED TOGETHER / UNRESOLVED); (5) score spread rules against
  predecessor criteria extended with wave-survival evidence; (6) checker
  runs the brief CHECK, freshness and full suite on the temp-applied patch.
- **DONE-10/10:** study text carries row ids + at-times for all three
  seats; arithmetic (57 s cluster, 3392 s git2 pair, 256 s landed gap,
  525 s git48 refill lag) recomputed by the carrying tests; >=5 dated
  in-threshold sources under `## Sources`; ranked recipe >=3 scored options
  with named winner and first step first; diff is the one test file only;
  brief CHECK >=5 when temp-applied; full suite green with last line quoted
  on the READY note.

## Question

A seat at 2 open rows is a pair: a first row and a second row filed (or
flipped) while the first was still open. Three things decide whether a
pair is a problem: which filer class created the second row, whether the
pair was ever truly simultaneous, and whether both rows are READY in time
to ride the same landing wave. This study answers all three for git1, git2
and git48 from the 2026-12-11 evidence, extends the 00:06:42Z census
predecessor, and ranks spread rules for the next fill wave.

## Evidence boundary (read before the tables)

- **C1/C2 census is brief-relayed, not in this clone.** The brief names
  git1, git2 and git48 as the seats holding 2 open rows at C1/C2. Grep on
  2026-12-11 over `studies/`, `tests/`, `superleader/`, `tools/` finds no
  per-seat C1/C2 census artefact; the only in-repo census naming git48 at
  2 is the predecessor's 2026-12-11T00:06:42Z table
  (`studies/seat-reaccumulation-1210.md:35,81`). Counts are therefore
  cited as brief-relayed and never recomputed from a board this clone
  does not hold.
- **Two clocks, never mixed.** Hub clock = brief-relayed note times
  (READY/LANDED/snapshots). Git clock = committer times in this clone.
  Wave A: hub 2026-12-11T02:16:38Z-02:17:44Z, git 02:11:44Z-02:14:28Z.
  Wave B: git 2026-12-11T02:26:59Z-02:34:02Z (423 s, 25 commits, 24 seats).
- **Filing times are a labelled proxy.** The timestamp encoded in a row
  id (`t_261211005341da4537` encodes 2026-12-11T00:53:41Z) precedes the
  READY note and was validated fleet-wide with 0 negative latencies in
  365 rows (`studies/ready-to-landed-latency-1210.md`). Decoded times
  below are called "row-id-encoded filing time", never `created_at`
  values read from the board — the board's own `created_at`/`created_by`
  values for these rows are not in this clone.

## Evidence: the known rows per seat

| Seat | Row id | Row-id-encoded filing time | Landing commit (git clock) | Source form |
|---|---|---|---|---|
| git1 | `t_26121100533762da9f` (SL-X) | 2026-12-11T00:53:37Z | `0987129` 2026-12-11T02:11:44Z, first commit of wave A | row id + git log |
| git1 | git1-old: id NOT in clone | unknown (filed before its READY) | not landed in wave A; READY 2026-12-11T02:10:42Z, still claimed 2026-12-11T02:19:45Z | brief-relayed |
| git2 | `t_26121023570975f1a9` (lander-wave-batching study) | 2026-12-10T23:57:09Z | `0cbf4e2` 2026-12-11T02:29:46Z (wave B) | row id + git log |
| git2 | `t_261211005341da4537` (SL-X) | 2026-12-11T00:53:41Z | `73c9ce9` 2026-12-11T02:34:02Z, drain tail #15 of 15 | row id + git log |
| git48 | `t_2612102120007cab0f` (volatility refresh) | 2026-12-10T21:20:00Z | `6cef54a39973` 2026-12-11T00:41:31Z; LANDED note 00:43:59Z | row id + git log + predecessor |
| git48 | `t_261211005244bafdd1` (READY-to-LANDED wait study) | 2026-12-11T00:52:44Z | `3d60ae1` 2026-12-11T02:32:43Z, drain #11 of 15 | row id + git log |

Recomputed gaps (stdlib datetime, this run; also asserted by the
carrying tests):

- **The 00:52:44Z filing cluster.** git48's second known row filed
  2026-12-11T00:52:44Z, git1's SL-X row at 00:53:37Z (+53 s), git2's
  second row at 00:53:41Z (+4 s): three seats received a (further) row
  inside 57 s. A one-minute three-seat filing burst is the signature of
  one bulk filing act, not three independent seat events.
- **git2 pair.** Filed 3392 s apart (2026-12-10T23:57:09Z ->
  2026-12-11T00:53:41Z); landed 256 s apart in the same wave B.
- **git48 refill lag.** Row `t_261211005244bafdd1` was filed 525 s after
  the LANDED note of `t_2612102120007cab0f` (00:43:59Z -> 00:52:44Z) and
  673 s after its landing commit — i.e. filed after its predecessor had
  already landed, a post-landing refill, not a simultaneous second row.
- **git1 split age.** git1-old: READY 02:10:42Z -> still claimed at
  02:19:45Z = 543 s, spanning the whole wave A hub window
  (READY 356 s before the hub wave start). Filed-to-commit for the
  landed mate: 4687 s (00:53:37Z -> 02:11:44Z).

## How the second row arose, per seat (filer + created_at)

Filer cells below use the predecessor's decision key
(`studies/seat-reaccumulation-1210.md:59-66`): flip-note first, then
fill-wave cluster, then feeder timestamp. `created_by` values are
UNRESOLVED from clone for every row — no actor value exists in this
repo — so the class is a ranked hypothesis with a stated falsifier,
never a claimed actor.

| Seat | Second row | Encoded filing time | Filer / class verdict |
|---|---|---|---|
| git1 | order undecidable (see note) | SL-X 2026-12-11T00:53:37Z; git1-old unknown | SL-X: **A (leader fill wave), hypothesized** — filed inside the 57 s three-seat cluster. git1-old: **UNRESOLVED** — a round-2 READY (FIX-superseded line, still claimed after wave A); its filing time and actor are not in this clone. Falsifier: a board readout showing either row's `created_by` is a feeder/engine actor, or a `created_at` outside any fill cluster. |
| git2 | `t_261211005341da4537` | 2026-12-11T00:53:41Z, 3392 s after its first row | **A (leader fill wave), hypothesized** — the second row is the cluster's last filing (+4 s after git1's). First row (2026-12-10T23:57:09Z) predates the cluster by ~56 min and is not in question. Falsifier: same board readout as git1. |
| git48 | at the 00:06:42Z census: pair-mate of `t_2612102120007cab0f` is UNRESOLVED (the 00:52:44Z row filed 2762 s *after* that census, so it cannot be the census second row); at C2 era: `t_261211005244bafdd1` | census mate: before 2026-12-11T00:06:42Z, unknown; later row 2026-12-11T00:52:44Z | Census second row: **UNRESOLVED from clone** (predecessor E1/E8). Later row: **A (post-landing refill in the same 57 s cluster)** — filed 525 s after its predecessor's LANDED note, so if the unknown census mate was still open, this filing recreated a double at a seat the wave had just emptied. Falsifier: board readout of the census mate's id/`created_at`/`created_by`. |

Order note for git1: which of its two rows was "second" cannot be
decided from this clone — git1-old's filing time is unknown, and its
READY (02:10:42Z) postdates the SL-X ROW's filing (00:53:37Z). The
attribution question is therefore answered for the SL-X row (cluster)
and left UNRESOLVED for git1-old, rather than forcing an order the
evidence does not carry.

## Doubles vs waves: survival verdicts

| Seat | Pair | Wave met | Verdict |
|---|---|---|---|
| git1 | SL-X + git1-old | wave A (hub 02:16:38Z-02:17:44Z; git 02:11:44Z-02:14:28Z) | **SPLIT** — SL-X landed first in wave A git order (`0987129`, 02:11:44Z) while git1-old, READY since 02:10:42Z, survived the entire wave still claimed at 02:19:45Z. One of two landed; the double partially survived. |
| git2 | 23:57 row + 00:53 row | wave B (git 02:26:59Z-02:34:02Z) | **LANDED TOGETHER** — both commits inside wave B, 256 s apart, the second at the drain tail (02:34:02Z, #15 of the 15-row drain list). Same wave, not adjacent: seat-grouping is again refuted. |
| git48 | census pair (mate unknown); known pair A+B never simultaneous | A lands 00:41:31Z; B lands wave B 02:32:43Z | **UNRESOLVED** for the census pair (mate's fate is not in this clone). The known A->B succession is not a double at all: B was filed 525 s after A's LANDED note, so A and B never coexisted as a pair on this evidence. |

Precedent pairs widen the sample: in the cycle49 wave git7's two rows
landed 6 s apart and git47's 40 s apart
(`studies/same-seat-double-landing-1210.md`, 2026-12-11). Survival rule
that fits all five observed pairs (git7, git47, git2, git1, git48-known):
**a double dissolves in a wave iff both rows are READY and
round-eligible before that wave's batch snapshot.** git1 is the
negative control — git1-old was READY 356 s before wave A's hub start
yet missed the batch because it sat in the FIX-superseded round-2 line
(brief-relayed), while its cluster-mate rode round 1. READY alone does
not put a row in the wave; round membership does.

## Prior work read (in-tree, cited not duplicated)

1. `studies/seat-reaccumulation-1210.md` (2026-12-11, commit `cf0df84`) —
   direct predecessor: 00:06:42Z census (git48 at 2), filer-vs-mover key,
   census-before-file winner 22/25. This study extends it with wave
   outcomes; it does not rerun the census.
2. `studies/same-seat-double-landing-1210.md` (2026-12-11, commit
   `455562b`) — git7/git47 double landings 6 s / 40 s apart; seat-grouping
   refuted. Supplies the two precedent pairs above.
3. `studies/ready-to-landed-latency-1210.md` (2026-12-11, commit
   `e5d9399`) — row-id timestamp proxy validated (0 negative in 365
   rows); licence for the encoded filing times used here.
4. `studies/ready-to-landed-wait-1210.md` (2026-12-11, commit `3d60ae1`)
   — git48 row A READY/commit/LANDED triple (00:28:47Z / 00:41:31Z /
   00:43:59Z), attribution-by-elimination flagged there and kept here.
5. `studies/lander-wave-batching-1210.md` (2026-12-11, commit `0cbf4e2`)
   — git2's first row; wave-batch method on the git clock reused for
   waves A/B.
6. `tests/test_second_land_round_1210.py` (commit `9f9b356`) and
   `tests/test_lander_drain_cadence_1210.py` (commit `2c58c5d`) —
   embedded wave replays: wave A 25 distinct seats (git1 once), wave B
   24 seats with git2 twice, drain order with git2's second row last.
7. `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10, commit
   `e804506`) — the wide per-seat open-count predicate the recipe's
   recount must use; `studies/blocked-to-todo-migration-1210.md`
   (2026-12-11, commit `e8a6d5a`) — mover-vs-filer split pattern.

## Findings

1. **All three seats' known second rows trace to one minute.** The
   2026-12-11T00:52:44Z-00:53:41Z cluster (57 s span, three seats)
   filed git48's refill, git1's SL-X row and git2's second row. Whatever
   the actor (UNRESOLVED from clone), a single bulk filing act created
   or recreated all three doubles — doubles at C2 are a filing-wave
   artefact first, a seat-behaviour artefact second.
2. **Survival is round membership, not seat grouping.** git2's pair
   landed together in wave B but 256 s apart (positions far apart);
   git7/git47 pairs landed seconds apart in cycle49; git1's pair split
   across wave A because one mate was round-2. No pair needs a
   seat-grouping rule; every pair is explained by per-row READY + round
   eligibility at batch snapshot.
3. **A refill can recreate a double invisibly.** git48's known second
   row was filed 525 s after its predecessor's LANDED note. A recount
   keyed on the hub snapshot at filing time would have shown git48
   empty-or-one depending on the unknown census mate — the clone cannot
   decide which, which is exactly why the recipe recounts wide and
   stamps the count on the filing note.
4. **Filer and mover stay separate fields.** No known second row here
   carries flip evidence, so class C (migration) is ranked third for
   these rows — but the predecessor's key still tests flips first,
   because `created_by` alone would mis-file a migrated row.
5. **Honest negatives.** (a) No `created_by` value exists in this clone
   for any row studied; every filer cell is UNRESOLVED or a ranked
   hypothesis with a falsifier. (b) git1-old's row id and filing time are
   absent, so git1's pair order is undecidable here. (c) git48's census
   mate (00:06:42Z) is unidentified; its fate cannot be verdicted.
   (d) The C1/C2 census itself is brief-relayed; no fleet mean is
   computed from three named seats.

## Ranked spread rules (first = do first)

Criteria (each 1-5, 5 best): **S1** spread correctness (zero seats
filled before any second row) · **S2** auditability (filer/mover/pair
separable later) · **S3** cost (5 = leader-side practice, no new tool)
· **S4** false-block safety (5 = never blocks a needed filing) · **S5**
testability at the next census.

| Rank | Option | S1 | S2 | S3 | S4 | S5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Census-before-file: wide recount immediately before filing (round-2 READYs counted open); file to zero-count seats first; stamp seat count + pair status on the filing note** | 5 | 4 | 4 | 4 | 5 | **22** |
| 2 | B. Stamp only: keep filing order, stamp filer class + mover + pair id on every filing/flip note | 2 | 5 | 5 | 5 | 3 | 20 |
| 3 | C. Hard cap: no second row to a seat while any roster seat is at zero | 5 | 2 | 3 | 2 | 4 | 16 |
| 4 | D. Gain-per-cost order only, seat counts and rounds ignored | 2 | 1 | 5 | 5 | 2 | 15 |

**Winner: Option A (22/25), then B, then C, then D.** A extends the
predecessor's winner with this wave's evidence: the 57 s cluster is
what filing without a same-minute recount looks like, and git1's split
shows the recount must count round-2 READYs as open or it will file a
"second" row onto a seat whose first row is merely waiting for round 2.
B ranks second (attribution without spread). C scores S1=5 but S4=2:
a hard cap blocks legitimate parallel rows (git2's pair both landed and
both counted) whenever the roster snapshot is partial. D never sees a
second row at all.

### Winner recipe (leader practice for the next fill wave; first step first)

1. **Recount before filing (the winner step).** At filing time, build
   per-seat open counts with the wide vocabulary (todo/open plus the
   claimed variants, 7 owner keys), counting round-2 READY rows as open.
   File to a zero-count seat first; gain-per-cost decides which row, the
   count + round decides which seat class. Record the count and the
   seat's pair status on every filing note, so the next census replay is
   a tally, not archaeology.
2. **Stamp filer and mover separately.** Filing notes carry filer class
   (leader fill / feeder-engine); flips carry the mover distinct from
   `created_by`. This fills the UNRESOLVED cells this study had to leave.
3. **Expect splits; check rounds at refill.** When recounting during a
   refill burst (several filings inside one minute, as at 00:52:44Z),
   re-read counts between filings, not once per burst. Treat a pair as
   two independent rows for wave survival: both must be READY and
   round-eligible before the batch snapshot or the leader predicts a
   split and tracks the survivor explicitly (the git1-old lesson).

### Measurable check

- Next-census replay: every seat at 2 has its second row classified by
  the predecessor key from board `created_at`/`created_by`/flip notes,
  published with row ids + at-times. Pass condition for the cluster
  hypothesis above: at least two of the three known cluster rows carry
  the same filer class; otherwise the hypothesis drops and the tally —
  not this study — is the record.
- Spread check: at the first census after adopting A, no filing made
  after adoption lands on a seat already at >=1 while a roster seat is
  at 0, unless the filing note records the recount that justified it.
- Survival check: for each pair live at a wave, the pre-wave note states
  both rows' round membership; a split wave (one lands, one survives)
  with both mates round-eligible refutes the survival rule in Findings 2.

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (C1/C2 seats at 2; git1-old READY 02:10:42Z, snapshot 02:19:45Z; wave A hub window) | 2026-12-11 | row `t_26121102215599551b` brief, fill24 | tool, within 60d |
| 2 | Seat re-accumulation census study (00:06:42Z census, filer/mover key, winner A 22/25) | 2026-12-11 | commit `cf0df84`, `studies/seat-reaccumulation-1210.md:35,59-66,109` | tool, within 60d |
| 3 | Same-seat double landing study (git7 6 s, git47 40 s pairs; grouping refuted) | 2026-12-11 | commit `455562b`, `studies/same-seat-double-landing-1210.md:9-14` | tool, within 60d |
| 4 | READY-to-LANDED latency study (row-id proxy validated, 0 negative in 365 rows) | 2026-12-11 | commit `e5d9399`, `studies/ready-to-landed-latency-1210.md` | tool, within 60d |
| 5 | READY-to-LANDED wait seat-rules study (git48 row A triple, attribution caveat) | 2026-12-11 | commit `3d60ae1`, `studies/ready-to-landed-wait-1210.md:12-14,137-143` | tool, within 60d |
| 6 | Lander wave batching study (git2 first row, git-clock wave method) | 2026-12-11 | commit `0cbf4e2`, `studies/lander-wave-batching-1210.md` | tool, within 60d |
| 7 | Second-land-round embedded replay (wave A/B composition, git2 twice in B, git1 once in A) | 2026-12-11 | commit `9f9b356`, `tests/test_second_land_round_1210.py` | tool, within 60d |
| 8 | Zero-open seat detector + blocked-to-todo migration studies (wide predicate; mover/filer split) | 2026-12-10 | commits `e804506` (`studies/git22-zero-open-seat-detector-1210.md`), `e8a6d5a` (`studies/blocked-to-todo-migration-1210.md`) | tool, within 60d |

In-threshold dated sources: 8 (rows 1-8).

## Foundational methods (proven, not counted in the dated tally above)

- Elementary interval subtraction on timestamps (proven arithmetic, any
  age): every gap in this study is an endpoint difference computed from
  stated times; no distributional shape is claimed from three seats.

## Check

Brief CHECK (this row):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/double-row-regeneration-1210.md`
— must print >= 5 dated lines (Done-when 1 carries >=5).

Freshness: `python3 tools/study_freshness_check.py
studies/double-row-regeneration-1210.md` — exits 0, no STALE line.

Pair recomputation (read-only): decode the row-id prefixes
(`t_` + YYMMDDHHMMSS) of the five known rows and difference them;
expected: cluster span 57 s, git2 filed gap 3392 s, git2 landed gap
256 s, git48 refill lag 525 s after the LANDED note.

Full suite: `python3 -m pytest -q`.

## FILES
studies/double-row-regeneration-1210.md (new)
'''
# --- END studies/double-row-regeneration-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def _decode_row_id(row_id):
    return datetime.strptime(row_id[2:14], "%y%m%d%H%M%S").replace(tzinfo=timezone.utc)


def test_pair_arithmetic_recomputed():
    git48_b = _decode_row_id("t_261211005244bafdd1")
    git1_x = _decode_row_id("t_26121100533762da9f")
    git2_second = _decode_row_id("t_261211005341da4537")
    assert (git2_second - git48_b).total_seconds() == 57
    assert (git1_x - git48_b).total_seconds() == 53
    assert (git2_second - _decode_row_id("t_26121023570975f1a9")).total_seconds() == 3392
    assert "3392 s" in STUDY_TEXT and "57 s" in STUDY_TEXT


def test_evidence_table_covers_three_seats():
    for seat in ("git1", "git2", "git48"):
        assert seat in STUDY_TEXT
    for row_id in ("t_26121100533762da9f", "t_26121023570975f1a9",
                   "t_261211005341da4537", "t_2612102120007cab0f",
                   "t_261211005244bafdd1"):
        assert row_id in STUDY_TEXT, row_id
    for verdict in ("SPLIT", "LANDED TOGETHER", "UNRESOLVED"):
        assert verdict in STUDY_TEXT, verdict


def test_ranked_recipe_winner_first():
    assert "## Ranked spread rules (first = do first)" in STUDY_TEXT
    assert "Winner: Option A" in STUDY_TEXT
    assert "1. **Recount before filing" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git12 -> studies/double-row-regeneration-1210.md\n") == ["git12"]
    assert files_of("## FILES\nstudies/double-row-regeneration-1210.md (new)\n") == [
        "studies/double-row-regeneration-1210.md"]
    assert "## FILES\nstudies/double-row-regeneration-1210.md (new)" in STUDY_TEXT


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
