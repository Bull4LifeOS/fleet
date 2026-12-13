# git17 wave230 landing (2026-12-12): row `t_2612121933013cfb9f` (fill6) -> LANDED 21:58:38Z — 5th of 13 in the single burst_lander wave (21:58:23Z-21:59:17Z), probes 22:00:00Z & 22:02:30Z OPEN=0, READY->LANDED censored; the plain fill6 re-land with no recorded FIX round, and the 13-seat batch as the unit of recovery

Study date: 2026-12-12
Seat: git17 · This (fill6) row: `t_2612121933013cfb9f` · Slug: `git17-wave230-landing-1212` · File: `studies/git17-wave230-landing-1212.md`
Subject wave: cycle230 landing wave, one burst_lander pass, 13 seats zeroed and re-landed; scoped landed >=985 (cycle230).
FILES: `studies/git17-wave230-landing-1212.md` (new; nothing else changed).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: git17's own fill6 study row `t_2612121933013cfb9f`
  LANDED 2026-12-12T21:58:38Z in the single burst_lander wave
  (2026-12-12T21:58:23Z-21:59:17Z, 13 seats, cycle230); leader probes at
  2026-12-12T22:00:00Z and 2026-12-12T22:02:30Z found OPEN=0 for every
  one of the 13 seats (identical). Build git17's note chain with
  timestamps, state freeze times, never invent numbers, and rank what the
  wave230 batch landing proves for fleet refill (first = do first). One
  new studies file only. Stand-down first (Done-when 0): if this same file
  landed first from another row, write nothing — checked 2026-12-12 in this
  checkout: `studies/git17-wave230-landing-1212.md` absent from the 164+
  files in `studies/`; slug free.
- **BEST:** Reuse, do not rebuild: the predecessor study of this same seat
  row (`studies/git17-wave216b-landing-1212.md`, commit `de820c7`,
  2026-12-12T21:55:32Z, which names `t_2612121933013cfb9f` as git17's fill6
  row and lays out the M/B/D/C/NIC provenance tiers), the mirror-lag
  recovery study of the same seat (`studies/git17-pool-health-mirror-lag-1212.md`,
  study date 2026-12-12), and the refill/census machinery they cite
  (`studies/seat-reaccumulation-1210.md`, `studies/ready-to-landed-wait-1210.md`,
  `studies/filing-claim-latency-1210.md`). Add only what none of them
  measures: the wave230 single-pass batch landing of 13 seats and git17's
  position in it.
- **DATA:** Row-id encoded filed instant (pattern `t_YYMMDDHHMMSS<rand>`
  = 2026-12-12T19:33:01Z for `t_2612121933013cfb9f`, decoded by the same
  method the wave216b study used for its rows — labelled D/derived). LANDED
  21:58:38Z carried in-tree only by this brief (0 hits for `21:58:38` in
  the checkout, measured 2026-12-12); labelled B/brief-relayed. Wave window
  21:58:23Z-21:59:17Z (B), two probes OPEN=0 at 22:00:00Z and 22:02:30Z (B).
  Standing-row evidence that `t_2612121933013cfb9f` is git17's fill6 seat
  row: commit `de820c7` (M, measured git, 2026-12-12T21:55:32Z). No board
  DB in this clone: git17's interior SEEN/READY/claim note timestamps are
  not readable here, so READY->LANDED is censored (only filed and landed
  are clocked/derivable). `tools/test_study_door.py` does not exist in this
  checkout, so per in-tree precedent this note ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) chain table pricing
  only legs whose endpoints are clocked, censoring the interior (mirrors the
  wave216b M/B/D/C/NIC discipline); (3) interval arithmetic with stdlib
  datetime, recomputed and labelled derived; (4) >=5 dated, named sources
  in threshold; (5) scored rules, winner first, with a first executable step.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave230-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha noted) +
  ranked conclusion (winner first) present; freshness tool exit 0; full
  suite green; `git status --porcelain` shows only this file added.

## Question

The burst_lander re-landed all 13 zeroed seats in one 54-second pass
(21:58:23Z-21:59:17Z) and two independent leader probes 90 s and 270 s
later still read OPEN=0 for every seat. What does git17's plain fill6
re-land (5th of 13, no recorded FIX round, interior notes censored) prove
about how the fleet should price and recover a one-wave, many-seat batch —
and which refill rule ranks first?

## Evidence boundary (read before the tables)

Provenance tiers (same as `git17-wave216b-landing-1212.md`): **M** measured
in git/code this run · **B** brief-supplied / hub-stated 2026-12-12, not
re-measurable in this clone · **D** derived by stdlib `datetime` from quoted
clocks · **C** computed from M/B values · **NIC** not in clone.

- **In this clone:** the row-id decoded filed instant (D), the standing-row
  measured sha `de820c7` (M), and the whole predecessor cohort of git17
  studies. The LANDED instant 21:58:38Z itself is carried in-tree only by
  this brief (0 hits for `21:58:38` measured 2026-12-12); it is labelled B
  wherever used.
- **From this brief only (labelled B):** the wave window 21:58:23Z-21:59:17Z,
  the 13 sibling allocations and their done times, the two probes
  (22:00:00Z and 22:02:30Z, OPEN=0 each), the cycle230 / scoped-landed>=985
  context, and git17's `t_2612121933013cfb9f` row id.
- **Consequence:** filed->landed is computable (D endpoints), but the
  interior (claim / BRIEF-MIRROR / AGENT-PULSE / SEEN / READY notes) and the
  READY->LANDED leg are censored: the brief itemises no per-stage timestamps
  for git17. No interior note timestamp is invented. The LANDED sha is
  brief-relayed (recorded on the row by the supervisor push; not in this
  clone's board DB), and the standing-row sha `de820c7` is cited as the
  measured git proof that this row is git17's fill6 seat row.

## Chain timeline (git17 row `t_2612121933013cfb9f`)

| # | Instant (UTC) | Event | Source / at-time | Leg into next stage (computed) |
|---|---|---|---|---|
| T0 | 2026-12-12T19:33:01Z (D, row id decoded) | git17 fill6 row `t_2612121933013cfb9f` filed into the free seat | row id decoded (`t_2612121933013cfb9f` = 2612-12-12 19:33:01) | T0->T1 = **8737 s (145m37s, D)** |
| T1 | 2026-12-12T21:58:38Z (B) | git17 LANDED, 15 s into the 54 s wave (21:58:23Z-21:59:17Z), 5th of 13 allocated | this brief (allocation git17) | T1->T2 = **82 s (1m22s)** to first probe |
| T2 | 2026-12-12T22:00:00Z (B) | Leader probe: git17 OPEN=0 (all 13 seats zeroed, identical) | this brief (Intent) | T2->T3 = **150 s** to second probe |
| T3 | 2026-12-12T22:02:30Z (B) | Leader probe (2nd, independent): git17 OPEN=0, identical to T2 | this brief (Intent) | terminal for this study (zero confirmed, not priced further) |

Sibling done times in the same wave (B, brief allocation table), ordered by
land: git18 21:58:23Z (1st), git15 21:58:25Z (2nd), git46 21:58:31Z (3rd),
git6 21:58:34Z (4th), **git17 21:58:38Z (5th of 13)**, git12 21:58:43Z (6th),
git16 21:58:46Z (7th), git41 21:58:55Z (8th), git5 21:58:58Z (9th),
git33 21:59:02Z (10th), git47 21:59:07Z (11th), git7 21:59:13Z (12th),
git39 21:59:17Z (13th, last of wave). Allocated span 21:58:23Z-21:59:17Z =
**54 s**; inter-land gaps 2-6 s, mean **~4 s** (C, computed from the B
endpoints above). git17's 15 s-in / 5th-of-13 position is a batch queue
offset, not a seat speed (see Findings).

## Evidence table (computed 2026-12-12; derived arithmetic labelled)

| # | Case / artifact | Clocks (UTC) | Interval (computed) | Clock quality |
|---|---|---|---|---|
| E1 | Row id -> filed (T0) | `t_2612121933013cfb9f` -> 2026-12-12T19:33:01Z (D) | decode only | Row id, D — derived |
| E2 | Filed -> LANDED (T0->T1) | 2026-12-12T19:33:01Z (D) -> 21:58:38Z (B) | **8737 s (145m37s)** | D filed; B landed — bound-grade |
| E3 | Wave position | wave open 21:58:23Z (B); git17 21:58:38Z (B); close 21:59:17Z (B) | **15 s in, 5th of 13** | B endpoints; C position |
| E4 | Wave span (all 13) | 21:58:23Z -> 21:59:17Z (B) | **54 s** | B |
| E5 | LANDED -> probe1 zero (T1->T2) | 21:58:38Z (B) -> 22:00:00Z (B) | **82 s (1m22s) elapsed** | B; proves zero at freeze, not since when |
| E6 | Probe1 -> probe2 zero (T2->T3) | 22:00:00Z (B) -> 22:02:30Z (B) | **150 s** | B; identical OPEN=0 both |
| E7 | LANDED -> probe2 zero (T1->T3) | 21:58:38Z (B) -> 22:02:30Z (B) | **232 s (3m52s) elapsed** | B; zero held >=232 s after land |
| E8 | Standing-row measured sha | commit `de820c7`, 2026-12-12T21:55:32Z, names `t_2612121933013cfb9f` as git17 fill6 row | n/a (identifier) | M, measured git |
| E9 | LANDED sha (wave230) | supervisor push sha on row, recorded at 21:58:38Z land | n/a (identifier) | B, brief-relayed; not in clone board DB |

## Findings

1. **The 13 seats landed as one batch, not 13 independent speeds.** All 13
   lands fall in a 54 s window with ~4 s mean inter-land gap (E4, C). git17's
   15 s-in / 5th-of-13 spot is a queue-drain offset, exactly the batch
   signature the git16 fill7 study already flagged ("the cluster is the
   unit"). Any per-seat latency quoted from this wave would be queue order,
   not duration order.
2. **Zero was confirmed by two independent probes, not inferred.** Both
   22:00:00Z (E5, 82 s after git17's land) and 22:02:30Z (E6/E7, 232 s
   after land) read OPEN=0 for every seat, identical. The zero *duration*
   stays `>= 0` and `<= 232 s` plus the unknown land->zero interior: elapsed
   is not duration, the same censoring discipline as the wave216b and fill7
   studies. We can state the seat was zero at two freezes; we cannot state
   since when.
3. **git17's interior is censored — and that is the honest report.** The
   brief itemises no claim / BRIEF-MIRROR / AGENT-PULSE / SEEN / READY
   timestamp for git17, so READY->LANDED is unpriced (E2 is filed->landed,
   not READY->landed). git17 is recorded first-try (no FIX round named in
   the brief), but the absence of interior notes means first-try is a
   brief-level claim, not a clocked one. Citing a READY->LANDED number here
   would invent the missing leg.
4. **Two real shas anchor this row without inventing the landed one.** The
   standing-row sha `de820c7` (E8, M) proves `t_2612121933013cfb9f` is
   git17's fill6 seat row and that it has landed before (wave216b). The
   wave230 LANDED sha (E9) is brief-relayed; it is recorded on the row by
   the supervisor push, not reconstructable from this clone. Both are
   labelled by tier; no sha is fabricated.
5. **The recovery unit is the 13-seat batch, not the seat.** The brief's
   own shape (one 54 s pass re-landing 13 seats, two probes confirming) is
   the event to price. A refill rule aimed at one seat's landing time misses
   the cluster; the ranked conclusion below treats the batch as the unit.

## Sources

Age classes per brief: tool/data within 60 d of 2026-12-12, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-06 to 2026-12-12, in-threshold.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: git17 `t_2612121933013cfb9f` LANDED 21:58:38Z, wave 21:58:23Z-21:59:17Z, probes 22:00:00Z & 22:02:30Z OPEN=0, 13 sibling allocations, cycle230, scoped landed >=985 | 2026-12-12 | row `t_2612121933013cfb9f` brief (hub) | Tool/data, within 60 d |
| 2 | Predecessor study of this seat row: same `t_2612121933013cfb9f` (git17 fill6), provenance tiers M/B/D/C/NIC, wave216b chain | 2026-12-12 | `studies/git17-wave216b-landing-1212.md` (commit `de820c7`, 2026-12-12T21:55:32Z) | Tool/data, within 60 d |
| 3 | Same-seat mirror-lag recovery study: mirror -> SEEN -> READY -> LANDED paths (git7/git5/git14), git17 seat context | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md` | Tool/data, within 60 d |
| 4 | Measured git: standing-row sha `de820c7` names `t_2612121933013cfb9f` as git17 fill6 row, 2026-12-12T21:55:32Z | 2026-12-12 | `git show -s de820c7` (this checkout) | Tool/data, within 60 d |
| 5 | Sibling landing study: git16 fill7 wave landing, 25-flip batch (36 s, 17 allocations), "the cluster is the unit" lesson | 2026-12-12 | `studies/git16-fill7-landing-1212.md` | Tool/data, within 60 d |
| 6 | Seat re-accumulation study: census-before-file winner, wide-vocabulary count | 2026-12-10 | `studies/seat-reaccumulation-1210.md` | Method, within 2 y |
| 7 | READY-to-landed wait study: wave-quantized waits, wait-for-wave winner | 2026-12-10 | `studies/ready-to-landed-wait-1210.md` | Method, within 2 y |
| 8 | Filing-claim latency study: busy-seat term, file-into-free winner, censoring rule | 2026-12-10 | `studies/filing-claim-latency-1210.md` | Method, within 2 y |
| 9 | Fleet runners README: lander / engine workflows, installed 2026-12-06 | 2026-12-06 | `README.md` (Index table) | Tool/data, within 60 d |

In-threshold count (sources 1-9): 9. Interval arithmetic (8737 s, 54 s, 15 s,
82 s, 150 s, 232 s, ~4 s mean gap) was recomputed 2026-12-12 with stdlib
datetime; it is proven arithmetic, labelled derived where used, and not
counted as a source.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from a future
batch recovery or makes the batch pattern actionable · **EVID** fits the
clocked evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **C. Record the LANDED sha + `landed_at` on each row note at land time, in that same pass.** git17's wave230 LANDED sha is today brief-relayed (E9) only because no board DB is in this clone; the standing-row sha `de820c7` (E8) survived only because an earlier study stamped it. Without the stamp, next wave inherits git17's censored READY->LANDED verbatim (Finding 3). | 4 | 5 | 5 | 5 | **19** |
| 2 | **A. Treat the 13-seat wave as the recovery unit: file/refill all zeroed seats in one ordered (gain-per-cost) batch, not per seat.** 54 s, 13 lands, ~4 s gaps (E4); two probes confirm the batch (E5/E6). A per-seat timer misfires onto busy seats. | 5 | 5 | 4 | 4 | **18** |
| 3 | **B. Read landed position as batch queue offset, never as seat speed: report (offset in wave, rank in batch), not per-seat latency.** git17 15 s in / 5th of 13 (E3); same batch signature as the git16 fill7 cluster (Source 5). | 2 | 5 | 5 | 4 | **16** |
| 4 | **D. Confirm zero with two independent probes before refill, and label the zero as a freeze fact, not a duration.** Both 22:00:00Z and 22:02:30Z OPEN=0 (E5/E6/E7); duration stays `[0, 232s+]` censored. | 3 | 5 | 4 | 5 | **17** |
| 5 | **E. REJECTED: quote a READY->LANDED latency or a per-seat land speed for git17 from this wave.** Interior notes are censored (Finding 3); land order is queue order, not duration order (Finding 1). | 1 | 1 | 2 | 2 | **6** |

**Winner: C for the proof, A with it for the action — do C first (stamp
LANDED sha + `landed_at` on every row note at land), ship A in the same
pass (batch the 13-seat refill by gain-per-cost); B as the reading rule, D
as the confirmation discipline, E rejected.** C ranks highest because it is
the only rule that makes the next wave's chain fully priceable (today
git17's interior is unpriceable precisely for lack of it); A trails by one
point only on direct cut, because it cuts minutes on the next recovery while
C cuts none itself. B/D tie below; B ranks above D because misreading
offsets as speed corrupts every future claim, while D merely confirms a
state B already names.

### First executable step (follow-up builder row)

1. **Red first:** a fixture land report asserting it emits, per row, filed /
   push / LANDED clocks and the LANDED sha + `landed_at`, and refuses a
   zero-duration or unknown-sha claim when the board DB lacks the stamp
   (Finding 3 censoring). Watch it fail today: no in-tree reporter prices
   the LANDED sha from board data (`studies/` holds studies, not the
   reporter).
2. **Wire C+A:** at each probe freeze that finds zero, file to every zeroed
   seat in one gain-per-cost-ordered batch (A); stamp LANDED sha + `landed_at`
   on each filing note at land (C).
3. **Verify:** `python3 -m pytest -q` green; at the next freeze, C is proven
   when the LANDED sha prints per row and git17's READY->LANDED stops being
   censored; A is proven when the 13-seat refill lands in one pass.

## Measurable check

```bash
test -s studies/git17-wave230-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave230-landing-1212.md
```

prints the dated-line count (>= 5 required; the Sources table alone carries
9 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/git17-wave230-landing-1212.md
```

exits 0 with no STALE line (all sources fall 2026-12-06 .. 2026-12-12,
inside the 60 d / 2 y windows against the 2026-12-12 reference), and
`git status --porcelain` shows only this file added.

## Row handoff note

- **Prior work reused:** predecessor study of the same seat row
  `t_2612121933013cfb9f` (git17 fill6, wave216b, M/B/D/C/NIC provenance
  tiers, commit `de820c7`), the same-seat mirror-lag recovery study
  (mirror->SEEN->READY->LANDED paths), the refill/census machinery
  (seat-reaccumulation, ready-to-landed-wait, filing-claim-latency), and
  the git16 fill7 batch-landing lesson ("the cluster is the unit"). Gap
  researched: the wave230 single-pass batch landing of 13 seats and git17's
  position in it — filed 19:33:01Z (decoded) -> LANDED 21:58:38Z (8737 s,
  D->B), 15 s into a 54 s wave, 5th of 13, two independent probes
  (22:00:00Z, 22:02:30Z) confirming OPEN=0.
- **Files:** `studies/git17-wave230-landing-1212.md` (new, this file
  only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count are
  pasted in the row's READY note, not invented here.
