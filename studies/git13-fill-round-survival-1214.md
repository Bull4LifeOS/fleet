# SL-GOAL study: git13 fill-round survival - which fill rounds' rows landed vs routed (cycle372 fillA)

Slug: `git13-fill-round-survival-1214`. Seat: git13. Row: t_261214065626b39059. Cycle: 372 fillA.

Study date: 2026-12-14.

FILES: studies/git13-fill-round-survival-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "which fill rounds' rows landed vs routed in the 2026-12-14 wave era (survival table by fill round), and when may a leader call a fill round dead instead of waiting?" Deliverable is one new file `studies/git13-fill-round-survival-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Claim-to-LANDED pass structure and fill-round-as-predictor are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); pre-fill vs refill outcomes and the cycle372 freeze probe by `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14); the only earlier non-circular fill-cohort denominator by `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12); routed-row outcomes by `studies/git19-wave286-routing-tail-1214.md` (2026-12-14) and `studies/git15-routed-row-total-time-1214.md` (2026-12-14). Gap owned here: none tabulates landed-vs-routed survival per fill round on one clock with a censoring-safe freeze rule.
- DATA: measured 2026-12-14 in this checkout at freeze HEAD `013856c` (committer 2026-12-14T07:59:30Z) from `git log` (HEAD history only) commit subjects and `%cI` committer times, filed time parsed from the first 12 digits of the row-id suffix `t_YYMMDDHHMMSS` (`studies/git13-claim-latency-scoreband-1214.md`, 2026-12-14). Hub claim/SEEN/READY/LANDED event times are not in the clone (`burst/supervisor.py:102-106` drops note `at`); the cycle372 0/42 freeze reading and the 50-row 04:13Z claim wave are brief/hub-stated facts labelled as such, never clone-measured. Commit time is a push-batch time, not hub LANDED time (see Limits).
- PLAN: (1) read prior work named below; (2) group HEAD-history 2026-12-14 landed row-commits by fill-round label in the subject; (3) compute per-round n, median filed->commit, and pass-1/pass-2 split inside the 04:41:41Z-05:22Z burst; (4) attach the hub-stated cycle372 freeze rows and the 2026-12-12 fill19/fill27 denominator, labelled; (5) routed leg from hub-counted prior studies only (NIC in-clone); (6) ranked freeze rule with deciding numbers; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; survival table with per-round n + medians/rates + routed leg; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file (pre-existing harness `opencode.json` edit restored before commit, never committed); full suite green.

## Question

In the 2026-12-14 wave era, which fill rounds' rows actually landed (and which were routed away) — fill19* (filed 2026-12-13), the 2026-12-14-labelled fill1/fill3/fill4 rounds, fill2-cycle373, and this wave's own cycle372 fillA/fillB — and at what freeze age may a leader read a round's survival as final instead of censored?

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) — 04:13Z wave lands in two passes (25/25 seat-first, `--all` reconstruction); fill19* 22/33 pass 2 vs 2026-12-14-labelled fill1/fill3/fill4 1/12 pass 2. Reused for pass definitions; this file adds the per-round survival table on HEAD history and the cycle372 freeze rows git4 deliberately did not analyse (its Limits).
2. `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) — cycle372 fillA+fillB 0/42 landed at the 2026-12-14T07:03:10Z hub probe (its E4); batch-distortion of filed->commit legs. Reused for the freeze row and censoring discipline.
3. `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12) — filed 46 / board-flipped 8 / git-landed 24 at 2026-12-12T01:27:04Z. The nearest non-circular fill-round denominator.
4. `studies/git19-wave286-routing-tail-1214.md` (2026-12-14) — wave286 routed n=6 landed 4/6 (66.7%) vs git-assigned n=71 landed 0/71 in window (via `studies/git8-prefill-row-outcomes-1214.md:24`). Reused for the routed leg.
5. `studies/git15-routed-row-total-time-1214.md` (2026-12-14) — routed route-to-downstream median 450 s (n=3). Reused for routed latency scale.
6. `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) — row-id filed-time parsing, hub times HTTP-only. Reused for method and labels.

## Method

Row sets (all dates UTC, 2026-12-14 unless stated):

- **HEAD-history landed cohort (primary):** every `git log 013856c` commit with a row id in the subject and committer date 2026-12-14. n=56. Membership requires a merged commit in this clone, so landed share in-clone is n/n by construction — reported with that caveat, never as a hub landing rate (same discipline as `studies/git8-prefill-row-outcomes-1214.md`, 2026-12-14). Bands are the fill-round labels in commit subjects: `fill19*` (2026-12-13 studies, suffix letters g-o/r), `fill1-cycle354/363/370`, `fill3-cycle364`, `fill4-cycle355`, `fill2-cycle373`, `fillA/fillB-cycle372`, and unlabelled engine/plan rows.
- **Burst band:** the 38 HEAD-history commits with committer time 2026-12-14T04:41:41Z-05:22:00Z (the 04:13Z wave's landing burst plus the 05:21:21Z unlabelled row). Pass 1 = commit before 2026-12-14T04:45Z; pass 2 = from 2026-12-14T04:56:47Z (pass edges from `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14).
- **Hub-stated freeze rows (labelled, not clone-measured):** cycle372 fillA (21 seats: git2, git10-29) + fillB (21 seats: git30-50) = 42 rows filed ~2026-12-14T06:56Z (this row t_261214065626b39059 filed 2026-12-14T06:56:26Z), read 0/42 landed at the 2026-12-14T07:03:10Z probe (`studies/git8-prefill-row-outcomes-1214.md` E4, brief-stated). The brief of this row (2026-12-14) also states 70 git landings since the 2026-12-14T04:02:36Z BASE, verified by reader+checker at filing.
- **Prior denominator (labelled):** fill19+fill27 cohorts filed 2026-12-12, git-landed 24/46 at 2026-12-12T01:27:04Z (`studies/fill19-fill27-landed-rate-1212.md`, 2026-12-12).

Time fields: `filed_at` from the row-id suffix (first 12 digits, YYMMDDHHMMSS UTC; short ids with exactly 12 leading digits, e.g. git20 t_261214065638a45cee filed 2026-12-14T06:56:38Z, decode the same way). `commit_at` is git committer time UTC — a push-batch time, not hub LANDED time (the two anchored rows in `studies/git4-claim-to-landed-wave-1214.md` put LANDED ~115-121 s after commit, n=2, 2026-12-14). The clone leg is `filed_at -> commit_at`.

Routed leg: no 2026-12-14 HEAD-history commit subject carries a route-event marker (0 identifiable of 56; the only `rout` hits are study topics such as `route-window-age` and the rule title "before it is routed"). Routed survival is therefore NIC from git and is taken only from the hub-counted prior studies above.

Censoring: a round read at a freeze only minutes after filing is left-censored — its landed share is a lower bound, per `studies/filing-claim-latency-1210.md` (2026-12-11, via git8). Survival below is always quoted with its freeze age.

## Results table

Measured 2026-12-14 at HEAD `013856c` (freeze commit 2026-12-14T07:59:30Z) unless labelled hub-stated/prior.

| Fill round (filed) | Landed commits in HEAD history (n) | Burst n | Pass 1 (<04:45Z) | Pass 2 | Median filed->commit | Survival reading |
|---|---:|---:|---:|---:|---:|---|
| fill19* (2026-12-13) | 26 | 26 | 7/26 (26.9%) | 19/26 (73.1%) | 60960 s (16.9 h) | All 26 landed by construction; only 27% made pass 1 |
| fill1-cycle354 (2026-12-14 00:10Z) | 1 | 1 | 1/1 | 0/1 | 16280 s (batch wait) | Landed pass 1 |
| fill1-cycle363 (2026-12-14 02:35Z) | 1 | 1 | 0/1 | 1/1 | 8752 s | Landed pass 2 |
| fill1-cycle370 (2026-12-14 03:44Z) | 1 | 1 | 1/1 | 0/1 | 3506 s | Landed pass 1 |
| fill3-cycle364 (2026-12-14 02:42Z) | 3 | 3 | 2/3 (66.7%) | 1/3 | 7311 s | Landed; majority pass 1 |
| fill4-cycle355 (2026-12-14 00:53Z) | 2 | 2 | 2/2 (100%) | 0/2 | 13770 s | Landed pass 1 |
| fill1+fill3+fill4 combined (2026-12-14-labelled) | 8 | 8 | 6/8 (75.0%) | 2/8 (25.0%) | 7311-16280 s per cycle | 75% pass-1 survival vs fill19* 26.9% |
| Unlabelled engine/plan (2026-12-14) | 17 | 4 | 2/4 burst | 2/4 burst | 2977 s (all-day median) | Landed; freshest filed, shortest legs |
| fill2-cycle373 (2026-12-14 06:37-07:03Z) | 2 | 0 | — | — | 1566 s (legs 1505/1628 s) | Landed 2026-12-14T06:57:55Z/07:30:45Z, no batch wait |
| fillA-cycle372 (git2, git10-29; filed ~06:56Z) | 1 (git20, leg 3772 s) | 0 | — | — | NIC (n=1 merged) | 0/21 at +~7 min freeze (hub-stated); 1/21 merged by +63 min |
| fillB-cycle372 (git30-50; filed ~06:57Z) | 2 (git50 leg 2802 s; git36 leg 3676 s) | 0 | — | — | 3239 s (n=2) | 0/21 at +~7 min freeze (hub-stated); 2/21 merged by +63 min |
| Routed away (all rounds) | NIC in-clone | NIC | NIC | NIC | 450 s route-to-downstream (n=3, prior) | Wave286: routed landed 4/6 (66.7%) in-window vs git-assigned 0/71 (prior, hub-counted) |
| Prior denominator: fill19+fill27 (filed 2026-12-12) | 24 git-landed of 46 filed at 2026-12-12T01:27:04Z | — | — | — | — | Non-circular survival 52.2% at ~+40 min (prior study) |

Burst totals check: 26 + 8 + 4 unlabelled = 38 burst commits; pass 1 = 7 + 6 + 2 = 15, pass 2 = 23. Deciding numbers:

- **Fresh-labelled rounds survive to pass 1 at 75%, fill19* at 26.9%.** 2026-12-14-labelled fill1/fill3/fill4 rows made pass 1 in 6/8 cases (legs 3506-16280 s, all batch-wait); fill19* rows filed 2026-12-13 made pass 1 in only 7/26. Same direction as git4's `--all` seat-first reconstruction (fill19* 11/33 pass 1; labelled rounds 11/12 pass 1, 2026-12-14) — two cohort definitions, one ordering.
- **The cycle372 "0/42" is a +7-minute censoring artefact.** Filed ~2026-12-14T06:56Z, read at 2026-12-14T07:03:10Z (freeze age ~404-430 s): 0/42 landed. At this study's freeze (2026-12-14T07:59:30Z, age ~63 min) merged HEAD history already holds 3/42 (7.1%): git20 fillA (filed 06:56:38Z, commit 07:59:30Z), git50 fillB (filed 06:57:41Z, commit 07:44:23Z), git36 fillB (filed 06:57:17Z, commit 07:58:33Z). Sibling branch commits from 2026-12-14T08:04:52Z onward exist in this clone's `--all` refs but are unscanned here (Limits) — merged-history survival is lander-lagged, a floor.
- **Filed->commit medians rank rounds by batch age, not by round quality.** fill19* median 60960 s vs fill2-cycle373 1566 s is a 39x gap produced entirely by filing time relative to the 04:41:41Z batch and the 05:57Z+ trickle (cf. git8 F2: up to 16280 s of wait-to-batch for git13 t_2612140010458214fa, 2026-12-14). Within the burst, pass membership — not round — sets latency (git4 F3).
- **Routed rows are not dead rows.** The only hub-counted routed evidence in this era (wave286, 2026-12-14) has routed rows landing 4/6 (66.7%) inside the window while git-assigned rows landed 0/71 in the same window; routed route-to-downstream median is 450 s (n=3). No fill round in git can be marked "routed = lost" from clone data (0 route markers of 56 subjects).

## Findings

F1. **Survival to the first landing pass separates rounds by filing age.** HEAD-history burst: 2026-12-14-labelled fill1/fill3/fill4 pass-1 survival 6/8 (75.0%) vs fill19* 7/26 (26.9%). A leader expecting wave rows in pass 1 should expect the previous day's fill19* rows last — but expect them in pass 2 (19/26), not gone.

F2. **Every measured round did land in-clone; the only zero is a censored freeze.** fill19* 26/26, fill1/3/4 8/8, unlabelled 17/17, fill2 2/2 landed commits in HEAD history on 2026-12-14 (circular denominators, Method) — and cycle372 fillA/fillB, 0/42 at +7 min, already 3/42 merged by +63 min with sibling branch commits following from 08:04:52Z. No round shows in-clone death; every "dead round" reading in this era is a freeze-age artefact.

F3. **The one non-circular survival rate says ~half a round lands by the first pass close.** fill19+fill27 (filed 2026-12-12): 24/46 git-landed (52.2%) at 2026-12-12T01:27:04Z, ~40 min after filing, board-flipped 8 (`studies/fill19-fill27-landed-rate-1212.md`, 2026-12-12). Read against cycle372's 3/42 merged at +63 min, the gap is lander/merge lag and branch-vs-merged counting, not seat failure — the fix is counting from branch commits plus hub LANDED notes, not re-filing.

F4. **Routed survival cannot be read from git at all.** 0 of 56 Dec-14 HEAD-history subjects carry a route marker; the routed leg exists only in hub counts (wave286 routed 4/6 landed, 2026-12-14). Any per-round routed share quoted from this clone would be invented.

F5. **Round ranking by filed->commit median is meaningless across batch boundaries.** Medians span 1566 s (fill2-cycle373, filed after the batch) to 60960 s (fill19*, filed 2026-12-13 before it) — a 39x range explained by filed time alone (git8 same-window bands differ by 74 s, 2026-12-14). Survival must be read at matched freeze ages.

## Ranked recipe: reading a fill round's survival (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a fill round's survival only at a freeze >=60 min after its filings (or >=2 landing passes), counted from all-branch commits plus hub LANDED notes — never from merged history at a filing-hour freeze. Before that age, report the round as censored (lower bound), not dead.** | Cycle372: 0/42 at +~7 min (2026-12-14T07:03:10Z probe) vs 3/42 merged at +63 min (2026-12-14T07:59:30Z freeze, HEAD `013856c`) and a non-circular 52.2% (24/46) at +40 min for fill19/fill27 on 2026-12-12. The +7 min reading would have condemned 42 rows that were already landing. |
| 2 | **Order the pass watch-list by round freshness: expect 2026-12-14-labelled rounds in pass 1 (6/8 = 75%), previous-day fill19* in pass 2 (19/26 = 73%); do not re-route a pass-2-expected row before pass 2 closes.** | Pass-1 survival 75.0% vs 26.9% (HEAD burst, n=38, 2026-12-14); corroborated by git4's seat-first split (2026-12-14). Within-pass latencies overlap, so this orders attention only. |
| 3 | **Count the routed leg from hub notes only, and treat routed rows as alive until the hub lands or closes them.** | 0/56 git subjects carry route markers (NIC in-clone); hub-counted wave286 routed landed 4/6 (66.7%) in-window vs git-assigned 0/71 (2026-12-14); routed downstream median 450 s (n=3). |
| 4 (REJECTED) | **Declare a fill round dead — and re-file duplicates for its seats — from a filing-hour freeze.** | Refuted by rule 1's numbers: 0/42 at +7 min became 3/42 merged by +63 min on 2026-12-14 en route to full landing; duplicates would double-file live work (git8 rule 1, 2026-12-14). |
| 5 (REJECTED) | **Rank fill rounds by median filed->commit time.** | 60960 s (fill19*) vs 1566 s (fill2-cycle373) is a 39x filed-time/batch artefact; same-window cohort medians differ by 74 s (2026-12-14, git8 W band). |

Winner: rule 1. It is the only reading under which every round in this era is consistent — fresh rounds censored at +7 min (0/42), half-landed at +40 min (24/46, 2026-12-12), pass-split by freshness at the burst (75% vs 27% pass 1, 2026-12-14) — and it needs no new data, only freeze discipline plus all-branch counting. Rule 2 sequences the watch list under it; rule 3 keeps the routed leg honest; rules 4-5 are rejected on this era's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next fill round, the survival table is re-read at freeze ages +10 min and +60 min from all-branch commits; the +60 min landed share must be >= the +10 min share for every round (monotone survival), and any round called dead at +10 min that lands by +60 min counts as a false death against the rejected rule 4.

## Limits / unscanned scope (stated honestly)

- **Landed-commit cohorts are circular for landing rates.** Per-round landed shares in HEAD history are 100% by construction (membership requires a merged commit). They support pass-ordering and leg claims, not hub survival rates. The only hub-denominator readings are labelled: cycle372 0/42 at 2026-12-14T07:03:10Z (brief-stated via git8) and fill19/fill27 24/46 at 2026-12-12T01:27:04Z (prior study).
- **Merged HEAD history lags the lander; sibling branches unscanned.** Cycle372 survival at the freeze (3/42) counts only commits merged into HEAD `013856c`. Branch-tip commits on sibling burst branches (visible in `--all` from 2026-12-14T08:04:52Z) are outside this count — 3/42 is a floor, and the true all-branch survival at 07:59:30Z is higher but unmeasured here.
- **Commit time is not LANDED time.** Legs are filed->commit; the ~115-121 s commit->LANDED-note lag is anchored on n=2 rows (2026-12-14, via git4). Burst legs for 2026-12-13-filed rows (fill19* median 60960 s) measure wait-to-batch, not seat work.
- **Hub claim/SEEN/READY times and routed destinations are unscanned** — not in this clone (`burst/supervisor.py:102-106` drops `at`; 0/56 subjects carry route markers). Per-round routed shares are NIC, not 0%.
- **Small n per round.** fill1 cycles n=1 each, fill4 n=2, fill2 n=2, cycle372 merged legs n=1-2 per sub-round. The 75% vs 26.9% pass-1 split rests on n=8 vs n=26; git4's `--all` reconstruction (n=12 vs n=33, 2026-12-14) corroborates direction, not the exact rates.
- **Single day, single wave.** All burst numbers are 2026-12-14; the +60 min freeze rule is calibrated on two freezes (2026-12-12 +40 min, 2026-12-14 +63 min) and must be re-read per wave.
- FILED decode assumes the row-id suffix starts with YYMMDDHHMMSS UTC (verified on t_2612140010458214fa = 2026-12-14T00:10:45Z, 2026-12-14); a malformed suffix would misfile a row's band.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065626b39059 (cycle372 fillA allocation git13; 70 git landings since 2026-12-14T04:02:36Z BASE; zero-open probe 2026-12-14T06:55:57Z) — 2026-12-14 — row t_261214065626b39059 brief (hub, quoted in Method)
- tool: `git log 013856c` HEAD-history row commits, 56 filed 2026-12-14 (filed from row-id suffix, committer dates UTC; freeze commit 2026-12-14T07:59:30Z) — 2026-12-14 — this worktree, re-run 2026-12-14
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) — 2026-12-10 — `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14)
- tool: hub probe 2026-12-14T07:03:10Z (48 git todo / 0 claimed / 0 blocked; cycle372 fillA+fillB 0/42 landed) — 2026-12-14 — brief of row t_2612140703396b8afb via `studies/git8-prefill-row-outcomes-1214.md:38` E4 (hub-stated)
- method: claim-to-landed wave study (pass edges 04:45Z/04:56:47Z, fill-round predictor bands, commit->LANDED ~2 min anchor) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: pre-fill vs refill outcomes (cycle372 freeze, batch distortion, same-window 74 s band) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md` (this repo), row t_2612140703396b8afb
- method: fill19/fill27 landed rate (filed 46, git-landed 24 at 2026-12-12T01:27:04Z) — 2026-12-12 — `studies/fill19-fill27-landed-rate-1212.md` (this repo), row t_261212012817bcac62
- method: wave286 routing tail (routed 4/6 landed vs git-assigned 0/71 in window) — 2026-12-14 — `studies/git19-wave286-routing-tail-1214.md` (this repo), via `studies/git8-prefill-row-outcomes-1214.md:24`
- method: routed-row total time (route-to-downstream median 450 s, n=3) — 2026-12-14 — `studies/git15-routed-row-total-time-1214.md` (this repo), via `studies/git8-prefill-row-outcomes-1214.md:25`
- method: claim-latency score band (row-id filed-time parsing, hub-only labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa

In-threshold tally: 10 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git13-fill-round-survival-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-fill-round-survival-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-fill-round-survival-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git13-fill-round-survival-1214.md` added (the pre-existing harness `opencode.json` edit is excluded, never committed).

## FILES

studies/git13-fill-round-survival-1214.md (new, this file only)
