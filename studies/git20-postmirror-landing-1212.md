# Post-mirror landing chain times: git20's study row lands in the 25-flip wave, and ranked chain-timing evidence rules

Slug: `git20-postmirror-landing-1212`
Study date: 2026-12-12
Seat: git20
Row: t_2612120133133ac6ba (SL-GOAL fill17, cycle119 replacements)
Subject row: t_261212004519d7cb35 (postmirror-chain-times, git20),
landed 2026-12-12T01:27:32Z (brief-relayed, see Evidence boundary).

FILES: studies/git20-postmirror-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: subject row t_261212004519d7cb35 landed
  2026-12-12T01:27:32Z inside a 25-flip burst_lander wave
  (2026-12-12T01:26:49Z-2026-12-12T01:27:42Z, 53 s). Build its note chain
  with timestamps, price only the legs both of whose endpoints are clocked,
  censor the rest, and rank chain-timing evidence rules (first = do
  first). One new studies file only. Stand-down first (Done-when 0):
  checked 2026-12-12 in this checkout — `ls
  studies/git20-postmirror-landing-1212.md` -> no such file; slug free,
  no same-slug study in `studies/` to stand down for.
- **BEST:** Reuse-after-audit, extend the gap. The landed predecessor
  `studies/postmirror-chain-times-1210.md` (this same subject row's
  deliverable) priced the fill12 chain inside it and left mirror/READY
  legs censored; its carrier `tests/test_own_postmirror_chain_1210.py`
  holds the censoring discipline and the row-id attribution warning.
  This file adds what neither prices: the subject study row's own
  filed -> LANDED chain into the 2026-12-12T01:27:32Z wave, placed
  against the 17 brief-allocated sibling lands in the same wave.
- **DATA:** Measured 2026-12-12 in this clone (HEAD `73d1955`, branch
  `burst/t_2612120133133ac6ba`, clock 2026-12-12T01:56:09Z): predecessor
  study present with its freezes and CHECK output in-file; grep for
  `01:27:32` and for `t_261212004519d7cb35` over clone `*.md`/`*.py`
  outside the predecessor = 0 hits (measured 2026-12-12), so the landing
  instant, the wave window and the probe freeze are brief-relayed only
  and labelled so wherever used. Freezes stated: wave close
  2026-12-12T01:27:42Z and leader probe 2026-12-12T01:32:52Z (this
  brief); predecessor checker END freeze 2026-12-11T05:30:33Z and 05:18
  drain freeze 2026-12-11T05:20:11Z (predecessor study).
  `tools/test_study_door.py` named by the kit preamble does not exist
  in this checkout (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so per in-tree precedent this note ships
  inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) subject-chain
  table pricing legs by endpoint source class (in-clone / carrier /
  brief-relayed / row-id-derived), censoring the rest; (3) allocated
  cohort table (17 lands brief-relayed in this row's allocation list)
  with offset, rank and gap arithmetic recomputed 2026-12-12; (4) >= 5
  dated sources in threshold; (5) scored evidence rules, winner first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-postmirror-landing-1212.md`
  prints >= 5; evidence table (row ids + timestamps, freeze times
  stated) + ranked conclusion (winner first) present; freshness tool
  exit 0; full suite green with pass count; `git status --porcelain`
  shows only this file added (harness `opencode.json` edit reverted
  before commit, never committed).

## Question

Subject row t_261212004519d7cb35 — the row whose deliverable is the
landed predecessor study above — landed at 2026-12-12T01:27:32Z,
43 s into a 53 s, 25-flip wave. Which legs of its own chain
(filed -> mirror -> SEEN -> READY -> LANDED) can actually be priced
from this clone, which are censored, where does it sit inside the
wave, and what evidence rules would make the next chain-timing claim
landable first try?

## Evidence boundary (read before the tables)

- **In this clone:** the predecessor study file and its internal
  evidence — its subject chain (fill12 row `t_261211043036b78c08`),
  its freezes (2026-12-11T05:30:33Z, 2026-12-11T05:20:11Z) and its
  CHECK output block (grep count 39, freshness counted 10 dated
  sources, suite last line `5060 passed, 4 skipped, 309 xfailed`)
  at `studies/postmirror-chain-times-1210.md:21-29,75-79,241-249`.
- **Row-id-derived (proven decode, any age, not counted as a source):**
  the predecessor decodes `t_261211043036b78c08` to filed
  2026-12-11T04:30:36Z (`studies/postmirror-chain-times-1210.md:85`).
  The same decode on the subject id gives filed
  2026-12-12T00:45:19Z, recomputed 2026-12-12.
- **Brief-relayed only (0 in-clone hits, measured 2026-12-12):** the
  subject LANDED instant 2026-12-12T01:27:32Z, the wave window
  2026-12-12T01:26:49Z-2026-12-12T01:27:42Z with 25 flips, all 17
  allocated sibling land instants, the probe freeze
  2026-12-12T01:32:52Z (OPEN=0 for the 17 allocated seats), and the
  other-open-rows state at the cycle119 census (26 READY rows awaiting
  lander verdicts; HELP-blocked git13/21/28/29/41/5/6). Every use
  below carries that label; no brief-relayed instant is silently
  upgraded to in-clone evidence.

## Evidence table 1 — subject chain (row t_261212004519d7cb35)

| Leg / stage | Instant (UTC) | Source class | Duration (recomputed 2026-12-12) |
|---|---|---|---|
| filed (row-id clock, derived) | 2026-12-12T00:45:19Z | row-id decode, method of predecessor `:85` | filed -> LANDED 2533 s (42m13s) |
| filed -> wave open | 2026-12-12T01:26:49Z (brief) | derived + brief-relayed | 2490 s = 98.3% of filed -> LANDED (derived) |
| mirror_at | not relayed numerically | — | censored (>= 0); never substitute filed -> SEEN for it |
| seen_at / SEEN agent-seconds | not relayed for this row | — | censored; cannot be placed in any SEEN cohort |
| decisive ready_at | not relayed numerically | — | censored, bounded <= 2533 s elapsed |
| landed commit (committer clock) | not relayed in any source found 2026-12-12 | — | commit -> hub leg censored; wave instants are hub-note clocks, never commit clocks |
| landed_at (hub note) | 2026-12-12T01:27:32Z | brief-relayed (0 in-clone hits) | +43 s into the 53 s wave; 10 s before wave close (derived) |
| subject -> probe freeze | 2026-12-12T01:32:52Z (brief) | brief-relayed | 320 s elapsed; OPEN=0 at freeze proves zero at the freeze, not a 320 s zero duration (see Finding 4) |

The predecessor's own subject chain, for the inside-the-study leg
(all 2026-12-11, from `studies/postmirror-chain-times-1210.md:85-91`):
fill12 row `t_261211043036b78c08` filed 2026-12-11T04:30:36Z ->
SEEN 2026-12-11T05:01:12Z -> LANDED 2026-12-11T05:27:58Z
(filed -> LANDED 3442 s; SEEN -> LANDED 1606 s; +31 s into the 52 s
wave-18 window). That chain is now landed artefact; it is evidence
about wave mechanics, not about the subject row's own 2026-12-12 legs,
which stay censored above.

## Evidence table 2 — allocated cohort in the same wave (brief-relayed instants, recomputed 2026-12-12)

Wave: 2026-12-12T01:26:49Z-2026-12-12T01:27:42Z, span 53 s, 25 flips
(brief) = 28.3 flips/min (derived). Allocated subset n=17 of 25
(68.0%, derived); the other 8 flips' instants are not relayed in this
brief, so the subject's overall wave rank is censored to [13, 21]:
12 allocated lands precede it and at most all 8 unallocated do too.

| # (allocated order) | Seat | Row id | LANDED (UTC, brief-relayed) | Offset into wave |
|---|---|---|---|---|
| 1 | git35 | `t_261212004846a5a99e` | 2026-12-12T01:27:06Z | +17 s |
| 2 | git6 | `t_26121121524521ea6a` | 2026-12-12T01:27:08Z | +19 s |
| 3 | git39 | `t_261212004549cf078a` | 2026-12-12T01:27:10Z | +21 s |
| 4 | git31 | `t_261212004539ea6ef2` | 2026-12-12T01:27:12Z | +23 s |
| 5 | git32 | `t_261212004541282886` | 2026-12-12T01:27:14Z | +25 s |
| 6 | git13 | `t_2612120048385ea68d` | 2026-12-12T01:27:17Z | +28 s |
| 7 | git37 | `t_261212004848a8f008` | 2026-12-12T01:27:19Z | +30 s |
| 8 | git34 | `t_2612120045443406d3` | 2026-12-12T01:27:21Z | +32 s |
| 9 | git16 | `t_261212004841fa3315` | 2026-12-12T01:27:23Z | +34 s |
| 10 | git47 | `t_26121200455749ec04` | 2026-12-12T01:27:25Z | +36 s |
| 11 | git48 | `t_261212004558c9c3ac` | 2026-12-12T01:27:27Z | +38 s |
| 12 | git42 | `t_26121200455208fc78` | 2026-12-12T01:27:29Z | +40 s |
| 13 | **git20 (subject)** | **`t_261212004519d7cb35`** | **2026-12-12T01:27:32Z** | **+43 s** |
| 14 | git43 | `t_261212004851832a99` | 2026-12-12T01:27:34Z | +45 s |
| 15 | git46 | `t_2612120048533b5001` | 2026-12-12T01:27:38Z | +49 s |
| 16 | git44 | `t_261212004554938d9e` | 2026-12-12T01:27:40Z | +51 s |
| 17 | git21 | `t_26121200452052bd22` | 2026-12-12T01:27:42Z | +53 s (wave close) |

Derived cohort shape (recomputed 2026-12-12): allocated gaps are
16 values in {2, 2, 2, 2, 3, 2, 2, 2, 2, 2, 2, 3, 2, 4, 2, 2} s,
median 2 s. The allocated head starts +17 s after wave open
(2026-12-12T01:26:49Z -> 2026-12-12T01:27:06Z); that 17 s head and
the 8 unallocated flips are unclocked in this brief. For scale only,
earlier waves in-tree ran 18 lands in 52 s = 20.8/min (2026-12-11
wave-18) and 20 lands in 74 s = 16.2/min (2026-12-11 05:18 drain) —
different flip definitions, descriptive, never pooled.

## Findings

1. **Wave wait dominates the subject chain exactly as it dominated
   its predecessor's.** 2490 s of the 2533 s filed -> LANDED elapsed
   before the wave even opened (98.3%, derived; lower-grade endpoints:
   derived filed, brief-relayed land). The predecessor subject showed
   the same shape on its SEEN leg (1575 s of 1606 s, 98.1%). A chain
   that ends in a wave spends its life waiting for the wave; the
   in-wave 43 s is the tail, not the latency.
2. **Position, not duration, is the subject's priced in-wave fact.**
   +43 s into a 53 s wave, 10 s before close, 13th of 17 allocated
   (76.5% through the allocated list, derived), overall rank censored
   to [13, 21] of 25 because 8 flip instants are unrelayed. Any
   sentence of the form "git20 landed 13th of 25" would invent the
   unallocated 8; the bound is the honest form.
3. **Only one leg of the subject chain is priceable at all, and it is
   the lowest-grade pair available.** filed (row-id-derived) ->
   LANDED (brief-relayed) = 2533 s. mirror, SEEN, decisive READY and
   commit legs are censored — no endpoint relayed for this row in
   this clone. The predecessor study's internal evidence (freezes,
   CHECK block) is stronger in-clone proof than the landing instant
   itself, which exists here only as brief text (0 hits measured
   2026-12-12). A send proves landing to the lander; a reader in
   this clone can only read it back labelled brief-relayed.
4. **Elapsed is not zero-duration (probe leg).** LANDED ->
   2026-12-12T01:32:52Z probe is 320 s elapsed with OPEN=0 at the
   freeze for the allocated seats. Zero *at* the freeze is proven;
   zero *since* the land is not — intervening rows, if any, are not
   in this clone. Quoting "320 s idle" would convert elapsed time
   into an idle claim the clocks do not carry.
5. **Seat names collide; row ids do not.** This brief's other-open-rows
   state lists HELP-blocked git13/git21 rows at the cycle119 census,
   and explicitly notes the landed git13 (`t_2612120048385ea68d`) and
   git21 (`t_26121200452052bd22`) rows above are DIFFERENT rows.
   Keying chains by seat would merge a blocked chain with a landed
   one — the same attribution fault the predecessor flagged for
   `t_261211043036b78c08`. The 26 READY rows awaiting verdicts and
   the 7 HELP-blocked rows are census-freeze state (2026-12-12,
   brief-relayed), evidence only; nothing here re-derives them.
6. **Honest negatives.** (a) No board DB in this clone: no note
   timestamp (mirror/SEEN/READY) for the subject row is readable
   here. (b) 8 of 25 wave flips and the 17 s wave head are
   unclocked in the brief; overall rank and early-wave rate are
   censored. (c) The subject commit clock is not relayed, so the
   commit -> hub leg cannot be priced. (d) n=17 allocated instants
   are brief-relayed; if a hub export moves any one, offsets and
   the [13, 21] rank bound move with it.

## Sources (dated)

Age classes per brief: tools/data within 60 d of 2026-12-12, methods
within 2 y, proven math any age flagged and not counted. All dated
sources below are fleet artifacts dated 2026-12-11 to 2026-12-12,
in-threshold.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: subject LANDED 2026-12-12T01:27:32Z, wave window 2026-12-12T01:26:49Z-2026-12-12T01:27:42Z (25 flips, 53 s), 17 allocated lands, probe 2026-12-12T01:32:52Z OPEN=0, other-open-rows census state | 2026-12-12 | row `t_2612120133133ac6ba` brief (hub) | Tool/data, within 60 d |
| 2 | Predecessor study (subject row's deliverable): subject chain tables, freezes 2026-12-11T05:30:33Z / 2026-12-11T05:20:11Z, CHECK block (39 dated lines, suite 5060 passed) | 2026-12-12 | `studies/postmirror-chain-times-1210.md:21-29,75-91,241-249` | Tool/data, within 60 d |
| 3 | Predecessor carrier: git20 SEEN 2026-12-11T05:01:12Z, LANDED 2026-12-11T05:27:58Z, mirror/READY censoring, row-id collision warning | 2026-12-11 | `tests/test_own_postmirror_chain_1210.py:44-90,163-189` | Tool/data, within 60 d |
| 4 | Wave-18 feeder carrier: decisive READY clocks and timed land order inside the 2026-12-11 wave | 2026-12-11 | `tests/test_wave18_feeder_rows_1210.py:132-144,376-394` | Tool/data, within 60 d |
| 5 | Mirror-note cadence study: filing -> mirror cadence, censored-leg-reported-as-bound rule | 2026-12-11 | `studies/mirror-note-cadence-1210.md` | Method, within 2 y |
| 6 | READY-to-landed wait study: waits are wave-quantized, end at waves | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | Method, within 2 y |
| 7 | Wave landing order study: in-batch order evidence and its limits | 2026-12-11 | `studies/wave-landing-order-1210.md` | Method, within 2 y |
| 8 | Own fill7 landed update study: brief-relayed labelling, elapsed-vs-duration censoring at the 2026-12-12T00:47Z census | 2026-12-12 | `studies/own-fill7-landed-update-1210.md:37-46,77-85,139-147` | Method, within 2 y |

In-threshold count (sources 1-8): 8. Interval arithmetic (2533 s,
2490 s, 98.3%, 320 s, 28.3/min, rank bound [13, 21], median gap 2 s)
was recomputed 2026-12-12 with stdlib datetime; it is proven
arithmetic, labelled derived where used, and not counted.

## Ranked chain-timing evidence rules (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes or false
claims from a chain-timing statement · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = note habit only) ·
**CHECK** verifiable from board notes at the next wave.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **A. Price a leg only when both endpoints are clocked, and label each endpoint's source class (in-clone git / carrier / brief-relayed / row-id-derived); censor the rest as bounds with n printed.** Finding 3: exactly one subject leg prices (derived filed -> brief-relayed land, 2533 s) and it is the weakest pair available; mirror/SEEN/READY/commit stay bounds. This is the rule that keeps every other number in this file honest. | 5 | 5 | 5 | 4 | **19** |
| 2 | **B. Report wave position before wave duration: offset into the wave, seconds before close, and rank as a bound when flips are unrelayed.** Finding 2: +43 s / 10 s-before-close / rank [13, 21] is the complete honest in-wave statement; "13th of 25" invents 8 instants nobody relayed. | 4 | 5 | 5 | 4 | **18** |
| 3 | **C. Stamp a freeze on every fleet claim: wave close, probe instant, checker END — a claim with no freeze is unclaimed.** Finding 5: the 26 READY / 7 HELP-blocked state is true at the cycle119 census freeze (2026-12-12, brief) and nowhere else; the predecessor's freezes (2026-12-11T05:30:33Z) are why its tables still read cleanly. | 3 | 5 | 5 | 4 | **17** |
| 4 | **D. Key every chain by row id, never by seat; decode the filed clock from the id and flag seat collisions on sight.** Finding 5: landed git13/git21 rows are different rows from the blocked git13/git21 rows in the same brief; the predecessor's `t_261211043036b78c08` collision is the same fault one cycle earlier. | 3 | 5 | 4 | 4 | **16** |
| 5 | **E. Keep the clocks in separate columns forever: row-id filed, commit committer, hub LANDED note, SEEN agent-seconds.** Inherited from the predecessor (retained, not re-earned): its 408 s / 1318 s / ~200 s medians are three different quantities, and this study's subject has no commit clock at all — substituting hub wave time for it would manufacture a leg. | 2 | 4 | 5 | 3 | **14** |
| 6 | **F. REJECTED: pool waves into one median latency, or quote elapsed-to-probe as idle/zero duration.** Finding 4 plus the descriptive-only rates in Table 2 (28.3/min on 2026-12-12 vs 20.8/min and 16.2/min on 2026-12-11, different flip definitions) show pooling mixes definitions and censoring; the 320 s probe elapsed is not a zero duration. | 1 | 1 | 3 | 2 | **7** |

**Winner: A first, then B, C, D, E retained, F rejected.**
A governs whether any chain number may be printed at all (Finding 3
shows one priceable leg of five); B and C fix the two shapes honest
wave claims actually take (position-with-bound, Finding 2;
freeze-stamped census state, Finding 5); D stops the seat-collision
merge; E prevents the manufactured commit leg. Note the scope split:
the predecessor's R1 (beat the wave snapshot) still governs *seat
behaviour* — get decisive READY standing before the pass. Rules A-E
here govern *evidence*: what a chain-timing claim must cite to be
believed after the wave. Both can be true at once; neither replaces
the other.

### First executable step (follow-up builder row)

1. **Red first:** a fixture board export whose notes carry
   second-precision mirror/SEEN/decisive-READY/commit/LANDED stamps
   plus row ids, asserting a chain report prices only both-clocked
   legs, labels each endpoint's source class, prints rank bounds
   when flips lack instants, and refuses a zero-duration claim from
   elapsed-to-probe alone (Findings 2-4). Watch it fail today: no
   in-tree reporter tiers endpoints this way.
2. **Wire A-D:** at note time, stamp the five clocks and the freeze;
   at report time, key by row id and emit position-with-bound.
3. **Verify:** `python3 -m pytest -q` green; rerun Table 1 on the
   next wave — A is proven when the subject-style chain prices
   >= 3 legs instead of 1, and B when no rank is printed without
   its unrelayed-flip bound.

## Measurable check

```bash
test -s studies/git20-postmirror-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-postmirror-landing-1212.md
python3 tools/study_freshness_check.py studies/git20-postmirror-landing-1212.md
```

prints the dated-line count (>= 5 required; sources 1-8 above are
8 dated rows), freshness exit 0 with no STALE line, and
`git status --porcelain` shows only this file added.

## Row handoff note

- **Prior work reused:** predecessor postmirror study (subject-chain
  tables, freezes, censoring, collision warning, three-clocks rule —
  extended to the study row's own landing, not duplicated), its
  carrier (SEEN/LANDED clocks), wave-18 feeder carrier (READY
  clocks), mirror cadence / READY-wait / landing-order studies
  (cadence, wave quantization, order limits), fill7 update
  (brief-relayed labelling, elapsed-vs-duration). Gap researched:
  pricing t_261212004519d7cb35's own filed -> LANDED chain into the
  2026-12-12T01:27:32Z wave and ranking the evidence rules that
  make such a claim landable.
- **Files:** `studies/git20-postmirror-landing-1212.md` (new, this
  file only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass
  count are pasted in the row's READY note, not invented here.
