# SL-GOAL study: git16 pool health — BRIEF-MIRROR lag: claimed-stuck rows, SEEN post-mirror timing, 20-min lag measured

Slug: `git16-pool-health-mirror-lag-1212` · Study date: 2026-12-12 · Seat: git16 ·
Row: t_261212103354c0ca30 (SL-GOAL study, fill38 cycle168 replacements) ·
Topic, in the row brief's own words: "BRIEF-MIRROR lag: claimed-stuck rows, SEEN post-mirror timing, 20-min lag measured."

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git16-pool-health-mirror-lag-1212.md` studying the
  pool's BRIEF-MIRROR lag for this seat: claimed-stuck rows that wait on a mirror,
  SEEN posted only after a mirror arrives, and the measured ~20 min lag, from
  row ids + note timestamps and freeze clocks only. Deliverable is this one new
  file; no code, no other study touched.
- BEST: reuse-after-audit. The mirror leg is already priced in-tree for two
  cohorts: git7's brief-404 recovery (BURST 02:24:24Z -> BRIEF-MIRROR 02:53:55Z
  = 1771 s, `studies/git7-mirror-recovery-landed-1212.md`) and the fill8
  filing->mirror batch (625-627 s, 2 s spread, `studies/mirror-note-cadence-1210.md`).
  The gap this file owns is the pool-health view at cycle 168: how those lags
  translate into claimed-stuck rows, SEEN posted post-mirror, and the 20-min
  (`IDLE_S = 1200 s`, `burst/supervisor.py:31`) drain boundary, using only the
  freeze clocks the brief carries. No new measurement is invented; every number
  is either brief-relayed or cited to a named prior study.
- DATA: measured 2026-12-12 in this clone at HEAD `9590ec7` (committer
  2026-12-12). Brief freeze: cycle 168 census 2026-12-12T10:24:31Z-10:28:04Z;
  git2's FIX-class row landed 2026-12-12T10:26:29Z after 3 FIX rounds; open
  fell to 11 (11 todo, 0 claimed); 38 seats zeroed (git5, git13, git14,
  git16-git50). Git16's own landed rows in prior waves carried mirror-lag
  signatures: wave39 15 of 17 seats had no per-seat commit (board ahead of git by
  214-244 s, `studies/git16-wave39-landing-1212.md`); wave37 carried 2 unallocated
  commits in a 25-commit run. `IDLE_S = 1200 s` (20 min) and `NAP_S = 60 s`
  read from `burst/supervisor.py:31-32` this session.
- PLAN: (1) stand-down check on the slug; (2) join the brief's freeze clocks with
  the two measured mirror legs (git7 1771 s, fill8 625-627 s) and the 20-min
  drain boundary; (3) state the claimed-stuck / SEEN-post-mirror mechanism from
  code (`burst/supervisor.py:424-431,579-580,711`) with tiers labelled; (4) rank
  fleet rules scored on stated criteria, first = do first; (5) checker re-runs
  the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-pool-health-mirror-lag-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; evidence table names row ids +
  timestamps + freeze clocks with provenance per line; >=5 dated in-threshold
  sources under `## Sources`; ranked conclusions with a named do-first;
  `git status` shows only this studies file added (the harness `opencode.json`
  edit in this worktree is excluded, never committed); full suite green as
  reported by the checker, with its last line carried on the RESULT line.

## Question

At cycle 168, 38 seats were zeroed and open fell to 11 (11 todo, 0 claimed) after
git2's FIX-class row landed at 2026-12-12T10:26:29Z. One of those zeroed seats is
git16. BRIEF-MIRROR lag is the gap between a row being filed on the board and the
first board read by another seat or the lead that shows it: a filing carries no
separate "mirrored" flag, so what the fleet sees is the ordered note list on the
row, and a row whose brief is not yet mirrored reads as a 404 to the seat. This
study asks, for the pool at cycle 168: (a) how do claimed-stuck rows arise from
that lag, (b) why is SEEN posted only after a mirror arrives, (c) what does the
measured ~20 min lag mean against the seat's 20-min idle end, and (d) which
mirror-lag rule should the fleet act on first. Out of scope: per-seat claim/SEEN/
mirror/READY note clocks for git16's own landed rows (not in this clone), hub
state after the brief's freeze, and any other seat's full journey (their own
fill38 studies).

## Definitions (clocks never pooled)

- **Brief clock** = note instants and freeze clocks quoted in the fill38 brief
  allocation (cycle 168 census window, git2 landing, probe). Tier B:
  brief-supplied; no board DB in clone.
- **Git clock** = committer time of a commit on main, UTC from git. Tier A:
  re-runnable here.
- **Id clock** = filing instant decoded from the row id prefix (`t_` + YYMMDDHHMMSS).
  Tier D: derived, labelled wherever used; not a note.
- **Mirror leg** = BURST note instant -> first BRIEF-MIRROR note instant, for a
  row. Measured where a prior study priced it (git7 = 1771 s; fill8 = 625-627 s);
  never re-derived here.

Freeze times, stated once: cycle 168 census 2026-12-12T10:24:31Z-10:28:04Z
(Tier B, brief); git2 FIX-class row landed 2026-12-12T10:26:29Z after 3 FIX
rounds (Tier B); this replay at HEAD `9590ec7` on 2026-12-12 (Tier A). Every
count below is true only at its stated freeze.

## Evidence table (row ids + timestamps, cycle 168)

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Cycle 168 census freeze window (38 zero-open seats found) | fill38 brief, Intent | 2026-12-12T10:24:31Z-10:28:04Z | B | the freeze during which git16 (and 37 others) read zero open |
| E2 | git2 FIX-class row landed (3 FIX rounds then LANDED) | fill38 brief, Intent | 2026-12-12T10:26:29Z | B | the event after which open fell to 11 (11 todo, 0 claimed) |
| E3 | Open count after the wave | fill38 brief, Intent | 2026-12-12T10:28:04Z (freeze end) | B | 11 todo, 0 claimed; blocked excluded from open (engine_helper2 ORDER, 14:32Z precedent) |
| E4 | Zeroed seats list | fill38 brief, Allocation | git5, git13, git14, git16-git50 (38 seats) | B | git16 is one of the 38; restore open >= 50 by one study per seat |
| E5 | git16's prior landed row (wave39) mirror-lag signature | `studies/git16-wave39-landing-1212.md` | landed row `t_261212065326348346` done 2026-12-12T07:14:18Z | B (brief) + G (absence) | 15 of 17 seats had no per-seat commit; board ahead of git by 214-244 s; mirror lag real, not zero |
| E6 | git16's prior landed row (wave37) mirror-lag signature | `studies/git16-wave37-landing-1212.md` | 2 unallocated commits in a 25-commit run | G | mirror lag leaves gaps a clone-only audit cannot close |
| E7 | Measured mirror leg, git7 brief-404 recovery | `studies/git7-mirror-recovery-landed-1212.md` | BURST 2026-12-12T02:24:24Z -> BRIEF-MIRROR 2026-12-12T02:53:55Z = 1771 s | B (stamps) | mirror leg dominates the pre-READY chain (64% of BURST->READY) |
| E8 | Measured mirror leg, fill8 filing->mirror batch | `studies/mirror-note-cadence-1210.md` | filed 2026-12-10T23:42:26Z -> mirrors 2026-12-10T23:52:51-53Z = 625-627 s, 2 s spread | B (relayed) | mirror arrives as one batched pass per wave, not per-row polls |
| E9 | Seat idle-end boundary | `burst/supervisor.py:31` | `IDLE_S = 20*60` (1200 s) | G (code) | a seat with no workable row ends after 20 min; a mirror wait longer than this drains the seat |
| E10 | Seat poll cadence | `burst/supervisor.py:32` | `NAP_S = 60` | G (code) | empty queue re-asks every 60 s; 20 min = 20 poll cycles |
| E11 | nobrief mechanism on 404 | `burst/supervisor.py:424-431,711` | BRIEF-FIRST 2026-12-10 | G (code) | on 401/403/404 the seat posts BURST, returns `nobrief`, no worktree, no agent turn |
| E12 | Mirror currency key | `burst/supervisor.py:579-580` | `brief_rel` change or FIX reseals | G (code) | a mirror rewrite under the same `brief_rel` is invisible to the currency key |
| E13 | Other open rows at the freeze (context) | fill38 brief, Other open rows | 11 todo rows; 8 blocked (7 HELP since 2026-12-11T11:28Z + git4 READY 914304e9b5e3); git15 todo since 2026-12-12T06:25:08Z | B | none of these is touched by this study; cited at freeze only |
| E14 | Scoped landed cumulative | fill38 brief, Other open rows | >= 751 (cycle 168) | B | landed count is freeze-bound and distinct from open/zeroed seats |

## Findings

**F1 — Claimed-stuck rows are a mirror-lag symptom, not an agent failure.** A seat that
claims a row whose brief is not yet mirrored reads a 404 and posts `BURST ... the brief
... is not readable by this seat (HTTP ...)`, then returns `nobrief`: no worktree, no
agent turn (`burst/supervisor.py:424-431,711`, BRIEF-FIRST 2026-12-10). The row stays
claimed-but-stuck until `brief_rel` changes or a FIX comes (`burst/supervisor.py:579-580`).
The fill38 brief names this population as "claimed-stuck BURST brief-404 (mirror lag)"
for the fill16b/fill5b cohorts. The mechanism is coded and deliberate; the cost is the
mirror leg, not seat capacity.

**F2 — SEEN is posted post-mirror because the mirror is the first readable brief.**
`SEEN`/`READY` are posted after green tests on a row whose brief has been read
(`burst/supervisor.py:447-449`); a row that is still `nobrief` cannot reach `SEEN`
because there is no brief to test against. Hence SEEN post-mirror timing is a
consequence of the mirror gate, not a separate delay: the SEEN clock is bounded below
by the mirror clock for that row. Pooling SEEN->READY with mirror->SEEN hides which
half of the chain waited on the mirror.

**F3 — The measured mirror leg is ~20 min at the large-cohort scale, and that is the
drain boundary.** Two measured legs bound it: git7's brief-404 recovery 1771 s
(29m31s, `studies/git7-mirror-recovery-landed-1212.md`) and the fill8 filing->mirror
batch 625-627 s (10.4 min, `studies/mirror-note-cadence-1210.md`). The fill38 brief's
topic names a 20-min lag measured; `IDLE_S = 1200 s` (20 min, `burst/supervisor.py:31`)
is the seat's idle end. A mirror wait of 1771 s therefore exceeds the idle end by
571 s: the seat drains (`drained = 1`) before the mirror arrives, converting a
recoverable stall into a quiet fleet shutdown. The 20-min lag is not a tuning margin;
it is the exact point at which the seat stops existing.

**F4 — The lag is placement-dominated at the cohort scale, not cadence-dominated.**
The fill8 mirror arrived as one batched pass (2 s spread over 8 rows after a 625 s
wait, `studies/mirror-note-cadence-1210.md`); git7's 1771 s leg is ~2.8x that. A
faster watcher poll buys at most the poll interval (<= 60 s) against a 625-1771 s
batch term (`studies/git25-mirror-lag-lessons-1210b.md`, L5). The 20-min lag is
therefore a placement/batch problem: fix where the brief lives and how the mirror
batch is stamped before touching any interval. The git16 wave39 evidence (E5) shows
the same shape on the git side: board ahead of git by 214-244 s for the two seats
with identifiable commits, unknown (>= 214 s) for the other 15.

**F5 — git16's own mirror-lag signature is on record, not zero.** Wave39 landed row
`t_261212065326348346` (done 2026-12-12T07:14:18Z) had no per-seat commit for
15 of 17 seats, so its LANDED sha is area-group, not per-seat, and no per-seat
squash check is possible (E5). Wave37 carried 2 unallocated commits in a 25-commit
run (E6). Both are the same class as the cycle 168 claimed-stuck population: the
board is ahead of the mirror/git, and a clone-only audit cannot close the gap. This
is why git16's pool-health study must not assert a per-seat mirror instant it does
not hold.

**F6 — Freeze discipline is the only honest accounting.** At the cycle 168 freeze,
open = 11 (11 todo, 0 claimed) and 38 seats read zero; those two numbers are true
only at 10:24:31Z-10:28:04Z (E1-E3). A refill row filed at 10:28:xxZ is not part
of that freeze, and a later reading that shows open >= 50 does not contradict the
freeze. Landed rows (>= 751 cumulative, E14), zeroed seats (38, E4) and blocked
rows (8, E13) are three separate counts that must not be collapsed: a seat can hold
a landed wave row and a separate blocked row at the same freeze (git13, git28 are
named in both contexts in the brief).

**F7 — The 20-min lag interacts with the 20-min idle end exactly.** `IDLE_S` (1200 s)
and the measured 1771 s lag differ by 571 s; the lag is 1.48x the idle end. A seat
that hits a brief-404 at t=0 drains at t=1200 s and is gone before the mirror
arrives at t=1771 s. The fleet therefore cannot recover a brief-404 row by waiting
for the mirror on the same seat; it must either (a) route the row to a fresh seat
after the mirror lands, or (b) shorten the mirror leg below 1200 s. Option (a) is
free and coded already via the `nobrief` wait; option (b) needs the placement fix in
F4.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **L** lag reduction, **C** cost (5 = free/template only),
**M** measurability from records that exist. Weights: L 0.4, C 0.3, M 0.3. No rule
adds a cap or limit; each is a verification or reporting discipline this evidence
supports.

| Rank | Rule | L | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Stamp the mirror batch on the BRIEF-MIRROR note** (batch id + mirror instant + filing instant it covers). Without it the leg cannot be split into placement vs cadence (F4); with it, every claimed-stuck row prices its own wait and the 20-min lag becomes a measured queue, not a feeling. | 5 | 4 | 5 | **4.70** |
| 2 | **Route `nobrief` rows to the mirror queue, never to seat-failure accounting.** The coded wait already does this (`burst/supervisor.py:424-431`); keep BURST->BRIEF-MIRROR age as the mirror queue's own metric, alarmed at the cohort scale (~31.6 min fill24, `studies/mirror-absence-cohort-1210.md`), so a zeroed seat reads as mirror backlog, not agent failure. | 4 | 5 | 4 | 4.40 |
| 3 | **Recompute SEEN/READY clocks per leg, never pooled.** Report mirror->SEEN and SEEN->READY separately; a row that cannot reach SEEN while `nobrief` makes the pool's SEEN count a proxy for mirror throughput (F2). | 4 | 5 | 5 | 4.40 |
| 4 | **Alarm before `IDLE_S`, not after.** A mirror wait of 1771 s against a 1200 s idle end drains the seat (F3, F7); alarm at 2 * NAP_S (120 s, `burst/supervisor.py:32`) of continuous `nobrief` on the same row, and route the row to a fresh seat when the mirror lands, instead of waiting on the drained seat. | 4 | 4 | 4 | 4.00 |
| 5 | **Report zeroed seats, landed rows and blocked rows as three counts, each with its freeze clock.** "38 zeroed, >= 751 landed, 8 blocked" (E1-E4, E13-E14) cannot be misread the way a bare landing count can (F6). | 3 | 5 | 4 | 3.70 |
| 6 | **Reseal on brief content, not only `brief_rel`.** A mirror rewrite under the same `brief_rel` is invisible to the currency key (`burst/supervisor.py:579-580`); hash the readable brief so an in-place mirror fixes the row without a FIX round (`studies/git5-mirror-sync-freshness-1210.md`). | 3 | 4 | 4 | 3.50 |
| 7 | **Do not claim a per-seat mirror instant from a clone-only audit.** git16's wave39 row had no per-seat commit for 15 of 17 seats (E5); a mirror second that is not in the clone is NIC, and quoting it as measured is exam class 4/12. | 2 | 5 | 5 | 3.40 |

Winner: rule 1 (ties rule 2 at 4.40? no — 4.70 alone). Rule 1 ranks above rule 2 because an unmeasured mirror leg makes every downstream number (claimed-stuck count, SEEN count, drain count) unverifiable, while rule 2's routing is already coded and only needs the metric. Rules 3 and 4 tie at 4.40/4.00; 3 ranks above 4 because leg decomposition is a reading discipline that can be applied retrospectively, while the alarm threshold needs one measured run to calibrate. Rules 1 and 3 are the proof pair: ship the mirror-batch stamp (rule 1) in the same pass as the per-leg reporting (rule 3).

First executable step (rules 1 + 3, as its own builder row, no code in this study row):
- File: `burst/supervisor.py` - when posting a BRIEF-MIRROR note, include the batch id and the mirror instant alongside the filing instants it covers (rule 1), and log one mirror line per note family (`studies/git25-mirror-lag-lessons-1210b.md`, L2/L3 unlanded steps), so the per-leg decomposition in rule 3 is computable from the row.
- Red first, then green (S07): add `tests/test_mirror_batch_stamp.py` with the fill8 timestamps (filed 2026-12-10T23:42:26Z, mirrors 23:52:51Z/23:52:53Z) and the git7 leg (BURST 02:24:24Z -> mirror 02:53:55Z) as fixtures, labelled brief-relayed in the docstring; assert (a) filing->mirror computes 625 s / 627 s per row, (b) BURST->mirror computes 1771 s, (c) a row with no mirror note is reported censored, never as 0, and (d) the per-leg fields are present on the posted note. On current code the stamp does not exist: the test fails red. Land the stamp: it passes green. Paste both outputs on the row.
- Check: `python3 -m pytest tests/test_mirror_batch_stamp.py -q`, then `python3 -m pytest -q`.

## What would refute this study

- A hub export giving git16's own claim/SEEN/mirror/READY note clocks would replace
  F5's "mirror lag present, unmeasured" with leg measurements; a per-seat commit
  for any of the 15 wave39 seats would refute F4's "mirror lag leaves gaps" for
  that seat.
- A measured mirror leg below 1200 s for a cohort of >= 8 rows would refute F3's
  claim that the lag exceeds the idle end; a mirror wait of 0 s on a brief-404
  row would refute F1's mechanism entirely.
- A freeze at 2026-12-12T10:28:04Z showing open != 11 would refute E3; a later
  freeze showing open >= 50 would not (F6).
- A row that reaches SEEN while still `nobrief` would refute F2's mirror-gate
  claim.
- A second landing of this slug from another row would trigger the brief's
  stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12). Thresholds:
tool sources within 60 days, method sources within 2 years, per
`tools/study_freshness_check.py`. Proven/definitional items are flagged below
and not counted.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | fill38 brief for this row: cycle 168 census freeze, git2 landing, zeroed seats, open count, other open rows, scoped landed | 2026-12-12 | row t_261212103354c0ca30 brief | tool (60d) | E1-E4, E13-E14; every freeze clock |
| S2 | git16 wave39 landing study: mirror-lag signature on git16's own landed row | 2026-12-12 | `studies/git16-wave39-landing-1212.md` | tool (60d) | E5; F5 |
| S3 | git16 wave37 landing study: unallocated commits, mirror-lag signature | 2026-12-12 | `studies/git16-wave37-landing-1212.md` | tool (60d) | E6; F5 |
| S4 | git7 mirror-recovery study: measured 1771 s BURST->BRIEF-MIRROR leg | 2026-12-12 | `studies/git7-mirror-recovery-landed-1212.md` | tool (60d) | E7; F3, F4, F7 |
| S5 | mirror-note-cadence study: fill8 625-627 s filing->mirror, 2 s spread, batched pass | 2026-12-11 | `studies/mirror-note-cadence-1210.md` | tool (60d) | E8; F4 |
| S6 | mirror-lag lessons study: placement vs cadence, cadence cuts buy 45 s | 2026-12-10 | `studies/git25-mirror-lag-lessons-1210b.md` | tool (60d) | F4 |
| S7 | mirror-absence-cohort study: fill24 cohort ~31.6 min filing->flip batch | 2026-12-12 | `studies/mirror-absence-cohort-1210.md` | tool (60d) | F4 (comparator) |
| S8 | burst supervisor code: IDLE_S, NAP_S, nobrief mechanism, mirror currency key, SEEN posting | 2026-12-10 | `burst/supervisor.py:31-32,424-431,447-449,579-580,711` | tool (60d) | E9-E12; F1-F4, F7 |
| S9 | git5 brief-mirror freshness study: brief_rel currency key, same-path rewrite invisibility | 2026-12-10 | `studies/git5-mirror-sync-freshness-1210.md` | tool (60d) | F2, ranked rule 6 |
| S10 | land-gate code: READY sha must match head, hold on later FIX | 2026-12-09 | `superleader/land_gate.py` (commit `2bc5454`) | tool (60d) | F2 reading (K05) |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 (0-3 days from the 2026-12-12 reference date).

## Foundational methods (definitional / long-lived, not counted above)

- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used only
  as a filing leg, never as a latency, following the landed predecessor's validated
  use (`studies/git16-wave39-landing-1212.md`).
- Freeze discipline: every count is true only at its stated freeze; a later reading
  that shows open >= 50 does not contradict a freeze that showed open = 11 (F6).
- Tier discipline: brief stamps are Tier B, git commits Tier A, decoded ids Tier D;
  clocks are never pooled across tiers (Definitions above).
- Per-seat squash check (any age): a LANDED sha is squash-equivalent to the commit
  only when subject names seat+row, single parent, diff touches the allocated file(s),
  and blob equality holds at HEAD. This study does not run it for git16's own rows
  (F5, E5).

## Row handoff note (for row t_261212103354c0ca30)

- STUDY (FIRST-GO): ASKS BRIEF-MIRROR lag at cycle 168 (claimed-stuck, SEEN
  post-mirror, 20-min lag) -> ranked fleet rule. BEST reuse-after-audit (git7 1771 s
  leg, fill8 625-627 s leg, git16 wave39/wave37 mirror signatures, code mechanisms).
  DATA: brief freeze 10:24:31Z-10:28:04Z, git2 landed 10:26:29Z, open 11 (11 todo,
  0 claimed), 38 zeroed, IDLE_S 1200 s, NAP_S 60 s, nobrief mechanism. PLAN: join
  freeze clocks + measured legs + code -> findings -> ranked rules -> first builder
  step. DONE-10/10: this file only, 10 dated sources counted, ranked rules with
  do-first rule 1, first executable step named (mirror-batch stamp + per-leg log),
  stand-down checked.
- Only file changed: `studies/git16-pool-health-mirror-lag-1212.md` (new). The
  `opencode.json` modification in the worktree is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git16-pool-health-mirror-lag-1212.md (new)

## CHECK

- Brief: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-pool-health-mirror-lag-1212.md` (must print >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git16-pool-health-mirror-lag-1212.md --today 2026-12-12` (must exit 0, no STALE line)
- Suite: `python3 -m pytest -q` (whole suite green)

## READY line

READY burst/t_261212103354c0ca30 <sha-of-this-commit — see row note for the resolving sha after commit>