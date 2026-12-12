# Own HELP-blocked update (git13, r14): grounds and what releases it

Slug: `own-help-blocked-update-1210` · Study date: 2026-12-12 · Seat: git13 · Row: t_2612120048385ea68d (SL-GOAL fill19, cycle114 replacements)

FILES: studies/own-help-blocked-update-1210.md (new; this row's only file)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For seat git13's own HELP-blocked row (round 14, latest note
  11:28:21Z pre-gap per the fill19 brief): what grounds are actually holding
  it, and what release evidence — ranked, first = do first — would release
  it? Done when: an evidence table (row ids + timestamps / artifact +
  at-time, freeze times stated, nothing invented), >= 5 dated sources in
  the fleet age classes, and a ranked conclusion are in this one file;
  `git status` shows only this file added; the READY note names
  branch/sha + CHECK output. Stand-down first (Done-when 0): if this same
  file landed first from another row, write nothing.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings
  already give the pieces: the held-population release classes R1-R5
  (`studies/help-hold-release-1210.md:155-163,186-225`), the DECIDED +
  re-pass release precedent with zero seat re-pushes
  (`studies/help-release-outcomes-1210.md:22-33,55-60`), this seat's own
  classify-first checklist and its three measured FILES-FIX rounds
  (`tests/test_help_blocked_release_1210.py:81-119,193-205`), the r13
  mixed-seat reading (`tests/test_landed_plus_blocked_seat_1210.py:80-88`),
  the seat-prefixed allocation defect
  (`studies/files-section-acceptance-1210.md:102-127`), and the
  needs_lead ladder (`studies/git16-help-escalation-threshold-1210.md:16,24`).
  Gap no predecessor holds: the r14 update at the 2026-12-12T00:47:00Z
  census — r13->r14 progression, the brief's 8-held / 7-FILES-ground
  aggregate read against this seat, and the release-evidence order for
  this specific still-blocked round. No prior file is edited.
- **DATA:** Measured live 2026-12-12T00:55:17Z in this worktree, HEAD
  `bdd9f42ca9941f019d472c7411a7e6e1229017ff`: this slug absent, 122 files
  in `studies/`, so no stand-down; repo grep for `11:28:21` and for
  `own-help-blocked-update` = 0 hits — every r14 timestamp below is
  brief-supplied and labelled so; `files_of` on the prose FILES shape
  returns `['One']`, on the seat-prefixed allocation shape returns
  `['git13']`, on a plain-path shape returns the path itself (re-measured
  this run, Evidence E5). Clock: census freeze 2026-12-12T00:47:00Z
  (brief). Derived intervals computed 2026-12-12 (`python3`): r13
  re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z =
  5h01m32s; r14 latest -> census = 13h18m39s; fill24 filing
  2026-12-11T02:21:42Z -> census = 22h25m18s. The pre-existing harness
  `opencode.json` edit was restored and is never staged.
- **PLAN:** (1) stand-down check + prior work read (done above);
  (2) state what is NOT in this repo (r14 ground text, round-14 note)
  instead of inventing it; (3) classify the likely ground from the
  brief's aggregate + the live parser re-measurement, labelled by
  source kind; (4) score release options on stated criteria, name the
  winner, give a falsifiable check; (5) checker sub-agent runs the
  brief CHECK, the freshness tool and the full suite; hold each
  DONE-WHEN line against the file and fix gaps; commit this file only.
- **DONE-10/10:** file exists non-empty, slug free before the edit;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/own-help-blocked-update-1210.md` >= 5 with the count recorded
  in Check lines; freshness exit 0, no STALE; evidence table with row
  ids + timestamps and stated freezes, brief-supplied items labelled;
  >= 5 dated sources inside age classes; ranked recipe with arithmetic,
  named winner (first = do first) and a measurable falsifier;
  `git status` / commit diff show this one file only; full suite green
  with its pass count on the RESULT line.

## Question

Seat git13 holds a fill24 row that is **HELP-blocked**: a HELP ask is
open on it (`studies/git16-help-escalation-threshold-1210.md:16`; HELP
is an ask word, `superleader/dm_rules.py:12`). The fill19 brief states
the row's latest note is round 14 at 11:28:21Z pre-gap and that the
row is still blocked at the 2026-12-12T00:47:00Z census, where git13
holds zero open goals. **Round 14 is one row re-posted, not fourteen
holdings** (`tests/test_landed_plus_blocked_seat_1210.py:141-143`):
the unit is the row id, the round counter is the re-fire count of one
unanswered ask. The question: **which ground is holding this row, and
what exact evidence, in what order, releases it?**

Terms that decide the answer, as the tree defines them:

- **Ground**: the lander/lead note's stated reason, verbatim + note
  at-time. A release must answer the ground as written.
- **Repair**: a state change on the row answering the ask — a new
  tested sha, a note with check evidence, a landed artifact
  (`studies/git16-help-escalation-threshold-1210.md:16-24`). A
  re-worded ask or a same-sha re-push is not a repair.
- **Coded gate**: `land_gate.decide` (`superleader/land_gate.py:110-159`)
  lands the newest READY only with a SEEN before it, no FIX after it,
  and a sha prefix-matching head; `ready_note` parses only
  READY/LANDED/SEEN/FIX (`superleader/ready_note.py:96-104`), so HELP
  and DECIDED are prose the gate never reads.

One-sentence answer: **read and quote the r14 ground from the row
first; the brief's aggregate (7 of 8 held rows FILES-ground, rounds
11-15) plus the live parser defect point to a FILES/parser hold as
the first thing to refute by recompute — plain-FILES reparse or a
DECIDED note — while a real ground (tests-red shape, git4 precedent)
needs seat repair + a fresh READY, and kinds 3-5 need a quoted
decision, never a re-push.**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: census 2026-12-12T00:47:00Z
(fill19 brief). Clock-only times from the brief are dated
2026-12-11 by census ordering (they precede the 00:47Z census and
follow the 2026-12-11 r13 re-post in Evidence E3); the derivation is
labelled wherever used. No board export is committed in this tree
(`studies/help-hold-release-1210.md:35-43`), so hub facts are
prompt-supplied and never presented as repo-derived tallies.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_2612120048385ea68d (this row, seat git13, fill19) | brief for the 2026-12-12 census | Allocation: `studies/own-help-blocked-update-1210.md` only; "HELP-blocked r14 row still blocked (latest 11:28:21Z pre-gap): grounds + what releases it; ranked" | prompt-supplied hub brief |
| E2 | 8 HELP-blocked rows held; git13 seat at zero open | census freeze 2026-12-12T00:47:00Z | 8 held, of them 7 FILES-ground rows at rounds 11-15 (derived band containing r14); git4 flipped to READY 12:44:28Z after a tests-red HELP (the 8th shape: a real ground); git13 among 19 seats at zero open at the same census | prompt-supplied hub brief |
| E3 | git13 fill24 row (the same blocked row, predecessor rounds) | r13 re-post 2026-12-11T06:26:49Z; fill12 LANDED 2026-12-11T06:25:23Z (+86 s, derived) | r13 was already a re-post on a mixed seat (open 0, blocked 1); the landed sibling proves nothing about this row's ask | in-tree artifact dated 2026-12-11 (`tests/test_landed_plus_blocked_seat_1210.py:80-88`) |
| E4 | git13 r14 progression (this seat) | latest 2026-12-11T11:28:21Z (date derived, clock brief-supplied) | r13 -> r14 latest = 5h01m32s (computed); r14 latest -> census freeze = 13h18m39s (computed); fill24 filing 2026-12-11T02:21:42Z -> census = 22h25m18s (computed) | brief-supplied clock + computed intervals, 2026-12-12 |
| E5 | `files_of` live measurement, this checkout HEAD `bdd9f42` | 2026-12-12T00:55:17Z | Prose FILES shape -> `['One']`; seat-prefixed allocation (`- git13 -> studies/...`) -> `['git13']`; plain-path FILES -> `['studies/own-help-blocked-update-1210.md']`. Method: `python3` importing `superleader/files_disjoint.py` | measured artifact, this run |
| E6 | Coded gate + note kinds, this checkout HEAD `bdd9f42` | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + SEEN-before + no FIX after (`:134-137`) + sha prefix (`:139-143`), else hold. `ready_note` (`superleader/ready_note.py:96-104`): READY/LANDED/SEEN/FIX only. HELP ask word (`superleader/dm_rules.py:12`) | in-tree code, read 2026-12-12 |
| E7 | Release precedents (landed studies) | 2026-12-11 | git36: HELP 2026-12-10T23:56:10Z -> DECIDED land 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z, zero seat re-pushes (`studies/help-release-outcomes-1210.md:26,55-60`); git20 R1-R5 classes for held populations (`studies/help-hold-release-1210.md:155-163`) | in-tree artifacts, 2026-12-11 |
| E8 | Slug / collision check, this checkout | 2026-12-12T00:55:17Z | `studies/own-help-blocked-update-1210.md` absent; grep `11:28:21` = 0 hits; grep `own-help-blocked-update` = 0 hits; 122 `studies/*.md` before this file. The same slug is also allocated in this brief to git5 (r7, latest 11:29:16Z, +55 s derived) and git41 (fill24, latest 11:29:00Z, +39 s derived) — brief-supplied; Done-when 0 stand-down applies to whoever lands second | measured artifact, this run + prompt-supplied hub brief |

Reading of E2/E4: at the census the row has carried the block for
22h25m18s since its fill24 filing (computed) without a release on the
row, and its latest re-fire (r14) is 13h18m39s old. Neither number
releases it by itself: the git16 ladder counts only unrepaired
counted asks (kinds 3-5; kinds 1-2 never count) or a human-only ask
past 24 h (`studies/git16-help-escalation-threshold-1210.md:24`), and
a FILES/parser ground is a kind-1/2 shape (self-doable / ambiguous
brief). The clock therefore bounds the *decision*, it does not
substitute for reading the ground.

## Findings

1. **The r14 ground text is not in this repo, and that bounds the
   claim.** Grep for `11:28:21` is 0 hits (E8) and no board export is
   committed (E3/E7 predecessors record the same absence). Any ground
   sentence quoted here would be invented (exam class 4). The honest
   deliverable is the ranked release-evidence order whose step 1
   quotes the ground off the row, plus the two mechanisms proven in
   E5/E7 for the two ground shapes the brief's aggregate names.
2. **The brief's aggregate puts r14 in the FILES-ground band, and the
   parser defect that manufactures that ground is still live.**
   E2: 7 of 8 held rows are FILES-ground at rounds 11-15; r14 sits in
   that band. E5 re-measures the cause on today's HEAD: the
   seat-prefixed allocation shape parses to `['git13']`, never the
   path (`superleader/files_disjoint.py` first-token rule, census in
   `studies/files-section-acceptance-1210.md:110-127`). A ground of
   the form "changed files outside the brief's FILES" on such a brief
   is refutable by recompute — plain-path reparse + diff subset — with
   no seat work. This is git20's R1, still the cheapest release on
   the board because FILES is the largest named send-back class
   (19 of 43, `studies/help-hold-release-1210.md:138`).
3. **The same defect governs this very study's landing path.**
   This brief's FILES section is prose and its allocation is
   seat-prefixed — the exact shape E5 measures to `['git13']`. This
   seat's fill24 study drew three identical FILES FIX rounds on a
   one-file diff before the test-carrier workaround
   (`tests/test_help_blocked_release_1210.py:96-119`). Within this
   row's CHANGE ONLY (one studies file) the builder-controllable half
   is diff hygiene (one file, harness edit restored); the remaining
   step is the lead's plain per-seat FILES slice or a DECIDED
   override. Recorded here so the lander verdict can be a content
   verdict, not a fourth identical round.
4. **HELP never held the coded gate; release is a prose decision plus
   a pass, or a repair plus a fresh READY.** E6: the gate reads
   READY/SEEN/FIX/sha only. E7's git36 path (DECIDED 00:06:55Z ->
   LANDED 00:17:08Z, zero re-pushes) is the release for a row whose
   READY already stands; the git4 flip in E2 (READY after a
   tests-red HELP) is the opposite shape — a real ground needs seat
   repair answered by a new READY (kit K05: a branch whose FIX came
   after READY is not landable until a new READY answers it). Choosing
   between these before reading the ground is the error both
   precedents warn against.
5. **Seat-free is not row-released, and rounds are not rows.** At the
   census git13 holds zero open (E2) while this blocked row persists
   — the mixed-seat shape since r13 (E3). Counting r14 as fourteen
   holdings, or the seat's new claim as handling, conflates the
   gauges (`tests/test_landed_plus_blocked_seat_1210.py:141-143`).
   The release verdict lives on the blocked row's notes.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes: tool within 60 days; method within 2 years.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: fill19 census brief — git13 r14 latest 11:28:21Z pre-gap, census freeze 2026-12-12T00:47:00Z, 8 HELP-held (7 FILES-ground rounds 11-15), git4 READY flip 12:44:28Z, git5 r7 11:29:16Z / git41 fill24 11:29:00Z sibling allocations | 2026-12-12 | row `t_2612120048385ea68d` brief (Intent + Other open rows + allocations) | tool (60d) | E1, E2, E4 clocks, E8 collision |
| 2 | tool, 2026-12-11: git13 mixed seat at r13 — fill24 HELP r13 re-posted 2026-12-11T06:26:49Z, 86 s after fill12 LANDED 06:25:23Z | 2026-12-11 | `tests/test_landed_plus_blocked_seat_1210.py:80-88,141-143` | tool (60d) | E3; Finding 5 rounds-not-rows |
| 3 | tool, 2026-12-11: held-population release classes R1 parser-false FILES -> R5 kinds 3-5 never release on mirror/FILES alone; FILES 19 of 43 named send-backs | 2026-12-11 | `studies/help-hold-release-1210.md:138,155-163,186-225` | tool (60d) | E7; Finding 2 (R1 first) |
| 4 | tool, 2026-12-11: 00:17 wave outcome audit — git36 HELP -> DECIDED land -> LANDED 10m13s later, zero seat re-pushes; coded gate never held on HELP | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33,55-60` | tool (60d) | E7; Finding 4 DECIDED path |
| 5 | tool, 2026-12-11: git13 fill24 classify-first study + measured FILES-FIX rounds 1-3 on a one-file diff, parser root cause | 2026-12-11 | `tests/test_help_blocked_release_1210.py:81-119,193-205` | tool (60d) | Finding 3 (this study's own landing shape); winner-readiness |
| 6 | tool, 2026-12-11: FILES acceptance census — seat-prefixed allocation parses to seat tokens, plain path parses exact; hub plain-slice mitigation named | 2026-12-11 | `studies/files-section-acceptance-1210.md:102-127` | tool (60d) | E5 mechanism; Finding 2 |
| 7 | tool, 2026-12-10: HELP escalation ladder — HELP-blocked = open ask; needs_lead at 4 counted unrepaired asks or 24 h unrepaired human-only; kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,24` | tool (60d) | Question terms; clock reading after E4 |
| 8 | tool, 2026-12-12: live workspace measurement — slug absent on HEAD `bdd9f42`, 122 studies files, `files_of` prose `['One']` / allocation `['git13']` / plain exact path, grep `11:28:21` = 0 | 2026-12-12 | this worktree, HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`, measured 2026-12-12T00:55:17Z | tool (60d) | E5, E8; stand-down check (negative) |

## Proven math (flagged, any age — year-only, not dated sources)

- **Flow conservation** (proven math, flagged): a blocked stock
  changes only by entries minus exits; this row leaves the blocked
  stock only by a release event on the row (DECIDED + land, repair +
  fresh READY, or a quoted tier decision) — never by the seat
  claiming other work (E2/E3).
- **Attribution by sufficient last event** (proven math, flagged,
  20th-c): where a coded gate names sufficient conditions, credit
  the last event satisfying them before the outcome; this credits
  DECIDED + re-pass for git36 (E7) and refuses credit to same-sha
  re-pushes that change no gate input.

## Ranked recipe (release evidence for git13's r14 row, do in this order)

Criteria (stated before scoring, 1-5 per criterion, 5 best): **C1**
false-release avoided (0.25) · **C2** latency to a true release
(0.25) · **C3** seat cycles saved (0.20) · **C4** falsifiable from
the row's notes (0.20) · **C5** matches an observed flip shape
(git4 fresh READY / git36 DECIDED) (0.10).

| Option | C1 0.25 | C2 0.25 | C3 0.20 | C4 0.20 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify-first: quote r14 ground -> parser recompute -> gate-class route (winner) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| B. DECIDED-land the row now, sight unseen | 2 | 4 | 5 | 3 | 2 | 3.30 |
| C. Seat re-push / rework first, ask later | 2 | 2 | 1 | 4 | 2 | 2.20 |
| D. Mirror wait only (brief_rel change) | 3 | 1 | 3 | 3 | 3 | 2.50 |
| E. Hold till the lead clears it ad hoc / ladder fires | 4 | 1 | 4 | 3 | 4 | 3.05 |

Arithmetic: A = 5x.25+5x.25+4x.20+5x.20+5x.10 = 1.25+1.25+0.80+1.00+0.50 =
4.80. B = 0.50+1.00+1.00+0.60+0.20 = 3.30. C = 0.50+0.50+0.20+0.80+0.20 =
2.20. D = 0.75+0.25+0.60+0.60+0.30 = 2.50. E = 1.00+0.25+0.80+0.60+0.40 =
3.05. Ranking: A > B > E > D > C.

**Winner: Option A — classify first, then the cheapest refutation
that matches the quoted ground.** First = do first: read the r14
notes and quote the ground; do not DECIDED-land or re-push before
that read. B fails C1/C5 (a DECIDED-land on a row with no landable
READY, or a FIX-invalidated READY, lands nothing — E6/E7). C fails
C1/C3 (a same-sha re-push changes no gate input; a rework burns a
seat cycle on a parser-false ground — E5). D is correct only
pre-READY. E is the per-row fallback on kind 3-5 grounds (Finding 2
reading of E2), never the population rule.

### Winner checklist (per this row, in order)

1. **Quote the ground.** Post on the row: r14 ground verbatim + note
   at-time, latest ask kind (taxonomy priority order), newest
   READY/SEEN/FIX sequence. Unknown cells stay explicitly unknown
   (Finding 1) — for r14 every ground cell is filled here, from hub
   notes, since none is in this repo (E8).
2. **FILES/parser recompute (R1, expected first for the E2 band).**
   Quote `files_of` on the current brief mirror and on a plain-path
   slice, plus `git diff --name-only`; if the ground was
   parser-shaped (E5: allocation parses to `['git13']`) and the diff
   is a subset of the plain parse, the ground is refuted — post both
   lists + verdict on the row. A real outside path routes to step 4.
3. **Gate classification** (`superleader/land_gate.py:110-159`):
   (a) no READY / brief unreadable -> mirror/BRIEF-MIRROR path only,
   never DECIDED-land an empty row; (b) newest READY + SEEN-before +
   no FIX after + sha matches head -> step 5; (c) FIX after READY or
   sha mismatch -> step 4; (d) kind 3-5 latest ask with no repair ->
   step 6 regardless of (a)-(c).
4. **Seat repair (real grounds only, git4 shape).** New tested sha +
   new SEEN + fresh READY answering the FIX (K05), then re-enter
   step 3. No edit to the old proof answers a FIX.
5. **DECIDED + re-pass (landable READY, git36 shape).** Engine/lead
   writes `DECIDED: land - <READY sha> + SEEN, no FIX after` on the
   row; the next lander pass lands it with no seat re-push (E7).
6. **Kind 3-5 hold.** Release only on a quoted row decision
   (capability supplied / owner swapped by score C9 / person acted /
   re-plan or split S02), or the git16 ladder fires — 4 counted
   unrepaired asks, or a human-only ask past 24 h (E4 clock:
   13h18m39s since r14 latest at census, 22h25m18s since filing;
   neither fires the ladder for a FILES-shaped kind-1/2 ask).
7. **Record the four timestamps** (HELP/filing, ground quote,
   DECIDED-or-repair, release) on the row so the next audit
   attributes per-row instead of aggregate-only.

### Measurable check (falsifier for this row's release)

Option A predicts exactly one of: (i) parser-shaped ground ->
release after a plain-FILES recompute or DECIDED note with no
sha-changing seat push; (ii) landable READY -> DECIDED t < release t
with no push after DECIDED (git36 shape, E7); (iii) real ground ->
release only after a fresh READY post-dating the FIX (git4 shape,
E2); (iv) kind 3-5 -> no release on mirror/FILES evidence alone.
Any release of this row outside its quoted ground's predicted path
refutes the ranking for that class — rescore before the next wave;
do not re-word the prediction to fit.

## Risks and open questions

- **Ground text unknown until step 1 runs.** The FILES-band reading
  (Finding 2) is an aggregate + mechanism inference, labelled as
  such; if the r14 quote is a real ground, steps 4-6 govern instead
  and step 2 records a recompute that does not refute.
- **Slug collision (E8).** git5 and git41 hold the same allocated
  slug for their own updates (r7 / fill24). Whichever lands first
  stands the others down (Done-when 0); the sibling clocks are
  tabled in E8 so the landed file still records them.
- **This study may draw the FILES FIX it documents** (Finding 3):
  the brief shape parses to `['git13']` (E5). The builder half —
  one-file diff, harness edit restored — is done; the plain-slice /
  DECIDED half is the lead's, per the landed census mitigation.
- **No code or provider rule changes** (C10/C12 unaffected): this
  study orders existing notes, gates and passes only.

## First executable step

Lead/seat with hub access, this cycle: run checklist step 1 on the
r14 row (quote the ground), then step 2's recompute — three quoted
lists on the row settle whether this is an R1 parser release or a
step-4/6 row. Follow-up builder row only if the lead wants it coded:
the synthetic-bundle check in checklist form (parser-shaped bundle
-> release-R1; real-outside-path bundle -> hold), stdlib only.

## FILES

- studies/own-help-blocked-update-1210.md (new; this row's only file)

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim
in the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-update-1210.md` -> `31` on the final file (exit 0; >= 5 required; checker sub-agent, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-blocked-update-1210.md` -> `studies/own-help-blocked-update-1210.md: dated=20 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5060 passed, 4 skipped, 309 xfailed in 146.69s` (exit 0; checker sub-agent, 2026-12-12; this row adds no code).

## READY

READY burst/t_2612120048385ea68d - sha and CHECK output in the row
note for this commit; branch pushed by the supervisor.

## Addendum (git41, rebase round 2026-12-12): stand-down + own-row update

This section is appended on top of the landed study above, which it
does not edit. Winner: seat git13, row `t_2612120048385ea68d`, commit
`8bb5549187695d34e16449f0e4067ad527b669ab` — measured 2026-12-12 as an
ancestor of `origin/main` (`73d19559f212892c985e7a4aca96bf4cb9c04d9e`).
**Done-when 0 stand-down (git41):** the same slug was allocated to
git5, git13 and git41 in the fill19 brief (E8 above). git13 landed
first, so git41 stands down as file owner: its competing commit
`c107be4` (2026-12-12T01:01:09Z, own 146-line version on branch
`burst/t_26121200484947d669`) is dropped in this rebase, and this
addendum is the stand-down note in guard form — naming the winner
row+sha, never an empty commit
(`studies/duplicate-race-outcomes-1210.md:163-167,222,235-240`).
What follows is only what the winner's text does not hold: git41's
own fill24 timeline, and the release order applied to that row.

- **ASKS:** seat git41, row `t_26121200484947d669` — its fill24 row is
  still HELP-blocked (latest 11:29:00Z, brief-supplied) at the
  2026-12-12T00:47:00Z census; grounds + release evidence ranked.
- **BEST:** reuse the winner's ranked recipe above (Option A, 4.80);
  git41's dropped version independently scored the same winner first
  (gate-triple read + `files_of` recompute, then DECIDED + re-pass).
- **DATA:** measured 2026-12-12 at HEAD `73d1955` in this worktree:
  winner commit is an ancestor of `origin/main`; every git41 interval
  below recomputed with `python3` `datetime` arithmetic on the cited
  timestamps; `files_of` re-run this run (G8). Freeze: census
  2026-12-12T00:47:00Z (brief-supplied); no board export is in this
  checkout, so the verbatim HELP ground for git41's row is not quoted
  or invented.
- **PLAN:** (1) stand-down check + rebase onto `origin/main`;
  (2) append git41-only timeline; (3) adopt the winner's Option A
  order for this row with its first step named; (4) brief CHECK +
  freshness + full suite via checker sub-agent; commit this file only.
- **DONE-10/10:** winner text byte-intact above; this addendum names
  winner row+sha; >= 5 dated sources in G-table below; ranked
  conclusion with first step; diff vs `origin/main` is this one file;
  suite green (Check lines below).

### Evidence (git41 own row only)

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| G1 | `t_26121102222091a7de` (git41 fill24, own row) | 2026-12-11T04:36:33Z | First known HELP-blocked, after the post-mirror READY wave; HELP text not in checkout | in-tree carrier dated 2026-12-11 (`tests/test_own_help_grounds_1210.py:52,86`) |
| G2 | Own row round-3 commit `e71b1ae` | 2026-12-11T04:10:59Z | Ground "unnamed in subject"; 25m34s before G1 (computed) | in-tree (`studies/fix-wave-triage-1210.md:172`) |
| G3 | git41 fill7 sibling row | 2026-12-11T06:25:35Z | LANDED, evid `f47f84c86220`, SEEN 296 s, last of the 5-in-25 s burst | in-tree carrier dated 2026-12-11 (`tests/test_landed_plus_blocked_seat_1210.py:115`) |
| G4 | Own row, HELP round 12 | 2026-12-11T06:27:58Z | Re-posted 143 s after G3 landed, 1h51m25s after G1 (computed) | in-tree carriers (`tests/test_landed_plus_blocked_seat_1210.py:116`, `tests/test_two_row_divergence_1210.py:243`), 2026-12-11 |
| G5 | Own row, latest update | 11:29:00Z read as 2026-12-11 (date inference labelled) | 5h01m02s after G4, 6h52m27s after G1 (computed, conditional on the date reading) | brief-supplied clock + computed intervals, 2026-12-12 |
| G6 | Own row at census | 2026-12-12T00:47:00Z | Still HELP-blocked, seat at zero open; 13h18m00s after G5, 20h10m27s after G1 (computed, conditional on G5) | brief-supplied census, 2026-12-12 |
| G7 | HELP-blocked population; git4 contrast | census freeze; git4 2026-12-11T11:23:39Z -> 2026-12-11T12:44:28Z | 8 held, 7 FILES-ground rounds 11-15 (this row in that band by the brief's grouping); git4 tests-red HELP -> READY sha `914304e9b5e3` in 1h20m49s (computed), 5m21s before G5 | brief-supplied, 2026-12-12 |
| G8 | `files_of` live re-measure, HEAD `73d1955` | 2026-12-12 | Prose FILES -> `['One']`; seat-prefixed -> `['git41']`; allocation heading -> `[]`; plain path -> `['studies/own-help-blocked-update-1210.md']` | measured artifact, this run (`superleader/files_disjoint.py`) |

Dated sources for this addendum (>= 5): (1) 2026-12-11
`tests/test_own_help_grounds_1210.py:52,86` (G1); (2) 2026-12-11
`studies/fix-wave-triage-1210.md:172` (G2); (3) 2026-12-11
`tests/test_landed_plus_blocked_seat_1210.py:115-116` (G3, G4);
(4) 2026-12-11 `tests/test_two_row_divergence_1210.py:243` (G4);
(5) 2026-12-12 fill19 brief, census 2026-12-12T00:47:00Z (G5–G7);
(6) 2026-12-12 live `files_of` + `git merge-base` measurement at HEAD
`73d1955` (G8, winner ancestry); (7) 2026-12-11
`studies/help-hold-release-1210.md` R1–R5 classes (recipe below).
Age classes at the 2026-12-12 reference: tool = 60 days, method = 2
years (`tools/study_freshness_check.py:30,73-78`); all seven are tool
class, in threshold.

### Ranked conclusion for git41's row (first = do first)

Adopt the winner's Option A order above (weighted 4.80 there; git41's
dropped version reached the same winner under its own criteria).
Applied to `t_26121102222091a7de`: **first, read the newest notes and
quote the ground + gate triple** (newest READY/sha, SEEN before it, no
FIX after, head vs READY sha — `superleader/land_gate.py:110-159`
`decide`, note kinds READY/LANDED/SEEN/FIX only) **and run the
`files_of` recompute (G8) against `git diff --name-only`**; then
DECIDED + lander re-pass if the triple passes (git36 shape), or seat
repair + fresh READY answering the FIX if it fails (git4 shape, K05).
A same-sha re-push is not release evidence: it changes no gate input
(G3→G4 shows the row re-posted HELP 143 s after its sibling landed,
and no push in G4→G6 released it). Falsifier: release only after a
sha-changing push refutes the A-path for this row — rescore, do not
re-word. The seat stays refilled meanwhile by this row itself (H01):
blocked frees the seat, not the assignee.

### Check lines (addendum, measured 2026-12-12 after this append)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-update-1210.md` -> `54` (exit 0; >= 5 required; checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-blocked-update-1210.md` -> `dated=20`, oldest in threshold at the study reference date, exit 0, no STALE (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 121.06s` (exit 0; checker sub-agent run; this row adds no code).
- Rebase scope: `git diff origin/main --name-only` -> this file only.

READY burst/t_26121200484947d669 - git41 stand-down addendum on the
landed git13 study; sha and CHECK output in the row note for this
commit; branch pushed by the supervisor.

## Addendum (git5, rebase round 2, 2026-12-12): stand-down + own-row update

This section is appended on top of the landed study above, which it
does not edit. Winner: seat git13, row `t_2612120048385ea68d`, commit
`8bb5549187695d34e16449f0e4067ad527b669ab` — measured 2026-12-12 as an
ancestor of `origin/main` (`a6c08562fa2b758de345c1724e3ec9a5197e8ae5`).
Round 2 note: git41's addendum above landed on `origin/main` in commit
`e6120e826a01c66d9982c3ec752798f12c27043f` (2026-12-12T02:09:31Z) after
git5's first rebase round (commit `e61e76f`, 2026-12-12T02:11:31Z, base
`73d1955`), so the lander's round-2 conflict on this file resolves by
keeping git41's addendum byte-intact and appending this section after
it — the same stand-down-in-guard-form, one round later.
**Done-when 0 stand-down (git5):** the same slug was allocated to
git5, git13 and git41 in the fill19 brief (E8 above). git13 landed
first, so git5 stands down as file owner: its competing commits
`8881fb2` (2026-12-12, own 370-line version on branch
`burst/t_261212004828d58736`) and `73effcb` (its READY line) are
dropped in this rebase, and this addendum is the stand-down note in
guard form — naming the winner row+sha, never an empty commit
(`studies/duplicate-race-outcomes-1210.md:163-167,222,235-240`).
What follows is only what the winner's text does not hold: git5's
own HELP r7 timeline, and the release order applied to that row.

- **ASKS:** seat git5, row `t_261212004828d58736` — its own blocked
  row is HELP round 7 (latest 11:29:16Z, brief-supplied) and still
  blocked at the 2026-12-12T00:47:00Z census; grounds + release
  evidence needed, ranked.
- **BEST:** reuse the winner's ranked recipe above (Option A, 4.80:
  quote ground -> parser recompute -> gate-class route); git5's
  dropped version independently scored the same winner first (4.70,
  count+kind verdict then gate branch), with one git5-only twist in
  H8 below: r7 sits below the brief's rounds 11-15 FILES band, so
  the count+kind read is not optional before the recompute.
- **DATA:** measured 2026-12-12 at HEAD `a6c0856` in this worktree:
  winner commit and git41 addendum commit `e6120e8` are ancestors of
  `origin/main`; every git5 interval
  below recomputed with `python3` `datetime` arithmetic on the cited
  timestamps; `files_of` re-run this run (H8). Freeze: census
  2026-12-12T00:47:00Z (brief-supplied); no board export is in this
  checkout and no in-tree carrier names git5's HELP ground, so the
  verbatim ground for git5's row is not quoted or invented.
- **PLAN:** (1) stand-down check + rebase onto `origin/main`;
  (2) append git5-only timeline; (3) adopt the winner's Option A
  order for this row with its first step named; (4) brief CHECK +
  freshness + full suite via checker sub-agent; commit this file only.
- **DONE-10/10:** winner text byte-intact above; this addendum names
  winner row+sha; >= 5 dated sources in H-table below; ranked
  conclusion with first step; diff vs `origin/main` is this one file;
  suite green (Check lines below).

### Evidence (git5 own row only)

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| H1 | `t_261212004828d58736` (this row, seat git5, fill19) | filed 2026-12-12T00:48:28Z (row-id decoding, derived label) | Allocation: this slug only; "HELP r7 11:29:16Z still blocked at census 00:47Z; grounds + release evidence needed ranked" | prompt-supplied hub brief, 2026-12-12 |
| H2 | git5's own blocked row, HELP round 7 | latest 11:29:16Z read as 2026-12-11 (date inference labelled, census ordering) | 55 s after git13 r14 (11:28:21Z) and 16 s after git41 (11:29:00Z) — three same-slug rows re-fired inside one minute (computed) | brief-supplied clock (E8 above) + computed intervals, 2026-12-12 |
| H3 | Own row at census | 2026-12-12T00:47:00Z | Still HELP-blocked; HELP -> census = 47864 s = 13h17m44s (computed, conditional on H2 date reading); a human-only 24 h clock (git16 ladder) would fire 2026-12-12T11:29:16Z, 38536 s = 10h42m16s after the census — conditional, kinds 1-2 never count (winner text, git16 clauses) | brief-supplied census + computed intervals, 2026-12-12 |
| H4 | git4 same-wave control | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z sha `914304e9b5e3` | HELP -> READY = 4849 s = 1h20m49s (computed); git5's HELP came 337 s after git4's HELP, and git5 was still blocked 47864 s later = 9.87x git4's release latency (computed) — real grounds release by repair, parser grounds do not need a seat push at all | brief-supplied (E2 above) + computed intervals, 2026-12-12 |
| H5 | Coded gate (winner E6, re-read 2026-12-12) | read 2026-12-12 | `land_gate.decide` waits on READY/SEEN/FIX/sha only; HELP is prose it never reads — a HELP row with a landable READY releases by DECIDED + re-pass, one without releases by repair + fresh READY | in-tree code, 2026-12-12 (`superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`) |
| H6 | Sibling stand-down precedent (git41) | 2026-12-12T02:09:31Z | Same slug, same Done-when 0, resolved as winner-naming addendum landed on `origin/main` in commit `e6120e8` (present at HEAD `a6c0856`), competing commit dropped — the form this addendum copies, preserved byte-intact above | in-tree artifact dated 2026-12-12 (`studies/duplicate-race-outcomes-1210.md:163-167`) |
| H7 | In-tree carriers for git5's own ground | searched 2026-12-12 | Repo grep for `11:29:16` and for this row id across `tests/` and `superleader/`: 0 hits — the r7 ground text is not in this checkout and stays unknown until quoted off the row (winner Finding 1, applied here) | measured artifact, this run, 2026-12-12 |
| H8 | `files_of` live re-measure, HEAD `a6c0856` | 2026-12-12 | Prose FILES shape -> `['One']`; seat-prefixed allocation `- git5 -> studies/...` -> `['git5']`; plain path -> `['studies/own-help-blocked-update-1210.md']`. Method: `python3` importing `superleader/files_disjoint.py` with a `## FILES` section per shape. Git5 twist: r7 is below the brief's rounds 11-15 band (E2 above), so the FILES inference is weaker for this row than for the winner's r14 — count+kind verdict first, recompute second | measured artifact, this run, 2026-12-12 |

Dated sources for this addendum (>= 5): (1) 2026-12-12 fill19 brief,
census 2026-12-12T00:47:00Z, git5 r7 11:29:16Z, git4 flip sha
`914304e9b5e3` (H1-H4); (2) 2026-12-12 winner study above, E2/E6/E8
and Option A 4.80 (H2, H5, H8); (3) 2026-12-12 live `files_of` +
`git merge-base` measurement at HEAD `a6c0856` (H6-H8, winner and
git41 ancestry); (4) 2026-12-12T02:09:31Z git41 stand-down addendum
commit `e6120e8` on the same slug (H6); (5) 2026-12-11 `studies/duplicate-race-outcomes-1210.md:163-167,222,235-240`
guard-form stand-down (stand-down para); (6) 2026-12-11
`studies/help-release-outcomes-1210.md` DECIDED + re-pass precedent
(H5 path, winner E7). Age classes at the 2026-12-12 reference: tool
= 60 days, method = 2 years (`tools/study_freshness_check.py`); all
six are tool class, in threshold.

### Ranked conclusion for git5's row (first = do first)

Adopt the winner's Option A order above (weighted 4.80 there; git5's
dropped version reached the same winner first under its own
criteria, 4.70 = count+kind verdict, then gate branch). Applied to
`t_261212004828d58736`: **first, read the newest notes and quote the
ground + count/kind verdict + gate triple** (verbatim HELP ground
and at-times; kinds 3-5 counted unrepaired since last repair; newest
READY/sha, SEEN before it, no FIX after, head vs READY sha —
`superleader/land_gate.py:110-159` `decide`, note kinds
READY/LANDED/SEEN/FIX only), **then the `files_of` recompute (H8)
against `git diff --name-only`**; then DECIDED + lander re-pass if
the triple passes (git36 shape), or seat repair + fresh READY
answering the FIX if it fails (git4 shape, H4, K05: a new READY must
answer a FIX that came after the old one). Two git5-specific guards:
r7 is below the rounds 11-15 FILES band (H8), so do not assume a
parser ground before the quote; and the 13h17m44s blocked clock
(H3) fires no ladder verdict by itself — it bounds the decision, it
does not substitute for the count. A same-sha re-push is not release
evidence: it changes no gate input (H4: git4 released in 4849 s by a
repair, git5 stayed blocked 47864 s with none). Falsifier: release
only after a sha-changing push, with no parser recompute and no
DECIDED note before it, refutes the A-path for this row — rescore,
do not re-word. The seat stays refilled meanwhile by this row
itself (H01): blocked frees the seat, not the assignee.

### Check lines (addendum, measured 2026-12-12 after this append)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-update-1210.md` -> `80` (exit 0; >= 5 required; checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-blocked-update-1210.md` -> `dated=20 oldest=2026-12-10 reference=2026-12-12`, exit 0, no STALE (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 108.31s` (exit 0; checker sub-agent run; this row adds no code).
- Rebase scope: `git diff origin/main --name-only` -> this file only.

READY burst/t_261212004828d58736 - git5 stand-down addendum on the
landed git13 study; sha and CHECK output in the row note for this
commit; branch pushed by the supervisor.
