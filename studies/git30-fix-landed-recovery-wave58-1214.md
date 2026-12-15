# git30 fix-landed-recovery-wave58 1214: FIX->LANDED recovery on wave-58 — primary cohort censored (0 rows priced in-clone for the 7 refill seats, unscanned not zero), intervening single git24 land priced as sensitivity only (0/1 location-scoped, naive also 0/1, ceiling 2188 s point, carrier->hub stamp lag 124 s point), middle legs NIC

Study date: 2026-12-15

Slug: `git30-fix-landed-recovery-wave58-1214` · Seat: git30 · This row: `t_261215024757fa3e2b`
(SL-GOAL fill7 cycle479; filed 2026-12-15T02:47:57Z by row-id decode, tier D) · Scope: of
the wave-58 cohort at the cycle479 probe (tier B, this brief, 2026-12-15: seven seats git22,23,
25,26,28,29,30 emptied by routing-out/lease-expiry with no git landing since BASE,
limit100-verified; probe claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,
40,42; zero-open exactly git22,23,25,26,28,29,30; blocked15 rows / 14 seats HELP originals git1,2,
9,10,13,14,16,19,21,24,27,34,40,42, cite do not edit; scoped landed >=2009, 1 new since
2026-12-15T02:37:43Z: git24 2026-12-15T02:45:49Z, seat still covered as quoted), which landings
came back from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is measurable
in-clone while per-row hub seconds are not, and which single rule a lead should apply at the next
wave so a censored-looking refill wave is not misread either way. The brief empties the 7 seats
above by routing-out/lease-expiry "with no git landing since BASE" (tier B) and names **zero
landed rows on those seats, no hub window start-end pair and no proofs line** for wave-58, so the
primary landed set is NIC in full at this freeze; the one landing it does name (git24, in the
scoped-floor note) is priced below as an n=1 sensitivity only, never assigned to the wave-58 label.

Unlike a subject-named wave, 0 of 2,724 commit subjects in HEAD ancestry at freeze `535812e`
match `wave58`, `wave-58`, `cycle479` or `t_2612150247` (tier M; `--all` at measurement was
3,274 commits / 0 matches, a ref set that moves as sibling burst refs land — HEAD ancestry does
not) — wave-58 is the hub pass label (tier B). The
primary cohort is therefore **censored**, not priced from a carrier train: there is no train to
seat-match, because on the brief's own definition the 7 seats landed nothing since BASE. The
single in-clone landing between the wave-57 train and the wave-60 train (git24, tier M) is
scannable and is priced as a sensitivity set, with the carrier and hub clocks never pooled: DECIDED
below.

Gap-only vs siblings (cite landed rows, do not duplicate): git29 wave58 (`fix-to-landed-wave58`)
owns the FIX->READY->LANDED path legs for this cohort (in flight at this freeze, no wave58 file
in this clone); git22 claimed-to-land cycle time, git23 verdict ordering, git25 seat pace, git26
squash share and git28 claim age own those facets on the same probe. This file owns only the
recovery classification (what can and cannot be priced, own-row markers on the one scannable
intervening landing, naming/ref closure) and the carrier-vs-hub clock boundary. Landed
predecessors that own the shared legs: git33 wave57 (`studies/git33-fix-landed-recovery-wave57-1214.md`,
2026-12-15) and git36 wave57 (`studies/git36-fix-to-landed-wave57-1214.md`, 2026-12-15) for the
predecessor pass, git36 wave60 (`studies/git36-fix-to-landed-wave60-1214.md`, 2026-12-15) for the
successor pass and its explicit refusal to price the git24 single as a wave, git30 wave55
(`studies/git30-fix-landed-recovery-wave55-1214.md`, 2026-12-15) for the last two-layer carrier,
git30 wave50 (`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15) for the censored
posture this wave repeats.

FILES: studies/git30-fix-landed-recovery-wave58-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave58-1214.md` answering the
  fill7 cycle479 git30 allocation: FIX->LANDED recovery wave-58. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  censored predecessor (`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15: a refill
  brief naming no landings prices 0 rows, unscanned is not zero) and its priced predecessors
  (wave55 carrier 2026-12-15, wave57 train 2026-12-15): count a landing as a FIX recovery only
  on its own row's round-N marker (`## FIX answer` heading at line start, or
  `[burst_lander round N]` in the landing commit message / own-row evidence location), never on
  the word "fix" or on prose marker quotes; require first-parent naming closure and state the
  freeze ref state beside every `--all` count; quote carrier->hub only as a cohort bound or a
  single-row lag, never paired per row by assumed order. Gap this file fills: no file had priced
  the wave-58 probe — the first recovery allocation between the wave-57 and wave-60 passes whose
  brief names a single intervening landing (git24) instead of a train, so the primary/sensitivity
  split has to be stated or the single is either inflated into a wave or the censored primary is
  misread as 0/7 clean.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `535812e` (tier M committer
  2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z, a wave-60-cycle481 commit above the
  wave-60 train) with stdlib `datetime`/`statistics` and git reads (`%cI` normalised to UTC,
  `log --all` = 3,274 commits and HEAD ancestry = 2,724 subjects at measurement): **0 subjects
  in HEAD ancestry** matching `wave58`/`wave-58`/`cycle479`/`t_2612150247` (and 0 matching
  `wave59`/`wave-59`; `--all` also read 0 at measurement — sibling burst refs fetched after the
  freeze are not HEAD ancestry and price nothing here); 0 files matching `studies/*wave58*` or
  `studies/*wave59*` (re-verified 2026-12-15). The only commit between the wave-57 Feed tip
  `59f18ce` (2026-12-15T02:39:30Z) and the wave-60 train start `3af8cc1` (2026-12-15T02:58:55Z)
  is `00e5b8f` git24 (parent `59f18ce`, 255 s after the Feed tip, 740 s after the wave-57 train
  tip `64c3f6b` 02:31:25Z, 910 s before the wave-60 train start), subject
  `SL-GOAL study git24 ready-to-land-speed-wave55 [fill8-cycle475]` naming row
  `t_261215020717ef3f15`, one `studies/*.md` file, author==committer. Sensitivity row priced:
  filed (D) 2026-12-15T02:07:17Z -> carrier (M) 2026-12-15T02:43:45Z, ceiling **2188 s** (n=1
  point); brief hub stamp (B) 2026-12-15T02:45:49Z is +124 s after the carrier, +2312 s after
  filing. Marker scan of its landed file + commit message (three definitions + heading +
  own-id scope): bracket lines 0, loose substring 0, `## FIX answer` substring 0, heading at
  line start 0, own-id + marker lines 0 (own-id lines total 4, none with a marker), commit
  message bracket marker 0 — location-scoped **and** naive both 0/1. Naming for its row id:
  `--all` / first-parent `origin/main` / `HEAD` message grep each 1; file-touch `--all` 1;
  **0** `origin/burst/<row>` and 0 local-burst refs for the row (over 150 `origin/burst/*` refs
  existed for other rows at measurement, so the namespace is live and the absence is per-row) — the orig layer is NIC
  for the sensitivity row. My own row `t_261215024757fa3e2b` decodes filed 2026-12-15T02:47:57Z
  (tier D) — 128 s after the tier-B git24 stamp, 252 s after its carrier squash — i.e. this row
  is a cycle479 refill of the emptied git30 seat, not a wave-58 landing. Per-row hub
  READY/FIX/LANDED seconds remain NIC (`burst/supervisor.py:102-106` `notes_of` drops the
  event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-58 row set twice, stated separately — tier-B probe set (7 refill
  seats, 0 named landings on them, probe/floor/doubles/blocked) and tier-M clone set (0 wave58
  subjects/files, the single intervening git24 commit in train position) — and DECIDE the
  pricing rule that keeps them unpooled (primary censored, sensitivity n=1); (2) decode the
  sensitivity filing, compute its ceiling (point, never a median) and its single lag; (3)
  own-row FIX-marker scan (three definitions + location scope) and naming/ref counts on the
  sensitivity row, and re-run the absence falsifiers for the primary cohort; (4) place wave-58
  on the scoped-floor ladder (>=1960 wave55 -> >=2008 wave57 -> >=2009 wave58 -> >=2034 wave60)
  and probe ladder without reconciling snapshot deltas inventively across briefs; (5) price
  against the measured predecessor/successor series (wave57 train, wave60 train, wave55 carrier,
  wave38 last priced non-zero) and dated leg scales without pooling tiers or cohorts into a
  fleet rate; (6) score the ranked recipe; (7) state limits/unscanned scope; (8) checker
  sub-agent runs the brief CHECK, freshness and the full suite; (9) restore `opencode.json`
  and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates (points labelled as
  points where n<5); ranked recipe with deciding numbers and a named winner; limits/unscanned
  scope stated (primary NIC, sensitivity assigned-to-wave58 rejected, window unscanned, no
  invented leg); freshness exit 0 at reference 2026-12-15; only this file in the committed
  diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-58 at the cycle479 probe on 2026-12-15 (tier B: 7 seats git22,23,25,26,28,29,30 emptied
by routing-out/lease-expiry with no git landing since BASE; probe claimed42/todo1/blocked15;
scoped landed >=2009 with 1 new since 2026-12-15T02:37:43Z, git24 stamped
2026-12-15T02:45:49Z), which landings came back from a FIX, what did the recovery path cost, how
much of the FIX->LANDED leg is measurable in-clone while per-row hub seconds are not, and which
single rule should a lead apply at the next wave so a refill wave naming a single intervening
landing is neither inflated into a priced train nor misread as a clean 0/7?

One-line answer: **wave-58's primary cohort is censored, not clean: the brief itself says the
7 seats landed nothing since BASE, and at HEAD `535812e` (2026-12-15T03:44:05Z, tier M) 0/2,724
HEAD-ancestry subjects match `wave58`/`cycle479`/`t_2612150247` and 0 wave58 study files exist
in the HEAD tree, so 0 rows are
priced for the primary cohort and any "0/7 FIX" quote would be unscanned, not zero. The one
landing the brief names — git24, the only commit between the wave-57 Feed tip and the wave-60
train — is priced as an n=1 sensitivity: filed 2026-12-15T02:07:17Z (D) -> carrier `00e5b8f`
2026-12-15T02:43:45Z (M), ceiling 2188 s point, location-scoped and naive own-row scans both
0/1 (0 lines under every definition), naming 1/1/1 with the orig layer NIC (0 refs), and a
single carrier->hub-stamp lag of 124 s to the brief's 2026-12-15T02:45:49Z stamp. DECIDED:
price wave-58 as censored primary (0 priced / 7 refill seats unscanned as landings) plus the
git24 sensitivity stated as a sensitivity, never assigned to the wave-58 label, never quoted as
a wave rate or median; middle legs READY->FIX->re-READY stay NIC (ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `535812e` (committer 2026-12-14T22:44:05-05:00 =
  2026-12-15T03:44:05Z, a cycle481 wave-60 study commit above the wave-60 train tip
  `0e65fc7`). Committer offsets are -05:00 in the train commits; all git times below are
  converted to UTC. Commit times are never relabelled as hub times, and no freeze-time carrier
  train is claimed for wave-58 (contrast wave55/wave57, whose briefs named trains in flight).
- **Set W58-B — wave-58 probe/refill set (tier B only, n=7 seats, 0 named landed rows on those
  seats, 2026-12-15).** The brief names the 7 zero-open seats (git22,23,25,26,28,29,30) emptied
  by routing-out/lease-expiry with no git landing since BASE (limit100-verified); probe
  claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; blocked15 rows /
  14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) HELP originals cited, never edited, never
  counted as wave-58 landings; scoped landed >=2009 with 1 new since 2026-12-15T02:37:43Z —
  git24 at 2026-12-15T02:45:49Z, "seat still covered" as quoted (mechanism unstated, unscanned;
  priced only as the sensitivity split below). No hub window start-end pair, no per-row row-id
  list for the 7 seats and no proofs line are given. In-clone falsifiers at HEAD `535812e`
  (recomputed 2026-12-15): 0/2,724 HEAD-ancestry subjects match `wave58`, `wave-58`, `cycle479` or
  `t_2612150247` (`--all` 3,274/0 at measurement, ref set since moved by sibling burst refs —
  not HEAD ancestry); 0 matching `wave59`/`wave-59`; 0 `studies/*wave58*` and 0 `studies/*wave59*`
  files. Time fields `t(filed)`, `t(claimed)`, `t(FIX)`, `t(re-READY)`, `t(squash)`,
  `t(hub LANDED)` are unavailable for every wave-58 primary row; per-row hub seconds are NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15; claim
  POST stamps nothing, `burst/supervisor.py:93-94`). This row itself, `t_261215024757fa3e2b`
  filed 2026-12-15T02:47:57Z (tier D), 128 s after the tier-B git24 stamp, is a cycle479 refill
  of the emptied git30 seat and is not a wave-58 landing.
- **Set W58-S — intervening single sensitivity (tier M + B, n=1 row, priced as sensitivity
  only).** The contiguous position between the wave-57 train and the wave-60 train in this
  clone's ancestry is a single commit: `00e5b8f` git24 (parent = Feed tip `59f18ce`
  2026-12-15T02:39:30Z), subject naming row `t_261215020717ef3f15`, landing exactly one
  `studies/*.md` file (`studies/git24-ready-to-land-speed-wave55-1214.md`), author==committer,
  first-parent ancestor of HEAD. Its subject tag is cycle475/wave55 (tier M) — the carrier row
  is a wave-55-cycle475 refill row (filed 2026-12-15T02:07:17Z, tier D, inside wave-57's
  youngest filing cluster) whose landing the cycle479 brief stamps at 2026-12-15T02:45:49Z
  (tier B) in its scoped-floor note. **DECIDED:** the row is priced for its ceiling, markers,
  naming and single lag, and is **never assigned to the wave-58 label** — the landed wave-60
  successor refuses that assignment (`studies/git36-fix-to-landed-wave60-1214.md`, 2026-12-15:
  "position only here, never priced" as a wave), and one row cannot carry a wave median or
  rate either way. Time fields `t(filed)` (D) and `t(squash=carrier)` (M) are computable;
  `t(claimed)`, `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` per row are NIC except the brief's
  single git24 stamp (tier B), quoted as that row's stamp only.
- **Own-row FIX scan (tier M, three definitions + location scope):** for the sensitivity
  landed file at its carrier commit, count (a) lines containing `[burst_lander round`, (b)
  lines containing the loose substring `burst_lander round`, (c) lines containing
  `## FIX answer`, (d) lines starting with the heading `## FIX answer`, and (e) lines carrying
  the row's own id together with a marker; plus the commit message for the bracket marker. A
  row counts as FIX-evidenced only if its landing commit message quotes
  `[burst_lander round N]`, or its landed diff carries its own round marker / FIX-answer
  heading for its own row — prose citations of the criterion do not count (the
  wave50b/wave51/wave55/wave57 lesson, all 2026-12-15). Falsifier: a second **first-parent**
  naming commit for the row id (message grep, with `--all` reported beside the freeze ref
  state); a builder-branch commit naming/touching the row is original delivery, not a recovery
  round, and is counted separately. For the primary cohort the scan cannot run: no wave-58
  landed content is in this clone, so the primary FIX set is empty by censoring, not by
  measurement (the wave50 posture, 2026-12-15).
- **Set C — measured predecessor/successor recovery cohorts (cited, tier M/Mq, never pooled
  into a fleet rate):** wave-57 train (`studies/git33-fix-landed-recovery-wave57-1214.md` +
  `studies/git36-fix-to-landed-wave57-1214.md`, 2026-12-15): 0/25 location-scoped own-row FIX,
  ceiling median 4656 s (1429-13055 s, n=25), carrier->hub bracket [148,402] s, orig refs 0/25,
  naive bracket 5/25 rows (17 lines, all prose). Wave-60 train
  (`studies/git36-fix-to-landed-wave60-1214.md`, 2026-12-15): 0/25 at the squash layer
  (0/2 on the orig layer where a ref survives), ceiling median 1854 s (1157-1921 s, n=25),
  squash->hub-start bracket [147,204] s, orig refs 2/25, naive bracket 3/25 rows (7 lines).
  Wave55 carrier (`studies/git30-fix-landed-recovery-wave55-1214.md`, 2026-12-15): 0/8
  location-scoped, ceiling median 1283 s (1270-1286 s, n=8), carrier->hub-start lag [109,124] s,
  orig refs 8/8, naive 2/8 rows (6 lines). Wave50b train
  (`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15): 0/10, ceiling median 5485 s. Wave-38
  (`studies/git4-fix-to-landed-wave38-1214.md`, 2026-12-14): 1/5 evidenced (kit 1/2, study 0/3) —
  the most recent priced non-zero wave in this series; ceiling median 7524 s, bracket [141,163] s.
  Wave-50 censored form (`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15): 0 rows
  priced on a refill brief naming no landings — the direct posture precedent for W58-B.
- **Set L — dated leg scales (method, cited, never interpolated onto either W58 set):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s
  (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s), form changes 7/7
  PASS vs identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** clock source (tier B brief stamp/probe vs tier M carrier commit vs tier D filing);
  cohort status (primary censored n=0 priced vs sensitivity n=1 priced vs predecessor/successor
  trains n=25); delivery form (sensitivity row is 1 study `.md`; primary form unscanned);
  own-row FIX evidence (marker vs none-evidenced vs unscannable-by-censoring — stated per set,
  never merged); naming scope (`--all` vs first-parent `origin/main` vs HEAD, with ref state:
  sensitivity orig refs absent 0/1); scoped-floor step (>=1960 wave55 -> >=2008 wave57 ->
  >=2009 wave58 -> >=2034 wave60 — stated snapshots, cross-brief deltas unscanned); probe mix
  (claimed/todo/blocked snapshots at unscanned instants). Every rate states its denominator;
  a band with n < 5 is a count or a point, never a headline, never a median.

## Results table (n + medians/rates)

### Table 1 — Sensitivity single (the only scannable intervening landing; tier M/D, stamp tier B)

| Seat · row id | Filed (D) | Carrier squash (M) | Ceiling filed->carrier | Own-row FIX marker (location-scoped) | Naming msg `--all`/fp/HEAD (file-touch --all) |
|---|---|---|---:|---|---:|
| git24 · `t_261215020717ef3f15` | 2026-12-15 02:07:17Z | `00e5b8f` 02:43:45Z | 2188 s (point, n=1) | none (naive also none: 0 lines all definitions) | 1 / 1 / 1 (1) |

Brief stamp (tier B) for this row: 2026-12-15T02:45:49Z — +124 s after the carrier squash,
+2312 s after filing (single-row lag, point). Orig refs for the row: 0 by both namespaces
(over 150 `origin/burst/*` refs existed for other rows at measurement). This row is **not** assigned to wave-58
(DECIDED, Method); it is the sensitivity set W58-S.

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->carrier | Range | Evidenced recoveries (location-scoped) | Landing status |
|---|---:|---:|---|---:|---|
| Wave-58 primary, 7 refill seats (tier B/M falsifiers) | 7 seats / **0 rows priced** | — (unscanned) | — | **unscanned, not 0/7** (scan cannot run: no landed content in clone) | by brief definition no git landing since BASE on these seats |
| W58-S sensitivity single git24 (this file, tier M/D) | 1 | — (2188 s point, never a median) | point | **0/1** (lower bound, squash layer only; naive 0/1, 0 lines) | on fp `origin/main`; hub pairing NIC except brief stamp |
| Naive scan on same sensitivity file | 1 | — | — | 0/1 rows, 0 lines (every definition) | same file, no prose hits to scope out |
| Wave-57 predecessor train (cited, 2026-12-15) | 25 | 4656 s (77.6 min) | 1429-13055 s | 0/25 (17 bracket lines scoped out) | bracket [148,402] s; orig refs 0/25 |
| Wave-60 successor train (cited, 2026-12-15) | 25 | 1854 s (30.9 min) | 1157-1921 s | 0/25 squash (0/2 orig) | bracket [147,204] s to hub start; orig refs 2/25 |
| Wave55 predecessor carrier (cited, 2026-12-15) | 8 | 1283 s (21.4 min) | 1270-1286 s | 0/8 (6 bracket lines scoped out) | lag [109,124] s; orig refs 8/8 |
| Wave50b predecessor train (cited, 2026-12-15) | 10 | 5485 s (91.4 min) | 2202-8553 s | 0/10 (16 lines scoped out) | 10/10 priced train |
| Wave-38 cohort (cited, 2026-12-14) | 5 | ceiling 7524 s | 5534-9251 s | 1/5 (kit 1/2, study 0/3) | bracket [141,163] s; last priced non-zero |
| Wave-58 refill, this row (tier D vs B) | 1 | filed 128 s after git24 brief stamp | point (tier D vs B) | — | this row, 252 s after sensitivity squash |

Deciding numbers:

- **The primary denominator is 0 priced rows, not 7 seats — quoting 0/7 converts censoring
  into a clean verdict.** The brief defines the 7 seats by "no git landing since BASE" (tier B,
  2026-12-15), and the clone agrees: 0/2,724 HEAD-ancestry subjects at freeze match
  `wave58`/`cycle479`/`t_2612150247` (the `--all` ref set also read 0 at measurement),
  0 wave58/wave59 study files exist at HEAD `535812e` (recomputed this run). There is no landed
  content to scan and no carrier clock to price, so the FIX set is empty by censoring — the
  wave-50 posture (2026-12-15) repeating exactly, with one difference priced next: this brief
  does name a landing (git24, in the floor note), which wave-50's did not.
- **The sensitivity single is scannable clean under every definition — and is still only n=1,
  squash-layer, point-valued.** Location-scoped 0/1 and naive 0/1 on the same file: 0 bracket
  lines, 0 loose lines, 0 `## FIX answer` lines, 0 headings at line start, 0 own-id+marker
  lines (4 own-id lines, none carrying a marker), 0 commit-message markers. Contrast the priced
  trains, where the naive scan invents rows (wave57 5/25 rows / 17 bracket lines; wave60 3/25 /
  7 lines; wave55 2/8 / 6 lines — every hit prose in a FIX-subject file): git24's file is a
  ready-to-land-speed study, not a FIX-subject study, so it carries no prose quotes to scope
  out. The trap count on this file is 0 by both definitions; the bound is still a lower bound
  (orig layer NIC, next bullet) and n=1 proves no wave rate.
- **Ceiling 2188 s is one row's queue age, and its distance to the dated FIX legs is the trap
  to refuse.** Filed 2026-12-15T02:07:17Z (a cycle475 refill filing, inside wave-57's youngest
  cluster) -> carrier 2026-12-15T02:43:45Z = 2188 s, with no FIX event evidenced on the row.
  The dated scales are FIX->LANDED 1603 s (n=4) and FIX->READY 1274 s (n=13), both 2026-12-14 —
  585 s and 914 s from this point, on different clocks (hub FIX event vs filing decode) over
  different cohorts. Quoting 2188 s as a recovery leg, or as a wave-58 median, would price
  queue age as rework on n=1; the predecessor trains make the same point at scale (wave-57
  1429-13055 s at constant 0/25; wave-60 1157-1921 s at constant 0/25).
- **The two clocks meet at one named row only: lag 124 s, a point beside the predecessor
  brackets.** Carrier `00e5b8f` 2026-12-15T02:43:45Z (tier M) -> brief stamp
  2026-12-15T02:45:49Z (tier B) = 124 s for this single seat+row-matched landing (the commit
  subject names the row id the brief counts in its floor note). Beside the cited cohort
  brackets — wave55 lag [109,124] s, wave53 [126,157] s, wave38 [141,163] s, wave57 [148,402] s,
  wave60 [147,204] s to hub start (all 2026-12-14/15) — 124 s sits at the wave55 upper edge and
  below the wave57/wave60 minima, i.e. inside the series' posting-lag scale but carrying no
  width: with no hub window there is no bracket, only this point, and no per-row pairing is
  extended to any other row.
- **Naming reads a uniform 1/1/1 here for the wave-57 reason — ref absence, stated.** Message
  grep `--all` / first-parent `origin/main` / `HEAD` each read 1 for the sensitivity row and
  file-touch `--all` reads 1 (the carrier commit only), but 0 orig-burst refs exist for the row
  by both namespaces while over 150 such refs existed for other rows at measurement
  (recomputed 2026-12-15; the ref set moves, the per-row absence does not) — the
  wave-57 clone shape (refs 0/25, `--all` uniform 1/row), not wave-55's (refs 8/8, `--all` 2/row
  on 6/8). A falsifier written as "--all = 1 proves two-layer clean" would be right here for the
  wrong reason; the robust closure is the first-parent count (1) plus the marker scan, with
  "orig layer NIC 0/1" attached. Until an orig ref for this row is fetched (if ever),
  filed->orig and orig-vs-squash identity are unscanned — this file claims neither.
- **Floors: the within-brief step matches its own new-count here; cross-brief subtraction is
  still not a landing count.** Scoped ladder (tier B snapshots): >=1960 (wave55, 2026-12-15) ->
  >=2008 (wave57: stated step +48 against its own "25 new since 2026-12-15T02:28:21Z", mismatch
  unscanned in that file) -> **>=2009 (this brief: stated step +1, and the same brief quotes
  "1 new since 2026-12-15T02:37:43Z: git24", matching within the brief)** -> >=2034 (wave60:
  stated step +25 from >=2009, its own "25 new since 2026-12-15T02:57:46Z", matching within
  that brief). The in-clone position agrees with the +1: the only commit between the wave-57
  Feed tip and the wave-60 train start is git24 (255 s after the Feed tip; 910 s before the
  wave-60 train). What is **not** claimed: that >=2009 - >=2008 proves exactly one hub landing
  fleet-wide between the two probe instants — snapshots at different instants/filters are
  quoted, never subtracted into a proof (the wave57/wave60 files' caution, 2026-12-15).
- **Probe mix moves between unscanned instants; blocked seats are constant and never counted.**
  Probe (tier B): claimed17/todo23/blocked15 (wave57) -> claimed42/todo1/blocked15 (this brief)
  -> claimed16/todo9/blocked15 (wave60). The claimed42/todo1 mix at this probe is the extreme
  of the three snapshots and no per-row claim seconds are given for it, so it prices no FIX
  leg; the blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) are byte-identical
  across all three briefs, cited, never edited, never counted as wave-58 landings. Note git24
  sits in both the doubles list and the blocked HELP list at this probe while its carrier commit
  is already on first-parent `origin/main` — seat-state lists and git ancestry are different
  records, quoted separately, never merged (Limits).

## Findings

F1. **Wave-58 primary is censored: 0 rows priced, 7 refill seats unscanned as landings.** The
brief defines the cohort by the absence of a git landing on its seats since BASE (tier B), and
the clone falsifiers agree (0/2,724 HEAD-ancestry wave58/cycle479 subjects at freeze `535812e`,
0 wave58 files in its tree). Any
rate with denominator 7 ("0/7 FIX") or 1 (promoting the sensitivity single to the wave) misquotes
the record; the split quote is primary 0 priced / sensitivity 0/1 squash-layer.
F2. **The one scannable landing between the priced trains is clean under both scan definitions,
at the squash layer only.** Git24 `00e5b8f` carries 0 marker lines under the bracket, loose,
substring, heading and own-id definitions (naive = scoped = 0/1), naming 1/1/1 by every scope,
file-touch 1 — with the orig layer NIC (0 refs), so the bound is one layer shallower than
wave-55's two-layer 0/8 and equal in width to wave-57's orig-absent bound, on n=1.
F3. **No wave median or FIX leg is computable for wave-58, and the single ceiling must not be
used as one.** The only computable legs are points: filed->carrier 2188 s and carrier->brief
stamp 124 s (filed->stamp 2312 s) for one row whose subject tag belongs to cycle475/wave55.
Beside the dated scales (FIX->LANDED 1603 s n=4; FIX->READY 1274 s n=13, 2026-12-14) and the
neighbouring trains (wave57 median 4656 s at 0/25; wave60 median 1854 s at 0/25), age classifies
nothing here either.
F4. **The wave-numbering gap is now priced as far as the clone allows — and no further.**
Between wave-57 (hub 2026-12-15T02:33:53-02:35:56Z, tier B) and wave-60 (hub
2026-12-15T03:02:19-03:03:18Z, tier B) this clone contains exactly one landing commit (git24,
2026-12-15T02:43:45Z, tier M) plus the Feed tip; the wave-58/59 numbering has no hub window
priced in any landed file (git36 wave60, 2026-12-15) and 0 subjects/files here. Assigning the
git24 single to "wave-58" (or "wave-59") is therefore a label guess the evidence does not carry:
the brief quotes its stamp in a floor note, not in a wave window, and the successor file refuses
the assignment on the same record.
F5. **A uniform naming count is ref-state, again.** `--all` = fp = HEAD = 1 for the sensitivity
row because orig refs are absent for it (0/1, namespace live at measurement with over 150 refs
for other rows) — the
third ref-state shape in three consecutive priced neighbours (wave55 refs 8/8, `--all` 2/row on
6/8; wave57 refs 0/25, `--all` 1/row; wave60 refs 2/25, `--all` 2/row on exactly those 2). The
first-parent count and the marker scan are the load-bearing gauges; `--all` measures fetched
refs, never row history alone.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a refill-named recovery wave as censored primary plus named sensitivity: quote 0 rows priced / seats unscanned for the primary cohort (never 0/seats clean), price any single landing the brief names separately as an n=1 sensitivity (location-scoped markers + first-parent naming + ref state + single lag as points), and never assign the single to the wave label.** Deciding numbers: W58 primary 0 subjects /2,724 HEAD-ancestry at freeze and 0 files in the HEAD tree by the brief's own "no git landing since BASE" definition vs sensitivity git24 0/1 scoped (0/1 naive, 0 lines), ceiling 2188 s point, lag 124 s point, naming 1/1/1 with orig refs 0/1; neighbour trains wave57 0/25 and wave60 0/25 squash show why a single clean row is a point inside a clean series, not a wave verdict. Falsifiable next wave: a "0/7 FIX" quote, a wave median over n=1, or a per-row hub pairing beyond the one named stamp refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote both clocks, both scan definitions and every denominator whenever a between-trains wave is named by a floor note instead of a window: tier-B stamp/probe/floor, tier-M carrier position, naive vs location-scoped counts, and priced/unscanned denominators (here 0 priced / 7 seats / 1 sensitivity) side by side.** Deciding numbers: primary 0 priced vs sensitivity 1 priced on one probe; naive = scoped = 0/1 on git24 vs naive 5/25 (wave57) and 3/25 (wave60) on the neighbours; floor steps +48/+25-mismatch (wave57), +1/+1-match (this brief), +25/+25-match (wave60) quoted as stated snapshots, never subtracted across briefs; probe claimed42/todo1/blocked15 quoted verbatim with its instant unscanned. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: every evidenced recovery in the cited series changed form (wave-7 4/4, wave-31 2/2 in-window, wave-38's sole kit recovery; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s, 2026-12-14); dated legs FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never assigned to the sensitivity row (0 FIX events evidenced) or to the censored primary (0 rows priced). The git24 single-file study landing with 0 markers under every definition is what the no-recovery form looks like at n=1. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **State the slice, the priced layer and the freeze ref state with every recovery quote (seats named vs rows priced vs rows hub-paired; squash layer vs orig layer; refs present n/N per row).** Deciding numbers: this wave quotes four different denominators on one probe — 7 tier-B seats, 0 primary rows priced, 1 sensitivity row priced at the squash layer, 0 rows priced at the orig layer — plus a naming gauge (`--all` 1/row) whose cause is per-row ref absence (0/1 here, 0/25 wave57, 2/25 wave60, 8/8 wave55); a naked "0/1 FIX" or "wave-58 clean" without those qualifiers misprices all of them. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Assign the intervening single to wave-58, quote "0/7 FIX" for the refill seats, read the wave by subject grep, or screen it by ceiling/probe/floor.** Deciding numbers against: the brief names git24 only in a floor note with no window (and the landed wave-60 file refuses the assignment on the same record, 2026-12-15); "0/7" divides by seats that by definition landed nothing; subject grep 0/2,724 HEAD-ancestry at freeze coexists with a priced sensitivity row in-clone; the single ceiling 2188 s is a queue-age point 585-914 s from the dated FIX legs on a different clock; floor/probe snapshots move between unscanned instants (claimed42/todo1 here vs claimed17/todo23 wave57 vs claimed16/todo9 wave60, 2026-12-15). | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-58's own records: the brief
prices the cohort definition and the single stamp, the clone prices position, ceiling, markers
and closure for the one row it contains between the priced trains, and neither record pairs a
carrier clock to a hub clock beyond that one named row. Rule 2 keeps the
censoring/single/two-clock quote honest; rule 3 chooses the recovery form once a FIX is
evidenced; rule 4 keeps denominators and layers attached; rule 5 is rejected on the numbers
above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15) and no board export is committed in this clone; the claim POST
  stamps nothing (`burst/supervisor.py:93-94`). Middle legs (READY-r1 -> FIX -> re-READY-r2 ->
  hub LANDED) are NIC for the sensitivity row and unscanned for the primary cohort — stated,
  never zero, never interpolated from cited brackets ([148,402] s wave57; [147,204] s wave60
  to hub start; [109,124] s wave55 lag).
- **The wave-58 hub window is unscanned.** The brief gives no window start-end pair, no proofs
  line and no per-row stamps for the 7 seats — only the git24 stamp 2026-12-15T02:45:49Z in the
  scoped-floor note (tier B). The wave-58/59 numbering between the wave-57 and wave-60 passes
  has no hub window priced in this file or in the landed wave-60 successor
  (`studies/git36-fix-to-landed-wave60-1214.md`, 2026-12-15); any wave-58/59 hub landings
  without a coherent git train are unscanned scope, not zero.
- **The sensitivity single is never assigned to wave-58.** Git24 `00e5b8f` is priced for
  position, ceiling, markers, naming and the 124 s single lag under an explicit
  seat+row match (its subject names the row id the brief stamps), and rejected as a wave-58
  landing: the brief's wave-58 seats are git22,23,25,26,28,29,30 (git24 is not among them),
  its wave-57/wave-60 neighbours are 25-row trains, and the landed successor refuses the
  assignment. If a later hub record pairs the 2026-12-15T02:45:49Z stamp to a differently
  numbered pass, only F4's label changes; every number in Table 1 stands.
- **Carrier==hub identity is assumed only for the 124 s lag.** Whether the brief's git24 stamp
  records this exact carrier commit at a 124 s lag cannot be settled beyond the seat+row match
  stated; the lag is quoted as a single-row point under that assumption, never as a wave
  bracket (no window, no width).
- **Orig layer NIC for the sensitivity row; primary orig layer unscanned in full.** 0
  `origin/burst/<row>` and 0 local-burst refs exist for `t_261215020717ef3f15` (over 150 such
  refs existed for other rows at measurement, recomputed 2026-12-15): filed->orig, orig subjects and orig-vs-squash
  diffs cannot be priced for git24, and no orig ref exists in-clone for any primary-cohort row
  (none is named). "0/1 FIX" is therefore a squash-layer lower bound; a hub-side FIX that
  changed no visible squash form cannot be excluded — the same caveat carried by every
  predecessor in the series.
- **"Seat still covered" is unscanned.** The brief quotes "git24 ... seat still covered" with
  no definition in this clone (contrast wave-57's different still-covered set, priced as a
  sensitivity there, 2026-12-15). No coverage, routing or dedup mechanism is asserted here;
  the phrase is quoted verbatim and prices nothing.
- **Scoped-floor and probe deltas are unscanned across briefs.** >=2008 -> >=2009 -> >=2034 are
  stated snapshots at different instants/filters; the within-brief step/new-count matches
  (+1/+1 here, +25/+25 wave60, +48 vs "25 new" wave57) are quoted as stated, never subtracted
  across briefs into a fleet landing count. Probe claimed42/todo1/blocked15 has no stated
  instant. Seat-state lists (doubles including git24; blocked HELP including git24) and git
  ancestry (git24's carrier on first-parent `origin/main`) are different records, quoted
  separately and never merged.
- **Slice definition, stated.** W58 primary = the tier-B 7 zero-open refill seats at the
  cycle479 probe, priced as 0 rows. W58-S = the single intervening carrier commit in train
  position between the wave-57 and wave-60 trains. The two sets are disjoint (git24 is not one
  of the 7 seats) and never pooled into a rate, median or count.
- **Small n, one day.** Primary n=0 priced; sensitivity n=1 point. No wave-58 rate, median or
  fleet FIX figure is quoted anywhere in this file; cross-wave form splits are
  form-discipline readings, not causal estimates, and every predecessor cohort is cited per
  wave with its own denominator.
- **Sibling overlap, bounded.** Git29 wave58 owns this cohort's FIX->READY->LANDED legs (in
  flight, no wave58 file in-clone at freeze); git22/git23/git25/git26/git28 wave58 own their
  facets; git33+git36 wave57 own the predecessor pass, git36 wave60 the successor pass and the
  refusal to price the single as a wave, git30 wave55 + git29 wave55 the last two-layer train,
  git30 wave50 the censored posture — cited where they touch this question, not duplicated. The
  blocked-15/14-seat HELP originals (tier B) are cited, never edited, never counted as wave-58
  landings. Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill7 cycle479, allocation git30 fix-landed-recovery-wave58): seats git22,23,25,26,28,29,30 emptied by routing-out/lease-expiry with no git landing since BASE, limit100-verified; probe claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open exactly the 7 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=2009, 1 new since 2026-12-15T02:37:43Z: git24 2026-12-15T02:45:49Z, seat still covered as quoted; own row `t_261215024757fa3e2b` filed 2026-12-15T02:47:57Z (tier D) | 2026-12-15 | tool (row brief) | Primary cohort definition, probe mix, blocked/doubles sets, scoped floor, sensitivity stamp |
| S2 | `git log`/`git show` recomputed this run at freeze HEAD `535812e` (committer 2026-12-15T03:44:05Z): HEAD ancestry 2,724 subjects / 0 matching `wave58`/`wave-58`/`cycle479`/`t_2612150247`/`wave59`/`wave-59` (`--all` 3,274/0 at measurement; sibling burst refs since fetched are not HEAD ancestry); 0 `studies/*wave58*`/`*wave59*` files in the HEAD tree; only commit between Feed tip `59f18ce` 02:39:30Z and wave-60 train start `3af8cc1` 02:58:55Z is `00e5b8f` git24 (255 s after Feed, 910 s before train start), one studies file, author==committer, ceiling filed->carrier 2188 s (n=1 point), carrier->brief-stamp lag 124 s; own row filed 128 s after the stamp (stdlib `datetime`/`statistics`) | 2026-12-15 | tool (git measurement) | Censoring falsifiers, sensitivity identification, train position, clock split |
| S3 | Marker + naming/ref scan recomputed this run on `00e5b8f` (three definitions + headings + own-id lines + commit message, at the carrier commit): bracket 0 lines, loose 0, `## FIX answer` substring 0, headings at line start 0, own-id + marker lines 0 (own-id lines 4), commit-message bracket marker 0; naming `--all`/fp `origin/main`/HEAD 1/1/1, file-touch `--all` 1; orig refs 0 by both namespaces for the row (over 150 `origin/burst/*` refs existed for other rows at measurement) | 2026-12-15 | tool (git measurement) | Location-scoped + naive 0/1 verdict, naming/ref-state split, orig-layer NIC |
| S4 | `studies/git33-fix-landed-recovery-wave57-1214.md` (2026-12-15): predecessor pass 0/25 location-scoped own-row FIX, ceiling median 4656 s (1429-13055 s, n=25), hub bracket [148,402] s, scoped >=2008 with "25 new since 2026-12-15T02:28:21Z", probe claimed17/todo23/blocked15, orig refs 0/25 | 2026-12-15 | method | Predecessor pass, floor/probe ladder, ref-absence shape |
| S5 | `studies/git36-fix-to-landed-wave57-1214.md` (2026-12-15): predecessor train priced on squash layer 0/25, ceiling median 4656 s, orig refs absent 0/25 | 2026-12-15 | method | Predecessor leg model, squash-only bound precedent |
| S6 | `studies/git36-fix-to-landed-wave60-1214.md` (2026-12-15): successor pass 0/25 squash (0/2 orig), ceiling median 1854 s (1157-1921 s, n=25), hub bracket [147,204] s, scoped >=2034 with "25 new since 2026-12-15T02:57:46Z", probe claimed16/todo9/blocked15; git24 single `00e5b8f` 2026-12-15T02:43:45Z "position only here, never priced" as a wave; wave-58/59 numbering has no hub window priced there | 2026-12-15 | method | Successor pass, refusal-to-assign precedent, floor/probe ladder |
| S7 | `studies/git30-fix-landed-recovery-wave55-1214.md` (2026-12-15): predecessor carrier 0/8 location-scoped own-row FIX, ceiling median 1283 s (1270-1286 s, n=8), 6 bracket lines in 2/8 files scoped out, carrier->hub-start lag [109,124] s, scoped >=1960, orig refs 8/8 | 2026-12-15 | method | Two-layer bound contrast, lag scale, floor ladder |
| S8 | `studies/git30-fix-landed-recovery-wave50-1214.md` (2026-12-15): censored form — refill brief naming no landed rows priced 0 rows at its freeze, unscanned never quoted as zero, scoped >=1914 unchanged | 2026-12-15 | method | Censored-primary posture precedent for W58-B |
| S9 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): predecessor train 0/10 location-scoped own-row FIX, ceiling median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out | 2026-12-15 | method | Prose-hit exclusion origin |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s); form changes 7/7 PASS vs identical-form repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S12 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale, clock-coincidence refusal (cited, not pooled) |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S14 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S14 = 14 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the 2188 s / 124 s / 2312 s single-row
intervals, the 255 s / 740 s / 910 s position gaps, 128 s / 252 s refill lags and floor
arithmetic are ordinary stdlib `datetime`/`statistics` computations on the stated rows
(proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave58-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave58-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave58-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave58-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git30-fix-landed-recovery-wave58-1214.md` → OK (file present, checker run).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave58-1214.md` → `105` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave58-1214.md --today 2026-12-15` → exit 0: `dated=37 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 180.16s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git30-fix-landed-recovery-wave58-1214.md` only; the harness edit is restored before commit and never staged.
- DONE WHEN spot-check (checker): question, method, results table, ranked recipe with winner, limits all PASS with line evidence; 14 dated sources S1-S14 (2026-12-10 to 2026-12-15); sensitivity numbers (2188 s ceiling, 124 s lag, 0-line scans, naming 1/1/1) recomputed exact. Checker-time ref drift (sibling burst refs fetched after the freeze moving `--all`/ref totals) is bound in-text to HEAD ancestry at freeze `535812e`.
