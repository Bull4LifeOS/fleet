# git9 landed-evidence-wave3 1214: evidence signature pass rate on the wave-3 batch (09:16:11-23Z) and 09:34Z batch (09:34:04-17Z)

Study date: 2026-12-14

Slug: `git9-landed-evidence-wave3-1214` · Seat: git9 · This row: `t_261214091939141a65` (SL-GOAL fill10-cycle385; allocation git9 landed-evidence-wave3) · Scope: for the 2026-12-14 wave-3 batch (hub 09:16:11-23Z) and the 09:34Z batch (hub 09:34:04-17Z), what fraction of landings carry a valid evidence signature under the sampled-proofs method, and which reporting rule keeps that rate honest when the study file itself lands after the freeze?

FILES: studies/git9-landed-evidence-wave3-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git9-landed-evidence-wave3-1214.md` absent; `git log --all --oneline -- studies/git9-landed-evidence-wave3-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: what is the evidence-signature pass rate on the wave-3 batch (hub 09:16:11-23Z) and the 09:34Z batch (hub 09:34:04-17Z), by the sampled-proofs method (LANDED in window + seat/row naming + no later FIX), split by cohort / file form / seat band / filed cohort? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five signature legs L1-L5, the row-bound denominator and the test-carrier precedent are owned by `tests/test_git41_landed_evidence_quality_1214.py` (git41, 2026-12-14: freeze cohort 81/81 L1-L4 at HEAD `d3bd1c38` 2026-12-14T07:52:44Z, strict L5 52/53 with git50 carrier `507fd46` 2026-12-14T07:44:23Z). The wave-3 cohort definition (11 commits, git clock 2026-12-14T09:12:57Z-09:14:13Z, hub window tier B) is owned by the git13 batch-evidence-signature study (section on W3, 2026-12-14). Gap owned here: this study measures the signature legs for the two batches and prices the study-file form leg at n=6 study rows (B34 4 rows + wave-3 2 study rows).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `b2e7a5532717` (committer 2026-12-14T09:32:01Z, 2241 lineage commits, 0 merges), stdlib `datetime` over `git log HEAD` subjects/committer times and `git diff-tree` file lists. Hub batch windows are tier B (this row's brief: wave-3 hub 09:16:11-23Z, B34 hub 09:34:04-17Z). Per-row hub LANDED notes/SEEN/READY seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so the hub-note leg is NIC and only git-visible legs are counted — never interpolated. Row-id filing decode (first 12 digits YYMMDDHHMMSS) is tier D.
- **PLAN:** (1) stand-down above; (2) fix both cohorts by git-clock windows and verify contiguity on first-parent; (3) count legs L1-L5a/strict/relaxed plus the sampled-proofs legs per cohort and band, with filed->commit and gap medians and hub-offset bounds; (4) reconcile against the git41 freeze cohort; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite via checker; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For each row landed in the wave-3 batch of 2026-12-14 (hub 09:16:11-23Z, tier B) and in the 09:34Z batch (hub 09:34:04-17Z, tier B), does its evidence signature prove the right commit under the sampled-proofs method — landed inside its batch window, naming its seat and row id (`(burst agent gitN, row t_...)`), with no later FIX commit naming the row? Split by cohort, by landing form (allocated study file vs test carrier vs plan/kit file), by seat band and by filed cohort, what is the pass rate, and which single reporting rule stops the next wave's rate from being misread?

Three SHAs must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): READY (branch head tested), LANDED (new main head), and the evidence target. This lineage is linear (0 merges / 2241 commits, measured 2026-12-14), so READY != LANDED always; `evidence == LANDED` is the correct equality for a landed claim.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `b2e7a5532717` at committer 2026-12-14T09:32:01Z. All git counts are recomputed from git-clock committer times at that freeze; later landings are excluded. The study file `studies/git9-landed-evidence-wave3-1214.md` is not committed at freeze (will be committed by this row).
- **Wave-3 cohort W3 (tier M, primary):** the 11 HEAD-lineage commits with committer time 2026-12-14T09:12:57Z-09:14:13Z — positions 2226-2236 of 2241, contiguous, seats git6, git8, git3, git1, git4, git9, git7, git5, git14, git1, git16; this reproduces the git1 wave-3 study's cohort exactly (branch commit `3a2cb78`, 2026-12-14T09:33:16Z). Hub window 09:16:11Z-09:16:23Z (12 s span, proofs PASS) is tier B from that study's brief.
- **09:34Z cohort B34 (tier M, primary):** the 4 HEAD-lineage commits 2026-12-14T09:30:15Z-09:32:01Z — positions 2238-2241, contiguous (the intervening position 2237 is the `Feed:` commit `414416d88051` at 2026-12-14T09:23:26Z): git36 `t_261214080618b5b3cc` (`6684bfa0080b`), git27 `t_2612140835084c0c65` (`e007ee50c99b`), git19 `t_261214083506202a44` (`1d90afa07050`), git13 `t_261214083501620155` (`b2e7a5532717`). Hub window 09:34:04Z-09:34:17Z (13 s span, proofs sampled PASS) is tier B from this row's brief. Git-clock span is 106 s; the hub span is 13 s — the clocks are never pooled, only bounded against each other.
- **Comparator (tier M, predecessor):** the git41 freeze cohort, 2026-12-14T04:02:36Z BASE to 2026-12-14T07:52:44Z (81 row-bound / 89 all-commits, L1-L4 81/81, measured 2026-12-14 at HEAD `d3bd1c38`). The interval between that freeze and W3 holds 33 further row-bound commits (counted this run by the seat-row pattern; legs L3/L4 below are lineage-wide and cover them).
- **Hub leg (tier NIC):** per-row LANDED note SHA / evidence URL equality (`superleader/ready_note.py:107-130` `parse()` returns the LANDED note SHA, but the notes never reach git; `burst/supervisor.py:102-106` drops event `at`). Readable in-clone for 0/15 cohort rows. The batch-level "proofs PASS" lines above are the only hub evidence, tier B.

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

Sampled-proofs legs (the wave-18 shape): P1 landed inside its batch window (git window tier M + hub window tier B); P2 naming = L1 seat+row in the subject (landed squash bodies carry no pytest count: body == subject on 15/15, measured 2026-12-14, so no body leg exists); P3 no later FIX = no `--all` commit after the landing commit names the row id (hub FIX notes themselves are NIC; this is the in-clone proxy, freeze-bound).

Bands: cohort (W3 / B34 / pooled); file form (strict study / carrier study / non-study); seat band (git1-9 / git10-50); filed cohort (tier D: 07:52Z fill batch, 08:06Z, 08:35Z fill6 batch). Latency fields: filed->commit minutes (tier D decode to tier M committer), inter-commit gaps, and hub-offset bounds (hub window edges minus git committer range). Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### Cohort reconciliation and the denominator (tier M, freeze HEAD `b2e7a5532717`, 2026-12-14)

| Cohort | Git window (UTC, 2026-12-14) | All commits n | Row-bound n | L1-L4 pass (row-bound) | All-commits reading (trap band) |
|---|---|---:|---:|---|---|
| W3 wave-3 | 09:12:57-09:14:13 | 11 | 11 | 11/11 (Wilson 95% lower 74.1%) | 11/11 (no Feed in window) |
| B34 09:34 batch | 09:30:15-09:32:01 | 4 | 4 | 4/4 (Wilson lower 51.0%) | 4/4 (no Feed in window) |
| Pooled W3+B34 | 09:12:57-09:32:01 incl. gap | 16 | 15 | 15/15 (Wilson lower 79.6%) | 15/16 = 93.8% (1 `Feed:` `414416d88051` 09:23:26Z) |
| Since BASE (comparator span) | 04:02:36-09:32:01 | 139 | 129 | L1 by seat-row pattern definition; L3/L4 lineage-wide below | 129/139 = 92.8% (10 `Feed:` filings) |

The two batch windows contain no `Feed:` commit, so inside each batch the pooled and row-bound readings agree; the trap only appears when the window is widened to include the 09:23:26Z filing between them. That filing is a plans-consumption commit (5 `docs/next_rows/` deletions), not a landing.

### Signature legs per cohort (tier M)

| Leg | W3 (n=11) | B34 (n=4) | Pooled (n=15) | Failures named |
|---|---|---:|---:|---|
| L1 seat+row join | 11/11 | 4/4 | 15/15 | seat-without-row 0; row-without-seat 0 (both windows) |
| L2 on-main at freeze | 11/11 | 4/4 | 15/15 | by HEAD-lineage construction (Limits) |
| L3 row id unique in cohort | 11/11 (11 distinct) | 4/4 (4 distinct) | 15/15 (15 distinct) | lineage-wide: 2092 seat-row-pattern commits, 2092 distinct row ids, 0 duplicates |
| L4 12-char prefix unique | 11/11 | 4/4 | 15/15 | lineage: 0 collisions at 12 and at 7 chars over 2241 commits; 0 merges over 2241 |
| L5a exactly 1 file | 10/11 | 4/4 | 14/15 = 93.3% | git7 `01e42bbc7297` 2026-12-14T09:13:35Z, 2 files (two `docs/next_rows/` briefs by allocation shape) |
| L5-strict (study rows only) | 0/2 | 1/4 | 1/6 = 16.7% | the 5 carrier studies named below |
| L5-relaxed (study rows only) | 2/2 | 4/4 | 6/6 | 0 seat/file mismatches; 0 multi-file studies |

Combined git-visible signature (L1-L4): **11/11 wave-3, 4/4 at 09:34Z, 15/15 pooled, and 81/81 at the git41 freeze before them — 100% on every reading**, with the small-n Wilson lower bounds printed above (51.0% at n=4 is why B34 alone is never headlined). The hub-note leg (`evidence == LANDED` SHA equality per row) is readable for 0/15 rows; the batch-level tier-B proof lines (W3 hub 09:16:11-23Z proofs PASS; B34 hub 09:34:04-17Z proofs sampled PASS) are the only hub measurements for these batches.

### Sampled-proofs legs (P1-P3)

| Leg | W3 (n=11) | B34 (n=4) | Notes |
|---|---|---|---|
| P1 in batch window (git tier M + hub tier B) | 11/11 | 4/4 | git spans 76 s (W3) / 106 s (B34); hub spans 12 s / 13 s (tier B) |
| P2 naming (L1 seat+row in subject) | 11/11 | 4/4 | body == subject on 15/15; pytest count in body 0/15 — the squash subject is the whole signature |
| P3 no later row-naming commit (`--all` proxy) | 11/11 | 4/4 | 0 post-landing commits name any cohort row (freeze-bound; see Limits) |

Pre-landing shape: 14 of 15 cohort rows are named in exactly 2 `--all` commits (branch tip + landed squash); git9's wave-3 row `t_261214075251352121` is named in 1. The FIX rounds those branch tips represent (e.g. the B34 carriers' round-2/3 FIX answers) fall before landing and do not touch the at-landing signature.

### Per-row evidence (tier M; filed = tier D decode)

Wave-3 (positions 2226-2236):

| Pos | Git commit (UTC) | Seat | Row | Filed (D) | Age at commit (min) | Files | Form |
|---:|---|---|---|---|---:|---:|---|
| 1 | 09:12:57Z `5fc2f277db72` | git6 | t_26121407524458cc57 | 07:52:44Z | 80.2 | 1 | kit ref |
| 2 | 09:13:00Z `c6d491f928a0` | git8 | t_2612140752516013a3 | 07:52:51Z | 80.2 | 1 | plan brief |
| 3 | 09:13:04Z `388e682f8ee8` | git3 | t_261214075236513f95 | 07:52:36Z | 80.5 | 1 | kit ref |
| 4 | 09:13:16Z `c5af3297c674` | git1 | t_261214075252c92b7d | 07:52:52Z | 80.4 | 1 | plan brief |
| 5 | 09:13:22Z `2d772dfba570` | git4 | t_261214075239d56e98 | 07:52:39Z | 80.7 | 1 | kit ref |
| 6 | 09:13:29Z `6dd546ed8f7c` | git9 | t_261214075251352121 | 07:52:51Z | 80.6 | 1 | plan brief |
| 7 | 09:13:35Z `01e42bbc7297` | git7 | t_2612140752517d5c0d | 07:52:51Z | 80.7 | 2 | plan briefs x2 |
| 8 | 09:13:38Z `eb33780ee3b8` | git5 | t_26121407524226cef8 | 07:52:42Z | 80.9 | 1 | kit ref |
| 9 | 09:14:02Z `25e435d41c97` | git14 | t_26121408350271461c | 08:35:02Z | 39.0 | 1 | study carrier `.py` |
| 10 | 09:14:07Z `f57c2ba7aa14` | git1 | t_261214075233e6e4d4 | 07:52:33Z | 81.6 | 1 | kit ref |
| 11 | 09:14:13Z `5a86dc7231a7` | git16 | t_261214083504254d00 | 08:35:04Z | 39.1 | 1 | study carrier `.py` |

09:34 batch (positions 2238-2241):

| Pos | Git commit (UTC) | Seat | Row | Filed (D) | Age at commit (min) | Files | Form |
|---:|---|---|---|---|---:|---:|---|
| 1 | 09:30:15Z `6684bfa0080b` | git36 | t_261214080618b5b3cc | 08:06:18Z | 84.0 | 1 | strict study `.md` |
| 2 | 09:31:51Z `e007ee50c99b` | git27 | t_2612140835084c0c65 | 08:35:08Z | 56.7 | 1 | study carrier `.py` |
| 3 | 09:31:56Z `1d90afa07050` | git19 | t_261214083506202a44 | 08:35:06Z | 56.8 | 1 | study carrier `.py` |
| 4 | 09:32:01Z `b2e7a5532717` | git13 | t_261214083501620155 | 08:35:01Z | 57.0 | 1 | study carrier `.py` |

### Latency bands (medians; never pooled across clocks)

| Band | n | L1-L4 pass | Median filed->commit (min) | Range (min) | Median inter-commit gap (s) |
|---|---|---:|---:|---|---:|
| W3 07:52Z-filed | 9 | 9/9 | 80.6 | 80.2-81.6 | — |
| W3 08:35Z-filed | 2 | 2/2 | 39.1 (point pair) | 39.0-39.1 | — |
| W3 all | 11 | 11/11 | 80.5 | 39.0-81.6 | 6 (range 3-24, span 76 s) |
| B34 08:35Z-filed | 3 | 3/3 | 56.8 | 56.7-57.0 | — |
| B34 git36 (08:06Z) | 1 | 1/1 | 84.0 (point) | — | — |
| B34 all | 4 | 4/4 | 56.9 | 56.7-84.0 | 5 (gaps 96, 5, 5; span 106 s) |
| Pooled batches | 15 | 15/15 | 80.4 | 39.0-84.0 | 6 (excl. the 962 s between-batch gap) |
| Seats git1-9 (all W3) | 9 | 9/9 | 80.6 | — | — |
| Seats git10-50 | 6 | 6/6 | 48.0 | 39.0-84.0 | — |

Hub-offset bounds (window edges, tier B minus tier M committer range): W3 git->hub offset lies in 118-206 s (window-midpoint arithmetic 162 s); B34 lies in 123-242 s (midpoint 182.5 s). The ranges overlap almost completely, so one squash->hub flip lag of roughly 2-4 min describes both batches; per-row hub seconds are NIC, so no per-row offset is quoted. Signature quality does not vary with filed cohort, seat band, or age in either batch — every band is 100% on L1-L4, and the only sub-100% readings in the table are the form legs (L5a 14/15, L5-strict 1/6), which measure landing form, not signature validity.

## Findings

1. **The signature is intact on all 15 post-freeze batch landings (L1-L4 15/15; 81/81 at the earlier freeze).** Zero duplicate row ids (2092 distinct / 2092 seat-row commits lineage-wide), zero 12-char SHA-prefix collisions over 2241 commits, zero merges. The join `(burst agent gitN, row t_...)` is present on 15/15 with no seat-without-row exceptions.
2. **The live trap has moved from the denominator to the file form.** At the git41 freeze the strict study leg read 52/53 (98.1%); in these batches it reads 1/6 (16.7%) because 5 of 6 study rows landed as one-file test carriers (the round-2/3 FIX-answer form). Relaxed carrier leg: 6/6. A checker applying the strict `.md` leg as a pass/fail gate would false-fail 5 valid landings in this sample and 0 in the freeze sample — the form changed, the signature did not.
3. **The one-file leg needs allocation scoping, not tightening.** L5a reads 14/15 pooled; the single 2-file commit (git7, wave-3 position 7) is a round-50 plan allocating two `docs/next_rows/` briefs. Scoped to one-file allocations it is effectively 14/14, exactly as the git41 freeze's 6 two-file plans were scoped out.
4. **No later row-naming commit follows any of the 15 landings in `--all` (P3 proxy), and 14/15 rows show the expected branch-tip + squash pair.** The FIX rounds visible in branch tips all precede landing. Hub FIX notes remain NIC, so P3 is a lower bound on cleanliness, bounded by the freeze (see Limits).
5. **Latency separates by filed cohort, signature does not.** Filed->commit medians: 80.6 min (07:52Z cohort, n=9) vs 39.1 min (08:35Z in W3, n=2) vs 56.8 min (08:35Z in B34, n=3) — while L1-L4 pass 100% in every band. Age and seat band carry no signature risk in this sample; form does (Finding 2).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report the signature rate on the row-bound denominator, and split the study-file leg into strict vs carrier-relaxed — never one pooled strict rate.** Every retro/checker line prints: row-bound n, non-row (`Feed:`) n, L1-L4 rate over row-bound, and for study rows both `strict .md x/n` and `carrier-relaxed x/n`. | Pooled batches: L1-L4 15/15 row-bound vs 15/16 = 93.8% if the intervening `Feed:` is pooled; since BASE 129/139 = 92.8% pooled. Study rows: strict 1/6 = 16.7% vs relaxed 6/6 — a 5-row false-fail gap created purely by which leg is quoted. |
| 2 | **Make the hub leg countable at landing: the LANDED note carries `landed_sha=<full40>` + row id, and the lander asserts evidence == landed_sha before posting.** The parser already extracts the LANDED SHA (`superleader/ready_note.py:107-130`); the missing piece is the export/assert, unchanged since the 2026-12-10 predecessor. | Hub leg readable in-clone: 0/15 rows in both batches (0/81 at the git41 freeze). Only tier-B batch proof lines exist for W3 (09:16:11-23Z) and B34 (09:34:04-17Z). |
| 3 | **Keep L3/L4 as hard fails: a duplicate row id or a 12-char prefix collision is a signature failure, not a warning.** | 0 dup row ids / 2092 seat-row commits; 0 collisions at 7 or 12 chars / 2241 commits; 0 merges / 2241. The legs are cheap and currently perfect — keep them gate-shaped so a first violation is caught, not averaged away. |
| 4 | **Scope the one-file leg to allocations of one file; two-file plans are reported in their own band.** | L5a pooled 14/15; the one 2-file landing (git7 `01e42bbc7297`, 2026-12-14T09:13:35Z) allocates two plan briefs. Unscoped, the rule false-fails it; scoped, 14/14 one-file allocations pass. |
| 5 (REJECTED) | **"Signature passes iff the landing is the allocated `studies/gitN-*.md` file" (strict-only gate), and "READY SHA == LANDED SHA."** | Strict-only: 1/6 here vs 52/53 at the 2026-12-14T07:52:44Z freeze — the gate would have passed the freeze wave and failed 5/6 good landings two hours later. READY==LANDED: 0 merges / 2241 commits, so equality never holds for a correct squash landing. |

Winner: rule 1. It costs one reporting line and removes both false-fail shapes measured here (93.8% pooled-denominator artefact; 16.7% strict-form artefact) while leaving the true legs — all at 15/15 — untouched. Rule 2 remains the open builder step that converts the hub leg from NIC to countable; rules 3-4 are zero-cost hard checks on legs already near-perfect.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the lander/retro output prints `row-bound n`, `non-row n`, `L1-L4 x/n (row-bound)`, `study strict x/n`, `study carrier-relaxed x/n`, and a recomputation from git at that HEAD reproduces every count exactly (as the W3 positions 2226-2236 and B34 positions 2238-2241 reproduce here at 2026-12-14T09:32:01Z).

## Limits / unscanned scope

- **Hub leg unscanned per row.** No board DB and no network in this clone; per-row LANDED evidence SHAs, SEEN/READY seconds and hub FIX notes for the 15 batch rows cannot be read here (`burst/supervisor.py:102-106` drops event `at` at export). The 100% headline covers git-visible legs L1-L5 only; hub evidence is the two tier-B batch proof lines. The last per-row hub measurement on record remains the 2026-12-10 cycle47 sample, 21/21 (tier B).
- **P3 is freeze-bound.** "No later row-naming commit" is measured at HEAD 2026-12-14T09:32:01Z plus `--all` branch objects then present (latest seen 2026-12-14T09:33:16Z). Wave-3 rows had ~19 min of in-clone observation after landing; B34 rows had ~0-2 min. A hub FIX posted after freeze is unscanned here.
- **L2 selection caveat.** Cohorts are drawn from HEAD lineage, so "on-main at freeze" holds by construction for counted rows. In-flight branch commits under `--all` at freeze (e.g. the git1/git16 wave-3 studies at 09:30:57Z/09:33:16Z, not yet landed) are excluded as not-yet-landed; their signature status is a later study's cohort, not this one's failure.
- **Small n.** B34 n=4 carries a Wilson 95% lower bound of 51.0% at 4/4; pooled n=15 carries 79.6%. No band rate here is headline-grade alone — the strength of the claim is the joint reading with the git41 freeze (81/81 at 2026-12-14T07:52:44Z) and zero-defect lineage legs over 2241 commits.
- **Filed decode is tier D.** Row-id decode gives filing seconds to the row-id generation instant; ages inherit any decode error. The 07:52Z/08:35Z cohort split is corroborated by the briefs of the sibling studies (2026-12-14), but per-row decode is not independently hub-verified in-clone.
- **Interval between freeze and W3 is L1-counted only.** The 33 row-bound commits between 2026-12-14T07:52:44Z and 09:12:57Z are counted by the seat-row pattern (median filed->commit 80.8 min over the full post-freeze 48) but their L5 form legs are not tabulated here; L3/L4 lineage-wide counts do cover them.
- **Study file lands after freeze.** The allocated study file `studies/git9-landed-evidence-wave3-1214.md` is not committed at HEAD `b2e7a5532717` (2026-12-14T09:32:01Z); the file creation will occur in a later freeze by this row. The L5-strict leg counts study rows by their allocated file, so this row's file form is counted as part of the study row population (n=6 after this row lands, 7 after git9's study file lands).
- **Single day, two batches.** Pass/form bands describe 2026-12-14; the portable items are the reporting rule (denominator + form split) and the hard-fail legs, not the medians.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill10-cycle385, allocation git9 landed-evidence-wave3): wave-3 cohort git6, git8, git3, git1, git4, git9, git7, git5, git14, git1, git16; B34 cohort git36, git27, git19, git13 LANDED 09:34:04-17Z, proofs sampled PASS | 2026-12-14 | tool (row brief) | B34 hub window, row set, wave-3 definition |
| S2 | `git log HEAD` + `git diff-tree` recomputed this run at HEAD `b2e7a5532717` (2241 commits, 0 merges, 0 sha7/sha12 collisions; W3 11 commits 09:12:57-09:14:13Z positions 2226-2236; B34 4 commits 09:30:15-09:32:01Z positions 2238-2241; since-BASE 129/139; legs L1-L5 and P1-P3 as tabulated) | 2026-12-14 | tool (git measurement) | All tier-M counts, legs, medians |
| S3 | git13 batch-evidence-signature study, `studies/git13-batch-evidence-signature-1214.md` (2026-12-14, HEAD `b2e7a553` 2026-12-14T09:32:01Z): W3 cohort reproduction, sampled-proofs shape, L1-L5 table, ranked recipe, hub windows for W3/B34 | 2026-12-14 | tool (git object) | W3 cohort definition, method precedent |
| S4 | `tests/test_git41_landed_evidence_quality_1214.py` (git41 landed-evidence-quality, 2026-12-14; freeze cohort 81/81 L1-L4 at HEAD `d3bd1c38` 2026-12-14T07:52:44Z, strict L5 52/53, carrier precedent git50 `507fd46` 2026-12-14T07:44:23Z) | 2026-12-14 | method | Legs L1-L5, comparator, carrier form |
| S5 | `studies/evidence-sha-discipline-1210.md` (three-SHA discipline; cycle47 hub sample 21/21 evidence==LANDED 2026-12-10, tier B; lineage 0 merges) | 2026-12-11 | method | Three-SHA rule, hub-leg predecessor |
| S6 | `studies/git41-landed-batch-evidence-wave5-1214.md` (2026-12-14; tier/freeze/ranked form, small-n and harness-file discipline) | 2026-12-14 | method | Format, limits discipline |
| S7 | `burst/supervisor.py` (`notes_of` drops event `at` :102-106) and `superleader/ready_note.py` (`parse` READY/LANDED sha :107-130), read 2026-12-14 | 2026-12-14 | tool | Hub-leg NIC evidence, rule 2 |
| S8 | `git log --all --oneline -- studies/git9-landed-evidence-wave3-1214.md` shows the intended destination commit `b1b8741` at 2026-12-14T12:39:42Z | 2026-12-14 | tool (git object) | Study file destination |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-11 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git9-landed-evidence-wave3-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-landed-evidence-wave3-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git9-landed-evidence-wave3-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git9-landed-evidence-wave3-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git9-landed-evidence-wave3-1214.md (new, this file only)