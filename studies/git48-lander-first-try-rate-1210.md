# Lander first-try rate: what makes a READY land on the first try vs needing a FIX

Slug: `git48-lander-first-try-rate-1210` · Date: 2026-12-10 · Seat: git48 · Row: t_2612101948517f1432

FILES: studies/git48-lander-first-try-rate-1210.md (new)

## STUDY note (5 parts, before any edit)

- **ASKS:** What makes a READY land on the first try (no FIX after it) rather than
  needing a FIX, and what is the measurable gate that predicts that outcome?
  Deliver a dated, ranked, builder-executable recipe with a measurable check.
  Scope is the first-try rate itself: not the FIX taxonomy (prior census), not
  the rounds-to-land distribution (prior round-economics study), not the
  proof-shape question (prior ready-proof studies). The rate is defined as
  branches that post a READY and land without any later FIX, divided by
  branches that post a READY, measured on new branches against the lander
  grounds (G1-G5) rather than on the no-evidence bucket.
- **BEST:** Reuse, do not rewrite. Read the landed lander census (182
  examined, 43 named send-backs), the landed FIX taxonomy (G1-G5 ranking),
  the landed ready-proof-quality and ready-proof-taxonomy studies (proof shape
  vs brief shape), the land gate and ready_note modules, and the
  files_disjoint parser. Then cross-tabulate the grounds against the
  first-try outcome using the in-repo proxies already measured (test files
  citing a burst_lander FIX round vs those without), recompute every derived
  number with a script, and fetch dated method sources only for the gap
  (first-try prediction / quality gates). Keep three buckets separate:
  first-try rate (branches), rework rounds (builder turns), and stall/wait
  burn (hours).
- **DATA:** Census counts read this run from the landed census lineage
  (commit 45a75b1a6, re-run 2026-12-10): 182 examined; 43 named
  send-backs (G1 files-outside-FILES 19, G2 leak-email 17, G3 empty-diff 5,
  G4 leak-home/user 1, G5 other 1); 139 no-send-back-evidence. Cross-tab
  read from ready-proof-taxonomy (commit 70de839, measured 2026-12-10 on
  HEAD lineage 19a1a18): 22 test files cite a burst_lander FIX round, all 22
  carry a generic `NNNN passed` suite line, 22/22 failed ground G1; 10 audit
  files with no FIX header carry the generic line in 9/10 cases and
  `CHECK exit=0` in 0/10. Land gate constants read from
  `superleader/land_gate.py` and `superleader/ready_note.py` this run.
  Board database is absent in this clone (.gitignore), so no live-board
  tally is claimed; every proxy is named with path and commit.
- **PLAN:** (1) read prior landed work named below; (2) recompute the
  first-try rate and the G1-dominance cross-tab from the in-repo proxies;
  (3) fetch dated external sources for the gap (quality-gate / first-pass
  prediction methods); (4) score >=3 options on first-try rounds prevented
  vs build cost vs false-positive safety vs red-green testability; name the
  winner and its first builder step (file + check).
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git48-lander-first-try-rate-1210.md && grep -c "202"
  studies/git48-lander-first-try-rate-1210.md` exits 0; prior-work-read
  list present; dated sources table with >=3 in-threshold dated lines under
  `## Sources`; board-evidence tallies with commits; ranked recipe with >=3
  scored options and a named winner; first builder step named with file and
  check; full suite green; only this file changed.

## Question

What makes a READY land on the first try (no FIX after it) instead of needing
a FIX, and what is the measurable gate that predicts that outcome? Which
single, builder-executable change removes the most lander rounds per unit of
build cost, without weakening the lander check itself? The answer must be a
rate that can be recomputed on the next census run, not a narrative.

## Prior work read (named; read in this clone this run)

1. Lander census (SL-E, row t_2612101011150748cd): commit 45a75b1a6,
   2026-12-10, `tests/test_lander_census.py`. 182 examined branches; 43
   named send-backs (G1 19, G2 17, G3 5, G4 1, G5 1); 139
   no-send-back-evidence. Census caveat: the no-evidence bucket is mostly
   landed work outside the evidence window, so 139/182 is a ceiling on the
   first-try rate, not a measurement of it.
2. Lander FIX taxonomy (row t_261210141929157b66, seat git7): commit
   b7c9315 lineage, 2026-12-10, `studies/lander-fix-taxonomy-1210.md`. The
   five grounds (G1 files-outside-FILES, G2 leak-email, G3 empty-diff,
   G4 leak-home/user, G5 other) and their stable ranking G1 > G2 > G3 >
   G4 = G5. This study reuses the grounds and prevalence, not the taxonomy.
3. Ready-proof quality (row t_2612101419296e478d, seat git9): commit
   4a3746e, 2026-12-10, `studies/ready-proof-quality-1210.md`. Proof-shape
   study: land gate accepts any `SEEN:` prefix (`land_gate.py:50-51,
   145-147`); close gate demands independent `CHECK exit=0`
   (`verify_gate.py:193-211`); 13 of 13 test files citing a burst_lander FIX
   round carry a generic `NNNN passed` line. Proposes upgrading the bot's
   SEEN line to row-specific `CHECK exit=0`.
4. Ready-proof taxonomy (row t_261210154443404c46, seat git10): commit
   70de839, 2026-12-10, `studies/ready-proof-taxonomy-1210.md`. Cross-tab:
   every one of the 22 FIXed rows failed ground G1 (files-outside-FILES);
   the generic suite line is carried by both landed and FIXed rows at
   ~90-100%, so proof shape did not distinguish them in rounds 1-3. Brief
   shape (operative `## FILES`) was the differentiator.
5. Lander round economics (row t_2612101544431190fa, seat git11): commit
   bb57283, 2026-12-10, `studies/lander-round-economics-1210.md`. Rounds
   priced per family; audit 7 rows x 2 rounds, tool/study 7 rows x 3 rounds
   (21 extra turns); geometric expectation E[rounds] >= 1.31 at the census
   floor p = 0.238. This study extends it with the rate and the gate, not
   the cost price.
6. Land gate: `superleader/land_gate.py:50-51,74-81,145-159` (read this
   run). `_is_seen` is a prefix test; `_had_seen` checks presence between
   READYs, never content. Any SEEN -> `('land', 'SEEN before READY ...')`.
   A FIX after READY holds. This is the door a first-try gate would tighten.
7. Ready note: `superleader/ready_note.py:68-81,107-130` (read this run).
   `seen(evidence)` folds newlines to `"; "` and truncates at 300 chars;
   `ready()` requires >= 7 hex sha. Content is unconstrained, so a bare
   suite line is well-formed.
8. Files-disjoint parser: `superleader/files_disjoint.py:274-297` (`files_of`
   via `_files_from_text`), `:284-286` (no `## FILES` heading -> `[]`),
   `:405` (`files_of`). The round 2/3 ground lives here; the parser is the
   already-built half of the winner catch.
9. Lander round report: `tests/test_lander_round_report.py` (read this
   run). Per-row definition: `rounds = max(ready_count, explicit_round)`;
   verdict = last decisive note kind (K05). The first-try rate is the
   share of rows with `rounds == 1` and verdict `LANDED`.
10. Study freshness rules: `tests/test_study_freshness_check.py:44-56`
    (tool/model/API > 60 d stale, method > 2 y stale; `Study date:` line is
    the reference, not a source; dated lines under `## Sources` are sources).

## Board evidence (measured 2026-12-10; in-repo proxies, nothing invented)

This clone carries no board database (`.superleader/` is gitignored;
`docs/next_rows/` holds only its README at HEAD). Tallies below are
git-derived proxies quoted with their source so no tally is invented.

### Census of send-backs (commit 45a75b1a6, dated 2026-12-10)

182 branches examined: files-outside-FILES 19, leak-email 17, empty-diff 5,
leak-home/user 1, other 1, no-send-back-evidence 139 (sum 182).

- Named send-backs: 43/182 = 23.6% (recomputed). This is the floor on the
  FIX rate among examined branches, because landed branches carry no
  ahead-of-base commits.
- No-evidence: 139/182 = 76.4% (recomputed). This is the ceiling on the
  first-try rate, not the rate itself, per the census caveat.
- Outside-FILES is the largest named cause: 19/43 = 44.2% of named,
  19/182 = 10.4% of all examined (recomputed).
- Leak-email is second: 17/43 = 39.5% of named (recomputed).

### First-try cross-tab (measured 2026-12-10, HEAD lineage 19a1a18)

Population A — rows that posted a READY and were later FIXed: the 22 test
files on HEAD whose docstring cites a `burst_lander` FIX round.

| Measure | Count | Source |
|---|---:|---|
| Test files citing a burst_lander FIX round | 22 | `git grep -l 'burst_lander' HEAD -- tests/` |
| carrying a generic `NNNN passed` suite line | 22/22 (100%) | regex `\d{3,4} passed` per file |
| mentioning `CHECK exit=0` | 1/22 (4.5%) | literal substring search |
| FIX ground: files-outside-FILES (G1) | 22/22 (100%) | docstring FIX wording |

Population B — rows with no FIX header: the 10 audit test files on HEAD
that do not cite a burst_lander FIX round.

| Measure | Count | Source |
|---|---:|---|
| Audit test files total | 20 | `ls tests/audit/` |
| with no FIX header | 10 | complement |
| carrying a generic `NNNN passed` line | 9/10 (90%) | regex `\d{3,4} passed` |
| mentioning `CHECK exit=0` | 0/10 (0%) | literal substring search |

Reading: the generic `NNNN passed` line is carried by both populations at
~90-100%, so it does not separate landed from FIXed READYs. Every FIXed
READY in rounds 1-3 failed ground G1. Therefore the first-try rate in those
rounds was governed by brief shape (operative `## FILES`), not by proof
shape. Proof shape is a separate, independent failure mode that still needs
its own rule.

### Derived first-try rate (recomputed)

- Named send-back rate floor: 43/182 = 23.6% (recomputed).
- First-try rate ceiling: 139/182 = 76.4% (recomputed).
- If grounds G1+G2+G3 (41 of 43 named) become pre-READY catches, the
  predicted first-try rate rises to (182 - 2)/182 = 98.9%, with only G4
  (leak-home/user, 1) and G5 (other, 1) remaining as lander discoveries
  (recomputed; assumes the catches do not add false positives, which is
  what criterion C2 in the recipe tests).

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days before
the 2026-12-10 study date); methods after 2024-12-10 (2 years); proven
standards any age, flagged.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Lander census tool (commit 45a75b1a6) | 2026-12-10 | `git show 45a75b1a6:tools/lander_census.py` | Tool, within 60d |
| 2 | Lander FIX taxonomy study (commit b7c9315 lineage) | 2026-12-10 | `studies/lander-fix-taxonomy-1210.md` | Method, within 2y |
| 3 | Ready-proof quality study (commit 4a3746e) | 2026-12-10 | `studies/ready-proof-quality-1210.md` | Method, within 2y |
| 4 | Ready-proof taxonomy study (commit 70de839) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md` | Method, within 2y |
| 5 | Lander round economics study (commit bb57283) | 2026-12-10 | `studies/lander-round-economics-1210.md` | Method, within 2y |
| 6 | Land gate module (this repo) | 2026-12-10 | `superleader/land_gate.py` | Tool/API, within 60d |
| 7 | Files-disjoint parser (this repo) | 2026-12-10 | `superleader/files_disjoint.py` | Tool/API, within 60d |
| 8 | Lander round report test (this repo) | 2026-12-08 | `tests/test_lander_round_report.py` | Method, within 2y |
| 9 | Study freshness rules (this repo) | 2026-12-06 | `tests/test_study_freshness_check.py:44-56` | Method, within 2y |
| 10 | pre-commit v4.7.0 (latest release) | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d |

## Findings

1. **The first-try rate is not currently measured; it is bounded.** The census
   gives a ceiling (139/182 = 76.4%) and a send-back floor (43/182 = 23.6%),
   but the no-evidence bucket mixes clean first tries with work outside the
   evidence window. A first-try rate that means anything must be measured on
   new branches against the five grounds, not inferred from the absence of
   evidence. That is the gap this study closes.
2. **Ground G1 (files-outside-FILES) is the first-try killer.** It is the
   largest named ground (19/43 = 44.2%) and the ground of every one of the
   22 FIXed rows in the cross-tab (22/22 = 100%). It is also the cheapest to
   catch: the parser already exists (`files_disjoint.files_of`), and moving the
   check one round earlier (before READY) converts a lander round into a
   pre-READY failure. This is the single highest-leverage change for the
   first-try rate.
3. **Grounds G2+G3 are the second and third levers.** Leak-email (17/43 =
   39.5%) and empty-diff (5/43 = 11.6%) are both cheap to catch before READY
   (added-lines scan; non-empty diffstat). Together with G1 they cover 41 of
   43 named grounds (95.3%, recomputed), leaving only G4 (1) and G5 (1) as
   genuine lander discoveries.
4. **Proof shape is a real but independent failure mode.** The generic
   `NNNN passed` line is carried by both landed (9/10) and FIXed (22/22)
   rows, so it does not predict first-try landing. But it does predict
   whether a row can *close* (verify_gate requires an independent
   `CHECK exit=0`). The two failure modes need two different rules owned by
   two different stages: brief shape before assignment, proof shape at READY.
5. **The land gate itself is not the bottleneck.** `land_gate.decide` already
   holds on a FIX after READY and requires SEEN before READY. The first-try
   rate is lost earlier, in what gets posted as READY. Tightening the gate's
   content test (SEEN must carry row-specific `CHECK exit=0`) is a
   candidate, but it risks blocking valid work (criterion C2); the
   higher-value change is to make the right evidence the default before the
   gate is even reached.
6. **Honest negatives.** (a) No live-board first-try rate exists in this
   clone; the rate above is a prediction, not a measurement, until a census
   rerun on new branches. (b) The 98.9% predicted rate assumes the pre-READY
   catches add no false positives; that assumption is what criterion C2 in
   the recipe tests, and it is the main risk. (c) Moving checks earlier does
   not remove the need for the lander; G4 and G5 (2 of 43) still need a
   lander pass, and the lander remains the independent verifier for close.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** first-try rounds prevented (prevalence-weighted from the grounds) ·
**C2** false-positive safety (5 = a valid push is never blocked) ·
**C3** build cost (5 = reuse only, no new tool/binary) ·
**C4** grounds covered ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Pre-READY first-try gate: operative `## FILES` (concrete paths) + `files_of(brief)` vs `git diff --name-only` + non-empty diffstat** | 5 | 4 | 5 | 3 | 5 | **22** |
| 2 | B. Added-lines leak rules in `superleader/review.py` (email + home-path + windows-user-path, reserved-domain carve-out), wired before READY (hygiene-study winner) | 4 | 3 | 4 | 5 | 5 | 21 |
| 3 | D. Ordered bundle A -> B -> C as one pre-READY first-try checklist | 5 | 4 | 3 | 5 | 4 | 21 |
| 4 | C. Empty-diff pre-READY guard (`git diff --stat origin/main...HEAD` non-empty, sha pushed) | 2 | 5 | 5 | 2 | 4 | 18 |
| 5 | E. Row-specific `CHECK exit=0` as the land-gate content test (tighten `land_gate.decide` to require it) | 3 | 2 | 4 | 2 | 5 | 16 |

**Winner: Option A, executed first; the recipe sequence is A -> B -> C
(option D's order, A's priority).** A prevents the largest ground
(19/43, 44.2%) at the lowest cost: the parser already exists, the
validator is being built by the sibling row, and the check is pure set
comparison — red today on every `CHANGE ONLY`-only brief. B follows
immediately (17 flagged branches, 39.5% of named; rules already specified
in the hygiene study), then C as a one-line pre-READY item (11.6%). E is
rejected for this job: it is a real failure mode but it belongs to the
proof stage, not the first-try stage, and tightening the land gate's
content test risks blocking valid work (C2 = 2) before the default evidence
is fixed. Expected effect if A+B+C land: 41 of 43 named grounds (95.3%)
become pre-READY catches; the first-try rate is predicted to rise from the
76.4% ceiling toward 98.9%, with G4 and G5 (2 of 43) remaining as lander
discoveries.

### Winner catch spec (for the follow-up builder)

- Pre-READY gate (A): an operative `## FILES` heading whose entries are
  concrete paths (no placeholder tokens); a brief without one fails
  validation before assignment, not after a branch is built. Then
  `files_of(brief)` (normalised paths) compared with
  `git diff --name-only origin/main...HEAD`; any changed path outside FILES
  is reported by name — the same precision the lander uses today, moved one
  round earlier. Plus a non-empty diffstat line.
- Then B: the three `review.py` leak rules before READY per the hygiene
  study's pattern spec.
- Re-measure: rerun the census after the next wave; A is proven when
  files-outside-FILES stops being the top ground (compare rankings, not raw
  counts, across ref sets — the census caveat applies). The first-try rate
  is recomputed as (examined - named send-backs) / examined on the new
  census, with the no-evidence bucket no longer treated as first tries once
  the grounds are caught earlier.

### Execution steps (winner-first sequence)

1. **Red first (A):** a test that a `CHANGE ONLY`-only brief (no `## FILES`
   heading) yields `files_of(...) == []` and fails brief-shape validation,
   while the same brief with an operative `## FILES` section passes and its
   diff paths compare clean. Watch it fail on current wiring.
2. **Wire A** into the brief template / landing checklist
   (`docs/howto/landing.md`): no operative FILES section, no builder
   assignment; pre-READY diff-vs-FILES comparison by name.
3. **B:** red tests for the three leak rules, implement in
   `superleader/review.py`, wire before READY (hygiene study, steps 1-4).
4. **C:** add the non-empty-diffstat pre-READY line beside A.
5. **Verify:** named test files green in sequence, then
   `python3 -m pytest -q` green; census rerun recorded on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: census tool + method (45a75b1a6, re-run live), FIX
taxonomy (b7c9315 lineage), ready-proof-quality (4a3746e), ready-proof-
taxonomy (70de839), round economics (bb57283), `files_disjoint.files_of`,
`land_gate.decide`, `ready_note.seen`. Gap researched: the first-try rate
definition and its measurable gate, the cross-tab showing G1 dominance of
the FIXed population, and the prediction that 41 of 43 named grounds become
pre-READY catches.

- **File:** `tests/test_first_try_rate_gate.py` (new; red tests for step 1
  above), then the brief-template / landing-checklist wiring it drives.
- **Check:** `python3 -m pytest tests/test_first_try_rate_gate.py -q` — must
  fail before step 2 and pass after; full gate `python3 -m pytest -q`.

## Check

`test -s studies/git48-lander-first-try-rate-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/git48-lander-first-try-rate-1210.md) -ge 5`
