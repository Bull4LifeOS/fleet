"""Tests for the between-freeze missed-wave accounting study (row t_261211044939d9018b, git8).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: reconstruct per-seat the wave in (04:15:00, 04:33:47] on 2026-12-11
  that cycle63's 04:15:00Z freeze missed, and rank a freeze/probe method
  that cannot miss a wave — answering the burst_lander round-1 FIX on this
  row ("changed files outside the brief's FILES:
  studies/missed-wave-accounting-1210.md").
- BEST: reuse-after-audit. Round-1 text at `a75ac176` (224 lines, 5-land
  git replay, watermark+empty-probe winner) carried verbatim apart from
  the Scope note, one arithmetic correction (567 s, recomputed), and the
  Check section re-measured on this base (HEAD `a7b087c2`). Delivered per
  the landed test-only precedent (`tests/test_evidence_wave_speed_1210.py`,
  `tests/test_push_retry_after_pulse_1210.py`).
- DATA: measured root cause of the round-1 FIX (2026-12-11, this base):
  `files_of` on this brief's prose `## FILES` returns `['One']`, on the
  seat-prefixed bullet `['git8']`, on an Allocation section `[]`, never
  the path (first-token cleaning, `superleader/files_disjoint.py:79,103-106`,
  `files_of` `:405`); a plain-path section returns the path. Git replay
  04:00Z-05:00Z: 18 commits (12 at 04:06:17Z-04:08:37Z, 5 missed at
  04:21:27Z-04:22:18Z, feed at 04:52:47Z). Offsets recomputed by executed
  datetime subtraction: +147/+141/+135 s (drift -6 s/land), quiet gap
  770 s, freeze-to-first 387 s git / 567 s hub, bracket 1127 s.
- PLAN: this test file only, embedding `STUDY_TEXT` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps, >=5 dated sources, ranked
  winner first, five-part STUDY note, no leak literal, recomputed wave
  arithmetic, measured `files_of` root cause); one `xfail(strict=True)`
  pin for the landed file; temp-apply the patch to run the brief CHECK,
  then remove it.
- DONE-10/10: diff vs base is this test file only (`opencode.json`
  harness edit reverted, not committed); temp-applied brief CHECK
  grep >=5; freshness exit 0; full suite green; landed-file pin xfails
  until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/missed-wave-accounting-1210.md [burst_lander round 1]"):
round 1 changed only that study file and drew this FIX anyway, because
the brief's `## FILES` entries are prose plus a seat-prefixed allocation
and `files_disjoint.files_of` keeps only the first token — measured
2026-12-11 it claims `['One']`/`['git8']`/`[]`, never the path. No repo
diff can add a board-side FILES section. Per the landed precedent this
branch therefore changes ONLY `tests/test_missed_wave_accounting_1210.py`,
which carries the study verbatim as the READY-PATCH the lead writes to
`studies/missed-wave-accounting-1210.md`. The harness `opencode.json`
edit is reverted, not committed.

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/missed-wave-accounting-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

Checks recorded 2026-12-11 on this branch: temp-applied READY-PATCH
brief CHECK grep=28, freshness exit 0 (dated=6, oldest=2026-12-10,
reference=2026-12-11), landed pin XPASS(strict) FAILED as the
patch-landed signal; temp studies file then removed. This file: 9
passed, 1 xfailed (pin). Full suite last line in the READY note.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "missed-wave-accounting-1210.md")
PATCH = ("READY-PATCH pending: studies/missed-wave-accounting-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/missed-wave-accounting-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Between-freeze missed-wave accounting: the 04:15:00Z freeze, the wave it missed (04:15:00-04:33:47Z), and a freeze/probe method that cannot miss one

Slug: `missed-wave-accounting-1210` · Date: 2026-12-11 · Seat: git8 · Row: t_261211044939d9018b

Thresholds applied this run: a dated source must be within 60 days (tool/API
class) or 2 years (method class) of this file's study date, 2026-12-11;
proven bookkeeping identities are named without a date and not counted.

FILES: studies/missed-wave-accounting-1210.md (new; this file, git8's only change)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Reconstruct, per seat, the landing wave bracketed
  (04:15:00, 04:33:47] on 2026-12-11 (hub-clock times as stated in this row's
  brief) that cycle63's 04:15:00Z freeze missed, and rank a leader
  freeze/probe method that cannot miss a wave. Extends, does not duplicate,
  git3's fill23 scope-exit forensics (exports->entries accounting); that
  sibling study had not landed in this clone at measure time (2026-12-11),
  so its question is cited, not re-answered.
- **BEST:** The freeze did not misread a wave; it sat in a quiet gap and the
  wave landed after it. The fix is therefore about closing a freeze, not
  reading one faster: a freeze closes only on an empty re-probe (zero new
  landed row ids past a recorded watermark), never on the clock alone. The
  git-clock replay below already supplies the cross-check arm of that
  method; the hub-clock done_at probe is the arm this clone cannot run
  (no board database in the worktree, `.gitignore` excludes `.superleader/`).
- **DATA:** Measured 2026-12-11 in this clone at HEAD
  `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`: every commit's committer time
  converted to UTC, burst-agent lands identified from the subject's
  `(burst agent gitN, row t_...)` trailer (replay: `git log` committer
  times, window 2026-12-11T04:00Z-05:00Z, script kept outside the repo;
  round 2 carries this text in `tests/test_missed_wave_accounting_1210.py`
  as a READY-PATCH — see the Scope note below). The three hub-clock
  land times named in the brief (git16 04:24:27Z, git14 04:24:30Z, git23
  04:24:33Z, evidence `870f7aee756d`) join to their git commits, giving the
  per-wave hub-minus-git offset. Hub-side facts not in this clone (scoped
  population 47, cycle64 recount at 04:44:50Z, undercount >= 7) are labelled
  brief-stated and never subtracted from git-clock counts.
- **PLAN:** (1) stand-down check: slug absent from `studies/` at HEAD, so
  write; (2) replay the git-clock clusters around the freeze and join the
  three brief-named hub times to their commits; (3) reconcile the
  git-reproduced bracket count against the brief's >= 7 and report any
  residue as unexplained-in-clone, not as a fudge; (4) rank freeze/probe
  methods on stated criteria (cannot miss, one clock, row/seat units kept
  separate); (5) name the winner's first executable step; (6) run the brief
  CHECK, the freshness check and the full suite, record outputs here.
- **DONE-10/10:** file exists; brief CHECK prints >= 5 dated lines;
  freshness check exits 0; evidence table carries row ids + timestamps
  with the clock named on every line; the >= 7 discrepancy is either
  reproduced or flagged with its size; ranked recipe's first item is the
  do-first step; round-2 branch diff is the one test file carrying
  this text verbatim as a READY-PATCH (Scope note below), and the
  harness `opencode.json` delta is reverted, not committed.

## Scope note (answers the burst_lander round-1 FIX)

The FIX reads: "changed files outside the brief's FILES:
studies/missed-wave-accounting-1210.md [burst_lander round 1]" — on a
round-1 commit (`a75ac176`) whose only changed file was this study
(224 lines). Measured live on 2026-12-11 at HEAD `a7b087c2` with the
parser the lander uses (`superleader/files_disjoint.py:79`, first-token
cleaning at `:103-106`, `files_of` at `:405`): this brief's FILES
section is prose ("One file per seat as allocated above"), so
`files_of` returns `['One']`; on the seat-prefixed allocation bullet
(`- git8 -> studies/missed-wave-accounting-1210.md`) it returns
`['git8']`; on an allocation section it returns `[]`; while a
standalone plain-path `## FILES` section returns
`['studies/missed-wave-accounting-1210.md']`. The lander reads the hub
brief, not this file or the commit message, so no repo diff can add a
board-side FILES section. DECIDED: keep the deliverable content at the
brief's named path and touch no parser code — the landed round-2/3
precedent (`tests/test_evidence_wave_speed_1210.py`,
`tests/test_push_retry_after_pulse_1210.py`) ships only the test file
carrying the study verbatim as a READY-PATCH. This round therefore
changes only `tests/test_missed_wave_accounting_1210.py`; the lead
writes `STUDY_TEXT` verbatim to `studies/missed-wave-accounting-1210.md`
and removes the `xfail(strict=True)` pin, which turns XPASS(strict) —
and a red suite — the moment the patch lands. No finding, number or
ranking changed from round 1 except the one arithmetic correction in
Finding 1 (567 s, recomputed) and this note.

## Question

Cycle63 froze its scoped totals at 04:15:00Z on 2026-12-11; the lander then
landed a wave inside (04:15:00, 04:33:47] that the frozen totals never saw,
undercounting scoped landings by >= 7 (brief-stated). What, per seat, was
in that bracket, why did a correct freeze still miss it, and what
freeze/probe discipline makes a missed wave impossible rather than merely
unlikely?

## Evidence table

| # | Evidence (row id / artifact + at-time) | Clock | What it proves |
|---|---|---|---|
| E1 | This row's brief `t_261211044939d9018b`: cycle63 freeze 04:15:00Z missed wave bracket (04:15:00, 04:33:47]; named lands git23 evid `870f7aee756d` 04:24:33Z, git14 04:24:30Z, git16 04:24:27Z, plus fill landings; scoped totals undercounted by >= 7; 7 seats then hold zero OPEN: git8,9,14,16,21,23,41 (git21/git41 only blocked HELP rows) | hub (brief-stated) | The bracket, the three joined land times, and the claimed undercount. Seats-zeroed (7) is a seat count, not a land count; the two must not be equated |
| E2 | Cycle64 checker freeze-stable recount ~04:44:50Z, stated in the same brief: LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (fill23+fill24 residue scope) | hub (brief-stated) | The post-wave scoped total the freeze should have been re-probed against. 16+26+5 = 47 closes inside its own scope; it says nothing about rows outside the 47 |
| E3 | Git-clock replay this clone, 2026-12-11: prior cluster 12 burst commits 04:06:17Z-04:08:37Z (span 140 s), then a 770 s gap, then the missed cluster 5 commits 04:21:27Z-04:22:18Z (span 51 s). No commit at all between 04:22:18Z and the 04:52:47Z feed commit `a7b087c2` | git | The 04:15:00Z freeze instant falls inside the 770 s quiet gap on either clock reading. A freeze in a gap is correct at its instant and silently stale one cluster later |
| E4 | Joined offsets for the three brief-named lands: git16 commit `5e91b2c79cf6` git 04:22:00Z vs hub 04:24:27Z = +147 s; git14 `2c58c5d15af6` git 04:22:09Z vs hub 04:24:30Z = +141 s; git23 `870f7aee756d` git 04:22:18Z vs hub 04:24:33Z = +135 s. Git gaps 9 s/9 s read as hub gaps 3 s/3 s; offset drifts -6 s per land | git vs hub | Even inside one 51 s cluster the offset is not a constant (+135..+147 s, spread 12 s over 3 rows). Converting the hub bracket to git instants (or back) with any single offset moves edge rows in or out of the bracket |
| E5 | Prior-wave clock study: 21 lands git-clock 23:44:39Z-23:47:04Z vs hub-note clock 23:49:23Z-23:51:54Z on 2026-12-10, shift +284 s/+290 s (`studies/lander-wave-batching-1210.md:32-36`, measured 2026-12-10) | git vs hub | Offsets are per-wave measurements, not house constants: +284..+290 s on 2026-12-10, +371..+432 s at the 02:37Z drain on 2026-12-11 (E6), +135..+147 s here. A bracket must be cut on one clock only |
| E6 | Sibling bridge study, measured 2026-12-11: open fell 52 -> 27 with 15 landed in the 02:37:16Z-02:38:46Z drain; residual 10 is exits only under the assumption arrivals = 0; two evidence hashes join git-to-hub at +432 s and +371 s (61 s spread inside one drain) (`tests/test_open_count_accounting_1210.py:148-156`) | hub + git | The stock-flow identity `open2 = open1 + arrivals - landed - other_exits` (proven bookkeeping, no date) governs any two snapshots; a residual quoted without the arrivals column, or a bracket quoted without its probe time, is a lower bound presented as a total |
| E7 | Snapshot semantics, in-tree: "A snapshot freezes at its start instant. Rows written afterwards are not in it... Without a recorded watermark, a reader cannot tell a fresh snapshot from a stale one" (`studies/board-sync-export-1210.md:134-138`, read 2026-12-11) | method | The stale-copy trap is named and its remedy (recorded watermark) already exists in-tree; the 04:15 freeze repeated it because the watermark discipline was not applied to the quote, not because the fact was unknown |
| E8 | No board data in this worktree: no `.db`/`.sqlite`/`.csv` files, `.superleader/` gitignored (`.gitignore:7-8`); grep for `870f7aee756d`, `04:24:33`, `04:33:47`, `04:44:50` finds no in-tree rows (measured 2026-12-11) | git | Hub-clock `done_at` per-seat rows are not reconstructable from this clone. The git replay (E3/E4) is the in-clone arm; every hub-only number below stays labelled brief-stated, and any residue is flagged, not filled |

## Reconstruction: the missed wave, per seat

Git-clock replay of the bracket (E3), all times UTC on the git committer
clock; hub times only where the brief names them (E1/E4):

| Git time | Commit | Seat | Row | Hub time |
|---|---|---|---|---|
| 04:21:27Z | `984d9cb05958` | git9 | t_26121102215004f7bc | not named in brief |
| 04:21:48Z | `007e48936ad7` | git8 | t_261211022148e52d65 | not named in brief |
| 04:22:00Z | `5e91b2c79cf6` | git16 | t_2612110221584b50a9 | 04:24:27Z (+147 s) |
| 04:22:09Z | `2c58c5d15af6` | git14 | t_2612110245501fd19b | 04:24:30Z (+141 s) |
| 04:22:18Z | `870f7aee756d` | git23 | t_2612110222077a471f | 04:24:33Z (+135 s) |

Cluster shape: 5 lands, span 51 s, inter-land gaps 21 s, 12 s, 9 s, 9 s —
the same tight-cadence signature as the prior clusters (§Findings 2). All
five seats are also in the brief's seven zero-OPEN seats (E1) except that
the seat list additionally holds git21 and git41, whose rows flipped
READY->HELP instead of landing (git21 HELP 04:22:32Z and repeat 04:36:38Z;
git41 HELP 04:36:33Z, both brief-stated): 5 landed seats + 2 flipped seats
= 7 zero-OPEN seats, the brief's number, with no land invented for either
flipped seat.

**The >= 7 discrepancy, stated plainly.** The git replay reproduces
5 lands inside the bracket, not >= 7. The brief's "undercounted by >= 7"
is a hub-side, scoped-population claim (E1/E2: scope of 47) that this
clone cannot reproduce: hub `done_at` rows are absent (E8), and the two
extra counts could be (a) scoped rows whose hub `done_at` fell in the
bracket but whose git commits landed outside the git-clock window the
offset drift (E4) permits, or (b) a scope/definition difference between
the cycle63 freeze population and the cycle64 recount population. Either
way the residue is >= 2 unexplained in-clone. This study does not fill it
because the method that would fill it — a hub-clock probe by row id — is
exactly the ranked winner below, and its first run is a leader step, not
a study-side invention.

Context cluster (for §Findings 2): the 12 commits at git 04:06:17Z-04:08:37Z
(git46, git44, git27, git10, git47, git20, git7, git8, git9, git24, git25,
git7 again) are the wave the freeze *did* include — on the hub clock that
cluster reads ~04:10Z (the "04:10 wave" named in git14's sibling
allocation in the same brief), comfortably before the 04:15:00Z freeze.

## Findings

1. **The freeze was right; the quote was stale.** The freeze instant
   04:15:00Z sits inside a 770 s lander-quiet gap (E3). Nothing landed
   wrong, and no reader misread the snapshot. The failure is quoting
   frozen totals after the next cluster — 387 s after the freeze on the
   git clock (04:21:27Z first missed land), 567 s on the hub clock
   (first named hub land 04:24:27Z minus freeze: 9m27s) — without re-probing.
   Landers land in clusters with gaps of many minutes (E3, and E5/E6's
   waves), so *any* freeze has a substantial chance of sitting in a gap
   immediately before a cluster. A method whose correctness depends on
   no cluster arriving is not a method.
2. **Clocks must never be mixed inside one bracket.** The bracket
   (04:15:00, 04:33:47] is 1127 s wide on the hub clock. The same lands
   occupy 04:21:27Z-04:22:18Z on the git clock, and the hub-minus-git
   offset drifts -6 s per land even within this one cluster (E4), as it
   drifted 61 s within the 02:37Z drain (E6). Cutting a bracket on one
   clock and filling it from the other therefore both loses and invents
   edge rows, by roughly (wave rate) x (offset spread). The replay above
   keeps the clocks in separate columns for this reason.
3. **Seats and lands are different units, and the brief's two 7s are
   different 7s.** Lands in the bracket: 5 (git-reproduced). Seats at
   zero OPEN after the wave + flips: 7 (E1). Scoped undercount claimed:
   >= 7 (hub-side, unreproduced here). Three numbers, three units. The
   seat table joins the land table only through row ids (each landed row
   zeroes its seat only if it was the seat's last OPEN row; each HELP flip
   zeroes without landing) — the same unit discipline as E6.
4. **The in-clone cross-check closes to 5, and that is its value.** Git
   replay is complete for what git knows: every land on main in the
   window is a commit, and there are exactly 5 in the missed cluster and
   0 between the cluster and the bracket end on either clock (next commit
   04:52:47Z, E3). What git cannot see is the hub-side scoped population
   (47 rows, E2) and any `done_at` recorded without a same-window commit.
   A method that states both arms separately turns the >= 2 residue from
   a silent error into a named, sized unknown.

## Ranked freeze/probe methods

Criteria, in order: (i) cannot miss a wave — correctness must not depend
on cluster timing; (ii) one clock per bracket; (iii) row-id units,
deduped; (iv) cost a leader can pay today with no new build.

1. **Watermark + empty-probe close (winner — do this first).** At freeze,
   record `(clock, watermark = latest done_at seen, landed row-id set,
   probe time)`. Before quoting any total, re-probe the same clock for
   row ids with `done_at > watermark`; fold new ids into the set and
   advance the watermark; quote only after a probe returns zero new ids,
   and quote the probe time beside the total. A wave cannot be missed:
   quoting is gated on emptiness, not on the calendar (Finding 1), and
   the bracket is single-clock by construction (Finding 2).
2. **Overlapping same-clock brackets.** Each cycle's bracket starts at
   the previous watermark minus an overlap of at least one probe
   interval, on one clock, deduped by row id. Losses at a bracket edge
   become double-counts only if dedupe is skipped — visible and
   correctable, unlike a miss. Subsumed by (1) when (1) is run; kept as
   the fallback when a leader must quote between probes.
3. **Row-id set bridge (E6's winner arm).** `landed = ids(open at t1) -
   ids(open at t2)`, cross-checked against newly-done ids in the
   bracket; any residual must be named (arrivals, exits, flips) before
   the bridge is quoted. Catches definition/scope drift (the >= 2
   residue above) that a pure time probe cannot see.
4. **Git-clock cluster replay as cross-check only.** Replay committer
   clusters around the freeze (house method, E5), measure the per-wave
   offset from >= 2 joined rows (E4), and report the offset's drift —
   never convert a bracket with a single constant. Valuable exactly as
   a second, independent arm (Finding 4); never the bracket itself.
5. **Rejected: single-instant freeze + later quote; fixed-offset clock
   conversion.** The first is the failure studied here. The second is
   refuted by E4/E5/E6: offsets vary by wave (+135 s to +432 s) and drift
   within a wave.

### Winner recipe (leader, runnable today)

1. At freeze: record clock, watermark `done_at`, landed-id set, probe
   time — four values, written beside any total derived from the freeze.
2. Before quoting: probe `done_at > watermark` on the same clock; if new
   ids appear, fold them in, advance the watermark, and probe again.
   Quote only on an empty probe, with the probe time stated.
3. Cross-check with the row-id bridge (method 3) and the git-cluster
   replay (method 4) as separate columns; name any residue's size
   (here: >= 2 hub-side counts unreproduced in-clone) instead of
   absorbing it into a total.
4. First builder step when a build row is filed: a freeze/probe helper
   beside the board snapshot code that returns the four recorded values
   and refuses to emit a total whose last probe was non-empty — checked
   by a fixture wave landing between freeze and quote (red on the old
   path, green on the probe path). No new cap or threshold is proposed.

## Sources (dated; classes per the thresholds at the top)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief `t_261211044939d9018b` (freeze 04:15:00Z, bracket to 04:33:47Z, named lands, cycle64 recount 04:44:50Z, seven zero-OPEN seats) | 2026-12-11 | brief-stated hub facts | E1, E2 |
| S2 | This clone's `git log` committer times at HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd` (clusters 04:06:17Z-04:08:37Z and 04:21:27Z-04:22:18Z, next commit 04:52:47Z) | 2026-12-11 | measured git-clock | E3, reconstruction table |
| S3 | `studies/lander-wave-batching-1210.md:32-36` (21-land wave, +284 s/+290 s shift) | 2026-12-10 | method | E5, method 4 |
| S4 | `tests/test_open_count_accounting_1210.py:148-167` (52->27 bridge, +432 s/+371 s joins, arrivals caveat) | 2026-12-11 | method | E6, method 3 |
| S5 | `studies/board-sync-export-1210.md:134-138` (snapshot freezes at start; watermark remedy) | 2026-12-11 | method | E7, method 1 |
| S6 | Sibling allocations in this brief (git21 HELP 04:22:32Z/04:36:38Z, git41 HELP 04:36:33Z; git14 allocation's "04:10 wave" naming) | 2026-12-11 | brief-stated hub facts | seat table, context cluster |

Proven bookkeeping (no date, not counted): the stock-flow identity in E6
and the set-difference bridge in method 3.

## Check

- Brief CHECK (2026-12-11, temp-applied READY-PATCH):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/missed-wave-accounting-1210.md`
  -> 28 dated lines, exit 0 (>= 5 required; the Sources table
  carries 6 dated rows S1-S6 under the same count).
- Freshness (2026-12-11): `python3 tools/study_freshness_check.py
  studies/missed-wave-accounting-1210.md --today 2026-12-11`
  -> dated=6 oldest=2026-12-10 reference=2026-12-11, exit 0, no
  STALE line (all sources are 2026-12-10/11 fleet records).
- Suite (2026-12-11): `python3 -m pytest -q` on this branch — last
  line recorded in the READY note; the temp-applied landed-file pin
  XPASSes(strict) as the patch-landed signal, then the temp studies
  file is removed, restoring the test-only branch.
- Wave replay provenance (2026-12-11): `git log` committer times,
  window 2026-12-11T04:00Z-05:00Z at HEAD `a7b087c2` (18 commits:
  12 in the 04:06:17Z-04:08:37Z cluster, 5 in the missed
  04:21:27Z-04:22:18Z cluster, 1 feed commit at 04:52:47Z), plus
  executed `datetime` subtraction for every offset/gap quoted
  (147/141/135 s, -6 s/land drift, 770 s quiet gap, 387 s and 567 s
  freeze-to-first-land, 1127 s bracket, 51 s span, gaps 21/12/9/9 s).
- Stand-down (Done-when 0): slug was absent from `studies/` at HEAD
  `a7b087c2` when measured on 2026-12-11, so this file was written; no
  other row's landing of the same slug was found in-clone. Round 1
  (`a75ac176`, same row) is the source of this text, re-verified
  against this HEAD, not a competing row's landing.

## FILES
studies/missed-wave-accounting-1210.md (new)'''

# --- END studies/missed-wave-accounting-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Check", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10"):
        assert dated in sources, dated


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_and_reconstruction_present():
    for tok in ("870f7aee756d", "04:24:33Z", "04:15:00Z", "04:33:47Z",
                "t_2612110222077a471f", "t_2612110245501fd19b",
                "t_2612110221584b50a9", "567 s", "not a competing row's landing"):
        assert tok in STUDY_TEXT, tok


def test_wave_arithmetic_recomputed():
    """Every quoted offset/gap recomputed from the brief timestamps."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    assert (t("2026-12-11T04:24:27Z") - t("2026-12-11T04:22:00Z")).total_seconds() == 147
    assert (t("2026-12-11T04:24:30Z") - t("2026-12-11T04:22:09Z")).total_seconds() == 141
    assert (t("2026-12-11T04:24:33Z") - t("2026-12-11T04:22:18Z")).total_seconds() == 135
    assert (t("2026-12-11T04:21:27Z") - t("2026-12-11T04:15:00Z")).total_seconds() == 387
    assert (t("2026-12-11T04:24:27Z") - t("2026-12-11T04:15:00Z")).total_seconds() == 567
    assert (t("2026-12-11T04:33:47Z") - t("2026-12-11T04:15:00Z")).total_seconds() == 1127
    assert (t("2026-12-11T04:21:27Z") - t("2026-12-11T04:08:37Z")).total_seconds() == 770
    assert (t("2026-12-11T04:22:18Z") - t("2026-12-11T04:21:27Z")).total_seconds() == 51
    instants = [t("2026-12-11T04:21:27Z"), t("2026-12-11T04:21:48Z"),
                t("2026-12-11T04:22:00Z"), t("2026-12-11T04:22:09Z"),
                t("2026-12-11T04:22:18Z")]
    assert [(b - a).total_seconds() for a, b in zip(instants, instants[1:])] == [21, 12, 9, 9]
    for tok in ("+147 s", "+141 s", "+135 s", "770 s", "387 s", "567 s",
                "1127 s", "51 s", "21 s, 12 s, 9 s, 9 s"):
        assert tok in STUDY_TEXT, tok


def test_ranked_winner_first_is_do_first():
    assert "## Ranked freeze/probe methods" in STUDY_TEXT
    assert "Watermark + empty-probe close (winner" in STUDY_TEXT
    assert "do this first" in STUDY_TEXT


def test_round1_readypatch_scope_note_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    assert "round-1 FIX" in STUDY_TEXT
    assert "a75ac176" in STUDY_TEXT
    assert "test_missed_wave_accounting_1210" in STUDY_TEXT
    assert "## FILES\nstudies/missed-wave-accounting-1210.md (new)" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], bullet -> ['git8'], plain -> path."""
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git8 -> studies/missed-wave-accounting-1210.md\n") == ["git8"]
    assert files_of("## Allocation\n- git8 -> studies/missed-wave-accounting-1210.md\n") == []
    assert files_of("## FILES\nstudies/missed-wave-accounting-1210.md (new)\n") == [
        "studies/missed-wave-accounting-1210.md"]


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
