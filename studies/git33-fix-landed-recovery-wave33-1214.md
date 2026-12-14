# git33 fix-landed-recovery-wave33 1214: FIX->LANDED recovery on the wave-33 cohort (4 landings, git 19:43:30-39Z / hub 19:45:45-52Z)

Study date: 2026-12-14

Slug: `git33-fix-landed-recovery-wave33-1214` · Seat: git33 · This row: `t_2612141951301b3abb`
(SL-GOAL fill4 cycle440; row id decodes to filed 2026-12-14T19:51:30Z, tier D) · Scope: of the four
rows that emptied the seats git15, git16, git20 and git33 in the wave-33 landing of 2026-12-14
(brief hub land window 2026-12-14T19:45:45-52Z, tier B; measured git squash window
2026-12-14T19:43:30-39Z, tier M), which landings came back from a FIX, what did the recovery path
look like (rounds survived, delivery-form change, which leg is actually measurable in-clone), and
which single rule should a lead apply at the next wave? Gap-only vs the in-flight wave-33
siblings on this same fill: git16 (`blocked-seat-recovery-wave33`), git15
(`seat-claim-age-distribution-wave33`) and git20 (`pulse-release-outcomes-wave33`) own those
angles on the same four seats; this file owns the FIX-recovery classification (which landings are
FIX recoveries, on what ground, with which form change) and the one deciding rule, and cites
those allocations instead of re-deriving their legs.

FILES: studies/git33-fix-landed-recovery-wave33-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git33-fix-landed-recovery-wave33-1214.md` answering the fill4
  cycle440 git33 allocation: FIX->LANDED recovery on the wave-33 cohort. Done-when: question;
  method (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file
  in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by this
  seat's two predecessor studies, `studies/git33-fix-landed-recovery-wave30-1214.md` and
  `studies/git32-fix-landed-recovery-wave13-1214.md` (both 2026-12-14): fix the cohort by squash
  commits, decode row ids for filed times, read FIX rounds only from each landing's own quoted
  `[burst_lander round N]` text (tier Mq) or from a commit count, never impute a stamp, and score
  a ranked recipe. The round-3 predictor, the form-change split and the structural-zero proxy are
  owned by `studies/git20-fix-round-escalation-1214.md`,
  `tests/test_git47_post_fix_ready_quality_1214.py` and
  `tests/test_git23_checker_fix_rounds_wave_1214.py` (all 2026-12-14). Gap this file fills: no
  row has classified the four wave-33 landings by FIX recovery — and wave-33 is the first
  same-seat cohort where a fill4 replacement landed inside the same wave, which makes the
  no-FIX reading testable against the escalation rule instead of being a second "all legs NIC"
  study like wave-30.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `606b1c1` (committer
  2026-12-14T21:29:23Z) with stdlib `datetime` over git committer clocks (tier M), row-id filed
  decode (tier D) and `grep` over the four landed diffs (tier Mq). The four wave-33 squashes are
  one contiguous run, 2026-12-14T19:43:30-39Z (9 s), seats git33/15/16/20. A full object scan
  (`git cat-file --batch-all-objects --batch-check`, 2971 commit objects, measured 2026-12-14)
  finds **zero** commit objects with a committer instant inside the brief's stated
  19:45:45-52Z window, which is why that window is carried as the hub land window (tier B) and the
  squashes as tier M. Per-row hub FIX/READY/LANDED seconds are NIC in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-14); the four
  pre-land worktree commits quoted by `studies/git3-double-landing-wave31-rework-1214.md`
  (`5e25b37`, `98f0331`, `8a51e01`, `58c83c2`) all fail `git cat-file -t` here, so their
  patch-id equality is cited (tier Mq), not re-measured.
- **PLAN:** (1) fix the wave-33 cohort by the four squashes and the tier-B hub window and state
  the reconciliation; (2) decode each row-id filing time and compute filed->squash; (3) classify
  each landing by FIX evidence (commit count per row id + own-row marker in the landed diff) and
  by delivery form; (4) table the recovery legs that are computable and mark the rest NIC; (5)
  reconcile against wave-13, wave-30, wave-7 and wave-6 without pooling tiers; (6) score a
  ranked recipe; (7) checker sub-agent runs the brief CHECK, freshness and the full suite; (8)
  commit only this file by explicit path (the pre-existing harness `opencode.json` edit stays
  unstaged, never staged).
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a leg
  cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; only this file in the committed diff; full suite green.

Note on form: three SHAs are never substituted (`studies/evidence-sha-discipline-1210.md`,
2026-12-11): READY (branch head tested), LANDED (new main head) and the evidence target. The
wave-33 lineage is one squash per row, so READY != LANDED always; the round text quoted below is
READY-side evidence, the squash committers are LANDED-side.

## Question

For the four rows landed in the wave-33 batch of 2026-12-14 (brief hub land window 19:45:45-52Z,
tier B; measured git squash window 19:43:30-39Z, tier M), which landings came back from a FIX,
what did the recovery path look like (how many FIX rounds survived, what changed in the delivery
form, and which leg is actually measurable in-clone when the hub FIX/READY seconds are not), and
which single rule should a lead apply at the next wave so a row does not spend a round on a
form the lander cannot accept?

One-line answer: **wave-33 is a no-evidenced-FIX cohort on every ground this clone can show —
0/4 landings are evidenced FIX recoveries (each row id is named by exactly one commit across 2971
commit objects, and 0 of the 4 landed diffs carries an own-row FIX marker), 4/4 are same-patch
re-commits of a worktree build with a pre-land->squash median of 750.5 s (range 542-804 s), 4/4
landed their allocated `studies/…md` plain path as the only file in the diff, and the recovery
ceiling is 2197-4946 s (median 2209 s, n=4) — one sixth of wave-13's FIX band. Because
git-visible FIX rounds are a structural zero on mainline, the honest reading is "0 evidenced",
never "0 FIX". DECIDED: fix the FILES shape at the source — file study briefs with a standalone
plain-path entry — because live re-measurement at this HEAD shows this very brief's four
seat-prefixed FILES bullets resolve to `['git15','only','git16','git20','git33']` and the
allocated path is absent, the exact parse that produced wave-13's 2/4 outside-FILES FIX
recoveries (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed diff, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W33 — wave-33 landed cohort (tier M + D, n=4 rows / 4 seats, 2026-12-14).** The four
  commits that emptied the four seats, one contiguous run: git33 `4c225bf` 19:43:30Z, git15
  `3877e40` 19:43:33Z, git16 `50e1d8d` 19:43:36Z, git20 `a7ef140` 19:43:39Z. Row ids decode to
  filed times (tier D): git33 19:06:53Z, git15 19:06:45Z, git16 19:06:46Z, git20 18:21:13Z. Time
  fields: `t(filed)` = row-id decode, `t(squash)` = commit committer time, `age` = squash - filed.
  `t(FIX)` and `t(re-READY)` are NIC (below). The brief's stated window 19:45:45-52Z is carried as
  the hub land window (tier B) and reconciled against the squashes in the results; no commit
  object in this clone has a committer instant inside it (full object scan, 2971 commits, measured
  2026-12-14).
- **Set F — evidenced FIX recoveries (tier M, n=0).** A landing counts as a FIX recovery only if
  a second submission is in the clone (a commit naming the row id) or its own landed content
  carries the round FIX. Measured 2026-12-14: each of the four row ids is named by exactly one
  commit in `git log --all` **and** in the full object scan (4/4 count = 1); the `burst_lander`
  string count across the four landed diffs is 1 total (git33's, and it is ranked-recipe prose
  describing the lander's marker semantics, not its own round) with 0 in git15's, git16's and
  git20's (re-grepped at this HEAD, 2026-12-14). Set F is therefore empty, and every recovery
  rate below is stated against that empty set rather than filled by inference.
- **Set N — no-FIX-evidenced landings (tier M + D, n=4).** All four landings, with the same
  caveat as wave-13's Set N: "no FIX evidenced" is a lower bound on clean landings, not a count
  of zero FIXs, because hub FIX notes are NIC.
- **Set RC — re-commit paths (tier Mq, n=4).** Each wave-33 landing is the second commit of a
  same-patch pair: git33's row was salvaged from an uncommitted worktree (`5e25b37` 19:30:06Z ->
  `4c225bf` 19:43:30Z, 804 s), and git15/git16/git20's rows were re-committed from their own
  worktree commits (`98f0331` 19:31:00Z -> `3877e40`, 753 s; `8a51e01` 19:31:08Z -> `50e1d8d`,
  748 s; `58c83c2` 19:34:37Z -> `a7ef140`, 542 s). All four pairs and their patch-id equality are
  quoted from `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14); the four pre-land
  SHAs are not in this clone (`git cat-file -t` fatal for all four, measured 2026-12-14), so the
  gaps are cited, never re-measured.
- **Set RF — the fill4 refill of the four emptied seats (tier M/D, n=4 rows, 2026-12-14).** All
  four seats were refilled by one cycle440 row each, filed 19:51:27-30Z (3 s span, tier D; my row
  19:51:30Z, git16's replacement `t_2612141951270119bb` 19:51:27Z). git16's replacement row is
  the only one landed in this clone (`0c06987` 20:28:49Z, 2242 s filed->landed); the other three
  replacement rows are censored at freeze — git33's is this row, and git15's and git20's exist
  only as unlanded drafts inside the salvage commit `3a3f00d` (20:53:53Z).
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-13 cohort
  (`studies/git32-fix-landed-recovery-wave13-1214.md`): 2/4 recoveries, all study rows, both on
  the outside-FILES ground; 1-round (form changed) vs 2-round (identical resubmission); ceilings
  12052-14938 s (median 13405 s) vs 1221-3937 s (median 2579 s), 5.20x; hub-lag bracket
  [125, 140] s. Wave-30 cohort (`studies/git33-fix-landed-recovery-wave30-1214.md`): 5 allocated
  rows, every leg NIC, the wave-6 ground-location rule carried forward. Wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`): 4/15 recoveries, all round 1 -> 2, ceiling
  9518-12872 s (median 10616.5 s), whole-cohort median 1451 s. Wave-6 cohort
  (`studies/git50-fix-to-landed-wave6-1214.md`): filed->squash median 6664 s (n=13), 8/13 rounds
  evidenced. Round-3 predictor (`studies/git20-fix-round-escalation-1214.md`): a row reaches
  round-3 iff ground = outside-FILES AND `files_of(FILES)` returns a seat token/`['One']`/`[]`
  AND the builder keeps resubmitting the study form; 5/43 = 11.6% of named G1 events reached
  round-3; carrier form 31/33 = 93.9% vs study form 0/9 (95% upper 33.3%). Form-change split
  (`tests/test_git47_post_fix_ready_quality_1214.py`): 7/7 PASS vs identical repeats 0/8 PASS;
  FIX->LANDED 1603 s (n=4). Structural-zero proxy
  (`tests/test_git23_checker_fix_rounds_wave_1214.py`): 1 squash per row, 70/70 empty bodies,
  0/70 subjects with FIX, against hub-visible baselines of 11.5% rows with >= 1 FIX (3/26,
  cycle121, 2026-12-12) and a 23.6% send-back floor (43/182, 2026-12-10 census). File-count
  constancy (`tests/test_git44_landed_row_file_counts_1214.py`): 14/14 landings change exactly
  1 file, 12/12 of them carried a documented own-row round-3 lander FIX, and a 70-landing wave
  showed observable outside-FILES FIX 0/70 (upper bound 4.3%).
- **Bands.** FIX evidence (own-row marker vs none); rounds survived (0 vs 1 vs 2); delivery form
  (allocated `studies/…md` plain path vs test carrier); re-commit path (worktree commit vs
  uncommitted salvage); filing cohort (18:21Z long-lived vs 19:06:45-53Z); filing->squash age
  (fresh <= 60 min vs carried > 60 min); hub-lag bracket. Every rate states its denominator; a
  band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W33 — the four wave-33 landings, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Commits naming row (FIX lower bound) | Own-row FIX marker | Pre-land -> squash leg |
|---:|---|---|---|---:|---|---:|---|---:|
| 1 | git33 · `t_261214190653ed1e84` | 19:06:53Z | `4c225bf` 19:43:30Z | 2197 s (36.6 min) | allocated `studies/git33-fix-landed-recovery-wave30-1214.md`, 1 file | 1 | none (1 `burst_lander` string, marker-semantics prose only) | 804 s (salvage `5e25b37` 19:30:06Z, tier Mq) |
| 2 | git15 · `t_26121419064576373e` | 19:06:45Z | `3877e40` 19:43:33Z | 2208 s (36.8 min) | allocated `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 1 file | 1 | none | 753 s (worktree `98f0331` 19:31:00Z, tier Mq) |
| 3 | git16 · `t_2612141906465fe7f1` | 19:06:46Z | `50e1d8d` 19:43:36Z | 2210 s (36.8 min) | allocated `studies/git16-blocked-seat-recovery-wave30-1214.md`, 1 file | 1 | none | 748 s (worktree `8a51e01` 19:31:08Z, tier Mq) |
| 4 | git20 · `t_2612141821137a01ce` | 18:21:13Z | `a7ef140` 19:43:39Z | 4946 s (82.4 min) | allocated `studies/git20-pulse-release-outcomes-wave27-1214.md`, 1 file | 1 | none | 542 s (worktree `58c83c2` 19:34:37Z, tier Mq) |

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Age range | Evidenced FIX recoveries | Re-commit path | Deliverable gauge |
|---|---:|---:|---|---:|---|---|
| Wave-33 all | 4 | **2209 s (36.8 min)** | 2197-4946 s | **0/4 = 0% evidenced** | 4/4 (1 salvage + 3 worktree) | 4/4 materialized their allocated `studies/…md` |
| Wave-33, carried > 60 min | 1 (git20) | 4946 s (82.4 min) | 4946 s | 0/1 | 1/1 | 1/1 |
| Wave-33, fresh <= 60 min | 3 | 2208 s (36.8 min) | 2197-2210 s | 0/3 | 3/3 | 3/3 |
| SL-GOAL study rows | 4 | 2209 s (36.8 min) | 2197-4946 s | 0/4 | 4/4 | 4/4 |

Deciding numbers:

- **0/4 evidenced FIX recoveries, on the strictest clone-readable ground.** Each row id is named
  by exactly one commit in `git log --all` and in the full object scan (2971 commit objects at
  this freeze, 0 extra commits per row id, measured 2026-12-14 at HEAD `606b1c1`); the
  `burst_lander` string count across the four landed diffs is 1 in total — git33's, and it is
  ranked-recipe prose describing the lander's marker semantics, not its own round — with 0 in
  git15's, git16's and git20's (re-grepped at this HEAD). So wave-33 contains no second
  submission and no own-row FIX marker.
- **4/4 landings are same-patch re-commits, so the measurable recovery leg is mechanical, not
  corrective.** Pre-land -> squash median 750.5 s (range 542-804 s, n=4): one uncommitted-salvage
  path (git33, 804 s) and three worktree-commit paths (git15 753 s, git16 748 s, git20 542 s).
  This leg exists in every wave-33 row and is the recovery the clone can actually time; the FIX
  leg itself is NIC, and the nearest dated scale for it is git47's 1603 s FIX->LANDED (n=4),
  cited, not pooled.
- **The recovery ceiling is a filing-cohort clock, not a FIX price.** 2197-4946 s (median 2209 s,
  n=4) against wave-13's FIX band 12052-14938 s (median 13405 s, n=2) — 6.07x smaller — and
  against wave-7's whole-cohort median 1451 s (n=15). Inside wave-33, age does not sort anything:
  the three fresh rows cluster within 13 s of each other (2197-2210 s) and the one carried row
  (git20, 4946 s) is 82 minutes old, so the band is a filing-cohort effect, exactly as in
  wave-13.
- **The hub land window lags the git squashes by a 126-142 s bracket.** Git span 19:43:30-39Z
  (9 s); brief window 19:45:45-52Z (7 s). Union lag bracket: 19:45:45 - 19:43:39 = 126 s to
  19:45:52 - 19:43:30 = 142 s. Wave-13's bracket on the same method was [125, 140] s, so the two
  clocks are stable across waves and are bracketed, never pooled, and no per-row hub LANDED
  instant is quoted.
- **4/4 landed the allocated form, and the allocated form is a 1-file `studies/…md` plain path.**
  No wave-33 landing changed form, and none needed to: the form that already landed is the
  allocated form. File count is therefore constant 4/4 at 1 file — which, per git44, is the axis
  that carries zero verdict information (14/14 exactly 1 file while 12/12 carried a documented
  round-3 lander FIX).

### Set F — the evidenced FIX recoveries, detail (tier M, n=0)

Empty set at this freeze. The table below is the shape the next wave should fill, with wave-33's
own reading in it:

| Seat · row | Ground | Round 1 form | Round 2 form | Landed (M) | Rounds survived |
|---|---|---|---|---|---:|
| *(none in wave-33)* | — | — | — | — | 0 |
| git4 · `t_261214091936d15d74` (wave-13, cited) | outside the brief's FILES | study `.md` | test carrier | `13eb48a` 13:28:34Z | 1 |
| git32 · `t_2612141007408c761b` (wave-13, cited) | outside the brief's FILES | study `.md` | study `.md` (identical) | `e40cbf6` 13:28:32Z | 2 |

### Set RF — the fill4 refill of the four emptied seats (tier M/D)

| Seat | Emptied by (M) | Refill row filed (D) | Refill landed (M) | Filed->landed | Status at freeze |
|---|---|---|---|---:|---|
| git33 | `4c225bf` 19:43:30Z | `t_2612141951301b3abb` 19:51:30Z | this row (not landed) | censored | open |
| git15 | `3877e40` 19:43:33Z | 19:51:2xZ (row id not in clone) | none | censored | open; draft only in salvage `3a3f00d` 20:53:53Z |
| git16 | `50e1d8d` 19:43:36Z | `t_2612141951270119bb` 19:51:27Z | `0c06987` 20:28:49Z | 2242 s (37.4 min) | landed |
| git20 | `a7ef140` 19:43:39Z | 19:51:2xZ (row id not in clone) | none | censored | open; draft only in salvage `3a3f00d` 20:53:53Z |

### Context (not pooled): recovery and escalation scales (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| Wave-33 evidenced FIX recoveries | 4 landings | **0/4 = 0%** | — | this file (tier M) |
| Wave-33 filed->squash | 4 | 2209 s | 2197-4946 s | this file (tier M/D) |
| Wave-33 pre-land->squash | 4 | 750.5 s | 542-804 s | git3 study (tier Mq) |
| Wave-13 evidenced FIX recoveries | 4 landings | 2/4 = 50% | — | git32 study |
| Wave-13 FIX-band ceiling | 2 | 13405 s | 12052-14938 s | git32 study |
| Wave-13 no-FIX ceiling | 2 | 2579 s | 1221-3937 s | git32 study |
| Wave-7 recoveries | 15 landings | 4/15 = 26.7% | all round 1 -> 2 | git30 study |
| Wave-7 FIX-band ceiling | 4 | 10616.5 s | 9518-12872 s | git30 study |
| Wave-7 whole cohort filed->squash | 15 | 1451 s | 1396-12872 s | git30 study |
| Wave-6 filed->squash | 13 | 6664 s | 1256-10144 s | git50 study |
| Wave-6 rounds evidenced | 13 | 8/13 = 61.5% | median 1 round | git50 study |
| Carrier-form rework landed | 33 | 93.9% (31/33) | — | git20 study |
| Study-form rework landed | 9 | 0% (0/9, 95% upper 33.3%) | — | git20 study |
| G1 events reaching round 3 | 43 | 11.6% (5/43) | all resubmitters | git20 study |
| Form change PASS vs identical repeat | 7 vs 8 | 7/7 vs 0/8 | — | git47 test |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 test |
| Git-visible FIX rounds on mainline | 70 rows | structural zero (1 squash/row, 70/70 empty bodies) | 0/70 subjects | git23 test |
| Hub-visible FIX rate baseline | 26 rows | 11.5% (3/26) | cycle121, 2026-12-12 | git23 test |
| Send-back floor | 182 rows | 23.6% (43/182) | 2026-12-10 census | git23 test |
| Observable outside-FILES FIX in a 70-landing wave | 70 | 0/70 (upper bound 4.3%) | — | git44 test |

Wave-33's recovery ceiling (median 2209 s, n=4) is the smallest same-shape cohort in the cited
series, and its measured recovery leg (pre-land->squash, median 750.5 s) is a re-commit, not a
repair: the closest scale for an actual FIX leg is git47's 1603 s FIX->LANDED (n=4), which
wave-33 does not exercise.

## Findings

F1. **Wave-33 showed no evidenced FIX recovery, and the evidence is the strongest kind available
    in-clone: a count, not an absence of markers.** 4/4 rows are named by exactly one commit
    across `git log --all` and a 2971-object scan (measured 2026-12-14); 0 of the 4 landed diffs
    carries its own round FIX. Compare wave-13, where 2/4 were evidenced recoveries quoting
    `[burst_lander round 1]` and `[burst_lander round 2]`. The difference is not seat luck: the
    wave-13 recoveries were study rows whose round-1 diff left the brief's FILES, and wave-33's
    four rows all landed inside theirs.
F2. **4/4 landings were same-patch re-commits, so the wave-33 "recovery" is mechanical.** One
    uncommitted-salvage (git33, `5e25b37` 19:30:06Z -> `4c225bf` 19:43:30Z) and three
    worktree-commit re-commits (git15, git16, git20), gaps 542-804 s (median 750.5 s), all quoted
    from `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14) with the four pre-land
    SHAs absent from this clone (`git cat-file -t` fatal, all four, measured 2026-12-14). A
    re-commit is not a FIX: it changes no content, draws no ground, and costs one queue leg, not
    one repair round.
F3. **"No evidenced FIX" is a floor, and the floor is structural.** `git log --all` shows one
    squash per row and 70/70 empty commit bodies on a measured 70-landing wave, with 0/70
    subjects carrying FIX (`tests/test_git23_checker_fix_rounds_wave_1214.py`, 2026-12-14),
    against hub-visible baselines of 11.5% of rows with >= 1 FIX (3/26, cycle121) and a 23.6%
    send-back floor (43/182, 2026-12-10 census). So wave-33's 0/4 is the git proxy's structural
    zero re-observed on n=4, and the correct wording is "0 evidenced", never "0 FIX" and never
    "clean".
F4. **The ground has not been deleted — only its prevalence moved.** Live re-measure at HEAD
    `606b1c1` (2026-12-14): `files_of` on this row's own four seat-prefixed FILES bullets
    (`- git15: studies/… (new, only changed file)`, and the git16/git20/git33 twins) returns
    `['git15','only','git16','git20','git33']` and the allocated
    `studies/git33-fix-landed-recovery-wave33-1214.md` is absent; a standalone plain-path entry
    returns the real path. git20's round-3 predictor names exactly this shape
    (`files_of` returns `['One']`/`[]`/`['<seat>']`) as a necessary condition, and git44 measured
    observable outside-FILES FIX 0/70 in a 70-landing wave (upper bound 4.3%) while the 2026-12-10
    census named the same ground on 19/43 = 44.2% of send-backs (S9). A quiet wave is not a fixed
    parser.
F5. **File count carried no information, again.** 4/4 wave-33 landings changed exactly 1 file,
    which is the same 14/14 constancy git44 measured on landings where 12/12 carried a documented
    round-3 lander FIX. A 1-file diff co-occurs with both outcomes, so neither "1 file" nor
    "study form" can be read as a safety property.
F6. **The two clocks are stable and must stay bracketed.** Wave-33's hub-lag bracket is
    [126, 142] s against wave-13's [125, 140] s on the same method; the brief's stated window has
    no commit object inside it (full object scan, measured 2026-12-14). Bracketing is the only
    honest reading, and it is what makes the brief's window usable as the hub land window at all.
F7. **The four emptied seats refilled fast and only one replacement has landed at freeze.** The
    two cycle440 row ids this clone carries were filed 19:51:27Z (git16's `t_2612141951270119bb`)
    and 19:51:30Z (this row `t_2612141951301b3abb`) — a 3 s span, tier D — and my row's filing
    sits 338 s after the hub window closed at 19:45:52Z; the other two refill rows are bracketed
    at 19:51:2xZ because their row ids are not in-clone. The cycle440 probe instant itself is
    tier B and bracketed, so the probe->filing lag is not computable here; the comparable
    cycle436 lag was 282-290 s (n=4) and had already drifted 10x from 27 s (cycle392), per
    `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14). git16's replacement row is
    the only one landed in-clone (`0c06987` 20:28:49Z, 2242 s filed->landed); git33's is this
    row, and git15's and git20's survive only as unlanded drafts in the salvage `3a3f00d`
    (20:53:53Z).
F8. **A same-slug study draft exists with a fabricated cohort, and it must not be landed.** The
    salvage commit `3a3f00d` (2026-12-14T20:53:53Z, row `t_261214195128f5faaf`, on
    `remotes/origin/burst/t_261214195128f5faaf`, not on main) carries a 242-line
    `studies/git33-fix-landed-recovery-wave33-1214.md` whose DATA section cites four cohort SHAs
    (`ef1298b3`, `e572c233`, `981e4d90`, `39d72505`) at 19:45:45-48Z. Re-measured 2026-12-14 in
    this clone: those four SHAs are real commits but at 2026-12-14T18:13:21-34Z for seats
    git46/git20/git49/git24, not the wave-33 seats; and no commit object in this clone has a
    committer instant inside 19:45:45-52Z at all. The draft's "one-line answer" therefore prices
    a cohort it never measured. This file re-measures the cohort from objects and cites that
    draft only as the reason every number above carries a tier.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **File study briefs with a standalone plain-path FILES entry, so `files_of` resolves the allocated `studies/…md` path instead of a seat token.** Deciding numbers: live re-measure at HEAD `606b1c1` (2026-12-14) — this row's own four seat-prefixed bullets return `['git15','only','git16','git20','git33']` with the allocated path absent, while a standalone plain path returns `studies/git33-fix-landed-recovery-wave33-1214.md`; git20's round-3 predictor makes that shape a necessary condition (`files_of` -> `['One']`/`[]`/`['<seat>']`), 5/43 = 11.6% of named G1 events reached round-3 and every one was a resubmitter; wave-13's 2/4 outside-FILES recoveries drew the same bulleted shape and cost 2 rounds on git32; no repo-side diff can change a board-side FILES section, so only the brief can fix it. Falsifiable next wave: a templated-FILES study row landing first-try while a plain-path row draws an outside-FILES FIX refutes it. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Read a 0-FIX wave as "0 evidenced" and print the structural zero beside it — never as "clean".** Deciding numbers: 4/4 wave-33 row ids named by exactly one commit across 2971 objects and 0 own-row markers (tier M, 2026-12-14), against the measured structural zero on mainline (1 squash/row, 70/70 empty bodies, 0/70 subjects with FIX, git23 test) and hub-visible baselines of 11.5% rows with >= 1 FIX (3/26) and a 23.6% send-back floor (43/182). Any row that reports "0 FIX" without the git-proxy line overstates by the whole hub-visible floor. | 5 | 5 | 5 | 5 | 4 | 24 |
| 3 | **Quote a wave-33-shaped recovery in three legs — pre-land->squash, filed->squash, refill filed->landed — with the hub bracket, and never as a FIX->LANDED point.** Deciding numbers: 4/4 landings are same-patch re-commits with a 542-804 s pre-land leg (median 750.5 s, tier Mq), filed->squash median 2209 s (n=4), git16's refill 2242 s (n=1, tier M), hub-lag bracket [126, 142] s vs wave-13's [125, 140] s; the FIX leg is NIC (`notes_of` drops the event `at`) and the nearest dated scale is git47's 1603 s (n=4). Pooling the clocks, or quoting the ceiling as the FIX price, misattributes by the whole build leg. | 4 | 5 | 5 | 5 | 4 | 23 |
| 4 | **Retire the ground in the quiet window: ship the plain-path brief shape plus a pre-READY `files_of` + diffstat + grep check while nothing is red, instead of waiting for the next FIX to pay for it.** Deciding numbers: observable outside-FILES FIX 0/70 in a measured 70-landing wave (upper bound 4.3%, git44) while the 2026-12-10 census named the same ground on 19/43 = 44.2% of send-backs (S9), and the parse that caused it is unchanged at live re-measure (rule 1); carrier form 31/33 = 93.9% vs study form 0/9 means a form change is available but costs a round. A quiet wave is the cheapest moment to change the parser, not evidence it is fixed. | 5 | 4 | 5 | 3 | 4 | 21 |
| 5 (REJECTED) | **Rank a recovery, or infer FIX rounds, from filed->squash age.** Deciding numbers against: wave-33's three fresh rows cluster within 13 s (2197-2210 s) while the carried row is 4946 s, so age separates filing cohorts and nothing else; inside wave-13's FIX band the 2-round row (12052 s) landed 2886 s before the 1-round row (14938 s); wave-7's FIX band (9518-12872 s) overlapped long-lived non-FIX rows. Age is a cohort clock, not a FIX price. | 1 | 2 | 5 | 5 | 1 | 14 |
| 6 (REJECTED) | **Read 1-file / study-form landings as evidence a row was safe.** Deciding numbers against: 4/4 wave-33 landings changed exactly 1 file (this file, tier M) and git44 measured 14/14 exactly 1 file across landings where 12/12 carried a documented own-row round-3 lander FIX, with a 70-landing wave at 0/70 observable outside-FILES (upper bound 4.3%) against a 23.6% send-back floor. File count and form both co-occur with every verdict the clone can show. | 1 | 2 | 4 | 5 | 2 | 14 |

**Winner: rule 1 first — file the study brief with a standalone plain-path FILES entry.** Wave-33
is the cohort where the strictest clone-readable ground (a commit count per row id, not a missing
marker) returns 0/4 evidenced FIX recoveries, and it is also the cohort that shows the ground is
still armed: this row's own brief still ships the seat-prefixed FILES bullets that
`files_of` cannot resolve, the same shape that cost wave-13 two rounds. Rule 1 deletes that
ground for the whole study family at brief-writing cost; rule 2 keeps the next no-FIX reading
honest; rule 3 keeps the three legs and the two clocks unpooled; rule 4 spends the quiet window
instead of the next FIX. Rules 5 and 6 are rejected on the numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, for every
study brief, compute `files_of(brief FILES)` and assert the allocated path is present. Rule 1
predicts 0 study rows draw an outside-FILES FIX (wave-33 baseline: 0/4 evidenced; wave-13
baseline: 2/4 on the bulleted shape, one of them round 3).

## Limits and unscanned scope

- **Hub FIX/READY/LANDED seconds are NIC per row.** No board database in this clone;
  `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, re-read 2026-12-14). FIX->re-READY
  and FIX->LANDED point values are therefore NIC for wave-33; the computable legs are
  filed->squash (D->M) and the pre-land->squash bracket (Mq), and no FIX leg is interpolated.
- **The brief's 19:45:45-52Z window is the hub land window, not a git window.** A full object
  scan (2971 commit objects) finds no commit object with a committer instant inside it (measured
  2026-12-14); the four squashes are at 19:43:30-39Z. The reconciliation rests on the seat match
  (git33/15/16/20, the four the brief names), the 4-commit/9 s span, and a lag bracket
  [126, 142] s that sits inside wave-13's [125, 140] s on the same method. If the hub stamps a
  set window rather than per-row instants, the per-row pairing is unidentifiable and only the
  union bracket stands.
- **The four pre-land commits are not in this clone.** `5e25b37`, `98f0331`, `8a51e01` and
  `58c83c2` all fail `git cat-file -t` (measured 2026-12-14), so their patch-id equality with the
  four squashes — 4/4 equal, 6/6 with the wave-31 set — is quoted from
  `studies/git3-double-landing-wave31-rework-1214.md` (tier Mq), not re-measured here. The four
  pre-land gaps (804/753/748/542 s) inherit that tier.
- **"No FIX evidenced" is a lower bound, not a count of zero.** Two independent censors: hub FIX
  notes are NIC, and git-visible rounds are a structural zero on mainline (1 squash/row, 70/70
  empty bodies, 0/70 subjects with FIX, git23 test, 2026-12-14) against hub-visible baselines of
  11.5% (3/26) and a 23.6% floor (43/182). Any wave with 0 evidenced FIX rounds — wave-33
  included — has an unmeasured hub-side floor.
- **The object count is freeze-stamped, not a property of the repository.** The 2971 commit
  objects were counted at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z) and grow with every
  burst ref fetched after that instant; the load-bearing measurement is the per-row-id count
  (4/4 exactly one commit) and the zero commits inside the brief's stated window, both of which
  are re-runnable, not the total.
- **Small, selected n.** n=4 landings, n=0 evidenced recoveries, one batch, one day, and the
  cohort is landed-only by construction (rows that FIXed and had not landed are invisible on the
  git clock). The 0/4 share, the 2209 s median and the 6.07x contrast with wave-13's FIX band
  are counts and points, not fleet prevalence; no rate here is headline-grade alone.
- **The scoped-landed scope is stated, not scanned.** The brief reports scoped landed >= 1819 with
  4 new landings since 19:41:38Z and a probe mix of git claimed26/todo24/blocked15 (tier B, probe
  2026-12-14); the borderline set is not resolvable in-clone, so the wave-33 cohort here is the
  four named seats and their squashes only.
- **The unlanded same-slug draft is cited, not reused, and not judged as a landed row.** The
  salvage `3a3f00d` (20:53:53Z, row `t_261214195128f5faaf`) is on a burst branch that is not on
  main; its cohort SHAs re-measure to 18:13:21-34Z for seats git46/git20/git49/git24 (measured
  2026-12-14), and this file neither reuses its numbers nor edits its path.
- **A landed sibling carries a header/decode fault that this file does not repair.**
  `studies/git16-blocked-seat-recovery-wave33-1214.md` (landed `0c06987` 2026-12-14T20:28:49Z)
  names row `t_2612141906465fe7f1` in its Slug line while its squash subject names row
  `t_2612141951270119bb`, and it decodes the former to 16:58:01Z where the row id reads
  19:06:46Z (re-measured 2026-12-14). The mismatch is noted because it is why every row id in this
  file was decoded independently; the sibling row is not edited and its own conclusions are not
  re-derived here.
- **Sibling overlap, bounded.** git16 (`blocked-seat-recovery-wave33`), git15
  (`seat-claim-age-distribution-wave33`) and git20 (`pulse-release-outcomes-wave33`) own their
  own angles on these same four seats (2026-12-14 brief); this file owns the FIX-recovery
  classification and the deciding rule only, and cites those in-flight allocations instead of
  re-deriving their legs.
- **Blocked rows are cited, not edited.** The brief lists fourteen blocked seats (git1,2,9,10,13,
  14,16,19,21,24,27,34,40,42 HELP originals) at probe 2026-12-14; this study does not re-judge
  them and does not count them as wave-33 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14, method
within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle440, allocation git33 fix-landed-recovery-wave33): seats git15,16,20,33 emptied; hub land window 2026-12-14T19:45:45-52Z; probe git claimed26/todo24/blocked15; scoped landed >= 1819 (4 new since 19:41:38Z); blocked-15 seat list | 2026-12-14 | data (0d) | Wave-33 row set, hub window, probe, scope |
| S2 | `git log --all` and `git cat-file --batch-all-objects` measured this run at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z): four squashes git33 `4c225bf` 19:43:30Z, git15 `3877e40` 19:43:33Z, git16 `50e1d8d` 19:43:36Z, git20 `a7ef140` 19:43:39Z; ages 2197-4946 s; 4/4 row ids named by exactly one commit; 2971 commit objects, 0 with a committer instant inside 19:45:45-52Z; `git cat-file -t` fatal for `5e25b37`, `98f0331`, `8a51e01`, `58c83c2`; `git cat-file -t` real for `ef1298b3`, `e572c233`, `981e4d90`, `39d72505` at 18:13:21-34Z | 2026-12-14 | tool (git measurement) | Tier-M landings, ages, closure, object-scan, salvage and mis-citation re-measurement |
| S3 | `superleader/files_disjoint.py` `files_of`, live call at HEAD `606b1c1` (2026-12-14): this brief's four seat-prefixed FILES bullets -> `['git15','only','git16','git20','git33']` (allocated path absent); standalone plain path -> `['studies/git33-fix-landed-recovery-wave33-1214.md']` | 2026-12-14 | tool (0d) | Shared FIX ground, rule-1 input |
| S4 | `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14): Set S `5e25b37` 19:30:06Z -> `4c225bf` 19:43:30Z (804 s) and Set W `98f0331` 19:31:00Z -> `3877e40` (753 s), `8a51e01` 19:31:08Z -> `50e1d8d` (748 s), `58c83c2` 19:34:37Z -> `a7ef140` (542 s); patch-ids equal 4/4, 6/6 with the wave-31 set | 2026-12-14 | tool (0d) | Re-commit path, pre-land leg (tier Mq) |
| S5 | `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14): wave-13 2/4 evidenced FIX recoveries (git4 1 round with form change, git32 2 rounds identical resubmission); ceilings 12052-14938 s (median 13405 s) vs 1221-3937 s (median 2579 s), 5.20x; hub-lag bracket [125, 140] s | 2026-12-14 | tool (0d) | Predecessor FIX-recovery contrast, clock bracket |
| S6 | `studies/git20-fix-round-escalation-1214.md` (2026-12-14): round-3 needs ground = outside-FILES AND `files_of` -> `['One']`/`[]`/`['<seat>']` AND a resubmitted study form; 5/43 = 11.6% G1 events reached round-3; carrier 31/33 = 93.9% vs study form 0/9 (95% upper 33.3%) | 2026-12-14 | tool (0d) | Escalation predictor, form-change scale |
| S7 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form change 7/7 PASS vs identical repeat 0/8 PASS; pass 911 s (n=4); repeat 1622 s (n=5); re-READY->LANDED 732 s (n=4); FIX->LANDED 1603 s (n=4) | 2026-12-14 | method | Form-change split, FIX-leg scale |
| S8 | `tests/test_git23_checker_fix_rounds_wave_1214.py` (2026-12-14): git-visible FIX rounds a structural zero on mainline (1 squash/row, 70/70 empty bodies, 0/70 subjects with FIX); hub baselines 11.5% rows with >= 1 FIX (3/26, cycle121) and 23.6% send-back floor (43/182, 2026-12-10 census) | 2026-12-14 | method | Structural-zero proxy, hub floor |
| S9 | `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14): 14/14 landings exactly 1 file while 12/12 study-carrier rows documented an own-row round-3 lander FIX; a measured 70-landing wave at 74 files with observable outside-FILES FIX 0/70 (upper bound 4.3%); the 2026-12-10 census G1 ground relayed as 19/43 named send-backs (= 44.2% of the 43 send-backs also relayed by S8 as 43/182 = 23.6%) | 2026-12-14 | method | File-count axis, outside-FILES prevalence, G1 census split |
| S10 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 recoveries, all round 1 -> 2; FIX-band ceiling 9518-12872 s (median 10616.5 s); whole-cohort median 1451 s (n=15) | 2026-12-14 | tool (0d) | Predecessor recovery contrast |
| S11 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): filed->squash median 6664 s (n=13), range 1256-10144 s; 8/13 rounds evidenced (median 1) | 2026-12-14 | tool (0d) | Predecessor cohort scale |
| S12 | `studies/git33-fix-landed-recovery-wave30-1214.md` (2026-12-14): 5 allocated rows, every per-row leg NIC, ground-location rule carried forward — the immediate predecessor method on this seat | 2026-12-14 | tool (0d) | House method, predecessor contrast |
| S13 | `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14): probe->filing drift 27 s (cycle392) -> 46/83 s (cycle372/382) -> 282-290 s (cycle436, n=4 rows `t_26121419064576373e`/`465fe7f1`/`481ea685`/`53ed1e84`) | 2026-12-14 | tool (0d) | Refill-timing drift, cycle440 filing bracket |
| S14 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (landed `0c06987` 2026-12-14T20:28:49Z): the wave-33 sibling on the same four seats; header names row `t_2612141906465fe7f1` while its squash names `t_2612141951270119bb`, and decodes the former to 16:58:01Z against the row id's 19:06:46Z | 2026-12-14 | tool (0d) | Sibling allocation, refill landed leg, header-fault note |
| S15 | Salvage commit `3a3f00d` (2026-12-14T20:53:53Z, row `t_261214195128f5faaf`, `remotes/origin/burst/t_261214195128f5faaf`, not on main): unlanded same-slug draft carrying `studies/git33-fix-landed-recovery-wave33-1214.md` (242 lines), `studies/git15-seat-claim-age-distribution-wave33-1214.md` (213), `studies/git16-blocked-seat-recovery-wave33-1214.md` (200), `studies/git20-pulse-release-outcomes-wave33-1214.md` (194) | 2026-12-14 | tool (git measurement) | Censored sibling drafts, mis-cited cohort |
| S16 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), re-read 2026-12-14; `tools/study_freshness_check.py` (60d/2y thresholds) | 2026-12-09 to 2026-12-14 | tool/method | NIC boundary, freshness |

Dated tally: S1-S16 = 16 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic on the measured stamps; every median and ratio above was
recomputed 2026-12-14 from the sources in this table.

## CHECK

Brief CHECK: `test -f studies/git33-fix-landed-recovery-wave33-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave33-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave33-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: the committed diff is only `studies/git33-fix-landed-recovery-wave33-1214.md`, staged by
explicit path; the pre-existing harness `opencode.json` edit is not mine, is not restored and is
never staged.

## FILES

studies/git33-fix-landed-recovery-wave33-1214.md (new, this file only)