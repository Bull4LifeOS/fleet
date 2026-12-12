# git30 pool health: cycle 168 landing wave 09:47:19Z-09:47:58Z (18 rows, min/max done_at, scoped delta +25) — READY→LANDED not computable

Slug: `git30-pool-health-landing-wave-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_261212103418b6c5a3

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-pool-health-landing-wave-1212.md` auditing
  the cycle 168 landing wave at 2026-12-12T09:47:19Z-09:47:58Z (18 rows,
  min/max done_at, scoped delta +25): the wave's row-note chain for this seat
  (none in clone), READY→LANDED latency, first-try or FIX-rounds, brief-404/
  mirror lag if any, then ≥5 dated sources and a ranked fleet lesson
  (first = do first). Stand-down first if the same file landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies
  (`studies/git30-wave38-landing-1212.md`, `studies/git32-drain18-landing-1212.md`):
  keep hub LANDED time, committer time and the row-id-derived clock in
  separate columns, mark every hub figure brief-supplied (B) where the clone
  holds no board DB, and state unknowns plainly. The allocated carrier is this
  file itself (new).
- DATA: Measured in this clone 2026-12-12: `git log --all` committer times
  for 2026-12-12 (nearest cluster 04:43:03Z-04:45:11Z is a different wave,
  15 commits, fill17b labels); stand-down checks (target slug absent: no file,
  `git log --all -- studies/git30-pool-health-landing-wave-1212.md` empty).
  Brief-supplied (B): cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z,
  landing wave 2026-12-12T09:47:19Z-09:47:58Z (18 rows), scoped delta +25,
  scoped landed >=751 cumulative, +18 this cycle, 11 todo / 0 claimed open,
  HELP-blocked 7 since 2026-12-11T11:28Z, git4 READY 914304e9b5e3 at
  12:44:28Z. No board DB in clone (`.superleader/` gitignored): no SEEN/BURST/
  mirror/READY timestamps for this row exist in-tree, so READY→LANDED latency
  is reported as not computable, never proxied silently.
- PLAN: (1) stand-down slug check; (2) tabulate this row's chain with
  unknowns stated; (3) tabulate the wave aggregate and the scoped-landed
  accounting with freezes stated; (4) attempt git-side identification and
  report the result; (5) rank the fleet lesson. DONE-10/10 decides.
- DONE-10/10: only `studies/git30-pool-health-landing-wave-1212.md` added
  (`git status` shows only that file plus the pre-existing harness config edit,
  which is reverted, never committed); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file; ≥5 dated Sources
  inside threshold (freshness checker exit 0); evidence tables carry row ids,
  shas and timestamps with freezes stated; ranked conclusion with rule 1 = do
  first; full suite `python3 -m pytest -q` green, pass count on the RESULT line;
  READY note (branch/sha + CHECK output) on the row.

## Question

For the cycle 168 landing wave at 2026-12-12T09:47:19Z-09:47:58Z
(18 rows, min/max done_at, scoped delta +25): what do the in-clone and
brief-supplied facts actually prove — note chain for this seat, READY→LANDED
latency, first-try status, mirror state, and the scoped landed total
(>=751 cumulative, +18 this cycle) — and what is the one fleet check that
would have caught a delivery or accounting anomaly before the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_261212103418b6c5a3` | brief allocation 2026-12-12 (B); this worktree branch `burst/t_261212103418b6c5a3` |
| Row-id-derived instant | 2026-12-12T10:34:18Z | derived from the id digits (`261212`+`103418`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | no board DB in clone (`.gitignore` excludes `.superleader/`); brief names brief-404 only for the claimed-pool BURST rows (B, E4), not for this row |
| READY at/by | not in clone | no READY instant anywhere in this clone for this row; hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | none yet for this row | this study is the row's deliverable; no `git log --all --grep=t_261212103418b6c5a3` hit exists at measurement time (measured 2026-12-12) |
| First-try? | unknown | no in-repo commit under this row id; hub FIX state unknowable from this clone |
| Brief-404 / mirror lag for this seat | unknown | no in-clone evidence either way; the brief names brief-404 only for the claimed-pool BURST rows (B, E4). For this row that state is **unknown**, not "none" |
| Proxy clocks (derived, not READY latency) | row-id→now only | the row-id-derived instant is the only clock available; never quoted as READY→LANDED |

### E2 — The cycle 168 landing wave (brief-supplied, B)

| Field | Value | Source / clock |
|---|---|---|
| Wave window (done_at) | 2026-12-12T09:47:19Z – 2026-12-12T09:47:58Z | brief allocation 2026-12-12 (B); min done_at = 09:47:19Z, max done_at = 09:47:58Z |
| Span | 39 s | recomputed from the window bounds above (B) |
| Row count | 18 | brief allocation 2026-12-12 (B) |
| Scoped delta | +25 | brief allocation 2026-12-12 (B) |
| Freeze (census) | 2026-12-12T10:24:31Z – 10:28:04Z | brief (B); the wave precedes the freeze by 36 min 33 s – 40 min 45 s |
| Measurement HEAD | 2026-12-12T05:24:40Z (committer, local) / 10:42Z (UTC) | measured `git log origin/main` 2026-12-12; the wave is inside the clone's reach but no git block matches it (E5) |

The brief gives the window and the count only; it does not name the 18 row ids or
their per-row done_at. Those are not invented here. Min/max done_at are taken as
the window bounds, which is what the brief's "min/max done_at" phrasing denotes.

### E3 — Scoped landed accounting (brief-supplied, B; sibling git31 owns the audit)

| Field | Value | Source / clock |
|---|---|---|
| Scoped landed (cumulative) | >=751 | brief, cycle 168 (B) |
| Scoped landed (this cycle) | +18 | brief, cycle 168 (B); equals the wave row count in E2 |
| Double-count | none claimed | brief, cycle 168 (B) |
| Open seats after cycle | 11 (11 todo, 0 claimed) | brief, cycle 168 (B) |
| Zeroed seats restored | 38 (git5, git13, git14, git16-git50) | brief, cycle 168 (B) |
| Reconciliation note | the wave row count (18) equals this cycle's scoped delta (+18), while the wave's own scoped delta is stated as +25 (E2). The two brief figures are not reconciled by the brief; the +7 difference is not explained in-clone and is flagged, not resolved | observation on brief figures (B) — no number invented |

### E4 — Other open rows at the 10:24:31Z-10:28:04Z freeze (brief-supplied, B)

| State | Count / detail | Source / clock |
|---|---|---|
| Todo rows | 11 across git1/3/4/6-12/15 (pickup lag; some may be claimed by read time) | brief (B) |
| Blocked rows | 8: 7 HELP (git13/21/28/29/41/5/6, blocked since 2026-12-11T11:28Z) + 1 READY-flipped (git4, READY 914304e9b5e3 at 2026-12-11T12:44:28Z) | brief (B) |
| git15 row | todo/unclaimed since 2026-12-12T06:25:08Z (resume confirmed, no pickup; runner cadence watch) | brief (B) |
| fill24b | all 24 done (0 todo/claimed/running/blocked) | brief (B) |
| HELP-blocked duration | 7 rows blocked since 2026-12-11T11:28Z, no engine answer at freeze | brief (B) |

### E5 — Git-side identification attempt (measured, 2026-12-12)

Method: replay `git log --all --format='%H %cI %s'` and look for a block of ~18
consecutive first-parent commits whose committer window sits ~150-160 s before
the hub wave (the drain-study identification rule: count + seat set + lag
tightness).

Result: **no git block identifies with this wave.**

- The committer clock has a cluster at 2026-12-12T04:43:03Z-04:45:11Z (15
  commits, 128 s) and then a gap to 04:54:49Z. The 04:43 cluster carries
  fill17b labels (`[fill17b]`) and only 7 `SL-GOAL study ... landing` commits;
  it is a different cohort (fill17b, rows filed ~07:20Z), not this wave's 18.
- There is no cluster at 04:47Z (09:47Z UTC) or anywhere whose count matches 18
  with a tight lag to 09:47:19Z-09:47:58Z. The nearest candidate would need a
  committer window near 09:44:39Z-09:45:18Z (160 s lag), and no such block
  exists in this clone (measured 2026-12-12).
- Consequently the 18 row ids, their per-row done_at, their LANDED shas and their
  committer times for this wave are **not in this clone** and are not invented.
  The wave is treated as hub-side board state (brief-supplied, B) for every
  figure in E2/E3, exactly as the drain studies treat their hub columns.

This is reported as a gap, not smoothed over: a wave with no identifiable git
block cannot be re-derived from `main`, and its count/lag/seat-set checks cannot
be run. That is the honest limit of the in-clone arm.

### E6 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for this seat/row: **not computable** (0 publishable
  READY instants in clone; E1). The only computable figure would be a
  committer→hub lag, and no committer instant exists for this row (E1/E5).
  Quoting any proxy (row-id-derived 10:34:18Z, or the wave bounds) as READY
  latency would manufacture a number the notes do not contain.
- First-try: no in-repo commit under this row id (E1), so "no FIX commit in
  repo" is vacuously true but says nothing about hub FIX notes. Hub-axis
  first-try is **unproven**, stated plainly.
- Mirror/brief-404 state for this seat: **unknown**, not "none" (E1, E4).

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill38, git30 allocation): wave window, count, scoped delta, freezes, other-open rows | 2026-12-12 | row `t_261212103418b6c5a3` brief (hub) | Question, E2, E3, E4, freezes |
| S2 | Cycle 168 census (freeze 10:24:31Z-10:28:04Z): 38 zeroed seats, open 11, scoped landed >=751, +18 this cycle | 2026-12-12 | brief (B) | E2, E3, E4 |
| S3 | Sibling scoped-landed accounting audit (git31, in flight): >=751 cumulative, +18 this cycle, no double-count | 2026-12-12 | brief allocation (B) | E3 |
| S4 | Sibling drain-18 landing study (git32): git-block identification rule (count + seat set + lag tightness), hub==main, READY n=0 | 2026-12-12 | `studies/git32-drain18-landing-1212.md` (local) | E5 method, E6 |
| S5 | git30 wave-38 landing audit (predecessor for this seat): direct delivery 21/21, READY→LANDED uncomputable, three-clock discipline | 2026-12-12 | `studies/git30-wave38-landing-1212.md` (local) | STUDY note, E1 form, E6 |
| S6 | git30 wave-32 landing audit: delivery census, blob equality, interspersed commits | 2026-12-12 | `studies/git30-wave32-landing-1212.md` (local) | E1 form, E5 |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc54545dafc52b8dcfb8b5c059f6798c8f7e28f` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | E1 READY form |
| S8 | Evidence SHA discipline study (three-sha / blob-equality verification form) | 2026-12-11 | commit `66d6aa56cb1e7f10a638b08acb47afe58b083e2e` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | E1 verification form |
| S9 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` | Thresholds, CHECK discipline |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool class at the
2026-12-12 study date. Hub LANDED instants and wave figures are brief-supplied (B)
in the tables, not in-tree sources; committer times, shas, paths and blob equality
are measured in this clone where stated (E5).

## Findings: ranked fleet lesson (first = do first)

1. **Identify the git block for every wave before quoting its count — do this
   first.** This wave cannot be identified in-clone (E5: no 18-commit block with
   a tight lag to 09:47:19Z-09:47:58Z), so its count (18), min/max done_at and
   scoped delta (+25) are unverifiable here and rest on the brief alone. The
   drain studies (S4) identify their blocks by count + seat set + lag tightness;
   running that same identification at freeze would have flagged this wave as
   "no in-clone block" instead of letting its figures be quoted as measured.
   Cost: one `git log` replay + lag check per wave, run by the leader at freeze.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E1/E6); no committer
   instant exists for the row at all. One `READY <at>` field in the lander note
   makes latency an evidence table instead of a reconstruction per seat.
3. **Reconcile brief figures that disagree before quoting either.** The wave
   row count (18) equals this cycle's scoped delta (+18) while the wave's own
   scoped delta is stated as +25 (E2/E3). The +7 gap is not explained by the
   brief and is not resolved in-clone. A quote that carries both without
   reconciliation (or a single reconciled number) is two claims wearing one
   label. Resolve or drop one before the next quote.
4. **Keep the three clocks separate and report the lag distribution.** Committer
   vs hub vs row-id-derived are different clocks (E1, E5, E6); pooling any pair
   manufactures a rate. Where a git block exists, report committer span, hub
   span and the lag range/median, and label the lag as a sweep artefact, not
   lander speed (S4, S5).
5. **State first-try and mirror state at their proven coverage, and keep blocked
   rows separate from landed seats.** No in-repo commit under this row id means
   "no in-repo FIX round" is vacuous, not evidence (E6); no board DB means this
   seat's brief-404/mirror state is unknown, not "none" (E1). Likewise the 8
   blocked rows at freeze (E4) are separate from the 18 landed rows: a seat
   landing does not clear its other rows.

**Winner: rule 1 first** — it is the only step that turns this wave's
unverifiable-in-clone figures (18 rows, 09:47:19Z-09:47:58Z, +25) into a
flagged gap at freeze time, for the cost of one git-block identification pass
keyed to the wave's count and window, instead of a per-seat audit after the fact.

Honest negatives: per-row ids, done_at, LANDED shas and committer times for the
18 wave rows are absent from this clone (E2/E5); the row-id-derived instant for
this row is labelled derived wherever used (E1); hub wave figures, freezes,
scoped deltas and other-open-row states are brief-supplied (B) and were not
re-measured here (E2-E4); the +7 reconciliation gap between 18 and +25 is
stated, not resolved (E3). Whether any seat's hub note chain contains a FIX
round is unknowable from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-pool-health-landing-wave-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-pool-health-landing-wave-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-pool-health-landing-wave-1212.md` (harness config edit reverted
  before commit, never committed).

## FILES

studies/git30-pool-health-landing-wave-1212.md (new)

## READY line

READY burst/t_261212103418b6c5a3 — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.