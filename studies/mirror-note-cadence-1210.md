# BRIEF-MIRROR note cadence: filing-to-mirror-to-claim gaps from row timestamps only

Slug: `mirror-note-cadence-1210` · Study date: 2026-12-11 · Seat: git29 ·
Row: t_261210235729104c0e (SL-GOAL study, fill17 cycle47 replacements).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one study answering the brief's own question - BRIEF-MIRROR note cadence
  from row timestamps ONLY (filing -> mirror -> claim gaps across waves; fill8
  +10 min); no repo diffing. Ranked watcher/feeder implications. Deliverable is
  this one new file; no code, no other study touched.
- BEST: reuse-after-audit, then measure the one thing the predecessors could not.
  git16 (embedded, `tests/test_mirror_sync_cadence.py:75-437`) derived lag by note
  family from code constants and stated plainly that no measured distribution
  exists in-tree (`:186-192`); git25 (`studies/git25-mirror-lag-lessons-1210b.md`)
  re-measured which of git16's steps shipped (none, `:96-104`). The gap this file
  owns is the measured cadence itself: the fill8 wave's filing and mirror
  timestamps, relayed by this row's brief, give one real filing->mirror gap with
  a stated n - and the claim leg is censored, which the recipe must respect
  instead of inventing a number for it.
- DATA: row timestamps only, read 2026-12-11. (1) This row's brief: fill8 filed
  2026-12-10 23:42:26Z, BRIEF-MIRROR notes 2026-12-10 23:52:51-53Z (8 seats:
  git11/14/22/28/30/35/37/49), claims pending at the cycle47 snapshot; landing
  wave 2026-12-10 23:49:23-23:51:54Z (21 landed); READY recount 2026-12-10
  23:52:45Z. (2) This row's own id `t_261210235729104c0e` encodes a derived
  filing time 2026-12-10 23:57:29Z (labelled derived, the encoding every row id
  in `studies/` follows). (3) Negative result verified this session: grep for
  `23:42:26` / `23:52:51` / `BRIEF-MIRROR` in this checkout returns 0 hits - the
  fill8 timestamps exist only as relayed by the brief, so the evidence table
  attributes them to the brief-at-time, never to the tree. No board export,
  `*.jsonl` or `*.csv` is committed (same negative as git16 `:186-192` and git25
  `studies/git25-mirror-lag-lessons-1210b.md:106-109`). Gap arithmetic computed
  2026-12-11, not estimated: mirror gap 625-627 s, mirror spread 2 s.
- PLAN: (1) define the three timestamps (filed, first BRIEF-MIRROR note, first
  claim) and the censoring rule; (2) tabulate every row-timestamp fact the brief
  carries plus this row's derived filing, each labelled measured-relayed or
  derived; (3) compute gaps and spreads with n stated; (4) rank watcher/feeder
  rules scored on lag reduction, cost, board load and measurability; (5) name
  the first builder step with a red-then-green check; (6) checker runs the brief
  CHECK, the freshness tool and the full pytest.
- DONE-10/10: evidence table of row ids + timestamps (or artifact + at-time);
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked recipe
  with the winner first; first step names file + check; `git status` shows only
  this file added; full `python3 -m pytest -q` green with its pass count pasted
  on the READY note. No code edit follows this note, so the note ships inside
  the deliverable (the in-tree precedent, `tests/test_study_freshness_check.py`
  form); `tools/test_study_door.py` named by the kit preamble does not exist in
  this checkout (glob verified 2026-12-11).

## Question

When a fill wave is filed on the board, how long until the BRIEF-MIRROR note
first appears on each row, and how long after that until a seat claims - measured
from the row timestamps themselves, across waves, with no repo diffing? The
brief-mirror note is the first board-visible sign that a filed row carries a
readable brief for its seat (the mirror surface git16 defined for the note
families generally, `tests/test_mirror_sync_cadence.py:126-133`; the content
freshness of that mirror is git5's topic,
`studies/git5-mirror-sync-freshness-1210.md:60-71`, cited not duplicated). The
answer the timestamps force: the mirror arrives as one batched pass per wave
(2 s spread over 8 rows after a 625 s wait), so a watcher that polls faster
buys almost nothing against the batch term, and a feeder that dispatches on
filing alone spends seat turns before any mirror exists to read.

## Prior work read (named, read 2026-12-11 before writing)

1. git16's mirror-sync-cadence study, embedded at
   `tests/test_mirror_sync_cadence.py:75-437` - per-family lag derived from
   constants, four defects (timestamp loss in `notes_of`, newest-note reducer,
   ordering-only gate, unbounded lead default), winner at 4.10 (`:338`). Its
   boundary stops where this file starts: it states no measured
   filing->first-note distribution exists in-tree (`:186-192`) and derives
   everything else. This file does not re-derive the constants; it uses the one
   measured wave the brief relays.
2. git25's mirror-lag lessons, `studies/git25-mirror-lag-lessons-1210b.md` -
   re-measured git16's recipe as unlanded (`:96-104`) and ranked the sane lead
   default first (4.80, `:223`). Reused here for the landing state only; its
   incident costs (654 min brief outage `:113-117`) are prior context, not
   evidence in this file's table, because this row's brief demands row
   timestamps only.
3. git5's brief-mirror freshness study,
   `studies/git5-mirror-sync-freshness-1210.md` - what the mirror *content* is
   and when it goes stale (`:60-71`, `:118-147`). Distinct: this file owns the
   mirror note's *arrival cadence*, git5 owns its content validity.
4. git31's queue-claim latency study, `studies/git31-queue-claim-latency-1210.md`
   - the filing->claim leg, its measurement model `L = claimed_at - filed_at`
   (`:151-159`) and its starvation-clock recipe (`:195-199`). This file supplies
   the missing middle timestamp (filed -> mirror) and splits git31's L into
   filed->mirror + mirror->claim; the claim-leg rules stay git31's.
5. git15's dispatch-snapshot timing (embedded in
   `tests/test_dispatch_snapshot_timing.py`, via git16 `:177-179`) - snapshot
   cadence ownership. Cited for the boundary only.

## Method (row timestamps only)

Three timestamps per row, all from the board row itself or the brief relaying
the board: `filed_at` (row creation), `mirror_at` (first BRIEF-MIRROR note),
`claimed_at` (first claim). Gaps: filing->mirror = `mirror_at - filed_at`;
mirror->claim = `claimed_at - mirror_at`. A row with no claim at snapshot time
is right-censored: its mirror->claim gap is reported as `> snapshot - mirror_at`
or "pending at snapshot", never as a number. Relayed timestamps are labelled
"brief-relayed" with the brief as source, following the fill9 precedent where
LANDED notes were "relayed by this row's brief"
(`tests/test_fill9_landing_recovery_1210.py:108-109`). Derived times (decoded
from a row id) are labelled derived. Synthetic fixture timestamps in `tests/`
are excluded, per git16 `:223-227`. No code constant is used as evidence; the
60 s nap appears below only as prior-work context for what a poller *would*
predict, so the 2 s spread can be judged against it.

## Evidence table (row ids + timestamps, computed 2026-12-11)

| # | Row(s) / wave | Filed (UTC) | First BRIEF-MIRROR note (UTC) | First claim | Filing->mirror gap | Source of timestamps |
|---|---|---|---|---|---|---|
| 1 | fill8 wave, 8 seats (git11/14/22/28/30/35/37/49) | 2026-12-10 23:42:26Z | 2026-12-10 23:52:51Z to 23:52:53Z | pending at cycle47 snapshot (censored) | 625-627 s per row; spread across the wave 2 s | row brief (relayed; 0 in-tree hits, grep 2026-12-11) |
| 2 | landing wave, 21 rows (context wave) | - | - | 21 LANDED 2026-12-10 23:49:23Z to 23:51:54Z (span 151 s) | - | row brief (relayed) |
| 3 | standing READY recount between waves | - | - | 4 READY rows at 2026-12-10 23:52:45Z | - | row brief (relayed) |
| 4 | this row t_261210235729104c0e (fill17, cycle47) | 2026-12-10 23:57:29Z (derived from id) | not in brief (censored at this turn's start) | not in brief (censored) | 276-278 s after the fill8 mirrors | row id (derived); brief for wave membership |

Ordering facts computed from the table (no new timestamps): the fill8 mirror
batch (23:52:51-53Z) landed *after* the landing wave had already run
(23:49:23-23:51:54Z) and 6-8 s after the 23:52:45Z READY recount - so a watcher
snapshotting at the recount necessarily missed the fill8 mirrors by seconds,
and a watcher snapshotting at the landing-wave start missed them by ~3.5 min.
The fill17 filing (derived 23:57:29Z) followed the fill8 mirrors by 276-278 s,
i.e. the next replacement wave was filed before any fill8 claim was recorded.

## Findings

F1. **The mirror arrives as one batched pass per wave, not as per-row polls.**
Across 8 fill8 rows the first BRIEF-MIRROR notes span 2 s (23:52:51-53Z) after
a 625-627 s wait. Any per-row polling process with the in-tree 60 s nap (prior
work context, git31 `studies/git31-queue-claim-latency-1210.md:26-32`) would
spread first sightings over up to a full interval; a 2 s spread is the signature
of a single writer stamping the whole wave in one pass. n = 8 rows, 1 wave -
stated, not inflated.

F2. **The batch period dominates the filing->mirror gap, and this wave's period
is ~10.4 min.** Filing->mirror = 625-627 s (computed). With n = 1 wave this is a
sample, not a distribution: the honest statement is "625 s for fill8", and the
next wave's period is unmeasured until its mirror batch lands. Ranking rules
must therefore trigger on the batch's arrival, not assume its period (recipe
option 1 beats option 3 for exactly this reason).

F3. **The mirror->claim leg is censored in the only measured wave, so no
claim-latency number exists yet.** Fill8 claims were pending at the cycle47
snapshot (`filed -> claim > 625 s + time-to-snapshot`). Splitting git31's
filing->claim L (`studies/git31-queue-claim-latency-1210.md:151-152`) into
filed->mirror (measured here, 625-627 s) + mirror->claim (censored) is the
whole empirical content available; any starvation clock must start at
`mirror_at`, not `filed_at`, or it fires a false alarm on every wave whose
batch period exceeds the threshold.

F4. **Waves overlap, so single-snapshot reads undercount by construction.**
The fill8 mirrors landed after the landing wave (row 2) finished and after the
READY recount (row 3) - three board states within ~4 min, each missing the
next. A watcher that snapshots on a fixed cadence reads whichever state its
phase hits; the error is not noise but whole waves (8 rows = the entire fill8
wave) appearing or vanishing between snapshots minutes apart. This is the
timestamp-side view of the snapshot-fidelity problem git41's fill17 study owns
from the hub side; the cadence implication here is trigger-on-batch, not
poll-faster.

F5. **A faster watcher poll buys at most the poll interval, against a 625 s
batch term.** Derived polling arithmetic (proven math, any age, flagged and
excluded from the Sources count): for interval P and uniform filing instant,
mean wait P/2, worst P. Cutting a watcher from 60 s to 15 s cuts worst-case
*watcher* delay by 45 s while the measured batch wait stays 625 s - a 7%
gain for 4x the board load (the same load arithmetic git16 recorded,
`tests/test_mirror_sync_cadence.py:245-253`, reused as prior work). The batch
term is two orders of magnitude above the poll term; cadence is not the lever.

F6. **Dispatch-on-filing spends seat turns before any mirror exists.** Between
23:42:26Z and 23:52:51Z no fill8 row carried a mirror note; a feeder
dispatching seats on filing alone would burn a turn budget per seat reading a
row whose brief is not yet mirrored - the placement failure git25 priced at
654 min when it persisted (`studies/git25-mirror-lag-lessons-1210b.md:113-117`,
prior context). The cadence evidence here says the gap is normally ~10 min,
not ~11 h, but it is never zero, so the feeder gate belongs on the mirror note.

## Ranked recipe for watcher and feeder (scored; winner named)

Weights: lag reduction 0.40, cost/risk 0.30, board load 0.10, measurability
0.20. Scores 1-5, justified by F1-F6 above - note option 1 also carries the
timestamp-preservation step git25 ranked second (`:224`) because without `at`
kept per note no row-timestamp cadence is computable at all (git16 defect 1,
`tests/test_mirror_sync_cadence.py:268-275`, still unlanded per git25 `:98`).

| Rank | Option | Lag | Cost | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Trigger-on-first-mirror watcher**: keep `at` on every note; a watcher polls cheaply (60 s nap) for the first BRIEF-MIRROR note of a wave, then takes ONE full board snapshot immediately (F1: the batch lands within seconds, 2 s spread) and records filed/mirror/claim per row | 5 | 4 | 5 | 5 | **4.70** |
| 2 | **Mirror-gated feeder**: dispatch a seat only after its row's BRIEF-MIRROR note exists; start any starvation clock at `mirror_at`, not `filed_at` (F3, F6) | 4 | 5 | 5 | 4 | **4.40** |
| 3 | Batch-aligned periodic watcher: poll at the observed batch period (~625 s, n=1 wave) +10 s epsilon, back off between batches | 3 | 5 | 4 | 3 | **3.70** |
| 4 (REJECTED) | Blind watcher cadence cut 60 s -> 15 s with no trigger: 4x board load for <=45 s against a 625 s batch term (F5) | 2 | 4 | 1 | 2 | **2.30** |

Winner: option 1, with option 2 filed alongside it (they gate different actors:
the watcher reads, the feeder dispatches). Option 3 loses to option 1 because
its period rests on n = 1 wave (F2) - align to the *event*, not the *estimate*.
Option 4 is rejected on F5's arithmetic.

Measurable check for the winner (DONE WHEN for its builder row): a fake-hub
test with filed 2026-12-10T23:42:26Z and mirror notes at 23:52:51Z/23:52:53Z
asserts (a) filing->mirror computes 625 s / 627 s per row, (b) the watcher
snapshots exactly once per wave within 5 s of the first mirror note of the
batch, and (c) a row with no claim is reported censored, never as 0.

## First executable builder step (option 1, as its own row)

- File: `superleader/fleet_aging.py` - add a first-note-per-family reducer
  beside the newest-note reducer at `:215-238` (git16 defect 2), computing
  filing->mirror and mirror->claim from the `at` values the board already
  carries; and `burst/supervisor.py:101-105` (`notes_of`) keeps `at` so the
  burst lane produces the same numbers (git16 defect 1). No new poller, no
  interval change.
- Red first, then green: add `tests/test_mirror_cadence_gaps.py` with the
  fill8 timestamps from the evidence table as fixtures (labelled brief-relayed
  in the test docstring). On current code the reducer does not exist: the test
  fails red. Land the reducer: it passes green. Paste both outputs on the row.
- Check: `python3 -m pytest tests/test_mirror_cadence_gaps.py -q`, then
  `python3 -m pytest -q` full.

## Sources

Age classes per the brief: tool/data sources dated after 2026-10-12 (60 days);
method sources dated after 2024-12-11 (2 years); proven math flagged in prose
and deliberately not counted here. Reference date: 2026-12-11 (the Study date
line). Relayed board timestamps inside the predecessor studies keep the dates
of those studies; the fill8 timestamps themselves are carried by the row brief
of 2026-12-10 and are attributed there in the evidence table.

- tool: this row's brief - fill8 filed/mirror timestamps, cycle47 claim-pending snapshot, landing-wave and READY-recount times - 2026-12-10 - row t_261210235729104c0e brief (relayed; 0 in-tree hits, grep 2026-12-11)
- tool: git16 embedded mirror-sync-cadence study - per-family lag derivation, timestamp-loss defects, no-measured-distribution statement - 2026-12-10 - `tests/test_mirror_sync_cadence.py:75-437` (this repo)
- tool: git25 mirror-lag lessons study - git16 recipe landing state, incidents as prior context - 2026-12-10 - `studies/git25-mirror-lag-lessons-1210b.md:94-109,178-193,216-235` (this repo)
- tool: git5 brief-mirror freshness study - mirror definition (brief body a seat works from), content-vs-cadence boundary - 2026-12-10 - `studies/git5-mirror-sync-freshness-1210.md:1-11,58-71` (this repo)
- tool: git31 queue-claim latency study - filing->claim measurement model split by this file, starvation clock - 2026-12-10 - `studies/git31-queue-claim-latency-1210.md:149-159,195-199` (this repo)
- api: GitHub Actions "Triggering a workflow" - `workflow_dispatch` always creates a run (the feeder's dispatch surface), as cited by git16 - 2026-12-10 - https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (predecessor-carried, `tests/test_mirror_sync_cadence.py:320`)
- method: MDN "HTTP caching" - a stale copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change - 2026-08-14 - https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (predecessor-carried via git25 Sources, `studies/git25-mirror-lag-lessons-1210b.md:209`)

Polling arithmetic (mean wait P/2, worst case P, for a periodic poll) is proven
math, any age, flagged here and excluded from the count above - the same flag
git16 carries at `tests/test_mirror_sync_cadence.py:229-233`.

## CHECK output (measured, not claimed)

Measured 2026-12-11 by the checker sub-agent, pasted here verbatim:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/mirror-note-cadence-1210.md` -> `28`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11
  studies/mirror-note-cadence-1210.md` -> exit 0, no STALE line;
  `studies/mirror-note-cadence-1210.md: dated=12 oldest=2024-12-11
  reference=2026-12-11`. Tool selftest: `selftest: 13 of 13`.
- Full suite: `python3 -m pytest -q` -> exit 0; last line:
  `4204 passed, 4 skipped, 206 xfailed in 157.53s (0:02:37)`.
- Stand-down (Done-when 0): `git log --all --oneline --
  studies/mirror-note-cadence-1210.md` -> empty; no branch tree carried this
  file before this row, so nothing is stood down.
- `git status --porcelain=v1` before commit: the only added file is
  `studies/mirror-note-cadence-1210.md` (`??`); `opencode.json` is the harness
  seat configuration, left uncommitted and not part of this change.
- READY: branch `burst/t_261210235729104c0e`, sha = the tip commit adding this
  file (verify with `git log -1 --oneline` on the branch; the sha cannot be
  embedded in the file it commits without changing itself).

## Row handoff note (for row t_261210235729104c0e)

- STUDY (FIRST-GO): ASKS BRIEF-MIRROR cadence from row timestamps only ->
  ranked watcher/feeder rules. BEST reuse-after-audit (git16 derivation, git25
  landing state, git5 mirror definition, git31 claim leg); the gap measured
  here is the one real filing->mirror wave (fill8, n = 8 rows, 1 wave).
- DATA: filed 2026-12-10 23:42:26Z -> mirrors 23:52:51-53Z (625-627 s, 2 s
  spread, brief-relayed, 0 in-tree hits); claims censored at cycle47; this
  row's derived filing 2026-12-10 23:57:29Z. No number invented.
- First executable builder step: first-note-per-family reducer in
  `superleader/fleet_aging.py:215-238` + keep `at` in
  `burst/supervisor.py:101-105`, red-then-green via
  `tests/test_mirror_cadence_gaps.py` using the fill8 timestamps as fixtures.
- Only file changed: `studies/mirror-note-cadence-1210.md` (new). The
  `opencode.json` modification in the worktree is harness seat configuration,
  left uncommitted, not this row's work.

## FILES

studies/mirror-note-cadence-1210.md (new)
