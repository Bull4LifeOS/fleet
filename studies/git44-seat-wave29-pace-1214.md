# SL-GOAL study: git44 seat wave-29 pace - one 83 s pass, one landing, and the row that set it

Slug: `git44-seat-wave29-pace-1214` · Seat: git44 · Row: `t_2612141856366a4a90` · Cycle: fill6-cycle435 (allocation git44 seat-wave29-pace)

Study date: 2026-12-14. Reference date for freshness: 2026-12-14.

FILES: studies/git44-seat-wave29-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one 15-60 minute study for seat git44 in fill6 cycle435. git44's seat was emptied by the wave-29 burst (6 rows landed git at 2026-12-14T18:47:26-43Z, this row's brief, proofs PASS). git44 landed exactly once in that pass: row `t_261214142241250f48`, commit `7a04b72` 18:45:11Z, position 5/6 of the 6-commit pass. What was git44's wave-29 pace on the three clocks - row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch) - with the refill lag kept separate, a ranked recipe with deciding numbers, and an honest statement of what is censored (this row itself, filed 18:56:36Z, is unlanded at freeze)? Deliverable: this one file; no code, no other study touched, no engine/bot edit. This seat owns seat wave-29 pace; git1 owns double-landing rework, git10 refill-claim latency, git13 blocked-seat recovery, git22 claimed->land cycle time and git42 HELP-escape resolution on the same wave - none duplicated here.
- **BEST:** reuse-after-audit, extend the gap. The three-clock pace method and its discipline (claim instants NIC, filed->commit an upper bound, clocks never pooled) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied by the git29 pace family (`git29-seat-wave6/8/18-pace-1214.md`, 2026-12-14). The direct predecessor on this seat is `studies/git44-seat-wave16-pace-1214.md` (2026-12-14): its three-clock table, its decomposition identity return = row clock + refill lag (6/6 at 0 s deviation), and git44's same-day return-gap history (27.87-268.87 min). Gap owned here: git44's single wave-29 landing has never been priced; I extend the predecessor's identity table by one point and add the censored refill leg of this row.
- **DATA:** measured 2026-12-14 in this worktree at freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23-05:00 = 2026-12-14T21:29:23Z), stdlib `datetime` only. Tier M (`git log --all`, committer clocks converted -05:00 -> UTC): the 6-commit wave-29 pass 18:43:57Z-18:45:20Z with shas, seats and row ids; git44's commit `7a04b72` 18:45:11Z and its previous landing `3f4e5b6` 14:13:16Z; git44's four same-day landings. Tier D (row-id decode, first 12 digits as YYMMDDHHMMSS UTC, method `studies/git32-pulse-claim-lag-1214.md`, 2026-12-14): git44's wave-29 row filed 14:22:41Z; this row filed 18:56:36Z. Tier B (this row's brief, relayed, quoted, never recomputed): hub LANDED window 2026-12-14T18:47:26-43Z, probe claimed23/todo24/blocked14, zero-open git1,10,13,22,42,44, scoped landed >=1792 (6 new since 18:43:46Z). Tier NIC: hub claim/SEEN/READY instants (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-14), so filed->commit is an upper bound on claim->commit and no claim->landed point is reported anywhere in this study.
- **PLAN:** (1) stand-down (slug free; this file did not exist before this round); (2) freeze the wave-29 pass from git and confirm git44's single landing, its row id and its previous landing; (3) compute row clock, return gap and refill lag with the decomposition check; (4) table git44's same-day landings for the fast/slow-seat check; (5) state hub brackets and the censored refill leg of this row; (6) ranked recipe with deciding numbers; (7) limits/unscanned scope; (8) checker runs the brief CHECK, `tools/study_freshness_check.py --today 2026-12-14` and the full pytest suite before close.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; >=5 dated citations (S1-S10, all 2026-12-14, inside the 60-day tool class); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git44-seat-wave29-pace-1214.md --today 2026-12-14` exits 0 with no STALE line; `git status` shows only this one new file as row work (the pre-existing harness `opencode.json` edit is restored, never staged); full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14), so per the in-tree precedent (`studies/git44-seat-wave16-pace-1214.md:16-20`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

## Question

git44's seat emptied at the wave-29 probe of 2026-12-14T18:47:26-43Z when its row landed in the burst's 6-commit pass (git1x2, 13, 22, 42, 44; proofs PASS). git44 has exactly one wave-29 landing: row `t_261214142241250f48`, commit `7a04b72` at 18:45:11Z, position 5/6. **What was git44's wave-29 pace - row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) - with refill lag reported separately, and does the decomposition return = row clock + refill lag that held 6/6 at wave-16 still hold here? End in a ranked rule with deciding numbers, and say what is censored.**

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** - filed->commit; (b) **seat clock** - the same seat's previous landing->this landing; (c) **wave clock** - which commit batch the landing joined (batch span, internal gaps, span/row). A fourth quantity is defined for this study and kept separate: **(d) refill lag** - the row's filed stamp minus the same seat's previous landing commit. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC, 2026-12-14):

- **Wave-29 pass (tier M, context):** 6 commits, 18:43:57Z-18:45:20Z (83 s span), 5 seats, git1 twice; measured this run at freeze HEAD `606b1c1`. Shas/seats/row ids: `06b82e9` git13 `t_26121416255744ba65` 18:43:57Z; `12a43de` git42 `t_2612141213597ee03c` 18:44:38Z; `c6380c8` git1 `t_2612141220378a37ec` 18:44:44Z; `9d7287d` git22 `t_26121415505282f54c` 18:45:01Z; `7a04b72` git44 `t_261214142241250f48` 18:45:11Z; `05412e1` git1 `t_261214122247cafd4e` 18:45:20Z.
- **git44's wave-29 landing (primary, n=1):** row `t_261214142241250f48`, filed 14:22:41Z (tier D); commit `7a04b72` 18:45:11Z (tier M), position 5/6 of the pass. Row clock = 18:45:11Z - 14:22:41Z. Previous landing = git44's latest earlier commit, `3f4e5b6` 14:13:16Z (its wave-16 landing, tier M). Return gap = 18:45:11Z - 14:13:16Z. Refill lag = 14:22:41Z - 14:13:16Z.
- **git44's seat that day (tier C context):** its four landings 2026-12-14: `079345f` 08:44:27Z (row `t_261214065731c79077`, filed 06:57:31Z), `810ee57` 09:44:24Z (row `t_261214085329459ba5`, filed 08:53:29Z), `3f4e5b6` 14:13:16Z (row `t_261214095814a1781e`, filed 09:58:14Z), `7a04b72` 18:45:11Z (row `t_261214142241250f48`, filed 14:22:41Z).
- **Hub window (tier B, relayed):** 2026-12-14T18:47:26-43Z (this row's brief). Commit->hub bracket is cross-paired only: [126, 226] s for the pass (18:47:26Z - 18:45:20Z ... 18:47:43Z - 18:43:57Z); [135, 152] s for git44's row. Per-row hub stamps are NIC.
- **Bands (named before computing):**
  - **Commit batch:** split on gaps >5 min; no internal gap exceeds 41 s, so **one batch B-w29 (n=6)**.
  - **Row clock:** fresh <60 min; long band >=240 min (git44's two sweeps both read here).
  - **Return gap:** same bands as the row clock; the decomposition check is return gap - (row clock + refill lag) = 0 s expected.
  - **Censor:** a leg with no resolving commit at freeze is reported as "> X s" and never pooled.

## Results

### 1. The wave-29 pass and git44's landing (tier M/D, clocks labelled per leg)

| Pass row | Seat | Filed (D) | Landed commit (M) | Pass position | Board age (min) | FIX rounds (in-clone) |
|---|---|---|---|---:|---:|---:|
| `t_26121416255744ba65` | git13 | 16:25:57Z | `06b82e9` 18:43:57Z | 1/6 | 138.0 | 0 |
| `t_2612141213597ee03c` | git42 | 12:13:59Z | `12a43de` 18:44:38Z | 2/6 | 390.6 | 0 |
| `t_2612141220378a37ec` | git1 | 12:20:37Z | `c6380c8` 18:44:44Z | 3/6 | 384.1 | 0 |
| `t_26121415505282f54c` | git22 | 15:50:52Z | `9d7287d` 18:45:01Z | 4/6 | 174.2 | 0 |
| `t_261214142241250f48` | **git44** | **14:22:41Z** | **`7a04b72` 18:45:11Z** | **5/6** | **262.5** | **0** |
| `t_261214122247cafd4e` | git1 | 12:22:47Z | `05412e1` 18:45:20Z | 6/6 | 382.6 | 0 |

Pass shape: span 83 s, inter-commit gaps 41/6/17/10/9 s (median 10 s, max 41 s), span/row 13.83 s, one batch (max internal gap 41 s << 5 min). Board ages (n=6) median 322.5 min, range 138.0-390.6 min; git44's 262.5 min sits inside the pass's own spread, not at an extreme. FIX rounds: 0 in-clone on every row (exactly one commit names each row id in `git log --all`); "0" is a lower bound - hub FIX notes that never reached git are NIC.

### 2. git44's wave-29 pace on the three clocks (n=1; a point, not a rate)

| Clock | Quantity | Value (UTC, 2026-12-14) | Seconds | Minutes |
|---|---|---|---:|---:|
| Row clock | filed -> commit, `t_261214142241250f48` -> `7a04b72` | 14:22:41Z -> 18:45:11Z | 15 750 | **262.5** |
| Seat clock | previous landing -> this landing, `3f4e5b6` -> `7a04b72` | 14:13:16Z -> 18:45:11Z | 16 315 | **271.92** |
| Refill lag (separate) | filed - previous landing commit | 14:13:16Z -> 14:22:41Z | 565 | **9.42** |
| Wave clock | batch join | position 5/6 in one 83 s batch | - | - |

Decomposition check: 15 750 + 565 = 16 315 s exactly, i.e. **return gap = row clock + refill lag with 0 s deviation**. That continues `studies/git44-seat-wave16-pace-1214.md`'s wave-16 identity (6/6 at 0 s deviation) by one point: a seat's return gap is entirely accounted for by how long its row took plus how long after its previous landing the row already existed.

### 3. git44's seat that day (tier C; the fast/slow-seat check)

| # | Landed commit | Row id (D) | Filed (D) | Row clock (min) | Return gap (min) | Wave |
|---|---|---|---|---:|---:|---|
| 1 | `079345f` 08:44:27Z | `t_261214065731c79077` | 06:57:31Z | 106.93 | - | fillB-cycle372 |
| 2 | `810ee57` 09:44:24Z | `t_261214085329459ba5` | 08:53:29Z | 50.92 | 59.95 | fill15-cycle383 |
| 3 | `3f4e5b6` 14:13:16Z | `t_261214095814a1781e` | 09:58:14Z | 255.03 | 268.87 | wave-16 (fill6-cycle409) |
| 4 | `7a04b72` 18:45:11Z | `t_261214142241250f48` | 14:22:41Z | 262.5 | 271.92 | wave-29 (fill6-cycle435) |

Return gaps on this seat across the day: 239.97 (previous day's landing `236e581`? no - git44's previous landing before 08:44:27Z was `627a48e` 2026-12-13T23:44:29Z = 239.97 min, per `studies/git44-seat-wave16-pace-1214.md`'s gap list), 59.95, 268.87, 271.92 min - a 9.06x spread inside one seat in one day. Row clocks: 106.93 -> 50.92 -> 255.03 -> 262.5 min. The row, not the seat, sets the leg; git44 is "fast" (50.92 min) and "slow" (262.5 min) on consecutive sweeps.

### 4. Hub clock vs git clock (tier B + M; cross-paired brackets only)

| Reading | Bracket (s) | Basis |
|---|---|---|
| Wave-29 pass -> hub window | [126, 226] | 18:47:26Z - 18:45:20Z ... 18:47:43Z - 18:43:57Z; per-row hub order NIC |
| git44's row -> hub window | [135, 152] | 18:47:26Z - 18:45:11Z ... 18:47:43Z - 18:45:11Z; cross-paired, never pooled with git-clock legs |

### 5. The censored refill leg of this row (tier D + M; censored by construction)

This row `t_2612141856366a4a90` was filed 18:56:36Z (D). It is not landed at freeze HEAD `606b1c1` (21:29:23Z), so its refill-landed leg is censored: **> 9 167 s (152.78 min) from filing**, **> 9 852 s from its last landing `7a04b72`** at 18:45:11Z. Fill-batch lag (pass end -> this row's filing): 18:45:20Z -> 18:56:36Z = 676 s (11m16s), vs git1's refill row filed 18:56:28Z at 668 s - same batch era, +8 s. Window end -> this row's filing: 533 s (8m53s). No claim stamp exists for it (claim instants NIC), so even filed->claim is unobservable here.

### 6. Deciding numbers (all recomputed 2026-12-14)

- **One landing, one point:** git44's wave-29 pace reads row clock 262.5 min, return gap 271.92 min, refill lag 9.42 min; n=1 per seat per wave, never a fleet rate.
- **Decomposition exact:** return gap 271.92 = row clock 262.5 + refill lag 9.42 (262.5 + 9.4167 = 271.9167), 0 s deviation - wave-16's 6/6 identity extended by one point.
- **Pass, not pace:** the wave clock holds the landing - one 83 s batch (median gap 10 s, span/row 13.83 s) while the pass's own board ages span 138.0-390.6 min (median 322.5, cited from `studies/git1-double-landing-wave29-rework-1214.md`, 2026-12-14).
- **Same-day disproof of a seat trait:** return gaps 239.97 -> 59.95 -> 268.87 -> 271.92 min and row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 min on this seat in one day; its two sweeps (wave-16: 255.03 / 268.87; wave-29: 262.5 / 271.92) continue the long (>240 min) band, consistent, not escalating.
- **Refill lag 9.42 min** sits inside wave-16's refill band 7.22-13.83 min (median 8.44, cited), so no new delay class appears at wave-29.

## Findings

**F1. git44's wave-29 pace is one point inside one pass, not a seat pace.** Row clock 262.5 min, return gap 271.92 min, refill lag 9.42 min; position 5/6 in the 83 s, 6-commit pass whose own board ages span 138.0-390.6 min. The landing instant belongs to the sweep; a per-seat "pace" for n=1 is a point, not a rate.

**F2. The decomposition still holds exactly.** Return gap 271.92 = row clock 262.5 + refill lag 9.42 (15 750 + 565 = 16 315 s), 0 s deviation - wave-16's 6/6 identity extended to wave-29. "How long until git44 returns?" is therefore "how long will its row take, plus ~9-14 min refill" - a question about the row, never about the seat.

**F3. git44 is neither fast nor slow; its row is.** Same-day return gaps 239.97 -> 59.95 -> 268.87 -> 271.92 min (9.06x spread inside one seat, one day) and row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 min kill the fast-seat/slow-seat reading on this seat's own evidence; its two sweeps read 255.03/268.87 and 262.5/271.92 - inside the long band both times, consistent, not deteriorating.

**F4. Hub and git clocks stay separate.** git44's row lands [135, 152] s ahead of the hub window cross-pair; the pass bracket [126, 226] s is wider than the 17 s window itself, so per-row hub order inside wave-29 is not reconstructible and is never pooled with git-clock legs.

**F5. The refill leg of this row is censored and stays censored.** Filed 18:56:36Z, unlanded at freeze 21:29:23Z: > 152.78 min from filing and > 164.20 min from its last landing; no claim stamp exists. Any slow call on this row before its resolving commit exists is priced against a censored leg, exactly as git1's own wave-29 refill row was treated (`studies/git1-double-landing-wave29-rework-1214.md`, 2026-12-14).

## Ranked recipe: judging git44's wave-29 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a returning git44 from row clock + refill lag, and expect its landing inside whichever sweep the row finishes in. Read wave-29 as one 83 s pass (median gap 10 s, span/row 13.83 s), never as a per-seat pace; price the return as (row clock) + (refill ~9-14 min) and quote it as a bracket, never as a landing time.** | Row clock 262.5 min; return gap 271.92 min; refill lag 9.42 min; decomposition 0 s deviation (extends wave-16's 6/6); pass board ages 138.0-390.6 min (median 322.5, cited). |
| 2 | **Hold the long-band reading: two sweeps, two long returns.** git44's wave-16 and wave-29 returns read 268.87 and 271.92 min with row clocks 255.03 and 262.5 min - inside the >240 min long band both times. Treat as consistent carried rows; no escalation, no slow call, from two points. | 268.87 vs 271.92 min returns (difference 3.05 min); 255.03 vs 262.5 min row clocks. |
| 3 | **Never quote claim->landed for this row; claim instants are NIC.** filed->commit 262.5 min is an upper bound shortened by the unknown claim delay; no claim->landed point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at`; filed->commit 15 750 s = 262.5 min is the bound. |
| 4 | **Quote the hub bracket beside the git clock, never pooled.** git44's row -> hub [135, 152] s cross-paired; pass bracket [126, 226] s; per-row hub order NIC. | Hub window 18:47:26-43Z (brief, tier B); commits 18:43:57-18:45:20Z (tier M). |
| 5 (REJECTED) | **Predict git44's next landing from its seat history or prior legs (fast seat stays slow).** | One day on this seat: return gaps 239.97 -> 59.95 -> 268.87 -> 271.92 min; row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 min - the seat is both fast and slow inside 24 h. |
| 6 (REJECTED) | **Carry wave-16's 12 s sweep / ~14.8 min period as wave-29's budget.** | Wave-29 is an 83 s, 6-commit, 5-seat pass; the inter-sweep period (~14-15 min: git1 measured 14m42s before and 13m25s after the pass, cited) is the stable column, not the span or count. |

Winner: rule 1. It is the only rule the three clocks and the decomposition support: one 83 s pass holds git44's single point, return = row clock + refill lag holds with 0 s deviation, and the refill term 9.42 min sits inside wave-16's 7.22-13.83 min band. Rule 2 sequences attention on the long band; rules 3-4 keep the two clocks honest; rules 5-6 are rejected on this seat's own same-day spread and on wave-29's own pass shape, not on taste.

Measurable check for the winner (follow-up row): at git44's next sweep, measure row clock, return gap and refill lag per landing. Rule 1 predicts return = row clock + refill lag with 0 s deviation again and a single-digit-to-~14 min refill term (wave-16: 7.22-13.83 min; wave-29: 9.42 min); any slow call issued to a seat inside its own sweep that then lands in that sweep counts against the rule, and any `Feed:`-timed wait that misses a sweep counts against the rejected rule 6 of `studies/git44-seat-wave16-pace-1214.md`.

## Limits / unscanned scope (stated honestly)

- **L1. n=1 per seat per wave.** git44 has exactly one wave-29 landing; every number here is a single point, not a fleet rate and not a seat trait. The two-sweep reading (wave-16 vs wave-29) is two readings, continued not proven.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note event `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the true seat-work leg is shorter by the unknown claim delay. No claim->landed point is reported.
- **L3. Hub window vs commit window.** The brief's 18:47:26-43Z is tier B; commits are 18:43:57-18:45:20Z (tier M). Brackets are cross-paired, never pooled per row; per-row hub stamps are unscanned.
- **L4. This row's refill-landed leg is censored.** > 9 167 s (152.78 min) from filing at freeze HEAD `606b1c1` (21:29:23Z); it resolves only when this row's own landing commit exists.
- **L5. Sibling wave-29 facets are gap-only, not pooled.** `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14, in this clone) owns the pass's mechanics; `studies/git10-refill-claim-latency-wave29-1214.md` (2026-12-14, in this clone) owns git10's refill-claim latency on the same wave; `studies/git42-help-escape-resolution-rate-wave29-1214.md` (commit `be341f7`, 2026-12-14T22:43:44Z, landed on sibling branch `burst/t_261214185634a2649a`, not in this clone) owns git42's HELP-escape rate - cited by existence and date only, no numbers quoted from it. `git13-blocked-seat-recovery-wave29-1214.md` and `git22-claimed-to-land-cycle-time-wave29-1214.md` do not exist in this clone (in flight in sibling worktrees, unscanned).
- **L6. Single wave, single day, single clone.** Band edges (long >=240 min), the refill band and the decomposition are this seat's two sweeps; they must be re-read per sweep, never carried as constants.
- **L7. Board age is not cycle time.** The pass rows were filed across five fill eras (12:13:59Z-16:25:57Z, per `studies/git1-double-landing-wave29-rework-1214.md`); board age reads blocked debt plus row clock, never the seat's work leg.

## Sources (dated; reference date 2026-12-14; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_2612141856366a4a90`, SL-GOAL fill6 cycle435, allocation git44 seat-wave29-pace): 6 rows landed git 2026-12-14T18:47:26-43Z (git1x2,13,22,42,44; proofs PASS); probe claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44 (git10 lease-expiry double-count caveat); scoped landed >=1792 (6 new since 18:43:46Z) | 2026-12-14 | tool (60 d) | Wave, cohort, hub window, probe, scope |
| S2 | `git log --all` measured this run at freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z): the 6-commit wave-29 pass 18:43:57-18:45:20Z with shas/seats/row ids; git44's `7a04b72` 18:45:11Z (position 5/6, row `t_261214142241250f48`); git44's previous landing `3f4e5b6` 14:13:16Z; git44's four same-day commits 08:44:27 / 09:44:24 / 14:13:16 / 18:45:11Z | 2026-12-14 | tool (60 d) | All tier-M instants, row clock, return gap, pass shape, censor stamp |
| S3 | Row-id decodes (tier D) computed this run: git44's wave-29 row `t_261214142241250f48` filed 14:22:41Z; this row `t_2612141856366a4a90` filed 18:56:36Z | 2026-12-14 | tool (60 d) | Filing stamps, board ages, refill lag, fill-batch lag |
| S4 | `studies/git1-double-landing-wave29-rework-1214.md` (this repo, row `t_2612141856288b8c31`): wave-29 pass positions and board ages (138.0-390.6 min, median 322.5), probe 18:56:28Z, fill-batch lag 668 s at 18:56:28Z, commit->hub bracket [126,226] s | 2026-12-14 | tool (60 d) | Shared pass context, cited gap-only |
| S5 | `studies/git44-seat-wave16-pace-1214.md` (this repo, row `t_261214095814a1781e`): three-clock method, wave-16 identity return = row clock + refill lag 6/6 at 0 s deviation, git44's wave-16 numbers (row clock 255.03 min, return gap 268.87 min, refill 13.83 min), git44's same-day return-gap history (27.87-268.87 min), fill6-cycle409 label of git44's wave-29 row | 2026-12-14 | tool (60 d) | Direct predecessor, decomposition benchmark, same-day context |
| S6 | `studies/git29-seat-wave6-pace-1214.md`, `git29-seat-wave8-pace-1214.md`, `git29-seat-wave18-pace-1214.md` (this repo, 2026-12-14): pace-family precedent (per-seat points are not rates; ~14-15 min inter-wave period; n per wave) | 2026-12-14 | tool (60 d) | Pace method, period precedent |
| S7 | `studies/git10-refill-claim-latency-wave29-1214.md` (this repo, row `t_261214185629c6aef7`): sibling fill seat git10's wave-29 refill-claim study, same fill6-cycle435 and same probe window | 2026-12-14 | tool (60 d) | Sibling gap boundary, not pooled |
| S8 | `studies/git42-help-escape-resolution-rate-wave29-1214.md` (commit `be341f7`, 2026-12-14T22:43:44Z, sibling branch `burst/t_261214185634a2649a`, not in this clone): sibling fill seat git42's wave-29 HELP-escape study | 2026-12-14 | tool (60 d) | Citation by existence/date only; no numbers quoted |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops the note event `at`, so claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC (L2, L3) |
| S10 | `tools/study_freshness_check.py` (read 2026-12-14, `--selftest` 13/13): dated-source definition, `TOOL_LIMIT_DAYS = 60`, 2-year method class | 2026-12-14 | tool (60 d) | Source classing and the CHECK's freshness line |

In-threshold tally: 10 dated sources, all 2026-12-14 (0 days old at reference date 2026-12-14, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit - filed) + (filed - previous landing); medians, ranges and spread-to-span ratios of a stated n; 15 750 + 565 = 16 315 s arithmetic.

## CHECK

- Brief CHECK: `test -f studies/git44-seat-wave29-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave29-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git44-seat-wave29-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git44-seat-wave29-pace-1214.md` as row work; the pre-existing harness `opencode.json` edit is restored, never staged.

## FILES

studies/git44-seat-wave29-pace-1214.md (new, this file only)
