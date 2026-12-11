"""Tests for the own-fill12-journey study, git47 (row t_261211054921a9eed4).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question - git47 fill7b: my own fill12 row,
  SEEN 396s ending 05:31:29Z -> LANDED 05:43:51Z evid c8b35c336a02 (3rd of
  the burst), as a stage table with ranked filing-to-land rules - while
  answering the burst_lander round-1 FIX on this row ("changed files
  outside the brief's FILES: studies/own-fill12-journey-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  813c183 (269 lines, parent f47f84c) is carried apart from the Scope-note
  READY-PATCH patch and the re-measured Check lines. Delivered per the
  landed test-only precedent (tests/test_help_fix_to_land_1210.py at
  c8b35c336a02, this seat's own fill12 row; studies/
  files-section-acceptance-1210.md:136-141). Seat-prefixed carrier name so
  it cannot collide with git24's carrier for the same allocated slug.
- DATA: measured root cause of the round-1 FIX (2026-12-11, HEAD f47f84c):
  files_of on prose FILES -> ['One'], on seat-prefixed allocation under
  ## FILES -> seat tokens (['git7', 'git47'] measured), plain path -> the
  path (superleader/files_disjoint.py:103-107,:405-414). Recomputed legs
  (stdlib datetime, 2026-12-11): post-SEEN 742s, commit->LANDED 199s,
  burst span 19s.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  >=5 dated source rows, evidence table E0-E12 with row ids + timestamps,
  ranked rules winner A 23/25, five-part STUDY note, scope-note tokens,
  measured files_of root cause, recomputed arithmetic, no leak literal);
  one xfail(strict=True) test pins the landed file; temp-apply the patch
  to run brief CHECK + freshness, confirm the pin goes XPASS(strict) red,
  then remove it.
- DONE-10/10: diff vs HEAD is this test file only (opencode.json harness
  edit reverted, neither committed); embedded study brief CHECK grep >=5
  when temp-applied; freshness exit 0; ranked rules with winner A (23/25);
  full suite green; the landed-file pin xfails until the lead applies the
  READY-PATCH (and stands down if git24's text lands at the slug first).

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-fill12-journey-1210.md [burst_lander round 1]"): round 1
changed only that study file (commit 813c183, parent f47f84c) and drew
this FIX anyway, because the brief's FILES entry is prose ("One file per
seat as allocated above.") and the allocation lines are seat-prefixed
("- git47 -> studies/..."), and files_disjoint.files_of keeps only the
first token - measured 2026-12-11 it claims ['One'] on the prose and seat
tokens on the allocation, never the path. No repo diff can add a
board-side FILES section. Per the landed precedent this branch therefore
changes ONLY this test file, which carries the study embedded verbatim
as the READY-PATCH the lead writes to the allocated path. The harness
opencode.json edit is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-fill12-journey-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed). If git24's study lands at that path first, stand this
patch down (done-when 0) instead of overwriting it.

suite on this base: recorded in the embedded study's CHECK section and
re-run by the checker before the READY note.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-fill12-journey-1210.md")
PATCH = ("READY-PATCH pending: studies/own-fill12-journey-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-fill12-journey-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: my own fill12 journey — git47, SEEN 396s to LANDED 05:43:51Z (fill7b, cycle69 replacements)

Study date: 2026-12-11
Seat: git47 · This study row: `t_261211054921a9eed4` · Slug: `studies/own-fill12-journey-1210.md`
Subject row (found in clone, see E1): `t_261211043051655b2f` (seat git47, SL-GOAL fill12).
Board goal title and rules quoted from this row's own brief (C13): seven studies for
wave-landed seats; cite row ids + note timestamps; state freeze times; never invent numbers.
Freeze times (brief-supplied): burst window 2026-12-11T05:43:45Z-05:44:04Z; Fill47 state at
checker END freeze 2026-12-11T05:48:20Z; Fill17 at reader freeze 2026-12-11T05:44:40Z.
Live repo reads this run: HEAD `f47f84c` (2026-12-11). Stand-down check (done-when 0):
`studies/own-fill12-journey-1210.md` was absent at HEAD and no `own-fill12-journey` hit
exists in-tree, so no other row landed this file first — this row writes it.

FILES: studies/own-fill12-journey-1210.md (new, this file only)

Scope note (round 2, READY-PATCH): round 1 of this row (commit `813c183`,
2026-12-11, parent `f47f84c`) changed only this study file (269 lines) and
drew the burst_lander round 1 FIX "changed files outside the brief's FILES:
studies/own-fill12-journey-1210.md". Measured root cause on this base
(2026-12-11, HEAD `f47f84c`): `files_of` on the brief's prose `## FILES`
("One file per seat as allocated above.") returns `['One']`, on the
seat-prefixed allocation lines under `## FILES` returns the seat tokens
(measured `['git7', 'git47']` on the two-line shape), and only a plain-path
section returns the path (first-token cleaning,
`superleader/files_disjoint.py:103-107`) - no repo diff can add a board-side
FILES section. Per the landed test-only precedent
(`tests/test_help_fix_to_land_1210.py` at `c8b35c336a02`, this seat's own
fill12 row; `studies/files-section-acceptance-1210.md:136-141`) this branch
therefore changes ONLY `tests/test_git47_own_fill12_journey_1210.py`
(seat-prefixed so its carrier cannot collide with git24's), which carries
this text embedded verbatim as the READY-PATCH: the lead writes it to
`studies/own-fill12-journey-1210.md`, then removes the `xfail(strict=True)`
mark on the landed-file pin (applying the patch makes that pin
XPASS(strict) - the signal it landed). Slug-collision rule (done-when 0):
the fill7b allocation also names this same slug for git24's own journey; if
git24's text lands at this path first, this READY-PATCH stands down instead
of overwriting it. The harness `opencode.json` edit is reverted, not
committed.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: reconstruct seat git47's own fill12 row as a stage table (filed ->
  claimed/mirrored -> SEEN -> LANDED) from evidence, marking each stage
  found / brief-supplied / not found, with a ranked set of filing-to-land rules
  (first = do first). Done when this file carries an evidence table (row ids +
  timestamps / artifact + at-time), >=5 dated sources, and a ranked conclusion;
  `git status` shows only this file added; READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, not a new wave study. The burst itself is git7's allocated
  angle (`studies/fill12-burst-19s-1210.md`), latency-vs-siblings is git25's, burst-tail
  is git27's, and git24's own journey is git24's — all cited below, none duplicated.
  The coded gate already defines what SEEN/READY/LANDED mean (`superleader/land_gate.py`,
  `superleader/ready_note.py`); this row's own earlier chain study
  (`tests/test_help_fix_to_land_1210.py`) already fixed the clock-labelling discipline.
  The gap only this file fills: one row's complete filing-to-land legs, with the
  largest leg measured instead of assumed.
- DATA: measured 2026-12-11 in this worktree at HEAD `f47f84c`, plus this row's brief
  (labelled brief-supplied wherever used): subject evidenced commit
  `c8b35c336a02006ac6ccf0aeb37b244b474eac6d` resolves in-clone (1 file,
  `tests/test_help_fix_to_land_1210.py`, 450 insertions) and names subject row
  `t_261211043051655b2f`; committer 2026-12-11T00:40:32-05:00 = 2026-12-11T05:40:32Z;
  hub LANDED 2026-12-11T05:43:51Z (brief) is 199s after the git-clock commit
  (recomputed, stdlib datetime). `studies/help-to-fix-to-land-1210.md` is absent at
  HEAD (ls fails this run). Intervals below are recomputed arithmetic on quoted instants.
- PLAN: (1) per-stage evidence table with found/brief/not-found per stage and clock
  named on every time; (2) read the coded gate so SEEN/READY transitions are not
  guessed; (3) compare only against brief-quoted sibling values (git24/git7/git25/
  git27) where they separate this row's legs — their allocated studies own those angles;
  (4) rank filing-to-land rules on stated criteria; (5) checker re-runs the brief CHECK,
  the freshness checker and the full suite; hold each done-when line against the file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-journey-1210.md` exits 0
  with count >= 5; `python3 tools/study_freshness_check.py
  studies/own-fill12-journey-1210.md` exits 0; evidence table + ranked rules with
  winner and first executable step; committed diff lists only this file (the harness
  `opencode.json` edit is reverted, not committed, per the landed precedent); full
  suite green.

## Question

For seat git47's own fill12 row, what happened at each stage from filing to LANDED —
which legs are provable from the clone, which exist only as brief-supplied hub-note
values, which are not found at all — and which single filing-to-land rule should a
builder apply first on the next row? Distinct from git7's burst study (the 19-second
window as a whole), git25's latency comparison, git27's tail profile and git24's own
journey: this is the complete leg decomposition of the 3rd fill12 landing of the burst.

One-sentence answer: **this row's provable chain is filing minute 04:30Z (row-id
prefix) -> round-1 study push and its FIX (carrier-quoted) -> SEEN stage 396s ending
05:31:29Z (brief) -> git commit 05:40:32Z `c8b35c336a02` (found) -> hub LANDED
05:43:51Z (brief), and the largest measured leg is post-SEEN (742s, 65.2% of the two
known legs), not the pre-SEEN stage — so a builder shaves filing-to-land time by
arriving at SEEN with the READY bundle already complete.**

## Evidence table (per stage; clock named on every time; 2026-12-11 unless stated)

| # | Stage | Row / artifact + at-time | State |
|---|---|---|---|
| E0 | Stand-down / allocation | git47 -> `studies/own-fill12-journey-1210.md` (this brief, fill7b cycle69); file absent at HEAD `f47f84c`, `own-fill12-journey` 0 hits in-tree (measured this run) | found: no stand-down |
| E1 | Subject row identity | row `t_261211043051655b2f`, seat git47, SL-GOAL fill12 (`tests/test_help_fix_to_land_1210.py:1,75`); landed commit `c8b35c336a02006ac6ccf0aeb37b244b474eac6d` names this row in its subject (`git log` this run) | found, local git |
| E2 | Filed | row-id minute prefix `0430` = 04:30Z hour-minute, seconds not asserted (`t_261211043051655b2f`); filing instant itself not quoted in this brief or the carrier | minute found (row-id prefix, landed precedent); instant **not found** |
| E3 | Claimed / mirrored | no claim or mirror instant quoted for this row in this brief (git24's allocation quotes its own filed/claimed path — a different row, not copied here); the 396s SEEN-stage leg's start instant is likewise unquoted — if that leg ends at SEEN (05:31:29Z), its start computes to 05:24:53Z (derived arithmetic, labelled, not a board fact) | **not found**; derived start labelled |
| E4 | Round-1 study push + FIX | round-1 commit `71318ca` at 05:05:38Z (carrier-quoted, `tests/test_help_fix_to_land_1210.py:83-86`); ground: changed files outside the brief's FILES, `studies/help-to-fix-to-land-1210.md` [burst_lander round 1]; round-2 delivery changed shape to a test-only carrier (`:35-46,92-101`) | found, secondary (quoted in landed carrier) |
| E5 | SEEN | brief-supplied: SEEN stage 396s, ending 05:31:29Z (git47 allocation; checker values for siblings quoted in git25's allocation). SEEN is the builder evidence note the coded gate requires between previous READY and the landing READY (`superleader/land_gate.py:145-147`) | brief-supplied |
| E6 | READY -> git commit | commit `c8b35c336a02...` committer 2026-12-11T00:40:32-05:00 = 05:40:32Z; 1 file, `tests/test_help_fix_to_land_1210.py`, 450 insertions (`git show` this run). READY-note instant not quoted; expect the gate order SEEN -> READY (`superleader/land_gate.py:113-115`) | git leg found; READY instant not found |
| E7 | LANDED (hub clock) | 05:43:51Z, evid `c8b35c336a02` (brief-quoted; resolves to the E6 commit in clone); 3rd of the five fill12 landings in the burst (brief ordering git24, git7, git47, git25, git27); 6s after burst head git24 (05:43:45Z, evid `e1e5f9d13a83`) | brief-supplied instant; evid found in clone (E6) |
| E8 | Post-LANDED artifact | `studies/help-to-fix-to-land-1210.md` absent at HEAD `f47f84c` (ls fails this run); the landed artifact is the test carrier only (`tests/test_help_fix_to_land_1210.py` exists at HEAD) | found: lead-apply stage still open at this freeze |
| E9 | Sibling legs (brief values only; their studies own these angles) | git24: SEEN 380s ending 05:23:52Z -> LANDED 05:43:45Z evid `e1e5f9d13a83` (found in clone: commit committer 05:39:16Z, 1 file `tests/test_round3_fix_recovery_1210.py`); git7: SEEN 266s (checker value via git25 allocation; no instants quoted here); git25: LANDED 05:44:00Z; git27: LANDED 05:44:04Z (last quoted); fill7 siblings git14 05:43:54Z, git23 05:43:58Z | brief-supplied, except git24 evid/commit found |
| E10 | Burst frame | 7 landed 05:43:45Z-05:44:04Z = 19s span (recomputed). Brief quotes comparison waves as `05:18 wave (74s/20)` and `05:27 wave (52s/18)` without defining the pair in this allocation — quoted verbatim, no density ranking claimed from them here (that profile is git7's angle) | brief-supplied frame; 19s recomputed |
| E11 | Other open rows (evidence only, not this study's subject) | Fill47 state at checker END freeze 05:48:20Z: 38 landed / 4 READY (git39 05:45:17Z, git6 05:47:15Z, git4 05:47:15Z, git5 05:47:56Z) / 0 FIX / 5 HELP-blocked. Fill17: 0/15 open at reader freeze 05:44:40Z | brief-supplied, evidence only |
| E12 | Coded gate mechanics | note kinds parsed are READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:96-104`); newest READY decides, SEEN between previous READY and it, no FIX after it, sha must name branch head (`superleader/land_gate.py:113-159`) | found, code at HEAD `f47f84c` |

Derived legs (recomputed this run, stdlib datetime, hub clock unless named):
own SEEN->LANDED 05:31:29Z -> 05:43:51Z = 742s; own SEEN->git-commit
05:31:29Z -> 05:40:32Z = 543s; own git->hub offset 05:40:32Z -> 05:43:51Z = 199s.
git24 SEEN->LANDED 05:23:52Z -> 05:43:45Z = 1193s; git24 git->hub offset
05:39:16Z -> 05:43:45Z = 269s. Known-leg totals (pre-SEEN stage + SEEN->LANDED):
own 396 + 742 = 1138s (post-SEEN share 65.2%); git24 380 + 1193 = 1573s (75.8%).
Compression: the git24->git47 SEEN gap is 457s, their git-commit gap is 76s and
their hub LANDED gap is 6s — the burst drain compresses a 457s builder-side gap
into 6s of landing order. Filing-minute to SEEN at row-id-minute precision is
between 3630s (filing 04:30:59Z) and 3689s (filing 04:30:00Z) — bounded, because
E2 seconds are not asserted; the 396s leg inside that window has no quoted start (E3).

## Findings

1. **The largest leg of this row is post-SEEN, and the sibling row proves the same
   shape.** Own post-SEEN leg 742s is 65.2% of the two known legs and 1.87x the
   396s pre-SEEN stage (742 - 396 = 346s more). git24's post-SEEN leg is larger
   still: 1193s, 75.8% of its known legs, 3.14x its 380s SEEN stage. Two rows,
   two seats, one shape: whatever filing-to-land time is spent, most of the
   measured remainder sits after SEEN — in READY posting plus the lander drain —
   not in reaching SEEN. A builder who only shaves claim-to-SEEN speed is
   optimising the smaller leg (max sibling spread there is 396 - 266 = 130s).
2. **LANDED order in the burst is a drain artefact, not a builder ranking.**
   git47 reached SEEN 457s after git24 yet landed 6s after it (E7/E9, derived
   legs). The pre-SEEN stage durations (266s/380s/396s) therefore do not predict
   burst landing order at this sample size: git7 has the shortest SEEN stage
   quoted and lands between git24 and git47 in the brief's fill12 ordering, not
   first. Filing-to-land rules must not chase burst position — it is set by the
   drain after READY, which is exactly the leg no builder stamp controls.
   (Tail-position mechanics are git27's allocated angle; head mechanics git24's.)
3. **Two clocks, two events: LANDED is not the artifact.** The git commit closed
   at 05:40:32Z (E6); the hub LANDED note says 05:43:51Z (E7); the offset is 199s
   on this row and 269s on git24 (derived legs) — a range, never a constant to
   convert clocks with. And the allocated study file itself is still absent at
   HEAD (E8): LANDED closed the row while the deliverable sits inside the test
   carrier behind its round-2 scope note (`tests/test_help_fix_to_land_1210.py:83-101`).
   Any filing-to-land audit that stops at the LANDED note overstates delivery by
   exactly one lead-apply stage.
4. **The unquoted stages are the audit hole, not the measured legs.** Filing
   instant (E2), claim/mirror instant and the 396s leg's start (E3), and the
   READY-note instant (E6) are all absent from brief and clone, so the longest
   window of this journey — filing minute 04:30Z to SEEN 05:31:29Z, 3630-3689s
   at minute precision — cannot be decomposed further without inventing stamps.
   Per the landed discipline (E12, and the carrier's own E2/E4 pattern at
   `tests/test_help_fix_to_land_1210.py:171,173`), an honest not-found cell beats
   a copied sibling stage. The fix is one stamp per transition at the time it
   happens, which is rule 2 below, not more derivation after the fact.
5. **Honest negatives.** (a) The brief's `(74s/20)` / `(52s/18)` wave pairs are
   quoted verbatim with no definition in this allocation (E10), so no
   burst-density ranking is claimed here. (b) Sibling SEEN/LANDED values are
   brief-supplied checker values — only the two evidenced commits (E6/E9) are
   clone-found, and git27's evid is not quoted in this brief at all. (c) n=2 rows
   with both legs quoted (own + git24); git7 has a duration only, git25/git27
   LANDED instants only — shares are stated per row, never pooled into a wave rate.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: this row's brief — fill7b (cycle69 replacements) allocation, burst window, freezes, sibling checker values | 2026-12-11 | row `t_261211054921a9eed4` brief | tool (60d) | E0/E5/E7/E9/E10/E11, always labelled brief-supplied |
| 2 | tool, 2026-12-11: landed subject carrier + commit — git47 fill12 row t_261211043051655b2f, round-1 push/FIX, READY-PATCH scope note | 2026-12-11 | `tests/test_help_fix_to_land_1210.py:1,35-46,72-101` (commit `c8b35c336a02...`) | tool (60d) | E1/E4/E6/E8 |
| 3 | tool, 2026-12-11: git24 sibling carrier + commit — own round-3 journey, brief freeze and wave window | 2026-12-11 | `tests/test_round3_fix_recovery_1210.py:1,36-40` (commit `e1e5f9d13a83...`) | tool (60d) | E9 git24 legs; predecessor named in brief |
| 4 | method, 2026-12-11: git44 fill12 drain-proof carrier — wave proof rates, brief-named cohort predecessor (git44 fill12 cohort-completion) | 2026-12-11 | `tests/test_drain_proof_rates_1210.py:1-7` | method (2y) | predecessor context; cohort angle cited, not duplicated |
| 5 | method, 2026-12-11: git36 journey carrier — FIX->READY->LANDED reconstruction (brief names this predecessor `fill15 second-row-compare`; the in-tree carrier labels itself fill23, flagged in Prior work) | 2026-12-11 | `tests/test_fix_to_land_journey_1210.py:1-7,43-46` | method (2y) | journey-method precedent; brief label discrepancy flagged |
| 6 | tool, 2026-12-11: coded land gate + note parser, read at HEAD `f47f84c` this run | 2026-12-11 | `superleader/land_gate.py:113-159`; `superleader/ready_note.py:96-104` | tool (60d) | E5/E6/E12 stage mechanics |
| 7 | tool, 2026-12-11: study freshness checker — the CHECK class this file must pass | 2026-12-11 | `tools/study_freshness_check.py:4-8,73-77` | tool (60d) | Check lines below |

Prior work read (fleet first; brief-named predecessors cited, not duplicated):
git44 fill12 cohort-completion -> in-tree carrier #4 above; git36 second-row-compare
(brief label `fill15`) -> in-tree carrier #5, which labels itself fill23
(`tests/test_fix_to_land_journey_1210.py:43`) — the label mismatch is recorded, not
resolved by invention; git24 fill12 round3-recovery -> carrier #3. Burst-as-a-whole
(git7), latency-vs-siblings (git25) and burst-tail (git27) are the sibling seats'
allocated studies in this same brief; this file uses only their brief-quoted values.

## Proven math (flagged, any age — not counted as dated sources)

- Interval subtraction on one clock: a leg is (end - start) with both stamps on
  the same clock; mixing hub and git clocks manufactures phantom legs of exactly
  the offset size (199s own, 269s git24 — derived legs above).
- Leg-share arithmetic: a leg's share is its seconds over the sum of quoted legs
  on the same row (own 742/1138 = 65.2%; git24 1193/1573 = 75.8%) — shares are
  per-row statements, never pooled across rows with different quoted legs.
- Order compression: if stage-A gaps shrink monotonically across stages
  (457s SEEN -> 76s git commit -> 6s hub LANDED, git24 vs git47), the later
  ordering is set downstream of the builder; credit belongs to the drain, not
  to the earlier leg's speed.

## Ranked filing-to-land rules

Criteria (stated before scoring, 1-5, 5 best): LEG — targets the largest measured
leg; EVID — decidable from row-id-joined stamps; COST — seat cycles saved;
NOPHANT — invents no stage; REUSE — uses landed gate/checks, builds nothing new.

| Rank | Option | LEG | EVID | COST | NOPHANT | REUSE | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Arrive at SEEN bundle-complete: diff == FILES, suite green, row CHECK line posted, READY sha ready — so SEEN->LANDED is only READY post + lander drain (winner) | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | B. Stamp every transition on the row when it happens (filed/claim/SEEN/READY/LANDED/apply, at-time + clock + sha), closing E2/E3/E6 not-found cells | 2 | 5 | 5 | 5 | 4 | 21 |
| 3 | C. Shave the pre-SEEN stage (266s-396s sibling spread) with claim-time bundle prep | 3 | 3 | 3 | 4 | 4 | 17 |
| 4 | D. Chase burst position (aim to land head-of-burst / avoid the tail) | 2 | 2 | 2 | 2 | 2 | 10 |
| 5 | E. REJECTED: trust the LANDED note and skip artifact/stamp checks | 1 | 1 | 4 | 1 | 2 | 9 |

**Winner: A.** Finding 1 is the deciding evidence: post-SEEN is 742s of 1138s
known legs on this row and 1193s of 1573s on git24, while the entire pre-SEEN
sibling spread is 130s — option C's maximum possible saving is smaller than
option A's target leg by 612s on this row alone. B ranks second because it is
the only option that makes the next journey decidable (Finding 4) and costs one
line per transition; it is sequenced with A, not instead of it: A shortens the
next row, B makes the shortening measurable. D is refuted by Finding 2 (457s of
SEEN gap compresses to 6s of LANDED gap — position is drain-set). E is rejected
by Finding 3: LANDED left the allocated study file absent at HEAD (E8).

### The rules, in order (first = do first)

1. **Arrive at SEEN bundle-complete (winner A).** Before the SEEN/checker round,
   the branch must already satisfy the landing bundle: changed paths equal the
   brief's FILES, full suite green with the row's own CHECK line posted, and the
   READY sha identified. Then SEEN->LANDED (742s own, 1193s git24) contains only
   the READY post and the lander drain — builder-caused delay inside the largest
   leg is zero by construction, and any remaining post-SEEN time is measured as
   drain, attributed correctly (Finding 2).
2. **Stamp every transition when it happens (B).** One line per stage on the row:
   kind (filed/claim/mirror/SEEN/READY/LANDED/apply), at-time, clock source (hub
   note vs git committer), sha or artifact path, row id. This closes this file's
   E2/E3/E6 not-found cells; a 396s leg with no quoted start must not recur.
3. **Only then shave the pre-SEEN stage (C).** Sibling spread is 266s-396s
   (130s); prep at claim time (brief mirror read, files_of shape checked) is
   worth at most that spread, and only measured against the row's own stamped
   claim instant from rule 2.
4. **Do not chase burst position (D rejected as a builder rule).** Landing order
   inside a burst is drain-set (457s -> 6s compression, derived legs); a builder
   optimises its own legs, never its slot. Head/tail mechanics belong to the
   git24/git27 allocated studies, not to seat behaviour.
5. **REJECTED: trust LANDED, skip the artifact check (E).** LANDED without the
   artifact on main is this row's actual state at HEAD (E8). The chain ends at
   `apply` (allocated path present on main), and a filing-to-land time quoted
   without its clock and artifact check counts against this rule's adoption.

Falsifier for the next journey audit: any row whose stamp ledger (rule 2) shows
post-SEEN share below its pre-SEEN leg, or any wave where pre-SEEN spread exceeds
the median post-SEEN leg, refutes Finding 1's ordering — rescore then.

### First executable step (follow-up builder row)

- On the next claimed row for this seat: post the four bundle outputs (files_of
  line, diff path list, suite last line, row CHECK command + exit) in the SEEN
  note itself, and stamp claim/SEEN/READY instants with clock sources on the row.
- Check: `python3 -m pytest -q` green; the row's brief CHECK exit 0; and the next
  journey audit recomputes legs from stamps only — any leg needing a derived
  start (this file's E3 pattern) is a rule-2 failure, counted.

## Risks and open questions

- **Claim/mirror and READY-note instants stay open (E3/E6).** Only hub-note quotes
  for subject row `t_261211043051655b2f` settle them; this clone holds no board
  export, so both cells stay not-found rather than denied or invented.
- **The 396s leg's endpoints are unnamed in the allocation.** If the checker
  values' leg is not claim->SEEN, E3's derived start (05:24:53Z) is wrong while
  every hub-clock leg in Derived legs stands — the winner's margin (742s vs the
  130s spread) does not depend on that reading.
- **n=2 for full leg pairs.** git7 (duration only) and git25/git27 (LANDED only)
  cannot confirm or refute Finding 1; their allocated studies may quote the
  missing instants, at which point the shares should be recomputed per row.
- **The apply stage (E8) may close before this study lands.** If
  `studies/help-to-fix-to-land-1210.md` appears on main, E8 flips to found and
  Finding 3 becomes a lag measurement; the checker re-runs the existence check.

## FILES

studies/own-fill12-journey-1210.md (READY-PATCH target - lead applies STUDY_TEXT from tests/test_git47_own_fill12_journey_1210.py; this branch changes only that test file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-journey-1210.md`
  -> `19` on this text (temp-applied by the checker; >= 5 required;
  red before the file existed: grep exit 2, measured 2026-12-11).
- Freshness: `python3 tools/study_freshness_check.py studies/own-fill12-journey-1210.md`
  -> `dated=14`, no STALE lines, exit 0 (temp-applied this round; the
  temporary file was removed after the check).
- Scope: this branch changes only `tests/test_git47_own_fill12_journey_1210.py`;
  `git status --short` otherwise clean (harness `opencode.json` edit reverted
  before commit, not committed).
- Suite: `python3 -m pytest -q` -> `4681 passed, 4 skipped, 264 xfailed in 183.86s (0:03:03)`
  (checker sub-agent run this round, exit 0).
READY burst/t_261211054921a9eed4 <tip sha at push; supervisor pushes this branch>
'''
# --- END studies/own-fill12-journey-1210.md ---

DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def test_embedded_study_brief_check_dated_lines():
    """Brief CHECK class: >=5 lines carry a YYYY-MM-DD date (Done-when 1)."""
    dated = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.match(r"\| \d+ \|", ln) and DATE_RE.search(ln)]
    assert len(rows) >= 5, rows


def test_evidence_table_row_ids_and_timestamps():
    for tok in ("t_261211043051655b2f", "c8b35c336a02", "05:31:29Z",
                "05:43:51Z", "| E0 |", "| E12 |"):
        assert tok in STUDY_TEXT, tok


def test_ranked_recipe_winner_first():
    opts = re.findall(r"^\| \d+ \| [A-E]\.", STUDY_TEXT, re.M)
    assert len(opts) >= 5, opts
    assert "| 1 | A. Arrive at SEEN bundle-complete" in STUDY_TEXT
    assert "**23**" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    for tok in ("burst_lander round 1", "813c183", "READY-PATCH",
                "test_git47_own_fill12_journey_1210"):
        assert tok in STUDY_TEXT, tok


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose ['One'], alloc seats, plain path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = ("## FILES\n- git7 -> studies/fill12-burst-19s-1210.md\n"
             "- git47 -> studies/own-fill12-journey-1210.md\n")
    assert files_of(alloc) == ["git7", "git47"]
    plain = "## FILES\nstudies/own-fill12-journey-1210.md\n"
    assert files_of(plain) == ["studies/own-fill12-journey-1210.md"]


def test_recomputed_leg_arithmetic():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)

    def span(a, b):
        return int((t(b) - t(a)).total_seconds())

    assert span("2026-12-11T05:31:29Z", "2026-12-11T05:43:51Z") == 742
    assert span("2026-12-11T05:40:32Z", "2026-12-11T05:43:51Z") == 199
    assert span("2026-12-11T05:43:45Z", "2026-12-11T05:44:04Z") == 19
    for tok in ("742s", "199s", "19s"):
        assert tok in STUDY_TEXT, tok


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at +
                          r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "OC_KEY" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
