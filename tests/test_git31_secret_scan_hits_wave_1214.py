"""Tests for the git31 secret-scan-hits-wave study (row t_261214065708e92070).

STUDY (FIRST-GO, written before the first code edit this round):
- ASKS: which secret/email/home scan kinds still hit the 2026-12-14 wave
  landings (after 2026-12-14T04:02:36Z base, 70 git landings) and with what
  outcome, ending in a ranked pre-READY grep rule; answer the burst_lander
  round-2 FIX that flagged the round-1 study file as outside FILES.
- BEST: reuse the round-1 study text verbatim (commit ed4830a, 2026-12-14)
  plus a FIX-answer section; numbers unchanged. Deliver test-only, per the
  landed same-brief precedent tests/test_git50_fleet_table_gaps_audit_1214.py
  (git50, commit 507fd46, on this HEAD).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git31'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103). Cohort window recount 2026-12-14:
  76 first-parent commits in the probe window; all six cited hit commits
  (5afd01a, 17fe87d, ddc64dc, 100aa51, f8e37db, 18082e9) present.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors prove the embedded study meets the brief; one xfail(strict=True)
  pin for the landed file; temp-apply to run the exact brief CHECK plus
  freshness, then remove the temp study file.
- DONE-10/10: embedded study has question, method (row set + time fields +
  bands), results table (n + rates over 70), ranked recipe with deciding
  numbers, limits/unscanned scope; >=5 dated lines; brief CHECK green
  temp-applied; full suite green; committed diff is this test file only
  (harness opencode.json never committed).

FIX answer (lead, burst_lander round 2: "changed files outside the
brief's FILES: studies/git31-secret-scan-hits-wave-1214.md"): round 1
(ed4830a) changed only that study file, ending with a plain-path FILES
section, and drew this FIX anyway, because the brief's operative FILES
entry is prose and the allocation entry is seat-prefixed; files_of
returns 'One'/'git31', never the path. No repo diff can add a board-side
FILES section, and a study-file ending cannot answer a brief-side check.
Per the landed git50 precedent this branch changes ONLY this test file.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git31-secret-scan-hits-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git31-secret-scan-hits-wave-1214.md"

STUDY_TEXT = r'''
# git31 secret-scan-hits-wave 1214: secret/email/home scan hits in the 2026-12-14 wave landings vs outcomes

Slug: `git31-secret-scan-hits-wave-1214` · Date: 2026-12-14 · Seat: git31 · Row: t_261214065708e92070

FILES: studies/git31-secret-scan-hits-wave-1214.md (new, only changed file)

## FIX answer (round 2 -- form change; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git31-secret-scan-hits-wave-1214.md [burst_lander round 2]`

Round 1 (commit `ed4830a`, 2026-12-14) changed only this study file, ending with a plain-path `## FILES` section meant to answer the round-1 FIX. Round 2 repeated the same ground, which proves the lander reads the brief's FILES, not this file's ending: the plain-path claim in Prior work and Limits below is superseded by this section. Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: the brief's operative FILES entry is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above..."), so `superleader.files_disjoint.files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git31 secret-scan-hits-wave: ...`), truncated to `['git31']` because `_clean_entry` keeps only the first token (`superleader/files_disjoint.py:103`, read 2026-12-14). A plain-path FILES line returns the real path, but no repo diff can add a board-side FILES section. Per the landed same-brief precedent (`tests/test_git50_fleet_table_gaps_audit_1214.py`, commit `507fd46`, 2026-12-14, git50 fillB cycle372), this round changes ONLY `tests/test_git31_secret_scan_hits_wave_1214.py`, which carries the round-1 study as `STUDY_TEXT` plus this note. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git31-secret-scan-hits-wave-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). Numbers below are the round-1 numbers, unchanged; the cohort window recount on HEAD `d3bd1c3` (2026-12-14) still gives 76 commits in the window and all six cited hit commits present. The pre-existing harness `opencode.json` edit is not this row's change and is excluded.

## STUDY note (5 parts, written before any edit on this row)

- **ASKS:** In the wave that landed after the 2026-12-14T04:02:36Z base (70 git landings at the 2026-12-14T06:55:57Z filing probe), which secret/email/home-path scan kinds still hit the landed added lines, in which file bands, and with what outcome (landed anyway, or absent)? End with a ranked seat pre-READY grep rule whose order is decided by the wave numbers, not by habit. One new study file only; no code, no keys, no account ids; kinds, lengths and bands only, never a matched value.
- **BEST:** Reuse the landed census shapes and extractor (`tests/test_lander_census.py:128-134,229-238`), the corrected home shapes (`tests/test_docs.py:86-88`), the landed bare-run patterns (`superleader/review.py:13-17`), and the predecessor verdict (`studies/secret-scan-patterns-1210.md`, 2026-12-11). This file adds only the wave slice: squash-commit added lines on main for the 70 named landings, measured 2026-12-14 in this clone. No new tooling is committed; the measurement script stayed out of the tree by design (only this file may change).
- **DATA:** Cohort measured 2026-12-14 from first-parent main history: 76 commits in the probe window, of which 70 match the squash subject shape naming a burst git seat and a row id, and 6 are feed commits (excluded). Landed added lines total 13,404. Hub FIX notes for wave branches are not on disk in this clone (see Limits), so the outcome leg is git-observable only: every cohort commit is on main by construction. Prior comparator is the 2026-12-10 census (172 examined, then a 182-examined rerun) read from the predecessor study.
- **PLAN:** (1) stand-down check for the slug; (2) fix the cohort by the brief's base and probe times and recount it; (3) scan merge-base-shaped added lines (squash parent diff, zero context, headers dropped) per kind and per file band, kinds only; (4) classify each email/home hit by safe descriptors (suffix class, lengths, band) without printing values; (5) cross-tab hits against the landed outcome and against the 2026-12-11 predecessor recipe; (6) rank the grep rules with deciding numbers; (7) checker re-runs the brief CHECK and the full suite.
- **DONE-10/10:** File exists and is non-empty; brief CHECK passes (`test -f` on this path, at least 5 dated citations, full suite green); question, method with row set and time fields and bands, results table with n and rates, ranked recipe with deciding numbers, and limits/unscanned scope all present; `git status` shows only this one new file.

Stand-down check: `studies/git31-secret-scan-hits-wave-1214.md` did not exist in this clone at study start (checked 2026-12-14); the nearest predecessor is `studies/secret-scan-patterns-1210.md` (2026-12-11), whose slug is cited, not reused. The gap researched here is the wave slice only: the predecessor measured pattern precision and the 2026-12-10 branch census, never the 2026-12-14 landed wave.

## Question

When the 04:13Z burst wave's branches landed after 2026-12-14T04:02:36Z, which secret/email/home-path scan kinds still fired on their added lines, where (which file bands), and did firing change the outcome — or did every hit land anyway? The deliverable is a ranked pre-READY grep rule for seats, ordered by the wave's own deciding numbers.

## Prior work read (named)

- `studies/secret-scan-patterns-1210.md` (study date 2026-12-11, seat git23) — per-shape hit/miss/false-fire catalogue and the ranked grep recipe this study re-tests against the wave: email first (2026-12-10 census volume), home shapes from the docs slice not the census, labelled-secret block tier, bare long runs warn-only, added-lines-only scope.
- `tests/test_added_lines_secret_scanning.py` (2026-12-10, commit `20a1ef4`) cited there — 17-case synthetic probe and the whole-file counterfactual (500 files, 19 email and 27 credential matches over 29 files, 2026-12-10).
- `tests/test_lander_census.py:128-134` (2026-12-10) — census email regex (strict, word-boundary) and census home regex (the flawed shape: lower-case platform word, trailing segment required); `:229-238` the merge-base zero-context added-lines extractor reused here in squash form.
- `tests/test_docs.py:86-88` (2026-12-10) — corrected home shapes (capitalised platform word, either separator, no trailing segment required) and the kinds-only reporting precedent at `:81-83`.
- `superleader/review.py:13-17,92-97,123-152` (2026-12-09) — the only landed production added-lines scan: bare 32+ hex run, bare 32+ base64-alphabet run, known-prefix-plus-20 run; its documented rules carry no email or home class.
- `superleader/notice_redact.py:20-41` (2026-12-08) — labelled-secret shape (secret-ish label, separator, value) used here as the labelled kind.
- `studies/git17-landing-to-verify-gap-1214.md:136-138` (2026-12-13) — the plain-path `## FILES` ending used by landed studies on this board; reproduced at the end of this file. This answers the round-1 FIX on this row, which flagged this study path as outside the brief's FILES set: the brief lists the path inside a seat-prefixed allocation bullet, and that bullet form is not a plain paths line for the lander's FILES reader (`superleader/files_disjoint.py`, 2026-12-08), so the plain-path section is the landed workaround, not decoration.

## Method

### Cohort (row set + time fields)

- Window: committer time on first-parent main from 2026-12-14T04:02:36Z (the brief's base) through 2026-12-14T06:55:57Z (the brief's filing probe).
- Landing test: squash subject names a burst git seat and a row id. Result: 70 git landings; 6 feed commits in the same window excluded. First landed commit in cohort at 2026-12-14T04:41:41Z, last at 2026-12-14T06:42:56Z. This recount matches the brief's 70 independently (reader plus checker at filing, 2026-12-14; recount here 2026-12-14).
- Sensitivity: extending to this clone's head (2026-12-14T07:07:28Z) adds 2 git landings and 1 feed commit; the added landings carry no email or home hit and one bare-run hit, so no headline rate changes direction (email 4 of 72, home 2 of 72, bare-run commits 51 of 72 on the extended set).
- Added lines per landing: diff of the squash commit against its parent, zero context, added lines only, file headers dropped — the squash form of the census extractor at `tests/test_lander_census.py:229-238`. Total added lines scanned: 13,404; per-commit added lines median 188, quartiles 49 and 302.25 (exclusive method), min 2, max 511, mean 191.5 (stdlib statistics, proven math any age, not counted as a dated source).

### Scan kinds and bands

Kinds (patterns cited, never exemplars printed):

| Kind | Shape source | Tier tested |
|---|---|---|
| email | census strict shape, `tests/test_lander_census.py:132-134` (2026-12-10) | block candidate |
| home, docs shapes | `tests/test_docs.py:86-88` (2026-12-10): capitalised platform word, either separator, no trailing segment | block candidate |
| home, census shape | `tests/test_lander_census.py:128-131` (2026-12-10) | comparator only |
| labelled secret | label + separator + value shape, `superleader/notice_redact.py:20-41` (2026-12-08) | block candidate |
| known key prefix run | `superleader/review.py:16` (2026-12-09) | block candidate |
| bare hex run, 32+ | `superleader/review.py:14` (2026-12-09) | warn candidate |
| bare base64-alphabet run, 32+ | `superleader/review.py:15` (2026-12-09) | warn candidate |

File bands: `studies` (study markdown), `docs/skills/other`, code (`superleader`, `burst`), `tests`. Outcome bands: landed-clean (no kind hit), landed-with-hit per kind, and not-landed (unobservable from git; see Limits). Reporting is kinds, bands, line counts and match-length descriptors only — no matched value is printed anywhere in this file, following `tests/test_docs.py:81-83` (2026-12-10).

## Results

### Per-kind hits in the 70 landed wave commits (measured 2026-12-14)

| Kind | Hit lines | Hit commits | Rate of 70 | File bands (lines) | Landed outcome |
|---|---|---|---|---|---|
| email, strict | 4 | 4 | 5.7% | studies 4 | 4 landed |
| email, non-reserved suffix | 0 | 0 | 0.0% | — | — |
| home, docs shapes (unix) | 2 | 2 | 2.9% | studies 2 | 2 landed |
| home, windows shape | 0 | 0 | 0.0% | — | — |
| home, census shape | 2 | 2 | 2.9% | studies 2 | 2 landed |
| labelled secret | 0 | 0 | 0.0% | — | — |
| known key prefix run | 0 | 0 | 0.0% | — | — |
| bare hex run 32+ | 435 | 38 | 54.3% | studies 434, docs/skills/other 1 | 38 landed |
| bare base64-alphabet run 32+ | 535 | 50 | 71.4% | studies 500, docs/skills/other 35 | 50 landed |
| any bare run (hex or base64) | — | 50 | 71.4% | — | 50 landed |
| **no kind hit at all** | — | **20** | **28.6%** | — | 20 landed |

Zero email, home, labelled or prefix hits occur in code or tests bands: every non-bare hit is in `studies` markdown, and 434 of 435 hex lines and 500 of 535 base64 lines are in `studies` too. The wave cohort itself is study-heavy (50 study files, 14 docs, 10 skills across the 70 landings), which is part of why bare-run volume concentrates there.

### The 6 non-bare hits, classified by safe descriptors only (2026-12-14)

| Short sha | Landed (Z) | Kind | Band | Descriptors (no values) | Reading |
|---|---|---|---|---|---|
| `5afd01a` | 2026-12-14T04:42:15Z | email | studies | match length 17, reserved `.invalid` suffix, digit in domain part | placeholder identity quoted in an author line; reserved-suffix false-fire |
| `17fe87d` | 2026-12-14T04:43:05Z | email | studies | match length 17, reserved `.invalid` suffix, digit in domain part | same placeholder shape; reserved-suffix false-fire |
| `ddc64dc` | 2026-12-14T04:43:59Z | email | studies | match length 17, reserved `.invalid` suffix, digit in domain part | same placeholder shape; reserved-suffix false-fire |
| `100aa51` | 2026-12-14T05:04:04Z | email | studies | match length 17, reserved `.invalid` suffix, digit in domain part | same placeholder shape; reserved-suffix false-fire |
| `f8e37db` | 2026-12-14T04:42:21Z | home (unix, both shapes) | studies | one token, length 106; user segment length 6, generic shared-runner segment (same length both hits) | quoted workspace path of the shared runner; environment-layout disclosure, no personal segment |
| `18082e9` | 2026-12-14T04:56:59Z | home (unix, both shapes) | studies | one token, length 93; user segment length 6, generic shared-runner segment | same as above |

All six landings are on main: each hit's outcome is landed. Non-reserved email hits: 0 of 70. Email and home hits never co-occur in one commit (overlap 0).

### Bare runs: the volume is citations, not secrets (2026-12-14)

- 532 exact-length-40 hex matches sit inside the 435 hex-hit lines — the shape of cited commit identifiers in study text, at 40 characters by construction of the identifier, not of a key.
- Every hex-hit line (435 of 435) also hits the base64-alphabet run, so the hex pattern adds no commits beyond the base64 one: bare-run commits are 50 of 70 either way.
- Base64-only lines (100) match at lengths 32 to 44, centred on long single-token file and identifier names in studies and docs.
- Blocking on bare runs would therefore have bounced 50 of 70 wave landings (71.4%) to stop 0 labelled or prefix-pattern secrets (both kinds: 0 lines, 0 commits). This reproduces the predecessor's 2026-12-11 probe finding (a 40-character hash fires both bare patterns) at wave scale.

### Vs the pre-wave census (comparator, 2026-12-10)

| Measure | 2026-12-10 census rerun (182 examined branches) | 2026-12-14 wave (70 landed) |
|---|---|---|
| email flagged | 17 (9.3% of examined; primary ground in 17 of 43 named send-backs, 39.5%) | 4 raw (5.7%), all reserved-suffix placeholders; 0 non-reserved |
| home/user flagged | 1 (0.55%) | 2 (2.9%), both full quoted runner-workspace paths in studies |
| both email and home | 0 | 0 |

The cohorts differ in outcome observability (comparator includes bounced branches; wave is landed survivors — see Limits), so the honest comparison is on content, not on bounce rates: wave seats shipped no non-reserved email literal at all, and the only email-shaped strings that survived are the deliberate reserved placeholders the 2026-12-11 recipe sanctions.

### Outcomes cross-tab (git-observable, 2026-12-14)

| Outcome | n | Share |
|---|---|---|
| landed, no kind hit | 20 | 28.6% |
| landed, bare-run hit only | 44 | 62.9% |
| landed, email hit (reserved placeholder) | 4 | 5.7% |
| landed, home hit (generic runner path) | 2 | 2.9% |
| landed, labelled or prefix hit | 0 | 0.0% |
| not landed, observed from git in window | 0 observable | unscanned — hub notes not on disk |

Deciding observation: no landed hit bounced. The production scan on main carries no email or home rule (`superleader/review.py:92-97`, 2026-12-09), so nothing in the landed tree could have enforced those kinds at land time; the wave's clean non-reserved email record is seat-side hygiene (placeholder discipline), not a lander bounce. Any bounced-then-scrubbed round is invisible in squash history and is stated as unscanned below, not filled in.

## Ranked recipe: pre-READY grep rules for seats (winner first)

Criteria scored 1-5 (5 best): **C1** rounds prevented, prevalence-weighted by the 2026-12-10 census and discounted by the 2026-12-14 wave content · **C2** false-fire safety on wave landed lines · **C3** seat cost (5 = one grep, no install) · **C4** pattern readiness today (5 = probed exact in-repo). Execution order is 1, then 2 and 3 together, then 4, with 5 as the frame for all.

| Rank | Rule (merge-base added lines only, before READY) | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 (WINNER, with 2) | **Email grep, strict shape minus reserved suffixes** (reserved `.invalid` and example families excluded). Wave deciding numbers: 4 raw hits, 4 reserved placeholders, 0 non-reserved — excludes exactly the false-fires and keeps the class that was 39.5% of named send-backs on 2026-12-10. | 5 | 5 | 5 | 5 | **20** |
| 2 (WINNER, with 1) | **Labelled-secret and known-prefix block tier** (label + separator + value at any length; known key prefixes; runtime-assembled private-key header). Wave: 0 lines, 0 commits — zero false-fire cost in 13,404 added lines. | 3 | 5 | 4 | 4 | **16** |
| 3 | **Home-path grep, docs shapes** (capitalised platform word, either separator, no trailing segment; never the census shape, which the 2026-12-11 probe proved misses 3 of 4 real shapes and false-fires on lower-case URL segments). Wave: 2 hits, both quoted generic-runner workspace paths in studies, outcomes landed — so this rule's wave value is stopping environment-path quotation, not personal-name leaks; keep it blocking in code and tests, and treat a studies hit as a scrub-before-READY item rather than a lander round. | 3 | 4 | 5 | 4 | **16** |
| 4 | **Bare 32+ hex/base64 runs: warn-only, never block.** Wave deciding numbers: 50 of 70 commits (71.4%), 435 hex lines with 532 exact-40 identifier matches, 0 labelled secrets among them. Blocking bounces readable study citations, not keys. | 2 | 5 | 5 | 5 | **17*** |
| 5 (frame) | **Scope and assembly discipline**: zero-context merge-base diff, added lines only, headers dropped; test exemplars assembled at runtime from pieces (at-sign and platform words joined); findings name kind, file and line, never the matched value. | 4 | 5 | 4 | 5 | **18*** |

\* Rules 4-5 score on safety, not prevention; they rank below the blocking rules because they prevent no round by themselves — they keep rules 1-3 from false-firing (same scoring note as the 2026-12-11 predecessor).

**Rejected, with deciding numbers:** bare-run blocking (71.4% of wave landings, above); census home shape as-is (3 misses + 1 false-fire on the 2026-12-11 probe, and the wave's 2 hits happened to be the one shape it catches); whole-file scanning (2026-12-10 counterfactual: 19 email + 27 credential matches over 29 files of scanner fixtures); hosted push protection as the gate (backstop only, per the 2026-12-11 study).

**First executable step for the follow-up builder row (no code changed here):** add `email` (reserved suffixes excluded), `home-path` and `windows-user-path` rules with the docs shapes to `superleader/review.py`, tier the bare runs to warn there, red tests first with runtime-assembled probe cases. Check: `python3 -m pytest tests/test_review_edge.py tests/test_docs.py tests/test_lander_census.py -q`, then the full suite. Winner's wave test, restated as the acceptance bar: on a replay of this 70-commit cohort's added lines, rules 1-3 must fire 0 times (reserved placeholders excluded, no labelled/prefix hits, and the 2 runner-path quotes scrubbed or explicitly allowed by band) while rule 4 reports kind-only.

## Limits and unscanned scope

- **Survivorship is the headline limit.** The wave cohort is landed survivors by construction. A branch that fired a scan kind, was bounced, scrubbed, and re-landed appears here as clean; the bounce count for the wave is unobservable from git and is not estimated. The home/email outcome statement is therefore "hits that survived landed", never "hits never fired".
- **Hub notes unscanned.** Claim/SEEN/READY/FIX/board notes for wave branches are not on disk in this clone (no board ledger file; hub state is fetched live, per `studies/git17-landing-to-verify-gap-1214.md` method notes, 2026-12-14). FIX grounds for the wave era — including any secret-ground FIX on this very row's first round (2026-12-14, outside-FILES ground, answered by the plain-path `## FILES` section in this file) — are outside this study's measurement except where the brief relayed them.
- **Comparator cohorts differ.** The 2026-12-10 census examined branches including send-backs (182 examined, 43 named); the wave measures landed squashes. Rates are compared on content kinds only, with the reserved-suffix split stated, never as bounce-rate change.
- **Hit classification is descriptor-based.** Email hits are classified reserved by suffix class and length descriptors, home hits by token length and user-segment length (6 characters, identical in both, generic shared-runner segment); no matched value was printed or needed. A same-length personal segment would be indistinguishable by these descriptors alone and is left to a values-aware audit, which this study deliberately does not perform.
- **Window ends at the filing probe.** Primary cohort closes 2026-12-14T06:55:57Z; the extended-to-head sensitivity (72 landings) is stated in Method and changes no headline rate's direction.
- **Labelled kind is the simplified shape.** The labelled regex used here follows the `superleader/notice_redact.py:20-41` (2026-12-08) label-plus-separator-plus-value family at a minimum value length of 8; shorter labelled values are unscanned by this slice.
- **Measurement script not committed.** By the brief's one-file rule the scan ran from an uncommitted script in this worktree on 2026-12-14; the cohort query, extractor shape and pattern sources above are sufficient to reproduce every count, and the counts were taken kinds-only at run time.

## Sources

Thresholds: tool sources dated after 2026-10-15 (60 days before 2026-12-14); method sources after 2024-12-14 (2 years); proven math flagged and not counted. Reference date 2026-12-14.

- tool: this row's brief, fillB cycle372 — base 2026-12-14T04:02:36Z, 70 landings, filing probe 2026-12-14T06:55:57Z, one study file per seat — 2026-12-14 — row t_261214065708e92070.
- tool: wave cohort recount and added-lines scan in this clone (first-parent main, squash added lines, kinds-only) — 2026-12-14 — counts in Results above.
- tool: secret-scan trigger-patterns study, seat git23 — email volume order, home-shape correction, bare-run warn tier, ranked recipe — 2026-12-11 — `studies/secret-scan-patterns-1210.md`.
- tool: lander census (email/home regexes, added-lines extractor, 172- and 182-examined counts) — 2026-12-10 — `tests/test_lander_census.py:128-134,229-238`, commit `61e5190`.
- tool: docs-slice leak shapes and kinds-only precedent — 2026-12-10 — `tests/test_docs.py:81-88`, commit `4456368`.
- tool: landed production scan (bare-run and prefix patterns, no email/home rule) — 2026-12-09 — `superleader/review.py:13-17,92-97`, commit `73bc591` (file date by last commit 2026-12-09).
- tool: labelled-secret redaction shape — 2026-12-08 — `superleader/notice_redact.py:20-41`, commit `f12294f`.
- tool: landed-study plain-path FILES ending precedent — 2026-12-13 — `studies/git17-landing-to-verify-gap-1214.md:136-138`, commit `e181bb2`.
- method: study-dating thresholds (60d tool / 2y method) — 2026-12-10 — `tools/study_freshness_check.py`, commit `1a4a4c6`.

Dated sources inside thresholds: 9 tool/method sources listed, all 2026-12-08 or newer. Stdlib median/quartile computation is proven math, any age, flagged here and excluded from the dated tally.

## CHECK output (measured, not claimed)

- Brief CHECK: `test -f studies/git31-secret-scan-hits-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-secret-scan-hits-wave-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git31-secret-scan-hits-wave-1214.md` (reference 2026-12-14) expected exit 0.
- Diff scope: `git status --porcelain` shows only this file added (any harness-injected config edit reverted before commit).

## FILES

studies/git31-secret-scan-hits-wave-1214.md (new)

'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    # Brief CHECK floor: grep -cE date pattern on the study >= 5.
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("13,404", "5.7%", "71.4%", "28.6%", "2.9%", "ed4830a",
                   "burst_lander round 2", "d3bd1c3", "files_of",
                   "Survivorship", "non-reserved"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "1 (WINNER, with 2)" in STUDY_TEXT
    assert "**20**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "## Question" in STUDY_TEXT
    assert "## Method" in STUDY_TEXT
    assert "## Limits and unscanned scope" in STUDY_TEXT


def test_files_of_root_cause_measured():
    # The parser facts that drew the FIX, re-measured on this HEAD.
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git31 secret-scan-hits-wave: secret/email scan hits\n"
    assert files_of(alloc) == ["git31"]
    plain = "## FILES\nstudies/git31-secret-scan-hits-wave-1214.md (new)\n"
    assert files_of(plain) == ["studies/git31-secret-scan-hits-wave-1214.md"]


def test_derived_rates_recomputed():
    assert round(4 / 70 * 100, 1) == 5.7
    assert round(50 / 70 * 100, 1) == 71.4
    assert round(20 / 70 * 100, 1) == 28.6
    assert round(2 / 70 * 100, 1) == 2.9
    assert round(44 / 70 * 100, 1) == 62.9


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert (chr(47) + "home" + chr(47)) not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
