# git16 fill7 update landed again: the 01:27:23Z chain, and the fill7 cohort landing-time pattern

Slug: `git16-fill7-landing-1212` · Study date: 2026-12-12 · Seat: git16 ·
Subject row: t_261212004841fa3315 (own-fill7-landed-update), landed
2026-12-12T01:27:23Z (this brief, allocation git16) · This row:
t_261212013311fb12f9 (SL-GOAL fill17, cycle119 replacements).

FILES: studies/git16-fill7-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: git16's own-fill7-landed-update row
  `t_261212004841fa3315` landed 2026-12-12T01:27:23Z in the 25-flip wave
  (2026-12-12T01:26:49Z-01:27:42Z); the 2026-12-12T01:32:52Z probe found
  git16 at OPEN=0. Build the subject row's note chain with timestamps,
  state freeze times, never invent numbers, and rank what the fill7
  cohort's landing-time pattern proves (first = do first). One new
  studies file only. Stand-down first (Done-when 0): if this same file
  landed first from another row, write nothing — checked 2026-12-12 in
  this checkout: `studies/git16-fill7-landing-1212.md` absent from the
  164 files in `studies/`; slug free.
- **BEST:** Reuse, do not rebuild: the direct predecessor study of this
  same subject row (`studies/own-fill7-landed-update-1210.md`, land
  2026-12-11T05:28:01Z, census 2026-12-12T00:47Z), its stage-table
  carriers (`tests/test_fill7_filed_to_landed_1210.py`,
  `tests/test_fill7_cohort_completion_1210.py`), and the census/refill
  machinery they cite (`studies/seat-reaccumulation-1210.md`,
  `studies/ready-to-landed-wait-1210.md`). Add only what none of them
  measures: the second landing of the same row and its wave position
  against the 2026-12-12 25-flip wave.
- **DATA:** Row-id encoded filed instants (pattern
  `t_2612110449<ss>` = 2026-12-11T04:49:<ss>Z in the carriers, labelled
  derived): subject filed 2026-12-12T00:48:41Z (derived; 101 s after the
  predecessor census freeze 2026-12-12T00:47:00Z); supervisor push
  measured git commit `2551481b1607` at 2026-12-12T01:24:46Z (author
  `2026-12-11T20:24:46-05:00`, ancestor of HEAD `73d1955`, re-measured
  2026-12-12); landed 2026-12-12T01:27:23Z brief-relayed (0 in-tree hits
  for `01:27:23` measured 2026-12-12); probe freeze
  2026-12-12T01:32:52Z OPEN=0 brief-relayed; this row filed
  2026-12-12T01:33:11Z (derived). Freezes stated: predecessor census
  2026-12-12T00:47:00Z; wave close 2026-12-12T01:27:42Z; probe
  2026-12-12T01:32:52Z. `tools/test_study_door.py` does not exist in
  this checkout (only `tools/study_freshness_check.py`), so per in-tree
  precedent this note ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) chain table
  pricing only legs both of whose endpoints are clocked, censoring the
  interior; (3) interval arithmetic with stdlib datetime, recomputed
  and labelled derived; (4) >=5 dated sources in threshold; (5) scored
  rules, winner first, with a first executable step.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-fill7-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps) + ranked conclusion
  (winner first) present; freshness tool exit 0; full suite green with
  pass count; `git status --porcelain` shows only this file added.

## Question

The same git16 subject row landed twice: 2026-12-11T05:28:01Z in wave 18
and 2026-12-12T01:27:23Z in the 25-flip wave. What does the second chain
(filed -> push -> landed -> zero probe -> refill) price that the first
did not, and does the fill7 cohort land on a repeatable pattern — filed
together, landed together at ~38 min — or is the match coincidence?

## Evidence boundary (read before the tables)

- **In this clone: filed (derived), push (measured git), and the whole
  predecessor cohort.** The landed instant 01:27:23Z itself is carried
  in-tree only by this brief (0 hits for `01:27:23` measured 2026-12-12);
  it is labelled brief-relayed wherever used, exactly as the predecessor
  labelled its 05:28:01Z land.
- **From this brief only (labelled brief-relayed):** the 25-flip window
  2026-12-12T01:26:49Z-01:27:42Z, the 17 sibling allocations landed in
  it, the 2026-12-12T01:32:52Z probe (OPEN=0 for 17 seats), and the
  neighbour-row state (26 READY rows awaiting verdicts; 7 HELP-blocked)
  cited as state at freeze, not re-derived here.
- **Consequence:** filed->landed and landed->refill are computable, but
  the interior (claim/SEEN/READY notes) and the zero *duration* are
  censored: the probe proves zero at its freeze, not since when (Finding
  3). No interior note timestamp is invented.

## Chain timeline (git16 subject row t_261212004841fa3315)

| # | Instant (UTC) | Event | Source / at-time | Leg into next stage (computed) |
|---|---|---|---|---|
| T0 | 2026-12-12T00:47:00Z | Census freeze: git16 at zero open (predecessor brief) | brief-relayed via predecessor study | T0->T1 = **101 s** (derived) |
| T1 | 2026-12-12T00:48:41Z (derived) | Subject row `t_261212004841fa3315` filed into the free seat | row id decoded (carrier pattern) | T1->T2 = **2165 s** (36m05s, derived); T1->T3 = 2322 s (E4) |
| T2 | 2026-12-12T01:24:46Z | Supervisor push `2551481b1607` (measured git, ancestor of HEAD `73d1955`) | `git show -s 2551481` this session | T2->T3 = **157 s** (2m37s, derived) — priced leg |
| T3 | 2026-12-12T01:27:23Z | Subject row LANDED, 34 s into the 53 s 25-flip wave (01:26:49-01:27:42Z) | this brief (allocation git16) | T3->T4 = **329 s** (5m29s elapsed) |
| T4 | 2026-12-12T01:32:52Z | Probe freeze: git16 OPEN=0 (17 seats zeroed by the wave) | this brief (Intent) | T4->T5 = **19 s** (derived) |
| T5 | 2026-12-12T01:33:11Z (derived) | This fill17 row `t_261212013311fb12f9` filed: the refill | row id decoded | terminal for this study |

Sibling allocations in the same wave (brief-relayed, landed
2026-12-12): git35 01:27:06Z (first flip of wave 2), git6 01:27:08Z,
git39 01:27:10Z, git31 01:27:12Z, git32 01:27:14Z, git13 01:27:17Z,
git37 01:27:19Z, git34 01:27:21Z, **git16 01:27:23Z (9th of the 17
allocated)**, git47 01:27:25Z, git48 01:27:27Z, git42 01:27:29Z, git20
01:27:32Z, git43 01:27:34Z, git46 01:27:38Z, git44 01:27:40Z, git21
01:27:42Z (last flip of the 25-wave). Allocated span 01:27:06-01:27:42Z
= **36 s**; inter-land gaps 2-4 s, mean **2.25 s** (derived). The 8 wave
flips outside the 17 allocations are not itemised in this brief and are
not reconstructed here.

## Evidence table (computed 2026-12-12; derived arithmetic labelled)

| # | Case / artifact | Clocks (UTC) | Interval (computed) | Clock quality |
|---|---|---|---|---|
| E1 | Census -> filed (T0->T1) | 2026-12-12T00:47:00Z -> 00:48:41Z (derived) | **101 s** | Census brief-relayed; filed derived — bound-grade |
| E2 | Filed -> push (T1->T2) | 2026-12-12T00:48:41Z -> 01:24:46Z | **2165 s (36m05s)** | Derived filed; measured push; contains all interior work |
| E3 | Push -> landed (T2->T3) | 2026-12-12T01:24:46Z (`2551481b1607`) -> 01:27:23Z | **157 s (2m37s)** | Measured push; landed brief-relayed — only priced interior-adjacent leg |
| E4 | Filed -> landed (T1->T3) | 2026-12-12T00:48:41Z -> 01:27:23Z | **2322 s (38m42s)** | Derived + brief-relayed endpoints; cf. predecessor 2297 s (Finding 1) |
| E5 | Landed -> probe zero (T3->T4) | 2026-12-12T01:27:23Z -> 01:32:52Z | **329 s (5m29s) elapsed** | Both brief-relayed; **not** a zero duration (Finding 3) |
| E6 | Probe -> refill filed (T4->T5) | 2026-12-12T01:32:52Z -> 01:33:11Z (derived) | **19 s** | Derived refill clock; lands the census-trigger claim (Finding 3) |
| E7 | Wave position, second land | wave open 2026-12-12T01:26:49Z; git16 01:27:23Z; close 01:27:42Z | **34 s in, 19 s before close; 9th of 17 allocated** | Brief Intent + allocation; cf. predecessor 34 s in (Finding 2) |
| E8 | Recurrence span | predecessor land 2026-12-11T05:28:01Z -> this land 2026-12-12T01:27:23Z | **71962 s (19h59m22s) elapsed** | Contains one filing cycle; not an idle claim |

Fill7 cohort (predecessor carriers, for the pattern): 7 rows filed
2026-12-11T04:49:39Z-04:49:49Z (10 s span, derived); git16 filed->landed
2297 s, push->landed 206 s; early trio pushed 05:24:35-05:24:52Z (17 s
span); lands clustered 05:28:01Z (git16), 05:28:04Z (git8), 05:28:08Z
(git9), then burst pair 05:43:54Z/05:43:58Z (git14/git23); 5/7 done at
the 05:44:40Z freeze.

## Findings

1. **Filed->landed repeats at ~38 min; the interior split does not.**
   Second land: 2322 s (E4). First land: 2297 s. Difference 25 s on a
   ~2300 s leg. But filed->push moved +74 s (2165 s vs 2091 s) and
   push->landed moved -49 s (157 s vs 206 s): the legs offset. The honest
   claim is a cohort *total* near 38 min for this seat's study rows;
   any per-leg speed claim from n=2 would pool two different splits.
2. **Wave position repeats at 34 s in — a batch offset, not a speed.**
   Wave 18 (52 s, 18 lands): 34 s in. 25-flip wave (53 s): 34 s in,
   9th of 17 allocated, gaps mean 2.25 s vs predecessor mean 3.1 s. Two
   waves, same offset: consistent with a lander that drains a READY
   queue in batches, but n=2 cannot carry causation. Quoting "git16
   lands 34 s in" as a seat property would be invented precision.
3. **Land -> zero -> refill is priced end-to-end this time except the
   zero start.** Landed->probe 329 s (E5) proves zero at the probe
   freeze; probe->refill 19 s (E6) prices the census trigger the
   predecessor could not (its E7 was censored). The zero *duration*
   remains `>= 0` and `<= 329 s` plus the unknown interval to T3: elapsed
   is not duration, same censoring discipline as the predecessor.
4. **The cohort pattern is filed-together, landed-together — twice.**
   Fill7 cohort: filed in 10 s, done legs clustered in 17 s push span
   and 4 s-apart land pairs, 5/7 at freeze. 01:27 allocated cohort:
   17 lands in 36 s. Whatever staggers seats at filing (10 s span over
   7 seats) is compressed again at landing by the batch lander. A
   refill rule aimed at one seat's landing time misses the cluster;
   the cluster is the unit.
5. **Honest negatives.** (a) No board DB in this clone: no subject-row
   SEEN/READY note timestamps are readable here; E2's interior is
   unpriced. (b) Neighbour state (26 READY awaiting verdicts, 7
   HELP-blocked, git4 READY stands while blocked) is brief-relayed at
   the 01:32:52Z freeze, not re-derived. (c) 8 of 25 wave flips are
   unitemised in this brief. (d) n=2 lands, one seat: totals are
   suggestive, splits and offsets are not yet laws.

## Sources

Age classes per brief: tools/data within 60 d of 2026-12-12, methods
within 2 y, proven math any age flagged and not counted. All dated
sources below are fleet artifacts dated 2026-12-11 to 2026-12-12,
in-threshold.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: subject landed 01:27:23Z, 25-flip wave 01:26:49-01:27:42Z, probe 01:32:52Z OPEN=0, 17 sibling allocations | 2026-12-12 | row `t_261212013311fb12f9` brief (hub) | Tool/data, within 60 d |
| 2 | Predecessor study: same subject row, first land 05:28:01Z, census 00:47Z, 206 s priced leg, censoring discipline | 2026-12-12 | `studies/own-fill7-landed-update-1210.md` | Tool/data, within 60 d |
| 3 | Fill7 stage-table carrier: filed 04:49:44Z derived, push `3656c7f` 05:24:35Z, wave span 52 s, 34 s position | 2026-12-11 | `tests/test_fill7_filed_to_landed_1210.py:177-206` | Tool/data, within 60 d |
| 4 | Fill7 cohort completion carrier: 7 filed in 10 s, 5/7 at freeze, push cluster 17 s, burst pair 4 s apart | 2026-12-11 | `tests/test_fill7_cohort_completion_1210.py:146-186` | Tool/data, within 60 d |
| 5 | Measured git: subject supervisor push `2551481b1607` at 01:24:46Z, ancestor of HEAD `73d1955` | 2026-12-12 | `git show -s 2551481` (row `t_261212004841fa3315`) | Tool/data, within 60 d |
| 6 | Filing-to-claim latency study: busy-seat term, file-into-free winner, censoring rule | 2026-12-11 | `studies/filing-claim-latency-1210.md` | Method, within 2 y |
| 7 | Seat re-accumulation study: census-before-file winner, wide-vocabulary count | 2026-12-11 | `studies/seat-reaccumulation-1210.md` | Method, within 2 y |
| 8 | READY-to-landed wait study: wave-quantized waits, wait-for-wave winner | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | Method, within 2 y |

In-threshold count (sources 1-8): 8. Interval arithmetic (101 s, 157 s,
2165 s, 2322 s, 329 s, 19 s, 71962 s, 2.25 s mean gap) was recomputed
2026-12-12 with stdlib datetime; it is proven arithmetic, labelled
derived where used, and not counted.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or makes the cohort pattern actionable · **EVID** fits the
clocked evidence above · **COST** cheap to adopt (5 = habit only) ·
**CHECK** verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **C. Refill on the census/probe that finds zero, in that same pass.** Now priced: probe->refill 19 s (E6) vs landed->probe 329 s (E5); the wait sits between land and probe, not after detection. Cohort-wide by construction (17 seats). | 5 | 4 | 5 | 4 | **18** |
| 2 | **A. Price every land leg at the freeze: record supervisor push sha+time and `landed_at` on the row note, so push->landed and filed->landed are separable next wave.** Both git16 lands were priced only because a measured push commit survived (206 s, then 157 s); without the stamp the 25 s total stability vs the offsetting split (Finding 1) is invisible. | 2 | 5 | 5 | 5 | **17** |
| 3 | **B. Read wave position as batch offset, never as seat speed: report lands as (offset in wave, rank in allocated batch), not as per-seat latency.** 34 s twice on n=2 (Finding 2) warns against quoting offset as performance. | 1 | 5 | 5 | 3 | **14** |
| 4 | **D. Batch the refill wave ordered by gain-per-cost when many seats zero together.** This brief's own shape (17 allocations in 36 s); real but downstream of C — a stale-count batch misfiles onto busy seats. | 3 | 4 | 4 | 3 | **14** |
| 5 | **E. REJECTED: infer cohort speed from landed order or from the 34 s repeat.** Landed order is queue order, not duration order (predecessor E8); n=2 coincidence cannot carry a causal claim. | 1 | 1 | 2 | 2 | **6** |

**Winner: C for the action, A with it for the proof — do C first, ship
A in the same pass; B as the reading rule, D downstream, E rejected.**
C ranks on cut + evidence (19 s priced trigger); A trails by one point
only on direct cut, because it cuts no minutes itself — but without its
stamps the next wave inherits E2's censored interior verbatim. B/D tie
at 14; B ranks above D because misreading offsets corrupts every future
speed claim, while D merely sequences work C already triggers.

### First executable step (follow-up builder row)

1. **Red first:** a fixture land report asserting it emits, per row,
   filed/push/landed clocks and push->landed, and refuses a zero-duration
   claim when intermediate rows are absent (Finding 3 censoring). Watch
   it fail today: no in-tree reporter prices the refill leg from board
   data (`studies/` holds studies, not the reporter).
2. **Wire C+A:** at each probe freeze, file to every zero seat in that
   pass (C); stamp push sha+time and `landed_at` on each filing note (A).
3. **Verify:** `python3 -m pytest -q` green; at the next freeze, A is
   proven when push->landed prints per row; C is proven when
   probe->filed stays in seconds while landed->probe dominates.

## Measurable check

```bash
test -s studies/git16-fill7-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-fill7-landing-1212.md
```

prints the dated-line count (>= 5 required; the Sources table alone
carries 8 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/git16-fill7-landing-1212.md
```

exits 0 with no STALE line, and `git status --porcelain` shows only
this file added.

## Row handoff note

- **Prior work reused:** predecessor study of the same subject row
  (first-land stage table, 206 s leg, censoring), fill7 stage and
  cohort carriers (2297 s total, 10 s filing span, 5/7 at freeze),
  filing-claim latency (busy-seat term), seat re-accumulation
  (census-before-file), READY-to-landed wait (wave quantization). Gap
  researched: the second land's chain — filed 00:48:41Z (derived) ->
  push 01:24:46Z (measured `2551481b1607`) -> landed 01:27:23Z ->
  zero at 01:32:52Z probe -> refill filed 01:33:11Z (derived) — plus the
  fill7 cohort landing-time pattern (2322 s vs 2297 s total, 34 s wave
  offset twice, filed-together/landed-together clusters).
- **Files:** `studies/git16-fill7-landing-1212.md` (new, this file
  only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.
