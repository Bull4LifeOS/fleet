# SL-GOAL study: git4 blocked->READY flip without status change (cycle 168)

Study date: 2026-12-12
Seat: git27 · Row: t_261212103413e61a53 (this study) · Blocked row under study:
`t_261211022142176eae` (seat git4, filed 2026-12-11 02:21:42Z, row-id decode, tier D)
Slug: `git27-pool-health-blocked-flip-1212`

Freeze: cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (brief, tier B);
HELP-blocked 7 rows since 2026-12-11 11:28Z (brief, tier B); open fell to
11 (11 todo, 0 claimed) at that freeze. Scan measured 2026-12-12 in this
checkout at HEAD `bdd9f42` (branch `burst/t_261212103413e61a53`).
Stand-down (done-when 0): `studies/git27-pool-health-blocked-flip-1212.md`
absent before this write — checked this run, so this study proceeds.

FILES: studies/git27-pool-health-blocked-flip-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Audit the git4 blocked->READY flip at 2026-12-11 12:44:28Z
  naming sha `914304e9b5e3` that happened **without a status change**: the
  row `t_261211022142176eae` stayed blocked (HELP, tests-red ground at
  11:23:39Z) yet posted a READY note naming a fresh sha 88 s after a
  repair commit, and through cycle 168 it is still one of the 8 blocked
  git rows, classified "READY-flipped" (the only blocked row carrying a
  READY note). Done when: an evidence table (row ids + timestamps /
  artifact + at-time, freeze times stated, nothing invented), >= 5 dated
  sources, a ranked conclusion (first = do first), `git status` shows only
  this one studies file added, and a READY note with branch/sha + CHECK
  output. Stand-down first if this file landed from another row.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings give
  the pieces: this seat's own HELP->READY flip replay
  (`studies/own-help-to-ready-1210.md` E4-E9, stages S0-S5), the
  repair-vs-re-post grading (S3/S4 route, docs-only diff on a 716 s-old
  tip, `studies/tests-red-triage-1210.md:162-174`), the land gate's
  verdict logic (`superleader/land_gate.py:110-159`), the note parser's
  four kinds (`superleader/ready_note.py:96-104`), the HELP-hold release
  checklist R1-R5 (`studies/help-hold-release-1210.md:155-163`), the
  DECIDED + re-pass release with zero re-pushes
  (`studies/help-release-outcomes-1210.md:26,55-60,85-93`), the
  needs_lead ladder (`studies/git16-help-escalation-threshold-1210.md:20-24,78`),
  and the 7-row HELP cohort ladder with git4 as the tests-red contrast
  (`tests/test_last_of_burst_blocked_sibling_1210.py:262-276`,
  `studies/own-help-r-path-1210.md`). Gap no predecessor holds: a study
  of the **flip-without-status-change** itself — how a blocked row can
  carry a READY note without its status (and the lander) advancing, and
  what that means for the pool at cycle 168. No prior file is edited.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `bdd9f42ca994`
  (branch `burst/t_261212103413e61a53`): target file absent before this
  edit (no stand-down); `git cat-file -t 914304e9b5e3` -> `commit`
  (re-measured this run); full sha `914304e9b5e3c92cb2893421f50809d20b2b9cce`,
  committer 2026-12-11T12:43:00Z, author git4, subject naming row
  `t_261211022142176eae`, parent `4db478dc8d8b` at 2026-12-11T12:31:04Z;
  `git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1; `git ls-tree HEAD
  studies/ready-wave-composition-1210.md` prints nothing (file absent at
  HEAD); `origin/burst/t_261211022142176eae` still resolves to
  `914304e9b5e3…` (per `studies/own-help-to-ready-1210.md` E7/E8).
  Row-id decode gives filed 2026-12-11T02:21:42Z (G). Computed with
  stdlib datetime (D): HELP 11:23:39Z -> commit 12:43:00Z = 4761 s;
  commit -> READY note 12:44:28Z = 88 s; HELP -> READY = 4849 s;
  parent -> commit = 716 s; filed -> commit = 37278 s. Brief-supplied
  (tier B): HELP tests-red ground at 11:23:39Z, READY note 12:44:28Z
  naming `914304e9b5e3`, git4 among 8 blocked rows at cycle 168 with
  status still blocked ("READY-flipped"), 7 HELP rows since 2026-12-11
  11:28Z, census freeze 2026-12-12T10:24:31Z-10:28:04Z, open 11,
  needs_lead current N. Repo grep (this run): `t_261211022142176eae` 0
  hits outside the landed `studies/own-help-to-ready-1210.md` and its
  tests; `914304e9b5e3` lives in git history only, not in tree text
  (per `studies/own-help-to-ready-1210.md` E9). `tools/test_study_door.py`
  absent (`tools/` holds only `study_freshness_check.py`), so this note
  ships inside the deliverable. The harness `opencode.json` edit is
  restored, never staged.
- **PLAN:** (1) stand-down check (done); (2) replay the flip from git
  objects + brief clocks, labelled per source; (3) grade the
  flip-without-status-change against the land gate (synthetic bundles,
  measured this run); (4) place git4 against the 7 HELP rows and the
  cycle-168 population; (5) state the unknown cells; (6) ranked
  conclusion with named winner and first executable step; (7) checker
  runs brief CHECK, freshness and full suite; commit this file only.
- **DONE-10/10:** file exists non-empty, slug free before the edit; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 with count
  recorded; freshness exit 0, no STALE; evidence table with row ids +
  timestamps, brief-supplied labelled; >= 5 dated sources inside age
  classes; ranked recipe with arithmetic, named winner (first = do first)
  and a measurable falsifier; commit diff lists this one studies file
  only; full suite green with its last line recorded.

## Question

Seat git4 holds a row `t_261211022142176eae` that was HELP-blocked on a
tests-red ground at 2026-12-11 11:23:39Z. At 12:43:00Z a repair commit
landed on a 716 s-old tip, and at 12:44:28Z a READY note naming
`914304e9b5e3` was posted — yet the row **never landed** (sha not an
ancestor of HEAD, file absent at HEAD) and its **status stayed blocked**.
Through cycle 168 it is still one of the 8 blocked git rows, the only
one classified "READY-flipped" (a blocked row carrying a READY note).
**How can a blocked row carry a READY note without its status (or the
lander) advancing, what does that mean for the pool, and in what order
should it be handled?**

Terms, as the tree defines them: a **READY note** is a row note parsed
to kind `READY` by `superleader/ready_note.py:96-104`; **HELP** parses to
kind `None` (it is a DM ask word, `superleader/dm_rules.py:12`), so a
HELP note is prose, not a gate input. The **land gate**
(`superleader/land_gate.py:110-159`) lands the newest READY only when (1)
a SEEN note sits between the previous READY and it (or an earlier READY
of the same sha already had one), (2) no FIX came after that READY, and
(3) the READY sha prefix-matches the branch head (when given). **Repair**
is a state change answering the ask — a new tested sha, a note with check
evidence, a landed artifact (`studies/git16-help-escalation-threshold-1210.md:20-21`).
A **repeat** is the same ask with no repair since. **needs_lead** is a
row state, not a DM to a person: counted unrepaired asks reaching 4, or
a single unrepaired human-only ask aged past 24 h; kinds 1-2 never count
(`studies/git16-help-escalation-threshold-1210.md:20-24,78`). **Status**
here is the board's row state (todo/claimed/ready/blocked/landed), which
is separate from the note list: a row can carry any note kind while its
status stays blocked.

One-sentence answer: **the flip was note-level only — a fresh repair sha
plus a READY note posted 88 s later satisfied the *shape* of a release
but not the gate's evidence (SEEN before READY, no FIX after, sha
prefix-match) and not the board's status, so the row remained blocked
while carrying a READY note; release is therefore a quoted recompute on
the row's own notes (DECIDED + one lander re-pass if the gate passes;
fresh SEEN + READY on a new sha if it fails), never a same-sha re-push
or a status relabel, and the 7 HELP rows are a separate population that
must each be quoted individually.**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: cycle 168 census 2026-12-12T10:24:31Z-
10:28:04Z (brief, tier B). Conditional same-day intervals are computed
with `python3` this run and labelled conditional wherever the calendar
date is unattested in tree.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | `t_261211022142176eae` (seat git4, the studied row) | filed 2026-12-11T02:21:42Z (row-id decode) | Every timestamp below falls after filing. No other in-tree fact about this row's notes exists (grep-verified, E11 of `studies/own-help-to-ready-1210.md`) | derived (tier D), labelled |
| E2 | HELP note (tests-red ground) | 2026-12-11T11:23:39Z | Row blocked on tests-red; brief's other-open line: "git4 flipped READY 12:44:28Z after tests-red HELP". Day pinned by E4 (commit at-time) | prompt-supplied hub brief (tier B) |
| E3 | Repair commit `914304e9b5e3c92cb2893421f50809d20b2b9cce` | 2026-12-11T12:43:00Z | Author git4; subject `t_261211022142176eae: study ready-wave composition at burst ON`; parent `4db478dc8d8b` at 2026-12-11T12:31:04Z (716 s older); diff = 1 file, 217 insertions (`studies/ready-wave-composition-1210.md`); no code, no test file. `git cat-file -t 914304e9b5e3` -> `commit` (re-measured 2026-12-12) | measured artifact (tier M), this run |
| E4 | READY note naming `914304e9b5e3` | 2026-12-11T12:44:28Z | 12-char sha form (`superleader/ready_note.py:65`); 88 s after E3; 4849 s after E2. The sha it names is E3 (prefix `914304e9b5e3`), verified by git object (E3) | prompt-supplied hub brief (tier B) + measured (tier M) |
| E5 | Commit never landed | read 2026-12-12 (HEAD `bdd9f42`) | `git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1; `git ls-tree HEAD studies/ready-wave-composition-1210.md` prints nothing (file absent at HEAD); `origin/burst/t_261211022142176eae` still resolves to `914304e9b5e3…` | measured artifact (tier M), this run |
| E6 | Status never changed | cycle 168 freeze 2026-12-12T10:24:31Z-10:28:04Z | git4 is listed among the 8 blocked git rows, the only one classified "READY-flipped" (READY 914304e9b5e3), while the other 7 are HELP (git13/21/28/29/41/5/6). 38 zero-open seats after git2's FIX-class row landed 10:26:29Z; open fell to 11 (11 todo, 0 claimed) | prompt-supplied hub brief (tier B) |
| E7 | 7 HELP-blocked rows (HELP7) | blocked since 2026-12-11 11:28Z | git13/21/28/29/41/5/6; no engine answer recorded in-tree since that clock; HELP-blocked grew 5 -> 8 between the 04:44:50Z and 06:31:01Z freezes (no per-row transition claimed) | prompt-supplied hub brief (tier B) + `tests/test_landed_plus_blocked_seat_1210.py:117` |
| E8 | git4 READY -> HELP contrast (earlier flip, opposite direction) | READY 2026-12-11T05:47:15Z -> HELP 2026-12-11T06:25:39Z | 2304 s, tests-red ground (`tests/test_two_row_divergence_1210.py:245`; `tests/test_longest_ready_wait_landed_1210.py:216`). Direction is opposite (READY->HELP); kept separate, never merged into E2-E4 | in-tree artifact, 2026-12-11 (tier P) |
| E9 | Cohort ladder (same freeze family) | 2026-12-11 05:47:15Z -> 06:25:39Z (git4); 06:26:49Z (git13 r13); 06:27:38Z (git28 r13); 06:27:58Z (git41 r12) | git4 READY -> HELP (tests-red ground) = 2304 s (38m24s); git13/git28/git41 re-posts land 86/129/143 s after their sibling lands (06:25:23/29/35Z). Rounds r12/r13 are counters on single row ids, not row counts | repo-carried (`tests/test_last_of_burst_blocked_sibling_1210.py:262-276`) |
| E10 | `land_gate.decide` re-run on synthetic bundles, this checkout | measured 2026-12-12 | `(SEEN, READY sha, HELP repeat)` head=sha -> `('land', 'SEEN before READY 914304e9b5e3')`; `(SEEN, READY, FIX after)` -> `('hold', 'FIX after READY')`; `(READY, HELP, no SEEN)` -> `('hold', 'no SEEN before READY …')`; `(SEEN, READY, DECIDED land)` -> identical `land`; `ready_note.parse('HELP: …')` -> kind `None`; `ready_note.parse('DECIDED: …')` -> kind `None`. Measured this run, see Check lines | measured artifact (tier M), this run |
| E11 | Repo greps, this checkout, HEAD `bdd9f42` | measured 2026-12-12 | `t_261211022142176eae`: 0 hits outside landed `studies/own-help-to-ready-1210.md` and its tests; `914304e9b5e3` lives in git history only, not in tree text; `git27-pool-health-blocked-flip-1212`: 0 hits pre-write; 456 files in `studies/` pre-write; `tools/test_study_door.py` absent | measured artifact (tier M), this run |
| E12 | needs_lead state | current cycle | Current N — no new needs_lead condition this cycle (git45 allocation); kinds 1-2 never count; threshold 4 counted unrepaired asks or 24 h unrepaired human-only | prompt-supplied hub brief (tier B) + `studies/git16-help-escalation-threshold-1210.md:20-24,78` |
| E13 | git15 resume (runner cadence watch) | applied 2026-12-11 06:25:08Z, no pickup in 4h | Separate row; not this row's ground, but shows pickup lag is a live condition this cycle | prompt-supplied hub brief (tier B) |

## Stage table — the flip, replayed (D)

| Stage | Event | At-time (UTC) | Elapsed | Evidence |
|---|---|---|---|---|
| S0 | Row `t_261211022142176eae` filed (row-id prefix decoded) | 2026-12-11T02:21:42Z | — | E1 (derived) |
| S1 | HELP blocked, tests-red ground | 2026-12-11T11:23:39Z | 32517 s after S0 (derived) | E2 (brief; day pinned by E3) |
| S2 | Repair interval: classify + fix + test on the seat | 11:23:39Z -> 12:43:00Z | 4761 s (79m21s, derived) | bounded by E2 and E3 |
| S3 | Repair commit `914304e9b5e3` on parent `4db478d` (716 s-old tip) | 2026-12-11T12:43:00Z | 716 s after parent (derived) | E3, E5 |
| S4 | READY note naming `914304e9b5e3` posted | 2026-12-11T12:44:28Z | 88 s after commit; 4849 s (80m49s) after HELP (derived) | E4 |
| S5 | Lander pass (would land) | would require gate pass | did not happen — sha not ancestor of HEAD (E5) | E5 |
| S6 | Status stayed blocked | through cycle 168 freeze | 0 s advance — row never became ready/landed | E6 |
| S7 | Census: 38 zero-open seats, open 11 | 2026-12-12T10:24:31Z-10:28:04Z | — | E6 (brief) |

The filed->commit leg (37278 s) is clock time, not measured work time: it
contains the seat's build, its HELP/READY notes, and the wait for the
repair. Nothing in this clone splits it further, and the HELP note text
is not in tree (E11 of `studies/own-help-to-ready-1210.md`).

## How the flip happened without a status change (graded, not asserted)

The flip is a **note-level event**, not a state-machine transition. Three
independent facts, all measured, separate the READY note from a status
change:

1. **The note parser is blind to HELP and DECIDED.** `ready_note.parse`
   returns kind `None` for both (E10, measured this run). So posting a
   READY note on a row whose status is blocked does not, by itself,
   move the row through any coded gate: HELP is prose, DECIDED is prose,
   and neither is a gate input. The gate (`land_gate.decide`) reads only
   READY/SEEN/FIX and the sha prefix. A "flip" is therefore whatever
   the *note list* says, not whatever the *status field* says.
2. **The gate did not land this row.** E5: the sha is not an ancestor of
   HEAD and its file is absent at HEAD. The branch ref still resolves to
   `914304e9b5e3…` (per `studies/own-help-to-ready-1210.md` E7/E8), so
   a sha-prefix mismatch is unlikely; the hold is one of the other two
   gate conditions — (a) no SEEN note between the previous READY and
   this one, or (b) a FIX note after the READY. Those cells are NIC (no
   board note ledger in clone); they are the unknowns in the table below.
   E10 re-runs the gate on bundles this run and confirms the two hold
   reasons are real and distinct (`'no SEEN before READY …'` vs
   `'FIX after READY'`), and that HELP/DECIDED insertion never flips a
   `land` to `hold` or back.
3. **The board's status stayed blocked.** E6: at the cycle 168 freeze
   git4 is still among the 8 blocked rows, classified "READY-flipped".
   So even though a READY note exists (S4), the row's status field was
   never relabelled ready/landed — consistent with the lander never
   landing it (S5 never happened). The READY note is a fact *on* the row;
   the status is a separate fact *about* the row; "READY-flipped" is the
   name for the mismatch between them.

Graded routes (from `studies/own-help-to-ready-1210.md` §"How the
tests-red ground was cleared", reused here):

- **S3/S4 route — rebase-on-tip + clean rerun + fresh SEEN/READY: best
  supported.** The payload is docs-only (E3: 1 file, 217 insertions, no
  code/test), the parent was 716 s old at commit time (E3), and the
  prescribed tail is "push the new sha, fresh SEEN for that head, then a
  new READY" (`studies/tests-red-triage-1210.md:171-174`). The 88 s
  commit->READY cadence (S4) matches the observed tail.
- **S1 route — XPASS(strict) de-xfail: unsupported.** De-xfailing edits a
  test file; E3 contains no test file.
- **S2 route — content-red code fix: refuted at this sha.** A behaviour
  defect stays red until named code fixes land
  (`studies/tests-red-triage-1210.md:165`); E3 changes no code.

Bound on the claim: the original failing nodeid, the HELP note text, and
the SEEN/FIX positions are not in this clone (E11 of
`studies/own-help-to-ready-1210.md`), so *which* of S3/S4 fired on
2026-12-11 is not readable here, and the gate's hold reason for this
specific sha is not decidable from clone evidence. What is proven: the
clearing event was a new sha on a fresh tip with a docs-only diff,
followed within 88 s by a READY naming it, and the row **still never
landed and never changed status** — so the flip was a note, not a
release.

## The unknown cells (what the first step must read off the row itself)

| Cell | Why it decides the branch | Known? |
|---|---|---|
| HELP ground text verbatim + note at-time (incl. r-clock if any) | Names the release class: parser/mirror -> R1/R2; tests-red/FIX -> new READY; authority -> DECIDED; human-only -> needs_lead | No — 0 in-tree hits (E11) |
| SEEN before the (unknown) READY? | Gate requirement 1 (`land_gate.py:145-147`); if absent, the flip cannot release without a fresh SEEN | No |
| FIX after the (unknown) READY? | Gate requirement 2; a FIX makes the READY stale (K05) | No |
| READY sha vs branch head (head still `914304e9b5e3…`?) | Gate requirement 3 (`land_gate.py:139-143`); branch ref still resolves (per `studies/own-help-to-ready-1210.md` E7/E8) but HEAD does not contain the sha | Partial — branch ref yes, HEAD no |
| BRIEF-MIRROR / DECIDED note already on the row? | Mirror branch precondition (pre-READY); if DECIDED stands, release is re-pass alone | No |
| Round count / counted unrepaired asks for this row | needs_lead threshold (4 counted or 24 h human-only) | No |
| HELP note calendar date / clock for this row | Conditional same-day vs next-day fork; 24 h clock rung | No (brief gives aggregate 11:28Z only) |
| Why status stayed blocked (gate hold vs status classification) | Distinguishes "repair the gate" from "relabel the row" | No — board state not in clone |

## What the flip means for the pool (ranked)

Keyed on the quoted ground, per `studies/help-hold-release-1210.md:155-163`
(R1-R5) plus the gate branch — first row that matches the quoted ground
is the release path. The flip-without-status-change pattern is a
population fact (E6), not a per-row ground, and must not be used as
evidence for any single row (exam class 4).

| Rank | Lander note ground (quoted) | Note text that releases it | Seat work |
|---|---|---|---|
| 1 | Gate already passes; hold is prose HELP over a landable READY (flip case) | `DECIDED: land - READY <sha> <at>, SEEN before, no FIX after, HELP grounds <quoted>` + one lander re-pass (`studies/help-release-outcomes-1210.md:85-93`) | none — same-sha re-push is no-evidence |
| 2 | R1 parser-false FILES hold ("outside the brief's FILES" on a seat-prefixed / heading-less mirror) | Quoted `files_of(mirror)` returning real paths + quoted `git diff --name-only` subset + mirror at-time after the ground | none if diff is a true subset |
| 3 | FIX after READY / tests-red ground (git4 class, E2/E8/E9) | `FIX` answered on the row: fresh SEEN + READY on a new sha with CHECK output (K05) — classify content/runner/stale-base first, one probe, then fix | new READY only |
| 4 | R2 mirror-divergence / unreadable brief (pre-READY) | Digest pair (hub version signal + repo sha) + named divergent field + correction note at-time; `brief_rel` alone never qualifies | re-enter after correction |
| 5 | R5 kind 3-5 (capability / external / repeated failure) or human-only | `DECIDED: <choice> - <why>` on the row: capability supplied, owner swapped by score (C9), acted, or re-plan/split (S02); human-only -> needs_lead immediately (no count) | none on mirror/FILES evidence alone |
| — | Bare HELP re-ask at r-clock / same-sha re-push / status relabel | Releases nothing: HELP/DECIDED tokens flip no verdict (E10); re-push changes no gate input; relabelling status does not land the sha | wasted cycle — rejected |
| — | needs_lead short-circuit (4 counted unrepaired asks, or 24 h human-only) | Row state written on the row + surfaced as HELP `needs_lead: <row id> - <kind>` at priority 3 (`superleader/wake.py:8-14`); lead answers before any new take; seat released (H01) | none; row re-enters queue by score (C9) |

## Findings

1. **The flip was note-level, not a release.** S0-S4 (4761 s HELP->commit,
   88 s commit->READY) produced a READY note, but S5 (lander pass) never
   happened (E5: sha not ancestor, file absent) and S6 (status change)
   never happened (E6: still blocked at cycle 168). Three independent
   measurements support this: the parser is blind to HELP/DECIDED (E10),
   the sha is absent from HEAD (E5), and the board status is still
   blocked (E6). A READY note on a blocked row is therefore a *fact on
   the row*, not a *transition of the row* — the two must be read
   separately.
2. **The repair route is graded, the hold reason is not.** E3's diff is
   docs-only on a 716 s-old tip, which refutes S2 (code fix) and leaves
   S1 (de-xfail) unsupported (no test file in the diff); what remains is
   the S3/S4 tail (rebase, clean rerun, fresh SEEN, new READY). But the
   gate's actual hold reason for this sha — no SEEN vs FIX after READY
   vs sha mismatch — is NIC, because no board note ledger lives in this
   clone. The flip's *cause* (repair) is measurable; the flip's *block*
   (gate condition) is not. Quoting the hold reason is the first
   executable step, not a guess from the route.
3. **HELP and DECIDED change no verdict — re-measured today.** E10 re-runs
   `land_gate.decide` 2026-12-12: HELP and DECIDED tokens leave the
   verdict byte-identical (`land` when SEEN/sha/no-FIX hold); only FIX
   flips to `hold`. So the 11:23:39Z HELP clock, any repeat, and any
   "READY-flipped" label are prose holds over a READY whose landability
   is decidable only from the unknown cells (SEEN position, FIX position,
   sha vs head). Release therefore starts with a quoted recompute on the
   row, not with seat work or a status relabel.
4. **The flip-without-status-change is a population fact, not a ground.**
   E6: git4 is the only one of the 8 blocked rows classified
   "READY-flipped"; the other 7 are HELP. E7: HELP-blocked grew 5 -> 8
   between the 04:44:50Z and 06:31:01Z freezes with no per-row transition
   claimed. The classification is useful as a count of how many blocked
   rows carry a READY note (here: one) and as a measure of engine-answer
   latency; it is not evidence that any one row shares another's ground,
   and must not be used to assign a ground by analogy (exam class 4).
5. **The earlier git4 flip runs the opposite direction and is a different
   event.** E8: READY 05:47:15Z -> HELP 06:25:39Z (2304 s, tests-red
   ground) on the same seat. Seat + ground match, row identity is
   unproven in-tree; merging it with E2-E4 would invent a multi-hour
   single-row saga this clone cannot support. The two flips stay separate
   rows, separate studies.
6. **needs_lead is currently N, and stays N unless the ground says
   otherwise.** E12: current N (no new condition) and kinds 1-2 never
   count. A row reaches needs_lead only on 4 counted unrepaired asks or
   a 24 h unrepaired human-only ask. With the ground unread, neither can
   be asserted for this row; the triage procedure reads the ground first
   and only then tests the two conditions. Asserting needs_lead now would
   be an invented rule (class 11).
7. **The seat is free; the row is not.** E6 + H01: a blocked row frees
   its seat, not its assignee. This study row is workable while the
   git4 row stays held. Conflating seat release with row release would
   either re-push needlessly (rank —) or hold this seat from useful work.
   They are separate verdicts, recorded separately.

## Proven math (flagged, any age — year-only, not counted as dated sources)

- **Repair-reset tail** (proven math, flagged): escalating after k
  unrepaired asks false-escalates a recoverable row with probability
  (1-p)^k — reaching an r-clock as a counter says nothing about k until
  kinds and repairs are counted from the notes.
- **Token-invariance** (proven math, flagged): a verdict function that
  never reads two tokens returns the same verdict under any insertion of
  those tokens. E10 measures exactly this for HELP/DECIDED today.
- **Stage arithmetic** (proven math, flagged): 4761 s = 79m21s (HELP
  11:23:39Z -> commit 12:43:00Z); 88 s (commit -> READY 12:44:28Z);
  4849 s = 80m49s (HELP -> READY); 716 s (parent 12:31:04Z -> commit);
  32517 s = 9h03m37s (filed 02:21:42Z -> HELP); 37278 s (filed ->
  commit). All recomputed with stdlib datetime this run.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py:73-77`: tool within
60 days, method within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: this row's brief — cycle 168 census, 38 zero-open seats, 7 HELP-blocked since 11:28Z + 1 READY-flipped (git4), open 11, needs_lead current N | 2026-12-12 | row `t_261212103413e61a53` brief | tool (60d) | E6-E7, E12-E13; labelled brief-supplied |
| 2 | tool, 2026-12-11: own HELP->READY flip study — flip replay, stages, repair grading, unknown cells | 2026-12-11 | `studies/own-help-to-ready-1210.md` (git4, row t_2612120048278985d0) | tool (60d) | Template, E1-E5, stages, repair routes |
| 3 | tool, 2026-12-11: git objects for the flip commit and parent | 2026-12-11 | `914304e9b5e3c92cb2893421f50809d20b2b9cce` at 2026-12-11T12:43:00Z; `git cat-file` / `git show` run 2026-12-12 | tool (60d) | E3, E5 commit facts |
| 4 | tool, 2026-12-11: tests-red triage study (S1-S6 signal table + SEEN/READY tail) | 2026-12-11 | `studies/tests-red-triage-1210.md:162-174` | tool (60d) | Clearing-route grading |
| 5 | tool, 2026-12-11: HELP-hold release checklist R1-R5 keyed on quoted ground | 2026-12-11 | `studies/help-hold-release-1210.md:155-163,270-294` | tool (60d) | Ranked lander-text requirements table |
| 6 | tool, 2026-12-10: HELP escalation threshold — repair definition, needs_lead at 4 counted or 24 h, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:20-24,78` | tool (60d) | needs_lead conditions, E12 |
| 7 | tool, 2026-12-10: HELP-release outcomes — DECIDED + re-pass released the 00:17 wave, zero re-pushes; mirror pre-READY only | 2026-12-10 | `studies/help-release-outcomes-1210.md:18,55-60,85-93` | tool (60d) | Rank 1 release mechanics |
| 8 | tool, 2026-12-11: 06:31:01Z freeze census and r12/r13 re-post ladder (git13/git28/git41, git4 tests-red flip) | 2026-12-11 | `tests/test_last_of_burst_blocked_sibling_1210.py:262-276`; `tests/test_landed_plus_blocked_seat_1210.py:117,141-143` | tool (60d) | E7, E9 cohort contrast, r-counter reading |
| 9 | tool, 2026-12-12: coded land gate + note parser re-run live on HELP/DECIDED/FIX bundles | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, run this session | tool (60d) | E10; HELP/DECIDED change no verdict |
| 10 | tool, 2026-12-12: S03 READY-PATCH pattern (doc-line conditions) | 2026-12-10 | `studies/s03-readypatch-pattern-1210.md:129-158` | method (2y) | Why S1 de-xfail does not fit E3 |
| 11 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage | 2026-12-07 | arXiv:2612.11599 via `studies/help-hold-release-1210.md:172` | method (2y) | Repeat defined by repair, not message count |
| 12 | method, 2026-08-14: HTTP caching — validators keep a copy honest; location is not version | 2026-08-14 | MDN HTTP Caching via `studies/help-hold-release-1210.md:177` | method (2y) | Digest-pair shape for mirror evidence (rank 4) |

## Ranked recipe (what releases this row, in order)

Criteria carried from the predecessor (weights unchanged so the update is
comparable): **C1** explains the coded gate (0.30) · **C2** no wasted
seat cycle (0.20) · **C3** falsifiable from own notes (0.20) · **C4**
in-tree reuse (0.15) · **C5** landing safety (0.15).

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Recompute gate, then DECIDED + lander re-pass (winner, if gate passes) | 5 | 5 | 5 | 5 | 4 | **4.85** |
| D. Fresh SEEN + READY answering the ground (mandatory branch if gate fails / tests-red) | 3 | 2 | 5 | 4 | 5 | 3.65 |
| B. Mirror-first: BRIEF-MIRROR/digest evidence, then re-enter | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Same-sha seat re-push ("push again") / status relabel | 1 | 1 | 4 | 3 | 2 | 2.05 |
| E. Hold and re-ask HELP again / prioritise by r-number or population count | 1 | 1 | 1 | 5 | 2 | 1.75 |

Arithmetic (recomputed): A = 1.50+1.00+1.00+0.75+0.60 = 4.85.
D = 0.90+0.40+1.00+0.60+0.75 = 3.65. B = 0.60+0.60+0.60+0.60+0.60 = 3.00.
C = 0.30+0.20+0.80+0.45+0.30 = 2.05. E = 0.30+0.20+0.20+0.75+0.30 = 1.75.

**Winner: Option A — quote the grounds, recompute, then DECIDED +
re-pass (first = do first).** It wins C1 outright (E10: the gate is blind
to HELP/DECIDED), C2 (zero seat work), C4 (Source 7's proven joint
path). Option D is mandatory the moment the recompute shows FIX-after-READY
/ tests-red, missing SEEN, or sha mismatch — there A is forbidden, not
merely beaten. Option B is correct only pre-READY or on a
brief-divergence ground, with a digest pair (Source 12). Options C and E
are rejected: C changes no gate input and risks sha drift (and relabelling
status does not land the sha); E spends the ask ladder and, by r-number
or population count, mistakes a re-post counter or a population
classification for evidence (Findings 3, 4).

### Winner steps for this row (in order)

1. **Read the row's own notes first.** Quote every HELP ground verbatim
   with note at-times (incl. the r-clock note and its calendar date), the
   SEEN/FIX positions around any READY, the READY sha, and any
   BRIEF-MIRROR/DECIDED note already standing. Fill the unknown-cells
   table; no branch is chosen before it. Also record whether status
   stayed blocked because of a gate hold or because of a status
   classification — the two need different fixes.
2. **Recompute the gate on that quoted list** (E10 test): SEEN before
   READY + sha prefix-matches head + no FIX after -> gate passes ->
   step 3. Any failure -> step 4 (tests-red: classify
   content/runner/stale-base with one probe before any edit).
3. **DECIDED + re-pass (gate passes).** Write `DECIDED: land - READY
   <sha> <at>, SEEN before, no FIX after, HELP grounds <quoted>` on the
   row; run/await one lander pass. No seat re-push, no status relabel.
   If the ground is brief divergence or R1 parser-shaped, quote the
   digest pair / `files_of` + diff lists alongside as evidence.
4. **New READY (gate fails).** Fresh SEEN + READY on a new sha with CHECK
   output answering the quoted ground (K05), then re-enter step 3.
   Mirror first only if the failure is an unreadable/divergent brief
   (pre-READY mechanics).
5. **Test needs_lead only after the ground is quoted.** Count unrepaired
   asks by kind (kinds 1-2 never count); check the 4-count and the 24 h
   human-only clock against the quoted note at-times. If neither
   condition holds, needs_lead stays N and is not asserted
   (`studies/git16-help-escalation-threshold-1210.md:20-24,78`).
6. **Record the timestamps** (READY at-time, HELP at-time, r-clock
   at-time with calendar date, DECIDED/release t, and whether the status
   field moved) on the row. Never a bare next-round HELP: if step 1
   cannot be filled from hub notes, write `DECIDED: hold - <missing cell>`
   (H05) naming the missing input.
7. **HELP7 triage (population, not this row).** Count the 7 rows and the
   engine-answer latency; do not assign any row's ground from the count
   or from git4's "READY-flipped" classification. Each of the 7 gets its
   own winner step 1 from its own notes. A population-level release is
   forbidden until every row's ground is quoted (exam class 4).

### Measurable check (falsifier)

Synthetic bundles through `land_gate.decide`, stdlib only (re-run E10):
`(SEEN, READY sha, HELP, HELP repeat)` -> `land`, unchanged by any
DECIDED insertion; `(SEEN, READY, FIX)` -> `hold`; `(READY, HELP)` no
SEEN -> `hold`. Asserted rates: HELP/DECIDED-induced verdict flips = 0;
false-land on hold bundles = 0. If a future parser change makes HELP or
DECIDED flip a verdict, this check turns red and the ranking must be
rescored — never weakened into passing (exam class 3). needs_lead
assertion: 3 counted unrepaired asks must NOT escalate; 4 counted asks
with an interleaved repair must NOT escalate; a single human-only ask
escalates immediately. Flip-without-status-change assertion: a row whose
status is blocked but whose note list passes the gate must still be
quoted at step 1 before any re-pass is requested — the gate passing does
not by itself relabel status.

## First executable step

On the blocked row `t_261211022142176eae` (seat/lead with hub access,
this cycle): winner step 1 — quote the note list incl. the r-clock's
calendar date, the SEEN/FIX positions, the READY sha vs head, and whether
status stayed blocked because of a gate hold or a status classification
— then step 2's recompute, before any DECIDED, mirror wait, re-push,
status relabel or needs_lead assertion is requested. This study changes
no code; its deliverable is this file.

## Risks and open questions

- **The r-clock calendar date is unattested in this clone (E1, E11).**
  Same-day intervals are quoted conditional; a next-day date adds 86400 s
  to every r-clock age and crosses the 24 h clock rung. Step 1 reads the
  date off the hub note — the fork is recorded, not smoothed.
- **The quoted ground may select branch D, not A** (FIX/tests-red/sha/SEEN
  failure). The procedure (read -> recompute -> branch) survives either
  way; the branch label does not.
- **DECIDED has no parser**, so A-vs-re-pass-alone separation rests on
  the quoted recompute and timing (Source 7's boundary). Step 6's
  timestamps are what prove the path after the fact.
- **The hold reason for `914304e9b5e3` is unknown (E5, E11).** No SEEN
  vs FIX-after-READY vs sha-mismatch can be decided from clone evidence;
  the branch ref still resolves to the sha but HEAD does not contain it.
  Asserting any one hold reason would be an invented fact (class 4).
- **Freeze counts are counts, not transitions.** E6/E7 (8 blocked, 5 -> 8
  HELP-blocked) share denominator and freeze clocks, but no per-row path
  between freezes is claimed beyond this row's own note clocks. The
  "READY-flipped" classification is a count, not a ground.
- **needs_lead stays N until the ground is quoted.** Asserting it now
  would be an invented rule (class 11); the ladder is tested only on
  quoted note at-times.
- **This audit changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing notes and one existing pass only.

## FILES

- studies/git27-pool-health-blocked-flip-1212.md (new; this row's only file)

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-pool-health-blocked-flip-1212.md`
  -> `46` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git27-pool-health-blocked-flip-1212.md`
  -> `studies/git27-pool-health-blocked-flip-1212.md: dated=27 oldest=2026-08-14 reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `studies/git27-pool-health-blocked-flip-1212.md` absent pre-write (E11).
- Commit scope: this branch changes only `studies/git27-pool-health-blocked-flip-1212.md`
  (plus the pre-existing unstaged `opencode.json` harness edit, left unstaged).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 78.22s` (exit 0).

## READY

READY burst/t_261212103413e61a53 — branch/sha + CHECK output recorded above
(`grep` 46, freshness exit 0, suite `5069 passed, 4 skipped, 309 xfailed`), per done-when 3.
