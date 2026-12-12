# Drain20-order landing chain (git34): git commit 176e4e3 at wave position 16/25, hub LANDED lag 157 s, hub order = git order on the 17 stated rows (136/136) — and a FIRST-GO drain-order evidence standard

Slug: `git34-drain20-landing-1212` · Date: 2026-12-12 · Seat: git34 · Row: t_2612120133200ac05e
Subject row: t_2612120045443406d3 (`drain20-order-1210`, fill27 git34), landed 2026-12-12T01:27:21Z (brief-supplied)

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/git34-drain20-landing-1212.md (new; this file)

Evidence freeze: hub/board times are brief-supplied (wave window
2026-12-12T01:26:49Z-01:27:42Z for the 25-flip wave; this row's LANDED
2026-12-12T01:27:21Z; leader probe 2026-12-12T01:32:52Z, OPEN=0 for the
seventeen zeroed seats); git measurements are this clone's `--all` /
first-parent history replayed 2026-12-12 at HEAD
`73d19559f212892c985e7a4aca96bf4cb9c04d9e` (committer 2026-12-12T01:52:47Z).
Hub and git clocks are never subtracted per row except where both endpoints
are stated for that row (E1/E2 do exactly that, for the 17 brief-stated rows).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** For seat git34's just-landed row t_2612120045443406d3
  (`drain20-order-1210`, landed 2026-12-12T01:27:21Z): reconstruct its
  note/commit chain from evidence, and state the drain-order evidence
  standard a study must meet to be landable first try. Deliverable: this
  one new study file — evidence table (row id + timestamps), >=5 dated
  sources, ranked conclusion (first = do first). No code. This wave's
  other sixteen zeroed seats, the 26 READY rows awaiting lander verdicts
  at the cycle119 census, and the HELP-blocked rows are context cited at
  freeze time only, not re-studied here.
- **BEST:** Reuse-after-audit. The subject study itself
  (`studies/drain20-order-1210.md`, git34 fill27) already settled the
  drain-20 order computation and its caveats (hub-vs-git 66/66, decisive
  READY n=2, seat +0.505 a cohort artifact, creation-FIFO refuted). This
  study adds only (a) the landing chain of that row in the
  2026-12-12T01:24:19Z-01:25:02Z git wave (25 first-parent commits,
  replayed this run) and (b) the two-clock audit of that wave against
  the brief's hub LANDED times — the same discipline the subject study
  applied to the 2026-12-11 wave, replayed on the wave that landed it.
- **DATA:** Measured 2026-12-12 in this clone at HEAD `73d1955`:
  subject commit `176e4e37860c87f7d66ef4f2438e6c7ec9b235ca`
  (committer 2026-12-12T01:24:44Z, parent `293b3fce8e296569d3718474b5ce2a3d77f8356b`,
  1 file, 420 insertions), wave position 16 of 25 on the first-parent
  chain after `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
  (2026-12-12T00:52:59Z); wave git span 43 s, gaps 1-3 s. Hub LANDED
  2026-12-12T01:27:21Z (brief-supplied) lags the commit by 157 s;
  row-creation decoded from the row-id prefix is 2026-12-12T00:45:44Z
  (filed->commit 2340 s, filed->LANDED 2497 s). On the 17 brief-stated
  hub rows (git positions 9-25 exactly): hub order = git order,
  136/136 concordant, lags 154-160 s. SEEN/READY hub notes are not in
  this clone (board-side) — labelled unknown throughout, never inferred
  from commit times. Stand-down check first: this slug was absent from
  `studies/` before this write (reader glob 2026-12-12: no `*1212*`
  files), so no same file landed first from another row.
- **PLAN:** (1) stand-down check; (2) replay the 25-commit first-parent
  wave and the subject commit's parent/files; (3) pair git committer
  times with the brief's 17 hub LANDED times, compute per-row lags and
  the hub-vs-git concordance with n stated; (4) carry the subject
  study's drain-20 statistics as labelled prior work (never as this
  wave's numbers) and state what this wave does/does not upgrade;
  (5) rank the evidence standards a leader should apply next wave;
  (6) run the brief CHECK and the freshness tool, have the checker
  sub-agent run the full suite, then commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-drain20-landing-1212.md`
  >= 5; `python3 tools/study_freshness_check.py studies/git34-drain20-landing-1212.md`
  exits 0 with no STALE line; evidence tables carry row ids +
  timestamps with git and hub clocks separate; >=5 in-threshold dated
  sources under `## Sources`; ranked conclusion with first = do first;
  full suite green; `git status` shows only this one studies file added
  (the pre-existing harness `opencode.json` edit is present before any
  edit here, excluded, never staged).

## Question

(a) What is the evidence chain — filing, commit, wave position, hub
LANDED — for row t_2612120045443406d3 in the 25-flip wave of
2026-12-12T01:26:49Z-01:27:42Z (hub clock) / 2026-12-12T01:24:19Z-
01:25:02Z (git clock)? (b) What must a drain-order / landing study cite
to be landable first try, ranked for a leader's next wave?

## Prior work read first (this clone, this run)

1. `studies/drain20-order-1210.md` (git34, fill27, 2026-12-12) — the
   subject study: drain-20 wave (hub 2026-12-11T05:18:17Z-05:19:31Z)
   land order vs READY order; hub-vs-git 66/66 on the 12 stated rows,
   seat tau +0.505 shown a cohort artifact, creation tau -0.232 overall,
   decisive-READY usable n=2. Its statistics describe the 2026-12-11
   wave only; this study replays the method on the 2026-12-12 wave and
   imports none of its numbers as this wave's.
2. `tests/test_drain20_composition_1210.py` (git34, fill15, 2026-12-11) —
   drain-20 composition carrier: 20-commit git table (441 s span), hub
   monotonicity, READY-age mix. Read for the E1/E2 table shapes reused
   here.
3. `tests/test_drain18_order_1210.py` (git32, fill17, 2026-12-11) —
   wave-18 twin: seat tau -0.046 overall (the mirror sign), creation
   +0.333 overall / -0.733 inside one cohort. The reason no overall
   seat/creation tau is ever quoted here without its cohort split.
4. `studies/wave-landing-order-1210.md` (git5, 2026-12-11) — batch
   landing order: 0/10 inversions vs main order, seat/creation nulls.
5. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — two-clocks
   discipline: hub LANDED-note times are not land times; committer-time
   clusters define waves. Applied to both waves here.
6. `studies/git8-lander-queue-fairness-1210.md` (git8, 2026-12-10) — the
   queue mechanism (append on enqueue, `pop(0)` dequeue, no enqueue
   clock) and its winner: stamp `enqueued_at`. Inherited, not re-argued.
7. This row's brief (fill17, git34 allocation, 2026-12-12): the 25-flip
   wave window, this row's hub LANDED 2026-12-12T01:27:21Z, and the
   sixteen sibling allocations' hub LANDED times used in E2. Board
   notes themselves are not in this clone.

Gap, stated once: SEEN/READY/enqueue times for the subject row (and the
wave) are board-side and not readable here, so no READY-order statistic
can be computed for 2026-12-12 — exactly the n=2 ceiling the subject
study hit on 2026-12-11. This study computes everything the git+brief
evidence supports and marks the rest unknown.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** concordant vs discordant
  pairs out of n*(n-1)/2; tau = (concordant - discordant) / total.
  n=17 gives 136 pairs; n=25 gives 300 pairs (used only where stated).
- **Two-clocks discipline (via git2, 2026-12-11):** git committer times
  measure the land; hub LANDED-note times measure the note sweep after
  the land. Order may be compared across clocks; spacing may not.
- **Conservation law (flagged, via git8):** one sequential lander has
  the same mean wait under any order — an evidence standard is about
  auditability, not speed.

Replay (all git-side numbers below come from these commands, run this run):

```
git rev-list --reverse --first-parent bdd9f42ca9941f019d472c7411a7e6e1229017ff..698759461
git show -s --format=fuller 176e4e37860c87f7d66ef4f2438e6c7ec9b235ca
git log --all --oneline --grep=drain20-order
```

Row-creation time is decoded from the row-id prefix `t_YYMMDDHHMMSS...`
(e.g. `t_2612120045443406d3` -> 2026-12-12T00:45:44Z). Seat is parsed
from `burst agent gitN` in the commit subject. Git times are converted
to UTC (the log carries -05:00 offsets).

## Evidence

### E1. Subject row chain: t_2612120045443406d3 (git34, drain20-order-1210)

| Step | Clock | Timestamp (UTC) | Evidence |
|---|---|---|---|
| Filed | id prefix (decoded) | 2026-12-12T00:45:44Z | row id `t_2612120045443406d3` |
| Wave base commit on main | git committer | 2026-12-12T00:52:59Z | `bdd9f42ca9941f019d472c7411a7e6e1229017ff` |
| SEEN / READY (hub notes) | hub | unknown | board-side, not in this clone; never inferred |
| Landed commit | git committer | 2026-12-12T01:24:44Z | `176e4e37860c87f7d66ef4f2438e6c7ec9b235ca`, subject carries seat git34 + row id |
| Parent | git | — | `293b3fce8e296569d3718474b5ce2a3d77f8356b` (git37 `wave25-audit-complete-1210`, wave position 15) |
| Files in commit | git | — | `studies/drain20-order-1210.md` only, 420 insertions |
| Hub LANDED | hub (brief-supplied) | 2026-12-12T01:27:21Z | this row's fill17 brief, git34 allocation |
| Filed -> commit | both stated | 2340 s | 2026-12-12T00:45:44Z -> 01:24:44Z |
| Commit -> hub LANDED | both stated | 157 s | 2026-12-12T01:24:44Z -> 01:27:21Z |
| Filed -> hub LANDED | both stated | 2497 s | 2026-12-12T00:45:44Z -> 01:27:21Z |

### E2. The landing wave on both clocks (2026-12-12)

Git clock (measured this run): 25 first-parent commits after the wave
base `bdd9f42`, committer span 2026-12-12T01:24:19Z-01:25:02Z (43 s),
gaps 1,2,1,2,2,1,2,2,2,2,1,2,2,2,1,2,3,1,2,2,2,2,2,2 (median 2 s).
Subject commit is position 16/25. Hub clock (brief-supplied): 25 flips
in 2026-12-12T01:26:49Z-01:27:42Z (53 s). The brief states per-row hub
LANDED times for 17 of the 25 seats — exactly git positions 9-25:

| Hub order | Seat | Git pos /25 | Git commit (UTC) | Hub LANDED (brief) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git35 | 9 | `41db765` 01:24:32Z | 01:27:06Z | 154 |
| 2 | git6 | 10 | `6ac1ded` 01:24:34Z | 01:27:08Z | 154 |
| 3 | git39 | 11 | `fc25496` 01:24:36Z | 01:27:10Z | 154 |
| 4 | git31 | 12 | `6f9253f` 01:24:37Z | 01:27:12Z | 155 |
| 5 | git32 | 13 | `6ba8b74` 01:24:39Z | 01:27:14Z | 155 |
| 6 | git13 | 14 | `8bb5549` 01:24:41Z | 01:27:17Z | 156 |
| 7 | git37 | 15 | `293b3fc` 01:24:43Z | 01:27:19Z | 156 |
| 8 | **git34** | **16** | **`176e4e3` 01:24:44Z** | **01:27:21Z** | **157** |
| 9 | git16 | 17 | `2551481` 01:24:46Z | 01:27:23Z | 157 |
| 10 | git47 | 18 | `9f25d89` 01:24:49Z | 01:27:25Z | 156 |
| 11 | git48 | 19 | `771202b` 01:24:50Z | 01:27:27Z | 157 |
| 12 | git42 | 20 | `e00a22b` 01:24:52Z | 01:27:29Z | 157 |
| 13 | git20 | 21 | `1cd0c6c` 01:24:54Z | 01:27:32Z | 158 |
| 14 | git43 | 22 | `5489719` 01:24:56Z | 01:27:34Z | 158 |
| 15 | git46 | 23 | `80781df` 01:24:58Z | 01:27:38Z | 160 |
| 16 | git44 | 24 | `8e318fc` 01:25:00Z | 01:27:40Z | 160 |
| 17 | git21 | 25 | `6987594` 01:25:02Z | 01:27:42Z | 160 |

Hub-vs-git on these 17: **136/136 concordant, tau +1.000** — the hub
sweep posted LANDED notes in land order. Lags (commit -> hub note) are
154-160 s, near-constant: this wave's sweep trailed the land wave by a
roughly fixed ~157 s, unlike drain-20 on 2026-12-11 where per-row lags
fell monotonically 473 s -> 202 s (subject study E1). Git positions
1-8 (seats git17, git18, git33, git19, git11, git40, git45, git36) have
no per-row hub time stated in this brief; they are bounded by the hub
window 2026-12-12T01:26:49Z-01:27:42Z and their hub order is **not**
assigned here. The subject row's hub rank is therefore stated only as
8/17 within this brief's stated subset (full-wave hub rank unknown),
while its git position is exactly 16/25.

### E3. Drain-order evidence carried from the subject study (2026-12-11 wave, labelled prior work)

| Claim | Drain-20 evidence (2026-12-11) | Status after this wave |
|---|---|---|
| Land order = git order; hub notes preserve it | 66/66 concordant (n=12 stated) | **Strengthened**: 136/136 (n=17) this wave, E2 |
| FIFO by decisive READY/enqueue | consistent, usable n=2 (git11, git26), 1/1 pair | **Unchanged**: no READY times readable here; n stays 2 |
| Seat number predicts land order | tau +0.505 overall, 0.000 inside seats 1-5 — cohort artifact | Unchanged; wave-18 mirror sign (-0.046) still bars it |
| Row-creation FIFO | tau -0.232 overall — refuted | Unchanged |
| FIFO by SEEN | 4/6, legacy counterexample breaks it | Unchanged (no SEEN points here) |

This wave upgrades exactly one claim — hub order equals git land order,
now on 136 checkable pairs — and upgrades nothing about READY, SEEN,
seat, or creation, because this wave's clone-side evidence contains no
such clocks. Quoting the 2026-12-11 statistics as if measured on
2026-12-12 would be the precise failure the subject study's cohort
decomposition warns against.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief t_2612120133200ac05e, fill17 git34 allocation (wave window, LANDED 2026-12-12T01:27:21Z, sibling LANDED times, OPEN=0 probe 2026-12-12T01:32:52Z) | 2026-12-12 | row brief (board-side, not stored in clone) | tool, within 60d |
| 2 | Subject study: drain-20 land order vs READY order (git34 fill27; hub-vs-git 66/66, READY n=2, seat cohort artifact) | 2026-12-12 | studies/drain20-order-1210.md (local) | data, within 60d |
| 3 | This repo: first-parent wave replay + subject commit (`176e4e3`, 25 commits, span/gaps/lags re-measured at HEAD `73d1955`) | 2026-12-12 | `git rev-list --first-parent`, `git show` (local) | tool, within 60d |
| 4 | Drain-20 composition carrier (git34 fill15): 20-commit git table, hub monotonicity, READY-age mix | 2026-12-11 | tests/test_drain20_composition_1210.py (local) | data, within 60d |
| 5 | Wave-18 land order vs READY order (git32 fill17): mirror seat sign, cohort warning | 2026-12-11 | tests/test_drain18_order_1210.py (local) | method, within 2y |
| 6 | Landing order inside batches (git5, 2026-12-11): main-order inversions, seat/creation nulls | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 7 | Lander wave batching (git2): two-clocks discipline, committer-cluster waves | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 8 | Lander queue fairness (git8): FIFO append/pop(0), no enqueue clock, stamp-`enqueued_at` winner | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |

In-threshold dated sources: 8 (tool 2, data 2, method 4). Proven math
(flagged in Method basis, bare years, not counted): Kendall tau 1938,
Spearman rho 1904, Little's law 1961.

## Findings

1. **The subject row's landing is fully chained on the git clock.**
   Filed 2026-12-12T00:45:44Z (row-id prefix), landed as commit
   `176e4e37860c87f7d66ef4f2438e6c7ec9b235ca` at 2026-12-12T01:24:44Z
   on the first-parent chain (parent `293b3fce`, next `2551481b1`),
   carrying exactly its one brief file. The hub LANDED note
   (2026-12-12T01:27:21Z, brief-supplied) lags the commit by 157 s.
   SEEN/READY steps are board-side and unknown here — a chain that
   marks them unknown is landable; a chain that invents them is not.
2. **This wave repeats the two-clocks shape at higher cadence.** Git
   span 43 s (25 commits, median gap 2 s) vs hub span 53 s; per-row
   lags 154-160 s near-constant. Hub spacing is sweep spacing (about
   2 s/note), never land spacing — read waves on the git clock.
3. **Hub order = git land order, now 136/136.** The 17 brief-stated
   rows are git positions 9-25 in identical order on both clocks
   (tau +1.000). Combined with drain-20's 66/66 (2026-12-11), order
   comparison across clocks is safe wherever both sides are stated
   per row; the 8 unstated hub rows here stay unassigned.
4. **Nothing about READY/FIFO is upgraded by this wave.** The subject
   study's decisive-READY test remains n=2 (1/1 pair, the base rate
   under no order), because no enqueue/READY clock is readable in the
   clone. The honest headline for drain-order evidence is unchanged:
   mechanism-consistent, untested at wave scale.
5. **Seat and creation remain refuted predictors.** Drain-20 seat
   +0.505 collapsed to 0.000 inside seats 1-5 (cohort artifact) and
   wave-18 gave the opposite sign; creation-FIFO was -0.232 overall.
   This wave's git positions (git35 pos 9 … git21 pos 25 in the stated
   subset, seats git17-git36 in positions 1-8) again mix filing
   cohorts, so any overall tau computed without a cohort split would
   be an artifact looking for a quota. Refuse both as tie-breaks.

## Ranked conclusion (first = do first)

Criteria: **auditability** (can the next wave be checked from stated
evidence) · **orders nothing falsely** (no predictor refuted above is
used) · **build cost** (smallest diff that closes the n=2 ceiling).

1. **A. Two-clock wave audit with an enqueue stamp (do first).** Every
   wave: publish per-row git position (sha + committer UTC + parent)
   beside hub LANDED (or `unknown`), state n per statistic, split by
   filing cohort before quoting any tau — and land git8's
   `enqueued_at` stamp so READY-order becomes computable at n=25, not
   n=2. This wave's E1/E2 is the audit shape; A makes it routine and
   closes Finding 4's ceiling.
2. **B. Interim leader rule (applies today, zero build):** trust hub
   order only as order evidence where git order is also stated
   (136/136 here, 66/66 on drain-20); measure all spacing/timing on
   the git clock; treat a FIX->re-READY row's late position as
   re-enqueue, expected; refuse seat/SEEN/creation rankings.
3. **C. Complete the hub table per wave** (READY/SEEN/LANDED per row,
   n/n stated, `unknown` where unstated). Removes the subset ceiling
   (this wave: 17/25 hub rows stated) but alone still records sweep
   times, so it ranks below A.
4. **D. Predict order by seat number** — refuted twice (Finding 5);
   named only to be refused.
5. **E. Predict order by row-creation FIFO** — refuted overall on
   drain-20 (-0.232); named only to be refused.

**Winner: A, with B in force until A lands.** First builder step: the
test git8's spec already names (`tests/test_landing_queue_order.py`):
enqueue stamps `enqueued_at`, `list()` order is
`(enqueued_at, row, branch)`, re-READY gets a fresh enqueue sequence —
then the per-wave audit above runs as a one-command check whose red
case is an unexplained inversion of enqueue order. A study citing
evidence in E1/E2 shape (row id + sha + both clocks + n + cohort split
+ freeze time) is landable first try; one quoting an overall tau, an
unstated hub time, or a commit-inferred READY time is not.

## Honest negatives

- SEEN/READY/enqueue times for the subject row are not in this clone;
  the chain's hub steps before LANDED are `unknown`, and the
  commit->LANDED lag (157 s) is not a READY->land wait.
- Per-row hub LANDED times are brief-stated for 17 of 25 seats.
  Positions 1-8 are git-order positions only; their hub times are
  bounded by the window 2026-12-12T01:26:49Z-01:27:42Z, never
  assigned. The subject row's full-wave hub rank is therefore unknown;
  only its 8/17 rank inside the stated subset is claimed.
- Hub times are labelled brief-supplied throughout: the board itself
  was not read back here (`.superleader/` is gitignored; notes are not
  in this clone), so a brief transcription error would move E2's lags
  but not the git-side chain or the 136/136 order result, which is
  robust to any uniform hub-clock shift.
- Row-creation is decoded from the row-id prefix (the filing second),
  not a board field read back here.
- Drain-20 statistics in E3 are the subject study's measurements of
  the 2026-12-11 wave, carried as prior work; only the 136/136 and
  lag figures are this wave's, computed this run.

## Check

- Brief CHECK (must be >= 5): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-drain20-landing-1212.md` -> output recorded in the row READY note and commit message.
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/git34-drain20-landing-1212.md`
- Full suite (whole suite):
  `python3 -m pytest -q` (run via the checker sub-agent; result recorded in the row READY note).
- Stand-down: slug absent from `studies/` before this write (verified 2026-12-12; no `*1212*` files at HEAD `73d1955`).
- Diff: `git status` shows only this studies file added (pre-existing harness `opencode.json` edit present before any edit here, excluded, never staged).

## FILES

studies/git34-drain20-landing-1212.md (new)
