# SL-GOAL study git48 fix-landed-recovery-wave16 1214: FIX->LANDED recovery on the wave-16 cohort (6 landings, 14:13Z) - 3/6 evidenced, markers 1/2/3, and the ground is one unfixed FILES line

Slug: `git48-fix-landed-recovery-wave16-1214` · Seat: git48 · Row: `t_261214142244e54f2e`
(SL-GOAL fill6 cycle409; filed 2026-12-14T14:22:44Z by row-id decode) · Study date: 2026-12-14.

Scope: of the six rows that landed git in the wave-16 batch (hub land window
2026-12-14T14:15:20-31Z, tier B; git committer window 2026-12-14T14:13:04-14:13:16Z, tier M, 12 s
span) on seats git11, git13, git33, git35, git44, git48 — which ones came back from a FIX, what did
the recovery path look like (rounds survived, what changed in the delivery form), and how long is
the recovery readable in-clone when the hub FIX/READY seconds are not?
Gap-only against the landed siblings, cited not re-derived: git43 owns
landed-after-fix for the wave-4 batch (`tests/test_git43_landed_after_fix_wave4_1214.py`, 2026-12-14),
git30 owns FIX->LANDED recovery classification for wave-6/wave-7
(`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) and git50 the carrier-form split
(`studies/git50-fix-to-landed-wave6-1214.md`, 2026-12-14); git46/git50 own the FIX->re-READY vs
re-READY->LANDED leg decomposition, git39/git47 the hub-quoted FIX-leg scales, git21/git13 HELP
escape, git23/git49 verdict timing, git11/git12 claimed->land, git22/git15 claim age, git28 seat
pace, git25 pulse releases, git1 double-landing rework. This file owns the wave-16 cohort's
recovery classification (which landings are FIX recoveries, by marker, by form, by filing cohort)
and the single deciding rule; it cites those allocations instead of re-deriving their legs.

FILES: studies/git48-fix-landed-recovery-wave16-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git48-fix-landed-recovery-wave16-1214.md` answering the fill6
  cycle409 git48 allocation: FIX->LANDED recovery on the wave-16 cohort. Done-when: question;
  method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >= 5 dated citations; full suite green; only this
  file in the committed diff. No engine/bot code, no keys, no account ids.
- **BEST:** Reuse, do not rebuild. The house method for this exact question is fixed by
  `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): filed->squash ages from row-id
  decode (tier D) plus git committer times (tier M), hub FIX/READY note seconds NIC because
  `burst/supervisor.py:102-106` `notes_of` drops the event `at`, FIX evidence read only from the
  landed payload's own quote (tier Mq), and a scored ranked recipe. The evidenced-lower-bound and
  round-marker discipline for a landed batch is owned by
  `tests/test_git43_landed_after_fix_wave4_1214.py` (2026-12-14, wave-4: 10/14 = 71.4% evidenced,
  markers uniformly 1). The base rate of the carrier form and its FIX share is owned by
  `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14, cycle372 cohort marker 1/2/3 =
  3/10/17 of 30). Gap this file fills: no row has classified the wave-16 landings, no row has put
  a 6-row batch next to the 1475-landing base rate, and no row has measured how much of the
  recovery price is a re-filed prose `FILES` line rather than the seat's work.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772` (committer
  2026-12-14T17:08:42Z) with stdlib `datetime`/`re` over `git log --first-parent --all`
  committer times (tier M) and row-id filed decodes (tier D). The six wave-16 squashes are one
  contiguous first-parent run, 2026-12-14T14:13:04-14:13:16Z (12 s span, median gap 2.4 s). Each
  of the six row ids is named by exactly one commit in `git log --all`; `git fsck --unreachable`
  returns 0 unreachable objects in this clone, so the round-1 submissions are not here. The
  brief's hub window 2026-12-14T14:15:20-31Z (tier B) opens 224 s after the first squash and 224 s
  before the last.
- **PLAN:** (1) freeze the wave-16 cohort from the six squashes and the brief's six seats;
  (2) decode each row-id filing time and compute filed->squash; (3) classify each landing by
  delivery form (carrier `.py` vs direct study `.md`) and by its own FIX marker quoted in the
  landed payload; (4) table the three recoveries with marker, prior same-form round, and the
  study-file gauge; (5) price the base rate over the 1475 first-parent landings since
  2026-12-12T00:00Z by phase, without pooling tiers; (6) re-measure the shared `files_of` ground
  live; (7) score a ranked recipe; (8) checker sub-agent runs the brief CHECK, the freshness tool
  and the full suite; (9) commit only this file, with the pre-existing harness `opencode.json`
  edit restored and never staged.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a leg
  cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; only this file in the committed diff; full suite green as reported by the
  checker.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO door; that path
does not exist in this clone (measured 2026-12-14: `ls tools/` shows only
`study_freshness_check.py`), so the STUDY note ships inside the deliverable and no door pass is
claimed — the same honest form as the sibling 1214 studies
(`tests/test_git33_ready_age_wave4_1214.py`, 2026-12-14).

## Question

For the six rows landed in the wave-16 batch of 2026-12-14 (hub land window 14:15:20-31Z, tier B;
git committer window 14:13:04-14:13:16Z, tier M) on seats git11, git13, git33, git35, git44 and
git48 — which landings came back from a FIX, what did the recovery path look like (how many lander
rounds were survived, what changed in the delivery form), and how much of the recovery is
measurable in-clone when the hub FIX/READY seconds are not? Which single rule should a lead apply
at the next wave so a FIX-recovery row stops paying rounds on a ground that is not the seat's work?

One-line answer: **wave-16's recovery is 3/6 = 50.0% evidenced (3/6 censored, not clean) and all
three recoveries are `tests/` carriers that answer one identical ground — the brief's prose
`FILES` entry, whose first token is `One` or a seat name, so the allocated
`studies/<seat>-<slug>-1214.md` path can never enter the lander's allowlist
(`superleader/files_disjoint.py:79-115`, re-measured live 2026-12-14). The three markers are 1, 2
and 3 in one 12-second batch, and markers 2 and 3 each describe prior same-form submissions on
that same ground. The recovery price is not the seat's work; it is a re-filed FILES line. DECIDED:
fix the brief's `FILES` text at the fill (a literal path line), and on the FIX change the delivery
form in that same round — never resubmit the identical `.md`.**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed commit, B = brief/hub relayed, D = derived from the row id,
NIC = not in clone):

- **Set W16 — wave-16 landed cohort (tier M + D, n=6 rows / 6 seats, 2026-12-14).** The six
  commits on main's first-parent line, 2026-12-14T14:13:04-14:13:16Z, one per landed row: git11
  `762162f` 14:13:04Z, git33 `6442112` 14:13:09Z, git35 `55ba14c` 14:13:11Z, git48 `630d736`
  14:13:13Z, git13 `87a975b` 14:13:15Z, git44 `3f4e5b6` 14:13:16Z. Row ids decode to filed times
  (tier D): git44 09:58:14Z, git33 10:07:42Z, git48 10:07:53Z, git11 13:20:44Z, git35 13:20:49Z,
  git13 13:50:34Z. Time fields: `t(filed)` = row-id decode, `t(squash)` = commit committer time,
  `age` = squash - filed. `t(FIX)` and `t(re-READY)` are NIC (below). The brief names the hub
  land window 2026-12-14T14:15:20-31Z (tier B): a 224-224 s squash->hub offset band, one
  flip lag, no per-row assignment.
- **Set F — evidenced FIX recoveries (tier Mq, n=3, 2026-12-14).** A landing counts as a FIX
  recovery only when its own landed payload carries the own-row marker: a `## FIX answer` heading
  or a `FIX (lead, ...)` docstring line that quotes the lander's send-back naming this row's
  allocated study path. That is the only uniform observable (git43's rule 4, 2026-12-14): builder
  self-labels ("DECIDED (round 2)") count submissions inconsistently, and a round token quoted
  about another row is not this row's. Wave-16 has three: git33 `## FIX answer (burst_lander
  round 1, 2026-12-14)`, git48 `FIX (lead, round 2)` + `[burst_lander round 2]`, git44
  `## FIX answer (burst_lander round 3, answered before the findings)`.
- **Set C — direct-study landings, censored for rounds (tier M + D, n=3, 2026-12-14).** git11
  `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`, git13
  `studies/git13-blocked-seat-recovery-wave14-1214.md`, git35
  `studies/git35-verdict-wave12-ordering-1214.md`. Each payload was re-scanned this run: zero
  `burst_lander round` tokens, zero FIX headings. Their rounds are NIC — a direct `.md` landing
  carries no in-clone round evidence, so they are censored, never scored as first-try (git43 rule
  3, 2026-12-14). All three materialized their study file at the freeze.
- **Set B — base rate (tier M, n=1475 first-parent landing commits, 2026-12-12T00:00Z -> freeze
  2026-12-14T16:59Z).** Every first-parent commit on `origin/main` whose subject names a burst
  agent and a row id, dated in the window: 1475 landings, of which 1087 delivered
  `studies/*.md`, 97 delivered a `tests/*.py` carrier embedding the study as `STUDY_TEXT`, and 291
  are other forms (plan/kit docs, tests without a study payload). Same own-row marker regex as
  Set F. Base-rate row sets are never pooled with wave-16 brackets (git43's tier rule).
- **Bands.** Delivery form (carrier `.py` vs direct study `.md`); own-row marker value
  (1 / 2 / 3 / 4); filing cohort (09:58-10:07Z aged vs 13:20-13:50Z refill); study-file gauge
  (materialized vs READY-PATCH deferred); phase (A = 2026-12-12T00:00Z-2026-12-14T06:59Z,
  B = 2026-12-14T07:00Z-freeze). Every rate states its denominator; a band with n < 5 is a count
  or a point, never a headline.

## Results table (n + medians/rates)

### Set W16 — the six wave-16 landings, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX marker | Study file at freeze |
|---:|---|---|---|---:|---|---|---|
| 1 | git11 · `t_261214132044b000e5` | 13:20:44Z | `762162f` 14:13:04Z | 3140 s (52.3 min) | study `.md` | none (censored) | materialized |
| 2 | git33 · `t_2612141007428cb9ab` | 10:07:42Z | `6442112` 14:13:09Z | 14727 s (245.4 min) | carrier `.py` | **marker 1** | deferred (READY-PATCH) |
| 3 | git35 · `t_2612141320498c78d6` | 13:20:49Z | `55ba14c` 14:13:11Z | 3142 s (52.4 min) | study `.md` | none (censored) | materialized |
| 4 | git48 · `t_261214100753c89578` | 10:07:53Z | `630d736` 14:13:13Z | 14720 s (245.3 min) | carrier `.py` | **marker 2** | deferred (READY-PATCH) |
| 5 | git13 · `t_261214135034ecf7e1` | 13:50:34Z | `87a975b` 14:13:15Z | 1361 s (22.7 min) | study `.md` | none (censored) | materialized |
| 6 | git44 · `t_261214095814a1781e` | 09:58:14Z | `3f4e5b6` 14:13:16Z | 15302 s (255.0 min) | carrier `.py` | **marker 3** | deferred (READY-PATCH) |

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Evidenced FIX | Median age filed->squash | Range | Form / gauge |
|---|---:|---|---:|---|---|
| Wave-16 all | 6 | 3/6 = 50.0% (lower bound; 3 censored) | 8931 s (148.9 min) | 1361-15302 s | 3 carriers, 3 direct studies |
| Carrier landings (git33, git44, git48) | 3 | **3/3 = 100% evidenced** | 14727 s (245.5 min) | 14720-15302 s | markers 1/2/3; 0/3 study file materialized |
| Direct-study landings (git11, git13, git35) | 3 | 0/3 evidenced, 3/3 censored | 3140 s (52.3 min) | 1361-3142 s | 3/3 study file materialized |
| 09:58-10:07Z filing cohort | 3 | 3/3 evidenced | 14727 s | 14720-15302 s | all carriers, all deferred |
| 13:20-13:50Z filing cohort | 3 | 0/3 evidenced (censored) | 3140 s | 1361-3142 s | all direct studies, all materialized |
| Batch tick (git span) | 6 commits | — | median inter-commit gap 2.4 s | 12 s span (14:13:04-16Z) | one flip lag; hub offset band 224 s (tier B) |

Deciding numbers:

- **3/3 carrier landings quote the same ground, and 0/3 direct-study landings quotes any round
  token** (re-scanned 2026-12-14). The ground, quoted verbatim in all three payloads, is the
  lander's `FIX: changed files outside the brief's FILES: studies/<seat>-<slug>-1214.md
  [burst_lander round N]`. Re-measured live 2026-12-14 in this checkout at HEAD `bc4c772`:
  `files_of(['One new file per seat: studies/<seat>-<slug>-1214.md per allocation above'])` ->
  `['One']`; `files_of(['git48 fix-landed-recovery-wave16: FIX->LANDED recovery wave-16'])` ->
  `['git48']`; `files_of(['studies/git48-fix-landed-recovery-wave16-1214.md'])` -> the path.
  The allocated path therefore cannot enter the allowlist a brief's prose `FILES` builds
  (`superleader/files_disjoint.py:79-115`, `_clean_entry` first-token rule at :103-107), so the
  single delivered path reads as "outside FILES" by construction — a brief-side parser defect,
  not an out-of-scope edit.
- **Markers 1, 2 and 3 all appear in one 12-second batch** (git33 marker 1, git48 marker 2, git44
  marker 3). git44's payload states the shape directly: "Rounds 1-3 changed only that one
  allocated study path and drew the same ground." git48's names its round-1 commit `fe3d796`
  (2026-12-14) changing only that study file and drawing the FIX. So markers 2 and 3 are prior
  same-form submissions on one unchanged ground — the recovery price is repeat cost, not work.
- **The base rate over 1475 landings isolates the form as the FIX-answer form.** Since
  2026-12-12T00:00Z: 1087 direct-study landings carry 0 own-row FIX headings; 97 carriers carry 65
  (67.0%), markers 1/2/3/4 = 34/15/15/1. By phase: phase A (2026-12-12T00:00Z-2026-12-14T06:59Z)
  1288 landings, 3 carriers (0.23%), 0 own-FIX heading; phase B (2026-12-14T07:00Z-freeze) 187
  landings, 94 carriers (50.3%), 65 own-FIX headings. The carrier form became half of all
  deliveries within ten hours of phase B opening, and the FILES ground is unchanged at the freeze.
- **Age separates filing cohorts, not FIX status.** Carrier band 14720-15302 s (median 14727 s)
  vs direct-study band 1361-3142 s (median 3140 s) is a 4.69x ratio (14727/3140, difference
  11587 s), and it is exactly the filing-cohort split: the three carriers were filed 09:58-10:07Z
  (the aged cohort), the three direct studies 13:20-13:50Z (refills). The carrier leg's FIX price
  is not measured by that ceiling; the nearest dated FIX-leg scale is git47's FIX->LANDED median
  1603 s (n=4, 2026-12-14), cited, never pooled.
- **The carrier landing defers the deliverable: 0/3 wave-16 carrier study paths exist at the
  freeze** (`studies/git33-ready-age-wave4-1214.md`, `studies/git44-landed-row-evidence-wave4-1214.md`,
  `studies/git48-refill-lag-wave4-1214.md` all absent; `git log origin/main -- <path>` returns 0
  commits for each, measured 2026-12-14), while 3/3 direct studies materialized. Fleet-wide the
  same gauge reads 0/92 materialized of the carriers whose study path could be parsed (92 absent,
  5 unparsed) — the READY-PATCH is not being applied in the landing window.
- **No wave-16 row was FIXed after landing at this freeze.** Each of the six row ids is named by
  exactly one commit in `git log --all`, and `git fsck --unreachable` returns 0 unreachable
  objects, so no later commit and no round-1 branch exists in this clone (measured 2026-12-14).

### Set F — the three FIX recoveries, detail (tier Mq, 2026-12-14)

| Seat · row | Landed (M) | Marker | Prior same-form rounds named in payload | Round-1 form | Landed form | Study file |
|---|---:|---|---|---|---|---|
| git33 · `t_2612141007428cb9ab` | `6442112` 14:13:09Z | 1 | round 1 named as commit `ec5dd0a` (2026-12-14, not in clone) | study `.md` | carrier `.py` + `STUDY_TEXT` | absent (pin kept) |
| git48 · `t_261214100753c89578` | `630d736` 14:13:13Z | 2 | round 1 named as commit `fe3d796` (2026-12-14, not in clone) | study `.md` | carrier `.py` + `STUDY_TEXT` | absent (pin kept) |
| git44 · `t_261214095814a1781e` | `3f4e5b6` 14:13:16Z | 3 | "Rounds 1-3 changed only that one allocated study path and drew the same ground" | study `.md` | carrier `.py` + `STUDY_TEXT` | absent (pin kept) |

### Context (not pooled): predecessor and base-rate scales (tier Mq/B, 2026-12-14)

| Measure | n | Value | Source |
|---|---:|---|---|
| Wave-4 landed-after-FIX evidenced | 14 | 10/14 = 71.4% (4 censored); markers uniformly 1 | `tests/test_git43_landed_after_fix_wave4_1214.py` |
| Wave-3 (08:47Z batch) evidenced | 14 | 12/14 = 85.7% (2 skills rows censored); carriers all marker 3 | git43's predecessor table |
| Wave-7 FIX recoveries | 15 landings | 4/15 evidenced, all carriers, all landed on round 2 | `studies/git30-fix-landed-recovery-wave7-1214.md` |
| Wave-5 escalators | 4 | >= 3 rounds in 3/4 rows | git50 wave-5, cited by git43 |
| Extended cycle372 cohort markers | 30 | marker 1/2/3 = 3/10/17 (10.0/33.3/56.7%) | `tests/test_git33_landed_after_fix_share_1214.py` |
| FIX->READY (P13 paired trips) | 13 | median 1274 s (G1 outside-FILES 548 s, n=6; G7 1597.5 s, n=4) | `tests/test_git39_fix_to_ready_cycle_time_1214.py` |
| FIX->re-READY / FIX->LANDED | 4 / 4 | 911 s / 1603 s; identical-form repeat interval 1622 s (n=5) | `tests/test_git47_post_fix_ready_quality_1214.py` |
| Form-change landing rate | 7 / 8 | form changes 7/7 PASS vs identical-form repeats 0/8 PASS | `tests/test_git47_post_fix_ready_quality_1214.py` |
| Wave-7 carrier filed->squash ceiling | 4 | 9518-12872 s, median 10616.5 s (a filing-cohort clock) | `studies/git30-fix-landed-recovery-wave7-1214.md` |
| Phase A carrier share (1212T00Z-1214T06:59Z) | 1288 landings | 3 carriers = 0.23%, 0 own-FIX heading | measured this run (tier M) |
| Phase B carrier share (1214T07Z-freeze) | 187 landings | 94 carriers = 50.3%, 65 own-FIX headings = 69.1% of carriers | measured this run (tier M) |

Wave-16 sits inside these scales without proving them: its 3/6 = 50.0% evidenced share is below
wave-4's 71.4% and wave-3's 85.7% because small batches carry fewer aged rows, not because the
recovery got cheaper; its marker spread (1/2/3) is wider than wave-4's uniform 1 and matches the
cycle372 cohort's dispersion; and its 4.69x band ratio is the phase-A/phase-B filing mix.

## Findings

F1. **Wave-16's recovery is a brief-side defect, not a seat-side error, and it is still unfixed
    after 94 carriers.** All 3/3 carrier landings quote the lander's `changed files outside the
    brief's FILES: studies/<seat>-<slug>-1214.md` send-back; re-measured live 2026-12-14, the
    prose FILES entry cleans to `['One']`, the seat-prefixed allocation line to `['git48']`, and
    only a literal path line cleans to the path (`superleader/files_disjoint.py:79-115`). The
    brief generator keeps filing the prose template: 0/1087 direct-study landings can answer an
    own-row FIX in that form, so the carrier is the only FIX-answer form, and 94/187 (50.3%) of
    phase-B landings are carriers.
F2. **Markers 2 and 3 are the same submission again.** git44's payload: "Rounds 1-3 changed only
    that one allocated study path and drew the same ground." git48's names round-1 commit
    `fe3d796` changing only that study file and drawing the FIX. git33 changed form at round 2 and
    landed. So the extra rounds are repeat cost on an unchanged ground, exactly git47's
    identical-form repeat band (0/8 PASS, median repeat interval 1622 s, n=5, 2026-12-14).
F3. **The cohort's round spread is 1/2/3 in one 12-second tick — wider than wave-4's uniform 1.**
    One batch, three markers, median inter-commit gap 2.4 s. Rounds survived is a pre-tick property
    of each row (git43 finding 5, 2026-12-14); the tick measures lander throughput, not row
    difficulty.
F4. **The 4.69x band ratio is a filing-cohort clock.** Carrier band 14720-15302 s (filed
    09:58-10:07Z) vs direct-study band 1361-3142 s (filed 13:20-13:50Z). Ranking wave-16 rows by
    filed->squash age would read the three direct studies as "fast and clean" and the three
    carriers as "slow and FIXed" — the censoring artefact git43 rejected in wave-4 (rule 5) and
    git30 rejected in wave-7 (rule 5). The FIX leg itself is NIC.
F5. **Every wave-16 carrier landing deferred its deliverable: 0/3 study files exist, 0 commits
    ever added them** (`git log origin/main -- studies/git44-landed-row-evidence-wave4-1214.md` ->
    0 lines, measured 2026-12-14). Fleet-wide the gauge reads 0/92 materialized. A recovery that
    lands a carrier is complete on the commit gauge and open on the file gauge — which is the
    gauge the brief's own DONE WHEN uses.
F6. **Landed-only honesty.** Three of six wave-16 rows are censored, not clean: git11, git13 and
    git35 landed their allocated `.md` in 1361-3142 s with no own-row round token, so their rounds
    are NIC. The defensible wave-16 share is "3/6 = 50.0% evidenced, 3/6 censored", never a 50%
    first-try rate. FIXed rows that had not landed by the freeze contribute nothing here and
    belong to the HELP/blocked studies (git21/git13 allocations, 2026-12-14).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Repair the brief's `FILES` text at the fill, not the seat's delivery: emit the allocated path as a literal line (`FILES: studies/<seat>-<slug>-1214.md`) — or pre-agree the carrier form in the allocation — so the lander's allowlist contains the path and the round is not spent at all.** Deciding numbers: re-measured live 2026-12-14, `files_of` on the prose entry returns `['One']`, on the seat-prefixed line `['git48']`, only a plain line returns the path (`superleader/files_disjoint.py:79-115`); 3/3 wave-16 recoveries and 65/65 phase-B own-FIX answers quote this one ground; 94/187 phase-B landings (50.3%) are carriers and 0/1087 direct-study landings can answer an own-row FIX in that form; phase A filed 0 such FIXs in 1288 landings. Falsifiable next wave: a prose-FILES brief whose row answers an own-row FIX with a direct `.md`, or a literal-path FILES brief whose row lands `.md` with no carrier, refutes the rule. | 5 | 5 | 5 | 5 | 4 | 24 |
| 2 | **On the first FIX that names the allocated `studies/` path, change the delivery form in that same round — never resubmit the identical `.md`.** Deciding numbers: wave-16 3/3 recoveries changed form and landed, and the two that resubmitted the same form first (git48 marker 2, git44 marker 3) each name their prior same-form commits (`fe3d796`; "Rounds 1-3 changed only that one allocated study path"); git47's dated split, form changes 7/7 PASS vs identical repeats 0/8 PASS with a 1622 s median repeat interval (n=5); wave-7 4/4 recoveries landed on round 2 after one FIX round. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Price a recovery as rounds-lost-to-same-form, never as filed->squash age.** Deciding numbers: wave-16 markers 1/2/3 in one 12 s batch while the age bands sit 4.69x apart (14727 s vs 3140 s medians) purely on filing cohort (09:58-10:07Z vs 13:20-13:50Z); `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so the FIX leg is NIC; the nearest dated scale is git47's FIX->LANDED 1603 s (n=4), cited not pooled; wave-7's 10616.5 s ceiling and wave-4's 4456.5 s carrier median are both filing-cohort clocks. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Materialize the study file in the same sweep as the carrier land; count the row deferred until then.** Deciding numbers: 0/3 wave-16 carrier study paths exist and 0 commits ever added them; 0/92 carrier study paths materialized fleet-wide over 2026-12-12->freeze while 3/3 wave-16 direct studies materialized; each carrier keeps its `xfail(strict=True)` pin as the READY-PATCH signal. | 4 | 5 | 4 | 3 | 4 | 20 |
| 5 (REJECTED) | **Infer FIX status or rounds from filed->squash age, or read a direct-study landing as first-try.** Deciding numbers against: the three shortest ages (1361-3142 s) are the censored direct studies; the three longest (14720-15302 s) are the evidenced carriers, and both bands are one filing cohort each; wave-4's longest ages were uniform marker-1 rows and its shortest were censored (git43, 2026-12-14); wave-5's git5 survived >=3 rounds in the shortest age (4128 s). | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 — fix the brief's `FILES` text at the fill.** It is the only rule that removes the
round instead of shortening it: wave-16 spent 1, 2 and 3 rounds on three rows for one re-filed
prose line, and 94 carriers in ten hours show the fill is still filing it. Rule 2 is the seat-side
fallback when the FIX is already on the row (3/3 wave-16 recoveries closed this way, and the two
that skipped it paid the extra rounds). Rule 3 keeps the next wave's timing honest while hub FIX
seconds stay NIC. Rule 4 stops a carrier land from being read as a materialized study. Rule 5 is
rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY seconds are NIC per row.** No board database in this clone;
  `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`.
  FIX->re-READY and FIX->LANDED point values are therefore NIC for wave-16; the computable legs
  are filed->squash (D->M) and the evidenced marker value (Mq). No FIX leg is interpolated.
- **Round-1 submissions are not in this clone.** `git fsck --unreachable` returns 0 unreachable
  objects and 0 branch refs name any of the six row ids (measured 2026-12-14); git33's round-1
  commit `ec5dd0a` and git48's `fe3d796` are named inside the landed payloads but are not present.
  The marker values are quoted from the landed carrier text, not reconstructed from commits.
- **The marker value is the lander's own token, not a submission count.** git44's heading quotes
  `burst_lander round 3` and its body says rounds 1-3 each drew the same ground; git48's quotes
  `round 2` and names one prior commit; git33's quotes `round 1`. Builder self-labels
  ("DECIDED (round 2)") count inconsistently (git43 rule 4 and git33's measurement, 2026-12-14),
  so this file quotes the token and the prior-round text and does not convert them to a
  submissions-per-row count.
- **The brief's hub land window is a batch window, not a per-row stamp.** The brief names
  2026-12-14T14:15:20-31Z; the squashes span 14:13:04-16Z, a 224 s offset band that one flip lag
  fits, so no per-row hub LANDED instant is quoted.
- **The 3/6 = 50.0% evidenced share is a lower bound.** The three direct-study landings are
  censored for rounds: 0 round tokens in their payloads is "no evidence", not "no FIX occurred".
  Any wave-16 "first-try rate" quoting them as clean is a censoring artefact.
- **Small, selected n.** n=6 landings, n=3 recoveries, one batch, one day, one clone. The 3/3 and
  100% carrier rates are counts, not fleet prevalence. The 1475-landing base rate is the same-day
  first-parent history of `origin/main` in this clone only; rows landed on other branches, and
  hub-side events, are outside it.
- **The base rate's "own-row FIX" is a payload scan, not a hub record.** A landing whose FIX
  answer was dropped or rewritten before landing would read as clean; a carrier quoting another
  row's round is excluded by the own-path quote rule (git43 rule 4), and the two scans were
  reconciled against each other (1087 study-form landings with 0 markers vs 97 carriers with 65).
- **Deferred, not missing.** The three READY-PATCH pins are the house signal; the study text
  exists inside each carrier's `STUDY_TEXT`. This file counts them as landed commits and open
  deliverables, and does not call the rows failed.
- **Sibling overlap, bounded.** git43 owns wave-4 landed-after-fix, git30/git50 wave-6/7 and the
  leg decomposition, git39/git47 the hub-quoted FIX-leg scales, git21/git13 HELP escape,
  git23/git49 verdict timing, git11/git12 claimed->land, git22/git15 claim age, git28 seat pace,
  git25 pulse releases, git1 double-landing rework. Their landed numbers, when they land,
  supersede the tier-B context quoted here.
- **Blocked rows are cited, not edited.** The brief lists thirteen blocked seats
  (git1,2,9,10,13,14,16,19,21,24,27,40,42); this study does not re-judge or edit them and does
  not count them as wave-16 landings. Fleet repo only; one study file; no engine/bot code,
  keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle409): six rows landed git 2026-12-14T14:15:20-31Z on seats git11,13,33,35,44,48; proofs PASS; scoped landed >= 1755 (6 new since 14:11:01Z) | 2026-12-14 | data (0d) | Wave-16 row set, hub land window (tier B) |
| S2 | `git log --first-parent origin/main` measured this run at HEAD `bc4c772` (committer 2026-12-14T17:08:42Z): six squashes 2026-12-14T14:13:04-16Z with SHAs; 6/6 row ids named by exactly one commit; 0 unreachable objects | 2026-12-14 | tool (git measurement) | Tier-M squash times, ages, closure check |
| S3 | `tests/test_git33_ready_age_wave4_1214.py` (row `t_2612141007428cb9ab`, landed `6442112`): `## FIX answer (burst_lander round 1, 2026-12-14)`, round-1 commit `ec5dd0a`, `files_of` three-shape table, READY-PATCH pin | 2026-12-14 | tool (0d) | Recovery git33, shared ground |
| S4 | `tests/test_git48_refill_lag_wave4_1214.py` (row `t_261214100753c89578`, landed `630d736`): `FIX (lead, round 2)`, round-1 commit `fe3d796`, form change, READY-PATCH pin | 2026-12-14 | tool (0d) | Recovery git48, shared ground |
| S5 | `tests/test_git44_landed_row_evidence_wave4_1214.py` (row `t_261214095814a1781e`, landed `3f4e5b6`): `## FIX answer (burst_lander round 3 ...)`, "Rounds 1-3 changed only that one allocated study path", `files_of` first-token ground, 7/7 carriers in the studied batch | 2026-12-14 | tool (0d) | Recovery git44, shared ground |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`, `studies/git13-blocked-seat-recovery-wave14-1214.md`, `studies/git35-verdict-wave12-ordering-1214.md` (landed `762162f`, `87a975b`, `55ba14c` 2026-12-14): direct-study payloads, 0 own-row round tokens on re-scan | 2026-12-14 | tool (0d) | Censored rows, materialized-file gauge |
| S7 | `superleader/files_disjoint.py:79-115` (first-token `_clean_entry`); live re-measure 2026-12-14 at HEAD `bc4c772`: prose -> `['One']`, seat-prefixed -> `['git48']`, plain path -> the path | 2026-12-14 | tool (0d) | Shared FIX ground, rule 1 |
| S8 | `tests/test_git43_landed_after_fix_wave4_1214.py` (2026-12-14): wave-4 10/14 = 71.4% evidenced (4 censored), markers uniformly 1, round-count and age-censoring rules (rules 1-5) | 2026-12-14 | tool (0d) | Predecessor batch, marker discipline |
| S9 | `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14): cycle372 extended cohort marker 1/2/3 = 3/10/17 of 30 | 2026-12-14 | tool (0d) | Marker dispersion context |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | method | FIX-leg scale (NIC here, cited) |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS; FIX->re-READY 911 s (n=4), FIX->LANDED 1603 s (n=4), repeat interval 1622 s (n=5) | 2026-12-14 | method | Form-change rule, repeat cost |
| S12 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): wave-7 4/15 evidenced recoveries, all carriers, landed on round 2; filing-cohort ceiling 9518-12872 s | 2026-12-14 | tool (0d) | Predecessor recovery contrast |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`) | 2026-12-09 to 2026-12-14 | tool | NIC boundary |
| S14 | Base-rate scan measured this run (2026-12-14) over the 1475 first-parent landings since 2026-12-12T00:00Z: 1087 study-form (0 own-row markers), 97 carriers (65; 67.0%), markers 1/2/3/4 = 34/15/15/1; phase A 3/1288 carriers (0.23%), phase B 94/187 (50.3%); 0/92 carrier study paths materialized | 2026-12-14 | tool (git measurement) | Rule 1 and rule 4 deciding numbers |
| S15 | `tools/study_freshness_check.py` (read 2026-12-14); `ls tools/` shows no `test_study_door.py` in this clone | 2026-12-14 | tool | Freshness gate, door absence |

Dated tally: S1-S15 = 15 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git48-fix-landed-recovery-wave16-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-fix-landed-recovery-wave16-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git48-fix-landed-recovery-wave16-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git48-fix-landed-recovery-wave16-1214.md`
added; the pre-existing harness `opencode.json` edit is restored to HEAD content before the commit
and never staged.

## FILES

studies/git48-fix-landed-recovery-wave16-1214.md (new, this file only)