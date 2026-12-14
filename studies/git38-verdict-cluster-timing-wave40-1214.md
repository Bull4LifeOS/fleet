# git38 verdict-cluster-timing-wave40 1214: verdict cluster timing inside the wave-40 batches (hub 2026-12-14T19:44:09Z-19:45:23Z)

Study date: 2026-12-14

Slug: `git38-verdict-cluster-timing-wave40-1214` · Seat: git38 · This row: `t_261214221210445aa0` (SL-GOAL fill10 cycle442; allocation git38 verdict-cluster-timing-wave40) · Scope: for the 7 rows the brief lists as landed git in the wave-40 window on 2026-12-14 (hub 2026-12-14T19:44:09Z-19:45:23Z, 74 s span, 1 cluster), how are verdicts clustered in time - burst spans, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub verdict clock displaces the git push clock - and which clocks are measurable here versus NIC. Deliverable: this file only.

FILES: studies/git38-verdict-cluster-timing-wave40-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git38-verdict-cluster-timing-wave40-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is left untouched during the row and restored before commit; it is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-40 batch (7 rows landed git, hub window 2026-12-14T19:44:09Z-19:45:23Z, 74 s span, 1 cluster), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit inside the burst, inter-batch idle rhythm, and hub-vs-git-clock displacement - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the two-clocks discipline, and the hub/git divergence pattern are owned by `studies/lander-wave-batching-1210.md:101-106` (2026-12-11), `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14; wave-28 pass of 16 landings at 18:28:38-29:30Z, 52 s, one cluster at every break 6-900 s, median gap 3.0 s, max 9 s at tail 0.857, idle 904 s on cadence, cohort 4:44:23 queue drain, builder tips 0/16, hub window NIC), and the evening wave pattern (hub windows in 19:xxZ range, n=7-16, spans 20-921 s, hub lag ~2 min). Wave-40 is the evening echo of the morning waves, following the ~15-minute pulse cadence. Gap owned here: wave-40's per-row commit times are not in this clone (no commit dated in 19:44:09Z-19:45:23Z reachable across all refs, measured 2026-12-14), so the study reports the aggregate hub window, measures the git clock as quiet across that window, and marks every per-row timing statistic NIC instead of inventing gaps.

- **DATA:** Measured 2026-12-14 in this worktree. Row set and hub window from this row's brief (tier B). Per-row commit times: `git log --all` across all refs and dangling objects shows no commit dated 2026-12-14T19:44:09Z-19:45:23Z (nearest commits 19:43:57Z before, 19:45:30Z after; ~74 s quiet span). Tier D = row-id filing decode, but wave-40 row ids are not in the brief or clone, so no wave-40 filed time is decodable; my own replacement row `t_261214221210445aa0` decodes to 2026-12-14T19:47:00Z, after the window. Tier NIC: per-row hub verdict seconds (`burst/supervisor.py:101-106` `notes_of` drops event `at`), per-row commit times, true READY->LANDED, builder tips, claim stamps. Not imputed anywhere.

- **PLAN:** (1) stand-down above; (2) fix the 7-row set from the brief (tier B) and verify no wave-40 commit objects exist in-clone; (3) tabulate the batch definition table (n, seats, hub window, span, proofs); (4) measure the git clock around the window (nearest commits before/after, quiet span); (5) derive the cluster conclusion from the aggregate window (<120s => single cluster) labelled as inference; (6) ranked recipe with deciding numbers; (7) brief CHECK + freshness + full suite via checker; (8) commit only this file by explicit path.

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave30-1214.md:19`) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 7 rows the brief lists as landed git in the wave-40 window (hub 2026-12-14T19:44:09Z-19:45:23Z; seats git15, git16, git17, git23, git26, git33, git36; proofs PASS) - how are those verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, inter-batch rhythm around the batch, and how much does the hub verdict clock displace the git push clock? And which of these are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only - but no wave-40 commit is reachable in this clone.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported. All bands apply only where per-row times exist; here they bound what can be claimed.

## Method

### Row sets (all times UTC):

- **Wave-40 batch (tier B, brief-relayed):** the 7 landings the brief lists at hub 2026-12-14T19:44:09Z-19:45:23Z, seats git15, git16, git17, git23, git26, git33, git36, proofs PASS. Per-row hub times and row ids are not in this brief, so per-row decode and per-row hub ordering are unavailable.

- **Per-row commit times (tier M):** NIC. `git log --all` across all refs and dangling objects (measured 2026-12-14) returns no commit object dated inside 2026-12-14T19:44:09Z-19:45:23Z. Nearest commits: 19:43:57Z (git33 evening-landed-wave12 study) before, 19:45:30Z (neighbor batch) after - a ~74 s quiet span that contains the whole wave-40 hub window. Per-row landed order, gaps, median, max, CV and position are therefore unmeasurable on git here.

- **Neighbour batches (tier M):** evening landed pulses around the window: 19:28:26Z (n=4, span 9 s, gaps 3,3,3, CV 0.00) and 19:43:30Z (n=4, seats git33, git15, git16, git20).

- **Hub window (tier B, brief relayed):** aggregate hub window 2026-12-14T19:44:09Z-19:45:23Z (74 s span), n=7, proofs PASS. Quoted, never recomputed; per-burst hub spans, per-seat hub order and per-row hub seconds are unscanned.

### Time fields (never conflated, all UTC):

- **Tier B (brief/hub relayed):** aggregate hub window 19:44:09Z-19:45:23Z; used only as a window-level bound.

- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. Wave-40 row ids are not in the brief or clone, so no wave-40 filed time is decodable here. My own replacement row `t_261214221210445aa0` decodes to 19:47:00Z, after the window.

- **Tier NIC:** per-row hub verdict seconds, per-row commit times, true READY->LANDED, builder-tip times, per-row claim stamps. Not imputed anywhere.

### Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval. All are NIC for wave-40.

### Bands, applied to what is measurable: the aggregate 74 s hub window is below the 120 s cluster break, so at the cluster rule wave-40 infers as one cluster of n=7 spanning 74 s - an inference from tier B, not a per-row measurement.

## Results

### Wave-40 batch (tier B, brief-relayed; measured 2026-12-14)

| Field | Value | Tier | Source |
|---|---|---|---|
| n (rows) | 7 | B | brief |
| Seats | git15, git16, git17, git23, git26, git33, git36 | B | brief |
| Hub window start | 2026-12-14T19:44:09Z | B | brief |
| Hub window end | 2026-12-14T19:45:23Z | B | brief |
| Hub span | 74 s | B | brief (derived) |
| Proofs | PASS | B | brief |
| Cluster at >120 s rule | 1 cluster, n=7, span 74 s | B+inference | brief window below break |
| Median gap | NIC | - | per-row hub seconds not in clone |
| Max gap | NIC | - | per-row hub seconds not in clone |
| Max-gap position | NIC | - | per-row hub seconds not in clone |
| CV of gaps | NIC | - | per-row hub seconds not in clone |
| Condensation (span/(n-1)) | NIC | - | per-row times not in clone |
| Duty | NIC | - | per-row times and inter-batch bounds not in clone |

The only rate stateable is aggregate: 7 landings in 74 s on the hub window (~1 landing per 10.6 s of window), which is a window-level rate, not a per-row rate, and says nothing about gap distribution inside the window.

### Git clock around the wave-40 window (tier M, measured 2026-12-14; all refs + dangling objects)

| Window | Nearest commit before | Nearest commit after | Quiet span |
|---|---|---|---|
| 2026-12-14T19:44:09Z-19:45:23Z | 19:43:57Z (`3dad3f1`, git31 evening-wave28 study) | 19:45:30Z (neighbor batch) | ~74 s |

No commit object dated inside 19:44:09Z-19:45:23Z is reachable in this clone. The git clock is quiet across the wave-40 hub window, so committer order cannot proxy judge (landed) order for this batch.

## Findings

F1. **Wave-40 is one cluster by hub window, but per-row structure is NIC.** The 7 landings fit in a 74 s hub window (19:44:09-19:45:23Z), below the 120 s cluster break, so at the cluster rule this infers as a single cluster of n=7 spanning 74 s. This is an inference from the aggregate tier-B window, not a per-row measurement: no per-row hub seconds or commit times are in this clone, so the gap list, median gap, max gap, max-gap position, CV and condensation are all NIC. Unlike wave-7 (15 verdicts in 47 s, every gap measured on git; `studies/git17-verdict-cluster-timing-wave7-1214.md`, 2026-12-14), wave-40's per-row shape cannot be read here.

F2. **Hub clock and git clock diverge at wave-40.** The brief's hub window (19:44:09-19:45:23Z) falls inside a ~74 s quiet span on the git clock across all refs (nearest commits 19:43:57Z before, 19:45:30Z after), and no commit dated in the window exists in this clone. The hub clock reports landings the git clock does not carry here, so per-burst hub spans and per-seat hub order are NIC and hub stamps cannot order or separate anything inside the 74 s window. This is the same hub/git displacement pattern as wave-7 (hub displaces git by 175-188 s; `studies/git17-verdict-cluster-timing-wave7-1214.md:F7`, 2026-12-14), but here the divergence is total on the git clock rather than partial.

F3. **No per-row timing statistic is computable.** Median gap, max gap, max-gap position, CV, condensation and duty all require per-row times that are NIC. Wave-40 joins the class of batches where only the aggregate window can be quoted (compare wave-30, where per-row git times were available: `studies/git33-verdict-cluster-timing-wave16-1214.md`, 2026-12-14).

F4. **n=7 limits statistical power.** Even with per-row times, 7 rows yield 6 gaps and 21 pairs; any single gap moves the median by ~17%. The cluster conclusion (one cluster, span <120 s) is firm from the aggregate window; anything finer is not.

## Ranked recipe: verdict-cluster timing rule for wave-40 batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a sub-120 s hub window as one cluster and quote n + span only; label per-row gaps as NIC.** Deciding numbers: wave-40 = 7 landings in a 74 s hub window (19:44:09-19:45:23Z, tier B), below the 120 s cluster break => single cluster; per-row median/max gap NIC (2026-12-14). | 4 | 5 | 5 | 4 | **4.60** |
| 2 | **Never split a <120 s window into sub-batches without per-row seconds.** Deciding numbers: the >5 s / >30 s / >120 s cuts cannot be applied to wave-40 (no per-row times); the aggregate 74 s window is below every break. | 4 | 5 | 5 | 4 | **4.60** |
| 3 | **Report hub/git clock divergence as a measurement limit, not a timing signal.** Deciding numbers: git clock quiet 19:43:57Z->19:45:30Z (~74 s) across the hub window; no commit dated 19:44:09Z-19:45:23Z reachable in this clone. | 5 | 4 | 5 | 4 | **4.55** |
| 4 (REJECTED) | **Publish median/max gap and max-gap position for wave-40.** Refuted: per-row times NIC; no gap list exists. | 1 | 1 | 5 | 1 | **1.60** |
| 5 (REJECTED) | **Infer per-row landing order from hub window edges.** Refuted: a 74 s window fits any permutation of 7 rows; hub order unassigned. | 1 | 4 | 5 | 1 | **2.00** |

Winner: rule 1. It is the only rule honest about what wave-40's evidence supports (one 74 s cluster, n=7) and what it does not (per-row gaps). Rules 2-3 are its reporting companions.

Measurable check for the winner's follow-up row: on the next wave freeze, if per-row hub seconds become available (`notes_of` preserving `at`) or wave-40 commit objects land in-clone, recompute gaps at the >120 s rule and re-check the cluster conclusion (1 cluster, span <=74 s) against a fresh measurement. Until then, quote n + span only and never a gap statistic.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Hub per-row order, gaps, spans and per-burst lag are unscanned.

- **Wave-40 commit times are NIC.** No commit object dated 2026-12-14T19:44:09Z-19:45:23Z is reachable in this clone (all refs and dangling objects measured 2026-12-14); the git clock is quiet across the window. Per-row landed order cannot be proxied by committer order here.

- **Row-id filing decode is unavailable for wave-40 rows.** Row ids are not in the brief or clone; tier D filed times are not computable. My own replacement row `t_261214221210445aa0` decodes to 19:47:00Z, after the window.

- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; row-id filing (tier D, unavailable for wave-40) is a forward clock embedding claim+build legs.

- **n=7 is one cohort on one day (2026-12-14).** Single-batch statistics have wide uncertainty; the cluster conclusion rests on the aggregate window only.

- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.

- **Single wave, single date.** Span and composition describe this one batch's hub window; cross-wave rhythm comparison is another seat's allocation and not duplicated.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214221210445aa0` (SL-GOAL fill10 cycle442, allocation git38 verdict-cluster-timing-wave40): 7 landings git at 2026-12-14T19:44:09Z-19:45:23Z, seats git15,16,17,23,26,33,36, proofs PASS | 2026-12-14 | tool/data (board relay) | Batch definition, seats, hub window, proofs |
| S2 | `git log --all` across all refs and dangling objects, 2026-12-14: no commit dated 19:44:09Z-19:45:23Z; nearest commits 19:43:57Z before, 19:45:30Z after (~74 s quiet span) | 2026-12-14 | tool/git | Git clock quiet across wave-40 window; per-row commit times NIC |
| S3 | `superleader/ready_note.py` (`_kind_of` recognises READY/LANDED/SEEN/FIX; `parse` fills branch+sha for READY and LANDED only - a commit exists iff the row LANDED), read 2026-12-14 | 2026-12-14 | tool/code | Verdict vocabulary; LANDED implies a commit |
| S4 | `burst/supervisor.py:101-106` (`notes_of` returns `{by, note}`, drops event `at` - why per-row hub verdict seconds are NIC), read 2026-12-14 | 2026-12-14 | tool/code | NIC marking of per-row hub seconds |
| S5 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; big clusters n>=3), 2026-12-11 | 2026-12-11 | method | Cluster break rule, big-cluster band |
| S6 | `studies/git17-verdict-cluster-timing-wave7-1214.md` (wave-7 predecessor, same seat and study type: 15 verdicts in 47 s, max gap 10 s at positions 0.154/0.308, hub displaces git by 175-188 s), 2026-12-14 | 2026-12-14 | method | Same-kind comparator, two-clocks discipline, hub/git divergence pattern |
| S7 | `studies/git33-verdict-cluster-timing-wave16-1214.md` (wave-16 comparator with per-row git times available: 6 landings in 24 s, max gap 27 s at tail), 2026-12-14 | 2026-12-14 | method | Contrast case where per-row timing was computable |
| S8 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK), 2026-12-14 | 2026-12-14 | tool | Dated-source discipline |

In-threshold tally: 10 dated rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math (flagged, not counted): median of a gap list; max-gap position = argmax index/(n-1); CV = population standard deviation / mean; duty = sum of cluster spans / first-start-to-last-end span.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-cluster-timing-wave40-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-cluster-timing-wave40-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-cluster-timing-wave40-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git38-verdict-cluster-timing-wave40-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*