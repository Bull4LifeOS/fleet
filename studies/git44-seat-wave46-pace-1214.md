# SL-GOAL study: git44 seat wave-46 pace — censored wave-46 landing, measurable pre-wave trajectory, and ranked rules

Slug: `git44-seat-wave46-pace-1214` · Seat: git44 · Row: `t_26121423370535b547` · Fill 9, cycle462

Study date: 2026-12-14. Reference date for freshness: 2026-12-14. Cohort: the wave-46 probe of 2026-12-14T23:31:55-23:32:20Z (this row's brief, tier B), which emptied seat git44 among 11 seats (git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 still covered).

FILES: studies/git44-seat-wave46-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one 15-60 minute study for seat git44 in fill9 cycle462. git44's seat was emptied at the wave-46 probe 2026-12-14T23:31:55-23:32:20Z (this row's brief, tier B). What was git44's wave-46 pace on the three clocks — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, a ranked recipe with deciding numbers, and an honest statement of what is censored? Constraint: git44's wave-46 landing commit is not in this clone at freeze HEAD `383f28d` (committer 2026-12-14T18:38:17-05:00 = 23:38:17Z); no commit object dated 23:31:55-23:32:20Z exists anywhere in the object store, so the wave-46 legs cannot be computed as points. Deliverable: this one file; no code, no other study touched, no engine/bot edit. This seat owns seat wave-46 pace; git1 and git10 own their own wave-46 landings (still covered elsewhere) — not duplicated here.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method and its discipline (claim instants NIC, filed->commit an upper bound, clocks never pooled) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied by the git44 pace family (`git44-seat-wave16-pace-1214.md`, `git44-seat-wave29-pace-1214.md`, both 2026-12-14). The direct predecessor on this seat is `studies/git44-seat-wave29-pace-1214.md`: its three-clock table, its decomposition identity return = row clock + refill lag (0 s deviation), and git44's same-day return-gap history. Gap owned here: git44's wave-46 landing commit is absent from this clone, so no study has priced git44's wave-46 legs from in-clone evidence; I measure what IS in clone (git44's five same-day landings through f996f5a at 23:29:21Z, all ancestors of HEAD), extend the decomposition to those points, and price the wave-46 legs as censored brackets.
- **DATA:** measured 2026-12-14 in this worktree at freeze HEAD `383f28d` (committer 2026-12-14T18:38:17-05:00 = 23:38:17Z), stdlib `datetime` only. Tier M (`git log --all`, committer clocks converted -05:00 -> UTC, verified by reader+checker): git44's five same-day commits 08:44:27Z (`079345f`), 09:44:24Z (`810ee57`), 14:13:16Z (`3f4e5b6`, wave-16), 18:45:11Z (`7a04b72`, wave-29), 23:29:21Z (`f996f5a`, wave-29 study row); each commit's sha, row id and ancestry vs HEAD confirmed (`7a04b72` and `f996f5a` are ancestors of HEAD; exhaustive object scan found NO commit dated 23:30-23:33Z other than git10's 23:31:30Z wave-43 study, so git44's wave-46 landing commit is absent). Tier D (row-id decode, first 12 digits as YYMMDDHHMMSS UTC, method `studies/git32-pulse-claim-lag-1214.md`, 2026-12-14): this row `t_26121423370535b547` filed 23:37:05Z; git44's wave-29 study row `t_2612141856366a4a90` filed 18:56:36Z; git44's wave-29 landing row `t_261214142241250f48` filed 14:22:41Z. Tier B (this row's brief, relayed, quoted, never recomputed): hub LANDED window 2026-12-14T23:31:55-23:32:20Z (25 s span), 11 seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS, git1,10 still covered, scoped landed >=1892 (11 new since 23:27:22Z). Tier NIC: claim/SEEN/READY instants are NIC (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-14), so filed->commit is an upper bound on claim->commit and no claim->landed point is reported anywhere in this study.
- **PLAN:** (1) stand-down (slug free; this file did not exist before this round); (2) confirm git44's five same-day landings and that `7a04b72`/`f996f5a` are ancestors of HEAD; (3) confirm git44's wave-46 landing commit is absent (exhaustive object scan); (4) compute row clock, return gap and refill lag for landings #4 and #5 with the decomposition check; (5) table git44's same-day landings for the fast/slow-seat check; (6) state hub brackets and every censored wave-46 leg; (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker runs the brief CHECK, freshness and the full pytest suite before close.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; >=5 dated citations (S1-S7, all 2026-12-14, inside the 60-day tool class); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git44-seat-wave46-pace-1214.md --today 2026-12-14` exits 0 with no STALE line; `git status` shows only this one new file as row work (the pre-existing harness `opencode.json` edit is restored, never staged); full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14), so per the in-tree precedent (`studies/git44-seat-wave29-pace-1214.md:17-20`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

## Question

git44's seat emptied at the wave-46 probe of 2026-12-14T23:31:55-23:32:20Z when one of the 11 wave-46 rows landed (git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 still covered). **What was git44's wave-46 pace - row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) - with refill lag reported separately, and what is censored?** git44's wave-46 landing commit is absent from this clone at freeze HEAD `383f28d` (23:38:17Z), so the wave-46 legs cannot be computed as points and are priced as censored brackets instead. git44's replacement row (this study, `t_26121423370535b547`) was filed 23:37:05Z and is itself censored (>72 s to freeze). End in a ranked rule with deciding numbers.

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** - filed->commit; (b) **seat clock** - the same seat's previous landing->this landing; (c) **wave clock** - which commit batch the landing joined (batch span, internal gaps, span/row). A fourth quantity is defined for this study and kept separate: **(d) refill lag** - the row's filed stamp minus the same seat's previous landing commit. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC, 2026-12-14):

- **git44's same-day landings (primary, tier M, measured this run at freeze HEAD `383f28d`, all ancestors of HEAD):** five commits attributed to "burst agent git44": `079345f` 08:44:27Z (row `t_261214065731c79077`, filed 06:57:31Z), `810ee57` 09:44:24Z (row `t_261214085329459ba5`, filed 08:53:29Z), `3f4e5b6` 14:13:16Z (row `t_261214095814a1781e`, filed 09:58:14Z, wave-16), `7a04b72` 18:45:11Z (row `t_261214142241250f48`, filed 14:22:41Z, wave-29), `f996f5a` 23:29:21Z (row `t_2612141856366a4a90`, filed 18:56:36Z, wave-29 study row). `f996f5a` is git44's latest measurable commit before the wave-46 probe; no git44 commit exists between 23:29:21Z and freeze 23:38:17Z.
- **Wave-46 (tier B relayed + tier M absence):** hub LANDED window 23:31:55-23:32:20Z (25 s span) from this row's brief; git44 among the 11 emptied seats. git44's wave-46 landing commit is ABSENT: an exhaustive scan of every commit object in the object store found no commit dated 23:30-23:33Z except git10's 23:31:30Z wave-43 study, so no wave-46 commit (including git44's) is reachable in this clone. Consequently git44's wave-46 row clock, seat clock, refill lag and wave clock are all censored (no resolving commit).
- **Censor brackets (computed):** git44's seat was empty from its last measurable commit `f996f5a` 23:29:21Z at least until probe end 23:32:20Z (= 2m59s / 179 s observed emptiness and counting, censored because the wave-46 landing commit that would end it is absent). Against probe start 23:31:55Z that is 2m34s / 154 s. Against the previous board-assigned landing `7a04b72` 18:45:11Z, emptiness to probe end 23:32:20Z is > 4h47m09s (= 17229 s / 287.15 min) — a lower bound only, since `f996f5a` (23:29:21Z) sits between them.
- **This row (replacement, tier D + M):** `t_26121423370535b547` filed 23:37:05Z; not landed at freeze HEAD `383f28d` 23:38:17Z, so its refill-landed leg is censored: > 72 s (1m12s) from filing; no claim stamp exists (claim instants NIC).
- **Bands (named before computing):**
  - **Commit batch:** split on gaps >5 min. git44's five same-day commits are isolated (no two within 5 min of each other except none), so no commit batch contains >1 git44 landing today; wave-46's batch is unmeasurable (commits absent).
  - **Row clock:** fresh <60 min; long band >=240 min. git44's row clocks today: 106.93, 50.92, 255.03, 262.5, 272.75 min — four of five in the long band.
  - **Return gap:** same bands as the row clock; the decomposition check is return gap - (row clock + refill lag) = 0 s expected.
  - **Censor:** a leg with no resolving commit at freeze is reported as "> X s" and never pooled.

## Results

### 1. git44's same-day landings (tier M, UTC 2026-12-14, ordered by commit time)

| # | Commit | Time (Z) | Row id (D) | Filed (Z) | Row clock (min) | Previous landing (Z) | Return gap (min) | Refill lag (min) | Wave |
|---|---|---|---|---|---:|---|---:|---:|---|
| 1 | `079345f` | 08:44:27 | `t_261214065731c79077` | 06:57:31 | 106.93 | - | - | - | fillB-cycle372 |
| 2 | `810ee57` | 09:44:24 | `t_261214085329459ba5` | 08:53:29 | 50.92 | `079345f` 08:44:27 | 59.95 | 9.03 | fill15-cycle383 |
| 3 | `3f4e5b6` | 14:13:16 | `t_261214095814a1781e` | 09:58:14 | 255.03 | `810ee57` 09:44:24 | 268.87 | 13.83 | wave-16 fill6-cycle409 |
| 4 | `7a04b72` | 18:45:11 | `t_261214142241250f48` | 14:22:41 | 262.5 | `3f4e5b6` 14:13:16 | 271.92 | 9.42 | wave-29 fill6-cycle435 |
| 5 | `f996f5a` | 23:29:21 | `t_2612141856366a4a90` | 18:56:36 | 272.75 | `7a04b72` 18:45:11 | 284.17 | 11.42 | wave-29 study |

Pass shape: git44's five commits span 08:44:27Z-23:29:21Z (14h44m54s), no two within 5 min, so no commit batch contains more than one git44 landing today; each landing is its own point. Row clocks (n=5) median 262.5 min, range 50.92-272.75 min; return gaps (n=4) median 270.44 min, range 59.95-284.17 min; refill lags (n=4) range 9.03-13.83 min.

### 2. The decomposition identity on git44's last two points

| Seat clock leg | Row clock (s) | + Refill lag (s) | = (s) | Measured return gap (s) | Deviation |
|---|---:|---:|---:|---:|---:|
| `7a04b72` -> `f996f5a` (#4->#5) | 16 365 | 685 | 17 050 | 17 050 | **0 s** |
| `3f4e5b6` -> `7a04b72` (#3->#4, wave-29) | 15 750 | 565 | 16 315 | 16 315 | **0 s** |

**return gap = row clock + refill lag holds on both measurable points with 0 s deviation.** That extends `studies/git44-seat-wave16-pace-1214.md`'s wave-16 identity (6/6 at 0 s deviation) by git44's #4 and #5: a seat's return gap is entirely accounted for by how long its row took plus how long after its previous landing the row already existed. Refill term on these two points: 9.42 and 11.42 min, inside wave-16's refill band 7.22-13.83 min (median 8.44, cited).

### 3. git44's seat that day (tier C context; the fast/slow-seat check)

Return gaps across the day: 59.95 -> 268.87 -> 271.92 -> 284.17 min (a 4.74x spread inside one seat in one day, excluding the first leg which has no previous landing same-day). Row clocks: 106.93 -> 50.92 -> 255.03 -> 262.5 -> 272.75 min. The row, not the seat, sets the leg: git44 is "fast" (50.92 min, landing #2) and "slow" (272.75 min, landing #5) on consecutive sweeps. Its two long-band sweeps (wave-16: 255.03/268.87; wave-29: 262.5/271.92; and #5: 272.75/284.17) continue the long (>240 min) band, consistent, not escalating.

### 4. Wave-46: every leg censored (tier B + tier M absence)

| Wave-46 leg | Status | Basis |
|---|---|---|
| Row clock (filed->wave-46 commit) | Censored | git44's wave-46 row id and filing stamp unmeasurable (not this row; this row is the replacement filed 23:37:05Z); wave-46 landing commit absent |
| Seat clock (previous landing->wave-46 commit) | Censored, bracket > 154 s | Previous measurable commit `f996f5a` 23:29:21Z -> probe start 23:31:55Z = 154 s; -> probe end 23:32:20Z = 179 s; actual wave-46 landing commit absent, so the true seat clock is > 154 s and growing |
| Refill lag (wave-46 row filed - previous landing commit) | Censored | wave-46 row filed stamp unmeasurable |
| Wave clock (commit batch join) | Censored | wave-46 commit batch absent; hub window 23:31:55-23:32:20Z (25 s span, tier B relayed) is the only observable wave-46 timing |
| Hub clock vs git clock | Cross-paired bracket only | Probe window 23:31:55-23:32:20Z (tier B) over commits that are absent (tier M unavailable); no per-row hub order reconstructible |

### 5. The censored refill leg of this row (tier D + M; censored by construction)

This row `t_26121423370535b547` was filed 23:37:05Z (D). It is not landed at freeze HEAD `383f28d` (23:38:17Z), so its refill-landed leg is censored: **> 72 s (1m12s) from filing**, and its landing commit (when it exists) will close the wave-46 seat clock for git44's next sweep. No claim stamp exists for it (claim instants NIC), so even filed->claim is unobservable here. Wave-46 refill-batch lag (pass end -> this row's filing): 23:32:20Z -> 23:37:05Z = 285 s (4m45s).

### 6. Deciding numbers (all recomputed 2026-12-14)

- **Wave-46 legs are censored, not priced.** git44's wave-46 landing commit is absent from this clone (no commit object dated 23:31:55-23:32:20Z exists anywhere in the object store), so row clock, seat clock, refill lag and wave clock cannot be reported as points. Seat clock is bracketed > 154 s (from `f996f5a` 23:29:21Z to probe start 23:31:55Z) and is counting; hub window 23:31:55-23:32:20Z (25 s span, tier B relayed) is the only observable wave-46 timing.
- **Decomposition exact on measurable points.** #4: 15 750 + 565 = 16 315 s (0 s deviation); #5: 16 365 + 685 = 17 050 s (0 s deviation). Extends wave-16's 6/6 identity to git44's #4 and #5. Refill terms 9.42 and 11.42 min sit inside wave-16's 7.22-13.83 min band.
- **Same-day disproof of a seat trait.** Return gaps 59.95 -> 268.87 -> 271.92 -> 284.17 min (4.74x spread inside one seat, one day) and row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 -> 272.75 min kill the fast-seat/slow-seat reading on this seat's own evidence.
- **This row's refill leg censored > 72 s.** Filed 23:37:05Z, unlanded at freeze 23:38:17Z; wave-46 refill-batch lag 285 s (4m45s) from probe end to this row's filing.

## Findings

**F1. git44's wave-46 pace cannot be priced as points in this clone.** The wave-46 landing commit is absent (verified by exhaustive object scan), so row clock, seat clock, refill lag and wave clock are all censored. Seat clock brackets > 154 s (and > 179 s to probe end) and is counting; the hub window 23:31:55-23:32:20Z (25 s span) is the only observable wave-46 timing. Any wave-46 pace number quoted as a point before the resolving commit exists is invented, not measured.

**F2. The decomposition still holds exactly on measurable points.** Return gap = row clock + refill lag with 0 s deviation on #4 (wave-29: 15 750 + 565 = 16 315) and #5 (wave-29 study row: 16 365 + 685 = 17 050), extending wave-16's 6/6 identity. "How long until git44 returns?" is therefore "how long will its row take, plus ~9-14 min refill" — a question about the row, never about the seat.

**F3. git44 is neither fast nor slow; its row is.** Same-day return gaps 59.95 -> 268.87 -> 271.92 -> 284.17 min (4.74x spread inside one seat, one day) and row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 -> 272.75 min: the seat is both fast and slow inside 24 h depending only on which row it holds. Its long-band sweeps are consistent, not escalating.

**F4. git44's replacement row is itself censored.** Filed 23:37:05Z, unlanded at freeze 23:38:17Z: > 72 s from filing; wave-46 refill-batch lag 285 s (4m45s); no claim stamp exists. Its wave-46 seat clock closes only when this row's (or its successor's) resolving commit lands.

**F5. Hub and git clocks stay separate.** The wave-46 hub window (23:31:55-23:32:20Z, tier B relayed) has no matching commit clock (tier M absent), so no per-row hub->git lag is reconstructible and none is pooled.

## Ranked recipe: judging git44's wave-46 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Do not price git44's wave-46 pace as a point; price it as censored brackets and re-measure when the resolving commit lands.** Budget a returning git44 from row clock + refill lag (return = row clock + refill lag, 0 s deviation on #4 and #5; refill 9.42-11.42 min on these points, inside wave-16's 7.22-13.83 min band). Quote the seat clock as "> 154 s and counting" from `f996f5a` 23:29:21Z to probe start 23:31:55Z (hub window 23:31:55-23:32:20Z, 25 s span, tier B), never as a landing time. | Row clock #4 262.5 min / #5 272.75 min; return gap #4 271.92 min / #5 284.17 min; refill lag #4 9.42 min / #5 11.42 min; decomposition 0 s deviation both points; seat clock bracket > 154 s; hub window 23:31:55-23:32:20Z |
| 2 | **Hold the long-band reading: consistent, not escalating.** git44's return gaps 268.87 (wave-16), 271.92 (wave-29), 284.17 (wave-29 study row) and row clocks 255.03 / 262.5 / 272.75 min stay inside the >240 min long band. Treat as consistent carried rows; no escalation, no slow call, from three points. | 268.87 vs 271.92 vs 284.17 min returns; 255.03 vs 262.5 vs 272.75 min row clocks |
| 3 | **Never quote claim->landed for this row or the wave-46 row; claim instants are NIC.** filed->commit is an upper bound shortened by the unknown claim delay; no claim->landed point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at`; filed->commit #5 = 16 365 s = 272.75 min is the bound |
| 4 | **Quote this row's refill leg as censored, never as a delay call.** Filed 23:37:05Z, unlanded at freeze 23:38:17Z: > 72 s; wave-46 refill-batch lag 285 s (4m45s) from probe end to filing. Any slow call on this row before its resolving commit is priced against a censored leg. | This row `t_26121423370535b547` filed 23:37:05Z (tier D); freeze HEAD `383f28d` 23:38:17Z (tier M) |
| 5 (REJECTED) | **Predict git44's next landing from its seat history or prior legs (fast seat stays slow).** One day on this seat: return gaps 59.95 -> 268.87 -> 271.92 -> 284.17 min; row clocks 106.93 -> 50.92 -> 255.03 -> 262.5 -> 272.75 min - the seat is both fast and slow inside 24 h. | Same-day spread 4.74x on return gaps |
| 6 (REJECTED) | **Carry wave-29's 12 s sweep / ~14.8 min period as wave-46's budget.** Wave-46's commit batch is absent; the hub window is 23:31:55-23:32:20Z (25 s span) but no commit times are measurable, so the period cannot be carried forward as a measured fact. | Wave-46 commits absent from object store |

Winner: rule 1. It is the only rule the evidence supports: wave-46 legs are censored (no landing commit in clone), so brackets and re-measurement are the honest instrument; rule 2 sequences attention on the long band; rules 3-4 keep the two clocks and the censored leg honest; rules 5-6 are rejected on this seat's own same-day spread and on wave-46's absent commit clock, not on taste.

Measurable check for the winner (follow-up row): when git44's wave-46 resolving commit exists, measure row clock, return gap and refill lag per landing. Rule 1 predicts return = row clock + refill lag with 0 s deviation again and a single-digit-to-~14 min refill term (wave-16: 7.22-13.83 min; this seat's #4/#5: 9.42/11.42 min); any slow call issued to a seat inside its own sweep that then lands in that sweep counts against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Wave-46 legs fully censored.** git44's wave-46 landing commit, row id, filing stamp and commit batch are absent from this clone (exhaustive object scan: no commit dated 23:30-23:33Z except git10's 23:31:30Z wave-43 study). Row clock, seat clock, refill lag and wave clock for wave-46 are brackets only, never points. The hub window 23:31:55-23:32:20Z is tier B relayed from the brief, never recomputed.
- **L2. n=5 same-day points, one seat, one day, one clone.** git44's five same-day landings describe this seat; they are not a fleet rate and not a seat trait. The decomposition holds on two measurable points (#4, #5); extended from wave-16's 6/6 but not proven beyond them.
- **L3. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the true seat-work leg is shorter by the unknown claim delay. No claim->landed point is reported.
- **L4. Hub window vs commit clock.** The brief's 23:31:55-23:32:20Z is tier B; commits are absent (tier M unavailable). Brackets are cross-paired only, never pooled per row; per-row hub stamps are unscanned.
- **L5. This row's refill-landed leg is censored.** > 72 s (1m12s) from filing 23:37:05Z to freeze 23:38:17Z; resolves only when this row's landing commit exists.
- **L6. Sibling wave-46 facets are gap-only, not pooled.** git1 and git10 are "still covered" per the brief and own their wave-46 landings elsewhere; their numbers are not quoted here. `studies/git44-seat-wave29-pace-1214.md` (2026-12-14, this clone) owns git44's wave-29 numbers (cited, not duplicated); `studies/git44-seat-wave16-pace-1214.md` (2026-12-14) owns the decomposition benchmark (cited).
- **L7. Single wave, single day, single clone.** Band edges (long >=240 min), the refill band and the decomposition are this seat's readings; they must be re-read per sweep, never carried as constants.

## Sources (dated; reference date 2026-12-14; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_26121423370535b547`, SL-GOAL fill9 cycle462, allocation git44 seat-wave46-pace): 11 rows landed git 2026-12-14T23:31:55-23:32:20Z (git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 still covered); probe state claimed21/todo15/blocked15 at probe; doubles git1,2,3,4,8,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,17,28,31,32,33,34,44; scoped landed >=1892 (11 new since 23:27:22Z) | 2026-12-14 | tool (60 d) | Wave, cohort, hub window, probe, scope |
| S2 | `git log --all` measured this run at freeze HEAD `383f28d` (committer 2026-12-14T18:38:17-05:00 = 23:38:17Z): git44's five same-day commits 08:44:27 / 09:44:24 / 14:13:16 / 18:45:11 / 23:29:21Z with shas and row ids; `7a04b72` and `f996f5a` confirmed ancestors of HEAD; exhaustive object scan found no commit dated 23:30-23:33Z except git10's 23:31:30Z wave-43 study | 2026-12-14 | tool (60 d) | All tier-M instants, row clock, return gap, refill lag, decomposition, censor stamp, wave-46 absence |
| S3 | Row-id decodes (tier D) computed this run: this row `t_26121423370535b547` filed 23:37:05Z; git44's wave-29 study row `t_2612141856366a4a90` filed 18:56:36Z; git44's wave-29 landing row `t_261214142241250f48` filed 14:22:41Z | 2026-12-14 | tool (60 d) | Filing stamps, board ages, refill lag, refill-batch lag |
| S4 | `studies/git44-seat-wave29-pace-1214.md` (this repo, row `t_2612141856366a4a90`): wave-29 numbers row clock 262.5 min, return gap 271.92 min, refill lag 9.42 min, decomposition 0 s deviation, same-day landings #1-#4 | 2026-12-14 | tool (60 d) | Direct predecessor, wave-29 benchmark, same-day context |
| S5 | `studies/git44-seat-wave16-pace-1214.md` (this repo, row `t_261214095814a1781e`): three-clock method, wave-16 identity return = row clock + refill lag 6/6 at 0 s deviation, refill band 7.22-13.83 min (median 8.44), git44's wave-16 numbers | 2026-12-14 | tool (60 d) | Decomposition benchmark, refill band |
| S6 | `studies/git4-claim-to-landed-wave-1214.md` (this repo, 2026-12-14): the three-clock trap (claim-to-LANDED is not filed-to-LANDED), clocks never pooled | 2026-12-14 | tool (60 d) | Clock discipline |
| S7 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops the note event `at`, so claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC (L3) |
| S8 | `tools/study_freshness_check.py` (read 2026-12-14, `--selftest` 13/13): dated-source definition, `TOOL_LIMIT_DAYS = 60`, 2-year method class | 2026-12-14 | tool (60 d) | Source classing and the CHECK's freshness line |

In-threshold tally: 8 dated sources, all 2026-12-14 (0 days old at reference date 2026-12-14, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit - filed) + (filed - previous landing); medians, ranges and spread-to-span ratios of a stated n; 16 365 + 685 = 17 050 s and 15 750 + 565 = 16 315 s arithmetic; 23:38:17 - 23:37:05 = 72 s.

## CHECK

- Brief CHECK: `test -f studies/git44-seat-wave46-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave46-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git44-seat-wave46-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git44-seat-wave46-pace-1214.md` as row work; the pre-existing harness `opencode.json` edit is restored, never staged.

## FILES

studies/git44-seat-wave46-pace-1214.md (new, this file only)
