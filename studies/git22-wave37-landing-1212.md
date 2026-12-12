# Git22 wave37 landing audit (1212): the 06:19:19Z flip of t_261212054922e71b3d, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212062334473e46 · Slug: `git22-wave37-landing-1212`
Subject row (audited land): t_261212054922e71b3d · LANDED sha (clone-verified): `18fd2f15791c` at done flip 2026-12-12T06:19:19Z (brief time; git commit 2026-12-12T06:13:11Z, E1)
Subject artifact: `studies/git22-wave35-landing-1212.md` (the row's own landed study, study date 2026-12-12, its `:1-6`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave37-landing-1212.md`
absent and no `*wave37*` file exists in this clone (measured 2026-12-12T06:56:12Z), so
this row writes it; if the same file lands first from another row, this row writes
nothing and says so. Hub/board notes are not in this clone, so every board-side instant
is labelled `brief` and every clone-side instant is labelled `clone` — never merged.
Freezes stated with every count: hub flip window 2026-12-12T06:18:08Z–06:20:17Z (brief
intent: the burst lander landed 25+ git rows, done_at 06:18:08Z–06:20:17Z checker-counted,
wave may have continued; the 23 allocated done times in this row's brief span the same
window, git2 first at 06:18:08Z to git40 last at 06:20:17Z), leader probe freeze
2026-12-12T06:23:03Z (brief: OPEN=0 for each of the 23 allocated seats). Clone scan for
this audit: HEAD `406e28280acd` at 2026-12-12T06:53:20Z (01:53:20-0500 converted),
first-parent main history (clone); freeze taken at 2026-12-12T06:56:12Z. A pre-existing
unstaged `opencode.json` harness edit sits in this worktree (measured 2026-12-12); it is
seat runtime config, not row work, is restored before commit, and is neither committed
nor counted here (precedent `studies/git22-wave35-landing-1212.md:19-22`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own wave37 landing — row t_261212054922e71b3d, done flip
  2026-12-12T06:19:19Z (brief) — from its note chain as far as the carriers allow
  (filed -> READY -> LANDED note), with READY->LANDED latency as a bound, first-try or
  not, brief-404/mirror lag if any touched this row, and squash equivalence verified
  in-clone rather than assumed (this brief gives no LANDED sha for this row, only the
  done time, so the sha is recovered from the clone and checked). Done-when: evidence
  table (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in class,
  ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status`
  showing only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone on main
  (`studies/git22-wave35-landing-1212.md`, single commit `18fd2f15791c`), and the landing
  segment is replayable from first-parent main history plus the brief's 23 allocated
  done times. The only new work is the git22-specific chain audit, the cohort offset
  recomputation, and the equivalence check. No new mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): done flip for this row and the other 22 allocated
  rows, flip window 06:18:08Z–06:20:17Z, OPEN=0 probe 06:23:03Z, ~26 claimed git rows
  post-wave snapshot, fill16b brief-404 / HELP-blocked / git15 context. (b) measured in
  this clone 2026-12-12: commit `18fd2f15791c` (committer 2026-12-12T06:13:11Z, 1 file,
  +287), the 25-commit first-parent segment, ancestor/diff checks, path-log and row-grep
  counts. (c) recomputed this run with `python3` from (a)+(b): positions, offsets,
  filed->commit and commit->done intervals (inputs printed in Evidence). The READY
  instant and any claim/SEEN/mirror board notes are board-side and not in this repo, so
  READY->LANDED is stated as a bound, never a point value.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain from
  row-id clock + git + brief done flip, clocks kept separate; (3) recompute the
  23-row allocated offset band and both orderings, and locate this row in the full
  25-commit segment; (4) verify squash equivalence (ancestor, diff-to-HEAD, path log);
  (5) rank landing-audit rules on stated criteria; (6) brief CHECK, freshness check,
  full suite via checker sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row ids + timestamps
  and brief/clone labels and freeze times; >= 5 dated sources inside their age class
  (freshness exit 0 at 2026-12-12); ranked conclusion with the do-first rule named
  first; committed diff is this studies file only; full suite green.
  (`tools/test_study_door.py` does not exist in this clone — `tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12 — so FIRST-GO is discharged by this
  note in the file, as in `studies/git22-wave35-landing-1212.md:59-61`.)

## Question

Row t_261212054922e71b3d was one of the 25+ git rows the burst lander flipped done
2026-12-12T06:18:08Z–06:20:17Z (brief), allocated to fill23b seats in this row's brief
including git22 at 06:19:19Z. Where did git22's row sit in that wave on each clock, how
long did each stage take, was it first-try, did brief-404/mirror lag touch it, and does
a squash commit in this clone actually verify as this row's land?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T05:49:22Z | clone (row-id clock `t_261212054922e71b3d`) | encoded in the row id itself (S7) |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded below by stage 3 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T06:13:11Z | clone (`18fd2f15791c` committer time, -0500 converted) | `git show 18fd2f15791c` |
| 4 | LANDED / done hub note | 2026-12-12T06:19:19Z | brief (allocation: git22 done 06:19:19Z) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T06:23:03Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |
| 6 | This study's row filed | 2026-12-12T06:23:34Z | clone (row-id clock `t_261212062334473e46`) | 31 s after the probe; 255 s after stage 4 |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
1429 s; squash commit -> done note 368 s; filed -> done note 1797 s. Stage 2 (READY)
has no instant in any in-clone carrier — the landed artifact itself records its READY
line as board-note-only (`studies/git22-wave35-landing-1212.md:284-287`), so no READY
instant is invented here. Claim/SEEN/mirror instants are likewise absent board-side;
no chain stage is filled from assumption.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent main): 25 consecutive commits
2026-12-12T06:09:55Z (`efb463ecee18`, git2, first) through 2026-12-12T06:15:43Z
(`1bea9e646745`, git40, last; 348 s span), bounded on the older side by
`2a2d6991d561` at 05:54:36Z and on the newer side by `8a57cfb35e2f` at 06:24:38Z (both
clone, first-parent gaps of 919 s and 535 s against the segment's own spacing) —
exactly the brief's "25 git rows", of which 23 are allocated in this row's brief and 2
are not (git3 `9a4dd8a103e9` at 06:11:33Z, row t_2612120552575c3eae; git6 `375a53e85349`
at 06:15:23Z, row t_261212055258ad8e44). **git22 `18fd2f15791c` is 13th of 25** in that
segment.

Allocated-23 order: git first-parent order and hub done-note order agree at every
position checked — git2 1st (git 06:09:55Z clone / hub 06:18:08Z brief, the brief's
FIRST flip counted), git4 2nd, git1 3rd, git5 4th, git7 5th, git33 6th, git20 7th,
git32 8th, git26 9th, git28 10th, git13 11th, **git22 12th of 23 on both clocks**
(`18fd2f15791c` 06:13:11Z clone / 06:19:19Z brief), git12 13th, git14 14th, git36 15th,
git16 16th, git19 17th, git37 18th, git17 19th, git34 20th, git23 21st, git39 22nd,
git40 last (06:20:17Z brief). The two orderings agree for this row and at every
allocated position, so the lander applied the allocated rows in hub-note order.
Position claims must still name the denominator ("13th of 25" on the segment clock,
"12th of 23" on both allocated clocks — the two extra segment rows, git3 before git7
and git6 between git23 and git39, are why the denominators differ).

### E3 — Cohort offset band (recomputed: brief done time minus git committer time, allocated 23)

Inputs: brief per-seat done times (allocation list) and `git log` committer times for
the 23 rows, each row-grep returning exactly 1 commit. Recomputed 2026-12-12: offsets
span **274–493 s** across the allocated cohort (git2 493 s highest at segment head;
git22 368 s; git40 274 s lowest at segment tail). The drift falls with wave position
(-219 s), because the allocated git commits span 348 s (06:09:55Z–06:15:43Z clone)
while their hub flips span only 129 s (06:18:08Z–06:20:17Z brief), so the hub span is
compressed relative to the git span and the offset narrows across the segment. Stage 3
-> stage 4 is a drifting hub-note lag behind the git push in this wave; quoting
wave35's 188–245 s band (`studies/git22-wave35-landing-1212.md:113-123`) for wave37
would understate this wave's lag by ~86–248 s.

Consequence for latency: READY->LANDED (hub) is strictly greater than the
commit->note lag, because READY precedes the lander's squash commit by construction —
i.e. READY->LANDED > 368 s for this row (lower bound only; the READY instant is
board-side, E1 stage 2). Any single-number READY latency quoted from git time alone
would silently absorb this 368 s note lag, and any offset quoted without its position
in the wave would hide the 493 s -> 274 s drift.

### E4 — Squash equivalence, verified (not assumed; the brief gives no sha for this row)

- The brief-supplied identifiers are the row id and hub time only, so the sha is
  recovered from the clone: `git log --all --grep=t_261212054922e71b3d` returns
  exactly 1 commit, `18fd2f15791c`, whose subject names this row: "SL-GOAL study
  git22-wave35-landing-1212 [fill23] (burst agent git22, row
  t_261212054922e71b3d)" — 1 file changed, 287 insertions
  (`studies/git22-wave35-landing-1212.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor 18fd2f15791c HEAD` exit 0, measured 2026-12-12;
  E2 segment position 13th of 25).
- `git log --all -- studies/git22-wave35-landing-1212.md` returns exactly 1 commit
  (`18fd2f1`); the row-grep above returns the same single commit. No second commit
  in this clone touches the row or its file.
- `git diff 18fd2f15791c HEAD -- studies/git22-wave35-landing-1212.md` is empty
  (0 lines, measured 2026-12-12): the file at HEAD is byte-identical to the landed
  version. Squash equivalence here is therefore a checked fact about
  `18fd2f15791c`, recovered and verified in-clone — the brief's hub time (E1 stage 4)
  is consistent with it via the E3 cohort band, but no brief sha prefix was taken on
  trust because none was given.

### E5 — First-try or not; brief-404 / mirror lag for this row

No FIX->todo flip is recorded for this row in the brief's accounting: this brief names
the HELP-blocked seats (7 still blocked, git13/git28 seats where applicable, blocked
rows separate) — git22 is not among them, and no FIX row is named for git22. In-clone,
the row has exactly one commit and its file one commit (E4). Board-side FIX notes are
not in this clone, so the honest claim is bounded: **no FIX round is visible in clone
or brief evidence — first-try on all available carriers**, with the board-note caveat
stated, not smoothed over.

Brief-404 / mirror lag: this row's own brief (the fill23b allocation carrying this
audit) was readable in full, so no BRIEF-MIRROR wait applied to git22's subject chain
here. The brief separately lists fill16b/fill5b rows claimed-stuck on BURST brief-404
(mirror lag) and instructs waiting for BRIEF-MIRROR for those rows if the same symptom
appears — none of that list names t_261212054922e71b3d. Mirror lag therefore explains
no part of git22's E1 intervals; the 1429 s filed->commit is cohort age (E1 stage 1
05:49:22Z against the 06:09:55Z segment head), not a mirror wait evidenced anywhere.

### E6 — Freeze context carriers (brief-labelled; clone corroboration only where stated)

- Seat refill: done 06:19:19Z (brief), OPEN=0 probe 06:23:03Z (brief, 224 s later,
  derived), this row filed 06:23:34Z (clone row-id clock, E1 stage 6, 31 s after the
  probe) — the landing zeroed the seat and this refill study re-opened it inside one
  probe cycle.
- git13/git28 separate blocked rows (brief: HELP-blocked 7 still blocked, git13/28
  seats below where applicable, blocked rows separate; this brief flags both seats'
  allocations with "note your separate blocked row"). Clone-side, those seats'
  wave37 rows landed in this segment (git13 `8c4b27b815de` 06:12:55Z, git28
  `b0fa3ec22148` 06:12:45Z) — those lands are different rows from the blocked rows,
  and neither fact settles the blocked rows' state, which stays brief-only here.
- git15 row (brief: todo re-offered; FIX closed, main `3adb381`; orchestrator resume
  pending engine — evidence only). No git15 commit is needed for, or claimed by, the
  git22 chain above; recorded as freeze context only.
- The ~26 claimed git rows still awaiting verdicts post-wave (brief snapshot) are
  likewise context only for git22: cited at the 2026-12-12T06:23:03Z probe freeze
  above, and this audit does not wait on them.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill23b allocation, flip window, OPEN=0 probe freeze) | 2026-12-12 | row t_261212062334473e46 brief: git22 done 06:19:19Z; probe 06:23:03Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs; E5/E6 context |
| S2 | LANDED artifact of the audited row (git22): wave35 landing study | 2026-12-12 | `studies/git22-wave35-landing-1212.md:1-6,284-287` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `18fd2f15791c` committer 2026-12-12T06:13:11Z, 1 file +287 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Wave segment brackets on main (same flush): first, neighbours, and last commits | 2026-12-12 | `efb463ecee18` 06:09:55Z (git2, first), `8c4b27b815de` 06:12:55Z (git13, before git22), `eea772fd2bc4` 06:13:24Z (git12, after git22), `1bea9e646745` 06:15:43Z (git40, last) | tool (60d) | E2 segment position (13th of 25); E3 band edges |
| S5 | Clone HEAD carrying the segment (freeze for ancestor/diff checks) | 2026-12-12 | `406e28280acd` committer 2026-12-12T06:53:20Z (clone) | tool (60d) | E4 ancestor/diff-to-HEAD checks; freeze |
| S6 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1–S5 at the 2026-12-12 reference |
| S7 | Row-id filing-clock convention used for E1 stages 1 and 6 | 2026-12-12 | `tests/test_fill23_claim_to_land_1210.py:147-148` (first 12 digits as YYMMDDHHMMSS UTC) | tool (60d) | filed instants; this row's filing instant |

Seven dated sources, all 2026-12-12, inside the 60-day tool class at the 2026-12-12
reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 12th of the allocated 23 on both clocks, 13th of the full 25-commit
   segment.** (E2): git first-parent order and hub done-note order agree at all 23
   allocated positions, and the segment is exactly the brief's 25 rows — the 23
   allocated plus git3 and git6, neither allocated in this brief. Denominators must
   still be named; their difference (23 vs 25) is the two unallocated segment rows.
2. **Git22 carries a mid-wave hub-note offset (368 s) in a falling 274–493 s band.**
   Offsets recompute to 274–493 s across the 23 allocated rows, because the hub span
   (129 s) is compressed against the git span (348 s) this wave — the same falling
   drift sign as wave35's 188–245 s band (`studies/git22-wave35-landing-1212.md:113-123`)
   but ~86–248 s higher at both edges. Quoting "READY->LANDED = 368 s" for this row
   would be wrong twice: it measures the wrong interval and drops the board-side
   READY instant; quoting wave35's band for wave37 would understate lag by ~86–248 s.
3. **The squash verifies in-clone, recovered rather than trusted.** The brief gave
   no sha; `18fd2f1` is the only commit naming the row or touching its file, sits
   on first-parent main, and the file is unchanged at HEAD (E4).
4. **First-try on available carriers; no mirror lag on this row.** One commit, one
   file, git22 absent from the brief's HELP/FIX/404 lists, and this row's own brief
   readable end-to-end (E5) — with the board-note caveat kept attached.
5. **The seat zeroed and refilled inside one probe cycle.** Done 06:19:19Z,
   OPEN=0 at the 06:23:03Z probe (224 s later, derived), and this refill study's row
   was filed at 06:23:34Z (31 s after the probe, E1) — the landing itself created
   the idle seat this audit now occupies.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10).
5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub done-note order side by side with both clocks, named denominators (allocated-N vs full segment), and the per-row commit->note offset in wave order; flag any row whose two positions disagree, whose offset leaves the wave's own trend (here: 274–493 s falling, git22 368 s mid-wave, from a 348 s git span compressed to a 129 s hub span), or any segment row the allocation does not name (here git3 and git6 make 25 from 23) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. State READY->LANDED as a bound when the READY instant is board-side (here > 368 s); quote filed->commit (1429 s) and commit->note (368 s) as the measured points, never one merged latency, never a cohort offset without its wave position, and never borrow a prior wave's offset band | 5 | 5 | 5 | 4 | 5 | **4.90** |
| R3. Recover and verify a LANDED sha in-clone before citing it: find it by row-grep when the brief gives none, then check it resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R4. Judge first-try and mirror lag on named carriers only: path-log and row-grep commit counts plus the brief's FIX/blocked/404 lists — "no FIX or mirror wait visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 06:23:03Z), not from the done note — the gap done->probe (224 s) and probe->refill filing (31 s) are scheduling facts with their own clock (E1 stages 4–6) | 4 | 4 | 5 | 4 | 5 | **4.30** |

**Winner: R1 first.** It is the only rule that catches all three failure shapes
this wave could have hidden — silent reordering between git push and hub flip,
latency numbers computed across clocks, cohorts or wave positions, and segment
rows (git3, git6) that the allocation does not name — with one table at freeze.
First executable step: attach the E2/E3 table form (row id, git segment position +
denominator, committer time, hub done time, offset) to the next wave-freeze note,
starting with the drift flag from this cohort (offsets 274–493 s falling; allocated
git span 348 s vs hub span 129 s) replaced by that wave's own recomputed band, hub
times for the full segment included when the brief supplies them.

## Risks and open questions

- The READY instant, and any claim/SEEN/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 368 s) until the leader reads the board chain. Nothing here
  invents those instants.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note that
  left no git trace would not appear here.
- The two unallocated segment rows (git3, git6, E2) are accounted for here only as
  segment members; which brief allocated them is outside this row's brief and is
  not claimed. The brief's "25+ … wave may have continued" (the next first-parent
  commit sits 535 s after the segment tail, E2) is likewise not settled here.
- The row-id clock (E1 stages 1 and 6) assumes row ids encode filing time (the
  house convention in S7); if a row were re-filed under a new id, filed->commit
  follows the new id.
- E6's git13/git28-blocked-row, git15 and fill16b-404 observations are
  brief-labelled freeze context; their board-side states are not settled here and
  none changes the git22 chain above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave37-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave37-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave37-landing-1212.md` added (harness `opencode.json` edit restored before commit, gates kept outside repo)

## FILES

- studies/git22-wave37-landing-1212.md (new)

## READY line

READY burst/t_261212062334473e46 — branch above; sha and CHECK output on the
board note for this row (t_261212062334473e46).
