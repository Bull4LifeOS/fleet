# Own SL-PLAN r27 landing (git10, areas E F): stage table and ranked planner-row rules

Study date: 2026-12-12
Seat: git10 · This fill19 row: `t_261212004833238e5f` · Subject row: `t_2612112152480e489f` (SL-PLAN round 27, areas E F)
Freeze: census at 2026-12-12T00:47Z; window 2026-12-11T12:30Z..2026-12-12T00:47Z (brief-supplied, provenance B below)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/own-planr27-landing-1210.md` answering one question:
  what are the stages of my own SL-PLAN r27 (areas E F) row from filing to landing,
  with durations computed only from supplied or git-read timestamps, and which
  ranked rules should every planner row follow next. Done-when: evidence table
  (row ids + timestamps / artifact + at-time), stage table, >=5 dated sources,
  ranked conclusion (first = do first), brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5, `git status` shows only this file added,
  READY note with branch/sha + CHECK output. Stand-down if the same file landed
  first from another row (checked: absent at first edit, 2026-12-12).
- BEST: reuse-after-audit. The own-row stage-table shape already landed in the
  fill12 journey study (embedded in `tests/test_own_fill12_journey_1210.py`),
  the planner-round rules in `studies/git9-planner-round-lessons-1210b.md`, and
  the wave close-out recipe in `studies/git33-fill-13-outcome-lessons-1210.md`.
  Gap for this row: no stage record exists for the r27 E F slice itself, and two
  of its four stages (filed, claimed) are not recoverable from this clone at all
  — measured below, not filled in.
- DATA: measured this run, 2026-12-12, at HEAD `bdd9f42`. `git log --all` subject
  grep `SL-PLAN round 27` = 4 commits (E F git10 `ee4642a`, A B git8 `a4a92bb`,
  G H git11 `4a23bca`, I git7 `e5fb7b8`); no C D slice commit in the measured set.
  Landed stamps (00:17:05Z E F, 00:02:07Z A B, 23:32:19Z G H on 2026-12-11) and
  the freeze are brief-supplied (B); commit times, parents and file sets are
  git-supplied (G); every duration is computed (C) by a run shown in the tables.
  `tools/test_study_door.py` does not exist in this clone (measured
  2026-12-12T00:56Z: no such file), so this in-file STUDY note is the FIRST-GO
  record, per predecessor practice.
- PLAN: (1) reader census of predecessor formats; (2) git-measure the four r27
  slice commits, their parents, file sets and the r26 same-seat predecessor;
  (3) compute stage durations from B+G pairs only, naming unsupplied stages;
  (4) score ranked planner-row rules on stated criteria with a named winner;
  (5) re-run the brief CHECK, the freshness check and the full suite before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 against reference date 2026-12-12; every number
  labelled B/G/C and no stage invented; ranked rules scored >=3 options with
  named winner and first executable step; `git status` shows only
  `studies/own-planr27-landing-1210.md` committed (the harness-owned
  `opencode.json` modification present at first status is not mine, not staged,
  not committed); full suite green; READY note carries branch + sha + CHECK tail.

## Question

My SL-PLAN r27 row `t_2612112152480e489f` (areas E F, git10) is brief-recorded as
landed 2026-12-12T00:17:05Z, the latest done in the fill19 window ending at the
2026-12-12T00:47Z freeze. **Which stages of that landing can be timed from
evidence, how long did each measured stage take next to its sibling slices,
and which planner-row rules would make the next round's stage table fully
readable from the row alone?** Out of scope: the other seats' fill19 studies
(feeder accounting, claim expiry, HELP rows), and re-auditing r27 slices other
than as comparison rows.

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_2612112152480e489f`, commit `ee4642a532723df9057fb2cd1952cea875ab46de` | 2026-12-12T00:15:18Z (author = committer, `2026-12-11T19:15:18-05:00`) | SL-PLAN round 27 (areas E F), burst agent git10; 2 files, 50 insertions: `docs/next_rows/E-c6-finish-line-endpoint.md` (25) + `docs/next_rows/F-c13-one-goal-one-source.md` (25) | G (`git show ee4642a`) |
| E2 | `ee4642a` parent | — | parent is `a4a92bb` (git8 A B r27): the E F commit sits directly on the A B slice in main ancestry | G |
| E3 | `t_2612112152480e489f` landed | 2026-12-12T00:17:05Z | latest done in the fill19 window per brief allocation (git10 line); `ee4642a` is an ancestor of HEAD `bdd9f42` (2026-12-12T00:52:59Z, post-freeze), corroborating a landing, not its minute | B + G |
| E4 | `t_261211215249ead9b5` (git11 G H), commit `4a23bca` | commit 2026-12-11T23:30:15Z; landed 2026-12-11T23:32:19Z | 1 file, 25 insertions (`G-c14-held-breakthrough-count.md`) | G + B |
| E5 | `t_261211215248f3545b` (git8 A B), commit `a4a92bb` | commit 2026-12-12T00:00:19Z; landed 2026-12-12T00:02:07Z | 1 file, 34 insertions (`a-c12-free-model-zero-price.md`) | G + B |
| E6 | `t_2612112152486a05ca` (git7 I), commit `e5fb7b8` | commit 2026-12-11T22:00:13Z; landed: not supplied for this slice | 2 files, 36 insertions (`I-s03-…`, `I-s07-…`); brief gives only the feeder window 22:02–00:17Z for the wave, not this slice's landed stamp | G + B (gap named) |
| E7 | git10 same-seat predecessor, r26 E F commit `d188ebb` (`t_26121120525138ab3b`) | 2026-12-11T21:45:15Z | previous E F slice by this seat | G |
| E8 | Census freeze and window | freeze 2026-12-12T00:47Z; window start 2026-12-11T12:30Z | all "at freeze" ages below are measured to this stamp | B |
| E9 | Round-27 slice census, all refs | measured 2026-12-12 | `git log --all` subject grep `SL-PLAN round 27` = 4 commits (E F, A B, G H, I); no C D slice commit in the measured set — round is 4 of 5 slices at freeze, absence scoped to commit subjects in this clone | G |
| E10 | Filed / claimed stages of `t_2612112152480e489f` | not supplied | no `claimed_at`/`done_at` row-history file in this clone (`.superleader/` is gitignored); the sqlite claim writes no `claimed_at` (`studies/git31-queue-claim-latency-follow-up-1210b.md:76`); timestamp vocabulary exists at `superleader/fleet_aging.py:34` but is unpopulated here. Durations from filing/claiming are therefore not computed — they are named gaps, not zeros | G (absence, scoped) |

## Stage table — git10 E F slice, with sibling comparison

Durations computed (C) from the table above by `datetime` arithmetic over the
UTC stamps (run 2026-12-12; seconds shown so each step is re-runnable).

| Stage | git10 E F at-time | Proved by | Duration to next stage |
|---|---|---|---|
| Filed | not supplied (E10) | — | unknown |
| Claimed | not supplied (E10) | — | unknown |
| Committed (`ee4642a`) | 2026-12-12T00:15:18Z | G (E1) | 107 s to landed |
| Landed | 2026-12-12T00:17:05Z | B (E3) | 1795 s (29m55s) to freeze |
| At freeze (age) | 2026-12-12T00:47:00Z | B (E8) | — |

Sibling commit→landed durations (C, from E4/E5/E3): G H 124 s, A B 108 s,
E F 107 s — band 107–124 s, mean 113 s (n=3; I excluded, stamp not supplied).
Inter-slice landed gaps (C): G H→A B 1788 s, A B→E F 898 s. Same-seat cadence
(C): r26 E F commit 2026-12-11T21:45:15Z → r27 E F commit
2026-12-12T00:15:18Z = 9003 s (2h30m03s). Whole measured r27 span (C):
first slice commit (I, 2026-12-11T22:00:13Z) → last landing (E F,
2026-12-12T00:17:05Z) = 8212 s.

Reading, strictly within provenance: (1) the only git-timed stage pair,
commit→landed, is 107 s for E F and inside a tight 107–124 s band across three
slices whose diffs differ (1–2 files, 25–50 insertions) — post-commit latency
tracks the lander cadence, not slice size, at n=3. (2) E F is last both by
commit time (00:15:18Z, latest r27 commit, G) and by landed stamp (00:17:05Z,
B), so "latest done in window" does not rest on the brief alone. (3) The two
stages a planner would most want — filed→claimed and claimed→commit — are
exactly the stamps this clone does not carry (E10); 9003 s r26→r27 is a
commit-to-commit cadence, not a work duration, and is not reported as one.

## Sources

Reference date 2026-12-12 (study date above). All rows are tool-class
(fleet/git artifacts and the fleet brief allocation) unless marked method;
threshold 60 days for tool, 2 years for method (`tools/study_freshness_check.py:4-8,73-77`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | r27 E F slice commit (this seat) | 2026-12-12 | `ee4642a532723df9057fb2cd1952cea875ab46de`, `git show --stat ee4642a` | tool (60d) | E1/E2: commit time, parent = A B slice, 2 files / 50 insertions |
| 2 | r27 A B slice commit (git8) | 2026-12-12 | `a4a92bbea3cf686e8925812866b74110a6b35842` | tool (60d) | E5: sibling commit time and file set |
| 3 | r27 G H slice commit (git11) | 2026-12-11 | `4a23bca41dbcd0130d76e523d04184b1316cf044` | tool (60d) | E4: sibling commit time and file set |
| 4 | r27 I slice commit (git7) | 2026-12-11 | `e5fb7b8707fa61a4ce93602ec3460cd6cd20fc90` | tool (60d) | E6/E9: first r27 slice; round census |
| 5 | r26 E F same-seat predecessor commit | 2026-12-11 | `d188ebbb0ebfadbb66a84f7078fa21782a967a85` | tool (60d) | E7: 9003 s commit-to-commit cadence (C) |
| 6 | fill19 brief allocation + 2026-12-12T00:47Z census (this row's brief) | 2026-12-12 | row `t_261212004833238e5f` brief: landed stamps E3/E4/E5, freeze E8, git10 allocation line | tool (60d) | every B-labelled stamp above |
| 7 | Planner-round lessons study (git9) | 2026-12-10 | commit `1c0c36b`, `studies/git9-planner-round-lessons-1210b.md:291-308` | method (2y) | ranked-rule criteria shape and disjoint-scope precedent |
| 8 | Study freshness checker | 2026-12-10 | commit `1a4a4c6`, `tools/study_freshness_check.py:4-8,73-77` | tool (60d) | dated-source age classes this file passes |

Foundational (not counted): the rule-of-three bound for zero observed events
is vacuous at n=0 — the formal form of E9/E10's scoped absences above; a
definition, not a dated empirical claim.

## Findings

1. **Two of four stages are unrecoverable from git, by measurement not
   assumption.** Filed and claimed stamps for `t_2612112152480e489f` exist
   nowhere in this clone (E10); the commit subject carries the row id but no
   file/claim time. Any stage table that filled those cells would be invented.
2. **Commit→landed is fast and size-independent in the measured band.**
   107 s (E F, 2 files/50 lines), 108 s (A B, 1 file/34), 124 s (G H, 1 file/25):
   the lander cadence dominates; diff size does not explain the spread at n=3.
3. **Attribution survived without the board.** Seat, areas and row id are in
   every r27 commit subject (E1/E4/E5/E6) and the E F parent chain is linear
   in main — the slice is attributable and orderable from git alone.
4. **The round was incomplete at freeze.** 4 of 5 slices have commits in the
   measured ref set; no C D r27 commit exists there (E9). "Round 27 landed"
   would overclaim; "four slices landed, E F last" is the proved statement.
5. **Disjoint file sets are the visible precondition.** E F touched only
   `E-c6-…`/`F-c13-…`; A B, G H and I touched their own area files (E1/E4/E5/E6)
   — no two slices overwrote the same path, consistent with the 107–124 s
   lands and with the planner precedent's disjoint-scope finding.

## Ranked planner-row rules (first = do first)

Criteria (1–5, 5 best, weighted): R1 stage recoverability 0.35 · R2 no added
landing latency 0.20 · R3 false-block safety 0.20 · R4 cost 0.10 · R5 coverage
of the measured gaps (E9/E10, Finding 4) 0.15.

| Rank | Rule | R1 | R2 | R3 | R4 | R5 | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp every transition on the row in UTC** — filed, claimed, commit sha, landed — written by the actor making each transition, so the next stage table reads from the row alone | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 2 | C. Put row id + seat + areas + commit time in the slice commit subject (already true for all 4 r27 commits — keep as the standing format) | 3 | 5 | 5 | 5 | 2 | **3.85** |
| 3 | B. Keep area slices file-disjoint and say so in the brief FILES (the r27 practice, E1/E4/E5/E6, made a pre-READY check) | 2 | 5 | 4 | 4 | 3 | **3.35** |
| 4 | D. Narrative retro from relayed board notes after the round | 1 | 2 | 2 | 5 | 1 | **1.80** |

The winner for the follow-up builder row is A (the only unimplemented rule, and
the one that closes E10), with C kept as its commit-time half and B hardened
into a pre-READY gate behind it.

Winner steps, in order: (1) lander/claim path writes the four stamps on the
row (the claim path already emits a start event when events are on —
`studies/git31-queue-claim-latency-follow-up-1210b.md:77` — so A extends an
existing event, no new store); (2) slice commits keep the `SL-PLAN round N
(areas X): … (burst agent gitK, row t_…)` subject shape; (3) pre-READY,
`files_of` over the slice's FILES must be disjoint from sibling slices of the
same round. Measurable check: for the next planner round, a stage table built
from row stamps alone has filed/claimed/committed/landed cells all filled for
>= 4 of 5 slices, and commit→landed durations are reported against the
107–124 s r27 band (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the freeze are brief-supplied (B); git corroborates the
  landings (ancestry to HEAD `bdd9f42`) and the commit order, not the exact
  landed minutes. If the board record disagrees, B cells move and C durations
  with them — the G cells do not.
- E9's C D absence is scoped to commit subjects in this clone's refs measured
  2026-12-12; a C D slice landing after the freeze would not contradict it.
- n=3 for the commit→landed band: enough to name a baseline, not a law.
  Finding 2 claims tracking, not causation.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone; the runnable dating check used here is
  `tools/study_freshness_check.py` (source 8).

## FILES

studies/own-planr27-landing-1210.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-planr27-landing-1210.md` (must be >=5; was exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/own-planr27-landing-1210.md --today 2026-12-12` (exit 0)
- Census re-run: `git log --all --format=%s | grep -c 'SL-PLAN round 27'` (= 4 at study time)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212004833238e5f — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).
