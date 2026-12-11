# Strict standing-READY rule: field AND last decisive note AND no later FIX

Slug: ready-proof-strict-rule-1210 · Date: 2026-12-10 · Seat: git3 · Row: t_261210235711f90c46
Study date: 2026-12-10

## STUDY note

Written in-file before the body, following the landed precedent in
`studies/git24-median-task-time-audit-1210.md:392-395` and
`studies/git5-mirror-sync-freshness-1210.md:50-56`: `tools/test_study_door.py`
does not exist in this clone and the builder worktree has no hub-note writer,
so the 5-part note lives in the changed file itself.

- ASKS: Validate the strict standing-READY counting rule — `ready` field true
  AND last decisive note is READY AND no FIX after that READY — against the
  false cases named for cycle47 (git1 stale ready-field; git24 FIX-after-READY
  excluded at the 2026-12-10 23:51:45Z scan), and rank a reader rule by error
  cost. Deliverable: this file only (fill17 allocation for git3).
- BEST: Reuse the landed land gate (`superleader/land_gate.py:110-159`,
  `docs/howto/landing.md:84-95`) and the two nearest predecessors
  (`ready-proof-taxonomy-1210`, `lander-round-report-reconcile-1210`); measure
  only the gap they leave — snapshot counting, not proof shape or landability.
- DATA: Repo-measured artefacts read at HEAD `2804a73` in this worktree, plus
  hub evidence relayed by the cycle47 brief (labelled BRIEF, never upgraded to
  repo-measured; hub notes are not committed, `.gitignore` excludes
  `.superleader/`). Every count below states its n and snapshot time.
- PLAN: (1) define the rule and its truth table; (2) tabulate prior work and
  the gap; (3) evidence table with the two false cases, the 23:52:45Z recount,
  hand cases R1-R6, and the land-gate code path; (4) findings; (5) ranked
  reader rules scored by error cost; (6) dated sources and CHECK.
- DONE-10/10: File created; >=5 dated in-threshold sources; evidence table
  carries row ids + timestamps or artifact + at-time; ranked recipe with
  first = do first; `git status` shows only this file; CHECK grep >= 5.

## Question

When a leader (or a lander census) counts "standing READY" rows at a snapshot
time `t`, which test separates rows genuinely waiting to land from rows that
merely look ready? The candidate strict rule, at snapshot time `t`:

```
S(t) = FieldReady(t)
     AND LastDecisive(notes <= t) == READY
     AND no FIX note in (newest READY, t]
```

"Last decisive" follows the landed report usage: verdict = last decisive note
kind among READY / FIX / LANDED (`studies/lander-round-report-reconcile-1210.md:17`,
`studies/lander-round-economics-1210.md:81-85`). Standing is a *counting*
question. It is deliberately not the landability question — whether the newest
READY may land now — which `land_gate.decide` answers with two further
conditions (SEEN between READYs, sha-prefix match; see Evidence E6). Keeping
the two apart is itself Finding 5.

Truth table (F = field ready, L = last decisive is READY, N = no FIX after
newest READY). Only `111` counts:

| F | L | N | Strict S(t) | Reading |
|---|---|---|-------------|---------|
| 1 | 1 | 1 | **count** | field, notes, and FIX-scan agree |
| 1 | 1 | 0 | exclude + flag | inconsistent input: a later FIX exists but was not classified decisive — exactly the export/classification bug class; never count |
| 1 | 0 | 0 | exclude | FIX (or LANDED) after READY; field is stale — git1 class |
| 1 | 0 | 1 | exclude | last decisive is LANDED/void-class while field still says ready; field lagging behind a finished row |
| 0 | 1 | 1 | exclude (name it) | notes say READY, field not yet flipped: possible field lag; strict rule accepts this false negative on purpose (Finding 3) |
| 0 | 1 | 0 | exclude | FIX after READY and field already cleared |
| 0 | 0 | 1 | exclude | nothing ready by either signal |
| 0 | 0 | 0 | exclude | nothing ready by either signal |

Note the redundancy: if every FIX is classified decisive, `L=1` already
implies `N=1`, so row `110` cannot occur. The third conjunct is kept anyway —
Finding 4 argues it is cheap insurance with an audit trail.

## Prior work (nearest predecessors, gap only)

| Fleet source | What it settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/ready-proof-taxonomy-1210.md` (2026-12-10) | Proof shape did not separate landed from FIXed READYs: 22/22 FIX-citing test files carry a generic `NNNN passed` line, all FIX ground G1 (files-outside-FILES) (`:103-116`, `:211`) | A READY note's *proof text* is not the discriminator; the later FIX note is | Populations are test files/commits, not hub field-vs-notes at a snapshot; never tests the field conjunct |
| `studies/lander-round-report-reconcile-1210.md` (2026-12-10) | Report `verdict` (last decisive kind) vs board truth (`land_gate.decide`): 3 of 6 hand cases mismatch (R1, R4, R6); exported row without notes "cannot distinguish 'no lander activity' from 'export dropped the notes'" (`:46-55`, `:81`) | Last-decisive definition; dropped-notes => unknown, not zero (Recipe 6) | Compares report to gate, not the hub `ready` field; no snapshot-time counting rule |
| `superleader/land_gate.py:110-159`, `docs/howto/landing.md:84-95` | Newest READY decides; FIX after it => `hold`; SEEN must sit between previous READY and this one; sha prefix >= 7 chars must match head | The FIX-scan conjunct mirrors `:134-137`; SEEN/sha stay in the landable column, not the count | Assumes an ordered, complete notes list for one branch; says nothing about a possibly stale hub field |
| `studies/git41-landing-recovery-recipe-1210.md:25,50` (2026-12-10) | FIX-after-READY hold gate at `land_gate.py:110-119`, commit `2bc5454` dated 2026-12-09 | Commit dating for the gate source | Recovery after a hold, not standing-count validation |

This study measures only the leftover gap: does the 3-conjunct strict rule
exclude the observed false cases without excluding genuine standing rows, and
what does each conjunct cost when it errs?

## Evidence

Method and labelling: **REPO** = read in this clone at HEAD `2804a73`.
**BRIEF** = relayed by the cycle47 fill17 brief for row
`t_261210235711f90c46`; hub notes are not in the clone, so BRIEF rows are
directional evidence for the rule, never a recount (the predecessor honesty
rule, `studies/ready-proof-taxonomy-1210.md:263-268`). No duration claim is
used, so no SEEN-duration parsing is involved.

| # | Row / artifact | Time (UTC) | Field | Last decisive | Later FIX? | Strict verdict | Looser rule that errs | Class |
|---|---|---|---|---|---|---|---|---|
| E1 | git1 seat case (row id not named in brief) | cycle47 scan, 2026-12-10 (scan stamp 23:51:45Z, E2) | ready — **stale** | exact kind not named in brief; stale field implies decisive note moved on (*) | not named | **exclude** | field-only counts it | BRIEF |
| E2 | git24 seat case (row id not named in brief) | 2026-12-10 23:51:45Z scan | not named in brief | FIX-class (FIX after READY, no answering READY named) (*) | **yes — recorded** | **exclude** (recorded "excluded at scan") | any/newest-READY counts it; field-only counts it if field stayed set | BRIEF |
| E3 | Post-wave standing recount | 2026-12-10 23:52:45Z | — | — | — | **4 rows standing** await lander verdicts (ids not named in brief) | a count with no snapshot time is meaningless 60 s after E2 mid-wave | BRIEF |
| E4 | Landing wave | 2026-12-10 23:49:23Z-23:51:54Z | — | LANDED for 21 rows | — | left the standing set inside the window (151 s span) | counting before/during the wave without `t` | BRIEF |
| E5 | Hand cases R1-R6, `studies/lander-round-report-reconcile-1210.md:46-55` | recomputed 2026-12-10 (predecessor) | n/a (notes only) | R1 READY no-SEEN; R2 FIX after READY; R5 FIX then SEEN then READY | R2 yes; R5 no (FIX before READY) | R1 standing yes but **not landable**; R2 no; R5 yes + landable; R4/R6 status-fallback `LANDED` is a report artefact, notes win | last-decisive-as-landable (R1); status fallback (R4, R6) — 3/6 mismatches vs gate | REPO |
| E6 | `superleader/land_gate.py:110-159` at HEAD `2804a73` | read 2026-12-10 | n/a | newest READY decides (`:130-132`) | scan `:134-137` => `hold 'FIX after READY'` | landable only if also SEEN-between-READYs (`:145-159`) and sha prefix ok (`:139-143`) | merging landable into the standing count undercounts (R1-type rows vanish from backlog) | REPO |
| E7 | FIX population, `studies/ready-proof-taxonomy-1210.md:103-116` | measured 2026-12-10, HEAD lineage `19a1a18` | n/a | READY existed, then FIX (ground G1, 22/22) | yes, for all 22 files | excluded after their FIX; a new READY *note* (not a field flip) is the way back (K05) | proof-shape or READY-exists rules: 22/22 carried the generic suite line, so proof text never discriminated | REPO |
| E8 | Kit rule K05, `burst/KIT_PREAMBLE.txt:23` at HEAD `2804a73` | read 2026-12-10 | n/a | — | FIX after READY => not landable until a new READY answers it | supports conjunct 3 as a named scan, not an implication | newest-READY-only (E2 class) | REPO |

(*) cells marked inferred/not-named: the brief gives the verdict and the
failing conjunct for E1/E2 but not every cell. This study does not fill them
in; the validation below needs only the recorded cells.

## Findings

1. **Field alone fails (E1).** A ready field can outlive the decisive note
   that superseded it. The field carries no ordering against notes, so any
   rule reading it alone inherits whatever lag the hub writer has. The field
   is a cache, evidence for nothing by itself.
2. **Newest-READY alone fails (E2, E7, E8).** A READY note stops being the
   newest word the moment a FIX lands after it. K05 and `land_gate.py:134-137`
   encode the same fix: FIX after READY holds until a new READY note answers.
   In the taxonomy rounds this was not hypothetical — every one of the 22
   FIX-citing files had a READY first (E7).
3. **Conjunct roles are asymmetric, and that is the point.** Notes are
   append-only and timestamped; the field is derived. So: field `=1` never
   suffices (E1), field `=0` vetoes even when notes say READY (row `011` —
   accepted false negative: hub may have cleared the row for a reason the
   notes snapshot does not show, and the cost of a missed count is one cycle
   of delay, while the cost of a false count is a lander trip to a FIXed
   branch). Notes win on disagreement; the field only ever subtracts.
4. **The no-later-FIX conjunct is logically redundant under perfect
   classification, and worth keeping.** Row `110` in the truth table can only
   arise from a classification/export gap (a FIX the decisive-scan missed).
   The explicit scan mirrors `land_gate.py:134-137`, costs one pass over the
   notes after the newest READY, and — decisive for a census — produces a
   named exclusion (git24 at 23:51:45Z) instead of a silent correction.
5. **Standing count and landable are different columns (E5-R1, E6).** R1
   (READY, no SEEN) is standing-READY by the strict rule and hold by the
   gate. Merging SEEN/sha into the count would hide exactly the backlog a
   leader needs to see (E3: 4 standing awaiting verdicts at 23:52:45Z,
   landability undecided). Report both: `standing_strict` and
   `landable (land_gate.decide)`.
6. **Snapshot time is part of the measurement (E3, E4).** 21 rows landed in
   the 151-second window 23:49:23Z-23:51:54Z, and the recount followed the
   scan by 60 s. The same row is standing at `t1` and landed at `t2`; a count
   without `t` and its excluded-names list cannot be rechecked by anyone.
7. **Honest negative: this validates the rule's direction, not the recount.**
   The brief names no row ids or field values for E1/E2 and no ids for the
   4 standing rows in E3, and hub notes are absent from the clone. So:
   n = 2 brief-relayed false cases + 6 repo hand cases + the gate code path.
   No prevalence rate ("field is stale x% of the time") can be computed from
   this evidence, and none is claimed. HELP/VOID notes after a READY are
   likewise untested by this evidence — see Recipe 7.

## Ranked reader rules (by error cost)

Scoring is judgement from the findings above, not a measurement. Criteria
1-5 (5 best): FP-safety (never counts a false standing row — the expensive
error, Finding 3), FN-safety (never misses a true one), Auditability
(exclusions nameable), Cost (5 = reads only what a snapshot already has).

| Rank | Option | FP | FN | Audit | Cost | Total |
|---|---|---|---|---|---|---|
| 1 | A. Strict 3-conjunct count; landable reported separately; snapshot `t` + excluded names always stated | 5 | 4 | 5 | 4 | 18 |
| 2 | B. Last-decisive-note only (field ignored) | 3 | 5 | 3 | 5 | 16 |
| 3 | E. Strict, but merged with land gate (SEEN+sha required to count) | 5 | 1 | 4 | 4 | 14 |
| 4 | D. Any/newest READY, ignoring later FIX | 1 | 5 | 2 | 5 | 13 |
| 5 | C. Ready field only | 1 | 3 | 1 | 5 | 10 |

Winner: **A**. B is the credible runner-up — with a complete, correctly
classified notes feed it differs from A only on field-veto rows (`011`);
if a future census shows field lag is common, B's FN edge should be
re-weighed, but on current evidence (E1) the field's failure mode is the
dangerous direction. E fixes a counting problem by hiding the backlog;
C and D are the two rules the false cases E1/E2 were produced by.

### Recipe (first = do first)

1. **Freeze the snapshot.** Record `t`; read field and notes as of `t`
   together. Count standing only if `FieldReady(t)` AND last decisive note
   is READY AND no FIX after the newest READY up to `t`. (E1, E2, Finding 6)
2. **Notes win; field only vetoes.** Field ready + last decisive not READY
   => exclude and log `stale-field <seat> at <t>`. Field not-ready + notes
   READY => exclude from the strict count but list as `probable, field-lag`
   so the FN is visible, not silent. (Finding 3)
3. **Run the FIX-after-newest-READY scan explicitly**, even when the last
   decisive note already reads READY. A hit is logged as
   `FIX-after-READY <seat> at <t>` (git24 pattern), never silently absorbed.
   (Finding 4, `land_gate.py:134-137`)
4. **Re-entry needs a note, not a flip.** After a FIX, only a new READY note
   answering it restores standing (K05, E8). A field flipping back to ready
   without that note changes nothing.
5. **Publish two columns**: `standing_strict` (this rule) and `landable`
   (`land_gate.decide`: SEEN-between-READYs + sha prefix). Never merge them
   into one number. (Finding 5, E5-R1, E6)
6. **Missing notes => unknown.** If an export drops notes, report the row
   `unknown`, not 0 and not a field-only estimate
   (`lander-round-report-reconcile-1210.md:81`).
7. **HELP/VOID after READY => ambiguous list, undecided here.** This study's
   evidence does not test those note kinds (Finding 7). Name the rows, do
   not count them as standing, and let a leader decision — recorded on the
   row — settle them before they are folded into any conjunct.

First executable step for the next census reader: apply steps 1-3 to the
next snapshot and publish, beside the count, the two exclusion lists
(`stale-field`, `FIX-after-READY`) with seat and snapshot time — the
23:51:45Z scan that produced E1/E2 is the template.

## Sources

Reference date: the Study date line in the header (this run). Classes per
fleet spec (`tools/study_freshness_check.py:4-8,30`): tool/data sources
fresh within the 60-day tool window (exactly 60 days still fresh); method
sources fresh within two years. In-threshold count: sources 1-7.

| # | Source | Date | Class | Identifier | Used for |
|---|---|---|---|---|---|
| 1 | Land gate FIX-after-READY hold (commit 2bc5454) | 2026-12-09 | tool | `superleader/land_gate.py:110-159`, dated via `studies/git41-landing-recovery-recipe-1210.md:50` | Conjunct 3; SEEN/sha separation (E6) |
| 2 | READY-proof taxonomy study | 2026-12-10 | tool | `studies/ready-proof-taxonomy-1210.md:103-116,211,263-268` | 22/22 generic-proof population; honesty rule (E7) |
| 3 | Lander round report reconcile study | 2026-12-10 | tool | `studies/lander-round-report-reconcile-1210.md:17,46-55,59-74,81` | Last-decisive definition; R1-R6; dropped-notes rule (E5) |
| 4 | Landing recovery recipe study | 2026-12-10 | tool | `studies/git41-landing-recovery-recipe-1210.md:37-51` | Gate commit dating; FIX-hold context |
| 5 | Cycle47 brief scan and recount | 2026-12-10 | tool | Row `t_261210235711f90c46` brief: scan 23:51:45Z, recount 23:52:45Z | git1/git24 false cases; 4 standing (E1-E3) — brief-relayed |
| 6 | Landing wave window | 2026-12-10 | tool | Row `t_261210235711f90c46` brief Intent: 23:49:23Z-23:51:54Z, 21 landed | Snapshot-time necessity (E4) |
| 7 | Why Do Multi-Agent LLM Systems Fail? (arXiv v3), cited via predecessor | 2025-10-26 | method | `studies/ready-proof-taxonomy-1210.md:199` (arXiv:2503.13657) | Stale-state coordination failure class behind Finding 1/3 |

Proven logic, any age, not counted: the conjunction and truth table above
are definitions evaluated over the recorded cells; no empirical claim rests
on them beyond E1/E2/E5-E7.

## CHECK

```
grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-proof-strict-rule-1210.md
```

Output: 21 (exit 0). Freshness check `python3 tools/study_freshness_check.py
studies/ready-proof-strict-rule-1210.md` also exits 0 (dated=7).
