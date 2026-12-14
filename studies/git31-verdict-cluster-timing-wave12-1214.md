# git31 verdict-cluster-timing-wave12 1214: verdict cluster timing inside the wave-12 batch (13:13Z git clock)

Study date: 2026-12-14

Slug: `git31-verdict-cluster-timing-wave12-1214` · Seat: git31 · This row: `t_261214132047922b22` (SL-GOAL fill7 cycle403; allocation git31 verdict-cluster-timing-wave12) · Scope: for the 7 rows this row's brief lists as landed in the wave-12 sweep of 2026-12-14, how are their verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub/relayed clock distorts that timing. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave12-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git31-verdict-cluster-timing-wave12-1214.md` absent; brief CHECK red on the absent file. Slug searched free at filing (no `git31-verdict-cluster-timing` in `studies/` or `tests/`). The pre-existing harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-12 sweep (the 7 rows this row's brief lists as landed 2026-12-14T13:15:50Z-13:16:37Z), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, inter-batch start/idle rhythm, and hub-clock vs git-clock distortion. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster-timing method (bursts, gaps + gap position, CV, inter-batch rhythm, hub anchoring) is owned by `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; wave-6 train 10:43:21-11:13:07Z, 3 bursts spans 75/35/9 s, gaps median 7.0 s, max 52 s head, start-start 890/887 s) and by its morning carrier `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; n=53, 8 clusters, start-start median 876 s, idle 818 s, duty 9.9%). Wave-12 **ordering** is owned by `studies/git35-verdict-wave12-ordering-1214.md` (2026-12-14), and order+pacing on one morning train by this seat's own `tests/test_git31_batch14_verdict_order_1214.py` (2026-12-14). Gap owned here: nobody has measured wave-12's **cluster** structure against this clone's git clock - and this row's brief and the git35 sibling both quote a git clock (13:15:50Z-13:16:37Z, 47 s span, one train) that the first-parent log in this clone does not reproduce, so the tightest-hour timing structure of the newest batch is unmeasured.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772801e4` (committer 2026-12-14T17:08:42Z): `git log --first-parent` committer times for all 2,378 commits (window 2026-12-06T17:28:18Z-2026-12-14T17:08:42Z), row-id filing decode (tier D, chars 2-13 as YYMMDDHHMMSS UTC), and the brief's batch label 2026-12-14T13:15:50Z-13:16:37Z with the relayed hub window 13:06Z-13:15Z (both tier B). Author time == committer time verified for all 7 cohort commits, and every one of them is an ancestor of `main` and of `origin/main` in this clone, so their committer seconds are immutable here, not a re-commit artefact. Per-row READY/FIX/LANDED note seconds and per-row hub verdict instants are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`), so true READY age and per-row hub order are NIC, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the cohort from the brief's 7 row ids, look each up with `git log --all --grep`, and verify author==committer and main-line reachability; (3) cluster the whole 11:00Z-15:00Z landing window at a >= 60 s break to get train boundaries, never assumed; (4) tabulate per-cluster span/gaps/median/max/max-position/CV and the brief-set vs train-membership split; (5) tabulate inter-batch start-start and idle end-to-start rhythm; (6) measure the relayed clock's distortion against the squash clock; (7) concordance of filed/proxy-age/seat against measured order inside the train; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists; >=5 dated citations; question/method/results/ranked-recipe/limits all present with named row ids and measured timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14, `ls` no such file), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the 7 rows this row's brief (fill7 cycle403, probe 2026-12-14T13:17Z) lists as landed in the wave-12 sweep - git3 `t_261214091935d7df1d`, git11 `t_261214122039922eb7`, git18 `t_261214122044c4784a`, git31 `t_261214100738955276`, git35 `t_2612141007455eb79f`, git36 `t_2612141007509b6452`, git40 `t_261214100748254e1e` - how are those verdicts clustered in time: one train or several, how wide, how long between verdicts, where does the long gap sit, what rhythm separates batches, and how far does the relayed batch label sit from this clone's squash clock? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-99,107-112`, read 2026-12-14); in this clone only the squash commit that a LANDED note produced is measurable. Bands, fixed before results: brief-listed 7-row set; the full train containing them (all members, threshold below); intra-train gaps; start-start and idle intervals. Never imputed: per-row hub seconds.

## Method

Four clocks, never conflated (all UTC; tier M = measured in-clone git, tier D = row-id decode, tier B = brief/hub relayed, tier NIC = not in clone):

- **Squash/verdict clock (tier M, primary):** first-parent `git log` committer time at HEAD `bc4c772801e4`, measured 2026-12-14. The only measured per-row verdict clock in-clone. Reachability from `main`/`origin/main` and author==committer were checked before it was used as immutable.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Proxy age (Clock P) = filed -> squash seconds; an upper bound on true READY age (it contains claim + build legs), never labelled READY age.
- **Relayed batch label (tier B):** the brief's "landed git 2026-12-14T13:15:50Z-13:16:37Z" and the relayed hub window 13:06Z-13:15Z. Treated as a hub-side reading, never as a git clock, exactly because the same numbers do not reproduce in-clone.
- **True READY->LANDED and per-row hub seconds:** NIC for 7/7 - `burst/supervisor.py:102-106` `notes_of` returns `{by, note}` only and drops the event `at`.

**Clustering rule:** measured, not assumed. Over the 11:00Z-15:00Z window a gap of >= 60 s to the previous landing starts a new train (the wave-6b predecessor used > 120 s and still found 3 bursts; 60 s is the looser bound, so a train found at 60 s is at least as tight). Reported per cluster: span, gap list, median/mean, max gap and its relative position (index of the gap / count of gaps), population CV, share of gaps <= 10 s.

**Order measure:** pairwise tau against measured commit order inside the train (earlier-landed should carry the smaller key for filed/seat/age-asc, the larger proxy age for age-desc), plus adjacent-pair monotonicity. At n=7 there are 21 pairs, at n=6 there are 15.

## Results

### The brief's 7 rows against the measured squash clock (tier M/D, measured 2026-12-14 at HEAD `bc4c772801e4`)

| Pos | Row | Seat (measured) | Seat (relayed) | Fill (measured) | Filed (D) | Squash (M) | Proxy age (s) | Commit |
|---|---|---|---|---|---|---|---:|---|
| 1 | t_2612141007455eb79f | git36 | git35 | fill14-cycle390 | 10:07:45Z | 13:13:16Z | 11131 | 0641f4b |
| 2 | t_261214100738955276 | git31 | git31 | fill14-cycle390 | 10:07:38Z | 13:13:18Z | 11140 | 29e1bcd |
| 3 | t_2612141007509b6452 | git40 | git36 | fill14-cycle390 | 10:07:50Z | 13:13:20Z | 11130 | 8e7694f |
| 4 | t_261214122044c4784a | git18 | git18 | fill6-cycle397 | 12:20:44Z | 13:13:23Z | 3159 | f46cf2c |
| 5 | t_261214122039922eb7 | git11 | git11 | fill6-cycle397 | 12:20:39Z | 13:13:31Z | 3172 | ee1bc44 |
| 6 | t_261214091935d7df1d | git3 | git3 | fill10-cycle385 | 09:19:35Z | 13:13:33Z | 14038 | 30de340 |
| - | t_261214100748254e1e | git39 | git40 | fill14-cycle390 | 10:07:48Z | 13:58:05Z | 13817 | f9f7f59 |

Seat column is the `burst agent gitNN` in the squash subject itself; three of the seven relayed attributions (git35, git36, git40) do not match the commit that carries the row id.

### Cluster structure (tier M, measured 2026-12-14)

| Cluster (git clock) | Members | n | Span (s) | Gaps (s) | Median (s) | Max (s) | Max position | CV | Gaps <= 10 s |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| C1 13:13:16Z-13:13:33Z | git36, git31, git40, git18, git35, git11, git3 | 7 | 17 | 2,2,3,4,4,2 | 2.5 | 4 | 0.57 and 0.71 (interior) | 0.317 | 6/6 |
| C2 13:58:05Z-13:58:15Z | git39, git40, git14 | 3 | 10 | 8,2 | 5 | 8 | 0.00 (head) | 0.686 | 2/2 |
| C1 -> C2 inter-cluster gap | - | - | 2672 | - | - | 2672 | - | - | - |
| Brief 7-row set (C1's 6 + C2's 1) | - | 7 | 2689 | 2,2,3,8,2,2672 | 2.5 | 2672 | 1.00 (tail, the straggler) | - | 5/6 |

Two findings sit in that table. The brief's "one wave-12 batch" is **two** clusters: a 17 s train of 7 lands, then one straggler 2672 s (44 min 32 s) later - 157x the tight train's span. And C1's 7th member, `t_261214095807138085` (git35 `ready-queue-wave4`, fill7-cycle389, 13:13:27Z), is in no relayed list: the relayed set traded a real train member for its straggler.

### Inter-batch rhythm around wave-12 (tier M, measured 2026-12-14)

| Interval | From | To | Seconds | Minutes |
|---|---|---|---:|---:|
| Start-to-start, previous pass | 13:08:05Z (feed, 1 row) | 13:13:16Z (C1 start) | 311 | 5.18 |
| Idle end-to-start, previous | 13:08:05Z (previous train end) | 13:13:16Z (C1 start) | 311 | 5.18 |
| Start-to-start, next pass | 13:13:16Z (C1 start) | 13:28:26Z (4-row train) | 910 | 15.17 |
| Idle end-to-start, next | 13:13:33Z (C1 end) | 13:28:26Z (next train start) | 893 | 14.88 |
| Intra-train rhythm inside C1 | git36 -> git3 | - | median 2.5 s, mean 2.83 s, all 6 gaps in 2-4 s | - |

Rhythm across the whole 11:00Z-15:00Z window (tier M, 19 trains, 75 lands): start-start spacing median 597.5 s (mean 700.5 s, range 305-1925 s). The cadence is a train-start phenomenon, not a per-verdict one: the last four intervals 893, 899, 901, 902 s (14.9-15.0 min, spread 9 s) run back to back, and 5-minute half-passes (311 s, 320 s) and 10-minute passes (566 s, 602 s) sit between them. Wave-12's own preceding idle was 311 s (a 5-minute half-pass) and its following idle 893 s (a full 15-minute pass).

### Hub / relayed-clock distortion (tier B vs tier M, measured 2026-12-14)

| Row | Relayed instant (tier B) | Squash (tier M) | Offset (relayed - measured) |
|---|---|---|---:|
| t_2612141007455eb79f | 13:15:50Z | 13:13:16Z | +154 s |
| t_261214100738955276 | 13:16:00Z | 13:13:18Z | +162 s |
| t_2612141007509b6452 | 13:16:05Z | 13:13:20Z | +165 s |
| t_261214122044c4784a | 13:16:20Z | 13:13:23Z | +177 s |
| t_261214122039922eb7 | 13:16:25Z | 13:13:31Z | +174 s |
| t_261214091935d7df1d | 13:16:30Z | 13:13:33Z | +177 s |
| t_261214100748254e1e | 13:16:37Z | 13:58:05Z | -2488 s |

Relayed span 47 s; measured span of the same 7 rows 2689 s (ratio 0.02x). Relayed hub window 540 s wide vs measured C1 span 17 s (31.8x). Wave-12 lands INSIDE the relayed window, 436 s after its 13:06Z open and 87 s before its 13:15Z close - a post-window reading does not survive measurement.

### Does any in-clone key order verdicts inside C1? (tier M/D, measured 2026-12-14)

| Key (earlier-landed should carry...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc | C1 n=7 | 21 | 9 | 12 | -0.143 | 3/6 |
| Filed asc | brief in-train 6 | 15 | 8 | 7 | +0.067 | 2/5 |
| Proxy age asc | C1 n=7 | 21 | 12 | 9 | +0.143 | 3/6 |
| Proxy age asc | brief in-train 6 | 15 | 7 | 8 | -0.067 | 3/5 |
| Proxy age desc | brief in-train 6 | 15 | 8 | 7 | +0.067 | 2/5 |
| Seat asc | C1 n=7 | 21 | 4 | 17 | -0.619 | 2/6 |
| Seat asc | brief in-train 6 | 15 | 2 | 13 | -0.733 | 1/5 |

No key reaches |tau| above 0.15 on the full train; the strongest sign is seat, and it is negative (higher seat numbers land earlier in C1) - noise at n=7, and the same shape the wave-6 predecessor found unusable.

## Findings

1. **Wave-12 is an in-window 17 s train plus a 44 min 32 s straggler, not one 47 s batch.** C1 13:13:16Z-13:13:33Z, 7 lands, gaps 2,2,3,4,4,2 s (median 2.5 s, mean 2.83 s, max 4 s, CV 0.317, all 6 gaps <= 4 s). The brief's 7th row lands 2672 s later at 13:58:05Z in C2, whose own gaps are 8,2 s. The relayed "47 s, one train" label covers neither shape.
2. **The relayed batch clock is not this clone's squash clock, and cannot be.** Offsets +154..+177 s for six rows and -2488 s for the seventh; all seven commits have author time == committer time and are ancestors of `main` and `origin/main` in this clone, so their seconds are immutable here. The relayed instants are therefore a hub-side clock of unknown construction (tier B), never a git measurement - and the sibling wave-12 study presents them as the git clock.
3. **Three of seven relayed seat attributions are wrong, and one real train member is missing.** `t_2612141007455eb79f` is git36's (not git35's), `t_2612141007509b6452` is git40's (not git36's), `t_261214100748254e1e` is git39's (not git40's); the train member at 13:13:27Z is git35's `t_261214095807138085`, absent from the relayed set. Per-row cohort identity has to come from the commit subject, not from a relayed table.
4. **Wave-12 is NOT a post-window sweep.** C1 sits inside the relayed hub window 13:06Z-13:15Z (enters 436 s after open, exits 87 s before close). The rank-1 rule of `studies/git35-verdict-wave12-ordering-1214.md` ("wave-12 landed 88-147 s AFTER the hub window closed") rests on the relayed clock and does not hold against the squash clock.
5. **The ~15-minute rhythm governs train STARTS; inside a train the metronome is 2-4 s.** Measured over 19 trains: spacing median 597.5 s with a clean 893/899/901/902 s run and 311/320 s half-passes; wave-12's own preceding idle 311 s, following idle 893 s. The predecessor's "read every pass as a burst on a ~15 min rhythm" splits into two measured statements: starts are ~15 min apart, verdicts inside a train are seconds apart.
6. **Long gaps sit INSIDE the tight train, not at its head.** C1's widest gaps (4 s) are at relative positions 0.57 and 0.71; the wave-6b predecessor found max-gap positions 0.00, 0.50 and 1.00 across three bursts and concluded no slot is a reliable straggler slot. Measured here, the tightest train puts both widest gaps interior - the head is tight (2 s) and the tail is tight (2 s), so a straggler in a 17 s train is a middle member, not a first or last one.
7. **Nothing in-clone orders verdicts inside a 17 s train.** Filed |tau| <= 0.143, proxy age |tau| <= 0.143, seat tau -0.619/-0.733, adjacent monotonicity <= 3/6. With inter-verdict gaps of 2-4 s against a hub note clock that lags the squash by 154-177 s in this very cohort, per-row hub ORDER inside C1 is unassignable - the same conclusion this seat's batch14 study reached for a 30 s train, now on a 17 s train.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read wave-12 as one tight in-window 17 s train plus one 2672 s straggler; never as a single 47 s batch; and cluster verdicts by the measured squash clock, not the relayed batch label.** | C1 span 17 s, gaps 2,2,3,4,4,2 s, median 2.5 s, CV 0.317; straggler 2672 s = 157x C1's span; relayed span 47 s = 2.76x the measured tight span and 0.02x the measured 7-row span. |
| 2 | **When a relayed batch label disagrees with the clone's squash clock, measure the squash clock, then treat the label as a tier-B hub-side clock with an unknown offset; do not quote it as git.** | Offsets +154, +162, +165, +177, +174, +177, -2488 s (7/7 rows disagree); author == committer on 7/7; 7/7 ancestors of `main` and `origin/main`. |
| 3 | **Inside any train whose inter-verdict gaps are below ~10 s, report git committer order only, and never claim per-row hub order.** | C1 max gap 4 s over 6 gaps (6/6 <= 4 s) vs hub-to-squash offset 154-177 s in the same cohort: the hub clock cannot resolve a 2 s gap; ordering keys |tau| <= 0.143, adjacent <= 3/6. |
| 4 | **Bound batch timing from train-level rhythm (start-start and idle), never from per-verdict gaps alone: expect a 5/15-minute cadence and a seconds-long metronome inside the train.** | Measured 19-train spacing median 597.5 s, run of 893/899/901/902 s, half-passes 311/320 s; wave-12 preceding idle 311 s, following idle 893 s; intra-train median 2.5 s. |
| 5 | **For relayed cohort tables, re-derive row -> seat from the squash subject and re-derive membership by >= 60 s clustering; a relayed set can be wrong on 3 of 7 seats and can miss a real cluster member.** | 3/7 relayed seats wrong; C1 member `t_261214095807138085` (13:13:27Z) missing from the relayed set; relayed set's 7th row is a C2 straggler (13:58:05Z). |
| 6 (REJECTED) | **"Wave-12 is a post-window sweep, 88-147 s after the hub window closed."** Against: C1 13:13:16Z-13:13:33Z lies inside the relayed window 13:06Z-13:15Z, 436 s after open and 87 s before close. | Window 540 s wide vs C1 span 17 s (31.8x); the "88-147 s after close" figure follows from the relayed clock, which the squash clock moves by +154..+177 s for six of the seven rows. |

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC for 7/7.** No board export in this clone; `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`. Every "verdict instant" in this file is a squash commit time, labelled as such, and is an upper-bounded proxy (the LANDED note the squash implements).
- **The hub window 13:06Z-13:15Z and the batch label 13:15:50Z-13:16:37Z are tier B, relayed through the brief and the sibling study.** They cannot be verified in-clone, and this row measured that they do not match the squash clock, so they are used only as distortion anchors.
- **Hub order inside C1 is unassigned**, not merely unknown: intra-train gaps 2-4 s against a measured hub-to-squash offset of 154-177 s.
- **n=7 in one train, n=3 in the second cluster, one clone, one day (2026-12-14).** The 21 pairs and the 157x straggler ratio are descriptive, not statistical; one more 17 s train could move every median. The 19-train rhythm vector comes from the same single day.
- **Builder-branch tip clocks are NIC for the cohort.** The only object naming each row id in this clone is its own squash, reached from `main` and `origin/main`; the builder tips are merged away.
- **Clustering threshold is a choice, and it is stated.** >= 60 s starts a new train; the wave-6b predecessor used > 120 s. In this window the choice is immaterial - 0 of the 19 inter-land gaps fall in [60,120) s, so the train set is not a threshold artefact - but a 300 s bound would collapse the 305/311/318/320/322 s half-passes and shorten the spacing vector.
- **Unscanned:** rows not on the first-parent line (merged builder branches), the hub board's own event log, any time outside 2026-12-06T17:28:18Z-2026-12-14T17:08:42Z at this HEAD, and every other seat's unlanded work. Proxy ages are tier D and inherit any row-id decode error; they are never READY ages.
- **No engine, bot, queue or leader rule is asserted here.** This study measures timing only; it changes no code and no config.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle403, allocation git31 verdict-cluster-timing-wave12): 7 rows listed as landed 2026-12-14T13:15:50Z-13:16:37Z; probe 2026-12-14T13:17Z | 2026-12-14 | tool (row brief) | Cohort definition, relayed clock |
| S2 | `git log --first-parent --date=format-local:%Y-%m-%dT%H:%M:%SZ` at HEAD `bc4c772801e4` (committer 2026-12-14T17:08:42Z), 2,378 commits, measured 2026-12-14 in this worktree | 2026-12-14 | tool (git measurement) | Every tier-M second, train boundaries, reachability |
| S3 | `studies/git35-verdict-wave12-ordering-1214.md` (2026-12-14; wave-12 ordering, relayed git clock 13:15:50Z-13:16:37Z, 47 s span, "post-window sweep" rank-1 rule) | 2026-12-14 | method | The claim this row re-measures |
| S4 | `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; wave-6 train 3 bursts spans 75/35/9 s, gaps median 7.0 s, max 52 s head, start-start 890/887 s, idle 815/852 s, duty 6.66%) | 2026-12-14 | method | Cluster table shape, rhythm method, max-gap-position comparator |
| S5 | `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; morning window n=53, 8 clusters, start-start median 876 s, idle 818 s, duty 9.9%, hub lags 195-607 s) | 2026-12-14 | method | ~15-min rhythm rule and hub-lag comparator |
| S6 | `tests/test_git31_batch14_verdict_order_1214.py` (2026-12-14; batch14 train n=14, 2 s metronome, hub/commit span ratio 1.00x, pairing width 60 s > span 30 s, hub order: unassigned) | 2026-12-14 | method | Prior same-seat pacing result and hub-order-unassigned method |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), read 2026-12-14 | 2026-12-14 | tool | Why per-row hub seconds are NIC |
| S8 | `superleader/ready_note.py:96-99,107-112` (READY/FIX/LANDED/SEEN note parsing), read 2026-12-14 | 2026-12-14 | tool | Verdict vocabulary used for the question |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave12-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave12-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave12-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured 2026-12-14 before this write: `5709 passed, 4 skipped, 407 xfailed in 70.80s`.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave12-1214.md`; the harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave12-1214.md (new, this file only)