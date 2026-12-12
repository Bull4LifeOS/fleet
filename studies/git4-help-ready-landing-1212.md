# git4 HELP->READY landing audit: new row landed, old READY row still blocked

Slug: `git4-help-ready-landing-1212` · Study date: 2026-12-12 · Seat: git4 · Rows: `t_2612120048278985d0` (landed) and `t_261211022142176eae` (old, READY note standing, still blocked)

FILES: studies/git4-help-ready-landing-1212.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Audit both git4 rows in one chain: new row `t_2612120048278985d0`
  LANDED `f6a726079911` at 2026-12-12T01:43:09Z (fill21 brief) vs OLD row
  `t_261211022142176eae` whose READY note (2026-12-11T12:44:28Z, sha
  `914304e9b5e3`) still stands unflipped and still blocked at the
  2026-12-12T01:49:57Z leader probe. Verify squash equivalence yourself;
  state READY->LANDED latency and first-try per row. Done when: evidence
  table with timestamps, >=5 dated sources, ranked conclusion, one file.
- **BEST:** Reuse after audit. The HELP->READY repair replay already exists
  (`studies/own-help-to-ready-1210.md:48-51,85-94`); the coded gate and
  note parser are in-tree (`superleader/land_gate.py:110-159`,
  `superleader/ready_note.py:96-104`). The gap no prior study holds: the
  landing half of the same seat's two rows, read from git objects.
- **DATA:** Measured live 2026-12-12T02:06:58Z in this checkout (HEAD
  `73d19559f212892c985e7a4aca96bf4cb9c04d9e`): squash commit `f6a726079911`
  is an ancestor of HEAD and its blob equals HEAD's blob for
  `studies/own-help-to-ready-1210.md`; old commit `914304e9b5e3` is NOT an
  ancestor (merge-base = its parent), its file is absent at HEAD, and
  `origin/burst/t_261211022142176eae` still resolves to it. LANDED-note and
  probe times are fill21-brief supplied (labelled P below); hub SEEN/BURST
  note texts are not in this clone, so no exact READY at-time is quotable
  for the new row. Freeze: leader probe 2026-12-12T01:49:57Z (brief).
- **PLAN:** (1) stand-down check: this slug absent, no landed commit for it;
  (2) verify both commits locally (ancestor, blob, ls-tree); (3) build both
  note chains from brief clocks + git objects, labelled per source;
  (4) checker runs the brief CHECK, the freshness tool and the full suite;
  (5) hold each DONE-WHEN line against the file and fix gaps.
- **DONE-10/10:** file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-help-ready-landing-1212.md`
  >= 5 with count recorded; freshness tool exit 0 (no STALE); evidence table
  carries both row ids with timestamps and P/M labels; squash equivalence
  shown by ancestor+blob commands, not assumed; latency + first-try stated
  per row; ranked conclusion with named winner and first step; `git status`
  shows only this file; full suite output recorded verbatim.

One-sentence answer: **the new row squash-landed byte-identical in the
2026-12-12T01:42Z wave, but landing is per row-id: the old row's READY
commit never landed (not an ancestor, file absent at HEAD), so its READY
note stands for 47129 s while the row stays blocked — a seat-level "landed"
read would falsely close it.**

## Question

Seat git4 has two rows in play. One landed in the burst wave; the other
posted READY a day earlier and, per the fill21 brief, is still blocked.
What does each row's chain actually prove, and what must a lander do so a
READY note never again stands unlanded beside a landed same-seat row?

Deciding terms:

- **Per-row state**: the land gate decides one row's note list
  (`superleader/land_gate.py:110-132`); no code flips a second row id when
  one row lands. Row identity, not seat, is the unit.
- **HELP is not a gate kind**: the parser recognises READY/LANDED/SEEN/FIX
  only (`superleader/ready_note.py:96-104`), and the gate never reads HELP
  (`superleader/land_gate.py:110-159`). A HELP-blocked label is therefore
  prose state outside the gate; a READY note under it is invisible to the
  label but visible to the gate.
- **Squash equivalence** means the landed tree holds the branch payload:
  ancestor of HEAD plus identical blob for the file, not sha equality
  (a squash commit necessarily has a new sha).

## Evidence table

P = prompt-supplied (fill21/fill19 brief), M = measured in this clone
2026-12-12T02:06:58Z unless dated otherwise, Q = quoted from an in-tree
study's own measured run.

| # | Row / artifact | At-time (UTC) | Evidence | Kind |
|---|---|---|---|---|
| E1 | `t_2612120048278985d0` (fill19 study row, seat git4) | LANDED 2026-12-12T01:43:09Z, sha `f6a726079911` | Fill21 allocation line for git4; cohort window 2026-12-12T01:42:24Z-01:43:19Z | P |
| E2 | Squash commit `f6a72607991193cffd426cf81d56564dfbc2e8a9` | 2026-12-12T01:40:11Z (= 2026-12-11T20:40:11-05:00) | Author/committer B4L Fleet; subject names row `t_2612120048278985d0`; parent `ea076dbd4182`; diff 1 file, 254 insertions (`studies/own-help-to-ready-1210.md`) | M |
| E3 | Squash equivalence | read 2026-12-12T02:06:58Z, HEAD `73d19559f212` | `git merge-base --is-ancestor f6a726079911 HEAD` exit 0; blob at f6 = blob at HEAD = `d718de72817e4e718f999cc2a8aaf15465bf7324` for the study file | M |
| E4 | READY line inside the landed file | in tree at HEAD | `READY burst/t_2612120048278985d0 a57e0800ae02` (`studies/own-help-to-ready-1210.md:251`) plus note that the final commit adds only Check/READY lines (`:253-254`); `a57e0800ae02` is not a resolvable object in this clone (`git cat-file -t` fails), so its exact READY at-time is not quotable here | M |
| E5 | `t_261211022142176eae` (OLD row) HELP | 2026-12-11T11:23:39Z, tests-red ground | Recorded with day pinned by E7 (`studies/own-help-to-ready-1210.md:76,90`) | P+Q |
| E6 | OLD READY note | 2026-12-11T12:44:28Z, naming `914304e9b5e3` | 12-char sha form (`superleader/ready_note.py:65`); 88 s after E7, 4849 s after E5 (derived) | P+Q |
| E7 | OLD commit `914304e9b5e3c92cb2893421f50809d20b2b9cce` | 2026-12-11T12:43:00Z | Author git4; subject `t_261211022142176eae: study ready-wave composition at burst ON`; parent `4db478dc8d8b` (716 s older); diff 1 file, 217 insertions (`studies/ready-wave-composition-1210.md`) | M |
| E8 | OLD commit never landed | read 2026-12-12T02:06:58Z | `git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1; merge-base with HEAD = its parent `4db478dc8d8b`; `git ls-tree HEAD studies/ready-wave-composition-1210.md` prints nothing (file absent at HEAD); `origin/burst/t_261211022142176eae` still resolves to `914304e9b5e3…` | M |
| E9 | OLD row still blocked at freeze | 2026-12-12T01:49:57Z probe | Fill21 brief: "git4's OLD row t_261211022142176eae READY note still stands unflipped" and it is listed among HELP-blocked rows; READY->freeze = 47129 s (derived) | P |
| E10 | Coded gate / parser, this checkout | read 2026-12-12 | Gate: newest READY + SEEN-before + no FIX-after + sha-prefix = land (`superleader/land_gate.py:126-147`); HELP/LANDED never consulted. Waiting list: newest note overall must be READY (`superleader/fleet_waiting.py:81-84,115-117`) — a later non-READY note removes the wait, the gate still sees the READY: the coded double-state | M |

## Chain replay (both rows)

### New row `t_2612120048278985d0`: READY -> squash -> LANDED

| Stage | Event | At-time (UTC) | Elapsed |
|---|---|---|---|
| N1 | READY naming branch tip `a57e0800ae02` (in landed file, E4) | not in clone (bounded: before N2) | — |
| N2 | Squash commit `f6a726079911` created (E2) | 2026-12-12T01:40:11Z | after N1 |
| N3 | LANDED note, sha `f6a726079911` (E1) | 2026-12-12T01:43:09Z | 178 s after N2 (derived); READY->LANDED > 178 s |

First-try: yes, within available evidence. No FIX note for this row appears
in the brief, the landed file, or the cohort accounting (`:251-254` expects
only the final Check/READY commit after READY), and the squash landed in
the same 55 s wave window as the other 22 rows (E1). Caveat labelled: a hub
FIX note would not be visible in this clone; the claim is "no FIX in any
readable source", not "no FIX ever posted".

### Old row `t_261211022142176eae`: HELP -> repair -> READY -> (no landing)

| Stage | Event | At-time (UTC) | Elapsed |
|---|---|---|---|
| O1 | Filed (row-id prefix, proxy convention from prior study) | 2026-12-11T02:21:42Z | — |
| O2 | HELP blocked, tests-red ground (E5) | 2026-12-11T11:23:39Z | 32517 s after O1 (derived) |
| O3 | Repair commit `914304e9b5e3` on 716 s-old tip (E7) | 2026-12-11T12:43:00Z | 4761 s after O2 (derived) |
| O4 | READY naming `914304e9b5e3` (E6) | 2026-12-11T12:44:28Z | 88 s after O3; 4849 s after O2 |
| O5 | Still blocked, READY note standing (E9) | freeze 2026-12-12T01:49:57Z | 47129 s (13h05m29s) after O4, no LANDED flip |

First-try: no, in the landing sense. The repair-to-READY half worked
(O2->O4, 4849 s), but the READY never converted: its commit is not an
ancestor of HEAD and its file is absent at HEAD (E8). Why the lander never
took it (never selected, superseded by the seat's new row, held) is not
readable in this clone; what is proven is the outcome state at freeze.

## Why both states can be true at once

1. **State is per row-id.** The gate takes one row's notes
   (`superleader/land_gate.py:110`); nothing propagates a LANDED flip from
   `t_2612120048278985d0` to `t_261211022142176eae`. Same seat, same author
   string, different rows — the seat-level read "git4 landed" is true for
   E1-E3 and false for O5 simultaneously.
2. **HELP-blocked and READY-standing are different lenses.** The gate scans
   for the newest READY regardless of later prose (E10), while the waiting
   list drops a row whose newest note is not READY. A row can therefore be
   "blocked" in hub prose, READY to the gate, and absent from the waiting
   list at the same instant — exactly O4/O5.
3. **A READY note is a claim, not a landing.** E8 refutes "READY posted =>
   payload on main": 47129 s after O4 the payload file is still absent at
   HEAD and the branch tip is still the unlanded commit.

## Sources

Reference date is the study date at the top. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py`, rules at
`:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (f6 ancestor/blob, 914 non-ancestor, ls-tree, remote ref) | 2026-12-12 | commands in E2/E3/E8 run 2026-12-12T02:06:58Z, HEAD `73d19559f212` | tool (60d) | Squash equivalence; old commit never landed |
| 2 | tool, git4 HELP->READY flip study (prior measured run) | 2026-12-12 | `studies/own-help-to-ready-1210.md:48-51,71-94,251-254` | tool (60d) | O1-O4 chain, E4 READY line |
| 3 | tool, READY-wait update (measure from last decisive READY; seat-release clock is the LANDED note) | 2026-12-12 | `studies/own-ready-wait-update-1210.md:111-127,152-153` | tool (60d) | Latency framing N3/O5 |
| 4 | tool, READY-to-LANDED latency wave bounds | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:126-136,148-155` | tool (60d) | 47129 s is far outside a normal wave wait |
| 5 | tool, HELP-hold release checklist (release needs a repair on the row) | 2026-12-11 | `studies/help-hold-release-1210.md:83-86,141-143` | tool (60d) | O2->O4 repair reading |
| 6 | tool, own HELP-blocked update (HELP never held the coded gate) | 2026-12-12 | `studies/own-help-blocked-update-1210.md:85-89,162-171` | tool (60d) | Double-state mechanism |
| 7 | tool, overlap-row accounting (count by row id, never seat) | 2026-12-12 | `studies/overlap-row-landed-1210.md:175-181,236-246` | tool (60d) | Per-row-id conclusion |
| 8 | method, freshness age classes (60d tool / 2y method) | 2026-12-12 | `tools/study_freshness_check.py:30,73-77` | method (2y) | This table's classes |

## Findings

1. **Squash equivalence is checkable in two commands and was true.**
   Ancestor (exit 0) + identical blob `d718de72…` proves the new row's
   payload is on main byte-for-byte, despite the sha changing
   `a57e0800ae02` -> `f6a726079911`. Trust the blob, never the sha string.
2. **The old row is a READY that never landed, proven negatively.**
   Non-ancestor + merge-base = parent + absent file + live remote branch
   tip is a four-way refutation of "it landed somehow". 47129 s is
   ~16-53x the bounded wave waits of source 4, so "still in the queue" is
   not a live explanation at freeze.
3. **Seat-level accounting hides exactly this fault.** The fill21 probe
   found git4 at zero open goals for the new row while the old row stood
   blocked; only a per-row-id sweep across the seat's rows surfaces both
   facts at once (sources 3, 7).
4. **First-try differs per row, not per seat.** New row: READY -> squash ->
   LANDED with no readable FIX. Old row: HELP -> repair -> READY -> nothing
   for 13h. Any seat-level first-try rate that merges them is invented.

## Proven math (flagged, any age)

- Interval arithmetic only: 4849 s = 80m49s; 47129 s = 13h05m29s;
  178 s squash->LANDED; READY->LANDED (new row) > 178 s since the squash
  commit postdates READY. Settled arithmetic, any age — not dated sources.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **C1** false-close avoided
(0.40) · **C2** stale READY surfaced fast (0.30) · **C3** evidence left on
the row (0.20) · **C4** cost to run (0.10, 5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every landing: list same-seat rows still blocked/READY-not-landed, flip or re-queue each by id (winner) | 5 | 5 | 4 | 4 | **4.70** |
| B. Assume seat landed => all its rows done | 1 | 1 | 1 | 5 | 1.40 |
| C. Cherry-pick the stale READY commit without supersession check | 2 | 3 | 2 | 3 | 2.40 |
| D. Leave stale rows; next census notices | 3 | 1 | 2 | 5 | 2.40 |

Arithmetic: A = 2.00+1.50+0.80+0.40 = 4.70. B = 0.40+0.30+0.20+0.50 = 1.40.
C = 0.80+0.90+0.40+0.30 = 2.40. D = 1.20+0.30+0.40+0.50 = 2.40.

**Winner: Option A.** It is the only option that reads state in the unit
the gate actually decides (row-id, Finding 3), and it converts the O5
double-state into an explicit act on the old row: flip it landed-with-
evidence, re-queue it to todo, or close it superseded naming the new row —
each leaves a dated note (C3). B is refuted by E8/E9 directly. C risks
landing a superseded payload (the old study's question was answered by the
new row's study, not the old commit's). D is the status quo that produced
a 47129 s standing READY.

### Winner checklist (do in this order, per landing)

1. **Verify the squash by blob + ancestor**, never by sha equality (E3).
2. **Enumerate the seat's other row-ids** at the landing instant; for each,
   post the decisive note (LANDED / re-queued todo / superseded-closed
   naming this row) with its at-time.
3. **Quote READY->LANDED per row** from the last decisive READY; a READY
   older than the wave bound (source 4) with no flip is a sweep hit, not
   a quiet queue entry.
4. **Re-probe by row-id after the sweep**; "seat at zero open" is not
   evidence any single row flipped.

## First executable step

Follow-up builder row: a per-seat sweep check (stdlib only) over row notes
that flags {seat has a LANDED row} AND {same seat has a row whose newest
READY is >1800 s old with no LANDED note}, emitting row-ids; test bundles:
new-row landed + old READY standing -> flag old id; old row flipped
superseded -> no flag; FIX-after-READY -> hold, no flag. This row changes
no code: its deliverable is this audit.

## Risks and open questions

- **Hub note texts not in clone.** SEEN/BURST/mirror notes and any FIX on
  either row are unreadable here; first-try for the new row is bounded to
  readable sources (labelled above), and the exact new-row READY at-time
  (hence exact READY->LANDED latency) cannot be quoted from this clone.
- **Why O4 never landed is unknown.** Never selected vs superseded vs held
  cannot be distinguished from git objects alone (E8 proves outcome only);
  a board-notes export would settle it.
- **Remote-ref read is fetch-time.** `origin/burst/t_261211022142176eae`
  = `914304e9b5e3…` as fetched before 2026-12-12T02:06:58Z; re-fetch before
  acting on it.

## FILES

- studies/git4-help-ready-landing-1212.md (new; this row's only file)

## Check lines

Filled at commit time on this branch (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-help-ready-landing-1212.md` -> `34` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git4-help-ready-landing-1212.md` -> `studies/git4-help-ready-landing-1212.md: dated=9 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE).
- Git status: `git status --short` -> `?? studies/git4-help-ready-landing-1212.md` only.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 118.83s` (exit 0). This row changes no code.

## READY

READY burst/t_261212015014535077 22b63f2f24e8

(The sha names the commit carrying this study's check lines; this final
commit adds only this READY line.)
