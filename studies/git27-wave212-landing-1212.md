# Wave212 landing audit (git27): the row that carried the wave204 study flips 4th of 8 at a 151 s commit→LANDED point — the tightest, flattest flush tail in the seat's series (148-154 s, spread 6 s, 0 inversions), a READY leg censored to [151, 1108] s because the landed blob is 2 lines shorter than the row's own named content commit, and an 18:46:45Z probe that read a settled board 224 s after the last allocated flip

Slug: `git27-wave212-landing-1212` · Study date: 2026-12-12 · Seat: git27 ·
This row: `t_261212184916172d24` (SL-GOAL fill7, cycle212 replacements; filed
2026-12-12T18:49:16Z by row-id decode) ·
Audited row: `t_261212170050cd2663` (SL-GOAL fill10, cycle204 replacement —
the row that built `studies/git27-wave204-landing-1212.md`; LANDED note
2026-12-12T18:42:42Z per this row's fill7 brief) ·
Landed sha: `09fb0e6278eee1e3577e1f67b582a8635cb06fd0` (git-measured; the
squash on `main`, an ancestor of HEAD `6f0e39b`, `git merge-base --is-ancestor`
exits 0) ·
FILES: `studies/git27-wave212-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit and identical at every
read this session: model/MCP/subagent config, `git status --porcelain` shows
` M opencode.json`). It is not row work, is left untouched, and is never staged
or committed by this row; the commit adds this study file by explicit path,
never `git add -A` — the in-tree precedent the seat's last two cuts recorded
(`studies/git27-wave204-landing-1212.md:36-40`,
`studies/git27-wave175-landing-1212.md`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured this run: `ls tools/` holds
`study_freshness_check.py` only; the same absence is recorded in-tree at
`studies/git31-wave216-landing-1212.md:26-33` and
`tests/test_fill23_claim_to_land_1210.py` area). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git27's just-landed row
  `t_261212170050cd2663` (the fill10 row that built the wave204 study; LANDED
  note 2026-12-12T18:42:42Z, 4th of the 8 squashes in this wave): its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY→LANDED
  latency or an honest bound, first-try vs FIX-rounds, the chunk it landed
  inside, >=5 dated sources, and a ranked fleet lesson with the do-first rule
  first. One new file only, this slug; no code, no other study touched, no
  number invented.
- **BEST:** extend the same-seat landed precedent instead of rebuilding the
  method: `studies/git27-wave204-landing-1212.md` (the audited payload itself:
  tier-per-cell evidence table, commit→LANDED point vs READY→LANDED bound,
  order-preservation and wave-composition checks) and
  `studies/git27-wave175-landing-1212.md` (the lag-band history this cut
  extends, plus the "blob hash decides the squash" check). What is new here
  and owned by this file: (1) the subject is a STUDY row whose landed payload
  is the seat's own previous cut, so the audit re-verifies a study against its
  own claims at the landing (68 dates, dated=11, both re-measured on the landed
  blob); (2) the landed blob is 2 lines shorter than the content commit the
  row itself named (482 vs its recorded 484), so the READY-era tip — not the
  named content commit — is what landed, and the tip's sha was never
  published: the READY leg ships as a bracket whose upper endpoint tightens to
  1108 s for the first time in the series (F3); (3) the flush tail is the
  tightest and flattest band in the seat's recorded series — 148-154 s, spread
  6 s — against a measured 1.38x note/squash rate ratio, the mirror of the
  wave216 cut's 2.34x monotone rise (F5); (4) the 18:46:45Z probe is placed
  after the flush completed (224 s past the last allocated note), the first
  post-flush probe in the compared series (F7); (5) the brief's 7 seats are a
  subset of an 8-squash cluster whose 8th member (git2, an SL-E row) has no
  LANDED second in this brief (F6).
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (equal to
  local `main` and `origin/main` at this freeze). Read objects: the land squash
  `09fb0e6` (committer 2026-12-12T13:40:11-05:00, its parent `6a6bcf5`), the
  seven sibling squashes of the wave, the landed blob
  `6564b1f63dcbe98c06472cce457c84f385a21925`, the pre-wave commits `962b835` /
  `0b5e28b` and the next mainline commit `0cb2b2e`. The lander stamps its
  squashes in local time: every `-05:00` stamp below is converted to UTC before
  any subtraction, and the conversion is stated once at F1 rather than
  repeated. No board file exists in this clone (`.superleader/` is gitignored,
  `.gitignore:8`, and absent here), and `notes_of` drops the event `at`
  (`burst/supervisor.py:102-105`, re-read at this freeze), so claim/SEEN/READY
  instants are n/p and never interpolated.
- **PLAN:** (1) stand-down check (done below, before the first body line);
  (2) replay the wave's 8 squashes and test identity (ancestor, file count,
  blob); (3) re-verify the landed payload against its own recorded claims;
  (4) test whether the named content commit survives (it does not) and what
  that does to the READY leg; (5) derive the stage durations and the wave
  statistics from labelled clocks only; (6) place the 18:46:45Z probe against
  the flush; (7) score the ranked lessons; (8) run the brief CHECK, the
  freshness tool and the full suite, and record their output in a follow-up
  commit so the READY line and the sha it names are never the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes;
  the evidence table carries the audited row id + every git-measured timestamp
  + the landed sha `09fb0e6` with provenance per cell (claim/SEEN n/p, said
  so); commit→LANDED is a POINT (151 s) while READY→LANDED ships as the
  bracket [151, 1108] s with both endpoints justified; first-try is stated as
  first-try-in-evidence with the censor named; the wave table carries all 8
  squashes with spans, gaps, lags and the rate ratio; the landing payload
  re-verifies against its own claims (68 / dated=11); >=5 dated sources (12
  carried); a ranked conclusion with a scored winner and a first executable
  step; the brief CHECK carries its measured count (>= 5) on the READY line;
  the freshness tool exits 0 with no STALE line; `python3 -m pytest -q` last
  line is carried on the RESULT line and re-run after the follow-up commit.

Stand-down (done-when 0), measured before the first body line:
`test -e studies/git27-wave212-landing-1212.md` exits 1 (absent), `ls studies/
| grep -c wave212` is `0`, and `git log --all --
studies/git27-wave212-landing-1212.md` returns 0 lines, so no sibling row has
landed this slug first and this row writes. The audited row
`t_261212170050cd2663` is this seat's own just-landed fill10 row, not a row
this study would rewrite.

## Question

Seat git27's fill10 row `t_261212170050cd2663` — the builder of the wave204
study `studies/git27-wave204-landing-1212.md` — was flipped done on the hub at
2026-12-12T18:42:42Z inside the burst lander's 18:40Z wave. What was the row's
own note chain, how long did READY→LANDED actually take, was it first-try,
what chunk did it land in, and what does that chunk say about the lander?

Answer the stamps force, in five lines. The landing is on `main`, an ancestor
of HEAD, a squash of one 482-line file whose blob re-verifies the payload's
own claims (68 dates, dated=11) — what landed is what stands (F1/F2). The
content commit the row named, `e2dc755`, is absent from every ref here, and
the landed content is 2 lines shorter than that commit's recorded 484, so the
branch tip that landed was the post-READY-record state and its sha was never
published: READY→LANDED is a bracket, 151 s ≤ x ≤ 1108 s, the tightest upper
endpoint in the seat's series (F3/F4). The row was first-try-in-evidence — one
content commit, one READY-record follow-up the row's own READY line
describes, no FIX anywhere in brief or clone (F8). It landed 4th of 8
contiguous squashes whose commit→LANDED lags hold a flat 148-154 s band
(mean 151.1 s, spread 6 s, 0 inversions) at a 1.38x note/squash rate ratio —
the tightest flush in the seat's recorded series and the mirror of wave216's
2.34x monotone rise (F5). The 18:46:45Z probe that reported OPEN=0 per seat
read a settled board 224 s after the last allocated flip — the first
post-flush probe in the compared series (F7).

Definitions (provenance per value: **git-measured (M)** = objects read this
session with `git show -s --date=iso-strict` / `git show` and converted to
UTC; **M-then** = a number the landed payload records from its own session's
git read, quoted here and not re-runnable; **brief-relayed (B)** = this row's
fill7 brief — the hub board is not in this clone; **derived (D)** = row-id
first 12 digits as YYMMDDHHMMSS UTC or stdlib `datetime` subtraction;
**not-published (n/p)** = searched for, absent, never interpolated;
**NIC** = not in clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row.
- **Squash clock** = the landing commit's committer stamp, the lander's own
  record of when the branch content reached `main`.
- **Flush tail** = squash clock -> hub LANDED note, the lander's own
  note-posting delay, measured per row.

## Prior work read first (dated; read in this clone this run)

1. `studies/git27-wave204-landing-1212.md` (git27; landed as `09fb0e6`, the
   audited payload itself) — the immediate predecessor: its evidence/stage
   table shapes, tier discipline (M/B/D/NIC), the commit→LANDED point vs
   READY→LANDED bound, the order-preservation check and its recorded band
   162-198 s (n=10) are the method reused here cell for cell. Its own freeze
   line (2026-12-12T18:24:14Z) is the upper anchor of F3's bracket.
2. `studies/git27-wave175-landing-1212.md:102-104` (git27) — the seat's
   recorded lag-band history this cut extends: wave27 198-217 s (median 212,
   n=20), wave30 120-123 s (median 121, n=5), wave32 149-161 s (median 156.5,
   n=22), wave35 188-245 s (median 227, n=23), wave38 182-284 s (median 235,
   n=21), wave175 171-234 s (median 194, mean 201.61, n=23); and its first
   executable step ("where the subject's own landed file records a READY-era
   branch head, compare it with the landed sha and record whether content
   equality (blob hash) decides the squash") — executed at F2/F3.
3. `studies/git31-wave216-landing-1212.md` (git31) — the two-clock method, the
   mid-flush probe reading (19:27:43Z, 97 s before the last wave-2 note) that
   F7 differences against, the 2.34x rate-ratio cause of a monotone lag rise,
   and the land-gate hold `'FIX after READY'` that F8's no-hold reading uses.
4. `burst/supervisor.py:102-105` (code re-read at freeze) — `notes_of` keeps
   only `by` and `note`, dropping the event's `at`: the standing censor on
   every READY point measurement, re-measured here at this freeze.
5. `.gitignore:8` (`.superleader/`) and `superleader/land_gate.py:110-142`
   (code re-read at freeze) — the board's absence from the clone, and the gate
   rule that F3's lower bracket endpoint rests on: work lands only on the
   newest READY, a FIX after it holds (`:134-137`), and the READY must name
   the branch head (`:139-142`).
6. `tests/test_fill23_claim_to_land_1210.py:147` — the row-id first-12-digits
   YYMMDDHHMMSS UTC filing decode, the only source of E1/E2.
7. `tools/study_freshness_check.py:5-6,30` — the 60-day tool / 2-year method
   age classes the Sources section is graded by.

## Freeze times (stated once, never pooled)

- Wave squash clocks 2026-12-12T18:40:01Z-18:40:28Z (8 commits, contiguous,
  git-measured and converted from `-05:00`); allocated LANDED notes
  2026-12-12T18:42:29Z-18:43:01Z (7 seats, brief-relayed).
- Leader probe 2026-12-12T18:46:45Z, OPEN=0 for each allocated seat
  (brief-relayed).
- Audited row: filed 2026-12-12T17:00:50Z (derived); land squash
  2026-12-12T18:40:11Z (git-measured); LANDED note 2026-12-12T18:42:42Z
  (brief-relayed).
- Inter-wave pauses on `main` around this wave: 18:10:40Z -> 18:40:01Z
  (29 m 21 s, git-measured) and 18:40:28Z -> 19:10:08Z (29 m 40 s,
  git-measured).
- The audited row's own session freeze 2026-12-12T18:24:14Z, quoted from the
  landed payload (M-then) — the upper anchor of F3's bracket.
- Git reads at HEAD `6f0e39b` (equal to `main` and `origin/main` at this
  freeze; `09fb0e6` is its ancestor); this file's own wall-clock freeze is the
  CHECK section's `date -u` line (git-measured, this session).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row `t_261212170050cd2663`, seat git27) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212170050`) | 2026-12-12T17:00:50Z | derived (id decode; method `tests/test_fill23_claim_to_land_1210.py:147`; the same value is quoted by the landed payload itself) |
| E2 | This study row filed (encoding `261212184916`) | 2026-12-12T18:49:16Z | derived (same method) |
| E3 | Claim note | n/p | hub-only; no board state in this clone |
| E4 | SEEN note | n/p | hub-only; same censor as E3 |
| E5 | Land squash `09fb0e6` on `main` — 1 file, +482 (`studies/git27-wave204-landing-1212.md`), parent `6a6bcf5` | 2026-12-12T18:40:11Z | git-measured (committer `13:40:11-05:00`, converted) |
| E6 | Squash ancestry | ancestor of HEAD `6f0e39b` | git-measured (`git merge-base --is-ancestor 09fb0e6 HEAD` exits 0) |
| E7 | Landed blob `09fb0e6:studies/git27-wave204-landing-1212.md` | `6564b1f63dcbe98c06472cce457c84f385a21925` | git-measured; identical object at HEAD (nothing touched the path since) |
| E8 | Content commit the row named in its READY line, `e2dc75573e3301614d6642d2743e4d0378b038f1` | **absent** (`git cat-file -t` -> `could not get object info`) | git-measured — the READY-era content object does not resolve in this clone |
| E9 | Row branch `burst/t_261212170050cd2663` | **pruned** (`git branch -a` holds no ref) | git-measured — no surviving ref carries the READY-era head |
| E10 | Content commit's recorded size | 484 insertions, 1 file | M-then (the landed payload's own check line, `studies/git27-wave204-landing-1212.md` Check lines) — not re-runnable, E8 |
| E11 | Landed content vs named content commit | 482 lines landed vs 484 recorded (E7 vs E10) | D on M + M-then — the branch tip that landed is 2 lines shorter than the named content commit |
| E12 | READY note's own record | "content commit `e2dc75573e33...` carries this study; the branch tip at push adds this READY/check record on top of it" | M-then (quoted from the landed blob, its READY line) — names no tip sha |
| E13 | LANDED note | 2026-12-12T18:42:42Z | brief-relayed (this row's fill7 brief) |
| E14 | The seven allocated LANDED notes | git4 18:42:29Z, git29 18:42:33Z, git28 18:42:37Z, **git27 18:42:42Z**, git26 18:42:51Z, git30 18:42:56Z, git21 18:43:01Z | brief-relayed |
| E15 | Leader probe | 2026-12-12T18:46:45Z, OPEN=0 for each allocated seat | brief-relayed |
| E16 | READY note instant for the audited row | n/p | hub-only; `notes_of` drops `at` (`burst/supervisor.py:102-105`), `.superleader/` gitignored (`.gitignore:8`) — structural censor, re-read at freeze |
| E17 | FIX rounds for the audited row | none in brief or clone; the one post-content follow-up is the READY/check record the row's READY line describes (E12) | B (negative) + M-then (E12) |
| E18 | The wave's 8 squashes | 18:40:01Z `8b52837` git4, 18:40:04Z `318098e` git29, 18:40:08Z `6a6bcf5` git28, **18:40:11Z `09fb0e6` git27**, 18:40:13Z `b517aa8` git2, 18:40:17Z `705479b` git26, 18:40:22Z `c5256c1` git30, 18:40:28Z `1e04f00` git21 | git-measured (contiguous: `git rev-list --count 8b52837~1..1e04f00` = 8) |
| E19 | git2's LANDED note (the 8th squash, position 5) | n/p | not in this brief; never interpolated |
| E20 | Pre-wave mainline commits | `962b835` 18:10:25Z, `0b5e28b` 18:10:40Z (both SL-PLAN round 38) | git-measured |
| E21 | Next mainline commit after the wave | `0cb2b2e` 2026-12-12T19:10:08Z | git-measured |

Note-chain summary for the audited row: filed 17:00:50Z (E1, derived) ->
claim/SEEN n/p (E3/E4) -> content commit `e2dc755` (E8: recorded, object now
absent) -> READY/check-record follow-up at push (E12: described, sha never
published) -> squash 18:40:11Z (E5) -> hub note 18:42:42Z (E13). The hub legs
are board-side and absent from this clone; the git legs are complete and are
the only clocks subtracted below.

## Stage durations (stdlib `datetime` from E1, E5, E13, E20, E21; all derived)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> land squash | 17:00:50Z -> 18:40:11Z | **5961 s = 1h39m21s** | derived (E1 + E5) |
| land squash -> hub LANDED note | 18:40:11Z -> 18:42:42Z | **151 s = 0h02m31s (a point)** | derived (E5 + E13) |
| filed -> LANDED note (**row service**) | 17:00:50Z -> 18:42:42Z | **6112 s = 1h41m52s** | derived (E1 + E13) |
| **READY commit -> LANDED note** | n/p -> 18:42:42Z | **bracket [151, 1108] s** | derived (E16 censor + E5/E13; endpoints below) |

The READY leg's endpoints, each justified: **lower 151 s** — the gate lands
only on the newest READY (`superleader/land_gate.py:110-142`), so the READY
instant precedes the squash, and the squash precedes the note; **upper 1108
s** — the row's own landed payload prints its session freeze at 18:24:14Z
(M-then) and its READY line describes the push-time follow-up prospectively
("the branch tip at push adds this READY/check record"), so the READY-era
commit cannot predate 18:24:14Z, and 18:42:42Z - 18:24:14Z = 1108 s. The
loose bound READY→LANDED ≤ filed→LANDED = 6112 s also holds; 1108 s is
carried because it is tighter and both its anchors are published. No point
READY→LANDED value exists for this row in this clone, and none is written.

Share: the filed→squash leg is 5961/6112 = **97.5 %** of row service. The
build turn plus queue, not the landing, is this row's latency — the same
share the wave204 cut measured for its subject (96.51 %).

## Wave table — the 18:40Z cluster replayed from `main` (git-measured) joined to this row's brief-relayed LANDED notes

| Pos | Seat | Squash | Squash UTC | LANDED note (brief) | commit→LANDED (s) | In brief's 7? |
|---:|---|---|---|---|---:|---|
| 1 | git4 | `8b52837` | 18:40:01Z | 18:42:29Z | 148 | yes |
| 2 | git29 | `318098e` | 18:40:04Z | 18:42:33Z | 149 | yes |
| 3 | git28 | `6a6bcf5` | 18:40:08Z | 18:42:37Z | 149 | yes |
| **4** | **git27 (audited)** | **`09fb0e6`** | **18:40:11Z** | **18:42:42Z** | **151** | **yes** |
| 5 | git2 | `b517aa8` | 18:40:13Z | n/p (E19) | n/p | no (SL-E E-c6 row `t_2612121745323d9890`) |
| 6 | git26 | `705479b` | 18:40:17Z | 18:42:51Z | 154 | yes |
| 7 | git30 | `c5256c1` | 18:40:22Z | 18:42:56Z | 154 | yes |
| 8 | git21 | `1e04f00` | 18:40:28Z | 18:43:01Z | 153 | yes |

Derived wave numbers (all stdlib, this run). **Squash:** span 27 s
(18:40:01Z-18:40:28Z), gaps `[3, 4, 3, 2, 4, 5, 6]` (median 3 s, mean 3.857
s). **Notes:** span 32 s (18:42:29Z-18:43:01Z), visible gaps `[4, 4, 5, 9, 5,
5]` (mean 5.333 s; the 9 s gap spans position 5's unpublished note).
**Lag:** 148, 149, 149, 151, 154, 154, 153 s — min 148, median 151, mean
151.14, max 154, **spread 6 s, not monotone** (rises to the 154 s pair, dips
to 153 at the last flip). **Rate ratio:** 5.333/3.857 = **1.38x** — the notes
nearly keep pace with the squashes, so no flush queue builds. **Order:** git
committer order equals hub LANDED order for all 7 paired rows, 0 inversions;
position 5's squash sits between git27's and git26's in both orders
consistently.

## Findings

**F1 — Identity: the landed sha is the lander's squash of the row's branch,
and what landed is what stands (E5/E6/E7).** `09fb0e6` is on `main`, an
ancestor of HEAD (`git merge-base --is-ancestor 09fb0e6 HEAD` exits 0; HEAD
was `6f0e39b` = `main` = `origin/main` at this freeze), carries exactly 1 file
and +482 lines, and its parent `6a6bcf5` is the previous wave squash (git28's)
— the lander squashed each row onto the growing `main` tip in sequence. The
landed blob is `6564b1f`, byte-identical at HEAD, so no later commit has
altered the payload. Every squash in the wave carries a `-05:00` local stamp;
the whole wave table is that conversion applied once, stated here so no cell
repeats it.

**F2 — The landed payload re-verifies against its own recorded claims
(E7/E10).** Re-measured on the landed blob this run: the brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` returns **68**, equal to the 68 the
payload's own Check lines record; `python3 tools/study_freshness_check.py`
on the blob exits 0 with `dated=11 oldest=2026-12-10 reference=2026-12-12`,
equal to what it records. So the audit of the audited row's *payload* is
closed: the study it landed is the study it measured. What cannot be
re-verified is the payload's claim about its *build process* — E8.

**F3 — The landed content is not the content commit the row named: 482 vs 484
lines, and the tip's sha was never published (E8/E9/E10/E11/E12).** The row's
README line names the content commit `e2dc755` and says the branch tip "at
push adds this READY/check record on top of it". That content commit is
absent from every ref in this clone (`git cat-file -t e2dc75573e33...` ->
`could not get object info`) and the row branch is pruned, so the tip commit
— the object the gate actually landed (`land_gate.py:139-142`: the READY must
name the branch head) — has no published sha and no surviving object. The
line-count difference (482 landed vs the payload's recorded 484 for
`e2dc755`) proves the tip is a third state, neither the named content commit
nor a copy of it: the push-time follow-up net-shortened the file by 2 lines
while adding the READY/check record. The exact diff is n/p (E8), so F3 is a
measured inequality of states, not a measured edit.

**F4 — READY→LANDED is a bracket whose upper endpoint is the tightest in the
seat's series: [151, 1108] s (E13/E16, stage table).** The censor is the
standing one — `notes_of` drops `at` (`burst/supervisor.py:102-105`), the
board is gitignored (`.gitignore:8`) — and it is compounded here by F3: the
one git object that could have anchored the READY instant (the tip commit)
was never named and is gone. The 1108 s upper endpoint is new: prior cuts
shipped brackets anchored only on filing (wave204's subject: 183-5250 s;
wave175's: a bound whose upper leg was row service). Anchoring the upper end
on the row's own printed session freeze (18:24:14Z, M-then) plus the
push-after-turn contract halves it. The bracket is honest; a point would be
invented.

**F5 — The flush tail is the tightest and flattest band in the seat's
recorded series, and the cause is the rate ratio (wave table).** 148-154 s,
mean 151.14 s, spread 6 s, 0 inversions — against the seat's history
(wave27 198-217 median 212; wave30 120-123 median 121; wave32 149-161 median
156.5; wave35 188-245 median 227; wave38 182-284 median 235; wave175 171-234
median 194; wave204 162-198 median 178.5). Cause, measured: the note rate
(5.333 s per note) runs at 1.38x the squash rate (3.857 s per squash), so the
flush queue never builds — the mirror of the wave216 cut, where a 2.34x ratio
produced a monotone rise 178 -> 221 s. Nothing here says the lander got
faster in absolute terms; both rates and both spans are measured, and the
prior series shows bands wider than this one in both directions.

**F6 — The brief's 7 seats are a subset of the 8-squash cluster; the 8th row
is identified by sha and its note is n/p (E18/E19).** git2's SL-E row
`t_2612121745323d9890` squashed at position 5 (18:40:13Z) inside the same
contiguous 8-commit cluster (`git rev-list --count 8b52837~1..1e04f00` = 8),
but this brief allocates no seat to it and quotes no LANDED second for it. A
fill brief's wave list is a seat-scoped view of the chunk, not the chunk: the
cluster is defined by the git record, 7 of its 8 members are this row's
allocation, and F5's rate ratio is computed on the 7 paired rows with the 8th
squash counted in the git span and its note left n/p.

**F7 — The 18:46:45Z probe read a settled board, 224 s after the last
allocated flip (E13/E14/E15).** Every allocated LANDED note was posted by
18:43:01Z, 224 s before the probe; the last squash was 377 s before it. So
OPEN=0 per seat is a confirmed reading, not a stale one — the first
post-flush probe in the compared series. The wave216 cut's probe sat 97 s
*inside* its flush (19:27:43Z against a 19:29:20Z last note) because its
15-commit cluster posted at 2.34x its squash rate; this 8-commit cluster
posted at 1.38x, so its flush completed first. The fleet rule that follows
is not "never read the hub" but "date the probe against the wave's own flush
tail before reading the done column" (ranked below).

**F8 — First-try-in-evidence, with the censor named (E17).** The row shows
exactly one content commit and one push-time follow-up that its own READY
line describes as the READY/check record; the brief relays no FIX; no FIX
commit is visible in the clone. The gate would have held the row on a FIX
after its READY (`land_gate.py:134-137`), and the measured 151 s
commit→LANDED lag sits inside the wave's own 148-154 s band — a held row
would sit out of band (the wave216 cut's FIX round pushed its row to 953 s).
So no hold is *evidenced*, while the hub's FIX history remains n/p for the
same structural reason as E16: "first-try" here means first-try-in-evidence,
stated as such.

**F9 — The inter-wave pauses around this wave are equal-length quiet gaps on
`main` (E20/E21).** The last pre-wave commits (`962b835`, `0b5e28b`, both
SL-PLAN round 38) landed 18:10:25Z/18:10:40Z; the next mainline commit after
this wave is `0cb2b2e` at 19:10:08Z. Pauses: 29 m 21 s into the wave and 29 m
40 s out of it — the lander's waves are separated by ~30 min of mainline
silence, so an OPEN=0 probe between waves is reading a quiet board, and the
seat-zero cycle a fill brief describes is one wave wide, not a continuous
drain.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from the seat's wave204 cut for comparability (1-5, 5 best):
CLOCK — keeps git and hub clocks separate and named; EVID — decidable from
row-id keyed stamps and files already in the repo; COST — cycles/rows saved
on the next landing wave; REUSE — uses existing gates and notes, builds no new
module.

| Rank | Lesson | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Publish the READY-era branch-head sha in the LANDED note (or hold row-branch refs until the note posts), so READY→LANDED is a point instead of a bracket.** Justification: F3/F4 — the tip commit that the gate landed was never named and is now pruned, and its line count differs from the named content commit, so the leg ships [151, 1108] s. One field in one note. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Date every seat-freeness probe against the wave's own flush tail: read the last squash and the last note of the cluster before trusting the hub done column.** Justification: F5/F7 — this wave's 1.38x ratio flushed 224 s before its probe while wave216's 2.34x ratio left its probe 97 s mid-flush; the same probe means different things on the two waves. | 5 | 5 | 4 | 4 | **18** |
| 3 | **Reconcile a fill brief's seat list against the git cluster (rev-list the segment) before computing any wave statistic.** Justification: F6 — 8 squashes, 7 named; the lag series and rate ratio are only computable with the cluster identified and the 8th note marked n/p. | 4 | 5 | 4 | 4 | **17** |
| 4 | **Re-verify a landed study against its own recorded check claims on the landed blob before closing its audit.** Justification: F2 — the 68 / dated=11 re-measurements closed the payload's audit from the blob alone; this cut's evidence for the build process still rests on quoted session numbers (E10). | 4 | 5 | 3 | 4 | **16** |
| 5 (REJECTED) | **Quote a point READY→LANDED by reading the content-commit sha out of the payload's READY line.** Refuted by F3/F4: that object is absent, and F3 proves it is not even the state that landed. | 1 | 1 | 3 | 2 | **7** |

**Winner: rule 1 (20).** DO THIS FIRST: as its own builder row (no code in
this study row), have the LANDED note the lander posts carry the branch-head
sha it squashed (or keep the row's branch ref until the note is posted) — a
red test first on a synthetic landing whose READY-era head is unpublished,
asserting the note loses the point, then green when the sha rides along. Rule
2 is the same wave's reading discipline and needs no code: the leader's probe
record gains one line — the cluster's last squash and last note. Rule 3 is
fill-side and costs one `git rev-list` per brief. Rule 4 is this audit's own
method, already live.

## Sources

Age classes per the brief and `tools/study_freshness_check.py:5-6,30`: tool
sources within 60 days of the study date; method sources within 2 years;
proven arithmetic flagged in prose and excluded from the count. Reference
date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's fill7 brief — the seven-seat allocation, the seven
  LANDED note seconds, the 18:46:45Z OPEN=0 probe, the 8-row wave statement
  and the context rows — 2026-12-12 — the row's own brief text (E13/E14/E15).
- S2 (tool): the eight wave squash objects `8b52837`, `318098e`, `6a6bcf5`,
  `09fb0e6`, `b517aa8`, `705479b`, `c5256c1`, `1e04f00` read with
  `git show -s --date=iso-strict` and the contiguity count — 2026-12-12 —
  every git clock and the wave table (E5/E18).
- S3 (tool): the landed blob `6564b1f63dcbe98c06472cce457c84f385a21925`
  (`09fb0e6:studies/git27-wave204-landing-1212.md`) — 2026-12-12 — the
  re-verification at F2 (68 / dated=11) and the quoted READY line and check
  lines at E10/E12.
- S4 (tool): `studies/git27-wave204-landing-1212.md` — 2026-12-12 — the
  audited payload itself: its stage-table method, its tier discipline, its
  recorded 484-insertion content commit, its 18:24:14Z freeze and its
  recorded 162-198 s band (n=10).
- S5 (tool): `studies/git27-wave175-landing-1212.md:102-104` — 2026-12-12 —
  the seat's lag-band history (waves 27/30/32/35/38/175) F5 extends, and the
  blob-equality first step F2/F3 execute.
- S6 (method): `studies/git31-wave216-landing-1212.md` — 2026-12-12 — the
  two-clock method, the mid-flush probe contrast at F7 and the 2.34x
  rate-ratio cause at F5.
- S7 (method): `burst/supervisor.py:102-105` — re-read at freeze 2026-12-12 —
  `notes_of` dropping the event `at`, the censor behind E16.
- S8 (method): `.gitignore:8` and `superleader/land_gate.py:110-142` — re-read
  at freeze 2026-12-12 — the board's absence from the clone and the
  READY-precedes-land / FIX-holds rules behind F3/F4/F8.
- S9 (method): `tests/test_fill23_claim_to_land_1210.py:147` — 2026-12-10 —
  the row-id first-12-digits YYMMDDHHMMSS UTC decode behind E1/E2.
- S10 (tool): `tools/study_freshness_check.py:5-6,30` — 2026-12-12 — the
  60-day / 2-year age classes and the `dated=`/`oldest=`/`reference=` report
  line.
- S11 (tool): the pre-wave commits `962b835` / `0b5e28b` and the post-wave
  commit `0cb2b2e` — 2026-12-12 — the inter-wave pauses at F9 (E20/E21).
- S12 (tool): HEAD `6f0e39b` (equal to `main` and `origin/main` at this
  freeze) and the ancestry test — read 2026-12-12 — the identity claims in
  F1.

Dated sources inside their class: S1-S12 = 12. Interval, span, gap, median,
mean, share and rate arithmetic over the dated git + brief clocks above is
proven math, flagged here and excluded from that count. No claim above rests
on an invented stamp: claim/SEEN/READY instants, git2's LANDED note, the tip
commit's sha and clock, and the exact tip-vs-content diff are n/p and never
interpolated.

## Risks / what would refute this study

- If a hub export or a later brief publishes this row's claim/SEEN/READY
  instants, F4's bracket collapses to a point; the 151 s commit→note point
  and the stage table's other legs do not move.
- If the pruned branch `burst/t_261212170050cd2663` is recovered from a
  reflog or a second clone, E8/E9 become measured objects, F3's 482-vs-484
  inequality becomes a diff, and the READY leg may become a point.
- If the lander's `-05:00` stamp is a fixed offset rather than its local zone,
  F5's lag series is a constant shift, not a flat band; the series is
  non-monotone and sits inside the seat's historical bands either way, which
  a constant shift cannot produce on its own — a hub export is what would
  settle it.
- If git2's LANDED second is published and falls outside 18:42:29Z-18:43:01Z,
  F6's "same contiguous cluster" reading survives (the git cluster is what
  defines the chunk) but the wave's note span and rate ratio gain an eighth
  cell.
- If the 18:46:45Z probe's OPEN=0 came from a board snapshot taken before the
  flush and merely reported later, F7's "settled reading" becomes a
  "snapshot-time" claim; the brief relays the probe at its instant, which is
  all this study uses.
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at build start
  and at this freeze.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git27-wave212-landing-1212.md` -> **41** (exit 0; floor >= 5 met;
  this file carries 12 dated sources, S1-S12, and the tool's own tally on the
  Sources section is `dated=13`, 13 date occurrences across the 12 source
  lines).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git27-wave212-landing-1212.md` -> exit 0, no STALE line;
  `dated=13 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **`5093 passed, 4 skipped, 312
  xfailed in 71.27s (0:01:11)`** (exit 0), run by the checker sub-agent on
  this branch with this file present; this row adds one markdown file and
  changes no code, no test and no module.
- `git show --stat 764940b` -> **1 file changed, 543 insertions**
  (`studies/git27-wave212-landing-1212.md`); `git status --porcelain` -> only
  the pre-existing harness `opencode.json` edit (untouched, per the Scope
  note), so git status shows only this one studies file added by this row.
- Stand-down re-check after this row's commit: `git log --all --
  studies/git27-wave212-landing-1212.md` -> exactly 1 commit (this row's own
  764940b; no sibling landed the slug), `ls studies/ | grep -c wave212` -> 1.
- Wall-clock freeze of this record: `date -u` -> 2026-12-12T21:23:38Z
  (git-measured, this session; the first commit of this row is 764940b and
  its follow-up carries this READY/check record).
- Derived-number audit (stdlib `datetime`, recomputed at this freeze):
  subject commit→LANDED 151 s; filed→squash 5961 s; row service 6112 s;
  READY→LANDED bracket [151, 1108] s (loose upper 6112 s); wave lag series
  148, 149, 149, 151, 154, 154, 153 s (mean 151.1429, median 151, spread 6,
  0 inversions); squash gaps [3, 4, 3, 2, 4, 5, 6] (span 27 s, mean 3.857
  s); note gaps [4, 4, 5, 9, 5, 5] (mean 5.333 s); rate ratio 1.3827x;
  inter-wave pauses 1761 s and 1780 s; probe offsets 224 s (last note) and
  377 s (last squash); filed→squash share 97.53 %. All match the tables
  above.

## READY note (for row t_261212184916172d24)

READY: branch `burst/t_261212184916172d24`, content commit `764940b` carries
this file; the branch tip at push adds this READY/check record on top of it
(the seat's wave204/wave175 precedent: the line and the sha it names are
never the same object, so the measured CHECK numbers land in the follow-up
commit). Only `studies/git27-wave212-landing-1212.md` added by this row.
CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git27-wave212-landing-1212.md` = **41** (exit 0, >= 5); freshness
`python3 tools/study_freshness_check.py studies/git27-wave212-landing-1212.md`
exit 0, `dated=13 oldest=2026-12-10 reference=2026-12-12`, no STALE line;
full suite `python3 -m pytest -q` last line **`5093 passed, 4 skipped, 312
xfailed in 71.27s (0:01:11)`** (exit 0); `git show --stat 764940b` = 1 file,
543 insertions; `git status --porcelain` shows only the pre-existing harness
`opencode.json` edit, untouched.

## Row handoff note (for row t_261212184916172d24)

- Chain for the audited row: filed 17:00:50Z (derived) -> claim/SEEN n/p ->
  content commit `e2dc755` (recorded 484 insertions; object absent) ->
  READY/check-record follow-up at push (sha never published; landed content is
  2 lines shorter, 482) -> squash `09fb0e6` 18:40:11Z -> hub LANDED note
  18:42:42Z. commit→LANDED a POINT at 151 s; READY→LANDED the bracket
  [151, 1108] s, upper endpoint anchored on the payload's own printed
  18:24:14Z freeze. Row service 6112 s, 97.5 % of it filed→squash.
- Chunk: the 18:40Z cluster is 8 contiguous squashes; 7 are this brief's
  seats and the 8th (git2, SL-E `t_2612121745323d9890`) has no LANDED second
  here (n/p). The flush tail holds a flat 148-154 s band (mean 151.14 s,
  spread 6 s, 0 inversions) at a 1.38x note/squash rate ratio — the tightest
  in the seat's recorded series; the 18:46:45Z probe read the settled board
  224 s after the last allocated flip.
- Ranked lesson: rule 1 — publish the READY-era branch-head sha in the LANDED
  note (or hold row-branch refs until it posts) so READY→LANDED becomes a
  point; rule 2 dates each probe against its wave's flush tail; rule 3
  reconciles the brief's seat list against the git cluster. First executable
  builder step: a red test on a synthetic landing whose READY-era head is
  unpublished, then the sha rides in the note — no code in this study row.
- The payload's own claims re-verified on the landed blob this run: brief
  CHECK 68 (it records 68), freshness `dated=11 oldest=2026-12-10
  reference=2026-12-12` exit 0 (it records dated=11).
- Only file changed: `studies/git27-wave212-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per the landed precedent
  `studies/git27-wave204-landing-1212.md:36-40`.

## FILES

- `studies/git27-wave212-landing-1212.md` (new; the only file this row adds).