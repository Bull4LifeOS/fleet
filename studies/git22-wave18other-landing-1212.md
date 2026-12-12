# Git22 wave-18-other landing audit (1212): the 01:42Z cohort flip of t_261212004522a56b25, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212015023fe51e7 · Slug: `git22-wave18other-landing-1212`
Subject row (audited land): t_261212004522a56b25 · LANDED sha (brief): `f7a66787a5b7` at 2026-12-12T01:42:31Z
Subject artifact: `studies/own-wave18-other-rows-1210.md` (the row's own landed study, study date 2026-12-12, its `:3-5`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave18other-landing-1212.md`
absent and `git log --all -- studies/git22-wave18other-landing-1212.md` returns 0 commits, so
this row writes it; if the same file lands first from another row, this row writes nothing
further and says so. Hub/board notes are not in this clone, so every board-side instant is
labelled `brief` and every clone-side instant is labelled `clone` — never merged. Freezes
stated with every count: cohort flush window 2026-12-12T01:39Z–01:43:19Z (brief), leader
probe freeze 2026-12-12T01:49:57Z (brief: OPEN=0 for this seat), cycle121 freeze (brief:
fill8+fill17 25 rows still todo). Clone scan for this audit: HEAD `73d1955`, first-parent
main history (clone). A pre-existing unstaged `opencode.json` harness edit sits in this
worktree (`git diff --stat` measured 2026-12-12); it is seat runtime config, not row work,
and is neither committed nor counted here (precedent `studies/own-wave18-other-rows-1210.md:7-10`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own 01:42Z-cohort landing — row t_261212004522a56b25, LANDED
  `f7a66787a5b7` 2026-12-12T01:42:31Z (brief) — from its full note chain
  (filed -> READY -> LANDED note), with READY->LANDED latency, first-try or not,
  and squash equivalence verified in-clone rather than assumed from the brief's
  sha. Done-when: evidence table (row ids + timestamps, brief vs clone labelled),
  >= 5 dated sources in class, ranked conclusion with the do-first rule first,
  brief CHECK >= 5, `git status` showing only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone at HEAD
  (`studies/own-wave18-other-rows-1210.md`, single commit `f7a6678`), and the
  whole 23-row cohort is replayable from first-parent main history plus the
  brief's per-row LANDED times. The only new work is the git22-specific chain
  audit, the cohort offset recomputation, and the equivalence check. No new
  mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): LANDED sha/time for this row and the
  other 22 cohort rows, flush window 01:39Z–01:43:19Z, 23 LANDED + 3 FIX->todo
  (git5/git14/git41), OPEN=0 probe 01:49:57Z. (b) measured in this clone
  2026-12-12: commit `f7a6678` (author/committer 2026-12-12T01:39:30Z, 1 file,
  +303), first-parent position, ancestor/diff checks, path-log counts.
  (c) recomputed this run with `python3` from (a)+(b): position, offsets,
  creation->commit and commit->LANDED intervals (inputs printed in Evidence).
  The READY instant and any SEEN/BURST board notes are board-side and not in
  this repo, so READY->LANDED is stated as a bound, never a point value.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain
  from row-id clock + git + brief LANDED note, clocks kept separate;
  (3) recompute the 23-row cohort offset band and both orderings;
  (4) verify squash equivalence (ancestor, diff-to-HEAD, path log);
  (5) rank landing-audit rules on stated criteria; (6) brief CHECK, freshness
  check, full suite via checker sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps and brief/clone labels and freeze times; >= 5 dated sources inside
  their age class (freshness exit 0 at 2026-12-12); ranked conclusion with the
  do-first rule named first; committed diff is this studies file only; full
  suite green. (`tools/test_study_door.py` does not exist in this clone —
  `tools/` holds only `study_freshness_check.py`, measured 2026-12-12 — so
  FIRST-GO is discharged by this note in the file, as in the landed artifact
  `studies/own-wave18-other-rows-1210.md:73-75`.)

## Question

Row t_261212004522a56b25 was one of the 26-READY cohort the burst lander flushed
2026-12-12T01:39Z–01:43:19Z (brief): 23 rows LANDED, 3 went FIX->todo. Where did
git22's row sit in that wave on each clock, how long did each stage take, was it
first-try, and does the brief's LANDED sha `f7a66787a5b7` actually verify against
this clone's main history?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T00:45:22Z | clone (row-id clock `t_261212004522a56b25`) | encoded in the row id itself |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded below by stage 4 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T01:39:30Z | clone (`f7a6678` committer time, -0500 converted) | `git show f7a66787a5b7` |
| 4 | LANDED hub note | 2026-12-12T01:42:31Z | brief (allocation: git22 LANDED `f7a66787a5b7`) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T01:49:57Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
3248 s (54m08s); squash commit -> LANDED note 181 s; filed -> LANDED note 3429 s
(57m09s). Stage 2 (READY) has no instant in any in-clone carrier — the landed
artifact itself records its READY line as board-note-only
(`studies/own-wave18-other-rows-1210.md:300-303`), so no READY instant is invented here.

### E2 — Position in the 23-wave, on both clocks

First-parent main order (clone, `git log --first-parent`): `6e1880c` (git9) 1st,
`98f0545` (git49) 2nd, `8be1396` (git38) 3rd, **`f7a6678` (git22) 4th of 23**,
then `159dda8` (git2) 5th … `b2ce2e3` (git2 second row) last, 23rd.
Hub LANDED-note order (brief times): git9 01:42:24Z 1st, git49 01:42:26Z 2nd,
git38 01:42:29Z 3rd, **git22 01:42:31Z 4th**, git2 `159dda8` 01:42:34Z 5th …
git2 `b2ce2e3` 01:43:19Z last, 23rd. The two orderings agree at every position
checked for this row (4th on both clocks); the lander applied rows in hub-note
order.

### E3 — Cohort offset band (recomputed: brief LANDED time minus git committer time, all 23 rows)

Inputs: brief per-seat LANDED times (allocation list) and `git log` committer
times for the 23 shas. Recomputed 2026-12-12: offsets span **177–182 s** across
the cohort (git29 177 s lowest; git38/git30/git2-second-row 182 s highest);
git22 = **181 s**. Stage 3 -> stage 4 is therefore a near-constant hub-note lag
behind the git push in this wave, not per-row lander work. Consequence for
latency: READY->LANDED (hub) is strictly greater than the commit->note lag,
because READY precedes the lander's squash commit by construction — i.e.
READY->LANDED > 181 s for this row (lower bound only; the READY instant is
board-side, E1 stage 2). Any single-number READY latency quoted from git time
alone would silently absorb this ~3-minute note lag.

### E4 — Squash equivalence, verified (not assumed from the brief's sha)

- `f7a66787a5b7` resolves in-clone to a commit object whose subject names this
  row: "SL-GOAL study own-wave18-other-rows-1210 [fill27] (burst agent git22,
  row t_261212004522a56b25)" — 1 file changed, 303 insertions
  (`studies/own-wave18-other-rows-1210.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor f7a66787a5b7 HEAD` true; E2 position 4th).
- `git log --all -- studies/own-wave18-other-rows-1210.md` returns exactly
  1 commit (`f7a6678`); `git log --all --grep=t_261212004522a56b25` returns
  exactly 1 commit (the same sha). No second commit in this clone touches the
  row or its file.
- `git diff f7a66787a5b7 HEAD -- studies/own-wave18-other-rows-1210.md` is
  empty (measured 2026-12-12): the file at HEAD is byte-identical to the
  landed version. The brief's sha is therefore verified equivalent in-clone,
  on evidence, not on trust in the prefix.

### E5 — First-try or not

No FIX->todo flip is recorded for this row in the brief's cohort accounting:
the 3 FIX->todo rows are git5 `t_261212004828d58736`, git14
`t_2612120048395b90af`, git41 `t_26121200484947d669` (brief, "Other open rows"),
none of them git22's. In-clone, the row has exactly one commit and its file one
commit (E4). Board-side FIX notes are not in this clone, so the honest claim is
bounded: **no FIX round is visible in clone or brief evidence — first-try on
all available carriers**, with the board-note caveat stated, not smoothed over.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill21 allocation, cohort flush window, OPEN=0 probe freeze) | 2026-12-12 | row t_261212015023fe51e7 brief: git22 allocation LANDED `f7a66787a5b7` 01:42:31Z; probe 01:49:57Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs |
| S2 | LANDED artifact of the audited row (git22): wave-18-other composition study | 2026-12-12 | `studies/own-wave18-other-rows-1210.md:3-5,300-303` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `f7a66787a5b7` committer 2026-12-12T01:39:30Z, 1 file +303 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Predecessor own-wave18 carrier (git22, fill17): subject row's journey to its 2026-12-11T05:27:36Z land | 2026-12-11 | `tests/test_own_wave18_landing_1210.py:63-80` | tool (60d) | lineage of the audited artifact's subject row |
| S5 | Drain-18 order carrier (git32): wave-18 roster and clocks | 2026-12-11 | `tests/test_drain18_order_1210.py:77` (Date: 2026-12-11) | tool (60d) | wave-18 background the landed artifact counted |
| S6 | Wave-18 feeder-rows carrier (git1): SL channel tags on the same wave | 2026-12-11 | `tests/test_wave18_feeder_rows_1210.py:16` (Date: 2026-12-11) | tool (60d) | channel/cohort background (S2's inputs) |

Six dated sources, all 2026-12-11/2026-12-12, inside the 60-day tool class at
the 2026-12-12 reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 4th of 23 on both clocks** (E2): git first-parent order and
   hub LANDED-note order agree, so the lander's application order is the
   published flip order in this wave — no reordering to explain away.
2. **The hub-note lag is a cohort constant, not row latency.** Commit->LANDED
   offsets recompute to 177–182 s for all 23 rows; git22's 181 s is mid-band
   (E3). Quoting "READY->LANDED = 181 s" for this row would be wrong twice:
   it measures the wrong interval and drops the board-side READY instant.
3. **The brief's sha verifies in-clone.** `f7a6678` is on first-parent main,
   is the only commit touching the row or its file, and the file is unchanged
   at HEAD (E4). Squash equivalence here is a checked fact, not an assumption
   carried from the lander's note text.
4. **First-try on available carriers.** One commit, one file, no FIX->todo
   entry for git22 in the cohort accounting (the 3 FIX rows are git5/git14/
   git41) (E5) — with the board-note caveat kept attached.
5. **The seat zeroed and refilled inside one freeze cycle.** LANDED 01:42:31Z,
   OPEN=0 at the 01:49:57Z probe (446 s later, derived), and this refill study
   is the row that re-opened the seat — the landing itself created the idle
   seat this audit now occupies.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10). 5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub LANDED-note order side by side with both clocks; flag any row whose two positions disagree or whose commit->note offset leaves the cohort band (177–182 s measured here) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. Verify a LANDED sha in-clone before citing it: resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.85** |
| R3. State READY->LANDED as a bound when the READY instant is board-side (here > 181 s); quote filed->commit (3248 s) and commit->note (181 s) as the measured points, never one merged latency | 5 | 5 | 5 | 4 | 5 | **4.85** |
| R4. Judge first-try on named carriers only: path-log and row-grep commit counts plus the brief's FIX list — "no FIX visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.40** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 01:49:57Z), not from the LANDED note — the gap to refill is a scheduling fact with its own clock (E1 stage 5) | 4 | 4 | 5 | 4 | 5 | **4.35** |

**Winner: R1 first.** It is the only rule that catches both failure shapes this
wave could have hidden — silent reordering between git push and hub flip, and
latency numbers computed across clocks — with one table at freeze. First
executable step: attach the E2/E3 table form (row id, git position + committer
time, hub LANDED time, offset) to the next wave-freeze note, starting with the
flag band from this cohort (177–182 s) replaced by that wave's own recomputed
band.

## Risks and open questions

- The READY instant, and any SEEN/BURST/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 181 s) until the leader reads the board chain. Nothing here
  invents those instants.
- The 177–182 s band is recomputed from brief hub times; if a brief LANDED
  time were mis-copied, its offset would leave the band — which is precisely
  R1's flag. All 23 rows landed inside the band, so no such case is visible.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note
  that left no git trace would not appear here.
- The row-id clock (E1 stage 1) assumes row ids encode filing time (the
  house convention in S2's cohort analysis); if a row were re-filed under a
  new id, filed->commit follows the new id.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave18other-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave18other-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave18other-landing-1212.md` added (harness `opencode.json` edit excluded, gates kept outside repo)

## FILES

- studies/git22-wave18other-landing-1212.md (new)

## READY line

READY burst/t_261212015023fe51e7 — branch above; sha and CHECK output on the
board note for this row (t_261212015023fe51e7).
