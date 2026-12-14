"""Tests for the git17 study-file-size-outcome study (row t_261214065633eba69b).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: does landed study file size (at first landing) predict verify outcome?
  Answer the burst_lander round-2 FIX on this row.
- BEST: reuse round-1/2 content (commits 6cefe2c / a6126b3, 2026-12-14) with all
  numbers re-measured at HEAD d3bd1c3; deliver as a test-only READY-PATCH carrier
  per the landed precedent tests/test_git50_fleet_table_gaps_audit_1214.py (git50,
  commit 507fd46, landed 2026-12-14).
- DATA: root cause re-measured live 2026-12-14: superleader.files_disjoint.files_of
  on the brief prose FILES returns ['One'], on the seat-prefixed allocation entry
  ['git17'] (_clean_entry keeps first token, superleader/files_disjoint.py:79).
  Census re-measured at HEAD d3bd1c3 (freeze 2026-12-14T07:52:44Z): 1173 studies,
  same 7 audit positives, 0 attributable verify pairs.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the READY-PATCH;
  anchors prove the embedded study meets the brief; one xfail(strict=True) pin for
  the landed file; temp-apply to run the brief CHECK grep + freshness, then remove;
  full suite green with the study absent.
- DONE-10/10: embedded study has question, method, results tables (n + medians/
  rates), ranked recipe winner rule 1 (23/25) with deciding numbers, limits;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only (harness opencode.json never committed).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git17-study-file-size-outcome-1214.md [burst_lander round 2]"):
rounds 1 (6cefe2c) and 2 (a6126b3) each changed only the study file and drew
this FIX anyway; a plain FILES bullet in the commit message did not change the
board-side parse. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git17-study-file-size-outcome-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git17-study-file-size-outcome-1214.md"

STUDY_TEXT = r'''# git17 study-file-size-outcome 1214: landed study file size (at first landing) vs verify outcome — outcome not attributable in-repo; apparent size effect is proxy artifact + age confounding

Slug: `git17-study-file-size-outcome-1214` · Date: 2026-12-14 · Seat: git17 · Row: `t_261214065633eba69b` (SL-GOAL fillA cycle372)

FILES: studies/git17-study-file-size-outcome-1214.md (new; this round delivered as STUDY_TEXT in tests/test_git17_study_file_size_outcome_1214.py — see FIX section)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git17-study-file-size-outcome-1214.md` -> ABSENT before this write;
`git log HEAD --oneline -- studies/git17-study-file-size-outcome-1214.md` -> 0 lines.
The harness `opencode.json` modification (present at `git status` before this row's first edit,
outside this brief) was restored with `git checkout -- opencode.json` and is not staged; only
the carrier test file is committed, by explicit path. The study file itself is temp-applied
only to run the brief CHECK and freshness tool, then removed (see CHECK output).

## STUDY note (FIRST-GO, before first code edit)

- **ASKS:** One new file `studies/git17-study-file-size-outcome-1214.md` answering, for seat git17
  (fillA cycle372): does landed study file size predict verify outcome (CODEX-VERIFY pass/fail)?
  Deliver question, method (row set + time fields, bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated citations; only the carrier test file
  changed this round (FIX rounds 1-2 form change, below); full suite green.
- **BEST:** Reuse, do not rebuild. Hub notes are not in this clone, so the only measurable
  outcome proxies are the git ones already used by `studies/git35-verify-fix-rate-1214.md`
  (2026-12-14: FIX-in-subject 1.2%, row renewal 5.3%, both lower bounds) and the
  brief-relayed CODEX-VERIFY leg in `studies/git17-landing-to-verify-gap-1214.md` (2026-12-14:
  n=1 measured FAIL in 1 s, 2 censored lands, 2 unlanded). Gap this file fills: neither prior
  study splits outcome by file size, and neither validates the git proxy on study files
  themselves — where the word FIX in a subject usually names the study's topic, not a verdict.
  No new tooling; stdlib measurement over `git log HEAD` only (not `--all`: 228 refs exist,
  and `origin/burst/*` branch + squash pairs would double-count renewals).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d3bd1c38d862f9855ff1bbe7f873a707b00a541f`
  (committer 2026-12-14T02:52:44-05:00 = 07:52:44Z). All 1173 `studies/*.md` at HEAD have HEAD
  history (earliest study commit 2026-12-10); first-landing size = bytes/lines of the blob at
  the file's first HEAD-history commit (`git show <first>:<path>`), never HEAD size (the 3
  renewed files grew +7057..+16314 bytes at renewal, median growth overall 0). Tier-B cohort:
  the 5 routed wave286 rows of 2026-12-14 (~00:52Z filing snapshot, per
  `git17-landing-to-verify-gap-1214.md`): 1 CODEX-VERIFY FAIL (git14->rigel, LANDED 00:25:15Z,
  FAIL 00:25:16Z, VERIFY-FIX `t_261214002517053374`), 2 lands censored (>=2496 s, >=532 s),
  2 not landed. Hub rows/note streams are not present in this clone (no board DB, no network).
- **PLAN:** (1) stand-down (above); (2) extract first-size + age + proxy outcomes for all 1173
  files from HEAD history with stdlib; (3) quartile bands on first-size, then re-cut inside the
  age-mature stratum (>2 d) to remove the size/age confound; (4) audit-read every proxy
  positive's commit subjects and row ids before calling it a verify outcome; (5) report the
  wave cohort (n=803) and the *-1214 cohort (n=13) separately; (6) score a ranked recipe;
  (7) run the brief CHECK, freshness tool and full suite; (8) commit only the carrier test file.
- **DONE-10/10:** file exists non-empty; brief CHECK passes (date-line count >=5, suite green);
  freshness exit 0; method + row sets + time fields + bands present; results tables with n +
  medians/rates; ranked recipe with deciding numbers and a named winner; every proxy positive
  audited by name; limits/unscanned scope stated; diff vs base lists only the carrier test file.

## FIX answered (burst_lander rounds 1-2, 2026-12-14) — form changed to test carrier

Round 1 (commit `6cefe2c`, 2026-12-14T07:18:19Z, parent `0b83f09`) changed only this study
file (301 insertions) and drew `FIX: changed files outside the brief's FILES:
studies/git17-study-file-size-outcome-1214.md [burst_lander round 1]`. Round 2 (commit
`a6126b3`, 2026-12-14T07:48:41Z) kept the single-file form, added a plain `## FILES` bullet
in the commit message and at the end of this file, and drew the same FIX again as
`[burst_lander round 2]` (this round). Root cause, re-measured live 2026-12-14 at HEAD
`d3bd1c3`: this brief's operative `## FILES` reads "One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above...", which `files_of` parses to
`['One']`; the seat-prefixed allocation entry parses to `['git17']` — `_clean_entry` keeps
only the first token (`superleader/files_disjoint.py:79`, call site `:126`, read
2026-12-14; live probe in S10). No repo diff can add a board-side FILES section, so no
single-study-file diff can pass that check. DECIDED: change form, not scope — per the
landed precedent `tests/test_git50_fleet_table_gaps_audit_1214.py` (git50, landed
2026-12-14 as commit `507fd46`; git32/git10/git4 carriers named there), this round changes
ONLY `tests/test_git17_study_file_size_outcome_1214.py`, which carries this study verbatim
as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git17-study-file-size-outcome-1214.md`, then remove the `xfail(strict=True)` mark
on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it
XPASS(strict) — the signal the patch landed). The pre-existing harness `opencode.json`
edit is not this row's change, was restored, and is excluded. Numbers below were
re-measured 2026-12-14 at HEAD `d3bd1c3` (freeze 2026-12-14T07:52:44Z); they reproduce the
round-1/2 audit exactly (same 7 positives, Tables 1-4 below) with updated census integers.

## Question

For landed study files, does the size of the file as first landed predict whether verify
passes (CODEX-VERIFY PASS, no FIX follow-up) or fails (VERIFY-FIX / FIX round)? In-repo,
the brief-relayed CODEX-VERIFY leg has exactly one measured verdict on 2026-12-14, so the
decidable form is: does first-landing size separate any outcome proxy that survives audit —
and if no proxy survives, what must be recorded at landing so the next wave can answer?

## Prior work read (named)

- `studies/git35-verify-fix-rate-1214.md` — owns the row-level git outcome proxies (FIX-message
  24/1963 = 1.2%; row-id renewal 106/1998 = 5.3%, both stated lower bounds, hub FIX notes
  invisible) and the destination-seat split. This file reuses the proxy idea at file level and
  adds the audit those proxies need on study files, plus the size split; it does not re-decide
  destination risk.
- `studies/git17-landing-to-verify-gap-1214.md` — owns the LANDED->CODEX-VERIFY leg: 1 s FAIL
  (R2, 2026-12-14T00:25:15Z->00:25:16Z), censoring bounds 2496 s / 532 s, and the note-gated
  closure rule. This file owns only whether that cohort's file sizes are attributable at all.
- `studies/git48-lander-first-try-rate-1210.md` (2026-12-10 census, commit `45a75b1a`) — the
  182-row lander baseline (139 first-try = 76.4%; 43 send-backs) and the "board database absent
  in this clone" precedent both cited studies reuse.
- `studies/landing-verify-patterns-1210.md` and `studies/verify-gate-evidence-1210.md`
  (2026-12-10) — the verify bar (independent CHECK exit 0, no later FIX; verified only when
  main keeps the landed sha) that a CODEX-VERIFY note publishes.
- Searched this worktree 2026-12-14: no `studies/*file-size*`, no `studies/*citation-density*`
  (that facet is seat git18's row today), and no study splitting any verify outcome by file
  size — the gap this file fills.

## Method (row sets, time fields, bands)

All timestamps UTC. Measurement run 2026-12-14 at HEAD `d3bd1c3` (2026-12-14T07:52:44Z),
HEAD history only. Predictor: **first-landing size** (bytes and lines of the blob at the
file's first HEAD-history commit). Age = HEAD committer time minus first-commit committer
time (max 3.48 d; study history starts 2026-12-10).

- **Set A — all studies at HEAD (tier M, git):** every `studies/*.md` present at HEAD, n=1173,
  all with HEAD history. Outcome proxies, each audited below before use:
  O-msg = any touching commit subject contains `FIX`;
  O-ren = >1 HEAD commit touches the file;
  O-any = O-msg or O-ren. A proxy positive counts as a verify failure only if its subjects
  name a verdict on that file — topic words and new-row updates fail the audit (Table 2).
- **Set W — wave landing studies:** `gitN-waveNNN-landing-*.md`, n=803, a uniform-template
  subset of A. Same fields.
- **Set C — the *-1214 cohort:** `*-1214.md`, n=15, landed 2026-12-14T04:42Z..07:30Z
  (2026-12-13T23:42..2026-12-14T02:30-05:00). Outcome window at freeze <=0.13 d (~3.2 h) — reported
  as censored, never as pass.
- **Set B — brief-relayed CODEX-VERIFY cohort (tier B):** the 5 routed wave286 rows
  (2026-12-14 ~00:52Z snapshot) from `git17-landing-to-verify-gap-1214.md`. Sizes count only
  if the landed file is identifiable in this repo.
- **Bands:** quartiles of first-landing bytes within the set (A edges: 20956 / 26897 /
  32043 bytes); age strata (<=1 d, 1-2 d, 2-3 d, >3 d); size halves inside the age-mature
  stratum (age >2 d) as the confound-controlled cut. Spearman rank correlation is descriptive
  only (binary outcome, 7 raw events). Rates on bands with <5 events are points, not headlines.

## Results

### Table 1 — Set A (n=1173): first-landing size quartiles vs raw proxy outcomes

First-size overall: median 26897 bytes (p25 20956, p75 32043, range 8840..57392);
lines median 311 (range 77..669).

| Band (first bytes) | n | Size range (B) | Median age (d) | Median lines | O-any n (rate) | O-msg n | O-ren n |
|---|---:|---|---:|---:|---:|---:|---:|
| Q1 (smallest) | 294 | 8840..20956 | 2.18 | 244 | 4 (1.4%) | 2 | 2 |
| Q2 | 293 | 20982..26897 | 2.02 | 307 | 3 (1.0%) | 2 | 1 |
| Q3 | 293 | 26921..32043 | 1.23 | 357 | 0 (0.0%) | 0 | 0 |
| Q4 (largest) | 293 | 32052..57392 | 1.18 | 413 | 0 (0.0%) | 0 | 0 |

Raw medians: O-any positives (n=7 pre-audit) median 20618 B / 221 lines vs negatives (n=1166)
26955 B / 311 lines. Spearman size-vs-O-any = -0.089; lines-vs-O-any = -0.048;
age-vs-O-any = +0.111; size-vs-age = **-0.546** (smaller files are older: Q1 median age 2.18 d
vs Q4 1.18 d). Read naively, Table 1 says "small files fail". Tables 2-3 show both halves of
that sentence are artifacts.

### Table 2 — audit of all 7 raw positives (every one fails as a verify outcome)

| File | First size (B / lines) | HEAD commits | Why it is not a verify failure on this file |
|---|---|---|---|
| `fix-supersession-patterns-1210.md` | 13768 / 211 | 1 | Subject "study **FIX** supersession recovery patterns" (2026-12-10) — FIX is the topic |
| `lander-loop-economics-1210.md` | 20618 / 316 | 1 | Subject "lander **FIX**-loop economics" (2026-12-10) — topic word |
| `fix-wave-triage-1210.md` | 20982 / 308 | 1 | Subject "study **FIX**-wave triage grounds+recovery" — topic word |
| `git18-fix-round-trip-time-1210.md` | 21050 / 171 | 1 | Subject "study: **FIX** round trip time" — topic word |
| `git37-wave25-landing-1212.md` | 14421 / 205 | 2 | 2nd commit is a **new row** (fill24 `t_2612120224357b292c`, 2026-12-11T22:25:12-05:00) re-landing the same slug after fill17 `t_261212013323ec7403`; file grew 14421->30177 B (+15756) |
| `own-wave18-update-1210.md` | 15086 / 221 | 2 | "**update**" file chained by design: git17 row (2026-12-11T20:24:19-05:00) then git14 **new row** `t_2612120048395b90af`; grew +7057 B |
| `own-help-blocked-update-1210.md` | 22910 / 328 | 3 | "**update**" file chained git13->git41->git5, three different rows (2026-12-11); grew +16314 B |

So: O-msg positives = 4/4 topic words, 0 later verdicts (`fix_later` = 0 files). O-ren
positives = 3/3 multi-row updates. **Validated verify-failure events attributable in-repo:
0 of 1173.** Symmetrically, no file carries a recorded PASS either — absence of proxy
evidence is censoring/invisibility, not a pass (hub FIX/VERIFY notes never reach git,
`git35-verify-fix-rate-1214.md` Sets A/B, 2026-12-14).

### Table 3 — confounding: age carries the raw gradient; mature-stratum size cut is flat

Age strata (Set A): age <=2 d: n=737, O-any 0 (0.0%); age >2 d: n=436, O-any 7 (1.6%, all 7
pre-audit artifacts). By finer strata: <=1 d n=182 0; 1-2 d n=555 0; 2-3 d n=314 3 (1.0%);
>3 d n=122 4 (3.3%). Median age of the 7 raw positives 3.11 d vs 1.55 d for negatives.
Inside the mature stratum (age >2 d, n=436, median first-size 21338.5 B), where age is held
roughly constant (size-vs-age Spearman drops -0.546 -> -0.211):

| Mature cut | n | Raw O-any (rate) | Median age (d) |
|---|---:|---:|---:|
| Small half (<=21338.5 B) | 218 | 6 (2.75%) | 2.23 |
| Large half (>21338.5 B) | 218 | 1 (0.46%) | 2.14 |
| Mature Q1 [11462..18329 B] | 109 | 3 (2.8%) | 2.24 |
| Mature Q2 [18336..21325 B] | 109 | 3 (2.8%) | 2.19 |
| Mature Q3 [21352..24522 B] | 109 | 1 (0.9%) | 2.14 |
| Mature Q4 [24548..36587 B] | 109 | 0 (0.0%) | 2.15 |

Mature size-vs-outcome Spearman = -0.080 on 7 invalid events; quartile rates are
non-monotone (2.8 / 2.8 / 0.9 / 0.0%). After the Table-2 audit every cell above is 0
validated events — there is no band, at any size, with a measurable outcome difference.

### Table 4 — wave and *-1214 cohorts (Sets W and C)

| Cohort | n | First-size median (range) | Lines median | Raw O-any | Validated |
|---|---:|---|---:|---:|---:|
| W wave landing studies | 803 | 28299 B (8840..57392) | 324 | 1 (`git37-wave25-landing-1212.md`, 14421 B — new-row update, Table 2) | 0 |
| W with age >=2 d | 205 | — | — | 1 | 0 |
| C *-1214 studies | 15 | 17335 B (10267..21836) | 157 | 0 | 0 (censored) |

Set C detail (all single-commit at HEAD, landed 2026-12-14T04:42Z..07:30Z, age 0.02..0.13 d):
sizes 10267, 11420, 12610, 14318, 15217, 15311, 17230, 17335, 17354, 19897, 19928, 20167,
20567, 21768, 21836 B (files `git20-backlog-routing-trigger-1214.md` .. `git15-routed-row-total-time-1214.md`,
plus `git4-claim-to-landed-wave-1214.md` 19897 B and `git8-prefill-row-outcomes-1214.md` 20567 B).
At the mature stratum's raw 1.6% rate, P(0 events in 15) = (1-7/436)^15 = 0.78 (proven math) —
Set C's "0 failures" is the expected outcome even if size did matter, so Set C carries no
outcome information yet. Note the era shift: Set C's median first-size (17335 B) is far below
Set A's (26897 B) and Set W's (28299 B); pooling eras confounds size with cohort template.

### Set B (tier B) — brief-relayed verdicts have no attributable size

The one measured CODEX-VERIFY verdict (git14->rigel FAIL, LANDED 2026-12-14T00:25:15Z,
VERIFY-FIX `t_261214002517053374`) cannot be paired with a file size in this repo: there is
no `git14-wave286-landing-*` file, and `git log HEAD --since=2026-12-14T00:20:00Z
--until=2026-12-14T00:35:00Z -- studies/` is empty (non-git landings do not enter this
history as burst commits). The 2 censored lands (git13->sirius >=2496 s, git18->lyra
>=532 s at the ~00:52Z snapshot) are likewise unattributable. Attributable verdict-size
pairs from Set B: **0 of 5**.

## Findings

1. **The outcome half of the question is unrecorded in-repo.** Validated verify-fail events
   per landed study file: 0/1173 after audit; recorded PASSes: 0/1173. Any size-vs-outcome
   rate computed from git alone right now measures proxy artifacts, not verification.
2. **The apparent "small files fail" gradient is confounded by age.** Raw Q1 1.4% -> Q4 0.0%
   tracks median age 2.18 d -> 1.18 d (size-vs-age Spearman -0.546); all 7 raw events sit in
   the age >2 d stratum (7/436 = 1.6% vs 0/737 younger, who are simply censored). Holding age
   constant (>2 d), the raw size halves differ (2.75% vs 0.46%) but on 7 audited-away events
   (6 artifacts in the small half, 1 multi-row update in the large half), quartiles are
   non-monotone (2.8 / 2.8 / 0.9 / 0.0%), and after audit every cell is 0 validated events.
3. **Both standard git proxies fail validation on study files.** FIX-in-subject fired on
   study *topics* 4/4 times (no file gained a later FIX verdict); renewal fired on
   deliberately multi-row "**update**" files and one refilled slug 3/3 times, with different
   row ids in the later commits. Row-level rates (git35: 1.2% / 5.3%) do not transfer to
   file level without this audit.
4. **HEAD size is a consequence, not a predictor.** Only 3/1173 files changed size after
   first landing — exactly the 3 renewals, growing +7057..+16314 B. Naively banding by HEAD
   size dilutes the (already artifactual) gradient (1.0/0.7/0.3/0.3% by HEAD-size quartile, re-measured 2026-12-14) and
   would reward the growth that a renewal caused. First-landing size is the only honest
   predictor column.
5. **The wave-era cohort is far too young to read.** Set C (n=15, <=0.13 d old at the
   2026-12-14T07:52:44Z freeze) shows 0 events with P=0.78 under the mature raw rate; Set W's
   single raw event is a new-row update. Scoring either cohort's sizes against outcomes today
   would certify censoring as quality.
6. **No size threshold separates anything today.** Every quartile, half, and cohort above
   holds 0 validated events; a cap or a "small-file suspicion" band would be a rule invented
   from 7 audited-away artifacts (class 11: a cap the evidence did not ask for).

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **G** moves the goal (passing + gain on unseen weeks, C6/C14);
**M** measurable next wave; **D** decidable from records today; **C** cost (5 = smallest);
**N** not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Pair-record verdict + first-size at landing.** For every landed study row the leader records two fields on the row: `FIRST-BYTES <n>` (blob size at the landing commit, cf. Table 2 growth) and the CODEX-VERIFY verdict (`VERIFY-PASS` / `VERIFY-FAIL->FIX row` / `unverified >=<s>` per `git17-landing-to-verify-gap-1214.md`). Deciding numbers: attributable pairs today = 0/1173 (git) and 0/5 (tier B), so the size question is undecidable; one wave of pairs at n>=100 lands makes Tables 1-3 recomputable on validated outcomes. First executable step (next wave, no new tool): on each LANDED note, read the row within 60 s and post the pair; check = count complete pairs vs LANDED count at filing. | 5 | 5 | 3 | 5 | 5 | **23** |
| 2 | **No size gate or cap on studies until a validated outcome exists.** Deciding numbers: mature halves 2.75% vs 0.46% and mature quartiles 2.8/2.8/0.9/0.0% rest on 7/7 invalid events; 0 validated events in every band (8840..57392 B). A >20 kB cap would have flagged Q3+Q4 (0 raw events) and cleared Q1+Q2 (all 7 of them). Revisit only from rule-1 pairs with >=5 validated events per band. | 4 | 4 | 5 | 5 | 4 | **22** (loses tie-break: rule 1 creates the evidence) |
| 3 | **Report outcomes only on the age-mature stratum, label the rest censored.** Deciding numbers: 0/737 files aged <=2 d carry any raw event vs 7/436 aged >2 d (1.6%); Set C (n=15, <=0.13 d) has P(0)=0.78 under the mature raw rate. Rule: a size-vs-outcome table may headline only files aged >2 d at freeze; younger files print as `censored <age>`. | 4 | 5 | 5 | 5 | 4 | **23** (adopt with rule 1; scores below winner on G because it only disciplines reporting) |
| 4 | **Audit every proxy positive by subject + row id before it enters a table.** Deciding numbers: this run, 7/7 raw positives (100%) failed audit (4 topic words, 3 new-row updates with later row ids `t_2612120048395b90af`, `t_2612120224357b292c`). Rule: a FIX/renewal count ships only with its positive list read; any positive whose later commit carries a different row id is an update, not a FIX round. | 4 | 4 | 5 | 4 | 5 | **22** |
| 5 (REJECTED) | **Small-file suspicion band** (extra verify scrutiny below ~21 kB, the Q1 edge). Rejected on its own numbers: the Q1 excess (4/294 = 1.4%) is 2 topic-word subjects + 2 update files, with the other 3 raw events in Q2, concentrated in the oldest stratum; inside that stratum the mature quartiles are 2.8 / 2.8 / 0.9 / 0.0% on n=109 each with 0 validated events anywhere. | 2 | 3 | 2 | 3 | 2 | **12** |

**Winner: rule 1** (pair-record at landing), shipped with rules 3+4 as its reporting discipline
(mature-only headlines; audit-before-counting) and rule 2 as the standing guard until rule-1
pairs exist. Rule 5 is rejected: it would spend verify effort on the 294 smallest files to
chase artifacts that are fully explained by topic naming, multi-row updates, and age.

## Limits and unscanned scope

- **Hub verdicts are not in this clone.** No board DB and no network; CODEX-VERIFY PASS/FAIL
  notes and hub FIX notes for all 1173 rows are unscanned. Every in-repo rate here is a proxy
  lower bound, and after audit the validated event count is 0 — the study's central limit,
  not a finding that studies always pass.
- **Right-censoring is severe.** Study history spans only 2026-12-10..2026-12-14 (max age
  3.48 d at freeze); 737/1173 files are <=2 d old and the *-1214 cohort (n=15) is <=0.13 d old.
  Events that arrive after 2026-12-14T07:52:44Z are unscanned.
- **Non-git landings are invisible here.** Routed destinations (rigel/forge/lyra/altair)
  land outside this history (0 study commits in the 2026-12-14T00:20..00:35Z FAIL window);
  Sets A/W/C cover git-landed studies only, and Set B's 5 verdicts have 0 attributable sizes.
- **First-size definition.** Size is the blob at the first HEAD-history commit touching the
  file (the landed/squash size on main). A file whose first appearance already bundles a
  branch-side revision is still measured at its landed size — correct for prediction, but
  branch-internal drafts are unscanned (228 refs exist; branch commits were excluded by
  design to avoid branch+squash double counts).
- **Small event base.** All comparative rates rest on 7 raw, 0 validated events; Spearman
  values (-0.089 raw; -0.080 mature) are descriptive, with no significance claim. Quartile
  edges are data-derived (Set A), so bands are not pre-registered.
- **Era mixing.** Templates differ across cohorts (Set C median 17335 B vs Set W 28299 B);
  pooled bands mix template eras with ages — the mature-stratum cut mitigates but does not
  eliminate this.
- **Unscanned:** hub notes posted after the ~00:52Z tier-B snapshot; sibling cycle372 studies
  filed after this freeze (including seat git18's citation-density facet, a different row);
  any verdict recorded only in a non-git landing tree.
- The harness `opencode.json` modification (present before this row's first edit) was restored
  with `git checkout -- opencode.json`; it is not staged or committed by this row.

## Sources (dated; reference date 2026-12-14)

Age classes: tool/data within 60 days, method within 2 years, proven math any age named and
excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillA cycle372, seat git17 facet `study-file-size-outcome`; wave context: 70 git landings since 2026-12-14T04:02:36Z BASE, verified by reader+checker at filing) | 2026-12-14 | data (0 d) | Facet, cohort framing |
| S2 | Git measurement this run at HEAD `d3bd1c3` (2026-12-14T07:52:44Z): 1173 studies, first-size quantiles, quartile/age tables, 7-positive audit (subjects + row ids read per file), 89 commits on HEAD since 2026-12-14T04:02:36Z | 2026-12-14 | tool (0 d) | Sets A/W/C, Tables 1-4 |
| S3 | `studies/git35-verify-fix-rate-1214.md`: row-level proxies 24/1963 = 1.2% FIX-message, 106/1998 = 5.3% renewal, both lower bounds; brief-relayed VERIFY-FIX tag n=1 | 2026-12-14 | tool (0 d) | Proxy precedent, audit gap |
| S4 | `studies/git17-landing-to-verify-gap-1214.md`: LANDED->CODEX-VERIFY (FAIL in 1 s at 2026-12-14T00:25:15Z/00:25:16Z, VERIFY-FIX `t_261214002517053374`; censoring >=2496 s / >=532 s) | 2026-12-14 | data (0 d) | Set B, rule-1 verdict states |
| S5 | `studies/git48-lander-first-try-rate-1210.md` (census commit `45a75b1a`): 182 examined, 139 first-try (76.4%), 43 send-backs | 2026-12-10 | data (4 d) | First-try baseline, absent-board precedent |
| S6 | `studies/landing-verify-patterns-1210.md`; `studies/verify-gate-evidence-1210.md` | 2026-12-10 | method (4 d) | Verify bar a CODEX-VERIFY note publishes |
| S7 | `studies/git8-wave286-landing-1213.md`: wave286 landing mechanics (READY->LANDED train) for the routed cohort Set B reuses | 2026-12-13 | tool (1 d) | Set B cohort identity |
| S8 | C6/C12/C11/C14 goal, money-guard, no-invented-cap and unseen-weeks rules (kit preamble, read 2026-12-14) | 2026-12-14 | method (0 d) | Rules 2 and 5 |
| S9 | stdlib `statistics`/`datetime` — quantiles, Spearman ranks, binomial P(0)=(1-7/436)^15=0.78 | 2026-12-14 | proven math (any age, excluded) | Derived statistics |
| S10 | FIX-round re-measurement 2026-12-14 at HEAD `d3bd1c3`: live `files_of` probe prose->`['One']`, allocation->`['git17']`, plain->`['studies/git17-study-file-size-outcome-1214.md']` (`superleader/files_disjoint.py:79` def, `:126` call site, `:405` `files_of`); round-1 commit `6cefe2c` and round-2 commit `a6126b3` both single-study-file diffs drawing the same FIX; precedent `tests/test_git50_fleet_table_gaps_audit_1214.py` landed 2026-12-14 (commit `507fd46`) plus `studies/files-section-acceptance-1210.md:97`, `:110` | 2026-12-14 | tool (0 d) | FIX answer, carrier form |

Dated tally: S1-S8 + S10 = 9 dated sources within 60 days at 2026-12-14 (oldest 2026-12-10, 4 d);
S9 is proven math, named and excluded per the brief.

## FILES

- studies/git17-study-file-size-outcome-1214.md

## CHECK

- Brief CHECK: `test -f studies/git17-study-file-size-outcome-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-study-file-size-outcome-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git17-study-file-size-outcome-1214.md`
- Replay proofs: `git log HEAD --oneline -- studies/git17-study-file-size-outcome-1214.md`
  (0 lines before this write); per-file replay via `git log HEAD --format='%h %cI %s' -- <path>`
  and `git show <first-commit>:<path> | wc -c` for any row of Tables 1-2;
  `git status --short` before commit (only this study file; harness `opencode.json` restored).

## CHECK output (measured, not claimed)

Measured 2026-12-14 on this round's final text:
- temp-applied (`STUDY_TEXT` written verbatim to the study path for this check only, then
  removed): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-study-file-size-outcome-1214.md`
  -> 55 dated lines (>=5);
  `python3 tools/study_freshness_check.py studies/git17-study-file-size-outcome-1214.md` ->
  exit 0 (`dated=19 oldest=2026-12-10 reference=2026-12-14`).
- with the study file absent (carrier-only tree):
  `python3 -m pytest -q tests/test_git17_study_file_size_outcome_1214.py` -> `6 passed, 1 xfailed`
  (the xfail is the READY-PATCH pin); full suite `python3 -m pytest -q` ->
  `5106 passed, 4 skipped, 314 xfailed in 157.04s` (last line also carried on the RESULT line).
- mutation proof 2026-12-14: replacing `26897` with `99999` in `STUDY_TEXT` makes
  `test_results_table_keys_present` fail on needle `26897` (the anchor bites); restored.
- `git status --porcelain` before commit: only `tests/test_git17_study_file_size_outcome_1214.py`
  (harness `opencode.json` restored via `git checkout -- opencode.json`, not staged).
'''

def _dated_lines(s):
    return [ln for ln in s.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("n=1173", "26897", "0/1173", "21338.5", "2.75%", "d3bd1c3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**23**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round" in STUDY_TEXT
    assert "a6126b3" in STUDY_TEXT
    assert "6cefe2c" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git17 study-file-size-outcome: landed study file size\n"
    assert files_of(alloc) == ["git17"]
    plain = "## FILES\n- studies/git17-study-file-size-outcome-1214.md\n"
    assert files_of(plain) == ["studies/git17-study-file-size-outcome-1214.md"]


def test_derived_arithmetic_recomputed():
    # Mature (>2d) halves: 6/218 and 1/218 raw (all 7 audited away).
    assert round(6 / 218 * 100, 2) == 2.75
    assert round(1 / 218 * 100, 2) == 0.46
    # Set C censoring: P(0 events in 15) at mature raw rate 7/436.
    assert round((1 - 7 / 436) ** 15, 2) == 0.78
    # Recipe totals: rule1 5+5+3+5+5, rule2 4+4+5+5+4, rule5 rejected 2+3+2+3+2.
    assert 5 + 5 + 3 + 5 + 5 == 23
    assert 4 + 4 + 5 + 5 + 4 == 22
    assert 2 + 3 + 2 + 3 + 2 == 12
    assert statistics.median([8840, 57392]) == 33116


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
