# git15 wave216b landing meta-audit: the seat's own landing-audit study landed mid-wave — READY priced as a 19 m 55 s bound, lag band 199–212 s, refill 250 s after the flip

Slug: `studies/git15-wave216b-landing-1212.md` · Study date: 2026-12-12 · Seat: git15
This row: `t_2612121932589eb2a9` (SL-GOAL fill6, cycle216b replacement; filed
2026-12-12T19:32:58Z by row-id decode). Subject row: `t_261212170344b2bd53`
(SL-GOAL fill5, cycle-204b replacement; done 2026-12-12T19:28:48Z per this
brief), which delivered `studies/git15-wave204b-landing-1212.md` and landed as
squash `e3e8f9f` (committer 2026-12-12T19:25:26Z).

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before
the study date); method sources after 2024-12-12 (2 years); proven math flagged
any age and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: `studies/git15-wave216b-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit and not row work (in-tree
precedent `studies/git12-zero-recovery-landing-1212.md:13-17` and the subject
study's own scope note); it is neither committed nor reverted here. This row's
commits add the study file by explicit path, never `git add -A`. After this
row's commits the branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `find`/`ls tools/` show only `study_freshness_check.py`, the same gap the git22/git23/git12/subject-row precedents ride)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own landing-audit study (row `t_261212170344b2bd53`, file
  `studies/git15-wave204b-landing-1212.md`) land in the 2026-12-12T19:25Z
  burst; what is its note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at) with per-leg clock tiers; how long was READY->LANDED when the branch
  is pruned (bound, never an invented point); what did commit->flip cost across
  the six-row cohort this brief names; was the row first-try or did it take FIX
  rounds; and what fleet lesson ranks first. Done-when: evidence table with row
  ids + timestamps + the LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave216b-landing-1212.md`
  >= 5; `git status` shows only this file added by this row; READY note with
  branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), the
  row-id decode, the two-clock wave audit, the squash-equivalence check and the
  ranked-conclusion form come from the same-seat landed predecessor
  `studies/git15-wave204b-landing-1212.md` (2026-12-12, commit `e3e8f9f` — the
  very artifact this row audits) and from the fill21 meta-audit
  `studies/git12-zero-recovery-landing-1212.md` (2026-12-12, commit `3f45433`,
  owns the 177–182 s lag band, the two-clock rule and the event-triggered-refill
  winner). No prior study owns this slug or the 19:25Z wave:
  `test -e studies/git15-wave216b-landing-1212.md` failed and
  `git log --all -- studies/git15-wave216b-landing-1212.md` = 0 commits,
  measured before the first edit, so no sibling landing stands this row down.
- **DATA (measured 2026-12-12 on this worktree, branch
  `burst/t_2612121932589eb2a9`, before any edit):** the landed squash
  `e3e8f9f1239c73f417a53ed273d8830ead3836b8` — author and committer the lander
  identity, committer 2026-12-12T19:25:26Z (stored `-05:00`, converted), parent
  `d90e916`, 1 file, 476 insertions, blob
  `4f4b8cb04f7825700209fa3a52b1046ab08bad28` identical at `e3e8f9f` and at HEAD
  (`git rev-parse` vs `git hash-object` this session); exactly one commit in all
  refs named row `t_261212170344b2bd53` at that pre-edit measurement (this row's
  own study commit later names the id in its subject too — a cross-reference,
  not a second delivery); no ref names the row's branch; the
  19:25Z first-parent burst is 15 commits 19:25:07Z–19:25:39Z (32 s), all
  lander-authored, parented by `029d793` (19:10:38Z); the subject study's own
  wall freeze 2026-12-12T19:05:31Z at HEAD `1e04f00` (committer 18:40:28Z) is
  re-verified here — the object exists and is an ancestor of this HEAD. Brief
  clocks (label B): the six done seconds 19:28:43Z–19:29:07Z, the wave
  attribution, the leader recount, the scoped-landed total. Row-id instants are
  decoded (label D): this row 19:32:58Z, subject row 17:03:44Z (its own header
  carries the same decode, so the pattern is confirmed in-tree). Hub-side
  claim/SEEN/FIX seconds and the READY instant are NIC: `.superleader/` is
  gitignored (`.gitignore:8`) and no board artefact exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines for the brief's two conditionals;
  (2) replay the landed commit and the 15-commit burst segment; (3) grade every
  chain leg M/B/D/S/NIC, READY leg as a bound with named anchors; (4) build the
  six-row two-clock table and the burst composition; (5) price the refill leg
  flip->this-row; (6) verify squash equivalence mechanically; (7) ranked
  conclusion reusing the predecessor criteria, winner first, with a first
  executable step and a measurable check; (8) checker sub-agent re-runs the
  brief CHECK, the freshness tool and the full suite. No code is written on
  this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 commits touch the slug; (2) evidence table carries the subject row id, a
  tier per timestamp and the LANDED sha `e3e8f9f` with blob identity at HEAD;
  (3) the full chain graded with the READY leg priced as a bound (interval width
  1195 s), never a point, absent seconds named not filled; (4) six-row wave
  table on two clocks with the lag band 199–212 s and the 15-commit burst
  composition; (5) first-try verdict as a bounded negative with the pruned-
  branch caveat; (6) squash equivalence verified mechanically; (7) >=5 dated
  sources inside thresholds, freshness exit 0; (8) ranked conclusion with the
  winner first plus first executable step and measurable check; (9) `git
  status` shows only this one studies file added by this row; (10) full
  `python3 -m pytest -q` green with its last line recorded and the READY note
  carrying branch/sha + CHECK output.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

- **Done-when 0 (stand-down):** checked 2026-12-12 on this base before the first
  edit: `test -e studies/git15-wave216b-landing-1212.md` -> absent (exit 1);
  `git log --all --format=%H -- studies/git15-wave216b-landing-1212.md | wc -l`
  -> 0; `ls studies/ | grep -c wave216b` -> 0. No sibling row landed this slug
  first, so nothing stands this row down.
- **DECIDED: mirror-404 conditional — not applicable, proceed.** This brief says
  "BURST rows: mirror-404 claimed-stuck — if your brief shows the same, wait for
  BRIEF-MIRROR". My brief does not report my subject row as mirror-404 or
  claimed-stuck: it allocates row `t_261212170344b2bd53` as `done 19:28:48Z` and
  the landed commit `e3e8f9f` exists in-clone. The mirror-404 pool is context
  about other rows (the subject study's fill5 brief carried the same context,
  E13), so no wait and no rebuild is warranted.
- **DECIDED: HELP7-released rows — evidence only, as briefed.** git13's
  claimed-no-SEEN note and the other landed rows are read as context for the
  pickup wait; this study never touches their state and no finding rests on
  them.

## Question

The subject row `t_261212170344b2bd53` was itself an audit: it audited the
landing of git15's fill2 row `t_261212122248f710d1` in the 16:58Z wave
(`studies/git15-wave204b-landing-1212.md`). Its own landing then closed the
loop: it filed 2026-12-12T17:03:44Z (row-id decode), its study file frozen at
19:05:31Z against HEAD `1e04f00`, the burst_lander squashed it as `e3e8f9f`
at 19:25:26Z (position 9 of a 15-commit burst), the board flipped it done at
19:28:48Z, and the seat re-zeroed — this fill6 row is the refill and the audit
of that landing. The question, in one line: **by what chain did the seat's own
landing-audit study land, what does its READY->LANDED leg cost when the branch
is pruned, what did commit->flip cost across the six-row cohort, was the landing
first-try, and what fleet rule ranks first for the next wave?**

## Evidence boundary (read before the tables)

- **M (measured in git/code this run, 2026-12-12):** the landed commit
  `e3e8f9f1239c73f417a53ed273d8830ead3836b8` (identity, author/committer,
  committer second, parent, stat, blob, ancestor-of-HEAD); exactly one commit
  in all refs names row `t_261212170344b2bd53` (measured over all refs before this row's own
  commits; this row's study commit also names that row id in its subject — a
  cross-reference, not a second delivery — so a post-hoc grep now reads 2 with
  exactly one committing commit); no ref names the row's branch
  (`git for-each-ref | grep -c <row>` -> 0); the 15-commit first-parent burst
  and its parent `029d793`; `1e04f00` exists and is an ancestor of HEAD; all
  arithmetic (stdlib `datetime`, this session).
- **B (brief/hub-stated, 2026-12-12):** the six done seconds 19:28:43Z–19:29:07Z
  (git16 first flip, git19 last), the wave attribution that zeroed the six
  seats, the "leader recount 19:24Z-class probe during filing: OPEN=0 each",
  the BURST mirror-404 / HELP7-released / scoped-landed >=948 context. No board
  artefact in the clone carries them.
- **S (measured by the subject study at its own freeze, 2026-12-12):** the
  study's wall freeze 19:05:31Z at HEAD `1e04f00`, its READY line naming only
  the branch, and its recorded CHECK outputs (grep count 51; freshness
  dated=11 oldest=2026-12-09; suite 5093 passed / 4 skipped / 312 xfailed).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits,
  YYMMDDHHMMSS UTC; method file `tests/test_fill23_claim_to_land_1210.py`,
  2026-12-11); all lags, spans and interval widths computed here from the
  labelled endpoints.
- **NIC (not in clone; absence reported, never filled):** the READY instant and
  sha (the subject study's READY line names only the branch; the sha is
  hub-side per the supervisor push), the claim/SEEN/FIX note seconds, the
  seat-authored branch commit object (pruned), the other nine rows' flip
  seconds (so the wave's full flip window is unknown), and the probe's exact
  instant and predicate.

## Evidence table — git15 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row filed: `t_261212170344b2bd53` (id-stamped) | 2026-12-12T17:03:44Z | 0 (filed) | D: row id; the subject study's own header carries the same decode |
| E2 | Study work window: the subject file's own wall freeze, at HEAD `1e04f00` (committer 18:40:28Z, exists in-clone, ancestor of this HEAD) | 2026-12-12T19:05:31Z | 7307 s (2 h 01 m 47 s) after E1 | S: `studies/git15-wave204b-landing-1212.md:22-24`; M: `git log 1e04f00` this run |
| E3 | READY note: `READY burst/t_261212170344b2bd53` — branch named, sha left to the supervisor push record, no instant | instant NIC; bounded to (E2, E4) | width 1195 s (19 m 55 s) | S: `studies/git15-wave204b-landing-1212.md:473-476`; M-negative: no ref names the row, no commit but the squash names it |
| E4 | Squash commit on main: `e3e8f9f` — `SL-GOAL study git15-wave204b-landing-1212 [fill5] (burst agent git15, row t_261212170344b2bd53)`, lander-authored, parent `d90e916`, 1 file, 476 insertions | 2026-12-12T19:25:26Z | 8502 s (2 h 21 m 42 s) after E1; 1195 s after E2 (bound ceiling) | G: `git show`/`git log` `e3e8f9f` this session |
| E5 | Landed payload persistence: blob `4f4b8cb0…` identical at `e3e8f9f` and at HEAD | — | 0 drift | M: `git rev-parse` vs `git hash-object` this session |
| E6 | Board LANDED flip (done) for the row | 2026-12-12T19:28:48Z | 202 s (3 m 22 s) after E4; 8704 s (2 h 25 m 04 s) after E1 | B: this row's brief, git15 allocation line |
| E7 | Wave flip span over the six allocated rows: git16 19:28:43Z (first) … git19 19:29:07Z (last) | 2026-12-12T19:28:43Z–19:29:07Z | 24 s across six flips | B: this row's brief |
| E8 | This fill6 refill row filed: `t_2612121932589eb2a9` (id-stamped) | 2026-12-12T19:32:58Z | 250 s (4 m 10 s) after E6; 231 s after the wave's last flip; 8954 s (2 h 29 m 14 s) after E1 | D: this row id; deltas vs B clocks |

Chain reading: E1 -> E3 -> E4 is the READY->squash leg — bounded, not exact
(E3). E4 -> E6 is the lander-commit-to-board-flip leg, 202 s for this row.
E6 -> E8 is the flip->refill leg, 250 s. The seat-authored branch commit is
absent (E3, M-negative), so the landed artifact is the lander's re-commit, the
same shape the subject study recorded for its own subject (its F4/E5).

## Cohort table — the six allocated rows on two clocks (git M vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, stored `-05:00`); board times are the brief's done seconds (B).
Lag = board minus git, derived per row. Positions are inside the full 15-commit
burst (M).

| # | Seat | Row id | Squash (M, UTC) | Board done (B) | Lag s (derived) | Burst position (of 15) |
|---|---|---|---|---|---|---|
| 1 | git16 | t_26121217034661d562 | 2026-12-12T19:25:24Z | 2026-12-12T19:28:43Z | 199 | 8 (first flip of the six) |
| 2 | git15 | t_261212170344b2bd53 | 2026-12-12T19:25:26Z | 2026-12-12T19:28:48Z | 202 | 9 |
| 3 | git20 | t_26121217034934ff8b | 2026-12-12T19:25:28Z | 2026-12-12T19:28:54Z | 206 | 10 |
| 4 | git17 | t_261212172205fd7e2b | 2026-12-12T19:25:30Z | 2026-12-12T19:28:58Z | 208 | 11 |
| 5 | git18 | t_2612121722071f9350 | 2026-12-12T19:25:33Z | 2026-12-12T19:29:02Z | 209 | 12 |
| 6 | git19 | t_2612121703477c67a5 | 2026-12-12T19:25:35Z | 2026-12-12T19:29:07Z | 212 | 13 (last flip of the six) |

Wave arithmetic, derived this session: lag band 199–212 s over n=6 (mean
206.0 s, median 207 s), rising monotonically with wave position; commit span
across the six 11 s (19:25:24Z–19:25:35Z) vs flip span 24 s (19:28:43Z–
19:29:07Z), a 2.2x flip dilation; commit order equals flip order 6/6, no
inversions. The full burst is 15 lander-authored first-parent commits,
19:25:07Z–19:25:39Z (32 s), parented by `029d793` (19:10:38Z), composed of 8
fill17 + 4 fill5 + 3 fill10 rows; the six brief rows are its contiguous middle
block (positions 8–13). The other nine rows' flip seconds are NIC (not in this
brief), so the wave's full flip window is not claimed here.

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave204b-landing-1212.md:1,45-113,137-190,367-395,409-471`
   (2026-12-12, commit `e3e8f9f`) — the subject row's landed artifact, the audit
   target itself: owns the subject's chain grading, the 729 s READY->LANDED
   point, the five-row wave table (lags 200/196/179/177/173 s), the READY-sha
   transition rule and the release-in-the-pulse winner. This row audits its
   landing; it does not re-derive its findings.
2. `studies/git12-zero-recovery-landing-1212.md:1,125-179,282-345`
   (2026-12-12, commit `3f45433`) — fill21 meta-audit: owns the 23-row wave, the
   177–182 s lag band, the two-clock discipline, the flip->probe 430 s and
   flip->row 455 s baselines, and the independently scored winner (option A,
   event-triggered refill, 4.70). Consumed as the comparable band and the
   cross-cycle check on my winner.
3. `studies/git10-wave192-landing-1212.md:200,206-210,260-266` (2026-12-12) —
   the sibling that measured the subject's subject commit `0d1fa05` at
   16:44:52Z and its branch ref at 16:54:46Z; owns the pruned-object precedent
   this row re-applies to `e3e8f9f`'s own branch.
4. `studies/git19-wave192-landing-1212.md:141,244` (2026-12-12) — cycle-192
   requeue context for the same seat (leased row, pulse re-offer); the pickup
   wait the subject study priced. Cited as the predecessor's context only.
5. `burst/supervisor.py:86-94,184-216,398-401,520-528,804-818` (last touch
   `d5cdeba`, 2026-12-12) — BURST rc 125/rc 1 semantics, the note-only board
   surface, and the landed RELEASE/RE-DISPATCH reopen that partially implements
   the subject study's winner.
6. `superleader/land_gate.py:43-159` (last touch `2bc5454`, 2026-12-09) — READY
   form, SEEN-before-READY ordering, READY-sha vs branch-head rule.
7. `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) —
   the row-id decode used for every D clock.
8. `tools/study_freshness_check.py:4-8,73-96` (last touch `1a4a4c6`, 2026-12-10) —
   the 60 d / 2 y source rule applied to this file.

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Interval subtraction on one named clock: every delta in this file is a
  stdlib `datetime` subtraction between two endpoints that carry labelled
  clocks; no delta mixes clocks silently.
- Censor bound: a leg whose interior instants are absent is reported as an
  upper/lower bound with its anchors named (applied to the READY leg, E3), never
  as a point.
- Order test: concordance between two total orders (commit order vs flip order)
  paired by row id; the absence of inversions is the test's pass condition.
- Mean = sum / n; median = middle order statistic. Applied to the six lags
  (mean 206.0 s, median 207 s).
- Little's law (Little, 1961): depth = throughput x wait. A seat freed by a
  landing with refill work waiting is idle capacity beside queued work; the
  flip->refill leg (E6->E8, 250 s) is this cycle's measurement of the violation.
- Work-conserving discipline (Erlang, 1917/1948): a free seat with work queued
  stays busy; the return time after the free event is the quantity the ranked
  option A attacks.

## Findings

F1. **The audit recursion closed a full two-generation loop at one seat.** The
subject row audited the 16:58Z wave that landed git15's fill2 row
(`t_261212122248f710d1`, squash 16:55:13Z, flip 16:58:33Z, per the landed
file's E5-E6). Its own landing (E4/E6, position 9 of the burst) then removed
the seat's last open row, the wave re-zeroed git15 beside its five siblings
(seat list: brief intent, B), and this row (E8) audits exactly that landing.
The fill21 study measured this shape at cohort scale (23 lands in 55 s zeroed
21 seats); here it recurs with a named two-generation chain and a 250 s
refill. Landing waves manufacture the zeros that the next fill audits — and the
audit wave is itself landed by a landing wave. Structural, not a defect.

F2. **The READY leg is a bound this cycle, 19 m 55 s wide — and the width is
the finding, not the endpoint.** No READY instant is relayed in this brief and
none is recorded in the landed file: its READY line names only the branch and
defers the sha to the supervisor push record (E3, S). The anchors are the
study's own wall freeze 19:05:31Z (S, re-verified: HEAD `1e04f00` exists and
is an ancestor) and the squash 19:25:26Z (M): freeze < READY < squash, so
READY->squash <= 1195 s and READY->flip <= 1397 s (23 m 17 s). The seat commit
object is absent (M-negative: no ref names the row; exactly one commit delivers
the row's work in all refs, the squash — the count caveat is named in the
boundary), so the interior is NIC. A point READY->LANDED number for
this row cannot be stated from this clone — the predecessor could (729 s) only
because its brief relayed the READY second. Any audit of a pruned row must
price the leg as an interval.

F3. **The commit->flip lag band moved up ~20–30 s and became depth-dependent.**
This wave: 199–212 s over the six (mean 206.0), rising monotonically with
position (+13 s from git16 to git19), with a 2.2x flip dilation (11 s of
commits -> 24 s of flips) and concordant order 6/6. The fill21 wave at
01:42Z was a flat 177–182 s band over n=23; the subject study's own 16:58Z
wave fell 200->173 s over its five. Three waves, three different shapes: the
lag is a lander queue-depth reading, never a constant and never a seat
property; a band move is a queue change to investigate, and quoting a "~180 s"
fixed offset across waves would underprice this wave (its mean sits 26.5 s
above the fill21 band midpoint 179.5 s, its slowest row 35 s above that band's
floor) and the next one.

F4. **First-try at the delivery layer, caveat named.** Exactly one commit in
all refs delivers the row's work (M): the lander's squash, 1 file, 476
insertions, blob identical to HEAD (E5); the landed file records its own green
delivery (grep
51, freshness exit 0, suite 5093 passed / 4 skipped / 312 xfailed, S); no FIX
note for this row appears in this brief or anywhere in-clone (B-negative +
M-negative), and the brief's conditional context (mirror-404, HELP7-released,
git13 claimed-no-SEEN) names other rows only. So: first-try
(evidence-available). Caveat: the branch object is pruned (F2), so a
branch-internal FIX round that lived and died before the READY cannot be
excluded from this clone.

F5. **Squash equivalence verified mechanically.** The landed payload the board's
flip points at (`4f4b8cb0…`) is byte-identical at `e3e8f9f` and at HEAD
(`git rev-parse e3e8f9f:<path>` = `git hash-object <path>`, this session), and
the subject's subject carries its row id in the squash subject. Per the
subject study's own rule (its F4) and the done-taxonomy, the landed sha is the
main-side sha after landing and differs from the READY sha — the normal squash
case, verified here rather than assumed.

F6. **The refill leg beat the cadence baseline, but its trigger is unstamped —
and the probe cannot be the evidence the brief's intent needs.** flip 19:28:48Z
-> this row's id 19:32:58Z = 250 s (B->D), against fill21's flip->probe 430 s
and flip->row 455 s baselines: the event-shaped path already rides ~205 s
faster than the probe-cadence shape. What is missing is the trigger stamp: my
brief's "leader recount 19:24Z-class probe during filing" cannot be a settled
instant — a 19:24Z-class stamp precedes the wave's first squash commit
(19:25:07Z, M) by up to ~67 s and every flip by minutes, so a literally-19:24Z
recount cannot be the confirmation of zeros this wave caused (at fill21 the
probe ran *after* its wave, 01:49:57Z vs 01:42:24Z-01:43:19Z); and under the
false-zero vocabulary a seat whose only row is claimed-and-being-worked reads
OPEN=0 before its landing too. The zero counts stay B-relayed and no finding
rests on them; the 250 s leg is measured on labelled clocks.

F7. **The fleet closes the study -> winner -> code loop the same day, so the
winner's cost is already falling.** The subject study's ranked winner
(release a row whose newest seat note is a BURST no-change, in the lead's
pulse) has a partial implementation in-tree: `d5cdeba` (2026-12-12,
`burst/supervisor.py` +47/-7) makes a RELEASE or RE-DISPATCH note from anyone
but the seat reopen a row, motivated by a measured 3 h unworked wait after a
14:07Z release (run 48994880487). My ranked option A below inherits that path:
the landing event already exists on main, and the release-note mechanism now
exists in the pulse's vocabulary.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best), named for the landing layer this
audit measures: **CUT** — removes the dominant measured wait at the next wave;
**EVID** — decidable from the clocks and files above; **COST** — cheap to adopt
(5 = mechanism already present); **CHECK** — verifiable at the next freeze.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Refill on the landing event, not on the next probe:** the LANDED note or the squash commit starts the same-cycle recount and refill for the freed seat, and the refill note stamps its trigger | 5 | 4 | 5 | 5 | **19** |
| 2 | B. **Price the READY leg as a bounded interval with named anchors whenever the branch is pruned:** freeze <= READY <= squash, width reported, never a point | 1 | 5 | 5 | 5 | **16** |
| 3 | C. **Track the commit->flip lag band per wave as a lander-queue metric:** report the band and its trend; a move outside the previous band is a queue change, never a seat property | 1 | 5 | 4 | 4 | **14** |
| 4 | D. REJECTED: re-derive the seat zero counts, or replay a landed wave in a test to "prove" the zeros — the audit never depends on the B-class probe (F6) and a replay proves nothing about the next wave | 1 | 2 | 2 | 2 | **7** |

Arithmetic, checked: A = 5+4+5+5 = 19; B = 1+5+5+5 = 16; C = 1+5+4+4 = 14;
D = 1+2+2+2 = 7.

**Winner: A.** The measured waits this cycle are the flip->refill leg
(E6->E8, 250 s) and the probe cadence that shaped fill21's 430 s/455 s legs
(prior work 2); the event-shaped filing already rides ~205 s faster (F6), and
F7 shows the supporting release-note mechanism landed the same day, so the
adoption cost is a stamp, not a subsystem. EVID is 4, not 5, precisely because
the trigger is unstamped (F6) — which is the same gap A's check closes. B
ranks second: it cuts no wait, but F2 shows its absence produces a 19 m 55 s
blind leg, and the rule is a habit. C is the reading rule that keeps the lag
honest across waves (F3). D is refuted by F4/F5/F6.

Cross-cycle check: this winner is the same option the fill21 audit scored first
independently (option A, 4.70 on its D1–D5 criteria, prior work 2) — two
cycles, two criteria sets, one conclusion.

### Winner recipe (lead practice; first step first)

1. **Trigger on the landing, same cycle.** A LANDED note — or the squash commit
   visible on main ~202 s earlier this wave (F3) — starts that seat's recount
   and refill; do not wait for the next probe. This removes the flip->refill
   leg (250 s measured; 430 s/455 s at fill21; up to 1168 min in the
   predecessor's endpoints, prior work 2).
2. **Stamp the trigger on the refill note** (the F6 gap): which LANDED
   note/squash sha and second caused this filing, plus the recount clock.
3. **Recount before filing**, wide predicate, deduped, clock-stamped (prior
   work 2): a seat recounting >0 is not filed to; a claimed-only seat is not a
   false zero (git22 caution via prior work 2).
4. **Price the READY leg as a bound when the branch is pruned** (F2/B): name the
   anchors; never merge clocks in one latency number.
5. **Report the lag band per wave** (F3/C): board flip minus squash commit, with
   its trend, never a fixed offset.

### First executable step (next landing, no new code)

At the next LANDED note the lead posts, in the same cycle: (1) the trigger
(squash sha/at and LANDED-note at) on the refill note, (2) the freed seat's
recount (wide predicate, deduped, stamped), (3) the refill row id and both
clocks for the landing. Red/green: a refill filed with no trigger stamp, filed
to a seat recounting >0, or a latency claim mixing git and board clocks fails
by its own stamps.

### Measurable check (next wave)

- Flip->refill latency per seat with the trigger named, against this cycle's
  250 s baseline (E6->E8); under A it is bounded by one cycle, not by probe
  cadence.
- READY leg reported as an interval with anchors on every pruned-branch audit;
  an interval width over this cycle's 1195 s ceiling is reported as a lander
  queue change (F2/F3 read together).
- Two-clock lag band re-audited: a band outside this cycle's 199–212 s, or a
  span differing between clocks by more than the intra-wave lag growth (13 s
  here), is reported as a lander change, not hidden.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill6 brief — six done seconds 19:28:43Z–19:29:07Z, wave attribution, 19:24Z-class recount, allocation, context rows | 2026-12-12 | row `t_2612121932589eb2a9` brief | tool (60 d) | E6/E7; every B cell; the question itself |
| S2 | Landed commit replay in-clone (identity, author/committer, committer second, parent, stat, blob, ancestor, row-id grep, ref absence) | 2026-12-12 | `e3e8f9f1239c73f417a53ed273d8830ead3836b8` (`git show`/`rev-parse`/`hash-object`/`for-each-ref` this run) | tool (60 d) | E3/E4/E5; F2/F4/F5 |
| S3 | The subject row's landed artifact — the audit this row audits: freeze 19:05:31Z at HEAD `1e04f00`, READY line, its own CHECK outputs | 2026-12-12 | `studies/git15-wave204b-landing-1212.md` at `e3e8f9f` | tool (60 d) | E2/E3; F2; S tier |
| S4 | fill21 meta-audit — 23-row wave, 177–182 s band, 430 s/455 s baselines, independent winner | 2026-12-12 | `studies/git12-zero-recovery-landing-1212.md` (commit `3f45433`) | tool (60 d) | F1/F3/F6; cross-cycle winner check |
| S5 | Sibling wave-192 study — `0d1fa05` measured at 16:44:52Z, branch ref at its 16:54:46Z freeze, requeue second | 2026-12-12 | `studies/git10-wave192-landing-1212.md:200,206-210,260-266` | tool (60 d) | F2 pruned-object precedent |
| S6 | Cycle-192 requeue context for the same seat | 2026-12-12 | `studies/git19-wave192-landing-1212.md:141,244` | tool (60 d) | Prior work 4 |
| S7 | Burst supervisor — rc 125/rc 1 semantics, note-only board surface, landed RELEASE/RE-DISPATCH reopen | 2026-12-12 | `burst/supervisor.py` (last touch `d5cdeba`) | tool (60 d) | F7; winner COST |
| S8 | Landing gate — READY form, SEEN-before-READY, READY-sha vs branch head | 2026-12-09 | `superleader/land_gate.py:43-159` (last touch `2bc5454`) | tool (60 d) | E3 ordering bound; F5 reading |
| S9 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`) | tool (60 d) | E1/E8; all D clocks |
| S10 | Freshness rule (tool 60 d / method 2 y, reference from the study date) | 2026-12-10 | `tools/study_freshness_check.py:4-8,73-96` (last touch `1a4a4c6`) | tool (60 d) | source ages; check output |
| S11 | First-try-in-git definition (exactly one landed commit delivers the row; no FIX in the cohort brief) | 2026-12-12 | `studies/git18-pool-health-first-try-rate-1212.md:116-160` | method (2 y) | F4 verdict form |
| S12 | Wave-204 cohort composition cross-check (12 lander-authored wave-2 commits, wave shape and authorship) | 2026-12-12 | `studies/git27-wave204-landing-1212.md` (commit `09fb0e6`) | tool (60 d) | F3 wave-shape comparison (not the lag band; that is prior work 1) |

Dated sources inside their class: S1–S12 = 12 (S1–S10 and S12 dated 2026-12-12
or inside 60 d; S11 method class, dated 2026-12-12).

## Risks and honest negatives

- **The READY instant is NIC, so both READY->LANDED numbers are bounds** (F2):
  freeze->flip <= 1397 s is a ceiling that assumes the READY immediately
  followed the file freeze; the truth can be minutes shorter. No exact value is
  claimed.
- **The pruned branch hides branch-internal FIX rounds** (F4): "first-try" is
  the delivery-layer verdict on in-clone + brief evidence, never a
  lifecycle claim.
- **The probe clock is unreliable** (F6): a 19:24Z-class stamp precedes the
  wave's first commit; the OPEN=0-per-seat counts stay B-relayed and rest on no
  finding.
- **The wave's full flip window is unknown:** only the six brief rows' flip
  seconds are in evidence; the other nine burst rows' flip seconds are NIC, so
  no wave-wide lag mean is claimed — the six-row mean 206.0 s is a cohort
  statement over the six named rows only.
- **The 250 s refill lag is D+B**: it rests on the row-id decode cross-checked
  against the brief's own 19:28:48Z flip and the in-tree id pattern confirmed
  by the subject study's own header.
- **`opencode.json` is pre-existing harness state** (Scope note): modified in
  this worktree before this row, never staged, never part of this row's commit.

## FILES

studies/git15-wave216b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (the checker sub-agent re-runs them
on the committed state); each recorded number is the command's own output,
2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave216b-landing-1212.md` -> `57` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave216b-landing-1212.md --today 2026-12-12` -> `studies/git15-wave216b-landing-1212.md: dated=14 oldest=2026-12-09 reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git15-wave216b-landing-1212.md` -> 0 commits before this write.
- Commit scope: each row commit adds only `studies/git15-wave216b-landing-1212.md` by explicit path; the pre-existing unstaged `opencode.json` harness edit is excluded.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 101.93s (0:01:41)` (exit 0).

## READY line

READY burst/t_2612121932589eb2a9 bf9ac8643a21bb0566732551dae48f730b23f2c0
(the sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the in-tree precedent of
`studies/git12-zero-recovery-landing-1212.md:397-399`).