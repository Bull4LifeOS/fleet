# git3 last in wave240's seven-row drain: row t_261212221924537fdf landed as de94799 at 2026-12-13T00:12:37Z, LANDED note 00:15:21Z — its filed→SEEN stall was 6696–6875 s (96.25–98.82% of its 6957 s service), while READY→LANDED is only bracketable at 164–261 s

Slug: `git3-wave240-landing-1212` · Date: 2026-12-13 · Seat: git3
This (fill7d, cycle240) row: `t_2612130022540b67a4`, filed 2026-12-13T00:22:54Z (row-id decode)
Audited row: `t_261212221924537fdf` (git3, fill11, cycle231), artifact
`studies/git3-wave231-landing-1212.md` (+324 lines), landed commit
`de947995b2166267b12710aa3a200f8b64e0af28` at 2026-12-13T00:12:37Z,
LANDED note 00:15:21Z per brief.

FILES: `studies/git3-wave240-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T01:18:52Z: `git status --porcelain`
shows ` M opencode.json`, present before this row's first edit — the same
class recorded at `studies/git3-wave231-landing-1212.md:11-18`). It is not
row work, is not staged, and is not committed by this row.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it
is absent in this checkout (re-measured 2026-12-13T01:18:52Z), and
`tools/study_freshness_check.py` is the present tool — the same absence
recorded at `studies/git3-wave231-landing-1212.md:22-28`. Per that
precedent this note ships inside the deliverable; no claim is made that
the named door test passes.

- **ASKS:** audit git3's just-landed row `t_261212221924537fdf` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try
  vs FIX-rounds — then ≥5 dated sources and a ranked fleet lesson with
  the do-first rule first; freeze times stated; no invented number
  (this row's intent + Done-when).
- **BEST:** extend the in-tree method of the audited payload itself,
  `studies/git3-wave231-landing-1212.md` (per-leg G/B/D/M-text tiers,
  freeze times, scored ranked rules), and re-measure the wave240 drain
  in git instead of re-stating the brief: the seven allocated rows are
  one parent chain, so position, span and note-offset are all G.
  What is new here: (1) git3 is 7th of 7 in both commit order and
  LANDED-note order; (2) the brief's "~00:11-13Z" SEEN+READY window
  straddles the landed commit, so READY→LANDED is honestly a bracket,
  tightened only by the land gate's READY-before-land rule; (3) the
  prior git3 study repeats the same seat pattern (longest stall,
  fastest land leg), making the stall a seat property, not a wave blip.
- **DATA:** brief clocks (B): BURST-404 origin fill11, SEEN+READY
  ~00:11-13Z window, LANDED 00:15:21Z, leader probes 00:18:13Z and
  00:20:30Z OPEN=0 each, scoped landed ≥1026 (cycle240), restore targets
  open ≥50 and every-seat ≥1. Git this run (G): committer time, subject,
  parent/child chain, per-file stat and blob equality for `de94799`, the
  six sibling landed commits of wave240, one-commit counts for the
  audited row, HEAD `515968e`. Payload-carried clocks (M-text): git3's
  previous LANDED note 2026-12-12T22:15:16Z. Row-id filing decodes (D).
  All arithmetic recomputed this run with stdlib `datetime`.
- **PLAN:** (1) stand-down check (done-when 0) before the first edit;
  (2) replay the landing in git, parent chain included; (3) per-leg
  evidence table with tiers and freeze times; (4) stage durations and
  wave240 position; (5) findings and scored ranked rules with a winner
  and a first executable step; (6) checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite, each DONE WHEN held
  against output.
- **DONE-10/10:** this file exists on the branch; the evidence table
  carries the row chain with timestamps + LANDED sha and ≥5 dated
  sources (10 carried below); ranked rules ≥3 scored with a winner and
  a first executable step; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave240-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0
  with no STALE line; full suite green with the pass count on the
  RESULT line; `git status` shows only this one studies file added by
  this row (pre-existing harness edit untouched, per the Scope note).

Stand-down (done-when 0), checked 2026-12-13T01:18:52Z before writing —
`ls studies/git3-wave240-landing-1212.md` exits 2, and
`git log --all --oneline -- studies/git3-wave240-landing-1212.md` is
empty (0 lines, re-measured 2026-12-13T01:19:09Z), so no sibling row
landed this slug first and this row writes it. The brief is fully
readable (no BRIEF-MIRROR wait on this row).

## Question

For git3's row — filed 2026-12-12T22:19:24Z, SEEN+READY in a
~00:11-13Z window on 2026-12-13, landed commit 00:12:37Z, LANDED note
00:15:21Z — what chain can honestly be reconstructed, where inside the
seven-row wave240 drain does it sit, how much of its 6957 s service was
its pre-SEEN (BURST-404) stall, what is its READY→LANDED latency, was
it first-try, and what must the fleet do first?

Definitions: **G** = measured in git this run; **B** = brief/hub-stated;
**D** = derived this run by stdlib arithmetic / row-id decode on G+B;
**M-text** = quoted by a file already in this clone; **n/p** = not
published in the brief or this clone. LANDED note = hub `done_at` (B);
committer clock = `git log` time of the landed sha (G) — a subtraction
across them is an offset (D), never a seat leg. Row service =
LANDED − filed (D). filed→SEEN stall = SEEN − filed (D+B).

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-12T22:19:24Z (D); SEEN+READY ~00:11-13Z
  on 2026-12-13 (B, window only); landed commit 2026-12-13T00:12:37Z
  (G); LANDED note 2026-12-13T00:15:21Z (B).
- Wave240: seven landed commits 2026-12-13T00:10:45Z–00:12:37Z span
  112 s (G); LANDED notes 00:14:38Z–00:15:21Z span 43 s (B, the seven
  allocated rows); the brief states the lander zeroed the seven seats
  in 00:14:38Z–00:15:21Z.
- Seat context: git3's previous LANDED note 2026-12-12T22:15:16Z
  (M-text, `studies/git3-wave231-landing-1212.md:127`).
- Zeroing probes 2026-12-13T00:18:13Z and 00:20:30Z, OPEN=0 each (B).
- This row filed 2026-12-13T00:22:54Z (D); worktree HEAD `515968e`
  at reads freeze 2026-12-13T01:19:09Z (G).
- Cycle240 context (B, context only): scoped landed ≥1026; restore
  targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261212221924537fdf` filed (decode `261212221924`) | 2026-12-12T22:19:24Z | D (also M-text payload `:4`) | row id; `studies/git3-wave231-landing-1212.md:4` |
| E2 | Previous git3 LANDED note (row `t_261212173414ba2553`) | 2026-12-12T22:15:16Z | M-text | `studies/git3-wave231-landing-1212.md:127` |
| E3 | Claim instant | n/p | hub-side; `notes_of` drops note `at` in-tree | `burst/supervisor.py:102-106` |
| E4 | BURST-404 block (origin fill11) | mirror-blocked until brief arrived; arrival second n/p | B | this brief allocation (git3 line) |
| E5 | BRIEF-MIRROR / AGENT-PULSE notes | text + seconds n/p in clone | n/p | no board state in clone |
| E6 | SEEN note + pytest line | SEEN clock inside ~00:11-13Z window; line text n/p here (payload's own SEEN block, prospective in-file, says its suite was green — `studies/git3-wave231-landing-1212.md:310-312`) | B clock; M-text shape | this brief; payload `:309-312` |
| E7 | READY at/by/sha | at inside ~00:11-13Z window (B); by n/p; builder sha `da8a3ae5cd6e` recorded in payload `:309` does not resolve in this clone (2026-12-13) — the landed squash below is the canonical sha | B + M-text | this brief; payload `:309,315-319` |
| E8 | Landed commit `de947995b2166267b12710aa3a200f8b64e0af28`: parent `48c2e6f` (git4, 00:12:24Z), child `9f0d767` (git49, 00:12:43Z), 1 file / +324−0 (`studies/git3-wave231-landing-1212.md`), blob `462e00be…` byte-identical to HEAD's copy, exactly one commit in all refs names this row and exactly one touches the payload | committer 2026-12-13T00:12:37Z | G | `git show -s/--stat`, `rev-parse`, `log --all` counts this run |
| E9 | LANDED note (done_at) | 2026-12-13T00:15:21Z | B | this brief allocation (git3 line) |
| E10 | READY→LANDED latency (E7→E9) | bracket 82–261 s from the B window alone; 164–261 s when the land gate's READY-before-land rule (`superleader/land_gate.py:126-135`) orders READY ≤ landed commit | D (B+G) | leg table below |
| E11 | Landed-commit→LANDED-note offset (E8→E9) | 164 s | D (G+B) | — |
| E12 | Zeroing probes | 2026-12-13T00:18:13Z and 00:20:30Z, OPEN=0 each | B | this brief |
| E13 | This wave240 row filed (decode `261213002254`) | 2026-12-13T00:22:54Z | D | row id `t_2612130022540b67a4` |

## Stage durations (D, stdlib datetime this run)

| Leg | From → To | Seconds | Reading |
|---|---|---|---|
| Previous LANDED → filed (refill) | 2026-12-12T22:15:16Z → 22:19:24Z | 248 | seat refilled 248 s after its last land |
| filed → SEEN (stall) | 2026-12-12T22:19:24Z → 2026-12-13T00:11:00Z..00:13:59Z | 6696–6875 | 96.25–98.82% of the 6957 s filed→LANDED service |
| filed → landed commit | 22:19:24Z → 00:12:37Z | 6793 | service to the git instant |
| SEEN → landed commit | window → 00:12:37Z | −82..+97 raw; 0..97 once READY ≤ commit (E10) | the B window straddles the commit, so this leg has no honest point value |
| READY → LANDED note | window → 00:15:21Z | 82–261 raw; 164–261 gated | lands the seat in minutes either way |
| Landed commit → LANDED note (offset) | 00:12:37Z → 00:15:21Z | 164 | note-posting lag, not seat work |
| filed → LANDED note (service) | 22:19:24Z → 00:15:21Z | 6957 | row service |
| LANDED → first probe | 00:15:21Z → 00:18:13Z | 172 | seat confirmed zeroed |
| Previous LANDED → first probe (seat-zero epoch as measured to probe 1) | 22:15:16Z → 00:18:13Z | 7377 | service is 6957/7377 = 94.31% of it; refill 248 s = 3.36% |

## Wave240 position (G commits + B notes, one parent chain)

| Pos | Seat | Landed commit (G, UTC) | Parent | LANDED note (B) | Note − commit (D) |
|---|---|---|---|---|---|
| 1 | git48 | 2026-12-13T00:10:45Z | `ba8c4b8` | 00:14:38Z | 233 s |
| 2 | git45 | 2026-12-13T00:11:03Z | `381a886` | 00:14:50Z | 227 s |
| 3 | git50 | 2026-12-13T00:11:17Z | `3bfdcee` | 00:14:55Z | 218 s |
| 4 | git46 | 2026-12-13T00:11:33Z | `5865783` | 00:15:01Z | 208 s |
| 5 | git1 | 2026-12-13T00:11:56Z | `82bfac3` | 00:15:09Z | 193 s |
| 6 | git4 | 2026-12-13T00:12:24Z | `c3f356b` | 00:15:16Z | 172 s |
| 7 | git3 | 2026-12-13T00:12:37Z | `48c2e6f` | 00:15:21Z | 164 s |

Commit order and LANDED-note order are identical (7 of 7), each
commit's parent is the previous row's commit, commits span 112 s
while notes span 43 s — the note−commit offset therefore shrinks
monotonically 233 s → 164 s (by 69 s in total) as the drain compresses.
git3 is last in both orders, 13 s after git4's commit and 5 s before
the next mainline commit touching the tree.

## Findings

- **F1 — Last in, last out, nothing out of order.** git3's `de94799`
  is position 7 of 7 in commit order and its LANDED note 00:15:21Z is
  last of the seven notes (E8/E9, wave table). The whole drain is one
  unbroken parent chain spanning 112 s of commits and 43 s of notes;
  the lander is a queue, not seven independent lands.
- **F2 — The seat paid stall, not land leg (again).** filed→SEEN is
  6696–6875 s of a 6957 s service (96.25–98.82%), while gated
  READY→LANDED is only 164–261 s. The previous git3 row showed the
  identical shape measured exactly: 16483 s stall of 16862 s service,
  READY→LANDED 379 s (`studies/git3-wave231-landing-1212.md:295-300`).
  Two consecutive git3 rows, same seat, same split — the cost sits at
  mirror-blocked ingest (BURST-404 origin fill11 here, fill5b there),
  never at landing.
- **F3 — Precision, not speed, is what degraded this cycle.** The
  wave231 brief carried SEEN+READY to the second (22:08:57Z), making
  READY→LANDED a point value (379 s). This cycle's brief carries only
  a "~00:11-13Z window", which straddles the landed commit at
  00:12:37Z: raw SEEN→commit spans −82..+97 s and is unorderable from
  B alone. Only the land gate's READY-before-land rule
  (`superleader/land_gate.py:126-135`) restores an order, tightening
  READY→LANDED to 164–261 s. In-clone hub seconds are anyway dropped
  by `notes_of` (`burst/supervisor.py:102-106`), so the brief window
  is the only published channel — and it lost the seconds.
- **F4 — First-try at commit level.** Exactly one commit in all refs
  names the audited row and one touches its payload (E8); this brief
  records no FIX round for this row (the git23 FIX round it mentions
  is another seat's row). A hub-side FIX, if one existed, is n/p in
  this clone — so "first-try" is claimed at commit level only.
- **F5 — The drain's lag is note lag, and it shrinks.** Commit→note
  offsets fall 233 s → 164 s across the seven positions (wave table):
  notes are posted in queue order after the commits land, compressing
  a 112 s commit span into 43 s of notes. git3's 164 s is the smallest
  offset of the seven — the last seat's note lag is the drain's
  tail, not its work.
- **F6 — Seat-zero is refill-fast, service-dominated.** Previous
  LANDED 22:15:16Z → this filing 248 s later (E2), then 94.31% of the
  7377 s epoch to probe 1 is this row's own service. The seat was
  never idle-blocked after landing; it was mirror-blocked after
  filing. Probes at 00:18:13Z/00:20:30Z (172 s and 309 s after the
  LANDED note) confirm OPEN=0 twice, 137 s apart — the zeroing this
  fill7d cycle exists to repair.

## Ranked conclusion (first = do first)

Scoring: Evidence gain .40, Cheapness .30 (5 = cheapest), Fleet reuse
.30; each scored 1–5 on the evidence above.

| Rank | Rule | Evidence | Cheap | Reuse | Weighted |
|---|---|---|---|---|---|
| 1 | **Publish SEEN and READY as exact seconds in the allocation line** (never a "~MM:HH-MM:HH window") — the wave231 brief proved the channel carries seconds; without them READY→LANDED degrades to a bracket that straddles the landed commit (F3) | 5 | 4 | 5 | **4.7 — WINNER** |
| 2 | Meter filed→SEEN at ingest (15-min amber) with the mirror-arrival stamp, BURST-404 seats first — git3 paid 96.25–98.82% of service in stall on two consecutive rows (F2) | 5 | 3 | 5 | 4.4 |
| 3 | Emit the lander's commit→LANDED-note offset per row in its receipt — a 233→164 s queue lag (F5) costs one subtraction and makes drain order auditable from git + notes alone | 4 | 5 | 4 | 4.3 |
| 4 | Pair every OPEN=0 probe with its previous-LANDED epoch decomposition (refill/service/probe) so seat-zero blame lands on stall vs refill, not on the seat (F6) | 3 | 5 | 3 | 3.6 |

**DO THIS FIRST:** rank 1 — exact SEEN/READY seconds in the allocation
line. It is free (the wave231 cycle already published them), and it is
the only rule whose absence measurably destroyed information this
cycle: a 379 s point measurement became a 97 s-wide bracket that
cannot even order SEEN against the landed commit.

First executable step: in the next fill brief, the git3 allocation line
reads `SEEN 2026-12-13T00:11:xxZ READY 2026-12-13T00:12:xxZ <sha12>`
with both seconds in full; the audit of that wave then recomputes
READY→LANDED as a point value and F3's bracket closes. Red-first check:
the brief writer's own output, grepped for the exact-second READY
field, fails today on "~00:11-13Z window" phrasing.

## Sources (dated; ≥5 required)

| # | Source | Date | Identifier | Class |
|---|---|---|---|---|
| 1 | This row's brief (fill7d allocation: git3 row done 2026-12-13T00:15:21Z, BURST-404 origin fill11, SEEN+READY ~00:11-13Z window, probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed ≥1026) | 2026-12-13 | row t_2612130022540b67a4 | tool, ≤60 d |
| 2 | Git measurements this run: commit `de94799` (committer 2026-12-13T00:12:37Z, parent `48c2e6f`, child `9f0d767`, +324), blob `462e00be` = HEAD, one-commit counts = 1/1, HEAD `515968e` | 2026-12-13 | `git show/log/rev-parse` (this run) | tool, ≤60 d |
| 3 | Wave240 parent chain: seven landed commits 2026-12-13T00:10:45Z–00:12:37Z, each parent the previous commit, offsets 233→164 s | 2026-12-13 | `git show -s` on `381a886 3bfdcee 5865783 82bfac3 c3f356b 48c2e6f de94799` (this run) | tool, ≤60 d |
| 4 | The audited payload: git3's previous-row chain (filed 17:34:14Z, SEEN+READY 22:08:57Z, landed `91db2a8` 22:11:59Z, LANDED 22:15:16Z), its READY block and stall/land split | 2026-12-12 | studies/git3-wave231-landing-1212.md:1-12,100-130,295-319 | tool, ≤60 d |
| 5 | Supervisor note reader drops note `at` (keeps `by`/`note`) | 2026-12-13 (code read) | burst/supervisor.py:102-106 | tool, ≤60 d |
| 6 | Land gate: no READY holds; a FIX after the newest READY holds the land — READY precedes the landed commit | 2026-12-13 (code read) | superleader/land_gate.py:126-135 | tool, ≤60 d |
| 7 | READY spelling contract: 7+ hex sha, cut to twelve | 2026-12-13 (code read) | superleader/ready_note.py:48-65 | tool, ≤60 d |
| 8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 (validated; read 2026-12-13) | tests/test_fill23_claim_to_land_1210.py:147-152 | tool, ≤60 d |
| 9 | Freshness rule (tool ≤60 d / method ≤2 y) and dated-line counting | 2026-12-13 (code read) | tools/study_freshness_check.py:4-8 | tool, ≤60 d |
| 10 | Kit H01: fill idle agents and open rows now; a READY or blocked row frees its seat | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:19 | method, ≤2 y |

Dated sources inside their class: 10. Interval/subtraction/share
arithmetic over the dated G+B clocks is proven math, flagged and
excluded from that count. Hub claim, mirror-arrival and READY-by
seconds are n/p wherever graded above; no number rests on an invented
timestamp.

## Risks / what would refute this study

- A hub export with exact SEEN/READY seconds replaces E10's bracket
  with a point value and could move F3's "degraded precision" finding
  onto this brief's writer rather than the hub channel; every D leg
  is then recomputed, not patched.
- If READY was posted after the squash committer clock (gate bypassed
  or clock preserved from the builder commit), the gated tightening
  in E10 falls back to the raw 82–261 s bracket; F2/F5 are unaffected.
- If a FIX round exists hub-side, F4 weakens to "first-try at commit
  level" (already its wording).
- LANDED-note seconds are brief-supplied; a hub recount supersedes
  the B cells, the wave-table offsets and all D values derived from
  them.

## CHECK output (measured 2026-12-13; numbers filled by the checker run)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git3-wave240-landing-1212.md` → 52 lines
  (≥5 required; 10 dated sources carried).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git3-wave240-landing-1212.md` → exit 0, no STALE line
  (dated=14, oldest 2026-12-10 inside the tool class).
- Full suite: `python3 -m pytest -q` → 5093 passed, 4 skipped,
  312 xfailed in 157.82s (checker sub-agent).

## Row note (for row t_2612130022540b67a4)

Stand-down checked 2026-12-13T01:18:52Z before the first edit: slug
absent from tree and all refs; brief fully readable; no BRIEF-MIRROR
wait on this row. Only this studies file is added; the pre-existing
harness edit is untouched.

Chain in one line: filed 2026-12-12T22:19:24Z → (claim n/p;
BURST-404 origin fill11, mirror-arrival n/p) → SEEN+READY
~00:11-13Z 2026-12-13 → landed commit `de94799` 00:12:37Z (position
7 of 7) → LANDED note 00:15:21Z → probes 00:18:13Z/00:20:30Z OPEN=0 →
this row filed 00:22:54Z. Stall 6696–6875 s (96.25–98.82% of 6957 s
service); READY→LANDED 164–261 s gated; first-try at commit level.

Lesson ranked 1st: publish SEEN/READY exact seconds in the allocation
line — the ~00:11-13Z window made READY→LANDED a bracket straddling
the landed commit, where the previous cycle's exact second made it a
point value.

READY note (sha recorded from the first commit carrying this file):

```
READY burst/t_2612130022540b67a4 a722cd639e05
SEEN: grep date count = 52; freshness exit 0 no STALE (dated=14);
      pytest 5093 passed, 4 skipped, 312 xfailed in 157.82s;
      landed de94799 last of 7, stall 96.25-98.82% of 6957 s service
```

The sha above is filled from the first commit carrying this file;
later commits on this branch only refine this same file (the CHECK
lines), and the landed squash sha — applied by the supervisor, not
this branch — will differ. Posting the note is lead-side; it is
written here verbatim rather than claimed as posted.

## FILES

`studies/git3-wave240-landing-1212.md` (new file; only file changed
on this branch)
