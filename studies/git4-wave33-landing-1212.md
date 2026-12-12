# git4 wave33 landing audit: 125 s batch leg, READY sha unreachable again

Slug: `git4-wave33-landing-1212` · Study date: 2026-12-12 · Seat: git4 ·
Rows: `t_2612120253143f6a08` (landed, done 2026-12-12T04:41:29Z) and
`t_261211022142176eae` (old, READY note standing, still blocked)

FILES: studies/git4-wave33-landing-1212.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; that file
does not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so the 5-part note ships inside this file, as
in the landed predecessor (`studies/git4-wave27b-landing-1212.md:11-14`).

- **ASKS:** Audit seat git4's fill3 row `t_2612120253143f6a08` (done
  2026-12-12T04:41:29Z, brief clock) in the eleven-row flip window
  2026-12-12T04:41:23Z-04:41:45Z (22 s, brief), and set it against the old
  blocked row `t_261211022142176eae`, whose READY note of
  2026-12-11T12:44:28Z still stands (predecessor study,
  `studies/git4-wave27b-landing-1212.md:4-5,102`). Common audit:
  claim/SEEN/mirror -> READY at/by/sha -> LANDED sha/at, READY->LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, then
  >=5 dated sources and a ranked conclusion. Done when: evidence table
  with timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first), one file only.
- **BEST:** Reuse the predecessor's per-row-id method and re-measure it:
  the predecessor landed as `2a068a14` and its own file is the READY
  carrier for this row (`studies/git4-wave27b-landing-1212.md:298`), so
  the chain is checkable from git objects in this clone. Hub
  claim/SEEN/BURST/FIX note texts are not in this clone (`.superleader/`
  is gitignored), so latencies the hub clocks would split are stated as
  brackets, never invented; the brief's "(fill3 chain as git3)" and its
  done clocks are labelled P, not measured here.
- **DATA:** Brief clocks (P): done 2026-12-12T04:41:29Z for this row,
  eleven flips 2026-12-12T04:41:23Z-04:41:45Z, leader probe
  2026-12-12T04:47:46Z OPEN=0 for this seat. Git clocks measured
  2026-12-12 at HEAD `f4ea304727ec` (committer 2026-12-12T04:53:05Z):
  landed commit `2a068a14c507` at 2026-12-12T04:39:24Z, parent chain of
  eleven commits 2026-12-12T04:39:18Z-04:39:35Z (17 s); old commit
  `914304e9b5e3` still not an ancestor of HEAD, its file still absent
  at HEAD, remote branch still resolving to it. Freezes: probe
  2026-12-12T04:47:46Z (P) and clone HEAD committer
  2026-12-12T04:53:05Z (M).
- **PLAN:** (1) stand-down check: slug absent from `studies/` and no
  landed commit for it (file-history log empty, measured 2026-12-12);
  (2) verify the landed squash by ancestor + blob, and the old commit's
  non-landing by non-ancestor + absent file + live remote tip; (3) build
  the note chain with P/M/Q/D labels and compute every interval with
  stdlib `datetime`; (4) run the brief CHECK, the freshness tool and
  the full suite; (5) hold each DONE-WHEN line against the file.
- **DONE-10/10:** file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave33-landing-1212.md`
  >= 5 with count recorded; freshness tool exit 0 (no STALE); evidence
  table carries this row id with timestamps, LANDED sha `2a068a14` and
  P/M/Q/D labels; READY->LANDED stated as a bracket with bounds named;
  first-try verdict with its search stated; ranked conclusion with
  named winner and first step; `git status` shows only this file; full
  suite output recorded verbatim.

One-sentence answer: **this row flipped 125 s after its landed commit
inside a uniform eleven-row batch, but its READY sha `04e98271201a` is
again unresolvable in this clone and the old row's READY was 57421 s
old and still unlanded at that flip — so landing is still proven per
row-id by blob+ancestor, never by the note's sha string or the seat.**

## Question

Eleven git rows flipped done in 22 s on 2026-12-12 (brief, P: git1
04:41:23Z … git9 04:41:45Z), zeroing eleven seats; the leader probe at
2026-12-12T04:47:46Z found OPEN=0 for this seat (P). For seat git4:
what does its landed row's chain prove, what is the honest
READY->LANDED latency, and what should a lander do about the old
blocked row whose READY stands beside a third landed same-seat row?

Deciding terms:

- **Per-row state.** The gate decides one row's note list
  (`superleader/land_gate.py:110-113`): newest READY + SEEN before + no
  FIX after (`superleader/land_gate.py:134-147`). No code flips a
  second row id when one row lands.
- **Squash equivalence** is ancestor-of-HEAD plus identical blob for
  the file, not sha equality (a squash necessarily has a new sha).
- **Two clocks, never merged.** Git committer times and hub done_at
  times are labelled separately; intervals inside one clock are
  derived (D), and the one cross-clock leg (squash commit -> hub done
  flip) is stated only where the brief supplies the done end for the
  same row, as in the predecessor (`studies/git4-wave27b-landing-1212.md:83-86`).

## Evidence table

P = prompt-supplied (fill11 brief), M = measured in this clone
2026-12-12 at HEAD `f4ea304727ec` (committer 2026-12-12T04:53:05Z),
Q = quoted from an in-tree study's own measured run, D = derived by
stdlib `datetime` from quoted clocks.

| # | Row / artifact | At-time (UTC) | Evidence | Kind |
|---|---|---|---|---|
| E1 | `t_2612120253143f6a08` (fill3 study row, seat git4) | done 2026-12-12T04:41:29Z, fourth of eleven flips 2026-12-12T04:41:23Z-04:41:45Z | Fill11 allocation + intro (P); prior row filed 2026-12-12T02:53:14Z by row-id decode (D, house `YYMMDDHHMMSS` pattern as at `studies/git3-wave27b-landing-1212.md:12`) | P+D |
| E2 | Landed commit `2a068a14c507a51d524061c35393fd0c77a726d0` | 2026-12-12T04:39:24Z (= 2026-12-11T23:39:24-05:00) | Author/committer `B4L Fleet <fleet@b4l.invalid>`; subject `SL-GOAL study git4-wave27b-landing-1212 [fill3] (burst agent git4, row t_2612120253143f6a08)`; parent `86c8e7c730bf` (git10); 1 file, 301 insertions | M |
| E3 | Squash equivalence | read 2026-12-12, HEAD `f4ea304727ec` | `git merge-base --is-ancestor 2a068a14 HEAD` exit 0; blob at 2a068 = blob at HEAD = `3d703c0358623e93ca003210d360ed0eb123e527` for `studies/git4-wave27b-landing-1212.md` | M |
| E4 | READY line inside the landed file | in tree at HEAD | `READY burst/t_2612120253143f6a08 04e98271201a` (`studies/git4-wave27b-landing-1212.md:298`); `04e98271201a` is not a resolvable object in this clone (`git cat-file -t` exit 128, measured 2026-12-12), so the exact READY at-time and by-whom are not quotable here | M |
| E5 | Fill3 hub chain (BURST 404 -> mirror -> READY -> LANDED) | not in clone | Brief allocation states "(fill3 chain as git3)"; predecessor states hub SEEN/BURST texts unreadable in clone (`studies/git4-wave27b-landing-1212.md:28-31,271-273`). No mirror-lag number is quotable from readable sources | P+Q |
| E6 | `t_261211022142176eae` (OLD row) HELP -> repair -> READY | HELP 2026-12-11T11:23:39Z; commit `914304e9b5e3c92cb2893421f50809d20b2b9cce` 2026-12-11T12:43:00Z; READY 2026-12-11T12:44:28Z naming `914304e9b5e3` | Predecessor chain (`studies/git4-wave27b-landing-1212.md:102,135-141`), unchanged | Q |
| E7 | OLD commit still never landed | read 2026-12-12, HEAD `f4ea304727ec` | `git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1; `git ls-tree HEAD studies/ready-wave-composition-1210.md` prints nothing (file absent at HEAD); `origin/burst/t_261211022142176eae` still resolves to `914304e9b5e3c92cb2893421f50809d20b2b9cce` | M |
| E8 | Cohort parent chain (eleven) | 2026-12-12T04:39:18Z-04:39:35Z (17 s) | Measured: `6600cf99` git1 04:39:18Z -> `673ad4eb` git22 04:39:21Z -> `86c8e7c7` git10 04:39:22Z -> `2a068a14` git4 04:39:24Z -> `640c05b2` git5 04:39:26Z -> `ca098873` git2 04:39:27Z -> `3eef2590` git3 04:39:29Z -> `d67e4252` git7 04:39:30Z -> `adeaeb08` git6 04:39:32Z -> `5e37979b` git8 04:39:34Z -> `04e1ca78` git9 04:39:35Z, each the next one's parent on origin/main | M |
| E9 | Coded gate / parser | read 2026-12-12 | `decide(notes)`: newest READY decides, SEEN-before required, FIX-after holds (`superleader/land_gate.py:110-159`); kinds READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:96-104`) — HELP is never a gate kind | M |
| E10 | This replacement row | filed 2026-12-12T04:48:00Z (row-id decode, D); probe 2026-12-12T04:47:46Z OPEN=0 (P) | `t_261212044800e900ee` allocation in fill11 brief; 14 s after the probe stamp, 391 s after this seat's flip 2026-12-12T04:41:29Z (D on P) | P+D |

## Chain replay (this row, and the old row beside it)

### Landed row `t_2612120253143f6a08`: filed -> READY -> squash -> done

| Stage | Event | At-time (UTC) | Elapsed |
|---|---|---|---|
| L1 | Filed (row-id decode, E1) | 2026-12-12T02:53:14Z | — |
| L2 | READY naming branch tip `04e98271201a` (E4); claim/SEEN/mirror instants unreadable here (E5) | unknown, inside [L1, L3] | bracket only |
| L3 | Squash commit `2a068a14` created (E2) | 2026-12-12T04:39:24Z | 6370 s after L1 (D) |
| L4 | Hub done flip (E1) | 2026-12-12T04:41:29Z | squash->done 125 s (D, both ends quoted); filed->done 6495 s (D); READY->done < 6495 s, no point value quotable (D on bracket) |

First-try: yes, within readable evidence. `git log --all
--grep=t_2612120253143f6a08` returns exactly one commit (`2a068a14`,
measured 2026-12-12); no second commit names this row, and no FIX
commit exists in git history for it. Caveat, labelled: a hub FIX note
would not be visible in this clone, so the claim is "no FIX in any
readable source", not "no FIX ever posted" (same bound as the
predecessor, `studies/git4-wave27b-landing-1212.md:128-131`).
Brief-404/mirror lag: stated only as the brief's "(fill3 chain as
git3)" label (E5); no readable source in this clone timestamps a
BURST 404 or a mirror catch-up for this row, so no lag is claimed.

### Old row `t_261211022142176eae`: HELP -> repair -> READY -> (still nothing)

Stage times O1-O4 unchanged (E6: READY 2026-12-11T12:44:28Z naming
`914304e9b5e3`). New measurements this run:

| Stage | Event | At-time (UTC) | Elapsed after O4 |
|---|---|---|---|
| O5 | Still blocked at this row's flip (E1, E7) | 2026-12-12T04:41:29Z | 57421 s = 15h57m01s (D) |
| O6 | Still unlanded at this clone's HEAD committer time (E7) | 2026-12-12T04:53:05Z | 58117 s after O4 (D) |

First-try: no, in the landing sense — unchanged from the predecessor,
now for the third landed same-seat row: the predecessor's own row
landed 2026-12-12T02:41:58Z (Q), this row 2026-12-12T04:41:29Z (P),
and `914304e9b5e3` is still a non-ancestor with its file absent at
HEAD (E7). The seat-level read "git4 landed" remains false for this
row-id.

## Cohort reading: a uniform batch proves less than it looks

The eleven assigned flips give a near-uniform squash->done leg
(measured 2026-12-12, D on P+M clocks): git1 125 s (04:39:18Z ->
04:41:23Z), git22 124 s, git10 125 s, git4 125 s (04:39:24Z ->
04:41:29Z), git5 125 s, git2 126 s, git3 126 s, git7 127 s, git6
128 s, git8 128 s, git9 130 s (04:39:35Z -> 04:41:45Z), in the same
order as the parent chain E8. The 22 s hub window and the 17 s git
window are one batch drain, not eleven independent latencies. What
the uniform leg does *not* prove: READY->LANDED uniformity. This
row's READY instant is not quotable at all (E4/E5), so its
READY->done leg is bounded only by filed->done (6495 s); quoting the
125 s batch leg as "READY->LANDED latency" would manufacture a
number the notes do not contain. This is the second consecutive
wave on this seat with the same shape (predecessor: 13 s git / 11 s
hub / ~145 s legs, `studies/git4-wave27b-landing-1212.md:154-169`).

## Sources

Reference date is the study date at the top. Tool sources within 60
days; method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (2a068 ancestor/blob, 914 non-ancestor, eleven-commit parent chain) | 2026-12-12 | commands in E2/E3/E7/E8 run 2026-12-12, HEAD `f4ea304727ec` | tool (60d) | Squash equivalence; old commit never landed; cohort order |
| 2 | tool, predecessor git4 landing audit (this row's READY carrier) | 2026-12-12 | `studies/git4-wave27b-landing-1212.md:298` (`READY burst/t_2612120253143f6a08 04e98271201a`), landed as 2a068 2026-12-12T04:39:24Z | tool (60d) | This row's READY line; its unresolvable sha (E4) |
| 3 | tool, predecessor git4 landing audit, chain + old-row stages | 2026-12-12 | `studies/git4-wave27b-landing-1212.md:88-152` | tool (60d) | Old-row O1-O4 (E6); hub-notes-unreadable bound (E5) |
| 4 | tool, git3 wave27b landing audit (sibling fill3 row) | 2026-12-12 | `studies/git3-wave27b-landing-1212.md:12,63,69-71` | tool (60d) | Row-id filed decode convention; notes_of drops `at` epoch |
| 5 | tool, git6 wave27b landing audit (sibling fill3 row) | 2026-12-12 | `studies/git6-wave27b-landing-1212.md:5,99,115` | tool (60d) | Claim/SEEN/READY absence named identically on sibling rows |
| 6 | tool, fill11 brief allocations (done clocks, probe) | 2026-12-12 | eleven done stamps 2026-12-12T04:41:23Z-04:41:45Z; probe 2026-12-12T04:47:46Z OPEN=0 | tool (60d) | E1/E10 done + probe clocks (P) |
| 7 | tool, land gate + note parser read this run | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | tool (60d) | Per-row gate unit; HELP not a gate kind |
| 8 | method, freshness age classes (60d tool / 2y method) | 2026-12-12 | `tools/study_freshness_check.py:30,73-77` | method (2y) | This table's classes |

## Findings

1. **The landed leg is proven from git objects, twice over.** Ancestor
   (exit 0) + identical blob `3d703c03…` at HEAD (E3) proves the
   payload is on main byte-for-byte, despite the READY sha
   `04e98271201a` (E4) being unresolvable in this clone. Trust the
   blob, never the sha string in the note.
2. **READY->LANDED for this row is a bracket, not a point — wider
   than the predecessor's.** No probe bracket for this row's READY
   exists in readable sources (E5), so only filed->done 6495 s
   bounds it. The squash->done leg (125 s) is exact; any
   single-number READY latency quoted for this row would be invented.
3. **The unreachable READY sha recurs.** Predecessor READY
   `22b63f2f24e8` was unresolvable (Q, E4's predecessor note at
   `studies/git4-wave27b-landing-1212.md:100`); this row's
   `04e98271201a` is unresolvable too (E4, measured). Two consecutive
   waves on this seat shipped READY notes naming objects a fresh
   clone cannot resolve — the note itself is not proof.
4. **The batch hides the variance, again.** Eleven commits in 17 s
   and eleven flips in 22 s with 124-130 s legs look uniform; the
   READY ends are unquoted, so per-row waits are unknown up to the
   filed->done spans. Batch uniformity is a property of the drain,
   not of the rows (second occurrence, Cohort reading).
5. **The old row's double-state recurs a third time.** A third
   same-seat row has landed while `914304e9b5e3` stands unlanded
   (E7): at this flip its READY was 57421 s old. The seat-level read
   "git4 landed" has been false for one of its rows for 58117 s at
   HEAD committer time (D).
6. **First-try splits by row, again.** This row: one commit, no
   readable FIX (bounded claim above). Old row: HELP -> repair ->
   READY -> nothing. A seat-level first-try rate merging them is
   invented.

## Proven math (flagged, any age)

- Interval arithmetic only, all recomputed with stdlib `datetime`:
  125 s = 2m05s; 6370 s = 1h46m10s; 6495 s = 1h48m15s; 57421 s =
  15h57m01s; 58117 s = 16h08m37s; cohort legs 124-130 s; windows
  17 s (git) and 22 s (hub). Settled arithmetic, any age — not dated
  sources.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **C1** false-close
avoided (0.40) · **C2** stale READY surfaced fast (0.30) · **C3**
per-row latency truth kept (0.20) · **C4** cost to run (0.10,
5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every landing batch + reachable READY proof: verify each squash by blob+ancestor, stamp READY at-time on the row, and list same-seat rows still READY-not-landed, flipping/re-queuing/closing-superseded each by id (winner) | 5 | 5 | 5 | 4 | **4.90** |
| B. Assume seat landed => all its rows done | 1 | 1 | 2 | 5 | 1.60 |
| C. Trust the READY note's sha string as landing proof | 2 | 2 | 2 | 5 | 2.30 |
| D. Leave stale rows; next census notices | 3 | 1 | 2 | 5 | 2.40 |

Arithmetic: A = 2.00+1.50+1.00+0.40 = 4.90. B = 0.40+0.30+0.40+0.50 =
1.60. C = 0.80+0.60+0.40+0.50 = 2.30. D = 1.20+0.30+0.40+0.50 = 2.40.

**Winner: Option A.** It is the only option that reads state in the
unit the gate decides (row-id, Finding 5), keeps latency honest
(Finding 2), and stops treating an unreachable sha string as proof
(Finding 3). This is the predecessor's winner
(`studies/git4-wave27b-landing-1212.md:236-246`), now with second
occurrences of both the unreachable-sha fault and the uniform-batch
fault on the same seat as evidence — under the kit rule for a fault
corrected twice, the sweep + reachable-READY proof should become a
check (a test or hook that fails red on {READY sha not resolvable in
clone} or {seat landed} AND {same seat has a READY >1800 s old with
no LANDED note}), not stay a sentence in notes. B is refuted by
E7/O5 directly. C is refuted by E4 twice (Finding 3). D produced
57421 s of standing READY beside three landings.

### Winner checklist (do in this order, per landing batch)

1. **Verify each squash by blob + ancestor**, never by note sha (E3, E4).
2. **Quote READY->LANDED per row as a bracket** when the READY instant
   is unquoted (E4/E5); never substitute the batch's squash->done leg.
3. **Enumerate same-seat rows still blocked or READY-not-landed** at
   the flip instant; post the decisive note per row-id (LANDED /
   re-queued / superseded-naming-the-landed-row) with its at-time.
4. **Re-probe by row-id after the batch**; "seat at zero open" at the
   2026-12-12T04:47:46Z probe (P) is not evidence any single old row
   flipped.

## First executable step

Follow-up builder row: a per-seat sweep check (stdlib only) over row
notes that flags {seat has a LANDED row} AND {same seat has a row
whose newest READY is >1800 s old with no LANDED note}, plus a
READY-reachability check that its named sha resolves in the clone;
emitting row-ids. Tests: git4 pattern (landed row + old READY
standing) -> flag old id; READY sha unresolvable -> flag; old row
flipped superseded -> no flag; FIX-after-READY -> hold, no flag.
This row changes no code: its deliverable is this audit.

## Risks and open questions

- **Hub note texts not in clone.** Claim/SEEN/BURST notes and any FIX
  on either row are unreadable here; first-try, mirror lag and the
  exact READY instants are bounded to readable sources, labelled above.
- **Why the old READY never landed is unknown.** Never selected vs
  superseded vs held cannot be distinguished from git objects alone
  (E7 proves outcome only); a board-notes export would settle it.
- **READY sha `04e98271201a` unresolvable** in this clone (E4); the
  squash equivalence rests on ancestor + blob (E3), not that string.
- **Remote-ref read is fetch-time.** `origin/burst/t_261211022142176eae`
  = `914304e9b5e3…` as fetched before 2026-12-12; re-fetch before
  acting on it.

## FILES

- studies/git4-wave33-landing-1212.md (new; this row's only file)

## Check lines

Filled at commit time on this branch (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave33-landing-1212.md` -> `47` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave33-landing-1212.md` -> `studies/git4-wave33-landing-1212.md: dated=12 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Git status: `git status --short` -> `?? studies/git4-wave33-landing-1212.md` only.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 164.37s` (exit 0). This row changes no code.

## READY

READY burst/t_261212044800e900ee a475ea2aab9f

(The sha names the commit carrying this study's check lines; this final
commit adds only this READY line.)
