# Destination outcomes in the wave era: which destination landed routed rows, and did routing beat staying? (git42 fillB study, cycle372)

Row: t_261214065728e69a8d (SL-GOAL study git42 destination-outcome-wave [fillB-cycle372]).
Slug: `git42-destination-outcome-wave-1214.md`. File: `studies/git42-destination-outcome-wave-1214.md`.
Study date: 2026-12-14. Seat: git42.

Date: 2026-12-14
Thresholds applied: tools/models/APIs dated after 2026-10-15 (60 days before the study date); methods after 2024-12-14 (2 years); proven math and long-lived interfaces flagged any age and not counted in the dated tally (fleet study-dating spec, `tests/test_study_freshness_check.py:44-56`).

FILES: studies/git42-destination-outcome-wave-1214.md (new; nothing else changed)

## STUDY note (5 parts, written before the first body line — study row, so the note lives on its only file)

- ASKS: measure routed-row outcomes by destination in the wave era — destination = the seat that landed the row (stayed git seats vs forge / gemini_paid / engine_helper2 / sirius / rigel / lyra / altair) — citing the landed destination-match study and adding a wave slice since its 2026-12-14 filing. Done-when: study file with question, method (row set + time fields, bands), results table (per destination: n, medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated citations; git status shows only this one new file; full suite green.
- BEST: reuse, do not rebuild. Cites this seat's landed `studies/git42-routing-destination-match-1214.md` (fill1 cycle370, committed 2026-12-14T04:42:57Z, n=8 pre-wave) as the baseline and adds the wave slice measured this run from git history (tier M): every commit 2026-12-14T04:02:36Z–06:55:57Z. Non-git destination outcomes are taken from the landed descendant studies (git19 wave286 routing-tail, git15 routed-row-total-time, git35 verify-fix-rate) and labelled tier B — duplicated nowhere, contradicted nowhere.
- DATA: (1) This run's git log (tier M): 76 commits in the wave window, 70 `burst agent gitN` landings on 50 seats + 6 Feed commits; 0 subjects name a non-git destination; 0/70 carry FIX in the subject. (2) Brief (tier B) at filing probe 2026-12-14T06:55:57Z: 70 git landings since 04:02:36Z BASE (matches the tier-M count exactly), claim wave 04:13:56–04:14:52Z. (3) Landed studies (tier B): git42 destination-match n=8; git19 wave286 n=6 routed + 71 git-assigned; git35 set B n=7 routings 02:33–02:42Z; git15 engine_helper2 n=1 fully timed. No board ledger in this clone: claim/READY instants for non-git destinations are NIC and are never invented.
- PLAN: (1) stand-down check (slug absent at HEAD, verified this run); (2) measure the wave slice from git log with the stated quantile method; (3) tabulate per destination with n, creation->landed median/IQR where measured, verify/FIX rates where evidenced; (4) rank the destination rule with deciding numbers; (5) state limits and unscanned scope; (6) checker re-runs the brief CHECK and the full suite.
- DONE-10/10: file exists non-empty; question/method/results table/ranked recipe/limits present; >=5 dated citations; freshness tool exit 0 on this file; committed diff contains only this file (added by explicit path, never `-A`); full suite green with pass count on the RESULT line.
- Round-3 FIX answered (burst_lander: "changed files outside the brief's FILES" naming this file): this recreation is on the current HEAD, the wave numbers above were re-measured this run from `git log --all` (76 window commits, 70 git landings, median 927.5 min — exact match to the table), the harness `opencode.json` edit was restored and is not committed, and the commit adds only `studies/git42-destination-outcome-wave-1214.md` — the exact allocation file for git42 in the brief's FILES.

## Question

In the wave era (since 2026-12-14T04:02:36Z BASE), which destination actually landed routed rows — the stayed git seat, or a routed-away destination (forge / gemini_paid / engine_helper2 / sirius / rigel / lyra / altair) — and did outcomes (landed, clean verify, total time) differ by destination? The answer must end as a ranked destination rule with deciding numbers.

One line: **in the wave, did any row land better by leaving its git seat, or is stayed-on-git the measured default?**

## Method

### Row sets and time fields

- **Wave slice (tier M, measured this run):** every commit with committer time in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (BASE and filing-probe instants from the brief), read as `git log --format=%cI%x09%s --since=2026-12-14T04:02:36Z --until=2026-12-14T06:55:57Z` on this branch. Fields: `burst agent gitN` seat from the subject, committer instant (= landed instant proxy, offset converted to UTC), row id in the subject, creation instant decoded from the row id (`t_YYMMDDHHMMSS`, tier D). Derived leg: creation->landed minutes. Quartiles are `statistics.quantiles(..., n=4, method='exclusive')` — named because the exclusive/inclusive choice moves git1-9 p75 by ~150 min on n=26. Claim/READY instants are not in this clone: those legs are NIC for git seats too, and no claim->READY median is computed.
- **Pre-wave baseline (tier B, cited, not re-measured):** the landed destination-match study's n=8 routed rows (claims ~03:35:40Z and earlier) and the descendant studies' routed sets (git19 wave286 landings 00:10:24–01:14:38Z; git35 set B claims 02:33:49–02:40:31Z; git15 engine_helper2 landed 03:54:05Z). These fall before BASE, so they are the comparison cohort, not the wave slice.
- **Bands:** destination bands = {git seats (stayed), forge, gemini_paid, engine_helper2, sirius, rigel, lyra, altair}. Git-seat sub-bands git1-9 / git10-29 / git30-50, because seat number proxies filing cohort in this wave (round rows vs backlog landing studies) — a confound named in Findings, not hidden.

### Outcome fields

Landed (commit exists / LANDED instant cited), clean (no VERIFY-FIX or CODEX-VERIFY FAIL cited), FIX rate (wave: subject contains FIX — a lower-bound proxy, per git35 set A), creation->landed minutes (tier M/D where computable; tier B single values quoted as singles, never pooled into a median).

## Results table (per destination)

| Destination | Wave n landed (tier M) | Pre-wave cited n landed / cleaned | Creation->landed (min) | Verify / FIX outcome |
|---|---|---|---|---|
| git seats (stayed) | **70** on 50 seats (of 76 window commits; 6 Feed) | git19 window: 0/71 git-assigned landed by 01:17Z filing | median 927.5, p25 57.9, p75 1010.2, range 20.6–1092.2 (n=70, bimodal — see bands below) | FIX-subject 0/70 = 0% (proxy lower bound; hub-side FIX notes invisible in clone) |
| forge | 0 measured in clone | git19: 1 landed clean 2026-12-14T01:14:38Z + 1 claimed 01:14:49Z pending; git35: 4 routings, 1 VERIFY-FIX | NIC | 1 of 7 cited forge rows VERIFY-FIX (git35 set B #1, git32->forge) |
| gemini_paid | 0 measured in clone | git42->gemini_paid landed 2026-12-14T03:50:59Z (git15 cite); git35: landed 02:40:55Z | NIC | no verify failure cited (n=2 landed points) |
| engine_helper2 | 0 measured in clone | git15 n=1 landed 2026-12-14T03:54:05Z, tail 504 s | total 57915 s single (creation->routed 57411 s dominates) | no verify failure cited (n=1) |
| sirius | 0 measured in clone | git19: 1 landed 2026-12-14T00:10:24Z, no verify fail cited | NIC | clean (n=1) |
| rigel | 0 measured in clone | git19: 1 landed 2026-12-14T00:25:15Z then **CODEX-VERIFY FAIL** | NIC | **failed verify (n=1, 1/1 landed rigel rows)** |
| lyra | 0 measured in clone | git19: 1 landed 2026-12-14T00:43:08Z, no verify fail cited | NIC | clean (n=1) |
| altair | 0 measured in clone | git19: 1 routed, no LANDED cited by filing | NIC | pending / unknown (n=1 routed, 0 landed) |

### Git-seat sub-bands (wave, tier M/D, creation->landed minutes, exclusive quartiles)

| Band | n landings | Median | p25 | p75 | Min–max |
|---|---:|---:|---:|---:|---|
| git1-9 | 26 | 55.1 | 35.1 | 985.0 | 20.6–1063.0 |
| git10-29 | 23 | 893.0 | 204.4 | 985.9 | 20.7–1039.0 |
| git30-50 | 21 | 1014.9 | 979.6 | 1075.5 | 58.4–1092.2 |

Per-seat wave landings: 50 seats, median 1 landing/seat, max 4 (git2, git4); 39 seats x1, 4 x2, 5 x3, 2 x4. Window commit cadence: median gap 0.17 min between consecutive commits (p75 ~0.52 min) — the wave landed in bursts. 30-min UTC buckets: 04:00 1, 04:30 32, 05:00 28, 05:30 6, 06:00 7, 06:30 2 (total 76).

### Findings (deciding numbers)

1. **The wave landed on git seats, full stop.** 70/70 burst landings in [04:02:36Z, 06:55:57Z] name a `burst agent gitN` seat; 0/76 commit subjects name forge, gemini_paid, engine_helper2, sirius, rigel, lyra or altair. The brief's "70 git landings since BASE" (reader+checker verified, tier B) equals the tier-M count exactly — the two independent reads agree. Whatever routed-away landings happened hub-side in the wave are unscanned here (Limits), but nothing in this clone evidences one.
2. **Seat band does not explain total time; filing cohort does.** git1-9 median creation->landed is 55.1 min vs git30-50 median 1014.9 min — an 18.4x gap. But git1-9's p75 is 985.0 min, i.e. its band is bimodal: fast round-49 rows created minutes before landing, plus backlog landing studies created ~16-18 h earlier. Total time is set by when the row was filed (wave290-295 landing studies filed 2026-12-13 midday), not by which seat landed it. A destination rule keyed on seat band would be keying on the confound.
3. **Pre-wave routed destinations mostly landed clean, one did not.** Pooled across the two distinct pre-wave windows (not merged into one rate): git19 wave286 — 4/6 routed landed, 3 clean, rigel landed then CODEX-VERIFY FAIL; git35 set B — 7 routings 02:33–02:42Z, forge 4 (1 VERIFY-FIX), gemini_paid 2, engine_helper2 1. No destination except rigel carries a cited verify failure as its only evidence, and rigel's single landed row failed (1/1 = 100%, n=1 — a point, not a rate).
4. **Routing's own tail is fast; the wait before routing dominates.** The one fully timed routed row (git15->engine_helper2, landed 03:54:05Z) took 504 s routed-claim->LANDED but 57411 s creation->routed-claim (113.9x the tail; the tail is 0.9% of the 57915 s total) vs the one fully timed stayed row's 9376 s. Break-even (git15): routing wins only when creation->routed < ~8872 s. In the wave, staying put produced median 927.5 min creation->landed — so the wave's backlog rows (git30-50 median 1014.9 min) would have needed routing within ~2.5 h of creation to beat staying; filed 16-18 h ahead, no destination on offer fixes that leg.
5. **Clean-landing quality in the wave (git proxy) is at least as good as the pre-wave routed record.** Wave git landings: 0/70 FIX-subject commits (0%) vs git35 set A all-time proxy 24/1963 = 1.2% FIX-message and 106/1998 distinct ids = 5.3% renewal. Both are lower bounds (hub FIX notes invisible), but the direction is the same: the wave's git-seat landings show no elevated rework signal.

## Ranked destination rule (with deciding numbers)

1. **Default every wave row to its stayed git seat.** Deciding numbers: 70/70 measured wave landings on git seats (50 seats, tier M, matching the brief's 70); 0/70 FIX-subject; no measured wave landing on any other destination exists in this clone. Routing away is the exception that must bring its own cited instant (destination-match rule, restated with wave evidence).
2. **Route a stale row only to a destination whose last cited landing was clean, and never to rigel until its CODEX-VERIFY FAIL clears.** Deciding numbers: rigel 1/1 landed-then-failed (2026-12-14T00:25:15Z); forge/sirius/lyra/gemini_paid/engine_helper2 each have >=1 cited clean landing (01:14:38Z, 00:10:24Z, 00:43:08Z, 03:50:59Z, 03:54:05Z) and forge alone carries a VERIFY-FIX (1 of 4 git35 routings, git32->forge 02:38:30Z). Small n everywhere — these are admission gates, not rates.
3. **Route early or not at all: require expected creation->routed < ~8872 s (git15 break-even) before routing counts as a win.** Deciding numbers: routed tail 504 s vs creation->routed 57411 s (113.9x; the tail is 0.9% of total); wave backlog median creation->landed 1014.9 min (git30-50) means a late route merely renames the wait. A route decision taken >~2.5 h after creation must be justified on capacity (seat dead/blocked), never on speed.
4. **Do not rank destinations by seat band or by wave total time.** Deciding numbers: git1-9 vs git30-50 median gap 55.1 vs 1014.9 min is a filing-cohort artefact (git1-9 own p75 = 985.0 min proves bimodality inside one band). Any census that reports per-destination medians without creation-cohort bands will manufacture a fake "fast seat" effect.
5. **Make the wave's non-git outcome countable before ranking non-git destinations against git seats.** Deciding numbers: wave non-git landed n measured in clone = 0 for every non-git band, while hub lanes may have landed rows this clone cannot see. Until the lander posts a counted note keyed by destination (git35 rank-1 recipe: `VERIFY-FIX <destination> <failing_test>`), "git seats won the wave" is a clone-visible statement, and the honest unscanned scope below stands.

## Limits and unscanned scope

1. **No board ledger in this clone.** Claim/READY/SEEN instants are NIC for every band; only landed instants (git committer time, tier M) and row-id-decode creation (tier D) are measured this run. Route->claim, claim->READY and READY->LANDED medians are not computed and not estimated.
2. **Wave non-git landings are unscanned, not proven zero.** 0 subjects naming a non-git destination in 76 window commits proves nothing landed *as a clone-visible burst commit* under those names; non-git agents do not appear as `burst agent gitN` (git35 set A note). Hub-side routed landings in the wave, if any, are outside this clone and outside this study. The claim is scoped exactly: measured-in-clone = 0, hub truth = NIC.
3. **FIX rate is a proxy lower bound.** 0/70 FIX-subject commits undercounts hub-side FIX notes and re-lands without a second commit (git35 set A: 1.2% message vs 5.3% renewal all-time). No wave verify rate is asserted.
4. **Pre-wave cited rows are tier B and small-n.** git19 (n=6 routed), git35 set B (n=7), git15 (n=1 timed) and destination-match (n=8) are brief-relayed or study-relayed instants; the git19 and git35 windows are distinct and are never pooled into one rate. Rigel's 1/1 fail and altair's 0/1 landed are points, not rates.
5. **Creation->landed for git seats mixes row families.** Round plan rows, backlog landing studies and fill studies share the window; the overall median 927.5 min is reported with sub-bands and bimodality flagged, per Finding 2. Row-family split inside bands is unscanned here.
6. **Out of scope (sibling seats own):** claim-burst synchrony 04:13:56–04:14:52Z (git40), READY->LANDED latency distribution (git35 fillB), per-seat landed counts as a distribution study (git37 fillB — counts here are the destination/incidence view only), score-band latency (git45 fillB). No engine/bot code, keys or account ids read or changed; only this study file.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372), BASE 2026-12-14T04:02:36Z, 70 git landings, probe 2026-12-14T06:55:57Z | 2026-12-14 | row t_261214065728e69a8d (prompt-supplied) | Wave window, 70-landing count cross-check |
| S2 | `studies/git42-routing-destination-match-1214.md` (fill1 cycle370, committed 2026-12-14T04:42:57Z) | 2026-12-14 | n=8 routed rows, forge 4 / gemini_paid 3 / engine_helper2 1 / others 0 | Pre-wave baseline and destination bands |
| S3 | `studies/git19-wave286-routing-tail-1214.md` (fill1 cycle357) | 2026-12-14 | sirius landed 00:10:24Z, rigel FAIL 00:25:15Z, forge 01:14:38Z, lyra 00:43:08Z; 71 git-assigned 0 landed | Pre-wave per-destination outcomes |
| S4 | `studies/git15-routed-row-total-time-1214.md` (fill1 cycle371) | 2026-12-14 | engine_helper2 tail 504 s, total 57915 s; gemini_paid landed 03:50:59Z; break-even ~8872 s | Routed-tail vs queue-wait deciding numbers |
| S5 | `studies/git35-verify-fix-rate-1214.md` (fill3 cycle364) | 2026-12-14 | set B n=7 routings 02:33–02:42Z, forge VERIFY-FIX 1; set A proxy 1.2% / 5.3% | Verify/FIX rates and proxy limits |
| S6 | Git history measured this run (`git log` 2026-12-14T04:02:36Z–06:55:57Z) | 2026-12-14 | 76 commits, 70 burst-agent landings, 50 seats, 0 FIX-subject, 0 non-git-named subjects | All wave-slice numbers (tier M) |
| S7 | Row-id decode convention `t_YYMMDDHHMMSS` UTC | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` (also destination-match S8) | Creation instants for creation->landed legs |

Dated sources: S1-S7 = 7 sources, all 2026-12-14 except the flagged decode convention (2026-12-10, inside the 60-day tool window).

## Ranked destination rule (restated, single line)

Keep wave rows on their git seat by default (70/70 measured wave landings, 0% FIX-subject proxy); route a stale row early (creation->routed < ~8872 s) only to a destination with a cited clean landing — never rigel until its 2026-12-14T00:25:15Z verify fail clears — and never rank destinations by seat band, whose 55.1 vs 1014.9 min median gap is a filing-cohort artefact.
