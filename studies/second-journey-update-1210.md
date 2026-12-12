# SL-GOAL study: second-journey update — git36 first landed row (LANDED 2026-12-11T02:37:59Z, evid `4a907e63288a`) vs second landed row fill23 `t_261211024609a62807` (LANDED 2026-12-11T05:19:15Z, evid `1bf7c051e997`)

Study date: 2026-12-12
Seat: git36 · Row: t_261212004546ab6b18 · Slug: `studies/second-journey-update-1210.md`

Board goal title quoted from this row's own brief (C13): "SL-GOAL fill27
(cycle113 replacements): twenty-seven studies for wave-landed seats" — git36's
allocation is the two-journey compare update below. Evidence freeze: clone
scan at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` on
2026-12-12T00:55:42Z (`date -u`, `git log`); instants not in the clone are
labelled brief-supplied, never repo-verified. Stand-down check: this slug was
absent from `studies/` (122 entries) at freeze, and
`studies/second-journey-update-1210.md` did not exist; the predecessor compare
lives only embedded in a test carrier (S1), under a different slug.

FILES: studies/second-journey-update-1210.md (new)

Scope note: this worktree carried the pre-existing unstaged `opencode.json`
harness edit at turn start (1 insertion, 1 deletion). It was reverted before
the first edit (`git checkout -- opencode.json`, status clean after) — the
exact handling this seat's first row recorded for itself
(`studies/git36-exam-grading-follow-up-1210b.md:202`). No other file is
created or changed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: Update this seat's two-landed-row compare at a new freeze — Row A,
  the first landed row `t_2612102119507a8baa` (SEEN 2026-12-10T22:58:14Z ->
  FIX 2026-12-10T23:15:39Z -> READY 2026-12-11T02:06:41Z -> LANDED
  2026-12-11T02:37:59Z, evid `4a907e63288a`), and Row B, this seat's second
  landed row fill23 `t_261211024609a62807` (LANDED 2026-12-11T05:19:15Z per
  this brief, evid `1bf7c051e997`) — re-verify both evid commits at the new
  HEAD, recompute every interval, test this brief's `04:11:48Z` instant
  against clone evidence, and rank rules for the next same-seat compare.
  Done-when: this file exists; evidence table with row ids + timestamps and a
  source class per row; >=5 dated sources in threshold; ranked conclusion;
  brief CHECK passing; only this file changed.
- BEST: Reuse, do not rebuild. Row A's journey is already measured stage by
  stage (S2); the two-row compare already exists embedded (S1); Row B's
  landing is already independently proof-listed (S3). The only gaps an update
  can honestly add: a later freeze re-verifying S1 at a new HEAD, and S1's own
  correction — that `04:11:48Z` is not a git36 instant — re-tested because
  this brief's allocation repeats the conflation ("vs first (round-2
  04:11:48Z/02:37:59Z)").
- DATA: (a) brief-supplied instants, labelled brief: Row B LANDED
  2026-12-11T05:19:15Z evid `1bf7c051e997` (this brief; corroborated by S3's
  brief column) and the drain wave 2026-12-11T05:18:17Z-05:19:31Z; Row A
  stage instants as carried by S2. (b) repo-verified this run at HEAD
  `bdd9f42`, 2026-12-12T00:55:42Z: Row A commit `4a907e63288a` (1 file, 216
  insertions, ancestor of HEAD), Row B commit `1bf7c051e997` (1 file,
  `tests/test_fix_to_land_journey_1210.py`, 412 insertions, ancestor of
  HEAD), git20 control commit `138b6527771a` at 2026-12-11T04:07:13Z, both
  embedded-study `studies/` paths still absent, READY-sha objects
  `43afcfcedaf4` / `a22869c` / `6eda37a9...` still not in this clone; filing
  instants derived from the row-id encoding (first 12 digits YYMMDDHHMMSS
  UTC, S4), labelled derived; every interval recomputed with `python3` from
  the quoted instants. No number is invented; a field no source carries is
  written "not recorded".
- PLAN: (1) confirm the slug is unused (stand-down check, done above);
  (2) read S1/S2/S3/S4; (3) re-verify both evid commits + the git20 control
  at the new HEAD; (4) tabulate both rows per stage with source class;
  (5) test the `04:11:48Z` attribution; (6) rank update rules on criteria
  stated before scoring; (7) checker re-runs the brief CHECK, the freshness
  checker and the full suite.
- DONE-10/10: File exists non-empty; evidence table with row ids +
  timestamps and a source class per row; >=5 dated sources in threshold;
  ranked recipe with a named winner, measurable check and first executable
  step; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` exits 0 with
  count >= 5; freshness checker exits 0; `git status` shows only this
  studies file; full suite green. (`tools/test_study_door.py` does not exist
  in this clone — `tools/` holds only `study_freshness_check.py`, measured
  2026-12-12 — so FIRST-GO is discharged by this note in the file, as in S1.)

## Question

For one seat (git36) with two landed rows, at a freeze one day after the
predecessor compare (S1, frozen 2026-12-11T06:55:39Z and re-verified
2026-12-11T07:55:40Z): do both evid commits still verify, what is each row's
per-stage timeline with its source class, whose landing instant is
`04:11:48Z` (named in both S1's brief and this brief's allocation), and what
should the next same-seat compare do first?

## Prior work read (named predecessors; only the update gap is studied here)

| Predecessor | What it already settles | Gap this update adds |
|---|---|---|
| Two-row compare embedded (S1, `tests/test_second_row_journey_1210.py:49-365`, frozen HEAD `f47f84c` 2026-12-11) | Side-by-side Row A / Row B table, the `04:11:48Z` = git20 correction (F5c), ranked recipe winner "split the FIX ground first" | Re-verification at HEAD `bdd9f42` on 2026-12-12; whether the correction held — this brief repeats the conflation, so the propagation is itself measured here |
| Row B own-journey (S2, embedded in `tests/test_fix_to_land_journey_1210.py:42-348`, landed `1bf7c051e997`) | Row A's full per-stage journey and the two-sha discrepancy | nothing re-derived; Row A rows here cite S2 directly |
| Drain-20 proof audit (S3, `tests/test_drain20_proof_audit_1210.py:174-188`) | Row B evid == LANDED commit (ancestor, lag 240 s), no later FIX stated in its brief, SEEN second not in brief | independent corroboration of Row B's brief-supplied LANDED note, post-dating S1's freeze method |
| Land gate (S6, `superleader/land_gate.py:110-159`) | Newest READY decides; FIX after READY holds; SEEN between previous READY and it | the gate sequence both rows re-earned after their FIXes |

## Evidence table (side by side; source class stated per row)

Classes: **R** = repo-verified this run at HEAD `bdd9f42`, 2026-12-12;
**B** = brief-supplied (this row's brief or a predecessor's brief label);
**D** = derived by `python3` recomputation from quoted instants.

| Stage | Row A `t_2612102119507a8baa` (first landed row) | Row B `t_261211024609a62807` (second landed row, fill23) |
|---|---|---|
| Filed | 2026-12-10T21:19:50Z (D, row-id encoding) | 2026-12-11T02:46:09Z (D, row-id encoding) |
| SEEN | 2026-12-10T22:58:14Z (B, via S2 `:147`) | not recorded (S3: "exact second not in brief"; no clone source) |
| FIX | 2026-12-10T23:15:39Z (B, S2 `:148`), ground: `opencode.json` outside FILES | round-1 FIX (B, S2 `:58-60`), ground: changed file outside FILES despite a one-file round-1 commit; instant not recorded |
| Post-FIX READY | 2026-12-11T02:06:41Z (B, S2 `:150`), sha `43afcfcedaf4` (object absent, R check) | round-2 commit `1bf7c051e997` (R, 1 file, 412 insertions); no separate READY instant in clone |
| Landed commit | 2026-12-11T02:31:48Z (R, author `2026-12-10T21:31:48-05:00`, subject names Row A) | 2026-12-11T05:15:15Z (R, author `2026-12-11T00:15:15-05:00`, subject names Row B) |
| LANDED note | 2026-12-11T02:37:59Z (B, evid `4a907e63288a` matches the landed commit) | 2026-12-11T05:19:15Z (B, this brief + S3 `:180`, evid `1bf7c051e997` matches) |
| Landed path shape | the `studies/` file itself (`studies/git36-exam-grading-follow-up-1210b.md`, 216 insertions) | a test carrier embedding the study (`tests/test_fix_to_land_journey_1210.py`); `studies/fix-to-land-journey-1210.md` and `studies/second-row-journey-1210.md` are still absent at HEAD (R check) |

Derived intervals (D, recomputed this run, identical to S1's):

- Row A: filing -> SEEN 5904 s; SEEN -> FIX 1045 s; FIX -> READY 10262 s
  (FIX -> sweep 2026-12-11T00:51:03Z = 5724 s, sweep -> READY = 4538 s, S2
  conditional split); READY -> landed commit 1507 s; commit -> LANDED note
  371 s; filing -> LANDED note 19089 s; SEEN -> LANDED 13185 s; FIX ->
  LANDED 12140 s; READY -> LANDED note 1878 s.
- Row B: filing -> snapshot 2026-12-11T02:57:23Z = 674 s; filing -> round-1
  commit `a22869c` 2026-12-11T03:02:48Z = 999 s (B, S4 `:157-159`; object
  absent, R check); round-1 -> round-2 commit 7947 s; round-2 commit ->
  LANDED note 240 s; filing -> LANDED note 9186 s. Row B's LANDED note sits
  58 s after the drain-wave start 2026-12-11T05:18:17Z and 16 s before its
  end 05:19:31Z (D, wave window B via S1/S3).
- Cross-row: Row A LANDED note -> Row B LANDED note 9676 s (2h41m16s, D).

## The `04:11:48Z` instant, re-tested at this freeze

This brief's git36 allocation names the first row as "round-2 04:11:48Z /
02:37:59Z". S1 already showed `04:11:48Z` is not git36's. Re-verified this
run: git20's row `t_26121102455236bde1` re-READY 2026-12-11T03:52:49Z ->
LANDED 2026-12-11T04:11:48Z, evid commit `138b6527771a` author
2026-12-11T04:07:13Z (`tests/test_fill23_claim_to_land_1210.py:168-173,232`;
R this run: subject names git20 + that row, 1 file). Derived: git20
READY -> LANDED 1139 s, commit -> note 275 s, and git20 LANDED -> Row B
LANDED 4047 s (D). No clone source ties `04:11:48Z` to git36: Row A's LANDED
note is 2026-12-11T02:37:59Z (B, evid `4a907e63288a`, commit 02:31:48Z R) and
Row B's landed commit is 2026-12-11T05:15:15Z (R), which cannot have landed
at 04:11:48Z. Update finding: the correction in S1 did **not** stop the
conflation — it propagated into the next cycle's allocation text for this
seat. A compare built from allocation prose alone would still misdate Row B
by 4047 s (D). This study uses `04:11:48Z` only as the git20 control, never
as a git36 instant.

## Findings

**F1 — Both journeys still verify at the new HEAD; nothing moved.** At HEAD
`bdd9f42` (2026-12-12) both evid commits are ancestors of HEAD with their
original one-file shapes (R: `4a907e63288a` 216 insertions naming Row A;
`1bf7c051e997` 412 insertions naming Row B), and both embedded-study
`studies/` paths are still absent (R `ls` fails). S3 independently lists Row
B as evid == LANDED commit, lag 240 s, "none stated [later FIX] in brief",
verdict PASS-ID, PARTIAL-NOTE (`tests/test_drain20_proof_audit_1210.py:180`)
— the same 240 s recomputed here (D). The update therefore confirms, not
revises, S1's table; its new content is the freeze, S3's corroboration, and
F2.

**F2 — The one error S1 caught is still live in brief text.** S1's F5c
settled `04:11:48Z` as git20's; this row's allocation nonetheless pairs it
with this seat's first row. The mechanism is visible in the evidence: the
instant travels in allocation prose (brief class), while the refutation
travels in a test carrier (S1 `:203-217`) that brief generators do not read.
Until the check in R1 below runs on allocation text, each cycle's same-seat
compare risks re-importing a neighbour's landing instant — here a 4047 s
misdating of Row B (D).

**F3 — Same gate sequence, opposite FIX grounds (unchanged from S1, restated
as the update's baseline).** Row A: real dirty path (`opencode.json`),
cleared by reverting it (landed diff has no `opencode.json`, R). Row B:
one-file round-1 commit still drew "outside FILES" because `files_of` on
the seat-prefixed brief shape returns `['git36']`, never the path (S2
`:61-66`); round 2 landed a test carrier instead. Both rows ran SEEN -> FIX
-> superseding READY with no later FIX in the record S1/S3 carry — the
sequence `decide` accepts (`superleader/land_gate.py:130-157`).

**F4 — Both long waits are queue time, not work time.** Row A's longest leg
FIX -> READY is 10262 s, of which 5724 s precede the 2026-12-11T00:51:03Z
sweep pickup (S2 conditional split). Row B's longest measured leg is
round-1 -> round-2 commit, 7947 s, spanning the 2026-12-11T03:12:28Z-
03:34:39Z FIX wave and the 04:10:58Z drain (S1, citing
`studies/fix-wave-triage-1210.md:121-131`); its draft text was already
snapshotted 674 s after filing (D). Commit -> LANDED-note lags (Row A
371 s, Row B 240 s, git20 control 275 s; all D) are the same minutes-range
board clock in both waves.

**F5 — Honest negatives (unchanged, re-checked this run).** Row B's SEEN and
round-1 FIX instants are not recorded in any clone or brief source (S3
agrees: "exact second not in brief"); Row B's round-1 commit `a22869c` and
Row A's READY shas `43afcfcedaf4` / `6eda37a9...` are absent from this clone
(R `git cat-file` fails, 2026-12-12). Row B's LANDED note rests on brief
class, accepted because its evid sha prefix-matches a commit measured in
HEAD (R) with a consistent 240 s lag (D).

## Sources

Reference date: the study date above (2026-12-12). Age classes per this
row's brief: tool sources within 60 days of the reference date (after
2026-10-13); method sources within 2 years (after 2024-12-12). Every row is
an in-repo artifact read or re-executed live this run at HEAD `bdd9f42`; no
external source is claimed.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Two-row compare embedded (predecessor; Row A/B table, `04:11:48Z` correction, ranked recipe) | 2026-12-11 | `tests/test_second_row_journey_1210.py:49,94-152,180-217,279-297`, freeze HEAD `f47f84c` 2026-12-11T06:55:39Z | method, within 2y | prior compare this update re-verifies; F2 propagation baseline |
| S2 | Row B own-journey embedded study (Row A stages, `files_of` measurement, two-sha record) | 2026-12-11 | `tests/test_fix_to_land_journey_1210.py:42-158,211-219`, landed commit `1bf7c051e997` (2026-12-11T05:15:15Z) | method, within 2y | Row A timeline; Row B grounds and remedy |
| S3 | Drain-20 proof audit (Row B row: evid == LANDED, lag 240 s, no later FIX stated, SEEN second not in brief) | 2026-12-11 | `tests/test_drain20_proof_audit_1210.py:174-188` at HEAD `f47f84c` | method, within 2y | independent corroboration of Row B's LANDED note (F1) |
| S4 | git20 same-drain control carrier (re-READY 2026-12-11T03:52:49Z -> LANDED 2026-12-11T04:11:48Z; Row B round-1 citation; filing encoding) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148,157-173,232`, commit `138b6527771a` (2026-12-11T04:07:13Z) | method, within 2y | the `04:11:48Z` attribution (F2); derived filing instants |
| S5 | Row A's own landed study (revert record; file-internal READY sha) | 2026-12-11 | `studies/git36-exam-grading-follow-up-1210b.md:3-5,202,215-216`, commit `4a907e63288a` (2026-12-11T02:31:48Z) | method, within 2y | Row A clearing move; second-sha discrepancy |
| S6 | Land gate `decide` (newest READY; FIX-after-READY hold; SEEN rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc54545dafc` (2026-12-09) | tool, within 60d | the gate sequence both rows re-earned (F3) |

## Ranked recipe for the next same-seat compare (criteria before scoring)

Criteria (stated before scoring; 5 = best): **C1** prevents a wrong instant
or ground entering the compare (0.35) · **C2** evidence in the table above or
S1-S6 (0.25) · **C3** measurability at the next sweep (0.20) · **C4** adds no
cap, quota or limit of its own (0.10) · **C5** seat cost, inverse (0.10).

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Check every brief-supplied instant against its evid commit (author time + subject row id) before tabulating — `04:11:48Z` fails this check for git36 (commit `138b6527771a` names git20) and passes for Row B (240 s lag, subject names Row B) | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. Split the FIX ground before any re-push: `git diff --name-only` lists a stray path? and `files_of(brief)` returns a path? Own-target -> confine the diff; brief-shape -> READY-PATCH carrier (S1's winner, confirmed on both rows here) | 5 | 5 | 4 | 5 | 4 | 4.70 |
| R3. Quote waits per leg with the clock named (commit vs note; pickup vs work), never as one pooled total — Row A 10262 s and Row B 7947 s are both mostly queue time | 3 | 5 | 4 | 5 | 5 | 4.10 |
| R4. At landing, record the four instants + evid sha + landed path shape on the row, so the next compare is a lookup (Row B's missing SEEN/FIX instants are the cost of not doing this) | 3 | 4 | 5 | 5 | 4 | 3.95 |

**Winner: R1 first** — this update's measured failure is not a FIX round
(both rows were already recovered) but a wrong instant surviving into the
next brief: S1 corrected `04:11:48Z` on 2026-12-11, yet fill27's allocation
for this seat still pairs it with git36 (F2). The evid-commit check is two
`git show` commands and would have caught it at allocation time. R2 remains
the FIX-time winner for any new row; R3/R4 ride on R1's landing note at no
extra commit.

### First executable step (for the next same-seat compare, today)

For each instant the allocation text asserts, run
`git show --format='%aI %s' <evid-sha>` and compare the subject's row id and
the author instant with the asserted instant and seat. Mismatch (as with
`04:11:48Z` -> `138b6527771a` naming git20) -> treat the instant as a control
row's, never this seat's, and say so in the compare. Match within the
commit -> note lag range (here 202-374 s across the drain wave, S3) ->
accept as brief class with the lag stated.

### Measurable check

- Before the compare is written: every brief instant carries either a
  matching evid-commit subject row id or the label "not recorded / control".
- Outcome measure: allocation instants misattributed to the wrong seat in
  same-seat compares -> 0 at the next census (this update: 1 found, fill27
  allocation for git36).
- At sweep: a second-row compare producible from row notes alone (four
  instants + evid + path shape) — Row B today fails this (F5).

## Risks and open questions

- Hub/board notes are not in this clone. Both LANDED notes and Row B's
  missing SEEN/FIX instants rest on brief/S-carrier labels (stated per row
  above); if the hub later publishes Row B's note chain, F5 is the finding
  to re-open.
- Whether the `04:11:48Z` conflation entered fill27's allocation from a
  board export or from prose copying S1's brief is not recorded anywhere
  this seat can read — stated as a propagation fact (F2), not a cause claim.
- Row A carries two READY shas (`43afcfcedaf4` brief, `6eda37a9...`
  file-internal, neither in clone) — inherited from S2/S5, unresolved there
  and here.

## FILES

studies/second-journey-update-1210.md (new)

## CHECK output (measured, not claimed)

- Brief CHECK:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/second-journey-update-1210.md`
  -> recorded here after the checker run (see READY note for this row).
- Freshness: `python3 tools/study_freshness_check.py studies/second-journey-update-1210.md`
  -> recorded here after the checker run (see READY note for this row).
- Suite: full `python3 -m pytest -q` run by the checker sub-agent; its last
  line is quoted in the READY note for this row.
- Scope: `git status --porcelain` shows only
  `studies/second-journey-update-1210.md` added (the harness
  `opencode.json` edit was reverted before the first edit, per the scope
  note above). Frozen at HEAD `bdd9f42` on 2026-12-12T00:55:42Z.
