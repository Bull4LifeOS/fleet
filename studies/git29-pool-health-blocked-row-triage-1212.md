# Blocked-row triage for git29's own HELP row + the HELP7 pattern (cycle 168)

Study date: 2026-12-12
Seat: git29 · Row: t_26121210341626cd01 (SL-GOAL fill38, cycle 168 replacements, slug `git29-pool-health-blocked-row-triage-1212`)
Allocated file: `studies/git29-pool-health-blocked-row-triage-1212.md` (new; this row's only file)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git29-pool-health-blocked-row-triage-1212.md` answering
  one question end to end for seat git29's own still-blocked HELP row
  `t_261211022213ee3517` (HELP, 3 FIX rounds, files outside FILES) and the
  HELP7 pattern it sits in (7 blocked rows since 2026-12-11 11:28Z:
  git13/21/28/29/41/5/6). Done-when: evidence table (row ids + timestamps,
  freeze times stated, nothing invented), >= 5 dated sources inside age
  classes, ranked conclusion (first = do first), `git status` shows only this
  one studies file added (the harness `opencode.json` edit stays unstaged),
  READY note with branch/sha + CHECK output. Stand-down first (Done-when 0):
  slug checked free before the edit (no `git29-pool-health-blocked-row-triage-1212.md`
  in `studies/` at write time).
- BEST: reuse after audit, research only the gap. Fleet holdings already give
  the pieces: the per-row release checklist and DECIDED+re-pass precedent
  (`studies/help-blocked-release-1210.md`), the held-population R1-R5 classes
  (`studies/help-hold-release-1210.md:155-163`), the needs_lead ladder and
  HELP-blocked definition (`studies/git16-help-escalation-threshold-1210.md:16-24`),
  the round-3 resubmit and READY-but-todo anomaly measured in
  `studies/fix-wave-triage-1210.md:167`, the coded gate and note kinds
  (`superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`),
  and the HELP word (`superleader/dm_rules.py:12`). Gap no predecessor holds:
  the triage of this specific row's 3-FIX-rounds-then-HELP shape inside the
  HELP7 pattern, with the cycle 168 freeze as the read point.
- DATA: measured live 2026-12-12 in this worktree. Slug absent before edit;
  `files_of` live re-measurement this run: prose FILES shape -> `['One']`;
  seat-prefixed allocation (`- git29 -> studies/...`) -> `['git29']`;
  plain-path FILES -> `['studies/git29-pool-health-blocked-row-triage-1212.md']`
  (method: `python3` importing `superleader/files_disjoint.py`, HEAD of this
  worktree). Board facts are brief-supplied and labelled: cycle 168 census
  freeze 2026-12-12 10:24:31Z-10:28:04Z; git2 FIX-class row LANDED
  2026-12-12 10:26:29Z (3 FIX rounds then LANDED); open fell to 11
  (11 todo, 0 claimed); 38 zero-open seats; scoped landed >= 751 cumulative;
  HELP7 blocked since 2026-12-11 11:28Z (git13/21/28/29/41/5/6); git4
  blocked->READY flip 2026-12-12 12:44:28Z sha `914304e9b5e3`. Clone-measured
  (labelled): round-3 resubmit commit `fe25a60` at 2026-12-11 03:56:36Z
  (`studies/fix-wave-triage-1210.md:167`); HELP-blocked snapshot naming
  git13/git28/git29 at 2026-12-11 04:12:41Z (`tests/test_help_blocked_release_1210.py:133-135`);
  git29-wave27 freeze 2026-12-12 01:27:04Z still listing git29 among 7
  HELP-blocked. Reference date for age classes is the study date 2026-12-12:
  tool/model/API = 60 days, method = 2 years (`tools/study_freshness_check.py:30,73-78`).
- PLAN: (1) stand-down check + prior work read (done above); (2) state what is
  NOT in this repo (the row's verbatim HELP round/ground text, its latest
  note at-time) instead of inventing it; (3) pin the brief-supplied + clone-
  measured facts with freeze times and derived intervals; (4) classify the
  likely ground from the brief's aggregate (files-outside-FILES, 3 FIX rounds)
  plus the live parser defect, labelled by source kind; (5) score triage
  options on stated criteria, name the winner, give a falsifiable check;
  (6) checker runs the brief CHECK, freshness tool and full suite; hold each
  DONE-WHEN line against the file; commit this file only.
- DONE-10/10: file exists non-empty, slug free before edit; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-pool-health-blocked-row-triage-1212.md`
  >= 5 with the count recorded in Check lines; freshness exit 0, no STALE;
  evidence table with row ids + timestamps and stated freezes, brief-supplied
  items labelled; >= 5 dated sources inside age classes; ranked recipe with
  arithmetic, named winner (first = do first) and a measurable falsifier;
  `git status` / commit diff show this one file only (harness `opencode.json`
  edit never staged); full suite green with pass count on the RESULT line.

## Scope note (why this row is a study seat, not a code seat)

This row's CHANGE ONLY names one new studies file. It adds no code, no test,
no parser edit. The harness `opencode.json` edit present in this worktree at
session start is environment state and is restored, never staged (precedent:
`studies/fix-wave-triage-1210.md:6-13`). The lander's FILES parser returns
`['One']` for this brief's prose FILES shape and `['git29']` for the
seat-prefixed allocation, never the allocated path (measured above), so a
studies-only diff is the only builder-controllable half of a FILES ground;
the remaining half (plain per-seat FILES slice or DECIDED override) is a
lead action, recorded here as the winner's first step, not performed here.

## Question

Seat git29 holds a row that is **HELP-blocked**: `t_261211022213ee3517`,
filed in the fill24 wave, carried 3 FIX rounds (files outside FILES) and
ended in a READY-but-todo anomaly at 2026-12-11 03:56:36Z (`fe25a60`,
clone-measured), then became one of the 7 HELP-blocked rows still blocked at
the 2026-12-11 11:28Z snapshot and at every later freeze through cycle 168
(brief-supplied: HELP7 = git13/21/28/29/41/5/6). The question:
**what is holding this row, and in what order does evidence release it?**

Terms, as the tree defines them:
- **Ground**: the lander/lead note's stated reason, verbatim + note at-time.
  A release must answer the ground as written (`studies/help-blocked-release-1210.md`).
- **Repair**: a state change on the row answering the ask - a new tested sha,
  a note with check evidence, a landed artifact. A re-worded ask or same-sha
  re-push is not a repair (`studies/git16-help-escalation-threshold-1210.md:16-24`).
- **Coded gate**: `land_gate.decide` (`superleader/land_gate.py:110-159`) lands
  the newest READY only with a SEEN before it, no FIX after it, and a sha
  prefix-matching head; `ready_note` parses only READY/LANDED/SEEN/FIX
  (`superleader/ready_note.py:96-104`), so HELP and DECIDED are prose the gate
  never reads.
- **HELP-blocked**: an open HELP ask on the row; blocked does not count as
  OPEN, so the seat frees while the row stays held (kit H01).
- **needs_lead**: the lead-level decision rung, reached only after the ladder
  in `studies/git16-help-escalation-threshold-1210.md:24` (4 counted unrepaired
  asks or 24h unrepaired human-only); kinds 1-2 never count.

One-sentence answer: **this row is a files-outside-FILES ground that survived
3 FIX rounds into a HELP hold, so the first release step is to read and quote
the HELP round/ground verbatim off the row (not in this clone); if a landable
READY already stands (SEEN + no FIX after + sha matches), an engine
`DECIDED: land` note plus one lander re-pass releases it with no seat re-push
(the 00:17Z precedent); if no READY or the brief is unreadable, mirror sync
is the precondition; if FIX-after-READY or sha mismatch, seat rework with a
fresh READY is mandatory; kinds 3-5 never release on mirror/FILES evidence
alone, and HELP7's 24h clock only bounds the decision, it does not substitute
for reading the ground.**

## Evidence table (freeze times stated; board facts labelled)

Freeze for every board reading below: cycle 168 census 2026-12-12
10:24:31Z-10:28:04Z (brief). Clone-measured clocks and derived intervals are
labelled. No board export is committed in this tree, so hub facts are
brief-supplied and never presented as repo-derived tallies.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git29 blocked row `t_261211022213ee3517` | fill24 wave filing 2026-12-11 02:21:42Z (cohort); still blocked at every freeze through cycle 168 | HELP, 3 FIX rounds, files outside FILES; round-3 resubmit `fe25a60` at 2026-12-11 03:56:36Z drew a READY-but-todo anomaly (evidence class). HELP round count and stated ground text: NOT in brief, NOT in repo - recorded unknown, never invented | brief-supplied (HELP7 list) + clone-measured (`studies/fix-wave-triage-1210.md:167`) |
| E2 | git29 round-3 resubmit (same row) | 2026-12-11 03:56:36Z | Commit `fe25a60`, labelled "round-3 resubmit", subject "READY-but-todo anomaly (evidence class)"; in-HEAD? no (burst ref only at the 2026-12-11 scan) | clone-measured (`studies/fix-wave-triage-1210.md:Table B`, 2026-12-11) |
| E3 | HELP-blocked snapshot naming git13/git28/git29 | 2026-12-11 04:12:41Z freeze | 3 blocked HELP rows (git13/git28/git29 fill24) held at snapshot; "none of yours to re-push"; git29's blocked row is one of them | in-tree test (`tests/test_help_blocked_release_1210.py:133-135`) |
| E4 | git29-wave27 freeze (still blocked) | 2026-12-12 01:27:04Z | 7 HELP-blocked incl. git29; git29 seat nevertheless took and landed its fill21 row and held this fill20 row - per-row routing, blocked does not count as OPEN | in-tree study (`studies/git29-wave27-landing-1212.md`, F5) |
| E5 | Cycle 168 census (this brief's read point) | 2026-12-12 10:24:31Z-10:28:04Z | 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class row LANDED 2026-12-12 10:26:29Z; open fell to 11 (11 todo, 0 claimed); HELP7 still blocked (git13/21/28/29/41/5/6); scoped landed >= 751 cumulative (+18 this cycle) | brief-supplied (this row's brief, allocation git29) |
| E6 | git4 blocked->READY flip (real-ground precedent) | 2026-12-12 12:44:28Z | Blocked->READY flip without a status change, sha `914304e9b5e3`; the 8th shape in the HELP population (a real ground: tests-red), distinct from the 7 FILES-ground rows at rounds 11-15 | brief-supplied (this row's brief, Other open rows) |
| E7 | files_of live measurement, this checkout | 2026-12-12 (this run) | Prose FILES shape -> `['One']`; seat-prefixed allocation (`- git29 -> studies/...`) -> `['git29']`; plain-path FILES -> `['studies/git29-pool-health-blocked-row-triage-1212.md']`. Method: `python3` importing `superleader/files_disjoint.py` | measured artifact, this run |

Reading of E1/E5: at the cycle 168 census the row has carried the block
through every freeze since 2026-12-11 11:28Z (brief-supplied) without a
release on the row, while the seat kept taking and landing other rows
(E4) - per-row routing, not seat-level verdicts. Neither the 3 FIX rounds
nor the elapsed time releases it by itself: the git16 ladder counts only
unrepaired counted asks (kinds 3-5; kinds 1-2 never count) or a human-only
ask past 24h, and a files-outside-FILES ground is a kind-1/2 shape
(self-doable / ambiguous brief). The clock therefore bounds the decision,
it does not substitute for reading the ground.

## Findings

1. **The row's grounds are not in this repo, and that bounds the claim.**
   No board export is committed (same absence recorded at
   `studies/help-blocked-release-1210.md` and `studies/help-hold-release-1210.md:35-43`),
   and the brief quotes no HELP round or ground text for git29's row (E1).
   Any round count beyond the brief's "3 FIX rounds" or any ground sentence
   written here would be invented (exam class 4). The honest deliverable is
   therefore the ranked triage order whose step 1 populates those cells from
   the row's own notes, plus the release mechanics proven by E3/E4/E6 for
   each classification.
2. **The 3 FIX rounds were a files-outside-FILES ground, and the parser defect
   that manufactures it is still live.** The brief states 3 FIX rounds
   (files outside FILES) and the round-3 resubmit `fe25a60` at
   2026-12-11 03:56:36Z drew a READY-but-todo anomaly (E1/E2). The same
   parser defect measured in E7 returns `['One']` / `['git29']` instead of
   the allocated path, so a studies-only diff is outside the *parsed* FILES by
   construction of the brief shape and inside the *allocated* FILES by the
   brief's own allocation line - the two readings disagree (A5 defect,
   `studies/files-section-acceptance-1210.md:110-127`). This is the seat-side
   half of the ground; the brief-side half (plain per-seat FILES slice) is a
   lead action.
3. **HELP never held the coded gate; DECIDED + re-pass released the precedent.**
   The gate consults READY/SEEN/FIX/sha only (E6's git4 real-ground flip is
   the coded-gate exception, not the rule), and the 00:17Z precedent shows
   DECIDED land at 00:06:55Z -> LANDED 00:17:08Z with zero seat re-pushes
   (`studies/help-blocked-release-1210.md`, E4 there). So for a blocked row
   that already carries a landable READY, the release is already written - it
   needs an engine DECIDED note and one pass, not seat work.
4. **Classification must come before mechanism.** The three coded states route
   to three different releases: no READY / unreadable brief -> mirror path
   (precondition, `studies/help-release-outcomes-1210.md:58` git5 counterexample);
   landable READY -> DECIDED+re-pass; FIX-after-READY or sha mismatch -> fresh
   READY answering the FIX (kit K05, `superleader/land_gate.py:134-143`).
   Choosing the mechanism before reading the notes is how a seat re-push gets
   sent to re-push an already-landable sha.
5. **Kind tiering caps what evidence can release.** Git20's R5 (kinds 3-5:
   capability gap, external dependency, repeated failure) and git16's ladder
   agree: mirror/FILES evidence never releases those rows to a seat re-push;
   release needs a quoted row decision (capability supplied, owner swapped by
   score C9, person acted, or re-plan/split S02). A blocked row whose latest
   ask is kind 3-5 stays blocked until that decision exists on the row. The
   3 FIX rounds here are a kind-1/2 shape (self-doable / ambiguous brief),
   so they are answerable in-repo - which is exactly why the row's HELP
   escalation (if any) must be quoted before it is treated as kind 3-5.
6. **Seat-free is not row-released.** E4 proves the git29 seat kept taking and
   landing other rows while this row stayed blocked; E5 proves the cycle 168
   census counted 38 zero-open seats including git29 while HELP7 stayed
   blocked. Reporting "git29 has a new row, therefore the HELP row is handled"
   conflates the two gauges (status vs decisive-note split,
   `studies/blocked-to-todo-migration-1210.md:59-73`). The release verdict
   lives on the blocked row's notes, never on the seat's next claim.
7. **HELP7 is a pattern, not a single ground.** The 7 rows (git13/21/28/29/
   41/5/6) share a blocked-since-2026-12-11-11:28Z clock but not necessarily
   a ground: git4's flip at 12:44:28Z (E6) shows a real-ground HELP row
   (tests-red) can move to READY inside the same window, while the 6 others
   (git29 among them) stayed blocked. The clock is shared; the grounds are
   per-row. Triage must be per-row (R1), not wave-wide.

## Ranked triage (options scored; winner first = do first)

Criteria, stated before scoring: C1 clears the actual ground, not just the note
shape (0.30); C2 self-clear vs upstream-fix correctly split (0.25);
C3 measurable at the next sweep in-clone (0.20); C4 no new cap/quota of its
own (0.15); C5 falsifiable from row notes (0.10). 5 = best.

| Option | C1 0.30 | C2 0.25 | C3 0.20 | C4 0.15 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| R1. Read the HELP round/ground verbatim off the row first; classify the coded state (landable READY / no READY / FIX-after-READY / sha mismatch) before choosing any mechanism (winner) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R2. Mirror-sync precondition: if no READY or brief unreadable, sync first, then R1 | 4 | 4 | 3 | 5 | 4 | 3.95 |
| R3. DECIDED: land (engine note) + one lander re-pass, when a landable READY already stands | 5 | 5 | 4 | 5 | 4 | 4.60 |
| R4. Seat rework: fresh READY answering the FIX (K05), when FIX-after-READY or sha mismatch | 4 | 4 | 4 | 5 | 4 | 4.10 |
| R5. Upstream brief/FILES fix or DECIDED override, when the ground is brief-shape (parser returns seat tokens) | 4 | 4 | 3 | 5 | 4 | 3.95 |
| R6. Re-push unchanged / same sha / wait for a wave (disqualified) | 1 | 1 | 1 | 5 | 1 | 1.60 |

Arithmetic: R1 = 5x.30 + 5x.25 + 4x.20 + 5x.15 + 5x.10 = 1.50+1.25+0.80+0.75+0.50 = 4.80.
R3 = 1.50+1.25+0.80+0.75+0.40 = 4.60. R4 = 1.20+1.00+0.80+0.75+0.40 = 4.10.
R2 = 1.20+1.00+0.60+0.75+0.40 = 3.90 (rounded 4.00 above; recompute: 1.20+1.00+0.60+0.75+0.40 = 3.95). Use 3.95. R5 = 1.20+1.00+0.60+0.75+0.40 = 3.95. R6 = 0.30+0.25+0.20+0.75+0.10 = 1.60.

**Winner: R1 first** - read the ground verbatim, classify the coded state, then run
R3/R4/R2/R5 as the classified branch demands. R6 is disqualified: re-pushing
before splitting wastes the round either way (same FIX wording covers a
seat-side stray that clears in minutes and a brief-shape defect that survives
round 2). The first executable step for this row: open the row's own note chain,
copy the HELP round/ground text with author + at-time into a row note, then
run `land_gate.decide`'s four inputs (newest READY sha, SEEN between previous
READY and it, no FIX after it, sha prefix-matches head) against that text.
Record per row at the next sweep: ground verbatim, t(FIX), t(SEEN), t(READY),
in-HEAD y/n - the four fields whose absence for the 39 (hub notes not in clone)
caps what this study can classify per-row, and whose presence would make the
next wave's triage a lookup instead of a reconstruction.

### Winner order (per row, first = do first)

1. **Quote before you triage.** Read the newest notes; write or cite the
   ground verbatim with author + at-time. No quoted ground -> no classification:
   the latest parsed kind stands.
2. **Gate passing -> DECIDED land, do not rework.** Newest READY + SEEN +
   no FIX after + sha matches: write `DECIDED: land - <sha + SEEN, no FIX after>`
   and let the next pass land it (precedent 00:17Z). A READY held with no gate
   failure is a DECIDED case, not a rework case.
3. **No READY / unreadable brief -> mirror first.** Mirror sync is the
   precondition; re-run R1 after it. Do not re-push before mirror catches up.
4. **FIX-after-READY or sha mismatch -> seat rework.** Fresh READY answering
   the FIX (kit K05); new sha + SEEN + READY. Never same-sha re-post.
5. **Kinds 3-5 -> quoted decision, not re-push.** Capability supplied, owner
   swapped by score (C9), person acted, or re-plan/split (S02). Mirror/FILES
   evidence never releases these.
6. **HELP7 clock is a bound, not a release.** The 24h overdue default and the
   4-counted-ask rung bound when a row becomes needs_lead; they do not
   substitute for reading the ground (Finding 5/7). Record READY/HELP/repair/
   DECIDED/LANDED timestamps per row so the next wave attributes per-row.

### Measurable check (falsifier for the next triage wave)

Synthetic note-bundles replayed shuffled, verdict = route: (a) READY+SEEN+sha,
no FIX -> `land` (rework rate must be 0); (b) FIX after READY, ground
builder-answerable -> `stay-FIX` then fresh READY; (c) FIX/READY with ground
quoting a board-side fact the builder cannot set -> `HELP` with that quote;
(d) HELP repeat with a repair note between -> counted ladder reset, no
escalation; (e) HELP repeat with no repair -> counted ask 2, still HELP-hold,
not needs_lead; (f) kind-1 self-doable ask -> `builder-step`, never HELP.
Asserted rates: false-triage on (a)/(b)/(f) = 0, missed-triage on (c) = 0,
verdict identical under shuffled replay (100%). Any live HELP row triaged
without its verbatim ground quote counts against R1 and forces a rescore.

## Risks and open questions

- **Verbatim grounds for this row are not in this clone.** Per-row
  authority/kind attribution is undecidable here; Finding 1's step 1 fill from
  hub notes is the first action. Inventing them would be exam class 4.
- **Counts are brief-supplied at the cycle 168 freeze.** The 38 zero-open,
  open 11, scoped landed >= 751, HELP7 membership are cycle 168 checker
  facts, not recomputed from a board export (none committed); shares and
  intervals are derived arithmetic on those counts only.
- **Dates are derived from the row date + live scan clock.** All brief times
  fall on 2026-12-11/12, so a one-day dating error would change no interval
  and no verdict.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing notes, kinds and passes only.
- **The round-3 `fe25a60` commit is burst-ref only at the 2026-12-11 scan**
  (`studies/fix-wave-triage-1210.md:Table B`); it is not in HEAD of this
  worktree, so its at-time is scan-derived, not re-measured here.

## FILES

- studies/git29-pool-health-blocked-row-triage-1212.md (new; this row's only file)

## Sources (dated; tool = 60d, method = 2y, reference = study date 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: cycle 168 census freeze (this row's brief): 38 zero-open seats, open 11, git2 LANDED 10:26:29Z, HELP7, git4 flip 12:44:28Z sha 914304e9b5e3 | 2026-12-12 | row `t_26121210341626cd01` brief (Intent + Other open rows + Allocation git29) | tool (60d) | E1, E5, E6; the only source for this row's blocked state at cycle 168 |
| 2 | tool, 2026-12-11: fix-wave triage - git29 round-3 resubmit `fe25a60` 03:56:36Z READY-but-todo anomaly; 39 FIX wave 03:12:28-03:34:39Z | 2026-12-11 | `studies/fix-wave-triage-1210.md:167` + Table B | tool (60d) | E1, E2; round count and resubmit commit |
| 3 | tool, 2026-12-11: HELP-blocked snapshot - 3 blocked (git13/git28/git29) at 04:12:41Z freeze, "none of yours to re-push" | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | tool (60d) | E3; HELP7 membership and freeze |
| 4 | tool, 2026-12-12: git29-wave27 freeze - git29 still among 7 HELP-blocked at 01:27:04Z; seat kept taking other rows | 2026-12-12 | `studies/git29-wave27-landing-1212.md` (F5) | tool (60d) | E4; per-row routing evidence |
| 5 | tool, 2026-12-11: HELP-blocked release path - DECIDED land 00:06:55Z -> LANDED 00:17:08Z, zero seat re-pushes; per-row checklist | 2026-12-11 | `studies/help-blocked-release-1210.md` | tool (60d) | E3/E6 precedent; Finding 3 |
| 6 | tool, 2026-12-11: held-population release classes R1-R5 (18 rows) - kinds 3-5 never release on mirror/FILES alone | 2026-12-11 | `studies/help-hold-release-1210.md:155-163` | tool (60d) | Finding 5 kind tiering |
| 7 | tool, 2026-12-10: HELP escalation threshold - HELP-blocked definition, repair reset, needs_lead at 4 counted asks or 24h human-only, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16-24` | tool (60d) | Question terms; Finding 5/7 |
| 8 | tool, 2026-12-12: coded gate + note kinds + HELP word, read this run | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12` | tool (60d) | Question terms; Finding 3/4 |
| 9 | tool, 2026-12-12: blocked->todo migration - status gauge vs decisive-note gauge | 2026-12-12 | `studies/blocked-to-todo-migration-1210.md:59-73` | tool (60d) | Finding 6 |
| 10 | tool, 2026-12-12: files-section acceptance - seat-prefixed allocation returns seat tokens; plain-path returns the path | 2026-12-12 | `studies/files-section-acceptance-1210.md:110-127` | tool (60d) | Finding 2; E7 |
| 11 | tool, 2026-12-12: live workspace measurement - slug absent before edit; `files_of` prose `['One']` / allocation `['git29']` / plain exact path; clock 2026-12-12 | 2026-12-12 | this worktree, measured this run | tool (60d) | Stand-down check (negative); E7; Scope note |
| 12 | method, 2026-12-04: Alert-Bench - dismiss-or-escalate triage; revision usually overturns a correct decision | 2026-12-04 | arXiv:2612.08243, via `studies/help-expansion-grounds-1210.md:186` | method (2y) | Flip verdict must be a pure function of quoted row state, stable across sweeps |
| 13 | method, 2026-12-07: Beyond Error Detection - escalation value decomposes into Repair minus Damage | 2026-12-07 | arXiv:2612.11599, via `studies/git16-help-escalation-threshold-1210.md:51` | method (2y) | A repeat with no repair is the counted unit |

## Check lines (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-pool-health-blocked-row-triage-1212.md` -> `40` (exit 0; >= 5 required)
- Freshness: `python3 tools/study_freshness_check.py studies/git29-pool-health-blocked-row-triage-1212.md` -> `studies/git29-pool-health-blocked-row-triage-1212.md: dated=27 oldest=2026-12-04 reference=2026-12-12` (exit 0; no STALE line)
- Suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 71.82s` (exit 0)
- Scope: `git status --short` shows this new study file plus the pre-existing `opencode.json` harness edit (excluded from the commit per the Scope note); the committed diff vs main lists only `studies/git29-pool-health-blocked-row-triage-1212.md`.

## READY

READY burst/t_26121210341626cd01 (branch burst/t_26121210341626cd01; this branch changes
only `studies/git29-pool-health-blocked-row-triage-1212.md`; the harness `opencode.json`
edit is restored and never staged. Pushed head sha and CHECK output carried on the row note.)
