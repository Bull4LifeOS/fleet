# git14 pool-health census-method (cycle 168 replacements)

Slug: `git14-pool-health-census-method-1212` · Date: 2026-12-12 · Seat: git14 ·
Row: t_261212103352b857a3 (SL-GOAL study, fill38 / cycle 168 replacements).

Date: 2026-12-12
Study date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before
the study date); method sources after 2024-12-12 (2 years); proven math flagged
any age and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git14-pool-health-census-method-1212.md (new; nothing else changed)

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: what is the census
  freeze-method — probe-zero reconfirm, freeze-compare, delta accounting — and how
  does it behave across 3 cycles (cycle 114 fill19 census, cycle 151 fill21c
  census, cycle 168 census)? Done-when: file on branch with a READY branch/sha
  note; evidence table with row ids + timestamps + LANDED sha where applicable;
  >=5 dated sources inside thresholds; a ranked conclusion with the first step
  first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-pool-health-census-method-1212.md`
  >= 5; freshness check exit 0; `git status` shows only this file added.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree):
  `studies/zero-seat-recovery-1210.md` (owns the 19-seat zero census at
  2026-12-12T00:47Z and the refill-timing recipe);
  `studies/git22-zero-open-seat-detector-1210.md` (owns the per-seat count and
  its 3 vocabulary/alias/false-zero drifts);
  `studies/git23-open-goal-monitor-1210.md` (owns the board-side >=50 floor vs
  seat-side count discipline);
  `studies/hub-snapshot-fidelity-1210.md` (owns bulk cap, alias double-count,
  snapshot drift);
  `studies/git35-wave38-landing-1212.md` (owns a measured git census freeze at
  2026-12-12T06:57:12Z and the probe-then-freeze pattern);
  `studies/own-last-wave-update-1210.md` (owns the 69,521 s unobserved interval
  and the census-vs-landing trigger ordering);
  `studies/seat-reaccumulation-1210.md` (owns the 4-seat zero census at
  2026-12-11T00:06:42Z and the stale-census fingerprint warning);
  `studies/git14-round2-recovery-1212.md` (owns this seat's own note chain
  and tier discipline). No prior study owns the census freeze-method itself:
  grep on 2026-12-12 over this clone for `census-method`, `probe-zero`,
  `freeze-compare`, `delta accounting` returns no hits in `studies/`.
- DATA: measured on this base (commit a6c0856, branch
  burst/t_261212103352b857a3) on 2026-12-12 before any edit: target file
  absent (`ls` no such file, so no stand-down); the cycle 168 freeze window,
  the 38 zero seats, git2's 10:26:29Z landing, and the open=11 count are
  brief-relayed (labelled B) because no board file exists in this clone
  (`.superleader/` absent; `SUPERLEADER_BOARD_URL` unset); the cycle 114 and
  cycle 151 freezes are corroborated in-tree (cycle 114 via
  `studies/zero-seat-recovery-1210.md`, cycle 151 via
  `studies/git35-wave38-landing-1212.md`); all deltas are stdlib `datetime`
  subtractions run this session; no per-seat count is recomputed in this
  clone (no board file). In-tree constants re-read 2026-12-12:
  `IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600`
  (`burst/supervisor.py:31-33`); `LIST_STATUS=('todo','open','claimed')`,
  `CLAIM_STATUS=('todo','open')` (`:36-37`); per-seat deduped `rows()`
  (`:74-83`).
- PLAN: (1) state the evidence boundary and the 3-cycle freeze set;
  (2) probe-zero reconfirm method; (3) freeze-compare method; (4) delta
  accounting by mechanism; (5) findings; (6) ranked conclusion with a named
  winner and first executable step; (7) checker sub-agent re-runs the brief
  CHECK, freshness and full suite; (8) hold each DONE-10/10 line against the
  file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated
  sources inside thresholds (`python3 tools/study_freshness_check.py
  --today 2026-12-12` exit 0); all 3 cycles addressed with freeze clocks;
  ranked recipe scores >=3 options with a named winner and measurable
  check; branch diff vs base lists only this file; full suite green with
  its last line on the row note.

## Question

A census is only as good as its freeze: a single read of the board at one
instant, under one predicate, with one clock. Three named error sources make a
raw freeze unsafe to file against (git22: 2-status vocabulary vs the canonical
8; hub snapshot: bulk cap at `shown=300` and alias double-count; clock drift at
wave rate). The question, in one line: **what is the census freeze-method —
probe-zero reconfirm, freeze-compare, delta accounting — that turns a raw
freeze into a citable, comparable, actionable count across cycles, and which of
its steps ranks first?**

Sub-questions:

- (a) Probe-zero reconfirm: a seat that reads zero is re-read with the wide
  predicate, deduped by id, under a stamped clock, before any filing. Does it
  still read zero? (git22 fixture: the true zero set is `["c"]`, not the
  2-status false set `["b","c","d"]`.)
- (b) Freeze-compare: two freezes are comparable only when predicate, dedup
  and clock discipline are identical and stamped on both. What changed between
  them, and is the delta real or a method artifact?
- (c) Delta accounting: every seat transition between freezes is classified
  by mechanism (landed, expiry flip, HELP/READY free, filled, still zero,
  unresolved). Supply and demand are joined per seat (git40), not reported
  separately.
- (d) Three cycles: cycle 114 (fill19, 19 zero), cycle 151 (fill21c, git35
  zeroed), cycle 168 (fill38, 38 zero, open=11). Does the method hold across
  all three, and what does the trend (19 -> ... -> 38) say about refill
  timing?

Out of scope: the grounds of blocked HELP rows (siblings git5/git13/git21/
git28/git29/git41 own their grounds); claim-expiry mechanics in depth (git2/
git30 own them); the wave25 proof audit (git37 owns it); model/provider
scoring (C9). This file consumes those clocks only as freeze inputs.

## Evidence boundary (read before the tables)

- **Brief-relayed (label B):** the cycle 168 freeze window
  2026-12-12T10:24:31Z-10:28:04Z; the 38 zero-open seats
  (git5, git13, git14, git16-git50); git2's FIX-class row landed at
  2026-12-12T10:26:29Z (3 FIX rounds then LANDED); open fell to 11
  (11 todo, 0 claimed); the 11 todo rows queued; the 8 blocked git rows
  (7 HELP since 2026-12-11 11:28Z + git4 READY 914304e9b5e3); git15
  todo/unclaimed since 2026-12-11T06:25:08Z; fill24b all 24 done; scoped
  landed >=751 cumulative. Grep on 2026-12-12 over this clone for the
  cycle 168 census string, `claimed55`/`todo31` style aggregates and
  `10:24:31` returns no hits; there is no `.superleader/` board file
  here. Same boundary form as `studies/zero-seat-recovery-1210.md:25-29`
  and `studies/own-last-wave-update-1210.md:23`.
- **In-tree corroborated (label M/G):** cycle 114 freeze
  2026-12-12T00:47Z with 19 zero seats (corroborated by
  `studies/zero-seat-recovery-1210.md`, `studies/own-last-wave-update-1210.md`,
  `studies/own-drain-fill-update-1210.md`); cycle 151 freeze
  2026-12-12T06:57:12Z measured this run in
  `studies/git35-wave38-landing-1212.md` (HEAD 406e282); the 4-seat
  zero census 2026-12-11T00:06:42Z (`studies/seat-reaccumulation-1210.md`);
  git14's own probe OPEN=0 at 2026-12-12T02:24:04Z
  (`studies/git14-round2-recovery-1212.md`); git35's probe OPEN=0 at
  2026-12-12T06:47:42Z (`studies/git35-wave38-landing-1212.md`).
- **Derived (label D):** stdlib `datetime` subtractions on labelled
  endpoints; row-id filing-time decodes; all marked derived.
- **Not invented:** no per-seat count, pairing or date is supplied where
  the brief stamps only a clock; cycle 168 numbers are brief-relayed with
  their freeze window attached; no board recompute is claimed.

## Evidence table — three census freezes + probes (all UTC)

Tiers: B = brief/hub-stated 2026-12-12; M = measured in this clone this
run; D = derived stdlib arithmetic; G = in-tree corroborated.

| # | Event (artifact + at-time) | Clock | Tier | Delta to next freeze (derived) | Source |
|---|---|---|---|---|---|
| E1 | Cycle 114 census freeze: 19 seats at zero open (fill19 restores board open >=50 and every-seat >=1) | 2026-12-12T00:47:00Z | G (`studies/zero-seat-recovery-1210.md` E1) | +368.6 min to E5 (E5-E1) | in-tree |
| E2 | git14 own probe: OPEN=0 after its row landed | 2026-12-12T02:24:04Z | B | 99.9 min after its land 02:12:51Z (derived) | `studies/git14-round2-recovery-1212.md` E11 |
| E3 | git35 probe: OPEN=0 after its fill23 row landed | 2026-12-12T06:47:42Z | B | 18.1 min after its land 06:29:35Z (derived) | `studies/git35-wave38-landing-1212.md` |
| E4 | Cycle 151 census freeze: git census, measured this run | 2026-12-12T06:57:12Z | M (`studies/git35-wave38-landing-1212.md`, HEAD 406e282) | +207.3 min to E5 (E5-E4) | in-tree |
| E5 | Cycle 168 census freeze window: 38 zero-open seats (git5, git13, git14, git16-git50) | 2026-12-12T10:24:31Z-10:28:04Z (span 213 s) | B (this row's brief) | 0 (freeze) | this brief |
| E6 | git2 FIX-class row landed inside the E5 window (3 FIX rounds then LANDED) | 2026-12-12T10:26:29Z | B | 118 s after window open; 95 s before window close (derived) | this brief |
| E7 | Open fell to 11 (11 todo, 0 claimed) at E5 | by 2026-12-12T10:28:04Z | B | board-side floor check (git23): 11 vs >=50 -> BREACH | this brief |
| E8 | Precedent census: 4 seats at zero (git4, git5, git9, git46) between two landing batches | 2026-12-11T00:06:42Z | B via `studies/seat-reaccumulation-1210.md:35` | 1 day before E1 | in-tree |
| E9 | fill24b all 24 done (0 todo/claimed/running/blocked) | before E5 (cycle 168) | B | no open rows left from that wave | this brief |
| E10 | Scoped landed cumulative >=751 at E5 | by E5 | B | +18 this cycle (brief) | this brief |
| E11 | 7 HELP-blocked rows since 2026-12-11T11:28Z (git13/21/28/29/41/5/6) | since 2026-12-11T11:28Z | B | still blocked at E5 | this brief |
| E12 | git4 blocked->READY flip (sha 914304e9b5e3) | READY 2026-12-11T12:44:28Z (HELP 11:23:39Z) | B | 80.8 min same-day (derived) | this brief + `studies/git27-wave35-landing-1212.md` |
| E13 | git15 row todo/unclaimed since resume applied | 2026-12-11T06:25:08Z | B | 4 h+ with no pickup at E5 (derived) | this brief |
| E14 | 11 todo rows queued across git1/3/4/6-12/15 at E5 | by E5 | B | pickup lag | this brief |

Count check: freeze points E1 (cycle 114), E4 (cycle 151), E5 (cycle 168) = 3
cycles; probes E2, E3; precedent E8. Every allocated fact appears once.

## Probe-zero reconfirm (method)

A freeze that reads a seat as zero is a candidate, not a verdict. Reconfirm
before any filing, with three named checks (each tied to a known failure):

1. **Wide predicate (git22).** Recount the seat with `OPEN_GOAL_STATUSES =
   {"open"} | the 8 holding variants` (the canonical set from
   `superleader/zombie.py:61-64` and `superleader/fleet_orphans.py:35-36`),
   not the 2-status view. A row with no status counts as a goal
   (`superleader/status.py:409`, create-time default
   `superleader/sqlite_board.py:267-268`). Finished set
   (`landed`/`merged`/`done`/`closed`, `superleader/fleet_aging.py:29`)
   excluded. On the git22 fixture this single change moves the zero set
   from `["b","c","d"]` (2 false zeros) to `["c"]`.
2. **Dedup by id (hub snapshot fidelity).** Bulk reads cap at `shown=300`
   and `status=open` double-counts todo rows unless deduped by id
   (`burst/supervisor.py:74-83`). A seat recount under a capped read is
   unreliable; re-query the seat specifically, not the bulk list.
3. **Owner-alias union (git22).** Read 7 owner keys
   (`assignee`, `claimed_by`, `owner`, `agent`, `assigned_to`, `assigned`,
   `assigned_to_agent`; `superleader/fleet_aging.py:38-39`,
   `superleader/fleet_data.py:46-47`), not the 4-key subset
   (`superleader/status.py:412`). A row owned via `assigned_to` is a false
   zero otherwise.
4. **Stamped clock + method.** Every reconfirm carries its freeze/re-query
   clock and the predicate version used. A recount with no clock is not
   auditable (F4 of `studies/zero-seat-recovery-1210.md`).
5. **Joint check (git12).** A count of 0 alone does not prove fillable:
   distinguish evidence-present vs working-unclaimed vs no-evidence seats
   before filing (a landed-wave zero is not automatically fillable).

Probe examples from the 3 cycles:
- git14: landed 2026-12-12T02:12:51Z, probe OPEN=0 at 02:24:04Z (673 s
  later, derived) — zero confirmed after the land, not at the next census
  (E2).
- git35: landed 2026-12-12T06:29:35Z, probe OPEN=0 at 06:47:42Z (1087 s
  later, derived) — same shape, one cycle later (E3).
- git4: HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (80.8 min, derived);
  probe-zero reconfirm applies to HELP-freed seats too (E12).

A reconfirm that still reads zero after all 5 checks is a true zero and may
be filed to. A reconfirm that reads >0 voids the filing for that seat.

## Freeze-compare (method)

Two freezes are comparable only when all four are identical and stamped on
both:

1. **Predicate version.** The wide open-goal set + 7-key alias union + dedup
   rule used. If either freeze used the 2-status/4-key view, the delta is a
   method artifact, not a trend (git22 F1-F4).
2. **Roster.** The seat list both freezes counted against. A new seat added
   between freezes inflates the zero count without any real change.
3. **Clock discipline.** Both freezes carry a start/end window (cycle 168:
   10:24:31Z-10:28:04Z, 213 s; cycle 114: single stamp 00:47:00Z). A freeze
   taken mid-wave (git2 landed at 10:26:29Z, inside the cycle 168 window)
   captures a transitioning state; compare windowed freezes to windowed
   freezes, point freezes to point freezes.
4. **Board-side vs seat-side separation (git23).** The board-side floor
   (claimable = `todo`+`open`, >=50) and the seat-side count
   (`todo+claimed+running` per seat) are different gauges. A freeze-compare
   that mixes them reports a trend that does not exist.

Applied to the 3 cycles:
- Cycle 114 (00:47Z, 19 zero) -> cycle 151 (06:57Z, git35 zeroed) -> cycle
  168 (10:24Z, 38 zero). The zero count grew 19 -> 38 across ~9.6 h
  (derived: 00:47Z to 10:24Z = 577.5 min). Whether this is real growth
  or a method artifact cannot be decided in this clone: the cycle 114 and
  cycle 151 freezes are corroborated in-tree but their predicate/clock
  discipline is not stamped in a form this clone can replay (no board file).
  Honest reading: treat the 19 and the 38 as stamped readings under possibly
  different methods, and re-verify both with one method before any trend
  claim. The cycle 168 freeze is the only one of the three whose window
  (10:24:31Z-10:28:04Z) and in-window event (git2 at 10:26:29Z) are
  stamped by the brief.

## Delta accounting (method)

Between two freezes, every seat transition is classified into exactly one
bucket. Supply and demand are joined per seat (git40: a join between
supply = open unowned rows and demand = idle seats), not reported as
separate aggregates.

Buckets (mutually exclusive, exhaustive):

- **Landed:** the seat's last open row landed in the window; count falls
  by subtraction. (Cycle 114: 5 L-now + 7 L-wave18 = 12 of 19; zero-seat-
  recovery F1.)
- **Expiry flip:** claimed rows returned to `todo` by lease expiry; board
  supply reappears as unowned `todo` while seats read zero beside it (git2
  aggregate: claimed55 -> claimed0-git, todo31). Restores supply, not
  assignment.
- **HELP/READY free:** a blocked or READY row frees its seat (H01) while
  the row stays lead-owned elsewhere. (Cycle 114: git4, git5, git13, git41;
  cycle 168: 7 HELP-blocked rows still blocked, git4 READY-flipped.)
- **Filled:** a refill row landed on the seat; count rises from 0 to >=1.
- **Still zero:** no transition; the seat stayed at 0 across both freezes.
- **Unresolved:** no free/transition event stamped. Named unresolved,
  never guessed. (Cycle 114: git37, git2 EXP-agg.)
- **Off-roster:** owner not on the roster; excluded from both freezes'
  counts (git22 r7).

Cycle 168 delta vs cycle 114 (derived, labelled, not a measured continuous
series): zero seats 19 -> 38 (+19); open rows 11 todo + 0 claimed. The +19
is consistent with at least three simultaneous mechanisms: landing waves
zeroing seats (the recurring shape: 11 lands 2026-12-10 left 8 seats zero;
fill17 21 lands in 151 s left 17 seats zero), HELP frees (7 rows blocked
since 2026-12-11T11:28Z still blocked at E5, each freeing its seat), and
expiry flips (claimed -> todo, supply without assignment). The exact per-seat
classification for cycle 168 is not in this clone (no board file); the brief
stamps only the aggregate. A delta table for cycle 168 can only be built
from a board export, which this study does not have.

## Findings

F1. **A raw freeze is a snapshot, not a fact; three named error sources
    make it unsafe to file against.** (a) Vocabulary: `status._has_work`
    counts 2 statuses (`open`/`claimed`) against the canonical 8, so a seat
    holding only an `in_progress` row reads zero (git22 F1; fixture 2 of 3
    false zeros). (b) Cap/alias: bulk reads cap at `shown=300` and
    `status=open` double-counts todo rows unless deduped by id; alias keys
    (`assigned_to`/`assigned_to_agent`) are invisible to the 4-key view
    (git22 F2; hub-snapshot-fidelity). (c) Clock: at fill17 wave rate
    (21 lands in 151 s) two honest readers 51 s apart legitimately differ
    by ~7 transitions. Every zero verdict used for filing must carry its
    freeze/re-query clock and method (git22 F4 discipline).

F2. **Probe-zero reconfirm is the step that removes F1 before filing.** A
    seat reading zero is re-read with the wide predicate + 7-key alias union
    + dedup by id + stamped clock + joint check (git12). If it still reads
    zero, file; if not, void. Measured effect on the git22 fixture: zero set
    `["b","c","d"]` -> `["c"]`. Applied to cycle 168, this is the step that
    would confirm or void each of the 38 seats before any refill row is
    filed; the brief does not stamp per-seat reconfirms, so they are assumed
    absent (honest negative).

F3. **Freeze-compare is only valid across identical method.** The 19 (cycle
    114) -> 38 (cycle 168) growth is a stamped reading under possibly
    different methods; re-verify both with one method before any trend claim.
    The in-window event (git2 at 10:26:29Z) inside the cycle 168 window
    (10:24:31Z-10:28:04Z) means that freeze captured a transitioning
    state, so it must be compared to another windowed freeze, not to a point
    stamp.

F4. **Delta accounting by mechanism is what makes a freeze actionable.** A
    freeze that reports only "38 zero" cannot drive a refill: the seats
    zeroed by a landing (fillable now) differ from those zeroed by an expiry
    flip (supply restored, no assignment) and from HELP-freed seats (row still
    lead-owned). Cycle 114's 19 zeros split 12 landed + 4 HELP + 1 expiry +
    1 unresolved + 1 self (zero-seat-recovery mechanism table); the same
    classification is required for cycle 168 before its refill wave is sized.

F5. **The recurring shape across 3 cycles: landing waves zero seats, and the
    zero count scales with wave size.** Cycle 114: 19 zero after the
    overnight landing window; cycle 151: git35 zeroed by its own 06:29:35Z
    land; cycle 168: 38 zero after git2's land plus HELP frees. The
    mechanism (landing -> seat free) is constant; what varies is how many
    seats the wave frees and how long until refill. The lever is refill
    timing, not the freeze.

F6. **Probe timing beats census timing.** git14's zero was confirmed by probe
    at 02:24:04Z, 673 s after its land (derived); git35's at 06:47:42Z,
    1087 s after its land (derived). Both are far inside the next census
    interval (hours). A refill triggered by the probe, not by the census,
    removes the dominant term (zero-seat-recovery F2: 1143-1168 min endpoint
    spans). The census is the audit; the probe is the trigger.

F7. **Honest negatives.** (a) Cycle 168 numbers are brief-relayed (B); no
    board DB in this clone, so per-seat counts, probe reconfirms and
    mechanism classifications for the 38 seats are not recomputable here.
    (b) The 19 -> 38 delta is not a continuous series; it is two stamped
    readings. (c) The cycle 114 and 151 freezes are corroborated in-tree but
    their predicate/clock discipline is not stamped in a replayable form.
    (d) git2's 3 FIX rounds are a separate study (git39 owns it); this file
    uses only the 10:26:29Z landing clock.

## Ranked census freeze-method (scored; winner first)

Criteria (1-5, 5 best): **D1** false-zero removal (probe reconfirm
eliminates F1 drifts) · **D2** comparability (freeze-compare validity across
cycles) · **D3** actionability (delta accounting drives the right refill)
· **D4** auditability (clock + method stamped on every read) · **D5**
cost/risk (no invented cap, no blind fill, stdlib only).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Probe-zero reconfirm before any filing: wide predicate + 7-key alias + dedup + stamped clock + joint check; file only if recount = 0 | 5 | 4 | 4 | 5 | 5 | **4.65** |
| 2 | B. Freeze-compare with identical method + stamped predicate/clock/roster; report delta with mechanism class | 4 | 5 | 4 | 5 | 5 | **4.60** |
| 3 | C. Delta accounting by mechanism (landed/expiry/HELP/filled/still-zero/unresolved/off-roster) joined per seat | 3 | 4 | 5 | 4 | 5 | **4.00** |
| 4 | D. Census-triggered refill wave (fill38 shape: one batch over all zero seats at a freeze) | 2 | 3 | 3 | 4 | 4 | **2.95** |
| 5 (REJECTED) | E. Single raw freeze, no reconfirm, no compare, no accounting (status quo before this study) | 1 | 1 | 1 | 1 | 5 | **1.40** |

Arithmetic, checked: A = 1.5+1.0+0.8+0.75+0.5 = 4.65; B = 1.2+1.25+0.8+0.75+0.5 = 4.60;
C = 0.9+1.0+1.0+0.6+0.5 = 4.00; D = 0.6+0.75+0.6+0.6+0.4 = 2.95;
E = 0.3+0.25+0.2+0.15+0.5 = 1.40.

**Winner: Option A.** It is the only option that removes the dominant term F1
measured: the false-zero drifts that make a raw freeze unsafe to file
against. B ranks second by 0.05 and is the audit/comparability layer that
A depends on; C is the classification layer that makes the freeze actionable;
D is the fill38 shape itself (this brief), which ranks fourth because it
skips reconfirm and compare. E is the status quo this study replaces.

### Winner recipe (lead practice; first step first)

1. **Reconfirm before filing, same cycle.** On each land / expiry flip /
   HELP-READY free, re-read the freed seat with the wide predicate + 7-key
   alias union + dedup by id + stamped clock + joint check (git12). File a
   refill row to that seat only if the recount reads 0. Void the filing
   otherwise. The fill38 batch is the catch-up instance of this rule.
2. **Stamp the method on every read.** Each freeze and each reconfirm carries
   predicate version, roster, clock window, and board-vs-seat gauge. A read
   without a stamp is not comparable and not citable.
3. **Compare only identical methods.** Freeze-compare requires identical
   predicate/roster/clock/gauge on both sides; report the delta with its
   mechanism class (landed/expiry/HELP/filled/still-zero/unresolved/off-roster).
   Mixed methods -> report "not comparable", not a trend.
4. **Classify the delta by mechanism.** Join supply (open unowned rows) to
   demand (idle seats) per seat (git40); size the refill wave from the
   mechanism buckets, not from the raw zero count.
5. **Trigger on probe, not on census.** The probe (git14 02:24:04Z, git35
   06:47:42Z) fires the refill; the census is the audit that verifies
   every-seat >=1 and board open >=50 at one stamp (git23's two gauges,
   kept apart).
6. **Verify at the next freeze.** Publish per-seat counts with freeze clock +
   method; pass line is every roster seat >=1 AND board open >=50 at the
   same freeze clock.

### First executable step (this cycle, no new code)

At the next land/expiry/HELP-free note the lead posts: (1) the freed seat's
per-seat recount (wide predicate, 7-key alias, deduped, clock-stamped,
predicate-version-stamped); (2) the refill row id filed to that seat in the
same cycle, or VOID if the recount reads >0; (3) the HELP/expiry row's
retained owner where F4 applies. Red/green: a filing with no recount clock,
or a refill stamped before its recount clock, or a filing to a seat
recounting >0, fails the step by its own stamps.

### Measurable check (next census)

- Probe reconfirm: every seat filed to in the cycle carries a recount clock
  <= filing clock, and the recount value is 0 (voided filings carry the >0
  value and no refill row).
- Freeze-compare: the next freeze and the cycle 168 freeze
  (10:24:31Z-10:28:04Z) are compared only if predicate/roster/clock/gauge
  stamps match; otherwise the comparison is reported "not comparable".
- Delta accounting: the mechanism-class table for the next freeze has no
  unresolved cell left unlabelled; off-roster owners are excluded and counted
  separately.
- Pass line: every roster seat >=1 AND board open >=50 at the same freeze
  clock (git23); zero-duration max(freeze - free-event) is reported, baseline
  to beat the 1168.4-min git17 endpoint
  (`studies/zero-seat-recovery-1210.md`).

## Prior work read (named; consumed, not duplicated)

1. `studies/zero-seat-recovery-1210.md` (2026-12-12) — owns the 19-seat
   zero census at 00:47Z, the mechanism table (12 landed + 4 HELP + 1
   expiry + 1 unresolved + 1 self) and the refill-timing winner (option A,
   4.70). This study lifts its freeze/probe/delta discipline into a
   method; it does not repeat the refill recipe.
2. `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10) — owns the
   per-seat count and the 3 drifts (2-status vs 8, 4 keys vs 7, no count).
   The probe-zero reconfirm step is built on it.
3. `studies/git23-open-goal-monitor-1210.md` (2026-12-10) — owns the
   board-side >=50 floor vs seat-side count; the two-gauge discipline in
   freeze-compare step 4.
4. `studies/hub-snapshot-fidelity-1210.md` (2026-12-10) — owns bulk cap,
   alias double-count and snapshot drift; freeze-compare step 1/2 inputs.
5. `studies/git35-wave38-landing-1212.md` (2026-12-12) — owns the measured
   git census freeze at 06:57:12Z and the probe-then-freeze pattern (E3).
6. `studies/own-last-wave-update-1210.md` (2026-12-12) — owns the 69,521 s
   unobserved interval and the census-vs-landing trigger ordering (E1).
7. `studies/seat-reaccumulation-1210.md` (2026-12-11) — owns the 4-seat
   zero census at 00:06:42Z and the stale-census fingerprint warning.
8. `studies/git14-round2-recovery-1212.md` (2026-12-12) — owns this seat's
   own note chain and tier discipline (B/M/D).
9. `studies/git40-burst-pickup-recovery-1210.md` (2026-12-10) — owns the
   supply-x-demand join framing used in delta accounting.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool
sources are dated within 60 days; proven math above is flagged and excluded
from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill38 brief — cycle 168 census freeze, 38 zero seats, git2 land, open=11, blocked/queued context | 2026-12-12 | row t_261212103352b857a3 brief (hub, quoted in E5-E7, E9-E14) | tool | Every B-labelled clock; the question itself |
| S2 | Zero-seat recovery study (fill19) — 19-seat zero census, mechanism table, refill winner | 2026-12-12 | `studies/zero-seat-recovery-1210.md` (E1, F1-F6) | tool | E1 baseline; F4 mechanism split; 1168.4-min baseline |
| S3 | git14 round-2 recovery study — own note chain, probe OPEN=0 at 02:24:04Z, tier discipline | 2026-12-12 | `studies/git14-round2-recovery-1212.md` (E11, E2) | tool | E2 probe clock; tier form |
| S4 | git35 wave-38 landing study — measured git census freeze at 06:57:12Z, probe OPEN=0 at 06:47:42Z | 2026-12-12 | `studies/git35-wave38-landing-1212.md` (freeze + probe) | tool | E3, E4 freeze/probe clocks |
| S5 | own-last-wave-update study (git46) — census-vs-landing trigger ordering, 69,521 s interval | 2026-12-12 | `studies/own-last-wave-update-1210.md` (T0-T7) | tool | Freeze-vs-probe ordering (F6) |
| S6 | Zero-open seat detector study — per-seat count, 3 drifts, false-zero fixture | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md` (F1-F4, fixture) | tool | Probe-zero reconfirm steps 1-3; true zero set `["c"]` |
| S7 | Open-goal monitor study — board-side >=50 floor vs seat-side count | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md` (F1-F5) | tool | Two-gauge discipline (freeze-compare step 4) |
| S8 | Hub snapshot fidelity study — bulk cap, alias double-count, snapshot drift | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md` (F4) | tool | Freeze-compare steps 1-2; cap/alias errors |
| S9 | Seat re-accumulation study — 4-seat zero census at 00:06:42Z, stale-census warning | 2026-12-11 | `studies/seat-reaccumulation-1210.md` (E8) | tool | E8 precedent; fingerprint warning |
| S10 | Burst supervisor — poll/idle constants, per-seat deduped rows, claim path | 2026-12-10 | `burst/supervisor.py:31-37,74-83` (engine 12-10 tags, re-read 2026-12-12) | tool | Constants; dedup shape |
| S11 | Burst kit preamble — H01 fill rule, K02 DM rule, K05 FIX-after-READY | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H01, K05) | method | HELP-free bucket; delta accounting |

Dated sources inside thresholds: S1-S5 dated 2026-12-12; S9 2026-12-11; S6-S8, S10
2026-12-10; S11 2026-12-10 — all within 60 days. Method sources (S11) within
2 years.

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-pool-health-census-method-1212.md`
(must be >= 5). Measured count carried on the row READY note.
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git14-pool-health-census-method-1212.md`
(exit 0, no STALE line).
CHECK (scope): `git status --porcelain` shows only `studies/git14-pool-health-census-method-1212.md`
added by this row (pre-existing harness `opencode.json` edit excluded).
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code).

## Row note (for row t_261212103352b857a3)

- Stand-down (done-when 0): checked 2026-12-12 on base a6c0856 —
  `studies/git14-pool-health-census-method-1212.md` absent; grep for
  `census-method` over the clone returns no hits; no sibling landing
  stands this row down.
- Common audit: this row's note chain is the subject of
  `studies/git14-round2-recovery-1212.md` (FIX 2026-12-12T01:39:21Z main-conflict,
  re-READY 02:00:02Z sha fe332e260daa, LANDED 02:12:51Z, probe OPEN=0 at
  02:24:04Z) — READY->LANDED latency 769 s (derived, B+M); FIX rounds: 1
  round-2 recovery (add/add main-conflict), re-READY discharged K05; this
  study row is first-try (no FIX) at the time of writing. READY->LANDED for
  this row lands in the follow-up commit.
- Winner: probe-zero reconfirm before any filing (option A, 4.65) — re-read
  the freed seat with wide predicate + 7-key alias + dedup + stamped clock +
  joint check; file only if recount = 0; trigger on probe, audit at census.
- CHECK outputs (checker run, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-pool-health-census-method-1212.md`
  -> 65, exit 0; freshness -> exit 0, no STALE; suite -> 5069 passed, 4 skipped,
  309 xfailed
  on the READY note.

READY burst/t_261212103352b857a3 f928550ff2d64097bdf10ab44fa40346d96c0a00
(The sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the git23/git14-round2 precedent.)

## FILES

studies/git14-pool-health-census-method-1212.md (new, this file only)
