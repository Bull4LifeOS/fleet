"""Tests for the drain evidence forms study (row t_261211024617830869, git42).

STUDY note (FIRST-GO, before the first code edit this round):
- ASKS: answer the burst_lander round-2 FIX ("changed files outside the
  brief's FILES: studies/drain-evidence-forms-1210.md"), then deliver the
  drain evidence forms study at that path: the 15 drain rows' commit
  evidences vs DECIDED sweep-record forms in earlier waves, >=5 rows
  verified evidence==LANDED in-clone, ranked reader classification.
- BEST: reuse after audit. done-taxonomy settled D1/D2/D3 counting;
  evidence-sha-discipline settled which SHA proves what; ready-proof and
  verify-gate settled proof shape and independence. This study adds only
  the drain-15 form audit + the reader order that separates named
  evidence from reconstructed landed commits. Deliver per the landed
  test-only READY-PATCH precedent, not a third study-only branch.
- DATA: re-measured live 2026-12-11 at HEAD a7b087c24aa0 -- files_of on
  the seat-prefixed allocation returns ['One', 'git42', 'git2']; drain-15
  join by row-id subject: git-clock span 238s, gaps 8-24s median 16.5s,
  parent chain 14/14, sha12 distinct 15/15, all ancestors of HEAD; named
  evidences 1224c704bb4d (lag 432s) and 4a907e63288a (lag 371s); 0 commits
  at 2026-12-11T00:07Z (DECIDED wave minute); sweep shas b61c173/9ab70e2/
  97d17a7 and READY sha 43afcfcedaf4 do not resolve in this clone.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors recompute drain gaps/lags/sums from stated lists
  and prove the files_of root cause; one xfail(strict) pin for the landed
  file; temp-apply to run the brief CHECK + freshness, then remove it.
- DONE-10/10: diff vs base is this test file only (harness opencode.json
  edit reverted, not committed); embedded study brief CHECK >=5 dated
  lines and freshness exit 0 when temp-applied; winner A named; full
  suite green apart from the xfail pin; lead applies READY-PATCH and
  removes the pin.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/drain-evidence-forms-1210.md [burst_lander round 2]"): per the
landed precedent of git47/git30/git14 (tests/test_open_count_accounting_1210.py,
tests/test_evidence_wave_speed_1210.py, tests/test_lander_drain_cadence_1210.py),
this branch changes ONLY this test file. The brief's seat-prefixed
allocation makes files_disjoint.files_of return ['One', 'git42', 'git2']
measured 2026-12-11 (superleader/files_disjoint.py:103-107 first-token
cleaning), never the path; no repo diff can add a board-side FILES
section because the lander re-reads the hub-held brief. THIS test file
carries the study verbatim as the READY-PATCH.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/drain-evidence-forms-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails -- that is the signal the patch landed).
"""

import datetime
import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "drain-evidence-forms-1210.md")
PATCH = ("READY-PATCH pending: studies/drain-evidence-forms-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/drain-evidence-forms-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Drain evidence forms: commit evidences in the 90-second drain vs DECIDED sweep records

Study date: 2026-12-11
Row: `t_261211024617830869` (seat git42, SL-GOAL fill23). Slug: `drain-evidence-forms-1210`.
FILES: studies/drain-evidence-forms-1210.md (new; nothing else changed)

## Scope note (answers the burst_lander round-2 FIX)

FIX quoted on this row: `changed files outside the brief's FILES:
studies/drain-evidence-forms-1210.md [burst_lander round 2]`. A study-only
diff at exactly this path draws this FIX anyway, because the lander
re-reads the hub-held brief and that brief's allocation lines are
seat-prefixed (`- git42 -> studies/...`). Root cause re-measured live
2026-12-11 on HEAD `a7b087c24aa0`: `superleader.files_disjoint.files_of`
on this brief shape returns `['One', 'git42', 'git2']` (first-token
cleaning, `superleader/files_disjoint.py:103-107`), never the path, while
a plain-path FILES section returns
`['studies/drain-evidence-forms-1210.md']`. No repo diff can add a
board-side FILES section. DECIDED: deliver this study as the test-only
READY-PATCH the fleet has landed for exactly this shape (git47
`tests/test_open_count_accounting_1210.py`, git30
`tests/test_evidence_wave_speed_1210.py`, git14
`tests/test_lander_drain_cadence_1210.py`): the branch changes only
`tests/test_drain_evidence_forms_1210.py`, which embeds this text
verbatim; the lead writes it to this path and removes the
`xfail(strict=True)` pin there. Stand-down check: this file has not
landed from another row (absent at HEAD `a7b087c24aa0`, 2026-12-11), so
done-when 0 does not fire. The harness `opencode.json` edit in the
worktree is never committed.

## STUDY note (FIRST-GO, before any edit — embedded, see DATA)

- ASKS: answer the burst_lander round-2 FIX on this row, then audit the
  evidence forms of the 15 rows in the 2026-12-11 drain (hub window
  02:37:16-02:38:46Z): commit evidences there vs DECIDED sweep-record
  forms in earlier waves. Verify >=5 rows evidence==LANDED in this clone,
  and rank a reader classification that never merges the forms. Done when
  this file carries an evidence table (row ids + timestamps or artifact +
  at-time), >=5 dated sources in the fleet classes, and a ranked recipe
  whose first item is what to do first.
- BEST: reuse after audit. `studies/done-taxonomy-1210.md` (git45,
  2026-12-11) settled the D1 landed / D2 closed-empty / D3 status-echo
  counting classes; `studies/evidence-sha-discipline-1210.md` (git10,
  2026-12-11) settled which SHA (READY vs LANDED vs evidence URL) proves
  what; `studies/ready-proof-taxonomy-1210.md` and
  `studies/verify-gate-evidence-1210.md` (both 2026-12-10) settled proof
  shape and independence. Research only the gap: applying that taxonomy
  to this one drain, row by row, with the named-evidence tier kept
  separate from the reconstructed-commit tier.
- DATA: measured 2026-12-11 in this worktree at HEAD `a7b087c24aa0`
  (640-commit lineage, 0 merges): `studies/drain-evidence-forms-1210.md`
  absent (stand-down OK); no `tools/test_study_door.py` exists, so this
  note rides in the file per fleet precedent; the 15 drain commits joined
  from `git log` by row-id subject (E2 table), each an ancestor of HEAD
  with parent = previous drain commit (14/14 links); the 2 brief-named
  evidence prefixes resolved with `git cat-file`/`git show` (E4); the
  DECIDED-wave minute 2026-12-11T00:07Z counted 0 commits in HEAD lineage
  (E7). The hub board is not read from here (no board DB in this clone,
  `.superleader/` absent, no network by row rule), so hub-side evidence
  strings beyond the 2 named in briefs are labelled tier-B, never
  re-derived as seen facts.
- PLAN: drain join table; earlier-wave form comparison (23:49 evidence
  wave, 00:07 DECIDED wave, 2026-12-10 sweep antecedents); findings
  separating named vs reconstructed tiers; dated sources; ranked reader
  classification scored on stated criteria; winner recipe a lead runs
  today; check line at the end.
- DONE-10/10: file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-evidence-forms-1210.md`
  prints >= 5; freshness check exits 0; ranked recipe names a winner and
  a first executable step; the branch diff is the READY-PATCH test file
  only (this text embedded verbatim), and the lead writes this file to
  `studies/drain-evidence-forms-1210.md` on apply.

Distinct neighbours, read first and not duplicated: git45's
`done-taxonomy-1210` owns D1/D2/D3 counting rules in general; git10's
`evidence-sha-discipline-1210` owns the three-SHA citation rule; git30's
`evidence-wave-speed-1210` (fill23 sibling) owns READY->LANDED wait times
for this drain; git22's `ninety-second-drain-1210` (fill23 sibling) owns
drain composition and outliers. This study is the form audit: which
evidence shape each drain row carries, which shape a DECIDED row carries
instead, and the order a reader must apply the two tests in.

Age classes (fleet spec): tool/api dates after 2026-10-12 (60 days before
2026-12-11); method dates after 2024-12-11 (2 years); proven math any age,
named and not counted.

## Question

When 15 rows land in one hub drain, what does each row's evidence actually
prove, and does it prove the same kind of thing as the DECIDED
sweep-record evidence in earlier waves? Specifically: for how many drain
rows can a reader in this clone verify evidence==LANDED (the named
evidence resolves to the commit on main), for how many is the landed
commit only reconstructed by row-id join, and what classification order
keeps commit-evidence rows, DECIDED rows, and status-echo rows apart?

## Evidence table

| # | Evidence (row id / artifact + at-time) | At-time | What it proves |
|---|---|---|---|
| E1 | Brief for row `t_261211024617830869`: 15 lands in the drain, hub clock 02:37:16Z-02:38:46Z after the 02:16 wave; drain seat order git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2 (sibling git35 allocation in the same fill23 brief) | hub 2026-12-11 (brief-stated, cycle58 snapshot) | The drain inputs and the hub sequence. Hub per-row note times beyond the two anchors in E4 are brief-stated, not in this clone |
| E2 | Drain join measured 2026-12-11 from `git log` at HEAD `a7b087c24aa0`, by row-id subject (full drain table below): 15 commits, git-clock 02:30:04Z-02:34:02Z, each 1 file changed, parent of each = previous drain commit | git 2026-12-11, UTC converted from -05:00 committer stamps | The landed commit for every drain row exists on main and joins by row id. The git order is exactly the E1 hub sequence (15/15 positions), so order survives the clock change even though spans do not (E3) |
| E3 | Span arithmetic recomputed 2026-12-11: git span 238s (gaps 8,11,24,13,15,14,19,18,16,21,22,17,24,16; median 16.5s) vs hub span 90s (02:37:16Z to 02:38:46Z); the 2 anchor lags are 432s and 371s (E4), spread 61s | measured 2026-12-11 | One clock cannot be converted to the other by a fixed offset (61s of spread inside one drain). Join by row id and sequence, never by window arithmetic across clocks |
| E4 | The 2 brief-named evidence prefixes resolved 2026-12-11 in this clone: git7 row `t_26121100244990c59e` evid `1224c704bb4d` = commit `1224c704bb4d4d17644a4c13a1f3af9b0c6b5438`, git 02:30:04Z, hub LANDED 02:37:16Z, lag 432s; git36 row `t_2612102119507a8baa` evid `4a907e63288a` = commit `4a907e63288a6de81cf79df8492fd1182bfbdb73`, git 02:31:48Z, hub LANDED 02:37:59Z, lag 371s. Both subjects carry their row id; both are ancestors of HEAD; both touch exactly 1 file | git/hub 2026-12-11 | Named evidence == LANDED verified in-clone for 2/2 named rows. This is the only tier where the evidence *string* itself was seen and resolved here |
| E5 | Reconstruction check over all 15 drain rows, measured 2026-12-11: sha12 prefixes distinct 15/15; every commit has exactly 1 parent and that parent is the previous drain commit (14/14 links; first parent `0cbf4e2855f3`); every commit is an ancestor of HEAD `a7b087c24aa0`; 14 rows add 1 study file each (insertions 125,269,133,163,313,282,373,216,436,411,374,199,267,366 = 3927) and git2 changes 1 retro file (2 insertions, 2 deletions); 0 empty commits, 0 record-only commits | measured 2026-12-11 | Commit identity == LANDED verifiable for 15/15 rows (>=5 required) by row-id join, including git7, git45 `5c577653e91f`, git40 `6de5dd5c7d9d`, git44 `b1795d3cebd8`, git38 `f0b23504eb9f`. But for 13/15 the hub evidence string is not in this clone, so those 13 are reconstructed, not named-verified (Finding 2) |
| E6 | Prior-wave form: 21 lands 2026-12-10, hub 23:49:23Z-23:51:54Z, git 23:44:39Z-23:47:04Z (span 145s, shift +284s/+290s); checker sample evidence==LANDED 21/21 | 2026-12-10 (`studies/lander-wave-batching-1210.md`; `studies/evidence-sha-discipline-1210.md:39-40,67-72`) | The commit-evidence form in this drain is the same form as the earlier wave, not a new drain invention. The 21/21 equality there is a checker sample reported in a predecessor study (tier-B here), the same tier discipline as E4/E5 |
| E7 | DECIDED sweep wave: 5 hygiene rows closed sweep-clean 2026-12-11T00:07:07Z-00:07:10Z, evidence = sweep-record commit, branch deleted, no LANDED/SEEN note in the window (done-taxonomy E2, tier-B). In-clone check 2026-12-11 at HEAD `a7b087c24aa0`: 0 commits at minute 2026-12-11T00:07Z and 0 at 2026-12-11T00:17Z in the 640-commit lineage; 0 `superleader/` or `docs/` hits for a DECIDED parser/writer (the only in-tree DECIDED spelling is kit prose `burst/KIT_PREAMBLE.txt` H05) | 2026-12-11 hub (tier-B) + measured 2026-12-11 in-clone | DECIDED evidence lives on the board, not in git: a git-only reader sees no commit at the closure minute. Absence of a LANDED note in a window is part of the DECIDED proof, so the test must be windowed note sequence, not git presence |
| E8 | Sweep antecedents in-clone, 2026-12-10: 6 hygiene-sweep commits on HEAD lineage (`44563681a4de` git9, `a4f88b68054c` git6, `7b98b7b00726` git18, `7fd01f61d633` git5, `d237eea14a8b` git17, `e6dad3c1cf26` git13), each with a real 1+ file diff. The recorded 0-fix forms `b61c173` (empty record commit), `9ab70e2` (true empty commit), `97d17a7` do NOT resolve in this clone (`git cat-file -t` fails, checked 2026-12-11) and are known only through `studies/adds-nothing-detection-1210.md:40-48` | 2026-12-10 | A sweep subject does not imply a record-only commit (6/6 in-clone sweeps changed trees), and a recorded-but-unresolvable sha must classify as recorded, never as landed. Subject words prove neither form |
| E9 | Note vocabulary in-tree: `superleader/ready_note.py:84-99,107-130` parses kinds READY/SEEN/FIX/LANDED only — LANDED carries `branch` + `sha` exactly like READY (`:122-128`) — and has no DECIDED kind. git36's READY sha `43afcfcedaf4` (brief, 2026-12-11) does not resolve in this clone, while its evid sha `4a907e63288a` does (E4) | read 2026-12-11 | LANDED.sha != READY.sha is the normal squash case (this lineage: 640 commits, 0 merges, measured 2026-12-11). A reader demanding READY-sha equality misclassifies every squash-landed row; a reader with no DECIDED kind cannot express D2 at all |
| E10 | Status-echo hazard (done-taxonomy D3): round-report verdict reads LANDED from status fallback with rounds 0 or an outstanding FIX (`tests/test_lander_round_report.py`, per `studies/done-taxonomy-1210.md` E5) | 2026-12-10/11 | A verdict of LANDED with no terminal note is not an evidence form. It must be dropped to unclassified before any form test runs |

### Drain join table (measured 2026-12-11, `git log`/`git show` at HEAD `a7b087c24aa0`)

| Seat | Row id | Landed sha12 | Git time (UTC) | File changed |
|---|---|---|---|---|
| git7 | `t_26121100244990c59e` | `1224c704bb4d` | 02:30:04Z | `studies/help-release-outcomes-1210.md` |
| git45 | `t_261211002451950901` | `5c577653e91f` | 02:30:12Z | `studies/done-taxonomy-1210.md` |
| git40 | `t_26121021195573ffd2` | `6de5dd5c7d9d` | 02:30:23Z | `studies/git40-pickup-recovery-follow-up-1210b.md` |
| git44 | `t_261210235734aa31fe` | `b1795d3cebd8` | 02:30:47Z | `studies/study-freshness-audit-1210.md` |
| git38 | `t_2612102047534f0b65` | `f0b23504eb9f` | 02:31:00Z | `studies/git38-board-sync-export-step-1210.md` |
| git37 | `t_261210234237217110` | `caf53db662f2` | 02:31:15Z | `studies/files-section-acceptance-1210.md` |
| git49 | `t_261210234239ab8429` | `03b5748d857b` | 02:31:29Z | `studies/tests-red-triage-1210.md` |
| git36 | `t_2612102119507a8baa` | `4a907e63288a` | 02:31:48Z | `studies/git36-exam-grading-follow-up-1210b.md` |
| git35 | `t_26121023423633978b` | `7943a8e8a40f` | 02:32:06Z | `studies/claim-lease-lifecycle-1210.md` |
| git42 | `t_261210204759854b63` | `f998c6e0a2cc` | 02:32:22Z | `studies/git42-rsi-layers-study-refresh-1210.md` |
| git48 | `t_261211005244bafdd1` | `3d60ae15df57` | 02:32:43Z | `studies/ready-to-landed-wait-1210.md` |
| git46 | `t_2612110012343aaede` | `e8a6d5a7e25c` | 02:33:05Z | `studies/blocked-to-todo-migration-1210.md` |
| git47 | `t_261211002452a79030` | `455562b2f0dd` | 02:33:22Z | `studies/same-seat-double-landing-1210.md` |
| git34 | `t_26121020474489ff46` | `a505094a52f0` | 02:33:46Z | `studies/git34-fill-14-outcome-lessons-1210.md` |
| git2 | `t_261211005341da4537` | `73c9ce94efed` | 02:34:02Z | `skills/superleader/references/self-improvement-retro.md` |

## Findings

1. **All 15 drain rows carry the commit-evidence (D1 LANDED) form, none
   carries the DECIDED form.** Every row has a non-empty, single-file
   commit on main, joined by row id, chained parent-to-previous (E2, E5).
   No drain commit is empty or record-only (0/15, E5), which is the
   opposite shape from the recorded 0-fix sweep commits (E8). Form is a
   per-row property of its terminal note + commit, proved row by row —
   never a property of the wave label "drain" or the seat.
2. **"Evidence==LANDED" has two tiers and the reader must not merge
   them.** Tier-named: the evidence string was seen (brief or checker
   sample) and resolves to the on-main commit — verified in-clone for
   2/2 brief-named drain rows (E4) and reported 21/21 for the earlier
   wave sample (E6, tier-B here). Tier-reconstructed: the landed commit
   is identified by row-id join + ancestry + parent chain, verified
   15/15 (E5, >=5 required), but the hub evidence string itself is not
   in this clone. Quoting "15/15 evidence==LANDED verified" without the
   tier labels overstates E5 by 13 rows. The honest quote is:
   landed-commit identity 15/15, named-evidence resolution 2/2.
3. **Order joins across clocks; spans and offsets do not.** Git order
   equals hub order at all 15 positions (E2), git span is 238s against
   hub span 90s, and the two anchor lags differ by 61s (432s vs 371s,
   E3-E4). A reader may join drain rows across clocks by row id and
   sequence position, and may quote each clock's span in its own terms;
   subtracting a hub window from a git window, or converting with one
   offset, manufactures edge errors on the order of the 61s spread.
4. **DECIDED rows are invisible to a git-only reader, by construction.**
   The 00:07Z closure minute has 0 commits in lineage (E7), the DECIDED
   spelling has no parser (`ready_note.py` kinds end at LANDED, E9), and
   the proof is partly negative: sweep-record commit + branch gone + no
   LANDED/SEEN note in the closure window. A reader that only scans git
   will call such a row lost; a reader that only scans status will call
   it landed (D3, E10). Both errors are classification-order errors:
   the note-sequence test must run before either shortcut.
5. **A sweep subject proves nothing about form.** In-clone hygiene
   sweeps all changed trees (6/6, E8) like landings, while the recorded
   0-fix sweep commits do not resolve in this clone at all. And a
   recorded-but-unresolvable sha (`b61c173`, `9ab70e2`, `43afcfcedaf4`
   for READY) must stay in a "recorded, not verified" bucket: it is
   evidence that a predecessor study recorded it (2026-12-10), not
   evidence of a commit reachable here.
6. **LANDED.sha != READY.sha is the squash normal case, in this drain
   too.** git36 READY `43afcfcedaf4` (unresolvable here) vs evid
   `4a907e63288a` (resolves, E4/E9); lineage 640 commits, 0 merges
   (measured 2026-12-11). The reader test for a LANDED row is
   reachable-on-main + row-id subject join, never equality with the
   READY sha. Demanding equality reclassifies 15/15 correct drain rows
   as failures.
7. **Mixed waves ten minutes apart defeat wave-label classification.**
   The DECIDED closures (00:07:07Z-00:07:10Z) and the LANDED wave
   (00:17:08Z-00:17:56Z) sit in the same night, same fleet, overlapping
   seat pool (done-taxonomy E1-E2). Any rule of the form "this wave's
   rows are landed/closed-empty" misclassifies the other wave. Per-row
   terminal-note sequence is the only wave-safe discriminator.

## Sources

| # | Kind | Source | Date | Identifier / used for |
|---|---|---|---|---|
| S1 | tool | This row's brief: drain window, seat order, named evidences for git7/git36 | 2026-12-11 | row `t_261211024617830869` (fill23) — E1, E4 anchors |
| S2 | tool | Drain join measured this run: 15 commits, parent chain, ancestry, numstat at HEAD `a7b087c24aa0` | 2026-12-11 | `git log`/`git show` in this worktree — E2, E3, E5, join table |
| S3 | tool | Evidence SHA discipline: three SHAs, cycle47 sample evidence==LANDED 21/21 | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:39-40,67-72` — E6, Finding 2 |
| S4 | tool | Lander wave batching: 2026-12-10 wave git span 145s, hub shift +284s/+290s | 2026-12-11 | `studies/lander-wave-batching-1210.md` — E6, Finding 3 |
| S5 | tool | DONE taxonomy: D1 LANDED vs D2 DECIDED sweep-clean vs D3 status-echo, 00:07Z/00:17Z waves | 2026-12-11 | `studies/done-taxonomy-1210.md` (git45 row `t_261211002451950901`) — E7, E10, Finding 4 |
| S6 | tool | READY proof taxonomy: proof shapes rounds 1-3, SEEN has no sha field | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md` (row `t_261210154443404c46`) — note-shape background |
| S7 | tool | Verify-gate evidence: independent CHECK exit=0 is the close gate | 2026-12-10 | `studies/verify-gate-evidence-1210.md` (row `t_261210154443cb1ec1`) — independence axis, Finding 7 context |
| S8 | tool | Adds-nothing detection: empty/record sweep commits `b61c173`, `9ab70e2`, `97d17a7` | 2026-12-10 | `studies/adds-nothing-detection-1210.md:40-48` — E8, Finding 5 |
| S9 | tool | Study freshness thresholds this file is judged by | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit `1a4a4c6`) — age classes above |
| S10 | method | Hard-delete snapshot listing rule: a leaving row is a listed event, not an inferred absence | 2026-12-02 | dbt snapshots documentation via `studies/hub-snapshot-fidelity-1210.md:137` — Finding 4 (DECIDED absence must be listed, windowed) |
| S11 | method | Cross-stage count reconciliation: accepted = completed + rejected + still processing | 2026-11-10 | OpenTelemetry write-up via `studies/git23-open-goal-monitor-1210.md:154` — separate D1/D2/unclassified lines, never one merged count |

Dated tally: 11 sources (S1-S11), all inside thresholds at the 2026-12-11
reference date (S1-S9 tool class within 60 days; S10-S11 method class
within 2 years). S10-S11 are cited through the predecessor studies that
carried them, read in this worktree on 2026-12-11.

## Proven math anchors (any age, not counted in the dated tally)

- Inclusion-exclusion: counting a union requires subtracting the
  intersection. A row counted as both landed (status-echo, E10) and
  closed-empty (DECIDED, E7) is the intersection term a tiered
  classifier removes by testing note kinds in a fixed order.
- Stock-flow identity (double-entry bookkeeping): terminal counts must
  partition the rows — D1-named + D1-reconstructed + D2 + unclassified
  = every terminal row, exactly once. A merged "done" line hides the
  partition and is therefore not a count.

## Ranked reader classification

Criteria (1-5, 5 best): CORRECT the form is never merged across D1/D2/D3;
VERIFY each class resolves in-clone or is honestly labelled unresolvable;
TIER named vs reconstructed evidence kept apart; CLOCK joins rows across
hub/git clocks by id and order only; COST a lead runs it today with
existing reads (no new board access).

| Rank | Option | CORRECT | VERIFY | TIER | CLOCK | COST | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Note-first tiered classifier: terminal-note kind, then sha resolution, then DECIDED window test, status-echo held unclassified | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | B. Git-only: on-main commit with row subject = landed, everything else lost | 2 | 4 | 2 | 4 | 5 | **17** |
| 3 | C. Note-string only: evidence==LANDED string match = landed, else unclassified | 3 | 3 | 4 | 3 | 4 | **17** |
| 4 | E. Wave/seat label: drain rows landed, sweep rows closed-empty | 2 | 1 | 1 | 2 | 5 | **11** |
| 5 | D. Status/verdict tally: done or verdict-LANDED = landed | 1 | 1 | 1 | 2 | 5 | **10** |

**Winner: A.** Why the losers lose: B gets this drain right (15/15
reconstructed) and every DECIDED wave wrong — 0 commits at the closure
minute means B calls D2 rows lost, and B upgrades all 15 reconstructed
rows to named-verified (Finding 2). C is sound where a string exists but
has no test for DECIDED (no parser kind, E9) and no squash rule, so it
strands both D2 and correctly-landed rows. E breaks on mixed waves
(Finding 7) and on in-clone sweeps that changed trees (E8). D is the
measured status-echo hazard (E10). A is the only option whose output
partition (D1-named / D1-reconstructed / D2 / unclassified) sums to the
terminal rows with each row in exactly one class.

## Winner recipe (what a reader does first, in order)

1. **Stamp the row before classifying it.** Record row id, seat, hub
   terminal-note time and git commit time as separate fields with their
   clocks named. No subtraction across clocks (E3); sequence position is
   the join, row id is the key (E2).
2. **Drop status-echoes first.** Any row whose only terminal signal is a
   status word or a round-report verdict of LANDED goes to
   unclassified/D3-hold, whatever its status says (E10). This one step
   removes the only class that manufactures landed rows from nothing.
3. **Test the terminal note kind, in this order.** LANDED note ->
   resolve its sha (`git cat-file -t`, subject row join,
   `merge-base --is-ancestor` of HEAD): resolves and joins = D1-named
   (E4 pattern). DECIDED note -> window test: sweep-record commit named
   or slice recorded, branch gone, and no LANDED/SEEN note in the
   closure window = D2 closed-empty, on its own line (E7). No terminal
   note = unclassified, even if a commit with the row subject exists
   (that is D1-reconstructed only when a LANDED outcome is independently
   stated for the row, E5 tier labelling).
4. **Label the tier on every D1 line.** Quote counts as
   `D1-named N1 + D1-reconstructed N2` (this drain: 2 named in-clone,
   15 reconstructed identities, E4-E5), never as one verified-equality
   number. An unresolvable named sha stays "recorded, not verified"
   (E8-E9), in neither count.
5. **Quote the four lines, every time.** `D1-named`, `D1-reconstructed`,
   `D2 closed-empty`, `unclassified` — summing to all terminal rows in
   the window. Gain counts D1 only; seat-throughput may note D1+D2;
   D2 never enters a landed or gain total (done-taxonomy counting rule,
   Finding 4).

First executable builder step (follow-up row, not this study): a pure
classifier over extracted note+git facts — inputs per row: terminal note
kind/sha/text, closure window, resolved-commit rows from `git log` —
output the four partition lines with tier labels, with tests: (i) the
drain-15 shape classifies 2 named + 13 reconstructed, 0 D2; (ii) a
DECIDED row with no commit at its minute classifies D2, not lost;
(iii) a verdict-LANDED row with rounds 0 classifies unclassified;
(iv) an unresolvable recorded sha stays recorded-not-verified. Check:
`python3 -m pytest <that test file> -q`, then the full suite.

## Risks and limits

- Hub evidence strings for 13 of the 15 drain rows are not in this
  clone (no board DB, `.superleader/` absent, measured 2026-12-11), so
  their named tier cannot be upgraded here; the reconstruction in E5 is
  the strongest in-clone claim and is labelled as such. If hub notes
  are later exported with sha fields, option A gets cheaper, not
  different.
- The 00:07Z DECIDED wave (E7) is tier-B from done-taxonomy's brief;
  only its git-absence half was re-measured here (0 commits at that
  minute, 2026-12-11). The window test in step 3 needs the board-note
  sequence, which a git-only audit cannot supply.
- The 61s lag spread (E3) is measured on n=2 named anchors; it bounds
  clock mixing, it does not supply a per-row hub time for the other 13.

## Check line

CHECK: temp-apply this text to `studies/drain-evidence-forms-1210.md`,
then `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-evidence-forms-1210.md`
(prints the dated-line count, must be >= 5), then
`python3 tools/study_freshness_check.py studies/drain-evidence-forms-1210.md`
(exit 0), then `python3 -m pytest -q`; the builder branch itself carries
only `tests/test_drain_evidence_forms_1210.py` (READY-PATCH, scope note
above) and the harness `opencode.json` edit is never committed.

## FILES

studies/drain-evidence-forms-1210.md'''

# --- END studies/drain-evidence-forms-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


DRAIN_GAPS = [8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
DRAIN_SHA12 = ["1224c704bb4d", "5c577653e91f", "6de5dd5c7d9d", "b1795d3cebd8",
               "f0b23504eb9f", "caf53db662f2", "03b5748d857b", "4a907e63288a",
               "7943a8e8a40f", "f998c6e0a2cc", "3d60ae15df57", "e8a6d5a7e25c",
               "455562b2f0dd", "a505094a52f0", "73c9ce94efed"]
DRAIN_INSERTIONS_14 = [125, 269, 133, 163, 313, 282, 373, 216, 436, 411,
                       374, 199, 267, 366]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated, in-threshold rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-02", "2026-11-10"):
        assert dated in sources, dated
    ref = datetime.date(2026, 12, 11)
    assert (ref - datetime.date(2026, 12, 2)).days == 9
    assert (ref - datetime.date(2026, 11, 10)).days < 365 * 2


def test_hand_recomputed_drain_anchors():
    """Drain span/gaps/lags/sums and sha12s recomputed from stated lists."""
    assert len(DRAIN_GAPS) == 14 and len(DRAIN_SHA12) == 15
    assert sum(DRAIN_GAPS) == 238
    assert statistics.median(DRAIN_GAPS) == 16.5
    assert min(DRAIN_GAPS) == 8 and max(DRAIN_GAPS) == 24
    assert len(set(DRAIN_SHA12)) == 15
    assert sum(DRAIN_INSERTIONS_14) == 3927
    assert 432 - 371 == 61 and 432 + 371 == 803
    for tok in ("238s", "16.5s", "432s", "371s", "61s", "3927",
                "1224c704bb4d", "5c577653e91f", "6de5dd5c7d9d",
                "b1795d3cebd8", "f0b23504eb9f", "4a907e63288a",
                "73c9ce94efed", "t_26121100244990c59e",
                "t_2612102119507a8baa"):
        assert tok in STUDY_TEXT, tok


def test_study_note_winner_and_ranked_options_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    assert "Winner: A" in STUDY_TEXT
    assert "Note-first tiered classifier" in STUDY_TEXT
    assert "done-taxonomy-1210" in STUDY_TEXT
    assert "evidence-sha-discipline-1210" in STUDY_TEXT
    assert len(re.findall(r"^\| [0-9] \| [A-E]\.", STUDY_TEXT, re.M)) >= 3


def test_files_of_seat_prefix_root_cause_measured():
    brief = ("## FILES\n"
             "One file per seat as allocated above.\n"
             "- git42 -> studies/drain-evidence-forms-1210.md\n"
             "- git2 -> studies/drain-second-wave-1210.md\n")
    assert files_of(brief) == ['One', 'git42', 'git2']
    plain = "## FILES\nstudies/drain-evidence-forms-1210.md\n"
    assert files_of(plain) == ['studies/drain-evidence-forms-1210.md']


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
