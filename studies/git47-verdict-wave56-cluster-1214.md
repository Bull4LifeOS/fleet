# git47 verdict-wave56-cluster 1214: verdict cluster timing inside the wave-56 batch (git train 2026-12-15T02:14:40-02:15:31Z, hub window 2026-12-15T02:17:27-02:18:24Z, 23 landed rows)

Study date: 2026-12-15

Slug: `git47-verdict-wave56-cluster-1214` · Seat: git47 · This row: `t_261215022816c53fc5` (SL-GOAL fill24 cycle477; allocation git47 verdict-wave56-cluster; filed 2026-12-15T02:28:16Z by row-id decode, tier D) · Scope: for the wave-56 landing event — 23 rows landed git at hub window 2026-12-15T02:17:27Z-02:18:24Z (proofs PASS; seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, with git1 routing-out per the brief) — how are those verdicts clustered in time: how many clusters on each clock, burst spans, inter-verdict gaps and where the long gaps sit, the leg between the git train and the hub window, band and subset sensitivity, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave56-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git47-verdict-wave56-cluster-1214.md` absent; brief CHECK red on the absent file. Sibling wave-56 verdict files absent at freeze (git39 verdict-cluster-timing-wave56, git49 verdict-wave56-cluster-b, git35 verdict-wave56-ordering, git43 verdict-wave56-ordering-b — checked 2026-12-15); no `studies/*wave56*` file exists in this clone at HEAD `59f18ce` (2026-12-15). Brief probe facts (2026-12-15, quoted, not edited): claimed27 todo0 blocked15 at probe; zero-open 24 seats git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (23 landed + git1 routing-out); doubles git2,3,10,14,16,21,24,27; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cited, not edited); scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15: `git status --porcelain` -> ` M opencode.json`) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-56 batch (hub 2026-12-15T02:17:27Z-02:18:24Z, 23 landed rows, proofs PASS; git1 routing-out), how are verdicts clustered in time — one burst or several on each clock, burst span, inter-verdict gaps and where the long gaps sit, the git-to-hub posting leg, band and subset sensitivity (in-clone train n=24 vs brief landed n=23 vs boundary segment n=25), inter-batch rhythm, and which clocks are measurable here versus NIC? Deliverable: this file only — question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, successive gaps <=120 s), the two-clocks discipline and the conditional-bounds method are owned by `studies/lander-wave-batching-1210.md` (2026-12-11) and this seat's predecessor `studies/git47-verdict-wave51-cluster-1214.md` (2026-12-15; git median 3.0 s both subsets, max 17 s mid-train, CV 0.893/0.924, leg [130,266] s, hub 2.32 s/verdict), with wave-55 ordering/leg readings from `studies/git23-verdict-wave55-ordering-1214.md` (2026-12-15; train n=8 01:58:45-01:59:00Z, hub leg [109,150] s only under a flagged end-parse). Wave-56 gaps no prior file prices: (1) it breaks the wave-45..51 "two clusters at the house rule" pattern — the git-to-hub bridge gap is 116 s, 4 s under the 120 s break, so the merged-cluster verdict flips on the bridge gap, not on the leg bracket; (2) its git train is the tightest large-n train in the series (max gap 4 s at n=24, one cluster even at a 5 s band, vs wave-51 needing >=30 s); (3) its pre-train boundary commit (`9d9d063`, git10, 2 s before git1) forces a seat-set-vs-time-segment decision that must be priced, not assumed.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce` (tier M): `git log --first-parent` committer epochs (converted to UTC) for the contiguous segment `9d9d063..ce798d3`, 2026-12-15T02:14:38-02:15:31Z (53 s), whose 24 commits after the first carry exactly the brief's zero-open seats; author==committer 25/25 on the segment; builder tips readable 0/24 (`git log --all --grep=<row>` returns the squash only for every wave-56 row). Hub window, landed-23/routing-out split and probe mix from this row's brief (tier B, 2026-12-15). Filed times by row-id decode (tier D). Tier NIC: per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-15), builder tips, claim stamps — never imputed.
- **PLAN:** (1) stand-down above; (2) fix cohort sets: primary zero-open train n=24 (DECIDED: seat-set match to the brief), brief landed subset n=23 as sensitivity (train minus git1 routing-out), boundary segment n=25 including git10 as a second sensitivity; (3) recompute git gaps, median/mean/CV/max-gap position and band sensitivity (3/5/10/30/60/120 s) on all three sets; (4) derive conditional hub bounds from the 57 s aggregate window (proven math, flagged); (5) quote the git-to-hub bridge gap (last git commit -> first hub verdict) separately from the pairing leg bracket and test both against the 120 s break; (6) place wave-56 in the 2026-12-15 verdict-cluster series (waves 45/47/49/51/53/55) and the wave-55->56 rhythm; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) restore the harness `opencode.json` edit and commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), per in-tree precedent (`studies/git47-verdict-wave51-cluster-1214.md:19`, 2026-12-15), so this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 23 rows the brief lists as landed git in the wave-56 window (hub 2026-12-15T02:17:27Z-02:18:24Z, proofs PASS; git1 routing-out) — how are those verdicts clustered in time: one burst or several on each clock, how wide, how long between verdicts and where do the long gaps sit, how far does the hub verdict clock sit from the git commit clock, does the answer change between the in-clone train (n=24), the brief's landed subset (n=23) and the boundary segment (n=25), and which clocks are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row landed in-clone, so the git clock times LANDED commits only. Hub-side *ordering* of the verdicts is git35's and git43's allocation on this cohort (brief, 2026-12-15) and is cited, not duplicated; git39/git49 own the sibling wave-56 verdict-cluster reads (absent at freeze, cited gap-only); this file owns the git47 seat's cluster-timing read.

Bands, fixed before results (2026-12-15): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11, via `studies/git47-verdict-wave51-cluster-1214.md:25`, 2026-12-15); big clusters = n>=3 rows; condensation = span / (n-1) seconds per verdict; rate = n / span; CV = population standard deviation / mean of the gap list; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail. Sensitivity bands 3/5/10/30/60/120 s are also reported so the band choice is never hidden, plus the merged-clock split band (<116 s) that the bridge gap decides.

## Method

Row sets (all times UTC; tiers: M = measured in git this run, B = brief/hub relayed, D = row-id decode, NIC = not in clone):

- **Wave-56 zero-open train (primary, tier M, n=24):** the 24 contiguous first-parent commits `9a85163..ce798d3` (git1 first at 2026-12-15T02:14:40Z through git9 last at 02:15:31Z, 51 s span), one single-file studies commit per seat, seats exactly the brief's zero-open list git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (tier M, measured 2026-12-15). DECIDED: primary = the seat-set-matched train n=24, because its seats match the brief's emptied-seat definition row for row and the wave-51 precedent (`studies/git47-verdict-wave51-cluster-1214.md:31`, 2026-12-15) priced its routing-out commits in-train; no clock is relabelled.
- **Brief landed subset (sensitivity, n=23):** the brief counts 23 hub-landed rows plus git1 routing-out. git1 carries the first train commit in-clone (`9a85163`, 02:14:40Z), so the subset is priced, not assumed: every git-clock result is quoted at n=24 and at n=23 (train minus git1; first subset commit git46 `4010aa8` 02:14:42Z). The hub clock exists only for this subset (tier B window, n=23 flips).
- **Boundary segment (sensitivity, n=25):** the contiguous <=120 s segment ending at git9 starts one commit earlier, `9d9d063` (burst agent git10, SL-A subject, row `t_261214235325f5da5e` filed 2026-12-14T23:53:25Z tier D, 02:14:38Z) — git10 is in neither the brief's landed list nor its zero-open list (it appears in the brief's doubles and blocked lists, 2026-12-15). Its gap to git1 is 2 s, indistinguishable from in-train gaps, so n=25 is quoted as a boundary sensitivity; time-isolation before the primary train is therefore artificial (the real <=120 s segment is n=25), and isolation before the segment is 938 s after `871754b` (wave-55 train end, 01:59:00Z, tier M). This seat-set-vs-segment discrepancy is stated, not resolved (see Limits).
- **Neighbour batches (tier M/B):** wave-55 git train 2026-12-15T01:58:45-01:59:00Z (n=8, 15 s; `studies/git23-verdict-wave55-ordering-1214.md:54`, 2026-12-15, tier M there, re-measured in this clone's log 2026-12-15) gives the preceding land-clock edge; its hub window is relayed there only in compressed form with a flagged end-parse (02:01:15Z), so hub-clock rhythm into wave-56 is quoted only under that flag. Isolation after the wave-56 train in this clone: next first-parent commit `2655318` (git3) at 02:29:14Z, 823 s after git9 (tier M) — a mixed delayed-squash batch, not a brief-named cohort, so it bounds but does not name the next wave.

Time fields (never conflated, all UTC):

- **Tier M (commit):** git committer time converted to UTC (offsets -05:00 in this clone; an unconverted reading is 5 h wrong). Per-row gaps/order on this clock are measured, but committer order is never quoted as hub order.
- **Tier B (brief/hub relayed):** aggregate hub window 02:17:27Z-02:18:24Z (57 s, 23 flips, proofs PASS); used only as a window-level bound.
- **Tier D (decoded):** row-id filing time, first 12 digits as YYMMDDHHMMSS UTC. This row `t_261215022816c53fc5` decodes to 2026-12-15T02:28:16Z — a post-wave-56 refill (592 s after the hub window end), not a wave-56 landing; excluded from both cohorts.
- **Tier NIC:** per-row hub verdict seconds, builder-tip times (0/24 readable, measured 2026-12-15), claim stamps.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; condensation = span/(n-1); the git-to-hub **bridge gap** = last git commit -> first hub verdict (an aggregate successive gap in the merged timeline, exact without per-row hub seconds); the **leg bracket** = [bridge gap, first git commit -> last hub verdict] over all possible pairings, following `studies/git47-verdict-wave51-cluster-1214.md:42,94-101` (2026-12-15). For the hub window only conditional bounds are stateable, because the gap sum (the 57 s span) is fixed even though the gap list is NIC. Merged-clock clustering follows the successive-gap definition on the union timeline: git gaps, then the bridge gap, then hub gaps (each hub gap <= the 57 s hub span by non-negativity, proven math).

## Results

### Wave-56 on the git clock (tier M, measured 2026-12-15; all 2026-12-15)

Chronological seat order (n=24): git1→git46→git8→git32→git6→git7→git5→git4→git43→git47→git2→git20→git40→git35→git49→git13→git42→git45→git11→git34→git50→git19→git39→git9. Gaps (s): **2, 3, 3, 2, 2, 2, 2, 3, 3, 1, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 1, 2, 3**. Sum = 51 s span, n=24. Cohort mix (fill tags in subjects, tier M): fill25-cycle470 x14, fill6-cycle471 x3, fill13-cycle467 x2, fill10-cycle469 x2, fill6-cycle466 x2, fill9-cycle460 x1 — six cohorts in one train.

| Field | n=24 train (primary) | n=23 landed subset | n=25 boundary segment | Source |
|---|---|---|---|---|
| Span | 51 s (02:14:40Z-02:15:31Z) | 49 s (02:14:42Z-02:15:31Z) | 53 s (02:14:38Z-02:15:31Z) | tier M |
| Median gap | 2.0 s | 2.0 s | 2.0 s | sorted gaps, this run |
| Quartiles (exclusive) | Q1 2.0 s, median 2.0 s, Q3 3.0 s | Q1 2.0 s, median 2.0 s, Q3 3.0 s | Q1 2.0 s, median 2.0 s, Q3 2.75 s | proven computation |
| Mean gap = condensation | 51/23 = 2.22 s/verdict | 49/22 = 2.23 s/verdict | 53/24 = 2.21 s/verdict | proven math |
| Rate | 24/51 = 0.471 commits/s (window rate) | 23/49 = 0.469 commits/s | 25/53 = 0.472 commits/s | proven math |
| Max gap | 4 s, gap #19 of 23 (git11→git34), position 18/22 = 0.818 | 4 s, gap #18 of 22 (git11→git34), position 17/21 = 0.810 | 4 s, gap #20 of 24 (git11→git34), position 19/23 = 0.826 | tier M |
| Min gap | 1 s (git47→git2; also git50→git19) | 1 s (same seats) | 1 s (same seats) | tier M |
| CV | 0.296 (pstdev 0.66 s / mean 2.22 s) | 0.301 (pstdev 0.67 s / mean 2.23 s) | 0.292 (pstdev 0.64 s / mean 2.21 s) | proven computation |

The train has no pause at all: its largest successive gap is 4 s, inside the last fifth (position 0.818, git11→git34, both fill25-cycle470 seats), and 22/23 gaps are <=3 s. There is no head/tail deceleration and no isolated singleton (contrast wave-51's 17 s + 11 s mid-train pause, `studies/git47-verdict-wave51-cluster-1214.md:65`, 2026-12-15): CV 0.296 is the tightest large-n shape in the dated series (wave-51: 0.893; wave-49: 0.520 on n=13, 2026-12-15). Excluding git1 (routing-out) or including git10 (boundary) moves no git-clock median, quartile or max-gap seat; span moves 49-53 s and CV 0.292-0.301 across the three sets. This seat's own earlier commit (`a2c8a63`, git47 verdict-wave51-cluster, 02:15:02Z, gap #10 is the train minimum 1 s into git2) sits inside the train; this refill row (filed 2026-12-15T02:28:16Z, 592 s after the hub window end) is not part of it.

### Band sensitivity (git clock, tier M; merged clock below)

| Break band | n=24 clusters | n=23 clusters | n=25 clusters | Reading |
|---:|---|---|---|---|
| 3 s | 2 (19, 5) | 2 (17, 6) | 2 (20, 5) | only the single 4 s gap (git11→git34) exceeds 3 s |
| 5 s / 10 s / 30 s / 60 s / 120 s (house rule) | 1 (24) | 1 (23) | 1 (25) | one cluster on every subset at every band >=5 s |

At the house >120 s rule wave-56 is one git cluster on every subset — and, unlike wave-51 (first split at 10 s), it stays one cluster down to a 5 s band; the first split that matters is at 3 s, isolating the last five commits (git34…git9) behind the lone 4 s gap. The git clock alone never decides the merged answer; the bridge gap below does.

### Wave-56 on the hub clock (tier B window + conditional bounds, proven math; n=23 only)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 23 | B |
| Hub window | 2026-12-15T02:17:27Z-02:18:24Z, span 57 s | B |
| Clusters at >120 s rule | 1 cluster, n=23, span 57 s (inference from the aggregate window: every hub gap <= 57 s, proven) | B + inference |
| Mean gap | 57/22 = 2.59 s, conditional on window = first-to-last | B + proven math |
| Median gap | in [0, 4.97] s, conditional bound only (sorted-gap bound (57/12 + 57/11)/2) | proven math |
| Max gap | in [2.59, 57] s, conditional bound only | proven math |
| Max-gap position, CV, per-row order | NIC | — |
| Rate | 23/57 = 0.404 landings/s (window rate, not a per-row rate) | B + proven math |

Hub condensation 2.59 s/verdict sits above the 2.25 s/verdict plateau floor (waves 47/49, 2026-12-15) by 0.34 s (+15%) and inside the dated hub range (2.25-3.47 s/verdict, waves 28-49 to 2026-12-15, via `studies/git47-verdict-wave51-cluster-1214.md:135`, 2026-12-15): the plateau does not break downward at n=23, but wave-56 is the loosest hub window-rate in the 47/49/51 sequence (2.25, 2.25, 2.32, now 2.59). These are intervals, never point estimates.

### The posting leg and the bridge gap: one merged cluster at the house rule, by 4 s (derived bracket)

| Pairing bound (n=23 landed subset, the hub-clock cohort) | Seconds |
|---|---|
| **Bridge gap: latest subset git commit (02:15:31Z, git9) -> earliest hub verdict (02:17:27Z)** | **116 s (exact aggregate successive gap)** |
| Latest subset git commit -> latest hub verdict | 173 s |
| Earliest subset git commit (02:14:42Z, git46) -> earliest hub verdict | 165 s |
| Earliest subset git commit -> latest hub verdict (maximum pairing) | 222 s (leg bracket [116, 222] s) |
| Sensitivity: n=24 train bracket vs the same hub window (mismatched cohort — git1 has no hub flip per the brief) | [116, 224] s |
| Sensitivity: n=25 boundary segment bracket | [116, 226] s |

The bridge gap is 116 s on every subset (git9 is last on all three). Git gaps are <=4 s, hub gaps are <=57 s (proven from the window span), and the bridge is 116 s — **every successive gap in the merged union timeline is <=120 s, so wave-56 is ONE merged cluster at the house rule, by a 4 s margin (120-116).** At any band <116 s the bridge breaks it into two clusters (git train + hub window). This reverses the wave-45..51 pattern, where the bridge gap equalled the leg-bracket lower bound above 120 s (wave-51: 130 s, `studies/git47-verdict-wave51-cluster-1214.md:96-101`, 2026-12-15) and the merged event read as two clusters. The methodological lesson is in the bracket: the [116,222] s leg bracket *straddles* the 120 s break, so no bracket-extreme argument (neither "all pairings >120" nor "first-to-first lag 165 s >120") decides merged clustering — the bridge gap (the bracket's lower bound, an actual successive gap) is the deciding number, and here it falls on the one-cluster side. The margin is small relative to the dated leg band [126,208] s (waves 33/39/46/47/49, 2026-12-15): wave-56's bridge (116 s) is the first below that band's floor in the dual-clock series, and its classification would flip on a 5 s slower relay. Times are second-resolution (tier M committer epochs; tier B window relayed to the second), so the 4 s margin is above rounding slop but is not a comfortable constant.

### Inter-batch rhythm (tier M/B brackets)

| Edge | Value |
|---|---|
| Wave-55 git train end (01:59:00Z) -> wave-56 git train start (02:14:40Z, n=24) | 940 s (minimum land-clock edge) |
| Wave-55 git train start (01:58:45Z) -> wave-56 git train end (02:15:31Z) | 1006 s (maximum land-clock edge) |
| Wave-55 hub start (02:00:49Z) -> wave-56 hub start (02:17:27Z) | 998 s (start-to-start, tier B both sides) |
| Wave-55 hub end parsed 02:01:15Z -> wave-56 hub end (02:18:24Z) | 1029 s (end-to-end, wave-55 end is a flagged parse, see Limits) |
| Wave-56 git train end (02:15:31Z) -> next first-parent commit `2655318` (02:29:14Z) | 823 s (isolation after, tier M; next batch not brief-named) |

The wave-55→56 land edge [940, 1006] s brackets the ~15-17 min land cadence carried through waves 47-55 (2026-12-15): no rhythm break on either clock. Busy spans against the land edge are small: the 51 s git span is ~5% of the 973 s edge midpoint — a conditional duty figure only (see Limits). The refill lag shortened again: this row filed 592 s after the hub window end (649 s after hub start; 765 s after the git train end), against wave-55's 491 s land->refill lag on its own definition (`studies/git23-verdict-wave55-ordering-1214.md:146`, 2026-12-15; definitions differ — git-end vs commit-end — so the two lags are stated side by side, not trended). Seven cycle477 refill branch refs are visible in this clone (filed 02:28:09Z-02:28:19Z tier D, gaps 2,2,1,2,2,1 s, span 10 s, tips all `59f18ce`); seat attribution is brief-readable only for this row (git47, #5 of the visible 7) and the remaining 17 of 24 refill rows are not in this clone — no refill-train rate is claimed (see Limits).

### Wave-56 in the verdict-cluster series (landed studies, dated)

| Wave | n | Span | Clock basis | Per-row shape |
|---|---:|---:|---|---|
| wave-45 (`studies/git47-verdict-wave45-cluster-1214.md`, 2026-12-15) | 12 | 61 s git / 32 s hub | both clocks | git median 4.0 s, max 13 s at tail (0.9), CV 0.582; leg [147,240] s |
| wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15) | 5 | 15 s git / 9 s hub | both clocks | git median 3.5 s, CV 0.221; leg [143,167] s; hub 2.25 s/verdict |
| wave-49 (`studies/git17-verdict-cluster-timing-wave49-1214.md`, 2026-12-15) | 13 | 29 s git / 27 s hub | both clocks | git median 2.0 s, max 6 s tail, CV 0.520; leg [128,184] s; hub 2.25 s/verdict |
| wave-51 (`studies/git47-verdict-wave51-cluster-1214.md`, 2026-12-15) | 25 train / 23 landed | 92 s git (85 s subset) / 51 s hub | both clocks, per-row git | git median 3.0 s both subsets, max 17 s mid-train (0.652), CV 0.893/0.924; leg [130,266] s (n=23); hub 2.32 s/verdict; bridge 130 s |
| wave-53 (`studies/git23-verdict-wave53-ordering-1214.md`, 2026-12-15) | 8 | 13 s git | git clock + hub leg | leg [126,157] s (via wave-55 ordering read, 2026-12-15) |
| wave-55 (`studies/git23-verdict-wave55-ordering-1214.md`, 2026-12-15) | 8 | 15 s git / 26 s hub (parsed end) | both clocks, hub end flagged | git median 2.0 s, gaps 2,2,2,2,2,2,3; leg [109,150] s conditional on parse; bridge 109 s conditional |
| **wave-56 (this read)** | **24 train / 23 landed** | **51 s git (49 s subset) / 57 s hub** | **both clocks, per-row git** | **git median 2.0 s all subsets, max 4 s at 0.818, CV 0.296-0.301 (tightest large-n); leg bracket [116,222] s (n=23); bridge 116 s ⇒ one merged cluster at house rule by 4 s; hub 2.59 s/verdict** |

Wave-56 ties wave-51 for the largest landed n in the series (23) and is the second-largest train (24 vs 25). Its git median (2.0 s) sits at the series floor on every subset; its CV is the tightest at n>=12; and it is the first dual-clock wave whose bridge gap (116 s, tier M/B exact, no parse) falls below the 120 s house break — wave-55's 109 s bridge rests on a flagged end-parse and does not count as a precedent break (2026-12-15). Consistency check on the wave-51 winner's follow-up predictions (`studies/git47-verdict-wave51-cluster-1214.md:154`, 2026-12-15): (a) git median inside 2.0-4.0 s — holds (2.0 s on all subsets); (b) leg bracket entirely above 120 s — **refuted** (bridge 116 s); (c) hub condensation within 3% of 2.25 — refuted above (2.59 s, +15%), though the plateau-floor form (no fall below 2.25 at n>=13) holds. Prediction (b)'s refutation is this wave's headline: above-120 s legs are a waves-45..51 regularity, not a constant to carry.

## Findings

F1. **Wave-56 is one cluster on each clock and one merged cluster at the house rule — by the bridge gap, not by the leg bracket.** Git train (n=24, 51 s, max gap 4 s) is one cluster even at a 5 s band; the hub window (23 verdicts, 57 s) is one cluster by span bound (every hub gap <=57 s). Across clocks, the bridge gap (last git 02:15:31Z -> first hub 02:17:27Z) is 116 s <= 120 s, so the merged union is a single successive-gap cluster — the first unflagged break in the waves-45..51 two-cluster pattern (bridges 147+/143+/128+/130 s lower bounds, 2026-12-15). The leg bracket [116,222] s straddles the break and decides nothing by itself; quoting the bracket's upper extreme or the order-preserved first-to-first lag (165 s) as a cluster break would misread this wave. Margin: 4 s — real at second resolution, fragile as a constant.

F2. **The git train is uniformly tight; its only long gap is a 4 s step near the tail.** All 23 gaps are 1-4 s (22/23 <=3 s); the max (git11→git34, position 0.818) isolates nothing at any band >=5 s and only splits off the last five commits at a 3 s band. CV 0.296 (n=24) / 0.301 (n=23) / 0.292 (n=25) is the tightest large-n shape in the series — contrast wave-51's localised 17 s + 11 s pause (CV 0.893) and wave-45's tail deceleration (2026-12-15). A multi-cohort train (six fill cohorts, 14/24 from fill25-cycle470) still lands as one metronome: cohort is not the gap structure here (ordering facet owned by git35/git43, cited not duplicated).

F3. **Subset and boundary choices move nothing that matters on the git clock — but the boundary segment exposes a seat-set definition caveat.** Median 2.0 s, Q1 2.0 s, max-gap seat (git11→git34), and one-cluster-at-5 s structure are identical at n=23, n=24 and n=25; only span (49/51/53 s) and CV (0.292-0.301) move. The hub clock and the [116,222] s leg belong to the n=23 subset alone (git1 routing-out; git10 boundary has no hub flip in the brief either). Caveat priced, not hidden: the <=120 s time segment is n=25 (git10 `9d9d063` sits 2 s before git1), so "isolation before" for the n=24 train is a seat-set boundary, not a time gap — the train's time isolation (938 s) belongs to the n=25 segment.

F4. **Wave-56 is git-measurable where hub-only waves were not — and tip-measurable nowhere.** All 24 per-row commit times exist 116-224 s before the hub window pairings (tier M, this run); zero train commits fall inside 02:17:27-02:18:24Z. But builder tips are readable 0/24 (every row returns its squash only, measured 2026-12-15), so no tip-FIFO or queue-wait read is possible on this batch — the wave-55 ordering mechanism (`studies/git23-verdict-wave55-ordering-1214.md:68,151`, 2026-12-15) is untestable here, exactly as at wave-51's intervening train (0/25). Caveat: committer order is never hub order (hub per-row order remains NIC and is git35/git43's facet).

F5. **The hub window still bounds its gap distribution conditionally, and the plateau floor holds while the window rate loosens.** On the min-to-max reading, 22 non-negative gaps sum to 57 s: mean exactly 2.59 s, median in [0, 4.97] s, max gap in [2.59, 57] s (proven math). Position and CV on the hub clock stay NIC. Condensation 2.59 s/verdict (n=23) is +15% over the 2.25 plateau (waves 47, 49) and +12% over wave-51's 2.32, inside the dated range 2.25-3.47 s/verdict (2026-12-15) — the wave-51 prediction "within 3% of plateau" fails upward; the floor form (never below 2.25) holds. As in the wave-49/51 reads, these are intervals, never point estimates.

F6. **Land rhythm carries ([940,1006] s); the bridge modernisation is the only break.** The wave-55→56 git edge [940,1006] s and hub start-to-start 998 s continue the ~15-17 min cadence (2026-12-15); isolation after is 823 s to the next (unnamed) first-parent commit. Against that stable cadence, the posting bridge fell to 116 s — the first sub-120 s bridge at full timestamp precision — refuting the wave-51 winner's leg prediction (b) while its median prediction (a) holds. The ~5% git duty figure (51 s span vs 973 s edge midpoint) is conditional on the land edge and is not a verdict-clock duty.

## Ranked recipe: verdict-cluster timing rule for wave-56-style batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote two clocks and decide merged clustering by the bridge gap, on the named subset: "git train n=24, 51 s, median gap 2.0 s, max 4 s at 0.818, CV 0.296 (subset n=23: 49 s, median 2.0 s, CV 0.301); hub window n=23, 57 s, mean-gap bound 2.59 s; bridge gap 116 s <= 120 s break ⇒ one merged cluster at house rule (margin 4 s); leg bracket [116,222] s straddles the break and decides nothing alone."** Deciding numbers: git gaps 2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 sum 51 s (tier M, measured 2026-12-15); bridge = 02:17:27Z − 02:15:31Z = 116 s (tier B×M); first unflagged sub-120 s bridge in the waves-45..55 series (2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Always report band sensitivity with the cluster count, on both clocks and across the bridge: "git: 3 s→2 clusters (19,5), ≥5 s→1 (24); merged: ≥116 s→1, <116 s→2."** Deciding numbers: only one git gap (the 4 s) exceeds 3 s (1/23 gaps); hub gaps each ≤57 s by span bound (proven); the bridge (116 s) is the only merged gap anywhere near the house break. A single-band quote at 120 s hides both the 4 s margin and the git train's 5 s-band robustness. | 5 | 5 | 5 | 5 | **5.00** |
| 3 | **For a hub-only window, quote conditional gap bounds, never points: "mean 2.59 s; median in [0,4.97] s; max gap in [2.59,57] s; position/CV NIC."** Deciding numbers: 22 non-negative gaps summing to the 57 s tier-B window (proven math); precedent `studies/git47-verdict-wave51-cluster-1214.md:85-86` (2026-12-15). | 4 | 4 | 5 | 5 | **4.35** |
| 4 | **Never infer seat synchrony from a tight verdict cluster; report the filed spread where readable.** Deciding numbers: the wave-56 cohort filed across 129.77 min (2026-12-14T23:12:36Z git2 `t_2612142312368eee68` to 2026-12-15T01:22:22Z git39 `t_261215012222f2b77f`, tier D) while its git train spans 51 s and its hub window 57 s — a 152.7× compression (7786 s / 51 s, proven math on decoded times). | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Merge the clocks into one homogeneous burst span (02:14:40Z-02:18:24Z, 224 s) quoted with a single cadence, or decide merged clustering from the leg-bracket extremes / first-to-first lag (165 s).** Refuted on this batch's own numbers: the 224 s span mixes a 51 s train (gaps ≤4 s), a 116 s bridge with no verdicts in it, and a 57 s hub window (conditional mean gap 2.59 s); the bracket [116,222] s straddles the break by construction (width = span sum), and the 165 s first-to-first lag assumes order preservation that is NIC here (2026-12-15). One merged *cluster* at the house rule is correct; one merged *cadence* is not. | 2 | 3 | 5 | 1 | **2.70** |
| 6 (REJECTED) | **Publish a hub point median/gap list or per-row hub order for wave-56.** Refuted: per-row hub seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops `at`, re-read 2026-12-15) and builder tips are 0/24 readable (measured 2026-12-15); only conditional bounds exist, and ordering is git35/git43's facet on this cohort, not this file's. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rule 2 as mandatory companion — numerically rule 2 scores higher (5.00 vs 4.85) on misreading risk, but rule 1 is the timing statement the wave turns on (the bridge-gap decision), and rule 2 is its sensitivity disclosure; the pair is quoted together, as at wave-51 (2026-12-15). The deciding evidence is reproducibility at the largest dated landed n: wave-56's 24 commits are in-clone with per-row times, its bridge gap (116 s) is exact without any per-row hub pairing, its subset/boundary sensitivity is priced rather than assumed, and its sub-120 s bridge refutes carrying the waves-45..51 leg band as a rule.

Measurable check for the winner's follow-up row: on the next dual-clock wave, recompute the git gap list and the bridge gap (last git commit -> first hub verdict) before quoting any leg bracket. The wave-56 read predicts: (a) git median gap stays within the series range 2.0-4.0 s on every seat-set subset; (b) merged clustering is decided by the bridge gap alone — quote it with its margin to 120 s, and treat |bridge − 120| <= 10 s as fragile (recheck at second precision, never round); (c) hub condensation stays at or above the 2.25 s/verdict floor at n>=13 (wave-56: 2.59, +15%). A bridge gap quoted only as a bracket extreme, a subset-sensitive git median, or hub condensation below 2.25 s/verdict at n>=13 refutes carrying these constants to that wave.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (re-read 2026-12-15); no board export is in this clone. Hub per-row gaps, order, CV and max-gap position are unscanned here; hub ordering on this cohort belongs to git35/git43's allocations (brief, 2026-12-15).
- **Committer order is not hub order.** The git train's chronological seat order (git1 first at 02:14:40Z, git9 last at 02:15:31Z) is a commit-clock fact only; whether the hub flipped in that order is unproven and NIC. Endpoint lags 165/173 s assume order preservation and are labelled as such; neither is used to decide clustering (the bridge gap is order-free).
- **Hub bounds are conditional.** Mean/median/max-gap intervals assume the brief window endpoints are the first and last landing times. If the window is a rounded hub label instead, only the aggregate rate (0.404/s) and the single-cluster inference survive. Relatedly, the 4 s bridge margin (120−116) is stated at the relayed second precision; coarser hub timestamps upstream would make the merged classification fragile, and rule 2's ±10 s fragility band is the guard.
- **Boundary-segment discrepancy stated, not resolved.** The brief counts 23 hub-landed flips plus git1 routing-out (tier B, 2026-12-15); in-clone the <=120 s time segment is n=25 (`9d9d063` git10 at 02:14:38Z, 2 s before git1) whose seat is in neither brief list (tier M/D). Primary n=24 is a seat-set definition (DECIDED above); the n=25 sensitivity is quoted wherever it differs (span 53 s, CV 0.292, leg [116,226] s), and no finding depends on the choice — but "isolation before" for n=24 is a definition boundary, not a measured time gap, and the hub classification mechanism for git10/git1 is unscanned here.
- **Builder tips are 0/24 readable.** `git log --all --grep=<row>` returns the squash commit only for every wave-56 row (measured 2026-12-15), so tip-arrival times, tip->commit waits and any FIFO test are unscanned on this cohort; the wave-55 tip-reading (`studies/git23-verdict-wave55-ordering-1214.md:58-68`, 2026-12-15) neither replicates nor refutes here.
- **Sibling wave-56 verdict reads unscanned.** git39 (verdict-cluster-timing-wave56), git49 (verdict-wave56-cluster-b) cluster allocations and git35/git43 ordering reads are parallel-seat facets on this same cohort, absent from this clone at freeze (checked 2026-12-15); any bracket or shape differences between the reads are unscanned here. This file's gap is the git47-seat read: bridge-gap decision, three-set subset pricing, and the wave-51 prediction check.
- **Blocked seats unscanned.** The brief's blocked15 / HELP originals (14 seats at probe, 2026-12-15) are cited, not edited or re-measured; whether any blocked row held a verdict inside the wave-56 spans is unscanned here. Blocked-seat recovery on this cohort belongs to git9/git13/git19/git40 (brief, 2026-12-15, study only).
- **Refill train mostly unscanned.** Only 7 of 24 cycle477 refill branch refs exist in this clone (filed 02:28:09Z-02:28:19Z, tier D), all tips = HEAD `59f18ce` with no seat subject; seat attribution is brief-readable only for this row (git47, #5 of the visible 7). No refill rate, seat order or full dispatch span is claimed.
- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; this file times commits and the hub window, never the READY leg (git5/git6/git7/git11 claimed-to-land allocations, brief 2026-12-15).
- **Wave-55 hub end is a flagged parse.** The wave-55→56 hub end-to-end edge (1029 s) uses the parsed end 02:01:15Z from the compressed relay `2026-12-15T02:00:49-01:15Z` (`studies/git23-verdict-wave55-ordering-1214.md:122-129`, 2026-12-15); if that parse is wrong, only the start-to-start edge (998 s) and the git-clock edge [940,1006] s survive. No rule above depends on the parsed end.
- **n=24 is one landing event on one day (2026-12-15), six cohorts.** Gap statistics are exact arithmetic on measured times; the cross-wave placement rests on single-wave studies. No multi-day repetition is claimed, and the 5% duty figure is conditional on the land-clock edge midpoint.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:30,73-77` (re-read 2026-12-15): tool/data sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215022816c53fc5` (SL-GOAL fill24 cycle477, allocation git47 verdict-wave56-cluster): 23 rows landed git at hub 2026-12-15T02:17:27Z-02:18:24Z, proofs PASS, git1 routing-out; 24 zero-open seats; probe claimed27 todo0 blocked15; doubles git2,3,10,14,16,21,24,27; blocked15/14 seats; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, subset split, probe context, sibling allocations |
| S2 | `git log --first-parent` committer epochs (`%ct`, -05:00 converted to UTC) recomputed this run at HEAD `59f18ce`: segment `9d9d063..ce798d3`, seats and times 2026-12-15T02:14:38Z-02:15:31Z, n=24 train gaps 2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 s, span 51 s; author==committer 25/25; isolation before 938 s (`871754b` 01:59:00Z), after 823 s (`2655318` 02:29:14Z); `git log --all --grep=<row>` tip scan 0/24 readable | 2026-12-15 | tool (git) | Per-row git gaps, median/mean/CV, max-gap position, band sensitivity, subset/boundary pricing, tip NIC |
| S3 | `studies/git47-verdict-wave51-cluster-1214.md` (same-seat predecessor: train n=25/subset n=23, git median 3.0 s, CV 0.893/0.924, leg [130,266] s, bridge 130 s, hub 2.32 s/verdict, follow-up predictions :154), 2026-12-15 | 2026-12-15 | method | Two-clock form, bridge/bracket method, prediction check, series comparator |
| S4 | `studies/git23-verdict-wave55-ordering-1214.md` (wave-55 train n=8 01:58:45-01:59:00Z gaps 2,2,2,2,2,2,3 :54; hub window verbatim `2026-12-15T02:00:49-01:15Z` with flagged parse :122-129; tip-FIFO readable subset :58-68,151), 2026-12-15 | 2026-12-15 | tool (peer study) | Preceding train/edge, parsed-end flag, tip comparator |
| S5 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; successive-gap >120 s break), 2026-12-11 | 2026-12-11 | method | Cluster break rule |
| S6 | Wave-45/47/49/53 series comparators as tabulated in `studies/git47-verdict-wave51-cluster-1214.md:116-123` (waves 45: CV 0.582 leg [147,240] s; 47: CV 0.221 hub 2.25; 49: commit-table CV 0.520 hub 2.25), 2026-12-15 | 2026-12-15 | method | Series placement, hub plateau, leg band |
| S7 | `burst/supervisor.py:102-106` `notes_of` (returns `{by, note}`, drops event `at`, re-read 2026-12-15); `superleader/ready_note.py:96-103` (READY/LANDED/SEEN/FIX vocabulary, re-read 2026-12-15) | 2026-12-15 | tool (code) | NIC marking of per-row hub seconds; verdict vocabulary |
| S8 | Row-id decode for the 24 train rows, the git10 boundary row `t_261214235325f5da5e`, this row `t_261215022816c53fc5`, and the 7 visible cycle477 refill branch names (tier D; filed range 2026-12-14T23:12:36Z-2026-12-15T01:22:22Z; this row filed 2026-12-15T02:28:16Z) | 2026-12-15 | tool (decode) | Filed spread, refill lag, boundary-row dating |
| S9 | `tools/study_freshness_check.py:2-8,30,73-77` (source-age classes; this file's CHECK) and `ls tools/` this run (door test absent; sibling wave-56 verdict files absent), 2026-12-15 | 2026-12-15 | tool | Dated-source discipline; stand-down |

In-threshold tally: 9 dated source rows (S1-S4, S6-S9 at 2026-12-15; S5 at 2026-12-11), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: gap sums 51/49/53 s, medians 2.0/2.0/2.0 s, quartiles, means/condensations 51/23 = 2.22 s, 49/22 = 2.23 s, 53/24 = 2.21 s, pstdevs 0.66/0.67/0.64 s, CVs 0.296/0.301/0.292, max-gap positions 0.818/0.810/0.826, band cluster counts, hub bounds 57/22 = 2.59 s and (57/12 + 57/11)/2 = 4.97 s, bridge 116 s, leg bounds 116/165/173/222/224/226 s, rhythm edges 823/940/998/1006/1029 s, filed spread 7786 s and ratio 152.7x, refill lags 592/649/765 s.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave56-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave56-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave56-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git47-verdict-wave56-cluster-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0 (`BRIEF_OK`); dated-line count 63 at the checker run (checker sub-agent run, 2026-12-15).
- Freshness: exit 0; output `studies/git47-verdict-wave56-cluster-1214.md: dated=30 oldest=2024-12-15 reference=2026-12-15`, no STALE line (the oldest dated string is the 2-year method-threshold date 2024-12-15 itself, at the boundary, not stale).
- Suite at the checker run: `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 154.23s (0:02:34)`.
- Independent git re-verification at HEAD `59f18ce` (checker sub-agent, same run): segment `9d9d063^..ce798d3` n=24 subset (minus git10) gaps `[2, 3, 3, 2, 2, 2, 2, 3, 3, 1, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 1, 2, 3]`, span 51 s, median 2.0 s, mean 2.217 s, pstdev 0.657 s, CV 0.296, max gap 4 s git11 `5859d38` 02:15:19Z -> git34 `10a7d3c` 02:15:23Z at position 18/22 = 0.818, bridge 116 s — all matching this file.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git47-verdict-wave56-cluster-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git47-verdict-wave56-cluster-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
