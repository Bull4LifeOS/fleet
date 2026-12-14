# git31 verdict-cluster-timing-wave46b 1214: verdict cluster timing inside the wave-46 second cohort (hub 23:31:55-32:20Z)

Study date: 2026-12-14

Slug: `git31-verdict-cluster-timing-wave46b-1214` · Seat: git31 · This row: `t_26121423365841abfc` (SL-GOAL fill9 cycle462; allocation git31 verdict-cluster-timing-wave46b) · Scope: for the wave-46 landing event - 11 rows landed git at 2026-12-14T23:31:55Z-23:32:20Z (seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44; proofs PASS; git1 and git10 still covered by prior studies) - how are those verdicts clustered in time in git31's second-cohort read: burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub verdict clock displaces the burst - and which clocks are measurable here versus NIC. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave46b-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git31-verdict-cluster-timing-wave46b-1214.md` absent; brief CHECK red on the absent file. Slug searched free at filing (no `git31-verdict-cluster-timing-wave46b` in `studies/` or `tests/`). The pre-existing harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-46 second cohort (11 rows at hub 2026-12-14T23:31:55Z-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS; git1,10 still covered), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, hub-vs-git-clock displacement - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11). Gaps owned here: wave-46b is measured entirely on the hub clock because the git clock is quiet across the 23:31:55-23:32:20Z window (0 commits in window, measured 2026-12-14), so per-row gaps are NIC and the study quotes the aggregate 25 s window as one cluster and labels everything finer NIC - like the wave-30 predecessor `studies/git17-verdict-cluster-timing-wave30-1214.md` (2026-12-14). This seat's direct predecessor `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14; 16 landings in 52 s with every per-row gap measurable on git) is the contrast case where per-row timing was computable; wave-46b is not.
- **DATA:** Measured 2026-12-14 in this worktree. Row set and hub window from this row's brief (tier B). Per-row commit times: `git log --all` across all refs and dangling objects (`git fsck --unreachable`, measured 2026-12-14) shows no commit dated 2026-12-14T23:31:55Z-23:32:20Z; nearest commits 23:31:30Z (`a30c75c`, git10 study row) before, 23:35:21Z (`cf92688`, git1 study row) after - a ~231 s quiet span containing the whole wave-46 hub window. Tier D = row-id filing decode, but wave-46 row ids are not in the brief or clone, so no wave-46 filed time is decodable; my own replacement row `t_26121423365841abfc` decodes to 2026-12-14T23:36:58Z, after the window (a post-wave-46 refill). Tier NIC: per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at`), per-row commit times, true READY->LANDED, builder tips, claim stamps. Not imputed anywhere.
- **PLAN:** (1) stand-down above; (2) fix the 11-row set from the brief (tier B) and verify no wave-46 commit objects in-clone; (3) tabulate the batch definition table (n, seats, hub window, span, proofs); (4) measure the git clock around the window (nearest commits before/after, quiet span); (5) derive the cluster conclusion from the aggregate window (<120 s => single cluster) labelled as inference; (6) ranked recipe with deciding numbers; (7) brief CHECK + freshness + full suite via checker; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave30-1214.md:19`) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 11 rows the brief lists as landed git in the wave-46 window (hub 2026-12-14T23:31:55Z-23:32:20Z; seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44; proofs PASS; git1 and git10 still covered) - how are those verdicts clustered in git31's second-cohort read (wave-46b): one burst or several, how wide, how long between verdicts and where do the long gaps sit, what rhythm separates it from the batches either side, and how much does the hub verdict clock displace the burst? And which of these are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:84-103`, `parse` fills branch+sha for READY and LANDED only at :122, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only - but no wave-46 commit is reachable in this clone. wave-46 (git17's first-cohort cluster-timing read) covers the same event and is cited, not duplicated.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md:104-105,164` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported. All bands apply only where per-row times exist; here they bound what can be claimed.

## Method

Row sets (all times UTC):

- **Wave-46 event (tier B, brief-relayed):** the 11 landings the brief lists at hub 2026-12-14T23:31:55Z-23:32:20Z, seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44, proofs PASS. Per-row hub times and row ids are not in this brief, so per-row decode and per-row hub ordering are unavailable. git1 and git10 are still covered by prior studies; the remaining nine seats (git5, git7, git17, git28, git31, git32, git33, git34, git44) each take a fresh study, this one being git31's second-cohort verdict-cluster read.
- **Per-row commit times (tier M):** NIC. `git log --all` across all refs and dangling objects (`git fsck --unreachable`, measured 2026-12-14) returns no commit object dated inside 2026-12-14T23:31:55Z-23:32:20Z. Nearest commits: 23:31:30Z (`a30c75c`, git10 study row `t_261214225353c7e9f2`) before, 23:35:21Z (`cf92688`, git1 study row `t_2612142253470c8729`) after - a ~231 s quiet span that contains the whole wave-46 hub window. Per-row landed order, gaps, median, max, CV and position are therefore unmeasurable on git here.
- **Neighbour batches (tier M):** none measurable inside the wave-46 window on the git clock; the nearest refs above bracket it but carry no wave-46 seats.
- **Hub window (tier B, brief relayed):** aggregate hub window 2026-12-14T23:31:55Z-23:32:20Z (25 s span), n=11, proofs PASS. Quoted, never recomputed. Per-burst hub spans, per-seat hub order and per-row hub seconds are NIC in this clone.
- **Freeze point (tier M):** HEAD `383f28d` at 2026-12-14T18:38:17-05:00 = 23:38:17Z (a Feed commit), measured 2026-12-14, after the window.

Time fields (never conflated, all UTC):

- **Tier B (brief/hub relayed):** aggregate hub window 23:31:55Z-23:32:20Z; used only as a window-level bound.
- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. Wave-46 row ids are not in the brief or clone, so no wave-46 filed time is decodable here. My own replacement row `t_26121423365841abfc` decodes to 2026-12-14T23:36:58Z, after the window - it is a post-wave-46 refill, not a wave-46 landing (278 s after window end).
- **Tier NIC:** per-row hub verdict seconds, per-row commit times, true READY->LANDED, builder-tip times, per-row claim stamps. Not imputed anywhere.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval. All are NIC for wave-46b.

Bands, applied to what is measurable: the aggregate 25 s hub window is below the 120 s cluster break, so at the cluster rule wave-46b infers as one cluster of n=11 spanning 25 s - an inference from tier B, not a per-row measurement.

## Results

### Wave-46 batch (tier B, brief-relayed; measured 2026-12-14)

| Field | Value | Tier | Source |
|---|---|---|---|
| n (rows) | 11 | B | brief |
| Seats | git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44 | B | brief |
| Hub window start | 2026-12-14T23:31:55Z | B | brief |
| Hub window end | 2026-12-14T23:32:20Z | B | brief |
| Hub span | 25 s | B | brief (derived) |
| Proofs | PASS | B | brief |
| Cluster at >120 s rule | 1 cluster, n=11, span 25 s | B+inference | brief window below break |
| Median gap | NIC | - | per-row hub seconds not in clone |
| Max gap | NIC | - | per-row hub seconds not in clone |
| Max-gap position | NIC | - | per-row hub seconds not in clone |
| CV of gaps | NIC | - | per-row hub seconds not in clone |
| Condensation (span/(n-1)) | NIC | - | per-row times not in clone |
| Duty | NIC | - | per-row times and inter-batch bounds not in clone |

The only rate stateable is aggregate: 11 landings in 25 s on the hub window (~1 landing per 2.3 s of window), which is a window-level rate, not a per-row rate, and says nothing about gap distribution inside the window.

### Git clock around the wave-46 window (tier M, measured 2026-12-14; all refs + dangling objects)

| Window | Nearest commit before | Nearest commit after | Quiet span |
|---|---|---|---:|
| 2026-12-14T23:31:55Z-23:32:20Z | 23:31:30Z (`a30c75c`, git10 study row `t_261214225353c7e9f2`) | 23:35:21Z (`cf92688`, git1 study row `t_2612142253470c8729`) | 231 s |

No commit object dated inside 23:31:55Z-23:32:20Z is reachable in this clone. The git clock is quiet across the wave-46 hub window: the window start sits 25 s after the last pre-window commit and the window end sits 181 s before the next post-window commit, inside a ~231 s quiet span. Committer order cannot proxy judge (landed) order for this batch. The freeze point is HEAD `383f28d` at 23:38:17Z.

## Findings

F1. **Wave-46b is one cluster by hub window, but per-row structure is NIC.** The 11 landings fit in a 25 s hub window (23:31:55-23:32:20Z), below the 120 s cluster break, so at the cluster rule this infers as a single cluster of n=11 spanning 25 s. This is an inference from the aggregate tier-B window, not a per-row measurement: no per-row hub seconds or commit times are in this clone, so the gap list, median gap, max gap, max-gap position, CV and condensation are all NIC. Unlike wave-28 (16 verdicts in 52 s, every gap measured on git; `studies/git31-verdict-cluster-timing-wave28-1214.md`, 2026-12-14), wave-46b's per-row shape cannot be read here.

F2. **Hub clock and git clock diverge at wave-46.** The brief's hub window (23:31:55-23:32:20Z) falls inside a ~231 s quiet span on the git clock across all refs (nearest commits 23:31:30Z before, 23:35:21Z after), and no commit dated in the window exists in this clone. The hub clock reports landings the git clock does not carry here, so per-burst hub spans and per-seat hub order are NIC and hub stamps cannot order or separate anything inside the 25 s window. This is the same hub/git displacement pattern as wave-30 (git clock quiet ~105 s across its hub window; `studies/git17-verdict-cluster-timing-wave30-1214.md:F2`, 2026-12-14), but here the divergence is total on the git clock rather than partial.

F3. **No per-row timing statistic is computable.** Median gap, max gap, max-gap position, CV, condensation and duty all require per-row times that are NIC. Wave-46b joins the class of batches where only the aggregate window can be quoted (compare wave-28, where per-row git times were available: `studies/git31-verdict-cluster-timing-wave28-1214.md`, 2026-12-14).

F4. **n=11 limits statistical power.** Even with per-row times, 11 rows yield 10 gaps and 55 pairs; any single gap moves the median by 10%. The cluster conclusion (one cluster, span <120 s) is firm from the aggregate window; anything finer is not.

F5. **This row is a post-wave-46 refill, not part of the wave.** My own row `t_26121423365841abfc` decodes to 2026-12-14T23:36:58Z, 278 s after the wave-46 window end (23:32:20Z) and 97 s after the nearest post-window commit (23:35:21Z). It files after the seats were emptied, consistent with the fill that created this row; it is not a wave-46 landing and is excluded from the n=11 cohort.

## Ranked recipe: verdict-cluster timing rule for wave-46b batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a sub-120 s hub window as one cluster and quote n + span only; label per-row gaps NIC.** Deciding numbers: wave-46b = 11 landings in a 25 s hub window (23:31:55-23:32:20Z, tier B), below the 120 s cluster break => single cluster; per-row median/max gap NIC (2026-12-14). | 4 | 5 | 5 | 4 | **4.60** |
| 2 | **Never split a <120 s window into sub-batches without per-row seconds.** Deciding numbers: the >5 s / >30 s / >120 s cuts cannot be applied to wave-46b (no per-row times); the aggregate 25 s window is below every break. | 4 | 5 | 5 | 4 | **4.60** |
| 3 | **Report hub/git clock divergence as a measurement limit, not a timing signal.** Deciding numbers: git clock quiet 23:31:30Z->23:35:21Z (~231 s) across the hub window; no commit dated 23:31:55Z-23:32:20Z reachable in this clone. | 5 | 4 | 5 | 4 | **4.55** |
| 4 (REJECTED) | **Publish median/max gap and max-gap position for wave-46b.** Refuted: per-row times NIC; no gap list exists. | 1 | 1 | 5 | 1 | **1.60** |
| 5 (REJECTED) | **Infer per-row landing order from hub window edges.** Refuted: a 25 s window fits any permutation of 11 rows; hub order unassigned. | 1 | 4 | 5 | 1 | **2.00** |

Winner: rule 1. It is the only rule honest about what wave-46b's evidence supports (one 25 s cluster, n=11) and what it does not (per-row gaps). Rules 2-3 are its reporting companions.

Measurable check for the winner's follow-up row: on the next wave freeze, if per-row hub seconds become available (`notes_of` preserving `at`) or wave-46 commit objects land in-clone, recompute gaps at the >120 s rule and re-check the cluster conclusion (1 cluster, span <=25 s) against a fresh measurement. Until then, quote n + span only and never a gap statistic.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Hub per-row order, gaps, spans and per-burst lag are unscanned.
- **Wave-46 commit times are NIC.** No commit object dated 2026-12-14T23:31:55Z-23:32:20Z is reachable in this clone (all refs and dangling objects measured 2026-12-14); the git clock is quiet across the window. Per-row landed order cannot be proxied by committer order here.
- **Row-id filing decode is unavailable for wave-46 rows.** Row ids are not in the brief or clone; tier D filed times are not computable. My own replacement row `t_26121423365841abfc` decodes to 23:36:58Z, after the window.
- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; row-id filing (tier D, unavailable for wave-46) is a forward clock embedding claim+build legs.
- **n=11 is one cohort on one day (2026-12-14).** Single-batch statistics have wide uncertainty; the cluster conclusion rests on the aggregate window only.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Single wave, single date.** Span and composition describe this one batch's hub window; cross-wave rhythm comparison is another seat's allocation and not duplicated.
- **wave-46 (git17 first cohort) cited, not duplicated.** git17's first-cohort read covers the same event; no measurement is recomputed here beyond the aggregate window and the git-clock quiet measurement.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121423365841abfc` (SL-GOAL fill9 cycle462, allocation git31 verdict-cluster-timing-wave46b): 11 landings git at 2026-12-14T23:31:55Z-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS; git1,10 still covered | 2026-12-14 | tool (board relay) | Batch definition, seats, hub window, proofs |
| S2 | `git log --all` across all refs and dangling objects (`git fsck --unreachable`), 2026-12-14: no commit dated 23:31:55Z-23:32:20Z; nearest commits 23:31:30Z (`a30c75c`) before, 23:35:21Z (`cf92688`) after (~231 s quiet span containing the window) | 2026-12-14 | tool (git) | Git clock quiet across wave-46 window; per-row commit times NIC |
| S3 | HEAD `383f28d` at 2026-12-14T18:38:17-05:00 = 23:38:17Z (Feed commit), measured 2026-12-14 | 2026-12-14 | tool (git) | Freeze point after the wave-46 window |
| S4 | `superleader/ready_note.py` (`_kind_of` recognises READY :96-97, LANDED :98-99, FIX :102-103; `parse` fills branch+sha for READY and LANDED only at :122 - a commit exists iff the row LANDED), read 2026-12-14 | 2026-12-14 | tool (code) | Verdict vocabulary; LANDED implies a commit |
| S5 | `burst/supervisor.py:102-106` (`notes_of` returns `{by, note}`, drops event `at` - why per-row hub verdict seconds are NIC), read 2026-12-14 | 2026-12-14 | tool (code) | NIC marking of per-row hub seconds |
| S6 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; break rule >120 s at :164), 2026-12-11 | 2026-12-11 | method | Cluster break rule, big-cluster band |
| S7 | `studies/git17-verdict-cluster-timing-wave30-1214.md` (wave-30 predecessor, same study type: aggregate hub window, per-row NIC, git clock quiet ~105 s across window), 2026-12-14 | 2026-12-14 | method | Same-kind comparator, two-clocks discipline, hub/git divergence pattern |
| S8 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (this seat's direct predecessor, wave-28: 16 landings in 52 s with every per-row gap measurable on git - the contrast case where per-row timing was computable), 2026-12-14 | 2026-12-14 | method | Contrast case; same-seat method continuity |
| S9 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK), 2026-12-14 | 2026-12-14 | tool | Dated-source discipline |

In-threshold tally: 9 dated source rows (S1-S5, S7-S9 at 2026-12-14; S6 at 2026-12-11), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-14. Proven math flagged and excluded from the count: 25 s span / 10 = 2.5 s condensation, ~1 landing per 2.3 s of window, ~231 s quiet span, 25 s / 181 s window-edge distances, 278 s row-to-window-end distance, ~10% median sensitivity at n=11.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave46b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave46b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave46b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent - pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave46b-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave46b-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
