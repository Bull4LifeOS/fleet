# git37 wave218 landing at 19:43:27Z: a 180 s squash-to-note in a four-commit drain window whose lag band fell 184-244 s -> 164-187 s in 2 h 43 m while the seat's own lag fell 209 -> 180 s, and whose landed artefact reproduces every number it names and two of its prose claims it does not

Study date: 2026-12-12
Seat: git37 · Subject row: t_261212172218cf4b9b (SL-GOAL fill17, cycle206 replacements) ·
This row: t_26121219581061e07b (SL-GOAL fill4b, cycle218 replacements) · Slug: `git37-wave218-landing-1212`

## Scope and stand-down (Done-when 0)

`studies/git37-wave218-landing-1212.md` was absent at build start on 2026-12-12 (direct path check
exits 2), `git log --all --oneline -- studies/git37-wave218-landing-1212.md` returned 0 commits and
`git log --all --oneline --grep=git37-wave218` returned 0 commits, so no sibling row landed it first
and nothing is stood down. The three sibling slugs the same fill4b brief allocates
(`studies/git36-wave218-landing-1212.md`, `studies/git40-wave218-landing-1212.md`,
`studies/git42-wave218-landing-1212.md`) were absent at the same probe, so this row is one of four
unlanded seats and writes only its own. The brief CHECK ran red first, as it should: the grep
exited 2 with no file to read. This row changes only its one allocated file; the worktree's
`opencode.json` modification was already present before the first edit (harness seat
configuration; the path is listed in `.gitignore` at HEAD), is not this row's work, and is not
staged or committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (`ls tools/` holds only `study_freshness_check.py`, measured 2026-12-12, and the same
absence is recorded in-tree at `tests/test_fill12_cohort_completion_1210.py:93`), so per in-tree
precedent (`studies/git37-wave206-landing-1212.md:11-19`, `studies/git12-wave208-landing-1212.md`)
the note ships inside the deliverable, and no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git37's subject row t_261212172218cf4b9b — LANDED
  note 2026-12-12T19:43:27Z (B), the second of the four flips of the 19:43Z wave218 window — from
  hub/brief plus in-clone evidence to a dated, ranked fleet lesson: the row's full note chain
  (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED latency where evidence bounds
  it, first-try or FIX-rounds, then ≥5 dated sources with a ranked conclusion, winner first. The
  deliverable is the one allocated studies file; no code, no other study touched, no number
  invented.
- **BEST:** verify the landing from git alone (stat, sole path commit, sole row-grep commit, blob
  equality, empty diff to HEAD, parent/child in the linear chain, ancestor test), re-run the landed
  artefact's own named CHECK commands against its recorded claims, then rank this land inside the
  seat's four-wave line (wave175 → wave191 → wave206 → wave218). The extension over the seat's
  wave206 audit (the audited payload, whose method this file reuses rather than rebuilds) is that
  this window is the smallest yet measured on the seat's line — four commits, 33 s of commit span
  against 10 s of hub-note span — so the audit can test whether the wave206 rank-1 rule's
  compression identity still holds at n=4, and whether the artefact whose numbers the wave206
  audit graded 3-of-3 keeps that grade one generation later, at a HEAD seven commits on.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z,
  the feed after the window and after the 19:55Z probe); this file's own reads freeze at
  2026-12-12T21:51Z (session clock, G). In-clone clocks (git): committer times, subjects, parents,
  children, per-file stats and blob equality for the four window commits (`5ac3093`…`d1f2902`),
  the boundary commits `3a45066` and `132342f`, the audited sha `1aba9aa`, and the three earlier
  artefacts on this seat's line (`bb9b4d0e`, `8874000`, `a751192`) with their blobs at HEAD.
  Row-id filing clocks are decodes of the ids themselves (first 12 digits, `YYMMDDHHMMSS` UTC, the
  convention validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147-153`). Brief/hub
  clocks (B, labelled throughout, never invented): the four allocated LANDED seconds
  19:43:24Z-19:43:34Z, the 19:55:41Z leader probe with OPEN=0 at each of the four seats, the
  other-open-rows list, scoped landed ≥954. Hub claim/SEEN/READY notes are published nowhere in
  this clone: no `.superleader/` directory and no `.jsonl` event log (measured this run) — refused
  as absent, never estimated. Every derived value below was recomputed this session with stdlib
  `datetime` subtraction and is labelled D.
- **PLAN:** (1) stand-down check (done above); (2) replay the four-commit window and the audited
  row's commit in git (parent/child, ancestor, stat, blob equality, empty diff, sole path, sole
  row-grep, branch/salvage search); (3) evidence table separating git from brief clocks with
  stated freeze times; (4) wave table on both clocks with D offsets and filing ages, plus the
  seat's four-wave line; (5) findings — identity, the n=4 compression identity, the pure-drain
  reading, the READY→LANDED bound, first-try, the artefact CHECK re-run (numbers versus prose),
  the three-generation re-run, the seat-zero cycle, the boundary/probe cadence, the other-open-rows
  cites; (6) ranked rules scored with a named winner and a first executable step; (7) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and each DONE-10/10 line
  is held against its output.
- **DONE-10/10:** evidence table (row ids + timestamps + LANDED sha) with freeze times stated; ≥5
  dated sources inside thresholds (freshness tool exits 0); ranked rules ≥3 scored with a winner
  and a first executable step; `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note); READY note with
  branch/sha + CHECK output; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave218-landing-1212.md` exits 0 with a
  count ≥5 whose measured value is carried on the RESULT line; full suite green with the pass count
  on the RESULT line.

## Question

For git37's row t_261212172218cf4b9b — LANDED note 2026-12-12T19:43:27Z (B), the second of four
flips in the 19:43Z wave218 — what note chain can honestly be reconstructed, is the landed sha the
squash-equivalent commit in this clone, what are its wave position and READY→LANDED bound, was it
first-try, does the artefact the wave218 lander squashed (the wave206 study, which audited the
seat's own 17:14Z pure-drain wave) survive a re-run of the commands its CHECK block names one
generation and seven commits later, and what does a wave whose lag band fell 184-244 s → 164-187 s
while the same seat's lag fell 209 → 180 s say that a LANDED note alone cannot?

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git37-wave206-landing-1212.md` (git37, landed as `1aba9aa`, 204 lines — this audited
   row's own payload: metadata `:3-5`, STUDY note `:11-19`, evidence `:49-61`, squash table
   `:62-86`, wave table `:88-114`, findings `:116-134`, ranked lessons `:136-151`, sources
   `:153-170`, CHECK `:183-194`, handoff `:196-202`) — the method reused and re-tested here: the
   two-clock discipline, the M/B/D/NIC tiers, the falling-ladder reading and the compression
   identity, the scored-lesson weights. This file audits that payload's landing and re-runs its
   CHECK commands; it does not re-derive its content.
2. `studies/git37-wave191-landing-1212.md` (git37, landed as `8874000`, 424 lines) and
   `studies/git37-wave175-landing-1212.md` (git37, landed as `bb9b4d0e`, 360 lines) — the two
   earlier generations on this seat's line, read for the four-wave comparison and re-run for the
   three-generation CHECK re-run (F7).
3. `superleader/land_gate.py:110-159` (read 2026-12-12 at HEAD `6f0e39b`) — `decide()` holds on no
   READY, a FIX after the newest READY, a READY sha that does not prefix the branch head, or no
   SEEN before the READY; a case-insensitive grep for `CHECK` inside the file returns zero matches,
   so the gate never reads a note's body. Reused for what the missing READY/FIX legs would have
   proved and for the rank-1 rule's "invisible to the gate" leg.
4. `burst/supervisor.py:517-541` (read 2026-12-12; the salvage commit at :521, `pytest -q` at :530,
   the `SEEN: pytest on the branch:` note at :537 and the `READY <branch> <sha12>` note at :538,
   both under `if trc == 0` at :536) — the route that actually produces the note chain this file
   cannot see. Reused for the code-order bound on the READY clock.
5. `burst/supervisor.py:102-106` and `superleader/fleet_aging.py:215-238` (read 2026-12-12) —
   `notes_of` drops the event `at`; `_note_time` keeps only the newest note time. Reused for the
   instrument-defect reading that pins the READY leg to a bound.
6. `tests/test_verify_burst_results.py:128,179-180` (read 2026-12-12) — a claim containing "left
   these changes uncommitted" is appended as a reason, i.e. treated as no claim. Reused to grade
   the absence of a salvage commit as evidence that the squash is the agent's own commit.
7. `tests/test_fill23_claim_to_land_1210.py:147-153` (read 2026-12-12) — the row-id first-12-digits
   `YYMMDDHHMMSS` UTC filing decode and "LANDED note = board LANDED timestamp (brief-supplied
   here)". Reused for every filing clock and every D offset.
8. `tools/study_freshness_check.py:30,65-77,133-154` (read 2026-12-12) — the 60-day tool limit, the
   two-year method limit, the `dated=<n> oldest=<date> reference=<date>` summary, and the fact
   that dates are counted on non-heading lines inside a `Sources` section and nowhere else. Reused
   for the source classes and for the F6 root cause.
9. `tests/test_fill12_cohort_completion_1210.py:93` (read 2026-12-12) — the in-tree record that
   `tools/test_study_door.py` does not exist in this clone and that the embedded STUDY note is the
   FIRST-GO record. Reused for this note's placement.
10. `studies/git12-wave208-landing-1212.md` (git12, landed as `35be27a`) — the cross-seat
    comparator: its artefact's READY block carried a placeholder and two counts a re-run
    contradicted, and its 17:43Z wave drew six landings 2 h 00 m before this one. Reused as the
    contrast case for F6/F7 and for the shared rank-3 discipline.

## Method (two clocks kept apart; absence reported, never filled)

Two clocks are kept apart throughout: the **committer clock** (git committer UTC from
`git show -s --format=%cI`, offset applied) and the **hub-note clock** (the brief's LANDED
allocations). A subtraction across them is labelled D and read as an offset, never as a seat leg.
Filing clocks are row-id decodes (D). Claim/SEEN/READY seconds for this row appear in no carrier:
the brief relays LANDED only; there is no `.superleader/` directory and no `.jsonl` events log in
this clone (measured this run); the row id occurs in-tree only in the audited payload and in its
landing commit message. Every leg touching them is reported absent, never interpolated. Tiers:
**G** = measured in git this round; **B** = brief/hub-stated 2026-12-12, not re-measurable in
clone; **D** = derived this round by stdlib `datetime` subtraction from G+B clocks; **n/p** = not
published in the brief or this clone.

## Freeze times (stated, never smoothed over)

- Wave218 commit window 2026-12-12T19:40:17Z-19:40:50Z (all four commits, measured this session,
  UTC-converted from each commit's own offset): 33 s.
- Wave218 hub LANDED notes 2026-12-12T19:43:24Z-19:43:34Z (four pairs, B, brief): 10 s.
- Leader probe 2026-12-12T19:55:41Z, OPEN=0 at each of the four seats (B, brief).
- This refill row t_26121219581061e07b filed 2026-12-12T19:58:10Z (row-id `261212195810`, D).
- Audited row t_261212172218cf4b9b filed 2026-12-12T17:22:18Z (row-id `261212172218`, D).
- Seat's previous LANDED note (its wave206 subject row t_2612121436589b1ec2) 2026-12-12T17:14:31Z
  and previous probe 2026-12-12T17:21:00Z (B, carried by the audited payload's own tables,
  `studies/git37-wave206-landing-1212.md:49-61`).
- Git reads at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z, G); no stamp after that HEAD is used
  anywhere. Seven commits landed between the audited commit and this HEAD (`ffdeb99` 19:55:05Z,
  `132342f` 19:55:03Z, `68470f1` 20:10:13Z, `e440654` 20:18:01Z, `0d7f0c1` 20:25:20Z, `f3f9d4b`
  20:25:28Z, `6f0e39b` 20:40:25Z).
- Context at the brief freeze (B, decays immediately — state at the freeze only, never current
  state): 20 BURST mirror-404 rows claimed with mirrors arriving and recovery pending; 1
  HELP7-released row (git13) claimed with no SEEN, lease expired 19:49:22Z; scoped landed ≥954
  (cycle218).

## Evidence table (audited row t_261212172218cf4b9b, seat git37; computed 2026-12-12, UTC)

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 17:22:18Z | row-id decode (D) | id `t_261212172218cf4b9b`; convention per Prior work 7 |
| 2 | Claim / SEEN / BURST / mirror notes for this row | absent (no clone carrier) | hub note | no `.superleader/` directory, no `.jsonl` events log (measured this run); the brief relays LANDED only |
| 3 | READY note (at/by), branch-tip sha | absent (no clone carrier) | hub note | same carriers; gate form `superleader/land_gate.py:110-159`; route `burst/supervisor.py:517-541` |
| 4 | STUDY note (FIRST-GO), embedded in the landed artefact | written before its first edit | agent text (G) | `studies/git37-wave206-landing-1212.md:11-19` (landed blob `c95515b`) |
| 5 | Landed commit `1aba9aa7f9e2a28acafe94509e34ec6e68ce6c31`, msg `SL-GOAL study git37-wave206-landing-1212 [fill17] (burst agent git37, row t_261212172218cf4b9b)` | 19:40:27Z | committer (G) | `git show -s 1aba9aa` (`2026-12-12T14:40:27-05:00`) |
| 6 | Parent `5ac3093` (git42 wave206, 19:40:17Z); child `a55b956` (git40 wave204, 19:40:41Z) — a mid-chain link in one linear chain | 19:40:27Z | committer (G) | `git show -s`, `git rev-list --children` |
| 7 | Stat: 1 file, 205 insertions, `studies/git37-wave206-landing-1212.md` only; blob `c95515b` identical at the commit and at HEAD | 19:40:27Z | git (G) | `git show --stat`, `git rev-parse HEAD:<path> 1aba9aa:<path>` |
| 8 | Sole commit for that path in all refs; sole commit naming the row in all refs; `git diff 1aba9aa HEAD -- <path>` = 0 bytes; ancestor of HEAD `6f0e39b` | verified | git (G) | `git log --all --oneline -- <path>`, `--grep=<row id>`, `git diff --stat`, `git merge-base --is-ancestor` |
| 9 | Agent branch `burst/t_261212172218cf4b9b` and any salvage commit for this row | both absent | git (G) | `git for-each-ref` finds no such ref; `git log --all --grep` for the row and for "left these changes uncommitted" returns only `1aba9aa` |
| 10 | LANDED note, done_at 19:43:27Z (relayed by the fill4b brief's git37 allocation) | 19:43:27Z | hub note (B) | fill4b brief, git37 allocation |
| 11 | Leader probe: OPEN=0 at seat git37 | 19:55:41Z, 134 s after row 10 | hub probe (B) | fill4b brief, Intent |
| 12 | This refill row filed | 19:58:10Z, 149 s after row 11 | row-id decode (D) | id `t_26121219581061e07b` |
| 13 | Seat's previous LANDED note (subject row t_2612121436589b1ec2) | 17:14:31Z | hub note (B) | carried by the audited payload, `studies/git37-wave206-landing-1212.md:49-61` |
| 14 | Previous leader probe OPEN=0 at this seat | 17:21:00Z | hub probe (B) | same |
| 15 | Wave218 window: four contiguous commits, boundary `3a45066` (git49 wave204, 19:25:39Z) 878 s before the head and `132342f` (git14 wave207, 19:55:03Z) 853 s after the tail | 19:40:17Z-19:40:50Z | git (G) | `git log --first-parent 3a45066..132342f` |
| 16 | Re-run of the audited artefact's own CHECK claims at this HEAD (detail in F6) | grep 50 lines / 66 occurrences ✔; freshness exit 0, no STALE, `dated=22 oldest=2026-12-09 reference=2026-12-12`; suite `5093 passed, 4 skipped, 312 xfailed in 91.01s` ✔ | G (this run) | brief CHECK, `tools/study_freshness_check.py`, `python3 -m pytest -q` |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 1aba9aa` | 1 file, 205 insertions: `studies/git37-wave206-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `1aba9aa` (2026-12-12T19:40:27Z) |
| `git log --all --oneline --grep=t_261212172218cf4b9b` | exactly one commit: `1aba9aa` |
| `git rev-parse HEAD:<path> 1aba9aa:<path>` | identical blob `c95515bc023d80fd00ec4bf17c2cefcd66ccee4b` |
| `git diff 1aba9aa HEAD -- <path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `5ac3093` (git42 wave206, 19:40:17Z); child `a55b956` (git40 wave204, 19:40:41Z) — mid-chain, one linear chain |
| Agent branch / salvage commit for this row | the branch `burst/t_261212172218cf4b9b` is gone from the clone (`for-each-ref` finds no such ref) and no commit anywhere carries a salvage message for this row, so the surviving branch tip is the squash itself and the artefact was the agent's own commit (`tests/test_verify_burst_results.py:128,179-180`: a salvage claim is no claim) |

## Stage durations (stdlib `datetime` from rows 1, 5, 10-14)

| Leg | From → To | Duration | Provenance |
|---|---|---|---|
| filing → commit | 17:22:18Z → 19:40:27Z | 8289 s = 2h18m09s | D |
| commit → LANDED note | 19:40:27Z → 19:43:27Z | **180 s = 3m00s** | D (G+B) |
| **READY → LANDED note** | READY ∈ (filing, commit] → 19:43:27Z | **bound (180 s, 8289 s]** | D (Prior work 4 code order) |
| LANDED note → probe | 19:43:27Z → 19:55:41Z | 134 s = 2m14s | D (B+B) |
| probe → this refill row filed | 19:55:41Z → 19:58:10Z | 149 s = 2m29s | D (B+D) |
| **filing → LANDED (row service)** | 17:22:18Z → 19:43:27Z | **8469 s = 2h21m09s** | D |
| **seat cycle (prev LANDED → this LANDED)** | 17:14:31Z → 19:43:27Z | **8936 s = 2h28m56s** | D |

The service identity for this seat-zero cycle: 389 s (idle-at-probe) + 78 s (refill reaction) +
8469 s (row service) = 8936 s exactly. Shares: 4.35% / 0.87% / **94.77%**.

## Wave table — four commits (G) joined to the four allocated LANDED notes (B)

Positions are by the parent-contiguous chain `5ac3093`→`1aba9aa`→`a55b956`→`d1f2902` (measured this
session; every neighbour pair verified parent→child). The chain's boundaries close inside the
clone: the parent of position 1 is `3a45066` (git49 wave204 fill10, 19:25:39Z, 14m38s before the
window) and the child of position 4 is `132342f` (git14 wave207 fill5b, 19:55:03Z, 14m13s after).
git37 bold; every allocated seat has a hub pair in this brief, so the window is not silently
truncated.

| Pos (G) | Seat | Row id | Commit (G) | Filed (D) | Age at commit (D) | LANDED note (B) | Offset (D) |
|---:|---|---|---|---|---|---|---:|
| 1 | git42 | t_2612121722237a94a0 | 19:40:17Z | 17:22:23Z | 8274 s | 19:43:24Z | 187 s |
| **2** | **git37 (audited)** | **t_261212172218cf4b9b** | **19:40:27Z** | **17:22:18Z** | **8289 s** | **19:43:27Z** | **180 s** |
| 3 | git40 | t_2612121700565062f1 | 19:40:41Z | 17:00:56Z | 9585 s | 19:43:31Z | 170 s |
| 4 | git36 | t_261212170054171d9d | 19:40:50Z | 17:00:54Z | 9596 s | 19:43:34Z | 164 s |

Derived wave numbers (recomputed this session with stdlib `datetime`): commit span 33 s
(19:40:17Z-19:40:50Z); note span 10 s (19:43:24Z-19:43:34Z); commit gaps 10, 14, 9 s; note gaps
3, 4, 3 s; offsets 187, 180, 170, 164 s — median 175 s, mean 175.25 s, range 23 s. The hub order
equals the commit order for all four pairs (measured). Filing ages 8274-9596 s (2h17m54s-
2h39m56s), a 1322 s (22m02s) spread across two cohorts: the fill17 cohort (17:22:1xZ) drained
first at positions 1-2 and the fill10 cohort (17:00:5xZ) at positions 3-4, so the younger cohort
landed first and the oldest row of the window landed last — the order carries no filing-age
information in the direction a priority rule would need, but here it does correlate with age
(youngest first). Every row in the window was more than 2 h 17 m old at its commit, so the wave is
a pure drain by the wave206 audit's own definition.

## The seat's four-wave line (wave218 read against its three predecessors)

Lags and bands for the earlier waves are carried by the seat's own landed artefacts (G at their
session, re-measured where this run re-checked them); the wave218 row is measured this session.

| Wave (landing clock) | git37 commit | git37 LANDED | git37 lag | Band | Commits | Commit span | Note span | Identity: last−first = note − commit |
|---|---|---|---|---|---|---|---|---|
| wave175 (11:42:44-11:44:47Z) | 11:40:21Z | 11:43:35Z | 194 s | 171-234 s | 23 alloc | 60 s | 123 s | +63 s ✔ (carried) |
| wave191 (14:27:44-14:28:28Z) | 14:25:22Z | 14:27:57Z | 155 s | 153-167 s | 14 | 52 s | 44 s | −8 s ✔ (carried) |
| wave206 (17:14:03-17:14:53Z) | 17:11:02Z | 17:14:31Z | 209 s | 184-244 s | 19 | 110 s | 50 s | −60 s ✔ (carried) |
| **wave218 (19:43:24-19:43:34Z)** | **19:40:27Z** | **19:43:27Z** | **180 s** | **164-187 s** | **4** | **33 s** | **10 s** | **−23 s ✔ (measured this run)** |

The identity holds on all four waves of this seat's line, including the smallest window yet
measured (n=4): the wave-order last lag minus the first equals the note span minus the commit span
exactly, and in wave218 the band's min and max are also its order first and last, so the band span
(23 s) is the identity's value.

## Findings

**F1 — Identity and squash equivalence are measured, not assumed (rows 5-9).** The landed sha
`1aba9aa` is on the HEAD line: its subject names seat git37 and row t_261212172218cf4b9b, its
parent is the previous wave commit (`5ac3093`, git42) and its child the next (`a55b956`, git40),
it is an ancestor of HEAD `6f0e39b`, it adds exactly one file (+205, the wave206 study), the blob
it carries is byte-identical to HEAD's, and the diff to HEAD for that path is empty. It is the
only commit in any ref touching that path and the only commit naming the row. No agent branch
survives and no commit anywhere carries a salvage message for this row, so — unlike
`studies/git12-wave208-landing-1212.md`, whose audited landing rested on a supervisor salvage
commit — `1aba9aa` is both the agent's own commit and the squash, and there is nothing to compare
it against; the verification rests on the eight checks in the squash table.

**F2 — The compression identity holds at n=4, and the band moved without the seat moving.** The
wave218 offsets are 187, 180, 170, 164 s: a falling ladder whose total fall (164−187 = −23 s)
equals the note span minus the commit span (10−33 = −23 s) exactly, with each step equal to its
note gap minus its commit gap (−7, −10, −6 s). Three generations of this seat's audits state the
same identity at n=23, n=14 and n=19; this run adds n=4, so the rule is now evidenced at four
window sizes. The seat's own lag fell 209 → 180 s and the band's floor fell 184 → 164 s in 2 h
43 m while the seat, the gate, the brief shape and the note route were unchanged: the movement is
the wave's cadence (a 33 s commit span against a 10 s note span), not a seat. A lag-threshold
alarm would have read the identical land as a 25 s improvement and the floor's 20 s fall as a
faster fleet.

**F3 — git37 sits 5 s above the median and mid-band, and the window is a two-cohort drain.** Position
2 of 4 on the commit clock, offset 180 s against the 175 s median and 175.25 s mean, 16 s above the
164 s floor and 7 s below the 187 s ceiling. Its age at commit (8289 s) is the second-youngest of
the four; the two cohorts are the fill17 rows (17:22:1xZ, ages 8274/8289 s) and the fill10 rows
(17:00:5xZ, ages 9585/9596 s), and the younger cohort drained first. Nothing in the wave's numbers
isolates this seat, which is the case where only a wave-level reading is honest.

**F4 — READY→LANDED stays a bound, (180 s, 8289 s], and the instrument defect is unchanged from
the last three audits.** No carrier holds the READY second for this row (no `.superleader/`, no
`.jsonl`, measured this run). `notes_of` still drops `at` (`burst/supervisor.py:102-106`) and
`_note_time` still keeps only the newest note time (`superleader/fleet_aging.py:215-238`), so even
a board export would give the newest note, not the READY. By code order the READY lies after the
row was filed and before the squash landed (`burst/supervisor.py:517-541`: pytest, then the SEEN
note, then the READY note only when the tests pass), giving the bound above; every seat in this
wave shares it. The claim/SEEN instants are equally absent, so the 8289 s filing→commit leg mixes
claim, claim-to-first-turn, build, check and queue wait with no carrier to split it.

**F5 — First-try on searched-negative evidence, with a real first-try (no salvage).** The brief
names no FIX round for any of its four seats; in-clone, exactly one commit names the row and
exactly one commit touches the artefact's path — no second attempt exists in-tree; the artefact
carries one STUDY note and no FIX text. Unlike the wave206 audit's row, no salvage commit and no
agent branch survive, so by `tests/test_verify_burst_results.py:128,179-180` (a salvage claim is
no claim) the landed commit is the agent's own HEAD: the landing's evidence is the artefact
itself. Caution recorded: the hub FIX-note stream is unpublished, so "no FIX was ever posted" is a
stronger claim than this file makes.

**F6 — The audited artefact's CHECK block reproduces every number it names and two prose claims it
does not.** Re-run from the landed tree at HEAD `6f0e39b` this session: the brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` returns 50 date-bearing lines (66 date occurrences)
against its recorded 50; the freshness tool exits 0 with no STALE line; the full suite returns
`5093 passed, 4 skipped, 312 xfailed` (91.01 s this run) against its recorded 5093/4/312. Two
claims in that same block do not reproduce. (a) "every dated source is 2026-12-12 against
reference 2026-12-12" — the tool's own summary line for that file is
`dated=22 oldest=2026-12-09 reference=2026-12-12`, so at least one counted date is three days
older than the prose allows; the cause is structural, not a typo in a source: the audited
artefact's Sources section carries a bullet whose text quotes another artefact's freshness summary
string, and the tool counts dates on every non-heading line inside the Sources section
(`tools/study_freshness_check.py:133-154`), so a quoted measurement string is counted as a dated
source. (b) "no method-class source is claimed" — that same Sources section carries two bullets
beginning `method:`, which the tool would classify as method class by the nearest-keyword rule
(`tools/study_freshness_check.py:50-62,75-76`). Neither defect breaks the check (exit 0, no STALE,
both dates are inside the 60-day tool limit and the method limit is two years), so the artefact
landed green and the defect is invisible to `land_gate.decide` by construction — the gate never
reads a note's CHECK text (grep for `CHECK` in `superleader/land_gate.py` returns zero matches).
The grade is therefore 4 of 6 claims reproduced, with the two failures both in prose that
describes its own check output rather than in the output itself.

**F7 — Three generations of this seat's artefacts re-measure clean on their numbers; the drift is
only in the prose.** Re-run this session on immutable landed blobs: wave175 (`bb9b4d0e`)
`grep -cE` = 57 lines and freshness `dated=17`, both matching its recorded values; wave191
(`8874000`) 59 lines / 67 occurrences and `dated=24`, both matching its recorded values; wave206
(`1aba9aa`) 50 lines and suite `5093/4/312`, matching (F6). The same suite line reproduces at a
HEAD seven commits past the wave206 audit's own HEAD, with the wall clock moving 86.09 s → 91.01 s
(+4.92 s) and the counts unmoved — the `N passed` line is a stable carrier across a 2 h 20 m
landing window, while the prose around it is not. An auditor can therefore trust this seat's
measured numbers and must not trust its CHECK prose without re-deriving it from the tool's literal
output line.

**F8 — The seat-zero cycle is 94.77% row service, and the service leg is still invisible.** The gap
between this seat's consecutive LANDED notes is 8936 s, decomposing exactly into 389 s
idle-at-probe + 78 s refill reaction + 8469 s service, with 8289 s of the service preceding the
commit and only 180 s after it. The fast legs repeat the two earlier zeroes on this line (the
wave206 audit measured 269 s LANDED→probe and 78 s probe→refill; this wave measured 134 s and
149 s), so refill is not the problem and does not need optimizing. A refill row whose service is
94.77% of its seat cycle cannot keep a seat open, and no gauge reads the two clocks that would
show it (row-id decode plus the LANDED note).

**F9 — The probe fell inside the lander's quiet gap, and OPEN=0 did not mean idle.** The window's
last commit is 19:40:50Z and its last hub note 19:43:34Z; the next landing anywhere in the tree is
`132342f` at 19:55:03Z — 853 s after the window tail and 38 s before the 19:55:41Z probe that
reported OPEN=0 at all four seats. Five further landings followed the probe inside 44 m 44 s
(`68470f1` 20:10:13Z, `e440654` 20:18:01Z, `0d7f0c1` 20:25:20Z, `f3f9d4b` 20:25:28Z, `6f0e39b`
20:40:25Z), so the drain was cadenced, not finished. A probe is a snapshot
inside a cadence: reading "OPEN=0 at four seats" as "the fleet went idle" at 19:55:41Z would have
been wrong by five landings.

**F10 — The other-open-rows cites are state at the freeze, and one of them has a visible shadow.**
The 20 BURST mirror-404 rows claimed with mirrors arriving and recovery pending, the HELP7-released
git13 row claimed with no SEEN and a lease expired 19:49:22Z, and scoped landed ≥954 are all
brief-stated at the 19:55:41Z freeze and none is re-measurable in this clone. The mirror-404 count
is the one cite with a comparator on this seat's line: the wave206 audit recorded 7 such rows at
its 17:21Z freeze, so the stuck-mirror backlog nearly tripled (7 → 20) across 2 h 34 m — a state
trend, not a measurement of any named row's health. In-clone, git13's only commit after the probe
is `68470f1` at 20:10:13Z naming row t_26121102215729bced (872 s after the probe, 1 h 20 m 51 s
after the lease expiry); if that is the HELP7-released row, it landed after its lease expired,
which would be a shadow of the S06 class — but the row id is not the one the brief names, so this
file records a candidate and refuses the identity.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the seat's wave206 audit and the wave208 comparator so scores stay
comparable across waves): comparability (compares like with like) 0.40, cost/risk 0.30 (5 =
cheapest to adopt today), measurability 0.30. Scores 1-5, justified by F1-F10.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Derive every CHECK-block claim from the command's literal output line, and keep quoted measurement strings out of a Sources section**: the audited artefact's numbers reproduce (50/66, exit 0, 5093/4/312) while two prose claims about its own check output do not (F6), and the cause is structural — the freshness tool counts dates on every non-heading line inside a Sources section, so a source bullet quoting another artefact's summary string is counted as a dated source and drags `oldest=` earlier than any real source. Measured here: `dated=22 oldest=2026-12-09` against the prose "every dated source is 2026-12-12", and two `method:` bullets against "no method-class source is claimed" | 5 | 5 | 5 | **5.00** |
| 2 | **Publish the wave's commit span, note span and order-lag span beside every offset, and never alarm a seat on a lag threshold**: the identity last−first = note − commit now holds at n=4, 14, 19 and 23 on one seat's line, and this seat's lag moved 194 → 155 → 209 → 180 s across four waves with bands 171-234 / 153-167 / 184-244 / 164-187 s and no seat-side change (F2, F3, the four-wave table). A threshold would have called the identical land a 25 s improvement | 5 | 4 | 5 | **4.70** |
| 3 | **Publish per-row service seconds (filed→LANDED) from clocks that already exist** — the row-id decode validated in-tree joined with the brief-stated LANDED note: 8469 s of service here, 94.77% of an 8936 s seat cycle, against refill legs of 134 s and 149 s. Carried forward from the wave206 audit's rank 2 and re-measured at this wave; a row that serves 2 h 21 m is invisible today because no gauge reads the two clocks that would show it (F8) | 5 | 4 | 5 | **4.70** |
| 4 | **Treat a leader probe as a snapshot inside a landing cadence, and print the cadence beside it**: this probe (19:55:41Z, OPEN=0 at four seats) sat 38 s after one landing and 44 m 44 s before five more, and the drain had been quiet 853 s before it (F9) | 4 | 5 | 4 | **4.40** |
| 5 | **Re-run a landed artefact's own named commands on every landing audit, at the current HEAD rather than the row's**: the numbers on this seat's line survive three generations and seven commits (57/17, 59-67/24, 50/66, 5093/4/312), so the audit is what separates a measured artefact from a placeholder one — and it must compare against the literal output, not the artefact's paraphrase of it (F6, F7) | 5 | 4 | 4 | **4.57** |
| 6 (REJECTED) | Rank seats by lag across waves and alarm on the band's floor — the same seat's lag fell 209 → 180 s and the floor 184 → 164 s with no change on the seat side; measurability 1 because the comparison the rule would make is exactly the one F2 falsifies | 2 | 5 | 1 | **2.80** |

**Winner: rule 1 (5.00).** DO THIS FIRST: make a study's CHECK block carry the commands' literal
output lines, and forbid dated text inside a Sources bullet — the audited artefact is the red
fixture: it lands green with 4 of 6 claims reproduced and two prose claims about its own check
output contradicted by the tool's own summary line and by its own Sources section, and the defect
is invisible to the land gate by construction.

Rule 2 owns the reading of the wave: 33 s of commit span against 10 s of note span predicts the
23 s fall that the four offsets show, so the band is arithmetic, not performance. Rule 3 prevents
the opposite error from F8: the refill legs are already sub-three-minute, so a fix aimed at them
would buy nothing while 94.77% of the cycle is service. Rules 4-5 keep the probe and the audit
honest. The rejected rule 6 is the failure mode this file exists to stop.

First executable step (rules 1+2, as their own builder rows — no code in this study row, which may
touch only its one studies file): for rule 1, add a checker that takes a study markdown file and a
re-run of its named commands and fails red when a CHECK-block sentence disagrees with the literal
output, or when a Sources-section line contains a date that is not the line's own source date —
its test fails red first on the audited artefact's block (expected hold on the "every dated source
is 2026-12-12" sentence and on the two `method:` bullets) and green on a block whose prose is
copied from the tool's output. For rule 2, extend the landing-events reader that already emits one
`row_done` per landed row (`superleader/landing_events.py`, `superleader/events.py`) with a wave
summary that groups `row_done` events into windows and publishes commit span, note span and the
order-lag identity per wave; its test asserts the identity on this wave's four shas and notes
(−23 s = 10 s − 33 s) and fails on a perturbed note second. Check:
`python3 -m pytest -q tests/test_landing_events.py` plus the full suite.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days of
the reference date; method-class within 2 years; proven calendar arithmetic (datetime subtraction)
is named here and not counted. No date other than a source's own date appears on a Sources line,
so the freshness tool's `oldest=` reports the oldest real source and this section's prose can be
checked against it directly.

- tool: 2026-12-12 — fill4b brief, this row t_26121219581061e07b (git37 allocation: subject row
  t_261212172218cf4b9b done 19:43:27Z; wave window 19:43:24Z-19:43:34Z; leader probe 19:55:41Z
  OPEN=0 at each of the four seats; other open rows: 20 mirror-404 BURST rows claimed with mirrors
  arriving, 1 HELP7-released git13 row claimed with no SEEN and a lease expired 19:49:22Z, scoped
  landed ≥954; "EXISTING: fleet studies/ through fill1e (cycle211)"), brief text read 2026-12-12
- tool: 2026-12-12 — subject commit `1aba9aa7f9e2a28acafe94509e34ec6e68ce6c31` (committer
  19:40:27Z, parent `5ac3093`, child `a55b956`, 1 file / 205 insertions, sole path commit, sole
  row-grep commit, blob `c95515b` identical to HEAD's, empty diff to HEAD, ancestor of HEAD, no
  surviving branch ref and no salvage commit) — `git show/log/diff/rev-list/rev-parse/for-each-ref`
  read 2026-12-12 (this repo at HEAD `6f0e39b`)
- tool: 2026-12-12 — the window's four committer stamps measured this session (`5ac3093`
  19:40:17Z .. `d1f2902` 19:40:50Z), the boundary commits `3a45066` (19:25:39Z) and `132342f`
  (19:55:03Z), and the five post-probe landings (`68470f1`, `e440654`, `0d7f0c1`, `f3f9d4b`,
  `6f0e39b`) — `git show -s --format=%cI` / `git log --first-parent` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git37 wave206 landing audit, 204 lines — metadata
  `:3-5`, STUDY note `:11-19`, evidence `:49-61`, squash table `:62-86`, wave table `:88-114`,
  findings `:116-134`, ranked lessons `:136-151`, sources `:153-170`, CHECK `:183-194`, handoff
  `:196-202`) — `studies/git37-wave206-landing-1212.md` (this repo, landed as `1aba9aa`, blob
  `c95515b`); its own CHECK claims re-run from the landed tree at this HEAD: grep 50 lines / 66
  occurrences, freshness exit 0 with no STALE line, suite `5093 passed, 4 skipped, 312 xfailed` —
  the three command claims reproduce, two prose claims do not (F6)
- tool: 2026-12-12 — the two earlier generations on this seat's line, re-run on their landed blobs:
  `studies/git37-wave191-landing-1212.md` (landed as `8874000`) grep 59 lines / 67 occurrences and
  freshness `dated=24`; `studies/git37-wave175-landing-1212.md` (landed as `bb9b4d0e`) grep 57
  lines and freshness `dated=17`; both sets match their own recorded values (F7)
- tool: 2026-12-12 — the full suite at HEAD `6f0e39b` with this file present:
  `5093 passed, 4 skipped, 312 xfailed in 91.01s`, exit 0 — `python3 -m pytest -q` (this repo)
- tool: 2026-12-12 — lander-mirror gate (`decide()`: newest READY, sha prefix-match, a SEEN between
  READYs, no later FIX; grep for `CHECK` in the file returns zero matches, so a note's CHECK text
  is never inspected) — `superleader/land_gate.py:110-159` (this repo)
- tool: 2026-12-12 — supervisor route for the note chain (salvage commit, then `pytest -q`, then the
  `SEEN: pytest on the branch:` note and the `READY <branch> <sha12>` note, both only when the
  tests pass) — `burst/supervisor.py:517-541` (this repo); the note-time defect (`notes_of` drops
  `at`) — `burst/supervisor.py:102-106`; the newest-note-only reducer —
  `superleader/fleet_aging.py:215-238` (this repo)
- tool: 2026-12-12 — the verifier's rule that a salvage claim is no claim —
  `tests/test_verify_burst_results.py:128,179-180` (this repo)
- tool: 2026-12-12 — row-id filing decode convention (first 12 digits, `YYMMDDHHMMSS` UTC) and
  "LANDED note = board LANDED timestamp (brief-supplied here)" —
  `tests/test_fill23_claim_to_land_1210.py:147-153` (this repo)
- tool: 2026-12-12 — freshness limits (60 d tool / 2 y method), the summary line format, and the
  rule that dates are counted on non-heading lines inside a `Sources` section and nowhere else —
  `tools/study_freshness_check.py:50-62,65-77,133-154` (this repo)
- tool: 2026-12-12 — the in-tree record that `tools/test_study_door.py` is absent from this clone
  and the embedded STUDY note is the FIRST-GO record —
  `tests/test_fill12_cohort_completion_1210.py:93` (this repo)
- method: 2026-12-12 — the cross-seat comparator whose artefact's READY block carried a placeholder
  and two counts a re-run contradicted, and whose 17:43Z wave drew six landings 2 h 00 m before
  this one — `studies/git12-wave208-landing-1212.md` (this repo)
- method: 2026-12-12 — calendar arithmetic for every duration above: stdlib `datetime` subtraction
  over measured committer stamps and brief hub notes (proven math, named, not counted)

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY instants, F4's (180 s, 8289 s] bound
  should be replaced with the measured leg and F8's open split between queue wait and build
  closes; F1, F2, F3, F5, F6, F7, F9 and F10 do not depend on it.
- If committer timestamps are shown to be preserved original branch-commit times (replayed with
  dates intact), the parent chain — not the times — is the lander evidence; the filing ages are
  unchanged because they are row-id decodes, but the 8289 s filing→commit leg and the 33 s commit
  span would be recomputed against agent-branch commits, which are not in this clone. F1 and F5
  (tree/blob/path/count evidence) are unaffected.
- If the wave's hub notes are shown to be back-stamped at drain completion rather than flipped per
  row, F2's falling ladder would be a single drain clock rather than a cadence structure — but the
  identity (10 s note span − 33 s commit span = −23 s = last lag − first lag) and the order
  agreement (4/4) would hold either way, and rule 2's reading survives.
- If a FIX round for this row is later found, it would appear as a second commit naming
  t_261212172218cf4b9b — F1/F5's count of one landed commit with no branch and no salvage commit
  would be refuted and first-try would weaken.
- If `tools/study_freshness_check.py` is changed to count only a bullet's leading date rather than
  every date on a Sources line, F6's (a) narrows from a counting rule to a wording defect: the
  artefact's prose would still be wrong on its own printed evidence, and rule 1's first executable
  step would move from "keep dated text out of Sources bullets" to "derive the prose from the
  output line" alone.
- If the audited artefact's Sources section is later amended (a second commit touching that path),
  the 50/66 grep count and the freshness summary behind F6 are recomputed on the new blob; F7's
  three-generation re-run is unaffected because it reads other paths.
- If git13's HELP7-released row is later identified, F10's candidate (`68470f1`, 872 s after the
  probe) becomes a measured shadow and the 7 → 20 mirror-404 trend gains a second state cite;
  nothing else here depends on it.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a later freeze
  supersedes the B cells and every derived value here is then recomputed, not patched.
- The audited row's payload is a study row, not a code change; if a later audit lands a second copy
  of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git37-wave218-landing-1212.md` -> exit 0, count on the READY line below (≥5 required);
  the date occurrences are on the evidence, freeze, wave, four-wave and source tables.
- Red-first proof (Done-when 0 discipline): the same command on this path before the file existed
  exited 2 with no file to read; the stand-down probes (`git log --all -- <path>` and
  `git log --all --grep=git37-wave218`) were both empty at build start, and the three sibling
  fill4b slugs were absent at the same probe.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave218-landing-1212.md` ->
  exit 0, no STALE line; every dated source above is 2026-12-12 against reference 2026-12-12,
  inside the 60 d tool limit; the two method-class bullets are 2026-12-12, inside the 2 y limit.
  No quoted measurement string is placed on a Sources line, so the tool's `oldest=` is this
  file's own oldest real source and the "every dated source is 2026-12-12" prose in that section is
  checkable against it directly — the F6 defect is not reproduced here.
- Re-runs of the audited artefact's own CHECK (F6): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git37-wave206-landing-1212.md` -> 50 lines / 66 occurrences against its recorded 50;
  `python3 tools/study_freshness_check.py studies/git37-wave206-landing-1212.md` -> exit 0, no
  STALE line, its summary line reporting an oldest date of 2026-12-09 where its prose says "every
  dated source is 2026-12-12", and its Sources section carrying two `method:` bullets where its
  prose says "no method-class source is claimed"; `python3 -m pytest -q` ->
  `5093 passed, 4 skipped, 312 xfailed in 91.01s`, exit 0, matching its recorded counts.
- Three-generation re-run (F7): wave175 blob `bb9b4d0e` grep 57 lines / freshness `dated=17`
  (recorded 57 / 17); wave191 blob `8874000` grep 59 lines / 67 occurrences / freshness `dated=24`
  (recorded 59 / 24); all match.
- Full suite: `python3 -m pytest -q` -> exit 0, `5093 passed, 4 skipped, 312 xfailed in 91.01s
  (0:01:31)` (checker sub-agent, 2026-12-12, at HEAD `6f0e39b` with this file present).
- Squash checks: full sha `1aba9aa7f9e2a28acafe94509e34ec6e68ce6c31`, parent
  `5ac309350f3811bf422bbd15b40055eee111ccf4`, child
  `a55b95679db4f38fd71e6f69166ab63158a5617e`, 1 file / 205 insertions, sole path commit, sole
  row-grep commit, blob `c95515bc023d80fd00ec4bf17c2cefcd66ccee4b` identical to HEAD's,
  `git diff 1aba9aa HEAD -- studies/git37-wave206-landing-1212.md` = 0 bytes, ancestor of HEAD.
- Derived-number audit (stdlib, this run): offsets 187/180/170/164 s, median 175 s, mean 175.25 s,
  range 23 s; commit span 33 s; note span 10 s; gaps 10/14/9 s and 3/4/3 s; ladder steps
  −7/−10/−6 s; identity 10−33 = −23 = 164−187 ✔; ages 8274/8289/9585/9596 s, spread 1322 s;
  filing→commit 8289 s; commit→LANDED 180 s; READY→LANDED bound (180, 8289]; LANDED→probe 134 s;
  probe→refill 149 s; service 8469 s; cycle 389+78+8469 = 8936 s, service share 94.77%; window
  boundaries 878 s before the head and 853 s after the tail; five post-probe landings inside
  2684 s. All match the tables above.
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing harness edit, a
  path `.gitignore` lists, not staged and not committed by this row) and
  `?? studies/git37-wave218-landing-1212.md` (this file, only addition). After this row's commits,
  the branch diff vs base lists exactly one path, this file.
- Secret scan: `grep -nEi '(api[_-]?key|token|password|secret|bearer)'
  studies/git37-wave218-landing-1212.md` returns two matching lines and exit 0 — both are this
  bullet quoting the command itself and describing the scan, audit text lines carrying no
  credential; filtered out with `grep -v 'Secret scan'` the same scan returns no matches and exits
  1, so the recorded claim stays reproducible against the committed file (checker sub-agent,
  2026-12-12, which measured two matches where a first draft of this bullet said one — the same
  prose-versus-output defect F6 grades in the audited artefact, caught here by the re-run).

## Row handoff (for this row's READY note: branch/sha + CHECK output, nothing invented)

- Branch: `burst/t_26121219581061e07b` (this worktree's branch, never pushed by this row).
- Commit: this row creates exactly one commit on that branch, adding this file as a single-file
  addition — the same shape as the three prior generations on this seat's line. Its sha is read at
  READY time from `git log -1 --format=%h` and written on the row's READY note, never inside this
  file, so the file can never carry a stale self-sha. The branch tip before it was `6f0e39b` at
  2026-12-12T20:40:25Z.
- CHECK output: the CHECK section above, measured on 2026-12-12 — brief CHECK count on the RESULT
  line (≥5 required), freshness exit 0 with no STALE line and no dated text on Sources lines,
  full suite `5093 passed, 4 skipped, 312 xfailed in 91.01s (0:01:31)`.
- Worktree: only this one file added; the pre-existing `opencode.json` harness edit is not staged
  and not part of this row.

## FILES

- studies/git37-wave218-landing-1212.md (new; only file changed on this branch)