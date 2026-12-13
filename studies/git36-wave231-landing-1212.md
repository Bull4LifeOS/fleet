# git36 in the twelve-commit wave231 drain: row t_261212195809230e78 landed 22:15:04Z as squash 190c64a — the longest named silent-todo recovery (3671 s hub-silent, yet the artefact stamp sits 1250 s into that silence), filed→SEEN stall 7507 s = 91.4% of its 8215 s row service, READY→LANDED 708 s, and its artefact names no sha at all

Slug: `git36-wave231-landing-1212` · Seat: git36
Study date: 2026-12-12
This (fill11, cycle231) row: `t_261212221940799e09`, filed 2026-12-12T22:19:40Z (row-id decode)
Audited row: `t_261212195809230e78` (git36, fill4b, cycle218 replacement), artifact
`studies/git36-wave218-landing-1212.md` (+537 lines), landed commit `190c64a` at
2026-12-12T22:11:13Z, LANDED note 22:15:04Z per brief.

FILES: `studies/git36-wave231-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (observed `git status --porcelain` 2026-12-12T23:59Z). It is not row
work, is not staged, and is not committed by this row; the same in-tree
precedent is recorded at `studies/git36-wave218-landing-1212.md:10-15` and
`studies/git13-wave231-landing-1212.md:11-17`. After this row's commits,
`git diff --name-only <base>..HEAD` lists exactly one path, this file.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (re-measured 2026-12-12: `ls tools/test_study_door.py`
exits 2; `tools/` holds `study_freshness_check.py`). The same absence is
recorded in-tree at `studies/git36-wave218-landing-1212.md:19-24` and
`tests/test_fill12_cohort_completion_1210.py:93`. Per that precedent this note
ships inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** audit git36's just-landed row `t_261212195809230e78` — its note
  chain (claim/BURST-404? → pulse/BRIEF-MIRROR → SEEN pytest line → READY
  at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — then the wave231 drain it landed in (position 7 of 12), the
  seat-zero epoch it closes, and above all its named distinction in this
  brief: *silent todo since pulse 21:02:05Z → SEEN+READY todo 22:03:16Z; audit
  longest silent-todo recovery*. ≥5 dated sources, ranked fleet lesson with
  the do-first rule first; freeze times stated; no invented number (row
  `t_261212221940799e09` intent + Done-when 0-3).
- **BEST:** the per-leg graded evidence table and wave/epoch frame from
  `studies/git13-wave231-landing-1212.md` (same drain, landed this cycle) and
  this seat's own prior audit `studies/git36-wave218-landing-1212.md` (the
  audited artefact itself, whose READY stamp is a second, agent-side clock).
  The G/B/A/D/n/p tiers of that artefact (`:106-109`) are kept because this
  row is the first in the wave231 cohort where the A clock and the B clock
  visibly disagree (2421 s apart) — pooling them would invent a latency.
  What is new here and owned by this file: (1) the seat-silent leg decomposed
  against the artefact's own stamp — hub-silent 3671 s, but the seat is
  provably active 1250 s into that silence, so "silent in todo" ≠ idle seat;
  (2) git36 ranked against the only other named seat-silent leg (git14,
  2362 s): 3671 s is the longest *named* silent-todo recovery, 1.55× git14's;
  (3) a re-measure catch on a sibling's inherited label (7507 s is 2h05m07s,
  not the 2h10m07s printed at `studies/git13-wave231-landing-1212.md:242` —
  seconds right, h/m label wrong); (4) the fill4b trio (git36/37/40) read as
  one batch pickup: filed within 3 s, SEEN within 8 s, stalls 7507/7510/7512 s.
- **DATA:** brief clocks (B): pulse 21:02:05Z, SEEN+READY 22:03:16Z, LANDED
  note 22:15:04Z, the two leader probes 22:14:18Z / 22:16:43Z OPEN=0, the other
  ten seats' SEEN + LANDED seconds, scoped landed ≥997 (cycle231), open≥50 /
  every-seat≥1 restore targets. Git this run (G): committer times, subjects,
  parents, children, per-file stats, blob equality, ancestor and later-touch
  checks, one-commit-per-row count for `190c64a`; branch-ref and `cat-file`
  negatives re-run. Artefact-stated (A): the audited payload's READY stamp
  21:22:55Z and its "names no sha" refusal (`studies/git36-wave218-landing-1212.md:517-533`),
  its previous-row LANDED clock 19:43:34Z and the 19:55:41Z probe (`:6-7,187-188`).
  Row-id filing decodes (D). All arithmetic recomputed this session with
  stdlib `datetime`; each result appears in the tables, none is asserted
  without its cells.
- **PLAN:** (1) stand-down check (done-when 0) before the first edit; (2) replay
  the audited row's landing in git and place it in the twelve-commit wave;
  (3) decompose the seat-zero epoch from the artefact's own previous-LANDED
  clock plus this brief's probes and filing decode; (4) split the filed→SEEN
  stall at both the pulse (B) and the artefact stamp (A), tiers never pooled;
  (5) per-leg evidence table with stated freeze times; (6) findings and scored
  ranked rules with a winner and a first executable step; (7) the checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  each DONE WHEN line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries the
  row id, all chain seconds, the landed sha and ≥5 dated sources (18 carried);
  ranked rules ≥3 scored with a winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave231-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0), checked 2026-12-12T23:59Z before writing —
`ls studies/git36-wave231-landing-1212.md` exits 2, no commit in any ref names
it (`git log --all -- studies/git36-wave231-landing-1212.md` empty), and
`git log --all --grep t_261212221940799e09` is empty, so no sibling row landed
this slug first and this row writes it. The brief is fully readable (no
BRIEF-MIRROR needed); the audited row sits on fill4b, not on the 404-mirror
list (that list is fill10/fill3d/fill13 in this brief's Other open rows), so
no rebuild and no wait is recorded.

## Question

The wave231 lander drained twelve rows in one 95-second window and zeroed
eleven seats with it. For git36's row — filed 19:58:09Z, silent in todo since
the 21:02:05Z pulse, SEEN+READY 22:03:16Z, landed commit 22:11:13Z, LANDED
note 22:15:04Z — what chain can honestly be reconstructed, was the seat really
silent for the whole 3671 s the brief names, where do its two READY clocks
(artefact stamp 21:22:55Z, hub SEEN+READY 22:03:16Z) leave the true
READY→LANDED latency, was it first-try, and what must the fleet do first when
the longest silent-todo recovery still landed inside the wave's mid-band?

Definitions (provenance per value; no clock is pooled across tiers):

- **M / G** = measured in git in this worktree this run; **B** = brief/hub-stated;
  **A** = artefact-stated inside a landed payload in this clone; **D** = derived
  this run by stdlib arithmetic on G+B+A; **M-text** = quoted by a file already
  in this clone; **n/p** = not published in the brief or this clone (never estimated).
- **LANDED note** = the hub `done_at` second the brief quotes (B). **Committer
  clock** = the `git log` committer time of the landed sha (G). They are
  different clocks; a subtraction across them is D and is read as an offset,
  never as a seat leg.
- **READY→LANDED latency** exists twice for this row and is never pooled:
  the hub leg (B−B: hub READY 22:03:16Z → LANDED note) and the artefact leg
  (A→B: artefact READY stamp 21:22:55Z → LANDED note). The supervisor posts
  SEEN/READY only after its own `pytest -q` and branch push
  (`burst/supervisor.py:537-538`), so an agent-side stamp *must* precede the
  hub note by construction; the 2421 s between them is route-plus-wait, n/p split.
- **First-try** = no FIX note / FIX→todo flip before landing, evidenced by the
  brief's lists plus a negative in-clone search for a second commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D).
- **filed→SEEN stall** = hub SEEN second minus filing decode (D+B).
- **Seat-silent leg** = hub SEEN second minus the brief's pulse second (B+B):
  the interval the row sat in todo after its pulse, hub-side. It measures the
  board's view of the seat, not the seat's activity (see F3).
- **Seat-zero epoch** = gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends it, decomposed into refill reaction + row
  service + idle-at-probe.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-12T19:58:09Z (D); pulse 21:02:05Z (B); artefact
  READY stamp 21:22:55Z (A); hub SEEN+READY 22:03:16Z (B); landed commit
  22:11:13Z (G); LANDED note 22:15:04Z (B).
- Wave231: the twelve wave commits 22:10:42Z–22:12:17Z (G), span 95 s; LANDED
  notes 22:14:44Z–22:15:21Z (B, eleven of the twelve).
- Seat context: git36's previous LANDED note 2026-12-12T19:43:34Z for row
  `t_261212170054171d9d` (B-text, carried by the audited artefact at its
  `:6-7`); leader probe OPEN=0 at 19:55:41Z for this seat (B-text, artefact
  `:187-188`); the two zeroing leader probes 22:14:18Z and 22:16:43Z OPEN=0
  (B, this brief).
- This row filed 2026-12-12T22:19:40Z (D); the carries freeze at HEAD
  `ba8c4b8` (git14 wave231 squash, G) with reads at 2026-12-12T23:59Z (G).
- Cycle231 context (B, context only, never recomputed): scoped landed ≥997; the
  restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-12, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**M-text** quoted by a file in this clone; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261212195809230e78` filed (row-id encoding `261212195809`) | 2026-12-12T19:58:09Z | D (id decode; corroborated by the audited artefact's own refill line, `studies/git36-wave218-landing-1212.md:189`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no `.superleader/` board state and no `.jsonl` event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`) |
| E3 | Pulse; row silent in todo from here | 2026-12-12T21:02:05Z | B (this brief: "silent todo since pulse 21:02:05Z") |
| E4 | Artefact READY stamp (agent-side): the landed payload's READY block is stamped here, and names no sha (sha = n/m until squash, recoverable only by identity recipe) | 2026-12-12T21:22:55Z | A (`studies/git36-wave218-landing-1212.md:519-525`) |
| E5 | Hub SEEN + READY (todo) | 2026-12-12T22:03:16Z | B (this brief: "SEEN+READY todo 22:03:16Z"); the branch ref is absent in-clone (G-negative, `git for-each-ref` grep empty) |
| E6 | Landed commit `190c64aa8c6544895d49cecc6644346d28a0453a`: parent `a117055` (git19, 22:11:08Z), child `60b43ae` (git37, 22:11:20Z), 1 file / +537−0 (`studies/git36-wave218-landing-1212.md`), blob `cb33d6e81d5158c6893350320354467a8066f0b2` byte-identical to HEAD's copy, ancestor of HEAD, author = committer `B4L Fleet <fleet@b4l.invalid>` | committer 2026-12-12T22:11:13Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log 190c64a..HEAD -- <path>` empty) |
| E7 | LANDED note (done_at) | 2026-12-12T22:15:04Z | B (this brief allocation) |
| E8 | Hub READY→LANDED latency (E5→E7) | 708 s = 11m48s | D (B+B) |
| E9 | Landed-commit→LANDED-note offset (E6→E7) | 231 s | D (G+B) |
| E10 | Artefact READY→LANDED (E4→E7), kept separate from E8 | 3129 s = 52m09s; A→B READY gap (E4→E5) 2421 s = 40m21s | D (A+B, B+B); never pooled with E8 |
| E11 | Row service, filed→LANDED (E1→E7) | 8215 s = 2h16m55s | D (D+B) |
| E12 | filed→SEEN stall (E1→E5) | 7507 s = 2h05m07s = 91.4% of E11 | D (D+B); see F5 on the sibling h/m label |
| E13 | Seat-silent leg (E3→E5) | 3671 s = 1h01m11s = 48.9% of E12, 44.7% of E11 | D (B+B) |
| E14 | Pulse→artefact stamp (E3→E4): the seat is demonstrably active this far into its hub-side silence | 1250 s = 20m50s | D (B+A) |
| E15 | Second commit naming the row (a FIX round or drift) | none — `git log --all --grep t_261212195809230e78` = 1 commit (`190c64a`) | G |
| E16 | Re-run of the audited payload's own named CHECKs on the landed blob (blob = HEAD's copy): its READY claims grep = 70; freshness dated=21 | grep measured 71; freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` reproduces its 21 | G (this run; payload claims at `studies/git36-wave218-landing-1212.md:527-533`) |
| E17 | git36's previous LANDED note (row `t_261212170054171d9d`) and the OPEN=0 probe after it | 19:43:34Z; probe 19:55:41Z | B-text (audited artefact `:6-7,187-188`) |
| E18 | Zeroing leader probes; this row filed | 22:14:18Z and 22:16:43Z OPEN=0 (B); this row 22:19:40Z (D) | B + D (id decode `261212221940`) |
| E19 | Cycle231 context: scoped landed ≥997; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E3-E18)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → probe (E17) | 19:43:34Z → 19:55:41Z | 727 | idle-at-probe, prior epoch tail | D (B-text+B-text) |
| probe → audited row filed | 19:55:41Z → 19:58:09Z | 148 | refill reaction | D (B-text+D) |
| previous LANDED → filed (refill total) | 19:43:34Z → 19:58:09Z | **875** | refill reaction | D (B-text+D) |
| filed → pulse | 19:58:09Z → 21:02:05Z | 3836 = 1h03m56s | pre-pulse stall; claim split inside it is n/p (E2) | D (D+B) |
| pulse → artefact READY stamp | 21:02:05Z → 21:22:55Z | **1250 = 20m50s** | seat active inside hub-side silence (E14) | D (B+A) |
| artefact stamp → hub SEEN+READY | 21:22:55Z → 22:03:16Z | **2421 = 40m21s** | push/pytest/SEEN route plus wait; split n/p (E10) | D (A+B) |
| pulse → hub SEEN (seat-silent leg) | 21:02:05Z → 22:03:16Z | **3671 = 1h01m11s** | the brief's named recovery leg (E13) | D (B+B) |
| filed → SEEN+READY (stall) | 19:58:09Z → 22:03:16Z | **7507 = 2h05m07s** | pickup stall | D (D+B) |
| hub SEEN+READY → landed commit | 22:03:16Z → 22:11:13Z | **477 = 7m57s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 22:11:13Z → 22:15:04Z | **231 s** | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 22:03:16Z → 22:15:04Z | **708 s = 11m48s** | 7507 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → LANDED (separate clock) | 21:22:55Z → 22:15:04Z | 3129 s = 52m09s | agent-stamp view; never pooled with the row above | D (A+B) |
| **row service (filed → LANDED note)** | 19:58:09Z → 22:15:04Z | **8215 s = 2h16m55s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 2 | 22:15:04Z → 22:16:43Z | 99 | idle-at-probe | D (B+B) |
| probe 1 → this row filed | 22:14:18Z → 22:19:40Z | 322 | refill reaction after the wave | D (B+D) |
| probe 2 → this row filed | 22:16:43Z → 22:19:40Z | **177 = 2m57s** | refill reaction after the wave, from the later probe | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 2) | 19:43:34Z → 22:16:43Z | **9189 s = 2h33m09s** | 875 + 8215 + 99 = 9189, exact | D |

Inside the 9189 s epoch: row service 8215 s = **89.40%**, reactive legs
974 s = 10.60% (refill 875 s + idle-at-probe 99 s). Inside row service the
pre-SEEN stall is 7507 s = **91.38%**, the seat-silent leg alone is
3671 s = 44.69%, and the hub READY→LANDED land leg is 708 s = 8.62% (D).

## The seat-silent leg, split three ways (the audit this brief names)

The brief calls this row the longest silent-todo recovery, and its sibling
brief for git14 names git36 in the same words
(`studies/git14-wave231-landing-1212.md:423`). Only two seats in the wave231
allocation carry a named pulse second: git14 (pulse flip to todo 21:17:02Z,
on file at `studies/git14-wave231-landing-1212.md:143,179,297`) and git36
(21:02:05Z). Their hub-side silent legs, recomputed here:

| Seat | Pulse (B) | Hub SEEN+READY (B) | Seat-silent (D) | Artefact stamp inside the silence? |
|---|---|---|---:|---|
| git14 (fill2c) | 21:17:02Z | 21:56:24Z | 2362 s = 39m22s | n/p in this clone (no A clock carried) |
| **git36 (fill4b, audited)** | **21:02:05Z** | **22:03:16Z** | **3671 s = 1h01m11s** | **yes — artefact READY stamp 21:22:55Z, 1250 s in (E14)** |

3671 s ÷ 2362 s = **1.55×**: git36's is the longest *named* silent-todo
recovery of the wave, and it is also the only one of the two whose silence can
be shown from inside the clone to contain seat activity. The 3671 s splits,
on two different clocks that must not be pooled into one seat leg, into
1250 s pulse→artefact-stamp (B+A: the seat had written its study and stamped
its READY block) and 2421 s artefact-stamp→hub-SEEN (A+B: the supervisor's
push → `pytest -q` → SEEN/READY route at `burst/supervisor.py:537-538`, plus
whatever queue wait sits inside it, split n/p). Before the pulse, a further
3836 s filed→pulse stall has no internal clock at all (claim instant n/p, E2).

So the recovery this audit was asked to measure is real but misnamed at hub
resolution: the *board* was silent for 3671 s; the *seat* was silent for at
most the 2421 s after its own stamp, and demonstrably not silent for the
first 1250 s of the named leg. A gauge that reads only the board would have
paged a working seat.

## Wave231 — git36's place in the twelve-commit, 95 s drain (G joined to B)

All twelve wave commits are parent-contiguous on the main line (measured in
the sibling audits at `studies/git13-wave231-landing-1212.md:197-204` and
re-verified for git36's neighbourhood this run: `a117055` → `190c64a` →
`60b43ae`). Positions 1-12 are that chain's order.

| Pos | Seat | Row | Sha (7) | Commit (G) | SEEN (B) | Landed note (B) | Seat wait (D) | Offset (D) |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | git14 | t_2612122000539ec22a | 3a08b5a | 22:10:42Z | 21:56:24Z | 22:14:44Z | 858 s | 242 s |
| 2 | git13 | t_261212201808471538 | 629e4e1 | 22:10:46Z | 21:56:41Z | 22:14:47Z | 845 s | 241 s |
| 3 | git25 | t_2612121930168f24d9 | 0340e38 | 22:10:53Z | 22:02:14Z | 22:14:49Z | 519 s | 236 s |
| 4 | git31 | t_261212204406ee442e | 6e65602 | 22:10:59Z | 22:02:16Z | 22:14:53Z | 523 s | 234 s |
| 5 | git30 | t_261212184922dddc35 | f7e9a0f | 22:11:04Z | 22:02:23Z | 22:14:57Z | 521 s | 233 s |
| 6 | git19 | t_2612121933057c15d2 | a117055 | 22:11:08Z | 22:02:44Z | 22:15:01Z | 504 s | 233 s |
| **7** | **git36 (audited)** | **t_261212195809230e78** | **190c64a** | **22:11:13Z** | **22:03:16Z** | **22:15:04Z** | **477 s** | **231 s** |
| 8 | git37 | t_26121219581061e07b | 60b43ae | 22:11:20Z | 22:03:20Z | 22:15:06Z | 480 s | 226 s |
| 9 | git40 | t_26121219581218e68d | bbda4ad | 22:11:31Z | 22:03:24Z | 22:15:09Z | 487 s | 218 s |
| 10 | git1 | t_2612121734128bdb7c | 5ce9b4c | 22:11:46Z | n/p | n/p | — | — |
| 11 | git3 | t_261212173414ba2553 | 91db2a8 | 22:11:59Z | 22:08:57Z | 22:15:16Z | 182 s | 197 s |
| 12 | git32 | t_2612121930202eb6b1 | 3d33a76 | 22:12:17Z | 22:09:12Z | 22:15:21Z | 185 s | 184 s |

Pass totals (D, recomputed this run from the G+B cells above): commits span
95 s (22:10:42Z→22:12:17Z), 12 rows; the eleven LANDED notes span 37 s in
exact commit order; per-row offsets 184-242 s, mean 225.0 s, strictly
decreasing with position; seat waits 182-858 s; hub READY→LANDED 369-1100 s,
mean 732 s. git36 sits at position 7 of 12 with the wave's median-ish cells
on every land leg (wait 477 s = 3rd smallest of eleven, offset 231 s,
land 708 s against a 732 s mean) — nothing about its landing was extreme;
all of its extremeness is in the pre-SEEN stall.

The fill4b trio filed together and was picked up together: git36 19:58:09Z,
git37 19:58:10Z, git40 19:58:12Z (3 s span, D); SEEN 22:03:16Z / 22:03:20Z /
22:03:24Z (8 s span, B); stalls 7507 / 7510 / 7512 s. Three seats, one batch
wake — the stall is a property of the cohort's pickup, not of any one seat.

## Findings

**F1 — The landing is identity-measured.** Exactly one commit on the main line
names row `t_261212195809230e78` (`190c64a`), it adds exactly one file
(537 lines, the audited artefact), its blob `cb33d6e` is byte-identical to
HEAD's copy, it is an ancestor of HEAD, and no later commit touches the path
(E6/E15). No branch ref survives (E5), so the branch-tip leg is refused
rather than reconstructed — the same posture the artefact itself took.

**F2 — This row has two READY clocks 2421 s apart, and only one of them is a
latency.** The artefact stamp (A, 21:22:55Z) is the agent writing its own
READY block before its commit exists; the hub SEEN+READY (B, 22:03:16Z) is
the supervisor posting after push and a green `pytest -q`
(`burst/supervisor.py:537-538`; the gate that consumes it,
`superleader/land_gate.py:118-160`, never reads the artefact's stamp). The
hub leg READY→LANDED = 708 s (E8) is the fleet-comparable number and sits
inside the wave's [369 s, 1100 s] band. The artefact leg = 3129 s (E10) is a
different quantity (agent finish → hub landed) and must never be quoted as
READY→LANDED; the 2421 s gap between the stamps is route-plus-wait with an
n/p split, not seat idleness and not lander delay.

**F3 — "Silent in todo" is a board reading, and this seat was working inside
it.** The pulse→artefact-stamp leg is 1250 s (E14): at 21:22:55Z the seat had
already written the 537-line payload and stamped its READY block, 20m50s
into the 3671 s the brief names as its silent-todo recovery. Hub silence and
seat silence are different observables; only the second is H01's case
(`burst/KIT_PREAMBLE.txt:19`: fill idle agents and open rows now), and no
in-clone clock reads it today — the board's note `at` seconds exist hub-side
and `notes_of` drops them in-tree (`burst/supervisor.py:102-106`).

**F4 — Longest named silent-todo recovery, 1.55× the only other named leg.**
3671 s (git36) vs 2362 s (git14, `studies/git14-wave231-landing-1212.md:204`):
both recomputed here from their B pulse and SEEN seconds. Scoped claim: of
the seats whose brief names a pulse second. The other nine stalls in the
wave (4690-16483 s) carry no pulse second in this brief, so no wider ranking
is claimed.

**F5 — Inherited labels must be recomputed, not trusted: one sibling h/m
label is wrong.** `studies/git13-wave231-landing-1212.md:242` prints git36's
stall as "7507 s = 2h10m07s"; 7507 s is 2h05m07s (2×3600 + 5×60 + 7), measured
here by stdlib subtraction (E12). The seconds value agrees everywhere
(git19's table carries 7507 too, `studies/git19-wave231-landing-1212.md:223`);
only the derived h/m rendering slipped. Low blast radius, exact lesson: quote
seconds first, derive h/m at read time, never inherit a rendered duration.

**F6 — The stall is a batch property (fill4b trio), and the land leg is not
the story.** Filed within 3 s, SEEN within 8 s, stalls within 5 s of each
other (7507/7510/7512 s): the three fill4b seats were woken as a cohort after
~2h05m. Once SEEN, git36's land leg is unremarkable mid-band (477 s wait +
231 s offset = 708 s, against wave mean 732 s). Optimising this seat's land
leg could at most recover its 477 s wait; the 7507 s stall is 15.7× that.

**F7 — The audited payload's numbers mostly survive a re-run; its grep count
is off by its own READY block.** On the landed blob: freshness reproduces its
claimed `dated=21` exactly (E16); the brief CHECK `grep -cE` measures 71
lines against the 70 its READY block claims — the READY block itself, added
after the measurement, carries dated lines (the classic self-reference +1).
Its suite figure (5093 passed) is quoted history from its checker; this row
re-runs the suite on its own branch state (CHECK below).

**F8 — First-try at every level the clone can see.** No FIX note in the brief,
one commit naming the row, no later touch of the path, payload scope met
(one file, +537), freshness reproduced (E15/E16). The artefact names no sha
at all (`:520-525`, "sha = n/m until the supervisor squashes") — the honest
refusal its own lineage evolved toward, and the reason F1's identity recipe
is the only sha evidence this row leaves.

**F9 — The seat-zero epoch closed at 9189 s with 89.40% service, and refill
keeps shrinking.** 875 s refill + 8215 s service + 99 s idle-at-probe =
9189 s exactly (stage table). Refill after this wave: 322 s from probe 1,
177 s from probe 2 (E18) — against this seat's own pre-row refill of 875 s
(148 s of it probe→filing). The epoch's cost is not refill or probe
idleness; 91.4% of service is the pre-SEEN stall, and 44.7% of service sits
inside the one named silent-todo leg.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no new
cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Meter the seat-silent leg separately from the board-silent leg: at ingest, record pulse second, first artefact/activity stamp, and hub SEEN second per row, and alarm only when a seat is *provably* idle (todo + old row + no activity stamp) past 15 minutes. Measured here: git36's 3671 s board-silence contained provable activity at +1250 s (E14), so a board-only alarm pages a working seat, while git14's 2362 s leg has no A clock at all — the two legs are currently indistinguishable, which is exactly H01's blind spot | 5 | 5 | 5 | **5.00** |
| 2 | Label every READY clock by tier (A agent stamp vs B hub note) in every study and board view, and never pool them into one latency. Measured here: the same row's READY→LANDED is 708 s (B→B) or 3129 s (A→B) depending on tier, a 2421 s spread that is route-plus-wait, not performance (`burst/supervisor.py:537-538` posts B only after push + green pytest) | 5 | 4 | 4 | **4.40** |
| 3 | Recompute every inherited duration from its raw seconds before quoting it; print seconds first, h/m second. Measured here: a sibling audit's correct 7507 s carried a wrong rendering (2h10m07s for 2h05m07s, `studies/git13-wave231-landing-1212.md:242`), caught only by re-subtraction | 4 | 5 | 4 | **4.30** |
| 4 | Publish READY→LANDED per wave as seat-wait + offset band, never as seat blame. Measured here: git36 477 s + 231 s = 708 s inside wave231's [369 s, 1100 s], mean 732 s; its stall (7507 s) is 15.7× its seat wait | 4 | 4 | 5 | **4.30** |
| 5 | Read fill cohorts as batches: when seats file within seconds, judge their pickup together. Measured here: fill4b trio filed in 3 s, SEEN in 8 s, stalls 7507/7510/7512 s — one wake event, three seats | 3 | 5 | 3 | **3.60** |

**Winner: rule 1 (5.00).** DO THIS FIRST: add the three-clock ingest record
(pulse `at`, first activity stamp, hub SEEN `at`) and alarm on the provable
idle interval only, so the next 3671 s board-silence is split at minute 15
into "working, unposted" vs "idle seat, open row" instead of at landing.
The board already keeps the note `at` seconds hub-side and `notes_of` drops
them in-tree (`burst/supervisor.py:102-106`), so the meter belongs at ingest,
not in a study — this row is studies-only per its CHANGE-ONLY scope and
writes it as the first executable step for a builder row.

Rule 2 keeps this row's own two READY clocks from ever being averaged into a
fake latency. Rule 3 is this audit's re-measure discipline, applied to
siblings as well as to the artefact (F5/F7). Rule 4 keeps a wave's queue
honest instead of charging a seat for the lander's pass. Rule 5 records that
the fill4b stall was one cohort wake, so per-seat blame would triple-count
one event.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds the pulse/activity/SEEN triple at ingest (the SEEN
note's `at` second is already in the board's event list, per
`burst/supervisor.py:102-106`'s shape), with 2026-12-12T21:02:05Z →
21:22:55Z → 22:03:16Z (git36: silent 3671 s, active by +1250 s) and
2026-12-12T21:17:02Z → 21:56:24Z (git14: silent 2362 s, activity n/p) as its
first fixtures, and a red-first test that fails when an idle seat and a filed
row coexist for more than 15 minutes with no claim *and* no activity stamp.
The same row may label READY clocks by tier (rule 2) with this row's
708 s (B) vs 3129 s (A) pair as its red fixture.

## Sources

All rows dated; age class per this file's thresholds (tool/data ≤60 d, method
≤2 y from the 2026-12-12 study date; proven math not used). In-threshold dated
sources: 18. Reference date: the `Date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill11 allocation: pulse 21:02:05Z, SEEN+READY 22:03:16Z, LANDED 22:15:04Z, probes 22:14:18Z / 22:16:43Z OPEN=0, scoped landed ≥997, open≥50 / every-seat≥1, "audit longest silent-todo recovery") | 2026-12-12 | row t_261212221940799e09 | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `190c64a` (committer 22:11:13Z, parent `a117055`, child `60b43ae`, 1 file +537−0), blob `cb33d6e` = HEAD's copy, ancestor rc=0, later-touch empty, one commit naming the row; HEAD `ba8c4b8` | 2026-12-12 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --all --grep` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its READY stamp 21:22:55Z and no-sha refusal, its previous LANDED 19:43:34Z and 19:55:41Z probe, its CHECK claims (grep 70, dated=21, suite 5093), its tier definitions | 2026-12-12 | studies/git36-wave218-landing-1212.md:6-7,106-109,187-189,517-533 | tool, ≤60 d |
| 4 | Re-run of the audited payload's named CHECKs on the landed blob: grep = 71 (claimed 70); freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` | 2026-12-12 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The same-wave sibling audit carrying the wave table, the git14 pulse-flip clocks and the stall column this file re-derives (including its 2h10m07s label, F5) | 2026-12-12 | studies/git13-wave231-landing-1212.md:197-254 | method, ≤2 y |
| 6 | The sibling audit that names git36 as the longest silent-todo recovery in its source row and carries git14's 2362 s silent leg | 2026-12-12 | studies/git14-wave231-landing-1212.md:143,179,204,423 | method, ≤2 y |
| 7 | The sibling audit whose wave row independently carries git36's 7507 / 477 / 231 / 8215 cells | 2026-12-12 | studies/git19-wave231-landing-1212.md:223 | method, ≤2 y |
| 8 | The supervisor's push + pytest + SEEN/READY route (hub READY exists only after a green run on the pushed branch) and the `notes_of` reader that drops the note `at` | 2026-12-12 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 9 | The land gate's decision set: newest READY, FIX-after-READY hold, sha-prefix, SEEN-before-READY; it never reads an artefact stamp | 2026-12-09 (file date; code read 2026-12-12) | superleader/land_gate.py:118-160 | tool, ≤60 d |
| 10 | The READY note's spelling contract: 7+ hex required, cut to twelve — the artefact's no-sha refusal is a choice, not a format limit | 2026-12-12 (code read) | superleader/ready_note.py:48-65 | tool, ≤60 d |
| 11 | The branch-prune rule that deletes row branches already reachable from main — why no branch ref survives to re-check (E5) | 2026-12-12 (code read) | superleader/branch_prune.py:1-23,317-361 | tool, ≤60 d |
| 12 | The row-id filing decode used for every D filing clock | 2026-12-10 (file date; code read 2026-12-12) | tests/test_fill23_claim_to_land_1210.py:148-152 | tool, ≤60 d |
| 13 | The verifier's rule that a salvage claim is no claim — grading context for E15 | 2026-12-12 (code read) | tests/test_verify_burst_results.py:128,180 | tool, ≤60 d |
| 14 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Date:` line) | 2026-12-12 (code read) | tools/study_freshness_check.py:4-11 | tool, ≤60 d |
| 15 | This seat's prior audit lineage: the wave204 payload whose READY sha the artefact re-grades, and the wave191 refusal generation | 2026-12-12 | studies/git36-wave204-landing-1212.md, studies/git36-wave191-landing-1212.md | method, ≤2 y |
| 16 | The in-tree record that `tools/test_study_door.py` is absent and the embedded STUDY note is the FIRST-GO record | 2026-12-11 (file dates) | tests/test_fill12_cohort_completion_1210.py:93 | tool, ≤60 d |
| 17 | The kit rule this row's winner operationalizes: fill idle agents and open rows now; never end a turn while work exists | 2026-12-12 | burst/KIT_PREAMBLE.txt:19 (H01) | method, ≤2 y |
| 18 | The exam-case catalogue the row's classes are graded against (evidence without output is no evidence; no invented numbers) | 2026-12-12 | evals/cases/README.md | tool, ≤60 d |

Dated sources inside their class: S1-S18 = 18. Interval, subtraction, mean,
share, band and epoch arithmetic over the dated G+B+A clocks above is proven
math, flagged here and excluded from that count. Hub claim instants, the
pulse→claim split, and the artefact→hub route's internal split are n/p
wherever graded above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim instant, E2 stops being n/p and the
  3836 s filed→pulse leg splits into unclaimed-wait and claimed-but-silent;
  F3/F4's scoped claims (post-pulse clocks) are unaffected.
- If the branch ref `burst/t_261212195809230e78` is recovered from a runner's
  reflog, the branch-tip leg stops being refused; F1's identity cells and
  F8 do not depend on it.
- If the artefact stamp 21:22:55Z is shown to be a template/replay artefact
  rather than a same-session write, F3's "provably active at +1250 s" weakens
  to "stamped active"; the A/B tier separation (F2) stands either way, since
  the stamp exists in the landed blob (`cb33d6e` = HEAD).
- If a FIX round for the audited row is later found, it would appear as a
  second commit naming the row (E15) or a FIX note in a hub export, and F8
  would weaken to "first-try at commit level, unverified hub-side".
- If the two 404-blocked rows' briefs prove earlier mirror arrival than their
  SEEN clocks, the wave stall means shift; git36's own B cells are superseded
  only by a hub recount, and every D is then recomputed, not patched.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed.
- The previous LANDED note and probe (E17) are carried by the audited
  artefact's brief, not re-observed at the hub; if the hub disagrees, F9's
  epoch is recomputed from the hub's values.
- This file audits study rows, not code behaviour; if a later audit lands a
  second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave231-landing-1212.md` → 47 lines (≥5 required; the
  evidence and source tables carry 18 dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave231-landing-1212.md` → exit 0, no STALE line
  (`dated=23 oldest=2026-12-09 reference=2026-12-12`; 18 source rows, every
  dated source 2026-12-09..2026-12-12, reference 2026-12-12).
- Audited payload's own CHECK re-run (E16): `grep -cE` = 71 vs its claimed 70;
  freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` = its claimed 21.
- Ghost/identity checks (E5/E6/E15): branch ref absent (`git for-each-ref`
  grep empty); squash `190c64a` blob `cb33d6e` = HEAD, ancestor rc=0,
  later-touch empty; exactly 1 commit naming the audited row.
- Derived-number audit (stdlib, this run): hub READY→LANDED 708 s; offset
  231 s; seat wait 477 s; artefact READY→LANDED 3129 s; A→B READY gap 2421 s;
  row service 8215 s; pre-SEEN stall 7507 s (91.38% of service; 2h05m07s);
  seat-silent 3671 s (48.90% of stall, 44.69% of service); pulse→stamp 1250 s;
  epoch 875+8215+99 = 9189 s = 2h33m09s, service share 89.40%; refill
  875 / 148 / 322 / 177 s; wave commit span 95 s and note span 37 s over
  twelve commits; offsets 184-242 s mean 225.0 s; hub lands 369-1100 s mean
  732 s; git36 silent vs git14 silent 3671/2362 = 1.55×; fill4b trio filing
  span 3 s, SEEN span 8 s, stalls 7507/7510/7512 s. All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`, exit 0 (checker sub-agent,
  this branch's final state).

## Row note (for row t_261212221940799e09)

Stand-down (done-when 0): checked 2026-12-12T23:59Z before the first edit — the
slug is absent from the tree and from every ref and no commit names this row;
no sibling row landed it first. The brief was fully readable (no
BRIEF-MIRROR), and the audited row's fill4b origin is not on the 404 list, so
this row neither waited nor rebuilt a brief. Only this one studies file is
added by this row; the pre-existing unstaged harness `opencode.json` edit is
untouched per the Scope note.

Chain in one line: filed 2026-12-12T19:58:09Z → (claim n/p) → pulse 21:02:05Z
→ artefact READY stamp 21:22:55Z (A, +1250 s, no sha named) → hub SEEN+READY
22:03:16Z (B) → landed commit `190c64a` 22:11:13Z, position 7 of the
twelve-commit 95 s drain → LANDED note 22:15:04Z → probes 22:14:18Z /
22:16:43Z OPEN=0 → this row filed 22:19:40Z. Seat-silent leg 3671 s (longest
named, 1.55× git14's 2362 s), stall 7507 s = 91.4% of the 8215 s service;
hub land 708 s (477 s seat wait + 231 s offset); epoch 9189 s at 89.40%
service; first-try.

Lesson ranked 1st: meter the seat-silent leg separately from the board-silent
leg — alarm on provable idleness (todo + open row + no activity stamp), not
on hub silence, which this seat filled with work 1250 s in.

READY note (for row t_261212221940799e09):

```
READY burst/t_261212221940799e09 7a06d04b2981
SEEN: grep -cE date = 47; freshness exit 0 (no STALE, dated=23, oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); squash 190c64a blob cb33d6e == HEAD;
      wave pass 12 commits 95 s, epoch 9189 s at 89.40% service, silent leg 3671 s
```

READY record: the sha above is recorded from the live first commit carrying
this file (`git cat-file -t` verified at placement time; later commits on this
branch only refine this same file in place). Posting the note is lead-side
(the board transport is network-only and this environment allows no network
call), so the note is written here verbatim rather than claimed as posted —
the same practice the audited payload recorded at its lines 517-533.

## FILES

`studies/git36-wave231-landing-1212.md` (new file; only file changed on this
branch)
