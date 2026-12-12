# Own READY-wait update: landed 2026-12-11T05:18:51Z, seat zero at the 2026-12-12T00:47Z census — timeline update and ranked wait rules

Slug: `own-ready-wait-update-1210` · Date: 2026-12-12 · Seat: git18 · Row: t_261212004844302b49

FILES: studies/own-ready-wait-update-1210.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Update my own READY-wait study after landing: my READY-wait
  row landed 2026-12-11T05:18:51Z and my seat shows zero open goals at
  the 2026-12-12T00:47Z census. Give the seat timeline update (READY ->
  FIX -> landed commit -> LANDED note -> zero at census) and ranked
  READY-wait rules that survive the landing. Scope is the wait leg and
  its endpoint only: not zero-seat recovery in general (sibling git12
  allocation), not claim-expiry mechanics (sibling git2), not FIX
  grounds (the FIX round-trip study).
- **BEST:** Reuse the predecessor's exact/bound split and git-clock
  recomputation; add only the two new endpoints this row's brief
  supplies (LANDED 2026-12-11T05:18:51Z already published in-tree, and
  the 2026-12-12T00:47Z census) and state what they do and do not
  change. The first ranked rule stays "measure from the last decisive
  READY": landing closes a span, it does not convert a FIX-crossing
  span into a pure wait. No new cap or limit is added.
- **DATA:** This row's fill19 brief (2026-12-12: landed
  2026-12-11T05:18:51Z; seat zero at the 2026-12-12T00:47Z census; 19
  seats at zero in that census); the in-tree predecessor carrier
  `tests/test_own_ready_to_land_wait_1210.py` (2026-12-11: anchor pair,
  drain-20 peers, git-clock lags, freeze 2026-12-11T05:20:11Z);
  predecessors `studies/ready-to-landed-wait-1210.md` (2026-12-11) and
  `studies/ready-to-landed-latency-1210.md` (2026-12-10); code
  `superleader/fleet_waiting.py` waiting() read this run. Board notes
  are not in this clone; the census is a brief-supplied endpoint, not
  a per-row history read here.
- **PLAN:** (1) recompute every interval by script from the published
  timestamps; (2) lay the seat timeline READY -> FIX -> commit ->
  LANDED -> census with each leg labelled exact, bound, or endpoint
  only; (3) check which predecessor conclusions the landing changes
  (none about classification, one about the seat-release clock);
  (4) rank wait rules, first = do first; (5) run the brief CHECK, the
  freshness tool, and the full suite via the checker.
- **DONE-10/10:** this file exists; evidence table with row ids +
  timestamps; >=5 dated sources in `## Sources`; ranked conclusion
  with first action named; `grep -cE` dated-line count >= 5;
  freshness tool exits 0; `git status` shows only this one studies
  file added (harness `opencode.json` reverted, not committed);
  full suite green as reported by the checker.

## Question

My predecessor study asked whether the brief-framed 2h08m READY span
(READY 2026-12-11T03:10:21Z -> LANDED 2026-12-11T05:18:51Z) is a pure
lander wait, and answered no: the span crosses a round-1 FIX, so its
decisive wait is unmeasured and bounded above by 7710 s. This update
asks what is new after that landing: where does the seat timeline go
next, what does "zero open at 2026-12-12T00:47Z" measure, and which
wait rules should a leader apply now that the row is landed and the
seat is empty? Freeze times: predecessor hub freeze
2026-12-11T05:20:11Z; census freeze 2026-12-12T00:47Z (this row's
brief). No number below is extended past its freeze.

## Prior work read (cited, not duplicated)

1. **Own READY-to-LANDED wait, predecessor** (git18, same seat):
   `tests/test_own_ready_to_land_wait_1210.py` (2026-12-11) — anchor
   pair, drain-20 exact peers (git11 1029 s, git26 854 s), bounds,
   git-clock lags [202 s, 473 s] median 263 s (n=11), and the
   FIX-crossing correction. This update reuses every one of those
   numbers; it derives none of them again.
2. **READY-to-LANDED wait, seat side** (git48):
   `studies/ready-to-landed-wait-1210.md` (2026-12-11) — wave
   quantization, seat freed at READY, read-only recheck past 30 min.
3. **READY-to-LANDED latency, leader side** (git50):
   `studies/ready-to-landed-latency-1210.md` (2026-12-10) — wave
   bounds [864 s, 2874 s] for the 2026-12-10T23:49Z wave; 30 min =
   "look", not alarm.
4. **FIX round-trip, adjacent leg** (git18):
   `studies/git18-fix-round-trip-time-1210.md` (2026-12-10) — a later
   FIX removes the READY wait (`fleet_waiting.py`); its round-trip
   figures are a labelled synthetic model, not fleet data, and are
   not used here as measurements.
5. **Wait semantics in code** (read this run):
   `superleader/fleet_waiting.py` `waiting(rows, now, min_minutes=30)`
   — a row waits while its newest note is READY, strictly older than
   30 min; a later non-READY note (e.g. a FIX) removes the wait.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | What it proves |
|---|---|---|---|---|
| E1 | First READY, sha `371bf7a96b58` | git18 anchor `t_261211022202ae12b8` | 2026-12-11T03:10:21Z | Span opens; round-1 commit later drew a FIX (E2) |
| E2 | Round-1 FIX on this row; landed commit is the round-2 delivery | `tests/test_claim_flip_speed_1210.py` header via predecessor | 2026-12-11 (study date) | The 7710 s span crosses a FIX; decisive wait unmeasured, bounded above by 7710 s |
| E3 | Landed commit `fbf731b4308d` (git clock) | `git log -1 fbf731b4308d`: 2026-12-11T00:13:11-05:00 | 2026-12-11T05:13:11Z | READY-to-commit leg ends; commit-to-note lag starts |
| E4 | LANDED note, evidence `fbf731b4308d` | anchor `t_261211022202ae12b8` | 2026-12-11T05:18:51Z | Span closes; lag E3->E4 = 340 s, inside the drain range [202 s, 473 s] |
| E5 | Span split (recomputed this run, stdlib datetime) | E1->E4 = 7710 s; E1->E3 = 7370 s; E3->E4 = 340 s | 2026-12-11 | 7370 + 340 = 7710; pre-commit leg is 95.6% of the span (predecessor) |
| E6 | Exact decisive peers in the same drain (05:18:17Z-05:19:31Z, 20 lands) | git11 READY 2026-12-11T05:01:14Z -> 1029 s; git26 READY 2026-12-11T05:05:15Z -> 854 s | 2026-12-11 | Peer median 941.5 s; anchor span / peer median = 8.19x — but the anchor is a FIX-crossing span, not a peer wait |
| E7 | Seat zero open goals at census (19 seats at zero in the same census) | this row's fill19 brief, git18 allocation | 2026-12-12T00:47Z | E4->E7 = 70089 s (19h28m9s), recomputed this run; endpoints only — no refill time is published in this clone |
| E8 | READY-wait threshold: newest note READY and age > 30 min | `superleader/fleet_waiting.py` `waiting()` | code read 2026-12-12 | A READY becomes lead-visible waiting at 30 min; a later FIX removes it |

## Seat timeline (git18 anchor row, updated)

| Leg | From -> To | Duration | Kind |
|---|---|---|---|
| First READY -> landed commit | 2026-12-11T03:10:21Z -> 2026-12-11T05:13:11Z | 7370 s | Exact endpoints; crosses the E2 FIX, so not a pure wait |
| Landed commit -> LANDED note | 2026-12-11T05:13:11Z -> 2026-12-11T05:18:51Z | 340 s | Exact; inside drain lags [202 s, 473 s], median 263 s |
| First-READY span (E1->E4) | 2026-12-11T03:10:21Z -> 2026-12-11T05:18:51Z | 7710 s | Span; decisive wait bounded above by this, unmeasured |
| Decisive READY -> LANDED | round-2 READY time not in this clone -> 2026-12-11T05:18:51Z | <= 7710 s | Bound only; no point value claimed |
| LANDED -> census (seat zero) | 2026-12-11T05:18:51Z -> 2026-12-12T00:47Z | 70089 s (19h28m9s) | Endpoint-to-endpoint gap; measures census spacing, not a wait |

## Findings

1. **Landing changes the endpoint, not the classification.** E4 closes
   the span at 7710 s, but E2 still sits inside it: the round-1 sha
   named by the first READY drew a FIX and the landed commit is the
   round-2 delivery. The predecessor's correction stands unchanged —
   decisive wait unmeasured, bounded above by 7710 s, peers at
   1029 s / 854 s (E6). Any post-landing summary that quotes
   "7710 s READY wait" without the FIX-crossing label reintroduces
   the exact misreading the predecessor removed.
2. **The seat-release clock is the LANDED note, not the census.**
   After E4 the anchor row is done; the seat is zero-open from that
   moment by construction. E7 (2026-12-12T00:47Z) is the first
   recount in the brief that *shows* the seat at zero, 70089 s later.
   That 19h28m9s gap is the distance between two observation
   endpoints, not time the seat spent waiting to be refilled — no
   refill event is published in this clone (honest negative), so
   nothing here claims the seat sat idle for the whole gap, only
   that it was still zero at the census freeze.
3. **The lag leg stayed ordinary.** 340 s (E3->E4) sits inside the
   drain's [202 s, 473 s] range with median 263 s (n=11, predecessor).
   Nothing about the landing leg was anomalous; the long part of the
   span is entirely pre-commit (7370 s, E5) and entirely explained by
   the FIX round, not by lander or note delay.
4. **Zero-at-census is a refill trigger, not a wait verdict.** E7
   counts the seat among 19 at zero open. That fact belongs to the
   refill ledger (sibling git12 zero-seat study owns the mechanism);
   for wait rules it adds one check: a seat can be zero-open because
   its last row landed (E4) — distinguished from a seat whose rows
   expired unlanded only by reading the LANDED note, not by the
   zero count. Counting zeros without the landing/ expiry split
   misroutes the refill.

## Ranked READY-wait rules (first = do first)

Criteria (1-5, 5 best): **C1** correctness (5 = cannot misrank a
row), **C2** cost (5 = free, reads existing notes/git), **C3**
evidence fit (5 = directly observed at or before the
2026-12-12T00:47Z census), **C4** checkability (5 = verifiable from
board notes or git log).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Measure from the last decisive READY, before and after landing.** Publish span-from-first-READY and wait-from-decisive-READY separately; SEEN/FIX times only bound the wait. Landing closes the span (E4) but never converts a FIX-crossing span into a pure wait (E2, E6). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Release and refill the seat at the LANDED note; treat the census as an audit, not the trigger.** The seat was zero-open from 2026-12-11T05:18:51Z (E4); the 2026-12-12T00:47Z census (E7) only confirmed it 70089 s later. A refill keyed to the census inherits the census interval as pure delay. | 4 | 5 | 4 | 5 | 18 |
| 3 | **A span crossing a whole wave is a FIX-hold until proven otherwise.** If a READY span passes >=1 full landing cluster without landing, read for an intervening FIX first (E8: a FIX removes the wait) before blaming the lander. | 5 | 4 | 5 | 5 | 19 |
| 4 | **Split the two clocks before ranking.** Report READY->commit and commit->LANDED-note separately (anchor 7370 s + 340 s; drain lags [202 s, 473 s], median 263 s). | 4 | 5 | 5 | 5 | 19 |
| 5 | **30 min of READY age is "look", not alarm; after landing it is nothing.** E8's threshold is a lead-visible-wait trigger while the row stands; once LANDED, age stops accumulating and the seat question (rule 2) replaces the wait question. | 4 | 5 | 4 | 4 | 17 |
| 6 | **Never rank a bound or an endpoint gap as a wait.** Decisive wait here is <= 7710 s (bound, E2) and LANDED->census is 70089 s (endpoint gap, E7); neither is a measured wait, and a readout must print `n_exact` beside every median. | 5 | 5 | 4 | 3 | 17 |

**Winner: rule 1 first, then rule 2 as the post-landing action.**
Rule 1 keeps every pre-landing number honest; rule 2 is the only
rule this update adds, and it is the one the census exposes: the
seat's zero state began at the LANDED note (2026-12-11T05:18:51Z),
so refill timing must key to that note, with the census as the
backstop audit that catches seats the LANDED-keyed refill missed.

## What would refute this study

- The anchor row's round-2 (decisive) READY note time, if published,
  showing a decisive wait far outside the ~1000 s peer class (E6)
  would move this row out of the FIX-hold reading and into a genuine
  long-wait case — publishable with the note timestamp.
- A refill event for this seat timestamped before
  2026-12-12T00:47Z would refute the "still zero at census" reading
  of E7 as written in the brief; the brief is the only census source
  in this clone.
- Per-row census history showing the seat held other open rows
  between E4 and E7 would split the 70089 s gap and change Finding 2
  from an endpoint gap into a measured idle interval.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60
days; method sources within 2 years; proven math any age, named with
its year only (not counted in the dated tally).

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (landed 2026-12-11T05:18:51Z; seat zero at the 2026-12-12T00:47Z census; 19 seats at zero) | 2026-12-12 | data, 0d | E4 endpoint confirmation, E7 census, allocation scope |
| S2 | `tests/test_own_ready_to_land_wait_1210.py` own READY-to-LANDED wait carrier (anchor pair, peers, lags, FIX-crossing correction; freeze 2026-12-11T05:20:11Z) | 2026-12-11 | data/tool, 1d | E1-E6, timeline legs, drain ranges |
| S3 | `studies/ready-to-landed-wait-1210.md` (git48, wave quantization, seat rules) | 2026-12-11 | tool, 1d | Prior work 2; wave/seat rules reused |
| S4 | `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10 wave bounds [864 s, 2874 s]) | 2026-12-10 | tool, 2d | Prior work 3; bounds method, 30-min reading |
| S5 | `studies/git18-fix-round-trip-time-1210.md` (git18, adjacent FIX leg; synthetic model, not fleet data) | 2026-12-10 | tool, 2d | Prior work 4; FIX-removes-wait boundary |
| S6 | `superleader/fleet_waiting.py` `waiting()` (newest note READY, strictly >30 min; later FIX removes) | 2026-12-12 | tool, 0d | E8 threshold semantics, read this run |
| S7 | `git log -1 fbf731b4308d` in this clone (commit stamped 2026-12-11T00:13:11-05:00) | 2026-12-11 | data, 1d | E3 commit-to-note lag = 340 s |

Recent sources inside thresholds: S1-S7 = 7 dated sources, all
2026-12-10 to 2026-12-12 fleet data/tool records (0-2 days). Proven
math is flagged below and not counted in that number.

## Foundational methods (proven / long-lived, not counted above)

- Interval bounding from endpoints (elementary order arithmetic, any
  age): a wait bounded by an earlier SEEN/FIX event lies below the
  event-to-LANDED distance. Used for the <= 7710 s decisive-wait
  bound; no point value is claimed from it.
- Little's law `L = λW` (1961), used qualitatively only (inherited
  from the predecessor): with waves draining in tens of seconds,
  mean wait is set by the inter-wave interval, not per-row service.

## FILES

studies/own-ready-wait-update-1210.md (new)

## Check

Brief CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-ready-wait-update-1210.md`
— prints >= 5 dated lines.

Freshness: `python3 tools/study_freshness_check.py
studies/own-ready-wait-update-1210.md` — exits 0, no STALE line.

Recomputation (read-only, stdlib datetime): E1->E4 = 7710 s;
E1->E3 = 7370 s; E3->E4 = 340 s; E4->E7 = 70089 s;
peer median (1029 + 854) / 2 = 941.5 s; 7710 / 941.5 = 8.19x.

Full suite: `python3 -m pytest -q`.
