# SL-GOAL study: git6 claimed-to-land cycle time wave-50 — independent re-measure confirms git22's 10 ages to the second (median filed->commit 91.42 min), git6's own row is the carried maximum at 142.55 min (last commit, second consecutive multi-row pass where git6's row is both oldest and last; own-row ages 275.68 -> 242.20 -> 142.55 min across waves 25/41/50), and the refill leg git22 left NIC at 9/10 is now measurable at 9/10 (lags 1075-1088 s, median 1081 s, filed in a 13-second burst) (fill10 cycle469)

Slug: `git6-claimed-to-land-cycle-time-wave50-1214` · Seat: git6 · Row: `t_261215010211fb2730` (SL-GOAL fill10 cycle469; filed 2026-12-15T01:02:11Z by row-id decode, tier D)
Study date: 2026-12-15.

FILES: studies/git6-claimed-to-land-cycle-time-wave50-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session). It is not row work, is never staged or committed by this row, and is restored before the final status read (same handling as `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:8`, 2026-12-15).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git6-claimed-to-land-cycle-time-wave41-1214.md:11`, 2026-12-14). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created because the brief allows only this one new study file.

- **ASKS**: one dated-source study answering the fill10-cycle469 git6 allocation: claimed->land cycle time on the wave-50 cohort — the seats emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30; limit100-verified), read at probe claimed34/todo8/blocked15 with zero-open exactly those 10 seats. **Gap-only against the landed sibling:** git22's wave-50b second-cohort read of the same 10-row event landed during this row's flight (`studies/git22-claimed-to-land-cycle-time-wave50b-1214.md`, commit `612dd89` 2026-12-15T01:28:46Z in this clone's HEAD ancestry), owning the cohort distribution, widest empty interval, cross-wave same-minute tests and carried-constant test. This file therefore adds only what that file left open: (a) git6's independent re-measure, tested against git22's explicit falsifier that "the in-flight git6 wave-50 read, when it lands, reproduces this file's per-row filed->commit ages on the same 10 rows" (`studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:209`, 2026-12-15); (b) this seat's own-row series across its three claimed-to-land waves (25/41/50); (c) the refill filing leg, NIC at 9/10 in git22's scan (HEAD `a2009ec` 2026-12-15T01:00:15Z, `:173`), now decodable from the landed cycle469 commit subjects in HEAD. The other eight fill10 facets (git4 FIX->READY->LANDED, git21 blocked-seat recovery, git23 verdict ordering, git24 READY->LAND speed, git25 seat pace, git26 squash share, git29 FIX->READY->LANDED second cohort, git30 FIX->LANDED recovery) are cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit. This seat's house form (`studies/git6-claimed-to-land-cycle-time-wave41-1214.md`, 2026-12-14) owns the three-clock split, the scored G/M/D/C/N recipe table and the carried-constant test; the closest wave template is `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (2026-12-15), whose per-row table this file independently recomputes rather than re-derives as new. Claim-at-NIC and the `-05:00` offset trap are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14) and `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15). Gaps owned here: the wave-50 confirmation (10/10 ages, max diff 0 s), the git6 own-row series (275.68 -> 242.20 -> 142.55 min; oldest+last in both multi-row passes, n=2 seat observations), and the 9/10 refill leg (median 1081 s).
- **DATA**: measured 2026-12-15 in this checkout, stdlib `datetime` only, no network. HEAD is `0497e03` (committer 2026-12-15T01:43:42Z). The 10 wave-50 carrier commits are the contiguous first-parent cluster 2026-12-15T00:43:57-00:44:16Z (19 s span), one per brief seat, each subject carrying its row id (`498fe41` git30, `f4094fa` git23, `b71d36c` git22, `020435b` git29, `c7547be` git21, `aca45f2` git24, `9877b5d` git26, `cc80da8` git25, `cda363d` git4, `34dee8a` git6), previous first-parent commit `9f8ddf0` at 2026-12-15T00:29:08Z (889 s before), next train opens `f6dfc33` 2026-12-15T00:58:43Z (867 s after close). Filing times are tier-D row-id decodes; landed times are tier-C committer times converted from -05:00 to UTC. The brief carries no hub LANDED window for wave-50, so no commit->hub bracket is quoted. Seat-series inputs are this seat's dated files: wave-25 (`studies/git6-claimed-to-land-cycle-time-wave25-1214.md`, 2026-12-14: n=1, 275.68 min, commit `f1e3b3c` 2026-12-14T16:58:34Z) and wave-41 (`studies/git6-claimed-to-land-cycle-time-wave41-1214.md`, 2026-12-14: n=3, git6 row 242.20 min, cohort median 152.10 min). Refill row ids are now decodable from the 8 landed cycle469 subjects in HEAD ancestry (2026-12-15T01:28:40-01:28:53Z) plus this row's own id from the brief; git4's refill row has no cycle469 commit in `git log --all` at scan and stays NIC. Claim instants are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing), so filed->commit is the measured upper bound on claim->commit, labelled as such.
- **PLAN**: (1) stand-down, confirm slug free; (2) re-measure the wave-50 cluster from first-parent git and diff against git22's per-row ages; (3) decompose git6's own row (filing earliness vs commit order); (4) build the own-seat series waves 25/41/50 from this seat's dated files; (5) decode the 9/10 refill filings now in HEAD and compute lags from the cohort close; (6) re-test carried constants on the own-seat series only; (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker runs the brief CHECK + freshness + full suite; (10) commit only this file by explicit path.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git6-claimed-to-land-cycle-time-wave50-1214.md` did not exist before this round (measured 2026-12-15: no `git6-*-wave50-*` file in `studies/`), so no same-file landing stands this row down. The landed sibling read of the same event is git22's wave-50b file (above), cited gap-only; its falsifier (e) is this file's confirmation test, not a stand-down.

## Question

The brief records that 10 seats were emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30; limit100-verified), triggering this fill10 cycle469 refill; at probe the board read claimed34/todo8/blocked15 and every cohort seat read zero-open. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit. Git22's wave-50b read owns the cohort distribution (n=10, median 91.42 min, spread 105.85 min; `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:1,111`, 2026-12-15). **What does git6's first-cohort read add: does it reproduce git22's 10 ages exactly, what does this seat's own row show across waves 25/41/50, and what is the refill leg now that the cycle469 subjects have landed — and which rule should a lead still apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from the wrong clock (filing hour, a carried constant, seat identity) mis-states the wait and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15) — the landed sibling owning this event's cohort read: per-row table `:92-103`, distribution `:111` (median 91.42 min, 36.70-142.55), widest empty interval 40.10 min at the fresh edge `:135,185`, cross-wave same-minute tests +15.12/+15.18 min `:147-150,187`, carried constants 60/75 fire 9/10 and 170/201 fire 0/10 `:156-161,191`, age-blind rho +0.067 `:165,189`, refill leg 1078 s for git22's row with the other nine NIC `:171-175`, and falsifier (e) at `:209` that this file tests. Cited throughout, never duplicated as new.
2. `studies/git6-claimed-to-land-cycle-time-wave41-1214.md` (git6, 2026-12-14) — this seat's house form and series predecessor: n=3, ages 110.5/152.1/242.2 min, git6's row oldest (242.2) and last commit (`2f05501` 2026-12-14T22:13:48Z), carried constants misfire 3/3/1/1. Note the identity chain: this wave-41 allocation row is `t_261214222143426246`, which is also git6's wave-50 cohort row — the row this seat filed at 2026-12-14T22:21:43Z to study wave-41 landed as the wave-50 pass's carried maximum (`34dee8a`, subject "git6 claimed-to-land-cycle-time-wave41 [fill3-cycle455]", verified this run).
3. `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (git6, 2026-12-14) — series start: n=1, git6's row `t_261214122253aaa8c1` aged 275.68 min filed->commit (`f1e3b3c` 2026-12-14T16:58:34Z), all four carried constants firing early on the single row.
4. `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` (git6, 2026-12-14) — this seat's absence-form file (wave-26 data absent at scan); not part of the measured series.
5. `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (git12, 2026-12-15) — predecessor cohort: n=13, median 61.55 min; quoted by git22 and cited here only through git22.
6. `studies/git25-seat-wave50-pace-1214.md` (git25, 2026-12-15) — seat pace on the same train: git6 = carried 142.55 min / pickup 10 (`:1,88,132` per reader scan); cited as context, its pace model not duplicated.
7. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
8. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) — claim instant NIC; `notes_of` drops event `at`; the keep-the-claim-clock debt in rule 4 below.
9. `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15) — `NAP_S=60`; claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
10. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` excludes `.superleader/` (verified this run) |
| E2 | Wave-50 refill trigger: 10 seats emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30, limit100-verified); at-probe claimed34/todo8/blocked15; zero-open exactly those 10 seats; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; scoped landed >= 1914 (no delta given); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals | brief of row `t_261215010211fb2730` (fill10 cycle469, 2026-12-15), tier B |
| E3 | The 10 wave-50 carrier commits: first-parent cluster 2026-12-15T00:43:57Z (`498fe41`, git30) … 00:44:16Z (`34dee8a`, git6) — 19 s span, one per brief seat, seats in commit order git30,23,22,29,21,24,26,25,4,6; previous first-parent commit `9f8ddf0` at 00:29:08Z (889 s); next train `f6dfc33` at 00:58:43Z (867 s after close); each subject carries its row id | `git log --first-parent HEAD`, measured 2026-12-15 in-clone, tier C/M; matches git22 E3 (`studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:50`, 2026-12-15) |
| E4 | Git6's cohort row is `t_261214222143426246` (filed 2026-12-14T22:21:43Z, tier D), carried by `34dee8a` 2026-12-15T00:44:16Z with subject "SL-GOAL study git6 claimed-to-land-cycle-time-wave41 [fill3-cycle455] (burst agent git6, row t_261214222143426246)" — the wave-41 allocation row landing in the wave-50 pass | `git log --first-parent HEAD`, measured 2026-12-15, tier C/D |
| E5 | Refill filings now decodable 9/10: 8 landed cycle469 subjects in HEAD ancestry (git21 `t_261215010213d1f1dc`, git22 `t_261215010214971df4`, git23 `t_261215010216738059`, git24 `t_261215010217b5b165`, git25 `t_261215010219e94a17`, git26 `t_2612150102218ddbab`, git29 `t_26121501022264f4da`, git30 `t_2612150102243aa2ad`; commits 2026-12-15T01:28:40-01:28:53Z) plus this row `t_261215010211fb2730` from the brief; git4's refill row has no cycle469 commit in `git log --all` at scan | `git log --first-parent HEAD` + `git log --all --grep=cycle469`, measured 2026-12-15, tier D/M |
| E6 | No hub LANDED window is carried for wave-50 in this brief, so no commit->hub leg bracket is quoted for this cohort; neighbour brackets are context only, never assigned to wave-50 rows (same boundary as git22 E6, 2026-12-15) | brief (E2) |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave-50 cohort (confirmation set, n=10 rows / 10 seats):** the 10 first-parent cluster commits in E3, one per brief seat, identified by the same seat-set match git22 DECIDED (`studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:61`, 2026-12-15) and re-measured here at HEAD `0497e03`. This file's claim on this set is confirmation only: per-row ages are diffed against git22's published table (falsifier (e), `:209`), not presented as a new distribution.
- **Own-seat series (primary new set, n=3 observations):** git6's cohort row in each of its three claimed-to-land waves — wave-25 (n=1 cohort, age 275.68 min, `studies/git6-claimed-to-land-cycle-time-wave25-1214.md:57`, 2026-12-14), wave-41 (n=3 cohort, git6 row 242.20 min = 14532 s, cohort median 152.10 min, `studies/git6-claimed-to-land-cycle-time-wave41-1214.md:89,97`, 2026-12-14), wave-50 (n=10 cohort, git6 row 142.55 min = 8553 s, cohort median 91.42 min, this run + git22 `:103,111`). Wave-26 is absence-form and excluded (`studies/git6-claimed-to-land-cycle-time-wave26-1214.md`, 2026-12-14).
- **Refill set (secondary new set, n=9/10 measurable):** the fill10-cycle469 replacement rows decoded in E5, measured as filing lag from the wave-50 commit close (2026-12-15T00:44:16Z) to each row's tier-D filing stamp. Git4's refill row is NIC (no cycle469 commit in `--all` at scan); the 9 measurable lags are git21,22,23,24,25,26,29,30 from landed subjects plus this row from the brief. This set was 1/10 measurable in git22's scan (`:167-175`, 2026-12-15); the other 8 became decodable when their study commits landed at 2026-12-15T01:28:40-01:28:53Z, before this scan.

Time fields and their tiers (fixed before results, per prior-work items 7 and 9):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong.
- **Hub landing instant (tier B):** no wave-50 hub window in this brief (E6); per-row hub instants are NIC. Never pooled with the git clock.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, reproducible from the per-row table below.

Bands, fixed before results:

- **Board age** = landing commit - filed stamp, minutes; the measured upper bound on claim->landed.
- **House bins (wave-44 form, via git22:79):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Own-seat rank:** git6 row's age rank (oldest=1) and commit-order position inside its pass, read per wave.
- **Carried constants:** 60, 75, 170, 201 min, tested here only on the own-seat series (3 observations); the cohort-level test is git22's (`:156-161`, 2026-12-15), cited not repeated.
- **Refill lag bands:** seconds from cohort close to refill filing; burst span = max-min filing stamp across the measurable set.

Censoring: all 10 cohort rows landed inside the studied cluster, so no censoring applies to the cohort; claim legs stay censored at filing (bound, E1), never counted as zero. The refill set is censored at 9/10 by git4's unlanded subject (E5), stated, never imputed.

## Results

### Independent re-measure: 10/10 ages reproduce git22 exactly (confirmation, not a new distribution)

| # (commit order) | Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | git22 age (min) | Diff (s) |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git30 | `t_261214225403800c33` | 2026-12-14 22:54:03 | 2026-12-15 00:43:57 `498fe41` | 109.90 (6594 s) | 109.90 | 0 |
| 2 | git23 | `t_261214232713c7d0ea` | 23:27:13 | 00:44:01 `f4094fa` | 76.80 (4608 s) | 76.80 | 0 |
| 3 | git22 | `t_2612142312380b352f` | 23:12:38 | 00:44:03 `b71d36c` | 91.42 (5485 s) | 91.42 | 0 |
| 4 | git29 | `t_261214231240511a6f` | 23:12:40 | 00:44:05 `020435b` | 91.42 (5485 s) | 91.42 | 0 |
| 5 | git21 | `t_261214225400c95752` | 22:54:00 | 00:44:07 `c7547be` | 110.12 (6607 s) | 110.12 | 0 |
| 6 | git24 | `t_26121423271513bdc6` | 23:27:15 | 00:44:09 `aca45f2` | 76.90 (4614 s) | 76.90 | 0 |
| 7 | git26 | `t_2612142254017fc81b` | 22:54:01 | 00:44:11 `9877b5d` | 110.17 (6610 s) | 110.17 | 0 |
| 8 | git25 | `t_261214232716bba754` | 23:27:16 | 00:44:13 `cc80da8` | 76.95 (4617 s) | 76.95 | 0 |
| 9 | git4 | `t_2612150007325dbb92` | 00:07:32 | 00:44:14 `cda363d` | 36.70 (2202 s) | 36.70 | 0 |
| 10 | git6 | `t_261214222143426246` | 22:21:43 (2026-12-14) | 00:44:16 `34dee8a` | 142.55 (8553 s) | 142.55 | 0 |

Cohort summary recomputed this run matches git22's `:111` exactly: n=10, min 36.70, p25 76.88, median 91.42, p75 110.13, max 142.55, mean 92.29, spread 105.85 min; house bins A/B/C/D/E = 0/1/8/1/0; <1 h 1/10 = 10.0%, 1-4 h 9/10 = 90.0%, >4 h 0/10. **Falsifier (e) at `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:209` (2026-12-15) does not fire: the git6 read reproduces all 10 per-row ages, max diff 0 s.** The seat-set reconstruction of the wave-50 pass therefore carries two independent reads at this HEAD.

### Git6's own row inside wave-50: the carried maximum is filing earliness, to the second

Git6's row filed 2026-12-14T22:21:43Z — 32 min 17 s (1937 s) before the next-earliest cohort filing (git21, 22:54:00Z) — and committed last, 2 s after git4 (00:44:14Z -> 00:44:16Z). Its age excess over the next-oldest row (git26, 110.17 min) is 32.38 min = 1943 s = 1937 s filing gap + 5 s commit gap (git26 committed 00:44:11Z, git6 00:44:16Z) + 1 s rounding in the git22 table values. Board age = pass time - filing stamp, so the carried singleton's maximum is arithmetic, not seat behaviour: the earliest-filed row in an age-blind pass (git22 F6, rho +0.067, 2026-12-15) necessarily holds the maximum age. Git6's row also carries an identity this pass makes visible: it is the wave-41 allocation row itself (E4) — filed 2026-12-14T22:21:43Z, minutes after the wave-41 pass it studied (22:13:48Z), then unlanded through the 00:29:08Z wave-49 close and landed only in the wave-50 pass 142.55 min after filing.

### Own-seat series: git6's cohort row across waves 25/41/50 (n=3 observations, new)

| Wave (dated) | Cohort n | Git6 row id | Filed (D, UTC) | Landed commit (C, UTC) | Git6 age (min) | Cohort median (min) | Git6 excess over median (min) | Age rank / commit position |
|---|---|---|---|---|---:|---:|---:|---|
| Wave-25 (`studies/git6-...wave25-1214.md:57`, 2026-12-14) | 1 | `t_261214122253aaa8c1` | 2026-12-14 12:22:53 | 16:58:34 `f1e3b3c` | 275.68 | 275.68 | 0.00 | only row (1/1), only commit |
| Wave-41 (`studies/git6-...wave41-1214.md:89,97`, 2026-12-14) | 3 | `t_261214181136b61a3e` | 18:11:36 | 22:13:48 `2f05501` | 242.20 | 152.10 | +90.10 | oldest (1/3), last commit (3/3) |
| Wave-50 (this run; git22 `:103`, 2026-12-15) | 10 | `t_261214222143426246` | 22:21:43 | 2026-12-15 00:44:16 `34dee8a` | 142.55 | 91.42 | +51.13 | oldest (1/10), last commit (10/10) |

Own-row deltas: 275.68 -> 242.20 = -33.48 min (-12.1%); 242.20 -> 142.55 = -99.65 min (-41.1%); total -133.13 min (-48.3%). Cohort medians fell 275.68 (n=1) -> 152.10 (n=3) -> 91.42 (n=10) over the same span. Filing earliness explains the rank in both multi-row waves: wave-41 git6 filed 89 min 58 s before the next cohort row (18:11:36Z vs git32 19:41:34Z) and wave-50 32 min 17 s before (above) — earliest filing, maximum age, in an age-blind pass both times. **Git6's row was both oldest and last-committed in 2/2 multi-row passes (n=2 seat observations).** Wave-25 (n=1) is a pass of one and is not counted as last-place evidence. N=2 supports no seat-effect claim: filing earliness fully accounts for both ranks arithmetically, and git22's cohort rho (+0.067, n=10) already shows commit order is not monotone in age.

Carried constants on the git6 own-row series only (cohort test owned by git22, cited):

| Constant (min) | Wave-25 own row 275.68 | Wave-41 own row 242.20 | Wave-50 own row 142.55 |
|---|---:|---:|---:|
| 60 | fires, +215.68 early | fires, +182.20 early | fires, +82.55 early |
| 75 | fires, +200.68 early | fires, +167.20 early | fires, +67.55 early |
| 170 | fires, +105.68 early | fires, +72.20 early | silent (27.45 below) |
| 201 | fires, +74.68 early | fires, +41.20 early | silent (58.45 below) |

The own-row series fires 4/4, 4/4, then 2/4: the same seat's row crossed below the 170/201 pair between wave-41 and wave-50 while staying above 60/75 in all three — a carried constant's verdict on one seat flips wave to wave (cf. git22's cohort-level 9/10 vs 0/10 split, 2026-12-15).

### Refill leg: 9/10 measurable now (was 1/10 in git22's scan)

| Seat (refill row) | Row id | Filed (D, UTC) | Lag from wave-50 close 00:44:16Z (s) |
|---|---|---|---:|
| git6 (this row) | `t_261215010211fb2730` | 2026-12-15 01:02:11 | 1075 |
| git21 | `t_261215010213d1f1dc` | 01:02:13 | 1077 |
| git22 | `t_261215010214971df4` | 01:02:14 | 1078 |
| git23 | `t_261215010216738059` | 01:02:16 | 1080 |
| git24 | `t_261215010217b5b165` | 01:02:17 | 1081 |
| git25 | `t_261215010219e94a17` | 01:02:19 | 1083 |
| git26 | `t_2612150102218ddbab` | 01:02:21 | 1085 |
| git29 | `t_26121501022264f4da` | 01:02:22 | 1086 |
| git30 | `t_2612150102243aa2ad` | 01:02:24 | 1088 |
| git4 | NIC (no cycle469 commit in `git log --all` at scan) | — | — |

Refill filing lag (n=9): median 1081 s, min 1075 s (git6, this row), max 1088 s (git30), spread 13 s — the filing stamps span exactly the lag spread (01:02:11Z-01:02:24Z). Git22's row measured 1078 s in both reads (his E8/falsifier leg, `:171`, 2026-12-15; here row 3 above). The burst filed 208-221 s after the intervening next train opened (00:58:43Z, `f6dfc33`) and 1075-1088 s after the wave-50 close — longer than one sweep cadence (867-889 s between adjacent train edges, git22 `:61`), so the refill filings span one intervening pass, as git22 read from his single row. Whether the nine rows were claimed in filing order stays NIC (E1); filing order here is git6,21,22,23,24,25,26,29,30 — seat order, not cohort commit order (git30,23,22,29,21,24,26,25,4,6).

## Findings

F1. **Confirmation holds exactly.** Independent re-measure at HEAD `0497e03` (2026-12-15) reproduces git22's 10 per-row filed->commit ages with max diff 0 s; cohort median 91.42 min, spread 105.85 min, bins 0/1/8/1/0 (git22 `:111`, 2026-12-15). Git22's falsifier (e) does not fire; the wave-50 seat-set reconstruction is doubly read.

F2. **Git6's carried maximum is filing earliness made arithmetic.** Filed 1937 s before the next cohort row, committed last (+5 s over git26's commit), age excess 1943 s over the next-oldest — the identity age = pass - filed, inside an age-blind pass (git22 F6). The row is also the wave-41 allocation row landing two passes later (E4), the seat's own claim->landed bound chronicled end to end.

F3. **Own-seat series declines steeply, ranks do not.** Git6's row: 275.68 (wave-25, n=1) -> 242.20 (wave-41, n=3) -> 142.55 min (wave-50, n=10), -48.3% over the series, while holding oldest+last in both multi-row passes (2/2). Cohort medians fell in parallel (275.68 -> 152.10 -> 91.42). Filing earliness (89m58s wave-41, 32m17s wave-50 before the next row) accounts for both ranks; no seat effect is claimed at n=2.

F4. **Carried constants flip on the same seat.** Own-row fires: 60/75 in 3/3 waves, 170/201 in 2/3 waves (silent at wave-50's 142.55). A lead re-routing git6's row on 170/201 would have fired early twice and never in wave-50 — the constant tracks the wave's age scale, not the row.

F5. **The refill leg is a 13-second burst at ~1080 s after the pass.** 9/10 lags 1075-1088 s (median 1081 s), all filed after the intervening train opened (208-221 s after 00:58:43Z). Filing burst (13 s) is tighter than the landing pass (19 s) it answers. Git4's refill filing stays NIC until its subject lands.

F6. **What did not change:** claim instants remain NIC (E1), so every cycle here is filed->commit, an upper bound; the cohort distribution, widest zone (40.10 min, fresh edge, candidate only on fast n=1) and same-minute cross-wave tests remain git22's reads (`:185,187`, 2026-12-15), cited not re-claimed.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus filed stamp), read the slow cut off that pass's own observed max/empty interval, and never carry a number from the previous wave — converging independently with git22's rule 1, confirmed on a second read of the same 10 rows.** Deciding numbers: wave-50 n=10 reproduced 10/10 at 0 s diff (median 91.42, max 142.55 min); own-seat series shows the same seat's row crossing the 170/201 pair between waves (242.20 -> 142.55 min) while cohort medians moved 275.68 -> 152.10 -> 91.42, so no stored number sizes the next pass. | 5 | 5 | 5 | 4 | 4 | 23 |
| 2 | **Decompose a carried maximum before treating it as slow: age excess over the next-oldest row = filing gap + commit gap (here 1943 s = 1937 s + 5 s + rounding). Earliest filing in an age-blind pass is the max by arithmetic, not by seat.** Deciding numbers: wave-50 git6 excess 32.38 min over git26 from a 32m17s filing lead; wave-41 git6 excess 90.10 min over the cohort median from an 89m58s filing lead. Seat-identity rules are rejected (F3, n=2). | 5 | 5 | 5 | 5 | 5 | 25 |
| 3 | **Split the legs when reporting: quote filed->commit (tier D/C) and label claim->landed a bound while claim instants are NIC; measure the refill leg from landed subjects as soon as they exist (9/10 here vs 1/10 at git22's scan, median lag now 1081 s, n=9).** Deciding numbers: refill lags 1075-1088 s filed in a 13 s burst 208-221 s after the intervening train opened; git4 NIC until its subject lands. | 5 | 5 | 4 | 4 | 4 | 22 |
| 4 | **Instrument the claim clock: stop dropping event `at` in `notes_of` and add a first-claim reducer (debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14).** Direct clocks would replace every bound here (git6 own-row <= 142.55 min wave-50, <= 242.20 wave-41, <= 275.68 wave-25) with points. | 5 | 4 | 5 | 3 | 4 | 21 |
| 5 (REJECTED) | **Classify by seat identity (e.g. "git6 rows run last"), by filing clock, or carry any constant (60/75/170/201 min).** Deciding numbers against: git6 oldest+last is 2/2 multi-row passes but fully explained by filing earliness (F2/F3); constants fire 4/4, 4/4, 2/4 on this seat's own rows across waves 25/41/50 (F4); git22's cohort tests reject the filing clock twice (+15.12/+15.18 min same-minute shifts, 2026-12-15). | 1 | 5 | 5 | 5 | 1 | 17 |

Winner: rule 1 (rule 2 scores higher on arithmetic alone but is a decomposition check inside rule 1's sizing, not a standalone sizing rule; it sequences immediately after). The winner is the only rule that sizes a row on the clock fixed at filing and measurable in-clone, and it now carries two independent reads of wave-50 (git22's and this confirmation at 0 s diff) plus a three-wave own-seat series showing every carried constant flipping verdict on the same seat.

**Measurable check (falsifier for the next wave):** at the next pass, recompute per row: row id, filed (D), carrier commit (M, first-parent cluster by seat set), board age, filing gap to next-earliest row, commit position. Rule 1 predicts: (a) no re-route is issued inside a pass at board age below that pass's own observed max; (b) the cohort maximum is the earliest-filed row (age = pass - filed), whatever seat holds it — if a later-filed row lands with a larger age in the same pass, the decomposition (rule 2) fails; (c) last-commit position does not stay with git6 (or any seat) once filing order is shuffled — a third consecutive oldest+last on filing-earliness alone is expected, a last-place on a late filing refutes the arithmetic reading; (d) refill filings for the next emptied set decode from landed subjects within one pass of landing (lag burst, cf. 1075-1088 s here).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; claim POST at :93-94 stamps nothing, re-read 2026-12-15). Every cycle here is filed->commit, an upper bound on claim->commit; for git6's own rows the bounds are <= 275.68 (wave-25), <= 242.20 (wave-41), <= 142.55 min (wave-50) — loose for the slow rows, robust only for banding.
- **Wave identity is a reconstruction (DECIDED by git22, confirmed here).** This brief carries no hub window and no cohort row ids for wave-50; the 00:43:57-00:44:16Z cluster is identified by exact seat-set match, validated on the preceding wave-49b train by git22 (E7, 2026-12-15) and now independently re-read at HEAD `0497e03` with 0 s diffs. If the hub's wave-50 window later surfaces with different seats or seconds, the git-side pass stands and the hub join remains unscanned here.
- **Confirmation is not independence of method.** Both reads use the same seat-set identification, tier-D decode and tier-C committer clock; a shared method error (e.g. a mis-decoded filing tier) would reproduce identically. The 0 s diff confirms arithmetic and cluster membership, not the hub join.
- **Own-seat series is n=3 observations from one seat, one date span (2026-12-14 to 2026-12-15).** Wave-25 is n=1 (its median is itself); oldest+last is 2/2 multi-row observations and is explained by filing earliness — no seat-effect, fleet-prevalence or trend claim is made. The -48.3% own-row decline pools passes of different sizes (1/3/10) and is descriptive.
- **Comparison cohorts are quoted, not re-measured:** wave-25 and wave-41 per-row values from this seat's own dated files (2026-12-14); wave-49b/45/44 only through git22's citations (2026-12-15). Their numbers inherit those files' clocks and limits.
- **Refill set is 9/10, censored by git4.** Git4's refill row id has no cycle469 commit in `git log --all` at scan (2026-12-15, HEAD `0497e03`); its lag could widen the 13 s burst span and move the median (n=9 median 1081 s). If git4 filed inside 01:02:11-24Z the statistics stand; that is unscanned until its subject lands. Claim order of the nine refill rows stays NIC (E1).
- **First-parent scope, stated:** only ancestors of HEAD count as land squashes. Off-mainline builder commits in the same minutes are excluded as unlanded builder tips. The unlabelled next train (opens 00:58:43Z, `f6dfc33`) is context for the refill leg's position only; no wave number is claimed for it here (git22 priced its ages from the same scan, 2026-12-15, cited not duplicated).
- **Board age is not pass membership:** this study claims only cycle length inside the pass a row actually entered; why a row entered wave-50 rather than wave-49 is hub-side and unscanned.
- **Sibling overlap, bounded:** claimed->land cycle time on wave-50 is owned jointly by git22's second-cohort read (distribution, zones, constants, rho — cited throughout) and this first-cohort confirmation + own-seat series + refill leg. The other eight fill10-cycle469 studies (git4,21,23,24,25,26,29,30) own their facets on the same train — cited as context, never duplicated or pooled. Blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) are cited, not edited; git21/git24 appear in both the blocked-at-probe list and the zero-open cohort list, an overlap the clone cannot resolve (no board export).
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. This row's own board age (filed 2026-12-15T01:02:11Z) is not measurable in-clone until its landing commit exists and is not reported.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool/data sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215010211fb2730` (fill10 cycle469; seats git4,6,21,22,23,24,25,26,29,30 emptied with no git landing since BASE, limit100-verified; probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 10 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >= 1914, no delta given; no hub window carried) | 2026-12-15 | B | Row set, probe mix, wave identity key, this row's decode (E2/E5) |
| S2 | `git log --first-parent HEAD` wave-50 cluster re-measured this run: 498fe41 00:43:57Z (git30), f4094fa 00:44:01 (git23), b71d36c 00:44:03 (git22), 020435b 00:44:05 (git29), c7547be 00:44:07 (git21), aca45f2 00:44:09 (git24), 9877b5d 00:44:11 (git26), cc80da8 00:44:13 (git25), cda363d 00:44:14 (git4), 34dee8a 00:44:16 (git6), all 2026-12-15, offsets -05:00; previous first-parent 00:29:08Z (889 s); next train f6dfc33 00:58:43Z (867 s after close); HEAD `0497e03` 01:43:42Z | 2026-12-15 | M | Landed stamps, confirmation table, decomposition, refill anchor (E3/E4) |
| S3 | Row-id decodes: t_261214222143426246 = 2026-12-14T22:21:43Z; t_261214225400c95752 = 22:54:00Z; t_2612142254017fc81b = 22:54:01Z; t_261214225403800c33 = 22:54:03Z; t_2612142312380b352f = 23:12:38Z; t_261214231240511a6f = 23:12:40Z; t_261214232713c7d0ea = 23:27:13Z; t_26121423271513bdc6 = 23:27:15Z; t_261214232716bba754 = 23:27:16Z; t_2612150007325dbb92 = 2026-12-15T00:07:32Z; refill t_261215010211fb2730 = 01:02:11Z, t_261215010213d1f1dc = 01:02:13Z, t_261215010214971df4 = 01:02:14Z, t_261215010216738059 = 01:02:16Z, t_261215010217b5b165 = 01:02:17Z, t_261215010219e94a17 = 01:02:19Z, t_2612150102218ddbab = 01:02:21Z, t_26121501022264f4da = 01:02:22Z, t_2612150102243aa2ad = 01:02:24Z | 2026-12-15 | D | Filed stamps, filing gaps, refill lags (E4/E5) |
| S4 | `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15): per-row ages `:94-103`, distribution `:111`, widest zone 40.10 min `:135,185`, cross-wave tests `:147-150`, constants `:156-161`, rho `:165`, refill leg `:171-175`, falsifier (e) `:209` | 2026-12-15 | P | Sibling owner; confirmation target; cited distribution findings |
| S5 | `studies/git6-claimed-to-land-cycle-time-wave41-1214.md` (git6, 2026-12-14): n=3, git6 row `t_261214181136b61a3e` 242.20 min oldest+last, cohort median 152.10, filing decode 18:11:36Z, commit 2f05501 22:13:48Z | 2026-12-14 | P | Own-seat series middle point; house form |
| S6 | `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (git6, 2026-12-14): n=1, row `t_261214122253aaa8c1` 275.68 min, commit f1e3b3c 16:58:34Z, hub 17:00:37Z | 2026-12-14 | P | Own-seat series first point |
| S7 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (git12, 2026-12-15): predecessor cohort n=13 median 61.55 (via git22 `:64,112`) | 2026-12-15 | P | Predecessor context, cited through S4 |
| S8 | `studies/git25-seat-wave50-pace-1214.md` (git25, 2026-12-15): same-train seat pace, git6 carried 142.55/pickup 10 | 2026-12-15 | P | Sibling facet context |
| S9 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 trap | 2026-12-14 | P | Time-field tiers |
| S10 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14): claim NIC; first-claim reducer debt | 2026-12-14 | P | Claim-leg boundary, rule 4 |
| S11 | `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15): `NAP_S=60`; claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at`; `.gitignore:8` (`.superleader/` never committed) | 2026-12-15 | code | NIC boundary, rule 4 |
| S12 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal | 2026-12-15 | B | Goal quote |
| S13 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file in this checkout): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool | Freshness validation, FIRST-GO substitute check |
| S14 | `tests/test_fill23_claim_to_land_1210.py` (method, dated 2026-12-10 in the wave-44 citation chain via S4): tier-D row-id decode encoding (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 | method | Filed-stamp decoding |

Dated sources inside their class: S1-S13 dated 2026-12-14 and 2026-12-15, S14 dated 2026-12-10 (method class), all inside the 60-day tool / 2-year method thresholds at the 2026-12-15 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); elapsed-time arithmetic; per-row ages 36.70/76.80/76.90/76.95/91.42/91.42/109.90/110.12/110.17/142.55 min; 105.85 = 142.55 - 36.70; 1943 s = 1937 s + 5 s + 1 s rounding; -33.48 = 242.20 - 275.68; -99.65 = 142.55 - 242.20; -133.13 = 142.55 - 275.68; refill lags 1075-1088 s and median 1081 s (n=9, middle value); 208 = 01:02:11 - 00:58:43.

## CHECK

Brief CHECK: `test -f studies/git6-claimed-to-land-cycle-time-wave50-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave50-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave50-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git6-claimed-to-land-cycle-time-wave50-1214.md` added (the pre-existing harness `opencode.json` edit is restored before the final status read and never committed).

CHECK output (filled from this run):

- `test -f studies/git6-claimed-to-land-cycle-time-wave50-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave50-1214.md` → `72` (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave50-1214.md --today 2026-12-15` → exit 0: `studies/git6-claimed-to-land-cycle-time-wave50-1214.md: dated=34 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 161.75s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → ` M opencode.json` plus `?? studies/git6-claimed-to-land-cycle-time-wave50-1214.md` at checker time; only the study file is committed (the pre-existing harness `opencode.json` edit is restored before the final status read and is never committed).

## FILES

studies/git6-claimed-to-land-cycle-time-wave50-1214.md (new, this file only)
