# git33 fix-landed-recovery-wave57 1214: FIX->LANDED recovery on wave-57 — 25/25 seat-matched carrier rows priced in-clone, 0/25 location-scoped own-row FIX markers (naive scan 5/25 prose rows, 17 bracket lines), ceiling median 4656 s, hub bracket [148,402] s, middle legs NIC, orig refs absent

Study date: 2026-12-15

Slug: `git33-fix-landed-recovery-wave57-1214` · Seat: git33 · This row: `t_261215023733547f75`
(SL-GOAL fill11 cycle478; filed 2026-12-15T02:37:33Z by row-id decode, tier D) · Scope: of
the wave-57 cohort at the cycle478 probe (tier B, this brief, 2026-12-15: 25 rows landed git at
`2026-12-15T02:33:53-02:35:56Z` on seats git2, git3x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,
30,31,33,36,37,38,41,44,48, proofs PASS, "git23,25,26,28,29,30 still covered" as quoted; probe
claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git10,
17,18,31,33,36,37,38,41,44,48; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,
21,24,27,34,40,42, cite do not edit; scoped landed >=2008, 25 new since 2026-12-15T02:28:21Z),
which landings came back from a FIX, what the recovery path cost, how much of the FIX->LANDED leg
is measurable in-clone, and which single rule a lead should apply at the next wave so a recovery
is priced by the right clock and a clean-looking refill wave is not misread either way.

Unlike a subject-named wave, 0 of 3,170 commit subjects in `--all` match `wave57`, `wave-57`,
`cycle478` or `t_2612150237` (tier M at freeze) — wave-57 is the hub pass label (tier B). The
cohort is priced by **seat+row-id carrier match** (the wave-51/wave-55 method), with the carrier
and hub clocks never paired per row: DECIDED below. "Still covered" is quoted verbatim from the
brief and priced as a sensitivity set (n=19 / n=6); its mechanism is unscanned (Limits).

Gap-only vs siblings (cite landed rows, do not duplicate): git36 wave57 (`fix-to-landed-wave57`)
and git48 wave57b (`fix-to-landed-wave57b`) own the FIX->READY->LANDED path legs for this cohort
(in flight at this freeze, no wave57 file in this clone); git10 help-escape, git17/git31/git37
verdict timing, git38 verdict ordering, git18 claim age, git41/git44 seat pace own those facets.
This file owns only the recovery classification (own-row markers, naming/ref closure, form mix)
and the carrier-vs-hub clock boundary. Landed predecessors that own the shared legs: git30 wave55
(`studies/git30-fix-landed-recovery-wave55-1214.md`, 2026-12-15) and git29 wave55
(`studies/git29-fix-to-landed-wave55-1214.md`, 2026-12-15) for the predecessor pass and its orig
leg, git33 wave51 (`studies/git33-fix-landed-recovery-wave51-1214.md`, 2026-12-15) for this seat's
train + bracket method and subset sensitivity, git29 wave50b
(`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15) for the prose-hit exclusion, git33
wave46b (`studies/git33-fix-landed-recovery-wave46b-1214.md`, 2026-12-15) for the bracket scale.

FILES: studies/git33-fix-landed-recovery-wave57-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git33-fix-landed-recovery-wave57-1214.md` answering the fill11
  cycle478 git33 allocation: FIX->LANDED recovery wave-57. Done-when: question; method (row sets
  + time fields + bands); results table (n + medians/rates); ranked recipe with deciding numbers;
  limits/unscanned scope; >=5 dated citations; full suite green; only this file in the committed
  diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  wave51 (2026-12-15: two-stage train + [130,273] s bracket + subset sensitivity) and the wave55
  pair (2026-12-15: seat-matched carrier priced despite 0 subject matches; `--all` naming is
  ref/subject state, never a FIX signal in either direction): count a landing as a FIX recovery
  only on its own row's round-N marker (`## FIX answer` heading at line start, or
  `[burst_lander round N]` in the landing commit message / own-row evidence location), never on
  the word "fix" or on prose marker quotes; require first-parent naming closure and quote the
  ref state at the freeze; quote commit->hub only as a cohort bracket, never paired per row.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `59f18ce` (= `origin/main`;
  committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z, tier M) with stdlib
  `datetime`/`statistics` and git reads (`%cI` normalised to UTC, `log --all` = 3,170 commits):
  **0 subjects** matching `wave57`/`wave-57`/`cycle478`/`t_2612150237`. The seat+row-matched
  carrier train is the contiguous 25-commit first-parent segment `2655318^..64c3f6b`
  (2026-12-15T02:29:14-02:31:25Z, 131 s span, directly under the `59f18ce` Feed tip), seats
  matching the tier-B wave-57 list 25/25 rows (24 distinct seats, git3 twice on two row ids),
  author==committer 25/25; forms are 23 single-file studies landings, git2's single playbook file
  (`ccf2da1`), and git3's second row's two docs files (`826887a`) — 24 commits touch 1 file, 1
  touches 2. Ceilings filed (D) -> carrier (M): median **4656 s**, range 1429-13055 s (n=25,
  filings 2026-12-14T22:53:26Z-2026-12-15T02:07:23Z in 7 clusters); excluding the brief's quoted
  "still covered" seats git23,25,26,28,29,30 (n=19) the median is 4677 s (+21 s, +0.45%), and
  those six alone (n=6) read median 1440 s, range 1429-2043 s. Naming per row id: `--all`,
  first-parent `origin/main` and `HEAD` message grep each read **1 for 25/25**; file-touch reads
  1 for the 23 newly-created study files, and 37 / 81 all-history touches for git2's long-lived
  playbook file and git3-plan's docs files (not comparable); **0** `origin/burst/<row>` refs and
  0 local burst refs exist for the 25 row ids, 0 unreachable objects (recomputed) — the orig
  layer is NIC 25/25 at this freeze, unlike wave55's freeze where orig refs were present 8/8.
  Marker scan of each landed file + commit message (three definitions + heading + own-id scope):
  bracket lines **5/25 rows, 17 lines** (git36 5, git30 4, git48 3, git29 3, git33 2), loose
  substring 5/25 rows / 21 lines, `## FIX answer` substring 5/25 rows / 34 lines (45 union
  lines), heading at line start 0/25, own-id + marker lines 0/25, commit-message bracket marker
  0/25 — location-scoped own-row FIX evidence **0/25** (0/19 sensitivity, 0/6 still-covered set).
  Tier-B hub window 2026-12-15T02:33:53-02:35:56Z (123 s span) brackets the carrier at
  [148,402] s (148 = window start minus train tip 02:31:25Z; 402 = window end minus train start
  02:29:14Z; width 254 s = 131 s train + 123 s hub). My own row `t_261215023733547f75` decodes
  filed 2026-12-15T02:37:33Z (tier D) — 97 s after the hub window end, 368 s after the train tip,
  117 s before the freeze HEAD — i.e. this row is a post-wave-57 refill, not a wave-57 landing.
  Per-row hub READY/FIX/LANDED seconds remain NIC (`burst/supervisor.py:102-106` `notes_of`
  drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-57 row set twice, stated separately — tier-B hub set (25 named rows,
  window, proofs, "still covered" phrase, probe/floor) and tier-M carrier set (seat+row-matched
  train at freeze) — and DECIDE the pricing rule that keeps the clocks unpooled; (2) decode
  filings, compute ceilings on n=25 / n=19 / n=6 and by filing cluster and form; (3) own-row
  FIX-marker scan (three definitions + location scope) and naming counts (message grep all
  scopes, file-touch, ref presence), stating the absent orig layer honestly; (4) place wave-57
  on the scoped-floor ladder (>=1960 -> >=2008) and probe ladder without reconciling snapshot
  deltas inventively; (5) price against the measured predecessor series (wave55 carrier + orig
  legs, wave51 train + subset flip, wave38 last priced non-zero) and dated leg scales without
  pooling tiers or cohorts into a fleet rate; (6) score the ranked recipe; (7) state
  limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and the full
  suite; (9) restore `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (hub pairing NIC, orig
  layer NIC, "still covered" unscanned, no invented leg); freshness exit 0 at reference
  2026-12-15; only this file in the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-57 at the cycle478 probe on 2026-12-15 (tier B: 25 rows landed git at
`2026-12-15T02:33:53-02:35:56Z` on seats git2, git3x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,
30,31,33,36,37,38,41,44,48, proofs PASS, git23,25,26,28,29,30 "still covered" as quoted; probe
claimed17/todo23/blocked15; scoped landed >=2008), which landings came back from a FIX, what did
the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone while per-row hub
seconds (and at this freeze the orig layer) are not, and which single rule should a lead apply at
the next wave so a recovery wave named only by a hub window is priced from its carrier without
pairing clocks that were never paired?

One-line answer: **wave-57 is priced from its seat+row-matched carrier, not censored and not
hub-paired: the 25-commit train `2655318^..64c3f6b` (2026-12-15T02:29:14-02:31:25Z, tier M)
matches the tier-B rows 25/25, and the location-scoped own-row scan evidences 0/25 FIX recoveries
(naive bracket scan reads 5/25 rows / 17 lines, all prose criterion quotes in the five FIX-subject
files; message-grep naming reads 1/row in all scopes but 0 orig refs exist at this freeze, so
that `1` is ref absence, not a round-1 proof by itself); ceilings filed->carrier are
1429-13055 s, median 4656 s (n=25), 4677 s on the n=19 sensitivity excluding the quoted
"still covered" six. The tier-B hub window brackets the carrier at [148,402] s cohort-only;
middle legs READY->FIX->re-READY stay NIC 25/25 and the orig leg is NIC 25/25 (no orig refs).
DECIDED: price wave-57 recovery from the seat+row-matched carrier (location-scoped markers +
first-parent naming closure + freeze ref state), quote the tier-B window as a cohort bracket
only, and never pair a carrier clock to a hub clock per row (ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `59f18ce` (= `origin/main` and local `main`; committer
  2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z, the Feed tip directly above the train).
  Committer offsets are -05:00 in the train commits; all git times below are converted to UTC.
  Commit times are never relabelled as hub times.
- **Set W57-B — wave-57 hub set (tier B only, n=25 rows, 2026-12-15).** The brief names 25 rows
  landed git at `2026-12-15T02:33:53-02:35:56Z` (123 s span) on seats git2, git3x2, git12,14,15,
  16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48 with proofs PASS and the verbatim
  qualifier "git23,25,26,28,29,30 still covered" (mechanism unstated in the brief, unscanned;
  priced below as a sensitivity split, never asserted as a routing rule); probe
  claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open
  git10,17,18,31,33,36,37,38,41,44,48 (note: zero-open is not the landed list — git10 never
  appears in it, and several landed seats are not zero-open; the two tier-B lists are quoted,
  never merged); blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) HELP
  originals cited, never edited, never counted as wave-57 landings; scoped landed >=2008 with
  25 new since 2026-12-15T02:28:21Z (53 s before the train start, 332 s before the hub start).
  No per-row hub LANDED seconds are given; the seat list order is not stated to be landing order.
- **Set W57-M — wave-57 carrier set (tier M, n=25 rows, priced DECIDED).** The contiguous
  first-parent train `2655318^..64c3f6b` at freeze `59f18ce`: `2655318` git3 (seat-wave43 pace)
  first, then git37, git44, git31, git18, git38, git36, git48, git17, git41, git33, git12, git15,
  git16, git14, git2, git3 (`826887a`, SL-PLAN round 54 — git3's second row), git22, git21, git28,
  git29, git26, git23, git30, `64c3f6b` git25 last (2026-12-15T02:29:14-02:31:25Z, 131 s span),
  subjects naming row ids filed 2026-12-14T22:53:26Z-2026-12-15T02:07:23Z, each row's subject
  parsed for seat + row id (25/25 match the tier-B list, git3 on two distinct row ids), all 25
  ancestors of HEAD/`origin/main` on first-parent, author==committer 25/25, naming count 1 per
  row id in every message-grep scope. Its subjects name earlier slug waves (wave43/49/51/52/54/55,
  cycles 458-475) because the carrier rows are those studies' rows whose seats the wave-57 brief
  names as emptied — the wave number is the hub pass label (tier B), the slug/cycle tags are the
  row filing batches (tier M), and the two are never merged into one clock. **DECIDED:** recovery
  classification is priced from this carrier (content + closure are in-clone facts); the hub
  window is quoted as a cohort bracket only, and carrier==hub identity is assumed only for the
  [148,402] s bracket, stated as such. Time fields `t(filed)` (D), `t(squash=carrier)` (M) are
  computable 25/25; `t(claimed)`, `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` are NIC per row
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15; claim POST
  stamps nothing, `burst/supervisor.py:93-94`). The orig layer (`t(orig)`, orig-vs-squash diff)
  is also NIC at this freeze: 0 `origin/burst/<row>` refs for the 25 ids and 0 unreachable
  objects (tier M, this run) — contrast wave55's freeze, where all 8 orig refs were present;
  the git36/git48 wave57 siblings own the path legs if their clones carry the refs. This row
  itself, `t_261215023733547f75` filed 2026-12-15T02:37:33Z (tier D), 97 s after the tier-B
  window end, is a cycle478 refill of the emptied git33 seat and is not a wave-57 landing.
- **Sensitivity sets (tier B phrase, tier M priced):** W57-X = W57 minus the six quoted
  "still covered" seats git23,25,26,28,29,30 (n=19 rows); W57-C = those six rows (n=6). The
  brief does not define "still covered", so DECIDED: both splits are quoted wherever they move a
  number, and no routing or coverage mechanism is asserted.
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed file at its
  carrier commit, count (a) lines containing `[burst_lander round`, (b) lines containing the
  loose substring `burst_lander round`, (c) lines containing `## FIX answer`, (d) lines starting
  with the heading `## FIX answer`, and (e) lines carrying the row's own id together with a
  marker; plus each commit message for the bracket marker. A row counts as FIX-evidenced only if
  its landing commit message quotes `[burst_lander round N]`, or its landed diff carries its own
  round marker / FIX-answer heading for its own row — prose citations of the criterion and
  generic method quotes do not count (the wave50b/wave51/wave55 lesson, 2026-12-15). Falsifier:
  a second **first-parent** naming commit for the row id (message grep); a second `--all` naming
  commit is reported with its ref state, because at this freeze the orig refs whose subjects
  produced `--all`=2 on wave55 are absent here — in both directions `--all` measures fetched
  refs × subject convention, never row history alone. File-touch counts are reported only for
  newly-created files (the 23 study files, touch count 1 = the carrier); git2's playbook file
  (37 all-history touches) and git3-plan's docs files (81) pre-date the train and are excluded
  from that gauge, stated per row in Table 1 notes.
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave55 carrier (`studies/git30-fix-landed-recovery-wave55-1214.md`, 2026-12-15):
  0/8 location-scoped own-row FIX on seats git21,22,23,24,25,26,29,30, ceiling median 1283 s
  (1270-1286 s, n=8), carrier->hub-start lag [109,124] s, naive bracket 2/8 rows (6 lines,
  git29+git30 prose); its git29 sibling (`studies/git29-fix-to-landed-wave55-1214.md`,
  2026-12-15) adds the orig leg for that cohort: filed->orig median 663.5 s, orig->squash
  619.5 s (cited, not pooled onto W57 — W57's orig layer is NIC). Wave51 train
  (`studies/git33-fix-landed-recovery-wave51-1214.md`, 2026-12-15): 0/25 location-scoped (0/23
  landed subset), ceiling median 1963 s (n=25) vs 4993 s (n=23) — the 2.54x subset flip this
  wave's sensitivity is priced against; bracket [130,273] s; naive 18 pattern lines in 2/25
  FIX-topic files. Wave50b predecessor train (`studies/git29-fix-to-landed-wave50b-1214.md`,
  2026-12-15): 0/10 location-scoped, ceiling median 5485 s (2202-8553 s, n=10). Wave47
  (`studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15): 0/5 evidenced, median
  filed->commit 3887 s (1316-15427 s, n=5), bracket [143,999] s. Wave46b
  (`studies/git33-fix-landed-recovery-wave46b-1214.md`, 2026-12-15): 0/9 slice of 0/11 full,
  bracket [152,208] s. Wave-38 (`studies/git4-fix-to-landed-wave38-1214.md`, 2026-12-14):
  1/5 evidenced (kit 1/2, study 0/3) — the most recent priced non-zero wave in this series;
  ceiling median 7524 s, bracket [141,163] s.
- **Set L — dated leg scales (method, cited, never interpolated onto W57):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s
  (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s), form changes 7/7
  PASS vs identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** clock source (tier B hub window vs tier M carrier train vs tier D filing); carrier
  identity (seat+row match 25/25 vs subject match 0/25 for `wave57`); brief sensitivity (full
  n=25 vs excl-"still covered" n=19 vs still-covered n=6); delivery form (23 study `.md` single
  vs git2 playbook single vs git3-plan two-docs — W57 is 23/25 study-form); own-row FIX evidence
  (marker vs none-evidenced vs unscannable); naming scope (`--all` vs first-parent `origin/main`
  vs HEAD, with ref state: orig refs absent 25/25); filing cluster (7 clusters, gap > 300 s);
  landing status (on first-parent `origin/main` vs NIC hub pairing); scoped-floor step (>=1960
  wave55 -> >=2008 wave57 — stated snapshots, deltas unscanned). Every rate states its
  denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-57 carrier rows by filing time (this file, tier M/D; hub window tier B)

| Seat · row id | Filed (D) | Carrier squash (M) | Ceiling filed->carrier | Form (files) | Own-row FIX marker (location-scoped) | Naming msg `--all`/fp/HEAD |
|---|---|---:|---:|---|---|---:|
| git3 · `t_261214225326e2a7c1` | 2026-12-14 22:53:26Z | `826887a` 02:31:01Z | 13055 s | 2 docs | none | 1/1/1 |
| git3 · `t_2612142253489e3714` | 22:53:48Z | `2655318` 02:29:14Z | 12926 s | 1 study | none | 1/1/1 |
| git2 · `t_261214233818056e2c` | 23:38:18Z | `ccf2da1` 02:30:58Z | 10360 s | 1 playbook | none | 1/1/1 |
| git15 · `t_2612150037244fc508` | 2026-12-15 00:37:24Z | `7394915` 02:30:38Z | 6794 s | 1 study | none | 1/1/1 |
| git12 · `t_2612150112118faa12` | 01:12:11Z | `1809417` 02:30:35Z | 4704 s | 1 study | none | 1/1/1 |
| git14 · `t_261215011214d60739` | 01:12:14Z | `d66f690` 02:30:56Z | 4722 s | 1 study | none | 1/1/1 |
| git16 · `t_261215011216d2af3d` | 01:12:16Z | `1281a0e` 02:30:50Z | 4714 s | 1 study | none | 1/1/1 |
| git17 · `t_2612150112170b05d4` | 01:12:17Z | `8c665a2` 02:30:27Z | 4690 s | 1 study | none | 1/1/1 |
| git18 · `t_261215011219c291fc` | 01:12:19Z | `e4501e5` 02:30:04Z | 4665 s | 1 study | none | 1/1/1 |
| git31 · `t_2612150112264d6ef6` | 01:12:26Z | `fc3d2cc` 02:30:02Z | **4656 s (median)** | 1 study | none | 1/1/1 |
| git33 · `t_261215011227eaeae6` | 01:12:27Z | `148cfad` 02:30:33Z | 4686 s | 1 study | none (2 bracket lines, scoped out) | 1/1/1 |
| git41 · `t_26121501123376eb4d` | 01:12:33Z | `59f9119` 02:30:30Z | 4677 s | 1 study | none | 1/1/1 |
| git44 · `t_26121501123827c595` | 01:12:38Z | `5d6d829` 02:29:59Z | 4641 s | 1 study | none | 1/1/1 |
| git48 · `t_261215011246411220` | 01:12:46Z | `481282a` 02:30:25Z | 4659 s | 1 study | none (3 bracket lines, scoped out) | 1/1/1 |
| git36 · `t_261215012217962bf2` | 01:22:17Z | `d2143f6` 02:30:15Z | 4078 s | 1 study | none (5 bracket lines, scoped out) | 1/1/1 |
| git37 · `t_2612150122191e0977` | 01:22:19Z | `e87ca52` 02:29:54Z | 4055 s | 1 study | none | 1/1/1 |
| git38 · `t_261215012220d5fd69` | 01:22:20Z | `91e5e85` 02:30:08Z | 4068 s | 1 study | none | 1/1/1 |
| git28 · `t_261215015705ee0e85` | 01:57:05Z | `6f815c2` 02:31:08Z | 2043 s | 1 study | none† | 1/1/1 |
| git21 · `t_261215020711a8f201` | 02:07:11Z | `9547279` 02:31:06Z | 1435 s | 1 study | none | 1/1/1 |
| git22 · `t_261215020712ebf4b7` | 02:07:12Z | `65ad0f6` 02:31:03Z | 1431 s | 1 study | none | 1/1/1 |
| git23 · `t_261215020716948f85` | 02:07:16Z | `9cb017d` 02:31:18Z | 1442 s | 1 study | none† | 1/1/1 |
| git25 · `t_261215020719d3b1f6` | 02:07:19Z | `64c3f6b` 02:31:25Z | 1446 s | 1 study | none† | 1/1/1 |
| git26 · `t_261215020720abf8bc` | 02:07:20Z | `9e7d962` 02:31:15Z | 1435 s | 1 study | none† | 1/1/1 |
| git29 · `t_26121502072280e5bd` | 02:07:22Z | `d0a9995` 02:31:11Z | 1429 s | 1 study | none (3 bracket lines, scoped out)† | 1/1/1 |
| git30 · `t_261215020723f7dba7` | 02:07:23Z | `e4c4ec5` 02:31:21Z | 1438 s | 1 study | none (4 bracket lines, scoped out)† | 1/1/1 |

All filings 2026-12-14/15; `†` = one of the six seats the brief quotes as "still covered"
(tier B phrase, mechanism unscanned — see sensitivity sets). Carrier train span 131 s
(02:29:14-02:31:25Z); tier-B hub window 02:33:53-02:35:56Z is a separate clock. Every squash
date above is 2026-12-15. File-touch: 1 for each of the 23 study files (new files, carrier only);
git2's playbook file has 37 all-history touches and git3-plan's two docs files 81 combined
history touches — pre-existing files, excluded from the touch gauge (Methods).

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->carrier | Range | Evidenced recoveries (location-scoped) | Landing status |
|---|---:|---:|---|---:|---|
| Wave-57 carrier, full (this file, tier M/D) | 25 | **4656 s (77.6 min)** | 1429-13055 s | **0/25 = 0%** (lower bound) | 25/25 on fp `origin/main`; hub pairing NIC |
| W57-X excl. quoted "still covered" six (sensitivity) | 19 | 4677 s | 1431-13055 s | 0/19 | same train minus 6 rows |
| W57-C "still covered" six alone (sensitivity) | 6 | 1440 s | 1429-2043 s | 0/6 | tier-B phrase, mechanism unscanned |
| Study-form subset (1 studies file each) | 23 | 4641 s | 1429-12926 s | 0/23 | 23/25 forms |
| Non-study forms (git2 playbook 1 file; git3-plan 2 docs) | 2 | points: 10360 s, 13055 s | — | 0/2 | points, never a headline |
| Naive bracket scan on same carrier | 25 | — | — | 5/25 rows, 17 lines (prose quotes) | same files, definition-sensitive |
| Filing cluster 2026-12-14 22:53Z (git3 x2) | 2 | 12990.5 s | 12926-13055 s | 0/2 | points |
| Filing cluster 2026-12-14 23:38Z (git2) | 1 | 10360 s | — | 0/1 | point |
| Filing cluster 2026-12-15 00:37Z (git15) | 1 | 6794 s | — | 0/1 | point |
| Filing cluster 2026-12-15 01:12Z batch (10 seats) | 10 | 4681.5 s | 4641-4722 s | 0/10 | incl. median row git31 |
| Filing cluster 2026-12-15 01:22Z trio (git36,37,38) | 3 | 4068 s | 4055-4078 s | 0/3 | count only |
| Filing cluster 2026-12-15 01:57Z (git28)† | 1 | 2043 s | — | 0/1 | point |
| Filing cluster 2026-12-15 02:07Z batch (7 seats) | 7 | 1435 s | 1429-1446 s | 0/7 | 5 of the 7 are "still covered"† |
| Wave55 predecessor carrier (cited, 2026-12-15) | 8 | 1283 s | 1270-1286 s | 0/8 (6 bracket lines scoped out) | lag [109,124] s |
| Wave51 predecessor train (cited, 2026-12-15) | 25 | 1963 s (4993 s at n=23) | 1285-10098 s | 0/25 (0/23) | bracket [130,273] s |
| Wave50b predecessor train (cited, 2026-12-15) | 10 | 5485 s | 2202-8553 s | 0/10 | — |
| Wave-38 cohort (cited, 2026-12-14) | 5 | ceiling 7524 s | 5534-9251 s | 1/5 (kit 1/2, study 0/3) | bracket [141,163] s; last priced non-zero |
| Wave-57 refill, this row (tier D vs B) | 1 | filed 97 s after hub window end | point (tier D vs B) | — | this row, 117 s before freeze HEAD |

Deciding numbers:

- **Zero evidenced recoveries on the priced carrier; the naive scan invents five.** Location-
  scoped: 0/25 headings at line start, 0/25 own-id + marker lines, 0/25 commit messages carrying
  the bracket marker, 0/25 second first-parent naming commits. Naive: `[burst_lander round`
  lines in 5/25 files (git36 5 lines, git30 4, git48 3, git29 3, git33 2 — 17 lines), loose
  substring the same 5/25 rows / 21 lines, `## FIX answer` substring 5/25 rows / 34 lines (45
  union lines: git36 lines 68,70,119,121,177,178,179,182,244,245,246,293,318,390,399,445,477;
  git48 lines 19,29,38,99,134,148; git33 lines 34,92,112,125,140; git29 lines 29,38,79,88,113,128;
  git30 lines 51,52,74,171,172,173,175,251,253,310,403). Every hit sits in a FIX-subject file
  quoting the criterion/method in prose; none carries its own row id. Counting rows blindly by
  any string prints a false 5/25 FIX rate (20%) on a cohort whose carrier shows no FIX leg —
  the wave50b/wave51/wave55 trap (all 2026-12-15) repeating at the largest naive count in the
  series (wave55 2/8 rows, wave51 2/25, wave57 5/25).
- **Subject grep alone would censor a priced wave — and the train under the Feed tip prices it
  25/25.** 0/3,170 commit subjects match `wave57`/`wave-57`/`cycle478`/`t_2612150237` at freeze
  `59f18ce`, yet the contiguous segment `2655318^..64c3f6b` directly under the Feed tip carries
  exactly the tier-B 25 row ids (subjects parsed per row, git3 twice). The honest split is:
  carrier priced 25/25, hub pairing NIC 25/25, orig layer NIC 25/25 (next bullet).
- **Naming closure reads a uniform 1/1/1 here — but the cause flipped, and the quote must carry
  the ref state.** Message grep reads 1/row in `--all`, first-parent `origin/main` and `HEAD`
  for 25/25 rows; 0 `origin/burst/<row>` refs and 0 local burst refs exist for the 25 ids and 0
  unreachable objects were found (recomputed). On wave55's freeze the same `--all` gauge read
  2/row on 6/8 rows because orig refs were present (git29 wave55, 2026-12-15); here it reads 1
  because the refs are absent. A falsifier written as "--all = 1 proves round-1 clean" would be
  right here for the wrong reason, exactly as wave55's git23/git24 were (2026-12-15); the robust
  closure remains the first-parent count (1/row) plus the marker scan, with the freeze's ref
  state stated. Until orig refs for these rows are fetched (if ever), filed->orig and
  orig-vs-squash form identity are unscanned — this file claims neither.
- **Ceiling median 4656 s is filing-cluster queue age, monotone in filing time at constant
  zero markers.** Cluster medians fall strictly with filing instant: 12990.5 s (22:53Z pair) >
  10360 s (23:38Z) > 6794 s (00:37Z) > 4681.5 s (01:12Z batch) > 4068 s (01:22Z trio) > 2043 s
  (01:57Z) > 1435 s (02:07Z batch), spread 1429-13055 s (9.1x) with 0 markers in every cluster.
  Within the big batches the spread is filing+train jitter only (01:12Z: 81 s over 10 rows;
  02:07Z: 17 s over 7 rows). There is no FIX leg to price from age here: the oldest row is
  git3-plan's 13055 s (the cohort's only two-file landing) and the youngest git29's 1429 s,
  equally clean on the scoped scan.
- **The "still covered" sensitivity moves the median by 21 s — priced, and unlike wave51 it
  does not flip anything.** Excluding git23,25,26,28,29,30 (tier-B phrase; rows' ceilings
  1429-2043 s, median 1440 s at n=6) moves the full-cohort median 4656 s -> 4677 s at n=19
  (+0.45%), because five of the six sit in the youngest 02:07Z cluster and one (git28) is the
  lone 01:57Z point — none is median-adjacent. Contrast wave51 (2026-12-15): excluding its two
  routing-out seats flipped the median 1963 s -> 4993 s (2.54x). The verdict is invariant
  either way here (0/25, 0/19, 0/6 scoped; naive prose rows git29/git30 sit inside the six,
  git33/git36/git48 outside it, so the naive trap count is 2/6 inside vs 3/19 outside). DECIDED:
  quote n=25 primary with the n=19/n=6 sensitivity attached; assert no coverage mechanism.
- **The two clocks are bracketed, not paired — and this wave both edges parse.** Train
  02:29:14-02:31:25Z (131 s) -> tier-B hub window 02:33:53-02:35:56Z (123 s): any-pairing
  bracket [148,402] s, width 254 s = train span + hub span (recomputed). Unlike wave55's brief
  (end string unscanned, 2026-12-15), both hub edges are quoted here so the full bracket is
  computable — cohort-only, under the DECIDED carrier==hub assumption. Filed->hub any-pairing
  bounds are [1590,13350] s (latest filing git30 -> hub start; earliest filing git3-plan ->
  hub end). Train order (git3,37,44,31,18,38,36,48,17,41,33,12,15,16,14,2,3,22,21,28,29,26,23,
  30,25) is not the brief's seat-list order, and the brief does not state landing order, so no
  per-row pairing is assigned.
- **Floors and probe are tier-B snapshots; their deltas do not price rows.** Scoped ladder
  >=1960 (wave55, 2026-12-15) -> >=2008 (wave57, 2026-12-15): stated step +48, while the same
  brief quotes "25 new since 2026-12-15T02:28:21Z" (53 s before the train start, 332 s before
  the hub window start). Snapshots at different instants and filters are not subtracted into a
  landing count — the intermediate-wave accrual between the two floors (no wave56 study file
  exists in this clone, re-verified 2026-12-15) is unscanned, not reconciled. Probe
  claimed43/todo1/blocked15 (wave55) -> claimed17/todo23/blocked15 (wave57) moves the mix with
  the probe instant unscanned; blocked seats are the same 14 (15 rows) in both briefs and are
  cited, never counted.

## Findings

F1. **Wave-57 recovery is priced from the carrier: 0/25 location-scoped, hub pairing and orig
layer NIC.** The seat+row-matched train (tier M) prices filings, ceilings, markers, first-parent
closure and forms for 25/25 rows; the tier-B window (tier B) bounds the cohort at [148,402] s
but pairs with no row. "Censored by subject grep", "paired by assumed order" and "orig-diff
clean" are all misquotes at this freeze; the split quote is carrier 25/25 priced, hub 25/25 NIC,
orig 25/25 NIC.
F2. **The marker trap is now the largest naive count in the series, and it still sits only in
FIX-subject files.** Five files carry every naive hit (17 bracket / 21 loose / 34 fix-substring
lines, 45 union lines, 0 own-id, 0 heading-start): git36, git48, git33, git29, git30 — all
FIX-subject studies quoting the scan itself. The six non-FIX "still covered" rows are not exempt
(git29/git30 carry hits); location, not seat group, is the discriminator.
F3. **Form mix widened to 23 study + 2 other rows, and the scoped zero holds on all three
cells — as points.** Study-form 0/23 (median ceiling 4641 s), git2 playbook 0/1 (10360 s),
git3-plan two-docs 0/1 (13055 s). Every evidenced FIX in the cited series sits on kit/carrier
form (wave-7 4/4, wave-31, wave-38's kit row; git47 form changes 7/7 PASS vs identical repeats
0/8 PASS, 2026-12-14), so n=2 non-study points prove nothing about form risk here — they are
quoted so the denominator is honest: W57 is 23/25 study-form, not the 25/25 of wave51/wave55.
F4. **A uniform naming count can be right for the wrong reason — quote ref state with it.**
`--all` = fp = HEAD = 1/row here because orig refs are absent (0 refs, 0 unreachable), where
wave55 read `--all` = 2/row on 6/8 with refs present. The first-parent count and the marker
scan are the load-bearing gauges; `--all` is a measurement of the clone's ref/subject state at
the freeze, in either direction, and a later fetch could move it without any row history changing.
F5. **Age, probe mix and floor steps are ruled out as recovery clocks on this cohort too.**
Ceilings 1429-13055 s across seven filing clusters at 0/25 scoped markers, cluster medians
strictly monotone in filing time; the n=19 sensitivity moves the median only +0.45% (vs
wave51's 2.54x flip) because the excluded six are not median-adjacent. An age screen would
spend phantom triage on the December-14 filings and miss nothing — there is no evidenced leg
for it to find. Floors/probe move between snapshots whose instants are unscanned.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a hub-named recovery wave from its seat+row-matched carrier: location-scoped own-row markers + first-parent naming closure, with the freeze ref state (orig refs present/absent) stated beside every `--all` count, carrier and hub clocks quoted separately, carrier->hub only as a cohort bracket — never censored by subject grep alone, never paired per row by assumed order, never claimed orig-clean from absent refs.** Deciding numbers: W57 subject grep 0/3,170 vs seat+row match 25/25; location-scoped 0/25 vs naive 5/25 rows (17 bracket lines, all prose in git29/git30/git33/git36/git48); fp/HEAD/--all naming 1/row but 0 orig refs + 0 unreachable at this freeze (wave55 read --all=2/row on 6/8 with refs present); hub bracket [148,402] s cohort-only. Falsifiable next wave: a row priced FIX-evidenced from a prose quote, a "--all=1 therefore clean" claim without ref state, or a per-row hub pairing refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote both clocks, both scan definitions and every subset the brief names: tier-B hub window, tier-M carrier span, their any-pairing bracket, naive vs location-scoped counts, and full/sensitivity denominators (here n=25 / n=19 excl. "still covered" / n=6 still-covered) side by side.** Deciding numbers: carrier span 131 s vs hub span 123 s, bracket width 254 s; naive 5/25 vs scoped 0/25 on the same files; ceiling median 4656 s (n=25) vs 4677 s (n=19, +0.45%) vs 1440 s (n=6) — the wave51 precedent (2.54x flip, 2026-12-15) is what a naked median hides; "still covered" quoted verbatim, never completed by assumption. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens.** Deciding numbers: W57 study cell 0/23 scoped (plus git2 playbook 0/1 and git3-plan docs 0/1 as points — n=2 proves no form claim on this wave); the priced series reads study-form 0/23 (W57), 0/8 (wave55), 0/8 (wave53 predecessor carrier), 0/10 (wave50b), 0/25 (wave51) — all 2026-12-15 — while every evidenced FIX sits on kit/carrier form (wave-7 4/4; wave-38 kit 1/2). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4, wave-31 2/2 in-window and wave-38's sole kit recovery changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated legs FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never assigned to carrier rows with no FIX event; W57's 25/25 scoped-clean carriers show what the no-recovery form looks like. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 (REJECTED) | **Read wave-57 by subject grep ("0 wave57 subjects, therefore unscanned/zero"), by the naive marker count ("5/25 FIX"), by `--all` naming in either direction without ref state, or screen it by ceiling/probe/floor.** Deciding numbers against: subject grep 0/3,170 coexists with a 25/25 seat+row-matched carrier priced this run; naive hits are 45 prose union lines in the 5 FIX-subject files with 0 own-id lines and 0 headings; `--all` reads 1/row here only because orig refs are absent (wave55 read 2/row on 6/8 with refs present, same method, opposite count); ceilings span 1429-13055 s at constant zero markers, monotone in filing time; floor step +48 vs "25 new" snapshot delta is unscanned between instants (2026-12-15). | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-57's own records: the carrier
prices content and first-parent closure for 25/25 rows, the brief prices the cohort bound, and
neither record pairs a carrier clock to a hub clock per row — while this freeze's absent orig
refs make the wave55-style `--all` reading impossible in either direction, which rule 1's
ref-state clause is built to survive. Rule 2 keeps the two-clock/two-scan/subset quote honest;
rule 3 chooses the delivery form that keeps the leg from opening; rule 4 chooses the recovery
form once a FIX is evidenced; rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15) and no board export is committed in this clone; the claim POST stamps
  nothing (`burst/supervisor.py:93-94`). Middle legs (READY-r1 -> FIX -> re-READY-r2 -> hub
  LANDED) are NIC 25/25 — stated, never zero, never interpolated from cited brackets
  ([109,124] s wave55 predecessor; [130,273] s wave51; [152,208] s wave46b).
- **The orig layer is NIC at this freeze — the wave's main clone-state difference from wave55.**
  0 `origin/burst/<row>` refs and 0 local burst refs exist for the 25 row ids, and
  `git fsck --unreachable --no-reflogs` found 0 unreachable objects (recomputed 2026-12-15):
  builder-branch commits, filed->orig legs and orig-vs-squash diffs cannot be priced here.
  Git36/git48 wave57 siblings own the path legs; if their clones carry the refs, their legs
  complement — never contradict — this file's carrier verdict, and a fetched ref could move
  `--all` naming to 2/row with no change in row history (F4).
- **Carrier==hub identity is DECIDED for classification, assumed only for the bracket.** The
  seat+row-matched train subjects are earlier slug-wave studies (tier M) whose rows the wave-57
  brief names as landed in the hub window 2026-12-15T02:33:53-02:35:56Z (tier B); whether the
  hub window records these exact train commits at a [148,402] s lag or a distinct re-land not
  in this clone (0 `wave57`/`cycle478` subjects in 3,170 `--all` commits at freeze `59f18ce`)
  cannot be settled in-clone. The 0/25 location-scoped verdict is a property of the delivered
  carrier content and survives either reading; the bracket does not, and is quoted under the
  assumption.
- **"Still covered" is unscanned.** The brief quotes "git23,25,26,28,29,30 still covered" with
  no definition in this clone; W57-X (n=19) and W57-C (n=6) are priced as sensitivity splits
  only. No coverage, routing or dedup mechanism is asserted, and the verdict (0 scoped) is
  invariant across all three denominators.
- **"0/25 FIX" is an in-clone lower bound.** A hub-side FIX that changed no visible form would
  leave no landed marker and no second fp naming commit; hub notes are NIC and orig refs are
  absent, so that censoring cannot be excluded — the same caveat carried by every predecessor
  in the series, widened here by the missing orig layer.
- **Scoped-floor and probe deltas are unscanned.** >=1960 -> >=2008 is a +48 stated-floor step
  between snapshots at different instants/filters, against the brief's own "25 new since
  2026-12-15T02:28:21Z"; no wave56 study file exists in this clone (re-verified 2026-12-15), so
  the intermediate accrual (and any floor lag vs true hub landings) is not reconciled here.
  Probe claimed17/todo23/blocked15 has no stated instant. The tier-B zero-open list (git10,
  17,18,31,33,36,37,38,41,44,48) is not the landed list and is never merged with it.
- **Slice definition, stated.** W57 = the tier-B 25 landed rows at the cycle478 probe, priced
  via their carrier rows (earlier slug-wave studies on 7 filing clusters, 2026-12-14/15). The
  predecessor wave55 carrier was the cycle472 rows on 8 seats; the two cohorts are consecutive
  passes sharing 7 seats (git21,22,23,25,26,29,30 rows are distinct row ids), never pooled.
- **Small n per band, one day, mixed forms.** n=25, filings span ~3.2 h across 7 clusters on
  2026-12-14/15: 0/25 is a count on one landing pass, not a fleet FIX rate; clusters of n<=3
  and the n=2 non-study cell are points, never headlines; no pooled recovery rate is quoted
  across cohorts, and cross-wave form splits are form-discipline readings, not causal estimates.
- **Prose-hit exclusion is judgement, stated.** 45 union pattern lines in 5 landed files are
  excluded as method/subject quotes (line lists in Deciding numbers). 0 of the 45 lines carry
  their own row's id, and 0 are `## FIX answer` headings at line start. A reader counting raw
  hits per row gets 5/25 — ranked rule 1's location scope is the guard, and the exclusion is
  greppable in those five carrier commits (`d2143f6`, `481282a`, `148cfad`, `d0a9995`, `e4c4ec5`).
- **Sibling overlap, bounded.** Git36 wave57 + git48 wave57b own this cohort's FIX->READY->
  LANDED legs (in flight, no wave57 file in-clone at freeze); git10/git17/git18/git31/git37/
  git38/git41/git44 own their facets; git30 wave55 + git29 wave55 own the predecessor pass,
  git33 wave51 the train/bracket/subset method, git29 wave50b the prose-hit exclusion — cited
  where they touch this question, not duplicated. The blocked-15/14-seat HELP originals
  (tier B) are cited, never edited, never counted as wave-57 landings. Fleet repo only; this
  round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill11 cycle478, allocation git33 fix-landed-recovery-wave57): 25 rows landed git at `2026-12-15T02:33:53-02:35:56Z` on seats git2,3x2,12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48, proofs PASS, "git23,25,26,28,29,30 still covered" as quoted; probe claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git10,17,18,31,33,36,37,38,41,44,48; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=2008, 25 new since 2026-12-15T02:28:21Z | 2026-12-15 | tool (row brief) | Row set, hub window, "still covered" sensitivity, probe mix, blocked set, scoped count |
| S2 | `git log` recomputed this run at freeze HEAD `59f18ce` (= `origin/main`, committer 2026-12-15T02:39:30Z): 3,170 `--all` commits, 0 subjects matching `wave57`/`wave-57`/`cycle478`/`t_2612150237`; carrier train `2655318^..64c3f6b` 02:29:14-02:31:25Z (25 commits, 131 s span), seats+row ids matching S1 25/25 (git3 twice), 23 single-file studies + git2 playbook + git3-plan 2 docs, author==committer 25/25, ceilings 1429-13055 s median 4656 s (n=25) / 4677 s (n=19) / 1440 s (n=6); 0 orig burst refs for the 25 ids, 0 unreachable objects; own row filed 2026-12-15T02:37:33Z (tier D), 97 s after hub end (stdlib `datetime`/`statistics`) | 2026-12-15 | tool (git measurement) | Carrier identification, ceilings, clusters, ref state, clock split |
| S3 | Marker + naming scan recomputed this run (three definitions + headings + own-id lines + commit messages, at each carrier commit; naming by message grep all scopes + file-touch): bracket lines git36 5 + git30 4 + git48 3 + git29 3 + git33 2 = 17 in 5/25 files; loose 21 lines; `## FIX answer` substring 34 lines (45 union); headings at line start 0/25; own-id + marker lines 0/25; commit-message bracket marker 0/25; naming 1/row in `--all`, fp `origin/main` and HEAD 25/25; file-touch 1 for the 23 new study files, 37 / 81 all-history touches for git2/git3-plan pre-existing files | 2026-12-15 | tool (git measurement) | Scan-definition trap, naming/ref-state split, location-scoped 0/25 verdict |
| S4 | `studies/git30-fix-landed-recovery-wave55-1214.md` (2026-12-15): predecessor carrier 0/8 location-scoped own-row FIX, ceiling median 1283 s (1270-1286 s, n=8), 6 bracket lines in 2/8 files scoped out, carrier->hub-start lag [109,124] s, scoped >=1960 | 2026-12-15 | method | Predecessor pass (the 02:07Z cluster's seats), carrier method, floor ladder |
| S5 | `studies/git29-fix-to-landed-wave55-1214.md` (2026-12-15): predecessor path legs filed->orig median 663.5 s, orig->squash 619.5 s (n=8), `--all` naming 2/row on 6/8 and 1/row on git23/git24 by orig-subject convention with orig refs present 8/8 | 2026-12-15 | method | Orig-leg precedent (cited, not priced here — W57 orig layer NIC; git36/git48 wave57 own W57 legs) |
| S6 | `studies/git33-fix-landed-recovery-wave51-1214.md` (this seat, 2026-12-15): wave51 train 0/25 location-scoped (0/23 landed), ceiling medians 1963 s (n=25) / 4993 s (n=23, 2.54x flip), bracket [130,273] s, 18 naive pattern lines in 2/25 FIX-topic files | 2026-12-15 | method | Seat lineage, bracket + subset-sensitivity method, trap scale |
| S7 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): predecessor train 0/10 location-scoped own-row FIX, ceiling median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out | 2026-12-15 | method | Prose-hit exclusion origin |
| S8 | `studies/git33-fix-landed-recovery-wave46b-1214.md` (2026-12-15): 0/9 slice / 0/11 full own-row FIX, commit->LANDED bracket [152,208] s full | 2026-12-15 | method | Bracket scale precedent |
| S9 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): 0/5 own-row FIX evidenced (lower bound), median filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s | 2026-12-15 | method | Bracket range precedent |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S12 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale (cited, not pooled) |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S14 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S14 = 14 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the 131 s / 123 s spans, the [148,402] s
bracket edges, 97 s / 368 s refill lags, cluster medians and floor arithmetic are ordinary
stdlib `datetime`/`statistics` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git33-fix-landed-recovery-wave57-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git33-fix-landed-recovery-wave57-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave57-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave57-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git33-fix-landed-recovery-wave57-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave57-1214.md` → `96` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave57-1214.md --today 2026-12-15` → exit 0: `dated=34 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 276.46s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git33-fix-landed-recovery-wave57-1214.md` only; the harness edit is restored before commit and never staged.
- DONE WHEN spot-check (checker): question, method, results table, ranked recipe with winner, limits all PASS with line evidence; 14 dated sources S1-S14 (2026-12-10 to 2026-12-15).
