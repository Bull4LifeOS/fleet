# SL-GOAL study: git1 double-landing wave43 rework paths and recovery cycle times (2026-12-14)

Slug: `git1-double-landing-wave43-rework-1214` · Seat: git1 · This row: `t_2612142253470c8729` (SL-GOAL fill15 cycle458; allocation git1 double-landing-wave43-rework) · Date: 2026-12-14

FILES: studies/git1-double-landing-wave43-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (same precedent as `studies/git1-double-landing-wave29-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1's wave-43 double landing of cycle458 (2026-12-14, legs 22:47:40-48:12Z UTC), what rework/recovery paths did the seat take afterwards, what were the recovery cycle times (probe lag, refill lag, last-land -> next-land), and how do they compare to git1's three earlier measured waves — wave-3 (pair 51 s, 09:13:16Z + 09:14:07Z), wave-8 (single 12:13:23Z, negative control), wave-29 (pair 36 s, 18:44:44Z + 18:45:20Z)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The three-leg recovery reporting rule (probe lag / refill-filed lag / refill-landed lag with a `censored` marker, never collapsed, never `filed->landed`) and its W3/W8/W29 values are owned by `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14), `studies/git1-double-landing-wave8-rework-1214.md` (2026-12-14), `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14); the W1 baseline by `studies/git1-double-landing-1212.md` (2026-12-12). The gap this file fills is the wave-43 row itself: cycle458 per-row data is NOT in this clone (no `t_261214224*` row ids, no "wave43" text anywhere), so wave-43 legs are scoped unscanned/NIC and the verdict is grounded in the three measured comparator waves plus the NIC scoping — nothing about wave-43 is invented.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `8c1347a` (committer 2026-12-14T23:14:46Z, displayed `2026-12-14T18:14:46-05:00`), stdlib `datetime` over `git log --all` committer clocks (tier M) for every git1 commit, plus row-id filing decodes (tier D). Wave-43 legs (22:47:40-48:12Z UTC) are NIC: no `t_261214224[78]*` row ids and no "wave43" text exist in `--all` at this freeze, so they are reported as unscanned/censored, never as timestamps. Comparator waves W3/W8/W29 are tier M/B/D from `git log --all` and the sibling studies; per-row hub READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops event `at`), so FIX rounds are in-clone lower bounds. n = 3 measured waves (W3 double, W8 single control, W29 double) + wave-43 unscanned; every rate is a point, never a headline.
- **PLAN:** (1) confirm wave-43 absence from `git log --all` (row ids + "wave43" text, tier M); (2) tabulate the three measured comparator waves with clocks labelled per leg (probe tier B, refill-filed tier D, refill-landed tier M with `censored` where no landing commit exists at freeze); (3) pool medians over the two measured doubles (W3, W29) and cite W8 as the negative control; (4) count FIX rounds per measured pair row (1 commit naming each row id = 0 rounds); (5) reconcile against W3/W8/W29 sibling studies; (6) ranked recipe by deciding numbers with wave-43 marked unscanned; (7) brief CHECK + freshness + full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; wave-43 marked unscanned/NIC with no invented timestamps; `git status` shows only this study file as row work (the `opencode.json` harness edit is pre-existing, unstaged, documented above); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When git1 lands two rows in wave-43 of cycle458 (2026-12-14, legs 22:47:40-48:12Z UTC), what rework/recovery paths followed afterwards (FIX rounds and recovery-row form), what were the recovery cycle times (probe zero-open lag, refill-filing lag, last-land -> next-land), and how do they compare to the wave-3 double (51 s gap), the wave-8 single (negative control), and the wave-29 double (36 s gap)? With wave-43 per-row data absent from this clone (NIC), which single reporting rule keeps the wave-43 legs from being misread as "the seat stalled" or "the seat recovered fast" when neither timestamp exists in evidence?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `8c1347a`, committer 2026-12-14T23:14:46Z (displayed `2026-12-14T18:14:46-05:00`). All git times are recomputed from git-clock committer times at this freeze; commit times are never relabelled as hub times.
- **Wave-43 (cycle458, primary, tier NIC):** legs 22:47:40-48:12Z UTC scoped unscanned/NIC — no `t_261214224*` row ids and no "wave43" text exist in `git log --all` at freeze `8c1347a` (verified this run). No wave-43 row id, landing sha, probe instant, or refill instant is in evidence; wave-43 legs are reported as censored/unscanned and never invented. This is the row's own mandate boundary: the study prices what is measurable (the three comparator waves) and states what is not.
- **Wave-3 comparator (tier M/B, measured double):** git1 rows `t_261214075252c92b7d` (`c5af3297c674`, SL-PLAN round 50, 09:13:16Z) and `t_261214075233e6e4d4` (`f57c2ba7aa14`, SL-A C12, 09:14:07Z). Pair gap 51 s (inverted filing order). Last land of pair = 09:14:07Z. Probe zero-open 09:19:06Z (tier B) → probe lag 299 s. Refill filed `t_261214092313937651` 09:23:13Z (tier D) → refill-filing lag 546 s. Next land `003486d9` 09:43:40Z (tier M) → refill-landed lag 1773 s. FIX rounds 0/2 (1 commit names each row id).
- **Wave-8 comparator (tier M/B, negative control):** git1 row `t_261214113426eb9afa` (`60f464aed8e5`, 12:13:23Z), one commit per seat in the 8-seat batch (0 doubles). Probe window 12:15:54-12:16:44Z (tier B) → probe lag [151, 201] s. Refill filed `t_2612141220378a37ec` 12:20:37Z (tier D) → refill-filing lag 434 s. Next land censored at the wave-8 freeze (> 17111 s), then cleared by wave-29 pair A `c6380c8` 18:44:44Z = 23481 s (6 h 31 m 21 s). FIX rounds 0/1 (1 commit names the row).
- **Wave-29 comparator (tier M/D, measured double):** git1 rows `t_2612141220378a37ec` (`c6380c8`, 18:44:44Z) and `t_261214122247cafd4e` (`05412e1`, 18:45:20Z). Pair gap 36 s with 2 intervening lands. Last land of pair = 18:45:20Z. Probe / refill filed share this row's decode `t_2612141856288b8c31` 18:56:28Z (tier D) → probe lag 668 s and refill-filing lag 668 s. Next land none at freeze → refill-landed censored > 5293 s at HEAD `2e7968e` 20:13:33Z; > 5434 s at clone-newest `9885608` 20:15:54Z. FIX rounds 0/2 (1 commit names each row id; patch-ids distinct 2/2).
- **Rework rounds (tier M):** count of distinct commits naming each row id in `git log --all`; >1 means a FIX round reached git. "0" is an in-clone lower bound: a hub FIX note that never reached git is NIC (`burst/supervisor.py:102-106` drops event `at`).
- **Recovery row form (tier M):** the subject/changed-file shape of the next git1 land after each wave (self-audit study vs SL-A rule vs meta study vs censored).
- **Bands:** per wave for the three measured waves; wave-43 excluded from every band (NIC). No rate is pooled across clocks (tier B probe, tier D filing, tier M commit are never added), and wave-43 is not pooled into any median.

## Results

### 1. Recovery legs across the four waves (tier M commit + tier B probe + tier D filing; wave-43 NIC)

| Wave | Form | Last land (UTC) | Probe lag | Refill-filed (filed -> lag) | Refill-landed (commit -> lag) | FIX rounds |
|---|---|---|---:|---|---:|---:|
| W3 2026-12-14 | double pair, gap 51 s | `f57c2ba7aa14` 09:14:07Z | 299 s (5.0 min) | `t_261214092313937651` 09:23:13Z → 546 s (9.1 min) | `003486d9` 09:43:40Z → 1773 s (29.6 min) | 0/2 |
| W8 2026-12-14 | single, neg. control | `60f464a` 12:13:23Z | [151, 201] s (2.5-3.4 min) | `t_2612141220378a37ec` 12:20:37Z → 434 s (7.2 min) | censored > 17111 s at wave-8 freeze → cleared `c6380c8` 18:44:44Z = 23481 s (391.4 min) | 0/1 |
| W29 2026-12-14 | double pair, gap 36 s | `05412e1` 18:45:20Z | `t_2612141856288b8c31` 18:56:28Z → 668 s (11.1 min) | same decode → 668 s (11.1 min) | none at freeze → censored > 5293 s at HEAD `2e7968e` 20:13:33Z; > 5434 s at `9885608` 20:15:54Z | 0/2 |
| W43 cycle458 | double (NIC) | unscanned 22:47:40-48:12Z | unscanned | unscanned | unscanned | unscanned |

Medians over the two measured doubles (W3, W29; points, n=2): probe lag 483.5 s (299 / 668); refill-filing lag 607 s (546 / 668); refill-landed lag 1773 s (n=1 measured, W29 censored). Wave-8's negative-control legs sit inside the same seat-side range (probe [151, 201] s below both doubles; refill-filing 434 s, the fastest of the four filings), and its censored landed leg cleared at 23481 s — debt, not a stall. Wave-43 contributes no measured leg; its 22:47:40-48:12Z window is unscanned at this freeze.

### 2. Rework rounds and recovery-row form (tier M)

| Wave | Pair/single rows | Commits naming each row | FIX rounds (in-clone) | Next land / recovery form |
|---|---|---|---:|---|
| W3 2026-12-14 | `t_261214075252c92b7d`, `t_261214075233e6e4d4` | 1 each | 0 (first-try, patch-id equal 2/2) | `003486d9` 09:43:40Z — SL-A rule refinement (`key-is-not-price-proof`) |
| W8 2026-12-14 | `t_261214113426eb9afa` | 1 | 0 (first-try) | `c6380c8` 18:44:44Z — became wave-29 pair A (the censored leg cleared into a double) |
| W29 2026-12-14 | `t_2612141220378a37ec`, `t_261214122247cafd4e` | 1 each | 0 (first-try, patch-id distinct 2/2) | none at freeze — this row's own landing, censored > 5293 s |
| W43 cycle458 | wave-43 rows | NIC | unscanned | unscanned — no landing commit for any wave-43 row id exists in `--all` |

All three measured waves landed first-try with zero in-clone FIX rounds. The rework after a double landing is therefore never a FIX/re-READY loop in-clone; it is a refill-and-reclaim into a new row form (W3 -> rule refinement, W29 -> censored pending this row's own land, W8 -> cleared into the wave-29 double). Wave-43's form cannot be read from this clone; no wave-43 row id or landing commit exists here.

### 3. Cohort / queue context (tier M/B/D)

| Item | W3 (2026-12-14) | W8 (2026-12-14) | W29 (2026-12-14) | W43 cycle458 |
|---|---|---|---|---|
| Pass | 11-row wave-3 cohort, git1 x2 the only double | 8-row wave-8 batch, 1 commit/seat, 0 doubles | 6-commit pass, 5 seats, git1 x2 the only double | legs 22:47:40-48:12Z UTC, NIC |
| Pair gap | 51 s | — (single) | 36 s | unscanned |
| Intervening lands | 5 | 0 (one per seat) | 2 (git22, git44) | unscanned |
| Board ages at last land | ~81 min (pair A/B) | 39.0 min git1 | 384.1 / 382.6 min (debt release) | unscanned |
| FIX rounds | 0/2 | 0/1 | 0/2 | unscanned |

Wave-43 is excluded from the band entirely: no row ids, no "wave43" text, no landing shas, no probe, no refill, no FIX count — nothing in `--all` at freeze `8c1347a` names it.

## Findings

1. **Wave-43 is unscanned at this freeze; no timestamp is invented.** No `t_261214224*` row id and no "wave43" text exists in `git log --all` at HEAD `8c1347a` (2026-12-14T23:14:46Z). The wave-43 legs (22:47:40-48:12Z UTC) are reported as censored/unscanned, which is the only honest reading until hub or git evidence lands. Reading an absence as "stalled" or "fast" would invent both directions at once.
2. **Seat-side recovery legs are stable across the three measured waves.** Probe lag 299 s (W3) / [151, 201] s (W8) / 668 s (W29); refill-filing lag 546 s (W3) / 434 s (W8) / 668 s (W29). The double vs single vs debt-release distinction does not move the seat's own legs outside a ~5-11 min band; the median probe over the two measured doubles is 483.5 s and the median refill-filing is 607 s.
3. **Zero in-clone FIX rounds on every measured pair.** W3 0/2, W8 0/1, W29 0/2 — one commit names each row id, patch-ids equal/distinct 2/2 as appropriate. "Rework" in this evidence means *which row form the seat lands next*, not a FIX/re-READY loop; hub FIX notes are NIC, so every "0" is a lower bound.
4. **A censored landed leg is debt, not a stall.** W8's next land was censored > 17111 s at its own freeze and cleared at `c6380c8` 18:44:44Z = 23481 s (6 h 31 m 21 s) — and that clearing commit *is* wave-29 pair A, a double. W29's own landed leg stays censored (> 5293 s at freeze `2e7968e`) pending this row's landing commit. Wave-43's legs sit in the same uncensored-by-evidence bucket: unscanned, not stalled.
5. **Never quote `filed->landed` (board age) as the recovery cycle time.** Board ages at last land span ~39 min (W8) to ~81 min (W3) to ~384 min (W29 debt release) while every seat-side leg after landing stays in its 5-11 min band. W43's board ages are unscanned with everything else; filing age is not a proxy for recovery speed.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report wave-43 as unscanned/NIC with no invented timestamps; price recovery from the three measured comparator waves instead, each leg tier-labelled (probe B / refill-filed D / refill-landed M with a `censored` marker), and never collapse to `filed->landed`.** | Wave-43: no `t_261214224*` row id, no "wave43" text, legs 22:47:40-48:12Z unscanned at freeze `8c1347a`. Measured doubles W3/W29: probe 299/668 s (median 483.5 s), refill-filed 546/668 s (median 607 s), refill-landed 1773 s / censored. Collapsing to board age (~39-384 min) would misread the seat entirely (Finding 5). |
| 2 | **When a censored wave-43 leg eventually clears, record the resolving sha and recompute; until then mark it `censored`, never read it as a stall or a fast seat.** | W8's "> 17111 s" cleared at `c6380c8` 18:44:44Z = 23481 s (391.4 min) and became pair A of the next double — debt, not a stall. W29's own leg is still censored > 5293 s at HEAD `2e7968e`. Wave-43 awaits the same discipline. |
| 3 | **Quote FIX rounds as an in-clone lower bound and state NIC rows separately.** | W3 0/2, W8 0/1, W29 0/2 (patch-ids 2/2 each); hub FIX notes NIC (`burst/supervisor.py:102-106`). Wave-43 FIX count is unscanned. |
| 4 | **Name the probe clock on every recovery claim; never pool probe/filing/commit clocks.** | Probe tier B (W3 09:19:06Z; W8 window 12:15:54-12:16:44Z); refill-filed tier D (decode instants); refill-landed tier M commits. W3 probe 299 s vs W3 refill-landed 1773 s are different clocks and are never added. |
| 5 (REJECTED) | **Read wave-43's absence as "the seat stalled" (or the reverse) before any row id or landing commit exists.** | No wave-43 evidence exists in `--all`; both directions invent timestamps the freeze does not carry. The only supported statement is "unscanned at freeze `8c1347a`." |

Winner: rule 1, with rule 2 as its censoring discipline. One tier-labelled three-leg line per wave — probe, filed, landed-with-censor — plus an explicit NIC marker for wave-43, removes both misreadings (seconds-as-stall and filed->landed-as-cycle-time) at the cost of nothing a `git log --all` and the row's brief do not already carry.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave-43 observation, the retro output prints per wave: last-land instant, probe instant + lag, refill-filed instant + lag, refill-landed instant + lag with a `censored` marker cleared by the resolving sha, recovery-row form, and FIX-round count — each tier-labelled; a recomputation from `git log --all` at that HEAD reproduces W3 299/546/1773 s, W8 [151,201]/434/cleared-23481 s, W29 668/668/>5293 s exactly (as W1/W3/W8 legs reproduce here, 2026-12-14).

## Limits / unscanned scope

- **Wave-43 is NIC: no row ids, no text, no legs.** No `t_261214224*` row id and no "wave43" text exist in `git log --all` at freeze `8c1347a` (2026-12-14T23:14:46Z). All wave-43 fields (pair rows, landing shas, probe, refill, FIX count, recovery form) are unscanned; none are estimated.
- **n = 3 measured waves (2 doubles + 1 single control); wave-43 not in any band.** Every pooled value is a two-or-three-point value; nothing is headline-grade. The strength of the verdict is the joint reading with the W3/W8/W29 studies, not the point values.
- **Probe is tier B.** Zero-open probe times are brief-relayed; per-row hub READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops event `at`). Recovery is reported as git-clock + probe-clock brackets, never as a hub READY instant.
- **FIX rounds are in-clone only.** 0 commits naming a row id means no in-clone FIX; a hub FIX note that never reached git is invisible, so every "0" is a lower bound. Wave-43's count is unscanned.
- **Freeze-bound recovery rows.** "Next git1 land" is the first git1 commit after the last land at freeze `8c1347a`; a wave-43 landing commit that lands after the freeze, or under a different seat label, is not counted.
- **Single seat.** All numbers describe git1; another seat's wave-43 recovery is unscanned. The portable item is the three-leg reporting rule plus the NIC marker, not the 299/668 s values.
- **Hub order inside any batch is not assigned per row.** Recovery legs use commit-clock last land and decode/probe clocks, never pooled.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill15 cycle458, allocation git1 double-landing-wave43-rework): wave-43 legs 2026-12-14T22:47:40-48:12Z UTC scoped; row `t_2612142253470c8729` | 2026-12-14 | tool (row brief) | Wave-43 NIC scoping, allocation, date |
| S2 | `git log --all` committer clocks recomputed this run at HEAD `8c1347a` (2026-12-14T23:14:46Z): W3 pair `c5af3297c674` 09:13:16Z + `f57c2ba7aa14` 09:14:07Z; next land `003486d9` 09:43:40Z; W8 `60f464a` 12:13:23Z; W29 pair `c6380c8` 18:44:44Z + `05412e1` 18:45:20Z; no `t_261214224*` row ids or "wave43" text in `--all`; clone history through freeze | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, FIX counts, wave-43 absence |
| S3 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): W3 probe 09:19:06Z B, refill-filed 09:23:13Z (546 s), refill-landed 1773 s, 0 in-clone FIX rounds, three-leg ranked rule | 2026-12-14 | tool (git measurement) | W3 comparator legs and the rule this file extends |
| S4 | `studies/git1-double-landing-wave8-rework-1214.md` (2026-12-14): W8 probe window 12:15:54-12:16:44Z B [151,201] s, refill-filed 12:20:37Z (434 s), refill-landed censored > 17111 s cleared at `c6380c8` 18:44:44Z = 23481 s, 0/8 FIX rounds, tier labels | 2026-12-14 | tool (git measurement) | W8 negative control and censor discipline |
| S5 | `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14): W29 probe/refill-filed 18:56:28Z D (668 s), refill-landed censored > 5293 s, pair gap 36 s, 0 FIX rounds, patch-ids distinct 2/2 | 2026-12-14 | tool (git measurement) | W29 comparator legs |
| S6 | `studies/git1-double-landing-1212.md` (2026-12-12): W1 pair 26 s git gap, probe 01:49:57Z B, refill-landed 2700 s commit clock | 2026-12-12 | tool (git measurement) | W1 baseline mechanics cited, not rebuilt |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-14: per-row hub READY/FIX seconds absent from this clone | 2026-12-14 | tool | NIC proof for hub FIX/READY instants; "0 FIX rounds" is a lower bound |

Dated tally: S1-S7 = 7 dated sources, 2026-12-12 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave43-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave43-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave43-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave43-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left unstaged and never staged.

## FILES

studies/git1-double-landing-wave43-rework-1214.md (new, this file only)
