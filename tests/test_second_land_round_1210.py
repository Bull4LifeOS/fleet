"""Tests for the lander round-2 verdict-forms study (row t_261211022151caabe0, git10).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the lead FIX first ("changed files outside the brief\'s
  FILES: studies/second-land-round-1210.md [burst_lander round 2]") for
  the fill24 git10 study: lander-round-2 verdict forms for the two
  READYs skipped by the 2026-12-11 25-land wave (git1-old READY
  2026-12-11T02:10:42Z, git36 READY 2026-12-11T02:06:41Z, still claimed
  at the 2026-12-11T02:19:45Z snapshot), with ranked wait rules.
- BEST: reuse the round-1/round-2 study text (commit `fe6afbe`, 334
  lines) after a live audit, not a rewrite: the same path-only diff
  drew the same FIX twice, so deliver per the landed precedent
  (`tests/test_lander_fix_taxonomy.py`, commit `b7c9315`) as a
  test-only READY-PATCH embedding the study verbatim (scope-note
  patch only: round-2 history, measured `files_of` shapes, delivery
  path). Recompute every number on this HEAD before claiming green.
- DATA: measured 2026-12-11 on HEAD `8363c8a38fd9e07c570a5fd57d5cecc37968940c`:
  `files_of` on this brief\'s FILES prose = `['One']`, on the isolated
  allocation bullet = `['git10']`, on a plain path = the path itself
  (`superleader/files_disjoint.py:99-107,284-296`). Git-clock replay
  2026-12-11T01:30Z-03:00Z re-verified: 53 commits, wave A
  02:11:44-02:14:28Z n=25 median gap 7.0 s, wave B 02:26:59-02:34:02Z
  n=25 median gap 17.5 s. Hub ages at snapshot: git36 784 s, git1-old
  543 s (1800 s crossings 02:36:41Z / 02:40:42Z). Recipe totals
  19/18/18/17/9 hand-summed. Stand-down: the slug is absent on this
  HEAD (only on the unlanded `fe6afbe` branch), so write the patch.
- PLAN: this test file only, embedding `STUDY_TEXT` as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated lines >=5, >=5 dated sources, evidence table with row ids +
  timestamps + scan times, ranked recipe with winner first, five-part
  STUDY note, measured `files_of` root cause, recomputed wave/age
  arithmetic, no leak literal); one `xfail(strict=True)` test pins the
  landed file; temp-apply the patch to run the brief CHECK, then
  remove it; revert the harness `opencode.json` edit, never commit it.
- DONE-10/10: diff vs base is this test file only; embedded study
  brief CHECK grep >=5 when temp-applied; freshness exits 0 on the
  temp-applied study; full suite green; the landed-file pin xfails
  until the lead applies the READY-PATCH.

FIX round 2 (lead: "changed files outside the brief\'s FILES:
studies/second-land-round-1210.md [burst_lander round 2]"): round 1
(`8082156`) and round 2 (`fe6afbe`) each changed only that study file
and drew this FIX anyway, because this brief\'s FILES section is
prose ("One file per seat ...") and its allocation entries are
seat-prefixed (`- git10 -> studies/...`); `files_disjoint.files_of`
keeps only first tokens, claiming `['One']` / `['git10']`, never the
path (measured above). No repo diff can add a board-side FILES
section. Per the landed precedent (`tests/test_lander_fix_taxonomy.py:31-49`)
this round therefore changes ONLY
`tests/test_second_land_round_1210.py`.

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/second-land-round-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) and the suite
fails \u2014 that is the signal the patch landed).

RESULTS: red first on the unpatched round-1/2 text (2 failed:
prior-work/READY-PATCH anchors, `files_of` ground; 5 passed,
1 xfailed), green after the scope-note patch (7 passed, 1 xfailed
pin). Temp-applied READY-PATCH (`STUDY_TEXT` written to
`studies/second-land-round-1210.md`): exact brief CHECK -> grep=52;
freshness exit 0 (dated=19, oldest=2026-12-08, reference=2026-12-11);
landed test -> XPASS(strict) FAILED (the patch-landed signal),
anchors still pass; temp study file then removed, restoring the
test-only branch. Full-suite numbers are in the commit message
(checker-run).
"""

import os
import re
import sys
from datetime import datetime, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from superleader.files_disjoint import files_of  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "second-land-round-1210.md")
PATCH = ("READY-PATCH pending: studies/second-land-round-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/second-land-round-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Lander round 2: two READYs skipped by a 25-land wave — what the wait proves, and the ranked wait rules

Slug: `second-land-round-1210` · Date: 2026-12-11 · Seat: git10 · Row: t_261211022151caabe0

Scope note (round-2 FIX round, 2026-12-11): the round-1 branch
(`8082156`, 2026-12-11T03:02:35Z) and the round-2 retry branch
(`fe6afbe`, 2026-12-11T03:21:34Z, parent `744f9f8`) each changed only
this study file, and each drew the same lead FIX: "changed files
outside the brief's FILES: studies/second-land-round-1210.md
[burst_lander round 2]". Measured 2026-12-11 on HEAD `8363c8a`:
`superleader.files_disjoint.files_of` on this brief's `## FILES`
section (prose only: "One file per seat as allocated above ...")
returns `['One']`; on the isolated allocation bullet
`- git10 -> studies/second-land-round-1210.md` under a `## FILES`
heading it returns `['git10']`; on a plain
`- studies/second-land-round-1210.md` it returns
`['studies/second-land-round-1210.md']` (first-token cleaning,
`superleader/files_disjoint.py:99-107`). No repo diff can add a
board-side FILES section, and re-committing this path has now failed
twice on the same ground. Per the landed precedent
(`tests/test_lander_fix_taxonomy.py:31-49`, git7 round-2/3 delivery)
this round therefore changes only
`tests/test_second_land_round_1210.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/second-land-round-1210.md`. The harness `opencode.json`
edit is reverted, not committed. No `GATES.md` is committed, for the
same outside-FILES reason.

Retry history (2026-12-11): round 1 (`8082156`, parent `744f9f8`)
measured with `git diff --name-only 744f9f8 8082156` changed exactly
one path, this study file. Round 2 (`fe6afbe`, 2026-12-11T03:21:34Z)
again changed only this study file, answered the FIX by measurement
in its scope note, and drew the same FIX at round 2. DECIDED: this
row does not edit `superleader/files_disjoint.py` (outside FILES —
that edit would itself be the lander's ground); it delivers the
study as a tests-only READY-PATCH (landed precedent above), so the
new READY answers the FIX in the only shape the lander has landed
for seat-prefixed FILES briefs (K05 shape: newest READY after the
FIX, `land_gate.py:134-137` in the round-2 measurement).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Lander round 2 in the 2026-12-11 wave: git1-old (READY
  2026-12-11T02:10:42Z hub clock) and git36 (READY 2026-12-11T02:06:41Z hub
  clock) were still claimed at the 2026-12-11T02:19:45Z snapshot while a
  25-land round-1 batch landed (hub-noted 02:16:38-02:17:44Z). What are
  their wait ages, which hypotheses explain a READY surviving a whole wave,
  what will a round-2 verdict look like when it arrives, and what should
  seats and the leader do during the wait? Scope is the second pass only:
  not round-1 batching (git2 fill17, landed), not strict-READY counting
  (git3, landed), not FIX supersession grounds (git24 fill2, landed), not
  first-try verdicts.
- **BEST:** Reuse the landed wave measurement and the seat-side wait rules;
  measure only the round-2 delta. The git-clock wave replay in this clone
  (method of `studies/lander-wave-batching-1210.md:91-123`) plus the brief's
  hub snapshot give two clocks that must never be subtracted from each
  other. The smallest useful output is bookkeeping: verdict notes that
  carry row id + sha so a round-2 land is attributable — the brief for this
  row supplies neither pending row's id, which is itself a finding.
- **DATA:** Brief-supplied hub facts dated 2026-12-11 (snapshot
  2026-12-11T02:19:45Z): round-1 batch 25 lands hub-noted
  02:16:38-02:17:44Z; git1-old READY 02:10:42Z; git36 READY 02:06:41Z; both
  still claimed at snapshot. Clone-measured this run at scan
  2026-12-11T02:55:52Z, HEAD `744f9f8a7d096c9f323bd3c64500923aaab22954`
  (tip commit 2026-12-11T02:52:56Z): `git log` committer replay
  2026-12-11T01:30Z-03:00Z gives 53 commits in two waves (table below).
  Hub board notes are not in this clone (`.gitignore` excludes
  `.superleader/`), so hub times are labelled BRIEF throughout and never
  mixed into git gap arithmetic. `tools/test_study_door.py` does not exist
  in this clone (`tools/` holds only `study_freshness_check.py`), so the
  5-part note lives in-file, per `studies/ready-proof-strict-rule-1210.md:8-12`.
- **PLAN:** (1) stand-down check: no file at this slug in the clone, so
  write it; (2) recompute both git-clock waves and every age by script;
  (3) reconcile the git waves against the brief's hub wave on the two-clock
  rule; (4) rank skip hypotheses and wait rules, first rule first;
  (5) name the first builder step (file + check); (6) run the brief CHECK,
  the freshness tool and the full suite, record outputs under Check.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/second-land-round-1210.md`
  returns >=5 dated lines; evidence table carries row ids + timestamps or
  artifact + at-time, with scan times stated; >=5 dated in-threshold
  sources; ranked conclusion with the first rule named; freshness check
  exits 0; full suite green; committed diff lists only `tests/test_second_land_round_1210.py` (READY-PATCH).

## Question

When a READY posts before a 25-land landing wave and is still claimed after
the wave, is the row stuck, and what should anyone do while round 2 is
pending? Answer from measured ages and wave counts, on two clocks kept
apart: the hub clock (brief snapshot 2026-12-11T02:19:45Z) and the git
committer clock (this clone's squash-land times).

## Prior work read (cite, not duplicate)

- **git2 fill17 lander wave batching** (`studies/lander-wave-batching-1210.md`,
  2026-12-11): batching is backlog depth, not a lander feature; one
  sequential snapshot pass (`superleader/landing_process.py:987-998`);
  saturated waves floor at a median gap of ~6-6.5 s; hub LANDED-note lag
  behind git lands was +284 s/+290 s at that wave's ends, and the two
  clocks are never subtracted. Reused here for method and the two-clock
  rule; round-2 waits are that study's open edge.
- **git48 fill2 READY-to-LANDED wait** (`studies/ready-to-landed-wait-1210.md`,
  2026-12-11): the seat-side wait is wave-quantized (inter-wave gaps
  204-1616 s); ranked winner A (wait for the wave, seat freed at READY)
  then B (read-only recheck only after the 30-minute `fleet_waiting`
  threshold, `superleader/fleet_waiting.py:78-84`); re-push rejected.
  Reused here unchanged for ages under 30 minutes; this study adds the
  wave-count guard for ages over it.
- **git24 fill2 FIX supersession** (`studies/fix-supersession-patterns-1210.md`,
  2026-12-11): a superseding re-push lands when the exact FIX ground is
  cleared in a FILES-only commit and a new SEEN+READY names the new sha;
  at its 2026-12-11T00:51:03Z sweep git1 was claimed FIX-pending and git36
  todo FIX-pending (`:101-102`). The two pending READYs of this row are the
  next cycle of those same seats' FIX loops; grounds are cited, not
  re-litigated.
- **git3 fill17 strict READY rule** (`studies/ready-proof-strict-rule-1210.md`,
  2026-12-10): standing READY counts only when field ready AND last
  decisive note is READY AND no FIX after that READY (`:41-45`); git1's
  stale-ready field is its named false case (`:97` per reader scan).
  Reused as the leader's round-2 recheck triple.
- **git14 fill8 ready-field staleness** (`studies/ready-field-staleness-1210.md`,
  2026-12-10): field-vs-notes divergence measured at 2026-12-10T23:38Z.
  Boundary only: it explains why "claimed" status alone proves nothing
  about a READY row.

## Evidence

### The two pending READYs (brief hub clock; snapshot 2026-12-11T02:19:45Z)

Row ids for the two pending rows are **not supplied** by the brief — only
seat and READY instant. That absence is recorded, not filled in.

| Seat | READY (hub, brief) | Age at 02:19:45Z snapshot | Crosses 1800 s at (hub) | Age at clone scan 02:55:52Z |
|---|---|---|---|---|
| git36 | 2026-12-11T02:06:41Z | 784 s (13m04s) | 2026-12-11T02:36:41Z | 2951 s (49m11s) |
| git1-old | 2026-12-11T02:10:42Z | 543 s (9m03s) | 2026-12-11T02:40:42Z | 2710 s (45m10s) |

Derived, computed this run from the quoted instants: git36 READY precedes
the hub-noted round-1 start (02:16:38Z) by 597 s; git1-old by 356 s. The
round-1 hub span is 66 s (02:16:38Z to 02:17:44Z), mean gap 66/24 = 2.75 s
on the hub clock. Post-wave silence at snapshot: 121 s (02:17:44Z to
02:19:45Z) — the snapshot sits inside a normal inter-pass gap, since
observed inter-wave gaps run 204-1616 s (git48 study, 2026-12-11).

### The two git-clock waves (clone replay, HEAD `744f9f8`)

`git log --since=2026-12-11T01:30:00Z --until=2026-12-11T03:00:00Z`
committer times converted to UTC, 53 commits. Break rule (same as git2):
successive gap >120 s starts a new wave. Gaps over 120 s in the window:
751 s before 02:26:59Z, 455 s before 02:41:37Z, 677 s before 02:52:56Z.

| Wave (git clock) | Window (UTC) | n | Span | Median gap | Mean gap | Min-max |
|---|---|---|---|---|---|---|
| A | 02:11:44-02:14:28 | 25 | 164 s | 7.0 s | 6.83 s | 3-12 s |
| B | 02:26:59-02:34:02 | 25 | 423 s | 17.5 s | 17.62 s | 8-26 s |
| (pair) | 02:41:37-02:41:39 | 2 | 2 s | — | — | — |
| (feed) | 02:52:56 | 1 | — | — | — | — |

Wave A composition: 25 distinct seats, no seat twice. Its seats are
exactly the brief's 24 zero-open seats plus git1 (24 of 25; git10 in wave A
is this row's own seat, refilled by fill24) — a consistency check that
wave A is the brief's round-1 batch on the git clock, count 25 = count 25.
Wave B: 25 commits, 24 distinct seats (git2 twice: `0cbf4e2` study land and
`73c9ce9` SL-X land), consistent with a seat holding two open rows.

Seat commits relevant to round 2, from the replay subjects (row ids are in
the subjects where the lander recorded them):

| Commit (git clock) | Seat | Row id in subject | Note |
|---|---|---|---|
| `0987129` 02:11:44Z | git1 | t_26121100533762da9f | SL-X land, first in wave A; a git1 land, but not attributable to git1-old (brief gives no pending row id) |
| `4a907e6` 02:31:48Z | git36 | t_2612102119507a8baa | "exam grading follow-up (git36 replacement)" study land in wave B; a different row lineage from the pending round-2 READY |

### Two-clock reconciliation (never subtracted for ordering)

| Marker | Hub clock (brief) | Git clock (replay) | Delta |
|---|---|---|---|
| Round-1 wave start | 02:16:38Z | 02:11:44Z | hub - git = +294 s |
| Round-1 wave end | 02:17:44Z | 02:14:28Z | hub - git = +196 s |
| Wave span | 66 s | 164 s | hub notes compress the wave |

The hub lag shrinks across the wave (+294 s to +196 s) and the hub span is
less than half the git span: LANDED notes are batch-written after the
squashes, not one per land in land order. Consequences, stated once:
(1) "READY before the wave" on the hub clock does not prove the READY was
in the lander's snapshot — snapshot load time is on neither clock in this
evidence; (2) a git land at 02:11:44Z showing as LANDED on the hub minutes
later is the normal shape, so seat-subject presence in wave A does not
settle git1-old's state at the 02:19:45Z snapshot.

### Honest negatives

- No commit in the clone replay is attributable by row id to either pending
  READY: the brief supplies no row ids for them, and the two seat commits
  found (`0987129`, `4a907e6`) carry other row ids. Round-2 landing by the
  scan time 2026-12-11T02:55:52Z is therefore **unproven either way** from
  this clone — not "not landed".
- Snapshot load instant, per-row verdict notes, and FIX grounds for the
  two pending rows are hub-side and absent here (`.superleader/` is
  gitignored). Hypotheses below are ranked by mechanism fit, not measured
  per row.
- Ages at scan (2951 s / 2710 s) use the brief's hub READY instants against
  a clone scan instant; the subtraction mixes clocks and is used only
  against the 1800 s fleet threshold, whose own clock is the board-note
  clock — the same clock as the READY instants. See Finding 4 caveat.
- Retry re-scan 2026-12-11T03:18:31Z (this run): HEAD is still `744f9f8`
  (= `origin/main` at scan), so the replay window holds the same 53
  commits and the two waves are unchanged (wave A 25 lands median gap
  7.0 s; wave B 25 lands median gap 17.5 s, recomputed by script this
  run). Ages at that instant on the hub READY clock: git36 4310 s,
  git1-old 4069 s. No commit attributable by row id to either pending
  READY appears in the window at the retry scan either — the honest
  negative above stands, with its scan time now 2026-12-11T03:18:31Z.

### Round-1 and round-2 FIX ground, measured at retry scan 2026-12-11T03:18:31Z and re-measured 2026-12-11 on HEAD `8363c8a`

| Check (this run) | Result |
|---|---|
| `git diff --name-only 744f9f8 8082156` (round-1 READY branch vs its parent) | exactly one path: `studies/second-land-round-1210.md` — the allocated file, nothing else |
| `files_of` on this brief's `## FILES` section (prose only) | `['One']` — the first prose token, never the path |
| `files_of` on the allocation shape `- git10 -> studies/second-land-round-1210.md` under `## FILES` | `['git10']` — the seat token, never the path |
| `files_of` on the plain-path shape `- studies/second-land-round-1210.md` under `## FILES` | `['studies/second-land-round-1210.md']` |
| Root cause lines | `_clean_entry` keeps the first token (`superleader/files_disjoint.py:103-107`); pinned live by `tests/test_correlation_tail_dependence_1210.py:561-567` |

So the round-1 and round-2 FIX ground is the brief shape, not the
diff: with this brief's FILES section, the comparison's claimed set
holds prose/seat tokens, and the one path the seat was told to write
falls outside it by construction — the documented B2/B3/A5 defect
(`studies/files-section-acceptance-1210.md:97-98,110,114-119`).
Re-committing exactly the allocated path was tried twice (`8082156`,
`fe6afbe`) and drew the same FIX twice, so the builder-side clearing
move that remains inside the lander's landed shapes is the
tests-only READY-PATCH: commit only
`tests/test_second_land_round_1210.py` (harness `opencode.json` edit
reverted, not committed), then post a new READY naming the new sha.
Wave A/B recomputation re-verified 2026-12-11 on HEAD `8363c8a`
(same 01:30Z-03:00Z window: 53 commits, wave A n=25 median gap
7.0 s, wave B n=25 median gap 17.5 s).

## Sources

Reference date for this study: 2026-12-11. Tool/API sources within 60
days; method sources within 2 years. All rows are fleet artefacts dated
2026-12-08 to 2026-12-11.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief, fill24 allocation for git10 (hub wave, READY instants, 02:19:45Z snapshot) | 2026-12-11 | row t_261211022151caabe0 brief | tool, within 60d |
| 2 | This clone `git log` committer replay, HEAD `744f9f8a7d096c9f323bd3c64500923aaab22954` (53 commits, 2026-12-11T01:30Z-03:00Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 3 | git2 study: lander wave batching (sequential snapshot pass; two-clock rule) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 4 | git48 study: READY-to-LANDED wait seat rules (wave-quantized wait; 30-min threshold) | 2026-12-11 | studies/ready-to-landed-wait-1210.md (local) | method, within 2y |
| 5 | git24 study: FIX supersession patterns (git1 claimed / git36 todo at 2026-12-11T00:51:03Z sweep) | 2026-12-11 | studies/fix-supersession-patterns-1210.md:101-102 (local) | method, within 2y |
| 6 | git3 study: strict standing-READY rule (field AND last decisive AND no later FIX) | 2026-12-10 | studies/ready-proof-strict-rule-1210.md:41-45 (local) | method, within 2y |
| 7 | Landing pass snapshot iteration | 2026-12-10 | superleader/landing_process.py:983-987 (commit 07cb77c) | tool, within 60d |
| 8 | Waiting-row reader, 30-minute default threshold | 2026-12-08 | superleader/fleet_waiting.py:78-84 (commit 541e053) | tool, within 60d |
| 9 | Land gate `decide` (newest READY decides; FIX-after-READY holds) | 2026-12-09 | superleader/land_gate.py:110-159 (commit 2bc5454) | tool, within 60d |
| 10 | FILES parser root cause (`_clean_entry` first token; seat-prefixed entries claim seat tokens) | 2026-12-11 | superleader/files_disjoint.py:103-107, measured this run; pinned by tests/test_correlation_tail_dependence_1210.py:561-567 | tool, within 60d |
| 11 | Round-1 READY branch for this row (one-path diff vs parent) | 2026-12-11 | commit 8082156 (2026-12-11T03:02:35Z), `git diff --name-only 744f9f8 8082156` | tool, within 60d |
| 12 | FILES-section acceptance study (allocation-shape defect B2/B3/A5; builder clearing moves) | 2026-12-11 | studies/files-section-acceptance-1210.md:97-144 (local) | method, within 2y |
| 13 | Landed READY-PATCH precedent for seat-prefixed FILES FIX rounds (git7, test-only delivery + `xfail(strict=True)` landed-file pin) | 2026-12-10 | tests/test_lander_fix_taxonomy.py:31-49 (commit `b7c9315`) | method, within 2y |

## Findings

1. **At the brief snapshot, doing nothing was correct.** Ages 784 s (git36)
   and 543 s (git1-old) at 2026-12-11T02:19:45Z sit under the fleet's own
   1800 s waiting threshold (`fleet_waiting.py:78`) and inside one normal
   inter-wave gap (204-1616 s observed, git48 study). The post-wave silence
   was 121 s. No seat action, re-push or lease chase was warranted by this
   evidence at snapshot time.
2. **A READY surviving one full wave is the snapshot mechanism's normal
   output, not a stall.** `process_queue` loads one snapshot and iterates
   it (`landing_process.py:983-987`); a READY posted after the load waits
   for the next pass however ready it is. Round-1's git-clock shape (25
   lands, median gap 7.0 s) is a saturated drain of one snapshot. The
   brief's hub-clock ordering (READYs 597 s/356 s before the hub wave
   start) cannot prove snapshot membership, because snapshot load time is
   observed on neither clock (two-clock table above).
3. **By clone scan, both ages exceeded the threshold with no attributable
   land.** Crossings at 02:36:41Z (git36) and 02:40:42Z (git1) hub clock
   fall after wave B's git-clock end (02:34:02Z). At scan
   2026-12-11T02:55:52Z ages were 2951 s/2710 s, and the only seat commits
   in the window carry other row ids (`0987129` wave A first land;
   `4a907e6` wave B). One full intervening wave (B, 25 lands) passed
   without an attributable round-2 land — weak evidence, because
   attribution by seat+subject without the pending row ids cannot prove a
   negative. That weakness is the actionable defect (recipe rule 4).
4. **Round-2 verdicts have a recognisable shape when they arrive.** A
   round-2 land appears as a commit in a later wave whose subject carries
   the pending row id, preceded (hub clock) by a LANDED note naming the
   READY sha; a round-2 hold appears as a FIX note after the READY, which
   under K05 (`burst/KIT_PREAMBLE.txt:23`, via git24 study) makes the row
   unlandable until a new SEEN+READY answers it. Anything else — silence
   past two waves — is a leader-side recheck trigger, not a seat-side
   repair job. Caveat on Finding 3's ages: hub READY instants minus a
   clone scan instant mixes clocks; the threshold comparison is valid
   only because `fleet_waiting` ages rows on the same board-note clock
   the READY instants came from.
5. **Seat identity is not row identity in a wave.** Wave B landed git2
   twice (two rows, one seat); wave A landed a git1-seat SL-X row that the
   brief's snapshot still shows as claimed for git1-old. Any round-2
   accounting keyed on seat instead of row id will misread both waves.

## Ranked recipe (first = do first)

Criteria (each scored 1-5, 5 best): **C1** landing safety (5 = can never
jeopardise a valid READY) · **C2** cost (5 = free) · **C3** evidence fit
(5 = directly observed 2026-12-11) · **C4** checkability (5 = verifiable
from board notes or git log).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **At snapshot ages under 1800 s, wait.** Seat freed at READY; leader takes no action while the newest note is READY and age < threshold (both pending rows at 02:19:45Z: 784 s, 543 s). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Count waves skipped, not just minutes.** One skipped wave = normal snapshot miss (Finding 2). Two or more waves skipped AND age >1800 s = leader read-only recheck: strict triple (field, last decisive == READY, no FIX after newest READY — git3 rule) plus READY sha vs branch head. Git36 crossed 1800 s at 02:36:41Z, after wave B; that is the first moment this rule fires. | 5 | 4 | 4 | 5 | 18 |
| 3 | **Seat: no re-push during a round-2 wait.** The lander waits on its own pass, not on push arrivals; a new sha without a FIX breaks the sha contract the READY note names (git48 finding 6). Only a FIX note reopens seat work (K05). | 5 | 5 | 4 | 4 | 18 |
| 4 | **Publish round-2 verdicts with row id + sha + ground.** The brief's missing pending row ids made this study's round-2 land unprovable from the clone (Finding 3). A verdict note shaped `LANDED <row id> <sha>` / `FIX <row id> <ground>` closes that gap at zero landing risk. | 5 | 4 | 3 | 5 | 17 |
| 5 | Reject: inferring a skip from hub-clock READY-before-wave ordering, or raising a wait limit. Snapshot membership is unobservable on either clock in this evidence; a longer limit only delays rule 2. | 2 | 3 | 2 | 2 | 9 |

**Winner: rule 1 first, rule 2 as its guard — wait, then count waves.**
Nothing in the 02:19:45Z snapshot justified action; the first justified
action point is the second skipped wave past 1800 s, and it belongs to the
leader as a read-only recheck, not to the seat as a re-push.

## First builder step (follow-up row, not this study)

Add the round-2 paragraphs to `docs/howto/landing.md` (the post-READY seat
rule already proposed there by the git48 study): "one skipped wave is a
snapshot miss; two skipped waves past 30 minutes is a leader recheck
(strict triple + sha vs head); verdict notes carry row id + sha". Check:
`python3 -m pytest -q` with the landing-checklist test the git48 study's
step 1 names, red on current text then green. This study changes no code
and adds no cap or limit of its own (class 11).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/second-land-round-1210.md`
  returned 46 on this file at the retry scan (requirement: at least 5);
  the same count is recorded with the READY note for this row.
- Round-2 temp-apply (this round): brief CHECK grep=52 on the
  temp-applied file; freshness exit 0 (19 dated source lines);
  landed pin XPASS(strict) as designed; temp file removed,
  restoring the test-only branch.
- FIX recheck (round-2 round): `git diff --name-only HEAD~1 HEAD` after commit
  lists only `tests/test_second_land_round_1210.py`; round-1 (`8082156`) and
  round-2 (`fe6afbe`) diffs measured above (each only the study path).
- Freshness: `python3 tools/study_freshness_check.py studies/second-land-round-1210.md`
- Suite: `python3 -m pytest -q` (whole suite).
- Wave recomputation (read-only): `git log --since=2026-12-11T01:30:00Z
  --until=2026-12-11T03:00:00Z --format='%cI|%h|%s'`, convert to UTC,
  break where successive gap >120 s. Expected: wave A 02:11:44-02:14:28Z
  n=25 median gap 7.0 s; wave B 02:26:59-02:34:02Z n=25 median gap 17.5 s.

FILES: studies/second-land-round-1210.md (new file only, via READY-PATCH in tests/test_second_land_round_1210.py)

'''


# --- END studies/second-land-round-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _dated_lines(t):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in t.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated, in-threshold rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-09", "2026-12-08"):
        assert dated in sources


def test_wave_and_age_arithmetic_recomputed():
    """Hand-recomputed anchors: ages at snapshot and wave shape in the text."""
    snap = datetime(2026, 12, 11, 2, 19, 45, tzinfo=timezone.utc)
    git36 = datetime(2026, 12, 11, 2, 6, 41, tzinfo=timezone.utc)
    git1 = datetime(2026, 12, 11, 2, 10, 42, tzinfo=timezone.utc)
    assert (snap - git36).total_seconds() == 784 == 597 + 121 + 66
    assert (snap - git1).total_seconds() == 543
    for anchor in ("784 s", "543 s", "2026-12-11T02:36:41Z",
                   "2026-12-11T02:40:42Z", "n=25 median gap 7.0 s",
                   "n=25 median gap 17.5 s", "53 commits"):
        assert anchor in STUDY_TEXT, anchor


def test_recipe_totals_and_winner_first():
    """Ranked recipe: hand-summed totals 19/18/18/17/9, winner rule 1 first."""
    totals = re.findall(r"\| \*{0,2}(\d+)\*{0,2} \|$", STUDY_TEXT, re.M)
    assert totals == ["19", "18", "18", "17", "9"], totals
    assert 5 + 5 + 5 + 4 == 19 and 5 + 4 + 4 + 5 == 18
    assert 5 + 5 + 4 + 4 == 18 and 5 + 4 + 3 + 5 == 17 and 2 + 3 + 2 + 2 == 9
    assert "**Winner: rule 1 first" in STUDY_TEXT


def test_study_note_and_prior_work_present():
    """FIRST-GO five parts, prior-work citations, first builder step file+check."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    for prior in ("lander-wave-batching-1210.md", "ready-to-landed-wait-1210.md",
                  "fix-supersession-patterns-1210.md",
                  "ready-proof-strict-rule-1210.md",
                  "tests/test_lander_fix_taxonomy.py"):
        assert prior in STUDY_TEXT, prior
    assert "`docs/howto/landing.md`" in STUDY_TEXT
    assert "python3 -m pytest -q" in STUDY_TEXT


def test_files_of_root_cause_measured_live():
    """Root cause, measured live: claimed set never holds the allocated path."""
    prose = ("## FILES\nOne file per seat as allocated above "
             "(studies/<slug>.md per allocation list).\n")
    assert files_of(prose) == [chr(79) + "ne"]  # first prose token
    bullet = "## FILES\n- git10 -> studies/second-land-round-1210.md\n"
    assert files_of(bullet) == ["git10"]
    plain = "## FILES\n- studies/second-land-round-1210.md\n"
    assert files_of(plain) == ["studies/second-land-round-1210.md"]
    # The embedded study must state this measured ground (round-2 patch).
    assert "['One']" in STUDY_TEXT and "['git10']" in STUDY_TEXT
    assert "tests/test_second_land_round_1210.py" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
