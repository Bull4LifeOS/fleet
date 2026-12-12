# Own fill7 landed, then zero again: git16 timeline from the 05:28:01Z land to the 00:47Z zero census, and ranked refill rules

Slug: `own-fill7-landed-update-1210` · Study date: 2026-12-12 · Seat: git16 ·
Row: t_261212004841fa3315 (SL-GOAL fill19, cycle114 replacements; subject is
git16's own fill7 row t_261211044944703753, landed 2026-12-11 05:28:01Z).

FILES: studies/own-fill7-landed-update-1210.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: git16's fill7 row LANDED 05:28:01Z; the seat
  now holds zero open goals at the 2026-12-12T00:47Z census (19 seats at zero,
  git16 included). Build the seat timeline from that land to the census,
  cite row ids + note timestamps and state freeze times, never invent numbers,
  and rank refill rules so every seat returns to >=1 open (first = do first).
  One new studies file only. Stand-down first (Done-when 0): if this same file
  landed first from another row, write nothing — checked 2026-12-12 in this
  checkout: `ls studies/own-fill7-landed-update-1210.md` -> no such file;
  no `studies/own-*` file exists; slug free.
- **BEST:** Reuse, do not rebuild: the git16 fill7 predecessor study carried
  verbatim in `tests/test_fill7_filed_to_landed_1210.py` (its allocated
  `studies/fill7-filed-to-landed-1210.md` never landed in `studies/` — this
  file updates that study, it does not duplicate it), the missed-wave
  accounting that zeroed this seat before filing
  (`tests/test_missed_wave_accounting_1210.py`), the drain-18 order that
  clocks its push (`tests/test_drain18_order_1210.py`), the busy-seat and
  census machinery (`studies/filing-claim-latency-1210.md`,
  `studies/seat-reaccumulation-1210.md`) and the wave-quantized READY wait
  (`studies/ready-to-landed-wait-1210.md`). Add only what none of them
  measures: the post-land leg — land -> next census -> this refill row — for
  this one seat.
- **DATA:** In-tree (measured 2026-12-12, HEAD `bdd9f42`): fill7 row id
  `t_261211044944703753` decodes to filed 2026-12-11T04:49:44Z; supervisor
  push commit `3656c7f03914` at 2026-12-11T05:24:35Z (git author/committer
  `2026-12-11T00:24:35-05:00`, ancestor of HEAD, re-measured this session);
  cycle64 recount ~2026-12-11T04:44:50Z with 7 seats zero-OPEN including git16
  (`tests/test_missed_wave_accounting_1210.py:169-170`). Brief-relayed only
  (0 hits for `2026-12-12`, `cycle114`, `fill19` anywhere in this clone,
  grep measured 2026-12-12; labelled brief-relayed wherever used): LANDED
  2026-12-11T05:28:01Z, the 2026-12-12T00:47Z census with 19 seats at zero,
  and the sibling allocations. Freezes stated: wave-18 window
  2026-12-11 05:27:27-05:28:19Z (predecessor, source 2); Fill47 checker END
  freeze 2026-12-11 05:30:33Z (predecessor E10); census freeze
  2026-12-12T00:47:00Z (this brief). `tools/test_study_door.py` does not exist
  in this checkout (only `tools/study_freshness_check.py`, re-checked
  2026-12-12), so per in-tree precedent this note ships inside the deliverable.
  Clone scan: 122 files in `studies/` at `bdd9f42`, none named `own-*`.
- **PLAN:** (1) stand-down check + predecessor read; (2) seat timeline table
  pricing only legs both of whose endpoints are clocked, censoring the rest;
  (3) interval arithmetic with stdlib datetime, recomputed and labelled
  derived; (4) >=5 dated sources in threshold; (5) scored refill rules,
  winner first, with a first executable step.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill7-landed-update-1210.md`
  prints >=5; evidence table (row ids + timestamps) + ranked conclusion
  (winner first) present; freshness tool exit 0; full suite green with pass
  count; `git status --porcelain` shows only this file added.

## Question

Git16's fill7 row landed at 05:28:01Z on 2026-12-11. By the next named census,
2026-12-12T00:47:00Z, git16 again holds zero open goals — one of 19 seats at
zero. Is the second zero the same event as the first (the land itself), or a
new zero earned during the overnight landing/expiry waves? How long was the
seat actually at zero, which legs of land -> census -> refill are clocked, and
which refill rule gets a landed-out seat its next row fastest?

## Evidence boundary (read before the tables)

- **In this clone: everything up to the land.** The filed clock (row-id
  derived), the push clock (measured git) and the cycle64 zero-seat recount
  are in-tree (sources 2, 3, 5). The landed instant 05:28:01Z itself is
  carried in-tree only inside predecessor test carriers
  (`tests/test_drain18_order_1210.py:275,529`,
  `tests/test_wave18_nonfill_composition_1210.py:242`), each relaying the
  hub land list; this study labels it brief-relayed + carrier-carried.
- **From this row's brief only (labelled brief-relayed wherever used):** the
  2026-12-12T00:47Z census (19 seats at zero, git16 included), the intent
  accounting (claimed rows flipped to zero/todo overnight), and every sibling
  allocation clock. The board DB is absent from this clone (`.superleader/`
  gitignored, per source 3 E8), so no per-row note timestamp after the land
  can be read here.
- **Consequence:** the land -> census elapsed time is computable, but the
  seat's zero *duration* is censored: the census proves zero at its freeze,
  not since when (Finding 3). No refill-latency number is claimed.

## Seat timeline (git16, 2026-12-11 04:44:50Z -> 2026-12-12 census)

| # | Instant (UTC) | Event | Source / at-time | Leg into next stage (computed) |
|---|---|---|---|---|
| T1 | 2026-12-11 ~04:44:50Z | Cycle64 recount: 7 seats zero-OPEN incl. git16 (git8, git9, git14, git16, git21, git23, git41) | `tests/test_missed_wave_accounting_1210.py:169-170` (hub-stated in that carrier) | T1->T2 = **294 s** (4m54s, derived) |
| T2 | 2026-12-11 04:49:44Z (derived) / 04:49:39Z-ish (brief face) | Fill7 row `t_261211044944703753` filed into the free seat; cohort filed 04:49:39Z-04:49:49Z | row id decoded, `tests/test_fill7_filed_to_landed_1210.py:150-152` | T2->T4 = **2297 s** derived (2302 s at face clock); T2->T3 = 2091 s |
| T3 | 2026-12-11 05:24:35Z | Supervisor push `3656c7f03914` (git16 row) | measured git this session (`git log -1 3656c7f03914`), ancestor of HEAD `bdd9f42` | T3->T4 = **206 s** (3m26s, derived) — the only priced leg of the filed-to-landed interval (predecessor E3) |
| T4 | 2026-12-11 05:28:01Z | Fill7 row LANDED, 34 s into the 52 s wave-18 window (05:27:27-05:28:19Z, 18 lands) | this brief (allocation git16) + predecessor E7/E8 | T4->T5 = **69539 s (19h18m59s elapsed)** — censored as a zero duration, see Finding 3 |
| T5 | 2026-12-12T00:47:00Z | Census freeze: 19 seats at zero open, git16 included; open rows held to be refillable by fill19 ("restores open >=50 and every-seat >=1" is this brief's intent, not a measured outcome here) | brief-relayed (this row, `t_261212004841fa3315`, Intent) | T5->T6 censored: this row's own filed instant is not quoted in the brief |
| T6 | after T5 (unclocked) | This fill19 study row allocates git16 -> `studies/own-fill7-landed-update-1210.md`: the refill that ends the zero | brief allocation git16 | terminal for this study |

Sibling seats at zero in the same census (brief allocations, censuses as T5):
git14 fill7 LANDED 05:43:54Z; git17 wave18 LANDED 05:18:39Z (evid
`263c8a5e2728`); git18 READY wait landed 05:18:51Z; git35 fill15 landed in the
05:18 wave; git43 re-FIX recovery landed 05:28:13Z; git46 fill12 LANDED
05:28:19Z, last of wave 18. Their land times-of-day are quoted without dates
in the allocations; the two inside the predecessor-verified wave window
(git43 05:28:13Z, git46 05:28:19Z on 2026-12-11) are the only sibling lands
this study dates. All six are listed zero-at-census by their allocations —
the land->zero pattern is the cohort pattern, not a git16 peculiarity.

## Evidence table (computed 2026-12-12; derived arithmetic labelled)

| # | Case / artifact | Clocks (UTC) | Interval (computed) | Clock quality |
|---|---|---|---|---|
| E1 | First zero -> filed (T1->T2) | 2026-12-11 04:44:50Z -> 04:49:44Z | **294 s** | Recount "~" minute-grade; filing derived — bound, not a point |
| E2 | Filed -> LANDED (T2->T4) | 04:49:44Z -> 05:28:01Z | **2297 s (38m17s)**; 2302 s at the 04:49:39Z face clock | Predecessor E1/E2; +-59 s band 2243-2361 s stands |
| E3 | Push -> LANDED (T3->T4) | 05:24:35Z (`3656c7f03914`) -> 05:28:01Z | **206 s** | Only priced leg of E2 (predecessor E3) |
| E4 | LANDED -> census (T4->T5) | 2026-12-11 05:28:01Z -> 2026-12-12T00:47:00Z | **69539 s (19h18m59s) elapsed** | Both endpoints clocked; **not** a zero duration (Finding 3) |
| E5 | First zero -> second census (T1->T5) | 2026-12-11 ~04:44:50Z -> 2026-12-12T00:47:00Z | **72130 s (20h02m10s) elapsed** | Recurrence span of the two zero readings; nothing pooled across the land |
| E6 | Wave-18 window | 2026-12-11 05:27:27-05:28:19Z, 18 lands | span **52 s**; git16 lands 34 s after open | Predecessor E7/E8 |
| E7 | Census -> refill filed (T5->T6) | 2026-12-12T00:47:00Z -> not quoted | **censored, > 0, upper bound unknown** | No filed instant for this row in the brief; refused, not estimated |
| E8 | Clone absence of the census | grep `2026-12-12`/`cycle114`/`fill19` over clone md/py/txt/json = 0 hits; `studies/` = 122 files, 0 `own-*` | measured 2026-12-12 at `bdd9f42` | Repo-measured this session |

## Findings

1. **The seat's zero is a recurring reading, not an anomaly — the same
   mechanism produced both.** At T1 (~04:44:50Z, 2026-12-11) git16 was zero
   and the fill7 wave filed into it 294 s later (E1, bound-grade). At T5
   (2026-12-12T00:47:00Z) git16 is zero again and fill19 files into it.
   Between the readings the seat did exactly one clocked thing: its fill7
   row landed at T4. A land removes the seat's open row by definition, so
   "landed, then zero at the next census" is the expected sequence whenever
   no refill is filed in between — E5's 72130 s span contains a filing and a
   landing, not a stall.
2. **The land leg is priced; the refill leg is not — and that asymmetry is
   the finding.** Push->LANDED is 206 s (E3) and filed->LANDED is bounded
   under 40 min (E2, predecessor Finding 1). Census->refill (E7) has no
   filed instant in the brief, so the one interval a refill rule would
   shorten is the one interval nobody stamped. Any claim of the form "the
   refill took N" from this evidence would be invented; the stamp is the
   fix (recipe rule C).
3. **Elapsed is not zero-duration (censoring, same discipline as the
   predecessor).** E4's 69539 s is the distance between two clocked
   instants. The seat was certainly zero at T5 and its fill7 row was gone
   at T4, but whether git16 held zero continuously from T4, picked up and
   shed other rows during 2026-12-11 daytime, or was re-zeroed by the
   overnight landing/expiry waves the brief's Intent names, is not in this
   clone (evidence boundary). The honest statement is: zero duration is
   `>= 0` and `<= 69539 s`, start censored. Quoting "19h19m idle" would
   convert elapsed time into an idle claim the clocks do not carry.
4. **The cohort shows the same post-land zero, so the rule is cohort-level.**
   Six sibling allocations (git14, git17, git18, git35, git43, git46) list a
   wave-18-era land in the 05:18-05:43 window and zero at the same T5
   census. Whatever re-zeroed git16 re-zeroed at least those seats; a
   per-seat fix (remind git16) addresses 1 of the brief's 19 zero seats,
   a census-triggered refill addresses all of them by construction.
5. **The fast first leg does not shorten the second.** E1's 294 s
   recount->filed bound was paid by a wave filed into already-free seats
   (predecessor Finding 4: the busy-seat term was pre-paid). At T5 the
   seats are free for the opposite reason — their rows are done — and the
   binding term is when the census triggers the filing, which E7 cannot
   price. Reusing the 294 s figure as a refill-latency estimate for fill19
   would pool two different mechanisms; refused.
6. **Honest negatives.** (a) No board DB in this clone: no git16 note
   timestamp between T4 and T5 is readable here. (b) T5's "19 seats" and
   the overnight expiry accounting are brief-relayed (E8) and are not
   re-derived. (c) This row's own filed instant, hence E7, is unclocked.
   (d) Sibling land dates other than git43/git46 are time-of-day only in
   their allocations and are not dated here. (e) One seat, one land, one
   census: the refill rules below are calibrated on n=1 priced land leg
   plus the cohort pattern (Finding 4) and must be re-measured next census.

## Sources

Age classes per brief: tools/data within 60 d of 2026-12-12, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-10 to 2026-12-12, in-threshold.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: fill7 LANDED 05:28:01Z, census 2026-12-12T00:47Z with 19 seats at zero incl. git16, sibling allocations, intent accounting | 2026-12-12 | row `t_261212004841fa3315` brief (hub) | Tool/data, within 60 d |
| 2 | Predecessor study carrier: E1-E10 stage/evidence tables, 206 s priced leg, wave window 05:27:27-05:28:19Z, freeze 05:30:33Z | 2026-12-11 | `tests/test_fill7_filed_to_landed_1210.py:53-55,177-208` | Tool/data, within 60 d |
| 3 | Missed-wave accounting carrier: cycle64 recount ~04:44:50Z, 7 zero-OPEN seats incl. git16; no-board-data boundary E8 | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py:169-170` | Tool/data, within 60 d |
| 4 | Drain-18 order: git16 push `3656c7f03914` 05:24:35Z -> land 05:28:01Z, 206 s | 2026-12-11 | `tests/test_drain18_order_1210.py:275,529` | Tool/data, within 60 d |
| 5 | Filing-to-claim latency study: busy-seat term, file-into-free winner, censoring rule | 2026-12-11 | `studies/filing-claim-latency-1210.md` (git25, fill17) | Method, within 2 y |
| 6 | Seat re-accumulation study: census-before-file winner, wide-vocabulary count, filer-vs-mover key | 2026-12-11 | `studies/seat-reaccumulation-1210.md:103-115` | Method, within 2 y |
| 7 | READY-to-landed wait study: wave-quantized waits, wait-for-wave winner | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` (git48) | Method, within 2 y |
| 8 | Wave-18 nonfill composition carrier: git16 fill7 land 05:28:01Z in the 05:27:52-05:28:19Z cluster | 2026-12-11 | `tests/test_wave18_nonfill_composition_1210.py:242,337,489` | Tool/data, within 60 d |

In-threshold count (sources 1-8): 8. Interval arithmetic (294 s, 206 s,
2297 s, 69539 s, 72130 s) was recomputed 2026-12-12 with stdlib datetime;
it is proven arithmetic, labelled derived where used, and not counted.

## Ranked refill rules (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
census->refill-filed · **EVID** fits the clocked evidence above · **COST**
cheap to adopt (5 = leader habit only) · **CHECK** verifiable from board
notes at the next census.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **A. Refill on the census that finds zero: when a census (wide vocabulary) shows a seat at 0, file its next row in that same pass — do not wait for the next periodic recount.** Finding 1: both fill7 (294 s after the zero recount, E1) and fill19 (this row, filed because of the T5 census) happened exactly this way; the seat is idle precisely until a census triggers a filing, and E7 shows no other clock starts the seat sooner. Cohort-wide by construction (Finding 4). | 5 | 5 | 5 | 4 | **19** |
| 2 | **C. Stamp the refill clocks: record census freeze, per-row filed instant and landed_at on the filing note, so census->filed is priced next time.** Cuts no minutes itself; ranks second because it is what makes A vs B falsifiable — E7 is censored today solely because this row's filed instant is not quoted (Finding 2). | 1 | 5 | 5 | 5 | **16** |
| 3 | **B. Land-triggered supplement: when a seat's last open row lands and the wide-vocabulary count hits 0, queue the refill then, not at the next census.** Would have cut most of E4's censored span if the seat was zero from T4; ranks below A and C because Finding 3 shows the zero start is unproven — a land-trigger on a stale count files second rows onto busy seats (source 6, Finding 5), so it must re-read the count at filing. | 4 | 3 | 4 | 4 | **15** |
| 4 | **D. Batch the refill: file to all zero seats in one wave ordered by gain-per-cost, restoring every-seat >=1 together.** This brief's own shape (19 allocations). Real but downstream of A: a batch fired from a stale census re-creates the 2-vs-0 spread (source 6). | 3 | 4 | 4 | 3 | **14** |
| 5 | **E. REJECTED as a refill rule: shorten the recount/poll interval so zeros are spotted sooner.** Buys at most one poll interval and none of the wave wait that priced every clocked leg here (206 s land leg, E3; source 7); the binding term is the trigger decision, not detection cadence (Finding 5). | 1 | 2 | 2 | 3 | **8** |

**Winner: A first, C with it, B as supplement, then D, E rejected.**
A is the only rule both observed refills already satisfy (E1, T6) and the
only one that acts on the census reading itself rather than on an assumed
zero start (Finding 3). C ranks second on evidence/check strength despite
cutting no minutes itself: without its stamps, the next study inherits
E7's censoring verbatim and A can never be priced. B covers the gap A
misses — zeros that open *between* censuses — but only with a fresh count
at filing, which is why it trails both.

### First executable step (follow-up builder row)

1. **Red first:** a fixture census whose rows carry second-precision
   `landed_at`, census freeze and filed instants, asserting the report
   emits census->filed per seat and refuses a zero-duration claim when the
   seat's intermediate rows are absent (the Finding 3 censoring). Watch it
   fail today: no such reporter in-tree prices a refill leg.
2. **Wire A+B:** at each census, recount with the wide vocabulary
   (todo/open + claimed variants, all owner keys — source 6's predicate);
   file to every zero seat in that pass (A), and between censuses, file
   when a landing drives a seat's count to 0, re-reading the count at
   filing time (B).
3. **Verify:** `python3 -m pytest -q` green; rerun E4/E7 on the next
   census — A is proven when census->filed stamps exist per seat and
   shrink toward the filing pass; B is proven when between-census
   landings show a refill filed before the next census freeze.

## Measurable check

```bash
test -s studies/own-fill7-landed-update-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill7-landed-update-1210.md
```

prints the dated-line count (>= 5 required; the Sources table alone
carries 8 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/own-fill7-landed-update-1210.md
```

exits 0 with no STALE line, and `git status --porcelain` shows only this
file added.

## Row handoff note

- **Prior work reused:** predecessor fill7 study (stage table, 206 s priced
  leg, wave window, freeze discipline — extended, not duplicated), missed-
  wave accounting (T1 zero recount), drain-18 order (push clock), filing-
  claim latency (busy-seat term, censoring), seat re-accumulation
  (census-before-file winner, wide vocabulary), READY-to-landed wait
  (wave quantization). Gap researched: the post-land leg for git16 —
  land 2026-12-11T05:28:01Z -> zero at the 2026-12-12T00:47:00Z census,
  69539 s elapsed with the zero duration honestly censored, plus refill
  rules calibrated on the cohort pattern.
- **Files:** `studies/own-fill7-landed-update-1210.md` (new, this file
  only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.
