# git48 fix-landed-recovery-wave28 1214: FIX->LANDED recovery on the wave-28 cohort (16 landings, 18:28:38-29:30Z) - 0/16 evidenced, zero carriers, and the marker rule is now measurable in the study form

Study date: 2026-12-14

Slug: `git48-fix-landed-recovery-wave28-1214` · Seat: git48 · This row: `t_261214184344301343`
(SL-GOAL fill8 cycle434; filed 2026-12-14T18:43:44Z by row-id decode) · Scope: of the sixteen
board-row landings in the wave-28 batch measured on this clone's git clock at
2026-12-14T18:28:38Z-18:29:30Z (tier M) - the pass that emptied the eight seats this fill
refills - which ones came back from a FIX, what the recovery path looked like (rounds survived,
delivery-form change), and how much of the recovery is readable in-clone when the hub FIX/READY
seconds are not. Deliverable: this file only - question, method (row sets + time fields, bands),
results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope,
>=5 dated citations.

Gap-only against the landed siblings, cited not re-derived: git31 owns the wave-28 pass's
verdict-cluster timing and its 16-row table (`studies/git31-verdict-cluster-timing-wave28-1214.md`,
landed `985c78b` 2026-12-14T21:43:58Z); git48's own seat owns the wave-16 recovery classification
(`studies/git48-fix-landed-recovery-wave16-1214.md`, landed `6c2254c` 2026-12-14T18:29:13Z) and
git50 the carrier-form split (`studies/git50-fix-to-landed-wave7b-1214.md`, landed `7835cc3`
2026-12-14T18:29:15Z); git30 owns wave-6/wave-7 recovery classification
(`studies/git30-fix-landed-recovery-wave7-1214.md`, landed `fd10910` 2026-12-14T15:28:14Z),
git43/git33/git44 the landed-after-fIX marker discipline, git39/git47 the hub-quoted FIX-leg
scales, git21/git13 HELP escape, git11/git12 claimed->land, git22/git15 claim age, git28 seat
pace, git25 pulse releases, git1/git3/git8 double-landing rework. The gap this file owns: **no
row has classified the wave-28 cohort for FIX recovery, and no row has measured whether a
study-form landing can carry its own round marker** - which is what decides whether wave-28's
zero is a measurement or the censoring artefact the predecessor studies graded it as.

FILES: studies/git48-fix-landed-recovery-wave28-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git48-fix-landed-recovery-wave28-1214.md` answering the
  fill8-cycle434 git48 allocation: FIX->LANDED recovery outcomes on the wave-28 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates); ranked
  recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green;
  only this file in the committed diff. No engine/bot code, no keys, no account ids.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by this
  seat's two predecessor studies, `studies/git48-fix-landed-recovery-wave16-1214.md` (2026-12-14)
  and `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): fix the cohort by squash
  commits, decode row ids for filed times, read FIX rounds only from each landing's own quoted
  `burst_lander round N` marker (tier Mq), never impute a stamp, and grade a direct `.md`
  landing as censored rather than first-try. Gaps owned here: (a) wave-28 is the first pass in
  this family with **0/16 evidenced own-row markers** - nobody has tabled it; (b) the censoring
  rule is testable for the first time, because three dated study-form landings since 2026-12-12
  carry their own round marker and the wave-28 rows do not; (c) the carrier-form drought window
  that contains wave-28 (49 landings, 0 carriers) has not been measured.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `606b1c1` (committer
  2026-12-14T21:29:23Z) with stdlib `datetime`/`re`/`collections` over
  `git log --first-parent --format=%H|%h|%cI|%s` (2458-commit read; `-05:00` offsets converted to
  UTC) giving 335 board-row landings on 2026-12-14 (04:41:41Z-21:29:23Z) clustered at a >120 s
  break into 57 passes; the wave-28 pass = 16 first-parent-contiguous row landings
  18:28:38Z-18:29:30Z (52 s), reproducing git31's pass table independently at a later HEAD.
  Every row id is named by exactly one commit in `git log --all` (16/16), `git fsck
  --unreachable` returns 0 unreachable objects and `git rev-list --merges` 0 merges since
  2026-12-14T00:00:00Z, so no round-1 branch and no second landing for any of the 16 rows exists
  in this clone. Per-row READY/FIX/LANDED note seconds are NIC
  (`burst/supervisor.py:100-106` `notes_of` returns only `{by, note}` and drops the event `at`,
  re-read 2026-12-14), and this brief relays no wave-28 hub window (tier B), matching git31's
  note that wave-28 is the first wave row in the family without one.
- **PLAN:** (1) stand-down above; (2) fix the wave-28 pass by first-parent contiguity around
  18:28Z and prove no merge/Feed/non-row commit interrupts it; (3) tabulate per-row seat / row /
  filed / commit / hash / proxy age / fill / files / form; (4) apply the strict own-row marker
  rule (send-back naming this landing's own path, or a self-heading quoting its own send-back)
  to all 16 payloads, line by line, with the other-seat citation discriminator stated; (5) price
  the base rate over the 1551 landings since 2026-12-12T00:00Z by form and by pass, isolating the
  carrier-free window that contains wave-28; (6) test the censoring rule against the three dated
  study-form own-marker landings; (7) score a ranked recipe; (8) checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-line count >= 5; question / method /
  results / ranked recipe / limits present with named row ids and measured timestamps; results
  tables carry n + medians/rates with NIC stated where a leg cannot be computed; `git status`
  shows only this study file; full suite green with the pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO door; that path
does not exist in this clone (measured 2026-12-14: `ls tools/` lists only
`study_freshness_check.py`, corroborated at `studies/git31-verdict-cluster-timing-wave28-1214.md`
and `studies/git32-fix-landed-recovery-wave27-1214.md`, both 2026-12-14), so the house substitute
is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the sixteen rows landed in the wave-28 pass at 2026-12-14T18:28:38Z-18:29:30Z (seats git2,
git4, git8, git12, git15, git16, git17, git21, git25, git31, git35, git37, git39, git40, git48,
git50 - eight of them the seats this fill refills), which landings came back from a FIX, what did
the recovery path look like (rounds survived, what changed in the delivery form), and how much of
the recovery is measurable in-clone when the hub FIX/READY seconds are not? And the deciding
sub-question this file adds: is a wave-28 study-form landing with zero own-row marker a
**measurement** of first-try, or the censoring artefact the predecessor studies graded direct
`.md` landings as?

One-line answer: **wave-28's recovery is 0/16 evidenced (0 own-row markers, 0 carrier landings,
0 in-clone round-1 branches) and it is now a measurement, not a censor: three dated study-form
landings since 2026-12-12 carry their own round marker, so a same-form post-FIX resubmission of
a `.md` leaves its marker in the landed payload, and 16/16 wave-28 payloads carry none. The
mouth of the cohort is broad - 15 study-form landings plus one `docs/` plan row, filed
12:13:38Z-16:58:01Z, ages 5483-22530 s (median 15508 s) - and it sits inside a 49-landing
carrier-free window (16:13Z-18:59Z) that no prior study has tabled. DECIDED: read a wave-28
landing as first-try on the strict own-row marker, and price the recovery as rounds-lost-to-a-form
never as filed->squash age.**

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git this run,
Mq = quoted inside a landed diff, B = brief/hub relayed, D = derived from the row id,
NIC = not in clone):

- **Set W28 - wave-28 landed cohort (tier M + D, n=16 rows / 16 seats, 2026-12-14).** The 16
  board-row commits on main's first-parent line, 18:28:38Z-18:29:30Z, contiguous, with no merge,
  no Feed and no non-row commit inside the span: `51fb1f8` 18:28:38Z (git2, plan row, 2 `docs/`
  files), `74b0814` 18:28:41Z, `9d63638` 18:28:43Z, `7786e4f` 18:28:46Z, `fcf0b93` 18:28:48Z,
  `ecca11e` 18:28:53Z, `beb2b85` 18:28:59Z, `8785635` 18:29:03Z, `edd74de` 18:29:06Z,
  `d0e3856` 18:29:08Z, `4f5bc34` 18:29:11Z, `6c2254c` 18:29:13Z, `7835cc3` 18:29:15Z,
  `2c82f97` 18:29:24Z, `3e755ce` 18:29:27Z, `c84ab13` 18:29:30Z. Time fields: `t(filed)` =
  row-id first-12-digits decode (tier D), `t(squash)` = commit committer time (tier M),
  `age` = squash - filed. `t(FIX)` and `t(re-READY)` are NIC (below). The brief relays no
  wave-28 hub window, so no per-row hub LANDED instant is quoted.
- **Set F - evidenced FIX recoveries (tier Mq, n=0, 2026-12-14).** A landing counts as a FIX
  recovery only when its own landed payload carries the own-row marker, defined here in three
  shapes, each quoted verbatim in the study: (i) a lander send-back quote
  `FIX: changed files outside the brief's FILES: <path>` where `<path>` is this landing's own
  file, or a `studies/<this-seat>-...` path this payload also names outside the quote (a
  same-seat other-row citation does not count: `d6a27e4` 2026-12-14 quotes
  `studies/git3-batch-landing-order-wave3-1214.md` inside a landing whose own file is
  `studies/git3-double-landing-wave13-rework-1214.md`); (ii) a self-heading that quotes its own
  send-back and its own round token on the same line - `## FIX answer (burst_lander round N,
  answered first)`, `## FIX response (burst_lander round 3 - answer this first)`,
  `## The lead's FIX (burst_lander round 1), answered first`, `Scope note (burst_lander round 3
  FIX, answered)`, `FIX (lead, round N)`; (iii) a round token whose line names no other seat's
  study path. A `## FIX answer` mention inside a Sources table or a Method sentence
  (`fd10910`, `ef1298b`, `6c2254c`, `7835cc3`, `d0e3856`, `89d8ddd`, all 2026-12-14) is
  subject matter, not this row's marker - the discriminator is stated because it is what makes
  the wave-28 zero readable. Wave-28 has zero of all three shapes (re-scanned line by line
  2026-12-14).
- **Set C - first-try under the strict rule (tier M + Mq, n=16, 2026-12-14).** All 16 payloads
  carry no own-row marker. Under the predecessor censoring rule these would read "censored"; see
  Set K for why that rule is now relaxed for the study form, and the residual censor that stays.
- **Set B - base rate (tier M, n=1551 landings, 2026-12-12T00:00:00Z -> freeze
  2026-12-14T21:29:23Z).** Every first-parent commit whose subject names a burst agent and a row
  id in the window: form census 1170 `studies/*.md`, 103 `tests/*.py` carriers (payload holds a
  `STUDY_TEXT` study), 131 `docs/*.md`-only, 147 other. Same marker regex as Set F. Base-rate row
  sets are never pooled with wave-28 brackets.
- **Set K - study-form capability counter-examples (tier Mq, n=3, 2026-12-12 to 2026-12-14).**
  Landings that delivered a direct `studies/*.md` and still carry their own round marker:
  `318098e` (2026-12-12T18:40Z) "`Scope note (burst_lander round 3 FIX, answered): the FIX named
  this file as`", `1e04f00` (2026-12-12T18:40Z) "`## FIX response (burst_lander round 3 - answer
  this first)`", `0d7f0c1` (2026-12-12T20:25Z) "`## The lead's FIX (burst_lander round 1),
  answered first - GATES.md`".
- **Bands.** Delivery form (carrier `.py` vs study `.md` vs `docs` vs other); marker shape
  (send-back / self-heading / none); filing cohort (12:13-12:22Z aged vs 13:11-16:58Z mixed);
  age band (fresh <= 60 min / carried > 60 min); pass window (carrier-free window vs carrier
  window). Every rate states its denominator; a band with n < 5 is a count or a point, never a
  headline.

## Results table (n + medians/rates)

### Set W28 - the sixteen wave-28 landings, in landing order (tier M/D, measured 2026-12-14)

| # | Seat · row id | Filed (D) | Squash (M, UTC) | Age filed->squash | Dispatch fill | Landed file (form) | Own-row marker |
|---:|---|---|---|---:|---|---|---|
| 1 | git2 · `t_2612141222537eb7cb` | 12:22:53Z | `51fb1f8` 18:28:38Z | 21945 s (6.1 h) | (plan row, no fill tag) | 2 `docs/next_rows/*.md` (other) | none |
| 2 | git4 · `t_26121413403512e445` | 13:40:35Z | `74b0814` 18:28:41Z | 17286 s (4.8 h) | fill4-cycle405 | `studies/git4-seat-wave13-pace-1214.md` | none |
| 3 | git21 · `t_26121415505090ad03` | 15:50:50Z | `9d63638` 18:28:43Z | 9473 s (2.6 h) | fill3-cycle418 | `studies/git21-help-escape-resolution-rate-wave21-1214.md` | none |
| 4 | **git37** · `t_2612141311176c78d6` | 13:11:17Z | `7786e4f` 18:28:46Z | 19049 s (5.3 h) | fill3-cycle402 | `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` | none |
| 5 | git12 · `t_261214162555c49ada` | 16:25:55Z | `fcf0b93` 18:28:48Z | 7373 s (2.0 h) | fill4-cycle421 | `studies/git12-claimed-to-land-cycle-time-wave22-1214.md` | none |
| 6 | **git40** · `t_261214141100335d2d` | 14:11:00Z | `ecca11e` 18:28:53Z | 15473 s (4.3 h) | fill3-cycle408 | `studies/git40-blocked-seat-recovery-wave15-1214.md` | none |
| 7 | **git35** · `t_26121414223901a1cf` | 14:22:39Z | `beb2b85` 18:28:59Z | 14780 s (4.1 h) | fill6-cycle409 | `studies/git35-verdict-wave16-ordering-1214.md` | none |
| 8 | git17 · `t_261214121345d41c53` | 12:13:45Z | `8785635` 18:29:03Z | 22518 s (6.3 h) | fill23-cycle396 | `studies/git17-verdict-cluster-timing-wave7-1214.md` | none |
| 9 | git15 · `t_2612141635468ee333` | 16:35:46Z | `edd74de` 18:29:06Z | 6800 s (1.9 h) | fill3-cycle422 | `studies/git15-seat-claim-age-distribution-wave23-1214.md` | none |
| 10 | git8 · `t_2612141213382acc93` | 12:13:38Z | `d0e3856` 18:29:08Z | 22530 s (6.3 h) | fill23-cycle396 | `studies/git8-double-landing-wave7-rework-1214.md` | none (3 citations about other rows) |
| 11 | **git25** · `t_261214162600f57636` | 16:26:00Z | `4f5bc34` 18:29:11Z | 7391 s (2.1 h) | fill4-cycle421 | `studies/git25-pulse-release-outcomes-wave22-1214.md` | none |
| 12 | **git48** · `t_261214142244e54f2e` | 14:22:44Z | `6c2254c` 18:29:13Z | 14789 s (4.1 h) | fill6-cycle409 | `studies/git48-fix-landed-recovery-wave16-1214.md` | none (5 citations about other rows) |
| 13 | **git50** · `t_261214121402f077e5` | 12:14:02Z | `7835cc3` 18:29:15Z | 22513 s (6.3 h) | fill23-cycle396 | `studies/git50-fix-to-landed-wave7b-1214.md` | none (1 citation about another row) |
| 14 | git16 · `t_2612141658011777b0` | 16:58:01Z | `2c82f97` 18:29:24Z | 5483 s (1.5 h) | fill1-cycle424 | `studies/git16-blocked-seat-recovery-wave24-1214.md` | none |
| 15 | **git39** · `t_261214141059608313` | 14:10:59Z | `3e755ce` 18:29:27Z | 15508 s (4.3 h) | fill3-cycle408 | `studies/git39-claimed-to-land-cycle-time-wave15-1214.md` | none |
| 16 | **git31** · `t_261214132047922b22` | 13:20:47Z | `c84ab13` 18:29:30Z | 18523 s (5.1 h) | fill7-cycle403 | `studies/git31-verdict-cluster-timing-wave12-1214.md` | none |

Bold rows are the eight seats this fill refills; each is that seat's **last** landing before the
fill (measured 2026-12-14, 8/8), so the seats emptied by landing, not by routing-out (the brief's
"routing-out/lease expiry" wording is tier B and is not what the clone shows). Row 6 (git40) is a
seat the brief's blocked list also names at probe (blocked13, tier B) - a blocked seat that
landed 15 min before probe and was then refilled; that overlap belongs to git40's blocked-seat
row, not this one.

### Summary bands (n + medians/rates; recomputed 2026-12-14 at HEAD `606b1c1`)

| Band | n | Evidenced FIX | Median age filed->squash | Range | Form / gauge |
|---|---:|---|---:|---|---|
| Wave-28 all | 16 | **0/16 = 0.0% evidenced** | 15490.5 s (4.3 h) | 5483-22530 s | 15 study `.md`, 1 `docs` plan row, 0 carriers |
| Refilled seats (git25,31,35,37,39,40,48,50) | 8 | 0/8 | 15490.5 s (4.3 h) | 7391-22513 s | 8/8 study `.md` |
| Other eight seats | 8 | 0/8 | 13379.5 s (3.7 h) | 5483-22530 s | 7 study `.md`, 1 `docs` |
| Aged filing cohort (12:13:38-12:22:53Z) | 4 | 0/4 | 22231.5 s (6.2 h) | 21945-22530 s | 4 study `.md` |
| Mid filing cohort (13:11:17-14:22:44Z) | 7 | 0/7 | 15508 s (4.3 h) | 14780-19049 s | 7 study `.md` |
| Fresh filing cohort (15:50:50-16:58:01Z) | 5 | 0/5 | 7373 s (2.1 h) | 5483-9473 s | 5 study `.md` |
| Batch tick (git span) | 16 commits | — | median gap 3.0 s | 52 s span; 0 merges | one flip lag; hub window NIC |

Deciding numbers:

- **0/16 own-row markers under the strict rule, hand-classified line by line** (re-scanned
  2026-12-14). Three payloads (rows 10, 12, 13) do match a loose `## FIX answer` sweep, and all
  matches are quotations about *other* rows - git6's `tests/test_git6_sweep_exit_rounds_wave3_1214.py:62`
  send-back, git33's `## FIX answer (burst_lander round 1, 2026-12-14)`, git44's
  `## FIX answer (burst_lander round 3 ...)`. Excluding them is what makes the zero a number.
- **16/16 single-file deliveries, 0 carriers.** The carrier form (a `tests/*.py` with the study
  as `STUDY_TEXT`) is the form the lander accepted after an outside-FILES send-back in every
  prior studied batch: wave-16 3/3 recoveries were carriers, wave-7 4/4, wave-6 8/8 (all cited).
  Wave-28 delivered 0 of them.
- **0 in-clone round-1 branches.** Each of the 16 row ids is named by exactly one commit in
  `git log --all`, `git fsck --unreachable` returns 0 unreachable objects and 0 branch refs name
  any row beyond its own squash (measured 2026-12-14). No second landing, no rework residue, no
  double.
- **Set K lifts the censoring rule for the study form: 3 dated study-form landings carry their
  own marker.** `318098e`, `1e04f00` (both 2026-12-12T18:40Z) and `0d7f0c1`
  (2026-12-12T20:25Z) each delivered a plain `studies/*.md` and still quote their own round
  token in a self-heading. A same-form post-FIX resubmission therefore leaves its marker in the
  landed payload, so a wave-28 study-form landing with zero marker is evidence of no own-row FIX
  - the censoring artefact the wave-16 study applied (`studies/git48-fix-landed-recovery-wave16-1214.md`,
  2026-12-14, rule "a direct `.md` landing carries no in-clone round evidence") is retired for
  this form, with the residual censor stated in Limits.
- **The base rate over 1551 landings isolates the form as the FIX-answer form, and puts wave-28
  inside a 49-landing carrier-free window.** Since 2026-12-12T00:00Z: 103 carriers carry 68
  own-row markers (64 own-seat send-back quotes whose path the payload also names outside the
  quote, plus 4 self-headings `cc3b768` 2026-12-14T10:13Z, `59bf04e` 10:44Z, `45f863f` 11:46Z,
  `30de340` 13:13Z); 1170 study-form landings carry 3; 131 `docs` and 147 other carry 0.
  Carriers appear in a window 2026-12-12T01:39:39Z-2026-12-14T19:58:31Z, and 98 of the 103 fall
  between 2026-12-14T07:44:23Z and 2026-12-14T19:58:31Z. The passes 16:13Z, 16:28Z, 16:43Z,
  16:58Z, 17:58Z, 18:13Z, **18:28Z (wave-28)**, 18:43Z and 18:58Z hold 4+3+1+1+3+8+16+6+7 = 49
  landings and 0 carriers; wave-28 is inside that window.
- **The FILES ground was still live after wave-28, so the clean pass is not explained by the
  ground being repaired.** `158c30f` (git45, `studies/git45-batch-pytest-variance-wave4-1214.md`,
  landed 2026-12-14T19:58:31Z) quotes `FIX (lead, burst_lander round 3, verbatim): "FIX: changed
  files outside the brief's FILES: studies/git45-batch-pytest-variance-wave4-1214.md [burst_lander
  round 3]"` and states "Round 3 changed only this study file - the exact path this brief's FILES
  prose names for seat git45 ... and drew the FIX anyway", with the live re-measure
  `files_of` on the prose bullet "One new file per seat: studies/<seat>-<slug>-1214.md ..." ->
  `['One']`. A post-wave-28 row still paid three rounds on the brief-side parse, so the wave-28
  zero is a property of wave-28's rows, not of the lander's gate.
- **Age separates filing cohorts, not FIX status.** The wave-28 age bands (5483-9473 s fresh,
  n=5; 14780-19049 s mid, n=7; 21945-22530 s aged, n=4) are three filing cohorts with one form
  each; ranking
  wave-28 rows by filed->squash age would read the five fresh rows as "fast and clean" and the
  five aged as "slow" - the censoring artefact git43 rejected in wave-4 (rule 5) and git30 in
  wave-7 (rule 5). The FIX leg itself is NIC; the nearest dated scale is git47's FIX->LANDED
  median 1603 s (n=4, 2026-12-14), cited, never pooled.

### Set F / Set K detail (tier Mq, 2026-12-14)

| Landing | Landed (M) | Own-row marker? | Quoted marker / why excluded |
|---|---:|---|---|
| `318098e` git29 `t_261211022213ee3517` | 2026-12-12T18:40Z | **yes, round 3** | "`Scope note (burst_lander round 3 FIX, answered): the FIX named this file as`"; landed file `studies/ready-but-todo-anomaly-1210.md` |
| `1e04f00` git21 `t_261211022205d0d2a7` | 2026-12-12T18:40Z | **yes, round 3** | "`## FIX response (burst_lander round 3 - answer this first)`"; landed file `studies/pulse-revert-outcomes-1210.md` |
| `0d7f0c1` git43 `t_26121217005717e83b` | 2026-12-12T20:25Z | **yes, round 1** | "`## The lead's FIX (burst_lander round 1), answered first - GATES.md`"; landed file `studies/git43-wave204-landing-1212.md` |
| `d0e3856` git8 `t_2612141213382acc93` (wave-28 row 10) | 18:29:08Z | no | "a pair row with a `## FIX answer` block in its landed carrier" - method text about git6; the only send-back it quotes names git6's path |
| `6c2254c` git48 `t_261214142244e54f2e` (wave-28 row 12) | 18:29:13Z | no | five `## FIX answer` mentions, each naming git33/git44/git48's **wave-4 and wave-16** rows, not `t_261214142244e54f2e` |
| `7835cc3` git50 `t_261214121402f077e5` (wave-28 row 13) | 18:29:15Z | no | "`## FIX answer (burst_lander round N ...)` attached to this row) vs subject matter" - a Method sentence |
| `2c82f97` git16 `t_2612141658011777b0` (wave-28 row 14) | 18:29:24Z | no | mentions "HELP round 4" about git13/14/16/19/27/42 of the wave-24 band (cited), and git16's 2026-12-11 row - not this row |

### Context (not pooled): predecessor recovery scales (tier Mq/B, 2026-12-14)

| Measure | n | Value | Source |
|---|---:|---|---|
| Wave-16 evidenced recovery | 6 landings | 3/6 = 50.0%, markers 1/2/3, 3/3 carriers | `studies/git48-fix-landed-recovery-wave16-1214.md` (landed `6c2254c` 18:29:13Z) |
| Wave-7 evidenced recovery | 15 landings | 4/15, all carriers, all landed on round 2 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 15:28:14Z) |
| Second cohort (7b) own-row markers | 8 landings | 0/8, all landed `.md` in one sweep | `studies/git50-fix-to-landed-wave7b-1214.md` (landed `7835cc3` 18:29:15Z) |
| Landings since 1212T00Z (form census) | 1551 | study 1170 / carrier 103 / docs 131 / other 147 | measured this run (tier M) |
| Own-row markers by form | 1551 | carrier 68/103 (66.0%), study 3/1170 (0.26%), docs 0/131, other 0/147 | measured this run (tier M) |
| Carriers in the 49-landing carrier-free window | 49 landings | 0 carriers (16:13Z-18:59Z) | measured this run (tier M) |
| Form-change landing rate | 7 / 8 | form changes 7/7 PASS vs identical-form repeats 0/8 PASS | `tests/test_git47_post_fix_ready_quality_1214.py` |
| FIX->LANDED / FIX->re-READY | 4 / 4 | 1603 s / 911 s; identical-form repeat interval 1622 s (n=5) | `tests/test_git47_post_fix_ready_quality_1214.py` |
| FIX->READY (P13 paired trips) | 13 | median 1274 s (G1 548 s n=6; G7 1597.5 s n=4) | `tests/test_git39_fix_to_ready_cycle_time_1214.py` |
| Post-wave-28 own-row FIX | 1 landing | git45 round 3 at 19:58:31Z on the prose-FILES ground | `158c30f` (in HEAD, tier M/Mq) |

Wave-28's 0/16 sits inside these scales without proving them: it is below wave-16's 3/6 = 50.0%
and wave-7's 4/15 because the cohort contains no aged carrier rows at all, not because recovery
got cheaper; and its zero markers match the second-cohort 7b zero (0/8, 2026-12-14) - two cohorts
in one day that delivered the allocated `.md` first-try.

## Findings

F1. **Wave-28's recovery is empty: 0/16 evidenced, 0 markers, 0 carriers, 0 in-clone round-1
    branches.** All 16 payloads were re-scanned line by line on 2026-12-14; the three loose
    matches are quotations about other rows (git6, git33, git44). Each row id is named by exactly
    one commit in `git log --all`, `git fsck --unreachable` is 0, and `--merges` since
    2026-12-14T00:00:00Z is 0, so no second landing and no rework branch exists here. This is the
    first pass in this seat's recovery family with an empty recovery set.
F2. **The empty set is a measurement, not a censor, because the study form can carry its own
    marker.** Set K: three dated study-form landings (`318098e`, `1e04f00`, `0d7f0c1`,
    2026-12-12) each delivered a plain `studies/*.md` and quote their own round token in a
    self-heading. The wave-16 censoring rule ("a direct `.md` landing carries no in-clone round
    evidence") is therefore retired for the study form, and the residual censor is only the
    hub-side note (a FIX answered before a single land, or a send-back whose answer the builder
    dropped before landing) - stated in Limits, not smoothed.
F3. **0/16 carriers, inside a 49-landing carrier-free window.** Carriers are the accepted
    post-FIX form in every prior studied batch; wave-28 delivered none, and the seven passes
    either side of it (16:13Z-18:59Z) hold 49 landings and 0 carriers. The carrier form is not
    banned - 3 carriers land after the window (19:14Z, 19:29Z, 19:58Z) - so the window is a
    property of the rows routed into it, not of a form change in the fill.
F4. **The brief-side FILES ground was still unfixed after wave-28.** `158c30f` (2026-12-14T19:58:31Z)
    paid round 3 on "changed files outside the brief's FILES: studies/git45-...md" after changing
    only that study file, with the live `files_of` re-measure on the prose bullet returning
    `['One']`. So the wave-28 zero cannot be read as "the ground was repaired"; the wave-28 rows
    simply did not draw it. What distinguishes them is not in this clone: their briefs' FILES
    text is NIC, and this file does not infer it.
F5. **The cohort's mouth is three filing cohorts wearing one form.** Ages 5483-9473 s (fresh,
    5 rows), 14780-19049 s (mid, 7 rows) and 21945-22530 s (aged, 4 rows) - a 4.1x band ratio
    (22530/5483) that is exactly the filing split (4 + 7 + 5 = 16). Filed->squash age is a
    filing-cohort clock in wave-28 exactly as it was in wave-16 (4.69x) and wave-7; it is not a
    recovery measure.
F6. **The eight refilled seats emptied by landing, 15 min before probe.** For each of the eight
    seats this fill refills, the wave-28 pass row is that seat's last landing before the fill
    row `t_261214184344301343` was filed at 2026-12-14T18:43:44Z (measured 2026-12-14, 8/8). The
    brief's "routing-out/lease expiry" wording (tier B) is not what the clone shows; the fill is
    a zero-open refill. git40's overlap with the blocked list at probe is a blocked-seat fact
    owned by git40's row, cited not judged here.
F7. **Every wave-28 landing is one commit, one file, one seat - so the landed-file gauge and the
    commit gauge agree for 16/16.** Unlike the wave-16 carriers (0/3 study paths materialized at
    freeze, 0/92 fleet-wide), all 15 wave-28 study paths exist in-clone as the landed files
    themselves and the 16th is a docs pair. A recovery study that reads "landed" off the commit
    gauge and the deliverable off the file gauge sees no gap in wave-28.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Read a study-form landing as first-try on the strict own-row marker (send-back naming this landing's own path, or a self-heading quoting its own send-back and round token on the same line) - never as censored; keep the censor only for the hub-side note.** Deciding numbers: 0/16 wave-28 markers under that rule vs 3 loose matches that are all other-row citations (git6, git33, git44); 3 dated study-form landings since 2026-12-12 carry their own marker (`318098e`, `1e04f00`, `0d7f0c1`), so the form is capable; 16/16 rows have exactly one commit in `git log --all`, 0 unreachable objects, so no hidden round. Falsifiable next wave: a study-form landing that quotes its own send-back for its own row (a false "first-try"), or a same-form post-FIX resubmission that carries no marker (a false "0 evidenced"), refutes it. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When a wave reports 0 evidenced recoveries, publish the form census with it - a 0-carrier pass is a different zero from a 3-carrier pass, and only the form census tells them apart.** Deciding numbers: wave-28 0/16 evidenced with 0/16 carriers inside a 49-landing carrier-free window (16:13Z-18:59Z) vs wave-16 3/6 = 50.0% evidenced with 3/3 carriers; base rate since 2026-12-12T00:00Z is 68/103 carriers with own-row markers vs 3/1170 study-form landings (0.26%); 3 carriers still land at 19:14Z/19:29Z/19:58Z, so the window is row-mix, not a form ban. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Price a recovery as rounds-lost-to-a-form, never as filed->squash age.** Deciding numbers: wave-28 age bands 5483-22530 s (4.1x) are three filing cohorts with one form each and 0/16 markers; wave-16's 4.69x band ratio was the same artefact (14727 s carriers vs 3140 s direct studies) and its FIX leg is NIC because `notes_of` drops the event `at` (`burst/supervisor.py:100-106`); the nearest dated scales are git47's FIX->LANDED 1603 s (n=4) and repeat interval 1622 s (n=5), cited never pooled. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Keep the brief-side FILES repair as the standing rule at the fill (a literal path line), and record its falsification test rather than its success.** Deciding numbers: re-measured live 2026-12-14 at HEAD `606b1c1`, `files_of(['One new file per seat: studies/<seat>-<slug>-1214.md per allocation above'])` -> `['One']`, on the seat-prefixed line `['git48']`, on this cycle's bullet `- git48: studies/git48-fix-landed-recovery-wave28-1214.md (new, only changed file)` -> `['git48', 'only']`, and only a bare path line returns the path; `158c30f` (19:58:31Z, after wave-28) still paid round 3 on that ground, so the repair is a standing rule with a live counter-example, not a settled win. | 4 | 4 | 5 | 3 | 3 | **19** |
| 5 (REJECTED) | **Infer wave-28's FIX status from the pass's shape - a big 16-row burst in 52 s with no carriers must have drawn a FIX somewhere, so treat the zero as unreadable.** Deciding numbers against: 49 landings in the 16:13Z-18:59Z window carry 0 carriers and 0 markers on the same rule, so the zero is the window's property, not one pass's artefact; 16/16 rows have exactly one commit and 0 unreachable objects, so a hidden round would need a hub note, and a hub note is exactly what `notes_of` drops; the second-cohort 7b zero (0/8, `7835cc3`, 2026-12-14) is the same reading and it landed. | 1 | 2 | 3 | 4 | 1 | **11** |

**Winner: rule 1 - the strict own-row marker, applied to the study form.** It is the only rule
that converts the wave-28 zero from "unreadable" into a number, and it is the rule the next
recovery study needs first: with 0/16 in wave-28 the recovery set is empty, and the only honest
recovery statement left is per-row marker evidence. Rule 2 keeps the zero from being quoted
without its form census. Rule 3 keeps the next wave's timing honest while hub FIX seconds stay
NIC. Rule 4 keeps the fill-side repair alive with its counter-example dated. Rule 5 is rejected
on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED seconds are NIC per row.** No board database in this clone;
  `burst/supervisor.py:100-106` `notes_of` returns only `{by, note}` and drops the event `at`.
  FIX->re-READY and FIX->LANDED point values are NIC for wave-28 (there is no FIX to time
  anyway); the computable legs are filed->squash (D->M) and the marker value (Mq). No FIX leg is
  interpolated, and no hub window for wave-28 is quoted - this brief relays none.
- **The residual censor is hub-side only.** A FIX answered before a single land, or a send-back
  whose answer the builder dropped before landing, leaves no trace in the payload; Set K shows
  the form is capable of carrying a marker (3 dated instances) but cannot prove a marker was
  never dropped. So "0/16 evidenced" is a lower bound of zero - it is not "no FIX ever occurred".
- **The marker value is the lander's own token, never a submission count.** No `burst_lander
  round N` token exists in any wave-28 payload, and builder self-labels count inconsistently
  (the wave-16 study's rule, 2026-12-14), so no per-row round count is reconstructed.
- **The 16-row cohort's briefs' FILES text is NIC.** Wave-28's rows came from fills
  cycle396-424 (measured from the fill tags), and this clone holds no brief text, so the file
  states the observed zero and does not infer the brief format that produced it. The
  post-wave-28 counter-example `158c30f` (19:58:31Z) quotes its own prose FILES bullet and is
  cited as evidence the ground was still live, not as evidence about wave-28's rows.
- **Small, selected n; one clone, one day.** n=16 landings, 0 recoveries, one pass, one day. The
  0/16 and the 0-carrier rates are counts, not fleet prevalence. The 1551-landing base rate is
  the same-day first-parent history in this clone only; rows landed on other branches, and
  hub-side events, are outside it.
- **The base rate's own-row marker is a payload scan, not a hub record.** A landing whose FIX
  answer was rewritten before landing reads as clean; a payload quoting another seat's (or its
  own seat's other row's) send-back is excluded by the discriminator stated in Method, and the
  two scan shapes were reconciled against each other (68 carriers vs 3 study-form, the latter
  hand-verified).
- **Sibling overlap, bounded.** git31 owns the wave-28 pass table and probe facts; git48
  wave-16 and git50 7b own the predecessor recovery classifications and are cited, not
  re-derived; git30/git43/git33/git44 own the wave-6/7 and wave-4 marker discipline; git39/git47
  own the FIX-leg scales; git40 owns the blocked-seat overlap named in F6. Their numbers
  supersede the tier-B context quoted here if they land.
- **Blocked rows are cited, not edited.** The brief lists thirteen blocked seats
  (git1,2,9,10,13,14,16,19,21,24,27,40,42); this study does not re-judge or edit them and does
  not count them as wave-28 landings beyond the measured git40 fact in F6. Fleet repo only; one
  study file; no engine/bot code, keys or account ids.
- **Not measured here:** the builder-tip clock (0/16 readable pre-squash objects, matching
  git31's 0/16 measurement of 2026-12-14 at an earlier HEAD), the hub verdict clock (NIC), the
  wave-28 pass's rank among all passes of the day (57 passes measured here; git31 reports 54 at
  an earlier HEAD - both are this clone's own counting), and the engine/bot/site code paths
  (out of scope for this row).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8 cycle434): eight seats refilled (git25,31,35,37,39,40,48,50); probe facts claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, scoped landed >=1786; no wave-28 hub window | 2026-12-14 | data (0d) | Allocation, probe facts (tier B), hub-window NIC |
| S2 | `git log --first-parent` measured this run at freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z): 335 board-row landings 2026-12-14T04:41:41Z-21:29:23Z in 57 passes; wave-28 = 16 contiguous rows 18:28:38Z-18:29:30Z; 16/16 row ids named by exactly one commit in `git log --all`; `git fsck --unreachable` 0; `--merges` 0 since 1212T00Z; 1551 landings since 1212T00Z | 2026-12-14 | tool (git measurement) | Tier-M cohort, ages, closure checks, base rate |
| S3 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (landed `985c78b` 2026-12-14T21:43:58Z): the wave-28 pass's 16-row table, 52 s span, 0/16 builder tips, probe facts, and the note that this brief relays no hub window | 2026-12-14 | tool (0d) | Pass definition cross-check (independently reproduced here), hub NIC |
| S4 | `studies/git48-fix-landed-recovery-wave16-1214.md` (landed `6c2254c` 2026-12-14T18:29:13Z): wave-16 3/6 = 50.0% evidenced, markers 1/2/3, all carriers; the direct-`.md` censoring rule; `files_of` three-shape re-measure | 2026-12-14 | tool (0d) | Predecessor classification, the censoring rule this file retires |
| S5 | `studies/git50-fix-to-landed-wave7b-1214.md` (landed `7835cc3` 2026-12-14T18:29:15Z): second cohort 0/8 own-row markers, all landed `.md` in one sweep; `files_of` shape table | 2026-12-14 | tool (0d) | The dated prior zero to compare |
| S6 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 2026-12-14T15:28:14Z): wave-7 4/15 evidenced, all carriers, round 2; filed->squash is a filing-cohort clock | 2026-12-14 | tool (0d) | Carrier-form recovery pattern |
| S7 | `318098e`, `1e04f00`, `0d7f0c1` landed diffs (2026-12-12T18:40Z, 18:40Z, 20:25Z): the three study-form own-row markers, quoted verbatim above | 2026-12-12 | tool (landed diff) | Set K; the censoring lift |
| S8 | `158c30f` (git45 `studies/git45-batch-pytest-variance-wave4-1214.md`, landed 2026-12-14T19:58:31Z): round-3 own-row FIX quoting the prose-FILES ground and the live `files_of` -> `['One']` re-measure | 2026-12-14 | tool (landed diff) | Post-wave-28 counter-example (F4) |
| S9 | `superleader/files_disjoint.py:79-115` (`_clean_entry` first-token rule); live re-measure 2026-12-14 at HEAD `606b1c1`: prose -> `['One']`, seat-prefixed -> `['git48']`, this cycle's bullet -> `['git48','only']`, bare path -> the path | 2026-12-14 | tool (0d) | FILES ground, rule 4 |
| S10 | `burst/supervisor.py:100-106` (`notes_of` drops the event `at`) | 2026-12-09 to 2026-12-14 | tool | NIC boundary for hub FIX/READY instants |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS; FIX->re-READY 911 s (n=4), FIX->LANDED 1603 s (n=4), repeat interval 1622 s (n=5) | 2026-12-14 | method | FIX-leg scales (NIC here, cited) |
| S12 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | method | FIX-leg scale (NIC here, cited) |
| S13 | `d0e3856`, `6c2254c`, `7835cc3`, `2c82f97` landed diffs (2026-12-14T18:29:08Z-18:29:24Z): the wave-28 loose-marker hits, each naming another row - the discriminator examples | 2026-12-14 | tool (landed diff) | Other-row citation rule (Method, Set F detail) |
| S14 | `tools/study_freshness_check.py` (read 2026-12-14); `ls tools/` shows no `test_study_door.py` in this clone | 2026-12-14 | tool | Freshness gate, door absence |

Dated tally: S1-S14 = 14 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n, plain
ratios of the counts above, and stdlib `datetime` interval arithmetic; every median/ratio was
recomputed 2026-12-14 at HEAD `606b1c1`.

## CHECK

Brief CHECK: `test -f studies/git48-fix-landed-recovery-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-fix-landed-recovery-wave28-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git48-fix-landed-recovery-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git48-fix-landed-recovery-wave28-1214.md`
added; the pre-existing harness `opencode.json` edit is restored to HEAD content before the
commit and never staged.

## FILES

studies/git48-fix-landed-recovery-wave28-1214.md (new, this file only)