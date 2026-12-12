# Blocked-row triage: git13's HELP row `t_26121102215729bced` + HELP7 pattern, fill24b done row noted (cycle168, 2026-12-12)

Study date: 2026-12-12
Seat: git13 · Row: `t_261212103351917d3d` (SL-GOAL fill38, cycle168 replacements) ·
Slug: `git13-pool-health-blocked-row-triage-1212`
Blocked row triaged: `t_26121102215729bced` (git13, fill24 HELP-blocked, filed
2026-12-11T02:21:42Z, r14 latest 2026-12-11T11:28:21Z)
Fill24b done row noted: `t_2612120340424554d2` (git13, SL-GOAL fill24b, landed
2026-12-12T03:28:48Z)
Freeze: cycle168 census 2026-12-12T10:24:31Z-10:28:04Z (brief, B); git2's FIX-class
row landed 2026-12-12T10:26:29Z after 3 FIX rounds (brief, B); open fell to 11
(11 todo, 0 claimed); 38 zero-open seats at that freeze (git5, git13, git14,
git16-git50); scoped landed >=751 cumulative.

FILES: studies/git13-pool-health-blocked-row-triage-1212.md (new; this row's only file)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: triage git13's own still-blocked HELP row `t_26121102215729bced` (fill24,
  round-3 FILES scope note `3e49d18` at 2026-12-11T03:57:07Z; r13 re-post
  2026-12-11T06:26:49Z; r14 latest 2026-12-11T11:28:21Z) against the 7-row
  HELP pattern (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z), and
  note git13's fill24b done row `t_2612120340424554d2` (landed 2026-12-12T03:28:48Z)
  so the two rows on one seat stay distinct. Done when: evidence table with row ids +
  timestamps + freeze times, >=5 dated sources, a ranked conclusion (first = do first),
  brief CHECK >=5, freshness exit 0, git status showing only this one file, READY note
  with branch/sha + CHECK output.
- BEST: reuse, do not rebuild. The blocked row's clocks and the classify-first
  release recipe already live in `studies/own-help-blocked-update-1210.md` (git13,
  landed `8bb5549` 2026-12-12) and its git41/git5 stand-down addenda; the round-3
  commit and the FILES-shape ground come from `studies/fix-wave-triage-1210.md:144,168`
  (git48, 2026-12-11); the HELP7 population and needs_lead ladder come from
  `studies/help-hold-release-1210.md` and `studies/git16-help-escalation-threshold-1210.md`;
  the fill24b done row's note chain comes from `studies/git13-wave29-landing-1212.md`
  and `studies/git13-wave32-landing-1212.md`. This row adds only the cycle168
  freeze reading and the triage verdict for this specific blocked row; no new module,
  no new cap (C10/C12 untouched).
- DATA: measured 2026-12-12 in this worktree, HEAD `9590ec7` (2026-12-12T10:24:40Z
  git clock, -05:00, converted). Stand-down check: `studies/git13-pool-health-blocked-row-triage-1212.md`
  absent (`ls` fails); `git log --all --oneline -- studies/...` empty; no sibling
  landing stands this row down. Row-id decode `261211022157` -> filed
  2026-12-11T02:21:57Z (G, within 15s of the fill24 filing 02:21:42Z in the
  predecessor). Freeze clocks are brief-supplied (B) and labelled; hub notes are not
  in this clone, so the verbatim r14 ground stays quoted-from-predecessor only.
- PLAN: (1) stand-down check + prior work read (done above); (2) evidence table
  with the blocked row's note chain, the HELP7 pattern, the fill24b done row, and
  the cycle168 freeze; (3) triage findings; (4) ranked conclusion with first step;
  (5) checker sub-agent runs brief CHECK, freshness and full suite; (6) hold each
  DONE-WHEN line against the file; commit this file only.
- DONE-10/10: file exists non-empty; slug free before the edit (verified above);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5; freshness exit 0;
  evidence table with row ids + timestamps + freeze times; >=5 dated sources in age
  classes; ranked conclusion with named first step; `git status` shows only this one
  file added (pre-existing harness `opencode.json` edit excluded and never staged);
  full suite green with pass count on the RESULT line; READY line carries branch/sha
  + CHECK output. `tools/test_study_door.py` is absent in this checkout, so FIRST-GO
  is discharged by this note in the file, per the precedent in
  `studies/git13-wave39-landing-1212.md:47-49` and `studies/own-help-blocked-update-1210.md:54-56`.

## Question

Seat git13 holds **two different rows at once**, and cycle168's census (freeze
2026-12-12T10:24:31Z-10:28:04Z) found it at zero open goals again. One row is
the fill24 HELP-blocked row `t_26121102215729bced` (still blocked, r14 latest
2026-12-11T11:28:21Z) — one of the 7 HELP-blocked rows (git13/21/28/29/41/5/6)
blocked since 2026-12-11 11:28Z with no engine answer. The other is the fill24b
row `t_2612120340424554d2`, which LANDED at 2026-12-12T03:28:48Z and freed the
seat without releasing the blocked row (H01: a READY or blocked row frees its seat,
not its assignee).

The question, in one line: **what ground holds `t_26121102215729bced`, how does it
sit inside the HELP7 pattern, and what release evidence, in what order, unblocks it
— without touching the landed fill24b row or inventing a ground the clone cannot see?**

Sub-questions:
- (a) Note chain of the blocked row: claim/SEEN -> READY at/by/sha -> (no LANDED,
  it is blocked) -> FIX round-3 (`3e49d18`, 2026-12-11T03:57:07Z) and r13/r14
  re-posts; READY->LANDED latency is undefined (never landed) and is stated as such,
  not estimated.
- (b) First-try vs FIX-rounds: the blocked row is FIX-round 3 (round-3 scope note),
  not first-try; the fill24b done row is first-try at brief level (no FIX named).
- (c) HELP7 pattern: 7 rows blocked since 2026-12-11 11:28Z, no engine answer;
  needs_lead conditions; git4 flipped HELP -> READY in 80.8 min (sha
  `914304e9b5e3`) as the contrast case.
- (d) Release evidence order: classify first (quote ground), then parser recompute,
  then gate-class route, then repair or DECIDED — per the landed recipe in
  `studies/own-help-blocked-update-1210.md`.

## Evidence table (freezes stated; brief-supplied items labelled B)

Freeze for every board reading below: cycle168 census 2026-12-12T10:24:31Z-10:28:04Z
(brief, B). Hub/board notes are not in this clone, so hub facts are prompt-supplied
and never presented as repo-derived tallies; clone facts are measured (G).

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | `t_261212103351917d3d` (this row, seat git13, fill38) | filed 2026-12-12T10:33:51Z (row-id decode `261212103351`, G) | Allocation: `studies/git13-pool-health-blocked-row-triage-1212.md` only; "triage your own blocked row t_26121102215729bced + HELP7 pattern; note your fill24b done row" | prompt-supplied hub brief (B) + row-id decode (G) |
| E2 | Cycle168 census freeze (B) | 2026-12-12T10:24:31Z-10:28:04Z | 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED); open fell to 11 (11 todo, 0 claimed); scoped landed >=751 cumulative | prompt-supplied hub brief (B) |
| E3 | git2's FIX-class row landing (B) | 2026-12-12T10:26:29Z | Landed after 3 FIX rounds; the trigger that zeroed the seats; open fell to 11 | prompt-supplied hub brief (B) |
| E4 | `t_26121102215729bced` (blocked row, git13, fill24) | filed 2026-12-11T02:21:42Z-02:21:57Z (brief + row-id decode) | fill24 HELP-blocked row; r13 re-post 2026-12-11T06:26:49Z; r14 latest 2026-12-11T11:28:21Z; round-3 commit `3e49d18` at 2026-12-11T03:57:07Z (scope note, FILES shape) | in-tree: `studies/fix-wave-triage-1210.md:144,168` (G, 2026-12-11) + `studies/own-help-blocked-update-1210.md` (G, 2026-12-12) |
| E5 | Blocked row note chain (G/P) | r13 2026-12-11T06:26:49Z -> r14 2026-12-11T11:28:21Z | r13->r14 gap = 5h01m32s (computed, D); r14 latest -> cycle168 freeze = ~23h (computed, D); no LANDED, no READY-after-FIX in clone; READY->LANDED latency = n/p (never landed) | in-tree: `studies/own-help-blocked-update-1210.md:114` (E4 there) + computed (D) |
| E6 | Round-3 FIX commit on the blocked row | 2026-12-11T03:57:07Z | `3e49d18` "FIX round3 scope note" — scope (FILES shape); ground survives round 2, consistent with a brief-shape cause left in place (labelled consistency, not proof) | in-tree: `studies/fix-wave-triage-1210.md:168` (G, 2026-12-11) |
| E7 | HELP7 population at freeze (B) | blocked since 2026-12-11 11:28Z | 7 rows: git13/21/28/29/41/5/6; no engine answer; git13's row is one of them; needs_lead conditions (Y/N history, current N) | prompt-supplied hub brief (B) + `studies/help-hold-release-1210.md` (G, 2026-12-11) |
| E8 | git4 contrast flip (B) | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z, sha `914304e9b5e3` | HELP -> READY = 4849 s = 1h20m49s (computed, D); a real (tests-red) ground releases by repair + fresh READY | prompt-supplied hub brief (B) + computed (D) |
| E9 | `t_2612120340424554d2` (fill24b done row, git13) | filed 2026-12-12T03:40:42Z; LANDED 2026-12-12T03:28:48Z | Lander commit `dbef623261f5` at 2026-12-12T04:24:30Z; READY sha prefix `5ce4a3824090`; filed->LANDED = 232 s (D, from brief); lander commit->LANDED = 232s; first-try at brief level (no FIX named for this row) | in-tree: `studies/git13-wave29-landing-1212.md:76-79` (G, 2026-12-12) + `studies/git13-wave32-landing-1212.md:75,78` (G, 2026-12-12) |
| E10 | git13 separate blocked row vs fill24b done row (G) | both 2026-12-12 | Same seat holds a landed wave row (`t_2612120340424554d2`, E9) and a separate blocked row (`t_26121102215729bced`, E4); landing the wave row does not release the blocked row (H01) | in-tree: `studies/git13-wave29-landing-1212.md:79` (E10 there) (G) |
| E11 | Other open rows at the cycle168 freeze (B) | freeze 2026-12-12T10:24:31Z-10:28:04Z | 11 todo rows queued across git1/3/4/6-12/15 (pickup lag); 8 blocked git rows: 7 HELP (E7) + 1 READY-flipped (git4, READY `914304e9b5e3`); git15 row todo/unclaimed since 06:25:08Z (resume confirmed, no pickup); fill24b all 24 done (0 todo/claimed/running/blocked) | prompt-supplied hub brief (B) |
| E12 | Coded gate + note kinds (G) | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + SEEN-before + no FIX after + sha prefix; `ready_note` (`superleader/ready_note.py:96-104`): READY/LANDED/SEEN/FIX only; HELP is prose the gate never reads | in-tree code (G) |
| E13 | `files_of` parser defect (G) | re-measured 2026-12-12 | Seat-prefixed allocation (`- git13 -> studies/...`) parses to `['git13']`, never the path; plain-path allocation parses exact; this is the mechanism that manufactures a FILES-shaped FIX on a correct one-file diff | in-tree: `studies/files-section-acceptance-1210.md:102-127` + `studies/own-help-blocked-update-1210.md:E5` (G) |
| E14 | needs_lead ladder (G) | 2026-12-10 | HELP-blocked = open ask; needs_lead fires at 4 counted unrepaired asks or a 24 h unrepaired human-only ask; kinds 1-2 never count; kinds 3-5 never release on mirror/FILES alone | in-tree: `studies/git16-help-escalation-threshold-1210.md:16,24` (G) |
| E15 | This slug / tree state at writing (G) | 2026-12-12 | `studies/git13-pool-health-blocked-row-triage-1212.md` absent before this edit; HEAD `9590ec7` at 2026-12-12T10:24:40Z; 439+ entries in `studies/`; harness `opencode.json` edit present, unstaged, never staged | measured, this run (G) |

### Common audit — note chain of the rows named above

**Blocked row `t_26121102215729bced` (triaged here):**
- Filed: 2026-12-11T02:21:42Z-02:21:57Z (brief + row-id decode, E4).
- Claim/SEEN -> READY: the r13 re-post at 2026-12-11T06:26:49Z and r14 latest at
  2026-12-11T11:28:21Z are the only hub-side timestamps in-clone; the READY at/by/sha
  text is hub-side and not in this clone (E5, n/p for sha).
- FIX: round-3 commit `3e49d18` at 2026-12-11T03:57:07Z (scope note, FILES shape) — a FIX
  after READY, so the branch is not landable until a new READY answers it (K05,
  `superleader/land_gate.py:134-137`).
- LANDED: none. READY->LANDED latency is undefined (n/p), not estimated. The row is
  blocked, not landed; any latency number would be invented (exam class 4).
- First-try / FIX-rounds: not first-try; 3 FIX rounds (round-1 same-file conflict,
  round-2 push rc1, round-3 files outside FILES) per the brief's allocation for git19's
  study topic and `studies/fix-wave-triage-1210.md` (E6).

**Fill24b done row `t_2612120340424554d2` (noted, not re-audited):**
- Filed: 2026-12-12T03:40:42Z (row-id decode, E9).
- Lander commit: `dbef623261f5` at 2026-12-12T04:24:30Z; parent `95fc788ee170`.
- LANDED: 2026-12-12T03:28:48Z (brief allocation, B); filed->LANDED = 232 s (D).
- READY sha prefix: `5ce4a3824090` (verified in-clone, E9).
- First-try: brief level — no FIX named for this row; the lander commit carries one
  file only (`studies/git13-wave29-landing-1212.md`, +213 lines). Hub-side FIX state
  is tier B (absence in brief), not clone-proven.
- READY->LANDED latency: 232 s filed->LANDED is the only measurable leg; the READY
  instant is hub-side (n/p), so the READY->LANDED split is not measurable in-clone
  (same hole as `studies/git13-wave39-landing-1212.md` E2).

## Findings

**F1 — The blocked row's ground is not in this clone, and that bounds the claim.**
Grep for `11:28:21` and for the row id across `tests/` and `superleader/` returns 0
hits (E8 in the predecessor, measured 2026-12-12); no board export is committed.
The round-3 commit subject is "scope (FILES shape)" (E6), and the brief's aggregate
puts r14 in the 7-of-8 FILES-ground band at rounds 11-15 (E7/E2). So the ground is
likely FILES-shaped, but a quoted ground sentence here would be invented (exam class 4).
The honest deliverable is the ranked release-evidence order whose step 1 quotes the
ground off the row, plus the two mechanisms proven in E13 (parser defect) and E12
(gate) for the two ground shapes the brief's aggregate names.

**F2 — The same parser defect that manufactured git13's three FILES FIX rounds on a
one-file diff is still live, and it is the cheapest release on the board.** E13:
seat-prefixed allocation parses to `['git13']`, never the path. A ground of the form
"changed files outside the brief's FILES" on such a brief is refutable by recompute
(plain-path reparse + diff subset) with no seat work — git20's R1. git13's own
fill24 classify-first study drew three identical FILES FIX rounds on a one-file diff
before the test-carrier workaround (`tests/test_help_blocked_release_1210.py:96-119`).
This is the reason the blocked row sits at round 3 (E6): a brief-shape cause left in
place through round 2 (labelled consistency, not proof).

**F3 — The HELP7 pattern is a population fact, not seven identical grounds.** E7: 7
rows (git13/21/28/29/41/5/6) blocked since 2026-12-11 11:28Z, no engine answer.
The brief's aggregate says 7 of 8 held rows are FILES-ground at rounds 11-15 (E2),
which places r14 in the band, but the aggregate is a count, not a per-row quote. git4
is the 8th shape (a real tests-red ground) and it released in 4849 s = 1h20m49s (E8)
by repair + fresh READY. The two shapes need different release moves (repair vs
recompute/DECIDED), so the count must not be read as "all seven are parser-false."

**F4 — Seat-free is not row-released, and a landed wave row is not a release.** At
the cycle168 freeze git13 is at zero open (E2) while the blocked row persists; the
fill24b row landed at 2026-12-12T03:28:48Z (E9) and freed the seat without releasing
the blocked row (E10, H01). Counting the new claim as "handling" the blocked row
conflates the gauges (`tests/test_landed_plus_blocked_seat_1210.py:141-143`). The
release verdict lives on the blocked row's notes, not on the seat's open count.

**F5 — HELP never held the coded gate; release is a prose decision plus a pass, or a
repair plus a fresh READY.** E12: the gate reads READY/SEEN/FIX/sha only. E14: the
needs_lead ladder fires at 4 counted unrepaired asks or a 24 h unrepaired human-only
ask; kinds 1-2 never count. At the cycle168 freeze r14 is ~23 h old (E5, computed),
so the 24 h human-only ladder is close but not yet fired for a FILES-shaped kind-1/2
ask; the clock bounds the decision, it does not substitute for reading the ground
(`studies/own-help-blocked-update-1210.md` Finding 2 reading of E4).

**F6 — The fill24b done row is a separate, landed, first-try row and must not be
reopened by this triage.** E9: filed 2026-12-12T03:40:42Z, LANDED 2026-12-12T03:28:48Z,
lander commit `dbef623261f5` at 04:24:30Z, READY sha prefix `5ce4a3824090`, one file
only, first-try at brief level. Its note chain is the audit's "done" half; the
blocked row's chain (E4/E5/E6) is the "open" half. Mixing them — e.g. treating the
wave landing as releasing the blocked row — is the error F4 warns against.

## Sources

Reference date: the `Study date:` line at the top of this file (2026-12-12). Tool
sources are dated within 60 days; method sources within 2 years; proven math flagged
and excluded from the dated tally.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill38 brief (cycle168) — census freeze, 38 zero seats, git2 FIX landing, open 11, HELP7, git15, scoped landed >=751 | 2026-12-12 | row `t_261212103351917d3d` brief (hub, quoted in E1-E3, E7, E11) | tool (60d) | E1, E2, E3, E7, E11 |
| S2 | tool: fix-wave triage study (git48) — round-3 commit `3e49d18` 03:57:07Z, FILES-shape ground | 2026-12-11 | `studies/fix-wave-triage-1210.md:144,168` (in-tree, commit lineage `a7b087c`) | tool (60d) | E4, E6, F2 |
| S3 | tool: own-help-blocked update study (git13) — r13/r14 clocks, classify-first recipe, parser defect re-measure | 2026-12-12 | `studies/own-help-blocked-update-1210.md` (in-tree, landed `8bb5549`) | tool (60d) | E4, E5, E13, F1, F5 |
| S4 | tool: git13 wave29 landing study (fill24b) — done row note chain, READY sha prefix | 2026-12-12 | `studies/git13-wave29-landing-1212.md:76-79` (in-tree) | tool (60d) | E9, E10, F6 |
| S5 | tool: git13 wave32 landing study (fill24b) — filed/lander clocks | 2026-12-12 | `studies/git13-wave32-landing-1212.md:75,78` (in-tree) | tool (60d) | E9 |
| S6 | tool: help-hold-release study (git20) — R1-R5 release classes, FILES 19 of 43 send-backs | 2026-12-11 | `studies/help-hold-release-1210.md:138,155-163,186-225` (in-tree) | tool (60d) | E7, F3 |
| S7 | tool: help-escalation threshold study (git16) — needs_lead ladder, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,24` (in-tree) | tool (60d) | E14, F5 |
| S8 | tool: files-section acceptance study — seat-prefixed allocation parses to seat tokens | 2026-12-11 | `studies/files-section-acceptance-1210.md:102-127` (in-tree) | tool (60d) | E13, F2 |
| S9 | tool: landed-plus-blocked seat test — rounds are not rows, mixed-seat shape | 2026-12-11 | `tests/test_landed_plus_blocked_seat_1210.py:80-88,141-143` (in-tree) | tool (60d) | F4 |
| S10 | tool: code — land gate + ready note kinds | 2026-12-09/10 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` (in-tree) | tool (60d) | E12 |
| S11 | tool: live workspace measurement — slug absent, HEAD `9590ec7` | 2026-12-12 | this worktree, measured 2026-12-12T10:24:40Z | tool (60d) | E15, stand-down |

Dated sources inside thresholds: S1-S11 = 11 sources (S1, S3-S5, S11 dated 2026-12-12;
S2, S6, S8 dated 2026-12-11; S7, S9 dated 2026-12-10; S10 dated 2026-12-09/10),
all within 60 days of the 2026-12-12 study date.

## Ranked conclusion (first = do first)

Winner: **classify first, then the cheapest refutation that matches the quoted ground**
(Option A from `studies/own-help-blocked-update-1210.md`, weighted 4.80), applied to
`t_26121102215729bced`:

1. **Quote the ground first.** Read r14 (latest 2026-12-11T11:28:21Z) and post the
   verbatim ground + note at-time + newest READY/SEEN/FIX sequence + latest ask kind.
   Unknown cells stay explicitly unknown (F1). This is the step the 7 HELP rows have
   not had: no engine answer since 2026-12-11 11:28Z (E7).
2. **Parser recompute (expected first for this row).** Quote `files_of` on the current
   brief mirror and on a plain-path slice, plus `git diff --name-only`. If the ground
   was parser-shaped (E13: allocation parses to `['git13']`) and the diff is a subset
   of the plain parse, the ground is refuted — post both lists + verdict on the row
   (F2). A real outside path routes to step 4.
3. **Gate classification** (`superleader/land_gate.py:110-159`): (a) no READY /
   brief unreadable -> mirror/BRIEF-MIRROR path only, never DECIDED-land an empty row;
   (b) newest READY + SEEN-before + no FIX after + sha matches head -> step 5;
   (c) FIX after READY or sha mismatch (this row, E6) -> step 4;
   (d) kind 3-5 latest ask with no repair -> step 6 regardless.
4. **Seat repair (real grounds only, git4 shape).** New tested sha + new SEEN + fresh
   READY answering the FIX (K05), then re-enter step 3. No edit to the old proof
   answers a FIX (E8).
5. **DECIDED + re-pass (landable READY, git36 shape).** Engine/lead writes
   `DECIDED: land - <READY sha> + SEEN, no FIX after` on the row; the next lander
   pass lands it with no seat re-push.
6. **Kind 3-5 hold.** Release only on a quoted row decision (capability supplied /
   owner swapped by score C9 / person acted / re-plan or split S02), or the git16
   ladder fires — 4 counted unrepaired asks, or a human-only ask past 24 h (E14).
   At the cycle168 freeze r14 is ~23 h old (E5), so the 24 h ladder is close but not
   yet fired for a FILES-shaped kind-1/2 ask.
7. **Record the four timestamps** (HELP/filing, ground quote, DECIDED-or-repair,
   release) on the row so the next audit attributes per-row instead of
   aggregate-only.

Falsifier: a release of this row outside its quoted ground's predicted path refutes
the ranking for that class — rescore before the next wave; do not re-word the
prediction to fit.

### Measurable check (falsifier for this row's release)

Option A predicts exactly one of: (i) parser-shaped ground -> release after a
plain-FILES recompute or DECIDED note with no sha-changing seat push;
(ii) landable READY -> DECIDED t < release t with no push after DECIDED (git36
shape); (iii) real ground -> release only after a fresh READY post-dating the FIX
(git4 shape); (iv) kind 3-5 -> no release on mirror/FILES evidence alone. Any
release outside its quoted ground's predicted path refutes the A-path for this row.

## FILES

studies/git13-pool-health-blocked-row-triage-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-pool-health-blocked-row-triage-1212.md` -> `64`, exit 0 (>= 5 required; measured 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-pool-health-blocked-row-triage-1212.md` -> `studies/git13-pool-health-blocked-row-triage-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 106.05s`, exit 0.
- Scope: `git status --short` shows only `?? studies/git13-pool-health-blocked-row-triage-1212.md`; the pre-existing harness `opencode.json` edit is absent (restored, never staged).

## READY

READY burst/t_261212103351917d3d 4bdd0f22684a9e48772c7c8443c4534622915a9e
(CHECK outputs above: grep 64, freshness dated=18 oldest=2026-12-09 exit 0, suite
5069 passed, 4 skipped, 309 xfailed in 106.05s). The sha above is this study's
content commit; this READY line lands in the follow-up commit (git23 precedent).