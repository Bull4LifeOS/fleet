# SL-GOAL study: git3 seat wave-43 pace - return 5457 s decomposes 485 + 4972 exactly, second-fastest in the 62 s sweep is a filing cluster not seat speed, and the trigger crossing at freeze is this study itself (fill15 cycle458)

Study date: 2026-12-15 (freeze HEAD committer 2026-12-15T01:43:42Z; this row filed 2026-12-14, slug suffix 1214)
Seat: git3 · Row: `t_2612142253489e3714` · Slug: `git3-seat-wave43-pace-1214` · This row: `t_2612142253489e3714` (SL-GOAL fill15 cycle458; allocation git3 seat-wave43-pace) · Filed (tier D row-id decode): 2026-12-14T22:53:48Z

Scope: git3's measured landing pace in the wave-43 cohort (hub window 2026-12-14T22:47:40-48:12Z, tier B brief, proofs PASS; commits 22:44:21-22:45:23Z, tier M), git3's own leg in that sweep decomposed on the row/seat/wave clocks, its updated era census superseding the wave-38 freeze of 2026-12-14, and its cycle458 refill leg (hub window end -> this row filed). The other 14 seats' cohort medians are cited gap-only from the sibling wave-43 studies, not re-tabled. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git3-seat-wave43-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git3-seat-wave43-pace-1214.md` absent; `git log --all --oneline -- studies/git3-seat-wave43-pace-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit, seen modified in `git status` 2026-12-15) is outside this brief, is restored before commit, and is never staged.

DECIDED (H05): this file is the first-cohort ("wave43") pace read of the one 15-row wave-43 event; the sibling `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14) is the second-cohort ("wave43b") read of the same event and states the batch is never split by commit order. No a/b time sub-cohort is carved here either; git45's cohort medians are cited gap-only and this file's new primary evidence is git3's leg, its 21:21 filing cluster, its updated era census, and its refill leg.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for seat git3 at wave 43 (fill15 cycle458): (a) what was git3's pace on the three clocks (row filed->commit, seat return previous-landing->commit decomposed refill+row, wave 62 s sweep) for its landing `b9fe5c2b` at 2026-12-14T22:44:34Z; (b) where that leg sits against the cohort, against its 21:21 filing cluster, and against its own era updated to 78 landings (superseding the 77-landing wave-38 freeze); (c) what its refill leg is (hub window end -> this row filed 22:53:48Z); and (d) which single ranked rule decides refill-vs-hold for a zero-open seat once the censored seat clock at freeze crosses the recomputed trigger, with deciding numbers. Deliverable: this file only.
- **BEST:** Extend, do not rebuild. The seat-pace form, the 2x-median-gap trigger and the decomposition return = refill lag + row clock are owned by this seat's `studies/git3-seat-wave38-pace-1214.md` (2026-12-14; 77 landings, Dec-10+ median gap 3669 s, trigger 7338 s, filed->commit median 5861 s) and the censored-clock form by `studies/git41-seat-wave42-pace-1214.md` (2026-12-14). The wave-43 cohort shape (62 s span, row median 173.15 min, return median 180.97 min, hub bracket [137, 231] s, refill legs n=8 median 342.0 s) is owned by `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14) and `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14), cited gap-only. Gap this file fills: (1) git3's own leg decomposed exactly and ranked inside its filing cluster; (2) git3's era re-priced at n=78 including the wave-43 landing its own wave-38 study row produced; (3) git3's refill leg added to the attributed set (n=8 -> n=9) — git45 listed git3 among its 7 unattributed seats at its freeze; (4) the censored-trigger paradox priced: the seat clock crosses the trigger at freeze only because this refill study is itself the unlanded leg.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z) over `git log --all`, subjects matching `(burst agent git3,` exactly (git30-git39 excluded), deduped by row id keeping the first committer time: n=78 landings 2026-12-06T21:35:37Z -> 2026-12-14T22:44:34Z, no git3 landing after the wave-43 commit in the whole object store at this HEAD. Committer clocks converted from `-05:00` to UTC (tier M); `filed_at` = row-id first-12-digits decode YYMMDDHHMMSS (tier D). Hub window, probe counts and zero-open list are tier B from this row's brief (2026-12-14): hub LANDED 22:47:40-48:12Z proofs PASS, zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, probe claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, scoped landed >=1863 (15 new since 22:41:48Z). Claim/SEEN/READY per-row instants are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-15), so filed->commit is an upper bound on seat work.
- **PLAN:** (1) stand-down/collision check above; (2) re-measure git3 cohort P at this HEAD (per-day counts, era + Dec-10+ internal gaps, trigger, filed->commit distribution); (3) decompose git3's wave-43 leg exactly (refill + row = return, 0 s residual) and rank it in the cohort and in cluster C4; (4) price this row's refill leg from the hub window end, extend the attributed refill set n=8 -> n=9; (5) price the censored seat clock at freeze against the recomputed trigger and against the decision instant (filing); (6) derive the ranked recipe with deciding numbers; (7) state limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, the freshness tool, and the full suite; (9) commit only this file by explicit path (harness `opencode.json` restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and UTC timestamps; results tables carry n + medians/rates with denominators; `git status` shows only this study file; full suite green; freshness exit 0.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

At the wave-43 hub window (2026-12-14T22:47:40-48:12Z, tier B, proofs PASS) git3 emptied with 14 other seats and was refilled by this row (filed 22:53:48Z). **What was git3's wave-43 pace on the row, seat and wave clocks, is its fast leg a seat property or a filing-cluster property, what does its updated era pricing (n=78) say, and which single ranked rule decides refill-vs-hold when the censored seat clock at freeze has already crossed 2x the recomputed trigger?**

Pace is defined on three clocks, never pooled: (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's previous landing->this landing (return gap), decomposed as refill lag (previous landing->this row filed) + row clock; (c) **wave clock** — the commit sweep and the refill fill that followed it. Claim->commit is not reported as a point because claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-15); filed->commit bounds it from above.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git this run, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Pace cohort P (tier M, primary):** all 78 deduped git3 landings, 2026-12-06T21:35:37Z (`t_261206203219ae3fb3`) -> 2026-12-14T22:44:34Z (`b9fe5c2b`, row `t_261214212142decc8b`, the wave-38 study itself). Supersedes the n=77 freeze of `studies/git3-seat-wave38-pace-1214.md` (2026-12-14) by exactly this one landing. Active window = Dec 10-14 landings (n=62) with internal gaps (both endpoints >= 2026-12-10, n=61).
- **Wave-43 leg W43-git3 (tier M + D, primary):** commit `b9fe5c2b` 22:44:34Z, row `t_261214212142decc8b` filed 21:21:42Z, previous git3 landing `03df3526` 21:13:37Z (row `t_2612141933265891fb`). Cohort context (n=15 commits 22:44:21-22:45:23Z, row median 173.15 min range 53.23-273.40, return median 180.97 min range 61.07-286.68, hub bracket [137, 231] s) is cited gap-only from `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14), whose per-seat table was cross-checked for git3's row (82.87 min) and return (90.95 min) only. Boundary commits git6 `c414f469` 22:43:16Z and git33 `e60fbf87` 22:48:47Z stay excluded per that study's brief-seat rule.
- **Filing cluster C4 (tier M + D):** the four seats filed in the same 6 s — git1 `t_261214212139076ba1` 21:21:39Z, git3 `t_261214212142decc8b` 21:21:42Z, git4 `t_261214212144565908` 21:21:44Z, git10 `t_2612142121456922b4` 21:21:45Z — each against its own previous landing at 21:13:37-49Z (the wave-38 evening batch). C4 is a post-hoc same-minute cluster named before ranking (all four previous landings are that evening's 21:13 batch legs); n=4 is a point, never a fleet rate.
- **Refill set R9 (tiers B/D/M):** hub window end 22:48:12Z (tier B) -> refill row filed (tier D) for the 9 attributable seats: the n=8 of `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14) (git1 335 s, git4 338 s, git8 340 s, git10 341 s, git11 343 s, git18 344 s, git20 346 s, git45 356 s) plus this row git3 336 s (filed 22:53:48Z, tier D this run). The other 6 seats (git21, git26, git30, git35, git39, git48) are NIC here; every refill median states its denominator.
- **Censored seat clock (tier M):** last git3 landing 22:44:34Z -> freeze HEAD committer 2026-12-15T01:43:42Z, with 0 git3 commit objects after 22:44:34Z in `git log --all` at this HEAD. Reported as "> X s (censored)", never a point and never 0.
- **Time fields:** `filed_at` = row-id decode (tier D); `commit_at` = committer date UTC (tier M); hub LANDED window = brief-stated 22:47:40-48:12Z (tier B). Clocks are bounded against each other, never pooled.
- **Bands (named before computing, same as the wave-38 and wave-43b studies):** gap bands <30 min / 30 min-2 h / 2-4 h / >4 h; filed->commit bands <15 min / 15-60 min / 1-2 h / >2 h; stall trigger = 2x Dec-10+ internal median gap, recomputed at this freeze. Every rate states its denominator; n < 5 is a point, never a headline.

## Results

### Updated era cohort P — git3 at HEAD `0497e03` (tier M, supersedes the wave-38 freeze)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Total git3 landings | 78 | 78 | exact-seat commits, 2026-12-06T21:35:37Z -> 2026-12-14T22:44:34Z (was 77 at the 2026-12-14 freeze) |
| Per-day counts (Dec 6,7,8,9,10,11,12,13,14 UTC) | 3, 0, 1, 12, 6, 13, 18, 14, 11 | 9 days | UTC date of each commit; Dec 14 is 11 (was 10) — the +1 is this leg |
| Era inter-landing gaps | median 3717 s (62.0 min) | 77 gaps | all consecutive landings Dec 6-14 |
| Dec-10+ internal gaps | median 3717 s (62.0 min); p25/p75 1765 s / 7238 s | 61 gaps / 62 landings | both endpoints >= Dec 10; was median 3669 s, n=60, at the wave-38 freeze |
| 2x median gap (stall trigger) | **7434 s (123.9 min)** | — | 2 x 3717 s; was 7338 s (+96 s, +1.3%) — constants expire per freeze |
| Dec-10+ gap bands (<30 m / 30 m-2 h / 2-4 h / >4 h) | 17 (27.9%) / 27 (44.3%) / 11 (18.0%) / 6 (9.8%) | 61 gaps | the added wave-43 return (5457 s) lands in the 30 m-2 h band |
| Dec-10+ gaps > trigger | 13 (21.3%) | 61 gaps | largest 64200 s (overnight Dec 13->14); the trigger fires on ~1 in 5 ordinary gaps |
| Filed->commit (all) | median 5768 s (96.1 min); max 102274 s | 78 | row-id decode -> commit; was median 5861 s at n=77 |
| Filed->commit bands (<15 m / 15-60 m / 1-2 h / >2 h) | 4 / 22 / 23 / 29 | 78 | every filed row in the cohort landed; no censored legs in P |
| Dec 14 landings / internal gaps | 11 landings; gaps median 4994.5 s (83.2 min) | 11 / 10 | last gap is the wave-43 return, 5457 s |
| Dec 14 filed->commit median | 4972 s (82.9 min) | 11 | the median element is the wave-43 leg itself |

### git3's wave-43 leg, decomposed exactly (tiers M + D)

| Leg | Instant / value (UTC 2026-12-14) | Tier |
|---|---|---|
| Previous git3 landing | 21:13:37Z `03df3526` (row `t_2612141933265891fb`, wave-38 batch) | M |
| This row filed | 21:21:42Z (`t_261214212142decc8b`, fill5 cycle449) | D |
| Refill lag (previous landing -> filed) | **485 s (8.1 min)** | D+M |
| Row clock (filed -> commit) | **4972 s (82.87 min)** | D+M |
| Wave-43 commit | 22:44:34Z `b9fe5c2b` | M |
| **Return gap (previous landing -> commit)** | **5457 s (90.95 min) = 485 + 4972 exactly, 0 s residual** | M |
| Refill share of return | 8.9% (485 / 5457) | computed |
| Hub bracket for this leg | [186, 218] s (window 22:47:40 / 22:48:12 minus commit 22:44:34) | B+M |
| This refill row filed | 22:53:48Z (`t_2612142253489e3714`, tier D); hub-end -> filed **336 s**; commit -> filed 554 s | D |
| Seat clock at freeze | **> 10748 s (179.1 min) censored** -> HEAD 2026-12-15T01:43:42Z; 0 git3 objects after 22:44:34Z | M |
| This row filed -> freeze | > 10194 s censored | D+M |

Cohort placement (gap-only cohort medians from `studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14): git3's row clock 82.87 min is 2nd of 15 ascending (fastest git8 53.23 min) and 0.48x the cohort median 173.15 min; its return 90.95 min ties git10 for 2nd-3rd of 15 and is 0.50x the cohort median 180.97 min. Against its own era: row 4972 s is 0.86x the updated filed->commit median 5768 s, and return 5457 s is 1.47x the Dec-10+ median gap 3717 s but 0.73x the trigger 7434 s — an ordinary-fast leg at home, a fast leg only inside the sweep.

### Filing cluster C4 — the 21:21 minute (tiers M + D, n=4)

| Seat | Previous landing (M) | Filed (D) | Refill lag (s) | Row clock (s / min) | Sweep commit (M) |
|---|---|---|---:|---:|---|
| git1 | 21:13:46Z `5a2961ec` | 21:21:39Z | 473 | 5024 / 83.73 | 22:45:23Z `890262a3` |
| git3 | 21:13:37Z `03df3526` | 21:21:42Z | 485 | 4972 / 82.87 | 22:44:34Z `b9fe5c2b` |
| git4 | 21:13:43Z `2dfc7c6c` | 21:21:44Z | 481 | 4980 / 83.00 | 22:44:44Z `161c5b3e` |
| git10 | 21:13:49Z `2d362069` | 21:21:45Z | 476 | 4981 / 83.02 | 22:44:46Z `558cca0a` |

Cluster shape: filed inside 6 s (21:21:39-45Z), refill lags 473-485 s (spread 12 s), row clocks 4972-5024 s (spread 52 s, 1.05% of the minimum), sweep commits inside 49 s. Four seats, one filing minute, one work duration to within a minute — the cluster's pace is the pulse's, not four independent seat speeds that happen to agree to 52 s.

### Refill pace after the sweep (tiers B/D/M, attributed set extended to n=9)

| Seat | Refill row | Filed (D) | Hub window end -> filed (s) |
|---|---|---|---:|
| git1 | `t_2612142253470c8729` | 22:53:47 | **335** |
| **git3 (this row)** | **`t_2612142253489e3714`** | **22:53:48** | **336** |
| git4 | `t_26121422535083905d` | 22:53:50 | **338** |
| git8 | `t_26121422535231092f` | 22:53:52 | **340** |
| git10 | `t_261214225353c7e9f2` | 22:53:53 | **341** |
| git11 | `t_2612142253556454ad` | 22:53:55 | **343** |
| git18 | `t_2612142253567dea26` | 22:53:56 | **344** |
| git20 | `t_2612142253582cc638` | 22:53:58 | **346** |
| git45 | `t_26121422540849c5fb` | 22:54:08 | **356** |

Extended attributed set (n=9 of 15): hub-end -> filed **335-356 s, median 341 s (5.68 min)**, spread 21 s. Adding this row moves the git45 n=8 median 342.0 s by 1.0 s. git3 is 2nd of 9 by 1 s behind git1 — filing order inside one 21 s fill, not a refill-speed rank. Commit->filed for git3 is 554 s, of which [186, 218] s is the hub bracket (inside the cohort bracket [137, 231] s, `studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14); price refills from the window end, not the commit.

### The trigger at the decision instant vs at freeze (tiers M + D)

| Instant | Seat clock | vs trigger 7434 s | Reading |
|---|---:|---:|---|
| Hub window end 22:48:12Z (2026-12-14) | 218 s | 0.03x | seat just emptied |
| This row filed 22:53:48Z | 554 s | 0.07x | refill already in flight — the refill decision was made here |
| Freeze HEAD 2026-12-15T01:43:42Z | > 10748 s censored | > 1.45x | crossed — but the unlanded leg is this study itself (filed->freeze > 10194 s) |

## Findings

**F1. git3's return decomposes exactly, and the refill leg is 8.9% of it.** 485 s + 4972 s = 5457 s, 0 s residual (previous landing 21:13:37Z `03df3526` -> filed 21:21:42Z -> commit 22:44:34Z `b9fe5c2b`). The seat was re-tasked 8.1 min after its previous landing; 91.1% of the return is the row's own clock. Return-time questions for this seat are row questions, priced by the refill lag, not by seat idleness.

**F2. "Second-fastest in wave-43" is a filing-cluster artifact, not a git3 speed.** git3 sits in C4 with git1/git4/git10: filed inside 6 s (21:21:39-45Z), refill lags spread 12 s, row clocks spread 52 s (4972-5024 s). Its 82.87 min row clock is 0.48x the cohort median 173.15 min (`studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14) because the cluster was filed ~3.4 h before the sweep while the cohort's oldest rows were filed at 18:11:38Z (git18, 273.40 min) — filing instant, not seat merit, spreads the sweep's row clocks 5.14x. Quoting git3's rank as seat pace would credit the pulse to the seat.

**F3. The era constants moved by one landing; carried constants are stale by construction.** n=77 -> 78: Dec-10+ median gap 3669 s -> 3717 s, trigger 7338 s -> 7434 s (+1.3%); filed->commit median 5861 s -> 5768 s (-1.6%); Dec-14 count 10 -> 11. Any rule quoting "7338 s" for git3 after 2026-12-14T22:44:34Z prices a freeze that no longer exists (`studies/git3-seat-wave38-pace-1214.md`, 2026-12-14, superseded here on its own newest leg — that study's row is the wave-43 landing).

**F4. The 2x trigger does not decide this seat in either direction.** At home it fires on 13/61 (21.3%) ordinary Dec-10+ gaps, so crossing alone is not a stall. At freeze the censored seat clock (> 10748 s) is 1.45x the trigger — yet the seat was refilled 336 s after the hub window end and the unlanded leg is this study's own work (filed->freeze > 10194 s). At the decision instant (filing, 22:53:48Z) the seat clock was 554 s = 0.07x trigger. A trigger read at freeze instead of at the decision instant converts study duration into a fake stall — the wave-42 censored form (`studies/git41-seat-wave42-pace-1214.md`, 2026-12-14) applied to a seat whose refill demonstrably exists.

**F5. The refill clock extended to n=9 is one fill, ~5.7 min, and git3 is 2nd by 1 s of filing order.** Hub-end -> filed spans 335-356 s across 9 attributed seats (median 341 s): git3's 336 s (filed 22:53:48Z) trails git1's 335 s by one second because its row was filed second in the cycle458 batch. The 6 unattributed seats (git21, git26, git30, git35, git39, git48) stay NIC — 341 s is a median of 9 of 15, never a cohort median.

**F6. Hub legs remain bracketed, never pointed.** git3's commit->hub bracket is [186, 218] s, inside the cohort bracket [137, 231] s (`studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14); per-row hub instants and order inside the 32 s hub window are NIC (hub span 22:47:40-48:12Z is 32 s, tier B). Commit order in the sweep is never quoted as hub order.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Decide refill-vs-hold at the decision instant (hub window end / refill filing), from the refill lag and the decomposition — never from the censored seat clock at a later freeze: if a refill row files within the observed fill band (335-356 s from hub window end, n=9) and the seat's return decomposes with refill <10% of return, the seat is refilled in-seat; hold the bracket until that row lands.** | git3: hub-end -> filed 336 s (2nd of 9, median 341 s); return 5457 s = 485 + 4972, refill share 8.9%; seat clock at filing 554 s = 0.07x trigger 7434 s. The >10748 s censored clock at freeze (1.45x trigger) measures this study's own unlanded leg (filed->freeze >10194 s), not idleness. |
| 2 | **Price a seat's wave leg by its filing cluster / pulse position, never by its rank inside the sweep: seats filed in the same minute share a row clock to within ~1%.** | C4 (n=4): filed inside 6 s, row clocks 4972-5024 s (spread 52 s = 1.05%), refill lags 473-485 s. Cohort row-clock spread is 5.14x (53.23-273.40 min) — filing instant explains it, seat rank does not. |
| 3 | **Recompute the trigger per freeze and require trigger-crossing PLUS no refill filed in band before any intervention: a carried constant misjudges the seat, and a crossed trigger with a refill already filed is a study in flight.** | Trigger 7338 s (n=77, 2026-12-14) -> 7434 s (n=78, this freeze); 13/61 (21.3%) ordinary Dec-10+ gaps already exceed 7434 s; git3 censored >10748 s at freeze with refill filed at +336 s. |
| 4 (REJECTED) | **Credit git3 with the wave-43 sweep's 2nd-fastest row/return clocks as seat speed.** | The rank is C4's: four seats filed 21:21:39-45Z land with row clocks inside 52 s of each other; git3's 82.87 min is 0.86x its own era median (5768 s) — ordinary at home, fast only against a cohort filed up to 3.4 h earlier. |
| 5 (REJECTED) | **Call a stall from the censored seat clock crossing 2x trigger at freeze, or quote the wave-38 trigger 7338 s as current.** | Censored >10748 s = 1.45x trigger while refill filed +336 s and this row is the censored leg by construction; trigger is 7434 s at n=78. Both readings convert absence-of-landing-yet into a fake stall rate. |

Winner: rule 1. It is the only rule under which all three git3 clocks agree: at the decision instant the seat clock was 554 s (0.07x trigger) and the refill filed 336 s after the hub window end, exactly inside the n=9 fill band (335-356 s, median 341 s); the return that produced the empty seat decomposes 485 + 4972 = 5457 s with refill at 8.9%. Rule 2 stops the sweep rank (2nd of 15) from being misread as speed — C4's 52 s row-clock spread prices it as the pulse. Rule 3 keeps the trigger honest (7434 s recomputed; 21.3% of ordinary gaps cross it) and adds the refill-filed condition the wave-42 censored form requires. Rules 4-5 are rejected on this seat's own numbers, not taste.

Measurable check for the winner (follow-up row): at the next wave where git3 (or any C-cluster seat) is refilled, record hub-end -> filed and the previous return's decomposition; if the refill files inside 335-380 s and refill share of return stays <15%, rules 1-2 hold. Record any stall/intervention call issued on a seat whose refill already filed inside that band as a false stall against rule 5.

## Limits / unscanned scope

- **L1. Primary n=78 is one seat, one era; n=15 is one wave, one day.** The era medians and trigger describe git3 on 2026-12-06 to 2026-12-15 UTC (freeze); the cohort medians cited gap-only describe the 2026-12-14 evening. Neither is a fleet rate. Dec-14 is study-heavy (all 11 git3 landings that day are study/plan rows), so the medians price study-row pace, not all row kinds.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-15), so filed->commit is an upper bound on seat work; the split of each row clock between work, queue wait and FIX rounds is unscanned. C4's near-identical row clocks bound the cluster's total filing->commit time, not its work leg.
- **L3. Hub instants are bracketed, not pointed.** The brief's 22:47:40-48:12Z window is tier B (32 s span); commits are tier M. git3's bracket [186, 218] s and the cohort's [137, 231] s are window-vs-commit brackets; per-row hub order is NIC and commit order is never quoted as hub order.
- **L4. Census freeze-dependence.** This run's HEAD `0497e03` (2026-12-15T01:43:42Z) is later than the sibling wave-43 studies' freezes (e.g. `9f8ddf0`, 2026-12-15T00:29:08Z, in `studies/git45-seat-wave43b-pace-1214.md`); git3 has 0 landings after 22:44:34Z at either freeze, so cohort P is n=78 at both — stated, and the trigger supersession (+96 s) is this leg's effect alone. Rows landed by a non-owner seat under a carrier commit would be missed by the subject pattern and are unscanned.
- **L5. Refill attribution is partial (n=9 of 15).** The 6 unattributed seats (git21, git26, git30, git35, git39, git48) have no attributed refill row in this clone at this freeze; their legs are NIC and excluded from every refill median. This row's own refill->land leg is censored at this write (the study landing is the leg itself) — hence the censored seat clock in F4/rule 5.
- **L6. Cluster C4 is post-hoc (same-minute filing).** Named from the filed stamps (21:21:39-45Z) and the shared 21:13 previous batch, n=4; it prices this wave's cluster only. A pre-registered "same filing minute" definition would be needed to apply rule 2 prospectively at fleet scope.
- **L7. Probe state is tier B, not re-measured.** claimed13/todo22/blocked15, the doubles list (git2,9,10,13,14,16,19,24,27,34,40,42), zero-open seats and scoped landed >=1863 are brief-stated (2026-12-14). Blocked-15 rows on 14 seats are cited, not edited, per the brief; git3 is not on the blocked list in the brief.
- **L8. Not duplicated.** Sibling allocations own their facets, cited gap-only: git45 wave43b pace (cohort medians, pulse frame, hub bracket — `studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14), git18 claim-age distribution (`studies/git18-seat-claim-age-distribution-wave43-1214.md`, 2026-12-14), git41 wave-42 censored form (`studies/git41-seat-wave42-pace-1214.md`, 2026-12-14), git20 pulse-release outcomes and refill legs (`studies/git20-pulse-release-outcomes-wave43-1214.md`, 2026-12-14), git1/git8 double-landing rework, git4/git48 FIX paths, git10 HELP escape, git21 blocked-seat recovery, git35/git39 verdict facets, git11 claimed->land cycle time, git30 FIX recovery, git26 squash share. Where this file supersedes a sibling number (era trigger 7338 -> 7434 s; refill n=8 median 342.0 s -> n=9 median 341 s; git3 unattributed -> attributed at 336 s), the superseded value and its date are named.
- **L9. No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any refill/stall automation are out of scope. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (row `t_2612142253489e3714`, SL-GOAL fill15 cycle458, allocation git3 seat-wave43-pace): hub window 2026-12-14T22:47:40-48:12Z (15 seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; proofs PASS), probe claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open the 15 seats, scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | tool (row brief, hub-relayed) | cohort, hub window, probe frame |
| S2 | `git log --all` measured this run at HEAD `0497e03` (committer 2026-12-15T01:43:42Z): git3 n=78 landings 2026-12-06T21:35:37Z -> 2026-12-14T22:44:34Z, 0 git3 objects after 22:44:34Z; per-day counts; era/Dec-10+ internal gap medians and bands (3717 s, n=61); filed->commit median 5768 s (n=78); Dec-14 detail (11 landings); wave-43 leg `b9fe5c2b` and previous landing `03df3526`; C4 legs for git1/git4/git10 | 2026-12-15 | tool (git measurement) | all tier-M numbers, decomposition, cluster, censoring |
| S3 | Row-id decodes (tier D) this run: wave-43 row `t_261214212142decc8b` filed 2026-12-14T21:21:42Z; C4 filings 21:21:39-45Z; this row `t_2612142253489e3714` filed 2026-12-14T22:53:48Z (hub-end -> filed 336 s, commit -> filed 554 s) | 2026-12-14 | tool (tier D) | filed instants, row clocks, refill lags |
| S4 | Medians/brackets recomputed this run (stdlib `datetime`/`statistics`): trigger 7434 s (was 7338 s), 13/61 gaps > trigger, refill median 341 s (n=9, superseding n=8 median 342.0 s), git3 decomposition 485+4972=5457 s, refill share 8.9%, seat clock at filing 554 s = 0.07x trigger, at freeze >10748 s = 1.45x trigger | 2026-12-15 | tool (tier M computation) | all derived Results numbers |
| S5 | `studies/git3-seat-wave38-pace-1214.md` (2026-12-14): git3 n=77 freeze, Dec-10+ median gap 3669 s, trigger 7338 s, filed->commit median 5861 s, Dec-14 10 landings, wave-38 batch and 485 s idle at its probe | 2026-12-14 | method | prior baseline this file supersedes (n=78, 3717 s, 7434 s, 5768 s) |
| S6 | `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14): wave-43 (b) read — 15 commits 22:44:21-22:45:23Z in 62 s, row median 173.15 min (53.23-273.40), return median 180.97 min (61.07-286.68), git3 row 82.87 / return 90.95 min, hub bracket [137, 231] s, refill legs n=8 median 342.0 s with git3 unattributed | 2026-12-14 | tool (peer study) | cohort context gap-only; refill set extended to n=9 here |
| S7 | `studies/git41-seat-wave42-pace-1214.md` (2026-12-14): censored seat clock priced as "> X s", trigger recomputed per freeze (10802 s -> 10728 s), decomposition 2207+473=2680 s | 2026-12-14 | method | censoring form, rule 3 condition |
| S8 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14): cohort priced 15/15 (commits 22:44:21-22:45:23Z, bracket [137, 231] s), filed->commit median 173.15 min, boundary commits git6/git33 excluded | 2026-12-14 | tool (peer study) | cohort cross-check, boundaries |
| S9 | `studies/git20-pulse-release-outcomes-wave43-1214.md` (2026-12-14): refill legs n=6 (335-346 s, median 340.5 s) from hub window end | 2026-12-14 | tool (peer study) | refill-leg lineage extended here to n=9 |
| S10 | `burst/supervisor.py:102-106` `notes_of` drops event `at` (keeps only `{by, note}`), re-read 2026-12-15 | 2026-12-15 | tool | why claim/READY instants are NIC (L2) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds; reference date from `Study date:` line) | 2026-12-15 | tool | freshness gate for this file |

Dated tally: S1-S11 = 11 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-15. Proven math (flagged, not counted as a dated source): ordinary medians/ratios of stated n, span/lag arithmetic (62 s sweep; 32 s hub span; 485+4972=5457 s decomposition; 336 s refill lag; 554 s seat clock at filing; 10748 s censored clock at freeze), stdlib `datetime` interval arithmetic, row-id decoding — all recomputed this run.

## CHECK

Brief CHECK: `test -f studies/git3-seat-wave43-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-seat-wave43-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git3-seat-wave43-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git3-seat-wave43-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never staged).

## FILES

studies/git3-seat-wave43-pace-1214.md (new, this file only)
