# git12 zero-recovery landing: the fill19 zero-seat study itself landed in the 01:42Z wave — meta-audit

Row: t_2612120150223e79cc (SL-GOAL study, git12, fill21 / cycle121 replacements). Slug: `git12-zero-recovery-landing-1212`.
Study date: 2026-12-12. Seat: git12.

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-zero-recovery-landing-1212.md (new; nothing else changed)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (in-tree precedent
`studies/zero-seat-recovery-1210.md:13-17`); it is neither committed nor reverted here.
After this row's commits the branch diff vs base lists exactly one path, this file.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own fill19 study
  `studies/zero-seat-recovery-1210.md` (row t_26121200483698e2e4) LANDED as
  be3d159d8780 at board time 01:42:47Z on 2026-12-12 inside the 23-row burst_lander
  wave — audit its full chain (row id -> READY -> squash -> board LANDED flip),
  measure READY->LANDED latency on stated clocks, say whether the landing was
  first-try on the available evidence, verify the squash equivalence myself, and
  rank the fleet lesson. Done-when: evidence table with row ids + timestamps + the
  LANDED sha; >=5 dated sources inside thresholds; a ranked conclusion with the
  first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-zero-recovery-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
- BEST: reuse-after-audit, then measure only the gap. Read first (all in-tree):
  `studies/zero-seat-recovery-1210.md` (2026-12-12, this seat's own fill19 study —
  owns the 2026-12-12T00:47Z census, the 19-seat mechanism table, and the ranked
  refill winner this row audits the landing of);
  `studies/git12-seat-idle-detection-1210.md` (2026-12-10, same seat, owns the
  heartbeat x tasks joint verdict);
  `studies/filing-claim-latency-1210.md` (2026-12-11, fill17, owns filing into free
  capacity and the predecessor landing wave);
  `studies/seat-reaccumulation-1210.md` (2026-12-11, owns a prior zero census at
  2026-12-11T00:06:42Z);
  `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10, owns the per-seat
  count);
  `studies/done-taxonomy-1210.md` (2026-12-11, owns LANDED-note semantics: the
  LANDED sha is the sha on main after landing, `LANDED.sha != READY.sha` normal).
  No prior study owns this slug or this wave: grep on 2026-12-12 over this clone for
  `git12-zero-recovery-landing` returns no hits, no `studies/*1212*` file exists,
  and `ls tools/` shows only `study_freshness_check.py` (no
  `tools/test_study_door.py` on this base, per the git22/git23/predecessor precedent
  the note rides in this file). Stand-down (done-when 0): target file absent on
  this base — checked before any edit — so no sibling landing stands this row down.
- DATA: measured on this base (HEAD 73d19559f212, branch
  burst/t_2612120150223e79cc) on 2026-12-12 before any edit: target file absent;
  squash commit be3d159d87802b6abf877d927b9ff34cbd1b7991 present in-clone (subject
  names row t_26121200483698e2e4, 1 file, 373 insertions, md5 of
  `studies/zero-seat-recovery-1210.md` identical at be3d159d8780 and at HEAD);
  all 23 cohort squash subjects contain their brief row id (23/23, `git log`
  this session); board LANDED times, the 01:49:57Z probe, and the 21-seat zero
  list are brief-relayed (label B) — no board file exists in this clone
  (`.superleader/` absent); row-id embedded times are decoded-from-id (label D:
  the id mint pattern `t_` + YYMMDDHHMMSS + hex suffix is hub-side, not in this
  clone, so D clocks are an inference cross-checked against G/B clocks, never the
  sole support for a finding). All deltas are stdlib `datetime` subtractions run
  this session. In-tree constants re-read 2026-12-12: `IDLE_S=1200`, `NAP_S=60`,
  `AGENT_S=3600` (`burst/supervisor.py:31-33`).
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git12 chain
  evidence table; (3) full 23-row cohort table from git committer times vs brief
  board times (two-clock audit); (4) findings on latency bounds, first-try status,
  squash equivalence, and the refill recursion; (5) scored refill options reusing
  the predecessor's criteria/weights for comparability, winner first; (6) checker
  sub-agent re-runs the brief CHECK, freshness and full suite; (7) hold each
  DONE-10/10 line against the file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources
  inside thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12`
  exit 0); git12 chain addressed end to end with the READY-object absence named;
  cohort two-clock lag measured over all 23 rows; ranked recipe scores >=3 options
  with a named winner and measurable check; branch diff vs base lists only this
  file; full suite green with its last line on the row note.

## Question

The predecessor study asked how 19 seats reached zero open at the census freeze
**2026-12-12T00:47Z** and ranked event-triggered refill first
(`studies/zero-seat-recovery-1210.md:1,253-281`). That study then itself landed:
row t_26121200483698e2e4, squash be3d159d8780, board LANDED note 01:42:47Z
(2026-12-12, brief allocation for this seat), 10th of the 23-row wave the
burst_lander flushed between board times 01:42:24Z and 01:43:19Z. At the leader
probe freeze **2026-12-12T01:49:57Z**, 21 seats read OPEN=0 each — git12 included
(brief intent; this fill21 row is the refill).

The question, in one line: **by what chain did git12's zero-recovery study land,
what is its READY->LANDED latency on each clock, was it first-try, and what does
its landing inside the wave that re-zeroed its own seat rank first for the fleet?**

Out of scope: the grounds of the 3 FIX->todo cohort rows (git5 t_261212004828d58736,
git14 t_2612120048395b90af, git41 t_26121200484947d669 — cited as cohort context
only, per brief), the other 20 seats' individual chains (sibling fill21 studies own
them), and the still-blocked HELP rows. This file consumes their clocks only as
wave context.

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit be3d159d8780 exists in this clone
  (`git show --stat`: 1 file, 373 insertions); its committer time
  2026-12-12T01:39:48Z (stored 2026-12-11T20:39:48-05:00); the file blob at
  be3d159d8780 is md5-identical to HEAD (`5583048b3890a521605c8c8f1055b22d` both);
  all 23 cohort squash subjects name their row id; the predecessor file's own
  READY line (`studies/zero-seat-recovery-1210.md:367`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  01:42:47Z; the 23-row wave span 01:42:24Z-01:43:19Z; the probe freeze
  2026-12-12T01:49:57Z with OPEN=0 for the 21 allocated seats; the 3 FIX->todo
  rows. Grep on 2026-12-12 over this clone for `be3d159d8780` and `01:42:47`
  returns no hits; there is no `.superleader/` board file here.
- **Decoded from row id (label D):** t_26121200483698e2e4 reads 2026-12-12T00:48:36Z
  and this row t_2612120150223e79cc reads 2026-12-12T01:50:22Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object 195d07201895… named at
  `studies/zero-seat-recovery-1210.md:367` is not present in this clone
  (`git log` on it: bad object), so the exact READY time and any branch-internal
  FIX round cannot be read here. SEEN/BURST/mirror notes for the landed row are
  likewise not in this clone.

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Prior census freeze: 19 seats at zero open, git12 included; fill19 filed to restore open >=50 and every-seat >=1 | 2026-12-12T00:47Z | 0 (freeze) | B: `studies/zero-seat-recovery-1210.md:1,71-73` |
| E2 | Landed row t_26121200483698e2e4 filed (id-stamped) | 2026-12-12T00:48:36Z | 96 s after E1 freeze | D: row id; delta vs B freeze |
| E3 | Predecessor branch base bdd9f42ca994 (parent of the READY commit per its DATA note) | 2026-12-12T00:52:59Z | 263 s after E2 | G: `git log` bdd9f42; `studies/zero-seat-recovery-1210.md:45` |
| E4 | READY note inside the landed file: `READY burst/t_26121200483698e2e4 195d07201895…` | READY commit time unreadable (object absent in this clone) | READY lies in (E3, E5) — bounded, not exact | G-neg: `studies/zero-seat-recovery-1210.md:367-369`; `git log 195d…` bad object |
| E5 | Squash commit be3d159d8780 on main: `SL-GOAL study zero-seat-recovery-1210 [fill19] (burst agent git12, row t_26121200483698e2e4)`, 1 file, 373 insertions | 2026-12-12T01:39:48Z | 51.2 min after E2; <=46.8 min after E3 | G: `git show`/`git log` be3d159d8780 this session |
| E6 | Board LANDED flip for the row (`LANDED … be3d159d8780` note per brief allocation) | 2026-12-12T01:42:47Z | 179 s after E5; 54.2 min after E2 | B: this row's brief, git12 allocation |
| E7 | Leader probe freeze: 21 seats OPEN=0, git12 among them | 2026-12-12T01:49:57Z | 430 s (7.17 min) after E6 | B: this row's brief intent |
| E8 | This fill21 row t_2612120150223e79cc filed (id-stamped) | 2026-12-12T01:50:22Z | 455 s (7.58 min) after E6; 25 s after E7 | D: this row id; deltas vs B clocks |

Chain reading: E2 -> E4 -> E5 is the READY->squash leg (exact READY instant
unreadable, E4); E5 -> E6 is the lander-commit-to-board-flip leg, 179 s for this
row. No SEEN/BURST/mirror note for t_26121200483698e2e4 exists in this clone, so
the chain above is the complete in-clone chain; the missing middle notes are named
in the boundary, not reconstructed.

## Cohort table — the 23-row wave on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session); board times are the brief's LANDED-note times (B). Lag = board
minus git, derived per row.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git9 | t_261211215248a03303 | 2026-12-12T01:39:23Z | 2026-12-12T01:42:24Z | 181 |
| 2 | git49 | t_26121200460082ac25 | 2026-12-12T01:39:25Z | 2026-12-12T01:42:26Z | 181 |
| 3 | git38 | t_2612120045479e722b | 2026-12-12T01:39:27Z | 2026-12-12T01:42:29Z | 182 |
| 4 | git22 | t_261212004522a56b25 | 2026-12-12T01:39:30Z | 2026-12-12T01:42:31Z | 181 |
| 5 | git2 | t_261212004825b55676 | 2026-12-12T01:39:33Z | 2026-12-12T01:42:34Z | 181 |
| 6 | git28 | t_261212004534edfc3a | 2026-12-12T01:39:36Z | 2026-12-12T01:42:36Z | 180 |
| 7 | git27 | t_261212004532878223 | 2026-12-12T01:39:39Z | 2026-12-12T01:42:39Z | 180 |
| 8 | git25 | t_2612120045285e5d92 | 2026-12-12T01:39:41Z | 2026-12-12T01:42:41Z | 180 |
| 9 | git26 | t_261212004530ec9689 | 2026-12-12T01:39:45Z | 2026-12-12T01:42:44Z | 179 |
| 10 | git12 | t_26121200483698e2e4 | 2026-12-12T01:39:48Z | 2026-12-12T01:42:47Z | 179 |
| 11 | git1 | t_2612120048236faaa1 | 2026-12-12T01:39:50Z | 2026-12-12T01:42:49Z | 179 |
| 12 | git23 | t_2612120045246746fb | 2026-12-12T01:39:52Z | 2026-12-12T01:42:51Z | 179 |
| 13 | git7 | t_26121200483046f401 | 2026-12-12T01:39:54Z | 2026-12-12T01:42:54Z | 180 |
| 14 | git50 | t_26121200460258dbd4 | 2026-12-12T01:39:56Z | 2026-12-12T01:42:57Z | 181 |
| 15 | git24 | t_26121200452639ad78 | 2026-12-12T01:39:58Z | 2026-12-12T01:42:59Z | 181 |
| 16 | git30 | t_2612120045381a6e6a | 2026-12-12T01:40:00Z | 2026-12-12T01:43:02Z | 182 |
| 17 | git29 | t_261212004536987739 | 2026-12-12T01:40:07Z | 2026-12-12T01:43:04Z | 177 |
| 18 | git10 | t_261212004833238e5f | 2026-12-12T01:40:09Z | 2026-12-12T01:43:07Z | 178 |
| 19 | git4 | t_2612120048278985d0 | 2026-12-12T01:40:11Z | 2026-12-12T01:43:09Z | 178 |
| 20 | git3 | t_26121121524049cd45 | 2026-12-12T01:40:12Z | 2026-12-12T01:43:11Z | 179 |
| 21 | git8 | t_2612120048317a3112 | 2026-12-12T01:40:14Z | 2026-12-12T01:43:14Z | 180 |
| 22 | git1 | t_261212005258556aec | 2026-12-12T01:40:16Z | 2026-12-12T01:43:17Z | 181 |
| 23 | git2 | t_26121200530046ab32 | 2026-12-12T01:40:17Z | 2026-12-12T01:43:19Z | 182 |

Wave arithmetic, derived this session: git span 54 s (01:39:23Z-01:40:17Z), board
span 55 s (01:42:24Z-01:43:19Z); lag range 177-182 s over n=23, git12 lag 179 s at
position 10 of 23. Cohort context (B, brief): 3 further rows of the same cohort
went FIX->todo for main-conflict rebases (git5 t_261212004828d58736, git14
t_2612120048395b90af, git41 t_26121200484947d669) and their seats keep FIX rows;
git12 is not among them.

## Prior work read (named; consumed, not duplicated)

1. `studies/zero-seat-recovery-1210.md:1,19-65,253-281,367-369` (2026-12-12) — the
   landed study itself: owns the 00:47Z census, the mechanisms that zeroed 19
   seats, and winner option A (event-triggered refill, 4.70). This row audits its
   landing; it does not re-derive its census.
2. `studies/git12-seat-idle-detection-1210.md:222-240` (2026-12-10) — owns the joint
   verdict: a count of 0 alone does not prove a seat fillable (working-unclaimed
   and no-evidence seats share the `idle` label).
3. `studies/filing-claim-latency-1210.md:104-105,125-131,182` (2026-12-11, fill17) —
   owns the precedent wave (21 lands in 151 s on 2026-12-10T23:49:23Z-23:51:54Z,
   then 17 seats at zero) and the file-into-free-capacity rule. This wave is the
   same shape at 23 lands / 54-55 s.
4. `studies/seat-reaccumulation-1210.md:35-45,84,100` (2026-12-11) — owns the prior
   census (2026-12-11T00:06:42Z, 4 seats at zero between landing batches) and the
   stale-census fingerprint warning.
5. `studies/git22-zero-open-seat-detector-1210.md:25,63-78` (2026-12-10) — owns the
   zero definition and the false-zero vocabulary drift. The probe's OPEN=0 counts
   are consumed under that caution (B clocks, method unstamped in the brief).
6. `studies/done-taxonomy-1210.md:93-100` (2026-12-11) — owns LANDED-note semantics:
   the LANDED sha is the sha on main after landing and `LANDED.sha != READY.sha`
   is the normal squash case, not a defect. F4 below applies that directly.

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Little's law (Little, 1961): depth L = lambda x W. A seat freed by a landing
  with refill work waiting is idle capacity beside queued work — the
  work-conserving violation, measured here as probe wait (E6->E7), not as a
  shortage of rows.
- Work-conserving discipline (Erlang, 1917/1948): a free seat with work queued
  stays busy. The refill question is how fast the system returns to
  work-conserving after the free event; this cycle that return took 430 s to the
  probe (E6->E7) and 455 s to the refill row id (E6->E8).

## Findings

F1. **The meta loop is measured, not rhetorical: the study that ranked refill
first landed inside the wave that re-zeroed its own seat.** git12's fill19 study
was itself the refill for a zero seat at the 2026-12-12T00:47Z census (E1-E2).
Its landing at board time 01:42:47Z (E6, position 10 of 23) removed its last open
row by landing, and at the 01:49:57Z probe (E7) git12 read OPEN=0 again beside 20
other seats. Landing waves manufacture the zeros that the next fill wave is filed
against — the predecessor's F1 mechanism (12 of 19 zeros by landing) recurs at
cohort scale: 23 lands in a 55 s board span zeroed 21 seats.

F2. **Two clocks, one systematic lag: the board flip trails the squash commit by
177-182 s on every row measured (n=23, git12 179 s).** Git span 54 s and board
span 55 s are the same wave read on two clocks; the constant ~180 s offset is the
lander-commit-to-board-flip leg. Any READY->LANDED latency quoted from board
times alone overstates the lander's leg by that offset, and any latency quoted
from git times alone understates when the board (and any board-triggered refill)
could first see the landing. This study therefore never merges the clocks: E5 is
G, E6 is B, and the lag is reported as its own quantity.

F3. **READY->LANDED latency for git12 is bounded, not exact — and the bound is
tight enough to rank against.** READY time is unreadable here (E4: object
195d07201895… absent), but READY lies after its base E3 (2026-12-12T00:52:59Z) and
before the squash E5 (2026-12-12T01:39:48Z): READY->squash < 46.8 derived minutes,
READY->board flip < 49.8 derived minutes; row-id->squash is 51.2 min (D->G) and
row-id->board flip 54.2 min (D->B). A single exact READY->LANDED number for this
row cannot be stated from this clone; the interval can.

F4. **Squash equivalence verified mechanically for git12, subject-level for all
23.** be3d159d8780's subject names row t_26121200483698e2e4 and seat git12, its
stat is exactly the predecessor's one file (373 insertions), and the file blob is
md5-identical at be3d159d8780 and at HEAD — the change the board calls LANDED is
byte-for-byte the study on main, satisfying the brief's "verify yourself, do not
assume it" for this seat. For the cohort, all 23 squash subjects contain their
brief row id (23/23 checked this session); per-file content equivalence for the
other 22 rows is their sibling studies' audit, not claimed here. Per the
done-taxonomy (prior work 6), the new sha itself is the normal squash case.

F5. **First-try on the available evidence, with the branch-internal caveat named.**
No FIX note for t_26121200483698e2e4 appears anywhere in this clone or in the
brief: the cohort's FIX->todo rows are exactly git5/git14/git41 (main-conflict
rebases), and git12 is not among them; the predecessor file contains no FIX round
between its READY line and landing. So on in-clone + brief evidence the landing
was first-try. The caveat: the READY branch object is absent here (E4), so a
FIX round that lived and died on the branch before the READY this file names
cannot be excluded from this clone. "First-try (evidence-available)" is the
strongest honest verdict.

F6. **This cycle's refill gap is probe cadence, not filing speed — the
predecessor's winner was not the mechanism used.** Filing after the probe was
fast both cycles: freeze->row-id 96 s at fill19 (E1->E2, B->D) and probe->this-row
25 s now (E7->E8, B->D). The waits sit before the probe: wave18 frees waited up to
1168.4 derived minutes for the 00:47Z census in the predecessor's endpoints, and
this wave's flip waited 430 s for the 01:49:57Z probe (E6->E7). fill21 is again
the periodic-wave shape (predecessor option B): correct at its freeze, but the
430 s flip->probe leg is pure cadence delay that an event trigger on the LANDED
note (or on the squash commit, visible ~179 s earlier still, F2) removes.

F7. **Honest negatives.** (a) Exact READY time, SEEN/BURST/mirror notes, and any
branch-internal FIX round for the landed row: absent from this clone (E4,
boundary). (b) The probe's OPEN=0 predicate/method is unstamped in the brief, so
the git22 false-zero caution (prior work 5) applies to the 21-seat list as read.
(c) D-clock deltas (96 s, 25 s, 455 s legs touching a row id) rest on the visible
id pattern, cross-checked against G/B neighbours but not provable in-clone.
(d) Intermediate holdings between E6 and E7 (was git12 continuously zero?) are
unstamped; "OPEN=0 at probe" is the brief's statement, nothing more.

## Ranked refill trigger (scored; winner first)

Criteria and weights are the predecessor's, reused unchanged for comparability
(`studies/zero-seat-recovery-1210.md:255-259`): **D1** zero-duration cut ·
**D2** spread correctness · **D3** floor restoration (open >=50 reachable) ·
**D4** auditability (stamped clock + method) · **D5** cost/risk. Scores 1-5,
re-scored against this cycle's evidence (F2/F6).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Event-triggered refill on the LANDED note (or the squash commit on main, ~179 s earlier per F2): same-cycle per-seat recount (wide, deduped, stamped), file into the freed seat; batch = currently-free seats | 5 | 5 | 4 | 5 | 4 | **4.70** |
| 2 | B. Periodic probe wave (the fill21 shape: census/probe, then one batch over all zero seats) | 2 | 5 | 5 | 4 | 5 | 3.95 |
| 3 | C. File into busy seats ahead of the land (fill8 shape) | 3 | 3 | 3 | 3 | 5 | 3.20 |
| 4 | D. Expiry sweep only: return claimed -> todo, let seats pull | 2 | 2 | 4 | 4 | 4 | 2.90 |
| 5 (REJECTED) | E. Poll harder (cut `NAP_S`): buys <=60 s against probe-cadence waits of 430 s to 1168.4 min (F6) | 1 | 2 | 2 | 2 | 2 | 1.70 |

Arithmetic, checked: A = 1.5+1.25+0.8+0.75+0.4 = 4.70; B = 0.6+1.25+1.0+0.6+0.5 = 3.95;
C = 0.9+0.75+0.6+0.45+0.5 = 3.20; D = 0.6+0.5+0.8+0.6+0.4 = 2.90;
E = 0.3+0.5+0.4+0.3+0.2 = 1.70.

**Winner: Option A** — unchanged from the predecessor, now with this cycle's
measurement behind it: the flip->probe leg (430 s, E6->E7) is the dominant
remaining term, it is pure cadence (F6), and F2 shows the landing is knowable on
main ~179 s before the board flip even records it. B ranks second because it is
exactly what fill21 did and it does restore every-seat >=1 at its freeze — but,
as at fill19, it pays the cadence wait on every wave, and landing waves recur
(F1, prior work 3). C/D/E fail as in the predecessor (F6, prior work 3).

### Winner recipe (lead practice; first step first)

1. **Trigger on the landing, same cycle.** A LANDED note — or the squash commit
   visible on main — starts that seat's refill immediately; do not wait for the
   next probe/census. This removes the 430 s E6->E7 leg and, in the predecessor's
   endpoints, waits up to 1168.4 min.
2. **Recount before filing, wide and deduped, clock-stamped** (predecessor step 2;
   git22 predicate). A seat recounting >0 is not filed to; the recount clock is
   stamped on the filing note (F7b discipline).
3. **Joint evidence check before fill** (prior work 2): count 0 alone does not
   prove fillable.
4. **Batch = free seats, rows by gain per cost**; HELP/FIX rows stay lead-owned in
   parallel (the cohort's git5/git14/git41 FIX rows are not abandoned because
   their seats took the wave).
5. **Report both clocks.** Every landing/refill latency states whether it is
   git-commit time or board-flip time, with the ~180 s F2 offset named — never a
   merged number.

### First executable step (next landing, no new code)

At the next LANDED note the lead posts, in the same cycle: (1) the freed seat's
recount (wide predicate, deduped, clock-stamped), (2) the refill row id filed to
that seat, (3) both clocks for the landing (squash commit time and board-flip
time). Red/green: a refill stamped before its recount, filed to a seat recounting
>0, or a latency claim mixing git and board clocks, fails by its own stamps.

### Measurable check (next wave)

- Flip->refill latency per seat (LANDED-note time -> refill row id time, both
  stamped): reported against this cycle's 430 s-to-probe / 455 s-to-row baseline
  (E6->E7->E8); under option A it is bounded by one cycle, not by probe cadence.
- Freeze-stamped per-seat counts (wide predicate, deduped): every roster seat >=1
  and board open >=50 at the same freeze clock.
- Two-clock audit re-run: lag = board flip minus squash commit over the wave;
  a lag outside this cycle's 177-182 s band, or a wave span differing between
  clocks by more than the lag spread, is reported as a lander change, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill21 brief — LANDED sha/time for git12, 23-row wave, 01:49:57Z probe, FIX cohort context | 2026-12-12 | row t_2612120150223e79cc brief (hub, quoted in E6-E8 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor zero-seat-recovery study (fill19, this seat) — 00:47Z census, READY line, ranked winner | 2026-12-12 | `studies/zero-seat-recovery-1210.md:1,13-17,45,71-73,253-281,367-369` | tool | E1/E3/E4; prior-work 1; criteria reuse |
| S3 | tool: cohort squash commits on main — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` be3d159d8780 + 22 sibling shas (cohort table) | tool | E5; F2 two-clock lag; F4 equivalence |
| S4 | tool: filing-claim-latency study (fill17) — precedent wave and file-into-free rule | 2026-12-11 | `studies/filing-claim-latency-1210.md:104-105,125-131,182` | tool | Prior-work 3; option C refutation |
| S5 | tool: seat-reaccumulation study — prior zero census between landing batches | 2026-12-11 | `studies/seat-reaccumulation-1210.md:35-45,84,100` | tool | Prior-work 4; stale-census caution |
| S6 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md:93-100` | tool | Prior-work 6; F4 reading |
| S7 | tool: seat idle detection study (this seat) — heartbeat x tasks joint verdict | 2026-12-10 | `studies/git12-seat-idle-detection-1210.md:222-240` | tool | Prior-work 2; recipe step 3 |
| S8 | tool: zero-open seat detector study — per-seat count, false-zero fixture | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25,63-78` | tool | Prior-work 5; F7b caution |
| S9 | tool: burst supervisor — poll/idle constants | 2026-12-10 | `burst/supervisor.py:31-37` (engine 12-10 tags in-tree, re-read 2026-12-12) | tool | Option E bound (`NAP_S=60`) |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S3 dated 2026-12-12; S4-S6
2026-12-11; S7-S9 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-zero-recovery-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-zero-recovery-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-zero-recovery-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_2612120150223e79cc)

- Stand-down (done-when 0): checked 2026-12-12 on base 73d19559f212 — target file
  absent, no `studies/*1212*` file in clone; no sibling landing stands this row down.
- Chain: id-filed 2026-12-12T00:48:36Z (D) -> READY 195d07201895… (object absent
  in-clone, bounded E3<E4<E5) -> squash be3d159d8780 2026-12-12T01:39:48Z (G,
  51.2 min after id) -> board flip 2026-12-12T01:42:47Z (B, lag 179 s) -> probe
  OPEN=0 2026-12-12T01:49:57Z (B) -> this refill row 2026-12-12T01:50:22Z (D).
- First-try: yes on in-clone + brief evidence (no FIX for this row anywhere;
  cohort FIX rows are git5/git14/git41 only), branch-internal caveat named (F5).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob be3d159d8780 vs HEAD); cohort subjects 23/23 name their row ids (F4).
- Winner: event-triggered refill on the LANDED note / squash commit (option A,
  4.70, predecessor criteria) — removes the 430 s flip->probe cadence leg (F6);
  baseline to beat next wave: flip->refill 455 s (E6->E8).
- CHECK outputs (checker sub-agent run, 2026-12-12): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-zero-recovery-landing-1212.md` -> 84,
  exit 0; freshness -> `dated=14 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 139.99s (0:02:19)`);
  adversarial spot-checks (be3d stat, md5 equivalence, 177-182 s lag range over
  n=23) all match this file.

READY burst/t_2612120150223e79cc 8f12f77d05cd03abd1fc5edc41a206cf16dd3385
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the git23/predecessor precedent.)

## FILES

studies/git12-zero-recovery-landing-1212.md (new, this file only)
