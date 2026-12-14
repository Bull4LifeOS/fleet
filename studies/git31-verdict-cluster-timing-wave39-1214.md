# git31 verdict-cluster-timing-wave39 1214: verdict cluster timing inside the wave-39 pass (git clock 21:43:50-58Z, 4 landings, 8 s)

Study date: 2026-12-14

Slug: `git31-verdict-cluster-timing-wave39-1214` · Seat: git31 · This row: `t_261214215145b33570` (SL-GOAL fill4 cycle452; allocation git31 verdict-cluster-timing-wave39; filed 2026-12-14T21:51:45Z, tier D) · Scope: the 4 board-row landings that emptied 4 seats when they landed git at 2026-12-14T21:46:36-44Z hub (git8, git31, git36, git41; proofs PASS) — the engine's wave-39 pass — how the verdicts cluster in time: burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm on either side, the builder-tip clock, the cohort's filed/fill composition, where this seat sits inside the pass, and how far the hub verdict clock distorts the git timing. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave39-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git31-verdict-cluster-timing-wave39-1214.md` absent; `git log --all --oneline -- studies/git31-verdict-cluster-timing-wave39-1214.md` = 0 lines and a repo-wide exact-slug search returns no prior `git31-verdict-cluster-timing-wave39` file. Slug searched free at filing. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: inside the wave-39 pass (the 4 landings that emptied seats git8,31,36,41 at 2026-12-14T21:46:36-44Z hub / git commits 21:43:50-58Z), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm either side, the builder-tip clock, the cohort's filed/fill composition, this seat's position in the pass, and hub-clock distortion. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the 10-number pass card, the two-clocks discipline, and the pairing-width method are owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11) and by this seat's direct predecessor `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14, its carrier `studies/git31-verdict-cluster-timing-wave28-1214.md` is itself wave-39 position 4). Same-cycle siblings cited gap-only: git8's `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14) prices doubles/rework of this same pass; git36's `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14) prices FIX->READY->LANDED paths; git41's `studies/git41-seat-wave39-pace-1214.md` (2026-12-14) prices the seat clock. Gap owned here: no file has measured the wave-39 verdict cluster itself (burst span, gaps, sub-batch split, hub offset bracket) as its own facet; this file fills it for seat git31.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `985c78beaf528fcfdea7b63abb917e63bb930fa` (committer 2026-12-14T16:43:58-05:00 = 21:43:58Z, -05:00 converted before every subtraction). Tier M (git): `git log --first-parent` committer clocks give the 4 wave-39 land commits `9e2767f` 21:43:50Z, `17cd0ff` 21:43:53Z, `e8233c3` 21:43:55Z, `985c78b` 21:43:58Z; the commit right before the pass `606b1c1` 21:29:23Z and the first commit after `85ebe54` 21:58:41Z; `git show --stat` per row (1 file each); `git log --all --grep=<row>` for the 4 row ids (note tip + land squash, exactly 2 objects each); author==committer 4/4. Tier D: row-id filing decodes (chars 2-13 as YYMMDDHHMMSS UTC). Tier B (this row's brief): hub LANDED window 21:46:36-44Z, proofs PASS, probe claimed46/todo0/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git8,31,36,41, scoped landed >=1840 (4 new since 21:41:34Z). Tier NIC: per-row hub READY/FIX/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` keeps only `by`/`note` and drops the event `at`, re-read this run), per-row hub order beyond the window, and any board export (none in clone; `.gitignore:8` excludes `.superleader/`).
- **PLAN:** (1) stand-down above; (2) fix the wave-39 pass from first-parent contiguity around 21:43Z and prove no non-row commit interrupts the 4 landings, and that the pass is bounded by >120 s gaps on both sides (867 s in, 883 s out); (3) tabulate per-row seat/row/filed/note-tip/land-commit/hash/proxy-age/files; (4) burst statistics (n=4, span 8 s, gaps 3/2/3, median 3.0 s, max 3 s, CV, s/row, sub-batch split at break bands); (5) inter-pass rhythm either side and the seated pass rank; (6) builder-tip clock 4/4 with carrier->land lags; (7) hub window vs git span (offset 166 s, bracket [158,174] s, order-preserved); (8) this seat's position (tail, position 4 of 4) and the filed-order vs land-order inversion; (9) ranked recipe by deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the lander pass that emptied the four seats this fill refills (git8, git31, git36, git41; tier B probe facts claimed46/todo0/blocked15, zero-open on those four, 2026-12-14 ~21:51Z) - the 4 board-row landings measured on this clone's git clock at 2026-12-14T21:43:50Z-21:43:58Z with hub LANDED relayed at 21:46:36-44Z - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, what rhythm separates it from the passes either side, what does the builder-tip clock say the lander held waiting, how are the cohort's filed times distributed across the pass, where inside the pass does this seat (git31) land, and how much does the hub verdict clock distort the git timing? A "verdict" is the kit's note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103` kinds; `parse` returns kind/branch/sha/text at `:130`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); cohort A = all 4 board-row landings in the span (the whole wave-39 pass); inter-pass idle = previous pass end to this pass start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; s/row = span / n; duty = sum of pass spans / (first to last row commit of the reported window); context set = every board-row commit of 2026-12-14Z in this clone.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=4):** the 4 board-row landings the pass contains. Committer order at HEAD `985c78b`: `9e2767f` git36 21:43:50Z, `17cd0ff` git8 21:43:53Z, `e8233c3` git41 21:43:55Z, `985c78b` git31 21:43:58Z - contiguous, no merge and no Feed or non-row commit inside the span.
- **Committer order (tier M, primary):** `git log --first-parent` committer time, `-05:00` converted to UTC, at HEAD `985c78b` (committer 21:43:58Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Proxy age (Clock P) = filed -> land seconds per row, an upper bound on true READY age, never labelled READY age.
- **Builder-tip clock (Clock B):** pre-squash object naming the row (`git log --all --grep=<row>` across all refs, plus `git branch -a --contains` on the squash). Measured 2026-12-14: **4/4 readable** - each row has a carrier branch tip naming it (`406cd6f` 21:36:02Z, `f2230fd` 21:40:33Z, `306723f` 21:40:41Z, `3dad3f1` 21:41:21Z) plus its own land squash.
- **Hub clock (tier B/NIC):** the brief relays the hub LANDED window 21:46:36-44Z but no per-row hub instants; `burst/supervisor.py:102-106` drops the event `at`, so per-row hub seconds and per-row hub order beyond the window are NIC for 4/4. Hub figures here are the relayed window plus an order-preserved offset bracket, labelled as such; no per-row hub second is quoted.
- **Tier NIC:** true READY->LANDED per row, FIX verdicts inside the pass, and the fill/refill outcome of the four emptied seats after this freeze.

Derived fields: inter-verdict gap = successive committer difference inside the pass; span = last minus first; max-gap position = index/(n_gaps-1); CV = pstdev/mean; s/row = span/n. Sensitivity breaks fixed before results: 2, 3, 4, 5, 6, 10, 30, 60, 120, 300, 600, 900 s.

## Results

### Wave-39 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `985c78b`)

| Pos | Seat | Row | Filed (D) | Land commit (M, UTC) | Hash | Proxy age filed->land (s) | Note tip (M) | Note->land (s) | Files (ins) |
|---:|---|---|---|---|---|---:|---|---:|---|
| 1 | git36 | `t_261214190655ede260` | 19:06:55Z | 21:43:50Z | `9e2767f` | 9415 | `406cd6f` 21:36:02Z | 468 | 1 (414) |
| 2 | git8 | `t_26121420513337c9f5` | 20:51:33Z | 21:43:53Z | `17cd0ff` | 3140 | `f2230fd` 21:40:33Z | 200 | 1 (154) |
| 3 | git41 | `t_261214120749c7d6f7` | 12:07:49Z | 21:43:55Z | `e8233c3` | 34566 | `306723f` 21:40:41Z | 194 | 1 (5+/5-) |
| 4 | git31 | `t_2612141843346b5b47` | 18:43:34Z | 21:43:58Z | `985c78b` | 10824 | `3dad3f1` 21:41:21Z | 157 | 1 (259) |

Author time == committer time 4/4; all 4 are ancestors of `main` and `origin/main` in this clone, so their seconds are immutable, not re-commit artefacts; 0 merges since 2026-12-14T00:00:00Z. Position 4 (the pass's last row) is this seat - git31's own wave-28 study row `t_2612141843346b5b47`, filed 18:43:34Z (tier D), lands last in wave-39 at 21:43:58Z. git31's current row `t_261214215145b33570` (this study) filed 21:51:45Z, 467 s after the pass's git end (21:43:58Z) and 301 s after its hub end (21:46:44Z).

### Burst card, n=4 (tier M, measured 2026-12-14)

| Set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave-39 pass (4 seats) | 4 | 21:43:50Z | 8 | 3, 2, 3 | 3.0 | 2.667 | 3 | 0.0 & 1.0 | 0.177 | 3/3 (100%) | 0 | 2.000 |

The pass is **one cluster for every break band from 4 s to 900 s** (>225x stability) and splits exactly once, at brk>2 s, into 1/2/1 - the two 3 s gaps (head: git36->git8, tail: git41->git31) split off the single middle 2 s gap (git8->git41). The long gaps sit at the head AND the tail, not the middle; the middle gap is the tightest.

### Sub-batch structure inside the burst (tier M, measured 2026-12-14)

| Break band | Clusters | Sizes |
|---|---:|---|
| >3 s | 1 | 4 |
| >2 s | 3 | 1, 2, 1 |
| >1 s to >900 s | 1 | 4 |

### Filed-time composition (tier M/D, measured 2026-12-14)

| Measure | Value |
|---|---|
| Rows in pass | 4 (4 distinct seats, one row each) |
| Distinct fills | 3 fill labels among the 4 rows (fill7-cycle436, fill2-cycle446, fill8-cycle434) plus git41's SL-E engine check with no fill tag |
| Filed spread | 8h43m44s (12:07:49Z -> 20:51:33Z, 31424 s) |
| Proxy ages (s) | 3140, 9415, 10824, 34566; median 10119.5 s (168.7 min) |
| One file per row | 4/4 (git41's row is a 5+/5- in-place rule reword) |
| author == committer | 4/4; merges on the day before this freeze: 0 |
| This seat's position | 4 of 4 (tail), gap before it 3 s (git41 21:43:55Z -> git31 21:43:58Z) |
| Filed order vs land order | Filed: git41 -> git31 -> git36 -> git8; Landed: git36 -> git8 -> git41 -> git31; 4 of 6 filing pairs inverted, the recent-filed block (git36, git8) swapped ahead of the old-filed block (git41, git31) |

### Inter-pass rhythm either side of wave-39 (tier M, measured 2026-12-14)

| Pass start (UTC) | n | Span (s) | Gaps inside pass (s) |
|---|---:|---:|---|
| 21:29:23Z (previous, n=1) | 1 | 0 | - |
| **21:43:50Z (wave-39)** | **4** | **8** | **3, 2, 3** |
| 21:58:41Z (next, n=3) | 3 | 7 | 3, 4 |

| Interval | Seconds | Minutes |
|---|---:|---:|
| Idle end-to-start into wave-39 (21:29:23Z -> 21:43:50Z) | 867 | 14.45 |
| Start-to-start into wave-39 (21:29:23Z -> 21:43:50Z) | 867 | 14.45 |
| Idle end-to-start out of wave-39 (21:43:58Z -> 21:58:41Z) | 883 | 14.72 |
| Start-to-start out of wave-39 (21:43:50Z -> 21:58:41Z) | 911 | 15.18 |

Wave-39 is bounded by >120 s gaps on both sides (867 s in, 883 s out), so it is a distinct pass, not a sub-slice of a wider train. Both idle intervals sit inside the day's normal cadence (wave-28's idle in 904 s / out 867 s at 18:28Z, same day). The next pass (3 rows at 21:58:41-48Z) followed 883 s after wave-39 ended: wave-39 did not stall the rhythm.

### Builder-tip clock feeding the burst (tier M, measured 2026-12-14)

| Row (seat) | Pre-squash carrier tip naming the row | Carrier -> land lag (s) | Reachable from |
|---|---|---:|---|
| git36 `t_261214190655ede260` | `406cd6f` 21:36:02Z ("the agent left these changes uncommitted") | 468 | carrier tip + land squash |
| git8 `t_26121420513337c9f5` | `f2230fd` 21:40:33Z | 200 | carrier tip + land squash |
| git41 `t_261214120749c7d6f7` | `306723f` 21:40:41Z | 194 | carrier tip + land squash |
| git31 `t_2612141843346b5b47` | `3dad3f1` 21:41:21Z | 157 | carrier tip + land squash |

Wave-39's builder-tip clock reads **4/4**: `git log --all --grep=<row>` returns exactly two objects per row - its carrier tip and its land squash - for all 4 rows, so the lander's "waiting room" is measurable in-clone for this pass, unlike wave-28's 0/16. Carrier->land lags 157-468 s (median 197 s): git36's rescue note waited longest (468 s) because its tip is a worktree recovery, not a READY flip; git31's own tip waited 157 s. Exactly 2 commits name each row id in-clone (note tip + land squash); no third commit and no agent-side tip beyond these is reachable.

### Hub verdict clock vs git clock (tier B/NIC, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B) | Offset |
|---|---|---|---|
| Whole burst, wave-39 | 21:43:50Z-21:43:58Z (span 8 s) | 21:46:36Z-21:46:44Z (span 8 s) | +166 s order-preserved, bracket [158, 174] s |

The hub window trails the git span by 138-154 s edge-to-edge (hub start 21:46:36Z minus latest git commit 21:43:58Z = 138 s; hub end 21:46:44Z minus earliest git commit 21:43:50Z = 154 s). Under the order-preserved reading (hub order = git order: git36, git8, git41, git31) every row carries the same +166 s offset, so the 8 s git span lands as an 8 s hub window with no within-window compression or dispersion. No per-row hub second is relayed for wave-39, so the +166 s is an order-preserved bracket inference, not a per-row measurement; per-row hub seconds are NIC 4/4. This contrasts with wave-27's band [156,190] s and wave-7's 175-188 s displacement with 27.7% compression (2026-12-14): wave-39 shows zero compression, the hub window mirrors the git span exactly.

## Findings

F1. **Wave-39 is one tight 8 s cluster of 4 verdicts.** Gaps 3, 2, 3 s: median 3.0 s, mean 2.667 s, max 3 s, CV 0.177, 100% of gaps <=10 s, 0 gaps >30 s, 2.000 s/row. One cluster at every break band from 4 s to 900 s (>225x stability); the only split (brk>2 s into 1/2/1) is forced by the two 3 s gaps at head and tail, with the single 2 s gap in the middle. The long gaps sit at the head AND the tail (2026-12-14, tier M, HEAD `985c78b`).

F2. **The pass is a filed-collapse, not a dispatch batch.** 4 rows from 3 fills plus one engine check, filed across an 8h43m44s spread (31424 s) with proxy ages 3140-34566 s (median 10119.5 s = 168.7 min), all landed inside 8 s - that window is 0.025% of the filed spread. Reading "4 verdicts in 8 s" as one batch misstates the build history by nearly 9 hours (git41's row, filed 12:07:49Z, waited 9h36m06s). The recent-filed block (git36 19:06:55Z, git8 20:51:33Z) landed FIRST and the old-filed block (git41 12:07:49Z, git31 18:43:34Z) landed LAST: 4 of 6 filing pairs inverted, so land order is not filing order (2026-12-14, tier M/D).

F3. **This seat (git31) lands at the TAIL of the pass.** Position 4 of 4 at 21:43:58Z, preceded by a 3 s gap; git31's landing row is its own wave-28 study `t_2612141843346b5b47` (filed 18:43:34Z), which empties git31's seat at wave-39. git31's replacement row `t_261214215145b33570` (this study) filed 21:51:45Z, after the pass, so this seat's next landing is still open at this freeze.

F4. **The builder-tip clock reads 4/4 - wave-39's waiting room is measurable, a strict gain over wave-28's 0/16.** Every row has a carrier branch tip naming it, and carrier->land lags 157-468 s (median 197 s) price how long the lander held each tip before merging. git31's own tip waited 157 s; git36's rescue note waited 468 s (2026-12-14, tier M). This pass's carrier->land median (197 s) is the basis for reading the next wave's landing-form signature.

F5. **Wave-39's hub clock shows zero compression.** The relayed hub window 21:46:36-44Z trails the git span 21:43:50-58Z by an order-preserved +166 s (bracket [158,174] s), so an 8 s git burst appears as an 8 s hub window with the same shape - unlike wave-7 (47 s git span compressed to a 34 s hub window, 27.7%) or wave-27 (band [156,190] s). Per-row hub seconds remain NIC 4/4; the +166 s is a bracket inference, not a per-row measurement (2026-12-14, tier B/NIC).

F6. **Wave-39 arrived on cadence and left it intact.** Idle in 867 s, start-to-start in 867 s, idle out 883 s, start-to-start out 911 s; the next pass (3 rows at 21:58:41-48Z) followed 883 s later, on the day's ~15 min cadence. An 8 s window is not a stall; alarm logic keys on two consecutive missed passes, never on a quiet-looking window (2026-12-14, tier M).

F7. **Zero evidenced FIX rounds and 4/4 clean patch-id carry.** 0 round-1 FIX quotes in any commit message on any ref for the 4 rows (0/4 evidenced FIX recoveries, so 4/4 first-try paths); `git patch-id --stable` note->land equal on all 4 rows; 1 commit per carrier branch; 0 READY-PATCH pins. "0 rounds" is an in-clone lower bound - hub FIX notes are NIC - and the only carrier that looks like rework is git36's, whose tip subject reports "the agent left these changes uncommitted" (a worktree recovery, 468 s carrier->land), not a FIX round (2026-12-14, tier M; see git36's wave-39 path study cited gap-only).

## Ranked recipe: verdict-cluster timing rule for the wave-39 pass (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with the fixed card - start (git clock), n with the counting set named, span, median gap, max gap + position, gaps >30 s count, idle since previous pass end, hub window width or NIC, filed spread - and split only by a break band the pass's own gaps force.** | Wave-39 card: 21:43:50Z, n=4, span 8 s, gaps 3/2/3, median 3.0 s, max 3 s @ head 0.0 & tail 1.0, 0 gaps >30 s, idle in 867 s, hub window 21:46:36-44Z tier B, filed spread 31424 s. One cluster at every break 4-900 s (>225x stability); the only split (brk>2 s: 1/2/1) is forced by the two 3 s gaps (2026-12-14, HEAD `985c78b`). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Quote the hub window as tier B when relayed, bound it by the git span with an offset bracket; never fabricate per-row hub seconds.** | Hub window 21:46:36-44Z relayed; commit->LANDED +166 s order-preserved, bracket [158,174] s; per-row hub NIC 4/4; `notes_of` drops `at`. | 5 | 4 | 5 | 5 | **4.80** |
| 3 | **Report the cohort as a filed-collapse: filed spread, proxy-age median and which block landed first ride on the card; state how long the lander held the work.** | 4 rows / 3 fills + 1 engine check, filed spread 31424 s, proxy ages 3140-34566 s median 10119.5 s (168.7 min) inside an 8 s window; recent-filed block (git36, git8) lands before old-filed (git41, git31), 4 of 6 pairs inverted; builder tips 4/4, carrier->land median 197 s (2026-12-14). | 5 | 5 | 4 | 5 | **4.80** |
| 4 | **Rank pass health by density and gap shape, never by n alone: s/row, max gap, max-gap position, gaps >30 s, counting set named.** | Wave-39 n=4 (a small pass, but a real pass at break>120 s bounded by 867/883 s idles), s/row 2.000 s, max gap 3 s, CV 0.177, 0 gaps >30 s; idle in/out 867/883 s on cadence (2026-12-14). | 5 | 4 | 4 | 5 | **4.55** |
| 5 | **Treat sub-rhythm silence and an 8 s window as normal; alarm on two consecutive missed passes, never on a fixed threshold.** | Idle in 867 s, start-to-start in 867 s, idle out 883 s, start-to-start out 911 s; next pass 883 s later (3 rows at 21:58:41-48Z); an 8 s span is not a stall (2026-12-14). | 5 | 4 | 5 | 4 | **4.65** |
| 6 (REJECTED) | **Quote per-row hub seconds or hub order for wave-39.** | Only the window is relayed; per-row hub NIC 4/4; the only dated hub figures are the window edge and the order-preserved bracket. | 5 | 1 | 4 | 1 | **2.05** |
| 7 (REJECTED) | **Read the 3 s head/tail gaps or the 8 s span as a stall, or split the pass into sub-batches by default.** | One cluster at every break 4-900 s; max gap 3 s is 0.10x the 30 s band; next pass followed 883 s later on cadence (day cadence ~15 min). | 4 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rules 2 and 3 as its mandatory companions - the card is printable from `git log --first-parent` alone, and the two companions keep hub timing honest and the cohort's age visible. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from board-row commits; the rule reproduces iff every pass prints the card with its counting set named, hub fields print the relayed window or `NIC` (never a borrowed one), and a recomputation at that HEAD reproduces wave-39's committer table exactly (as the 4-row table reproduces here at `985c78b`, 2026-12-14).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC for 4/4.** Only the hub window 21:46:36-44Z is relayed (tier B); `burst/supervisor.py:102-106` drops the event `at`. Per-row hub order beyond order-preserved, per-pass hub span beyond the window, and per-pass lag for wave-39 are unscanned; the +166 s offset is an inference, not a per-row measurement.
- **Builder tips are 4/4 readable here** (a strict gain over wave-28's 0/16); whether that readability persists at the next freeze is unscanned.
- **Committer order is a proxy for judge order**, the only measured per-row order in-clone; FIX verdicts inside the pass are invisible (hub FIX notes NIC); "0 FIX rounds" is an in-clone lower bound.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **Tier B relay, not re-measured:** the probe facts (claimed46/todo0/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git8,31,36,41, "scoped landed >=1840 (4 new since 21:41:34Z)", proofs PASS) and the four-seat allocation.
- **n=4 in one pass, one clone, one day (2026-12-14).** The 6 filing pairs and the 3 s head/tail gaps are descriptive, not statistical; one more 8 s pass could move every median. The day cadence and rhythm vector come from the same single day.
- **The pass's aftermath is unscanned by construction.** wave-39 is the most recent pass at this freeze; whether any of the 4 rows was later re-landed, reworked or FIXed - and what the refill of these four seats (including this row, filed 21:51:45Z) produced - is after this freeze.
- **External lander unscanned.** The burst lander implementation is not in this repo; citations describe the in-repo pass only.
- **Sibling rows cited, not duplicated.** Wave-39 doubles/rework is git8's facet (`studies/git8-double-landing-wave39-rework-1214.md`, 2026-12-14); FIX->READY->LANDED paths are git36's (`studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14); seat pace is git41's (`studies/git41-seat-wave39-pace-1214.md`, 2026-12-14). None of those measurements is recomputed here beyond the shared committer table. My own predecessor is git31's wave-28 study `t_2612141843346b5b47` (wave-39 position 4), cited as cohort row, not re-measured.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class; `:30,65-77,191-197`, read 2026-12-14): tool rows within 60 days of 2026-12-14 (after 2026-10-15); method rows within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill4 cycle452, allocation git31 verdict-cluster-timing-wave39; row `t_261214215145b33570`): four seats git8,31,36,41 emptied at wave-39, hub LANDED 21:46:36-44Z, proofs PASS; probe claimed46/todo0/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git8,31,36,41, scoped landed >=1840 (4 new since 21:41:34Z) | 2026-12-14 | tool (row brief) | Cohort definition, probe counts, hub window |
| S2 | `git log --first-parent --format=%H\|%h\|%cI\|%aI\|%an\|%s` at HEAD `985c78beaf528fcfdea7b63abb917e63bb930fa` (committer 2026-12-14T16:43:58-05:00 = 21:43:58Z), measured 2026-12-14: 4 contiguous wave-39 land commits 21:43:50-58Z, prev commit 21:29:23Z, next commit 21:58:41Z, 0 merges since 00Z, author==committer 4/4 | 2026-12-14 | tool (git measurement) | Every tier-M second, burst card, rhythm |
| S3 | `git show --stat` per wave-39 commit (git36 414 ins / git8 154 ins / git41 5+/5- / git31 259 ins; 1 file each) and `git merge-base --is-ancestor` against `main` and `origin/main` (4/4 both), measured 2026-12-14 | 2026-12-14 | tool (git measurement) | Cohort identity, immutability of seconds, one-file hygiene |
| S4 | `git log --all --grep=<row>` for the 4 wave-39 row ids, measured 2026-12-14: exactly 2 objects per row (carrier tip + land squash), builder-tip clock 4/4 | 2026-12-14 | tool (git measurement) | Builder-tip clock 4/4, carrier->land lags |
| S5 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14): this seat's direct predecessor, 16-landing pass 18:28:38-29:30Z, its carrier `985c78b` is wave-39 position 4 | 2026-12-14 | method | Same-seat method continuity, this seat's landing row |
| S6 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): wave-39 doubles/rework facet, patch-id carry 4/4 equal, commit->LANDED offset bracket [158,174] s, order-preserved +166 s, 11th consecutive no-double pass | 2026-12-14 | method | Same-pass sibling, hub offset bracket, no-double streak |
| S7 | `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14): wave-39 FIX->READY->LANDED facet, 0/4 evidenced FIX recoveries, carrier->merge 157-468 s median 197 s, merge->hub 165-166 s bracket [158,174 s], 8 s merge span | 2026-12-14 | method | Same-pass sibling, carrier->land and merge->hub legs |
| S8 | `studies/git41-seat-wave39-pace-1214.md` (2026-12-14): wave-39 seat pace facet, hub window 21:46:36-44Z trails git 21:43:50-58Z, git41's 576.1 min board age | 2026-12-14 | method | Same-pass sibling, hub trail edge |
| S9 | `studies/lander-wave-batching-1210.md` (2026-12-11): cluster = maximal run gaps <=120 s `:104-108` | 2026-12-11 | method | Cluster band |
| S10 | `superleader/ready_note.py` (kinds READY :96-97, LANDED :98-99, FIX :102-103; `parse` returns kind/branch/sha/text :130) and `burst/supervisor.py` (`notes_of` drops the event `at` :104), read 2026-12-14 | 2026-12-14 | tool | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `docs/MASTER_GOAL.md:3-5` (the board's own goal), read 2026-12-14 | 2026-12-14 | tool | The goal this study serves |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes `:30,65-77`; CLI `:191-197`; `tools/test_study_door.py` absent, `ls tools()` this run), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-14 (tool rows inside the 60-day class; method rows inside the 2-year class at reference date 2026-12-14). Proven math flagged and excluded from the count: median/mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; proxy-age median; the filed-order vs land-order inversion count; the hub edge-to-edge offset range; and the row-id filing decodes.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave39-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave39-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave39-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree at HEAD `985c78b`, measured before this write - 5727 passed, 4 skipped, 409 xfailed; re-measured after this write and carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave39-1214.md`; the harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave39-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
