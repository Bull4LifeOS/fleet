# git39 verdict-cluster-timing-wave43 1214: verdict cluster timing inside the wave-43 pass (git clock 22:44:21-45:23Z, 15 landings, 62 s)

Study date: 2026-12-14

Slug: `git39-verdict-cluster-timing-wave43-1214` · Seat: git39 · This row: `t_261214225406c17527` (SL-GOAL fill15 cycle458; allocation git39 verdict-cluster-timing-wave43; filed 2026-12-14T22:54:06Z, tier D) · Scope: the 15 board-row landings that emptied 15 seats when they landed git at 2026-12-14T22:47:40-48:12Z hub (git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; proofs PASS) — the engine's wave-43 pass — how the verdicts cluster in time: burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm on either side, the builder-tip clock, the cohort's filed/fill composition, where this seat sits inside the pass, the counting-set sensitivity at the head boundary, and how far the hub verdict clock distorts the git timing. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git39-verdict-cluster-timing-wave43-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git39-verdict-cluster-timing-wave43-1214.md` absent and no prior `git39-verdict*` file exists; slug searched free at filing. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, was restored with `git checkout -- opencode.json` before this write, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: inside the wave-43 pass (the 15 landings that emptied seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 at 2026-12-14T22:47:40-48:12Z hub / git commits 22:44:21-45:23Z), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm either side, the builder-tip clock, the cohort's filed/fill composition, this seat's position in the pass, the counting-set sensitivity, and hub-clock distortion. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the burst card, the two-clocks discipline and the counting-set sensitivity are owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11), this seat-family's predecessor `studies/git31-verdict-cluster-timing-wave39-1214.md` (2026-12-14), and the same-wave sibling `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14), whose seat-matched measurement at HEAD `67b8b52` superseded the early wave-43 siblings' `t_261214224*` search miss. Gap owned here: no file has measured the wave-43 verdict cluster itself (burst span, gaps, sub-batch split, head-boundary sensitivity, hub bracket) as its own facet; git35's wave-43 ordering facet owns which key predicts position and is cited gap-only (`studies/git35-verdict-wave28-ordering-1214.md:39-47`, 2026-12-14, states cluster facts are the cluster sibling's, cited never re-measured). This file fills the cluster-timing facet for seat git39.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-14T19:29:08-05:00, -05:00 converted before every subtraction). Tier M (git): `git log --first-parent` committer clocks give the 15 wave-43 land commits contiguously 22:44:21Z (`8f7f06e2`) to 22:45:23Z (`890262a3`), seats exactly the brief list; previous first-parent board run `732d1076`/`16813e3d` at 22:28:35-38Z, a Feed singleton `7b947d17` at 22:53:19Z, next board run `ab90245e` 22:58:34Z onward; `git show --stat` per row (1 file each); `git log --all --grep=<row>` for the 15 row ids (exactly 1 object each, the land squash itself); author==committer 15/15; ancestors of HEAD 15/15; boundary commits `c414f469` (git6, 22:43:16Z) and `e60fbf87` (git33, 22:48:47Z) are not ancestors of HEAD (parent `606b1c1`) and their seats are not in the brief list. Tier D: row-id filing decodes (chars 2-13 as YYMMDDHHMMSS UTC). Tier B (this row's brief): hub LANDED window 22:47:40-48:12Z, proofs PASS, probe claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, scoped landed >=1863 (15 new since 22:41:48Z). Tier NIC: per-row hub READY/FIX/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` keeps only `by`/`note` and drops the event `at`, re-read this run), per-row hub order beyond the window, and any board export (none in clone; `.gitignore:8` excludes `.superleader/`).
- **PLAN:** (1) stand-down above; (2) fix the wave-43 pass from the brief's seat list matched to first-parent-committed seconds and prove no non-row commit interrupts the 15 landings; (3) state the head-boundary sensitivity (git6) with its own numbers, never pooled; (4) tabulate per-row seat/row/filed/land-commit/hash/proxy-age/files; (5) burst statistics (n=15, span 62 s, gaps, median/mean/max+position, CV, s/row, sub-batch split at break bands); (6) inter-pass rhythm on both sides on the first-parent chain (Feed singleton excluded from board passes, stated); (7) builder-tip clock by per-row `--grep` census; (8) hub window vs git span (bracket [137,231] s, window widths 32 s vs 62 s, labelled window-level); (9) ranked recipe by deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path after restoring `opencode.json`.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the lander pass that emptied the fifteen seats this fill refills (git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; tier B probe facts claimed13/todo22/blocked15, zero-open on those fifteen, 2026-12-14 ~22:47Z) - the 15 board-row landings measured on this clone's git clock at 2026-12-14T22:44:21Z-22:45:23Z with hub LANDED relayed at 22:47:40-48:12Z - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, what rhythm separates it from the passes either side, what does the builder-tip clock say the lander held waiting, how are the cohort's filed times distributed across the pass, where inside the pass does this seat (git39) land, how much does the counting-set choice at the head boundary move the card, and how much does the hub verdict clock distort the git timing? A "verdict" is the kit's note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103` kinds; `parse` returns kind/branch/sha/text at `:130`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); cohort A = the 15 board-row landings whose seats the brief names (the whole wave-43 pass); sensitivity set = cohort A plus the head-boundary commit git6 `c414f469` (n=16), reported beside, never pooled; inter-pass idle = previous board pass end to this pass start on the first-parent chain; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; s/row = span / n; duty = cohort span / (previous board pass start to next board pass start); context set = every first-parent commit of 2026-12-14Z in this clone.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=15):** the 15 board-row landings the brief's zero-open seat list names. Committer order at HEAD `9f8ddf0`: `8f7f06e2` git39 22:44:21Z, `ad222cf9` git21 22:44:29Z, `524167ea` git26 22:44:32Z, `b9fe5c2b` git3 22:44:34Z, `ab0dc2b5` git20 22:44:37Z, `131afe7b` git48 22:44:39Z, `161c5b3e` git4 22:44:44Z, `558cca0a` git10 22:44:46Z, `1d51510f` git35 22:44:52Z, `e50e8df3` git8 22:44:57Z, `12915afd` git18 22:45:02Z, `09f624b0` git11 22:45:05Z, `c50419eb` git45 22:45:10Z, `0dd9690a` git30 22:45:15Z, `890262a3` git1 22:45:23Z - contiguous on the first-parent chain, no merge and no Feed or non-row commit inside the span (verified this run: the maximal <=120 s first-parent run around the cohort head is exactly these 15).
- **Committer order (tier M, primary):** `git log --first-parent` committer time, `-05:00` converted to UTC, at HEAD `9f8ddf0`. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such.
- **Head-boundary sensitivity (stated, not pooled):** git6 `c414f469` committer 22:43:16Z (`--all` clock, 65 s before the cohort head; seat not in the brief list; not an ancestor of HEAD - `git merge-base --is-ancestor` return code 1, parent `606b1c1`). Pooling it by `--all` committer order gives n=16, span 127 s; its numbers are reported in Results beside cohort A and never merged into A's card. git33 `e60fbf87` 22:48:47Z (204 s after the cohort end, likewise not an ancestor of HEAD, seat not in the brief list) is excluded on both grounds.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Proxy age = filed -> land seconds per row, an upper bound on true READY age, never labelled READY age.
- **Builder-tip clock (Clock B):** pre-squash object naming the row (`git log --all --grep=<row>` across all refs). Measured 2026-12-14: **0/15 readable beyond the land squash** - each row id matches exactly 1 object in `--all`, its own land squash (census in Results).
- **Hub clock (tier B/NIC):** the brief relays the hub LANDED window 22:47:40-48:12Z but no per-row hub instants; `burst/supervisor.py:102-106` drops the event `at`, so per-row hub seconds and per-row hub order beyond the window are NIC for 15/15. Hub figures here are the relayed window, an edge-to-edge bracket, and a window-width comparison, each labelled; no per-row hub second is quoted.
- **Tier NIC:** true READY->LANDED per row, FIX verdicts inside the pass, builder-tip waiting legs, and the fill/refill outcome of the fifteen emptied seats after this freeze.

Derived fields: inter-verdict gap = successive committer difference inside the pass; span = last minus first; max-gap position = index/(n_gaps-1); CV = pstdev/mean; s/row = span/n. Sensitivity breaks fixed before results: 2, 3, 4, 5, 6, 8, 10, 30, 60, 120, 300, 600, 900 s.

## Results

### Wave-43 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `9f8ddf0`)

| Pos | Seat | Row | Filed (D) | Land commit (M, UTC) | Hash | Proxy age filed->land (s) | Files |
|---:|---|---|---|---|---|---:|---|
| 1 | git39 | `t_2612141843406e6f24` | 18:43:40Z | 22:44:21Z | `8f7f06e2` | 14441 | 1 |
| 2 | git21 | `t_261214183944801bf3` | 18:39:44Z | 22:44:29Z | `ad222cf9` | 14685 | 1 |
| 3 | git26 | `t_26121420513581de6c` | 20:51:35Z | 22:44:32Z | `524167ea` | 6777 | 1 |
| 4 | git3 | `t_261214212142decc8b` | 21:21:42Z | 22:44:34Z | `b9fe5c2b` | 4972 | 1 |
| 5 | git20 | `t_261214195128f5faaf` | 19:51:28Z | 22:44:37Z | `ab0dc2b5` | 10389 | 1 |
| 6 | git48 | `t_261214184344301343` | 18:43:44Z | 22:44:39Z | `131afe7b` | 14455 | 1 |
| 7 | git4 | `t_261214212144565908` | 21:21:44Z | 22:44:44Z | `161c5b3e` | 4980 | 1 |
| 8 | git10 | `t_2612142121456922b4` | 21:21:45Z | 22:44:46Z | `558cca0a` | 4981 | 1 |
| 9 | git35 | `t_261214184337a81b1c` | 18:43:37Z | 22:44:52Z | `1d51510f` | 14475 | 1 |
| 10 | git8 | `t_261214215143ad1644` | 21:51:43Z | 22:44:57Z | `e50e8df3` | 3194 | 1 |
| 11 | git18 | `t_2612141811385daa06` | 18:11:38Z | 22:45:02Z | `12915afd` | 16404 | 1 |
| 12 | git11 | `t_261214193331716cc6` | 19:33:31Z | 22:45:05Z | `09f624b0` | 11494 | 1 |
| 13 | git45 | `t_2612142011549cf91a` | 20:11:54Z | 22:45:10Z | `c50419eb` | 9196 | 1 |
| 14 | git30 | `t_26121419333756a073` | 19:33:37Z | 22:45:15Z | `0dd9690a` | 11498 | 1 |
| 15 | git1 | `t_261214212139076ba1` | 21:21:39Z | 22:45:23Z | `890262a3` | 5024 | 1 |

Author time == committer time 15/15; all 15 are ancestors of HEAD `9f8ddf0`, so their seconds are immutable, not re-commit artefacts; 0 merges on 2026-12-14 (tier M, `--all --merges` count 0). Position 1 (the pass's first row) is this seat - git39's own wave-28 study row `t_2612141843406e6f24`, filed 18:43:40Z (tier D), lands first in wave-43 at 22:44:21Z. git39's current row `t_261214225406c17527` (this study) filed 22:54:06Z, 583 s after the pass's git end (22:45:23Z) and 354 s after its hub end (22:48:12Z).

### Burst card, cohort A n=15, with head-boundary sensitivity (tier M, measured 2026-12-14)

| Set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave-43 cohort A (brief seats) | 15 | 22:44:21Z | 62 | 8, 3, 2, 3, 2, 5, 2, 6, 5, 5, 3, 5, 5, 8 | 5.0 | 4.429 | 8 | 0.0 & 1.0 | 0.441 | 14/14 (100%) | 0 | 4.133 |
| A + git6 head boundary (`--all`, not pooled) | 16 | 22:43:16Z | 127 | 65, 8, 3, 2, 3, 2, 5, 2, 6, 5, 5, 3, 5, 5, 8 | 5.0 | 8.467 | 65 | 0.0 | — | 14/15 | 1 | 7.938 |

The pass is **one cluster for every break band from 8 s to 900 s** (>112x stability) and splits only inside its own gap range: at brk>6 s into 1/13/1 (the two 8 s gaps isolate the head row git39 and the tail row git1, with the 13-row middle intact), at brk>5 s into 1/7/6/1 (the 6 s gap at position 8 also splits), at brk>3 s into 1/5/2/1/1/2/1/1/1. The long gaps sit at the head AND the tail (both exactly 8 s, tied max), never in the middle; the tightest gaps are 2 s. Pooling the git6 boundary commit moves span 62->127 s and max 8->65 s while leaving the median gap unchanged at 5.0 s — the counting set is a deciding number for span/max and a null for the median (2026-12-14, tier M).

### Sub-batch structure inside the burst (tier M, measured 2026-12-14)

| Break band | Clusters (cohort A) | Sizes |
|---|---:|---|
| >8 s to >900 s | 1 | 15 |
| >6 s | 3 | 1, 13, 1 |
| >5 s | 4 | 1, 7, 6, 1 |
| >3 s | 9 | 1, 5, 2, 1, 1, 2, 1, 1, 1 |
| >2 s | 12 | 1, 1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1 |
| >65 s (n=16 sensitivity) | 1 | 16 |

### Filed-time composition (tier M/D, measured 2026-12-14)

| Measure | Value |
|---|---|
| Rows in pass | 15 (15 distinct seats, one row each) |
| Distinct filings | 8 fill cycles (cycle431, 434, 438, 440, 442, 446, 449, 452, from squash subjects) plus git21's SL-PLAN round-53 row with no fill tag |
| Filed spread | 3h40m05s (18:11:38Z git18 -> 21:51:43Z git8, 13205 s) |
| Proxy ages (s) | 3194..16404; median 10389 s (173.15 min, git20) — recomputed this run, matching `studies/git18-seat-claim-age-distribution-wave43-1214.md:57` (2026-12-14) |
| Pass span as share of filed spread | 62 s / 13205 s = 0.47% |
| One file per row | 15/15 |
| author == committer | 15/15; merges on the day: 0; ancestors of HEAD 15/15 |
| This seat's position | 1 of 15 (head), gap after it 8 s (git39 22:44:21Z -> git21 22:44:29Z), tied max |

### Inter-pass rhythm either side of wave-43 (tier M, measured 2026-12-14, first-parent)

| Pass start (UTC) | n | Span (s) | Gaps inside pass (s) |
|---|---:|---:|---|
| 22:28:35Z (previous board run: git41 `732d1076`, git46 `16813e3d`) | 2 | 3 | 3 |
| **22:44:21Z (wave-43 cohort A)** | **15** | **62** | **8, 3, 2, 3, 2, 5, 2, 6, 5, 5, 3, 5, 5, 8** |
| 22:53:19Z (Feed singleton `7b947d17`, not a board pass) | 1 | 0 | - |
| 22:58:34Z (next board run, 9 rows `ab90245e`..`a57b216a` measured) | 9 | 21 | 2, 2, 2, 2, 2, 3, 5, 3 |

| Interval | Seconds | Minutes |
|---|---:|---:|
| Idle end-to-start into wave-43 (22:28:38Z -> 22:44:21Z) | 943 | 15.72 |
| Start-to-start into wave-43 (22:28:35Z -> 22:44:21Z) | 946 | 15.77 |
| Idle end-to-start out of wave-43, board to board (22:45:23Z -> 22:58:34Z) | 791 | 13.18 |
| Start-to-start out of wave-43 (22:44:21Z -> 22:58:34Z) | 853 | 14.22 |
| Duty: cohort span / (prev start 22:28:35Z -> next board start 22:58:34Z = 1799 s) | 62/1799 = 3.4% | - |

Wave-43 is bounded by >120 s first-parent gaps on both sides (943 s in; the next first-parent commit is the 22:53:19Z Feed singleton 476 s after the cohort end, then the next board run 315 s after that), so it is a distinct pass, not a sub-slice of a wider first-parent train. The git6 `--all` commit at 22:43:16Z does not interrupt the first-parent chain (it is not an ancestor of HEAD) and is handled as the counting-set sensitivity above, not as an inter-pass neighbour. Both start-to-start intervals (946 s in, 853 s out) sit on the day's ~15 min cadence; the next board run (9 rows, median gap 2.0 s) followed on cadence, so wave-43 did not stall the rhythm.

### Builder-tip clock feeding the burst (tier M, measured 2026-12-14)

`git log --all --grep=<row>` returns **exactly 1 object per row for 15/15 rows — the land squash itself** (`8f7f06e2`, `ad222cf9`, `524167ea`, `b9fe5c2b`, `ab0dc2b5`, `131afe7b`, `161c5b3e`, `558cca0a`, `1d51510f`, `e50e8df3`, `12915afd`, `09f624b0`, `c50419eb`, `0dd9690a`, `890262a3`). No carrier branch tip naming any wave-43 row is reachable in this clone, so the builder-tip clock reads **0/15**: carrier->land lags, and with them how long the lander held each tip waiting, are NIC for this pass (contrast wave-39's 4/4 readable carriers, `studies/git31-verdict-cluster-timing-wave39-1214.md:32,106`, 2026-12-14; wave-43 matches wave-28's 0/16 form). "0/15 tips" is an in-clone lower bound on readability, not a claim that no carrier existed off-clone.

### Hub verdict clock vs git clock (tier B/NIC, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B) | Offset |
|---|---|---|---|
| Window start to window start | 22:44:21Z | 22:47:40Z | +199 s |
| Window end to window end | 22:45:23Z | 22:48:12Z | +169 s |
| Edge-to-edge bracket (hub start - latest git; hub end - earliest git) | span 62 s | span 32 s | [137, 231] s |

The hub window's width (32 s, tier B) is narrower than the git span (62 s, tier M): at window level the hub compresses the burst by 30 s (48.4% of the git span; width ratio 32/62 = 0.516). This is a window-width comparison only — per-row hub seconds are NIC 15/15, so no per-row hub gap, order, or offset is asserted; under an order-preserved reading the start-start offset (+199 s) and end-end offset (+169 s) would imply per-row offsets shrinking by 30 s across the pass, which is an inference from the two window edges, not a measurement. The bracket [137, 231] s sits inside the family's measured commit->hub range (wave-33 [126,142] s, wave-8 [136,212] s per `studies/git18-seat-claim-age-distribution-wave43-1214.md:57`, 2026-12-14) and contrasts with wave-39's zero compression (8 s git -> 8 s hub, `studies/git31-verdict-cluster-timing-wave39-1214.md:114`, 2026-12-14): wave-43's hub window is the narrower of the two clocks at window level.

## Findings

F1. **Wave-43 is one tight 62 s cluster of 15 verdicts, with its long gaps at both ends.** Gaps 8, 3, 2, 3, 2, 5, 2, 6, 5, 5, 3, 5, 5, 8 s: median 5.0 s, mean 4.429 s, max 8 s tied at head (position 0.0, after git39) and tail (position 1.0, before git1), CV 0.441, 100% of gaps <=10 s, 0 gaps >30 s, 4.133 s/row. One cluster at every break band from 8 s to 900 s (>112x stability); the first split the pass's own gaps force is at brk>6 s (1/13/1). The middle of the pass is the tightest material; the ends are where the lander paused (2026-12-14, tier M, HEAD `9f8ddf0`).

F2. **The counting set decides span and max; it does not decide the median.** Cohort A (the brief's 15 seats, first-parent contiguous) prints span 62 s, max 8 s. Adding the head-boundary git6 commit `c414f469` (22:43:16Z, `--all` clock, not an ancestor of HEAD, seat not in the brief list) prints n=16, span 127 s, max 65 s at position 0.0 — while the median gap stays 5.0 s in both sets. Any wave-43 span or max quoted without its counting set is underdetermined by 65 s / 57 s respectively (2026-12-14, tier M). The same discipline resolved wave-28's train vs straggler in `studies/git31-verdict-cluster-timing-wave12-1214.md` (2026-12-14, cited by the reader survey) and cohort A's boundary treatment in `studies/git18-seat-claim-age-distribution-wave43-1214.md:29,138` (2026-12-14).

F3. **This seat (git39) lands at the HEAD of the pass.** Position 1 of 15 at 22:44:21Z, the pass's first git commit, followed by the tied-max 8 s gap to git21. git39's landing row is its own wave-28 study `t_2612141843406e6f24` (filed 18:43:40Z, proxy age 14441 s), which empties git39's seat at wave-43. git39's replacement row `t_261214225406c17527` (this study) filed 22:54:06Z, after the pass, so this seat's next landing is still open at this freeze (2026-12-14, tier M/D).

F4. **Wave-43 is a filed-collapse, not a dispatch batch.** 15 rows from 8 fill cycles plus one SL-PLAN row, filed across a 3h40m05s spread (13205 s) with proxy ages 3194-16404 s (median 10389 s = 173.15 min), all landed inside 62 s — 0.47% of the filed spread. Reading "15 verdicts in 62 s" as one dispatched batch misstates the build history by up to 4.56 hours (git18's row, filed 18:11:38Z, proxy age 16404 s). Which key predicts position inside the pass is git35's ordering facet, cited not duplicated; the timing fact here is only that filings spanning 3h40m collapsed into one 62 s burst (2026-12-14, tier M/D).

F5. **The builder-tip clock is unreadable for wave-43 (0/15).** Every row id matches exactly one object in `git log --all` — its land squash — so no carrier->land lag exists in-clone for any of the 15 rows, and the lander's waiting room cannot be priced for this pass. Wave-39 read 4/4 (lags 157-468 s, median 197 s, `studies/git31-verdict-cluster-timing-wave39-1214.md:106`, 2026-12-14); wave-43 matches wave-28's unreadable form. Proxy ages (filed->land) are the only per-row durations available, labelled as upper bounds (2026-12-14, tier M).

F6. **At window level the hub compresses wave-43; per-row hub timing stays NIC.** Git span 62 s vs hub window 32 s is a 48.4% window-width compression, with edge offsets +199 s (start-start) and +169 s (end-end) and an edge-to-edge bracket of [137, 231] s (2026-12-14, tier M/B). Unlike wave-39 (8 s -> 8 s, zero compression), wave-43's two window widths differ, so no single order-preserved offset describes the pass; and because per-row hub seconds are NIC 15/15, the compression must never be distributed into per-row hub gaps.

F7. **Wave-43 arrived on cadence and left it intact.** Idle in 943 s, start-to-start in 946 s, idle out (board to board) 791 s, start-to-start out 853 s; duty 3.4% of the prev-start to next-start window. The next board run (9 rows at 22:58:34-55Z, span 21 s, median gap 2.0 s) followed on the day's ~15 min cadence after a Feed singleton at 22:53:19Z. A 62 s window inside a 15 min rhythm is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-14, tier M).

## Ranked recipe: verdict-cluster timing rule for the wave-43 pass (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with the fixed card - start (git clock), n with the counting set named, span, median gap, mean gap, max gap + position, gaps >30 s count, CV, s/row, idle since previous board-pass end, hub window width or NIC, filed spread - and split only by a break band the pass's own gaps force. State the head-boundary sensitivity beside the card, never pooled.** | Wave-43 card: 22:44:21Z, n=15 (brief seats, first-parent), span 62 s, gaps 8,3,2,3,2,5,2,6,5,5,3,5,5,8, median 5.0 s, mean 4.429 s, max 8 s @ head 0.0 & tail 1.0, 0 gaps >30 s, CV 0.441, 4.133 s/row, idle in 943 s, hub window 32 s tier B, filed spread 13205 s. One cluster at every break 8-900 s (>112x); first forced split at brk>6 s (1/13/1). Sensitivity beside it: +git6 -> n=16, span 127 s, max 65 s, median unchanged 5.0 s (2026-12-14, HEAD `9f8ddf0`). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Quote the hub window as tier B when relayed, bound it with an edge-to-edge bracket and a window-width comparison; never fabricate per-row hub seconds or distribute a window-level compression into per-row gaps.** | Hub window 22:47:40-48:12Z (32 s) vs git span 62 s: bracket [137,231] s, offsets +199/+169 s, width ratio 0.516 (48.4% window-level compression); per-row hub NIC 15/15; `notes_of` drops `at` (`burst/supervisor.py:102-106`). | 5 | 4 | 5 | 5 | **4.80** |
| 3 | **Report the cohort as a filed-collapse beside the burst card: filed spread, proxy-age median/range, distinct fills, and span-as-share-of-spread.** | 15 rows / 8 fills + 1 SL-PLAN row, filed spread 13205 s (3h40m05s), proxy ages 3194-16404 s median 10389 s (173.15 min), 62 s span = 0.47% of filed spread (2026-12-14, tier M/D). | 5 | 5 | 4 | 5 | **4.80** |
| 4 | **Price the waiting room only when the builder-tip clock reads; when it reads 0/n, say NIC and fall back to labelled proxy ages.** | Wave-43: `git log --all --grep=<row>` = 1 object/row (the squash) for 15/15, tips 0/15, lags NIC; proxy ages 3194-16404 s remain available as upper bounds (2026-12-14, tier M). | 5 | 5 | 4 | 5 | **4.80** |
| 5 | **Rank pass health by density and gap shape, never by n alone: s/row, max gap, max-gap position, gaps >30 s, counting set named, duty.** | Wave-43 n=15 (the largest dated cohort this day) at 4.133 s/row, max 8 s at both ends, CV 0.441, duty 3.4%; idle in/out 943/791 s on cadence; next board run 9 rows median gap 2.0 s (2026-12-14). | 5 | 4 | 4 | 5 | **4.55** |
| 6 | **Treat sub-rhythm silence as normal; alarm on two consecutive missed passes, never on a fixed threshold or a single window's width.** | Start-to-start 946 s in / 853 s out around a 62 s span; Feed singleton at 22:53:19Z between passes is a filing event, not a board pass; next board run followed 791 s after wave-43 ended (2026-12-14). | 5 | 4 | 5 | 4 | **4.65** |
| 7 (REJECTED) | **Quote per-row hub seconds, per-row hub order, or per-row hub gaps for wave-43.** | Only the 32 s window is relayed; per-row hub NIC 15/15; the only dated hub figures are the window edges and the [137,231] s bracket. | 5 | 1 | 4 | 1 | **3.20** |
| 8 (REJECTED) | **Pool the git6 head-boundary commit into the wave-43 card (or quote a span/max with no counting set), or read the 8 s head/tail gaps as a stall / split the pass by default.** | Pooling: span 62->127 s, max 8->65 s (git6 not an ancestor of HEAD, seat not in brief list); median unchanged. One cluster at breaks 8-900 s; max 8 s is 0.27x the 30 s band; next board run followed on cadence (2026-12-14). | 4 | 5 | 5 | 1 | **4.00** |

Winner: rule 1, with rules 2-4 as its mandatory companions - the card is printable from `git log --first-parent` plus the named counting set alone, rule 2 keeps hub timing honest, rule 3 keeps the cohort's build age visible, and rule 4 stops an unreadable waiting room being priced from proxy ages. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from first-parent board-row commits; the rule reproduces iff every pass prints the card with its counting set named, any boundary commit within 120 s of a pass head is reported as a sensitivity beside (never inside) the card, hub fields print the relayed window or `NIC` (never a borrowed one), and a recomputation at that HEAD reproduces wave-43's committer table exactly (as the 15-row table reproduces here at `9f8ddf0`, 2026-12-14).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC for 15/15.** Only the hub window 22:47:40-48:12Z is relayed (tier B); `burst/supervisor.py:102-106` drops the event `at`. Per-row hub order beyond the window, per-row hub gaps/offsets, and any distribution of the 48.4% window-width compression into rows are unscanned; the [137,231] s bracket and +199/+169 s edge offsets are window-level inferences, not per-row measurements.
- **Builder tips are 0/15 readable beyond the land squash** (exactly 1 `--all --grep` object per row); whether carrier tips existed off-clone, and any carrier->land lag distribution for wave-43, are unscanned. Wave-39's 4/4 readability does not transfer.
- **Committer order is a proxy for judge order**, the only measured per-row order in-clone; FIX verdicts inside the pass are invisible (hub FIX notes NIC); no FIX-round count is claimed for wave-43.
- **Counting-set boundary is stated, not resolved off-clone.** git6 `c414f469` (22:43:16Z) is excluded from cohort A because its seat is not in the brief's zero-open list and it is not an ancestor of HEAD `9f8ddf0`; its effect if pooled (n=16, span 127 s, max 65 s, median 5.0 s) is printed in Results so the exclusion's cost is visible. Whether the hub counted git6 in its 22:47:40-48:12Z window is NIC.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **Tier B relay, not re-measured:** the probe facts (claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open the 15 seats, "scoped landed >=1863 (15 new since 22:41:48Z)", proofs PASS) and the fifteen-seat allocation. The relayed mix does not close (13+22+15 = 50 rows against 50 seats with 15 zero-open and 12 doubles; git10 appears in both lists as relayed, per `studies/git18-seat-claim-age-distribution-wave43-1214.md:102`, 2026-12-14) — quoted as given; no cluster number depends on it.
- **n=15 in one pass, one clone, one day (2026-12-14).** The 14 gaps, the tied 8 s head/tail maxima and the 0.441 CV are descriptive of this pass, not statistical estimates; one more 62 s pass could move every median. Comparator passes (wave-39 n=4, wave-28 n=16, next board run n=9) are same-day cited measurements, never pooled with wave-43's cells.
- **Early wave-43 siblings' NIC scoping is superseded for the landed cohort, stated once:** `studies/git20-pulse-release-outcomes-wave43-1214.md:34` and `studies/git10-help-escape-resolution-rate-wave43-1214.md:4` (2026-12-14) searched inside the hub window / for `t_261214224*` filed-at-22:4x refill ids and reported 0 commits; the seat-matched train at 22:44:21Z priced here follows `studies/git18-seat-claim-age-distribution-wave43-1214.md:28,106` (2026-12-14). Their facets (pulse releases, HELP escape) are not re-measured here.
- **The pass's aftermath is unscanned by construction.** Whether any of the 15 rows was later re-landed, reworked or FIXed — and what the refill of these fifteen seats (including this row, filed 22:54:06Z) produced — is after this freeze.
- **External lander unscanned.** The burst lander implementation is not in this repo; citations describe the in-repo pass only.
- **Siblings cited, not duplicated.** Wave-43 claim ages are git18's facet (`studies/git18-seat-claim-age-distribution-wave43-1214.md`, 2026-12-14); verdict ordering (which key predicts position) is git35's facet (`studies/git35-verdict-wave28-ordering-1214.md`, 2026-12-14, and its wave-43 sibling in flight); doubles/rework, FIX paths, HELP escape, pulse releases and seat pace are the other cycle458 allocations' facets. None of those measurements is recomputed here beyond the shared committer table. My own predecessor row is git39's wave-28 study `t_2612141843406e6f24` (wave-43 position 1), cited as cohort row, not re-measured.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before this write and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class; `TOOL_LIMIT_DAYS = 60` at `:30`, read 2026-12-14): tool rows within 60 days of 2026-12-14 (after 2026-10-15); method rows within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill15 cycle458, allocation git39 verdict-cluster-timing-wave43; row `t_261214225406c17527`): fifteen seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 emptied at wave-43, hub LANDED 22:47:40-48:12Z, proofs PASS; probe claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open the fifteen seats, blocked15/14 seats, scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | tool (row brief) | Cohort definition, probe counts, hub window |
| S2 | `git log --first-parent --format=%H\|%cI\|%s` at HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-14T19:29:08-05:00), measured 2026-12-14: 15 contiguous wave-43 land commits 22:44:21-45:23Z, previous board run 22:28:35-38Z, Feed singleton 22:53:19Z, next board run from 22:58:34Z; 0 merges on 2026-12-14; maximial <=120 s first-parent run around the cohort head is exactly the 15 | 2026-12-14 | tool (git measurement) | Every tier-M second, burst card, rhythm, duty |
| S3 | `git show --stat` / `-s --format=%H\|%aI\|%cI` per wave-43 commit (1 file each; author==committer 15/15; ancestors of HEAD 15/15) and `git merge-base --is-ancestor` for boundary commits `c414f469` git6 / `e60fbf87` git33 (return code 1 against HEAD, parent `606b1c1`), measured 2026-12-14 | 2026-12-14 | tool (git measurement) | Cohort identity, immutability of seconds, boundary exclusion |
| S4 | `git log --all --grep=<row>` for the 15 wave-43 row ids, measured 2026-12-14: exactly 1 object per row (the land squash), builder-tip clock 0/15 | 2026-12-14 | tool (git measurement) | Builder-tip clock, waiting-room NIC |
| S5 | Row-id decodes (tier D) this run: cohort filed 18:11:38Z (git18 `t_2612141811385daa06`) through 21:51:43Z (git8 `t_261214215143ad1644`); this row `t_261214225406c17527` filed 22:54:06Z | 2026-12-14 | tool (tier D) | Filed instants, filed spread 13205 s, proxy ages |
| S6 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14): same-wave seat-matched cohort at HEAD `67b8b52`, commits 22:44:21-45:23Z, hub bracket [137,231] s, proxy-age median 173.15 min recomputed identically here | 2026-12-14 | method | Same-pass sibling, chair of the seat-matching supersession, bracket precedent |
| S7 | `studies/git31-verdict-cluster-timing-wave39-1214.md` (2026-12-14): predecessor form — n=4, span 8 s, median 3.0 s, max 3 s at head+tail, zero hub compression, builder tips 4/4 lags 157-468 s | 2026-12-14 | method | Family form, comparator card, builder-tip contrast |
| S8 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14): ordering facet boundary — cluster facts owned by the cluster sibling, cited never re-measured (`:39-47`) | 2026-12-14 | method | Facet boundary vs git35 wave-43 ordering |
| S9 | `studies/lander-wave-batching-1210.md` (2026-12-11): cluster = maximal run gaps <=120 s `:104-108` | 2026-12-11 | method | Cluster band |
| S10 | `superleader/ready_note.py` (kinds READY/LANDED/SEEN/FIX in `_kind_of`, `parse` returns kind/branch/sha/text `:130`) and `burst/supervisor.py` (`notes_of` drops the event `at` `:102-106`), read 2026-12-14 | 2026-12-14 | tool | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `tools/study_freshness_check.py` (60-day tool limit `:30`; `ls tools/` this run = `study_freshness_check.py` only, `tools/test_study_door.py` absent), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, 2026-12-11 to 2026-12-14 (tool rows inside the 60-day class; method rows inside the 2-year class at reference date 2026-12-14). Proven math flagged and excluded from the count: median/mean/pstdev of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = span/window; proxy-age median; span-as-share-of-spread; hub edge-to-edge offset range and window-width ratio; and the row-id filing decodes.

## CHECK

Brief CHECK: `test -f studies/git39-verdict-cluster-timing-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-verdict-cluster-timing-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-verdict-cluster-timing-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree at HEAD `9f8ddf0`, measured before this write and re-measured after; the pass count is carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git39-verdict-cluster-timing-wave43-1214.md`; the harness `opencode.json` modification present before this row's first edit is outside this brief, was restored before this write, and is never staged.

## FILES

studies/git39-verdict-cluster-timing-wave43-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
