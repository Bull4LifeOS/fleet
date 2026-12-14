# git4 fix-to-landed-wave38 1214: FIX->READY->LANDED paths on the wave-38 cohort (5 landings, 21:13Z sweep; 1/5 rows opened a FIX leg, median ceiling 7524 s)

Study date: 2026-12-14

Slug: `git4-fix-to-landed-wave38-1214` · Seat: git4 · This row: `t_261214212144565908`
(SL-GOAL fill5 cycle449; row-id decode filed 2026-12-14T21:21:44Z, tier D) · Scope: of the five rows
that landed git in the wave-38 sweep at 2026-12-14T21:13:37-49Z (tier M) and emptied the five seats
git1, git2, git3, git4, git10 (brief hub land window 2026-12-14T21:16:10-20Z, tier B; proofs PASS),
what FIX->READY->LANDED path did each row take — did a FIX leg open at all, which legs are
computable in-clone while hub seconds are not, what is the ground of the one evidenced FIX, and
which single rule keeps a lead from inventing the middle legs while quoting the ceiling honestly?

Gap-only against the in-flight and landed siblings: git46 (`fix-to-landed-wave7`,
`studies/git46-fix-to-landed-wave7-1214.md`) owns the wave-7 leg decomposition and the four-state
leg model; git50 (`fix-to-landed-wave7b`, `studies/git50-fix-to-landed-wave7b-1214.md`) owns the
wave-7 second cohort's zero-FIX path; git29 (`fix-to-landed-wave20`,
`studies/git29-fix-to-landed-wave20-1214.md`) owns the same question on the wave-20b five-row
second pass; git30 owns recovery classification. The four other fill5-cycle449 seats — git1
double-landing-wave38-rework, git2 refill-claim-latency-wave38, git3 seat-wave38-pace, git10
help-escape-resolution-rate-wave38 — are in flight at this freeze and cited, not duplicated. This
file owns wave-38's own path decomposition: which of its five rows opened the leg, the ground and
recovery form of that one, and the honest quote for the other four.

FILES: studies/git4-fix-to-landed-wave38-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git4-fix-to-landed-wave38-1214.md` answering the fill5
  cycle449 git4 allocation: FIX->READY->LANDED paths wave-38. Done-when: question; method (row
  sets + time fields, bands); results table (n + medians/rates); ranked recipe with deciding
  numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file in the
  committed diff.
- **BEST:** Extend, do not rebuild. The four-state leg model (`READY-r1` -> FIX -> re-READY-r2 ->
  LANDED with `filed->LANDED` as the measurable ceiling), the tier discipline (M/D/B/Mq/NIC), the
  own-row FIX-marker scan and the "middle legs are NIC" boundary come from
  `studies/git46-fix-to-landed-wave7-1214.md` and `studies/git50-fix-to-landed-wave7b-1214.md`
  (both 2026-12-14); the `notes_of` NIC boundary (`burst/supervisor.py:102-106`), the hub-window
  bracket method and the "board age is queue age" rule come from
  `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14); the dated FIX-leg scales come
  from `tests/test_git39_fix_to_ready_cycle_time_1214.py` and
  `tests/test_git47_post_fix_ready_quality_1214.py` (both 2026-12-14). Gaps only this file fills:
  (1) wave-38 is the first cohort where a **kit-form** row draws an evidenced outside-FILES FIX
  and recovers with the form unchanged and the diff narrowed — wave-7's four recoveries all
  changed form; (2) the batch FIX rate is measured here per form with both denominators stated;
  (3) the sweep->hub offset bracket is recomputed for wave-38 and paired against the in-order
  reading.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `606b1c1` (committer
  2026-12-14T21:29:23Z, tier M) with stdlib `datetime` and `git log`: the five wave-38 squashes
  03df352/edd0755/2dfc7c6/5a2961e/2d36206 at 21:13:37-49Z; row-id first-12-digit filed decodes
  (tier D); naming-commit closure per row id (`git log --all --grep=<row id> | wc -l`) and
  diff stats per squash; own-row FIX evidence as a line-level scan of the five landed payloads
  (grep `FIX`/`burst_lander`) classified marker vs subject/context/method; the two kit rows' own
  STUDY notes read verbatim from their landed files (tier Mq). Per-row hub READY/FIX/LANDED
  seconds are NIC: `notes_of` drops the event `at` and no board export is committed
  (`git log --all` shows no `*.jsonl`/`*.sqlite*` row log, re-measured 2026-12-14). The five
  rows' `burst/<row>` branch refs do not survive in this clone (170 `burst/*` refs exist, none of
  the five; only this row's own `burst/t_261214212144565908`), so round-1 READY commits are NIC
  too.
- **PLAN:** (1) fix the wave-38 cohort from git (tier M) and the brief (tier B), one commit per
  row id; (2) decode filed stamps and compute filed->squash ages and the sweep->hub offset
  bracket; (3) scan the five landed payloads for own-row FIX markers with line-level
  classification and read the two kit STUDY notes verbatim; (4) price ground and recovery form
  per evidenced FIX against the cited wave-7 series; (5) score the ranked recipe with deciding
  numbers; (6) state limits/unscanned scope; (7) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results tables with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated; freshness exit 0; only
  this file in the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO door; that path
does not exist in this clone (`tools/` holds `study_freshness_check.py` only, re-verified
2026-12-14 — the same absence recorded in the landed carriers, e.g.
`skills/superleader/references/delegation-briefs.md:5`, 2026-12-14). The house substitute used
here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the
freshness tool; no door pass is claimed.

## Question

For the wave-38 cohort — the five rows of the 2026-12-14T21:13:37-49Z git sweep (hub land window
21:16:10-20Z, brief, tier B) that emptied seats git1, git2, git3, git4, git10 — what
FIX->READY->LANDED path did each row take: which rows opened a FIX leg at all, what are the
computable legs when hub READY/FIX/LANDED seconds are not in this clone, what is the ground of
the one evidenced FIX and how did that row recover, and what should a lead quote instead of
reconstructing the middle legs?

One-line answer: **1 of 5 wave-38 rows opened a FIX leg — git1's kit row quotes the round-1
lander FIX ("a change outside this brief's FILES", the stray GATES.md) inside its landed STUDY
note and answered it by landing the allocated file alone, form unchanged and diff narrowed (tier
Mq, 2026-12-14); the other four are one-collapsed-leg first-tries (0 own-row FIX markers on a
line-level scan, 1 naming commit each). READY/FIX/LANDED seconds are NIC per row, so the
computable path is filed (D) -> squash (M), 5534-9251 s, median 7524 s (n=5), plus the sweep->hub
offset bracket [141, 163] s (in-order reading 151-153 s); the FIX->re-READY and re-READY->LANDED
legs are cited at their dated scales (git39 548 s, n=6; git47 911 s / 732 s / 1603 s, n=4 each),
never interpolated. DECIDED: quote wave-38 as marker + ceiling + bracket — the one FIX marker
verbatim with its round stamp, filed->squash as the ceiling, the sweep->hub bracket — and never
as an invented three-leg decomposition (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `606b1c1` (committer 2026-12-14T21:29:23Z), the newest commit in
  `git log --all` when this file's numbers were read. The fleet is live; later commits are
  context, never re-read into a table below.
- **Set W38 — the wave-38 landed cohort (tier M + D, n=5 rows, 2026-12-14).** The five first-parent
  squashes in the 21:13Z sweep, one per emptied seat, matching the brief's zero-open list
  (git1,2,3,4,10): git3 `03df352` 21:13:37Z (row `t_2612141933265891fb`, study `.md` +176), git2
  `edd0755` 21:13:40Z (`t_26121419412680cdec`, study `.md` +261), git4 `2dfc7c6` 21:13:43Z
  (`t_261214183932e1e93b`, kit diff `skills/superleader/references/delegation-briefs.md` 8+/8-),
  git1 `5a2961e` 21:13:46Z (`t_261214190822a4d2c9`, kit diff
  `skills/superleader/references/cost-routing.md` 6+/6-), git10 `2d36206` 21:13:49Z
  (`t_261214185629c6aef7`, study `.md` +116). Time fields: `t(filed)` = row-id first-12-digit
  decode (YYMMDDHHMMSS UTC, tier D, method `tests/test_fill23_claim_to_land_1210.py:140-149`);
  `t(squash)` = committer clock (tier M); `age` = squash - filed; `t(FIX)`, `t(re-READY)`,
  `t(hub LANDED)` are NIC (below). The hub land window 2026-12-14T21:16:10-20Z and the probe
  readings (claimed17/todo29/blocked15; doubles git9,10,13,14,16,19,21,24,27,34,40,41,42;
  zero-open git1,2,3,4,10; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped
  landed >=1836, 5 new since 21:13:28Z) are tier B from this row's brief, minute-level, never
  pooled with git clocks.
- **Set F — own-row FIX marker scan (tier M + Mq, n=5, 2026-12-14).** For each of the five landed
  payloads: `grep -n FIX` and `grep -c burst_lander`, then a line-level classification of every
  hit as own-row send-back (a `FIX: ... [burst_lander round N]` or `## FIX answer` attached to
  this row) vs subject/context/method/ownership. For the two kit rows the landed STUDY note
  itself is read verbatim (`skills/superleader/references/cost-routing.md:1-8` and
  `skills/superleader/references/delegation-briefs.md:1-8`, landed in `5a2961e` and `2dfc7c6`,
  2026-12-14); both notes are the row's own FIRST-GO record and quote FIX state only where it
  occurred.
- **Set N — closure (tier M, n=5, 2026-12-14).** `git log --all --oneline --grep=<row id> | wc -l`
  per row id: a count > 1 would be a re-land or a post-land FIX naming the row; the five rows'
  `burst/<row>` branch refs (which would carry a round-1 READY commit) do not exist in this clone,
  so closure is the only in-clone FIX falsifier and it is green 5/5.
- **Set C — dated context, cited never pooled (tier Mq/method, all 2026-12-14).** Wave-7 first
  cohort: 4/7 rows evidenced FIX, all four recovered on round 2 by a form change
  (`studies/git30-fix-landed-recovery-wave7-1214.md`, `studies/git46-fix-to-landed-wave7-1214.md`);
  wave-7 second cohort: 0/8 own-row markers, median 1437 s
  (`studies/git50-fix-to-landed-wave7b-1214.md`); wave-20b: 0/5 own-row markers on its five
  second-pass landings (`studies/git29-fix-to-landed-wave20-1214.md`). Dated leg scales: FIX->READY
  P13 median 1274 s (n=13), outside-FILES band 548 s (n=6), main-conflict band 1597.5 s (n=4)
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`); FIX->re-READY 911 s, re-READY->LANDED 732 s,
  FIX->LANDED 1603 s (n=4 each), identical-form repeats 1622 s (n=5), form changes 7/7 PASS vs
  identical repeats 0/8 PASS (`tests/test_git47_post_fix_ready_quality_1214.py`). Prior
  sweep->hub brackets:
  [144, 156] s at wave-31, [136, 212] s at wave-8, 139-181 s wave-5, 159 s wave-6, 175-188 s
  wave-7.
- **Bands.** Delivery form (study `.md` vs kit skill diff); own-row FIX marker (present vs
  none-evidenced); naming-commit closure (1 vs >1); board-age band (fresh <= 60 min vs carried
  > 60 min); hub offset pairing (full bracket vs in-order). Every rate states its denominator;
  a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W38 — the five wave-38 rows, in sweep order (tier D filed / tier M squash / tier B hub)

| # | Seat · row | Form (payload) | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Own-row FIX marker | Naming commits |
|---:|---|---|---|---|---:|---|---:|
| 1 | git3 · `t_2612141933265891fb` | study `.md` (+176) | 19:33:26Z | `03df352` 21:13:37Z | 6011 s (100.2 min) | none (0 FIX mentions) | 1 |
| 2 | git2 · `t_26121419412680cdec` | study `.md` (+261) | 19:41:26Z | `edd0755` 21:13:40Z | 5534 s (92.2 min) | none (1 FIX mention: sibling-ownership line) | 1 |
| 3 | git4 · `t_261214183932e1e93b` | kit diff `delegation-briefs.md` (8+/8-) | 18:39:32Z | `2dfc7c6` 21:13:43Z | 9251 s (154.2 min) | none (note records no FIX) | 1 |
| 4 | git1 · `t_261214190822a4d2c9` | kit diff `cost-routing.md` (6+/6-) | 19:08:22Z | `5a2961e` 21:13:46Z | 7524 s (125.4 min) | **yes — round-1 lander FIX quoted in the landed STUDY note** | 1 |
| 5 | git10 · `t_261214185629c6aef7` | study `.md` (+116) | 18:56:29Z | `2d36206` 21:13:49Z | 8240 s (137.3 min) | none (0 FIX mentions) | 1 |

- **Line-level scan (Set F, 2026-12-14):** every FIX-word hit in the four clean payloads is
  subject, context, method or ownership — git2 line 211 (sibling cycle439 topics), git3 lines
  13/34/41/94/101-106/113-115/118/125/128 (method + the wave-31 series incl. git34's rescue),
  git10 zero hits, git4's note zero hits. Zero hits match the own-row shape (`FIX: ... [burst_lander
  round N]` or `## FIX answer`); `grep -c burst_lander` = 0 in all five payloads.
- **The one evidenced marker, quoted verbatim (tier Mq, `cost-routing.md:2`, landed `5a2961e`):**
  "STUDY note (FIRST-GO, round 54, row t_261214190822a4d2c9, ...): verify rule 14 (the C12
  free-model-price rule) complete in place; the round-1 lander FIX, a change outside this brief's
  FILES, is answered by landing this file alone" — and line 5: "the round-1 FIX file (GATES.md)
  is absent from this branch, so the diff to base is this file only." The round-1 stray file is
  gone from the branch: `git ls-files` holds no `GATES.md` and the only `GATES.md` touch in
  `git log --all` is the 2026-12-09 salvage `fc3f444` for an unrelated row
  (`t_26120909460247538d`). git4's own landed note
  (`delegation-briefs.md:2-7`, `2dfc7c6`) records no FIX and no round stamp — first-try
  evidenced, tier Mq.
- **Closure (Set N, tier M):** 5/5 row ids named by exactly one commit at HEAD `606b1c1` — no
  re-land, no post-land FIX naming any wave-38 row on the git clock. The `burst/<row>` branch
  refs of the five rows are pruned after landing (170 `burst/*` refs exist at the freeze; none of
  the five; only this row's own `burst/t_261214212144565908`), so round-1 READY commits are NIC.

### Summary bands (n + medians/rates; recomputed 2026-12-14 at `606b1c1`)

| Band | n | Median age filed->squash | Range | Own-row FIX evidenced | Study file/kit diff materialized | Naming commits |
|---|---:|---:|---|---:|---|---:|
| **Wave-38 cohort (all five)** | **5** | **7524 s (125.4 min)** | **5534-9251 s** | **1/5 = 20%** | 5/5 | **5/5 = 1 each** |
| Study-form rows (git3, git2, git10) | 3 | 6011 s (100.2 min) | 5534-6011 s | **0/3 = 0%** | 3/3 | 3/3 |
| Kit-form rows (git4, git1) | 2 | 8387.5 s (139.8 min) | 7524-9251 s | **1/2 = 50%** | 2/2 | 2/2 |
| Carried rows (> 60 min board age) | 5 | 7524 s | 5534-9251 s | 1/5 | 5/5 | 5/5 |
| Fresh rows (<= 60 min) | 0 | — | — | — | — | — |

Deciding numbers:

- **The computable path is one collapsed leg for 4/5 rows and a marker-plus-ceiling for the
  fifth.** filed (D) -> squash (M): 5534-9251 s, median 7524 s (n=5); the five squashes span 12 s
  (21:13:37-49Z, inter-commit gaps 3,3,3,3 s) inside the brief's 10 s hub window
  (21:16:10-20Z). READY-r1 -> FIX -> re-READY-r2 -> LANDED middle legs are NIC for 5/5 (hub
  seconds; `notes_of` drops `at`, `burst/supervisor.py:102-106`, re-read 2026-12-14), and for
  git1's row they cannot even be bounded from this clone because the row's round-1 branch is
  pruned.
- **The sweep->hub offset bracket is [141, 163] s** (hub window 21:16:10-20Z minus git squashes
  21:13:37-49Z; measured: min = 21:16:10Z - 21:13:49Z = 141 s, max = 21:16:20Z - 21:13:37Z =
  163 s). The in-order pairing (hub order = sweep order) reads 151-153 s (153/152.5/152/151.5/151
  for git3/git2/git4/git1/git10) — an assumption, never quoted as a per-row point (committer
  order is never hub order, `studies/git2-refill-claim-latency-wave32-1214.md` citing
  `studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14). The bracket sits inside the
  prior-wave brackets ([136, 212] s wave-8; [144, 156] s wave-31; 139-181/159/175-188 s).
- **filed -> hub LANDED (D->B, two clocks, the honest ceiling per row):** git3 6174 s, git2 5694 s,
  git4 9408 s, git1 7678 s, git10 8391 s (median 7678 s, n=5). These are queue ages plus the
  relay offset, never seat cycle times.
- **The wave-38 FIX ground is a genuine stray file, not the brief-parser false positive.** git1's
  round-1 diff changed `GATES.md`, a path this brief's FILES did not name (the note says so and
  the file is absent from the branch). Wave-7's four recoveries drew the same FIX text on the
  opposite ground: `files_of` on a prose/seat-shaped brief FILES returns `['One']`/`['gitN']`
  (first-token cleaning, `superleader/files_disjoint.py`), so the *allocated* study file itself
  read as outside-FILES (re-measured in the carriers, 2026-12-14). Same FIX sentence, two grounds.
- **The recovery form follows the ground.** Wave-7's four parser-ground rows all recovered by
  changing form (study -> test carrier, 4/4 passed round 2; identical-form repeats 0/8 PASS at
  median interval 1622 s, n=5, git47). git1's wave-38 row recovered with the **form unchanged and
  the diff narrowed** — "answered by landing this file alone" (tier Mq) — and landed. The
  difference is the ground: a stray file is deleted, a parser false positive cannot be, so the
  delivery form must change.
- **The batch FIX rate by form, with both denominators:** study-form 0/3, kit-form 1/2 (n=5 — a
  count per band, not a fleet rate). Across the dated series the study form never opens the leg
  in-clone: wave-7 batch 0/11 study+plan landings vs 4/4 carriers; wave-7 second cohort 0/8;
  wave-20b 0/5; wave-38 0/3. Kit-form rows do open it (wave-7's carriers were test/kit carriers;
  wave-38 git1 1/2).

### Context (tier Mq/method, cited, never pooled with wave-38 brackets)

| Cohort / measure (all 2026-12-14 unless dated) | n | Rows with evidenced FIX leg | Median leg / age | Source |
|---|---:|---|---:|---|
| Wave-38 (this file) | 5 | **1/5 (kit 1/2, study 0/3)** | ceiling median 7524 s | Set W38 |
| Wave-31 drain block | 17 | 0/16 batch rows (1 rescue with a round-3 FIX) | board age median 11605.5 s | `studies/git3-double-landing-wave31-rework-1214.md` |
| Wave-32 drain train | 8 | 0/8 in-cohort | median 6263 s | `studies/git2-refill-claim-latency-wave32-1214.md` |
| Wave-7 first cohort | 7 | 4/7 (57.1%) | ceiling median 10616 s | `studies/git46-fix-to-landed-wave7-1214.md` |
| Wave-7 second cohort | 8 | 0/8 (0%) | filed->squash median 1437 s | `studies/git50-fix-to-landed-wave7b-1214.md` |
| Wave-20b five-row second pass | 5 | 0/5 in-cohort | 37 s-194.6 min | `studies/git29-fix-to-landed-wave20-1214.md` |
| FIX->READY, all paired trips | 13 | median 1274 s (308-10262) | — | `tests/test_git39_fix_to_ready_cycle_time_1214.py` |
| FIX->READY, outside-FILES band | 6 | median 548 s (308-10262) | — | same |
| FIX->READY, main-conflict band | 4 | median 1597.5 s (1241-2064) | — | same |
| FIX->re-READY / re-READY->LANDED / FIX->LANDED | 4 each | 911 s / 732 s / 1603 s | — | `tests/test_git47_post_fix_ready_quality_1214.py` |
| Identical-form repeat interval | 5 | median 1622 s (repeats 0/8 PASS) | — | same |

## Findings

F1. **Wave-38 opened exactly one FIX leg, and it is a marker, not a measurability.** git1's row
    (`t_261214190822a4d2c9`) quotes the round-1 lander FIX in its landed STUDY note
    (`cost-routing.md:2,5`, tier Mq, 2026-12-14): a change outside the brief's FILES, the stray
    `GATES.md`, answered by landing the allocated file alone. The other four rows carry zero
    own-row markers on a line-level scan of their landed payloads (every FIX-word hit classified
    subject/context/method/ownership; `grep -c burst_lander` = 0 in all five). Batch rate 1/5 =
    20% — a count on n=5, quoted per form (study 0/3, kit 1/2), never as a fleet prevalence.
F2. **The middle legs are NIC for 5/5, and for the FIXed row they are not even boundable.**
    Hub READY/FIX/LANDED seconds are not in this clone (`notes_of` drops the event `at`,
    `burst/supervisor.py:102-106`, re-read 2026-12-14), and the five rows' `burst/<row>` branch
    refs are pruned after landing (170 refs, none of the five), so git1's round-1 READY commit —
    the only clock that could bound FIX->re-READY — is NIC. The dated scales exist only in
    predecessor cohorts: 548 s for the outside-FILES band (n=6) and 911 s pass-band FIX->READY
    (n=4) — cited, never pooled with wave-38 brackets.
F3. **The ground split is the finding: same FIX sentence, two grounds, two recoveries.** The
    wave-7 four drew "changed files outside the brief's FILES" on a brief-parser false positive
    (`files_of` prose/seat -> `['One']`/`['gitN']`) and all four recovered by a form change
    (identical repeats 0/8 PASS, median interval 1622 s, n=5); wave-38's git1 drew it on a genuine
    stray file (`GATES.md`, now absent from the branch) and recovered with the form unchanged,
    the diff narrowed — and landed. A lead pricing a recovery must read the ground first: delete
    a stray file when there is one; change the delivery form when there is not.
F4. **The computable path is filed (D) -> squash (M): 5534-9251 s, median 7524 s (n=5), plus the
    sweep->hub bracket [141, 163] s (in-order 151-153 s).** All five rows are carried (> 60 min
    board age; 0 fresh), so filed->hub totals 5694-9408 s (median 7678 s, D->B) are queue ages
    plus relay — quoting them as seat cycle time would misread 1.6-2.6 h of queue as row speed
    (the wave-31 rule, cited 2026-12-14).
F5. **The cohort is closed on the git clock: 5/5 naming commits, 1 each.** No re-land, no
    double, no post-land FIX naming a wave-38 row at HEAD `606b1c1` (2026-12-14). The zero-FIX
    rates for the four clean rows are lower bounds — a hub-side FIX that changed no visible form
    would leave no landed marker (the same censoring caveat git30 and the wave-7b study record,
    2026-12-14) — and the naming-commit gauge is the only in-clone falsifier.
F6. **Blocked debt survives the drain.** Three of the five emptied seats (git1, git2, git10) are
    in the brief's blocked-15 set while holding wave-38 landings (tier B, 2026-12-14): free but
    not clean, the wave-8 line repeated. The HELP originals are cited, not edited, not counted as
    wave-38 rows.
F7. **A sixth commit inside the measurement window is not wave-38.** git41's fill23-cycle396 row
    (`t_261214121357522275`) landed `606b1c1` 21:29:23Z — 9 m 03 s after the hub window closed
    and after this row was filed (21:21:44Z, tier D) — a 33326 s carried row draining late. It is
    context for the freeze, not cohort; no wave-38 number above reads it.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Quote a wave-38-shaped recovery as marker + ceiling + bracket — the own-row FIX marker verbatim with its round stamp (tier Mq), filed->squash as the ceiling, the sweep->hub offset bracket — and never as an invented FIX->re-READY->LANDED decomposition while hub seconds are NIC.** Deciding numbers: wave-38 1/5 evidenced (git1 `cost-routing.md:2,5`), 5/5 single naming commits, middle legs NIC 5/5 (`notes_of`, `burst/supervisor.py:102-106`); ceiling 5534-9251 s median 7524 s (n=5); bracket [141, 163] s, in-order 151-153 s; the dated leg scales exist only in predecessors (git39 548 s n=6 outside-FILES, 911 s n=4; git47 732 s / 1603 s n=4). Falsifiable next wave: a quoted FIX->READY point for a wave-38 row with no READY at/sha quoted for that row, or a wave whose offset bracket falls outside [136, 212] s, refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Read the FIX ground before pricing the recovery: a stray-file outside-FILES FIX recovers by deleting the stray file and landing the allocated file alone (form unchanged); a brief-parse outside-FILES FIX recovers only by a delivery-form change.** Deciding numbers: wave-38 git1 1/1 on the stray-file ground (`GATES.md` absent from the branch, landed `5a2961e`); wave-7 4/4 on the parser ground (`files_of` -> `['One']`/`['gitN']`, re-measured 2026-12-14) with identical-form repeats 0/8 PASS at median interval 1622 s (n=5, git47). One ground check (did round 1 add a path FILES did not name?) decides which recovery to run; it costs nothing and deletes a wasted identical resubmit. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Read the batch FIX rate by delivery form with both denominators stated; never quote a pooled wave rate.** Deciding numbers: wave-38 study 0/3 vs kit 1/2 (n=5, counts); wave-7 batch 0/11 study+plan vs 4/4 carriers; wave-7 second cohort 0/8; wave-20b 0/5; wave-38 0/3 — the study form has never once opened an in-clone-evidenced leg in the dated series, while kit/carrier forms carry every evidenced FIX. A pooled 1/5 (20%) would misprice both bands by up to 3x on small n. | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Keep the naming-commit closure check before quoting a clean rate, and quote clean rows as "no marker in landed content" — a lower bound.** Deciding numbers: 5/5 row ids named by exactly one commit at `606b1c1` (2026-12-14); a post-land FIX or re-land would appear as a second naming commit; hub-side FIXs that changed no visible form leave no marker (the git30/git50 wave-7b censoring caveat, 2026-12-14); the `burst/<row>` branch refs of landed rows are pruned, so the branch clock is NIC for every cohort, not just this one. | 4 | 5 | 5 | 4 | 3 | **21** |
| 5 (REJECTED) | **Infer FIX seconds from the row's board age or from the sweep span.** Deciding numbers against: the five ages are queue ages by construction (all carried, 5534-9251 s, filings 18:39-19:41Z vs one 12 s sweep); across the dated series the FIXed band (wave-7 first cohort 9518-12872 s) abuts the clean carried band (wave-7 non-carriers 5736-9304 s) with no separating gap, and wave-31 landed a round-3 rescue after a 33816 s HELP hold whose gap is the hold, not the FIX. The sweep span is the lander's pass (3 s inter-commit), not a row's rework. | 1 | 2 | 5 | 4 | 1 | **13** |

**Winner: rule 1 — quote the marker, the ceiling and the bracket; never the invented legs.** It is
the only rule that is decidable today from wave-38's own records: the one FIX is quotable as a
quoted marker with its round stamp (tier Mq), the ceiling as 5534-9251 s median 7524 s (n=5,
D->M), and the relay offset as [141, 163] s; every other reading either invents a leg the clone
does not hold (rule 5's rejection and any FIX->READY point) or prices the wrong band (a pooled
rate). Rule 2 is the fallback once a FIX is already on a row and chooses the recovery by ground;
rule 3 keeps the form split honest; rule 4 keeps the clean rate a lower bound with its falsifier.

## Limits and unscanned scope

- **Hub READY/FIX/LANDED seconds are NIC per row.** No board database in this clone;
  `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read 2026-12-14) and no row
  log is committed (`git log --all` shows no `*.jsonl`/`*.sqlite*` board export, re-measured
  2026-12-14). FIX->re-READY and re-READY->LANDED are NIC for 5/5 wave-38 rows; this file quotes
  brackets, markers and dated predecessor scales, never interpolated legs.
- **The round-1 clock is NIC even for the FIXed row.** The five rows' `burst/<row>` branch refs
  are pruned after landing (170 `burst/*` refs at the freeze, none of the five; only this row's
  own `burst/t_261214212144565908` survives), so git1's round-1 READY commit — the only in-clone
  clock that could bound FIX->re-READY — does not exist here. "1/5 FIX-evidenced" and the four
  clean rows are lower bounds: a hub-side FIX whose answer changed nothing visible leaves no
  landed marker (the censoring caveat shared with git30's Set N and the wave-7b study, 2026-12-14).
- **The hub window is a batch window, not per-row stamps.** 21:16:10-20Z (10 s span, five flips)
  brackets the offset at [141, 163] s; the in-order 151-153 s reading assumes hub order = sweep
  order and is never quoted as a per-row point (committer order is never hub order,
  `studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).
- **Small, single-day n.** n=5 rows, one sweep, one day; 20% (1/5), 0/3 and 1/2 are counts, not
  fleet rates; the cross-wave form split (n=5/7/8/11 rows) is a form-discipline reading, not a
  causal estimate.
- **Sibling overlap, bounded.** git46 owns the wave-7 leg model; git50 the wave-7 second cohort;
  git29 the wave-20b five-row pass; git30 the recovery classification; the four in-flight
  fill5-cycle449 siblings (git1 double-landing, git2 refill claim latency, git3 seat pace, git10
  help-escape) own their wave-38 angles — cited where they touch this question, not duplicated.
  The blocked-15/14-seat HELP originals (git1,2,9,10,13,14,16,19,21,24,27,34,40,42, tier B) are
  cited, never edited, never counted as wave-38 landings.
- **Wave-numbering collision, stated.** Twenty-three `studies/*wave38*-1212.md` files (e.g.
  `studies/git3-wave38-landing-1212.md`, row `t_261212054905446b27`, cycle146, 2026-12-12) study
  a prior epoch's wave-38 cohort; the wave counter restarted between 2026-12-12 and 2026-12-14
  (W1 is dated 2026-12-12; W31/W32 are 2026-12-14T19:14Z/19:29Z). This file's wave-38 is the
  2026-12-14T21:13Z sweep per this row's brief; none of the 1212 numbers is pooled here.
- **Unscanned:** per-row hub event ids and the wave-38 rows' claim/SEEN instants (NIC); the
  engine's FILES parse actually applied by the lander for these five briefs (hub-side; the ground
  split is read from the row's own note, not from the lander's check); the 1836+ scoped landed
  rows (cited, not re-counted); post-freeze commits (the fleet is live at `606b1c1`
  21:29:23Z; a later sweep changes nothing above because all five cohort rows already have their
  one naming commit).
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill5 cycle449, allocation git4 fix-to-landed-wave38): wave-38 hub land window 2026-12-14T21:16:10-20Z, 5 rows (git1,2,3,4,10, proofs PASS); probe claimed17/todo29/blocked15; doubles git9,10,13,14,16,19,21,24,27,34,40,41,42; zero-open git1,2,3,4,10; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1836 (5 new since 21:13:28Z) | 2026-12-14 | data (0d) | Row set, hub window, probe mix, blocked set |
| S2 | `git log` measured this run at freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z): the five wave-38 squashes `03df352` 21:13:37Z, `edd0755` 21:13:40Z, `2dfc7c6` 21:13:43Z, `5a2961e` 21:13:46Z, `2d36206` 21:13:49Z (3 s gaps, 12 s span); diff stats 176/261/8+8-/6+6-/116; `git log --all --grep=<row id>` = 1 naming commit for 5/5 row ids; `git ls-files` holds no `GATES.md`; 170 `burst/*` refs, none of the five cohort rows; git41 `606b1c1` 21:29:23Z as the non-cohort neighbor | 2026-12-14 | tool (git measurement) | Tier-M squashes, ages, closure, branch-pruning |
| S3 | Row-id decodes (first 12 digits, YYMMDDHHMMSS UTC) computed this run: `t_2612141933265891fb` 19:33:26Z; `t_26121419412680cdec` 19:41:26Z; `t_261214183932e1e93b` 18:39:32Z; `t_261214190822a4d2c9` 19:08:22Z; `t_261214185629c6aef7` 18:56:29Z; this row `t_261214212144565908` 21:21:44Z; git41's `t_261214121357522275` 12:13:57Z | 2026-12-14 | tool (git measurement) | Tier-D filed times, ages, ceilings |
| S4 | `skills/superleader/references/cost-routing.md:1-8` (landed in `5a2961e`, 2026-12-14): git1 row's FIRST-GO note — round 54; "the round-1 lander FIX, a change outside this brief's FILES, is answered by landing this file alone"; "the round-1 FIX file (GATES.md) is absent from this branch"; suite `5727 passed, 4 skipped, 409 xfailed` | 2026-12-14 | tool (landed content, Mq) | The one evidenced FIX marker, its ground and recovery form |
| S5 | `skills/superleader/references/delegation-briefs.md:1-8` (landed in `2dfc7c6`, 2026-12-14): git4 row's FIRST-GO note — no FIX quoted, no round stamp; rule 15 reworded in place; baseline suite `5721 passed, 4 skipped, 408 xfailed` before the edit | 2026-12-14 | tool (landed content, Mq) | First-try evidence for the own-seat row |
| S6 | Own-row FIX scan of the five landed payloads (replication: `grep -n FIX`, `grep -c burst_lander`, line-level classification, 2026-12-14): 1 own-row marker (git1, via S4), 0 in the others; hits classified git2 line 211, git3 method/series lines, git10 zero | 2026-12-14 | tool (git measurement) | Set F, the 1/5 rate and the censoring basis |
| S7 | `studies/git46-fix-to-landed-wave7-1214.md` (row `t_2612141214002419f6`, 2026-12-14): the four-state leg model (READY-r1 -> FIX -> re-READY-r2 -> LANDED), middle legs NIC 4/4, ceiling median 10616 s (n=4) | 2026-12-14 | method | Leg model reused, wave-7 contrast |
| S8 | `studies/git50-fix-to-landed-wave7b-1214.md` (row `t_261214113449509e6b`, 2026-12-14): wave-7 second cohort 0/8 own-row markers, median 1437 s (n=8); batch split 0/11 study+plan vs 4/4 carriers; `files_of` prose/seat ground | 2026-12-14 | method | Cross-wave form split, zero-FIX quote form |
| S9 | `studies/git29-fix-to-landed-wave20-1214.md` (row `t_261214145109d1f6ae`, 2026-12-14): same-slug predecessor on a five-row wave; 0/5 own-row markers; leg model reuse | 2026-12-14 | method | Slug-family precedent, wave-20b contrast |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (row `t_2612140824084825e8`, 2026-12-14): FIX->READY P13 median 1274 s (n=13, 308-10262); outside-FILES band 548 s (n=6); main-conflict band 1597.5 s (n=4) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (row `t_261214082411669e94`, 2026-12-14): FIX->re-READY 911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 1622 s (n=5); form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | method | Dated leg scales, the form-change split |
| S12 | `studies/git3-double-landing-wave31-rework-1214.md` (commit `03df352`, 2026-12-14): hub-window-minus-git-window bracket method ([144, 156] s at wave-31); "FIX rounds are in-clone lower bounds"; board age is queue age; the "free but not clean" line | 2026-12-14 | tool (peer study) | Bracket method, queue-age rule, blocked-debt line |
| S13 | `studies/git2-refill-claim-latency-wave32-1214.md` (commit `edd0755`, 2026-12-14): wave-32 cohort and the pickup law; commit->hub bracket [136, 212] s with priors 139-181 / 159 / 175-188 s; committer order is never hub order | 2026-12-14 | tool (peer study) | Hub-bracket context, clock-pooling prohibition |
| S14 | `superleader/land_gate.py:113,134-137` (re-read 2026-12-14): the newest READY decides; a FIX after the newest READY holds the row ('FIX after READY') — the in-code form of K05 | 2026-12-14 | tool | Why a FIX forces a redo, the path's hinge |
| S15 | `burst/supervisor.py:102-106` (re-read 2026-12-14): `notes_of` drops the event `at`; no board jsonl/sqlite export in `git log --all` | 2026-12-14 | tool | NIC boundary for every per-row hub second |
| S16 | `superleader/files_disjoint.py` `files_of` first-token cleaning (re-measured in the landed carriers, 2026-12-14): prose -> `['One']`, seat-prefixed -> `['gitN']`, plain path -> the real path | 2026-12-14 | tool | The wave-7 parser ground vs wave-38's stray-file ground |
| S17 | `studies/git3-wave38-landing-1212.md` and 22 sibling `*wave38*-1212.md` files (2026-12-12, row `t_261212054905446b27`, cycle146): the prior epoch's wave-38 cohort | 2026-12-12 | tool (2d) | Numbering-collision caveat in limits |

Dated tally: S1-S17 = 17 dated sources, 2026-12-12 to 2026-12-14, all inside the 60-day tool
threshold at reference date 2026-12-14. Medians and interval arithmetic are ordinary stdlib
computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git4-fix-to-landed-wave38-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git4-fix-to-landed-wave38-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-fix-to-landed-wave38-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git4-fix-to-landed-wave38-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit (present before this row's first edit) is left untouched and never staged.