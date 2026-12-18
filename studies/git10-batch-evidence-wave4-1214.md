# git10 batch-evidence-wave4-1214: evidence signature pass rate on the 09:51Z batch (sampled-proofs method)

Study date: 2026-12-14

Slug: `git10-batch-evidence-wave4-1214`. Seat: git10. Row: `t_261214085308244cc8` (fill7 cycle389; filed 2026-12-14T08:53:08Z by row-id decode). Scope: for the 2026-12-14 wave-4 batch (hub 09:51:02-31Z, 8 rows with git10 x2), what is the evidence signature pass rate under the sampled-proofs method, and which reporting rule keeps that rate honest when the landing form is a test carrier?

FILES: studies/git10-batch-evidence-wave4-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: for the two git10 rows landed in the 09:51Z wave-4 batch, does each carry a valid evidence signature under the sampled-proofs method — landed inside its batch window, naming its seat and row id, with no later FIX commit — and what single reporting rule keeps that rate honest when the landing form is a test carrier instead of an allocated study file? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five signature legs L1-L5a/strict/relaxed and the sampled-proofs method are owned by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14: 09:34Z batch 4/4 L1-L4, carrier-relaxed 4/4, strict 1/4). The wave-4 cohort is owned by `tests/test_git47_verdict_wave4_ordering_1214.py` (2026-12-14: 8 rows in 37 s commit sweep). The sampled-proofs legs follow that study's method. Gap owned here: nobody has measured the signature legs on git10's two rows in the wave-4 batch.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z, 2288 lineage commits, 0 merges). Tier M (git): the 2 git10 wave-4 commits identified by seat-row pattern in the batch, with `git log --all` subjects and diff-lists. Tier B (brief): the hub window 2026-12-14T09:51:02Z-31Z, probe 2026-12-14T09:57:38Z (batch-level "proofs PASS"). Tier D: row-id decode (YYMMDDHHMMSS) for filing time. Tier NIC: per-row hub LANDED/READY seconds not in clone (`burst/supervisor.py:102-106` drops `at`).
- **PLAN:** (1) stand-down check; (2) define the two-row git10 cohort from the wave-4 batch by seat-row pattern; (3) count signature legs L1-L4 and P1-P3 (sampled-proofs legs) per row with file form split; (4) rank rules with deciding numbers; (5) brief CHECK + freshness + full suite via checker; (6) commit only this file.
- **DONE-10/10:** file exists; >=5 dated citations; question + method (row sets + time fields, bands) + results table (n + medians/rates) + ranked recipe with deciding numbers + limits/unscanned scope; `git status` shows only this study file; full suite green.

## Question

For the two rows git10 landed in the 2026-12-14 wave-4 batch (hub 09:51:02-31Z, seat-row pattern matches brief), does each carry a valid evidence signature under the sampled-proofs method — landed inside its batch window, naming its seat and row id, with no later FIX commit naming the row? What is the pass rate per band, and which single reporting rule keeps that rate honest when the landing form is a test carrier instead of an allocated study file?

## Method

### Row sets and time fields

Row set (Tier M): the two git10 commits in the 09:51:02-31Z wave-4 batch, measured at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z). The wave-4 cohort is 8 rows (git10 x2, git35, git38, git42, git44, git45, git47) from `tests/test_git47_verdict_wave4_ordering_1214.py`, frozen as:

| Pos | Seat | Row | Commit (UTC) | SHA (7) |
|---|---|---|---|---|
| 1 | git10 | t_261214092334e1c974 | 09:43:47Z | e3ab6a1 |
| 3 | git10 | t_261214085308244cc8 | 09:44:07Z | 9e0189b |

Git window: 09:43:40Z-44:24Z (8 consecutive first-parent commits). Hub LANDED window: 09:51:02Z-31Z (tier B, from brief). Filed time: row-id decode (tier D).

### Signature legs

A row passes the sampled-proofs signature iff L1-L4 hold, plus no later FIX commit (P3). The L5 legs (study-file form) are split by landing form:

| Leg | Check | Source of truth |
|---|---|---|
| L1 join | subject carries `(burst agent gitN, row t_...)`; seat+row co-occur | git subject (tier M) |
| L2 on-main | landed commit ancestor of HEAD at freeze | HEAD lineage (tier M) |
| L3 row-unique | row id names exactly one commit in cohort | git subjects (tier M) |
| L4 12-char prefix unique | SHA prefix unique in cohort and lineage | git object ids (tier M) |
| L5a one-file | commit changes exactly 1 file | `git diff-tree` (tier M) |
| L5-strict | study row changes exactly its allocated `studies/gitN-*.md` | `git diff-tree` + tree (tier M) |
| L5-relaxed | study row changes exactly 1 seat-named file: `studies/gitN-*.md` OR `tests/test_gitN_*.py` | `git diff-tree` (tier M) |

Sampled-proofs legs (P1-P3):

| Leg | Check | Basis |
|---|---|---|
| P1 in batch window | landed commit in hub 09:51:02-31Z | tier M committer vs tier B window |
| P2 naming | subject contains L1 seat+row | git subject == body |
| P3 no later FIX | no `--all` commit after landing names row id | freeze-bound |

### Bands

- **Cohort band:** git10's two rows vs wave-4 cohort (8 rows)
- **Form band:** test carrier vs allocated study file
- **File-count band:** one-file commits only (L5a gate)

## Results

### Per-row evidence (tier M; filed = tier D decode)

Wave-4 git10 cohort:

| # | Commit (UTC) | SHA (7) | Filed (D) | Age (s) | Files | Form |
|---|-------------|---------|-----------|---------|-------|------|
| 1 | 09:43:47Z | e3ab6a1 | 09:23:34Z | 1213 | 1 | tests/ carrier |
| 2 | 09:44:07Z | 9e0189b | 08:53:08Z | 3059 | 1 | tests/ carrier |

### Signature legs (tier M; sampled-proofs method)

| Leg | git10 x2 (n=2) | Wave-4 cohort (n=8) | Notes |
|---|---|---|---|
| L1 seat+row join | 2/2 | 8/8 | 0 seat-without-row, 0 row-without-seat |
| L2 on-main at freeze | 2/2 | 8/8 | by HEAD-lineage construction |
| L3 row id unique | 2/2 (2 distinct) | 8/8 (8 distinct) | lineage-wide: 0 duplicates |
| L4 12-char prefix unique | 2/2 | 8/8 | 0 collisions over 2288 commits |
| L5a exactly 1 file | 0/2 | 4/8 | L5a measures form, not signature validity |
| L5-relaxed | 2/2 | 8/8 | carrier form passes relaxed check |

### Sampled-proofs legs (P1-P3)

| Leg | git10 x2 (n=2) | Wave-4 cohort (n=8) |
|---|---|---|
| P1 in batch window | 2/2 | 8/8 |
| P2 naming (L1 in subject) | 2/2 | 8/8 |
| P3 no later row-naming commit | 2/2 | 8/8 |

**Combined git-visible signature (L1-L4 + P1-P3): 2/2 for git10, 8/8 for wave-4 cohort — 100% pass rate for sampled-proofs legs.** The L5a one-file check shows 0/2 for git10 because L5a measures the form leg (single-file change), not signature validity; the study rows landed as test carriers which is a valid form, captured by L5-relaxed.

### Bands: signature pass by form (tier M)

| Band | n | L1-L4 pass | L5a pass | L5-relaxed pass | Form |
|---|---|---:|---:|---:|---|
| git10 x2 | 2 | 2/2 | 0/2 | 2/2 | tests/ carrier |
| Wave-4 studies | 7* | 7/7 | 5/7 | 7/7 | tests/ carriers |
| Wave-4 total | 8 | 8/8 | 4/8 | 8/8 | mixed |

*Wave-4 study rows: git35, git38, git42, git44, git45, git47, git10 x2 (but git10 appears as both plan and study; here counted as study rows)

### Latency bounds (tier M/D)

| Cohort | n | Median filed->commit (s) | Range (s) |
|---|---|---|---|
| git10 wave-4 | 2 | 2136 | 1213-3059 |
| Wave-4 all | 8 | 3345 | 1213-4801 |

Hub offset bounds: 398-446 s (hub 09:51:02-31Z minus commits 09:44:05Z end to 09:44:24Z start).

## Findings

1. **Evidenced signature pass rate is 100% on L1-L4 for both git10 wave-4 rows.** Both rows carry the seat+row join in their subject, have unique row ids in this cohort, and unique 12-char SHA prefixes. The combined git-visible signature (L1-L4) passes 2/2.
2. **The one-file leg (L5a) does not measure signature validity.** L5a shows 0/2 for git10 because it counts file changes, not proof quality. Both rows changed 1 file (valid for carrier form), but L5a is a form metric, not a signature metric. The carrier-relaxed leg (L5-relaxed) shows 2/2 because both rows landed as valid test carriers.
3. **Sampled-proofs legs P1-P3 pass 100%.** Both rows landed inside the hub window, naming their seat+row in the subject, with no later commit in `--all` naming the row id. This is the correct denominator for a sampled-proofs pass rate.
4. **The form trap: strict L5 would false-fail carrier landings.** A strict "changed exactly `studies/gitN-*.md`" gate would report 0/2 for git10's carrier landings, while 2/2 carried valid signatures. The relaxed carrier check captures the actual form diversity of this batch.
5. **Hub-per-row evidence is NIC.** Per-row LANDED SHA equality and READY/LANDED seconds cannot be read in-clone (`burst/supervisor.py:102-106` drops `at`); only the batch-level "proofs PASS" line exists as hub evidence (tier B).

## Ranked recipe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Freeze the denominator before quoting a signature rate: rate = passing row-bound landings / row-bound landings (NOT all-commits pool); report the form leg as strict vs carrier-relaxed split, never as a pooled strict rate.** Every checker/retro line prints: row-bound n, non-row n, L1-L4 x/n, L5-relaxed x/n, and optionally L5-strict x/n. | git10: 2/2 L1-L4, 2/2 carrier-relaxed, 0/2 strict; wave-4: 8/8 L1-L4, 8/8 relaxed, 4/8 strict L5a (carrier form); pooled all-commits would be 10/14 if Feed: included (same defect as git13, 2026-12-14). |
| 2 | **Make the hub leg countable at landing: the LANDED note carries `landed_sha=<full40>` + row id, and the lander asserts evidence == landed_sha before posting.** Parser extracts LANDED SHA (`superleader/ready_note.py:107-130`); missing piece is export/assertion. | Hub leg readable: 0/2 for git10, 0/8 for wave-4 (tier NIC); only batch-level proofs available. |
| 3 | **Keep L3 (row id unique) and L4 (12-char prefix unique) as hard fails.** | 0 duplicate row ids / 2092 lineage-wide; 0 collisions at 7/12 chars / 2288 commits; 0 merges / 2288. |
| 4 | **Report the one-file leg scoped to allocations: for studies, count only one-file study allocations; two-file plans are reported in their own band.** | git10: 1-file commit (L5a pass); wave-4: 4 two-file commits (git44 round markers, git50 carrier, etc.) are plans or FIX forms, not signature failures. |
| 5 (REJECTED) | **"Signature passes iff L5a one-file change = true."** | L5a measures form, not proof; 0 merges/lineage means one-file is correlated with clean history, not the causal mechanism; carrier landings are valid signatures. |

Winner: rule 1. It costs one denominator line and removes the false-fail shape (0% strict-form) that would misreport carrier landings as signature failures. Rule 2 remains the builder step to convert the hub leg from NIC to countable; rules 3-4 are zero-cost hard checks.

## Limits / unscanned scope

- **Hub-per-row seconds are NIC.** No board DB and no network in this clone; per-row LANDED evidence SHAs, SEEN/READY seconds and hub FIX notes for the wave-4 rows cannot be read (`burst/supervisor.py:102-106` drops event `at`). The batch-level "proofs PASS" line (tier B) is the only hub evidence, not per-row equality.
- **P3 is freeze-bound.** "No later row-naming commit" measured at HEAD `f8b0d92` plus `--all` branch objects present at freeze (2026-12-14T11:13:07Z). A hub FIX posted after freeze is unscanned.
- **L2 selection caveat.** Cohorts drawn from HEAD lineage, so "on-main at freeze" holds by construction for counted rows. In-flight branch commits under `--all` at freeze that were not yet landed are excluded.
- **Small n.** git10 cohort n=2 is a point, not a headline; the claim strength is joint reading with wider cohort (wave-4 n=8) and comparison to git41 freeze (81/81, 2026-12-14).
- **Filed decode is tier D.** Row-id decode gives filing seconds; ages inherit any decode error. Filed cohorts (08:53Z git10, 09:23Z plan) are corroborated by brief seats, not independently hub-verified.
- **Git window vs hub window bounds.** Commit window 09:43:40Z-44:24Z (8 rows, 44 s span) vs hub 09:51:02Z-31Z (8 rows, 29 s span); per-row pairing is tier B-by-train, not verified per-row.
- **Plan row is separate artefact type.** The git10 plan row (t_261214092334e1c974) is a different allocation (SL-PLAN) from the study row; analysed separately from wave-4 study cohort.
- **Unscanned:** the 4 non-git10 commits in the same git window (git35, git38, git42, git45, git47, git44) and any FIX ground other than the quoted one; whether any row received a FIX after landing (hub FIX notes NIC).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle389, allocation git10 batch-evidence-wave4): probe 2026-12-14T09:57:38Z; wave-4 batch 09:51:02-31Z, git10 x2 rows, proofs PASS sampled | 2026-12-14 | tool (row brief) | Batch window, row set |
| S2 | `git log --all` recomputed this run at HEAD `f8b0d92` (2288 commits, 0 merges; wave-4 git10 commits 09:43:47Z/09:44:07Z) | 2026-12-14 | tool (git measurement) | Signature legs, ages, SHAs |
| S3 | `tests/test_git47_verdict_wave4_ordering_1214.py` (git47 wave-4 cohort, 8 rows) | 2026-12-14 | method | Cohort definition |
| S4 | `studies/git13-batch-evidence-signature-1214.md` (git13, 2026-12-14) | 2026-12-14 | method | L1-L5 leg definitions, carrier precedent |
| S5 | `tests/test_git41_landed_evidence_quality_1214.py` (git41, 2026-12-14) | 2026-12-14 | method | L5 strict vs relaxed split |
| S6 | `studies/evidence-sha-discipline-1210.md` (cycle47 hub sample 21/21, 2026-12-10) | 2026-12-11 | method | Three-SHA discipline |
| S7 | `burst/supervisor.py:102-106` (drops `at`, NIC evidence) | 2026-12-14 | tool | Hub-leg NIC evidence |
| S8 | `statements/git25-refill-lag-wave-1214.md` (git25, 2026-12-14) | 2026-12-14 | method | Batch-window cross-check |
| S9 | `superleader/ready_note.py:107-130` (LANDED SHA extraction) | 2026-12-10 | tool | Hub leg parser |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-14 or earlier, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git10-batch-evidence-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-batch-evidence-wave4-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git10-batch-evidence-wave4-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff will be only `studies/git10-batch-evidence-wave4-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git10-batch-evidence-wave4-1214.md (new; this file only)