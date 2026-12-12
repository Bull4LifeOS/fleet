# Two-row update (fill27): git28 fill12 landed, fill24 still HELP-blocked

Slug: `own-two-row-update-1210` · Seat: git28 · Row: t_261212004534edfc3a

Study date: 2026-12-12.

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Update this seat's two rows from the burst evidence: the
  fill12 row LANDED 2026-12-11T06:25:29Z, the fill24 sibling row is
  HELP-blocked at round 13+ (re-post 2026-12-11T06:27:38Z). Give the
  per-row grounds, correct any conflicting timestamp in the allocation,
  and rank the routing rules. Cite row ids + note timestamps, state
  freeze times, never invent numbers. One new file, no code changed.
- **BEST:** Reuse the settled predecessor and the coded gate instead of
  re-deriving them: `tests/test_two_row_divergence_1210.py` (the git28
  two-row carrier, 2026-12-11) already scored the routing options;
  `superleader/land_gate.py:110-159` decides per row (newest READY +
  SEEN-before + no FIX after + sha prefix); `superleader/ready_note.py`
  parses READY/LANDED/SEEN/FIX only, so HELP is prose.
  `tests/test_fill12_burst_19s_1210.py` (2026-12-11) pins the earlier
  05:43:45Z-05:44:04Z burst to other seats. Research only the update:
  what changed since the 06:31:01Z freeze, and which burst each
  timestamp belongs to.
- **DATA:** Measured 2026-12-12T00:55:44Z in this worktree at HEAD
  `bdd9f42`: `studies/own-two-row-update-1210.md` absent (no stand-down;
  `studies/` holds 122 files, none with this slug); `tools/` holds only
  `study_freshness_check.py`, so `tools/test_study_door.py` does not
  exist in this clone and this embedded note is the door substitute.
  Live git facts (2026-12-12): commit `b35bbebbffb4` at
  2026-12-11T01:15:07-05:00 (= 06:15:07Z) names row
  `t_261211043043a4234b` and seat git28 [fill12]. Grep 2026-12-12 for
  `11:12:28` and for `git28` beside `05:44:04` in `studies/ tests/`:
  no hits. Intervals below were recomputed 2026-12-12 and are labelled
  derived.
- **PLAN:** This file only: timestamp correction first, evidence table
  (row ids + timestamps + source kind, freeze times stated), >=5 dated
  sources, ranked routing rules with the winner first, honest limits,
  and the Check section. No code, no other file.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-two-row-update-1210.md`
  returns >=5; evidence table carries row ids + timestamps with freeze
  times; >=5 dated in-threshold sources; ranked recipe, first = do
  first; freshness exit 0; full suite green; committed diff is this
  file only (the pre-existing harness `opencode.json` edit is excluded,
  never staged).

```
FILES: studies/own-two-row-update-1210.md (new)
```

## Question

On 2026-12-11 this seat's fill12 row landed at 06:25:29Z and its fill24
sibling was re-posted HELP-blocked at round 13 at 06:27:38Z. The
fill27 allocation (2026-12-12) re-asks the pair as an update and adds a
parenthetical - "(11:44 wave? actually 05:44:04Z reader)" - beside the
fill12 landing. Which instant is this seat's, what is still true about
each row at the 2026-12-12 read, and what routing follows per row?

Answer in one sentence: **git28 fill12 landed 2026-12-11T06:25:29Z (in
the 06:25:10Z-06:25:35Z burst; commit `b35bbeb` in-tree), 05:44:04Z is
git27's earlier-burst landing and must not be assigned to this seat,
and fill24 remains HELP r13+ with no release event in this clone - so
the pair is routed per row (classify fill24 by its own notes first),
never by transferring fill12's verdict.**

## Timestamp correction (read before the tables)

- **06:25:29Z is git28 fill12.** Brief-supplied LANDED instant,
  corroborated in-tree by commit `b35bbebbffb4` (06:15:07Z, row
  `t_261211043043a4234b`, seat git28) and by four carriers
  (`tests/test_two_row_divergence_1210.py:240`,
  `tests/test_first_of_burst_profile_1210.py:216`,
  `tests/test_landed_plus_blocked_seat_1210.py:115`,
  `tests/test_last_of_burst_blocked_sibling_1210.py:265`, all
  2026-12-11, each labelling the instant brief-supplied).
  Commit-to-LANDED = 622 s (derived, 2026-12-12).
- **05:44:04Z is git27 fill12, not git28.** In-tree it is E7, last of
  the 05:43:45Z-05:44:04Z burst (`tests/test_fill12_burst_19s_1210.py:125`,
  2026-12-11: git24 05:43:45Z, git47 05:43:51Z, git25 05:44:00Z, git27
  05:44:04Z). Assigning it to git28 would move this seat 2485 s earlier
  (derived, 2026-12-12) and into the wrong cohort.
- **`11:12:28Z` and `11:44 wave` are unattested in this clone.**
  Grep 2026-12-12 over `studies/ tests/ superleader/ burst/`: no hits.
  They appear only in allocation text of sibling fill27 rows and are
  not used as evidence here.

## Evidence boundary (freeze times)

- **Brief-supplied (labelled wherever used):** every 2026-12-11 burst
  instant (06:25:10Z-06:25:35Z window; this seat LANDED 06:25:29Z;
  fill24 HELP r13 06:27:38Z; Fill47 freeze 06:31:01Z census
  39 landed / 0 READY / 0 FIX / 8 HELP-blocked) and the fill27
  statement (2026-12-12) that the 8 HELP-blocked rows are held as
  evidence only. Hub board notes are not stored in this clone.
- **In-tree, measured 2026-12-12:** git commits `b35bbeb`, `576d6db`,
  `83e1856`, `f47f84c`, `a620056` (subjects + author times read live);
  `superleader/land_gate.py:110-159`; `superleader/ready_note.py`
  note kinds; the carriers cited below (read 2026-12-11/2026-12-12).
- **Freeze times for this update:** earlier blocked freeze
  2026-12-11T04:12:41Z; burst window 2026-12-11T06:25:10Z-06:25:35Z;
  checker freeze 2026-12-11T06:31:01Z; fill27 cycle113 brief
  2026-12-12; this study's live reads 2026-12-12T00:55:44Z at HEAD
  `bdd9f42`. Derived: fill24 blocked at 04:12:41Z through its r13
  re-post at 06:27:38Z spans 8097 s (2026-12-11, computed 2026-12-12).

## Evidence table

| # | Row / artifact | At-time (UTC, 2026-12-11 unless stated) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 fill12, row `t_261211043043a4234b` (landed row) | filed 04:30:43Z (row-id derived); commit 06:15:07Z; LANDED 06:25:29Z | LANDED 4th in the 5-in-25 s burst (06:25:10Z-06:25:35Z, 25 s derived); commit `b35bbebbffb4` subject "...burst census ON instrument trust [fill12] (burst agent git28...)" read live 2026-12-12; commit-to-LANDED 622 s (derived) | LANDED instant brief-supplied; commit in-tree |
| E2 | git28 fill24 (blocked sibling; row id not in tree) | HELP r13 re-post 06:27:38Z | Newest decisive note quoted in evidence is HELP round 13, 129 s after E1 landed (derived); no landable READY quoted, and no HELP ground text stored in this clone to quote | Brief-supplied; absence grep 2026-12-12 |
| E3 | git28 fill24 at earlier freeze (same row, earlier read) | freeze 04:12:41Z | One of x3 blocked HELP rows (git13/git28/git29) while 12 rows landed 04:10:58Z-04:12:45Z (107 s derived); blocked span to E2 = 8097 s (derived) | Carrier `tests/test_help_blocked_release_1210.py:133-135`, 2026-12-11 |
| E4 | git13 control pair | LANDED 06:25:23Z; HELP r13 06:26:49Z | Same divergence shape: landed row, HELP re-post 86 s later (derived); commit `576d6db` 06:14:37Z in-tree, read 2026-12-12 | Brief-supplied; commit in-tree |
| E5 | git41 control pair | LANDED 06:25:35Z; HELP r12 06:27:58Z | Same shape a third time: HELP re-post 143 s after landing (derived); commit `f47f84c` 06:15:32Z in-tree | Brief-supplied; commit in-tree |
| E6 | git10 / git39 burst siblings (no blocked sibling in evidence) | LANDED 06:25:10Z / 06:25:19Z | git10 evid `a62005674f6b`, SEEN 227 s; git39 evid `83e1856f4a2b`, READY 05:45:17Z -> LANDED = 2402 s (derived); commits `a620056` 06:13:15Z, `83e1856` 06:14:12Z read live 2026-12-12 | Brief-supplied; commits in-tree |
| E7 | git4 same-wave contrast | READY 05:47:15Z -> HELP 06:25:39Z | READY aged 2304 s (derived) flipped to HELP on tests-red ground, 4 s after the burst window closed (derived) - near-equal READY age to E6's git39, opposite outcome | Brief-supplied |
| E8 | Census at freeze | 06:31:01Z | 39 landed / 0 READY / 0 FIX / 8 HELP-blocked (39+0+0+8=47, recomputed 2026-12-12); this pair is 1 of the 39 and 1 of the 8 - blocked does not count as OPEN | Brief-supplied census; arithmetic derived |
| E9 | Earlier burst guard (not this seat) | 05:43:45Z-05:44:04Z | git24 `e1e5f9d13a83` 05:43:45Z, git47 `c8b35c336a02` 05:43:51Z, git25 05:44:00Z, git27 05:44:04Z - the allocation parenthetical's instant belongs here, to git27 | Carrier `tests/test_fill12_burst_19s_1210.py:119-125`, 2026-12-11 |
| E10 | Coded gate, this checkout | read 2026-12-12, HEAD `bdd9f42` | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + SEEN-before + no FIX after + sha prefix = land; HELP/DECIDED not consulted. Parsed kinds READY/LANDED/SEEN/FIX only (`superleader/ready_note.py`, `_kind_of`) | In-tree |
| E11 | 00:17 release precedent | 2026-12-10T23:56:10Z -> 2026-12-11T00:17:08Z | git36 path: HELP -> DECIDED land 00:06:55Z (10m45s) -> LANDED (10m13s later), zero seat re-pushes; 11 of 14 lands in 00:17:08Z-00:17:56Z were HELP-decisive | Landed study `studies/help-release-outcomes-1210.md:22-33`, 2026-12-11 |

## Findings

1. **Update delta since the predecessor: state, not mechanism.**
   The 2026-12-11 carrier study (`tests/test_two_row_divergence_1210.py`)
   settled the mechanism from the 06:31:01Z freeze. The fill27 brief
   (2026-12-12) still lists this seat's fill24 as HELP r13+ held among
   the 8 blocked, and this clone holds no fill24 release event (no
   DECIDED, no new READY, no `brief_rel` change) between 2026-12-11
   and the 2026-12-12T00:55:44Z read. That is an absence in the clone,
   labelled as such - hub notes could carry an event this tree cannot
   see, so rule 1 below starts by reading the row.
2. **Per-row grounds, stated plainly.** fill12 ground: a
   gate-satisfying sequence ending in the brief-quoted LANDED note,
   with its own commit `b35bbeb` at 06:15:07Z - row-local evidence.
   fill24 ground: HELP r13 prose at 06:27:38Z with no ground text in
   tree and no landable READY quoted; its gate class (no-READY vs
   FIX-after-READY) is therefore undecided here and must not be
   guessed. Neither row's evidence transfers to the other (E10).
3. **The divergence is structural, repeated three times in one burst.**
   git28 +129 s, git13 +86 s, git41 +143 s (all derived, E1/E2/E4/E5):
   every landable row drained in the 25 s window, then HELP re-posts
   landed on the rows that were never landable in that pass. Two
   earlier freezes (04:12:41Z, E3; 06:31:01Z, E8) show fill24's state
   unchanged while its sibling changed - release depends on an event
   on fill24's own row.
4. **Timestamp hygiene is load-bearing for cohort math.** The
   allocation parenthetical merges two bursts: 05:43:45Z-05:44:04Z
   (E9, git27 tail) and 06:25:10Z-06:25:35Z (E1/E4/E5/E6). Using
   05:44:04Z for git28 shifts this seat 2485 s (derived) and corrupts
   both cohorts' completion counts. Any fill12/fill24 tally must key
   on the commit-verified seat instant (E1), not the parenthetical.
5. **READY age does not decide; the ground does.** git39's READY aged
   2402 s and landed (E6); git4's READY aged 2304 s and flipped to
   HELP on tests-red ground (E7). Age-based seat rules misroute both;
   the tests-red signal table (`studies/tests-red-triage-1210.md`,
   read 2026-12-12) exists to classify the second shape per row.
6. **Blocked is not OPEN, and this row is the refill proof.** At the
   06:31:01Z freeze the seat held 1 landed + 1 blocked (E8), zero
   OPEN; the seat nevertheless took this fill27 row
   (`t_261212004534edfc3a`, 2026-12-12) while fill24 stays held.
   Counting E2 as an open goal would double-park the seat.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's fill27 brief (cycle113) - git28 fill12 LANDED 06:25:29Z, fill24 HELP r13+ blocked, 8 HELP held | 2026-12-12 | brief for row `t_261212004534edfc3a` | Tool, within 60d |
| 2 | tool: predecessor two-row carrier - fill12 LANDED 06:25:29Z vs fill24 HELP r13 06:27:38Z, scored routing options | 2026-12-11 | `tests/test_two_row_divergence_1210.py:61,236-248,329-355` | Tool, within 60d |
| 3 | tool: land gate decide - newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-11 | `superleader/land_gate.py:110-159` (read 2026-12-12) | Tool, within 60d |
| 4 | tool: parsed note kinds READY/LANDED/SEEN/FIX only; HELP is prose | 2026-12-11 | `superleader/ready_note.py` (`_kind_of`, read 2026-12-12) | Tool, within 60d |
| 5 | tool: git28 fill24 blocked x3 at 04:12:41Z freeze while 12 landed 04:10:58Z-04:12:45Z | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 6 | tool: 06:25 burst commit table - `b35bbeb` 06:15:07Z row `t_261211043043a4234b` | 2026-12-11 | `tests/test_first_of_burst_profile_1210.py:213-217`; commits re-read live 2026-12-12 | Tool, within 60d |
| 7 | tool: earlier 19 s burst guard - git27 05:44:04Z last, not git28 | 2026-12-11 | `tests/test_fill12_burst_19s_1210.py:119-125` | Tool, within 60d |
| 8 | method: 00:17 wave - HELP-decisive rows released by DECIDED then re-pass, zero re-pushes | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33,55-60` | Method, within 2y |
| 9 | method: tests-red note triage - classify content/runner/stale-base from the note plus one probe | 2026-12-11 | `studies/tests-red-triage-1210.md` signal table S1-S6 | Method, within 2y |

In-threshold dated sources: 9 (rows 1-9), all dated 2026-12-11 or
2026-12-12. Row 1 is brief-supplied hub evidence, labelled wherever
used; rows 2-9 are in-tree and were read 2026-12-11/2026-12-12.

## Ranked routing rules (update; criteria inherited, stated)

Criteria (reused from the 2026-12-11 predecessor, judgement 1-5):
gate-correct 0.30, per-row evidence 0.25, matches precedents 0.20,
low risk 0.15, speed 0.10. Scores unchanged from the predecessor
because the row state is unchanged (Finding 1); only the timestamps
were re-verified 2026-12-12.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (fill12 landed => push/release fill24 the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. DECIDED-land the HELP row immediately, sight unseen | 2 | 3 | 3 | 1 | 4 | 2.50 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read git28 fill24's own
newest notes and classify it by `superleader/land_gate.py:110-159`
(no READY / landable READY / FIX-after-READY / sha mismatch) before
any mechanism is chosen for it.** Then, in order: (2) route by class -
mirror path if pre-READY, DECIDED + lander re-pass if a landable READY
stands (the E11 path), fresh READY answering the FIX if FIX stands
after READY; (3) refill the seat in parallel - blocked never counts
as OPEN (E8, Finding 6); (4) key every cohort tally on the
commit-verified instant per seat (E1 vs E9), never on allocation
parentheticals. B transfers a verdict the gate forbids transferring;
C writes a DECIDED the gate may have nothing to land; D adds no gate
evidence (same-sha re-push changes neither SEEN-before nor FIX-after).

### Falsifiable prediction

For the next release of git28 fill24 after 2026-12-12, record: HELP
round + ground quote, gate class, any DECIDED/repair timestamp,
last-push timestamp, release timestamp. Option A predicts a row-local
event (DECIDED on a landable READY, a new READY answering a FIX, or a
`brief_rel` change) strictly before release, with no landable evidence
inherited from fill12's 06:25:29Z landing. A release with none of
those events, or a seat refill delayed until fill24 releases, refutes A.

## Limits

- All burst instants (2026-12-11T06:25:10Z-06:25:35Z, freeze
  2026-12-11T06:31:01Z) are brief-supplied; hub notes are not in this
  clone. If they were wrong, the derived intervals (129 s, 622 s,
  2485 s, 8097 s) shift, but the per-row gate mechanism (E10) and the
  routing order do not.
- The fill24 HELP ground text and row id are absent from this clone
  (2026-12-12 grep); gate class for E2 is left to rule 1, not guessed.
- `11:12:28Z` / `11:44 wave` appear only in allocation text and had
  zero in-tree hits on 2026-12-12; they are unused above.
- Delivery risk, recorded honestly: this brief's FILES section is
  prose with seat-prefixed allocation bullets - the exact shape that
  drew lander FILES FIXes on predecessor study rows in 2026-12-11
  (`tests/test_two_row_divergence_1210.py:30-40`). If the lander
  applies that parse literally, the remedy is the landed READY-PATCH
  carrier form, not a second file from this row (CHANGE ONLY).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-two-row-update-1210.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/own-two-row-update-1210.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff vs `bdd9f42` lists only
  `studies/own-two-row-update-1210.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_261212004534edfc3a)

READY burst/t_261212004534edfc3a - `studies/own-two-row-update-1210.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
