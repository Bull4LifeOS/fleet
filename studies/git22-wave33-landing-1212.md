# Git22 wave33 landing audit (1212): the 04:41:25Z flip of t_2612120340457d664d, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212044811b7290d · Slug: `git22-wave33-landing-1212`
Subject row (audited land): t_2612120340457d664d · LANDED sha (clone-verified): `673ad4ebe17e` at done flip 2026-12-12T04:41:25Z (brief time; git commit 2026-12-12T04:39:21Z, E1)
Subject artifact: `studies/git22-wave29-landing-1212.md` (the row's own landed study, study date 2026-12-12, its `:1-6`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave33-landing-1212.md`
absent and no `*wave33*` file exists in this clone, so this row writes it; if the same file
lands first from another row, this row writes nothing further and says so. Hub/board notes
are not in this clone, so every board-side instant is labelled `brief` and every clone-side
instant is labelled `clone` — never merged. Freezes stated with every count: hub flip window
2026-12-12T04:41:14Z–04:41:45Z (brief intent: eleven rows flipped done, 31 s span; the eleven
allocated done times below span 04:41:23Z–04:41:45Z, 22 s — see E2 on the 9 s leading gap),
leader probe freeze 2026-12-12T04:47:46Z (brief: OPEN=0 for this seat and the other ten
allocated seats). Clone scan for this audit: HEAD `f4ea304727ec` at 2026-12-12T04:53:05Z,
first-parent main history (clone). A pre-existing unstaged `opencode.json` harness edit sits
in this worktree (measured 2026-12-12); it is seat runtime config, not row work, is restored
before commit, and is neither committed nor counted here (precedent
`studies/git22-wave29-landing-1212.md:18-21`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own wave33 landing — row t_2612120340457d664d, done flip
  2026-12-12T04:41:25Z (brief) — from its note chain as far as the carriers allow
  (filed -> READY -> LANDED note), with READY->LANDED latency as a bound, first-try or
  not, brief-404/mirror lag if any touched this row, and squash equivalence verified
  in-clone rather than assumed (the brief gives no LANDED sha for this row, only the
  done time, so the sha is recovered from the clone and checked). Done-when: evidence
  table (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in class,
  ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status` showing
  only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone on main
  (`studies/git22-wave29-landing-1212.md`, single commit `673ad4ebe17e`), and the whole
  11-commit wave33 segment is replayable from first-parent main history plus the
  brief's eleven allocated done times. The only new work is the git22-specific chain
  audit, the cohort offset recomputation, and the equivalence check. No new mechanism
  is proposed as code.
- DATA: (a) brief-supplied (labelled): done flip for this row and the other ten
  allocated rows, flip window 04:41:14Z–04:41:45Z, OPEN=0 probe 04:47:46Z, fill16
  brief-404 / HELP-blocked context in E6. (b) measured in this clone 2026-12-12:
  commit `673ad4ebe17e` (committer 2026-12-12T04:39:21Z, 1 file, +287), the
  11-commit first-parent segment, ancestor/diff checks, path-log and row-grep counts.
  (c) recomputed this run with `python3` from (a)+(b): positions, offsets,
  filed->commit and commit->done intervals (inputs printed in Evidence). The READY
  instant and any claim/SEEN/mirror board notes are board-side and not in this repo,
  so READY->LANDED is stated as a bound, never a point value.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain from
  row-id clock + git + brief done flip, clocks kept separate; (3) recompute the
  11-row allocated offset band and both orderings, and locate this row in the full
  11-commit segment; (4) verify squash equivalence (ancestor, diff-to-HEAD, path
  log); (5) rank landing-audit rules on stated criteria; (6) brief CHECK, freshness
  check, full suite via checker sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps and brief/clone labels and freeze times; >= 5 dated sources inside their
  age class (freshness exit 0 at 2026-12-12); ranked conclusion with the do-first rule
  named first; committed diff is this studies file only; full suite green.
  (`tools/test_study_door.py` does not exist in this clone — `tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12 — so FIRST-GO is discharged by this
  note in the file, as in the landed artifact
  `studies/git22-wave29-landing-1212.md:55-58`.)

## Question

Row t_2612120340457d664d was one of the eleven git rows the burst lander flipped done
2026-12-12T04:41:14Z–04:41:45Z (brief), allocated to fill11 seats in this row's brief
including git22 at 04:41:25Z. Where did git22's row sit in that wave on each clock, how
long did each stage take, was it first-try, did brief-404/mirror lag touch it, and does
a squash commit in this clone actually verify as this row's land?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T03:40:45Z | clone (row-id clock `t_2612120340457d664d`) | encoded in the row id itself |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded below by stage 3 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T04:39:21Z | clone (`673ad4ebe17e` committer time, -0500 converted) | `git show 673ad4ebe17e` |
| 4 | LANDED / done hub note | 2026-12-12T04:41:25Z | brief (allocation: git22 done 04:41:25Z) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T04:47:46Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |
| 6 | This study's row filed | 2026-12-12T04:48:11Z | clone (row-id clock `t_261212044811b7290d`) | 25 s after the probe; 406 s after stage 4 |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
3516 s (58m36s); squash commit -> done note 124 s; filed -> done note 3640 s
(60m40s). Stage 2 (READY) has no instant in any in-clone carrier — the landed
artifact itself records its READY line as board-note-only
(`studies/git22-wave29-landing-1212.md:286-287`), so no READY instant is invented
here. Claim/SEEN/mirror instants are likewise absent board-side; no chain stage is
filled from assumption.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent main): 11 consecutive commits
2026-12-12T04:39:18Z (`6600cf99adaf`, git1, first) through 2026-12-12T04:39:35Z
(`04e1ca78de24`, git9, last; 17 s span), exactly the eleven allocated rows — no
unallocated 12th commit in this segment. **git22 `673ad4ebe17e` is 2nd of 11** in
that segment.

Allocated-11 order: git first-parent order and hub done-note order agree at every
position checked — git1 1st (git 04:39:18Z clone / hub 04:41:23Z brief), **git22
2nd of 11 on both clocks** (`673ad4ebe17e` 04:39:21Z clone / 04:41:25Z brief),
git10 3rd, git4 4th, git5 5th, git2 6th, git3 7th, git7 8th, git6 9th, git8 10th,
git9 last (04:41:45Z brief). The two orderings agree for this row, so the lander
applied the allocated rows in hub-note order. Position claims must still name the
denominator ("2nd of allocated 11" = "2nd of the 11-commit segment" here, because
the segment and the allocation coincide — unlike wave29, E2 in the landed artifact,
where the denominators differed and coincided in position only by accident).

Window note (brief-only, flagged not smoothed): the brief intent window starts
04:41:14Z, 9 s before the earliest allocated hub time (git1, 04:41:23Z). No
allocated row carries the 04:41:14Z instant, and no git commit in the segment
precedes git1's 04:39:18Z as this wave's first commit. The 9 s lead is unexplained
by either carrier in this clone; it may belong to the first lander action before
the first allocated flip, but that is not evidenced here and is not claimed.

### E3 — Cohort offset band (recomputed: brief done time minus git committer time, allocated 11)

Inputs: brief per-seat done times (allocation list) and `git log` committer times
for the eleven rows, each row-grep returning exactly 1 commit. Recomputed
2026-12-12: offsets span **124–130 s** across the allocated cohort (git22 124 s
lowest; git1/git10/git4/git5 125 s; git2/git3 126 s; git7 127 s; git6/git8 128 s;
git9 130 s highest). The drift here rises with wave position (+6 s tail), the
opposite sign to wave29: the allocated git commits span 17 s
(04:39:18Z–04:39:35Z clone) while their hub flips span 22 s
(04:41:23Z–04:41:45Z brief), so the hub span is wider and the offset widens ~6 s
across the segment. Stage 3 -> stage 4 is a drifting hub-note lag behind the git
push in this wave, wider than wave29's 200–233 s band in absolute terms is false —
this band is narrower and lower (124–130 s), and quoting wave29's band for wave33
would invent ~80–100 s of lag that this wave does not carry.

Consequence for latency: READY->LANDED (hub) is strictly greater than the
commit->note lag, because READY precedes the lander's squash commit by
construction — i.e. READY->LANDED > 124 s for this row (lower bound only; the
READY instant is board-side, E1 stage 2). Any single-number READY latency quoted
from git time alone would silently absorb this ~124 s note lag, and any offset
quoted without its position in the wave would hide the 124 s -> 130 s drift.

Filed-age context (same recomputation, row-id clock per row): the fill3 rows filed
2026-12-12T02:53:12Z–02:53:15Z (git3/git4/git6) show filed->commit 6370–6377 s; the
fill15 rows filed 03:16:19Z–03:16:21Z (git9/git10) show 4981–4996 s; git22, filed
03:40:45Z, shows 3516 s; the 03:51:53Z–03:53:11Z cohort (git8/git1/git2/git5/git7)
shows 2779–2861 s. The differences are filing cohorts, not lander speed — quoting
one cohort's filed->done against the other's would invent a slowdown (or a speedup).

### E4 — Squash equivalence, verified (not assumed; the brief gives no sha for this row)

- The brief-supplied identifiers are the row id and hub time only, so the sha is
  recovered from the clone: `git log --all --grep=t_2612120340457d664d` returns
  exactly 1 commit, `673ad4ebe17e`, whose subject names this row: "SL-GOAL study
  git22-wave29-landing-1212 [fill24b] (burst agent git22, row
  t_2612120340457d664d)" — 1 file changed, 287 insertions
  (`studies/git22-wave29-landing-1212.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor 673ad4ebe17e HEAD` true, exit 0 measured
  2026-12-12; E2 segment position 2nd of 11).
- `git log --all -- studies/git22-wave29-landing-1212.md` returns exactly 1 commit
  (`673ad4e`); the row-grep above returns the same single commit. No second commit
  in this clone touches the row or its file.
- `git diff 673ad4ebe17e HEAD -- studies/git22-wave29-landing-1212.md` is empty
  (0 lines, measured 2026-12-12): the file at HEAD is byte-identical to the landed
  version. Squash equivalence here is therefore a checked fact about `673ad4e`,
  recovered and verified in-clone — the brief's hub time (E1 stage 4) is consistent
  with it via the E3 cohort band, but no brief sha prefix was taken on trust
  because none was given.

### E5 — First-try or not; brief-404 / mirror lag for this row

No FIX->todo flip is recorded for this row in the brief's accounting: this brief
names the HELP-blocked seats (7 still blocked, git5's blocked row separate from the
row git5 landed in this wave) — git22 is not among them, and no FIX row is named
for git22. In-clone, the row has exactly one commit and its file one commit (E4).
Board-side FIX notes are not in this clone, so the honest claim is bounded: **no
FIX round is visible in clone or brief evidence — first-try on all available
carriers**, with the board-note caveat stated, not smoothed over.

Brief-404 / mirror lag: this row's own brief (the fill11 allocation carrying this
audit) was readable in full, so no BRIEF-MIRROR wait applied to git22's subject
chain here. The brief separately lists 16 fill16 rows claimed-stuck on BURST
brief-404 (mirror lag) and instructs waiting for BRIEF-MIRROR for those rows if the
same symptom appears — none of that list names t_2612120340457d664d, and the
fill15/fill3/fill2 404 history recorded for earlier waves
(`studies/git22-wave29-landing-1212.md:177-179`) attaches to those earlier rows,
not to this one. Mirror lag therefore explains no part of git22's E1 intervals;
the 3516 s filed->commit is cohort age (E3), not a mirror wait evidenced anywhere.

### E6 — Freeze context carriers (brief-labelled; clone corroboration only where stated)

- Seat refill: done 04:41:25Z (brief), OPEN=0 probe 04:47:46Z (brief, 381 s later,
  derived), this row filed 04:48:11Z (clone row-id clock, E1 stage 6) — the landing
  zeroed the seat and this refill study re-opened it inside one probe cycle.
- git5 separate blocked row (brief: HELP-blocked 7 still blocked, git5 seat below
  with its blocked row separate). Clone-side, git5's wave33 row
  t_26121203530770928e landed as `640c05b202d1` at 04:39:26Z in this segment (E2) —
  that land is a different row from git5's blocked row, and neither fact settles
  the blocked row's state, which stays brief-only here.
- git15 row (brief: WORKFLOW-PATCH proof landed; FIX closed, main `3adb381`;
  orchestrator resume pending engine — evidence only). No git15 commit is needed
  for, or claimed by, the git22 chain above; recorded as freeze context only.
- The 16 fill16 claimed-stuck BURST brief-404 rows (brief: mirror lag, wait for
  BRIEF-MIRROR) are likewise context only for git22 (E5): they do not name this
  row, and this audit does not wait on them.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill11 allocation, flip window, OPEN=0 probe freeze, fill16/git15/HELP context) | 2026-12-12 | row t_261212044811b7290d brief: git22 done 04:41:25Z; probe 04:47:46Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs; E5/E6 context |
| S2 | LANDED artifact of the audited row (git22): wave29 landing study | 2026-12-12 | `studies/git22-wave29-landing-1212.md:1-6,286-287` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `673ad4ebe17e` committer 2026-12-12T04:39:21Z, 1 file +287 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Wave segment brackets on main (same flush): first, neighbour, and last commits | 2026-12-12 | `6600cf99adaf` 04:39:18Z (git1, first), `86c8e7c730bf` 04:39:22Z (git10, after git22), `04e1ca78de24` 04:39:35Z (git9, last) | tool (60d) | E2 segment position (2nd of 11); E3 band edges |
| S5 | Predecessor subject commit audited by the landed artifact (git22 wave27 land) | 2026-12-12 | `55e7985bc014` committer 2026-12-12T03:26:27Z, row t_261212023458fda117 (clone; `studies/git22-wave29-landing-1212.md:5`) | tool (60d) | chain predecessor; wave29-band contrast in E3 |
| S6 | Clone HEAD carrying the segment (freeze for ancestor/diff checks) | 2026-12-12 | `f4ea304727ec` committer 2026-12-12T04:53:05Z (clone) | tool (60d) | E4 ancestor/diff-to-HEAD checks |
| S7 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1–S6 at the 2026-12-12 reference |

Seven dated sources, all 2026-12-12, inside the 60-day tool class at the 2026-12-12
reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 2nd of the allocated 11 on both clocks** (E2): git first-parent
   order and hub done-note order agree at all 11 allocated positions, and the full
   git segment is exactly those 11 commits, so the lander's application order is
   the published flip order in this wave — no reordering to explain away. Both
   denominators must still be named; their coincidence here does not license
   dropping one (wave29's segment had a 25th row the allocation lacked).
2. **Git22 carries the wave's lowest hub-note offset (124 s), and the band drifts
   up, not down.** Offsets recompute to 124–130 s across the eleven, because the
   hub span (22 s) is wider than the git span (17 s) this time — the opposite
   compression to wave29 (98 s git span into 66 s hub span, offsets falling
   233 s -> 200 s). Quoting "READY->LANDED = 124 s" for this row would be wrong
   twice: it measures the wrong interval and drops the board-side READY instant;
   quoting wave29's 200–233 s band for wave33 would invent lag this wave lacks.
3. **The squash verifies in-clone, recovered rather than trusted.** The brief gave
   no sha; `673ad4e` is the only commit naming the row or touching its file, sits
   on first-parent main, and the file is unchanged at HEAD (E4).
4. **First-try on available carriers; no mirror lag on this row.** One commit, one
   file, git22 absent from the brief's HELP/FIX/404 lists, and this row's own
   brief readable end-to-end (E5) — with the board-note caveat kept attached.
5. **Filed-age differences are cohort artefacts.** git22's 3516 s filed->commit
   sits between the fill3 cohort band (6370–6377 s) and the 03:51Z–03:53Z cohort
   band (2779–2861 s); the spans reflect filing time, not landing speed (E3).
6. **The seat zeroed and refilled inside one probe cycle.** Done 04:41:25Z,
   OPEN=0 at the 04:47:46Z probe (381 s later, derived), and this refill study's
   row was filed at 04:48:11Z (25 s after the probe, E1) — the landing itself
   created the idle seat this audit now occupies. The brief's 9 s lead window
   (04:41:14Z before git1's 04:41:23Z) is the one wave-level instant neither
   carrier explains (E2).

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10).
5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub done-note order side by side with both clocks, named denominators (allocated-N vs full segment), and the per-row commit->note offset in wave order; flag any row whose two positions disagree, whose offset leaves the wave's own trend (here: 124–130 s rising, git22 lowest at 124 s, from a 17 s git span widened to a 22 s hub span), or whose brief window edge precedes the first allocated flip (here 04:41:14Z vs git1 04:41:23Z) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. State READY->LANDED as a bound when the READY instant is board-side (here > 124 s); quote filed->commit (3516 s) and commit->note (124 s) as the measured points, never one merged latency, never a cohort offset without its wave position, and never compare filed ages across filing cohorts | 5 | 5 | 5 | 4 | 5 | **4.90** |
| R3. Recover and verify a LANDED sha in-clone before citing it: find it by row-grep when the brief gives none, then check it resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R4. Judge first-try and mirror lag on named carriers only: path-log and row-grep commit counts plus the brief's FIX/blocked/404 lists — "no FIX or mirror wait visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 04:47:46Z), not from the done note — the gap done->probe (381 s) and probe->refill filing (25 s) are scheduling facts with their own clock (E1 stages 4–6) | 4 | 4 | 5 | 4 | 5 | **4.30** |

**Winner: R1 first.** It is the only rule that catches all three failure shapes
this wave could have hidden — silent reordering between git push and hub flip,
latency numbers computed across clocks, cohorts or wave positions, and a brief
window edge (04:41:14Z) that no allocated row carries — with one table at freeze.
First executable step: attach the E2/E3 table form (row id, git segment position +
denominator, committer time, hub done time, offset) to the next wave-freeze note,
starting with the drift flag from this cohort (offsets 124–130 s rising; allocated
git span 17 s vs hub span 22 s) replaced by that wave's own recomputed band, hub
times for the full segment included when the brief supplies them.

## Risks and open questions

- The READY instant, and any claim/SEEN/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 124 s) until the leader reads the board chain. Nothing here
  invents those instants.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note that
  left no git trace would not appear here.
- The brief window lead (04:41:14Z, E2) is unexplained by the allocated hub times
  and by the git segment in this clone; if the lander logged a first action at
  that instant, only the board/leader carrier can confirm it.
- The row-id clock (E1 stages 1 and 6) assumes row ids encode filing time (the
  house convention in S2's cohort analysis); if a row were re-filed under a new
  id, filed->commit follows the new id.
- E6's git5-blocked-row, git15 and fill16-404 observations are brief-labelled
  freeze context; their board-side states are not settled here and none changes
  the git22 chain above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave33-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave33-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave33-landing-1212.md` added (harness `opencode.json` edit restored before commit, gates kept outside repo)

## FILES

- studies/git22-wave33-landing-1212.md (new)

## READY line

READY burst/t_261212044811b7290d — branch above; sha and CHECK output on the
board note for this row (t_261212044811b7290d).
