# SL-GOAL study: git8 pre-fill row outcomes vs refill rows (cycle373)

Slug: `git8-prefill-row-outcomes-1214`. Seat: git8. Row: t_2612140703396b8afb. Cycle: 373 fill2.

Study date: 2026-12-14.

FILES: studies/git8-prefill-row-outcomes-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "what happened to rows claimed before the leader refill filings in the wave era (round-49/SL rows on git1-9) vs refill rows — landed/routed/still-open shares and latencies — and when does a pre-fill row need no duplicate filing?" Deliverable is one new file `studies/git8-prefill-row-outcomes-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Filing-to-claim and claim-latency are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git31-queue-claim-latency-1210.md` (2026-12-10); routed-row outcomes by `studies/git19-wave286-routing-tail-1214.md` (2026-12-14) and `studies/git15-routed-row-total-time-1214.md` (2026-12-14); backlog age by `studies/git18-backlog-age-tail-1214.md` (2026-12-14). Gap owned here: none compares the pre-fill git1-9 cohort against refill-waved seats on the same clock, and none states a no-duplicate-filing rule.
- DATA: measured 2026-12-14 in this checkout from `git log` commit subjects (`burst agent gitN, row t_...`) and committer dates, filed time parsed from the row-id prefix `t_YYMMDDHHMMSS...` (verified against `studies/git13-claim-latency-scoreband-1214.md:49-57`, filed 2026-12-14T00:10:45Z = id prefix of t_2612140010458214fa). Hub claim/SEEN/READY/LANDED event times are not in the clone (`burst/supervisor.py:102-106` drops note `at`); the two hub LANDED stamps and the cycle373 freeze probe are brief-stated hub facts, labelled as such below, never as clone-measured. Commit time is a push-batch time, not hub LANDED time (see Limits) — the clone leg measured here is filed-to-commit.
- PLAN: (1) read prior work named below; (2) define pre-fill and refill cohorts + bands; (3) compute n, landed shares, filed-to-commit medians/ranges per cohort and per filed-hour band, plus a same-window band to kill the batch confound; (4) attach the brief-stated hub stamps for the two named rows and the freeze probe, labelled; (5) derive the ranked no-duplicate rule with deciding numbers; (6) state limits/unscanned scope; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-cohort n + median filed-to-commit + landed/still-open shares; same-window band reported; ranked recipe with named winner + deciding numbers; limits stated; `git status` shows only this file (pre-existing harness edit to `opencode.json` restored before commit); full suite green.

## Question

In the 2026-12-14 wave era, did rows claimed before the leader's refill filings (the round-49/SL rows on seats git1-9) land faster or more reliably than refill rows, and — the operational half — when is a pre-fill row already enough that filing a duplicate refill row for the same seat/work would be wasted motion?

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/filing-claim-latency-1210.md` (2026-12-11) — owns filing-to-claim distribution, busy-seat term, censoring discipline (report unobserved legs as lower bounds). Reused for censoring of the cycle372 refill cohort.
2. `studies/git19-wave286-routing-tail-1214.md` (2026-12-14) — routed n=6 vs git-assigned n=71 in wave286: routed landed 4/6 (66.7%), git-assigned 0/71 in window. Reused for the routed-share leg and its small-n caution.
3. `studies/git15-routed-row-total-time-1214.md` (2026-12-14) — routed route-to-downstream median 450 s (n=3); stayed git single measured creation-to-LANDED 9376 s. Reused for routed latency scale.
4. `studies/git18-backlog-age-tail-1214.md` (2026-12-14) — 48 todo / 0 claimed / 0 blocked at ~2026-12-14T00:52Z in-clone. Reused for backlog denominators.
5. `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) — row-id filed-time parsing, hub times HTTP-only, derived-not-measured labelling. Reused for method and labels.
6. `studies/git32-pulse-claim-lag-1214.md` (2026-12-14) — 49 todo / 0 claimed / 0 blocked at ~2026-12-14T02:35Z. Context for the freeze probe series (48 todo at 00:52Z, 49 at 02:35Z).
7. `studies/git35-verify-fix-rate-1214.md` (2026-12-14) — git-log census method (1963 burst-agent commits at HEAD da0c705, 2026-12-13). Reused for git-log extraction.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Filed time is encoded in the row id prefix `t_YYMMDDHHMMSS` | `studies/git13-claim-latency-scoreband-1214.md` (filed 2026-12-14T00:10:45Z for t_2612140010458214fa, re-checked 2026-12-14) |
| E2 | Hub per-row claim/SEEN/READY/LANDED times are not in this clone; `notes_of` keeps only `{by, note}` and drops event `at` | `burst/supervisor.py:102-106` (re-read 2026-12-14) |
| E3 | Hub-stated: git8 row t_261214063757f83bb1 and git4 row t_2612140637431a8f4e landed 2026-12-14 06:59:50-53Z | brief of row t_2612140703396b8afb (2026-12-14), labelled hub-stated |
| E4 | Hub probe 2026-12-14T07:03:10Z: 48 git todo, 0 claimed, 0 blocked; cycle372 fillA (git2, git10-29) + fillB (git30-50) rows all still todo/untouched at cycle373 freeze | brief of row t_2612140703396b8afb (2026-12-14), labelled hub-stated |
| E5 | Clone landed commits for the two named rows: git8 t_261214063757f83bb1 at 2026-12-14T06:57:52Z (01:57:52-05:00), git4 t_2612140637431a8f4e at 2026-12-14T06:57:55Z | `git log` in this worktree, re-run 2026-12-14 |
| E6 | No cycle372 study file exists in this clone; no `round-49`/`cycle372` string in tree other than the brief | worktree grep 2026-12-14 (reader sub-agent + re-check) |

## Method

Row sets (all dates UTC, 2026-12-14):

- **Pre-fill cohort P**: `git log` landed commits whose seat is git1-9 and whose row-id filed time is >= 2026-12-14T04:08:51Z. n=19. These are the round-48/49 SL rows claimed by git1-9 before the cycle372 refill filings for git2/git10-50 (brief, E4). P is a *landed-commit cohort*: membership requires a commit in this clone, so its landed share in-clone is 19/19 by construction — reported with that caveat, never as a hub landing rate.
- **Refill-wave cohort R**: `git log` landed commits on 2026-12-14 with seat >= git10, filed 2026-12-14T00:10:45Z-04:52:58Z. n=15. These are the earlier same-day refill/study waves (fill1/fill3/fill4 seats), the in-clone refill analogue. The cycle372 refill rows themselves (fillA/fillB, 42 seats) have no commits in this clone at HEAD and appear only via the brief-stated freeze probe (E4).
- **Same-window band W**: rows from either cohort filed 2026-12-14T04:02:26Z-04:52:58Z (P n=7, R n=4), used to compare cohorts inside one push-batch window and remove the filed-time confound.

Time fields:

- `filed_at` — parsed from row-id prefix (E1).
- `commit_at` — git committer date converted to UTC. Clone leg is `filed_at -> commit_at`. This is **not** hub LANDED time: 14 of the 35 Dec-14 landed commits share a 2026-12-14T04:41:41Z-04:44:45Z push-batch window, so early-filed rows' legs measure time-to-batch, not work time.
- Hub `LANDED_at` — used only for the two named rows (E3), reported separately.

Bands: filed-hour bands (04Z, 05Z, 06Z for P; 00Z-04Z for R) and the same-window band W. Routed share: commit subjects name the landing git seat and carry no route marker, so routed counts are not identifiable in-clone (0 identifiable of 35 — labelled NIC, not a 0% routed rate).

Censoring: the cycle372 refill cohort at the E4 freeze (2026-12-14T07:03:10Z) is reported as landed 0/42 *at freeze*, a left-censored reading whose filed times are not in this clone; its true landing latency is a lower bound (> freeze - filed), per `studies/filing-claim-latency-1210.md`.

## Results table

Filed-to-commit legs measured 2026-12-14 from `git log` (n=35 Dec-14 landed commits). Hub legs labelled separately.

| Cohort / band | n | Landed in clone | Median filed->commit | Min-max filed->commit |
|---|---:|---:|---:|---:|
| P: git1-9, filed >=04:08:51Z | 19 | 19/19 (by construction, see Method) | 2120 s (35.3 min) | 1195-3910 s (19.9-65.2 min) |
| R: git10+, filed 00:10:45Z-04:52:58Z | 15 | 15/15 (by construction) | 8752 s (145.9 min) | 1243-16280 s (20.7-271.3 min) |
| W-P: filed 04:02-04:53Z, git1-9 | 7 | 7/7 | 3281 s (54.7 min) | 1950-3841 s |
| W-R: filed 04:02-04:53Z, git10+ | 4 | 4/4 | 3207 s (53.5 min) | 1243-3894 s |
| Push batch 04:41:41Z-04:44:45Z landed | 14 of 35 | — | — | 11 R + 3 P rows in one batch |
| Cycle372 refill (fillA+fillB seats, brief E4) | 42 seats | 0 landed at freeze 2026-12-14T07:03:10Z; still-open 42/42 todo (hub-stated) | NIC (censored lower bound) | NIC |
| Backlog at probe (brief E4) | 48 git todo | claimed 0, blocked 0 at 2026-12-14T07:03:10Z | — | — |
| Routed share, Dec-14 landed commits | 35 | 0 identifiable route markers in commit subjects (NIC, not 0%) | — | — |

Filed-hour medians (filed->commit): P 04Z 3281 s (n=7), 05Z 2543.5 s (n=8), 06Z 1224 s (n=4); R 00Z 13806 s (n=5), 01Z 11581.5 s (n=2), 02Z 7311 s (n=3), 03Z 3506 s (n=1), 04Z 3207 s (n=4). The R 00Z-02Z medians are batch artefacts: those rows' commits all land in the 04:41-04:44Z batch (e.g. git13 t_2612140010458214fa filed 2026-12-14T00:10:45Z, commit 04:42:05Z, leg 16280 s).

Named hub rows (hub-stated LANDED, E3; commits E5):

| Row | Filed (id prefix) | Commit (clone) | Hub LANDED (brief) | Filed->LANDED | Commit->LANDED |
|---|---|---|---|---:|---:|
| git4 t_2612140637431a8f4e | 2026-12-14T06:37:43Z | 2026-12-14T06:57:55Z | 2026-12-14 06:59:50-53Z | 1327-1330 s | 115-118 s |
| git8 t_261214063757f83bb1 | 2026-12-14T06:37:57Z | 2026-12-14T06:57:52Z | 2026-12-14 06:59:50-53Z | 1313-1316 s | 118-121 s |

The 115-121 s commit-to-LANDED gap (order of the 06:59:50-53Z pair not assigned in the brief) shows commit time precedes hub LANDED by ~2 min for these rows — close enough that filed->commit is a usable proxy leg, with the batch caveat above dominating for early-filed rows.

Deciding numbers:

- **Same-window kills the apparent pre-fill advantage.** Overall P median 2120 s vs R 8752 s looks like a 4.1x pre-fill speed advantage, but in band W (same filed window, same batch) P median 3281 s vs R 3207 s differ by only 74 s (2.3%). The overall gap is a filed-time/batch artefact (R filed 00:10-02:42Z, commits batched 04:41-04:44Z), not a cohort effect.
- **Pre-fill tail bound.** P's slowest filed->commit leg is 3910 s (git8 t_261214052302cf7603, filed 2026-12-14T05:23:02Z, commit 06:28:12Z; n=19). No pre-fill row in this clone took longer than 65.2 min filed->commit.
- **Freeze snapshot.** At 2026-12-14T07:03:10Z the board held 48 git todo / 0 claimed / 0 blocked (E4), and all 42 cycle372 fillA/fillB seat rows were still todo — i.e. the refill wave had landed 0/42 at freeze while the 19 pre-fill rows had all landed in-clone by 06:57:55Z. Age confound applies: pre-fill rows had 20-170 min more elapsed time at freeze (censoring, Method).

## Findings

F1. **No measurable pre-fill speed advantage in-window.** P vs R medians differ by 74 s in band W (3281 s vs 3207 s). Whatever made pre-fill rows land "first" was filing time (they were filed before the refill wave and before the 04:41Z batch), not cohort.

F2. **Filed->commit latency is batch-dominated for early rows.** 14/35 Dec-14 commits land in a 184 s window (2026-12-14T04:41:41Z-04:44:45Z). Any latency read off commit times for rows filed before that batch measures wait-to-batch (up to 16280 s for git13 t_2612140010458214fa), not seat work time. Hub LANDED stamps (gap 115-121 s after commit for the two named rows) are the correct clock; the clone has them only via the brief.

F3. **Pre-fill rows did land before the refill freeze.** All 19 git1-9 rows filed 04:08:51Z-06:37:57Z on 2026-12-14 have landed commits by 06:57:55Z (max leg 3910 s), including the two named rows at hub LANDED 2026-12-14 06:59:50-53Z. The cycle372 refill rows had landed 0/42 at the 2026-12-14T07:03:10Z probe (hub-stated, E4). With the age confound stated, the pre-fill wave was complete before the refill wavelands began.

F4. **Routed outcomes are NIC in-clone.** No Dec-14 landed commit subject carries a route marker (0 identifiable of 35). Routed shares/latencies for this era must come from hub notes; the wave286 routed figures (66.7% landed, n=6; `studies/git19-wave286-routing-tail-1214.md`, 2026-12-14) are the nearest dated routed evidence and are not re-derived here.

F5. **The no-duplicate question has a clean empirical answer.** A pre-fill row that is claimed (or landed) is already the seat's work item: at freeze the seats git1-9 had no open pre-fill rows left (19/19 landed in-clone), while git2/git10-50 held the still-todo refill rows (E4). Duplicating a claimed/landed pre-fill row under a refill filing would double-file work that is already DONE or in flight.

## Ranked recipe: when pre-fill rows need no duplicate filing (scored; winner named)

Weights: duplicate-work avoided 0.35, latency to correct filing 0.25, measurability in-clone 0.20, board hygiene 0.20. Scores 1-5.

| Rank | Rule | Dup-avoid | Latency | Meas. | Hygiene | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **No duplicate for a pre-fill row that is claimed, READY or landed on the hub, or has a landed commit in git log. Duplicate only a hub-todo, unclaimed row older than the observed pre-fill tail (3910 s, 65.2 min, n=19) with no claim.** Deciding numbers: P max leg 3910 s (n=19, filed 2026-12-14); same-window P/R medians 3281 s vs 3207 s (74 s apart) show the row itself, not its filing wave, is the work item; at the 2026-12-14T07:03:10Z probe the backlog was 48 todo / 0 claimed, so a claimed pre-fill row is distinguishable from todo refill rows at a glance. | 5 | 4 | 4 | 5 | **4.55** |
| 2 | **Wait one observed tail (3910 s) after a pre-fill filing before any duplicate, then check hub state once.** Deciding numbers: same 3910 s max; the named hub rows landed 1313-1330 s after filing (2026-12-14 06:37:43/57Z -> 06:59:50-53Z), well inside the tail. | 4 | 3 | 5 | 4 | **3.95** |
| 3 | **Keep hub LANDED stamps in-clone (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-106`) so rule 1 becomes mechanically checkable.** Deciding numbers: commit->LANDED gap 115-121 s on the two named rows (2026-12-14) vs batch artefacts up to 16280 s on filed->commit; without kept stamps the tail bound rests on batch-distorted legs. | 3 | 2 | 5 | 4 | **3.35** |
| 4 (REJECTED) | **Always file a refill row for every seat at refill time, claimed pre-fill rows included.** Deciding numbers against: 19/19 pre-fill rows landed in-clone by 06:57:55Z on 2026-12-14 while refill rows sat 42/42 todo at 07:03:10Z — unconditional refill duplicates finished work and adds todo load to a board already holding 48 todo. | 1 | 2 | 3 | 1 | **1.65** |

Winner: rule 1. It spends the duplicate only where the evidence says work is missing (hub-todo + unclaimed + older than the 3910 s observed tail, n=19), and it fires instantly on the common case (claimed/READY/landed pre-fill row = no duplicate). Rule 2 is the same rule's waiting form when hub state cannot be read; rule 3 removes the measurement debt (dropped `at`) that forces the batch caveat; rule 4 is rejected because it duplicates all 19 landed pre-fill rows to cover a tail case the data never shows.

Measurable check for the winner (DONE WHEN for its follow-up row): at a refill filing, every seat with a pre-fill row claimed/READY/landed within the last 3910 s (or at any age if landed) receives no duplicate row; seats whose pre-fill row is hub-todo and unclaimed after 3910 s receive exactly one. Assert against hub state at the 2026-12-14T07:03:10Z probe shape (todo/claimed/blacklist counts read live, not from this study).

## Limits / unscanned scope (stated honestly)

- **Landed-commit cohorts are circular for landing rates.** P (19/19) and R (15/15) landed shares are 100% by construction — membership requires a commit. They support latency and ordering claims, not hub landing rates. The only hub-denominator sightings are brief-stated: 48 todo / 0 claimed / 0 blocked at 2026-12-14T07:03:10Z and 0/42 cycle372 refill landed at freeze (E4).
- **Commit time is not LANDED time.** 14/35 commits share the 2026-12-14T04:41:41Z-04:44:45Z batch; early-filed legs (up to 16280 s) measure wait-to-batch. The two hub-stamped rows bound commit->LANDED at 115-121 s (2026-12-14), but that bound is n=2 and order-unassigned within 06:59:50-53Z.
- **Hub claim/SEEN/READY times and routed destinations are unscanned** — not in this clone (`burst/supervisor.py:102-106` drops `at`; commit subjects carry no route marker). Routed share for Dec-14 is NIC (0 identifiable of 35), not 0%.
- **Cycle372 refill filed times are not in this clone** (no cycle372 file/string at HEAD, E6), so refill landing latency at freeze is a censored lower bound only; the 0/42 reading is age-confounded against P's older rows.
- **Small n.** P n=19, R n=15, band W n=11, named hub rows n=2. The 3910 s tail is an observed max, not a proven bound; rule 1's threshold should move when hub LANDED exports replace batch-distorted commit legs.
- Seats git1-9 pre-fill rows filed before 2026-12-14T04:08:51Z (e.g. git3 t_26121402422960e617 filed 02:42:29Z, leg 9057 s) are excluded from P by the wave-era cut and appear in neither cohort; including them would only strengthen F2 (batch artefact).
- No code was changed by this row; the `notes_of` `at`-dropping debt is carried in ranked rule 3, not fixed here (brief: one study file only).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: brief of row t_2612140703396b8afb (cycle373 probe 2026-12-14T07:03:10Z: 48 todo / 0 claimed / 0 blocked; git8/git4 pre-fill rows landed 2026-12-14 06:59:50-53Z; cycle372 fillA/fillB rosters) — 2026-12-14 — row t_2612140703396b8afb brief (hub, quoted in E3/E4)
- tool: `git log` landed commits, 35 rows filed 2026-12-14 (filed from row-id prefix, commit committer dates UTC) — 2026-12-14 — this worktree, re-run 2026-12-14 (E5; named rows t_261214063757f83bb1 commit 2026-12-14T06:57:52Z, t_2612140637431a8f4e commit 2026-12-14T06:57:55Z)
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) — 2026-12-10 — `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14)
- tool: `superleader/board.py` fresh GET per `rows()` (hub state not in clone) — 2026-12-10 — `superleader/board.py:335-358` (this repo)
- method: filing-claim latency study (censoring lower bounds, busy-seat term) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo), row t_261210235724aa8b6e
- method: wave286 routing tail (routed 4/6 landed vs git-assigned 0/71 in window) — 2026-12-14 — `studies/git19-wave286-routing-tail-1214.md` (this repo), row t_261214011758bad35d
- method: routed-row total time (route-to-downstream median 450 s, n=3) — 2026-12-14 — `studies/git15-routed-row-total-time-1214.md` (this repo), row t_261214040226a27364
- method: backlog age tail (48 todo / 0 / 0 at ~2026-12-14T00:52Z) — 2026-12-14 — `studies/git18-backlog-age-tail-1214.md` (this repo), row t_261214005338c965ec
- method: claim-latency score band (row-id filed-time parsing, hub-only labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: pulse claim lag (49 todo / 0 / 0 at ~2026-12-14T02:35Z) — 2026-12-14 — `studies/git32-pulse-claim-lag-1214.md` (this repo), row t_2612140235159d8121
- method: verify-fix rate (git-log census method, 1963 burst-agent commits) — 2026-12-14 — `studies/git35-verify-fix-rate-1214.md` (this repo), row t_26121402423333904f

In-threshold tally: 11 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git8-prefill-row-outcomes-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-prefill-row-outcomes-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-prefill-row-outcomes-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

- studies/git8-prefill-row-outcomes-1214.md (new, this file only)
