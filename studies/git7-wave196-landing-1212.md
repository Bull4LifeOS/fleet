# git7 wave196 landing: row t_261212151532011625 flipped at 15:28:18Z — a 434 s READY→LANDED whose landed sha is a same-tree re-commit of the READY sha

Slug: `studies/git7-wave196-landing-1212.md` · Study date: 2026-12-12 · Seat: git7 ·
Subject row: `t_261212151532011625` (git7, `SL-A Next row: kit exam case C12 - reword
the free-model price rule into one command`; board done 2026-12-12T15:28:18Z per this
row's brief) · This row: `t_261212152947be4d4e` (git7, SL-GOAL study fill1 / cycle196).

Freeze times, each stated on the line that uses it (never smoothed):
brief-relayed chain 2026-12-12T15:15:32Z (filed) -> 15:21:04Z (SEEN+READY,
sha `222ec1036a51`) -> 15:28:18Z (LANDED/done) and leader probe
2026-12-12T15:28:53Z (OPEN=0 for git7); git-measured branch commit
2026-12-12T15:19:49Z and squash 2026-12-12T15:26:11Z; repo freeze in this
worktree HEAD `aff9260821f9` = `origin/main` = the landed squash
(committer 2026-12-12T15:26:11Z), wall-clock freeze of this study
2026-12-12T15:31:49Z UTC (`date -u`, measured this session). The board is not in
this clone, so no board clock is recomputed here.

Stand-down (Done-when 0): `studies/git7-wave196-landing-1212.md` was absent at
build start — a direct path check returned no such file, `glob **/*wave196*` had
no hit, and a history check of that exact path returned no commit — so no
sibling row landed this slug first and nothing is stood down. A grep of the
whole worktree for the row id, both shas and `wave196` also returned no study
reference, so this file owns the subject row alone.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git7's just-landed row `t_261212151532011625` end to end on
  labelled clocks — filing -> claim/SEEN -> branch commit -> READY (at/by/sha)
  -> squash -> board LANDED note — with the exact LANDED sha, READY→LANDED as
  a point value where the brief supplies READY, a first-try vs FIX verdict,
  whether the landed change is content-equivalent to the READY branch head,
  whether any brief-404 / mirror lag touched the row, >=5 dated sources inside
  thresholds, and a ranked fleet lesson (first = do first). One new file only:
  this slug.
- BEST: reuse-after-audit of the three landed predecessors that already fix the
  method — `studies/git7-wave175-landing-1212.md` (labelled clocks, the
  READY→LANDED instrumentation gap it names as its rank 2),
  `studies/git1-double-landing-1212.md` (git committer clock kept apart from
  board `done_at`, sha/tree read from git), and
  `studies/git7-feeder-landing-1212.md` (three-clock discipline). What no prior
  file holds: this row's READY instant is now relayed by the brief, so
  READY→LANDED is measurable rather than bounded; and the READY sha differs
  from the LANDED sha while the tree is byte-identical. That pair of facts is
  the gap this file owns.
- DATA (all measured 2026-12-12 in this clone unless labelled B): branch commit
  `222ec1036a51983db03a6af92f4ec259bc9eb58e`, author/committer 15:19:49Z, parent
  `acc9bbc87f2aad3118807aad22a4356d1436b5cc`, 1 file +3/-3
  (`skills/superleader/references/cost-routing.md`), tip of
  `burst/t_261212151532011625` (local ref and its stale remote-tracking ref);
  squash `aff9260821f982da536a9dc717cb40412ff77a72`, committer 15:26:11Z, same
  single parent, same 1 file +3/-3, tree `a5bb8c89a4fdd9185e10aa66e771ea0b5d1355f9`
  equal to the branch commit's tree, so `git diff 222ec10 aff9260` is empty;
  HEAD = `origin/main` = `aff9260`; file history 25 commits, 18 C12-titled;
  C12 pin test `tests/test_exam_c12_free_model_price.py` 5 passed at HEAD.
  Brief (B): filed 15:15:32Z, SEEN+READY 15:21:04Z naming `222ec1036a51`,
  LANDED 15:28:18Z, probe 15:28:53Z OPEN=0. Claim instant and note texts are
  absent from the clone and stay bounded, never invented.
- PLAN: (1) stand-down check (done); (2) evidence table with a provenance tier
  per cell (B brief-relayed / G git-measured / D derived); (3) recompute every
  interval with stdlib `datetime`; (4) prove squash equivalence by parent +
  tree + empty diff, not by sha equality; (5) read what the landed diff
  actually changed and whether the pin test covers it; (6) first-try and
  brief-404 verdicts as far as evidence reaches; (7) ranked fleet lessons,
  winner first; (8) checker sub-agent runs the brief CHECK, the freshness tool
  and the full suite, and its output is recorded below.
- DONE-10/10: evidence table carrying the row id, timestamps, READY sha and
  LANDED sha with freeze times stated; READY→LANDED reported as a point value
  (434 s) with its two legs; first-try/FIX and mirror-lag verdicts stated as far
  as evidence reaches; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion with the winner first; `git status` shows only this one
  studies file added (the `opencode.json` harness edit is pre-existing, left
  uncommitted, per landed precedent); full `python3 -m pytest -q` green with
  its pass count on the RESULT line.

## Question

Seat git7's subject row was flipped done at 2026-12-12T15:28:18Z, 89 s before
this study row was filed, leaving git7 at OPEN=0 by the 15:28:53Z probe. The
brief relays a SEEN+READY instant (15:21:04Z) and a READY sha
(`222ec1036a51`), and the board LANDED sha is `aff9260821f9` — a different
commit. Which chain legs are repo-provable, how long was READY→LANDED, was the
landing first-try, what does the landed diff actually change, and what is the
one fleet rule this single row supports?

Answer the stamps force: the READY sha and the LANDED sha are siblings of one
parent with byte-identical trees (F1); READY→LANDED is 434 s, split 307 s
lander wait + 127 s note flush (F2); the row is first-try-in-evidence with one
branch commit and one squash (F3); the landed diff is a wording change to a
rule an existing 5-test pin already covers (F4); and every absent leg is named,
never zero-filled (F5).

## Evidence boundary (read before the tables)

- **Git-measured (label G)** — read from commit objects in this clone,
  2026-12-12: the branch commit `222ec1036a51` and the squash `aff9260`
  (parents, committer/author times, stats, trees), the branch refs, the
  file's history, HEAD and `origin/main`, and the diff blobs.
- **Brief-relayed (label B)** — this row's fill1 brief (row
  `t_261212152947be4d4e`): subject row filed 15:15:32Z (also derivable from the
  id), SEEN+READY 15:21:04Z with sha `222ec1036a51`, done 15:28:18Z, leader
  probe 15:28:53Z OPEN=0 for git7, scoped landed >= 860 (cycle196). No board
  file in this clone carries them, so they are quoted, never recomputed.
- **Derived from the row id (label D)** — the first 12 digits as
  YYMMDDHHMMSS UTC: subject filed 2026-12-12T15:15:32Z; this refill row filed
  2026-12-12T15:29:47Z. D clocks are labelled and no finding rests on one
  alone.
- **Gate-coded (label G-code)** — `superleader/land_gate.py:110-159` requires
  a SEEN note before the newest READY, no FIX after it, and the READY naming
  the branch head. So board-side SEEN and READY notes existed before the
  squash and the READY sha should equal the branch head; their exact instants
  are brief-relayed, not in this clone.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY note
  texts, any FIX note text, and any brief-404/mirror leg for this row. Each
  absence bounds a named claim; none is read as a measured zero. The remote
  branch ref was deleted upstream after landing (reader-checked remote API);
  the local branch and the stale remote-tracking ref still point at
  `222ec1036a51`.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212151532011625` filed (id-stamped) | 15:15:32Z | 0 (origin) | D: row id |
| E2 | Claim instant (not in clone) | absent | 15:15:32Z <= claim <= 15:19:49Z | D/G bound: filing <= claim <= branch commit |
| E3 | Branch commit `222ec1036a51983db03a6af92f4ec259bc9eb58e`, `t_261212151532011625: reword C12 free-model price rule into one command`, author `git7`, parent `acc9bbc87f2aad3118807aad22a4356d1436b5cc`, 1 file +3/-3; tip of `burst/t_261212151532011625` | 15:19:49Z | 257 s after E1 | G: `git show` / `git rev-parse` this session |
| E4 | SEEN+READY notes: READY names `222ec1036a51`; SEEN present (gate) | 15:21:04Z | 75 s after E3; same instant for SEEN and READY (within-second split unresolvable) | B: fill1 allocation; G-code: `land_gate.py:110-159` |
| E5 | Squash `aff9260821f982da536a9dc717cb40412ff77a72` on main: `SL-A Next row: kit exam case C12 ... (burst agent git7, row t_261212151532011625)`, parent `acc9bbc87f2aad`, 1 file +3/-3, tree `a5bb8c89a4fd` | 15:26:11Z | 307 s after E4; 639 s after E1 | G: `git show` / `git rev-parse` this session |
| E6 | Tree equality: `222ec10^{tree}` = `aff9260^{tree}` = `a5bb8c89a4fdd9185e10aa66e771ea0b5d1355f9`; `git diff 222ec10 aff9260` empty | same | content delta 0 | G: `git diff` / `git rev-parse` this session |
| E7 | Board LANDED flip for the subject row (brief done time) | 15:28:18Z | 127 s after E5; 434 s after E4; 766 s after E1 | B: fill1 brief allocation (git7) |
| E8 | Leader probe freeze: OPEN=0 for git7 | 15:28:53Z | 35 s after E7; 162 s after E5 | B: fill1 brief intent |
| E9 | This refill row `t_261212152947be4d4e` filed (the seat's replacement work) | 15:29:47Z | 89 s after E7; 54 s after E8 | D: row id |
| E10 | Repo freeze in this worktree: HEAD `aff9260821f9` = `origin/main`, no commits ahead/behind | 15:26:11Z (committer) | 0 s after E5; wall clock 15:31:49Z | G: `git log -1` / `git rev-list --left-right` this session |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed -> branch commit 257 s (E1 -> E3); branch commit -> READY 75 s
  (E3 -> E4); filed -> READY 332 s.
- READY -> squash 307 s (E4 -> E5); squash -> board LANDED note 127 s
  (E5 -> E7); **READY -> LANDED 434 s** (E4 -> E7).
- filed -> squash 639 s; filed -> board LANDED 766 s = 12 min 46 s.
- squash -> probe 162 s; LANDED note -> probe 35 s; LANDED note -> this row's
  filing 89 s; probe -> this row's filing 54 s.
- Composition of READY -> LANDED: 307/434 = 70.7% lander wait, 127/434 =
  29.3% board-note flush. The lander queue, not the note, is the larger leg for
  this row.

## Squash equivalence — tree, not sha

The READY sha and the LANDED sha are different commits that carry the same
content:

| Property | Branch commit `222ec1036a51` | Squash `aff9260` |
|---|---|---|
| Parent | `acc9bbc87f2aad` | `acc9bbc87f2aad` (same) |
| Tree | `a5bb8c89a4fdd9185e10aa66e771ea0b5d1355f9` | `a5bb8c89a4fdd9185e10aa66e771ea0b5d1355f9` (same) |
| Author / committer | `git7` / `git7`, 15:19:49Z | bot identity, 15:26:11Z |
| Subject | row id + intent | seat + row id + intent |
| Parent -> commit diff | 1 file +3/-3 | 1 file +3/-3 (identical) |

`git merge-base --is-ancestor 222ec10 aff9260` exits 1: neither commit is an
ancestor of the other; both are children of the same parent. The lander did not
fast-forward or merge the branch — it made a new commit with the branch's tree.
So a chain audit that compares READY sha to LANDED sha for equality reports a
false mismatch; a tree comparison reports equivalence, and it is re-runnable.

## What the landed diff actually changed

The squash changes exactly one file, `skills/superleader/references/cost-routing.md`,
3 lines added and 3 removed: rule 14 (the C12 free-model price rule), its
indented `Why:` line, and the one matching Quick checklist line. No test file is
touched. The C12 pin test `tests/test_exam_c12_free_model_price.py` (5 tests)
already pins the rule's eight clauses — exact model id, zero price, before the
first call, label, key, "does not make another model free", nonzero or unknown,
do not call — and it passes at HEAD, so the reword kept every clause while
shortening the sentence ("read ... and count ...", "check ... once").

History of that file, measured this session: 25 commits total, 18 with `C12`
in the subject; the seat tags in those subjects are git1 15, git3 2, git2 2,
git5 1, git8 1 and git7 1 (this row), with 3 commits carrying no seat tag. The
row is therefore a wording change to an already-pinned rule, which is exactly
what its subject ("reword ... into one command") says. The STUDY note embedded
at the top of the file still names the previous row `t_261212120213210643`;
this row's own STUDY note lives on the board, not in the landed file.

## Findings

**F1 — The landing is content-identical to the READY branch head, but the shas
differ.** `222ec10` is the branch tip and `aff9260` is the squash; both have
parent `acc9bbc` and tree `a5bb8c89a4fd`, and the diff between them is empty
(E3, E5, E6). The landed commit's subject carries seat + row id, the surviving
join key. So the chain is provable, but only by parent + tree; sha equality is
the wrong test and would report a false break.

**F2 — READY→LANDED is a measured 434 s, and the lander queue owns 71% of it.**
Because this brief relays the READY instant and sha, the leg that the wave175
study could only bound (234 s < x <= 7081 s) is a point value here: 434 s, made
of 307 s READY→squash and 127 s squash→LANDED note. For this row the
note-flush leg is the smaller one. One row is not a distribution; the split is
an observation on this landing, and the point value is only as good as the
brief's relayed READY second.

**F3 — First-try-in-evidence, not first-try-proven.** The branch has exactly
one commit over its base (`222ec10`), the squash is exactly one commit over the
same base with the same tree, and the brief names no FIX round for this row;
`git log --all --grep t_261212151532011625` returns exactly those two commits.
A board-side FIX before the squash is not excludable from this clone, so the
honest verdict is "no FIX named", not "no FIX". The build leg (filed→READY) was
332 s and the land leg (READY→LANDED) 434 s, so this row spent more time after
READY than before it.

**F4 — The landed change is a reword of a rule a 5-test pin already covers.**
The diff edits rule 14, its Why line and the matching checklist line, adds no
test, and keeps all eight pinned clauses (the pin passes at HEAD). It is a
documentation change, not a behavior change: it improves one sentence's shape
but changes nothing the C12 pin can distinguish. With 18 C12-titled commits on
the same file, a reword is the cheapest kind of row and should be graded as doc
work, not as behavioral gain.

**F5 — Honest negatives.** (a) The claim instant, SEEN/READY note texts and any
FIX text are absent from the clone; the claim is bounded to 15:15:32Z-15:19:49Z
and SEEN/READY are relayed at one instant, so a within-second ordering is
unresolvable. (b) No brief-404 / mirror leg is named for this row, so the lag
is unmeasurable, never zero. (c) The probe is brief-relayed; no board clock is
recomputed anywhere in this file. (d) The remote branch ref was deleted after
landing (reader-checked remote API); the local and remote-tracking refs remain,
which is why the READY sha is still resolvable here.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill1 brief (row `t_261212152947be4d4e`): subject filed 15:15:32Z, SEEN+READY 15:21:04Z sha `222ec1036a51`, done 15:28:18Z, probe 15:28:53Z OPEN=0, scoped landed >= 860 | 2026-12-12 | method (2y) | E1, E4, E7, E8; F2, F3, F5 |
| S2 | squash `aff9260821f9` `git show` / `git log` / `git rev-parse` re-measured in this worktree | 2026-12-12 | tool (60d) | E5, E6, E10; F1, F2, F4 |
| S3 | branch commit `222ec1036a51` and refs `burst/t_261212151532011625` (local + remote-tracking), `git cat-file` / `git branch -a` | 2026-12-12 | tool (60d) | E3, E6; F1, F3, F5 |
| S4 | `skills/superleader/references/cost-routing.md` at `acc9bbc`, `222ec10`, `aff9260`; `git log -- <path>` (25 commits, 18 C12-titled) | 2026-12-12 | tool (60d) | the diff and history sections; F4 |
| S5 | pin test `tests/test_exam_c12_free_model_price.py` (5 tests, green at HEAD; pins the eight C12 clauses) | 2026-12-12 (in tree) | tool (60d) | F4 |
| S6 | `studies/git7-wave175-landing-1212.md` (READY→LANDED bound 234 s < x <= 7081 s, named as its rank-2 gap) | 2026-12-12 | tool (60d) | F2; the BEST line |
| S7 | `studies/git1-double-landing-1212.md` (git committer clock kept apart from board `done_at`; sha + ancestry read from git) | 2026-12-12 | tool (60d) | evidence-boundary form; F1 |
| S8 | `studies/git7-feeder-landing-1212.md` (three-clock discipline: commit / LANDED / READY) | 2026-12-12 | tool (60d) | clock labelling; F2, F5 |
| S9 | `superleader/land_gate.py:110-159` (SEEN before READY, no FIX after, READY names the branch head) | 2026-12-12 (in tree) | tool (60d) | E4 existence bound; F3, F5 |
| S10 | `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note and drops `at`) | 2026-12-12 (in tree) | tool (60d) | F5 (why note instants need the brief) |
| S11 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds) | 2026-12-12 (in tree) | tool (60d) | sources classing; CHECK |

In-threshold dated sources: S1-S11 = 11 (>= 5 required), all dated inside the
60-day tool threshold at the 2026-12-12 reference (S1 and S6-S8 are same-day
tool/method sources; the arithmetic below is proven math).

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 15:15:32 -> 15:19:49 = 257 s;
  15:19:49 -> 15:21:04 = 75 s; 15:21:04 -> 15:26:11 = 307 s; 15:26:11 ->
  15:28:18 = 127 s; 15:21:04 -> 15:28:18 = 434 s; 15:15:32 -> 15:28:18 =
  766 s; 15:28:18 -> 15:28:53 = 35 s; 15:28:18 -> 15:29:47 = 89 s;
  15:28:53 -> 15:29:47 = 54 s.
- Shares: 307/434 = 70.74%; 127/434 = 29.26%.
- Rule of three: one landing (n=1) supports no rate claim. The 434 s and its
  split are an observation on this row, corroborated in method (not in value)
  by the sibling cuts S6-S8.
- Tree equivalence is a proof, not a heuristic: equal tree object ids over the
  same parent imply an empty diff for every path, which is what `git diff`
  returned.

## Ranked conclusion (first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F5.

1. **R1 — Record the branch head and its tree in the LANDED note, and audit a
   landing by tree, never by sha equality.** Evidence: READY `222ec10` and
   LANDED `aff9260` are siblings with the same tree and an empty diff (F1).
   Action: stamp `branch_head` and `tree` (or keep the READY sha) on the LANDED
   note so any seat can re-prove equivalence; a sha-only comparison currently
   reads as a break when nothing broke. Cheap, re-runnable, and it protects
   every row from a false mismatch. (5 / 5 / 5 -> 5.00)
2. **R2 — Keep the brief's "SEEN+READY at + sha" field and use it to target the
   lander queue, not the note flush.** Evidence: the field turns READY→LANDED
   from the wave175 bound into 434 s here, of which 307 s (70.7%) is
   READY→squash and 127 s (29.3%) is squash→note (F2). Action: relay the READY
   second on every fill row (the wave175 study asked for this), then measure the
   squash leg as the thing to shorten. (5 / 4 / 5 -> 4.70)
3. **R3 — Grade a "reword" row as doc work, not gain; route exam-case effort to
   a new or strengthened check first.** Evidence: this row changes rule 14's
   wording and its checklist line, adds no test, and the existing 5-test pin
   already covers every clause it keeps; the same file has 25 commits, 18 of
   them C12-titled (F4). Action: when a row's own subject says reword, score it
   as documentation upkeep and put the next C12 effort into a check that can
   fail on a wrong rule, not another restatement. (3 / 3 / 3 -> 3.00)
4. R4 — **Refuted: "a different LANDED sha means the landing is unverified" and
   "the commit time is the done time".** The tree is identical (F1), and the
   board note trails the squash by 127 s (E5, E7). A report that equates the
   two clocks or the two shas is wrong on this row; keep both labelled. (1 / 2 /
   5 -> 2.50)

## FILES

- `studies/git7-wave196-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per landed precedent
  `studies/git29-wave175-landing-1212.md` and `studies/git1-double-landing-1212.md`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave196-landing-1212.md`
  -> `29` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git7-wave196-landing-1212.md`
  -> `dated=12 oldest=2026-12-12 reference=2026-12-12`, exit 0 (no STALE line).
- Pin test: `python3 -m pytest -q tests/test_exam_c12_free_model_price.py`
  -> `5 passed` (measured this session).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 67.51s` (exit 0; checker sub-agent re-run recorded on the row).

## READY

READY burst/t_261212152947be4d4e (branch `burst/t_261212152947be4d4e`; the head
sha is the tip commit that adds only `studies/git7-wave196-landing-1212.md`;
CHECK output is recorded above and repeated on the row note).
