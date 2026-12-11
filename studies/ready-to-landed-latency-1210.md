# READY-to-LANDED latency: distribution from the 2026-12-10 landing wave — dated evidence and ranked leader wait rules

Slug: `ready-to-landed-latency-1210` · Date: 2026-12-10 · Seat: git50 · Row: t_261210235736fb4ced

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/ready-to-landed-latency-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** For the 2026-12-10 23:49 wave (21 landed, READYs posted 23:04-23:34Z), what
  is the READY-to-LANDED wait distribution, how does a days-old READY backlog behave,
  and what ranked wait rules should a leader apply so a normal batch wait is not
  misread as a stall (or a stale READY landed blind)? Scope is this one leg only —
  not claim latency, not FIX round-trip, not lander queue ordering theory.
- **BEST:** Measure the leg from note timestamps that already exist, and until per-row
  pairs are published, state only the bounds the wave endpoints prove. The smallest
  complete move is the measurement readout (one join over row notes), then wait rules
  keyed to the existing 30-minute READY-wait threshold. No new cap or limit is added
  (nothing the brief did not ask for).
- **DATA:** Wave endpoints and the post-wave recount from the fill17 brief for row
  t_261210235736fb4ced (2026-12-10); predecessor studies read this run
  (dispatch-to-landed proxy, lander queue, FIX round-trip); the READY-wait code in
  `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429`. No per-row
  READY/LANDED note pairs for this wave exist in this clone (repo-wide search, this
  run: no hit for the wave's clock times) — so this study reports provable bounds,
  never a fabricated median.
- **PLAN:** (1) read the nearest predecessors and name the gap; (2) derive the wait
  bounds by interval arithmetic from the two published windows, reproduced by the
  executed snippet in Findings; (3) split the question by READY age (same-evening
  wave vs days-old backlog vs post-wave leftovers); (4) rank leader wait rules scored
  on error cost (false escalation vs missed stall) and measurability; (5) run the
  brief CHECK and the freshness tool, then the full suite via the checker.
- **DONE-10/10:** this file exists on the branch with an evidence table (row ids +
  timestamps or artifact + at-time), >=5 dated sources inside the threshold classes,
  and a ranked recipe whose first item is do-first; `grep -cE` dated-line count
  passes the brief CHECK; freshness tool exits 0 with no STALE line on this file;
  `git status` shows only this one studies file added by this row; full suite green
  as reported by the checker sub-agent.

## Question

What is the distribution of `W = t(LANDED note) - t(READY note)` across the
2026-12-10 23:49 landing wave, what happens to READY rows that are days old when a
wave runs, and how long should a leader wait before treating a READY row's silence
as a stall instead of a normal wait for the next landing wave?

Definitions used throughout (each term is a note timestamp on the hub board):

- **READY time** = the timestamp of the last decisive READY note on the row: a READY
  line with no later FIX superseding it (the strict standing-READY rule is the
  sibling git3 study's question; this study takes the resulting timestamp as given).
- **LANDED time** = the timestamp of the row's LANDED note.
- **W** = LANDED time minus READY time, per row, in seconds or minutes.
- **Wave** = a burst of LANDED notes over a short clock window (here: 151 s), as
  opposed to a trickle of single landings spread over hours.

## Prior work read first (what the fleet already holds; read in this clone this run)

1. `tests/test_dispatch_order_effects_1210.py:148-195` (read 2026-12-10). The fleet's
   only landed-latency measure is a **proxy**: dispatch-to-landed-commit latency =
   landed commit timestamp minus the timestamp encoded in the row id (validation:
   0 negative latencies in 365 rows, minimum +1.9 min). By dispatch day the median
   was 13.9 min on 2026-12-06 (n=108), 798.9 min on 2026-12-08 (n=90), 219.2 min on
   2026-12-09 (n=95) and 103.7 min on 2026-12-10 (n=69); overall n=365, median
   160.7 min, mean 290.9 min. Within-wave seat effect vanishes (r = -0.034, n=232).
   The study states its own limits: the proxy **precedes** the READY board note, so
   it measures dispatch-to-first-finish, not READY-to-LANDED; and only landed rows
   appear (survivorship). **Gap this study fills:** the READY-to-LANDED leg itself,
   measured from true note times for one named wave.
2. `studies/git8-lander-queue-fairness-1210.md:21-27,177-214` (2026-12-10). The lander
   queue is positional FIFO with **no record carrying a timestamp**, so READY age in
   the queue record is file position only; a re-created row loses its age. The study
   already proposes making age explicit. **Gap:** it argues the ordering in theory;
   this study tests what the observed 2026-12-10 wave implies about wait itself —
   and finds the aggregate endpoints cannot test FIFO order without per-row pairs.
3. `studies/git18-fix-round-trip-time-1210.md:36,60-68` (2026-12-10). The adjacent
   leg (FIX-to-READY) states that `superleader/fleet_waiting.py` measures the
   READY-wait — our leg — and that a later FIX *removes* that wait, so the send-back
   half was unmeasured; its round-trip numbers are a labelled synthetic model, not
   fleet data, and are not used here as measurements. **Gap:** READY-to-LANDED is
   exactly the leg existing lead tools do see, but no study had published its
   distribution from real wave timestamps.
4. Code read this run: `superleader/fleet_waiting.py:78-84` (a row waits when its
   newest note is READY and that note is strictly more than `min_minutes` old;
   default 30) and `superleader/status.py:429` (`ready_wait_min=30`). A READY note
   therefore becomes a lead-visible wait at 30 minutes of age, by construction.

## Method and limits (stated before any number)

- The brief for this row (fill17, cycle47, 2026-12-10) publishes **aggregate
  windows**, not per-row note pairs: 21 rows landed between 2026-12-10T23:49:23Z and
  2026-12-10T23:51:54Z, and that wave's READY notes were posted between
  2026-12-10T23:04Z and 2026-12-10T23:34Z. Row ids for the 21 are not enumerated in
  the brief, and no per-row pairs exist in this clone.
- READY clock times are given to **minute precision**: a READY shown as 23:34 may
  truly fall anywhere in [23:34:00, 23:34:59]. All bounds below use the widest
  conservative interval consistent with the published windows.
- Therefore this study can prove a **range** for every row's W, the burst's own
  duration and throughput, and threshold-crossing times — but it cannot prove a
  median, mean, percentile, or FIFO ordering for the wave. Any midpoint of the
  extremes presented as a median would be invented; none is presented.
- The sibling git2 allocation in the same 2026-12-10 brief lists earlier trickle
  waves at 13:54Z, 15:01Z, 15:36Z, 22:43Z and 23:27-23:34Z. The last of these
  overlaps this wave's READY window, which is a further reason not to merge waves
  or assign individual rows from aggregates alone.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | What it proves |
|---|---|---|---|---|
| E1 | Landing wave: 21 rows landed | fill17 brief, row t_261210235736fb4ced (this row) | 2026-12-10T23:49:23Z to 2026-12-10T23:51:54Z | LANDED window; burst duration 151 s |
| E2 | That wave's READY notes | same brief/row | 2026-12-10T23:04Z to 2026-12-10T23:34Z (minute precision) | READY window; 30-min arrival spread |
| E3 | Post-wave standing READY recount: 4 rows | same brief/row | 2026-12-10T23:52:45Z | Leftovers 51 s after the last landing; ids/ages not published |
| E4 | Earlier trickle waves same day | fill17 brief, git2 allocation | 2026-12-10 13:54Z, 15:01Z, 15:36Z, 22:43Z, 23:27-23:34Z | Waves are the norm; landing is bursty, not continuous |
| E5 | Dispatch-to-landed-commit proxy medians by day (13.9 / 798.9 / 219.2 / 103.7 min) | `tests/test_dispatch_order_effects_1210.py:183-195`, computed 2026-12-10 | dispatch days 2026-12-06 to 2026-12-10 | Total-leg latency is wave/day-dominated; proxy is **not** this leg |
| E6 | READY-wait threshold: newest note READY and age > 30 min | `superleader/fleet_waiting.py:78-84`; `ready_wait_min=30` at `superleader/status.py:429` | code read 2026-12-10, HEAD 2804a73 | A READY becomes lead-visible waiting at exactly 30 min of age |
| E7 | Lander queue carries no timestamp; age is position only | `studies/git8-lander-queue-fairness-1210.md:23-26` | study date 2026-12-10 | FIFO-vs-batch order cannot be read back from the queue record |
| E8 | This row's own filing time (row-id encoded, proxy) | t_261210235736fb4ced = 2026-12-10T23:57:36Z by the encoding validated in E5 | 2026-12-10 | Filing-to-study gap is minutes; this study is same-night, not retrospective |

## Findings

**F1 — Every row in the wave waited between 14.4 and 47.9 minutes (provable bounds);
the shape inside that range is not published.** Interval arithmetic on E1/E2,
reproduced this run:

```
ready window   2026-12-10 23:04:00 .. 2026-12-10 23:34:59  (minute precision widened)
landed window  2026-12-10 23:49:23 .. 2026-12-10 23:51:54
min W = 23:49:23 - 23:34:59 =   864 s  (14.4 min)
max W = 23:51:54 - 23:04:00 =  2874 s  (47.9 min)
burst duration = 151 s for 21 lands = 8.34 lands/min
mean inter-land gap = 151/20 = 7.55 s (only if first/last lands sit at the window ends)
```

So the distribution's support is [864 s, 2874 s] with n=21, and that is all the
aggregates honestly give. The useful structural fact is the **compression ratio**:
READY arrivals spread over a 30-minute window (E2), then all 21 waits end inside a
151-second burst (E1). Per-row service cannot explain a 30-minute arrival spread
collapsing into 151 seconds; the waits were ended by a **wave event** (the lander
run), not by 21 independent per-row completions. W in a wave is therefore mostly
**wait-for-the-next-wave**, and its distribution over a wave is set by where each
READY fell inside the inter-wave interval — the headline this study adds.

**F2 — The 30-minute READY-wait threshold (E6) was crossed by part of the wave
before landing, and by the rest only after.** The earliest READY (2026-12-10T23:04Z)
crossed 30 minutes of age at 2026-12-10T23:34Z — 15 min 23 s before the burst opened.
The latest READY (23:34Z) would cross at 2026-12-11T00:04Z, after it had already
landed. Only READYs posted before 2026-12-10T23:19:23Z were over-threshold at burst
start; how many of the 21 that is cannot be derived from E1/E2. Consequence: in a
batching regime, crossing the 30-minute line is a **check trigger**, not evidence
that the lander failed — a healthy wave routinely lands rows both sides of it.

**F3 — This leg is a minority share of total dispatch-to-landed time.** Even the
wave's maximum possible W (47.9 min) is under half the 2026-12-10 dispatch-proxy
day median of 103.7 min (E5; ratio 0.46, computed this run), and far under the
2026-12-08 proxy median of 798.9 min. The proxy precedes the READY note (E5), so
total time = build/note time + W, and W is the smaller term on the wave's own day.
A leader watching only READY age is watching the short leg; a row that is slow
overall usually became slow **before** its READY, not after it.

**F4 — Days-old READY behaviour: absent from the landed wave, present only as
unclassified leftovers.** By E2, none of the 21 landed rows was days old — every
READY was posted the same evening (2026-12-10, in a 30-minute window). The only
backlog after the wave is E3: 4 standing READY rows recounted at
2026-12-10T23:52:45Z, 51 s after the last landing, with ids and ages unpublished in
the brief. Two honest statements follow. (a) A days-old READY cannot be studied from
this wave; the fleet's day-dominated proxy medians (E5: 13.9 min on 2026-12-06 vs
798.9 min on 2026-12-08) show that *some* days' rows sat for many hours overall, but
that is a total-leg figure and must not be relabelled as READY age. (b) What a
leader can do with a days-old READY is still decidable: age raises the chance that
a later FIX superseded the READY (the strict-rule question), so the older the
READY, the more the check before landing matters and the less the mere READY line
proves. Age is a reason to re-verify proof, never a reason to land faster.

**F5 — FIFO order is untestable from aggregates — and that is a measurement gap,
not a finding.** E7 says the queue record carries no timestamp. With only E1/E2
windows, no reader can tell whether the 21 landed in READY order, reverse order, or
batch order. The compression in F1 is consistent with a single lander pass over a
snapshot (one pass, queue order), but "consistent with" is not a measurement. The
fix already named by the predecessor — record the READY timestamp with the queue
entry — is also exactly what F1's per-row distribution needs.

## Ranked leader wait rules (first = do first)

Scored on: error cost (a false escalation wastes a seat re-push; a missed stall
wastes a wave), then measurability from records that already exist.

1. **Publish W per wave from note pairs — median, p90, min, max, n, and the two
   window endpoints — before judging any single wait.** READY and LANDED notes each
   carry a board timestamp (E6's code already reads note times to compute age), so
   this is a join, not new instrumentation. It converts every future argument like
   this study's F1 from bounds into a distribution. Check: a wave readout exists
   whose n equals the wave's LANDED count (21 for E1) and whose min/max lie inside
   the provable [864 s, 2874 s]-style bounds for that wave's windows.
2. **Treat 30 minutes of READY age as "look", not "alarm".** At 30 min (E6) the row
   enters the lead-visible wait list; in the observed wave the burst legitimately
   landed rows aged 15-48 min (F1/F2). Escalation (re-push, seat ping) before the
   next expected wave buys nothing and can duplicate work; look = confirm the
   strict READY proof still stands (no later FIX), then wait for the wave.
3. **Expect waits to end in bursts; schedule attention around waves, not per
   READY.** READY arrivals spread over 30 min cleared in 151 s (F1: 8.34 lands/min).
   The leader's recount belongs minutes after a wave (the E3 recount at +51 s is
   the right shape), not at each READY note. Silence between waves is the normal
   state of a batching lander, however many READYs accumulate.
4. **After every wave, name the leftovers with ages.** E3 left 4 standing READY
   rows 51 s after the burst; a leftover's next outcome (landed next wave, FIXed,
   or stale-proven) is decided by the rule used on it. One line per leftover —
   row id, READY time, strict-proof status — turns "4 standing" into a queue a
   leader can triage instead of a count that silently ages.
5. **For a days-old READY, re-verify proof before landing; never speed-land it.**
   F4: age cannot shorten W safely, because what an old READY risks is supersession
   by a later FIX. The older the READY (hours, then days), the more the pre-land
   re-check earns its cost relative to the seconds a wave takes per row (F1).
6. **Record the READY timestamp in the queue record.** E7/F5: without it, neither
   W's distribution (rule 1, from the queue side) nor FIFO fairness can be read
   back. This is the predecessor's named fix, still open, and the cheapest record
   change in this study: one field, written at enqueue from the note time the
   board already carries.
7. **Never substitute the dispatch proxy for W.** E5's proxy ends at the seat's
   commit, before the READY note; F3 shows the legs differ by a factor of two or
   more on the same day. A "slow" dispatch median (e.g. 798.9 min on 2026-12-08)
   indicts build/note time until a W readout says otherwise.

## What would refute this study

- Per-row note pairs for E1 showing a W outside [864 s, 2874 s] would refute the
  brief's windows themselves (F1) — publishable as a correction with the row ids.
- A W readout (rule 1) whose shape is flat across the inter-wave interval, rather
  than ending in one burst, would refute the wait-for-wave reading (F1/F3) and
  restore per-row service as the explanation.
- Evidence that any of the 21 READYs predates 2026-12-10T23:04Z would move that row
  into F4's days-old class and change the backlog conclusion for this wave.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | fill17 brief (wave endpoints E1/E2, recount E3, earlier waves E4), row t_261210235736fb4ced | 2026-12-10 | data, 0d | the wave's windows: 21 lands, READY spread, 4 leftovers |
| S2 | `tests/test_dispatch_order_effects_1210.py:148-195` dispatch-to-landed proxy study, computed from git log | 2026-12-10 | data/tool, 0d | total-leg medians by day; proxy limits; row-id time encoding |
| S3 | `studies/git8-lander-queue-fairness-1210.md` | 2026-12-10 | tool, 0d | queue record has no timestamp; age-explicit fix named |
| S4 | `studies/git18-fix-round-trip-time-1210.md` | 2026-12-10 | tool, 0d | adjacent leg; READY-wait code sees this leg, FIX removes it |
| S5 | `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429` (HEAD 2804a73) | 2026-12-10 | tool, 0d | 30-minute READY-wait threshold and its exact semantics |
| S6 | `studies/git31-queue-claim-latency-1210.md` via `studies/git18-fix-round-trip-time-1210.md:30` | 2026-12-10 | tool, 0d | claim-side boundary: filed-to-claimed is a different leg, not reused here |

Recent sources inside thresholds: S1-S6 = 6 dated sources, all 2026-12-10 fleet
data/tool records (0 days). Proven math is flagged below and not counted in that
number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Interval bounding from endpoints (elementary order arithmetic, any age): if each
  READY time lies in a published window and each LANDED time in another, every
  difference lies between (earliest LANDED − latest READY) and (latest LANDED −
  earliest READY). Used for F1's [864 s, 2874 s] support; no distributional shape
  is claimed from it.
- Queueing identity `L = λW` (1961): mean items in system equals arrival rate times
  mean time in system. Used only qualitatively in F1/F4: a 30-minute arrival spread
  with a 151-second drain means the mean wait is set by the inter-wave interval,
  not by per-row service time.
