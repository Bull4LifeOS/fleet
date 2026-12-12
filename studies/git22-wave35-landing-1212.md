# Git22 wave35 landing audit (1212): the 05:44:21Z flip of t_261212044811b7290d, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212054922e71b3d · Slug: `git22-wave35-landing-1212`
Subject row (audited land): t_261212044811b7290d · LANDED sha (clone-verified): `0dc8334c3318` at done flip 2026-12-12T05:44:21Z (brief time; git commit 2026-12-12T05:41:06Z, E1)
Subject artifact: `studies/git22-wave33-landing-1212.md` (the row's own landed study, study date 2026-12-12, its `:1-6`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave35-landing-1212.md`
absent and no `*wave35*` file exists in this clone (measured 2026-12-12T05:56:41Z), so
this row writes it; if the same file lands first from another row, this row writes
nothing and says so. Hub/board notes are not in this clone, so every board-side instant
is labelled `brief` and every clone-side instant is labelled `clone` — never merged.
Freezes stated with every count: hub flip window 2026-12-12T05:43:28Z–05:44:26Z (brief
intent: the burst lander landed 25 git rows, 58 s span; the 23 allocated done times in
this row's brief span the same window, git34 first at 05:43:28Z to git28 last at
05:44:26Z), leader probe freeze 2026-12-12T05:48:55Z (brief: OPEN=0 for each of the 23
allocated seats). Clone scan for this audit: HEAD `7b37e40f2c6d` at
2026-12-12T05:52:54Z, first-parent main history (clone); freeze taken at
2026-12-12T05:56:41Z. A pre-existing unstaged `opencode.json` harness edit sits in this
worktree (measured 2026-12-12); it is seat runtime config, not row work, is restored
before commit, and is neither committed nor counted here (precedent
`studies/git22-wave33-landing-1212.md:17-20`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own wave35 landing — row t_261212044811b7290d, done flip
  2026-12-12T05:44:21Z (brief) — from its note chain as far as the carriers allow
  (filed -> READY -> LANDED note), with READY->LANDED latency as a bound, first-try or
  not, brief-404/mirror lag if any touched this row, and squash equivalence verified
  in-clone rather than assumed (this brief gives no LANDED sha for this row, only the
  done time, so the sha is recovered from the clone and checked). Done-when: evidence
  table (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in class,
  ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status`
  showing only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone on main
  (`studies/git22-wave33-landing-1212.md`, single commit `0dc8334c3318`), and the landing
  segment is replayable from first-parent main history plus the brief's 23 allocated
  done times. The only new work is the git22-specific chain audit, the cohort offset
  recomputation, and the equivalence check. No new mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): done flip for this row and the other 22 allocated
  rows, flip window 05:43:28Z–05:44:26Z, OPEN=0 probe 05:48:55Z, fill16b brief-404 /
  HELP-blocked / git15 context. (b) measured in this clone 2026-12-12: commit
  `0dc8334c3318` (committer 2026-12-12T05:41:06Z, 1 file, +307), the 25-commit
  first-parent segment, ancestor/diff checks, path-log and row-grep counts.
  (c) recomputed this run with `python3` from (a)+(b): positions, offsets, filed->commit
  and commit->done intervals (inputs printed in Evidence). The READY instant and any
  claim/SEEN/mirror board notes are board-side and not in this repo, so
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
  note in the file, as in `studies/git22-wave33-landing-1212.md:58-61`.)

## Question

Row t_261212044811b7290d was one of the 25 git rows the burst lander flipped done
2026-12-12T05:43:28Z–05:44:26Z (brief), allocated to fill23 seats in this row's brief
including git22 at 05:44:21Z. Where did git22's row sit in that wave on each clock, how
long did each stage take, was it first-try, did brief-404/mirror lag touch it, and does
a squash commit in this clone actually verify as this row's land?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T04:48:11Z | clone (row-id clock `t_261212044811b7290d`) | encoded in the row id itself (S7) |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded below by stage 3 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T05:41:06Z | clone (`0dc8334c3318` committer time, -0500 converted) | `git show 0dc8334c3318` |
| 4 | LANDED / done hub note | 2026-12-12T05:44:21Z | brief (allocation: git22 done 05:44:21Z) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T05:48:55Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |
| 6 | This study's row filed | 2026-12-12T05:49:22Z | clone (row-id clock `t_261212054922e71b3d`) | 27 s after the probe; 301 s after stage 4 |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
3175 s; squash commit -> done note 195 s; filed -> done note 3370 s. Stage 2 (READY)
has no instant in any in-clone carrier — the landed artifact itself records its READY
line as board-note-only (`studies/git22-wave33-landing-1212.md:306-307`), so no READY
instant is invented here. Claim/SEEN/mirror instants are likewise absent board-side;
no chain stage is filled from assumption.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent main): 25 consecutive commits
2026-12-12T05:39:23Z (`627154fdc740`, git34, first) through 2026-12-12T05:41:18Z
(`e52887505a18`, git28, last; 115 s span) — exactly the brief's "25 git rows", of which
23 are allocated in this row's brief and 2 are not (git4 `1ef064a27f6a` at 05:39:45Z,
row t_261212044800e900ee; git9 `5cdc6a264657` at 05:40:02Z, row t_261212045310f90bc4).
**git22 `0dc8334c3318` is 23rd of 25** in that segment.

Allocated-23 order: git first-parent order and hub done-note order agree at every
position checked — git34 1st (git 05:39:23Z clone / hub 05:43:28Z brief), git18 2nd,
git32 3rd, git13 4th, git20 5th, git35 6th, git39 7th, git26 8th, git24 9th, git19 10th,
git31 11th, git12 12th, git40 13th, git3 14th, git17 15th, git27 16th, git6 17th,
git29 18th, git30 19th, git21 20th, **git22 21st of 23 on both clocks**
(`0dc8334c3318` 05:41:06Z clone / 05:44:21Z brief), git23 22nd, git28 last
(05:44:26Z brief). The two orderings agree for this row and at every allocated
position, so the lander applied the allocated rows in hub-note order. Position claims
must still name the denominator ("23rd of 25" on the segment clock, "21st of 23" on
both allocated clocks — the two extra segment rows are why the denominators differ).

### E3 — Cohort offset band (recomputed: brief done time minus git committer time, allocated 23)

Inputs: brief per-seat done times (allocation list) and `git log` committer times for
the 23 rows, each row-grep returning exactly 1 commit. Recomputed 2026-12-12: offsets
span **188–245 s** across the allocated cohort (git34 245 s highest at segment head;
git22 195 s; git23 192 s; git28 188 s lowest at segment tail). The drift falls with
wave position (-57 s), because the allocated git commits span 115 s
(05:39:23Z–05:41:18Z clone) while their hub flips span only 58 s
(05:43:28Z–05:44:26Z brief), so the hub span is compressed relative to the git span and
the offset narrows across the segment. Stage 3 -> stage 4 is a drifting hub-note lag
behind the git push in this wave; quoting wave33's 124–130 s band
(`studies/git22-wave33-landing-1212.md:121-130`) for wave35 would understate this
wave's lag by ~60–115 s.

Consequence for latency: READY->LANDED (hub) is strictly greater than the
commit->note lag, because READY precedes the lander's squash commit by construction —
i.e. READY->LANDED > 195 s for this row (lower bound only; the READY instant is
board-side, E1 stage 2). Any single-number READY latency quoted from git time alone
would silently absorb this 195 s note lag, and any offset quoted without its position
in the wave would hide the 245 s -> 188 s drift.

### E4 — Squash equivalence, verified (not assumed; the brief gives no sha for this row)

- The brief-supplied identifiers are the row id and hub time only, so the sha is
  recovered from the clone: `git log --all --grep=t_261212044811b7290d` returns
  exactly 1 commit, `0dc8334c3318`, whose subject names this row: "SL-GOAL study
  git22-wave33-landing-1212 [fill11] (burst agent git22, row
  t_261212044811b7290d)" — 1 file changed, 307 insertions
  (`studies/git22-wave33-landing-1212.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor 0dc8334c3318 HEAD` exit 0, measured 2026-12-12;
  E2 segment position 23rd of 25).
- `git log --all -- studies/git22-wave33-landing-1212.md` returns exactly 1 commit
  (`0dc8334`); the row-grep above returns the same single commit. No second commit
  in this clone touches the row or its file.
- `git diff 0dc8334c3318 HEAD -- studies/git22-wave33-landing-1212.md` is empty
  (0 lines, measured 2026-12-12): the file at HEAD is byte-identical to the landed
  version. Squash equivalence here is therefore a checked fact about `0dc8334`,
  recovered and verified in-clone — the brief's hub time (E1 stage 4) is consistent
  with it via the E3 cohort band, but no brief sha prefix was taken on trust because
  none was given.

### E5 — First-try or not; brief-404 / mirror lag for this row

No FIX->todo flip is recorded for this row in the brief's accounting: this brief names
the HELP-blocked seats (7 still blocked, git13/git28/git29 seats where applicable,
blocked rows separate) — git22 is not among them, and no FIX row is named for git22.
In-clone, the row has exactly one commit and its file one commit (E4). Board-side FIX
notes are not in this clone, so the honest claim is bounded: **no FIX round is visible
in clone or brief evidence — first-try on all available carriers**, with the board-note
caveat stated, not smoothed over.

Brief-404 / mirror lag: this row's own brief (the fill23 allocation carrying this
audit) was readable in full, so no BRIEF-MIRROR wait applied to git22's subject
chain here. The brief separately lists fill16b rows claimed-stuck on BURST brief-404
(mirror lag) and instructs waiting for BRIEF-MIRROR for those rows if the same symptom
appears — none of that list names t_261212044811b7290d. Mirror lag therefore explains
no part of git22's E1 intervals; the 3175 s filed->commit is cohort age (E1 stage 1
04:48:11Z against the 05:39:23Z segment head), not a mirror wait evidenced anywhere.

### E6 — Freeze context carriers (brief-labelled; clone corroboration only where stated)

- Seat refill: done 05:44:21Z (brief), OPEN=0 probe 05:48:55Z (brief, 274 s later,
  derived), this row filed 05:49:22Z (clone row-id clock, E1 stage 6, 27 s after the
  probe) — the landing zeroed the seat and this refill study re-opened it inside one
  probe cycle.
- git13/git28/git29 separate blocked rows (brief: HELP-blocked 7 still blocked, git13/
  28/29 seats below where applicable, blocked rows separate). Clone-side, those seats'
  wave35 rows landed in this segment (git13 `c4052dd5252f` 05:39:39Z, git29
  `7c4146401d92` 05:40:49Z, git28 `e52887505a18` 05:41:18Z last) — those lands are
  different rows from the blocked rows, and neither fact settles the blocked rows'
  state, which stays brief-only here.
- git15 row (brief: todo re-offered; FIX closed, main `3adb381`; orchestrator resume
  pending engine — evidence only). No git15 commit is needed for, or claimed by, the
  git22 chain above; recorded as freeze context only.
- The ~10 READY rows still awaiting verdicts at freeze (brief) are likewise context
  only for git22: cited at the 2026-12-12T05:48:55Z probe freeze above, and this audit
  does not wait on them.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill23 allocation, flip window, OPEN=0 probe freeze) | 2026-12-12 | row t_261212054922e71b3d brief: git22 done 05:44:21Z; probe 05:48:55Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs; E5/E6 context |
| S2 | LANDED artifact of the audited row (git22): wave33 landing study | 2026-12-12 | `studies/git22-wave33-landing-1212.md:1-6,306-307` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `0dc8334c3318` committer 2026-12-12T05:41:06Z, 1 file +307 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Wave segment brackets on main (same flush): first, neighbour, and last commits | 2026-12-12 | `627154fdc740` 05:39:23Z (git34, first), `4bc3a2fbf7d4` 05:41:01Z (git21, before git22), `e52887505a18` 05:41:18Z (git28, last) | tool (60d) | E2 segment position (23rd of 25); E3 band edges |
| S5 | Clone HEAD carrying the segment (freeze for ancestor/diff checks) | 2026-12-12 | `7b37e40f2c6d` committer 2026-12-12T05:52:54Z (clone) | tool (60d) | E4 ancestor/diff-to-HEAD checks; freeze |
| S6 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1–S5 at the 2026-12-12 reference |
| S7 | Row-id filing-clock convention used for E1 stages 1 and 6 | 2026-12-12 | `tests/test_fill23_claim_to_land_1210.py:147-148` (first 12 digits as YYMMDDHHMMSS UTC) | tool (60d) | filed instants; this row's filing instant |

Seven dated sources, all 2026-12-12, inside the 60-day tool class at the 2026-12-12
reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 21st of the allocated 23 on both clocks, 23rd of the full 25-commit
   segment.** (E2): git first-parent order and hub done-note order agree at all 23
   allocated positions, and the segment is exactly the brief's 25 rows — the 23
   allocated plus git4 and git9, neither allocated in this brief. Denominators must
   still be named; their difference (23 vs 25) is the two unallocated segment rows.
2. **Git22 carries a near-tail hub-note offset (195 s) in a falling 188–245 s band.**
   Offsets recompute to 188–245 s across the 23 allocated rows, because the hub span
   (58 s) is compressed against the git span (115 s) this wave — the opposite drift
   sign to wave33's rising 124–130 s band (`studies/git22-wave33-landing-1212.md:121-126`).
   Quoting "READY->LANDED = 195 s" for this row would be wrong twice: it measures the
   wrong interval and drops the board-side READY instant; quoting wave33's band for
   wave35 would understate lag by ~60–115 s.
3. **The squash verifies in-clone, recovered rather than trusted.** The brief gave
   no sha; `0dc8334` is the only commit naming the row or touching its file, sits
   on first-parent main, and the file is unchanged at HEAD (E4).
4. **First-try on available carriers; no mirror lag on this row.** One commit, one
   file, git22 absent from the brief's HELP/FIX/404 lists, and this row's own brief
   readable end-to-end (E5) — with the board-note caveat kept attached.
5. **The seat zeroed and refilled inside one probe cycle.** Done 05:44:21Z,
   OPEN=0 at the 05:48:55Z probe (274 s later, derived), and this refill study's row
   was filed at 05:49:22Z (27 s after the probe, E1) — the landing itself created
   the idle seat this audit now occupies.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10).
5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub done-note order side by side with both clocks, named denominators (allocated-N vs full segment), and the per-row commit->note offset in wave order; flag any row whose two positions disagree, whose offset leaves the wave's own trend (here: 188–245 s falling, git22 195 s near the tail, from a 115 s git span compressed to a 58 s hub span), or any segment row the allocation does not name (here git4 and git9 make 25 from 23) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. State READY->LANDED as a bound when the READY instant is board-side (here > 195 s); quote filed->commit (3175 s) and commit->note (195 s) as the measured points, never one merged latency, never a cohort offset without its wave position, and never borrow a prior wave's offset band | 5 | 5 | 5 | 4 | 5 | **4.90** |
| R3. Recover and verify a LANDED sha in-clone before citing it: find it by row-grep when the brief gives none, then check it resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R4. Judge first-try and mirror lag on named carriers only: path-log and row-grep commit counts plus the brief's FIX/blocked/404 lists — "no FIX or mirror wait visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 05:48:55Z), not from the done note — the gap done->probe (274 s) and probe->refill filing (27 s) are scheduling facts with their own clock (E1 stages 4–6) | 4 | 4 | 5 | 4 | 5 | **4.30** |

**Winner: R1 first.** It is the only rule that catches all three failure shapes
this wave could have hidden — silent reordering between git push and hub flip,
latency numbers computed across clocks, cohorts or wave positions, and segment
rows (git4, git9) that the allocation does not name — with one table at freeze.
First executable step: attach the E2/E3 table form (row id, git segment position +
denominator, committer time, hub done time, offset) to the next wave-freeze note,
starting with the drift flag from this cohort (offsets 188–245 s falling; allocated
git span 115 s vs hub span 58 s) replaced by that wave's own recomputed band, hub
times for the full segment included when the brief supplies them.

## Risks and open questions

- The READY instant, and any claim/SEEN/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 195 s) until the leader reads the board chain. Nothing here
  invents those instants.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note that
  left no git trace would not appear here.
- The two unallocated segment rows (git4, git9, E2) are accounted for here only as
  segment members; which brief allocated them is outside this row's brief and is
  not claimed.
- The row-id clock (E1 stages 1 and 6) assumes row ids encode filing time (the
  house convention in S7); if a row were re-filed under a new id, filed->commit
  follows the new id.
- E6's git13/git28/git29-blocked-row, git15 and fill16b-404 observations are
  brief-labelled freeze context; their board-side states are not settled here and
  none changes the git22 chain above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave35-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave35-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave35-landing-1212.md` added (harness `opencode.json` edit restored before commit, gates kept outside repo)

## FILES

- studies/git22-wave35-landing-1212.md (new)

## READY line

READY burst/t_261212054922e71b3d — branch above; sha and CHECK output on the
board note for this row (t_261212054922e71b3d).
