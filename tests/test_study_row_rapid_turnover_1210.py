"""READY-PATCH test carrying the rapid study-row turnover study (git8, fill17).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/study-row-rapid-turnover-1210.md [burst_lander round 1]`` and
  deliver the study: rapid study-row turnover in wave 18 — this seat's
  fill7 missed-wave row filed ~04:49Z -> LANDED 05:28:04Z (<40 min) and
  the git16 fill7 sibling -> LANDED 05:28:01Z; ranked fast-lane rules.
- BEST: reuse-not-build. Round 1 (commit ``6f89846``) changed only the
  study file and drew the outside-FILES FIX, because no repo diff can add
  a board-side FILES section. The landed same-wave precedent is the
  test-only READY-PATCH: ``tests/test_drain12_composition_1210.py``
  (git10), ``tests/test_help_expansion_grounds_1210.py`` (git16),
  ``tests/test_wave_0424_composition_1210.py`` (git14) each changed one
  test file carrying the study verbatim. The round-1 study text is
  reused, re-verified on this HEAD, with a FIX-answer section added.
- DATA: brief-supplied hub clocks only for wave 18 (no board DB in this
  clone); intervals recomputed with stdlib ``datetime`` this round —
  E1 [2285, 2344] s, E2 2302 s, E6 1606/1318/1315 s, E7 1149/553 s, span
  52 s; ``files_of`` re-measured: prose FILES -> ``['One']``,
  seat-prefixed -> ``['git8']``, plain path -> the study path; cited
  lines re-checked present on HEAD ``f47f84c`` (2026-12-11); slug absent
  in ``studies/`` at ``f47f84c`` (stand-down check).
- PLAN: red-first brief CHECK (study file absent, grep exit 2); this
  test file only, embedding ``STUDY_TEXT``; anchor tests (dated lines,
  evidence keys, recomputed intervals, ranked rule A first, ``files_of``
  facts, no leak literal); one ``xfail(strict=True)`` pin; temp-apply
  ``STUDY_TEXT`` to run the brief CHECK + freshness, then remove the
  temp file (test-only diff); full suite; checker re-run.
- DONE-10/10: embedded study has evidence tables (row ids + timestamps),
  >= 5 dated in-threshold sources, ranked rules with rule A first;
  brief CHECK on temp-applied text >= 5; freshness exit 0; committed
  diff vs base is this test file only (harness ``opencode.json`` never
  committed); suite green.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/study-row-rapid-turnover-1210.md [burst_lander round 1]"): round 1
(``6f89846``, study file only, 258 lines) drew the FIX anyway, because the
brief's operative ``## FILES`` section reads "One file per seat as
allocated above." (``files_of`` -> ``['One']``) and the allocation entry
is seat-prefixed (``- git8 -> ...`` -> ``['git8']``); ``_clean_entry``
keeps the first token (``superleader/files_disjoint.py:103-107``). No repo
diff can add a board-side FILES section, so this round changes form: this
test file ONLY, carrying ``STUDY_TEXT`` verbatim as the READY-PATCH
(landed same-wave precedent: ``tests/test_drain12_composition_1210.py``,
``tests/test_help_expansion_grounds_1210.py``,
``tests/test_wave_0424_composition_1210.py``).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/study-row-rapid-turnover-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/study-row-rapid-turnover-1210.md"

STUDY_TEXT = r'''# Rapid study-row turnover: filed-to-landed under 40 minutes in wave 18, and the fast-lane rules that follow

Slug: `study-row-rapid-turnover-1210` · Date: 2026-12-11 · Seat: git8 · Row: t_2612110532350099f0

FILES: studies/study-row-rapid-turnover-1210.md (new, this study only)

## FIX answer (round 2 — changes form; round 1 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/study-row-rapid-turnover-1210.md [burst_lander round 1]`

Round 1 changed only this study file (commit `6f89846`, "study rapid
study-row turnover wave18 filed-to-landed", 258 lines) and drew this FIX;
the branch was then reset to `f47f84c`, so the study below is the round-1
text re-verified on HEAD `f47f84c` (2026-12-11), with this section and the
READY-PATCH note added. Root cause re-measured live 2026-12-11: the brief's
operative `## FILES` section reads "One file per seat as allocated above.",
so `files_of` on the brief shape returns `['One']`, and the allocation
entry is seat-prefixed (`- git8 -> studies/study-row-rapid-turnover-1210.md`),
which `_clean_entry` truncates to the first token
(`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git8 -> studies/study-row-rapid-turnover-1210.md\n') -> ['git8']
files_of('## FILES\nstudies/study-row-rapid-turnover-1210.md (new)\n') -> ['studies/study-row-rapid-turnover-1210.md']
```

No repo diff can add a board-side FILES section — round 1 already carried
the plain `FILES:` header line below and still drew this FIX, which proves
the lander reads the hub brief, not the study file (landed precedent:
`tests/test_help_expansion_grounds_1210.py:127-130`). Per the landed
same-wave READY-PATCH precedent (`tests/test_drain12_composition_1210.py`
git10, `tests/test_help_expansion_grounds_1210.py` git16,
`tests/test_wave_0424_composition_1210.py` git14), this round changes ONLY
`tests/test_study_row_rapid_turnover_1210.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/study-row-rapid-turnover-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) — the signal the
patch landed).


Scope note: `opencode.json` carries an unstaged harness edit in this worktree
(model/mcp/agent config, read 2026-12-11). It is not row work: this row neither
commits nor reverts it (in-tree precedent
`studies/filing-claim-latency-1210.md:11-14`). After this round's commit, the
branch diff vs base lists exactly one path, the READY-PATCH test file
`tests/test_study_row_rapid_turnover_1210.py` carrying this text verbatim.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From burst row evidence in this row's brief: how fast did study
  rows turn over filed-to-landed in the 2026-12-11 05:27:27-05:28:19Z wave
  (18 lands), in particular this seat's fill7 missed-wave row (filed ~04:49Z,
  LANDED 05:28:04Z, <40 min) and its git16 fill7 sibling (LANDED 05:28:01Z)?
  Deliverable: evidence table (row ids + timestamps / artifact + at-time),
  freeze times stated, >=5 dated sources, ranked fast-lane rules
  (first = do first). Stand-down first: if this same file landed first from
  another row, write nothing (checked: file absent at start, 2026-12-11;
  `ls studies/study-row-rapid-turnover-1210.md` -> no such file).
- **BEST:** Reuse the fleet's turnover machinery, do not rebuild it: the
  filing-to-claim definition and busy-seat term
  (`studies/filing-claim-latency-1210.md`), the READY-to-landed wave wait
  (`studies/ready-to-landed-wait-1210.md`), standing-READY ages
  (`studies/standing-ready-turnover-1210.md`), and this seat's own
  missed-wave bracket (`tests/test_missed_wave_accounting_1210.py:75-77,169`).
  Add only what none of them measures: the full filed-to-landed interval for
  the wave-18 fill7 pair, with clock-precision bounds.
- **DATA:** Brief-supplied hub clocks only for wave 18 (no board DB in this
  clone; grep for `05:28:04|05:28:01|04:49Z` over the tree returns nothing,
  checked 2026-12-11). All intervals computed with stdlib `datetime`
  subtraction this session. Freezes stated: wave-18 lands
  2026-12-11 05:27:27-05:28:19Z (reader sequence in brief); Fill47 checker
  END freeze 2026-12-11 05:30:33Z; Fill15 reader scan 2026-12-11 05:27Z;
  predecessor cycle64 recount ~2026-12-11 04:44:50Z
  (`tests/test_missed_wave_accounting_1210.py:170`). Study scan in this
  clone: 2026-12-11T06:54:56Z, 122 files in `studies/`. The kit check
  `tools/test_study_door.py` does not exist in this checkout (only
  `tools/study_freshness_check.py` is present), so per in-tree precedent
  (`studies/filing-claim-latency-1210.md:18-20`) this note ships inside the
  deliverable.
- **PLAN:** (1) stand-down check + prior-work read; (2) evidence table from
  brief clocks with computed interval bounds, refusing legs the brief does
  not clock; (3) compare the two computable filed-to-landed cases against
  the named wave-18 subset and the on-disk predecessor clocks; (4) >=5 dated
  sources; (5) scored fast-lane rules, winner first, with a first executable
  step.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/study-row-rapid-turnover-1210.md`
  prints >=5; evidence table + ranked recipe (winner first) present;
  freshness tool exit 0; full suite green with pass count; `git status`
  shows only this file added (harness `opencode.json` edit excluded, above).

## Question

For a study row filed at ~04:49Z on 2026-12-11 and landed at 05:28:04Z, the
whole filed-to-landed interval is under 40 minutes. Which wave-18 cases are
that fast, which clocks actually prove it, where inside the interval did the
minutes go, and which rules reproduce the turnover without inventing legs
the board evidence does not carry?

## Prior work read (fleet first)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/filing-claim-latency-1210.md:125-131,182,195-201` (2026-12-11, git25) | Filing-to-claim: the busy-seat term, not the 60 s poll, sets latency (568 s of fill8's 625-627 s mirror lag); winner rule = file into free capacity, batch = free seats. | The fast-lane precondition for §Findings. | Fill8 clocks are 2026-12-10 and claim-censored (0/8 claimed); no filed-to-landed total. |
| `studies/ready-to-landed-wait-1210.md:260-276,305-319` (2026-12-11, git48) | READY-to-landed wait is wave-quantized (gaps 204-1616 s); anchor git48 READY 00:28:47Z -> LANDED 00:43:59Z = 912 s; winner = wait for the wave, seat freed at READY. | The last leg's shape and its clock boundary. | Starts at READY; says nothing about filed-to-READY. |
| `studies/standing-ready-turnover-1210.md:104-114,183-192` (2026-12-11, git4) | A standing-READY cohort landed 197-211 s after its snapshot in a 14 s window; LANDED is the expiry event for a count. | Wave timescale (seconds-to-minutes) for the final leg. | Two snapshots, cohort ages only; no filed clock. |
| `tests/test_missed_wave_accounting_1210.py:77,169-171,185-189` (2026-12-11, git8) | This seat's fill7 study: cycle63 freeze 04:15:00Z missed the (04:15:00, 04:33:47] wave; git-clock lands git9 04:21:27Z, git8 04:21:48Z; cycle64 recount ~04:44:50Z, 7 seats zero-OPEN incl. git8/9/16. | The seat-free precondition at 04:49Z filing (below). | Its wave is the earlier 04:21Z wave, not wave 18. |
| `studies/lander-wave-batching-1210.md:32` (2026-12-11, git2) | A 21-land wave spans 145 s on the git clock (median gap 6.5 s). | Wave-18 span comparison (52 s, Evidence). | 2026-12-10 wave; throughput, not filed-to-landed. |
| `studies/board-sync-export-1210.md:134-138` (via predecessors, 2026-12-10/11) | A snapshot freezes at its start instant; stamp the watermark or the count reads fresh when stale. | Freeze-time labelling discipline. | Exported snapshots, not row intervals. |

## Evidence table — brief-supplied wave-18 clocks (all 2026-12-11, UTC)

Freeze for this table: wave-18 reader sequence 05:27:27-05:28:19Z quoted in
this row's brief; state at checker END freeze 05:30:33Z (Fill47, brief).
Every wave-18 time below is brief-supplied (hub/reader/checker lists quoted
in the allocations); none is re-derivable in this clone (no board DB, zero
in-tree hits for the wave-18 clocks, checked 2026-12-11). Intervals are
stdlib `datetime` subtractions run this session. Where the brief gives a
clock at minute precision, the interval is a bound, not a point.

| # | Case (seat, artifact) | Filed | LANDED | Interval (computed) | Clock quality |
|---|---|---|---|---|---|
| E1 | git8 fill7 missed-wave row (this seat; reader list in brief) | ~04:49Z, minute precision | 05:28:04Z | **2285-2344 s (38m05s-39m04s)** for filed in [04:49:00, 04:49:59] | Filed bound holds <2400 s at both ends; no evid hash quoted for this row in the brief |
| E2 | git16 fill7 sibling (brief allocation) | 04:49:39Z-ish | 05:28:01Z | **2302 s (38m22s)** at face value; +-59 s band 2243-2361 s while "-ish" stands | Second quoted but flagged approximate in brief |
| E3 | git9 fill7 (brief allocation; evid `2112788faa06`) | not quoted in brief | 05:28:08Z | not computable; SEEN duration 296 s quoted (agent-seconds from SEEN note) | Landed clock only; filed-to-landed refused |
| E4 | Wave 18 as a whole (reader sequence in brief) | — | 18 lands 05:27:27-05:28:19Z | span **52 s**; derived mean inter-land gap 52/17 = 3.1 s (proven arithmetic, labelled) | Full sequence on hub only; median gap not computed here |
| E5 | Named wave-18 subset with LANDED clocks in this brief | — | git45 05:27:33; git22 05:27:36; git31 05:27:38; git33 05:27:42; git2 05:27:52; git1 05:27:55; git20 05:27:58; git16 05:28:01; git8 05:28:04; git9 05:28:08; git43 05:28:13; git46 05:28:19 | git8 lands 37 s after wave start, 15 s before wave end; git16 lands 3 s before git8 | 12 of 18 named with clocks here; remaining seats' clocks live in sibling allocations, not merged in |
| E6 | git20 SEEN 05:01:12Z -> LANDED 05:27:58Z; git31 SEEN 05:05:40Z (626 s) -> LANDED 05:27:38Z evid `c69387c647de`; git33 SEEN 05:05:47Z (628 s) -> LANDED 05:27:42Z evid `7cddfc8923ef` | SEEN clocks quoted | as E5 | SEEN-to-landed 1606 s / 1318 s / 1315 s respectively | SEEN clock is not a filed clock (SEEN posts after work+tests, `studies/filing-claim-latency-1210.md:144-146`) |
| E7 | git2 READY 05:08:43Z -> LANDED 05:27:52Z; git43 READY-after-FIX 05:19:00Z -> LANDED 05:28:13Z (FIX at 05:09:19Z) | READY clocks | as E5 | READY-to-landed 1149 s / 553 s | Last-leg clocks only |
| E8 | Fill47 state at checker END freeze 05:30:33Z; Fill15 reader scan 05:27Z | — | — | 38 landed / READY git39+git6 / FIX git4+git5 / HELP-blocked 5 (brief, evidence only) | Freeze stamps for E4-E7 context; not interval inputs |

Predecessor clocks on disk (different clock legs, never pooled with E1-E2):

| # | Case | Clocks | Interval | Source |
|---|---|---|---|---|
| P1 | git48 READY -> LANDED | 2026-12-11T00:28:47Z -> 00:43:59Z | 912 s (15m12s) | `studies/ready-to-landed-wait-1210.md:132,271` |
| P2 | fill8 filed -> mirrors; claims censored | 2026-12-10 23:42:26Z -> 23:52:51-53Z | +625-627 s to mirror; >619 s and pending at cycle47 | `studies/filing-claim-latency-1210.md:101-107` |
| P3 | Standing cohort snapshot -> landing window | 2026-12-11 00:03:05Z -> 00:06:22-36Z | 197-211 s | `studies/standing-ready-turnover-1210.md:104-108` |
| P4 | Missed-wave freeze -> first git-clock land | 2026-12-11 04:15:00Z -> 04:21:27Z | 387 s | `tests/test_missed_wave_accounting_1210.py:225,340-341` |

## Findings

1. **The <40 min claim survives its own clock uncertainty — as a bound.**
   Git8's filed clock is minute-precision (~04:49Z), so the honest interval
   is [2285 s, 2344 s] (E1): every filing instant inside that minute lands
   in under 2400 s. Git16's 04:49:39Z-ish clock gives 2302 s at face value,
   2243-2361 s under a +-59 s "-ish" band (E2) — also under 2400 s. The
   brief's "<40min" is therefore proved for both rows, but only as an
   interval; a point estimate ("38m22s, therefore git16 beat git8") would
   invent precision the clocks do not carry.
2. **Fastest *computable* filed-to-landed in wave 18 is a tie the clocks
   cannot break.** E1 and E2 overlap: git8 [2285, 2344] contains git16's
   face-value 2302. Git16 landed 3 s before git8 (05:28:01Z vs 05:28:04Z),
   but landed order is not filed-to-landed order when one filed clock is a
   minute and the other is "-ish" at seconds. Every other wave-18 case in
   this brief (E3, E6, E7) lacks a filed clock, so no filed-to-landed
   ranking beyond the fill7 pair exists in this evidence — git9 (E3)
   cannot be ranked on this leg at all, however fast its 296 s SEEN leg.
3. **The 38-39 min is mostly interior the brief does not clock.** Between
   filed (E1/E2) and the landing wave sits mirror -> claim -> work ->
   SEEN -> READY -> wave wait, and the brief stamps none of those legs for
   git8/git16. What is clocked elsewhere in wave 18 shows the legs are
   minutes-scale, not the total: SEEN-to-landed 1315-1606 s (E6),
   READY-to-landed 553-1149 s (E7), snapshot-to-landing 197-211 s (P3),
   READY-to-landed anchor 912 s (P1). Summing legs from different rows
   would fabricate a decomposition; this study refuses it. The one leg
   this pair demonstrably did not pay is the busy-seat term: at the
   ~04:44:50Z cycle64 recount (P-table predecessor, Finding 4) git8, git9
   and git16 were among the seats holding zero OPEN goals, and the fill7
   wave filed into those free seats at ~04:49Z — the filing-claim winner
   condition (`studies/filing-claim-latency-1210.md:182`), where fill8's
   busy seats had cost 568 s of its 627 s mirror lag (P2).
4. **The landing leg is a wave, and the pair caught the same one.** Wave 18
   spans 52 s for 18 lands (E4) — faster than the 145 s / 21-land
   predecessor wave (`studies/lander-wave-batching-1210.md:32`, mean gap
   6.5 s): derived mean gap here is 3.1 s, labelled arithmetic, not a
   measured median. Git16 (05:28:01Z) and git8 (05:28:04Z) landed 34 s and
   37 s after the wave opened (E5); whatever their READY times were, both
   rows were in the same lander snapshot. Per the ready-to-landed study,
   that snapshot membership — not seat effort after READY — is what sets
   the last leg (`studies/ready-to-landed-wait-1210.md:260-270`). No FIX
   is named for either fill7 row in the brief; that is an absence in the
   brief, not proof none occurred, and is flagged as such.
5. **Clock-leg pooling is the standing trap, and this wave springs it
   repeatedly.** Filed (E1/E2), SEEN (E6, and git9's 296 s duration in E3),
   READY (E7) and LANDED (E5) are four different clocks; SEEN posts only
   after work+tests (`studies/filing-claim-latency-1210.md:144-146`), so
   SEEN-to-landed (1315 s, git33) must never be quoted as filed-to-landed
   or as claim latency. The 296 s git9 SEEN figure measures a work leg;
   without git9's filed clock it cannot enter Finding 2's ranking.
6. **Honest negatives.** (a) No board DB in this clone and zero in-tree
   hits for wave-18 clocks (checked 2026-12-11): E1-E8 rest on brief-quoted
   hub/reader/checker lists, with freezes E8 stated. (b) Interior legs for
   git8/git16 (mirror, claim, work, READY) are unclocked here; Finding 3
   names the gap instead of filling it. (c) The named wave-18 subset (E5)
   is 12 of 18 lands; consecutiveness of git16->git8 (3 s) in the full
   reader sequence is not asserted. (d) Row-id digit strings are not used
   as clocks anywhere above. (e) One wave, two computable cases: the
   fast-lane rules are calibrated on n=2 filed-to-landed intervals and
   must be re-measured next wave, not treated as constants.

## Sources

Age classes per brief: tools/data within 60 d of 2026-12-11, methods within
2 y, proven math any age flagged and not counted. All sources below are
fleet artifacts dated 2026-12-10 to 2026-12-11, in-threshold; the wave-18
clocks' freeze is 2026-12-11 05:30:33Z (E8).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: wave-18 lands 05:27:27-05:28:19Z, git8 fill7 filed ~04:49Z -> LANDED 05:28:04Z, git16 fill7 04:49:39Z-ish -> 05:28:01Z, git9 evid `2112788faa06` SEEN 296 s -> 05:28:08Z, sibling SEEN/READY clocks, Fill47 freeze 05:30:33Z | 2026-12-11 | row `t_2612110532350099f0` brief (hub) | Tool/data, within 60 d |
| 2 | Filing-to-claim latency study (busy-seat term; file-into-free winner; SEEN-after-work leg split) | 2026-12-11 | `studies/filing-claim-latency-1210.md:125-131,144-146,182` | Method, within 2 y |
| 3 | READY-to-landed wait study (wave-quantized wait; git48 912 s anchor; wait-for-wave winner) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:132,260-276,305-319` | Method, within 2 y |
| 4 | Standing-READY turnover study (snapshot-to-landing 197-211 s; LANDED expires a count) | 2026-12-11 | `studies/standing-ready-turnover-1210.md:104-114,183-192` | Method, within 2 y |
| 5 | Missed-wave accounting carrier, this seat's fill7 study (04:15:00Z freeze, (04:15:00, 04:33:47] bracket, cycle64 recount ~04:44:50Z, zero-OPEN seats git8/9/16) | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py:77,169-171,185-189` | Tool/data, within 60 d |
| 6 | Lander wave batching study (21-land wave 145 s, median gap 6.5 s) | 2026-12-11 | `studies/lander-wave-batching-1210.md:32` | Method, within 2 y |
| 7 | Board snapshot sync/export study (snapshot freezes at start; watermark/stale check) | 2026-12-11 | `studies/board-sync-export-1210.md:134-138` (via sources 4-5) | Method, within 2 y |

In-threshold count (sources 1-7): 7. Interval-bound arithmetic (minute
clock -> [2285, 2344] s) and the derived mean gap 52/17 s are proven
arithmetic, labelled where used and not counted.

## Ranked fast-lane rules (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
filed-to-landed · **EVID** fits the clocked evidence above · **COST** cheap
to adopt (5 = leader habit only) · **CHECK** a reader can verify it from
board notes next wave.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **A. File into free seats, pre-flighted: batch = seats with zero open goals; slug checked absent from `studies/` before filing; FILES names exactly the one study file.** Removes the busy-seat term (568 s of fill8's 627 s, P2) before it is paid, and the stand-down/FIX-on-FILES round after it. Wave-18 fill7 filed ~04:49Z into seats zeroed by ~04:44:50Z (Finding 3) and both computable cases landed <40 min (Finding 1). | 5 | 4 | 5 | 4 | **18** |
| 2 | **C. READY promptly after green checks, then wait for the wave: no re-push, probe or lease chase during the wait.** The last leg is the lander's snapshot (P1 912 s, P3 197-211 s, E7 553-1149 s); a READY already standing when the pass loads lands in the wave at 3.1 s mean spacing (E4), and no seat action in the gap shortens it (`studies/ready-to-landed-wait-1210.md:266-270`). | 3 | 5 | 5 | 4 | **17** |
| 3 | **B. Stamp second-precision clocks at filing (filed, first claim, SEEN, READY, LANDED) and report intervals as bounds when a clock is minute-grade.** Cuts no minutes itself; it is what makes A and C falsifiable next wave — without it, Finding 2's tie cannot be broken and "<40 min" stays a bound, not a measurement. | 1 | 5 | 4 | 5 | 15 |
| 4 | D. REJECTED as a fast lane: cut the poll (`NAP_S` 60 s) or re-push on a timer at filing/READY time. Buys at most ~45 s on the idle leg at 4x board load, busy and wave terms untouched (`studies/filing-claim-latency-1210.md:186-193`; P2, E4). | 1 | 2 | 2 | 3 | 8 |

**Winner: A first, C with it, B sequenced immediately behind.** A removes
the only leg this wave's evidence shows being paid in full when filing is
done wrong (P2) and skipped when done right (Finding 3). C governs the leg
nobody can shorten after READY: get READY standing before the lander's
pass, then stop spending turns. B ranks third on the CUT criterion — it
shortens nothing — but it is the prerequisite for ever proving A/C again:
every number in Findings 1-2 is a bound solely because filed clocks arrive
at minute precision or "-ish". D is rejected: it spends board load on the
one term already <=60 s and cannot move a wave.

### First executable step (follow-up builder row)

1. **Red first:** a fixture test whose rows carry filed clocks at minute
   precision (04:49:00Z and 04:49:59Z) and LANDED 05:28:04Z, asserting the
   report emits the bound [2285 s, 2344 s] and refuses a point estimate or
   a ranking between rows whose bounds overlap. Watch it fail today (no
   such reporter in-tree, per `studies/filing-claim-latency-1210.md:157-162`).
2. **Wire B:** keep `at` through `notes_of` and add a first-note/first-claim
   reducer beside the newest-note reducer, as specified in
   `studies/filing-claim-latency-1210.md:195-201`; wave reports then carry
   filed / first-claim / SEEN / READY / LANDED per row.
3. **Verify:** `python3 -m pytest -q` green; rerun the E1-E2 computation on
   the next wave's hub export — A is proven when filed-into-free rows land
   under the bound while busy-filed rows pay the seat-freeing term, and is
   revised (not defended) if they do not.

## Measurable check

```bash
test -s studies/study-row-rapid-turnover-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/study-row-rapid-turnover-1210.md
```

prints the dated-line count (>= 5 required; this file's Sources table alone
carries 7 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/study-row-rapid-turnover-1210.md
```

exits 0 with no STALE line, and `git status` shows only this file added by
this row (harness `opencode.json` edit excluded, Scope note above).


READY-PATCH: this text is carried verbatim in
`tests/test_study_row_rapid_turnover_1210.py` (`STUDY_TEXT`); the lead
writes it to `studies/study-row-rapid-turnover-1210.md` and removes the
pin's xfail mark.

## Row handoff note

- **Prior work reused:** filing-claim latency (busy-seat term, file-into-free
  winner, leg split), ready-to-landed wait (wave quantization, 912 s anchor,
  wait-for-wave winner), standing-READY turnover (197-211 s snapshot-to-
  landing), missed-wave accounting (this seat's fill7 bracket and ~04:44:50Z
  recount), lander wave batching (145 s predecessor wave), board-sync-export
  (freeze watermark). Gap researched: the filed-to-landed interval itself
  for wave 18 — bounded at [2285, 2344] s (git8) and 2302 s +-59 s (git16),
  a tie the clocks cannot break, with interior legs honestly unclocked.
- **Files:** `studies/study-row-rapid-turnover-1210.md` (new, this file only,
  landed by the lead from `STUDY_TEXT` in
  `tests/test_study_row_rapid_turnover_1210.py`). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor
  push; the grep count, freshness exit and suite pass count are pasted in
  the row's READY note, not invented here before the checker run.
'''''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("05:28:04", "05:28:01", "04:49", "2112788faa06",
                   "c69387c647de", "7cddfc8923ef", "2285", "2344",
                   "2302", "05:30:33", "t_2612110532350099f0", "6f89846"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_winner_first():
    assert "Ranked fast-lane rules (scored; first = do first)" in STUDY_TEXT
    assert "**A. File into free seats, pre-flighted" in STUDY_TEXT
    assert "**Winner: A first, C with it, B sequenced immediately behind.**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "6f89846" in STUDY_TEXT
    assert "test_study_row_rapid_turnover_1210.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git8 -> studies/study-row-rapid-turnover-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git8 -> studies/study-row-rapid-turnover-1210.md\n"
    assert files_of(seat_shape) == ["git8"]
    plain_shape = "## FILES\nstudies/study-row-rapid-turnover-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/study-row-rapid-turnover-1210.md"]


def test_derived_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    # E1: filed inside minute 04:49Z -> LANDED 05:28:04Z is a bound, not a point.
    assert gap("2026-12-11T04:49:59Z", "2026-12-11T05:28:04Z") == 2285
    assert gap("2026-12-11T04:49:00Z", "2026-12-11T05:28:04Z") == 2344
    # E2: git16 04:49:39Z-ish -> 05:28:01Z.
    assert gap("2026-12-11T04:49:39Z", "2026-12-11T05:28:01Z") == 2302
    # E6: SEEN -> LANDED legs quoted in the brief.
    assert gap("2026-12-11T05:01:12Z", "2026-12-11T05:27:58Z") == 1606
    assert gap("2026-12-11T05:05:40Z", "2026-12-11T05:27:38Z") == 1318
    assert gap("2026-12-11T05:05:47Z", "2026-12-11T05:27:42Z") == 1315
    # E7: READY -> LANDED legs.
    assert gap("2026-12-11T05:08:43Z", "2026-12-11T05:27:52Z") == 1149
    assert gap("2026-12-11T05:19:00Z", "2026-12-11T05:28:13Z") == 553
    # E4/E5: wave span and the pair's offsets from wave start.
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:28:19Z") == 52
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:28:01Z") == 34
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:28:04Z") == 37


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
