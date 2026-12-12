# Git22 wave27 landing audit (1212): the 02:28Z flip of t_261212015023fe51e7, verified in-clone

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212023458fda117 · Slug: `git22-wave27-landing-1212`
Subject row (audited land): t_261212015023fe51e7 · LANDED sha (clone-verified): `1868a780efce` at hub-note 2026-12-12T02:28:17Z (brief time; git commit 2026-12-12T02:24:42Z, E1)
Subject artifact: `studies/git22-wave18other-landing-1212.md` (the row's own landed study, study date 2026-12-12, its `:3-6`)

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave27-landing-1212.md`
absent and `glob studies/*wave27*` returned 0 files in this clone, so this row writes it; if
the same file lands first from another row, this row writes nothing further and says so.
Hub/board notes are not in this clone, so every board-side instant is labelled `brief` and
every clone-side instant is labelled `clone` — never merged. Freezes stated with every
count: hub flip window 2026-12-12T02:27:41Z–02:28:38Z (brief: 25 rows landed, 57 s span),
leader probe freeze 2026-12-12T02:34:33Z (brief: OPEN=0 for this seat), cycle125 freeze
(brief: Fill24 23 rows still todo unclaimed; 5 READY rows git1/git3/git4/git5/git6 still
await verdicts, READYs 02:11–02:14Z). Clone scan for this audit: HEAD `a6c0856` at
2026-12-12T02:56:51Z, first-parent main history (clone). A pre-existing unstaged
`opencode.json` harness edit sits in this worktree (`git status` measured 2026-12-12); it
is seat runtime config, not row work, and is neither committed nor counted here (precedent
`studies/git22-wave18other-landing-1212.md:16-18`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my own wave27 landing — row t_261212015023fe51e7, LANDED hub note
  2026-12-12T02:28:17Z (brief) — from its full note chain (filed -> READY -> LANDED note),
  with READY->LANDED latency as far as the carriers allow, first-try or not, and squash
  equivalence verified in-clone rather than assumed (the brief gives no LANDED sha for this
  row, only the done time, so the sha is recovered from the clone and checked). Done-when:
  evidence table (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in
  class, ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status`
  showing only this studies file added.
- BEST: reuse-after-audit. The landed artifact is already in-clone on main
  (`studies/git22-wave18other-landing-1212.md`, single commit `1868a78`), and the whole
  25-commit wave is replayable from first-parent main history plus the brief's 20 allocated
  LANDED times. The only new work is the git22-specific chain audit, the cohort offset
  recomputation, and the equivalence check. No new mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): LANDED hub time for this row and the other 19
  allocated rows, flip window 02:27:41Z–02:28:38Z, OPEN=0 probe 02:34:33Z, Fill24/cycle125
  and 5-READY context above. (b) measured in this clone 2026-12-12: commit `1868a78`
  (committer 2026-12-12T02:24:42Z, 1 file, +222), first-parent segment position,
  ancestor/diff checks, path-log counts. (c) recomputed this run with `python3` from
  (a)+(b): positions, offsets, filed->commit and commit->LANDED intervals (inputs printed
  in Evidence). The READY instant and any SEEN/BURST board notes are board-side and not in
  this repo, so READY->LANDED is stated as a bound, never a point value.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain from row-id
  clock + git + brief LANDED note, clocks kept separate; (3) recompute the 20-row allocated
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
  artifact `studies/git22-wave18other-landing-1212.md:54-57`.)

## Question

Row t_261212015023fe51e7 was one of the 25 git rows the burst lander flushed with hub-note
flips 2026-12-12T02:27:41Z–02:28:38Z (brief), 20 of them allocated to fill20 seats in this
row's brief including git22 at 02:28:17Z. Where did git22's row sit in that wave on each
clock, how long did each stage take, was it first-try, and does a squash commit in this
clone actually verify as this row's land?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T01:50:23Z | clone (row-id clock `t_261212015023fe51e7`) | encoded in the row id itself |
| 2 | READY posted | not in clone or brief | board-side (absent) | bounded below by stage 4 only — see E3 |
| 3 | Lander squash commit on main | 2026-12-12T02:24:42Z | clone (`1868a780efce` committer time, -0500 converted) | `git show 1868a780efce` |
| 4 | LANDED hub note | 2026-12-12T02:28:17Z | brief (allocation: git22 done 02:28:17Z) | brief-supplied, labelled |
| 5 | Seat-zero probe | 2026-12-12T02:34:33Z | brief (leader probe, OPEN=0 for git22) | freeze instant for the refill that filed this row |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
2059 s (34m19s); squash commit -> LANDED note 215 s; filed -> LANDED note 2274 s
(37m54s). Stage 2 (READY) has no instant in any in-clone carrier — the landed artifact
itself records its READY line as board-note-only
(`studies/git22-wave18other-landing-1212.md:221-222`), so no READY instant is invented here.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent main): 25 consecutive commits
2026-12-12T02:24:12Z (`dc13aad`, git13, first) through 2026-12-12T02:25:20Z
(`e89b71a`, git2, last), matching the brief's "25 git rows" — **git22 `1868a78` is 16th of
25** in that segment. The other 5 segment commits are the git4/git3/git6/git5 SL-PLAN rows
and git1's double-landing row, interleaved in git order; the brief allocates hub times only
for the 20 fill20 seats, so no hub offset is computed for those 5.

Allocated-20 order: git first-parent order and hub LANDED-note order agree at every
position checked — git13 1st (02:27:41Z brief), git21 2nd, git19 3rd, git28 4th, git12 5th,
git39 6th, git40 7th, git31 8th, git10 9th, git24 10th, git26 11th, git9 12th, **git22
13th of 20 on both clocks** (`1868a78` 02:24:42Z clone / 02:28:17Z brief), git29 14th …
git2 last (02:28:38Z brief). The two orderings agree for this row, so the lander applied
the allocated rows in hub-note order; position claims must say "13th of allocated 20" or
"16th of 25-commit segment", never a bare "13th".

### E3 — Cohort offset band (recomputed: brief LANDED time minus git committer time, allocated 20)

Inputs: brief per-seat LANDED times (allocation list) and `git log` committer times for
the 20 rows. Recomputed 2026-12-12: offsets span **198–217 s** across the allocated cohort
(git2/git30 198 s and git8 199 s lowest, at the tail; git25/git27 217 s highest); git22 =
**215 s**. The tail compression is arithmetic, not assumed mechanism: git23 -> git8 is a
19 s git gap (02:24:52Z -> 02:25:11Z clone) but only a 2 s hub gap (02:28:28Z ->
02:28:30Z brief), so the last three offsets drop ~17 s. Stage 3 -> stage 4 is therefore a
near-constant hub-note lag behind the git push in this wave, with that one tail step.
Consequence for latency: READY->LANDED (hub) is strictly greater than the commit->note lag,
because READY precedes the lander's squash commit by construction — i.e.
READY->LANDED > 215 s for this row (lower bound only; the READY instant is board-side, E1
stage 2). Any single-number READY latency quoted from git time alone would silently absorb
this ~3.5-minute note lag.

Filed-age context (same recomputation): the fill21 rows filed at 01:50:xxZ (including
git22) show filed->commit 2026–2110 s (git22 2059 s, mid-band), while the fill8/fill17
rows filed at 01:28–01:33Z show 3059–3367 s. The difference is filing cohort, not lander
speed — quoting one cohort's filed->LANDED against the other's would invent a slowdown.

### E4 — Squash equivalence, verified (not assumed; the brief gives no sha for this row)

- The brief-supplied identifiers are the row id and hub time only, so the sha is recovered
  from the clone: `git log --all --grep=t_261212015023fe51e7` returns exactly 1 commit,
  `1868a780efce`, whose subject names this row: "SL-GOAL study
  git22-wave18other-landing-1212 [fill21] (burst agent git22, row
  t_261212015023fe51e7)" — 1 file changed, 222 insertions
  (`studies/git22-wave18other-landing-1212.md` only).
- It is an ancestor of HEAD and sits on first-parent main history
  (`git merge-base --is-ancestor 1868a780efce HEAD` true, measured 2026-12-12; E2 segment
  position 16th of 25).
- `git log --all -- studies/git22-wave18other-landing-1212.md` returns exactly 1 commit
  (`1868a78`); the row-grep above returns the same single commit. No second commit in this
  clone touches the row or its file.
- `git diff 1868a780efce HEAD -- studies/git22-wave18other-landing-1212.md` is empty
  (0 lines, measured 2026-12-12): the file at HEAD is byte-identical to the landed version.
  Squash equivalence here is therefore a checked fact about `1868a78`, recovered and
  verified in-clone — the brief's hub time (E1 stage 4) is consistent with it via the
  E3 cohort band, but no brief sha prefix was taken on trust because none was given.

### E5 — First-try or not

No FIX->todo flip is recorded for this row in the brief's accounting: the fill20 brief
lists the 7 HELP-blocked rows as git13/git21/git28/git29/git41/git5/git6 (several of those
seats landed different rows in this wave, but their blocked rows are separate) — git22 is
not among them, and no FIX row is named for git22. In-clone, the row has exactly one commit
and its file one commit (E4). Board-side FIX notes are not in this clone, so the honest
claim is bounded: **no FIX round is visible in clone or brief evidence — first-try on all
available carriers**, with the board-note caveat stated, not smoothed over. (The brief's
5 READY rows still awaiting verdicts at cycle125 freeze — git1/git3/git4/git5/git6 — are
separate rows from the segment commits those seats landed here; neither list names git22.)

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill20 allocation, flip window, OPEN=0 probe freeze, cycle125 context) | 2026-12-12 | row t_261212023458fda117 brief: git22 allocation done 02:28:17Z; probe 02:34:33Z | tool (60d) | E1 stages 4–5; E2 hub order; E3 inputs; E5 blocked list |
| S2 | LANDED artifact of the audited row (git22): wave-18-other landing study | 2026-12-12 | `studies/git22-wave18other-landing-1212.md:3-6,221-222` | tool (60d) | subject identity; board-note-only READY record |
| S3 | Squash commit on main for the audited row | 2026-12-12 | `1868a780efce` committer 2026-12-12T02:24:42Z, 1 file +222 (clone) | tool (60d) | E1 stage 3; E2/E4 |
| S4 | Wave segment neighbours on main (same flush): git9 first-flip and git29 mirrorcohort commits bracketing git22 | 2026-12-12 | `ac98029e36c6` 02:24:40Z and `38f2a4e12634` 02:24:44Z, clone first-parent segment 918–942 | tool (60d) | E2 segment position (16th of 25); E3 band context |
| S5 | Same-wave allocated cohort carrier (git8): r27 landing study landed in this wave | 2026-12-12 | `studies/git8-r27-landing-1212.md` (commit `41b12d78b3f4`, 02:25:11Z clone) | tool (60d) | tail-offset step in E3; cohort cross-check |
| S6 | Predecessor last-wave audit carrier (git46): same freeze/clock discipline on the prior wave | 2026-12-12 | `studies/git46-lastwave-landing-1212.md:3` (Date: 2026-12-12) | tool (60d) | clock-separation and freeze-labelling form |
| S7 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1–S6 at the 2026-12-12 reference |

Seven dated sources, all 2026-12-12, inside the 60-day tool class at the 2026-12-12
reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **Git22 landed 13th of the allocated 20 on both clocks** (E2): git first-parent order
   and hub LANDED-note order agree at every allocated position, so the lander's application
   order is the published flip order in this wave — no reordering to explain away. In the
   full 25-commit git segment it is 16th, a different denominator that must be named.
2. **The hub-note lag is a cohort band with one tail step, not row latency.** Offsets
   recompute to 198–217 s for the allocated 20; git22's 215 s is near the top, and the
   drop to 198–199 s at the tail matches the 19 s git gap vs 2 s hub gap after git23 (E3).
   Quoting "READY->LANDED = 215 s" for this row would be wrong twice: it measures the wrong
   interval and drops the board-side READY instant.
3. **The squash verifies in-clone, recovered rather than trusted.** The brief gave no sha;
   `1868a78` is the only commit naming the row or touching its file, sits on first-parent
   main, and the file is unchanged at HEAD (E4).
4. **First-try on available carriers.** One commit, one file, git22 absent from the brief's
   blocked/FIX lists (E5) — with the board-note caveat kept attached.
5. **Filed-age differences are cohort artefacts.** git22's 2059 s filed->commit is mid-band
   for the 01:50:xxZ fill21 cohort; the ~1000 s longer filed->commit spans of the
   01:28–01:33Z rows reflect earlier filing, not slower landing (E3).
6. **The seat zeroed and refilled inside one freeze cycle.** LANDED 02:28:17Z, OPEN=0 at
   the 02:34:33Z probe (376 s later, derived), and this refill study is the row that
   re-opened the seat — the landing itself created the idle seat this audit now occupies.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10). 5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish git first-parent order and hub LANDED-note order side by side with both clocks and named denominators (allocated-N vs full segment); flag any row whose two positions disagree or whose commit->note offset leaves the cohort band (198–217 s measured here) before quoting any latency — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. Recover and verify a LANDED sha in-clone before citing it: find it by row-grep when the brief gives none, then check it resolves, names the row, sits on first-parent main, is the only commit touching its files, and diff-to-HEAD is empty (E4 form) | 5 | 5 | 4 | 5 | 5 | **4.85** |
| R3. State READY->LANDED as a bound when the READY instant is board-side (here > 215 s); quote filed->commit (2059 s) and commit->note (215 s) as the measured points, never one merged latency, and never compare filed ages across filing cohorts | 5 | 5 | 5 | 4 | 5 | **4.85** |
| R4. Judge first-try on named carriers only: path-log and row-grep commit counts plus the brief's FIX/blocked lists — "no FIX visible in clone/brief" with the board caveat attached (E5) | 5 | 4 | 4 | 4 | 5 | **4.40** |
| R5. Measure seat-zero refill from the probe freeze (OPEN=0 at 02:34:33Z), not from the LANDED note — the gap to refill is a scheduling fact with its own clock (E1 stage 5) | 4 | 4 | 5 | 4 | 5 | **4.35** |

**Winner: R1 first.** It is the only rule that catches both failure shapes this
wave could have hidden — silent reordering between git push and hub flip, and
latency numbers computed across clocks or cohort denominators — with one table
at freeze. First executable step: attach the E2/E3 table form (row id, git segment
position + denominator, committer time, hub LANDED time, offset) to the next
wave-freeze note, starting with the flag band from this cohort (198–217 s for the
allocated 20) replaced by that wave's own recomputed band, hub times for the full
segment included when the brief supplies them.

## Risks and open questions

- The READY instant, and any SEEN/BURST/mirror board notes for this row, are
  board-side and absent from this clone (E1 stage 2); READY->LANDED stays a
  lower bound (> 215 s) until the leader reads the board chain. Nothing here
  invents those instants.
- The 198–217 s band is recomputed from brief hub times for the allocated 20 only;
  the 5 interleaved segment rows have no brief hub times in this row's allocation,
  so their offsets are unknown here — which is precisely R1's flag to close by
  publishing the full-segment hub list at freeze.
- First-try (E5) is bounded to clone+brief carriers; a board-side FIX note
  that left no git trace would not appear here.
- The row-id clock (E1 stage 1) assumes row ids encode filing time (the house
  convention in S2's cohort analysis); if a row were re-filed under a new id,
  filed->commit follows the new id.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave27-landing-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave27-landing-1212.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/git22-wave27-landing-1212.md` added (harness `opencode.json` edit excluded, gates kept outside repo)

## FILES

- studies/git22-wave27-landing-1212.md (new)

## READY line

READY burst/t_261212023458fda117 — branch above; sha and CHECK output on the
board note for this row (t_261212023458fda117).
