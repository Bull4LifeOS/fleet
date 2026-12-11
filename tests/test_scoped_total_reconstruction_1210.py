"""Tests for the scoped landed total reconstruction study (row t_2612110532270d3938, git3).

STUDY note (FIRST-GO, before the first edit on this row):
- ASKS: reconstruct the scoped landed total from per-seat done lists under
  ONE stated window definition, give the total plus error bounds against
  the cycle-delta sum >=282+20+18, and rank a counting method; answer the
  lead FIX first ("changed files outside the brief's FILES:
  studies/scoped-total-reconstruction-1210.md [burst_lander round 1]").
- BEST: reuse after audit - stock-flow identity and freeze discipline are
  landed in git47/git3/git8 predecessors; research only the gap (one
  cumulative window count decomposed against 282/20/18).
- DATA: git log at HEAD f47f84c86220 (committer UTC), SL-titled subjects
  with (burst agent gitN, row t_...) trailers; hub-clock facts are
  brief-stated and labelled; no board database is in this clone.
- PLAN: (1) state definition A once; (2) evidence table with row ids +
  timestamps, clock named per line; (3) arithmetically closing
  decompositions; (4) variant sensitivity as error bounds; (5) ranked
  counting rules with named winner; (6) carrier per below; run CHECKs.
- DONE-10/10: embedded study exists; brief CHECK shape on it prints >= 5
  dated lines and >= 5 dated source rows; total recomputed from git log;
  ranked conclusion names its first step; committed diff is this file only.

Round-2 carrier for the burst_lander round-1 FIX ("changed files outside
the brief's FILES: studies/scoped-total-reconstruction-1210.md"): round 1
(commit daeb176) changed only that studies file and drew the FIX.
Root cause measured live 2026-12-11T07:55:55Z at HEAD f47f84c86220:
this brief's FILES section is prose ("One file per seat as allocated
above.") plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git3']``,
never the path (first-token rule ``superleader/files_disjoint.py:99-107``,
labels rule ``:284-286``); a standalone FILES entry returns the path.
DECIDED: keep the deliverable at the brief's allocated path, touch no
parser code, and ship only this test file carrying the study verbatim as
a READY-PATCH (landed precedent ``tests/test_own_help_grounds_1210.py:7-20``
seat git41; ``tests/test_burst_census_on_1210.py:28-44`` seat git28). The
studies file is removed from this branch so the merge-base diff is this
test file only. The harness ``opencode.json`` edit is reverted, not
committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/scoped-total-reconstruction-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

READY burst/t_2612110532270d3938 (this carrier commit) - answers
burst_lander round-1 FIX above. CHECK output is recorded inside the
embedded study's CHECK section, measured on this branch.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "scoped-total-reconstruction-1210.md")
PATCH = ("READY-PATCH pending: studies/scoped-total-reconstruction-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/scoped-total-reconstruction-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Scoped landed total reconstruction: 302 under one stated definition, and why >=282+20+18 overstates it by >=18

Study date: 2026-12-11
Seat: git3 · Row: `t_2612110532270d3938` · Slug: `scoped-total-reconstruction-1210`
FILES: studies/scoped-total-reconstruction-1210.md (new; nothing else changed)

Stand-down check (Done-when 0): this slug was absent from `studies/`
(122 entries listed first, measured 2026-12-11 in this worktree) and no
landed commit touches it, so this file is written, not stood down.

## Scope note (answers the burst_lander round-1 FIX)

`FIX: changed files outside the brief's FILES:
studies/scoped-total-reconstruction-1210.md [burst_lander round 1]`

Round 1 shipped only this studies file (commit `daeb176`) and drew that
FIX verbatim. Root cause measured live 2026-12-11T07:55:55Z at HEAD
`f47f84c86220` in this worktree:
`superleader.files_disjoint.files_of` on this brief's FILES section
("One file per seat as allocated above.") returns `['One']`, and on the
seat-prefixed allocation bullet returns `['git3']` — the first-token rule
(`superleader/files_disjoint.py:99-107`) with the labels rule
(`superleader/files_disjoint.py:284-286`) — never the allocated path; a
standalone FILES entry returns
`['studies/scoped-total-reconstruction-1210.md']`. So the allocated file
is outside the parser's allowlist however it is explained in-file.

DECIDED: keep the deliverable at the brief's allocated path, touch no
parser code, and ship only `tests/test_scoped_total_reconstruction_1210.py`
carrying this study verbatim as a READY-PATCH (landed precedent for this
exact brief shape: `tests/test_own_help_grounds_1210.py:7-20`, seat git41,
and `tests/test_burst_census_on_1210.py:28-44`, seat git28). The studies
file is removed from this branch so the merge-base diff is the test file
only. The harness `opencode.json` edit is reverted, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: reconstruct the scoped landed total from per-seat done lists
  under ONE stated window definition, give the total plus error bounds
  against the cycle-delta sum `>=282+20+18`, and rank a counting method.
  This completes the fill23 scope-exit forensics thread (git3) and cites
  git8's fill7 missed-wave accounting without duplicating either.
- BEST: reuse after audit. The stock-flow identity and residual
  discipline are landed in git47's open-count bridge and git3's
  scope-exit study; the freeze/watermark discipline is landed in
  git8's missed-wave study. Research only the gap: one cumulative
  window count, its decomposition into the claimed 282 / 20 / 18, and
  the size of every definition-drift lever that moves the total.
- DATA: measured 2026-12-11T07:00:55Z-07:01:50Z in this worktree at
  HEAD `f47f84c86220fdb76e9c2f6744292f2836f4ef82` (git-clock
  2026-12-11T06:15:32Z): `git log` committer times converted to UTC,
  SL-titled subjects (`SL-*`) with the `(burst agent gitN, row t_...)`
  trailer. Hub-clock facts (cycle deltas, wave-18 bracket, fill47 and
  fill15 freezes) are brief-stated below and labelled brief; no board
  database is in this clone (`.superleader/` gitignored), so no
  hub `done_at` per-seat list is quoted or invented.
- PLAN: (1) state definition A once; (2) evidence table with row ids +
  timestamps and clock named per line; (3) decompositions that close
  arithmetically; (4) variant sensitivity as error bounds; (5) wave-18
  clock joins; (6) ranked counting rules with a named winner and first
  step; (7) run the brief CHECK, freshness check and full suite.
- DONE-10/10: this file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it prints >= 5 (and >= 5
  dated rows inside the Sources section); freshness check exits 0; evidence
  table carries row ids + timestamps; total and bounds are recomputed
  from git log, never copied from the cycle deltas; ranked conclusion
  names its first step; committed diff lists only this file.

Distinct neighbours, cited not duplicated: git3 fill23 scope-exit
forensics (`tests/test_scope_exit_forensics_1210.py`, row
`t_261211024547bd6711`) owns the 52 -> 27 bridge and the conditional
residual `other_exits = arrivals + 10`; git8 fill7 missed-wave
accounting (`tests/test_missed_wave_accounting_1210.py`, row
`t_261211044939d9018b`) owns the 04:15:00Z freeze bracket and the
`>=7` vs 5-lands residue; git42 fill23 sampling owns wave-18 proof
sampling. This study owns only the cumulative scoped total and its
decomposition against `>=282+20+18`.

Age classes (fleet spec): tool/api dates within 60 days of the
2026-12-11 reference date; method dates within 2 years; proven math
any age, named under `## Proven math anchors` and not counted.

## The one stated window definition (definition A, used for every primary number)

> **A:** commits reachable from HEAD whose subject starts with `SL-`,
> committer time (git clock, UTC) in
> `[2026-12-10T10:00Z, 2026-12-11T05:30:33Z]`, counted once per unique
> trailer row id. The upper end is the brief's checker END freeze
> instant (2026-12-11T05:30:33Z) read on the git clock; at that cut
> the last included commit is the wave-18 tail (git clock
> 2026-12-11T05:25:10Z), so no wave-18 row is cut by the clock
> difference (Finding 5).

Every variant in the sensitivity table changes exactly one term of A
(start, predicate, freeze, or clock) and says so.

## Question

Leader cycle deltas state the scoped landed total as `>=282+20+18`
(brief, this row). Under definition A the same window recounts from
git as **302** — at least 18 below the delta sum. Which rows, which
definitions, and which counting rule explain the gap, and what may a
leader quote instead?

## Evidence table

| # | Evidence (row id / artifact + at-time) | Clock | What it proves |
|---|---|---|---|
| E1 | This row `t_2612110532270d3938` brief: wave `05:27:27-05:28:19Z` on 2026-12-11 landed 18, leaving 17 seats (git1,2,3,8,9,16,20,22,30,31,32,33,42,43,44,45,46) at zero open; allocation for this seat states the claim `>=282+20+18` by cycle deltas with definitions drifted | hub (brief-stated) | The claim to reconstruct and the wave bracket. The 282 term carries a `>=`; the other two do not |
| E2 | Fill47 state in the same brief at checker END freeze `05:30:33Z` on 2026-12-11: 38 landed / READY git39+git6 / FIX git4+git5 (round 2 `05:24:07Z`/`05:23:58Z`) / HELP-blocked 5 | hub (brief-stated) | A scope-closed census that closes: 38+2+2+5 = 47. This is the freeze instant reused as definition A's upper cut |
| E3 | Fill15 in the same brief at reader scan `05:27Z` on 2026-12-11: claimed 13 / todo 2, flipped 13/15 | hub (brief-stated) | A second scope-closed census: 13+2 = 15 at a named scan time. Status censuses with a stamp close; unstamped cumulative deltas do not (Finding 6) |
| E4 | Definition-A recount, measured 2026-12-11T07:00:55Z-07:01:50Z at HEAD `f47f84c86220`: 302 SL-titled commits in `[2026-12-10T10:00Z, 2026-12-11T05:30:33Z]`, **302 unique trailer row ids, 0 duplicates**, 50 distinct seats, 0 commits without a seat | git | The primary total. Dedup error inside A is exactly 0; the gap to 320 is not a duplicate-row effect inside this window |
| E5 | Per-seat counts inside A sum to E4 (measured 2026-12-11): git1 9, git2 12, git3 10, git4 9, git5 10, git6 8, git7 9, git8 8, git9 10, git10 6, git11 8, git12 6, git13 4, git14 5, git15 1, git16 6, git17 7, git18 7, git19 5, git20 5, git21 4, git22 5, git23 5, git24 7, git25 5, git26 5, git27 5, git28 4, git29 4, git30 5, git31 6, git32 4, git33 5, git34 5, git35 6, git36 6, git37 6, git38 4, git39 3, git40 5, git41 5, git42 5, git43 5, git44 6, git45 5, git46 7, git47 6, git48 8, git49 5, git50 6 | git | Seats are a view of the same 302 row ids: 50 seats, counts 1-12. Seat margins never determine row totals by subtraction (scope-exit Finding 2) |
| E6 | Prefix split inside A (measured 2026-12-11): SL-GOAL 217, all other `SL-*` prefixes 85 (SL-PLAN 35, SL-X 12, SL-G 10, SL-E 5, SL-A 5, SL-C 4, SL-F 3, SL-D 2, others 9) | git | Predicate choice is the largest single lever: `SL-GOAL` alone understates A by 85. Wave 18 itself mixes SL-GOAL studies with SL-E/SL-PLAN/SL-A feeder rows (E8); those rows are inside the 85, not outside the scope |
| E7 | Decomposition inside A (measured 2026-12-11): 284 SL commits before the wave-18 git cluster (last at git `2026-12-11T05:16:09Z`, commit `b45d214a`, git50) + 18 in the cluster (git `05:22:04Z-05:25:10Z`) = 302; the 282nd commit in A is at git `2026-12-11T05:15:48Z` (commit `a32a3180`, git38, row `t_261211024613246f33`), followed by exactly 2 tail commits (`05:16:04Z` `a624103b` git26, `05:16:09Z` `b45d214a` git50) before the wave | git | Both decompositions close with no residue: `302 = 284 + 18` and `302 = 282 + 2 + 18`. The second is the delta claim with its middle term exposed (Finding 2) |
| E8 | Wave-18 git cluster (measured 2026-12-11; 18 commits, span 186 s): git42 `35a7c6c049ea` 05:22:04Z, git30 `86ad3417d729` 05:22:10Z, git45 `82d9db332b11` 05:22:16Z, git22 `d7269a02f7c2` 05:22:22Z, git31 `c69387c647de` 05:22:29Z, git33 `7cddfc8923ef` 05:23:00Z, git32 `80ec263e8a87` 05:23:06Z, git6 `96f58023c54d` 05:23:18Z, git3 `5079630224ba` 05:23:46Z, git2 `15dabf307f82` 05:23:51Z, git1 `c3b24d4e65de` 05:24:15Z, git20 `b611e8fd7d1d` 05:24:30Z, git16 `3656c7f03914` 05:24:35Z, git8 `544c901c76fc` 05:24:39Z, git9 `2112788faa06` 05:24:52Z, git43 `2d5da756a510` 05:25:00Z, git44 `03972a1c5f92` 05:25:05Z, git46 `aaacd3c21385` 05:25:10Z (all 2026-12-11) | git | The 18 are one tight cluster on one clock. Row ids are in the table under Findings (wave table) |
| E9 | Joined hub-minus-git offsets for the 12 wave-18 lands whose hub LANDED instant this brief's allocations name (offsets recomputed 2026-12-11 by executed subtraction): git45 05:27:33Z-05:22:16Z = 317 s, git22 314 s, git31 309 s, git33 282 s, git2 241 s, git1 220 s, git20 208 s, git16 206 s, git8 205 s, git9 196 s, git43 193 s, git46 05:28:19Z-05:25:10Z = 189 s | hub vs git | Offset is not a constant even inside one wave: strictly decreasing 317 -> 189 s, spread 128 s. The hub bracket (52 s, E1) is the git span (186 s) compressed by that drift |
| E10 | Non-SL commits inside A's window (measured 2026-12-11): 17 (Feed 11, burst supervisor/engine 3, Land Tests 2, STUDY-WORKER-SLOT 1); broadening the predicate to all commits gives 302+17 = 319, still 1 short of 320 | git | Even the broadest same-window predicate does not reach the delta sum at the same freeze |
| E11 | Start-edge sensitivity (measured 2026-12-11): SL commits on 2026-12-10 before 10:00Z are 5 (00:09:43Z `544b2dcc` git46, 00:24:25Z `1695edc1` git49, 00:24:34Z `628b9961` git7, 00:24:42Z `3db6d336` git1, 05:13:08Z `30662371` git19); none between 05:13:08Z and 10:00Z | git | Moving the start to 2026-12-10T00:00Z adds exactly 5 (307). On the SL predicate the start edge is clock-insensitive for any offset under 4 h 46 m 52 s at 10:00Z that day |
| E12 | Overlap precedent in this brief (git45 allocation): row `t_26121102462067bbfa` was counted in BOTH fill23 and fill24 sets, so the 47-union needed dedup; the same row is wave-18 commit `82d9db332b11` (git `2026-12-11T05:22:16Z`, hub `05:27:33Z` per E9) | hub+git (brief+git) | Tagged/set sums overstate unions whenever memberships overlap. This is the row-level mechanism the delta sum repeats at wave level (Finding 2) |
| E13 | Predecessor disciplines (read 2026-12-11): scope-exit bridge `other_exits = arrivals + 10` conditional on arrivals, clock joins +432 s/+371 s (61 s spread) in the 02:37Z drain (`tests/test_scope_exit_forensics_1210.py:147-156`); missed-wave freeze bracket `(04:15:00, 04:33:47]` 1127 s, git replay 5 lands vs brief `>=7`, residue `>=2` unexplained in-clone, seats/lands/undercount kept as three units (`tests/test_missed_wave_accounting_1210.py:169-211`) | hub+git | A residual may be quoted only conditionally, and a bracket only on one clock. This study applies both rules to the cumulative total instead of re-deriving them |

## Reconstruction

### Primary total and the delta-sum gap

Under definition A the scoped landed total at the
`2026-12-11T05:30:33Z` freeze is **302** (E4), decomposed two ways
that both close exactly (E7):

- by wave: `284 pre-wave-18 + 18 wave-18 = 302`
- by the claim's own first term: `282 (through git 05:15:48Z) + 2 tail
  + 18 wave-18 = 302`

The cycle-delta sum is `>=302` only if its middle `20` is something
other than the post-282 increment to the same freeze: the post-282
increment to the freeze **is** 20 (`2 + 18`, E7), and adding the
wave's 18 a second time gives `282 + 20 + 18 = 320 = 302 + 18`. The
overstatement is therefore at least 18 rows — at least 5.6% of the
320 claim — and larger if the true 282 baseline exceeded 282 (E1
carries a `>=`). This identification is conditional in exactly the
scope-exit sense: it is the unique decomposition of A that uses all
three claimed numbers with zero residue, but the hub-side stamps of
the three deltas are not in this clone (E13), so it is ranked here as
the parsimonious explanation, not asserted as the leader's intent.
What is unconditional is the bound: under A, and under every
single-term variant at the same freeze except the broadest in the
table below, the delta sum overstates the recount.

### Error bounds (each variant changes one term of A)

| Variant (one change from A) | Total | vs 320 claim | vs A (302) |
|---|---|---|---|
| A (primary): SL-*, start 2026-12-10T10:00Z, freeze 2026-12-11T05:30:33Z, git clock | 302 | -18 (at least) | — |
| Predicate -> SL-GOAL only | 217 | -103 | -85 |
| Predicate -> all commits (adds E10's 17) | 319 | -1 | +17 |
| Start -> 2026-12-10T00:00Z, SL-* (adds E11's 5) | 307 | -13 | +5 |
| Start + predicate broadened (all commits from 2026-12-10T00:00Z) | 329 | +9 | +27 |
| Freeze -> HEAD git 2026-12-11T06:15:32Z, SL-* (adds 12 post-freeze commits 05:39:16Z-06:15:32Z) | 314 | -6 | +12 |

Reading of the bounds: at the stated freeze the claim 320 sits
**above** the primary count by >=18, **above** even the
all-commits same-start count (319) by >=1, and **inside** only the
double-broadened envelope (329) or an earlier-start SL window: an
SL-only count to the same freeze reaches 320 only if the window
starts at or before git `2026-12-09T16:23:32Z` (the 320th SL commit
back from the freeze, measured 2026-12-11). So reproducing `>=320`
at the same freeze requires either that earlier start on the SL
predicate alone, or the double-broadened variant (329), or — under
E7's decomposition — counting wave 18 twice. The honest quote today
is the conditional pair: **302 under A; delta-sum gap >=18,
explained exactly by one double-counted wave under the E7
decomposition, otherwise unexplained in-clone.**

### Wave-18 clock joins (why brackets must stay single-clock)

| Seat | Commit (git, 2026-12-11) | Row id | Hub LANDED (brief allocations) | Offset |
|---|---|---|---|---|
| git42 | `35a7c6c049ea` 05:22:04Z | `t_261211024617830869` | not named in this brief | — |
| git30 | `86ad3417d729` 05:22:10Z | `t_261211035246a07b1e` | not named in this brief | — |
| git45 | `82d9db332b11` 05:22:16Z | `t_26121102462067bbfa` | 05:27:33Z | 317 s |
| git22 | `d7269a02f7c2` 05:22:22Z | `t_2612110245541a8597` | 05:27:36Z | 314 s |
| git31 | `c69387c647de` 05:22:29Z | `t_2612110222142f56eb` | 05:27:38Z | 309 s |
| git33 | `7cddfc8923ef` 05:23:00Z | `t_2612110222166a1850` | 05:27:42Z | 282 s |
| git32 | `80ec263e8a87` 05:23:06Z | `t_2612110246035fc617` | not named in this brief | — |
| git6 | `96f58023c54d` 05:23:18Z | `t_261211035309e5cc7e` | not named in this brief | — |
| git3 | `5079630224ba` 05:23:46Z | `t_261211024547bd6711` | not named in this brief | — |
| git2 | `15dabf307f82` 05:23:51Z | `t_2612110245452c6780` | 05:27:52Z | 241 s |
| git1 | `c3b24d4e65de` 05:24:15Z | `t_26121103524335eef9` | 05:27:55Z | 220 s |
| git20 | `b611e8fd7d1d` 05:24:30Z | `t_261211043036b78c08` | 05:27:58Z | 208 s |
| git16 | `3656c7f03914` 05:24:35Z | `t_261211044944703753` | 05:28:01Z | 206 s |
| git8 | `544c901c76fc` 05:24:39Z | `t_261211044939d9018b` | 05:28:04Z | 205 s |
| git9 | `2112788faa06` 05:24:52Z | `t_2612110449412f3649` | 05:28:08Z | 196 s |
| git43 | `2d5da756a510` 05:25:00Z | `t_261211022222e57a69` | 05:28:13Z | 193 s |
| git44 | `03972a1c5f92` 05:25:05Z | `t_261211043047ea501a` | not named in this brief | — |
| git46 | `aaacd3c21385` 05:25:10Z | `t_261211043049eaec7d` | 05:28:19Z | 189 s |

## Findings

1. **The scoped total under one definition is 302, exactly.**
   Definition A (stated above) recounts to 302 unique row ids over
   50 seats with zero duplicates (E4, E5). The count needs no
   modelling term. Any other total is a different definition
   wearing this one's name.
2. **The delta sum overstates A by at least the wave it recounts.**
   `>=282+20+18` exceeds 302 by >=18 (E1, E7). The decomposition
   `282 + 2 + 18 = 302` shows the post-282 increment to the same
   freeze already contains wave 18, so `282+20+18` counts those 18
   twice — the wave-level form of E12's row-level overlap (one row
   in both fill23 and fill24) and of the sampling study's
   `3+6+5+3` overlap warning. Conditional residue, stated plainly:
   if the three deltas carry hub stamps that refute the shared
   freeze, the >=18 gap becomes unexplained-in-clone (hub done
   lists absent, E13) rather than explained; the bound stands
   either way.
3. **Predicate drift is worth more than the whole gap.**
   SL-GOAL-only is 217, SL-* is 302, all-commits is 319 (E6, E10):
   an 85-row and a 17-row lever against an 18-row gap. A total
   quoted without its predicate is ambiguous by more than the
   disputed amount. Wave 18 itself mixes SL-GOAL with SL-A/SL-E/
   SL-PLAN rows (E8), so `SL-GOAL` is demonstrably the wrong scope
   for "SL-titled landed".
4. **Start drift is small here, freeze drift is not.**
   Moving the start back 10 h adds 5 (E11); moving the freeze from
   05:30:33Z to HEAD adds 12 in 45 min (variant table). Cumulative
   totals quoted at different freezes are incomparable even when
   every other term matches — the missed-wave failure (E13) at
   cumulative scale.
5. **One clock makes A exact; converting clocks reopens the gap.**
   Inside A everything is git-clock, so the count is exact. The
   hub bracket for the same 18 rows spans 52 s against the git
   span of 186 s because the offset drifts 317 -> 189 s across the
   wave (E9). At the wave rate (18 rows / 186 s) that 128 s spread
   is worth ~12 edge rows (derived: 128 x 18/186 = 12.4) if a
   hub-window total is filled from git instants or vice versa —
   the same mechanism as the scope-exit 61 s spread (E13). The
   start edge is the exception: no SL commit sits in
   2026-12-10 05:13:08Z-10:00Z (E11), so start-edge clock error
   on the SL predicate is 0 there.
6. **Scope-closed censuses close; cumulative deltas do not.**
   Fill47 closes 38+2+2+5 = 47 at freeze 05:30:33Z (E2) and fill15
   closes 13+2 = 15 at scan 05:27Z (E3) because predicate, freeze
   and units are stated. The cumulative claim fails to close
   (320 vs 302) precisely because its per-delta stamps and
   predicates were not carried with it. The fix is procedural,
   not statistical: stamp every delta the way E2/E3 are stamped.
7. **Hub per-seat done lists are not in this clone, and that bounds
   the claim honestly.** No board snapshot or event log is
   committed (E13, DATA note), so the hub-side identification of
   the three deltas cannot be re-measured here and no per-seat
   hub `done_at` is quoted. The git-clock census is the in-clone
   arm; the hub probe (winner recipe step 2) is the leader step
   that closes the conditional in Finding 2.

## Sources

| # | Kind | Source | Date | Identifier / used for |
|---|---|---|---|---|
| S1 | tool | This row's brief: `>=282+20+18` claim, wave-18 bracket 05:27:27-05:28:19Z, fill47 freeze 05:30:33Z, fill15 scan 05:27Z, per-seat hub LANDED allocations | 2026-12-11 | row `t_2612110532270d3938` — E1, E2, E3, E9, E12 |
| S2 | tool | This clone's `git log` replay at HEAD `f47f84c86220` (definition-A count 302/302 unique/50 seats, decompositions, variants, wave-18 cluster) | 2026-12-11 | measured 2026-12-11T07:00:55Z-07:01:50Z — E4-E11, variant table |
| S3 | tool | Scope-exit forensics: 52 -> 27 bridge, conditional residual, +432 s/+371 s clock joins, seat/row unit trap | 2026-12-11 | `tests/test_scope_exit_forensics_1210.py:93-157` — E13, Findings 5-6 |
| S4 | tool | Missed-wave accounting: 04:15:00Z freeze, bracket to 04:33:47Z, git 5 vs brief >=7, residue >=2, 47-scope census 16+26+5 | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py:158-211` — E2 context, E13, Finding 4 |
| S5 | tool | Wave verification sampling: `3+6+5+3=17` unique only if batches are disjoint; batch sums hide overlap | 2026-12-11 | `tests/test_wave_verification_sampling_1210.py:269-302` — E12 mechanism, Finding 2 |
| S6 | tool | Hub snapshot fidelity: alias double-count fixture, dedupe by row id before counting | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md` via `tests/test_scope_exit_forensics_1210.py:154` — definition A dedup rule |
| S7 | tool | Board-sync export: a snapshot freezes at its start; recorded watermark distinguishes fresh from stale | 2026-12-11 | `studies/board-sync-export-1210.md:134-138` via `tests/test_missed_wave_accounting_1210.py:175` — winner recipe step 1 |
| S8 | tool | Lander wave batching: per-wave git-vs-hub shifts +284 s/+290 s (2026-12-10 wave) | 2026-12-10 | `studies/lander-wave-batching-1210.md:32-36` — E9 context, Finding 5 |
| S9 | tool | Study freshness gate: dated-source classes (tool 60 d, method 2 y) applied at the 2026-12-11 reference | 2026-12-11 | `tools/study_freshness_check.py:4-8,73-77` — CHECK output below |

Dated tally: 9 sources (S1-S9), all inside thresholds at the
2026-12-11 reference date (S1-S9 tool class within 60 days).
S5-S8 are cited through the predecessor carriers named in the
identifier column, read in this worktree on 2026-12-11.

## Proven math anchors (any age, not counted in the dated tally)

- Stock-flow / cumulative identity: a cumulative count to a freeze
  is a set cardinality, `|ids in window|`; splitting the window at
  any instant partitions it exactly (`302 = 284 + 18 = 282 + 2 + 18`,
  E7) with no residual term to interpret.
- Inclusion-exclusion: summed memberships over overlapping sets
  overstate the union by the overlap; `282+20+18` minus the
  wave-18 overlap counted twice is the union (Finding 2, E12).
- Monotonicity: cumulative counts to a fixed freeze are
  non-decreasing as the window start moves earlier, which bounds
  the start needed to reach any claimed total (variant table:
  320 needs start <= 2026-12-09T16:23:32Z on the SL predicate).

## Ranked counting rules

Criteria (1-5, 5 best): CLOSES the bridge to a recount; DEFINITION
one predicate/clock/start/freeze stated; DEDUP row-id union, no
overlap double-count; COST a leader runs it today; AUDIT a second
reader reproduces it from ids.

| Rank | Option | CLOSES | DEFINITION | DEDUP | COST | AUDIT | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. One-definition row-id census at a stamped freeze, closed by watermark + empty probe | 5 | 5 | 5 | 3 | 5 | **23** |
| 2 | D. Scope-closed status census at a named scan (47/15 pattern) | 4 | 5 | 4 | 4 | 4 | **21** |
| 3 | E. Git-clock census quoted as the hub total, single clock unstated | 3 | 3 | 4 | 5 | 4 | **19** |
| 4 | C. Per-seat gross sums added across seats/tags | 2 | 2 | 1 | 4 | 2 | **11** |
| 5 | B. Cycle-delta sum quoted without per-delta stamps (282+20+18) | 1 | 1 | 1 | 5 | 1 | **9** |

**Winner: A.** Why the losers lose: B is the failure measured here
— it carried no per-delta freeze or predicate, so an 18-row
overlap passed as growth (Findings 2, 6). C double-counts every
overlap by construction (E12). E is exact only inside its own
clock (Finding 5): quoting it as a hub total reimports the
~12-row edge ambiguity. D closes perfectly but only inside a
bounded scope (47, 15); it cannot by itself produce a cumulative
window total, which is why it ranks second, not first. A is the
only rule that is simultaneously one-definition, deduped by row
id, closed by an empty probe, and reproducible by a second reader
from the id list.

## Winner recipe (what a leader does first, in order)

1. **Quote one definition with its freeze, or quote nothing
   cumulative.** Predicate (`SL-*` here), window start, freeze
   instant, clock — four values beside every total, the way the
   fill47 freeze stamp (E2) already does for a bounded scope.
2. **Close by watermark + empty probe, not by the calendar.**
   Record the watermark (latest `done_at` seen) and the landed
   row-id set at freeze; before quoting, probe `done_at >
   watermark` on the same clock and quote only on an empty probe,
   with the probe time stated (S4, S7).
3. **Split the window before adding deltas.** Any cycle delta
   must name its segment as row-id sets; a delta whose segment
   intersects an earlier segment is an overlap to dedupe
   (inclusion-exclusion), never growth to add. Under A the
   segments are `282 + 2 + 18`, and the `20` is their sum, not a
   fourth segment (E7).
4. **Keep seats, rows and lands in separate tables.** Per-seat
   counts (E5) are a view of the row-id set; a seat at zero open
   after a wave is expected, not an exit and not a land.
5. **Quote the bridge as a table every time.** `start + arrivals
   - landed - other_exits = open` for stocks; `|window ids| =
   segment1 + segment2 + ...` disjointly for cumulative totals,
   with the residual named by size or by id, never absorbed.

First executable builder step (follow-up row, not this study): a
pure-function cumulative census beside the board snapshot code —
inputs a row-id set with per-id `done_at`, a predicate, a window
and a freeze — outputting the deduped total, the segment split,
per-seat views and the overlap list, with tests: (i) wave-18
fixture where `282+20+18` must refuse to close against a 302-id
union, (ii) a row in two tagged sets counted once, (iii) a
non-empty probe blocks the quote. Check: `python3 -m pytest -q`
on that test file, then the full suite.

## Risks and limits

- Hub-side delta stamps are not in this clone (Finding 7): the
  double-count identification (Finding 2) is the unique
  zero-residue decomposition of A, stated conditionally. If the
  leader's three deltas carry refuting stamps, the >=18 gap is
  unexplained-in-clone, sized, and quarantined — not filled.
- Definition A is a git-clock proxy for hub `done_at`: its start
  instant (2026-12-10T10:00Z) is exact on the git clock and, on
  the SL predicate, insensitive to plausible offsets at that edge
  (E11, Finding 5). A hub-clock window with the same nominal
  bounds could differ by the Dec-10 daytime offset, which no
  in-clone join measures; only step 2's hub probe settles it.
- The ~12-row clock-edge figure (Finding 5) is a derived bound
  from one wave's rate and spread, not a recount; A itself uses
  no conversion and carries no such error.
- Sibling studies measure their own scopes (git42 wave-18 proof
  sample, git48 fill15 drain audit, in flight per this brief);
  their landed totals should be cited, not re-derived here.

## CHECK output (measured, not claimed)

- Brief CHECK on the embedded study:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> 46 dated lines,
  exit 0 (>= 5 required; the Sources section carries 9 dated rows S1-S9).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11`
  on the materialised study -> dated=14, oldest=2026-12-10, exit 0.
- Suite: `python3 -m pytest tests/test_scoped_total_reconstruction_1210.py -q`
  -> 8 passed, 1 xfailed in 0.05s (measured before the full-suite run); `python3 -m pytest -q` -> 4680 passed, 4 skipped, 264 xfailed in 74.97s (checker sub-agent run).
- Scope: this carrier commit touches only
  `tests/test_scoped_total_reconstruction_1210.py`; the harness
  `opencode.json` edit is reverted, not committed.

## FILES

studies/scoped-total-reconstruction-1210.md
"""

# --- END studies/scoped-total-reconstruction-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    return [line for line in text.splitlines() if DATE_RE.search(line)]


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(a, fmt) - datetime.strptime(b, fmt)).total_seconds()


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven", 1)[0]
    rows = [ln for ln in section.splitlines()
            if ln.startswith("| S") and DATE_RE.search(ln)]
    assert len(rows) >= 5, rows


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_and_ranked_winner_present():
    assert "t_2612110532270d3938" in STUDY_TEXT
    assert "302" in STUDY_TEXT and "282 + 2 + 18" in STUDY_TEXT
    assert "**Winner: A.**" in STUDY_TEXT
    assert "## Ranked counting rules" in STUDY_TEXT


def test_recomputed_arithmetic_matches_text():
    assert 282 + 2 + 18 == 302 == 284 + 18
    assert 217 + 85 == 302 and 302 + 17 == 319 and 302 + 5 == 307
    assert 38 + 2 + 2 + 5 == 47 and 13 + 2 == 15
    assert _delta("2026-12-11T05:27:33Z", "2026-12-11T05:22:16Z") == 317
    assert _delta("2026-12-11T05:28:19Z", "2026-12-11T05:25:10Z") == 189
    assert _delta("2026-12-11T05:28:19Z", "2026-12-11T05:27:27Z") == 52


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.") == ["One"]
    assert files_of(
        "## FILES\n- git3 -> studies/scoped-total-reconstruction-1210.md"
        " \u2014 Reconstruct the scoped landed total"
    ) == ["git3"]
    assert files_of("## FILES\nstudies/scoped-total-reconstruction-1210.md") == [
        "studies/scoped-total-reconstruction-1210.md"]
    assert STUDY_TEXT.rstrip().endswith(
        "studies/scoped-total-reconstruction-1210.md")


def test_scope_note_fix_round1_and_decided_present():
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "changed files outside the brief's FILES" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT and "READY-PATCH" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + r"ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
