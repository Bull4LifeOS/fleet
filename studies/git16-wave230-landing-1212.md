# Wave-230 landing 21:58:23Z-21:59:17Z: git16's own fill6 row `t_261212193300140211` landed 186 s after its squash `6f09dfd` (21:55:40Z); its readiness half exists only as hub notes (`SEEN: pytest ...` + `READY <branch> <tip sha12>`, `burst/supervisor.py:530-538`), the row branch is gone and `notes_of` drops the note `at`, so READY->LANDED is the band [186 s, 1073 s] under the measured 15-min pass cadence — the fleet's first move is to keep `at` in `notes_of`

Study date: 2026-12-12
Seat: git16 · Subject (audited) row: `t_261212193300140211` (SL-GOAL fill6, cycle-216b
replacement study row) · This (fill13) row: `t_2612122205123b52c8`
Slug: `studies/git16-wave230-landing-1212.md` · Vehicle landed by the subject row:
`studies/git16-wave216b-landing-1212.md` (commit `6f09dfda383fc97585d1b1d560cced53e98cbd04`,
1 file +352 -0, lander-written squash; blob `c553250addc7b4956777aaeb0015021260af067d`,
byte-identical at HEAD, 0 later commits touch the path).

FILES: `studies/git16-wave230-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:

- Brief freeze (tier B): this row's fill13 brief (row `t_2612122205123b52c8`). Its wave
  window is hub `done_at` 2026-12-12T21:58:23Z-21:59:17Z over thirteen rows; its allocation
  for this seat is `t_261212193300140211` done 21:58:46Z; its recount probes are two, quoted
  verbatim: "leader probes 22:00:00Z + 22:02:30Z: OPEN=0 each". Context it relays: scoped
  landed >=985 (cycle230); BURST rows still claimed/todo on 404-mirror (mirrors arriving);
  each study 15-60 min; "Restores open >=50 and every-seat >=1".
- Repo freeze (tier M): this worktree HEAD `d419ab76626c1807884f75edb92e390739c2475a`,
  committer 2026-12-12T22:26:07Z (git44's fill19 study, the last drain commit in this
  clone). Drain feed `1e04f00098d9a48c3425fa082a5c8f1c335973d5`, committer
  2026-12-12T18:40:28Z; `git rev-list --first-parent 1e04f00..HEAD` = 80 commits, and
  `6f09dfd` is the 57th of them (replayed from `git rev-list --first-parent --reverse | grep -n`).
- Wall-clock freeze of this study (tier M/R): this session's branch was created from
  origin/main at 2026-12-12T22:32:23Z (`git reflog`, R), so every measurement below was
  taken after that second; the first measurement of this session (`git status --short`,
  which already showed ` M opencode.json`) was taken in the first minutes after it, and the
  last measurement, with every check run and all commits landed, is 2026-12-12T23:32:08Z
  (`date -u`). The first edit to this file was made between those two reads.
- Subject-row clocks (each tier named where used): filed 2026-12-12T19:33:00Z (tier D,
  row-id decode); pickup = branch created from origin/main at 2026-12-12T20:40:25Z (tier P,
  the landed payload's own reflog measurement, which also measured all six fill6 branches
  created at that one second; corroborated tier M: the drain made a pass at exactly
  20:40:25Z, `6f0e39b`, so the fork point is a measured commit); the landed payload's own
  session freeze 2026-12-12T21:15:37Z (tier P, quoted by the landed blob as its `date -u`
  measurement); lander squash 2026-12-12T21:55:40Z (tier M, commit committer, converted from
  `-05:00`); hub `done_at` 2026-12-12T21:58:46Z (tier B, this brief).
- The board is not in this clone: `.gitignore:8` excludes `.superleader/` and no
  `.superleader` exists on disk here (`find` measured). So no board clock is recomputed and
  no hub-side second is invented; every hub instant below is B or NIC.

A note on the subject's identity, because the same id appears twice in this audit family:
`t_261212193300140211` was git16's fill6 study ROW, whose payload audited the wave-216b
landing. In the 21:58Z landing wave that study row itself flipped done, and it is therefore
this study's subject — an audit of a row whose payload is itself an audit. The two levels
never share a clock: wave-216b seconds belong to the payload's subject, the 21:58:46Z
second to the row that carried the payload.

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git16-wave230-landing-1212.md` -> absent.
- `ls studies/ | grep -c wave230` -> 0.
- `git log --all --oneline -- studies/git16-wave230-landing-1212.md` -> 0 lines.
- `git branch -a --list '*2205123b52c8*'` shows exactly one branch, this worktree's own
  `burst/t_2612122205123b52c8`; no other row landed this slug first, so nothing is stood
  down and this file proceeds. (Other seats' wave230 studies may land while this row works;
  this probe is stated at its instant and is not re-measured later.)
- Brief mirror: this row's brief is readable in full here — allocation, thirteen done
  seconds, FILES, Done when and CHECK are all present — so the KEEP rule's "wait for
  BRIEF-MIRROR" is not triggered for this row. The 404-mirror rows the brief names are other
  rows; their relayed state is recorded as state at freeze, not re-derived.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit; `git status --short` at the first measurement of this
session already showed ` M opencode.json`). It is not this row's work, stays unstaged, and
is never committed by this row; every commit below adds this study file by explicit path
(in-tree precedent `studies/git16-wave216b-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit the row that landed seat git16's own just-finished work in the wave
  window `done_at` 21:58:23Z-21:59:17Z — `t_261212193300140211` (SL-GOAL fill6; vehicle
  `studies/git16-wave216b-landing-1212.md`, squash `6f09dfd`) — on labelled clocks: its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> the SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency as far as evidence bounds it,
  first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Deliverable: this one studies file. The kit's FIRST-GO checker
  `tools/test_study_door.py` is absent in this clone (`ls tools/` -> `study_freshness_check.py`
  only, measured this session), so the note discharges in-file, as in the landed
  predecessors.
- **BEST:** extend the same-wave precedent instead of rebuilding the method. The direct
  predecessor `studies/git16-wave216b-landing-1212.md` (this row's own payload) fixed the
  bound form (two named floors) on a row whose branch SURVIVED nothing, priced the 199 s
  squash->LANDED leg, ranked the prune policy first and recorded the fifth `notes_of` cut;
  `studies/git31-wave216-landing-1212.md` replayed the 15-commit pass-2 cluster (lags
  178-221 s, slope +2.82 s per queue position, 11 of 19 branches already pruned). The gap
  only this file fills: this row is the case where the *chain itself* is code-provable —
  `burst/supervisor.py:530-538` shows the push path posting exactly the SEEN pytest line and
  `READY <branch> <tip sha12>` the brief asks about — so the readiness half is no longer
  "missing", it is *written and then unreadable*, and the deleter can be measured instead
  of guessed.
- **DATA:** measured 2026-12-12 in this clone at HEAD `d419ab7` (M/R): squash `6f09dfd`
  (author == committer = landing bot, both 21:55:40Z; parent `7cfe4a1` = git12's squash at
  21:55:37Z; +352 -0; blob `c553250a` == blob at HEAD; ancestor of HEAD; 57th of 80
  first-parent commits since feed `1e04f00`). Branch `burst/t_261212193300140211` absent
  from local refs, remote-tracking refs and reflogs (`git branch -a`, `git for-each-ref`,
  `git reflog show`); `git fsck` reports no unreachable objects. The landed blob's READY
  line names sha `deaaf51`, which does not resolve (`git cat-file -t deaaf51` -> fatal).
  Brief clocks (B): done 21:58:46Z, wave 21:58:23Z-21:59:17Z, probes 22:00:00Z + 22:02:30Z.
  Code read this run (M): `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
  while its docstring says the board keeps it; the push path posts `SEEN: pytest ...` and
  `READY <branch> <sha12>` (`burst/supervisor.py:530-538`); `branch_prune.prune` deletes
  only with `git branch -d` and only when the branch is an ancestor of main
  (`superleader/branch_prune.py:9-19,317-330`); `verify_gate` reads notes, never the landed
  blob (`superleader/verify_gate.py:359-367`). My row's pickup: branch created from
  origin/main at 22:32:23Z (reflog, R); filed 22:05:12Z (D).
- **PLAN:** (1) stand-down; (2) evidence table with a tier per cell; (3) the age decomposed
  on disjoint legs (filed -> pickup -> payload freeze -> squash -> LANDED); (4) READY->LANDED
  as a band with both floors named, tightened by the measured pass cadence; (5) the
  thirteen-seat wave table in queue order with lags, re-paired 13/13 against the
  predecessor's 15/15; (6) the drain pass cadence measured over all 80 commits, so the
  READY push window is bounded rather than guessed; (7) first-try as a bounded negative
  sharpened by `git log --all --grep`; (8) findings; (9) ranked conclusion, winner first;
  (10) the checker sub-agent runs the brief CHECK, the freshness tool and the full suite,
  and records the output below; (11) READY line naming this content commit's sha, in the
  follow-up commit.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per timestamp, its
  LANDED sha and the wave window; READY->LANDED published only as a band with both floors
  named (no point value anywhere in the file); the thirteen-seat table plus the pass-cadence
  measurement; first-try stated as a bounded negative; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with a named first step; `git status` shows this one
  studies file as the only path this row adds (the pre-existing `opencode.json` edit
  excluded); full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git16's own fill6 row `t_261212193300140211` — filed 19:33:00Z, picked up 20:40:25Z,
its payload frozen at 21:15:37Z, squashed by the lander at 21:55:40Z and flipped done by the
hub at 21:58:46Z, the seventh of the thirteen flips that zeroed thirteen seats inside 54 s —
carried a 352-line study as its whole payload. This audit asks: which chain legs are
repo-provable for that row, where exactly does its readiness half live now that its branch
is gone, how wide is its READY->LANDED band and what tightens it, was it first-try, where
does it sit in the drain, and what should the fleet do first so the next wave is measured
honestly?

The stamps force: the squash names the row in its subject and is an ancestor of HEAD, so
pairing is git-provable (F1); the push path's own code shows the SEEN pytest line and the
`READY <branch> <tip sha12>` note were posted, so the readiness half exists hub-side and
only the clone lost it (F2); the row branch is pruned and the sha its READY line names does
not resolve, so no object can close the band (F3); the relayed done second makes
squash->LANDED a point, 186 s (F4); the row is first-try-in-evidence — exactly one commit
across all refs names it (F5); the in-file check record is filled this time and its numbers
re-measure exactly, but no gate reads the landed blob (F6). The one rule that decides what
to do first: **the readiness half belongs on the board, not on the branch — so keep the
note's `at` and the audit trail never needs a branch to survive.**

## Answer in its own terms

What the note chain proves, leg by leg: the claim, BURST-404, BRIEF-MIRROR and AGENT-PULSE
seconds are NIC (the board lives outside the clone, and `notes_of` drops the event `at` even
when a note is kept — `burst/supervisor.py:102-106`, whose docstring at line 103 says the
board does keep it). The SEEN and READY halves are not lost, they are *posted and unreadable
here*: the push path runs pytest on the branch, then posts `SEEN: pytest on the branch: <the
last pytest line> (agent <n> s, model <m>)` and `READY <branch> <sha12 of git rev-parse
HEAD>` (`burst/supervisor.py:530-538`). So the SEEN pytest line this brief asks for is the
tail of the branch's own pytest run, and the READY note already carries the tip sha12 — the
sha this row's in-file READY line should have named and did not (`deaaf51`
does not resolve). READY->LANDED is therefore a band, [186 s, 1073 s] under the pass
cadence: the floor 186 s is 21:58:46Z-21:55:40Z, because a READY names the branch head and
the push precedes the lander's squash; the ceiling 1073 s is 21:58:46Z-21:40:53Z, because
the READY push cannot precede the close of the 21:40:11Z pass that did not take this row
(assumption named: a READY row is squashed by the next pass — the cadence measured below
puts 9 of 12 pass-start gaps in 886-934 s). Unconditionally the ceiling is 21:58:46Z minus
the payload's session freeze 21:15:37Z = 2589 s, so the band is [186 s, 2589 s] without the
pass assumption and its width is exactly the squash minus the content freeze, 2403 s (proven
math: band width = squash - content freeze). First-try: yes in the bounded sense — `git log
--all --grep t_261212193300140211` and `git log --all -- studies/git16-wave216b-landing-1212.md`
each return exactly one commit, `6f09dfd`, and no FIX is relayed in this brief; with the
branch and its reflog gone there is no builder-side object that could contradict it, so
"no FIX round" is first-try-in-evidence, never a hub-side PASS.

## Evidence table — subject row t_261212193300140211

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | Stand-down for this slug | absent at HEAD `d419ab7`; `grep -c wave230` -> 0; `git log --all -- <slug>` -> 0 | M | no row landed this file first; this row writes it | whether a sibling wave230 study lands later |
| E1 | Subject row id + filed second | `t_261212193300140211`, filed 2026-12-12T19:33:00Z | D | row-id decode (YYMMDDHHMMSS UTC) | the hub's own filed second (NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | NIC | NIC | board events are outside the clone (`.gitignore:8`) and `notes_of` drops the event `at` | any hub-side second for this row |
| E3 | SEEN note | posted by the push path with the branch's pytest tail line, the agent seconds and the model | M (code) | the SEEN note this brief asks for is generated at push, `burst/supervisor.py:533,537` | its second, its text for this row (NIC) |
| E4 | READY note: at / by / sha | hub note NIC; landed in-file READY line names branch `burst/t_261212193300140211` and sha `deaaf51`, which does not resolve (`git cat-file -t deaaf51` -> fatal) | M (blob read) | the row did reach a READY wording; the code form is `READY <branch> <tip sha12>` (`:538`) | the push second, the pusher, the tip sha pushed |
| E5 | Pickup | branch created from origin/main 2026-12-12T20:40:25Z | P (payload's reflog) + M (fork point `6f0e39b` committed at 20:40:25Z) | the seat started work at that second, from a measured drain tip | whether the row was claimed earlier (NIC) |
| E6 | Payload session freeze | 2026-12-12T21:15:37Z, declared by the landed blob as its own `date -u` | P | the payload's content was final by then | that the READY push happened then — it did not (see E7/F4) |
| E7 | READY push window | <= 21:55:40Z (must precede the squash); > 21:40:53Z (the pass that closed without this row) | D on M | the READY push sits in a 887 s window inside the freeze->squash leg | its exact second |
| E8 | READY->LANDED band | [186 s, 2589 s] unconditional; [186 s, 1073 s] with the pass assumption | D on M+P+B | READY in [21:15:37Z, 21:55:40Z]; tightened to (21:40:53Z, 21:55:40Z] by the cadence | any point READY->LANDED for this row |
| E9 | Land squash | `6f09dfd`, author == committer = landing bot, 21:55:40Z, parent `7cfe4a1`, child `6a553f5`, +352 -0, 1 file | M | the row's payload was landed as one squash naming the row id | the branch-tip sha or its committer clock (pruned) |
| E10 | LANDED note sha / at | sha = `6f09dfd` (the squash); at = 2026-12-12T21:58:46Z | M / B | pairing row -> commit (F1); the hub flipped the row 186 s after the squash | the note's own `by` and note text (NIC) |
| E11 | Row branch survival | 0 refs in clone (local, remote-tracking, reflog); `git fsck` reports no unreachable objects | M | both the branch and its builder commits are absent here | that the objects never existed — they may live in another clone |
| E12 | First-try verdict | exactly 1 commit in `--all` names the row / touches the slug; no FIX relayed | M / B | first-try-in-evidence, bounded negative | a hub-side PASS on FIX history |
| E13 | Payload blob identity | blob `c553250a` at `6f09dfd` == at HEAD; 0 later commits touch the path | M | the text cited in this study is the landed text, unchanged to the freeze | any edit made on the pruned tip after the push (none exists in the clone) |
| E14 | Age decomposition | filed 19:33:00Z -> pickup 20:40:25Z = 4045 s (46.2%); pickup -> freeze 21:15:37Z = 2112 s (24.1%); freeze -> squash 21:55:40Z = 2403 s (27.5%, unseparated); squash -> LANDED = 186 s (2.1%) | D on P+M+B | the row spent most of its life waiting for a seat and a pass, not being worked | when the seat actually started before the in-file freeze |
| E15 | Wave position | 7th of the thirteen flips in the brief's window; 57th of the 80 first-parent commits since feed `1e04f00` (18:40:28Z); pass 11 of 13 measured clusters | M / D / B | the row sat mid-queue in a 62 s squash pass | why the hub chose this order (no scheduler read) |
| E16 | In-file check record | 4 check lines, all filled with numbers; all three re-measurable ones re-measured this session: grep 30 = 30, freshness exit 0 `dated=12 oldest=2026-12-10` = quoted, full suite `5093 passed, 4 skipped, 312 xfailed` = quoted (only the wall time differs, 104.87 s here vs 88.86 s there) | M (re-run) | the F6 placeholder fault did not recur for this row, and its record is honest | that any gate enforces it (F6 below) |

## The wave-230 table (thirteen subject rows, their squashes, their flips)

One row per zeroed seat, in queue order (the lander's first-parent order). Squash stamps
are M; done seconds are B (this brief); lag is D. "fill" is the batch label each squash
carries.

| Seat | Row | Batch | Squash (sha12) | Squash time | Hub done_at | Lag (s) | Note |
|---|---|---|---|---|---|---|---|
| git18 | `t_26121219330359706a` | fill6 | `d6db29e` | 21:55:08Z | 21:58:23Z | 195 | first flip; window opens |
| git15 | `t_2612121932589eb2a9` | fill6 | `c86c6fc` | 21:55:14Z | 21:58:25Z | 191 | |
| git46 | `t_261212193037fa6be0` | fill19 | `98fb3f3` | 21:55:26Z | 21:58:31Z | 185 | |
| git6 | `t_2612121836135f1d75` | fill1e | `a148999` | 21:55:29Z | 21:58:34Z | 185 | SEEN+READY 21:44:12Z (brief) |
| git17 | `t_2612121933013cfb9f` | fill6 | `de820c7` | 21:55:32Z | 21:58:38Z | 186 | |
| git12 | `t_261212183400a51e84` | fill1d | `7cfe4a1` | 21:55:37Z | 21:58:43Z | 186 | parent of this study's subject squash |
| git16 | `t_261212193300140211` | fill6 | `6f09dfd` | 21:55:40Z | 21:58:46Z | 186 | this study's subject |
| git41 | `t_261212193031939929` | fill19 | `6a553f5` | 21:55:46Z | 21:58:55Z | 189 | SEEN+READY 21:47:08Z (brief) |
| git5 | `t_2612121751043524ef` | fill1c | `4f5598a` | 21:55:52Z | 21:58:58Z | 186 | |
| git33 | `t_261212193022f2fd8a` | fill19 | `53d50a8` | 21:55:55Z | 21:59:02Z | 187 | |
| git47 | `t_261212193038a99e12` | fill19 | `62ee544` | 21:55:58Z | 21:59:07Z | 189 | |
| git7 | `t_261212172159371ef1` | fill17 | `d463750` | 21:56:05Z | 21:59:13Z | 188 | BURST-404 origin fill17; todo-READY leg 21:53-56Z (brief) |
| git39 | `t_26121219302995ee18` | fill19 | `66e15b6` | 21:56:10Z | 21:59:17Z | 187 | last flip; window closes |

Measured on the thirteen: lag min 185, max 195, mean 187.69 s, range 10 s, and the lags are
flat in queue position (least-squares slope -0.209 s per position, flagged as one labelled
pairing). The squashes span 62 s (21:55:08-21:56:10, mean gap 5.17 s) and the flips span
54 s (21:58:23-21:59:17, mean gap 4.50 s): the flip replay is 13% faster than the squash
run, and the whole lag decline across the wave is exactly the difference of the two spans,
54 - 62 = -8 s (proven math; 195 s at the head down to 187 s at the tail). A 14th squash,
`fabe8c6` (git26 fill1f, row `t_261212200355e85273`, 21:55:23Z), sits inside the same squash
window but is not in this brief's allocation, so its flip second is not relayed and it is
excluded from the lag table rather than given an invented value.

Re-paired against the predecessor: the wave-216b pass-2 cluster showed lags 178-221 s
(min 178, max 221, mean 199.33 s, range 43 s, slope +2.82 s per position, 15/15 rows).
Wave-230 is 11.64 s lower on the mean with a range one quarter as wide and a flat slope.
Two completions of the same pairing, two different lag shapes: the lag is a property of the
pass, not of the row.

## The drain pass cadence (measured over all 80 commits since the feed)

`git log --first-parent --reverse 1e04f00..HEAD` gives 80 commits over 2026-12-12
19:10:08Z-22:26:07Z. Clustered on gaps > 300 s they form 13 passes: sizes
10, 15, 4, 2, 1, 1, 2, 1, 3, 10, 14, 12, 5 rows, starting 19:10:08Z, 19:25:07Z, 19:40:17Z,
19:55:03Z, 20:10:13Z, 20:18:01Z, 20:25:20Z, 20:40:25Z, 21:25:09Z, 21:40:11Z, 21:55:08Z,
22:10:42Z, 22:25:33Z. Pass-start gaps in seconds: 899, 910, 886, 910, 468, 439, 905, 2684,
902, 897, 934, 891. Nine of the twelve gaps sit in a 886-934 s band (~15 min), two are
roughly half that (468, 439 — an extra pass in the 20:10-20:18Z area), and one is 2684 s
(20:40:25Z -> 21:25:09Z, a skip). The wave-230 pass is pass 11: 14 rows squashed in 62 s
starting 21:55:08Z.

That cadence is what tightens E7/E8: the pass at 21:40:11Z took 10 rows and closed at
21:40:53Z without this subject row, and the next pass squashed it at 21:55:08Z. A row that
is READY waits a whole pass for its squash, so the post-freeze leg of 2403 s (E14) is a
pass-phase wait plus the READY push, never a per-row slowness — and a skipped pass doubles
it.

## Findings

- **F1 (pairing is git-provable).** `6f09dfd` names `t_261212193300140211` in its subject
  and `git merge-base --is-ancestor 6f09dfd HEAD` exits 0, so row -> commit is M-tier and
  the payload blob `c553250a` is byte-identical at HEAD with 0 later commits touching it.
  Every citation of the payload's text below is therefore a citation of the landed text.
- **F2 (the readiness half is posted, then lost — it never lived on the branch).**
  `burst/supervisor.py:530-538` runs pytest on the branch, reads `git rev-parse HEAD` and
  posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` on success. So the SEEN pytest line and the tip sha this brief
  asks for were written to the board; what the clone loses is the note `at`
  (`notes_of`, `:102-106` drops it while `:103`'s docstring promises `['by','at',...]`) and
  the branch object. This is the strongest available answer to the brief's chain question:
  every element it names exists hub-side; none is recoverable from git alone.
- **F3 (the deleter is not this repo's prune module — measured, not assumed).**
  `branch_prune.prune` deletes only with `git branch -d` and only for a branch that is an
  ancestor of main (`superleader/branch_prune.py:9-19,317-330`). A scratch probe in a
  throwaway repository outside this worktree reproduced the lander's shape — one content
  commit, one READY follow-up, `git merge --squash` onto main with the landing bot as
  author — and measured: the row branch is NOT an ancestor of main after the squash, and
  `git branch -d` refuses with "the branch is not fully merged". `git branch -D` appears
  nowhere in `burst/`, `superleader/` or `tools/`. The subject branch is absent with a
  clean `git fsck`, so the prune came from a path that is neither this module nor auditable
  from here: the readiness half's half-life is set hub-side, and an in-repo change to
  `branch_prune` cannot protect the audit trail.
- **F4 (READY->LANDED is a band; the pass cadence halves its width).** Unconditional
  [186 s, 2589 s] (width 2403 s = squash - content freeze). With the pass assumption the
  READY push is bounded to (21:40:53Z, 21:55:40Z], so the band tightens to [186 s, 1073 s],
  width 887 s — a 63% reduction from three measured cluster boundaries and no new stamps.
  Any sentence quoting a point READY->LANDED for this row would invent a hub second, and
  this study does not write one.
- **F5 (first-try-in-evidence).** Exactly one commit across all refs names the row or
  touches its slug; no FIX appears in this brief's relay. With the builder objects gone the
  negative bound is as far as evidence goes.
- **F6 (the placeholder fault did not recur — and still has no guard).** The predecessor's
  F6 was a landed blob with 3 "see below" placeholders under its check lines. This row's
  in-file record is filled, and its three re-measurable numbers match exactly what it claims:
  `grep -cE` -> 30 here, the freshness tool -> exit 0 `dated=12 oldest=2026-12-10
  reference=2026-12-12`, and the full suite -> `5093 passed, 4 skipped, 312 xfailed`
  re-measured this session on a HEAD 57 commits past the subject squash (only the wall
  time differs, 104.87 s vs 88.86 s), all quoted in the landed blob. But `verify_gate`
  reads notes, not
  the blob (`_has_run_evidence`, `superleader/verify_gate.py:359-367`; the module docstring
  requires a CHECK note with exit code 0 posted by a non-author), so the recurrence is
  builder discipline, not a red guard.
- **F7 (73.7% of the row's life is queue, and the biggest piece moved).** filed -> pickup
  4045 s (46.2%) + freeze -> squash 2403 s (27.5%) = 6448 s of the 8746 s age; the writing
  leg pickup -> freeze is 2112 s (24.1%) and the landing flip 186 s (2.1%). Against the
  predecessor's decomposition (7358 s filed -> freeze, 1140 s freeze -> squash, 199 s flip)
  the pickup wait is unchanged in kind and the pass wait has doubled: the row finished at
  21:15:37Z and waited 40m03s for a pass. Refill urgency is still the lever; the pass
  cadence is now its measurable unit.
- **F8 (the flip lag is pass arithmetic, and it flattened).** 13/13 pairs, mean 187.69 s,
  range 10 s, slope -0.209 s per queue position, against the predecessor's 15/15 rising
  178-221 s (range 43 s, slope +2.82 s). The identity lag(last) - lag(first) = flip span -
  squash span = 54 - 62 = -8 s holds exactly. A row's lag says where it sat in the pass and
  nothing else; seat speed was never in it.
- **F9 (the refill leg is priced end to end, and the pickup wait shrank).** Probes
  22:00:00Z + 22:02:30Z OPEN=0 each (B) -> this row filed 22:05:12Z (D) = 312 s after the
  first probe, 162 s after the second (the predecessor's refill was 231 s). My pickup came
  from origin/main at 22:32:23Z (R), 1631 s (27m11s) after filing, against the fill6
  cohort's 4045 s (67m25s) from filing to its 20:40:25Z pickup — a 60% cut in the queue
  wait for the replacement row, on one row, so stated as a measurement of this row only.
- **F10 (the mirror relay is unchanged 2h32m later).** The landed payload's brief quoted
  BURST rows mirror-404 claimed-stuck at its 19:33Z freeze; this brief at 22:05:12Z still
  relays BURST rows claimed/todo on 404-mirror (mirrors arriving) — 9132 s apart, same
  relayed state. `studies/mirror-absence-cohort-1210.md` priced the per-claimed-row cost at
  ~1839-1890 s; two waves later the state that prices it has not moved.
- **F11 (the drain runs a ~15 min pass; the skip is visible).** Nine of twelve pass-start
  gaps are 886-934 s; a row that is READY waits one pass for its squash, and the 2684 s
  skip (20:40:25Z -> 21:25:09Z) shows the wait is not bounded by the cadence. Any alarm on
  "a READY row waited too long" without this cadence in hand fires on a normal phase wait.

## Ranked conclusion (first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (the predecessor's
weights, kept so this wave's fill13 studies and the fill6 studies stay comparable).

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | Keep the note `at` in `notes_of` — the one field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2: the SEEN pytest line and `READY <branch> <tip sha12>` are already posted (`:530-538`), so with `at` retained READY->LANDED is a point for every row hub-side and never needs a branch to survive. One comprehension line plus a red test. |
| 2 | Publish the pass cadence and alarm on a skip: log each drain pass (started_at, rows squashed) and flag a start-gap past the measured 934 s ceiling | 5 | 5 | 4 | **4.70** | F7/F11: 9 of 12 gaps in 886-934 s, one measured 2684 s skip, and the post-freeze leg is 27.5% of the row's life. The threshold comes from measurement, never from a guess. |
| 3 | Stamp the squash committer clock into the LANDED note, or post the flip in the same pass as the squash | 4 | 4 | 5 | **4.30** | F4/F8: the flip side stays 100% tier-B while the squash is M; 28/28 pairing proves the lag is pass arithmetic, so the stamp turns a B column into M+M. It repairs a column, not the trail — hence rank 3. |
| 4 | Never force-delete a row branch before its LANDED note, and log who prunes it and when | 5 | 4 | 3 | **4.10** | F3: `branch_prune` only ever runs `git branch -d`, which a squash makes refuse, so the deletion is on a path outside this repo — the fix belongs hub-side and needs a prune record to be auditable at all. |
| 5 | Have the push path write the tip sha12 into the payload's READY line, not a content sha | 4 | 3 | 5 | **4.00** | F2/E4: `:538` already computes the tip sha for the note; this row's line names `deaaf51`, which does not resolve, so a READY line naming an unresolvable sha buys nothing after the prune. |
| 6 | Gate the landed blob's in-file check record (no "see below" placeholders in a landed file) | 4 | 3 | 3 | **3.40** | F6: `verify_gate` reads notes, never the blob, so the predecessor's placeholder landing was invisible to the gate; this row's record is filled and its numbers match, so the discipline holds without a guard. Ranked last because a gate is lander work. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` — the comprehension at
`burst/supervisor.py:104-105` drops it while the docstring at `:103` says the board keeps
`['by','at','data':{'note'}]`. It ranks above the pass log because the pass log prices a
wait the audit can already see, while the `at` field is the reason no READY point exists for
any audited row on any branch-survival outcome (F2, and the fifth such cut recorded by the
predecessor). Red test first on a synthetic row: build an event list with `{'by','at','data'}`
and assert `notes_of` returns the `at` (red today — it is dropped); then keep it (green), and
assert the docstring's promise is what the function returns. The score is why this and not
the prune-policy fix first: `branch_prune` measured cannot be the deleter (F3), so the
prune fix repairs a module that was never the cause, while the `at` field repairs the one
thing every wave study has reported for five cuts.

### First executable step (follow-up builder row)

1. **Red first:** `tests/test_notes_of_keeps_at.py` with a fake-board fixture (events with
   `by`, `at`, `data.note`) asserting (a) `notes_of` returns each note's `at` unchanged, and
   (b) a READY->LANDED recompute over that fixture returns a point, not a band, for a row
   whose branch was pruned. Watch it fail today: `at` is dropped (F2).
2. **Wire rule 1:** keep `at` in the comprehension; land it green.
3. **Verify:** `python3 -m pytest tests/test_notes_of_keeps_at.py -q` then
   `python3 -m pytest -q` full; at the next wave freeze, rule 1 is proven when a sibling
   study can quote READY->LANDED as a point for a pruned row.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill13 brief — allocation, thirteen done seconds, wave window, two recount probes, context rows, CHECK | 2026-12-12 | row `t_2612122205123b52c8` brief | tool (60 d) | E0/E8/E10; wave table hub column; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, author, parent/child, subject, numstat, blob, ancestor, drain position) | 2026-12-12 | `6f09dfda383fc97585d1b1d560cced53e98cbd04` (`git show`/`rev-parse`/`merge-base` this run) | tool (60 d) | E9/E10/E13; F1 |
| S3 | The landed payload itself, cited as text | 2026-12-12 | `studies/git16-wave216b-landing-1212.md` lines 26 (repo freeze 21:15:37Z), 93-94 (its DATA note incl. the 20:40:25Z pickup), 332-340 (filled check lines), 342-352 (READY line naming `deaaf51`); blob `c553250a` == HEAD | tool (60 d) | E5/E6/E16; F2/F6 |
| S4 | Push-path code, re-read this run — pytest on the branch, `git rev-parse HEAD`, `SEEN: pytest ...`, `READY <branch> <sha12>` | 2026-12-12 | `burst/supervisor.py:530-538` | method (2 y) | E3/E4; F2 |
| S5 | Note reader, re-read this run — docstring promises `at`, comprehension drops it | 2026-12-12 | `burst/supervisor.py:102-106` | method (2 y) | E2; F2; rank 1 |
| S6 | Prune module, re-read this run — `git branch -d` only, ancestry gate; plus the scratch-probe measurement that a squashed row branch is not an ancestor and `-d` refuses | 2026-12-12 | `superleader/branch_prune.py:9-19,317-330` | method (2 y) | F3; rank 4 |
| S7 | Landing gate, re-read this run — notes carry the run evidence, never the landed blob | 2026-12-12 | `superleader/verify_gate.py:1-15 (docstring), 359-367` | method (2 y) | F6; rank 6 |
| S8 | Same-batch squashes for the wave table and the pass clusters | 2026-12-12 | `d6db29e`, `c86c6fc`, `98fb3f3`, `a148999`, `de820c7`, `7cfe4a1`, `6a553f5`, `4f5598a`, `53d50a8`, `62ee544`, `d463750`, `66e15b6`, `fabe8c6`; `git rev-list --first-parent --reverse 1e04f00..HEAD` = 80 commits in 13 clusters | tool (60 d) | wave table; pass cadence (F8/F11) |
| S9 | Predecessor study of the same subject row — the wave-216b bound form, the 199 s leg, the 15/15 re-pairing (178-221 s, slope +2.82), the fifth `notes_of` cut, the rank-1 prune lesson | 2026-12-12 | `studies/git16-wave216b-landing-1212.md` | tool (60 d) | E8 comparison; F6/F7; rank 1 score |
| S10 | Same-wave fill19 sibling study — 11-of-19 prune count, pass-2 window 19:28:05-19:29:20Z | 2026-12-12 | `studies/git31-wave216-landing-1212.md` | tool (60 d) | F3 context; cadence continuity |
| S11 | Mirror-absence cohort study — pass-phase hypothesis, ~1839-1890 s per claimed row, per-row gap ranges | 2026-12-12 | `studies/mirror-absence-cohort-1210.md` | tool (60 d) | F10 |
| S12 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1/E5/E9 filed and pickup seconds |

Dated sources inside their class: S1-S12 = 12. Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; band width = squash - content freeze; leg shares over
disjoint legs of one row; min/max/mean over one labelled pairing; the least-squares slope on
one pairing; lag(last) - lag(first) = flip span - squash span; the clustering of 80 commits
on a 300 s gap threshold.

## Risks and open questions

- **The done seconds stay B.** They are this brief's relay; a hub read could move the lag
  column by a uniform offset. The squash stamps, blob identity, prune findings, cluster
  boundaries, code reads and my own branch reflog are M/R and do not move with it.
- **The pass inclusion assumption in E7/E8 is an assumption.** It says a READY row is
  squashed by the next pass; the cadence evidence (9 of 12 gaps in 886-934 s, every pass
  squashing the rows that were READY) supports it but no scheduler read exists here. If the
  21:40:11Z pass skipped this row for another reason, the unconditional band [186 s, 2589 s]
  is the form to quote and the 887 s tightening is void. Both are published so a reader can
  pick.
- **The pruned objects may exist elsewhere.** `git fsck` here is clean, but another clone
  could still hold the branch tip and its reflog; git31 flagged the same for 11 of 19
  branches. If the tip surfaces, E4 upgrades from "sha does not resolve" to a resolved sha
  and the band collapses toward the 186 s floor.
- **The check numbers may also live in a hub note.** E16's claim is exactly and only the
  in-file half; whether the push posted the same numbers in the SEEN note is NIC (the note
  form at `:537` would carry the pytest tail line).
- **The 14th squash in the window is excluded, not measured.** `fabe8c6` (git26 fill1f,
  21:55:23Z) is in the squash window and not in this brief's allocation; its flip second is
  not relayed, so the lag table carries 13 rows and no invented 14th.
- **F9's pickup comparison is n=1 against n=6.** This row's 1631 s filed->pickup and the
  fill6 cohort's 4045 s are both measured (R) but from different waves and different
  dispatch regimes; the 60% cut is a measurement of this row, not a rate.
- **`opencode.json` is pre-existing harness state.** It is modified in this worktree before
  this row, stays unstaged, and is not part of any commit below; the commit-scope checks
  exclude it explicitly.

## FILES

studies/git16-wave230-landing-1212.md (new, this file only)

## Check lines

Filled after the checks below run on this branch; each recorded number is the command's
own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave230-landing-1212.md`
  -> 33 on the content commit `3f642ea` (floor >= 5), and re-measured on the commit that
  carries this record -> 36, so the count quoted here is the final file's count, never one
  carried over from `3f642ea`.
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave230-landing-1212.md`
  -> exit 0, `dated=12 oldest=2026-12-10 reference=2026-12-12`, no STALE line. The count is
  the Sources table's, so appending this record does not move it.
- Commit scope: `git show --stat` per commit -> this one studies file only; the
  pre-existing unstaged `opencode.json` edit is excluded and never added.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 104.87s` on
  the content commit `3f642ea`, and `5093 passed, 4 skipped, 312 xfailed in 89.97s` (exit 0)
  on a later commit of this branch, `c4c933c`, after this record's earlier text. The counts
  are identical across both runs, and they are also E16's third re-measured number: the
  payload quotes the same counts, so its in-file record re-measures exactly.

## READY line

READY: branch `burst/t_2612122205123b52c8`, sha `3f642ea` = the content commit carrying
this file complete (the git31-wave216 precedent: the line and the sha it names are never
the same object, so the measured CHECK numbers land in this follow-up commit, and the
brief CHECK count above is re-measured on the final content rather than carried over from
`3f642ea`). Only `studies/git16-wave230-landing-1212.md` added by this row. CHECK output
recorded above per done-when 3: brief CHECK count filled in on the line it names
(floor >= 5); freshness exit 0 with its summary line quoted; full suite green with its
last line quoted. The pre-existing unstaged `opencode.json` harness edit is excluded from
both commits.