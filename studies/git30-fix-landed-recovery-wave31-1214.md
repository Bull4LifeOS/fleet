# git30 fix-landed-recovery-wave31 1214: wave-31 is the first measured non-zero recovery wave - 3/17 rows carry own-row FIX markers (2 landed in-window + 1 censored rescue), and filed->squash age would have screened them at 33% precision

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-wave31-1214` · Seat: git30 · This row: `t_26121419333756a073`
(SL-GOAL fill9 cycle438; filed 2026-12-14T19:33:37Z by row-id decode, tier D) · Scope: of the
17 rows in the wave-31 block (16 batch landings in the git committer window
2026-12-14T19:14:05-19:29:38Z, tier M, hub window 2026-12-14T19:16:41-19:32:02Z, tier B; plus
git34's blocked-row rescue pair prepared inside the same window), which landings came back
from a FIX, what did the recovery path look like (rounds evidenced, delivery form, and how
much of the FIX->LANDED leg is readable in-clone when the hub FIX/READY seconds are not), and
which single rule should a lead apply at the next wave so a recovery is not priced by the
wrong clock and an unlanded rescue is not read as a landing?

Gap-only vs the wave-31 siblings (cite landed rows, do not duplicate): git3
(`studies/git3-double-landing-wave31-rework-1214.md`, landed `03df352` 2026-12-14T21:13:37Z)
owns the block's composition, board ages, the zero-double repeat scan, the salvage/worktree
rework paths and git3's own recovery legs; git34
(`studies/git34-help-escape-resolution-rate-wave31-1214.md`, landed `6fbca38`
2026-12-14T20:13:32Z) owns the git34 seat's blocked-stock escape (its refill row
`t_261214193338996dbb` landing at 20:13:32Z, filing->landed 2394 s); git7 owns claimed->land
cycle time; git11/git28 own seat pace and claim ages; git9 owns blocked-seat recovery; git38
owns verdict cluster timing. This file owns the recovery classification of the same block -
which landings are FIX recoveries, by which form, at which evidenced round - and the deciding
rule. It cites the siblings instead of re-deriving their legs.

FILES: studies/git30-fix-landed-recovery-wave31-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave31-1214.md` answering the
  fill9 cycle438 git30 allocation: FIX->LANDED recovery on the wave-31 block (the 17 rows:
  16 batch landings at git window 2026-12-14T19:14:05-19:29:38Z, tier M, hub window
  2026-12-14T19:16:41-19:32:02Z, tier B; plus git34's rescue pair prepared 19:21:53-19:22:00Z
  inside the window). Done-when: question; method (row sets + time fields + bands); results
  table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope;
  >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Reuse the house method this slug already has, not a new one: the wave-6, wave-7
  and wave-20 git30 studies (`studies/git30-fix-landed-recovery-wave6-1214.md`,
  `studies/git30-fix-landed-recovery-wave7-1214.md`,
  `studies/git30-fix-landed-recovery-wave20-1214.md`, all 2026-12-14; wave-20 landed
  `89d8ddd` 19:14:14Z - itself a wave-31 batch landing) fix the classification rule: a
  landing counts as a FIX recovery only when its own landed content carries the round-N FIX
  (a `## FIX answer` section or a round-N-FIX test docstring quoting `[burst_lander round
  N]`); filed->squash ages come from row-id decode (tier D) plus git committer times (tier M);
  hub FIX/READY note seconds are NIC because `burst/supervisor.py` `notes_of` drops the event
  `at`; the recipe is scored. Gap this file fills: no row has classified the wave-31 block by
  FIX recovery, and wave-31 is the first measured block since wave-7 with own-row FIX markers
  (3/17) AND the first whose recovery is censored mid-leg (git34's rescue pair sits on a
  `burst/<row>` branch, not on main, at this freeze) - which is exactly the case the wave-20
  rule 2 bracket was written for, now testable.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `606b1c1` (committer
  2026-12-14T21:29:23Z, tier M) with stdlib `datetime` and git reads (`%cI` normalised to
  UTC with `TZ=UTC`, `--first-parent`, `rev-list --parents`, `log --all --grep=<row>`,
  `for-each-ref --contains`, `fsck --unreachable --no-reflogs`, `merge-base --is-ancestor`,
  `show --numstat`); audit freeze 2026-12-14T22:17Z. The 16 batch squashes are two
  contiguous first-parent runs, 2026-12-14T19:14:05-26Z and 19:29:15-38Z, each commit
  single-parent (2 words per `rev-list --parents`). The rescue pair `cff8db6` 19:21:53Z +
  `bb95a1d` 19:22:00Z lives on `refs/remotes/origin/burst/t_26121410074378f380` and is NOT
  an ancestor of `origin/main` at this freeze (`merge-base --is-ancestor` fails for both).
  The hub window 19:16:41-19:32:02Z is tier B; per-row hub FIX/READY note seconds are NIC in
  this clone (no board export; `notes_of` drops `at`). The fills' brief texts are NIC in this
  clone, so per-fill FILES shapes for other rows are unmeasured; this row's own brief
  (cycle438) is quoted verbatim (tier M) for the parse-shape measurement.
- **PLAN:** (1) fix the wave-31 block by the 16 squashes and the tier-B hub window, adopting
  git3's landed cohort definition (cite); (2) decode each row-id filing time and compute
  filed->squash with stdlib `datetime`; (3) classify each landing by delivery form and by
  own-row FIX evidence (verbatim scan of each landed diff for `[burst_lander round N]` /
  `## FIX answer` / round-N-FIX docstrings, with every case-insensitive `fix` hit read line
  by line to separate own-row markers from citations-of-other-rows); (4) bound rounds with
  first-parent main naming commits, `--all` naming commits, `burst/<row>` refs and
  unreachable objects; (5) price the censored rescue's legs at both censor bounds (freeze and
  run) and test the age screen against wave-7's cited FIX band; (6) re-measure `files_of` on
  the cycle438 FILES shapes; (7) score a ranked recipe; (8) checker sub-agent runs the brief
  CHECK, freshness and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates (NIC stated
  where a leg cannot be computed); ranked recipe with deciding numbers; limits/unscanned
  scope stated; freshness exit 0; only this file in the committed diff; full suite green.

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check for this note;
re-measured 2026-12-14 this run, `tools/` holds only `study_freshness_check.py`, so per
in-tree precedent (`studies/git3-double-landing-wave31-rework-1214.md` and
`studies/git34-help-escape-resolution-rate-wave31-1214.md`, both 2026-12-14) the note ships
inside the deliverable; no door pass is claimed.

## Question

For the 17 rows of the wave-31 block on 2026-12-14 (git committer window 19:14:05-19:29:38Z,
tier M; hub LANDED window 19:16:41-19:32:02Z, tier B), which landings came back from a FIX,
what did the recovery path look like (rounds evidenced, what changed in the delivery form,
and how much of the FIX->LANDED leg is measurable in-clone), and which single rule should a
lead apply at the next wave so that a real recovery is priced by the right clock, an
unlanded rescue is not counted as a landing, and a clean row's age is not read as rework?

One-line answer: **wave-31 is the first measured non-zero recovery wave since wave-7: 3 of 17
rows (17.6%) carry own-row FIX markers - git38 and git14 landed in-window on round 2 by a
form change (study+test carrier, both on the brief-parse ground), and git34's row survived
rounds 1-3 plus a round-3 send-back whose rescue pair (`cff8db6` 19:21:53Z carrier +
`bb95a1d` 19:22:00Z study, 7 s apart) is READY on a `burst/<row>` branch but NOT on main at
this freeze (landing censored > 7650 s). The other 14 rows are round-1 landings: 14/16 batch
rows named by exactly one main first-parent commit, 0 branch refs, 0 unreachable objects.
Age screens the block badly: 6/16 batch ages sit inside wave-7's FIX band (9518-12872 s) with
only 2/6 real recoveries (33% precision) and the deepest recovery (git34) is invisible to age
(its two ages, 4474 s and 38290 s, straddle the band). The FIX leg itself is NIC (hub note
seconds absent), so the deciding feature is own-row markers plus the first-parent main
naming-commit count, never age - and a branch-side READY is quoted as a censored landing,
never as a landed one. DECIDED: classify recoveries by own-row markers + first-parent naming
count; quote the rescue as (rounds evidenced, form change, censor at freeze), and require
`merge-base --is-ancestor` main-side evidence before any FIX->LANDED point (ranked rule 1
and 2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq =
quoted inside a landed or branch-side carrier, B = brief/hub relayed, D = derived from the
row id, NIC = not in clone):

- **Set W31 — wave-31 batch cohort (tier M + D, n=16 rows / 16 seats, 2026-12-14).** The 16
  commits on main's first-parent line, 2026-12-14T19:14:05-26Z (batch A, 8 commits, 21 s
  span) and 19:29:15-38Z (batch B, 8 commits, 23 s span), one per landed row, matching the
  brief's 16 emptied seats (batch start-to-start 910 s, the standing ~900 s sweep cadence
  cited from `studies/git1-double-landing-wave8-rework-1214.md`, 2026-12-14). Cohort
  definition adopted from git3's landed study (cite, not re-derived): same 16 rows, same git
  window, hub window 19:16:41-19:32:02Z with git3's measured hub offset bracket
  [144, 156] s. Each commit is single-parent (2 words in `rev-list --parents`, re-measured
  this run). Row ids decode to filing times (tier D). Time fields: `t(filed)` = row-id
  decode, `t(squash)` = commit committer time (`%cI` to UTC), `age` = squash - filed.
  `t(FIX)` and `t(re-READY)` are NIC (below).
- **Set R — the blocked-row rescue (tier M + Mq, n=1 row, 3 commits, 2026-12-14).** git34's
  row `t_261214084343d8ff42` (filed 08:43:43Z, tier D; fill9 cycle382 allocation
  double-landing-wave4, quoted from the carrier): land 1 = `1af06d7` 2026-12-14T09:58:17Z on
  main (test carrier `tests/test_git34_round3_escape_rate_1214.py`, +457), which quotes the
  round-1 FIX (`FIX (lead, burst_lander round 1): "changed files outside the brief's
  FILES..."`); the round-3 send-back `FIX: changed files outside the brief's FILES:
  studies/git34-double-landing-wave4-1214.md [burst_lander round 3]` is quoted verbatim in
  the rescue study `bb95a1d` (tier Mq, branch-side); the rescue pair = carrier `cff8db6`
  19:21:53Z (+279 `tests/test_git34_double_landing_wave4_1214.py`) + study `bb95a1d`
  19:22:00Z (+148 `studies/git34-double-landing-wave4-1214.md`), 7 s apart, on
  `refs/remotes/origin/burst/t_26121410074378f380`. Landing status: censored - neither commit
  is an ancestor of `origin/main` at this freeze (measured, `merge-base --is-ancestor` fails
  for both).
- **Set F — evidenced FIX recoveries (tier Mq, n=3).** A landing counts as a FIX recovery
  only if its own delivered content carries its own row's round-N FIX marker, the house
  criterion the wave-6/wave-7/wave-20 git30 studies fixed. In wave-31: git38 `ac3291c`
  (`## Scope note (answers the burst_lander round 1 FIX, quoted verbatim)` +
  `> FIX: changed files outside the brief's FILES: studies/git38-verdict-cluster-timing-wave21-1214.md [burst_lander round 1]`),
  git14 `42c5ffd` (test docstring `The parser facts that drew the round-1 FIX, re-measured
  on this HEAD` with its own slug re-measured: `- git14 help-escape-resolution-rate-wave22:
  ...` -> `['git14']`), git34's row (round-3 send-back quoted above). Every case-insensitive
  `fix` hit in all 17 landed diffs was read line by line (hits: git30 116, git34 41, git32
  84, git29 64, git3 23, git7 23, git38 16, git49 15, git47 9, git28 6, git17 6, git14 1,
  git12 1, git9/git11/git19/git2 0): the remaining hits are prose or citations of other
  rows' histories (wave-7's classification, git32's wave-13 row `t_26121413403841392c`,
  git3's wave-13 rows), none is an own-row marker for its own row.
- **Set N — no-FIX landings (tier M + D, n=14).** All 14 delivered their allocated file in
  round 1: 12 study `.md`, git12 two `docs/next_rows/` files, git2 a `skills/` edit
  (+3/-3). A studies-only diff that drew an outside-FILES FIX would have had to change form
  to land, so landing in the allocated form is evidence of no form-changing FIX (not proof
  of zero FIX notes, see Limits).
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`): 4/15 (26.7%) evidenced FIX
  recoveries, all test carriers, all landed on round 2 by a form change; filed->squash
  9518-12872 s (median 10616.5 s) for the recoveries, 1396-1451 s for the 8 fill18 refills,
  5736-9304 s for the three long-lived non-FIX rows. Wave-20 cohort (my own
  `studies/git30-fix-landed-recovery-wave20-1214.md`, landed `89d8ddd` 19:14:22Z's batch
  position 5): 0/5 evidenced recoveries, 5/5 single naming commit, 4/5 ages inside wave-7's
  band. Wave-13 (`studies/git32-fix-landed-recovery-wave27-1214.md`): 2/4 recoveries, all
  round 1->2 except git32 round 1->3. Leg scales (cited, never pooled): git46
  FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), end-to-end 1643 s (n=4); git47
  FIX->LANDED median 1603 s (n=4), form changes 7/7 PASS vs identical-form repeats 0/8
  PASS; git39 FIX->READY median 1274 s (n=13). All 2026-12-14.
- **Bands.** Delivery form (study `.md` only / study+test / docs / skills edit); FIX evidence
  (own-row marker vs none); rounds evidenced (1 / 2 / 3 / >=3); filing cohort (13:11-15:50Z
  n=8 vs 16:25-17:08Z n=3 vs 18:21-19:06Z n=5, plus the rescue row's 08:43Z filing n=1);
  age band relative to
  wave-7's FIX band (9518-12872 s in vs out vs above); landing status (landed on main vs
  branch-side censored); study-file gauge (materialized vs deferred). Every rate states its
  denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W31/R — the 17 wave-31 rows, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Land / prep (M, UTC 2026-12-14) | Age filed->land | Form | Own-row FIX evidence | Main fp commits naming row | `--all` commits | Landing status at freeze |
|---:|---|---|---|---:|---|---|---:|---:|---|
| 1 | git29 · `t_261214154040154fbd` | 15:40:40Z | `47474ed` 19:14:05Z | 12805 s (213.4 min) | study `.md` (+268) | none | 1 | 1 | landed on main |
| 2 | git9 · `t_2612141451072d0911` | 14:51:07Z | `6c7c1db` 19:14:07Z | 15780 s (263.0 min) | study `.md` (+203) | none | 1 | 1 | landed on main |
| 3 | git3 · `t_26121413403343b279` | 13:40:33Z | `d6a27e4` 19:14:09Z | 20016 s (333.6 min) | study `.md` (+127) | none (cites other rows) | 1 | 1 | landed on main |
| 4 | git7 · `t_26121413403706674a` | 13:40:37Z | `b3335d7` 19:14:12Z | 20015 s (333.6 min) | study `.md` (+221) | none | 1 | 1 | landed on main |
| 5 | git30 · `t_261214154042f9a03e` | 15:40:42Z | `89d8ddd` 19:14:14Z | 12812 s (213.5 min) | study `.md` (+370) | none (states criterion) | 1 | 1 | landed on main |
| 6 | **git38 · `t_261214155053436ab9`** | 15:50:53Z | `ac3291c` 19:14:22Z | 12209 s (203.5 min) | study `.md` +143 + test +242 | **round-1 FIX quoted verbatim (brief-parse ground)** | 1 | 1 | landed on main |
| 7 | git28 · `t_26121415403875aac0` | 15:40:38Z | `5232bb6` 19:14:24Z | 12826 s (213.8 min) | study `.md` (+373) | none | 1 | 1 | landed on main |
| 8 | git11 · `t_261214182111dd07d4` | 18:21:11Z | `021b961` 19:14:26Z | 3195 s (53.2 min) | study `.md` (+205) | none | 1 | 1 | landed on main |
| 9 | git19 · `t_261214163548ea22b9` | 16:35:48Z | `73317f7` 19:29:15Z | 10407 s (173.4 min) | study `.md` (+238) | none | 1 | 1 | landed on main |
| 10 | **git14 · `t_261214162558ea47de`** | 16:25:58Z | `42c5ffd` 19:29:20Z | 11002 s (183.4 min) | study `.md` +369 + test +465 | **round-1 FIX (docstring, brief-parse ground)** | 1 | 1 | landed on main |
| 11 | git2 · `t_261214170843dcea1f` | 17:08:43Z | `056e2a9` 19:29:22Z | 8439 s (140.7 min) | skills edit (+3/-3) | none | 1 | 1 | landed on main |
| 12 | git32 · `t_26121418211880e316` | 18:21:18Z | `93427ad` 19:29:25Z | 4087 s (68.1 min) | study `.md` (+250) | none (cites own wave-13 row) | 1 | 1 | landed on main |
| 13 | git47 · `t_2612141311192848cc` | 13:11:19Z | `303bf21` 19:29:28Z | 22689 s (378.1 min) | study `.md` (+204) | none | 1 | 1 | landed on main |
| 14 | git49 · `t_261214182124cd53b3` | 18:21:24Z | `ea07e35` 19:29:30Z | 4086 s (68.1 min) | study `.md` (+240) | none | 1 | 1 | landed on main |
| 15 | git12 · `t_261214183943cd4db4` | 18:39:43Z | `3e021ab` 19:29:36Z | 2993 s (49.9 min) | 2 docs (+20 each) | none | 1 | 1 | landed on main |
| 16 | git17 · `t_2612141906481ea685` | 19:06:48Z | `53dd4b8` 19:29:38Z | 1370 s (22.8 min) | study `.md` (+143) | none | 1 | 1 | landed on main |
| 17 | **git34 · `t_261214084343d8ff42`** | 08:43:43Z | land 1 `1af06d7` 09:58:17Z; rescue pair `cff8db6` 19:21:53Z + `bb95a1d` 19:22:00Z | 4474 s to land 1; 38290 s to rescue prep | test carrier (+457); rescue carrier (+279) + study (+148) | **round-1 FIX quoted in land 1; round-3 send-back quoted in rescue study** | 1 (land 1) | 2 | land 1 on main; **rescue censored on `origin/burst/t_26121410074378f380`** |

### Summary bands (n + medians/rates; recomputed 2026-12-14 with stdlib datetime)

| Band | n | Median age filed->land | Range | FIX recoveries | Rounds evidenced | Study-file gauge |
|---|---:|---:|---|---:|---|---|
| Wave-31 batch (16 rows) | 16 | 11605.5 s (193.43 min) | 1370-22689 s | **2/16 = 12.5%** | 14/16 round 1 | 16/16 materialized on main |
| Batch A (19:14:05-26Z) | 8 | 12819 s (213.65 min) | 3195-20016 s | 1/8 = 12.5% (git38) | 7/8 round 1 | 8/8 materialized |
| Batch B (19:29:15-38Z) | 8 | 6263 s (104.38 min) | 1370-22689 s | 1/8 = 12.5% (git14) | 7/8 round 1 | 8/8 materialized |
| Wave-31 block incl. rescue | 17 | - | - | **3/17 = 17.6%** | 14 round 1; 2 round 2; 1 rounds 1-3 + censored | 16/17 materialized |
| Ages inside wave-7's FIX band (9518-12872 s) | 6 | 12108 s | 10407-12826 s | **2/6 = 33.3% precision** | both round 2 | 6/6 materialized |
| Ages above the band | 4 | 18948 s | 15780-22689 s | 0/4 = 0% | 4/4 round 1 | 4/4 materialized |
| Ages below the band | 6 | 4041 s | 1370-8439 s | 0/6 = 0% (git34's rescue age 38290 s sits above; its land-1 age 4474 s below) | 6/6 round 1 + 1 censored | 6/6 materialized |

Deciding numbers:

- **3 of 17 rows (17.6%) are evidenced FIX recoveries - the first non-zero recovery rate
  measured on a block since wave-7 (4/15 = 26.7%).** Two landed in-window on round 2 by a
  form change (git38 `ac3291c`, git14 `42c5ffd`, both study+test); one (git34's row) is
  rounds 1-3 plus a round-3 send-back whose rescue pair is censored off-main. All three
  recoveries sit on the same ground family: the brief-parse outside-FILES ground
  (`files_of` first-token rule, re-measured this run).
- **Every wave-31 recovery kept exactly one main first-parent naming commit.** git38 and
  git14 each landed as a single squash (fp = 1, `--all` = 1, 0 `burst/<row>` refs, 0
  unreachable objects) - the round-1 redraw is invisible in-clone; the quoted marker is the
  only round evidence. git34's row has fp = 1 on main (land 1) plus one branch-side commit.
  Rounds are marker evidence; landings are first-parent main commits; the two counters never
  mix.
- **Age screens the block at 33% precision and at most 67% recall - and it would have spent
  a phantom round on four clean rows.** Six batch ages sit inside wave-7's FIX band
  (10407, 11002, 12209, 12805, 12812, 12826 s); only two are recoveries (33.3%). Four clean
  rows (git19, git29, git30, git28) would have been triaged as recovery suspects; the one
  above-band candidate is clean; and git34 - the deepest recovery, 3+ rounds - has both its
  ages outside the band (4474 s and 38290 s). Age is the filing-cohort queue clock
  (batch A median 12819 s vs batch B 6263 s), not a FIX price. This extends the wave-20
  inversion (0/5 recoveries, 4/5 ages in band) from "age over-reads" to "age misreads in
  both directions".
- **The rescue's FIX->LANDED leg is censored, and the censor is the number that matters.**
  Measured: land 1 09:58:17Z -> rescue carrier prep 19:21:53Z = 33816 s (git3 measured the
  same 33816 s independently); filed 08:43:43Z -> rescue prep 38290 s (matches git3);
  carrier->study 7 s; unlanded at freeze 21:29:23Z = 7650 s (carrier) / 7643 s (study), and
  10548 s (study) at this run's wall clock 22:17Z. git3's wave-31 table lists the pair as
  "land 2"; at this freeze neither commit is an ancestor of `origin/main`
  (`merge-base --is-ancestor` fails for both, measured this run), so the honest quote is a
  READY-unlanded rescue with the freeze censor, not a landing and not the 33816 s
  land-to-land span.
- **14/17 rows landed the allocated form in round 1** (12 study `.md`, git12's two
  `docs/next_rows/` files, git2's skills edit), all with fp = 1 and 0 branch refs - the
  same form law as wave-20 (5/5) and wave-7's clean rows.

### Context (not pooled): predecessor recovery scales and the censored leg (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| Wave-7 FIX recoveries (evidenced) | 4 of 15 | - | - | git30 wave-7 study |
| Wave-7 filed->squash, recoveries | 4 | 10616.5 s | 9518-12872 s | git30 wave-7 study |
| Wave-7 filed->squash, fill18 refills (clean) | 8 | 1437 s | 1396-1451 s | git30 wave-7 study |
| Wave-7 filed->squash, long-lived non-FIX | 3 | 9268 s | 5736-9304 s | git30 wave-7 study |
| Wave-20 recoveries / in-band ages | 5 / 4 | - | 0/5 vs 4/5 | git30 wave-20 study |
| Wave-13 recoveries | 2 of 4 | - | r1->r2, git32 r1->r3 | git32 wave-27 study |
| FIX->re-READY (wave-7 legs) | 4 | 911 s | 308-1303 s | git46 wave-7 study |
| re-READY->LANDED (wave-7 legs) | 4 | 732 s | 553-900 s | git46 wave-7 study |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 carrier |
| Form change vs identical resubmit | 7 vs 8 | - | 7/7 vs 0/8 PASS | git47 carrier |
| FIX->READY, all quoted trips (P13) | 13 | 1274 s | 308-10262 s | git39 carrier |
| Wave-31 rescue, land1->rescue prep | 1 | 33816 s | point | this study (git3 corroborates) |
| Wave-31 rescue, filed->rescue prep | 1 | 38290 s | point | this study (git3 corroborates) |
| Wave-31 rescue, unlanded censor at freeze | 1 | 7650 s (carrier) | >7643 s (study); 10548 s at run | this study |
| git34 seat refill (filed->landed) | 1 | 2394 s | point | git34 help-escape wave-31 study |

Wave-31's batch median age (11605.5 s) sits inside wave-7's FIX band, above its recovery
median (10616.5 s) - on age alone the block looks half recovery-heavy. Measured, it is
3/17 markers against 14/17 single-commit round-1 landings.

## Findings

F1. **Wave-31 is the first non-zero recovery block since wave-7: 3/17 evidenced recoveries
      (17.6%), 2/16 (12.5%) landed in-window.** git38 (`ac3291c` 19:14:22Z) and git14
      (`42c5ffd` 19:29:20Z) each quote their own round-1 FIX and landed the round-2 answer as
      study+test carrier; git34's row survived rounds 1-3 and a round-3 send-back. The
      block-context rate is a count on n=17, not fleet prevalence.
F2. **All three recoveries stand on the same ground: the brief-parse outside-FILES FIX.**
      The quoted ground in all three carriers is `changed files outside the brief's FILES:
      studies/<seat>-<slug>-1214.md`, and the root cause is re-measured this run:
      `files_of` on the cycle438 seat-prefixed FILES block returns `['git3', 'only',
      'git30']`, on the prose shape `['One']`, on a seat-prefixed allocation line
      `['git30']` - never the exact path (`superleader/files_disjoint.py` first-token rule).
      The wave-7 mechanism (form change on the brief-parse ground) is live in wave-31 and is
      the whole recovery census.
F3. **The rescue is READY-unlanded, and that is the first measured censored FIX->LANDED
      recovery.** The pair sits on `origin/burst/t_26121410074378f380`; `merge-base
      --is-ancestor` fails for both commits against `origin/main` at freeze 21:29:23Z. The
      quoted span 33816 s (land1->rescue prep) is a build interval across the HELP hold, not
      a landing interval; the only honest FIX->LANDED-ish number is the censor (7650 s and
      growing). git3's "land 2" label was a branch-side reading at a freeze when only the
      branch existed; this study corrects it with main-side ancestry evidence.
F4. **Age is a cohort clock and screens recoveries badly in both directions.** In band
      (9518-12872 s): 6/16 batch rows, 2/6 recoveries (33.3% precision, 4 phantom
      suspects). The deepest recovery has both ages outside the band (4474 s, 38290 s).
      Batch A's median (12819 s) is queue wait to the 19:14Z pass; batch B's (6263 s) to the
      19:29Z pass - matching git3's per-batch medians (12819 / 6263 s, 2026-12-14).
F5. **The recovery form is the wave-7 carrier form, twice landed and once deferred.** 2/2
      in-window recoveries delivered study+test together (the study file materialized on
      main); git34's rescue follows the READY-PATCH precedent (carrier first, study file
      side-committed for the lead's write) and is the wave-31 block's only censored
      deliverable gauge (16/17 materialized).
F6. **Landed-only honesty.** The 3/17 rate conditions on the block's rows; a row that FIXed
      and produced no visible deliverable contributes nothing (hub notes NIC). The brief's
      fourteen blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42, 2026-12-14) are cited,
      not edited, and not counted as wave-31 landings.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Classify a wave's recoveries from own-row markers (quoted `[burst_lander round N]` / `## FIX answer`) plus the main first-parent naming-commit count before quoting any FIX leg - never from filed->squash age.** Deciding numbers: wave-31 3/17 markers (2/16 in-window = 12.5%) against 6/16 ages inside wave-7's band with 2/6 recoveries (33.3% precision, 4 phantom suspects) and git34's both ages (4474 s, 38290 s) outside the band; wave-20 0/5 markers with 4/5 ages in band; wave-7's clean refills (1396-1451 s) and long-lived non-FIX rows (5736-9304 s) both overlapped the FIX band. Falsifiable next wave: a landing with an own-row marker and count = 1 only, or an in-band age with a second naming commit and no marker, refutes the marker rule. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **While hub FIX seconds are NIC, quote a recovery as (rounds evidenced, form change, cohort median lag) and require main-side ancestry before any FIX->LANDED point: `merge-base --is-ancestor <landed> origin/main` must pass, and a branch-side READY is quoted as a censored landing with the freeze bound.** Deciding numbers: git34's rescue pair is unlanded at freeze (ancestry fails for both; censor 7650 s carrier / 7643 s study, 10548 s at run), while git3's table labels it "land 2" - the branch-side reading that this rule stops; git38/git14 landed with fp = 1 each, so their FIX->LANDED point is NIC and the quoted leg scales stay the cited git46 (911 s + 732 s, n=4) / git47 (1603 s, n=4) / git39 (1274 s, n=13). | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | **Spend the round-2 form change on the brief-parse ground immediately: wave-31's 2/2 in-window recoveries both landed as study+test carrier on round 2, and the same ground is still live - re-measured this run: cycle438 FILES parses to `['git3', 'only', 'git30']`, prose to `['One']`, allocation line to `['git30']`, never the path.** Deciding numbers: git38 `ac3291c` (+143 study / +242 test) and git14 `42c5ffd` (+369 study / +465 test) both answered round 1 with the carrier form; git34's rescue pair repeats it (carrier +279 / study +148) with the study gated behind the carrier; wave-7's 4/4 recoveries also changed form; git47 7/7 form-change PASS vs 0/8 identical repeats (2026-12-14). | 5 | 5 | 5 | 4 | 4 | 23 |
| 4 | **Count rounds from markers and landings from first-parent main commits; never convert between the lander's `[burst_lander round N]` counter and the main first-parent count.** Deciding numbers: wave-31 17/17 rows at fp = 1 on main (16/16 batch with `--all` = 1, 0 branch refs, 0 unreachable naming commits) while git34's row carries a round-3 marker and one branch-side commit - the counters disagree by design; git26's cycle417 row (wave-20 series) already showed `--all` = 2 for one round. | 4 | 5 | 5 | 4 | 4 | 22 |
| 5 (REJECTED) | **Screen a wave's recoveries by age band, or count a branch-side READY as a landing.** Deciding numbers against: 4/6 in-band wave-31 rows are clean (33.3% precision) and git34's 3-round recovery is age-invisible; git3's "land 2" for the rescue pair fails `merge-base --is-ancestor` at this freeze; the 33816 s land1->prep span is a HELP-hold interval, not a FIX->LANDED point. | 1 | 2 | 5 | 5 | 2 | 15 |

**Winner: rule 1 first - classify recoveries by own-row markers plus the main first-parent
naming-commit count, and never by age.** It is the only rule that makes wave-31 readable as
3/17 rather than 6/16: the age band would have spent four phantom triage rounds on clean rows
and missed the deepest recovery entirely. Rule 2 keeps the leg honest while hub seconds stay
NIC and stops a branch-side READY from being booked as a landing (the 33816 s trap). Rule 3
puts the round-2 form change on the one ground the block actually shows. Rule 4 separates the
two counters so a 3-round marker and a 1-commit landing are not confused. Rule 5 is rejected
on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED note seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at` (`burst/supervisor.py`,
  re-read verbatim 2026-12-14). FIX->re-READY and re-READY->LANDED point values are NIC for
  all 17 rows; the computable legs are filed->squash/land (D->M), prep intervals on the
  branch (M), the 7 s pair gap (M) and the censors (M). No FIX leg is interpolated.
- **The rescue's landing is censored at freeze; the censor is quoted, not the landing.**
  Freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z); run wall clock 2026-12-14T22:17Z.
  `cff8db6`/`bb95a1d` are unlanded by 7650/7643 s at freeze (10548 s study-side at run). If
  the pair lands later, the FIX->LANDED leg becomes computable as (round-3 FIX, form change,
  land1->final-land span); if it FIXes again, the round counter rises - neither outcome is
  prejudged here.
- **The fills' brief texts are not in this clone.** The cycle438 FILES shapes are measured
  from this row's own brief (quoted verbatim, tier M); the fill2-cycle412, fill3-cycle418,
  fill4-cycle405 and fill9-cycle382 FILES shapes for other rows are NIC, so the no-FIX
  landing of those rows is attributed to the measured absence of FIX evidence, not to their
  brief shapes.
- **The lander's outside-FILES check is unscanned.** The burst lander implementation is not
  in this repository (following `studies/git3-double-landing-wave31-rework-1214.md`,
  2026-12-14). That `files_of` never returns the allocated path for these brief shapes is
  measured; that the check keys on `files_of` is the cited wave-7 ground, not re-measured
  here.
- **Rework first commits are not resolvable in this clone.** The six rework-pair first
  commits git3 measured at its freeze (two uncommitted-salvage, four worktree-commit) are not
  valid objects at this freeze (`git cat-file -t` fails, measured this run; consistent with
  0 unreachable naming commits in `fsck --unreachable --no-reflogs`). They are cited from
  git3's landed study as tier Mq, never re-measured; their landed halves (19:43:30-39Z and
  19:58:27-31Z) are outside the wave-31 window and are same-patch re-commits - delivery
  mechanism, not FIX rounds.
- **The hub window is a batch window, not per-row stamps.** The brief names
  2026-12-14T19:16:41-19:32:02Z (tier B); git3 measured the offset bracket [144, 156] s to
  the git window (2026-12-14); the two clocks are never paired per seat here, so no per-row
  hub LANDED instant is quoted.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Fourteen rows carry no own-row
  marker; a hub FIX note that did not change the landed form is invisible here. The 3/17
  line is a lower bound on the block's FIX exposure conditional on the measured rows.
- **Small, selected n.** n=17 rows, one block, one day, sixteen seats. The 17.6% recovery
  rate, the 33.3% age precision and the 2/16 in-window rate are points, not fleet prevalence.
- **Sibling overlap, bounded.** git3 owns composition/board ages/rework paths/own recovery
  legs; git34 owns the seat's blocked-stock escape; git7/git9/git11/git28/git38 own their
  cohort cuts. This file owns the recovery classification and the deciding rules only; their
  landed numbers supersede the context cited here.
- **Blocked rows are cited, not edited.** The brief lists fourteen blocked seats
  (git1,2,9,10,13,14,16,19,21,24,27,40,42, 2026-12-14); this study does not re-judge or edit
  them and does not count them as wave-31 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle438): wave-31 rows landed git 2026-12-14T19:16:41-19:32:02Z, batches, proofs PASS; scoped landed >=1815 (16 new since 19:16:28Z); blocked seats git1,2,9,10,13,14,16,19,21,24,27,40,42; allocation git30 fix-landed-recovery-wave31 | 2026-12-14 | data (0d) | Wave-31 row set, hub window, blocked list |
| S2 | `git log` / `show --numstat` / `rev-list --parents` / `for-each-ref --contains` / `fsck --unreachable --no-reflogs` / `merge-base --is-ancestor` measured this run at freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z; run wall clock 22:17Z): the 16 batch squashes 19:14:05-26Z and 19:29:15-38Z with SHAs and row ids; single-parent 16/16; fp naming count 1 for all 17 rows; `--all` = 1 for the 16 batch rows; 0 `burst/<row>` refs; 0 unreachable naming commits; rescue pair on `origin/burst/t_26121410074378f380` not ancestors of `origin/main` | 2026-12-14 | tool (git measurement) | Tier-M land instants, ages, rounds bound, censor |
| S3 | `studies/git3-double-landing-wave31-rework-1214.md` (landed `03df352` 2026-12-14T21:13:37Z): cohort definition (16 batch + 1 rescue), board ages (batch medians 12819 / 6263 s, batch-16 median 11605.5 s), hub offset bracket [144, 156] s, rework paths (salvage median 849.5 s n=2; worktree median 750.5 s n=4), land1->rescue-prep 33816 s, filed->rescue-prep 38290 s | 2026-12-14 | tool (0d) | Cohort adoption, context rates, rework citation |
| S4 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (landed `6fbca38` 2026-12-14T20:13:32Z): git34's refill row `t_261214193338996dbb` (filed 19:33:38Z) landed 20:13:32Z, filing->landed 2394 s | 2026-12-14 | tool (0d) | Seat-recovery boundary, cited not re-derived |
| S5 | Branch-side carriers measured this run (`git show` on `refs/remotes/origin/burst/t_26121410074378f380`): `bb95a1d` (study +148) quoting `FIX: changed files outside the brief's FILES: studies/git34-double-landing-wave4-1214.md [burst_lander round 3]` and the READY-PATCH delivery decision; `cff8db6` (test +279) | 2026-12-14 | tool (git measurement) | Round-3 marker, rescue form, pair gap |
| S6 | `1af06d7` 2026-12-14T09:58:17Z on main (`tests/test_git34_round3_escape_rate_1214.py` +457): land 1 quoting `FIX (lead, burst_lander round 1)` | 2026-12-14 | tool (git measurement) | Round-1 marker, land-1 instant, 4474 s age |
| S7 | `studies/git38-verdict-cluster-timing-wave21-1214.md` inside `ac3291c` 19:14:22Z (git38, +143) and `tests/test_git38_verdict_cluster_timing_1214.py` (+242): own round-1 FIX quoted verbatim | 2026-12-14 | tool (0d) | Recovery 1 classification |
| S8 | `studies/git14-help-escape-resolution-rate-wave22-1214.md` inside `42c5ffd` 19:29:20Z (git14, +369) and its test (+465): round-1 FIX docstring and own-slug `files_of` re-measure | 2026-12-14 | tool (0d) | Recovery 2 classification |
| S9 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 2026-12-14T15:28:14Z): 4/15 (26.7%) evidenced recoveries, round 1->2 by form change; filed->squash 9518-12872 s (median 10616.5 s); refills 1396-1451 s; long-lived non-FIX 5736-9304 s | 2026-12-14 | tool (0d) | FIX age band, recovery census baseline |
| S10 | `studies/git30-fix-landed-recovery-wave20-1214.md` (landed `89d8ddd` 2026-12-14T19:14:14Z): 0/5 evidenced recoveries, 4/5 ages inside wave-7's band, criterion definition | 2026-12-14 | tool (0d) | Criterion, age-inversion precedent |
| S11 | `studies/git32-fix-landed-recovery-wave27-1214.md` (landed `93427ad` 2026-12-14T19:29:25Z): wave-13 2/4 recoveries, git32 round 1->3 | 2026-12-14 | tool (0d) | Series placement |
| S12 | `superleader/files_disjoint.py` first-token rule; live re-measure this run on the verbatim cycle438 FILES shapes: seat-prefixed block `['git3', 'only', 'git30']`; prose `['One']`; allocation line `['git30']`; plain path `['studies/git30-fix-landed-recovery-wave31-1214.md', 'only']` | 2026-12-14 | tool (0d) | The shared FIX ground behind all three recoveries |
| S13 | `burst/supervisor.py` `notes_of` (returns `{by, note}`, drops the event `at`), re-read verbatim this run | 2026-12-14 | code (0d) | NIC boundary for hub FIX/READY seconds |
| S14 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS; FIX->LANDED median 1603 s (n=4) | 2026-12-14 | tool (0d) | Form-change split, FIX-leg scale (cited not pooled) |
| S15 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13) | 2026-12-14 | tool (0d) | FIX-leg scale (cited not pooled) |
| S16 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), end-to-end 1643 s (n=4) | 2026-12-14 | tool (0d) | Leg scales for the censored rescue (cited not pooled) |

Dated tally: S1-S16 = 16 dated sources inside thresholds at 2026-12-14 (newest and oldest
both 2026-12-14, 0d). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

`test -f studies/git30-fix-landed-recovery-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
config edit (`opencode.json`) is left untouched, never staged and not part of this row.

## FILES

studies/git30-fix-landed-recovery-wave31-1214.md (new, this file only)