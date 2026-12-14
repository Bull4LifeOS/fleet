# SL-GOAL study: git36 fix-to-landed-wave30 1214 — FIX->READY->LANDED paths on the wave-30 cohort (7 landings, hub 19:01:43Z; a zero-recovery wave that still prices its ceilings)

Slug: `git36-fix-to-landed-wave30-1214` · Seat: git36 · This row: `t_261214190655ede260`
(SL-GOAL fill7 cycle436; filed 2026-12-14T19:06:55Z by row-id decode, tier D) ·
Cohort: the 7 rows the brief lists as landed git in the wave-30 window on 2026-12-14
(hub 2026-12-14T19:01:43Z-19:02:03Z, seats git15,16,17,23,26,33,36, proofs PASS).

Study date: 2026-12-14.

FILES: studies/git36-fix-to-landed-wave30-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
clone: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist
here (same absence recorded by `studies/git15-seat-claim-age-distribution-wave30-1214.md:9`
and `studies/git17-verdict-cluster-timing-wave30-1214.md`, both 2026-12-14). Per in-tree
precedent the note ships inside the deliverable, ahead of the body; no door pass is claimed.

- **ASKS:** One new file `studies/git36-fix-to-landed-wave30-1214.md` answering the fill7
  cycle436 git36 allocation: FIX->READY->LANDED paths wave-30. For the 7 rows that landed
  git in the wave-30 window (hub 2026-12-14T19:01:43Z-19:02:03Z, seats git15,16,17,23,26,33,36,
  proofs PASS): what path did each row take (first-try READY->LANDED, or the four-state
  recovery READY-r1 -> FIX -> re-READY-r2 -> LANDED), which legs can wave-30 records still
  price, and what should a lead apply when reading the next wave's paths? Done-when:
  question; method (row sets + time fields + bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The four-state path decomposition and the leg model are
  owned by `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): the shape is
  READY-r1 -> FIX -> re-READY-r2 -> LANDED with the two middle legs NIC in-clone and cited
  at 911 s (FIX->re-READY) + 732 s (re-READY->LANDED), n=4 each. The recovery-classification
  protocol (round-1 marker quoted in the landed carrier, READY-PATCH test pin, one commit
  per row id, 0 branch tips) is owned by `studies/git30-fix-landed-recovery-wave7-1214.md`
  (2026-12-14, 4/15 recoveries) and its `files_of` first-token ground rule; the wave-6 path
  census (8/13) by `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14); this seat's own
  wave-12 cut by `studies/git36-fix-landed-recovery-wave12-1214.md` (2026-12-14, 0/7); the
  wave-20 zero-recovery wave by `studies/git30-fix-landed-recovery-wave20-1214.md` (2026-12-14,
  0/5); the wave-27 one-recovery wave by `studies/git32-fix-landed-recovery-wave27-1214.md`
  (2026-12-14, 1/8). Gap owned here: no file has measured the wave-30 paths — the first wave
  whose landed carriers are identifiable in this clone behind a hub window that holds no
  commit, which makes the hub-vs-git clock question decidable and prices wave-30's ceilings.
  Same-cycle siblings cited gap-only: git15 (claim age), git17 (cluster timing), git16/git33
  (same slug family, other cohort definition — see Limits).
- **DATA:** Measured 2026-12-14 in this worktree. Tier M (git this run): the 7 carrier
  commits at 2026-12-14T18:58:45Z-18:59:07Z (git committer `%cI`, offset -05:00 converted to
  UTC — the unconverted reading is 5 h wrong, `studies/git4-claim-to-landed-wave-1214.md:39-40`,
  verified again this run), one per cohort seat, single-parent squash form, 7/7 row ids named
  by exactly one commit in `git log --all`, 0 unreachable commit objects (`git fsck`),
  0 refs tipping at any of the 7 commits (`git for-each-ref`), 0 occurrences of the quoted
  round-1 marker `[burst_lander round 1]` inside any carrier, 0 test files naming any of the
  7 row ids. Tier D: row-id filing decodes (first 12 digits, YYMMDDHHMMSS UTC). Tier B: this
  row's brief — hub LANDED window 19:01:43Z-19:02:03Z, proofs PASS, probe mix claimed21 /
  todo25 / blocked14, doubles git1,2,9,10,13,14,19,21,24,27,40,41,42, zero-open
  git15,16,17,23,26,33,36, scoped landed >=1799 (7 new since 18:56:37Z). Tier NIC: hub
  READY/FIX/re-READY/LANDED seconds — `burst/supervisor.py:102-106` `notes_of` keeps only
  `by` and `note` and drops the event `at` (verbatim re-read this run), and no board export
  exists in this clone.
- **PLAN:** (1) stand-down, confirm the slug is free; (2) fix the cohort from the brief's
  7 seats and match it to the 7 carrier commits by the 7-seat exact match plus the hub-clock
  displacement; (3) run the recovery-marker protocol per row (round-1 quote, READY-PATCH
  test, commit count, branch tips); (4) decode filing stamps and compute filed->commit
  ceilings with the -05:00 conversion; (5) measure the pass (span, gaps, order vs ceiling);
  (6) census path shapes against waves 6/7/12/20/27 (cited, never pooled); (7) score the
  ranked recipe; (8) checker sub-agent runs the brief CHECK, the freshness check and the full
  suite; (9) commit only this file.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope; (2) >=5 dated citations (S1-S13 below); (3) brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 with the count pasted; (4)
  `tools/study_freshness_check.py` exits 0, no STALE line; (5) full suite green with the
  pass count on the RESULT line; (6) `git status --porcelain` shows only this file (the
  pre-existing harness `opencode.json` edit is restored to HEAD and never staged);
  (7) no engine/bot code, no keys, no account ids, no blocked row edited; (8) every number
  traces to S1-S13 or to a recomputation from them, stated with its tier.

Stand-down: `studies/git36-fix-to-landed-wave30-1214.md` absent before this write (2026-12-14);
a repo-wide exact-slug search returns no prior `git36-fix-to-landed-wave30` file. This seat's
prior facet files (`git36-fix-landed-recovery-wave12-1214.md`, wave-12; `git36-wave34/39`
landing audits, 2026-12-12) are cited, not duplicated.

## Question

For the 7 rows that landed git in the wave-30 window on 2026-12-14 (hub LANDED
2026-12-14T19:01:43Z-19:02:03Z, seats git15,16,17,23,26,33,36, proofs PASS — the brief's own
reading): what FIX->READY->LANDED path did each row take — how many were first-try
(READY -> LANDED with no FIX leg), how many were recoveries (READY-r1 -> FIX -> re-READY-r2 ->
LANDED), which legs of a recovery can wave-30 records still price, and which single rule
should a lead apply when reading the next wave's paths?

**One-line answer:** wave-30 is a zero-recovery wave — 0/7 landings carry any evidenced FIX
marker (0 round-1 quotes, 0 READY-PATCH carriers, 7/7 one-commit identities, 0 branch tips) —
so 7/7 rows took the first-try path READY -> LANDED and wave-30 prices no recovery leg at
all; what wave-30 does price is the ceiling: filed->commit 19.27-337.90 min (median 37.62)
inside a 22 s pass, with the carriers sitting 176-178 s ahead of the hub window. DECIDED:
read a wave's paths by the evidenced markers only, price the ceiling filed(D)->commit(M), and
quote the two middle legs only as the cited wave-7 scale (911 s + 732 s, n=4) — never as this
wave's number, and never inferred from a row's age (ranked rule 1 below).

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository
> and their own agents, and a lead agent plans, hands out, checks and lands work without a
> person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read
> 2026-12-14 (quoted in `studies/git16-blocked-seat-recovery-wave30-1214.md:26`).

This study serves that goal through the leader's path-reading rule: a leader who cannot tell
a first-try path from a recovery misprices both the wait and the rework, and a leader who
invents a FIX leg the records do not show prices work that never happened.

## Method — row sets, time fields, bands

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B =
brief/hub relayed, NIC = not in clone):

- **Set W30 — the wave-30 landed cohort (tier M + B, n=7 rows / 7 seats, 2026-12-14).** The 7
  commits on main's first-parent line at 2026-12-14T18:58:45Z-18:59:07Z, one per seat, on
  exactly the brief's 7 seats (git15,16,17,23,26,33,36); the brief's hub LANDED window
  19:01:43Z-19:02:03Z follows the commit span by 176-178 s (order-preserved reading; unordered
  bound 156-198 s) — inside the wave-7 measured hub displacement of 175-188 s
  (`studies/git17-verdict-cluster-timing-wave30-1214.md` citing its wave-7 predecessor,
  2026-12-14) and the 115-212 s four-cohort union
  (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14). Every carrier is a
  single-parent squash; each of the 7 row ids is named by exactly one commit in `git log --all`
  with 0 unreachable commit objects and 0 refs tipping at any carrier commit.
- **Set R30 — evidenced FIX recoveries (n=0, measured empty).** A recovery is counted only on
  dated in-clone evidence, the protocol owned by `studies/git30-fix-landed-recovery-wave7-1214.md`
  (2026-12-14): (a) the landed carrier quotes `[burst_lander round 1]`; or (b) a READY-PATCH
  test carrier pins the round-1 study text (`xfail(strict=True)` on
  `test_landed_study_file_matches_embedded_text` with the round-1 file inside `STUDY_TEXT`).
  Wave-30: 0/7 carriers quote the marker, 0 test files in `tests/` name any of the 7 row ids,
  0 branch tips — the set is empty by measurement, not by assumption.
- **Set N30 — first-try landings (tier M, n=7).** All 7 rows: one commit, no marker, no
  carrier test — READY -> LANDED with no FIX leg evidenced in-clone.
- **Leg model (bands of one path, cited).** The recovery path decomposes into four states and
  three legs (`studies/git46-fix-to-landed-wave7-1214.md`, 2026-12-14):
  `READY-r1` -> (L1 filed->r1-READY, NIC) -> `FIX` -> (L2 FIX->re-READY, NIC) ->
  `re-READY-r2` -> (L3 re-READY->LANDED, NIC) -> `LANDED`, with `filed->LANDED` = L1+L2+L3 +
  sweep-queue wait as the measurable ceiling. Every leg is tagged M / D / NIC; no leg is
  interpolated.
- **Bands.** Path shape (first-try vs two-leg recovery vs >=3 legs vs HELP); delivery form
  (study `.md` vs docs brief vs test carrier); terminus (study materialized vs READY-PATCH);
  ceiling bands (fresh <= 60 min, carried > 60 min, after the wave-6/8/16 fast-slow split);
  filing cohort (row-id decode minute); payload size (carrier insertions). Every rate states
  its denominator; bands with n < 5 are counts, never headline rates.

Censoring: the 7 cohort rows all landed inside the studied window, so no censoring applies;
the recovery middle legs stay censored at filed (bounds only, NIC), never counted as zero
evidence — the marker protocol reads absence of evidence, never absence of the event.

## Results (n + medians/rates)

### Table 1 — the wave-30 cohort, row by row (tier M/D; commit times UTC-converted from `%cI`, offset -05:00)

| # | Seat | Row id | Filed (D, UTC) | Carrier (M, UTC) | Ceiling filed->commit | Form | Payload (insertions) | FIX evidence |
|---|---|---|---|---|---:|---|---:|---|
| 1 | git36 | `t_261214132051ac293f` | 13:20:51 | `e8bb1de` 18:58:45 | 337.90 min (20274 s) | study `.md` | 157 | none |
| 2 | git23 | `t_261214154035e7d6d7` | 15:40:35 | `f67f825` 18:58:48 | 198.22 min (11893 s) | study `.md` | 152 | none |
| 3 | git26 | `t_261214182116d6bc7a` | 18:21:16 | `13f732f` 18:58:53 | 37.62 min (2257 s) | study `.md` | 508 | none |
| 4 | git16 | `t_26121418394418ae1f` | 18:39:44 | `697b6d1` 18:59:00 | 19.27 min (1156 s) | docs/next_rows brief | 40 | none |
| 5 | git17 | `t_261214183944adcb6a` | 18:39:44 | `faa56be` 18:59:03 | 19.32 min (1159 s) | docs/next_rows briefs x2 | 46 | none |
| 6 | git15 | `t_261214183944ba4737` | 18:39:44 | `372b425` 18:59:05 | 19.35 min (1161 s) | docs/next_rows brief | 34 | none |
| 7 | git33 | `t_2612141422387da78a` | 14:22:38 | `864ae1d` 18:59:07 | 276.48 min (16589 s) | study `.md` | 155 | none |

Form census (n=7): 4/7 study `.md` (git23,26,33,36), 3/7 docs/next_rows plan briefs
(git15,16,17; git17's carrier carries 2 files), 0/7 test carriers, 0/7 READY-PATCH terminus.
Payload insertions: 34-508, median 152 (sorted 34, 40, 46, 152, 155, 157, 508).

### Table 2 — path census and marker protocol (n=7; measured this run)

| Measure | Value | Reading |
|---|---|---|
| Rows named by exactly one commit in `git log --all` | 7/7 | one-commit identity; no round-1 commit survived under the row id |
| Unreachable commit objects (`git fsck`) | 0 | nothing hidden |
| Refs tipping at a carrier commit (`git for-each-ref`) | 0/7 | no READY-PATCH carrier branch |
| Carriers quoting `[burst_lander round 1]` | 0/7 | no quoted round-1 FIX ground |
| Test files naming a cohort row id | 0/7 | no READY-PATCH pin (`tests/` grep, 7 ids) |
| **Evidenced FIX recoveries** | **0/7 = 0%** | Set R30 empty by measurement |
| First-try paths (READY -> LANDED) | 7/7 = 100% | Set N30 |
| Third legs / HELP exits | 0/7 | none |

### Table 3 — timing: ceilings, pass, and the hub-clock displacement (tier M/D/B)

| Measure | Value |
|---|---|
| Ceilings filed->commit (min) | 19.27, 19.32, 19.35, 37.62, 198.22, 276.48, 337.90 |
| Median / p25 / p75 / mean (min) | 37.62 / 19.32 / 276.48 / 129.74 |
| Spread (max-min) | 318.63 min (17.5x min->max) |
| Ceiling bands | fresh <= 60 min n=4 (19.27-37.62); carried > 60 min n=3 (198.22-337.90) |
| Pass span (commit window) | 22 s (18:58:45Z-18:59:07Z) |
| Inter-commit gaps (s) | 3, 5, 7, 3, 2, 2 — median 3, max 7 |
| Hub LANDED window (tier B) | 19:01:43Z-19:02:03Z (20 s span) |
| Hub displacement (order-preserved) | 178 s (first), 176 s (last); unordered bound 156-198 s |
| Pass order vs ceiling (min) | 337.9, 198.2, 37.6, 19.3, 19.3, 19.4, 276.5 — age-blind (the 2nd-oldest lands last) |

The displacement sits inside the wave-7 measured 175-188 s hub lag
(`studies/git17-verdict-cluster-timing-wave30-1214.md`, citing its wave-7 predecessor,
2026-12-14) and the 115-212 s four-cohort union
(`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14); git26's wave-20
cut measured a 157-165 s squash->hub offset (quoted in
`studies/git30-fix-landed-recovery-wave20-1214.md:141-144`, 2026-12-14). So wave-30's
carriers are recoverable from git even though the hub window itself holds no commit — the
gap that two same-cycle siblings (`studies/git15-...wave30-1214.md`,
`studies/git17-...wave30-1214.md`) read as "per-row commit times NIC" by searching the hub
window only.

### Table 4 — recovery census by wave (cited per wave's own file; never pooled)

| Wave (file, 2026-12-14 unless dated) | n landed | Evidenced recoveries | Rate | Shape |
|---|---:|---:|---:|---|
| wave-6 (`studies/git50-fix-to-landed-wave6-1214.md`) | 13 | 8 | 8/13 = 61.5% | round-1 n=5, round-2 n=2, round>=3 n=1 (git24, 3 FIX + HELP) |
| wave-7 (`studies/git30-fix-landed-recovery-wave7-1214.md`) | 15 | 4 | 4/15 = 26.7% | 4/4 two-leg, 0/4 third leg, 4/4 form change at re-READY, 4/4 READY-PATCH terminus |
| wave-12 (`studies/git36-fix-landed-recovery-wave12-1214.md`) | 7 | 0 | 0/7 = 0% | FIX history NIC in-clone |
| wave-20 (`studies/git30-fix-landed-recovery-wave20-1214.md`) | 5 | 0 | 0/5 = 0% | 5/5 one-commit, 0 markers |
| wave-27 (`studies/git32-fix-landed-recovery-wave27-1214.md`) | 8 | 1 | 1/8 = 12.5% | git32: 2 FIX rounds, landed round 3 |
| **wave-30 (this file)** | **7** | **0** | **0/7 = 0%** | 7/7 first-try, 0 markers |

Recent four waves (12/20/27/30): 1/27 = 3.7% — a pooled count across four separately-filed
cohorts, quoted as a count and never as a fleet rate (each wave's protocol and set differ).

### Table 5 — the cited scale for the NIC middle legs (dated predecessors; not wave-30 values)

| Leg / measure | Value | n | Source |
|---|---|---:|---|
| FIX->re-READY (L2) | 911 s median (308-1303) | 4 | `tests/test_git47_post_fix_ready_quality_1214.md`... see `tests/test_git47_post_fix_ready_quality_1214.py:22-24,241` (2026-12-14) |
| re-READY->LANDED (L3) | 732 s median (553-900) | 4 | `tests/test_git47_post_fix_ready_quality_1214.py:22-24,245` (2026-12-14) |
| FIX->LANDED end-to-end | 1603 s median (1134-2010) | 4 | `tests/test_git47_post_fix_ready_quality_1214.py:245` (2026-12-14) |
| L2+L3 by leg sum | 1643 s | 4 | `studies/git46-fix-to-landed-wave7-1214.md:75,208` (2026-12-14) |
| FIX->next-READY, all grounds (P13) | 1274 s median (308-10262) | 13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py:229-235` (2026-12-14) |
| Wave-7 recovery ceiling | 9518-12872 s (median 10616.5 s = 176.9 min) | 4 | `studies/git46-fix-to-landed-wave7-1214.md:70-78` (2026-12-14) |

## Findings

F1. **Wave-30 is a zero-recovery wave: 0/7 landings carry any evidenced FIX marker, so 7/7
rows took the first-try path.** The protocol is the dated one (round-1 quote, READY-PATCH
pin, one-commit identity, branch tips): 7/7 row ids have exactly one commit, 0 unreachable
objects, 0 refs tip at any carrier, 0 carriers quote `[burst_lander round 1]`, 0 test files
name any cohort row id. Wave-30 therefore prices no recovery leg at all — the four-state path
existed in the machinery (wave-7's 4/15, 4/4 two-leg) and was unused here.

F2. **What wave-30 does price is the ceiling: 19.27-337.90 min (median 37.62) inside a 22 s
pass.** A 318.63-min spread (17.5x) landed in one pass with gaps 3,5,7,3,2,2 s (median 3) —
the same absorption property as wave-16's 232.35-min spread in a 12 s pass
(`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14) and wave-7's 47 s
pass. The pass is a release, not a rework lane.

F3. **Ceiling age does not predict a FIX.** 3/7 wave-30 rows sit in-or-above wave-7's
recovery ceiling band (158.6-214.5 min): git36 at 337.90 min (above), git23 at 198.22 min
(inside), git33 at 276.48 min (above) — with 0/7 recovery markers. An aged row is not a
rework row; the wave-7 recovery band prices recovery wait, not recovery likelihood.

F4. **The hub-vs-git clock is resolvable, and two siblings left it unresolved.** The carriers
sit 176-178 s ahead of the hub window (bound 156-198 s), inside wave-7's 175-188 s
displacement; `studies/git15-seat-claim-age-distribution-wave30-1214.md` and
`studies/git17-verdict-cluster-timing-wave30-1214.md` (both 2026-12-14, same cycle) searched
the hub window, found no commit, and reported per-row times NIC. The 7-seat exact match plus
the displacement bracket makes the per-row filed/commit times measurable — this file's
Table 1 is that resolution, and it is the only reason wave-30's ceilings are quotable at all.

F5. **Wave-30's pass order is age-blind, as in the cited waves.** Ceilings in pass order:
337.9, 198.2, 37.6, 19.3, 19.3, 19.4, 276.5 — the 2nd-oldest row (git33) lands last. No
monotone age relation on n=7; consistent with the wave-7 ordering law (Spearman rho +0.101,
n=15, `studies/git29-fix-to-landed-wave20-1214.md:154` citing
`studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14) and wave-16's R,A,R,A alternation
(`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14).

F6. **The recovery census is episodic across waves, and the recent waves are quiet.** 8/13
(61.5%) -> 4/15 (26.7%) -> 0/7 -> 0/5 -> 1/8 -> 0/7 (this file). No pooled rate is claimed;
the count over the last four waves is 1/27 = 3.7%. A leader pricing "next wave recovery odds"
from any single wave's rate is reading noise at these n.

F7. **Wave-30 carried 3 plan rows and 4 study rows through the same machinery, 0 FIX each.**
The 3 SL-PLAN carriers (git15,16,17) delivered docs/next_rows briefs (34-46 insertions;
git17's carried 2 files) and the 4 study carriers delivered `studies/` `.md` files
(152-508 insertions). Delivery form did not change the path shape: 7/7 first-try. (Payload
fate, measured at HEAD: the 4 plan brief files no longer exist — removed by the Feed commits
`04433be` and `274efa9`, 2026-12-14; that consumption is the Feed's own step, outside this
facet.)

## Ranked recipe (scored; winner first = do first; ties break on G)

Criteria (stated before scoring, same scheme as `studies/git29-fix-to-landed-wave20-1214.md`,
2026-12-14): **G** = moves the goal (passing + gain, C6); **M** = measurable next wave;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Scores 1-5, total /25.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Read a wave's paths by the evidenced markers only — a recovery exists iff a dated carrier quotes a round-1 FIX line or a READY-PATCH test pins the round-1 text; every other row is first-try. Price the ceiling filed(D)->commit(M), and quote the two middle legs only as the cited scale (911 s + 732 s, n=4), never as this wave's number.** Deciding numbers: wave-30 0/7 markers vs wave-7's 4/15 recoveries and 4/4 two-leg paths; 7/7 one-commit identities, 0 branch tips, 0 READY-PATCH tests; 3/7 rows in-or-above wave-7's 158.6-214.5-min recovery band with 0/7 markers (F3) — age cannot stand in for the marker. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Resolve the hub-vs-git clock before declaring per-row times NIC: match the brief's seat list to carrier commits and add the displacement bracket (wave-30: 176-178 s, bound 156-198 s) instead of searching the hub window alone.** Deciding numbers: wave-30's 7 carriers sit at 18:58:45-18:59:07Z while the hub window holds no commit; the displacement is inside wave-7's 175-188 s and git26's 157-165 s; two same-cycle siblings read the window gap as NIC and lost the per-row ceilings this file prices. | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Quote pass structure separately from path shape (span, gaps, order-vs-ceiling), so a release pass is never read as a rework lane.** Deciding numbers: 22 s span, gaps 3,5,7,3,2,2 (median 3), absorbing a 318.63-min ceiling spread; order age-blind on n=7 (2nd-oldest last), consistent with rho +0.101 (n=15) and wave-16's alternation. | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Keep the recovery census per wave, never pooled; carry the previous wave's rate for nothing.** Deciding numbers: 8/13 -> 4/15 -> 0/7 -> 0/5 -> 1/8 -> 0/7 across six separately-filed waves; recent four waves 1/27 = 3.7% as a count only; each wave's set and protocol differ. | 3 | 4 | 4 | 5 | 4 | **20** |
| 5 (REJECTED) | **Infer a FIX (or a recovery) from ceiling age, payload size, or row age.** Against: 3/7 wave-30 rows in-or-above wave-7's recovery ceiling band with 0/7 markers (F3); the largest payload (508 insertions, git26, 508/152 = 3.3x the median) is a first-try study; the smallest (34, git15) also first-try. Refuted on this cohort's own numbers, not on taste. | 1 | 2 | 3 | 4 | 1 | **11** |

Arithmetic (G,M,D,C,N weights equal): rule 1 = 5+5+5+4+4 = 23; rule 2 = 4+5+5+4+4 = 22;
rule 3 = 3+4+5+5+4 = 21; rule 4 = 3+4+4+5+4 = 20; rule 5 = 1+2+3+4+1 = 11.

**Winner: rule 1.** It is the only rule that keeps wave-30's evidence exact: the path census
(0/7 recoveries, 7/7 first-try) is read from committed markers, the ceiling is priced from
two dated clocks (filed D, commit M), and the middle legs are quoted from dated predecessors
(n=4) instead of invented. Rules 2-4 sequence and instrument it; rule 5 is the error this
facet exists to stop — the same error class as counting a seat route as a resolution
(`studies/git16-blocked-seat-recovery-wave30-1214.md` rule 3, rejected, 2026-12-14).

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). The next wave's path
read should record, per landing: row id, filed (D), carrier commit (M), marker flags
(round-1 quote y/n, READY-PATCH carrier y/n, commit count, branch tips), hub window minus
commit span (the displacement), and the ceiling — the same table as Table 1, filled from the
marker protocol rather than from age.

## Measurable check (falsifier for the next wave)

Run the same marker protocol on the next landing wave and record per row: exactly one commit
y/n, `[burst_lander round 1]` quote y/n, READY-PATCH test naming the row id y/n, branch tips
n, filed->commit ceiling, hub window minus commit span. Rule 1 predicts: (a) a row is counted
a recovery only when a marker is dated — no marker, no recovery; (b) the hub window minus the
commit span stays inside 156-198 s (wave-30's bound, itself inside wave-7's 175-188 s);
(c) no row is re-routed on ceiling age alone.

Three falsifiers: (a) a wave shows 0 markers yet a hub-side FIX note names one of its rows —
the protocol under-counts, and the fix is the hub-side note (authoritative, NIC in-clone is
the boundary, not a claim of no-FIX); (b) the hub displacement leaves the 156-198 s bracket —
the clock model is wrong and Table 3's carriers must be re-matched; (c) a READY-PATCH test or
round-1 quote appears for a row already counted first-try in this file — re-run the protocol
on wave-30 (the first two cannot happen retroactively for committed carriers; the third
would be a new commit naming a wave-30 row id, which the 7/7 one-commit identity check makes
visible immediately).

## Limits / unscanned scope

- **The two middle legs are NIC for every row, wave-30 included.** Hub READY/FIX/re-READY
  seconds are not in this clone: `burst/supervisor.py:102-106` `notes_of` keeps only `by` and
  `note` and drops the event `at` (verbatim re-read this run), and no board export exists.
  The 911 s / 732 s / 1603 s / 1643 s / 1274 s figures are dated predecessors' (n=4, n=13)
  and are scale, never wave-30 values.
- **0/7 markers is not 0 FIX events.** A FIX whose round-1 artifact was never committed
  (no quoted marker, no carrier test) is invisible in-clone; only hub-side notes would see
  it. The honest reading is "no evidenced recovery", never "no FIX occurred".
- **The hub LANDED window is tier B and the displacement assumes order preservation.** With
  order preserved the lag is 176-178 s; unordered, the bound is 156-198 s. If the hub did not
  preserve commit order, per-row lag mapping is a bracket, and every note-anchored value
  would be a bracket too.
- **The wave-30 label collides across cycles.** In fill7 cycle436 this row's brief, and the
  same-cycle siblings git15 (`studies/git15-seat-claim-age-distribution-wave30-1214.md`) and
  git17 (`studies/git17-verdict-cluster-timing-wave30-1214.md`), "wave-30" is the
  2026-12-14T19:01:43Z wave; the same-cycle siblings git16
  (`studies/git16-blocked-seat-recovery-wave30-1214.md`) and git33
  (`studies/git33-fix-landed-recovery-wave30-1214.md`) use "wave-30" for the 2026-12-12T03:41Z
  batch (their predecessors' label). Each cited number keeps its own file's cohort; the two
  definitions are never mixed in one table.
- **3/7 cohort rows are SL-PLAN plan rows, not study rows.** Their paths price the same
  READY->LANDED machinery; plan-row rework (rounds on a docs brief) is a different facet and
  unscanned. The 4 plan payload brief files no longer exist at HEAD (removed by Feed commits
  `04433be`, `274efa9`, 2026-12-14).
- **Filed times are row-id decodes (tier D).** Ceilings are D->M and are upper bounds on
  claim->LANDED: the claim leg sits inside the bound and is unscanned. Filed->READY (L1) is
  NIC for 7/7.
- **Small n, selected set.** n=7 on one wave, one date (2026-12-14). The zero-recovery
  reading is a count; the cross-wave table quotes six separately-filed cohorts and pools no
  rate. Seats outside the 7, non-git seats, and engine/bot rows are unscanned.
- **Study only.** This row changes no other file, edits no blocked row, and owns no
  engine/bot behaviour; no keys, tokens or account ids appear here.

## Dated sources (all accessed/read on the study date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read this run): tool/model/API sources
within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill7 cycle436 brief (row `t_261214190655ede260`) | 2026-12-14 | data (0d) | Cohort seats, hub window 19:01:43-19:02:03Z, proofs PASS, probe mix, doubles, zero-open, scoped landed >=1799 |
| S2 | `git log`/`git show`/`git for-each-ref`/`git fsck` measured this run: 7 carriers `e8bb1de` `f67f825` `13f732f` `697b6d1` `faa56be` `372b425` `864ae1d` at 18:58:45-18:59:07Z (`%cI` -05:00 converted), 7/7 one-commit identities, 0 unreachable, 0 refs at carriers, 0 round-1 markers, payloads 34-508 | 2026-12-14 | tool (git measurement) | Tables 1-2, pass and ceiling arithmetic |
| S3 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): four-state leg model, 4/4 two-leg paths, leg scale 911 s + 732 s (leg sum 1643 s; end-to-end 1603 s), ceilings 9518-12872 s (median 10616.5 s), ranks, READY-PATCH terminus | 2026-12-14 | tool (0d) | Leg model, Table 5, cited shape census |
| S4 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 recoveries (git6,8,15,17), `files_of` first-token ground rule, marker protocol | 2026-12-14 | tool (0d) | Recovery-marker protocol, Table 4 wave-7 |
| S5 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): 8/13 evidenced (round-1 n=5, round-2 n=2, round>=3 n=1), no dated inter-round intervals in-clone | 2026-12-14 | tool (0d) | Table 4 wave-6, NIC stance for inter-round legs |
| S6 | `studies/git36-fix-landed-recovery-wave12-1214.md` (2026-12-14, this seat): wave-12 0/7, ground-location rule (in-diff same-form vs brief-parse change-form) | 2026-12-14 | tool (0d) | Table 4 wave-12; same-seat facet boundary |
| S7 | `studies/git30-fix-landed-recovery-wave20-1214.md` (2026-12-14): wave-20 0/5, marker protocol re-run, squash->hub 157-165 s (git26), ages 2227-11674 s | 2026-12-14 | tool (0d) | Table 4 wave-20, displacement corroboration |
| S8 | `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14): wave-27 8 landings, 1 recovery (git32, 2 FIX rounds, round 3), ceiling 12052 s | 2026-12-14 | tool (0d) | Table 4 wave-27 |
| S9 | `studies/git17-verdict-cluster-timing-wave30-1214.md` (2026-12-14, same cycle): hub window reading, hub displacement 175-188 s (wave-7), "no wave-30 commit in the window" NIC claim resolved here | 2026-12-14 | tool (0d) | Table 3 displacement, F4 |
| S10 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14, same cycle): same hub window and probe mix, commits-absent NIC claim resolved here | 2026-12-14 | tool (0d) | F4 corroboration of the resolved clock |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`; verbatim re-read this run) | 2026-12-09 | code (5d) | NIC boundary for the middle legs |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py:22-24,241-246` and `tests/test_git39_fix_to_ready_cycle_time_1214.py:229-235` (2026-12-14): 911 s / 732 s / 1603 s (n=4) and P13 1274 s (n=13), recomputed by their own in-file assertions | 2026-12-14 | method | Table 5 cited leg scale |
| S13 | `studies/git29-fix-to-landed-wave20-1214.md:154` citing `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): Spearman rho +0.101 filing vs land order (n=15), pass age-blindness | 2026-12-14 | tool (0d) | F5 order law |
| S14 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (2026-12-14): commit->note union 115-212 s (n=2/4/8/6), the -05:00 committer-offset trap, 232.35-min spread in a 12 s pass | 2026-12-14 | tool (0d) | Table 3 displacement union, F2 comparison |

Dated tally: S1-S14 = 14 dated sources, oldest code class 2026-12-09 (5 days) — all inside
the 60-day tool threshold at the 2026-12-14 reference date. Foundational methods (flagged,
not counted): ordinary medians and exclusive quantiles (`statistics.quantiles(n=4,
method='exclusive')`) over the stated 7-value table; stdlib `datetime` interval arithmetic on
quoted stamps; 318.63 = 337.90 - 19.27; 17.5x = 337.90 / 19.27; lag arithmetic on the quoted
hub window and commit window; set arithmetic (7 seats = 7 carriers).

## FILES

studies/git36-fix-to-landed-wave30-1214.md (new, this file only)

## Check line

Brief CHECK: `test -f studies/git36-fix-to-landed-wave30-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave30-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave30-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the pre-existing harness
`opencode.json` edit is restored to HEAD and never staged).

## CHECK output

- `test -f studies/git36-fix-to-landed-wave30-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave30-1214.md` → `66` (>= 5 required; 14 dated source rows plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave30-1214.md --today 2026-12-14` → exit 0: "dated=28 oldest=2026-12-09 reference=2026-12-14", no STALE line.
- `git status --porcelain` → `?? studies/git36-fix-to-landed-wave30-1214.md` only, after the pre-existing harness `opencode.json` edit is restored to HEAD (never staged).
- `python3 -m pytest -q` → full suite: 5727 passed, 4 skipped, 409 xfailed (72.61 s), measured this run before the commit; this row touches no code.