# git4 wave27b landing audit: a second landed row, the old READY still unlanded

Slug: `git4-wave27b-landing-1212` · Study date: 2026-12-12 · Seat: git4 ·
Rows: `t_261212015014535077` (landed, done 2026-12-12T02:41:58Z) and
`t_261211022142176eae` (old, READY note standing, still blocked)

FILES: studies/git4-wave27b-landing-1212.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; that file does
not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so the 5-part note ships inside this file, as
in the landed predecessor (`studies/git4-help-ready-landing-1212.md:7-41`).

- **ASKS:** Audit seat git4's fill21 row `t_261212015014535077` (done
  2026-12-12T02:41:58Z, brief clock) in the four-row flip window
  2026-12-12T02:41:47Z-02:41:58Z (11 s), and set it against the old blocked
  row `t_261211022142176eae`, whose READY note of 2026-12-11T12:44:28Z
  still stands (predecessor study, `studies/git4-help-ready-landing-1212.md:3,86`).
  Common audit: claim/SEEN -> READY at/by/sha -> LANDED sha/at, READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources and a ranked
  conclusion. Done when: evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion (first = do first), one file only.
- **BEST:** Reuse the predecessor's per-row-id method and re-measure it:
  the predecessor landed as `f218ccf4` and its own file is the READY
  carrier for this row (`studies/git4-help-ready-landing-1212.md:254`), so
  the chain is checkable from git objects in this clone. Hub SEEN/BURST/FIX
  note texts are not in this clone (`.superleader/` is gitignored), so
  latencies the hub clocks would split are stated as brackets, never
  invented.
- **DATA:** Brief clocks (P): done 2026-12-12T02:41:58Z for this row,
  four flips 2026-12-12T02:41:47Z-02:41:58Z, leader probe
  2026-12-12T02:53:02Z OPEN=1 after git1 was re-covered. Git clocks
  measured 2026-12-12T04:02:08Z at HEAD `a6574fd07902` (committer
  2026-12-12T03:53:11Z): landed commit `f218ccf47ac8` at
  2026-12-12T02:39:33Z, parent chain git1 -> git3 -> git6 -> git4 over
  2026-12-12T02:39:20Z-02:39:33Z (13 s); old commit `914304e9b5e3` still
  not an ancestor of HEAD, its file still absent at HEAD, remote branch
  still resolving to it. READY bracket 2026-12-12T02:11Z-02:14Z quoted
  (Q) from the 2026-12-12T02:34:33Z probe (`studies/git9-wave27-landing-1212.md:78`).
  Freezes: probe 2026-12-12T02:53:02Z (P) and clone HEAD
  2026-12-12T03:53:11Z (M).
- **PLAN:** (1) stand-down check: slug absent from `studies/` and no
  landed commit for it (measured 2026-12-12, file not found); (2) verify
  the landed squash by ancestor + blob, and the old commit's non-landing
  by non-ancestor + absent file + live remote tip; (3) build both note
  chains with P/M/Q labels and compute every interval with stdlib
  `datetime`; (4) checker runs the brief CHECK, the freshness tool and
  the full suite; (5) hold each DONE-WHEN line against the file.
- **DONE-10/10:** file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave27b-landing-1212.md`
  >= 5 with count recorded; freshness tool exit 0 (no STALE); evidence
  table carries both row ids with timestamps, LANDED sha `f218ccf4` and
  P/M/Q labels; READY->LANDED stated as a measured leg or an explicit
  bracket with bounds named; first-try verdict with its search stated;
  ranked conclusion with named winner and first step; `git status`
  shows only this file; full suite output recorded verbatim.

One-sentence answer: **the landed row flipped 145 s after its squash
commit, inside a uniform four-row batch, but at that same instant the old
row's READY was 50250 s old and still unlanded — so a second landing on
this seat proved again that landing is per row-id, and the seat-level
read "git4 landed" is false for the old row.**

## Question

Four git rows flipped done in 11 s on 2026-12-12T02:41:47Z-02:41:58Z
(brief, P), zeroing git1/git3/git4/git6; git1 was re-covered before the
2026-12-12T02:53:02Z probe (OPEN=1). For seat git4: what does its landed
row's chain prove, what is the honest READY->LANDED latency, and what
should a lander do about the old blocked row whose READY note stands
beside two landed same-seat rows?

Deciding terms:

- **Per-row state.** The gate decides one row's note list
  (`superleader/land_gate.py:110-113`): newest READY + SEEN before + no
  FIX after (`superleader/land_gate.py:134-147`). No code flips a second
  row id when one row lands.
- **Squash equivalence** is ancestor-of-HEAD plus identical blob for the
  file, not sha equality (a squash necessarily has a new sha).
- **Two clocks, never subtracted across.** Git committer times and hub
  done_at times are labelled separately below; intervals inside one
  clock are derived (D), intervals across clocks are stated only where
  the brief supplies both ends for the same row.

## Evidence table

P = prompt-supplied (fill3 brief), M = measured in this clone
2026-12-12T04:02:08Z at HEAD `a6574fd07902`, Q = quoted from an in-tree
study's own measured run, D = derived by stdlib `datetime` from quoted
clocks.

| # | Row / artifact | At-time (UTC) | Evidence | Kind |
|---|---|---|---|---|
| E1 | `t_261212015014535077` (fill21 study row, seat git4) | done 2026-12-12T02:41:58Z, last of four flips 2026-12-12T02:41:47Z-02:41:58Z (11 s) | Fill3 allocation + intro (P); git3 done 2026-12-12T02:41:49Z and git6 done 2026-12-12T02:41:54Z in the same brief | P |
| E2 | Landed commit `f218ccf47ac8632890149251aa782ca049a355e1` | 2026-12-12T02:39:33Z (= 2026-12-11T21:39:33-05:00) | Author/committer `B4L Fleet <fleet@b4l.invalid>`; subject `SL-GOAL study git4-help-ready-landing-1212 [fill21] (burst agent git4, row t_261212015014535077)`; parent `80b5d251b077` (git6); 1 file, 257 insertions | M |
| E3 | Squash equivalence | read 2026-12-12T04:02:08Z, HEAD `a6574fd07902` | `git merge-base --is-ancestor f218ccf4 HEAD` exit 0; blob at f218 = blob at HEAD = `b814baeb6c99b1804f1d5b36ce8238cd41434d80` for `studies/git4-help-ready-landing-1212.md` | M |
| E4 | READY line inside the landed file | in tree at HEAD | `READY burst/t_261212015014535077 22b63f2f24e8` (`studies/git4-help-ready-landing-1212.md:254`); `22b63f2f24e8` is not a resolvable object in this clone (`git cat-file -t` fails, measured 2026-12-12), so the exact READY at-time is not quotable here | M |
| E5 | READY bracket for the five awaiting rows | READYs 2026-12-12T02:11Z-02:14Z, probe 2026-12-12T02:34:33Z | Brief (B) quoted at `studies/git9-wave27-landing-1212.md:78`: 5 READY rows awaiting verdicts (git1/git3/git4/git5/git6, READYs 2026-12-12T02:11Z-02:14Z) | Q |
| E6 | `t_261211022142176eae` (OLD row) HELP -> repair -> READY | HELP 2026-12-11T11:23:39Z; commit `914304e9b5e3c92cb2893421f50809d20b2b9cce` 2026-12-11T12:43:00Z; READY 2026-12-11T12:44:28Z naming `914304e9b5e3` | Predecessor chain (`studies/git4-help-ready-landing-1212.md:82-84,106-114`); commit re-measured 2026-12-12: author git4, parent `4db478dc8d8b`, 1 file, 217 insertions (`studies/ready-wave-composition-1210.md`) | M+Q |
| E7 | OLD commit still never landed | read 2026-12-12T04:02:08Z, HEAD `a6574fd07902` | `git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1; `git ls-tree HEAD studies/ready-wave-composition-1210.md` prints nothing (file absent at HEAD); `origin/burst/t_261211022142176eae` still resolves to `914304e9b5e3c92cb2893421f50809d20b2b9cce` | M |
| E8 | Cohort parent chain | 2026-12-12T02:39:20Z-02:39:33Z (13 s) | Measured: `9b73fa4d` (git1, 2026-12-12T02:39:20Z) -> `951422b1` (git3, 02:39:25Z) -> `80b5d251` (git6, 02:39:29Z) -> `f218ccf4` (git4, 02:39:33Z), each the next one's parent; same four shas recorded post-freeze at `studies/git30-wave27-landing-1212.md:145-147,169` | M+Q |
| E9 | Coded gate / parser | read 2026-12-12 | `decide(notes)`: newest READY decides, SEEN-before required, FIX-after holds (`superleader/land_gate.py:110-159`); kinds READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:96-104`) — HELP is never a gate kind | M |

## Chain replay (both rows)

### Landed row `t_261212015014535077`: filed -> READY -> squash -> done

| Stage | Event | At-time (UTC) | Elapsed |
|---|---|---|---|
| L1 | Filed (row-id decode `261212015014`, the house decode of the nine sibling studies) | 2026-12-12T01:50:14Z | — |
| L2 | READY naming branch tip `22b63f2f24e8` (E4), inside bracket E5 | 2026-12-12T02:11Z-02:14Z (Q) | 1246-1426 s after L1 (D on Q) |
| L3 | Squash commit `f218ccf4` created (E2) | 2026-12-12T02:39:33Z | READY->squash 1533-1713 s (D on Q; see note) |
| L4 | Hub done flip (E1) | 2026-12-12T02:41:58Z | squash->done 145 s (D, both ends quoted); READY->done 1678-1858 s (D on Q) |

Note on L3 arithmetic: 2026-12-12T02:14:00Z -> 02:39:33Z = 1533 s and
2026-12-12T02:11:00Z -> 02:39:33Z = 1713 s; the READY->done leg is
1533+145 = 1678 s to 1713+145 = 1858 s (D). Filed->done total =
3104 s (D); READY->done is 54-60% of it.

First-try: yes, within readable evidence. `git log --all
--grep=t_261212015014535077` returns exactly one commit (`f218ccf4`,
measured 2026-12-12); no second commit and no FIX commit names this
row, and the landed file's six FIX mentions are generic gate prose
(`studies/git4-help-ready-landing-1212.md:61,87,99-104,171,223,228`),
not a FIX note on this row. Caveat, labelled: a hub FIX note would not
be visible in this clone, so the claim is "no FIX in any readable
source", not "no FIX ever posted" (same bound as the predecessor,
`studies/git4-help-ready-landing-1212.md:102-104`).

### Old row `t_261211022142176eae`: HELP -> repair -> READY -> (still nothing)

| Stage | Event | At-time (UTC) | Elapsed |
|---|---|---|---|
| O1 | Filed (row-id decode) | 2026-12-11T02:21:42Z | — |
| O2 | HELP blocked, tests-red ground (E6) | 2026-12-11T11:23:39Z | 32517 s after O1 (D) |
| O3 | Repair commit `914304e9b5e3` (E6) | 2026-12-11T12:43:00Z | 4761 s after O2 (D) |
| O4 | READY naming `914304e9b5e3` (E6) | 2026-12-11T12:44:28Z | 88 s after O3; 4849 s after O2 (D) |
| O5 | Still blocked at the landed row's flip (E1, E7) | 2026-12-12T02:41:58Z | 50250 s (13h57m30s) after O4, no LANDED flip (D) |
| O6 | Still unlanded at this clone's freeze (E7) | HEAD 2026-12-12T03:53:11Z | 54523 s (15h08m43s) after O4 (D) |

First-try: no, in the landing sense — unchanged from the predecessor.
The repair-to-READY half worked (O2->O4, 4849 s), but the READY never
converted: at both the 2026-12-12T02:41:58Z flip and the
2026-12-12T03:53:11Z freeze the commit is a non-ancestor, its file is
absent at HEAD, and the remote branch tip is still the unlanded commit
(E7). This row is now the *second* landed same-seat row beside that
standing READY (the predecessor's own row `t_2612120048278985d0` landed
2026-12-12T01:43:09Z, `studies/git4-help-ready-landing-1212.md:78`), so
the double-state is no longer a one-off on this seat.

## Cohort reading: a uniform batch proves less than it looks

The three assigned flips give a near-uniform squash->done leg
(measured 2026-12-12, D on P+M clocks): git3 144 s
(2026-12-12T02:39:25Z -> 02:41:49Z), git6 145 s (02:39:29Z ->
02:41:54Z), git4 145 s (02:39:33Z -> 02:41:58Z), in the same commit
order as the parent chain E8. Git1's exact flip instant is not supplied
for this seat (only the window 2026-12-12T02:41:47Z-02:41:58Z), so its
leg is bounded 147-158 s, not assigned. The 11 s hub window and the
13 s git window are therefore one batch drain, not four independent
latencies. What the uniform leg does *not* prove: READY->LANDED
uniformity. The READY bracket E5 spans 180 s (2026-12-12T02:11Z-02:14Z),
so per-row READY->done legs span 1678-1858 s for this row and differ
across the cohort by construction; quoting the 145 s batch leg as
"READY->LANDED latency" would manufacture a number the notes do not
contain. The honest statement is the bracket above.

## Sources

Reference date is the study date at the top. Tool sources within 60
days; method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (f218 ancestor/blob, 914 non-ancestor, parent chain, remote ref) | 2026-12-12 | commands in E2/E3/E7/E8 run 2026-12-12T04:02:08Z, HEAD `a6574fd07902` | tool (60d) | Squash equivalence; old commit never landed; cohort order |
| 2 | tool, predecessor git4 landing audit (the landed row's own file) | 2026-12-12 | `studies/git4-help-ready-landing-1212.md:3,7-47,254` (landed as f218, 2026-12-12T02:39:33Z) | tool (60d) | This row's READY line; old-row chain O1-O4 |
| 3 | tool, wave27 landing audit with post-freeze block | 2026-12-12 | `studies/git30-wave27-landing-1212.md:141-147,169` | tool (60d) | Four post-freeze commits 2026-12-12T02:39:20Z-02:39:33Z; 02:34:33Z probe context |
| 4 | tool, wave27 landing audit (READY-awaiting probe) | 2026-12-12 | `studies/git9-wave27-landing-1212.md:78` (probe 2026-12-12T02:34:33Z) | tool (60d) | READY bracket 2026-12-12T02:11Z-02:14Z (E5) |
| 5 | tool, git3 SL-E landing audit (cohort sibling row) | 2026-12-12 | `studies/git3-sle-landing-1212.md:1-13` (row `t_2612120150128d10b9`, commit `951422b1` 2026-12-12T02:39:25Z) | tool (60d) | Cohort sibling leg 144 s; row-id decode convention |
| 6 | tool, git6 wave landing audit (cohort sibling row) | 2026-12-12 | `studies/git6-wave-landing-1212.md:1-13` (row `t_261212013308434f58`, commit `80b5d251` 2026-12-12T02:39:29Z) | tool (60d) | Cohort sibling leg 145 s; parent-chain link into f218 |
| 7 | tool, land gate + note parser read this run | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | tool (60d) | Per-row gate unit; HELP not a gate kind |
| 8 | method, freshness age classes (60d tool / 2y method) | 2026-12-12 | `tools/study_freshness_check.py:30,73-77` | method (2y) | This table's classes |

## Findings

1. **The landed leg is proven from git objects, twice over.** Ancestor
   (exit 0) + identical blob `b814baeb…` at HEAD (E3) proves the payload
   is on main byte-for-byte, despite the READY sha `22b63f2f24e8` (E4)
   being unresolvable in this clone. Trust the blob, never the sha
   string in the note.
2. **READY->LANDED for this row is a bracket, 1678-1858 s, not a point.**
   The squash->done leg (145 s) is exact; the READY instant exists only
   as the 2026-12-12T02:11Z-02:14Z probe bracket (E5). Any single-number
   latency quoted for this row would be invented.
3. **The batch hides the variance.** Four commits in 13 s and four
   flips in 11 s with ~145 s legs look uniform; the READY ends span
   180 s, so the true per-row waits differ by up to that span. Batch
   uniformity is a property of the drain, not of the rows.
4. **The old row's double-state recurs.** A second same-seat row has
   now landed while `914304e9b5e3` stands unlanded (E7, O5/O6): at the
   flip instant its READY was 50250 s old. Whatever the lander's reason
   (never selected vs superseded vs held — unreadable here), the
   seat-level read "git4 landed" has been false for one of its rows for
   15h08m43s at freeze (D).
5. **First-try splits by row, again.** Landed row: one commit, no
   readable FIX (bounded claim above). Old row: HELP -> repair -> READY
   -> nothing. A seat-level first-try rate merging them is invented.

## Proven math (flagged, any age)

- Interval arithmetic only, all recomputed with stdlib `datetime`:
  145 s = 2m25s; 1678-1858 s = 27m58s-30m58s; 3104 s = 51m44s;
  50250 s = 13h57m30s; 54523 s = 15h08m43s; 4849 s = 1h20m49s.
  Settled arithmetic, any age — not dated sources.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **C1** false-close
avoided (0.40) · **C2** stale READY surfaced fast (0.30) · **C3**
per-row latency truth kept (0.20) · **C4** cost to run (0.10,
5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every landing batch: list same-seat rows still blocked/READY-not-landed and flip, re-queue or close-superseded each by id, with the READY bracket quoted (winner) | 5 | 5 | 5 | 4 | **4.90** |
| B. Assume seat landed => all its rows done | 1 | 1 | 2 | 5 | 1.60 |
| C. Cherry-pick the stale READY commit without a supersession check | 2 | 3 | 2 | 3 | 2.40 |
| D. Leave stale rows; next census notices | 3 | 1 | 2 | 5 | 2.40 |

Arithmetic: A = 2.00+1.50+1.00+0.40 = 4.90. B = 0.40+0.30+0.40+0.50 =
1.60. C = 0.80+0.90+0.40+0.30 = 2.40. D = 1.20+0.30+0.40+0.50 = 2.40.

**Winner: Option A.** It is the only option that reads state in the
unit the gate decides (row-id, Finding 4) and it keeps the latency
honest (Finding 2): the sweep names the old row explicitly instead of
letting a uniform batch flip (Finding 3) imply it converted. This is
the predecessor's winner (`studies/git4-help-ready-landing-1212.md:196`),
now with a second occurrence on the same seat as evidence — under the
kit rule for a fault corrected twice, the sweep should become a check
(a test or hook that fails red on {seat landed} AND {same seat has a
READY >1800 s old with no LANDED note}), not stay a sentence in notes.
B is refuted by E7/O5 directly. C risks landing a superseded payload.
D produced 50250 s of standing READY beside two landings.

### Winner checklist (do in this order, per landing batch)

1. **Verify each squash by blob + ancestor**, never by note sha (E3, E4).
2. **Quote READY->LANDED per row as a bracket** when the READY instant
   is probe-only (E5); never substitute the batch's squash->done leg.
3. **Enumerate same-seat rows still blocked or READY-not-landed** at
   the flip instant; post the decisive note per row-id (LANDED /
   re-queued / superseded-naming-the-landed-row) with its at-time.
4. **Re-probe by row-id after the batch**; "seat at zero open" after a
   re-cover (2026-12-12T02:53:02Z probe, P) is not evidence any single
   old row flipped.

## First executable step

Follow-up builder row: a per-seat sweep check (stdlib only) over row
notes that flags {seat has a LANDED row} AND {same seat has a row whose
newest READY is >1800 s old with no LANDED note}, emitting row-ids;
tests: git4 pattern (landed row + old READY standing) -> flag old id;
old row flipped superseded -> no flag; FIX-after-READY -> hold, no
flag. This row changes no code: its deliverable is this audit.

## Risks and open questions

- **Hub note texts not in clone.** SEEN/BURST notes and any FIX on
  either row are unreadable here; first-try and the exact READY instants
  are bounded to readable sources and the E5 bracket, labelled above.
- **Why O4 never landed is unknown.** Never selected vs superseded vs
  held cannot be distinguished from git objects alone (E7 proves
  outcome only); a board-notes export would settle it.
- **READY sha `22b63f2f24e8` unresolvable** in this clone (E4); the
  squash equivalence rests on ancestor + blob (E3), not on that string.
- **Remote-ref read is fetch-time.** `origin/burst/t_261211022142176eae`
  = `914304e9b5e3…` as fetched before 2026-12-12T04:02:08Z; re-fetch
  before acting on it.

## FILES

- studies/git4-wave27b-landing-1212.md (new; this row's only file)

## Check lines

Filled at commit time on this branch (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave27b-landing-1212.md` -> `62` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave27b-landing-1212.md` -> `studies/git4-wave27b-landing-1212.md: dated=15 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Git status: `git status --short` -> `?? studies/git4-wave27b-landing-1212.md` only.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 132.28s` (exit 0). This row changes no code.

## READY

READY burst/t_2612120253143f6a08 04e98271201a

(The sha names the commit carrying this study's check lines; this final
commit adds only this READY line.)
