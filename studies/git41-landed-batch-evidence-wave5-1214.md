# git41 landed-batch-evidence-wave5 1214: evidence-signature pass rate on the 10:15Z 4-row batch (+ wave-5 slice vs prior batches)

Study date: 2026-12-14

Slug: `git41-landed-batch-evidence-wave5-1214` · Seat: git41 · This row: `t_2612141022289f38e1` (SL-GOAL fill4 cycle392; allocation git41 landed-batch-evidence-wave5) · Scope: for the 2026-12-14 10:15Z batch (hub 10:15:54-10:16:02Z, tier B; git squashes 10:13:01-10:13:35Z, tier M) of four rows git41 `t_261214085327f928b9`, git16 `t_2612140919480f6366`, git2 `t_2612140853071cbe0f`, git46 `t_261214085330401fab`, what fraction of landings carry a valid evidence signature under the sampled-proofs method, and how does that compare with the wave-3 (09:16Z), 09:34Z and 10:28Z batches? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git41-landed-batch-evidence-wave5-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git41-landed-batch-evidence-wave5-1214.md` absent; `git log --all --oneline -- studies/git41-landed-batch-evidence-wave5-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: what is the evidence-signature pass rate on the 10:15Z 4-row batch, split by cohort / file form / seat band / filed cohort, under the sampled-proofs method (LANDED in window + seat/row naming + no later FIX), and how does that wave-5 slice compare with the wave-3 (09:16Z), 09:34Z and 10:28Z batches? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five signature legs L1-L5, the row-bound denominator and the test-carrier precedent are owned by `tests/test_git41_landed_evidence_quality_1214.py` (git41, 2026-12-14: freeze cohort 81/81 L1-L4 at HEAD `d3bd1c38` 2026-12-14T07:52:44Z, strict L5 52/53 with git50 carrier `507fd46`). The sampled-proofs shape (in-window + naming + no later FIX) follows `tests/test_wave18_proof_sample_1210.py` (2026-12-10). The two-batch measurement pattern (W3 + B34, L1-L5 table, form split, ranked recipe) is owned by `studies/git13-batch-evidence-signature-1214.md` (git13, 2026-12-14, HEAD `b2e7a553` 2026-12-14T09:32:01Z). The double-landing re-landing phenomenon is owned by `tests/test_git50_double_landing_survival_1214.py` (git50, 2026-12-14). Gap owned here: nobody has measured the signature legs on the 10:15Z 4-row batch that emptied four seats at the 10:21:58Z probe; this file re-measures them and prices the all-carrier form shift at n=4 against the prior batches.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d9208d87f25723031925267761423cac832b` (committer 2026-12-14T11:13:07Z, 2288 lineage commits, 0 merges), stdlib `datetime` over `git log HEAD` subjects/committer times and `git diff-tree` file lists, plus `git log --all --grep` for the P3 proxy. Hub batch windows are tier B (this row's brief: 10:15Z batch LANDED 10:15:54-02Z, proofs PASS). Per-row hub LANDED notes/SEEN/READY seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so the hub-note leg is NIC and only git-visible legs are counted — never interpolated. Row-id filing decode (first 12 digits YYMMDDHHMMSS) is tier D. Filed->commit and hub-offset brackets reuse `studies/git2-post-land-refill-source-wave-1214.md` (git2, 2026-12-14, same four rows).
- **PLAN:** (1) stand-down above; (2) fix the four cohorts by git-clock windows and verify contiguity on first-parent; (3) count legs L1-L5a/strict/relaxed plus sampled-proofs legs per cohort and band, with filed->commit and gap medians and hub-offset bounds; (4) reconcile against the git13 (W3/B34) and git41 freeze cohorts; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite via checker; (7) commit only this file by explicit path (harness `opencode.json` restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file (plus restored harness edit); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For each row landed in the 10:15Z batch of 2026-12-14 (hub 10:15:54-10:16:02Z, tier B), does its evidence signature prove the right commit under the sampled-proofs method — landed inside its batch window, naming its seat and row id (`(burst agent gitN, row t_...)`), with no later FIX commit naming the row? Split by cohort, by landing form (allocated study file vs test carrier vs plan/kit file), by seat band and by filed cohort, what is the pass rate, and which single reporting rule stops the next wave's rate from being misread when the landing form has shifted to 100% carriers?

Three SHAs must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): READY (branch head tested), LANDED (new main head), and the evidence target. This lineage is linear (0 merges / 2288 commits at this freeze, measured 2026-12-14), so READY != LANDED always; `evidence == LANDED` is the correct equality for a landed claim.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `f8b0d9208d87` at committer 2026-12-14T11:13:07Z. All git counts recomputed from git-clock committer times at that freeze; later landings excluded.
- **10:15Z cohort B1013 (tier M, primary):** the 4 HEAD-lineage commits 2026-12-14T10:13:01Z-10:13:35Z — git41 `t_261214085327f928b9` (`81d76429f76c`), git16 `t_2612140919480f6366` (`81c9d9e187cb`), git2 `t_2612140853071cbe0f` (`cc3b7688e0b7`), git46 `t_261214085330401fab` (`69a590d5a8df`). Hub window 10:15:54Z-10:16:02Z (8 s span, proofs PASS) is tier B from this row's brief. Git-clock span is 34 s; the hub span is 8 s — the clocks are never pooled, only bounded against each other.
- **Comparator W3 (tier M):** the 11 HEAD-lineage commits 2026-12-14T09:12:57Z-09:14:13Z (first-parent positions, contiguous at the git13 freeze) — git1 x2, git3, git4, git5, git6, git7, git8, git9, git14, git16; reproduces the git13 wave-3 study cohort (branch commit `3a2cb78`, 2026-12-14T09:33:16Z). Hub window 09:16:11Z-09:16:23Z (12 s span, proofs PASS) tier B.
- **Comparator B34 (tier M):** the 4 HEAD-lineage commits 2026-12-14T09:30:15Z-09:32:01Z — git36 `t_261214080618b5b3cc` (`6684bfa0080b`), git27 `t_2612140835084c0c65` (`e007ee50c99b`), git19 `t_261214083506202a44` (`1d90afa07050`), git13 `t_261214083501620155` (`b2e7a5532717`). Hub window 09:34:04Z-09:34:17Z (13 s span, proofs sampled PASS) tier B.
- **Comparator B1028 (tier M, peer wave-5 slice):** the 4 HEAD-lineage commits 2026-12-14T10:28:13Z-10:28:26Z — git50 `t_261214082414343cf8` (`0553e038e862`), git49 `t_26121408241218392c` (`411c21926521`), git25 `t_261214090839afe956` (`835694e79939`), git5 `t_2612140919383f1d37` (`16a877b465f0`). Hub window 10:30:38Z-10:31:06Z (28 s span, proofs sampled PASS) tier B.
- **Hub leg (tier NIC):** per-row LANDED note SHA / evidence URL equality (`superleader/ready_note.py:107-130` `parse()` returns the LANDED note SHA, but the notes never reach git; `burst/supervisor.py:102-106` drops event `at`). Readable in-clone for 0/4 B1013 rows. The batch-level "proofs PASS" lines above are the only hub evidence, tier B.

Signature legs (a row-bound landing passes the git-visible signature iff L1-L4 hold; study rows also get the L5 family):

| Leg | Check | Source of truth |
|---|---|---|
| L1 join | subject carries `(burst agent gitN, row t_...)`; seat pattern and row pattern co-occur (denominator = seat-pattern commits, so the leg is not circular) | git subject (tier M) |
| L2 on-main | landed commit is an ancestor of HEAD at freeze | HEAD lineage (tier M; selection caveat in Limits) |
| L3 row-unique | row id names exactly one landed commit in the cohort | git subjects (tier M) |
| L4 sha-unique | 12-char SHA prefix unique in cohort and lineage (7-char also checked) | git object ids (tier M) |
| L5a one-file | commit changes exactly 1 file | `git diff-tree` (tier M) |
| L5-strict | study row changes exactly its allocated `studies/gitN-*.md`, file resolves at HEAD | `git diff-tree` + tree (tier M) |
| L5-relaxed | study row changes exactly 1 seat-named file: `studies/gitN-*.md` OR the test carrier `tests/test_gitN_*.py` (the round-2/3 FIX-answer form landed by git50 `507fd46`, 2026-12-14) | `git diff-tree` (tier M) |

Sampled-proofs legs (the wave-18 shape): P1 landed inside its batch window (git window tier M + hub window tier B); P2 naming = L1 seat+row in the subject (landed squash bodies carry no pytest count: body == subject on 4/4 B1013, measured 2026-12-14, so no body leg exists); P3 no later FIX = no `--all` commit after the landing commit names the row id (hub FIX notes themselves are NIC; this is the in-clone proxy, freeze-bound).

Bands: cohort (W3 / B34 / B1013 / B1028 / pooled); file form (strict study / carrier study / non-study); seat band (git1-9 / git10-50); filed cohort (tier D: 07:52Z, 08:06Z, 08:35Z, 08:53Z). Latency fields: filed->commit minutes (tier D decode to tier M committer), inter-commit gaps, and hub-offset bounds (hub window edges minus git committer range). Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### Cohort reconciliation and the denominator (tier M, freeze HEAD `f8b0d9208d87`, 2026-12-14)

| Cohort | Git window (UTC, 2026-12-14) | All commits n | Row-bound n | L1-L4 pass (row-bound) | All-commits reading (trap band) |
|---|---|---:|---:|---|---|
| W3 wave-3 | 09:12:57-09:14:13 | 11 | 11 | 11/11 (Wilson 95% lower 74.1%) | 11/11 (no Feed in window) |
| B34 09:34 batch | 09:30:15-09:32:01 | 4 | 4 | 4/4 (Wilson lower 51.0%) | 4/4 (no Feed in window) |
| B1013 10:15 batch (primary) | 10:13:01-10:13:35 | 4 | 4 | 4/4 (Wilson lower 51.0%) | 4/4 (no Feed in window) |
| B1028 10:28 batch | 10:28:13-10:28:26 | 4 | 4 | 4/4 (Wilson lower 51.0%) | 4/4 (no Feed in window) |
| Pooled four batches | 09:12:57-10:28:26 incl. gaps | 23 | 23 | 23/23 (Wilson lower 85.8%) | 23/23 (no Feed in any window) |
| Since BASE (lineage) | 04:02:36-11:13:07 | 2288 | 2138 | L1 by seat-row pattern; L3/L4 lineage-wide below | 2138/2288 = 93.4% (89 `Feed:` + 61 other non-landing) |

The four batch windows contain no `Feed:` commit, so inside each batch the pooled and row-bound readings agree; the trap only appears when the window is widened to the whole lineage, where 150 non-landing commits (89 `Feed:` filings + 61 other) sit between and around the batches. That filing is a plans-consumption commit (5 `docs/next_rows/` deletions in the W3 case), not a landing.

### Signature legs per cohort (tier M)

| Leg | W3 (n=11) | B34 (n=4) | B1013 (n=4) | B1028 (n=4) | Pooled (n=23) | Failures named |
|---|---:|---:|---:|---:|---:|---|
| L1 seat+row join | 11/11 | 4/4 | 4/4 | 4/4 | 23/23 | seat-without-row 0; row-without-seat 0 (all four windows) |
| L2 on-main at freeze | 11/11 | 4/4 | 4/4 | 4/4 | 23/23 | by HEAD-lineage construction (Limits) |
| L3 row id unique in cohort | 11/11 (11 distinct) | 4/4 (4 distinct) | 4/4 (4 distinct) | 4/4 (4 distinct) | 23/23 (23 distinct) | lineage-wide: 2138 landing commits, 2071 distinct row ids, 46 re-landed ids (double-landing phenomenon, not a signature failure) |
| L4 12-char prefix unique | 11/11 | 4/4 | 4/4 | 4/4 | 23/23 | lineage: 0 collisions at 12 and at 7 chars over 2288 commits; 0 merges over 2288 |
| L5a exactly 1 file | 10/11 | 4/4 | 4/4 | 4/4 | 22/23 = 95.7% | W3 git7 `01e42bbc7297` 2026-12-14T09:13:35Z, 2 files (two `docs/next_rows/` briefs by allocation shape) |
| L5-strict (study rows only) | 0/2 | 1/4 | 0/4 | 1/4 | 2/14 = 14.3% | the 12 carrier rows named below |
| L5-relaxed (study rows only) | 2/2 | 4/4 | 4/4 | 4/4 | 14/14 | 0 seat/file mismatches; 0 multi-file studies |

Combined git-visible signature (L1-L4): **11/11 wave-3, 4/4 at 09:34Z, 4/4 at 10:15Z, 4/4 at 10:28Z, 23/23 pooled — 100% on every reading**, with the small-n Wilson lower bounds printed above (51.0% at n=4 is why a single 4-row batch is never headlined alone). The hub-note leg (`evidence == LANDED` SHA equality per row) is readable for 0/4 B1013 rows; the batch-level tier-B proof lines (W3 hub 09:16:11-23Z, B34 hub 09:34:04-17Z, B1013 hub 10:15:54-02Z, B1028 hub 10:30:38-06Z, all proofs PASS/sampled PASS) are the only hub measurements for these batches.

### Sampled-proofs legs (P1-P3)

| Leg | W3 (n=11) | B34 (n=4) | B1013 (n=4) | B1028 (n=4) | Notes |
|---|---:|---:|---:|---:|---|
| P1 in batch window (git tier M + hub tier B) | 11/11 | 4/4 | 4/4 | 4/4 | git spans 76 s (W3) / 106 s (B34) / 34 s (B1013) / 13 s (B1028); hub spans 12 s / 13 s / 8 s / 28 s (tier B) |
| P2 naming (L1 seat+row in subject) | 11/11 | 4/4 | 4/4 | 4/4 | body == subject on 23/23; pytest count in body 0/23 — the squash subject is the whole signature |
| P3 no later row-naming commit (`--all` proxy) | 11/11 | 4/4 | 4/4 | 4/4 | 0 post-landing commits name any cohort row (freeze-bound; see Limits) |

Pre-landing shape: B1013 rows are named in exactly 1 `--all` commit each (the landed squash); no branch-tip + squash pair is visible for them in-clone because the squashes are the only commit naming each row. The FIX rounds those branch tips would represent all precede landing and do not touch the at-landing signature.

### Per-row evidence (tier M; filed = tier D decode)

B1013 (positions in HEAD lineage, commits 10:13:01-10:13:35Z):

| Pos | Git commit (UTC) | Seat | Row | Filed (D) | Age at commit (min) | Files | Form |
|---:|---|---|---|---|---:|---:|---|
| 1 | 10:13:01Z `81d76429f76c` | git41 | t_261214085327f928b9 | 08:53:27Z | 79.6 | 1 | test carrier `.py` |
| 2 | 10:13:05Z `81c9d9e187cb` | git16 | t_2612140919480f6366 | 09:19:48Z | 53.3 | 1 | test carrier `.py` |
| 3 | 10:13:17Z `cc3b7688e0b7` | git2 | t_2612140853071cbe0f | 08:53:07Z | 80.2 | 1 | test carrier `.py` |
| 4 | 10:13:35Z `69a590d5a8df` | git46 | t_261214085330401fab | 08:53:30Z | 80.1 | 1 | test carrier `.py` |

### Latency bands (medians; never pooled across clocks)

| Band | n | L1-L4 pass | Median filed->commit (min) | Range (min) | Median inter-commit gap (s) |
|---|---:|---|---:|---|---:|
| W3 07:52Z-filed | 9 | 9/9 | 80.6 | 80.2-81.6 | — |
| W3 08:35Z-filed | 2 | 2/2 | 39.1 (point pair) | 39.0-39.1 | — |
| W3 all | 11 | 11/11 | 80.5 | 39.0-81.6 | 6 (range 3-24, span 76 s) |
| B34 08:35Z-filed | 3 | 3/3 | 56.8 | 56.7-57.0 | — |
| B34 git36 (08:06Z) | 1 | 1/1 | 84.0 (point) | — | — |
| B34 all | 4 | 4/4 | 56.9 | 56.7-84.0 | 5 (gaps 96, 5, 5; span 106 s) |
| B1013 all | 4 | 4/4 | 79.8 | 53.3-80.2 | 4/12/18 (span 34 s) |
| B1013 08:53Z-filed | 3 | 3/3 | 80.0 | 79.6-80.2 | — |
| B1013 git16 (09:19Z) | 1 | 1/1 | 53.3 (point) | — | — |
| B1028 all | 4 | 4/4 | 56.6 | 56.5-56.9 | 4/5/4 (span 13 s) |
| Pooled batches (W3+B34+B1013+B1028) | 23 | 23/23 | 79.6 | 39.0-84.0 | 6 (excl. inter-batch gaps) |
| Seats git1-9 | 12 (9 W3 + 3 B1013/B1028) | 12/12 | 80.6 | — | — |
| Seats git10-50 | 11 | 11/11 | 56.8 | 39.0-84.0 | — |

Hub-offset bounds (window edges, tier B minus tier M committer range): B1013 git->hub offset lies in 139-181 s (midpoint 160 s); B34 lies in 123-242 s (midpoint 182.5 s); W3 lies in 118-206 s (midpoint 162 s); B1028 lies in 152-173 s (midpoint 162.5 s). The ranges overlap almost completely, so one squash->hub flip lag of roughly 2-4 min describes all four batches; per-row hub seconds are NIC, so no per-row offset is quoted. Signature quality does not vary with filed cohort, seat band, or age in any batch — every band is 100% on L1-L4, and the only sub-100% readings in the table are the form legs (L5a 22/23, L5-strict 2/14), which measure landing form, not signature validity.

### Form shift across batches (the wave-5 slice)

| Cohort | n | Carriers (tests/*.py) | Strict study (.md) | Other form (skills/docs/next_rows) | Carrier share |
|---|---:|---:|---:|---:|---:|
| W3 | 11 | 2 (git14, git16) | 0 | 9 | 18.2% |
| B34 | 4 | 3 (git27, git19, git13) | 1 (git36) | 0 | 75.0% |
| B1013 (primary) | 4 | 4 (git41, git16, git2, git46) | 0 | 0 | 100.0% |
| B1028 | 4 | 3 (git50, git49, git5) | 1 (git25) | 0 | 75.0% |
| Pooled | 23 | 12 | 2 | 9 | 52.2% |

The B1013 batch is the first of the four in which every landing is a test carrier (4/4, 100%), continuing the form shift first visible in W3 (2/11 carriers) and B34 (3/4). The signature itself (L1-L4) is unchanged at 100% throughout; only the landing form moved.

## Findings

1. **The signature is intact on all 4 B1013 landings and on all 23 pooled batch landings (L1-L4 23/23; 4/4 at 10:15Z).** Zero seat-without-row or row-without-seat exceptions, zero 7/12-char SHA-prefix collisions over 2288 commits, zero merges. The join `(burst agent gitN, row t_...)` is present on 23/23 with no exceptions.
2. **The live trap has moved from the denominator to the file form, and B1013 is its extreme case.** At the git41 freeze the strict study leg read 52/53 (98.1%); in these four batches it reads 2/14 (14.3%), and in B1013 specifically 0/4 (0%), because 12 of 14 study rows landed as one-file test carriers (the round-2/3 FIX-answer form). Relaxed carrier leg: 14/14. A checker applying the strict `.md` leg as a pass/fail gate would false-fail 4 valid B1013 landings in this sample and 0 in the freeze sample — the form changed, the signature did not. B1013 is the first all-carrier batch, so any future "strict pass rate" quoted without form split will be most wrong on exactly this cohort.
3. **The one-file leg needs allocation scoping, not tightening.** L5a reads 22/23 pooled; the single 2-file commit (W3 git7 `01e42bbc7297`, 2026-12-14T09:13:35Z) allocates two `docs/next_rows/` briefs. Scoped to one-file allocations it is 22/22, exactly as the git41 freeze's 6 two-file plans were scoped out.
4. **No later row-naming commit follows any of the 4 B1013 landings in `--all` (P3 proxy), and each is named in exactly one commit.** The FIX rounds visible in branch tips all precede landing. Hub FIX notes remain NIC, so P3 is a lower bound on cleanliness, bounded by the freeze (see Limits).
5. **Latency separates by filed cohort, signature does not.** Filed->commit medians: 80.6 min (07:52Z cohort) vs 56.9 min (08:35Z in B34) vs 79.8 min (B1013, 08:53Z-filed) vs 56.6 min (B1028) — while L1-L4 pass 100% in every band. Age and seat band carry no signature risk in this sample; form does (Finding 2). B1013's 08:53Z-filed sub-cohort (3 rows, 79.6-80.2 min) behaves like the W3 07:52Z cohort, not like the B34 08:35Z cohort, even though it landed two hours later.
6. **Re-landings are a separate phenomenon from signature validity.** At this freeze there are 46 row ids that name more than one landing commit (2138 landing commits / 2071 distinct ids) — the double-landing population the git50 study measures. None of the 4 B1013 rows is among them (each named in exactly one commit). L3 therefore holds within-batch (23/23) while failing lineage-wide (46 re-landed); the two readings must not be pooled, and L3 must be scoped to the batch, not the lineage.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report the signature rate on the row-bound denominator, and split the study-file leg into strict vs carrier-relaxed — never one pooled strict rate.** Every retro/checker line prints: row-bound n, non-row (`Feed:`) n, L1-L4 rate over row-bound, and for study rows both `strict .md x/n` and `carrier-relaxed x/n`. | Pooled four batches: L1-L4 23/23 row-bound vs 23/23 (no Feed in any batch window); lineage 2138/2288 = 93.4% if all commits are pooled. Study rows: strict 2/14 = 14.3% vs relaxed 14/14 — a 12-row false-fail gap created purely by which leg is quoted; on B1013 specifically strict 0/4 vs relaxed 4/4. |
| 2 | **Make the hub leg countable at landing: the LANDED note carries `landed_sha=<full40>` + row id, and the lander asserts evidence == landed_sha before posting.** The parser already extracts the LANDED SHA (`superleader/ready_note.py:107-130`); the missing piece is the export/assert, unchanged since the 2026-12-10 predecessor. | Hub leg readable in-clone: 0/4 B1013 rows (0/23 across the four batches; 0/81 at the git41 freeze 2026-12-14T07:52:44Z). Only tier-B batch proof lines exist for W3 (09:16:11-23Z), B34 (09:34:04-17Z), B1013 (10:15:54-02Z), B1028 (10:30:38-06Z). |
| 3 | **Keep L3/L4 as hard fails within a batch, but scope L3 to the batch, not the lineage, and route re-landings to the double-landing rule.** A duplicate row id or a 12-char prefix collision inside one batch is a signature failure, not a warning; a row id that names two commits across different batches is a re-landing, not a signature failure. | 0 dup row ids / 23 batch landings; 46 re-landed ids / 2138 lineage landing commits; 0 collisions at 7 or 12 chars / 2288 commits; 0 merges / 2288. The legs are cheap and currently perfect within batches — keep them gate-shaped so a first in-batch violation is caught, not averaged away. |
| 4 | **Scope the one-file leg to allocations of one file; two-file plans are reported in their own band.** | L5a pooled 22/23; the one 2-file landing (W3 git7 `01e42bbc7297`, 2026-12-14T09:13:35Z) allocates two plan briefs. Unscoped, the rule false-fails it; scoped, 22/22 one-file allocations pass. |
| 5 (REJECTED) | **"Signature passes iff the landing is the allocated `studies/gitN-*.md` file" (strict-only gate), and "READY SHA == LANDED SHA."** | Strict-only: 0/4 on B1013, 2/14 across the four batches vs 52/53 at the 2026-12-14T07:52:44Z freeze — the gate would have passed the freeze wave and failed 4/4 good B1013 landings hours later. READY==LANDED: 0 merges / 2288 commits, so equality never holds for a correct squash landing. |

Winner: rule 1. It costs one reporting line and removes both false-fail shapes measured here (93.4% pooled-denominator artefact at lineage scale; 14.3% strict-form artefact, 0% on B1013) while leaving the true legs — all at 23/23 — untouched. Rule 2 remains the open builder step that converts the hub leg from NIC to countable; rules 3-4 are zero-cost hard checks on legs already near-perfect. Rule 3's scoping clause (batch vs lineage) is the one new clause this cohort adds over the git13 recipe, priced at 46 re-landed ids.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the lander/retro output prints `row-bound n`, `non-row n`, `L1-L4 x/n (row-bound)`, `study strict x/n`, `study carrier-relaxed x/n`, and a recomputation from git at that HEAD reproduces every count exactly (as the B1013 commits 10:13:01-10:13:35Z and the W3/B34/B1028 windows reproduce here at 2026-12-14T11:13:07Z).

## Limits / unscanned scope

- **Hub leg unscanned per row.** No board DB and no network in this clone; per-row LANDED evidence SHAs, SEEN/READY seconds and hub FIX notes for the 4 B1013 rows cannot be read here (`burst/supervisor.py:102-106` drops event `at` at export). The 100% headline covers git-visible legs L1-L5 only; hub evidence is the four tier-B batch proof lines. The last per-row hub measurement on record remains the 2026-12-10 cycle47 sample, 21/21 (tier B).
- **P3 is freeze-bound.** "No later row-naming commit" is measured at HEAD 2026-12-14T11:13:07Z plus `--all` branch objects then present (latest seen 2026-12-14T11:13:07Z). B1013 rows had ~59-60 min of in-clone observation after landing. A hub FIX posted after freeze is unscanned here.
- **L2 selection caveat.** Cohorts are drawn from HEAD lineage, so "on-main at freeze" holds by construction for counted rows. In-flight branch commits under `--all` at freeze are excluded as not-yet-landed; their signature status is a later study's cohort, not this one's failure.
- **Small n.** Each batch n=4 carries a Wilson 95% lower bound of 51.0% at 4/4; pooled n=23 carries 85.8%. No single-batch rate here is headline-grade alone — the strength of the claim is the joint reading with the git41 freeze (81/81 at 2026-12-14T07:52:44Z) and zero-defect lineage legs over 2288 commits.
- **Filed decode is tier D.** Row-id decode gives filing seconds to the row-id generation instant; ages inherit any decode error. The 08:53Z/09:19Z split in B1013 is corroborated by the git2 refill study (2026-12-14), but per-row decode is not independently hub-verified in-clone.
- **Re-landing population not characterized here.** The 46 re-landed ids (2138 landing commits / 2071 distinct) are counted but not classified; their signature status (which commit is the true LANDED) is the git50 study's scope, not this one's. L3 is therefore scoped to the batch.
- **Single day, four batches.** Pass/form bands describe 2026-12-14; the portable items are the reporting rule (denominator + form split) and the hard-fail legs, not the medians.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill4 cycle392, allocation git41 landed-batch-evidence-wave5): 10:15Z batch rows git41 `t_261214085327f928b9`, git16 `t_2612140919480f6366`, git2 `t_2612140853071cbe0f`, git46 `t_261214085330401fab` LANDED 10:15:54-02Z, proofs PASS; probe 2026-12-14T10:21:58Z | 2026-12-14 | tool (row brief) | B1013 hub window, row set, probe |
| S2 | `git log HEAD` + `git diff-tree` recomputed this run at HEAD `f8b0d9208d87` (2288 commits, 0 merges, 0 sha7/sha12 collisions; B1013 4 commits 10:13:01-10:13:35Z; W3 11 commits 09:12:57-09:14:13Z; B34 4 commits 09:30:15-09:32:01Z; B1028 4 commits 10:28:13-10:28:26Z; lineage 2138/2288; legs L1-L5 and P1-P3 as tabulated) | 2026-12-14 | tool (git measurement) | All tier-M counts, legs, medians |
| S3 | `git log --all --grep` for the four B1013 row ids (2026-12-14): each named in exactly one commit | 2026-12-14 | tool (git measurement) | P3 proxy (4/4) |
| S4 | git13 batch-evidence-signature study, `studies/git13-batch-evidence-signature-1214.md` (2026-12-14, HEAD `b2e7a553` 2026-12-14T09:32:01Z): W3 cohort definition, sampled-proofs shape, L1-L5 table, ranked recipe, hub windows for W3/B34 | 2026-12-14 | tool (git object) | Cohort reproduction, method precedent, form split |
| S5 | `tests/test_git41_landed_evidence_quality_1214.py` (git41 landed-evidence-quality, 2026-12-14; freeze cohort 81/81 L1-L4 at HEAD `d3bd1c38` 2026-12-14T07:52:44Z, strict L5 52/53, carrier precedent git50 `507fd46` 2026-12-14T07:44:23Z) | 2026-12-14 | method | Legs L1-L5, comparator, carrier form |
| S6 | `studies/git2-post-land-refill-source-wave-1214.md` (git2, 2026-12-14): B1013 filed stamps, filed->commit medians 4789.5 s (n=4), hub window 10:15:54-02Z, commit->hub bracket 139-181 s, 4/4 carrier forms | 2026-12-14 | tool (git measurement) | B1013 latency, hub-offset bracket, filed cohort |
| S7 | `studies/git13-batch-evidence-signature-1214.md` sources S3/S4 (git1 wave-3 study branch commit `3a2cb78` 2026-12-14T09:33:16Z; git41 freeze cohort 81/81) | 2026-12-14 | method | W3/B34 cohort reproduction |
| S8 | `tests/test_git50_double_landing_survival_1214.py` (git50, 2026-12-14) and `studies/git50-fix-to-landed-wave5-1214.md` (git50, 2026-12-14): double-landing phenomenon, 10:28Z batch forms, carrier precedent | 2026-12-14 | method | Re-landing population, B1028 form split, carrier precedent |
| S9 | `studies/evidence-sha-discipline-1210.md` (three-SHA discipline; cycle47 hub sample 21/21 evidence==LANDED 2026-12-10, tier B; lineage 0 merges) | 2026-12-11 | method | Three-SHA rule, hub-leg predecessor |
| S10 | `superleader/ready_note.py` (`parse` READY/LANDED sha :107-130) and `burst/supervisor.py` (`notes_of` drops event `at` :102-106), read 2026-12-14 | 2026-12-14 | tool | Hub-leg NIC evidence, rule 2 |
| S11 | `studies/git49-verdict-wave5-ordering-1214.md` (git49, 2026-12-14): 10:28Z batch definition (hub 10:30:38-06Z, git 10:28:13-26Z), wave-5 naming | 2026-12-14 | tool | B1028 cohort, wave-5 naming context |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-11 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git41-landed-batch-evidence-wave5-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-landed-batch-evidence-wave5-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-landed-batch-evidence-wave5-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git41-landed-batch-evidence-wave5-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git41-landed-batch-evidence-wave5-1214.md (new, this file only)
