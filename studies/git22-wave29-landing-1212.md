# Git22 wave29 landing audit (1212): the 03:29Z flip of t_261212023458fda117, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_2612120340457d664d · Slug: `git22-wave29-landing-1212`
Subject row (audited land): t_261212023458fda117 · LANDED sha (clone-verified): `55e7985bc014` at hub-note 2026-12-12T03:29:49Z (brief time; git commit 2026-12-12T03:26:27Z, E1)
Subject artifact: `studies/git22-wave27-landing-1212.md` (the row's own landed study, study date 2026-12-12, its `:3-6`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave29-landing-1212.md`
absent and `glob studies/*wave29*` returned 0 files in this clone, so this row writes it; if
the same file lands first from another row, this row writes nothing further and says so.
Hub/board notes are not in this clone, so every board-side instant is labelled `brief` and
every clone-side instant is labelled `clone` — never merged. Freezes stated with every
count: hub flip window 2026-12-12T03:28:45Z–03:29:55Z (brief: 25 rows landed, 70 s span;
the 24 allocated done times below span 03:28:45Z–03:29:51Z, 66 s), leader probe freeze
2026-12-12T03:40:27Z (brief: OPEN=0 for this seat and the other 23 allocated seats),
7-READY freeze context (brief: git2/git3/git4/git5/git7/git8/git29 still await verdicts —
see E6, brief-only for verdict state). Clone scan for this audit: HEAD `a6574fd07902` at
2026-12-12T03:53:11Z, first-parent main history (clone). A pre-existing unstaged
`opencode.json` harness edit sits in this worktree (measured 2026-12-12); it is seat
runtime config, not row work, and is neither committed nor counted here (precedent
`studies/git22-wave27-landing-1212.md:17-20`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own wave29 landing — row t_261212023458fda117, LANDED hub note
  2026-12-12T03:29:49Z (brief) — from its full note chain (filed -> READY -> LANDED note),
  with READY->LANDED latency as far as the carriers allow, first-try or not, and squash
  equivalence verified in-clone rather than assumed (the brief gives no LANDED sha for this
  row, only the done time, so the sha is recovered from the clone and checked). Done-when:
  evidence table (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in
  class, ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status`
  showing only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone on main
  (`studies/git22-wave27-landing-1212.md`, single commit `55e7985`), and the whole
  25-commit wave is replayable from first-parent main history plus the brief's 24 allocated
  LANDED times. The only new work is the git22-specific chain audit, the cohort offset
  recomputation, and the equivalence check. No new mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): LANDED hub time for this row and the other 23
  allocated rows, flip window 03:28:45Z–03:29:55Z, OPEN=0 probe 03:40:27Z, 7-READY and
  git15/fill15 context in E6. (b) measured in this clone 2026-12-12: commit `55e7985`
  (committer 2026-12-12T03:26:27Z, 1 file, +245), first-parent segment position,
  ancestor/diff checks, path-log counts. (c) recomputed this run with `python3` from
  (a)+(b): positions, offsets, filed->commit and commit->LANDED intervals (inputs printed
  in Evidence). The READY instant and any SEEN/BURST board notes are board-side and not in
  this repo, so READY->LANDED is stated as a bound, never a point value.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain from row-id
  clock + git + brief LANDED note, clocks kept separate; (3) recompute the 24-row allocated
  offset band and both orderings, and locate this row in the full 25-commit segment;
  (4) verify squash equivalence (ancestor, diff-to-HEAD, path log); (5) rank landing-audit
  rules on stated criteria; (6) brief CHECK, freshness check, full suite via checker
  sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row ids + timestamps and
  brief/clone labels and freeze times; >= 5 dated sources inside their age class
  (freshness exit 0 at 2026-12-12); ranked conclusion with the do-first rule named first;
  committed diff is this studies file only; full suite green. (`tools/test_study_door.py`
  does not exist in this clone — `tools/` holds only `study_freshness_check.py`, measured
  2026-12-12 — so FIRST-GO is discharged by this note in the file, as in the landed
  artifact `studies/git22-wave27-landing-1212.md:54-57`.)

## Question

Row t_261212023458fda117 was one of the 25 git rows the burst lander flushed with hub-note
flips 2026-12-12T03:28:45Z–03:29:55Z (brief), 24 of them allocated to fill24b seats in this
row's brief including git22 at 03:29:49Z. Where did git22's row sit in that wave on each
clock, how long did each stage take, was it first-try, and does a squash commit in this
clone actually verify as this row's land?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T02:34:58Z | clone (row-id clock `t_261212023458fda117`) | encoded in the row id itself |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded above by stage 3 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T03:26:27Z | clone (`55e7985bc014` committer time, -0500 converted) | `git show 55e7985bc014` |
| 4 | LANDED hub note | 2026-12-12T03:29:49Z | brief (allocation: git22 done 03:29:49Z) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T03:40:27Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |
| 6 | This study's row filed | 2026-12-12T03:40:45Z | clone (row-id clock `t_2612120340457d664d`) | 18 s after the probe; 656 s after stage 4 |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
3089 s (51m29s); squash commit -> LANDED note 202 s; filed -> LANDED note 3291 s
(54m51s). Stage 2 (READY) has no instant in any in-clone carrier — the landed artifact
itself records its READY line as board-note-only
(`studies/git22-wave27-landing-1212.md:244-245`), so no READY instant is invented here.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent main): 25 consecutive commits
2026-12-12T03:24:53Z (`6fcf5e0cd363`, git36, first) through 2026-12-12T03:26:33Z
(`8818f13a4127`, git6, last; 100 s span), matching the brief's "25 git rows" — the segment
is bracketed by an 826 s committer gap before git36 and a 399 s gap after git6 (to the
git15 FIX commit, E6). **git22 `55e7985` is 23rd of 25** in that segment. The 25th commit
is git6's SL-G row `t_2612120253140d8cbe`, the one segment row with no per-row hub time in
this brief's 24-seat allocation, so no hub offset is computed for it here.

Allocated-24 order: git first-parent order and hub LANDED-note order agree at every
position checked — git36 1st (03:28:45Z brief), git13 2nd, git26 3rd, git49 4th, git39 5th,
git23 6th, git1 7th, git37 8th, git35 9th, git38 10th, git34 11th, git46 12th, git33 13th,
git32 14th, git43 15th, git27 16th, git28 17th, git21 18th, git30 19th, git40 20th,
git50 21st, git25 22nd, **git22 23rd of 24 on both clocks** (`55e7985` 03:26:27Z clone /
03:29:49Z brief), git24 last (03:29:51Z brief). The two orderings agree for this row, so
the lander applied the allocated rows in hub-note order; position claims must say
"23rd of allocated 24" or "23rd of 25-commit segment", never a bare "23rd" without its
denominator — here both denominators happen to give 23, for different reasons (git6 sits
after git24 in git order).

### E3 — Cohort offset band (recomputed: brief LANDED time minus git committer time, allocated 24)

Inputs: brief per-seat LANDED times (allocation list) and `git log` committer times for
the 24 rows. Recomputed 2026-12-12: offsets span **200–233 s** across the allocated cohort
(git24 200 s lowest, git22 202 s second-lowest; the first 12 in git order sit at 232–233 s).
The decline is a compression trend, not row-by-row speedups: the allocated git commits
span 98 s (03:24:53Z–03:26:31Z clone) while their hub flips span only 66 s
(03:28:45Z–03:29:51Z brief), and the wide late git gaps (git40 -> git50 11 s, git25 ->
git22 12 s clone) meet 3 s hub gaps at the same steps, so the offset sheds ~30 s across
the tail (221 s at git40, 213 s at git50, 211 s at git25, 202 s at git22, 200 s at git24).
Stage 3 -> stage 4 is therefore a drifting hub-note lag behind the git push in this wave.
Consequence for latency: READY->LANDED (hub) is strictly greater than the commit->note lag,
because READY precedes the lander's squash commit by construction — i.e.
READY->LANDED > 202 s for this row (lower bound only; the READY instant is board-side, E1
stage 2). Any single-number READY latency quoted from git time alone would silently absorb
this ~200 s note lag, and any offset quoted without its position in the wave would hide
the 233 s -> 200 s drift.

Filed-age context (same recomputation): the rows filed 2026-12-12T02:34:53Z–02:35:17Z
(including git22, 12 rows) show filed->commit 2989–3090 s (git22 3089 s, second-highest
in that band, 1 s below git24's 3090 s); the rows filed 02:24:27Z–02:24:53Z (11 rows)
show 3609–3678 s; git1, filed 02:52:50Z, shows 1939 s. The differences are filing
cohorts, not lander speed — quoting one cohort's filed->LANDED against the other's
would invent a slowdown (or a speedup).

### E4 — Squash equivalence, verified (not assumed; the brief gives no sha for this row)

- The brief-supplied identifiers are the row id and hub time only, so the sha is recovered
  from the clone: `git log --all --grep=t_261212023458fda117` returns exactly 1 commit,
  `55e7985bc014`, whose subject names this row: "SL-GOAL study
  git22-wave27-landing-1212 [fill20] (burst agent git22, row
  t_261212023458fda117)" — 1 file changed, 245 insertions
  (`studies/git22-wave27-landing-1212.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor 55e7985bc014 HEAD` true, exit 0 measured 2026-12-12;
  E2 segment position 23rd of 25).
- `git log --all -- studies/git22-wave27-landing-1212.md` returns exactly 1 commit
  (`55e7985`); the row-grep above returns the same single commit. No second commit in this
  clone touches the row or its file.
- `git diff 55e7985bc014 HEAD -- studies/git22-wave27-landing-1212.md` is empty
  (0 lines, measured 2026-12-12): the file at HEAD is byte-identical to the landed version.
  Squash equivalence here is therefore a checked fact about `55e7985`, recovered and
  verified in-clone — the brief's hub time (E1 stage 4) is consistent with it via the
  E3 cohort band, but no brief sha prefix was taken on trust because none was given.

### E5 — First-try or not

No FIX->todo flip is recorded for this row in the brief's accounting: this brief names the
HELP-blocked seats git13/git21/git28 (their blocked rows are separate from the rows those
seats landed in this wave) — git22 is not among them, and no FIX row is named for git22.
In-clone, the row has exactly one commit and its file one commit (E4). Board-side FIX
notes are not in this clone, so the honest claim is bounded: **no FIX round is visible in
clone or brief evidence — first-try on all available carriers**, with the board-note caveat
stated, not smoothed over. (The brief's 7 READY rows still awaiting verdicts at freeze —
git2/git3/git4/git5/git7/git8/git29 — are separate rows; neither list names git22, E6.)

### E6 — Freeze context carriers (brief-labelled; clone corroboration only where stated)

- 7 READY rows await verdicts at freeze (brief: git2/git3/git4/git5/git7/git8/git29).
  Verdict state is board-side and brief-only here. Clone-side, a following 7-commit
  first-parent segment sits after the git15 FIX commit: `2940135` (git29) 2026-12-12T03:39:14Z
  through `387d5f0` (git5) 2026-12-12T03:39:26Z, seats git29/git8/git3/git2/git4/git7/git5 —
  the same seven seats, git side present at HEAD before the 03:40:27Z probe. That
  corroborates the git side only; it does not settle any verdict.
- git15 pause/FIX (brief: FIX landed on fleet main `405c3d3`, supervisor patch, proof
  pending next burst run — evidence only). Clone-verified here: `405c3d3cb493` exists,
  committer 2026-12-12T03:33:12Z, subject names "FIX t_261212021054a428f4" — 399 s after
  this wave's last segment commit and 362 s before the following segment. No proof claim
  is made from it here.
- fill15/fill3/fill2 claimed-stuck BURST brief-404 rows (brief: 20 rows, mirror lag; wait
  for BRIEF-MIRROR). This row's own brief was readable, so no such wait applied here; the
  404 state of those other rows is brief-only evidence in this audit.
- Seat refill: LANDED 03:29:49Z (brief), OPEN=0 probe 03:40:27Z (brief, 638 s later,
  derived), this row filed 03:40:45Z (clone row-id clock, E1 stage 6) — the landing
  zeroed the seat and this refill study re-opened it inside one probe cycle.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill24b allocation, flip window, OPEN=0 probe freeze, 7-READY/git15/fill15 context) | 2026-12-12 | row t_2612120340457d664d brief: git22 allocation done 03:29:49Z; probe 03:40:27Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs; E5/E6 context |
| S2 | LANDED artifact of the audited row (git22): wave27 landing study | 2026-12-12 | `studies/git22-wave27-landing-1212.md:3-6,244-245` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `55e7985bc014` committer 2026-12-12T03:26:27Z, 1 file +245 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Wave segment brackets on main (same flush): first, neighbours, and 25th commits | 2026-12-12 | `6fcf5e0cd363` 03:24:53Z (git36, first), `5cb792f6e077` 03:26:15Z (git25) and `1a1c07f407ac` 03:26:31Z (git24) bracketing git22, `8818f13a4127` 03:26:33Z (git6, 25th) | tool (60d) | E2 segment position (23rd of 25); E3 band context |
| S5 | Same-wave allocated cohort carrier (git40): wave27 landing study landed in this wave | 2026-12-12 | `studies/git40-wave27-landing-1212.md` (commit `59c38b0edfe7`, 03:26:00Z clone, position 20) | tool (60d) | mid-wave offset step (221 s) in E3; cohort cross-check |
| S6 | Freeze-context commits after the wave: git15 FIX patch and the following 7-commit segment | 2026-12-12 | `405c3d3cb493` 03:33:12Z (FIX t_261212021054a428f4); `2940135` 03:39:14Z … `387d5f0` 03:39:26Z (clone) | tool (60d) | E6 git-side corroboration only; verdict/proof states stay brief-only |
| S7 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1–S6 at the 2026-12-12 reference |

Seven dated sources, all 2026-12-12, inside the 60-day tool class at the 2026-12-12
reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 23rd of the allocated 24 on both clocks** (E2): git first-parent order
   and hub LANDED-note order agree at all 24 allocated positions, so the lander's
   application order is the published flip order in this wave — no reordering to explain
   away. In the full 25-commit git segment it is also 23rd, but that denominator includes
   git6 after git24 in git order, so the matching numbers are a coincidence of position,
   not of denominator — both must still be named.
2. **The hub-note lag drifts with wave position; it is not a constant.** Offsets recompute
   to 232–233 s for the first 12 allocated rows, then decline to 200 s at git24 (git22
   202 s, second-lowest), because the git span (98 s) is wider than the hub span (66 s)
   and the wide late git gaps meet 3 s hub gaps (E3). Quoting "READY->LANDED = 202 s" for
   this row would be wrong twice: it measures the wrong interval and drops the board-side
   READY instant; quoting one cohort offset as "the" lag would also hide the drift.
3. **The squash verifies in-clone, recovered rather than trusted.** The brief gave no sha;
   `55e7985` is the only commit naming the row or touching its file, sits on first-parent
   main, and the file is unchanged at HEAD (E4).
4. **First-try on available carriers.** One commit, one file, git22 absent from the brief's
   HELP-blocked/FIX lists (E5) — with the board-note caveat kept attached.
5. **Filed-age differences are cohort artefacts.** git22's 3089 s filed->commit is
   second-highest in the 02:34:53Z–02:35:17Z cohort band (2989–3090 s); the 02:24 cohort's
   3609–3678 s spans and git1's 1939 s reflect filing time, not landing speed (E3).
6. **The seat zeroed and refilled inside one probe cycle.** LANDED 03:29:49Z, OPEN=0 at
   the 03:40:27Z probe (638 s later, derived), and this refill study's row was filed at
   03:40:45Z (18 s after the probe, E1) — the landing itself created the idle seat this
   audit now occupies. The 7-READY verdict freeze and the git15 FIX commit both sit
   between this wave and that probe on their own clocks (E6), and neither changes the
   git22 chain above.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10).
5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub LANDED-note order side by side with both clocks, named denominators (allocated-N vs full segment), and the per-row commit->note offset in wave order; flag any row whose two positions disagree or whose offset leaves the wave's own trend (here: 232–233 s early, drifting to 200 s at the tail from a 98 s git span compressed into a 66 s hub span) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. State READY->LANDED as a bound when the READY instant is board-side (here > 202 s); quote filed->commit (3089 s) and commit->note (202 s) as the measured points, never one merged latency, never a cohort offset without its wave position, and never compare filed ages across filing cohorts | 5 | 5 | 5 | 4 | 5 | **4.90** |
| R3. Recover and verify a LANDED sha in-clone before citing it: find it by row-grep when the brief gives none, then check it resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R4. Judge first-try on named carriers only: path-log and row-grep commit counts plus the brief's FIX/blocked lists — "no FIX visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 03:40:27Z), not from the LANDED note — the gap LANDED->probe (638 s) and probe->refill filing (18 s) are scheduling facts with their own clock (E1 stages 4–6) | 4 | 4 | 5 | 4 | 5 | **4.30** |

**Winner: R1 first.** It is the only rule that catches both failure shapes this
wave could have hidden — silent reordering between git push and hub flip, and
latency numbers computed across clocks, cohorts or wave positions — with one table
at freeze. First executable step: attach the E2/E3 table form (row id, git segment
position + denominator, committer time, hub LANDED time, offset) to the next
wave-freeze note, starting with the drift flag from this cohort (early offsets
232–233 s, tail 200 s; allocated git span 98 s vs hub span 66 s) replaced by that
wave's own recomputed band, hub times for the full segment included when the brief
supplies them.

## Risks and open questions

- The READY instant, and any SEEN/BURST/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 202 s) until the leader reads the board chain. Nothing here
  invents those instants.
- The 200–233 s band and its drift are recomputed from brief hub times for the
  allocated 24 only; the 25th segment row (git6, `8818f13`) has no per-row brief
  hub time in this allocation (only the brief's 25-row window end 03:29:55Z), so
  its offset is unknown here — which is precisely R1's flag to close by publishing
  the full-segment hub list at freeze.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note
  that left no git trace would not appear here.
- The row-id clock (E1 stages 1 and 6) assumes row ids encode filing time (the
  house convention in S2's cohort analysis); if a row were re-filed under a new
  id, filed->commit follows the new id.
- E6's following-segment and git15-FIX observations corroborate git-side presence
  only; the 7-READY verdict state and the git15 proof state remain brief-only
  (proof pending next burst run, per brief) and are not settled here.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave29-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave29-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave29-landing-1212.md` added (harness `opencode.json` edit excluded, gates kept outside repo)

## FILES

- studies/git22-wave29-landing-1212.md (new)

## READY line

READY burst/t_2612120340457d664d — branch above; sha and CHECK output on the
board note for this row (t_2612120340457d664d).