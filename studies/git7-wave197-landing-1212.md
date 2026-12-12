# git7 wave197 landing: row t_261212152947be4d4e done 15:42:18Z — a 200 s READY→LANDED whose note-flush leg dominates, landing on a clone where the READY object is already pruned

Slug: `studies/git7-wave197-landing-1212.md` · Study date: 2026-12-12 · Seat: git7 ·
Subject row: `t_261212152947be4d4e` (git7, `SL-GOAL study git7-wave196-landing-1212 [fill1]`;
board done 2026-12-12T15:42:18Z per this row's brief) · This row:
`t_261212154802e21ad1` (git7, SL-GOAL study fill1b / cycle197).

Freeze times, each stated on the line that uses it (never smoothed):
brief-relayed chain 2026-12-12T15:29:47Z (subject filed, also derivable from its
id) -> 15:38:58Z (SEEN+READY, sha `88f7251d2d67`) -> 15:42:18Z (LANDED/done,
squash `a578f34023ba`) and leader probe 2026-12-12T15:45:35Z (OPEN=0 for git7);
git-measured squash committer 2026-12-12T15:40:04Z (bot identity, `-0500`), its
parent `aff9260821f9` committer 2026-12-12T15:26:11Z; this row filed
2026-12-12T15:48:02Z (id-derived) and its worktree stood up
2026-12-12T16:02:02Z (reflog reset); repo freeze in this worktree HEAD
`a578f34023ba421cca43e5c79c38cc1c837dca77` = this branch's base, `origin/main`
`762c766416bc17a5395b4dbbd3fecbb13b4ca38b` 11 commits ahead (tip committer
2026-12-12T16:45:45Z), wall-clock freeze of this study 2026-12-12T16:47:13Z UTC
(`date -u`, measured this session). The board is not in this clone
(`.superleader/board.db` holds 0 rows and the directory is git-ignored), so no
board clock is recomputed here.

Stand-down (Done-when 0): `studies/git7-wave197-landing-1212.md` was absent at
build start — `ls` of that exact path returned "No such file or directory",
`ls studies/ | grep -E 'wave197|fill1b'` had no hit, and
`git log --all --grep wave197` returned no commit — so no sibling row landed
this slug first and nothing is stood down.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git7 study row `t_261212152947be4d4e` end to end on labelled
  clocks — filed -> claim/SEEN -> branch commit (READY at/by/sha) -> squash ->
  board LANDED note — with READY→LANDED as a point value split into lander-wait
  and note-flush legs; a first-try vs FIX verdict; whether the READY artifact
  survives in-clone for a tree-equivalence re-proof; whether the wave196
  prescriptions (relay SEEN+READY at+sha on every fill row; stamp branch head +
  tree in the LANDED note; grade reword rows as doc work) were adopted, and
  what this landing shows about each; >=5 dated sources inside thresholds; and
  a ranked fleet lesson (first = do first). One new file only: this slug.
- BEST: reuse-after-audit of the landed predecessors that already fix the
  method — `studies/git7-wave196-landing-1212.md` (labelled clocks, the
  READY→LANDED split, the tree-not-sha proof; it is my subject's own output
  and the direct comparative baseline), `studies/git7-wave175-landing-1212.md`
  (the 234 s < x <= 7081 s bound this line of studies closes, and
  `notes_of` dropping the note `at`), `studies/second-journey-landed-1212.md`
  (the closest shape — a study row's landing delivered from the refill row —
  but its READY instant is unrecorded, which is the gap this file fills),
  `studies/zero-seat-recovery-1210.md` (the cadence law my F4 instantiates),
  `studies/seat-reaccumulation-1210.md` (the self-refill shape), and
  `studies/same-seat-double-landing-1210.md` (READY-age untestable without note
  times). What no prior file holds: the first READY→LANDED split in which the
  note-flush leg dominates (134 s vs 66 s, against wave196's 307 s vs 127 s),
  and the first landing of this line whose READY object is pruned from the
  clone, so the tree proof that worked for wave196 cannot be re-run here.
- DATA (all measured 2026-12-12 in this clone unless labelled B): squash
  `a578f34023ba421cca43e5c79c38cc1c837dca77`, author/committer the fleet bot
  identity 15:40:04Z `-0500`, parent `aff9260821f982da536a9dc717cb40412ff77a72`,
  tree `3875794a8d23b5d53a82f6cf492e80d5f14fece7`, diff vs parent 1 file
  +316/-0 (`studies/git7-wave196-landing-1212.md`), worktree copy identical
  (`git diff` empty), exactly 1 commit parent..squash, HEAD = this branch's
  base, `origin/main` ahead 11 (commits spanning 16:08:00Z-16:45:45Z), reflog
  worktree reset 16:02:02Z, wall clock 16:47:13Z. The READY sha
  `88f7251d2d67` is **not a valid object name** in this odb
  (`git cat-file -t`), 0 refs (local branch and remote-tracking) name the
  subject row, and `git log --all --grep t_261212152947be4d4e` returns exactly
  the one squash. `.superleader/board.db` has 0 rows. Brief (B): subject filed
  15:29:47Z (also id-derived), SEEN+READY 15:38:58Z naming `88f7251d2d67`, done
  15:42:18Z, probe 15:45:35Z OPEN=0, scoped landed >=861 (cycle197); other open
  rows (8 mirror-404 BURST, 7 HELP7-released, git15 requeued) are brief-relayed
  context only. Claim instant and note texts are absent from the clone and stay
  bounded, never invented.
- PLAN: (1) stand-down check (done); (2) evidence table with a provenance tier
  per cell (B brief-relayed / G git-measured / D derived); (3) recompute every
  interval with stdlib `datetime`; (4) attempt the wave196 tree-equivalence
  proof and record its failure mode honestly (the READY object is absent);
  (5) read what the landed diff actually changed; (6) first-try and FIX
  verdicts as far as evidence reaches; (7) compare both READY→LANDED legs and
  the refill path against the cycle196 and second-journey controls;
  (8) ranked fleet lessons, winner first; (9) checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite, and its output is recorded
  below.
- DONE-10/10: evidence table carrying the row id, timestamps, READY sha and
  LANDED sha with freeze times stated; READY→LANDED reported as a point value
  (200 s) with both legs (66 s wait, 134 s flush) and its cycle196 counterpoint
  (434 s; 307 s, 127 s); first-try/FIX and READY-artifact verdicts stated as far
  as evidence reaches, with the absent tree proof named; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion with the winner
  first; `git status` shows only this one studies file added (the `opencode.json`
  harness edit is pre-existing, left uncommitted, per landed precedent); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git7's subject row — itself a study row — was flipped done at
2026-12-12T15:42:18Z, 2 m 17 s after the OPEN=0 probe at 15:45:35Z would
later report, and this refill row was filed at 15:48:02Z. The brief relays a
SEEN+READY instant (15:38:58Z) with sha `88f7251d2d67`, and the LANDED sha is
`a578f34023ba` (squash, committer 15:40:04Z). Which chain legs are
repo-provable now, how long was READY→LANDED and which leg owns it, was the
landing first-try, can the landing still be proven content-equivalent to its
READY branch head, and what is the one fleet rule this single row supports?

Answer the stamps force: READY→LANDED is a 200 s point value whose **note
flush owns 67%** (134 s) against a 66 s lander wait — the opposite split from
wave196's 434 s (70.7% wait) (F2); the READY object `88f7251d2d67` is absent
from this clone, so the tree-equivalence proof wave196 could re-run is
**impossible here** and wave196's LANDED-note stamp prescription is the missing
carrier (F1); the row is first-try-in-evidence, one commit, +316/-0, a pure
documentation artifact (F3); the refill path stretched from 89 s (cycle196) to
344 s, cadence-governed (F4); and every absent leg is named, never zero-filled
(F5).

## Evidence boundary (read before the tables)

- **Git-measured (label G)** — read from objects and refs in this clone,
  2026-12-12: the squash `a578f34023ba` (parent, committer time, stats, tree,
  subject), the empty `git diff` against the worktree copy, the 1-commit span
  parent..squash, the absent READY object (`git cat-file -t 88f7251d2d67` →
  "Not a valid object name"), 0 refs for `t_261212152947be4d4e`, the
  single-commit history hit for that row id, HEAD and this branch's base,
  `origin/main` 11 ahead with its commit span, the reflog worktree reset, and
  `date -u`.
- **Brief-relayed (label B)** — this row's fill1b brief (row
  `t_261212154802e21ad1`): subject filed 15:29:47Z, SEEN+READY 15:38:58Z with
  sha `88f7251d2d67`, done 15:42:18Z, probe 15:45:35Z OPEN=0, scoped landed
  >= 861, and the mirror-404 / HELP7-released / git15 context lines. No board
  file in this clone carries them (`.superleader/board.db`: 0 rows), so they
  are quoted, never recomputed.
- **Derived from the row id (label D)** — the first 12 digits as YYMMDDHHMMSS
  UTC: subject filed 2026-12-12T15:29:47Z (also cited by wave196 as its E9);
  this refill row filed 2026-12-12T15:48:02Z. D clocks are labelled and no
  finding rests on one alone.
- **Gate-coded (label G-code)** — `superleader/land_gate.py:110-159` requires
  a SEEN note before the newest READY, no FIX after it, and the READY naming
  the branch head (prefix-compatible, >= 7 chars); `burst/supervisor.py:522-523`
  emits `SEEN: ...` then `READY <branch> <sha[:12]>`. So board-side SEEN and
  READY notes existed before the squash; their instants are brief-relayed.
- **Absent (named, never filled)** — the claim instant, the SEEN/READY/FIX
  note texts (the board is not in this clone and `notes_of` drops the note
  `at`, `burst/supervisor.py:102-107`), any board-side FIX note for this row,
  the READY commit object and its tree, any brief-404/mirror leg for this row,
  and the probe cadence interval. Each absence bounds a named claim; none is
  read as a measured zero.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212152947be4d4e` filed (id-stamped) | 15:29:47Z | 0 (origin) | D: row id (matches B) |
| E2 | Claim instant (not in clone) | absent | 15:29:47Z <= claim <= READY | D bound; notes unreadable |
| E3 | SEEN+READY notes: READY names `88f7251d2d67`; SEEN present (gate) | 15:38:58Z | 549 s after E1 | B: fill1b allocation; G-code: `land_gate.py:110-159` |
| E4 | Squash `a578f34023ba421cca43e5c79c38cc1c837dca77` on main: `SL-GOAL study git7-wave196-landing-1212 [fill1] (burst agent git7, row t_261212152947be4d4e)`, parent `aff9260821f9`, 1 file +316/-0, tree `3875794a8d23` | 15:40:04Z | 66 s after E3; 618 s after E1 | G: `git show` / `git rev-parse` this session |
| E5 | Landed artifact `studies/git7-wave196-landing-1212.md`: 316 lines in the squash blob, byte-identical to this worktree's copy (`git diff` empty) | same | content delta 0 vs worktree | G: `git diff` / `git show` this session |
| E6 | READY object `88f7251d2d67`: not a valid object name; 0 refs; only the squash mentions the row id | absent | E3's artifact is unreadable here | G: `git cat-file -t` / `git for-each-ref` / `git log --all` |
| E7 | Board LANDED flip for the subject row (brief done time) | 15:42:18Z | 134 s after E4; 200 s after E3; 749 s after E1 | B: fill1b brief allocation (git7) |
| E8 | Leader probe freeze: OPEN=0 for git7 | 15:45:35Z | 197 s after E7 | B: fill1b brief intent |
| E9 | This refill row `t_261212154802e21ad1` filed (the seat's replacement work) | 15:48:02Z | 147 s after E8; 344 s after E7 | D: row id |
| E10 | This row's worktree stood up (reflog reset to the landed squash) | 16:02:02Z | 840 s after E9; 1184 s after E7 | G: `git reflog` this session |
| E11 | Repo freeze: HEAD `a578f34023ba` = this branch's base; `origin/main` `762c766` 11 ahead (16:08:00Z-16:45:45Z); wall clock | 15:40:04Z (committer); wall 16:47:13Z | 2988 s after E7 | G: `git branch -vv` / `git log` / `date -u` |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed -> READY 549 s (E1 -> E3); READY -> squash 66 s (E3 -> E4); squash ->
  LANDED note 134 s (E4 -> E7); **READY -> LANDED 200 s** (E3 -> E7).
- filed -> LANDED 749 s = 12 min 29 s.
- LANDED note -> probe 197 s (E7 -> E8); probe -> this row's filing 147 s
  (E8 -> E9); LANDED note -> this row's filing 344 s (E7 -> E9); filing ->
  worktree up 840 s (E9 -> E10); LANDED note -> wall clock 2988 s = 49 min 48 s.
- Composition of READY -> LANDED: 66/200 = 33.0% lander wait, 134/200 = 67.0%
  board-note flush.
- Same-seat squash chain on this ancestry (G): `23d5c15` 15:11:19Z ->
  `acc9bbc` 15:15:31Z (252 s) -> `aff9260` 15:26:11Z (640 s) -> `a578f34`
  15:40:04Z (833 s).

## The tree-equivalence proof, attempted and failed

Wave196 proved its landing content-identical to its READY branch head by
equal tree object ids over the same parent. That proof needs two commit
objects. This clone has one:

| Property | Needed | Here |
|---|---|---|
| READY branch commit | `88f7251d2d67`, readable | **absent** — `git cat-file -t` → "Not a valid object name" |
| READY parent/tree | readable | absent |
| Branch ref (local or remote-tracking) | resolvable | **absent** — 0 refs for `t_261212152947be4d4e`; pruned after landing |
| Squash commit + tree | readable | `a578f34023ba`, tree `3875794a8d23` (G) |
| Worktree copy of the landed file | readable | 316 lines, `git diff` vs the squash blob empty (G) |

So the honest verdict: content-equivalence between READY and LANDED is
**unprovable in this clone** for this landing — not false, unprovable. What
remains provable: the squash is one commit over its parent, its diff is the
single intended file, and the file that landed is the file this worktree reads.
A chain audit that demands the tree proof here can only report its absence.
That absence is precisely the failure wave196's rank-1 rule (R1: stamp
`branch_head` and `tree` on the LANDED note) was written to prevent: the note
outlives the object and the ref. Its adoption is unmeasurable in-clone (the
board is not here), so the prescription stays open and this row is the
measured case for it.

## What the landed diff actually changed

The squash changes exactly one file, `studies/git7-wave196-landing-1212.md`:
316 lines added, 0 deleted, no code and no test touched. The landed artifact is
itself a study — an audit of the cycle196 C12-reword row — so two consecutive
git7 landings are documentation rows, and the seat's cycle197 refill is again a
study row. By wave196's own R3 grading (a reword row is doc work, not gain),
this row's subject is upkeep too: +316 doc lines, 0 behavior change. The
upkeep is what refills the seat: the intent line of the brief says so
("Restores open >=50 and every-seat >=1"), and the scoped-landed counter moved
>= 860 -> >= 861 between the two briefs, consistent with exactly this one
landing.

## Findings

**F1 — The READY object is pruned; the equivalence proof cannot be re-run.**
`88f7251d2d67` is not a valid object name in this odb, no ref names
`t_261212152947be4d4e`, and `git log --all --grep` for the row id returns only
the squash (E6). Wave196's subject branch commit survived in-clone and its tree
was proven equal to the squash's; this landing leaves only the squash, so any
audit comparing shas — or re-proving trees — degrades to squash-only evidence.
The fix wave196 ranked first (head + tree stamped on the LANDED note) is the
only carrier that survives a prune; it is not measurable here and stays open.

**F2 — READY→LANDED is a measured 200 s, and the note flush owns 67% of it.**
The brief relayed the READY instant and sha — the field wave196's R2 asked for,
persisted into fill1b — so the leg is a point value for a second consecutive
cycle: 200 s = 66 s lander wait (15:38:58Z -> 15:40:04Z) + 134 s squash-to-note
flush (15:40:04Z -> 15:42:18Z). Against wave196's 434 s = 307 s (70.7%) wait +
127 s (29.3%) flush, the split **flipped**: the flush leg is nearly stable
(127 -> 134 s, +5.5%) while the wait leg collapsed (307 -> 66 s, -78.5%). The
row totals are nearly unchanged (766 s -> 749 s), so a total-only report would
have hidden the move entirely. Two points are not a distribution; they are two
observations that say: instrument both legs per landing, and treat the wait as
the variance carrier.

**F3 — First-try-in-evidence, and the landed artifact is pure documentation.**
Exactly one commit spans parent..squash, +316/-0 in one `studies/` file whose
worktree copy is byte-identical, and the brief names no FIX round; the gate
(`land_gate.py:110-159`) required a SEEN before the newest READY and no FIX
after it, which the brief's "SEEN+READY" relay is consistent with. A board-side
FIX before the squash is not excludable (`notes_of` drops the note `at`; the
board is absent), so the verdict is "no FIX named", not "no FIX". The build leg
(filed -> READY) was 549 s and the land leg 200 s, so this row spent 73% of its
life before READY — the mirror of wave196's subject (332 s build / 434 s land).

**F4 — The refill path stretched 3.9x, and every leg of it is cadence.**
LANDED note -> refill row filed: 89 s in cycle196 (wave196's own E9) -> 344 s
here; the probe leg alone grew 35 s -> 197 s (5.6x); this row's worktree stood
up 840 s after filing (reflog, E10) and the wall clock froze 2988 s after the
LANDED note. The control from another seat's study-row landing is 76 s
(`second-journey-landed-1212.md`). Named unknowns: the probe cadence interval
and the standup queue. Three observations (76 s, 89 s, 344 s) spread 4.5x with
no trend — this is `zero-seat-recovery-1210.md`'s law again: the zero duration
is set by refill-wave cadence, not by the landing that freed the seat.

**F5 — Honest negatives and the cross-checks that passed.** Absent: claim
instant, SEEN/READY/FIX note texts, board-side FIX notes, the READY object and
its tree, mirror-lag measurement for this row (no brief-404 named), and the
probe cadence. Cross-checks: the squash committer time (15:40:04Z) sits between
the relayed READY (15:38:58Z) and done (15:42:18Z), so the relayed chain is
time-coherent — no 4047 s misdating like the one `second-journey-landed-1212.md`
refuted; the scoped-landed counter advanced by exactly the one landing this
study audits; and while this row was open the fleet landed 11 commits on main
(16:08:00Z-16:45:45Z, ~206 s per commit), so this study is a snapshot of a
moving fleet, not of a frozen one.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill1b brief (row `t_261212154802e21ad1`): subject filed 15:29:47Z, SEEN+READY 15:38:58Z sha `88f7251d2d67`, done 15:42:18Z, probe 15:45:35Z OPEN=0, scoped landed >= 861 | 2026-12-12 | method (2y) | E1, E3, E7, E8; F2, F3, F5 |
| S2 | squash `a578f34023ba` `git show` / `git rev-parse` / `git diff` re-measured in this worktree | 2026-12-12 | tool (60d) | E4, E5, E11; F1, F2, F3 |
| S3 | absent-object checks: `git cat-file -t 88f7251d2d67`, `git branch -a`, `git for-each-ref`, `git log --all --grep t_261212152947be4d4e` (1 hit) | 2026-12-12 | tool (60d) | E6; F1, F3 |
| S4 | reflog worktree reset 16:02:02Z; `git branch -vv` (behind 11); `origin/main` commit span 16:08:00Z-16:45:45Z; `date -u` 16:47:13Z | 2026-12-12 | tool (60d) | E10, E11; F4, F5 |
| S5 | `studies/git7-wave196-landing-1212.md` (the landed artifact itself; its 434 s split, tree proof, R1-R3) | 2026-12-12 | tool (60d) | the contrast table; F1, F2, F3 |
| S6 | `studies/git7-wave175-landing-1212.md` (READY→LANDED bound 234 s < x <= 7081 s; `notes_of` drops `at`) | 2026-12-12 | tool (60d) | F1, F5; the BEST line |
| S7 | `studies/second-journey-landed-1212.md` (study-row landing from a refill row; 76 s refill control; READY instant unrecorded; refuted 04:11:48Z misdating) | 2026-12-12 | tool (60d) | F4, F5; the BEST line |
| S8 | `studies/zero-seat-recovery-1210.md` (zero duration set by refill-wave cadence, not the freeing sweep) | 2026-12-12 | tool (60d) | F4 |
| S9 | `studies/seat-reaccumulation-1210.md` (the self-refill shape; census-before-file) | 2026-12-11 | tool (60d) | F4; the BEST line |
| S10 | `studies/same-seat-double-landing-1210.md` (READY-age untestable without note times) | 2026-12-11 | tool (60d) | F5; the BEST line |
| S11 | `superleader/land_gate.py:110-159` (SEEN before the newest READY, no FIX after, READY names the branch head) | 2026-12-12 (in tree) | tool (60d) | E3 existence bound; F3 |
| S12 | `burst/supervisor.py:102-107,522-523` (notes_of drops `at`; SEEN then READY `<branch>` `<sha[:12]>`) | 2026-12-12 (in tree) | tool (60d) | E3, F3, F5 |
| S13 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds; counts dated lines under a Sources heading) | 2026-12-12 (in tree) | tool (60d) | sources classing; CHECK |

In-threshold dated sources: S1-S13 = 13 (>= 5 required), all dated inside the
60-day tool threshold at the 2026-12-12 reference (the oldest is 2026-12-11;
S1 is the same-day method source; the tool's own line count is 15 because it
also counts this section's intro and closing dated lines). The arithmetic
below is proven math.

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 15:29:47 -> 15:38:58 = 549 s;
  15:38:58 -> 15:40:04 = 66 s; 15:40:04 -> 15:42:18 = 134 s; 15:38:58 ->
  15:42:18 = 200 s; 15:29:47 -> 15:42:18 = 749 s; 15:42:18 -> 15:45:35 =
  197 s; 15:45:35 -> 15:48:02 = 147 s; 15:42:18 -> 15:48:02 = 344 s;
  15:48:02 -> 16:02:02 = 840 s; 15:42:18 -> 16:47:13 = 2988 s.
- Shares: 66/200 = 33.0%; 134/200 = 67.0%. Cycle196: 307/434 = 70.74%;
  127/434 = 29.26%.
- Deltas between the two same-seat landings: wait 307 -> 66 s (-241 s,
  -78.5%); flush 127 -> 134 s (+7 s, +5.5%); total 434 -> 200 s (-53.9%);
  filed->done 766 -> 749 s (-2.2%); build leg 332 -> 549 s; land leg 434 ->
  200 s.
- Refill legs: probe detect 35 -> 197 s (5.6x); LANDED->refill filed 89 -> 344 s
  (3.9x); worktree standup 840 s after filing (this row only, G).
- Fleet cadence while this row was open: 11 commits spanning 16:08:00Z-16:45:45Z
  = 2265 s, ~206 s per commit.
- Rule of three: n = 2 landing splits and n = 3 refill observations support no
  rate claim; each comparison is labelled as an observation.
- Absence is not zero: an unreadable object bounds a claim, it never fills one.

## Ranked conclusion (first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F5.

1. **R1 — Preserve the equivalence proof: keep the relayed "SEEN+READY at +
   sha" field on every fill row AND stamp `branch_head` + `tree` on the LANDED
   note; audit a landing by tree re-proof, never by sha equality.** Evidence:
   fill1b carried the field, so READY→LANDED is a point value for a second
   consecutive cycle (F2); the READY object was pruned after landing, so the
   tree proof wave196 could re-run is impossible here and the note stamp is
   the only surviving carrier (F1). Action: two fields on one note, and the
   note is written by the lander that already writes the LANDED line. Cheap,
   re-runnable, and it protects every row from either a false sha mismatch or
   an unprovable equivalence. (5 / 5 / 5 -> 5.00)
2. **R2 — Report READY→LANDED as two legs (lander wait, note flush) on every
   landing; target the wait, because the flush is the stable leg.** Evidence:
   66 s wait + 134 s flush here against 307 s + 127 s in cycle196 — the flush
   moved +5.5% while the wait moved -78.5%, and the row total hid it (F2).
   Action: the relayed field plus the squash committer time already yields both
   legs with zero new state; keep reporting them as a pair and never pooled.
   (5 / 4 / 4 -> 4.40)
3. **R3 — Grade seat-zero recovery on its cadence legs (probe detect, file,
   standup), not on one refill number.** Evidence: 89 s -> 344 s here with the
   probe leg at 5.6x, the standup leg readable from the reflog, and the 76 s
   control from another seat (F4); `zero-seat-recovery-1210.md`'s cadence law
   is corroborated twice. Action: log or stamp the probe instant so the detect
   leg is not brief-relayed-only, and read the reflog standup stamp instead of
   guessing it. (4 / 4 / 5 -> 4.30)
4. R4 — **Refuted: "sha equality verifies a landing" and "the study chain is
   self-proving".** Here the two shas cannot even be compared (the READY object
   is absent) and equality was always the wrong test (F1); and a study row
   auditing a study row inherits every absent leg of its subject — the chain is
   auditable, never self-proving (F3, F5). (1 / 2 / 5 -> 2.50)

## FILES

- `studies/git7-wave197-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per landed precedent
  `studies/git7-wave196-landing-1212.md` and `studies/git7-wave175-landing-1212.md`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave197-landing-1212.md`
  -> `34` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git7-wave197-landing-1212.md`
  -> `dated=15 oldest=2026-12-11 reference=2026-12-12` (exit 0; no STALE line).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 78.43s` (exit 0; checker sub-agent re-run recorded on the row).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness
  edit, left uncommitted per landed precedent) and `?? studies/git7-wave197-landing-1212.md`
  (this row's only added file). `python3 -m pytest -q` was run with this file
  untracked in the worktree, exactly as the brief's CHECK names it.

## READY

READY burst/t_261212154802e21ad1 (branch `burst/t_261212154802e21ad1`; the head
sha is the tip commit that adds only `studies/git7-wave197-landing-1212.md`;
CHECK output is recorded above and repeated on the row note).