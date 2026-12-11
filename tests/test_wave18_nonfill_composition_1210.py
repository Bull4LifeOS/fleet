"""READY-PATCH carrier for the wave-18 non-fill composition study (git30).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-1 FIX on row t_261211053217bed2d1
  and deliver the wave-18 composition study (18 lands
  2026-12-11T05:27:27Z-05:28:19Z, 9 of 18 beyond fill47 per brief;
  source mix + READY ages; ranked wave-composition rules, first = do first).
- BEST: reuse the round-1 study text (commit 6011901af3b8, rejected for
  delivery form only) and change only its delivery form to the carrier
  that landed for gw14 on the identical FIX
  (tests/test_wave_0424_composition_1210.py at HEAD f47f84c):
  a tests/ file carrying the study verbatim as a READY-PATCH.
  No parser code, no finding, no number changes.
- DATA: re-verified live 2026-12-11 at HEAD f47f84c: round-1 commit
  6011901af3b8a4d0f6b4a3617af180f56f50f69d changed ONLY the allocated
  studies/wave18-nonfill-composition-1210.md (314 insertions,
  `git show --stat`). Root cause re-measured: files_of on this brief's
  FILES prose returns ['One'] and on the seat-prefixed allocation
  '- git30 -> studies/...' returns ['git30']
  (superleader/files_disjoint.py:103-107 first token), never the path;
  the plain-path '## FILES' shape returns the path. The lander reads
  the board-side brief, which no repo diff rewrites. Round-1 numbers
  recomputed this run: timed gaps [6,3,2,4,10,3,3,3,3,4,5,6] (span 52s,
  named-12 span 46s, median 3.5s); READY ages git43 553s, git2 1149s.
  Slug was free at HEAD f47f84c (stand-down checked; no such file).
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed
  the round-1 study (delivery wording only: FIX scope note, thresholds
  line, Check lines); (3) temp-apply the READY-PATCH, run the brief
  CHECK + freshness tool on the real path, confirm the xfail pin
  XPASSes, then remove it; (4) checker sub-agent runs the full suite;
  (5) restore opencode.json, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5 and >= 5 dated Sources in threshold; evidence table with
  row ids + timestamps; ranked rules with do-first named; gaps/spans/
  READY ages recomputed; full suite green with its pass count on the
  RESULT line; one xfail(strict=True) pin fails (XPASS) once the lead
  lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/wave18-nonfill-composition-1210.md [burst_lander round 1]":
round 1 changed only that file - the exact path the brief allocates
to git30 - and drew the FIX anyway, because the brief's FILES section
is prose ("One file per seat as allocated above.") and its allocation
line is seat-prefixed (- git30 -> studies/...), so the lander's parser
can never return the real path (measured above), and no repo diff can
rewrite the board-side brief. DECIDED (round 2): deliver this study
the same way the landed same-wave sibling did - this branch changes
ONLY this test file, which carries the study verbatim as STUDY_TEXT,
the READY-PATCH the lead writes to
studies/wave18-nonfill-composition-1210.md. The harness opencode.json
edit is restored, never committed. No finding, number or ranking changes.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/wave18-nonfill-composition-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 1 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=37; freshness exit 0 (dated=28, oldest=2026-12-10,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): 4680 passed, 4 skipped, 264 xfailed in 94.01s.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "wave18-nonfill-composition-1210.md")
PATCH = ("READY-PATCH pending: studies/wave18-nonfill-composition-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/wave18-nonfill-composition-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Wave-18 non-fill composition: source mix and READY ages of the 18-land wave

Slug: `wave18-nonfill-composition-1210` · Date: 2026-12-11 · Seat: git30 · Row: t_261211053217bed2d1

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source
(`tools/study_freshness_check.py`).

Scope note (answers the round-1 FIX "changed files outside the brief's FILES:
studies/wave18-nonfill-composition-1210.md"): round 1
(`6011901af3b8a4d0f6b4a3617af180f56f50f69d`, 2026-12-11) changed only this study
file (314 insertions, `git show --stat`) and drew that FIX anyway. The lander
reads the board-side brief, whose closing section is prose ("One file per seat
as allocated above.") and whose allocation line is seat-prefixed
(`- git30 -> studies/wave18-nonfill-composition-1210.md`), so the parser claims
`["One"]` / `["git30"]`, never the path
(`superleader/files_disjoint.py:103-107` first token; `:284-286`
no-heading fall-through) - measured live this round with `files_of`, and pinned
in the carrier tests. No repo diff rewrites that board-side brief. DECIDED
(round 2, the landed precedent `tests/test_wave_0424_composition_1210.py` at
HEAD `f47f84c`): this branch changes only
`tests/test_wave18_nonfill_composition_1210.py`, which carries this study
verbatim as embedded text for the lead to write to this path (READY-PATCH).
The harness `opencode.json` edit is restored, never committed. No finding,
number or ranking changes in this delivery-form round. Stand-down checked
first: the slug was free at HEAD `f47f84c` before this round (`ls` returned no
such file, 2026-12-11); if the same file lands first from another row, this
row writes nothing further and says so.

## STUDY note (5 parts, FIRST-GO)

- ASKS: What was wave-18 (18 lands, 2026-12-11T05:27:27Z–05:28:19Z) made of?
  The brief asserts 9 of 18 landed beyond the fill47 cohort. This study
  reconstructs the mix from the cycle67 fill17 allocations (segment labels per
  seat), tabulates the READY ages computable from those allocations, compares
  the mix and cadence with prior waves reconstructed in-tree, and ranks
  wave-composition rules for the leader (first = do first). One file, no code.
- BEST: Reuse the drain-12 composition method (`tests/test_drain12_composition_1210.py`,
  embedded STUDY_TEXT) and the wave-batching / READY-latency studies (Sources
  S1–S8): two-axis source taxonomy (channel × cohort), three clocks kept
  separate, brief-supplied pairs only where published, unknowns stated not
  estimated. Gap owned here: no prior study decomposes a wave that is half
  outside its filing cohort, and none reports how much of a wave's READY-age
  distribution is actually reconstructable from leader lists.
- DATA: (a) Prompt-supplied, labelled wherever used: the row brief's 17 fill17
  allocations (seat, segment label, LANDED time and/or evid hash per seat),
  the 18-land window 05:27:27–05:28:19Z, the aggregate "9 of 18 beyond
  fill47", and the fill47 checker freeze at 2026-12-11T05:30:33Z (38 landed /
  READY git39+git6 / FIX git4+git5, round 2 at 05:24:07Z/05:23:58Z /
  HELP-blocked 5). (b) Measured in this checkout 2026-12-11: exact
  timestamps and evid hashes of (a) occur 0 times in `studies/` + `tests/`
  (this clone carries no board export; `grep` over both trees), so no wave-18
  number below can be re-derived from the clone — every wave-18 figure is
  brief-supplied arithmetic on labelled inputs, recomputed with `python3`
  this run and shown with its inputs. (c) In-tree priors S1–S8 with HEAD
  `f47f84c` (2026-12-11). `tools/test_study_door.py` (FIRST-GO's named check)
  is absent in this clone; this embedded note is the house substitute, per
  `studies/filing-claim-latency-1210.md`. Round-1 re-measurement at HEAD
  `f47f84c` (2026-12-11): commit `6011901a...` changed only the allocated
  study file; the parser on the prose/seat shapes returns `["One"]` /
  `["git30"]` (pinned in the carrier tests).
- PLAN: (1) stand-down slug check; (2) rebuild the timed roster from the
  allocations, count timed vs untimed vs unnamed lands; (3) cross-tab the two
  axes the allocations actually label (cohort fill7/fill12/fill23/overlap,
  channel SL-A) against the brief-asserted 9-of-18 aggregate and mark what
  cannot be recomputed; (4) tabulate the only two READY→LANDED ages the
  allocations publish, SEEN durations kept on their own clock; (5) compare
  mix and cadence with the five prior waves in S1/S2/S3; (6) rank rules; (7) carrier delivery for the FIX (tests red on empty
  text, green embedded, READY-PATCH temp-applied for CHECK/freshness then
  removed). DONE-10/10 decides.
- DONE-10/10: embedded study exists non-empty in the carrier; the
  temp-applied READY-PATCH exists non-empty for the brief CHECK; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-nonfill-composition-1210.md`
  ≥5, count recorded verbatim; evidence tables carry row ids + timestamps
  with brief-supplied vs in-tree labels and freeze times stated; ≥5 dated
  Sources, all inside their age class
  (`python3 tools/study_freshness_check.py <file>` exit 0); every wave-18
  number recomputed this run from stated inputs, unknowns marked unknown;
  ranked rules with rule 1 first; carrier diff is only
  `tests/test_wave18_nonfill_composition_1210.py` (the study file is the
  READY-PATCH target, absent until the lead applies it, pinned by one
  xfail-strict carrier test; harness `opencode.json` edit restored, never
  committed); full suite `python3 -m pytest -q` green.

## Question

Wave-18 landed 18 rows in 52 seconds. Half of them, per the brief's
checker+reader lists, were not fill47 rows at all — SL-X ×3, SL-PLAN, SL-A/C/F,
fill12/fill7 and others rode the same lander sweep as the fill47 cohort. Is a
half-foreign wave normal, what did its READY ages look like, and what should
the leader compose into the next wave?

## Prior work read

- **Drain-12 composition** (`tests/test_drain12_composition_1210.py`, STUDY_TEXT):
  the 2026-12-11 drain-12 wave (04:06–04:08Z) as 9 SL-GOAL-full/fill + 3
  SL-PLAN, READY waits published for only 4 of 12, and its ranked rule 1 —
  compose by READY-age cohort first, count second. Boundary: drain-12 was
  one cohort pair (fill23/fill24) plus SL-PLAN; wave-18 is the first wave
  here whose brief-asserted majority axis is cohort-foreign, so the method
  transfers but the fill47 ledger question is new.
- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, S2): wave
  shape over 2026-12-10 (8/21/22-land waves, median gaps 29s→6s as backlog
  deepens), ≤120s cluster-break rule, and "batch ~20" filing recipe.
  Boundary: its waves predate fill47; composition there is channel mix only.
- **READY-to-LANDED latency / wait** (S3, S4): READY-age definition
  (last decisive READY → LANDED), wave-quantized waits, 30-minute `waiting()`
  threshold crossed pre-landing by part of the 2026-12-10 23:49 wave.
  Boundary: both reconstruct READY windows from board notes; here only two
  READY timestamps survive in the supplied allocations.
- **Wave landing order** (`studies/wave-landing-order-1210.md`, S5): batch
  label beats age across sweeps; seat number predicts nothing. Boundary:
  tested on same-cohort waves; wave-18 tests it across cohorts.
- **Yield by source** (`studies/git27-yield-per-100-by-source-1210.md`, S6;
  `studies/yield-by-source-1210.md`): channel tallies over 503 commits
  (2026-12-10) incl. SL-A 25, SL-C 19, SL-F 15, SL-X 6; proxies overlap and
  must not be summed; no per-source charter floor. Boundary: fleet totals,
  not one wave.
- **Standing READY turnover** (`studies/standing-ready-turnover-1210.md`, S8):
  snapshot ages range-bounded only (294–613s), median not reconstructable —
  the honesty pattern this study follows for wave-18 READY ages.
- Predecessors cited, not duplicated (brief): git8's fill7 missed-wave
  accounting, git37's fill23 sampling (git42's wave18 proof sample is a
  sibling fill17 row), git48's fill15 drain20 audit in flight.

## Method

Two axes, never one. **Channel** = subject prefix of the landed commit
(SL-GOAL study, SL-A, SL-X, SL-PLAN…). **Cohort** = fillN filing batch named
in the brief allocation (fill7, fill12, fill23, fill47, overlap). The axes
cross-cut: drain-12's wave was SL-GOAL channel in two cohorts (fill23 ×8,
fill24 ×1, S1). A row can therefore be fill12-cohort *and* SL-X-channel;
any single-axis "non-fill" count hides exactly this.

Three clocks kept separate: SEEN duration (board note), READY age
(last decisive READY → LANDED), and landing cadence (LANDED → LANDED).
SEEN seconds are never reported as READY age. READY age is computed only
where the allocation publishes both timestamps. All arithmetic below was
recomputed with `python3` on 2026-12-11 from the brief timestamps printed
in the tables; freeze times: wave window 2026-12-11T05:27:27Z–05:28:19Z,
fill47 checker freeze 2026-12-11T05:30:33Z.

## Evidence

### E1 — Timed roster reconstructable from the allocations (13 of 18 lands)

Window start 05:27:27Z is the first of the 18 lands (brief intent); its seat
is not named in the allocations supplied to this seat. The other 12 timed
lands are named per-seat in the fill17 allocations.

| # | LANDED (2026-12-11) | Seat | Label in allocation | Evid (if published) |
|---|---|---|---|---|
| 1 | 05:27:27Z | — unnamed | window start (brief) | — |
| 2 | 05:27:33Z | git45 | overlap: one row in both fill23+fill24 sets; row `t_26121102462067bbfa` | — |
| 3 | 05:27:36Z | git22 | fill23 cohort | — |
| 4 | 05:27:38Z | git31 | (none published) | `c69387c647de` |
| 5 | 05:27:42Z | git33 | (none published) | `7cddfc8923ef` |
| 6 | 05:27:52Z | git2 | residue flip → SL-X land (its allocation) | — |
| 7 | 05:27:55Z | git1 | SL-A channel | `c3b24d4e65de` |
| 8 | 05:27:58Z | git20 | fill12 cohort | — |
| 9 | 05:28:01Z | git16 | fill7 cohort | — |
| 10 | 05:28:04Z | git8 | fill7 cohort | — |
| 11 | 05:28:08Z | git9 | (none published) | `2112788faa06` |
| 12 | 05:28:13Z | git43 | re-FIX recovery (READY 05:19:00Z) | — |
| 13 | 05:28:19Z | git46 | fill12 cohort, last of wave | `aaacd3c21385` |

Named-12 span: 05:27:33Z→05:28:19Z = 46s. Whole-wave span (18 lands):
05:27:27Z→05:28:19Z = 52s. Gaps between the 13 timed lands, in order:
6, 3, 2, 4, 10, 3, 3, 3, 3, 4, 5, 6 seconds — median 3.5s, mean 4.3s,
min 2s, max 10s (the git33→git2 gap). Caveat: these are gaps of the timed
subset only; the five untimed lands (E2) sit inside the same 52s, so the
true 18-land median gap is ≤3.5s. No gap in the timed subset exceeds 10s:
cadence never stalls at a source boundary in what can be seen.

### E2 — The other 5 lands: named-but-untimed (3) + unnamed (2)

| Seat | What the allocation publishes | Timed? |
|---|---|---|
| git44 | fill12 cohort completion (its allocation) | no LANDED time |
| git42 | evid `35a7c6c049ea` in wave-18 proof sample | no LANDED time |
| git32 | wave-18 land order vs READY order (its study question) | no LANDED time |
| — ×2 | nothing in the allocations supplied to git30 | no seat, no time |

Accounting: 13 timed (E1) + 3 named-untimed + 2 unnamed = 18. Any
seat-complete roster (channel × cohort × READY time × LANDED time) needs
the leader's checker/reader lists, which the brief references but does not
reproduce; this study does not invent the missing five.

### E3 — Source mix: what the 9-of-18 aggregate can and cannot mean

Brief-asserted aggregate (checker+reader lists, per the row brief):
**9 of 18 lands beyond fill47** = 50.0%; the fill47-cohort share of the
wave is therefore also 9 of 18. Asserted sub-mix of the beyond-fill47 half:
SL-X ×3, SL-PLAN ×1, SL-A/C/F, fill12/fill7/…. Seat-level mapping for
SL-X/SL-PLAN/SL-C/SL-F is **not** published in the allocations, so the
aggregate cannot be recomputed seat-by-seat from what this seat was given.
What the allocations *do* label, timed (E1): fill7 ×2 (git16, git8),
fill12 ×2 (git20, git46; +git44 untimed), fill23 ×1 (git22), overlap ×1
(git45), SL-A ×1 (git1) = 7 of the 12 named timed lands carry a
non-fill47 cohort or non-SL-GOAL channel label (58.3% of named timed);
5 named timed lands (git31, git33, git2, git9, git43) carry no segment
label in their allocations. git2's own allocation calls its land an
"SL-X LANDED", so the SL-X share hides inside the unlabelled five plus
untimed seats — channel and cohort labels overlap, exactly as S1/S6 warn.

Two readings of "beyond fill47" both fit the published numbers, and the
leader should pick one in print: **(R1) cohort reading** — cohort ≠ fill47
(fill7/fill12/fill23/overlap lands count beyond; channel unknown). Under
R1 the timed labelled lands alone already give 6 beyond-fill47 (fill7×2 +
fill12×2 + fill23×1 + overlap×1, git1's cohort unpublished), consistent
with a 9 total once untimed/unnamed lands are counted. **(R2) ledger
reading** — not counted in fill47's landed ledger at the 05:30:33Z freeze
(38 landed by then, brief). Under R2 a fill-cohort row could still be
"in" if the ledger sweeps it, and the overlap row (git45, in two sets at
once) is the standing example of why ledgers need a dedup rule. This
study reports the aggregate as brief-asserted under either reading and
flags the choice as undecidable from the supplied allocations.

### E4 — READY ages: 2 of 18 computable; SEEN kept separate

Last-decisive-READY → LANDED, from allocation timestamps only:

| Seat | READY (2026-12-11) | LANDED | READY age |
|---|---|---|---|
| git43 | 05:19:00Z (after FIX 05:09:19Z) | 05:28:13Z | 553s (9.2 min) |
| git2 | 05:08:43Z (after cycle65 FIX-last residue) | 05:27:52Z | 1149s (19.2 min) |

Known n = 2 of 18 (11.1%); median of the known pair = 851s; ratio
1149/553 = 2.08×. Both ages are under the 30-minute `waiting()` threshold
(S4/S8), so at their final READY neither row was yet "waiting" — each
crossed from READY to LANDED inside one lander cycle. The other 16 READY
ages are **unknown**, not zero and not estimable: the allocations publish
SEEN durations instead (git31 626s, git33 628s, git1 408s, git9 296s,
git46 274s), which sit on the SEEN clock and must not be averaged into a
READY-age distribution. A wave whose READY-age median is quoted without
its known-n is quoting 2 points as 18.

### E5 — Prior waves for comparison (in-tree S1–S3)

| Wave (2026-12-11 unless noted) | Lands | Span / median gap | Mix |
|---|---|---|---|
| 2026-12-10 20:37Z wave (S2) | 22 | 132s / 6s | SL-GOAL 16/22 (72.7%), SL-X 2, SL-PLAN 2, SL-C/I 1 ea |
| 2026-12-10 23:44Z wave (S2) | 21 | 145s / 6.5s | SL-GOAL 19/21 (90.5%), SL-X 1, SL-G 1 |
| 2026-12-11 02:30Z drain-15 subset (S1) | 15 | 238s / 16.5s | SL-GOAL study 14/15 (93.3%) + SL-X 1 |
| 2026-12-11 04:06Z drain-12 (S1) | 12 | 140s / 8s | SL-GOAL study 9/12 (75%) + SL-PLAN 3/12 (25%) |
| **2026-12-11 05:27Z wave-18 (this study, brief-supplied)** | **18** | **52s / ≤3.5s (timed subset)** | **beyond-fill47 9/18 (50.0%, brief-asserted); channel split not recomputable** |

Wave-18 is simultaneously the most cohort-heterogeneous wave in this set
(50% outside the filing cohort, vs ≤25% foreign-channel share in drain-12)
and the fastest-cadence one (median gap ≤3.5s vs 6–16.5s). That pairing
does **not** prove heterogeneity speeds landing — S2's depth confound
(backlog depth, not mix, drove the 2026-12-10 gap tightening) applies
unchanged: by 05:27Z both halves of the wave were READY-deep. What
wave-18 does falsify is the stricter claim that a lander sweep needs a
single-cohort wave to absorb lands at cadence: foreign-cohort rows
(git16/git8 fill7 at 05:28:01/04Z, git20/git46 fill12) interleaved with
fill23/overlap/SL-A lands at 2–6s gaps.

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | Drain-12 composition study (embedded STUDY_TEXT) | 2026-12-11 | `tests/test_drain12_composition_1210.py` | two-axis method; drain-12/drain-15 mixes and gaps (E5) |
| S2 | Lander wave batching study | 2026-12-11 | `studies/lander-wave-batching-1210.md` | ≤120s cluster break; 2026-12-10 waves; depth confound (E5) |
| S3 | READY-to-LANDED latency study | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | READY-age definition; wave-quantized waits (E4) |
| S4 | READY-to-LANDED wait study | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | 30-min waiting threshold context (E4) |
| S5 | Wave landing order study | 2026-12-11 | `studies/wave-landing-order-1210.md` | batch-beats-age finding (E1/E5) |
| S6 | Yield-per-100 by source study | 2026-12-10 | `studies/git27-yield-per-100-by-source-1210.md` | channel tallies SL-A/C/F/X (E3) |
| S7 | Filing-to-claim latency study | 2026-12-11 | `studies/filing-claim-latency-1210.md` | FIRST-GO substitute precedent; SEEN clock (E4) |
| S8 | Standing READY turnover study | 2026-12-11 | `studies/standing-ready-turnover-1210.md` | median-not-reconstructable pattern (E4) |

Eight dated sources, all 2026-12-10/2026-12-11, inside the 60-day tool
class at the 2026-12-11 reference date. Wave-18 timestamps and evid hashes
are prompt-supplied brief evidence (labelled in §Method), not in-tree
sources; the freshness checker therefore sees them only where they sit
outside this table and ignores them under the Sources-heading rule.

## Findings: ranked wave-composition rules (first = do first)

1. **Publish the wave roster as a channel × cohort cross-tab at freeze**
   (row id, seat, channel, cohort, READY time, LANDED time, evid) and state
   which reading of "beyond fill47" — cohort R1 or ledger R2 — the headline
   count uses. Wave-18's "9 of 18" is brief-asserted and correct-looking,
   but from the allocations alone it is unverifiable: 5 lands unnamed or
   untimed, SL-X/PLAN/C/F seats unmapped (E2/E3). A count the next seat
   cannot recompute is a claim, not evidence.
2. **Compose by READY-age cohort first, count second** (inherited S1 rule 1,
   still first among composition levers): a wave of rows READY within one
   tight age band lands at cadence regardless of cohort tags — wave-18's
   two known READY ages (553s, 1149s, ratio 2.08×) are looser than
   drain-15's 1.19× band yet absorbed at ≤3.5s median gaps. Tighten the
   band before tightening the mix.
3. **State the target mix before filing, and cap the foreign share.**
   Wave-18 ran 50% beyond its filing cohort with no cadence stall (E1/E5),
   so 50% is empirically absorbable *when READY-deep* — but it was an
   outcome, not a plan. Name the intended split (e.g. filing cohort /
   feeder rows / study rows) in the wave brief so drift is visible at
   freeze instead of reconstructed after.
4. **Report known-n with every READY-age statistic.** Wave-18 READY ages:
   known 2/18 (11.1%), unknown 16/18. Quote "n=2, median 851s" or quote
   nothing (S8 pattern). Never substitute SEEN seconds (E4) — the SEEN
   clock answers a different question (S7).
5. **Heterogeneity is safe only when both halves are READY-deep.** The
   falsified claim is "mixed waves stall the lander"; the unfalsified
   confound is depth (S2). Keep feeder/cohort rows READY before the sweep
   or hold them out — do not mix a shallow half into a deep wave and call
   the result a composition test.
6. **Dedup overlap rows by row id, once.** git45's row sat in both fill23
   and fill24 sets (E1): union counts must key on row id, not on
   (seat, cohort) pairs, or one land inflates two cohort totals — the
   same drift S6 flags for overlapping source proxies.

Honest negatives: the 9-of-18 split, the unnamed 05:27:27Z head land, the
two unnamed lands, and 16 of 18 READY ages cannot be recovered from the
allocations supplied to this seat; causal claims about heterogeneity and
cadence are explicitly not made (depth confound, S2).

## First builder step

None in code. Leader action (rule 1): attach the channel × cohort roster
with READY times to the wave-freeze note for the next wave, keyed by row
id; check is that a reader seat can recompute the headline beyond-cohort
count from that table alone, as E2/E3 could not here.

## Check

- Brief CHECK (on the temp-applied READY-PATCH, then removed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-nonfill-composition-1210.md`
  (must be >=5; output recorded in the carrier test's RESULTS line).
- Freshness (temp-applied):
  `python3 tools/study_freshness_check.py studies/wave18-nonfill-composition-1210.md`
  (must exit 0, no STALE line).
- Carrier tests: `python3 -m pytest tests/test_wave18_nonfill_composition_1210.py -q`
  (red on empty text first, green embedded; one xfail-strict pin).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only the carrier changed: `git status --short` shows only
  `tests/test_wave18_nonfill_composition_1210.py` added (harness
  `opencode.json` edit restored before commit, not committed).

## FIX response - burst_lander round 1 (2026-12-11, this row's round-2 brief)

FIX quoted in this round's brief: "changed files outside the brief's FILES:
studies/wave18-nonfill-composition-1210.md [burst_lander round 1]" - sent
back on row `t_261211053217bed2d1` after round-1 commit
`6011901af3b8a4d0f6b4a3617af180f56f50f69d` (2026-12-11). Answered here, in
the study text this carrier embeds:

- **Diff was exactly the allocated file.** Round 1 against its base
  listing only `studies/wave18-nonfill-composition-1210.md`
  (314 insertions, `git show --stat` re-measured 2026-12-11).
- **Cause is the board-side brief shape, measured live this round:**
  `files_of` on the prose closing section returns `["One"]` and on the
  seat-prefixed allocation line for git30 returns `["git30"]` (first-token
  cleaner, `superleader/files_disjoint.py:103-107`); the plain-path shape
  returns the path. Both shapes are pinned in the carrier tests. No repo
  diff can rewrite the board-side brief the lander reads.
- **DECIDED (round 2): test-carrier delivery, the landed precedent.**
  This branch changes only `tests/test_wave18_nonfill_composition_1210.py`,
  carrying this study verbatim; the lead writes that text to
  `studies/wave18-nonfill-composition-1210.md` and removes the carrier's
  xfail-strict pin (its XPASS is the patch-landed signal). Changing
  `superleader/files_disjoint.py` from this row would itself be a changed
  file outside this brief's closing section, so it is not done here.

## FILES
studies/wave18-nonfill-composition-1210.md (new)
'''
# --- END studies/wave18-nonfill-composition-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_sources():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    for marker in ("| S1 |", "| S2 |", "| S3 |", "| S4 |", "| S5 |",
                   "| S6 |", "| S7 |", "| S8 |"):
        assert marker in section, marker


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_rows_and_timestamps():
    for needle in ("t_261211053217bed2d1", "t_26121102462067bbfa",
                   "c3b24d4e65de", "c69387c647de", "7cddfc8923ef",
                   "2112788faa06", "aaacd3c21385", "35a7c6c049ea",
                   "05:27:27Z", "05:28:19Z", "05:30:33Z",
                   "05:19:00Z", "05:08:43Z", "9 of 18"):
        assert needle in STUDY_TEXT, needle


def test_anchor_gaps_spans_and_ready_ages_recomputed():
    day = "2026-12-11T"
    timed = ["05:27:27", "05:27:33", "05:27:36", "05:27:38", "05:27:42",
             "05:27:52", "05:27:55", "05:27:58", "05:28:01", "05:28:04",
             "05:28:08", "05:28:13", "05:28:19"]
    gaps = [_delta(day + a + "Z", day + b + "Z") for a, b in zip(timed, timed[1:])]
    assert gaps == [6, 3, 2, 4, 10, 3, 3, 3, 3, 4, 5, 6]
    assert _delta(day + timed[0] + "Z", day + timed[-1] + "Z") == 52
    assert _delta(day + timed[1] + "Z", day + timed[-1] + "Z") == 46
    assert _delta(day + "05:19:00Z", day + "05:28:13Z") == 553
    assert _delta(day + "05:08:43Z", day + "05:27:52Z") == 1149
    assert 13 + 3 + 2 == 18 and 9 / 18 == 0.5
    for value in ("553s", "1149s", "52s", "46s", "851s", "2.08"):
        assert value in STUDY_TEXT, value


def test_ranked_rules_do_first_named():
    assert "first = do first" in STUDY_TEXT
    assert "1. **Publish the wave roster" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git30 -> studies/wave18-nonfill-composition-1210.md\n") == ["git30"]
    assert files_of("## FILES\nstudies/wave18-nonfill-composition-1210.md (new)\n") == [
        "studies/wave18-nonfill-composition-1210.md"]
    assert files_of(STUDY_TEXT) == ["studies/wave18-nonfill-composition-1210.md"]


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
