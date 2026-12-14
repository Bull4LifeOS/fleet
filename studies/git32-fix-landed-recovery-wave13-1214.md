# git32 fix-landed-recovery-wave13 1214: FIX->LANDED recovery on the wave-13 cohort (4 landings, git 13:28:26-34Z / hub 13:30:39-46Z)

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave13-1214` · Seat: git32 · This row: `t_26121413403841392c`
(SL-GOAL fill4 cycle405; row id decodes to filed 2026-12-14T13:40:38Z, tier D) · Scope: of the four rows
that emptied seats in the wave-13 landings of 2026-12-14 (git squash committer window
2026-12-14T13:28:26-34Z, tier M; brief hub land window 2026-12-14T13:30:39-46Z with git32 at
13:30:44Z, tier B; seats git7, git3, git32, git4), which landings came back from a FIX, what did the
recovery path look like (rounds survived, delivery-form change), and how much of the recovery is
measurable in-clone when the hub FIX/READY seconds are not? Gap-only vs the in-flight wave-13
siblings: git3 (`double-landing-wave13-rework`), git4 (`seat-wave13-pace`) and git7
(`claimed-to-land-cycle-time-wave13`) own those angles on this same cohort; this file owns the FIX
recovery classification (which landings are FIX recoveries, at which round, in which form) and the
one deciding rule, and cites those allocations instead of re-deriving their legs.

FILES: studies/git32-fix-landed-recovery-wave13-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave13-1214.md` answering the fill4
  cycle405 git32 allocation: FIX->LANDED recovery on the wave-13 cohort. Done-when: question;
  method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file
  in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by this
  seat's two predecessor studies, `studies/git30-fix-landed-recovery-wave7-1214.md` and
  `studies/git30-fix-landed-recovery-wave6-1214.md` (both 2026-12-14): fix the cohort by squash
  commits, decode row ids for filed times, read FIX rounds only from each landing's own quoted
  `burst_lander round` text (tier Mq), never impute a stamp, score a ranked recipe. The
  form-change split is owned by `tests/test_git47_post_fix_ready_quality_1214.py` and the
  escalation scale by `studies/git20-fix-round-escalation-1214.md` (both 2026-12-14). Gap this
  file fills: no row has classified the four wave-13 landings by FIX recovery — and wave-13
  contains the first in-clone instance of the priced round-3 escalator class (an identical-form
  resubmission), which the wave-7 winner rule predicted but had not yet observed here.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772` (committer
  2026-12-14T17:08:42Z) with stdlib `datetime` over `git log` committer times (tier M), row-id
  filed decode (tier D) and `grep` over the four landed diffs (tier Mq). The four wave-13 squashes
  are one contiguous run, 2026-12-14T13:28:26-34Z (8 s). The brief names the hub land window
  2026-12-14T13:30:39-46Z (git3, git4, git7) with git32 at 13:30:44Z (tier B). Per-row FIX/READY
  note seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event
  `at`, re-read 2026-12-14); the round-1 and round-2 submissions are not in this clone either
  (0 branch refs and 0 unreachable commits name any of the four row ids; the round-2 commit
  `2c3608c` quoted by git32's carrier fails `git cat-file -t`, all measured 2026-12-14). The FIX
  ground was re-measured live on this HEAD: `files_of` returns seat tokens / `['One']` for the
  brief's bulleted FILES shapes and the real path only for a standalone plain-path entry.
- **PLAN:** (1) fix the wave-13 cohort by the four squashes and the tier-B hub window; (2) decode
  each row-id filing time and compute filed->squash; (3) classify each landing by delivery form and
  by its own FIX-round evidence (a `## FIX answer` section or a quoted `[burst_lander round N]`
  FIX); (4) table the two FIX recoveries with ground, rounds and form change; (5) reconcile
  against wave-7, wave-6 and predecessor cohorts without pooling tiers; (6) score a ranked recipe;
  (7) checker sub-agent runs the brief CHECK, freshness and the full suite; (8) commit only this
  file by explicit path (the pre-existing harness `opencode.json` edit stays unstaged, never
  staged).
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a leg
  cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; only this file in the committed diff; full suite green.

Note on form: three SHAs are never substituted (`studies/evidence-sha-discipline-1210.md`,
2026-12-11): READY (branch head tested), LANDED (new main head) and the evidence target. The
wave-13 lineage is linear, so READY != LANDED always; the quoted round text below is READY-side
evidence, the squash committers are LANDED-side.

## Question

For the four rows landed in the wave-13 batch of 2026-12-14 (git squash window 13:28:26-34Z,
tier M; hub land window 13:30:39-46Z with git32 at 13:30:44Z, tier B), which landings came back
from a FIX, what did the recovery path look like (how many FIX rounds survived, what changed in
the delivery form), and how much of the recovery is measurable in-clone when the hub FIX/READY
seconds are not? Which single rule should a lead apply at the next wave so a FIX-recovery row
does not spend a second round on a form the lander cannot accept?

One-line answer: **wave-13's recovery is form-driven and it prices the resubmission mistake —
2 of 4 landings (git4, git32, both SL-GOAL study rows) are evidenced FIX recoveries on the same
outside-FILES ground; git4 changed form at the first FIX and landed its carrier on round 2 after
1 FIX round, while git32 resubmitted the identical studies-only form and paid 2 FIX rounds before
its carrier landed on round 3 — a fresh in-clone instance of the round-3 escalator class the
fleet already priced (5/43, all resubmitters). The two non-study landings (git3 plan row, git7
kit-rule row) quote no own-row FIX marker. Recovery ceilings are 12052-14938 s (median 13405 s,
n=2) against 1221-3937 s (median 2579 s, n=2) for the no-FIX pair, a 5.2x gap that is a
filing-cohort clock, not the FIX price; the FIX leg itself is NIC. DECIDED: at the first
outside-FILES FIX, change delivery form — git32's second round is the measured cost of not doing
so (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed diff, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W13 — wave-13 landed cohort (tier M + D, n=4 rows / 4 seats, 2026-12-14).** The four
  commits on main's first-parent line, 2026-12-14T13:28:26-34Z, one per landed row: git7
  `145de2b` 13:28:26Z, git3 `a9f85f1` 13:28:30Z, git32 `e40cbf6` 13:28:32Z, git4 `13eb48a`
  13:28:34Z. Row ids decode to filed times (tier D): git7 13:08:05Z, git3 12:22:53Z, git32
  10:07:40Z, git4 09:19:36Z. Time fields: `t(filed)` = row-id decode, `t(squash)` = commit
  committer time, `age` = squash - filed. `t(FIX)` and `t(re-READY)` are NIC (below).
- **Set F — evidenced FIX recoveries (tier Mq, n=2, 2026-12-14).** A landing counts as a FIX
  recovery only if its own landed content carries the round FIX: git4's carrier
  (`tests/test_git4_wave3_seat_latency_1214.py:42-44,81-85`) quotes
  `FIX: changed files outside the brief's FILES: studies/git4-wave3-seat-latency-1214.md
  [burst_lander round 1]` and delivers round 2 as the READY-PATCH carrier; git32's carrier
  (`tests/test_git32_sweep_exit_wave4_1214.py:43-46,97-101`) quotes the round-2 FIX
  (`[burst_lander round 2]`, submission commit `2c3608c`) and states round 2 "changed only that
  study file ... and drew the identical FIX again" as round 1. No other wave-13 landing carries
  an own-row FIX marker (0 `burst_lander` strings in git7's landed doc, measured 2026-12-14).
- **Set N — no-FIX landings (tier M + D, n=2).** git3's plan-queue row
  (`docs/next_rows/A-c12-free-is-a-price-not-a-label.md`, +34, filed 12:22:53Z) and git7's
  kit-rule row (`skills/superleader/references/fleet-health-doctor.md`, +6/-6, filed 13:08:05Z).
  Their form is the allocated form; a studies-only diff that drew an outside-FILES FIX would have
  had to change form to land, so their landing as plan/kit is evidence of no FIX (not proof of
  zero FIX notes, see Limits).
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`): 4/15 recoveries, all round 1 -> 2, ceiling
  9518-12872 s (median 10616.5 s). Wave-6 cohort (`studies/git50-fix-to-landed-wave6-1214.md`):
  filed->squash median 6664 s (n=13), test-carrier band 6675 s (n=8), study-form 1484 s (n=5),
  8/13 rounds evidenced. Form-change split (`tests/test_git47_post_fix_ready_quality_1214.py`):
  form changes 7/7 PASS vs identical-form repeats 0/8 PASS; FIX->re-READY 911 s (n=4), FIX->LANDED
  1603 s (n=4), repeat interval median 1622 s (n=5). Escalation scale
  (`studies/git20-fix-round-escalation-1214.md`): carrier form 31/33 = 93.9% vs study-form
  resubmissions 0/9 (95% upper 33.3%); 5/43 outside-FILES events reached round 3, all
  resubmitters. FIX-leg scale (`tests/test_git39_fix_to_ready_cycle_time_1214.py`): FIX->READY
  median 1274 s (n=13), G1-quoted outside-FILES 548 s (n=6), G7 1597.5 s (n=4).
- **Bands.** Delivery form (test carrier vs plan-queue doc vs kit-rule doc); FIX evidence
  (own-row marker vs none); rounds survived (1 vs 2); filing cohort (09:19-10:07Z long-lived vs
  12:22Z vs 13:08Z); study-file gauge (materialized vs READY-PATCH deferred). Every rate states
  its denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W13 — the four wave-13 landings, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX evidence | Deliverable gauge at freeze |
|---:|---|---|---|---:|---|---|---|
| 1 | git7 · `t_26121413080550ed16` | 13:08:05Z | `145de2b` 13:28:26Z | 1221 s (20.4 min) | kit-rule doc `skills/superleader/references/fleet-health-doctor.md` (+6/-6) | none (0 `burst_lander` strings in diff) | file in tree at HEAD |
| 2 | git3 · `t_2612141222533cda90` | 12:22:53Z | `a9f85f1` 13:28:30Z | 3937 s (65.6 min) | plan-queue doc `docs/next_rows/A-c12-free-is-a-price-not-a-label.md` (+34) | none | file added at land, deleted by Feed `0277301` 13:37:52Z (+1422 s) |
| 3 | git32 · `t_2612141007408c761b` | 10:07:40Z | `e40cbf6` 13:28:32Z | 12052 s (200.9 min) | test carrier `tests/test_git32_sweep_exit_wave4_1214.py` (+513, STUDY_TEXT) | **round 1 FIX + round 2 FIX (identical form); carrier landed round 3** | study file absent; `xfail(strict=True)` pin kept (carrier :509) |
| 4 | git4 · `t_261214091936d15d74` | 09:19:36Z | `13eb48a` 13:28:34Z | 14938 s (249.0 min) | test carrier `tests/test_git4_wave3_seat_latency_1214.py` (+651, STUDY_TEXT) | **round 1 FIX; carrier landed round 2** | study file absent; `xfail(strict=True)` pin kept (carrier :647) |

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Age range | FIX recoveries | Study-file gauge |
|---|---:|---:|---|---:|---|
| Wave-13 all | 4 | 7994.5 s (133.2 min) | 1221-14938 s | 2/4 = 50% | 0/4 study-form landings materialized a `studies/*.md` at the freeze; 2 kit/plan files in tree or consumed by the Feed |
| FIX recoveries (git4, git32) | 2 | 13405 s (223.4 min) | 12052-14938 s | **2/2 = 100%** | 0/2 materialized (both READY-PATCH) |
| No-FIX evidenced (git7, git3) | 2 | 2579 s (43.0 min) | 1221-3937 s | 0/2 own-row marker | 2/2 landed their allocated doc form |
| SL-GOAL study rows (git32, git4) | 2 | 13405 s (223.4 min) | 12052-14938 s | 2/2 = 100% | both carrier-deferred |
| Non-study rows (git3 plan, git7 kit) | 2 | 2579 s (43.0 min) | 1221-3937 s | 0/2 | both materialized their file |

Deciding numbers:

- **2 of 4 wave-13 landings (50%) are evidenced FIX recoveries; both are test carriers, and both
  quote the same ground.** The ground is the brief's FILES shape, re-measured live on this HEAD
  2026-12-14: `files_of` on the seat-prefixed bullets (`- git32: studies/... (new, only changed
  file)`) returns `['git3', 'only', 'git32']`, on the prose bullet returns `['One']`, and only a
  standalone plain-path entry returns the real path (`superleader/files_disjoint.py` `_clean_entry`
  first-token rule, live call 2026-12-14). A board-side FILES section cannot be changed by any
  repo diff, so a studies-only submission can never clear the outside-FILES check on this brief
  family.
- **Recovery depth split 1/1 on form-change discipline.** git4 changed form at the first FIX and
  landed on round 2 (1 FIX round); git32 resubmitted the identical studies-only form at round 2
  (commit `2c3608c`, quoted in its carrier), drew the same FIX again, and landed its carrier on
  round 3 (2 FIX rounds). Wave-13 therefore contains a fresh in-clone instance of the round-3
  escalator class the fleet already priced: 5/43 outside-FILES events reached round 3, all
  resubmitters (`studies/git20-fix-round-escalation-1214.md`, 2026-12-14).
- **The recovery ceiling is a filing-cohort clock, not the FIX price.** FIX band 12052-14938 s
  (median 13405 s, n=2) vs no-FIX band 1221-3937 s (median 2579 s, n=2), a 5.20x median gap —
  but the bands are filing cohorts (09:19-10:07Z vs 12:22-13:08Z), and inside the FIX band rounds
  do not sort by age: the 2-round row (git32, 12052 s) landed 2886 s before the 1-round row
  (git4, 14938 s). The FIX leg itself is NIC; the closest dated scale is git47's form-change
  FIX->LANDED median 1603 s (n=4, 2026-12-14), cited, not pooled.
- **The hub land window lags the git squashes by ~2 minutes.** Git span 13:28:26-34Z (8 s); hub
  span 13:30:39-46Z (7 s). Per-row squash->hub offset brackets (hub set window minus per-row
  squash): git7 [133, 140] s, git3 [129, 136] s, git32 132 s exact (13:30:44Z), git4 [125, 132] s;
  union [125, 140] s. No single constant lag fits all four tier-B stamps — git32's exact 132 s
  sits 1 s outside git7's 133 s floor — so the two clocks are bracketed, never pooled, and no
  per-row hub LANDED instant is quoted.
- **No wave-13 row was FIXed after landing at this freeze.** Each of the 4 row ids is named by
  exactly one commit in `git log --all` (4/4 count = 1, measured 2026-12-14). The batch is closed
  on the git clock; hub-side FIX notes are NIC.

### Set F — the two FIX recoveries, detail (tier Mq, 2026-12-14)

| Seat · row | Ground (verbatim shape) | Round 1 form | Round 2 form | Landed (M) | Rounds survived | Ceiling filed->squash | Study file |
|---|---|---|---|---|---:|---:|---|
| git4 · `t_261214091936d15d74` | `FIX: changed files outside the brief's FILES: studies/git4-wave3-seat-latency-1214.md [burst_lander round 1]` | study `.md` | **test carrier (form change)** | `13eb48a` 13:28:34Z | 1 | 14938 s | absent (READY-PATCH `:647`) |
| git32 · `t_2612141007408c761b` | round-2 FIX `[burst_lander round 2]` on the same path; "drew the identical FIX again" as round 1 | study `.md` | study `.md` (**identical resubmission**, commit `2c3608c`, NIC) | `e40cbf6` 13:28:32Z | 2 | 12052 s | absent (READY-PATCH `:509`) |

### Context (not pooled): predecessor recovery scales (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| Wave-7 filed->squash, FIX recoveries | 4 | 10616.5 s | 9518-12872 s | git30 wave-7 study |
| Wave-7 recovery share | 15 landings | 4/15 = 26.7% | all round 1 -> 2 | git30 wave-7 study |
| Wave-6 filed->squash, all landings | 13 | 6664 s | 1256-10144 s | git50 wave-6 study |
| Wave-6 filed->squash, test carriers | 8 | 6675 s | 6660-10144 s | git50 wave-6 study |
| FIX->READY (P13 paired trips) | 13 | 1274 s | 308-10262 s | git39 carrier |
| FIX->READY, G1 outside-FILES | 6 | 548 s | 308-10262 s | git39 carrier |
| FIX->re-READY, post-FIX passers | 4 | 911 s | 308-1303 s | git47 carrier |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 carrier |
| Identical-form repeat interval | 5 | 1622 s | — | git47 carrier |
| Round-3 escalators (outside-FILES) | 43 events | 5 reached round 3, all resubmitters | carrier 31/33 = 93.9% vs study-form 0/9 | git20 study |

Wave-13's recovery ceiling (median 13405 s, n=2) is larger than every predecessor leg above
because it includes filing -> round-1 build -> FIX -> recovery build -> sweep, not the FIX leg
alone. The one scale that fits the FIX leg is git47's 1603 s FIX->LANDED (n=4); wave-13 does not
measure it.

## Findings

F1. **Wave-13 recovery is form-driven, and both recoveries are the study-row form.** 2/4 landings
    are evidenced FIX recoveries (git4, git32); both are SL-GOAL study rows whose round-1
    studies-only diff drew the outside-FILES FIX and both landed as test carriers carrying the
    study as STUDY_TEXT; 0/2 non-study landings (git3 plan row, git7 kit-rule row) carries an
    own-row FIX marker (2026-12-14). The recovery path is one delivery-form decision taken twice,
    not two independent repairs.
F2. **Form-change discipline, not luck, set the recovery depth: 1 round vs 2.** git4 changed form
    at the first FIX (round 1 -> carrier round 2); git32 resubmitted the identical studies-only
    file at round 2, drew the identical FIX again, and changed form only at round 3. git32 is a
    fresh in-clone instance of the class the fleet already priced from the outside — 5/43
    outside-FILES events reached round 3, all resubmitters (`studies/git20-fix-round-escalation-1214.md`,
    2026-12-14) — and the wave-13 batch now shows its cost in rounds, not just in rates.
F3. **The ground is unchanged at this freeze.** Live re-measure 2026-12-14 at HEAD `bc4c772`:
    `files_of` on the seat-prefixed FILES bullets returns `['git3', 'only', 'git32']`, on the
    prose bullet `['One']`, and the real path only for a standalone plain-path entry
    (`superleader/files_disjoint.py` `_clean_entry` first-token rule). Four different topics
    (wave-3 latency, wave-4 sweep exit, wave-13 recovery) across 2026-12-14 hit the same parse,
    so the fix is structural, not topical.
F4. **The recovery ceiling is not the FIX price.** FIX recoveries show 12052-14938 s filed->squash
    (median 13405 s, n=2); the no-FIX pair shows 1221-3937 s (median 2579 s, n=2) — 5.20x — but
    the bands track the filing cohort (09:19-10:07Z vs 12:22-13:08Z), and inside the FIX band the
    2-round row landed 2886 s before the 1-round row. Age cannot rank a recovery or price its FIX
    leg; quoting the ceiling as FIX->LANDED overprices the leg by the whole filing->round-1 build.
F5. **Both carrier landings defer the study deliverable.** `studies/git4-wave3-seat-latency-1214.md`
    and `studies/git32-sweep-exit-wave4-1214.md` are absent at the freeze and each carrier keeps an
    `xfail(strict=True)` READY-PATCH pin (`:647` and `:509`, measured 2026-12-14). The git gauge
    landed for all 4 rows; the deliverable gauge is open for the 2 recoveries. A recovery that
    lands a carrier is complete on the commit gauge and open on the file gauge.
F6. **Landed-only honesty, and a hub-lag bracket.** The cohort is 4 landings by construction; FIX
    rows that had not landed by the freeze are invisible on the git clock. Each of the 4 row ids is
    named by exactly one commit (4/4, measured 2026-12-14); 0 branch refs and 0 unreachable
    commits name them, and the quoted round-2 commit `2c3608c` is not in this clone
    (`git cat-file -t` fatal), so no round stamp is reconstructed. The hub window lags git by a
    union bracket of [125, 140] s with a 1 s non-intersection across the tier-B stamps; the two
    clocks are never pooled.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **At the first outside-FILES FIX, change delivery form (test carrier, or get the brief re-filed with a plain path) — never resubmit the identical studies-only form.** Deciding numbers: wave-13 git4 changed form at round 1's FIX and landed on round 2 (1 FIX round); git32 resubmitted the identical form, paid a second FIX and landed on round 3 — a fresh instance of git20's 5/43 round-3 escalator class, all resubmitters (2026-12-14); predecessor form changes 7/7 PASS vs identical repeats 0/8 PASS (git47, 2026-12-14); carrier 31/33 = 93.9% vs study-form 0/9 (git20, 2026-12-14). Falsifiable next wave: a plain-path study row drawing an outside-FILES FIX, or an identical resubmission passing, refutes it. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **File the study briefs with a standalone plain-path FILES entry so `files_of` resolves the allocated `studies/...` path.** Deciding numbers: live re-measure at HEAD `bc4c772` (2026-12-14): seat-prefixed bullets -> `['git3', 'only', 'git32']`, prose -> `['One']`, plain path -> the real path; both wave-13 FIX recoveries drew the ground on the bulleted shape, and no repo-side diff can change a board-side FILES section. | 5 | 5 | 5 | 3 | 5 | 23 |
| 3 | **Quote a recovery as (rounds evidenced, form change, filed->squash ceiling), never as a FIX->LANDED point while hub FIX seconds are NIC.** Deciding numbers: 2/2 recoveries quote `[burst_lander round N]`; `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so the FIX leg is NIC; wave-13 ceiling median 13405 s (n=2) vs git47 FIX->LANDED 1603 s (n=4, 2026-12-14). | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Materialize the study file at landing: a carrier-only land is complete on the commit gauge and open on the file gauge.** Deciding numbers: 2/2 carrier study paths absent and both carriers keep an `xfail(strict=True)` pin at the freeze (2026-12-14); wave-7 was the same shape (4/4 deferred, git30 study). Apply the READY-PATCH (write STUDY_TEXT, drop the pin) in the same sweep as the land, or count the row as deferred, not done. | 4 | 5 | 4 | 3 | 4 | 20 |
| 5 (REJECTED) | **Infer rounds, or rank a recovery, from filed->squash age.** Deciding numbers against: inside the FIX band the 2-round row (12052 s) landed 2886 s before the 1-round row (14938 s); the no-FIX band (1221-3937 s) is a different filing cohort (12:22-13:08Z vs 09:19-10:07Z); wave-7's FIX band (9518-12872 s) overlapped long-lived non-FIX rows (5736-9304 s). Age is a filing-cohort clock, not a FIX price. | 1 | 2 | 5 | 5 | 1 | 14 |
| 6 (REJECTED) | **Read the two no-FIX landings as proof of zero FIX.** Deciding numbers against: 0 own-row markers in git3's and git7's landed diffs is a lower bound, not a count — hub FIX notes are NIC (`notes_of` drops `at`), and git3's plan file was consumed by the Feed (`0277301`, 13:37:52Z) without any round marker either way. The 2/4 recovery share is a lower bound on FIX exposure. | 1 | 2 | 4 | 5 | 2 | 14 |

**Winner: rule 1 first — change form at the first outside-FILES FIX, never resubmit the identical
studies-only form.** Wave-13 is the first in-clone batch where the resubmission path was actually
taken and priced: git32's second round cost one full FIX round on an already-measured ground, and
the row still needed the carrier to land. Rule 1 deletes that round; rule 2 deletes the ground;
rule 3 keeps the next wave's timing honest while hub FIX seconds stay NIC; rule 4 prevents a
carrier land from being read as a materialized study. Rules 5 and 6 are rejected on the numbers
above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, recompute
per landing the evidenced rounds and the form of each submission; rule 1 predicts 0 rows land in
a form identical to a form that already drew a FIX on that row (wave-13 baseline: 1/2 recoveries
resubmitted — git32 — and paid round 3; wave-7 baseline: 0/4 resubmitted, 4/4 changed form and
landed on round 2).

## Limits and unscanned scope

- **Hub FIX/READY seconds are NIC per row.** No board database in this clone; `notes_of` drops
  the event `at` (`burst/supervisor.py:102-106`, re-read 2026-12-14). FIX->re-READY and FIX->LANDED
  point values are therefore NIC for wave-13; the computable legs are filed->squash (D->M) and the
  evidenced round count (Mq). No FIX leg is interpolated.
- **Round-1 and round-2 submissions are not in this clone.** 0 branch refs and 0 unreachable
  commits name any of the four row ids, and the round-2 commit `2c3608c` quoted by git32's carrier
  fails `git cat-file -t` (all measured 2026-12-14). The "round 1 + round 2" count for git32 is
  quoted from the landed carrier text, not reconstructed from commits; round-1's own FIX stamp for
  git32 is quoted as "the same FIX as round 1" (Mq), not read directly.
- **The hub land window is a set window, not per-row stamps.** The brief names
  2026-12-14T13:30:39-46Z for git3, git4, git7 and 13:30:44Z for git32; the squashes span
  13:28:26-34Z. The union offset bracket is [125, 140] s and no constant lag fits all four stamps
  (git32's exact 132 s vs git7's 133 s floor), so no per-row hub LANDED instant is quoted and the
  two clocks are never pooled.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Two landings carry no own-row FIX
  marker; a hub FIX note that did not change the landed form is invisible here. The 0/2 line is a
  lower bound on clean landings and the 2/4 recovery share a lower bound on FIX exposure.
- **Small, selected n.** n=4 landings, n=2 recoveries, one batch, one day. The 50% share, the
  5.20x age gap and the 1-vs-2 round split are counts, not fleet prevalence; no rate here is
  headline-grade alone.
- **The scoped-landed scope is stated, not scanned.** The brief reports scoped landed >= 1745 with
  3 borderline landings at 13:30Z (tier B, probe 2026-12-14); the borderline set is not resolvable
  in-clone, so the wave-13 cohort here is the four named seats and their squashes only.
- **Sibling overlap, bounded.** git3 (`double-landing-wave13-rework`), git4 (`seat-wave13-pace`)
  and git7 (`claimed-to-land-cycle-time-wave13`) own their own angles on this same cohort
  (2026-12-14 brief); this file owns the recovery classification and the deciding rule only, and
  cites those in-flight allocations instead of re-deriving their legs.
- **Blocked rows are cited, not edited.** The brief lists thirteen blocked seats (git1,2,9,10,13,
  14,16,19,21,24,27,40,42 HELP originals) at probe 2026-12-14; this study does not re-judge them
  and does not count them as wave-13 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14, method
within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle405, allocation git32 fix-landed-recovery-wave13): wave-13 seats git3,4,7,32 emptied; hub land window 2026-12-14T13:30:39-46Z with git32 at 13:30:44Z; probe claimed18 todo31 blocked13; scoped landed >=1745 with 3 borderline landings at 13:30Z | 2026-12-14 | data (0d) | Wave-13 row set, hub window, probe, scope |
| S2 | `git log --all` measured this run at HEAD `bc4c772` (committer 2026-12-14T17:08:42Z): four squashes git7 `145de2b` 13:28:26Z, git3 `a9f85f1` 13:28:30Z, git32 `e40cbf6` 13:28:32Z, git4 `13eb48a` 13:28:34Z; ages 1221-14938 s; 4/4 row ids named by exactly one commit; 0 branch refs; `git cat-file -t 2c3608c` fatal; `0277301` deleted git3's plan file at 13:37:52Z | 2026-12-14 | tool (git measurement) | Tier-M landings, ages, forms, closure, gauge |
| S3 | `tests/test_git32_sweep_exit_wave4_1214.py` (row `t_2612141007408c761b`, landed `e40cbf6`): round-2 FIX `[burst_lander round 2]`, submission `2c3608c` "changed only that study file ... drew the identical FIX again"; `files_of` first-token root cause; `xfail(strict=True)` pin `:509` | 2026-12-14 | tool (0d) | FIX recovery git32, rounds, ground, deferred file |
| S4 | `tests/test_git4_wave3_seat_latency_1214.py` (row `t_261214091936d15d74`, landed `13eb48a`): round-1 FIX `[burst_lander round 1]`, round 2 delivered as the READY-PATCH carrier; `xfail(strict=True)` pin `:647` | 2026-12-14 | tool (0d) | FIX recovery git4, round, ground, deferred file |
| S5 | `skills/superleader/references/fleet-health-doctor.md` (git7 row `t_26121413080550ed16`, landed `145de2b`): STUDY note present, 0 `burst_lander` strings, no own-row FIX marker | 2026-12-14 | tool (0d) | No-FIX landing git7 |
| S6 | `docs/next_rows/A-c12-free-is-a-price-not-a-label.md` (git3 row `t_2612141222533cda90`, landed `a9f85f1` +34; deleted by `0277301` 13:37:52Z): plan-queue row, no own-row FIX marker | 2026-12-14 | tool (0d) | No-FIX landing git3, downstream gauge |
| S7 | `superleader/files_disjoint.py` `_clean_entry` first-token rule; live re-measure 2026-12-14 at HEAD `bc4c772`: seat-prefixed bullets -> `['git3', 'only', 'git32']`, prose bullet -> `['One']`, plain path -> real path | 2026-12-14 | tool (0d) | Shared FIX ground, rule-2 input |
| S8 | `studies/git20-fix-round-escalation-1214.md` (2026-12-14): carrier form 31/33 = 93.9% vs study-form resubmissions 0/9 (95% upper 33.3%); 5/43 outside-FILES events reached round 3, all resubmitters | 2026-12-14 | tool (0d) | Escalation scale, resubmission cost |
| S9 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS; FIX->re-READY 911 s (n=4); FIX->LANDED 1603 s (n=4); repeat interval 1622 s (n=5) | 2026-12-14 | method | Form-change split, FIX-leg scale |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13); G1-quoted outside-FILES 548 s (n=6); G7 1597.5 s (n=4) | 2026-12-14 | method | FIX-leg scale |
| S11 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 recoveries, all round 1 -> 2, ceiling 9518-12872 s (median 10616.5 s); hub-lag bracket [141, 222] s there | 2026-12-14 | tool (0d) | Predecessor recovery contrast |
| S12 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): filed->squash median 6664 s (n=13); carriers 6675 s (n=8); study form 1484 s (n=5); 8/13 rounds evidenced | 2026-12-14 | tool (0d) | Predecessor cohort scale |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), re-read 2026-12-14 | 2026-12-09 to 2026-12-14 | tool | NIC boundary |

Dated tally: S1-S13 = 13 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave13-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave13-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave13-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: the committed diff is only `studies/git32-fix-landed-recovery-wave13-1214.md`, staged by
explicit path; the pre-existing harness `opencode.json` edit is not mine, is not restored and is
never staged.

## FILES

studies/git32-fix-landed-recovery-wave13-1214.md (new, this file only)