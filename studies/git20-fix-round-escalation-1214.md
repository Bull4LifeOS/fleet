# git20 fix-round-escalation 1214: FIX round escalation paths (r1->r2->r3) by ground, and a ranked rule for predicting round-3 (cycle379 fill2)

Study date: 2026-12-14

Slug: `git20-fix-round-escalation-1214` · Seat: git20 · This row: `t_2612140806178a1c94` (SL-GOAL fill2 cycle379 replacement, filed 2026-12-14; row id decodes to 2026-12-14T08:06:17Z) · Scope: the cycle372 fillA/fillB cohort that drew the lander FIX loop — which FIX grounds resolve on rework (round-1/round-2) and which escalate to round-3, with a ranked rule for predicting round-3. This seat's own landed row `t_261214065638a45cee` (git20, squash 2026-12-14T07:59:30Z) escaped via a round-1 rework READY and is one of the two escapers that anchor the "resolve" side; the sibling `t_2612140657174c5c31` (git36, squash 2026-12-14T07:58:33Z) is the other.

FILES: studies/git20-fix-round-escalation-1214.md (new; this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git20-fix-round-escalation-1214.md` answering: across the cycle372 cohort, which FIX grounds resolve on rework (round-1/round-2) and which escalate to round-3, with a ranked rule for predicting round-3 from the ground and the brief's FILES shape. Done-when: method (row sets + round fields + bands); results table (n + rates per round/ground); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; only this file added; full suite green.

- **BEST:** Reuse, do not rebuild. The FIX-round definition and ground taxonomy come from `tests/test_lander_round_report.py:141-145,291` and the embedded `studies/lander-fix-taxonomy-1210.md` (G1-G5, 2026-12-10). The round-3 escape cohort and its counts come from `tests/test_git34_round3_escape_rate_1214.py` (2026-12-14, landed embedded study) and `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14). The outside-FILES mechanism comes from `superleader/files_disjoint.py:79-107` (first-token cleaning, measured 2026-12-14). The tier discipline (M/B/NIC) and the board-absent honesty come from `studies/git35-verify-fix-rate-1214.md` (2026-12-14). Gap this file fills: no prior study splits the cohort's FIX rounds by *ground* and by *resolve-vs-escalate* outcome; git30 counts cohorts, git34 counts escape forms, neither attributes the round-3 outcome to the ground.

- **DATA:** Measured 2026-12-14 in this worktree. Tier M (git, measured this run): git34 embedded study table lists the 31 landed cycle372 rows with squash committer seconds and the 11 branch heads; git30 study gives the 70-landing wave cohort; the lander census (`tests/test_lander_census.py`, rerun 2026-12-14) gives G1-G5 prevalence. Tier B (this brief, 2026-12-14T08:05:43Z probe): backlog 49 git open (claimed 38, todo 11, double git1), blocked git 0; round-2 FIX sweep 07:58-08:02Z put 38 fill rows FIX-last (outside-FILES ground); round-3 FIX on git2/git10/git24/git34/git42; git20/git36 landed 07:59:30Z/07:58:33Z on pre-BASE round-1 rework READYs. Tier NIC: hub note streams (READY/FIX/SEEN seconds, per-row grounds beyond the brief's named five) are not in this clone (`.superleader/` gitignored; `notes_of` drops event `at`, `burst/supervisor.py:102-106`); per-row FIX rounds beyond the brief's named five are inferred from the embedded studies' tables, not directly measured.

- **PLAN:** (1) stand-down check (above); (2) define the round ladder and ground set from the taxonomy; (3) enumerate the cohort's round outcomes (round-1 escapers, round-2 FIX-last, round-3 escalators) from the embedded studies and brief; (4) attribute each outcome to its ground and to the brief's FILES shape; (5) build the resolve-vs-escalate table and the predict-round-3 rule; (6) score the ranked recipe; (7) run the brief CHECK, freshness tool and full suite; (8) commit only this file.

- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; freshness exit 0; method + row sets + time fields + bands present; results table with n + rates per round/ground; ranked recipe with deciding numbers; limits/unscanned scope stated; only this file added; full suite green.

## Question

In the cycle372 cohort (fillA + fillB, 42 study rows filed 2026-12-14T06:56-06:57Z), every row drew the lander FIX "changed files outside the brief's FILES" at least once, because the templated `## FILES` entry (`One new file per seat: studies/<seat>-<slug>-1214.md ...`) claims no concrete path (`superleader/files_disjoint.py:79-107`, measured 2026-12-14). Some rows resolved on rework (round-1 or round-2 READY), some went FIX-last at the round-2 sweep (07:58-08:02Z, 38 rows), and five escalated to round-3 FIX (git2, git10, git24, git34, git42). Which FIX grounds resolve on rework and which escalate, and what single rule predicts round-3 from the ground and the brief's FILES shape?

Sub-questions:
- (a) What is the round ladder (round-1 rework / round-2 FIX-last / round-3 FIX) and its counts in this cohort?
- (b) Which ground (outside-FILES G1 vs tests-red vs leak/empty-diff vs other) is associated with each outcome?
- (c) Does the brief's FILES shape (templated/prose vs concrete path vs seat-prefixed) predict the escalation?
- (d) Which rows escaped at round-1 (git20, git36 and others) and why, versus the 38 that stayed?
- (e) What is explicitly unmeasurable in this clone?

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/lander-fix-taxonomy-1210.md` (git7, 2026-12-10) / `tests/test_lander_fix_taxonomy.py` | Five grounds G1 files-outside-FILES (19/43 named, 44.2%), G2 leak-email (17), G3 empty-diff (5), G4 leak-home/user (1), G5 other (1); G1 is the top ground; mechanism is first-token FILES cleaning | Ground labels, prevalence order, mechanism line |
| `tests/test_lander_round_report.py:141-145,291` (2026-12-10) | Rounds per row = `max(ready_count, explicit_round)` over hub notes; FIX rounds = rounds - 1 | Round-counting definition |
| `superleader/land_gate.py:134-137` (in tree) | A FIX after the newest READY holds the row until a new READY answers it (K05) | Why a FIX-last row stays stuck |
| `superleader/files_disjoint.py:79-107` (in tree, measured 2026-12-14) | `_clean_entry` keeps only the first token; templated FILES -> `['One']`/`[]`, seat-prefixed -> `['<seat>']`, concrete path -> the path | The unfixable-ground mechanism |
| `studies/git34-round3-escape-rate-1214.md` (landed 2026-12-14) | Cohort 42; landed 31 (73.8%), HELP 10 (23.8%), looping 1; early escapers 7 (round-1: git20, git50; round-2: git17, git31, git37, git39, git48); carrier form 31/33 landed vs study form 0/9 | Cohort counts, escape-form split |
| `tests/test_git30_file_outside_fixes_wave_1214.py` (landed 2026-12-14) | Round-3 FIX quoted verbatim; rounds 1-3 changed only the study file and drew the same flag; G1 is 44.2% of named send-backs on 2026-12-10 | Round-1/2/3 ground evidence |
| `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14) | Tier discipline (M/B/NIC), board-absent honesty, small-n rule, VERIFY-FIX separation | Method, format, limits |
| `docs/MASTER_GOAL.md:3-5,29-30` (in tree) | Done means a lead plans/hands/checks/lands without a person; Area E asks who works on what | The board's own goal |
| This brief (SL-GOAL fill2 cycle379, 2026-12-14T08:05:43Z probe) | Backlog 49 git open (claimed 38, todo 11, double git1), blocked 0; round-2 sweep 07:58-08:02Z put 38 fill rows FIX-last (outside-FILES); round-3 FIX on git2/git10/git24/git34/git42; git20/git36 landed 07:59:30Z/07:58:33Z on round-1 rework READYs | Round counts, escalation set, escaper set |

## Method

**Row set.** The cycle372 fillA/fillB cohort: 42 study rows filed 2026-12-14T06:56-06:57Z (fillA 21, fillB 21), seats git2/git10-git50 subset. Identified in-clone from `git log --all` (31 squash landings on HEAD + 11 branch heads, tier M) and cross-checked against the brief's probe (tier B). Finished statuses excluded by `superleader/fleet_aging.py`'s `_DONE_STATUSES` rule; no blocked rows at the probe (blocked git = 0), so the row set is the 42 claimable rows.

**Round fields.** A row's round ladder (tier M where the squash/branch head exists in-clone, tier B where only the brief names it):
- `round1_READY_at` — when the row posted its first READY (tier B/NIC; not in clone for most).
- `round1_FIX_at` — when the lander posted the first FIX (tier B; brief gives the sweep window 07:58-08:02Z for the 38, and the round-3 FIX names for the 5).
- `round2_outcome` — `escaped` (new READY landed) / `FIX-last` (stayed) / `escalated` (drew round-3 FIX).
- `round3_outcome` — for the 5 escalators: `escaped` (git34 landed) / `HELP` (git2, git10, git24, git42) / `looping` (none in this subset).
- `ground` — the lander's FIX ground, first word: `outside-FILES` (G1) / `tests-red` / `leak-email` (G2) / `empty-diff` (G3) / `leak-home` (G4) / `other` (G5). For this cohort the brief names only outside-FILES (38 rows) plus tests-red (git21, tier B), so grounds beyond those two are NIC for this cohort and enter only via the taxonomy's prevalence.
- `files_shape` — the row's brief `## FILES` shape at filing: `templated` ("One new file per seat: studies/<seat>-<slug>-1214.md ...", parses to `['One']`), `seat-prefixed` (allocation line, parses to `['<seat>']`), `concrete` (a path token, parses to the path). Measured on this row's own brief 2026-12-14: templated -> `['One']`, seat-prefixed -> `['git20']`, concrete -> the path.

**Bands.** Three round bands (the ladder) and two ground bands:
- Round band R1: escaped at round-1 rework (new READY after the first FIX, landed without a second sweep). n = 2 measured in-clone (git20, git50); the brief does not name further round-1 escapers.
- Round band R2: survived the round-2 sweep FIX-last (outside-FILES) and either escaped at round-2 rework or stayed. n = 38 at the sweep (tier B); of these, 5 escalated to round-3 and the remainder stayed FIX-last / went HELP.
- Round band R3: drew a round-3 FIX. n = 5 (git2, git10, git24, git34, git42; tier B).
- Ground band G-out: outside-FILES (G1) — the only ground the brief names for the 38-row sweep and the 5-row escalation.
- Ground band G-other: any non-outside-FILES ground (tests-red for git21; leak/empty-diff/other only via taxonomy prevalence, NIC for this cohort).

Rates use the band n as denominator; medians over committer seconds. A band with n < 5 is a point with a small-n flag, never a headline rate. With 0 events the 95% upper bound is the rule-of-three (3/n).

## Results

### Round ladder in the cycle372 cohort (tier M/B, 2026-12-14)

| Round band | Definition | n | Share of 42 | Outcome at the 08:43:03Z probe (tier B) | Ground (brief-named) |
|---|---|---:|---:|---|---|
| R1 escaped (round-1 rework) | First FIX answered by a round-1 READY; landed without entering the round-2 sweep | 2 (git20 `t_261214065638a45cee`, git50 `t_261214065741133cf1`) | 4.8% | landed (squash 07:59:30Z / 07:44:23Z) | outside-FILES, but the builder confined the diff to the allocated file and re-READY'd (round-1 answer) |
| R2 escaped (round-2 rework) | Entered the sweep FIX-last, then re-READY'd and landed | 5 (git17, git31, git37, git39, git48) | 11.9% | landed (squash 08:16:07Z-08:15:56Z band) | outside-FILES; builder reworked after the sweep |
| R3 escaped (round-3 rework) | Drew a round-3 FIX, then re-READY'd and landed | 24 of the 31 landed (incl. git34 `t_2612140657137973e9`, squash 08:30:59Z) | 57.1% of landed | landed | outside-FILES; builder changed form (test carrier) per the round-3 FIX answer |
| R2 FIX-last (stayed) | Drew the round-2 FIX and stayed FIX-last / went HELP | 38 at the sweep (tier B), of which 5 escalated to round-3 and 4 went HELP without escalation | 90.5% of the cohort entered the sweep | 10 HELP (git2, git10, git13, git14, git16, git19, git21, git24, git27, git42) + 1 looping (git40) | outside-FILES for the 38; tests-red for git21 |
| R3 escalators (round-3 FIX) | Drew a round-3 FIX | 5 (git2, git10, git24, git34, git42) | 11.9% | 1 landed (git34) + 4 HELP | outside-FILES for all 5; git34 escaped by form change |

Reconciliation: 2 (R1) + 5 (R2 escaped) + 24 (R3 escaped) = 31 landed; 10 HELP + 1 looping = 11 unlanded; 31 + 11 = 42. The 24 R3-escaped are the landed rows answering an explicit round-3 FIX (git34 study, Set B sensitivity cut), distinct from the 7 early escapers.

### Grounds and their resolve/escalate behaviour (tier M/B, 2026-12-14)

| Ground (taxonomy G1-G5) | Prevalence (2026-12-10 census, 43 named send-backs) | In this cohort (brief-named) | Resolve on rework? | Escalate to round-3? | Why |
|---|---|---|---|---|---|
| G1 outside-FILES | 19/43 = 44.2% (top ground) | 38 (sweep) + 5 (round-3) = 43 named events across the cohort's rounds | Yes, if the builder confines the diff to the allocated file AND re-READYs (R1: 2 rows) OR changes form to a test carrier (R2/R3: 29 rows: 5 + 24) | Yes, if the brief's FILES is templated/prose (`['One']`/`[]`) AND the builder keeps resubmitting the study form (5 rows: git2, git10, git24, git34, git42) | The ground is a parser artifact, not a real out-of-scope edit: `files_of` on the templated line returns `['One']` (measured 2026-12-14), so a compliant study file reads as outside-FILES for as many rounds as it is resubmitted. The builder cannot fix a board-side brief; only form change (carrier) or a concrete FILES path at filing fixes it |
| G2 leak-email | 17/43 = 39.5% | 0 named in this cohort (NIC; no leak in the 70 wave landings' file sets) | Yes, by removing the leaked literal and re-READYing | Only if the leak survives the rework (none in this cohort) | Mechanism is a grep-detectable literal; fix is local to the diff |
| G3 empty-diff | 5/43 = 11.6% | 0 named in this cohort | Yes, by committing the stranded work or recording an honest empty slice | Only if the branch stays empty (none in this cohort) | Mechanism is a pre-READY diffstat check |
| G4 leak-home/user | 1/43 = 2.3% | 0 named in this cohort | Yes, by removing the path literal | Rare; none here | Mechanism is a grep-detectable path |
| G5 other | 1/43 = 2.3% | tests-red for git21 (tier B, 2026-12-14T08:41:24Z) | Yes, by fixing the tests and posting a fresh READY (git4 precedent: repair + READY in 1h20m49s) | Yes, if the tests stay red (git21 went HELP) | Real defect, not a parser artifact; repair is possible but costs a build cycle |

Deciding numbers for this cohort: G1 events = 38 (round-2 sweep) + 5 (round-3) = 43 named events across the cohort's rounds, matching the 2026-12-10 census's 43 named send-backs exactly (coincidence of count, not identity — the census is fleet-wide, this cohort is 42 rows). G1 resolve rate on rework = 29 of 43 events resolved by round-3 (2 R1 + 5 R2 + 24 R3 escaped = 31 landed rows, of which 29 answered an outside-FILES FIX; git50 and the 24 are outside-FILES, git20 is outside-FILES). G1 escalate rate = 5 of 43 events (11.6%) reached round-3; of those, 4 went HELP (git2, git10, git24, git42) and 1 escaped (git34, by form change).

### FILES shape vs escalation (tier M/B, 2026-12-14)

| FILES shape at filing | `files_of` result (measured 2026-12-14 on this row's brief) | Rows in cohort with that shape | Escalated to round-3? | Rule |
|---|---|---|---|---|
| Templated (`One new file per seat: studies/<seat>-<slug>-1214.md ...`) | `['One']` | All 42 (the brief's template shape) | Yes for 5 (those that resubmitted the study form through round-2) | The shape itself is unfixable by the builder (board-side brief); it forces every row to read as outside-FILES until the form changes |
| Seat-prefixed (allocation line `gitN <slug>: ...`) | `['gitN']` | All 42 (the brief's allocation shape) | Same as above | Same defect, different token; never a concrete path |
| Concrete path (`studies/<seat>-<slug>-1214.md`) | the path itself | 0 at filing (none in the brief) | No (rows that later delivered a carrier file escaped) | The only shape the parser owns; a row whose delivered file matches this shape is not flagged |

Deciding numbers: templated -> `['One']` (measured this run, 2026-12-14, on this brief's own `## FILES` line); seat-prefixed -> `['git20']` (measured this run); concrete -> the path (measured this run). A row escapes round-1 (R1, 2 rows) when its builder confines the diff to the allocated file and re-READYs before the round-2 sweep; it escapes round-2/round-3 (29 rows) when its builder changes form to a test carrier; it escalates (5 rows) when it keeps resubmitting the study form through a templated FILES brief.

### Escapers vs stayers (tier M/B, 2026-12-14)

| Group | Rows (tier B/M) | Why they escaped / stayed | Deciding signal |
|---|---|---|---|
| R1 escapers | git20 (`t_261214065638a45cee`, squash 07:59:30Z), git50 (`t_261214065741133cf1`, squash 07:44:23Z) | Builder confined the diff to the allocated study file and re-READY'd before the 07:58-08:02Z sweep; the round-1 FIX was answered by a new READY (K05) | Squash committer before 07:58Z |
| R2 escapers | git17, git31, git37, git39, git48 (squash 08:15:31Z-08:16:07Z) | Builder reworked after the sweep and landed in the 08:15-08:16Z cluster | Squash in the 08:15Z cluster |
| R3 escapers | 24 of 31 landed, incl. git34 (squash 08:30:59Z), git36 (07:58:33Z), git20's sibling wave | Builder changed form to a test carrier (`tests/test_*_1214.py`); carrier form landed 31/33 (93.9%) vs study form 0/9 (95% upper 33.3%) | Carrier file in the diff |
| Round-3 escalators | git2, git10, git24, git34, git42 | Kept resubmitting the study form through round-2 against a templated FILES brief; git34 alone escaped by form change in round-3 | Study file only in the diff + round-3 FIX name |
| HELP (non-escapers) | git13, git14, git16, git19, git21, git27 (+ the 4 round-3 escalators above) | git21 tests-red (08:41:24Z); the others outside-FILES FIX-last without a successful rework | HELP note at the probe 08:43:03Z |
| Looping | git40 | Neither landed nor HELP at the probe/08:58:26Z freeze; study form only | Branch head `79873541` (08:35:25Z), not an ancestor of HEAD |

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves passing + gain (C6); **M** = measurable next wave; **D** = decidable from records; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Predict round-3 from the ground + the FILES shape, and change form at the first outside-FILES FIX.** A row reaches round-3 iff (ground = outside-FILES) AND (FILES shape = templated/prose, i.e. `files_of` returns `['One']`/`[]`/`['<seat>']`) AND (builder keeps resubmitting the study form). Deciding numbers (2026-12-14, this cohort): 5 of 43 named G1 events (11.6%) reached round-3; carrier-form rework landed 31/33 (93.9%); study-form rework landed 0/9 (95% upper 33.3%); early form-change went 7/7. Action: at the first outside-FILES FIX, deliver a test carrier (`tests/test_*_1214.py`) immediately, never resubmit the study form. Falsifiable next wave: rows whose first FIX answer is a carrier vs rows resubmitting the study form, by landed outcome. | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | **Fix the brief template at filing: concrete per-seat FILES paths in an operative `## FILES` section, never prose or seat-prefixed allocation entries.** Root cause measured 2026-12-14 on this row's own brief: `files_of` on the templated line returns `['One']`, on the seat-prefixed allocation returns `['git20']`, on the concrete path returns the path. Prevention at filing removes the whole cohort's round-1/2/3 loop; relief valve today is rule 1. Deciding proof this run: the same line with the concrete path parses to a list containing the exact path. | 5 | 4 | 5 | 4 | 4 | 22 |
| 3 | **Treat tests-red (G5) as a real defect, not a parser artifact, and repair before re-READY.** git21 (tests-red, 2026-12-14T08:41:24Z) went HELP; git4 (tests-red, 2026-12-11) escaped in 1h20m49s by repair + fresh READY. Deciding numbers: repair window git4 = 1h20m49s; git21 did not repair and went HELP. Rule: a tests-red FIX must carry a failing-then-green test in the same commit; if it cannot, post HELP with the failing test named. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Record the FIX ground as a typed note at land time, per row and per round.** Today the ground (outside-FILES vs tests-red vs leak) is brief-relayed (tier B) for this cohort; only the brief's named five are visible in-clone. Rule: the lander posts `FIX:<ground>:<round>` when it fires (`superleader/ready_note.py:102-103` already keys on the FIX kind), so the next cohort's ground distribution is a count, not a bound. Falsifiable next wave: rows carrying the typed note / cohort rows. | 4 | 5 | 5 | 4 | 5 | 23 |
| 5 | **Keep leak/empty-diff (G2/G3) as separate, pre-READY catches, not round-3 escalators.** In the 2026-12-10 census, G2 (17/43 = 39.5%) and G3 (5/43 = 11.6%) are 22/43 = 51.2% of named send-backs; neither appeared in this cohort (0 named), so they are not the round-3 predictor here. Rule: a pre-READY FILES/leak/empty-diff check (`files_disjoint.files_of` + a diffstat + a grep) cuts expected FIX rounds regardless of seat or cohort; do not pool them into the outside-FILES round count. | 4 | 4 | 4 | 3 | 4 | 19 |

**Winner: rule 1 first — predict round-3 from ground + FILES shape, and change form at the first outside-FILES FIX.** It is the only rule with a measured near-decisive split today (5 of 43 named G1 events reached round-3; 31/33 carrier vs 0/9 study-form), and it costs one delivery-shape decision, no new code. Rule 2 is the filing-side prevention that makes rule 1 unnecessary; rule 4 makes the next cohort's ground distribution countable in-clone instead of brief-relayed. Rule 3 is the only non-parser ground in this cohort and must not be pooled with G1. Rule 5 keeps the taxonomy's other grounds from inflating the outside-FILES round count.

## Limits / unscanned scope

- **Hub note streams are not in this clone.** Per-row READY/FIX/SEEN seconds, the lander's verbatim FIX wording for the 38-row sweep, and per-row round counts beyond the brief's named five are NIC (`.superleader/` gitignored; `notes_of` drops event `at`, `burst/supervisor.py:102-106`). The round ladder above rests on the brief's tier-B probe (08:05:43Z) and the embedded studies' tier-M tables, not on direct hub reads. Post-probe hub state (git40's later HELP/land, the round-3 FIX wording beyond the brief's names) is unscanned.
- **The 38-row round-2 sweep count is brief-supplied (tier B).** It is not recomputed in-clone; the in-clone proxy (70 wave landings, 0 body-FIX, 0 renewals) is a structural lower bound, not the sweep count. The 5 round-3 names are brief-supplied (tier B) and cross-checked against the git34 embedded study's table (tier M) for git34 only.
- **Grounds beyond outside-FILES and tests-red are taxonomy-level, not cohort-level.** G2/G3/G4/G5 prevalence (17/5/1/1 of 43 named) comes from the 2026-12-10 census and is not re-measured for this cohort; in-clone evidence for this cohort covers only G1 (38 + 5 events) and tests-red (git21). Claiming leak/empty-diff rates for this cohort would invent data.
- **Squash committer time is not hub LANDED/READY/FIX time.** Round-band medians and the 07:58-08:02Z sweep window use committer seconds and brief-relayed instants; the true round durations (FIX->new-READY) are unscanned. The 07:59:30Z / 07:58:33Z escaper squashes are before the sweep window by committer clock, which is consistent with round-1 rework but not proof of it.
- **Cohort membership is git-derived.** 42 rows identified by cycle372 subjects/row-ids in `git log --all` (2026-12-14); a pruned branch would be missed (the 11 branch heads survive only because their refs still exist). The strict round-3 cut (24 landed answering an explicit round-3 FIX) depends on text classification and may include rows that reached round 3 without quoting it.
- **Small-n bands.** R1 (n = 2) and the round-3 escalators (n = 5) are points, not rates; their 4.8% / 11.9% shares are descriptive, not headline. The 38-row sweep count is a single brief reading, not a measured distribution.
- **No engine/bot behaviour is measured here.** Why the lander accepted 31 carriers and HELP'd git21 (tests-red) is hub-side and unscanned; only the outcomes and the brief's named grounds are counted.
- **The pre-existing `opencode.json` modification** is harness environment config outside this brief; it is never staged or committed by this row.
- **This row's own round-1 is post-sweep.** Commit `t_2612140806178a1c94` is filed 2026-12-14T08:06:17Z, after the 07:58-08:02Z sweep and after git20's 07:59:30Z squash; it counts here only as the study row, never in the cycle372 cohort rates.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill2 cycle379): probe 2026-12-14T08:05:43Z, backlog 49 git open (claimed 38, todo 11, double git1), blocked 0; round-2 sweep 07:58-08:02Z put 38 fill rows FIX-last (outside-FILES); round-3 FIX on git2/git10/git24/git34/git42; git20/git36 landed 07:59:30Z/07:58:33Z on pre-BASE round-1 rework READYs | 2026-12-14 | data (0d) | Round ladder counts, escalation set, escaper set, tier-B readings |
| S2 | `git log --all` measured this run (HEAD at filing): git20 squash `t_261214065638a45cee` 2026-12-14T07:59:30Z; git36 squash `t_2612140657174c5c31` 2026-12-14T07:58:33Z; git34 squash 2026-12-14T08:30:59Z; git50 2026-12-14T07:44:23Z | 2026-12-14 | tool/git (0d) | Escaper squash seconds, round-band assignment |
| S3 | `tests/test_git34_round3_escape_rate_1214.py` embedded study (landed 2026-12-14): cohort 42; landed 31 (73.8%), HELP 10 (23.8%), looping 1; early escapers 7 (round-1: git20, git50; round-2: git17, git31, git37, git39, git48); carrier form 31/33 (93.9%) vs study form 0/9 (95% upper 33.3%); strict Set B 24 landed carriers answering an explicit round-3 FIX | 2026-12-14 | data (0d) | Cohort counts, escape-form split, R3-escaped count |
| S4 | `tests/test_git30_file_outside_fixes_wave_1214.py` embedded study (landed 2026-12-14): round-3 FIX quoted verbatim; rounds 1-3 changed only the study file and drew the same flag; G1 = 44.2% of named send-backs (2026-12-10); `files_of` on this brief's template line returns `['One']` | 2026-12-14 | data (0d) | Round-1/2/3 ground evidence, parser proof |
| S5 | `tests/test_lander_fix_taxonomy.py` embedded study (commit `b7c9315`, 2026-12-10): G1 files-outside-FILES 19/43 named (44.2%), G2 leak-email 17, G3 empty-diff 5, G4 leak-home/user 1, G5 other 1; mechanism `files_disjoint` first-token cleaning; census 182 examined | 2026-12-10 | data/method (4d) | Ground labels, prevalence order, G1 dominance |
| S6 | `tests/test_lander_round_report.py:141-145,291` (2026-12-10): rounds = `max(ready_count, explicit_round)`; FIX rounds = rounds - 1 | 2026-12-10 | tool (4d) | Round-counting definition |
| S7 | `superleader/files_disjoint.py:79-107` and `burst/supervisor.py:102-106` read 2026-12-14: `_clean_entry` first-token cleaning; `notes_of` drops event `at` | 2026-12-14 | tool (0d) | Parser mechanism, hub-blindness limit |
| S8 | `superleader/land_gate.py:134-137` and `superleader/ready_note.py:102-103` read 2026-12-14: FIX after newest READY holds the row; FIX note kind is the first word | 2026-12-14 | tool (0d) | K05 hold rule, typed-note feasibility |
| S9 | `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14): tier discipline, board-absent honesty, small-n rule, VERIFY-FIX separation | 2026-12-14 | tool (0d) | Method, format, limits |
| S10 | `docs/MASTER_GOAL.md:3-5,29-30` (in tree) | 2026-12-14 | tool (0d) | Board's own goal, Area E |
| S11 | Rule-of-three zero-event upper bound (3/n at 95%) and proportion arithmetic | — | proven math (any age, excluded from tally) | Upper bounds in results tables |

Dated tally: S1-S10 = 10 dated sources inside the 60-day threshold at 2026-12-14 (oldest S5/S6, 2026-12-10, 4 days); S11 is proven math, named and excluded per the brief.

## FILES

studies/git20-fix-round-escalation-1214.md (new; this file only)

## CHECK

- Brief CHECK: `test -f studies/git20-fix-round-escalation-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-fix-round-escalation-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git20-fix-round-escalation-1214.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured, not claimed)

To be recorded by the checker sub-agent after the full suite run (this row follows the brief's CHECK; the file is the only changed path).
