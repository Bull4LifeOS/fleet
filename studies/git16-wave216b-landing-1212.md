# Wave-216b landing 19:28:43Z–19:29:07Z, first flip: git16's fill5 row t_26121217034661d562 (squash d90e916 19:25:24Z, hub done 19:28:43Z) — its readiness half has no copy in this clone (row branch pruned, in-file READY line carries no sha, `git fsck` clean), so READY→LANDED is the band [199 s, 1339 s], first-try-in-evidence; the fleet's first move is to prune a row branch only after its LANDED note and require the sha in the READY line

Study date: 2026-12-12
Seat: git16 · Subject (audited) row: `t_26121217034661d562` · This (fill6) row: `t_261212193300140211`
Slug: `studies/git16-wave216b-landing-1212.md` · Vehicle landed by the subject row:
`studies/git16-wave204b-landing-1212.md` (commit
`d90e916ef56d8a8f7555e796b7696e50e1cfd8bc`, 1 file +435 -0, lander-written squash;
blob `ca3de4821ec010ab44e2467112dc0951a16a4ca4`, byte-identical at HEAD).

FILES: `studies/git16-wave216b-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:

- Brief freeze (tier B): this row's fill6 brief (row `t_261212193300140211`). Its wave
  window is hub `done_at` 2026-12-12T19:28:43Z–19:29:07Z over six rows; its allocation for
  this seat is `t_26121217034661d562` done 19:28:43Z, labelled "first flip"; its recount
  probe is quoted verbatim below and its exact second is not relayed. Context it relays:
  scoped landed >=948 (cycle216); BURST rows mirror-404 claimed-stuck; HELP7-released
  git13 claimed-no-SEEN; each study sized 15-60 min; "restores open >=50 and every-seat
  >=1".
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`,
  committer 2026-12-12T20:40:25Z (git31's fill19 study, the last drain commit in this
  clone). Drain feed `1e04f00098d9a48c3425fa082a5c8f1c335973d5` committer
  2026-12-12T18:40:28Z; `git rev-list --first-parent 1e04f00..HEAD` = 36 commits, and
  `d90e916` is the 18th of them (positions replayed from `git rev-list … | tac`).
- Wall-clock freeze of this study (tier M): 2026-12-12T21:15:37Z UTC (`date -u`, read at
  the first measurement of this session, before the first edit to this file).
- Subject-row clocks (each tier named where used): filed 2026-12-12T17:03:46Z (tier D,
  row-id decode); the landed payload's own session freeze 2026-12-12T19:06:24Z (tier P,
  quoted by the landed blob, which declares it as its `date -u` measurement of that
  session); lander squash 2026-12-12T19:25:24Z (tier M, commit committer, converted from
  `-05:00`); hub `done_at` 2026-12-12T19:28:43Z (tier B, this brief).
- The board is not in this clone: `.gitignore:8` excludes `.superleader/` and no
  `.superleader` exists on disk here (`find` measured). So no board clock is recomputed
  and no hub-side second is invented; every hub instant below is B or NIC.

A note on the subject's identity, because the same id appears twice in this audit
family: `t_26121217034661d562` was git16's fill5 audit ROW, whose subject was the
wave-204b landing of `t_261212151535750a40`. In the 19:28Z landing wave that audit row
itself flipped done, and it is therefore this study's subject — an audit of a row whose
payload is itself an audit. The two levels never share a clock: wave-204b seconds belong
to the payload's subject, the 19:28:43Z second to the row that carried the payload.

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git16-wave216b-landing-1212.md` -> absent.
- `ls studies/ | grep -c wave216b` -> 0.
- `git log --all --oneline -- studies/git16-wave216b-landing-1212.md` -> 0 lines.
- `git branch -a --list '*193300140211*'` shows exactly one branch, this worktree's own
  `burst/t_261212193300140211`; no other row landed this slug first, so nothing is stood
  down and this file proceeds. (Other seats' wave216b studies may land while this row
  works; this probe is stated at its instant and is not re-measured later.)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit; `git status --short` at the first
measurement of this session already showed ` M opencode.json`). It is not this row's
work, stays unstaged, and is never committed by this row; every commit below adds this
study file by explicit path (in-tree precedent `studies/git16-wave204b-landing-1212.md`,
2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit the row that landed seat git16's own just-filed work in the landing
  wave window done_at 19:28:43Z–19:29:07Z — `t_26121217034661d562` (SL-GOAL fill5,
  cycle-204b replacement; vehicle `studies/git16-wave204b-landing-1212.md`, squash
  `d90e916`, first flip of the window) — on labelled clocks: its note chain (claim/SEEN
  -> READY at/by/sha -> LANDED note sha/at), READY→LANDED latency as far as evidence
  bounds it, first-try vs FIX rounds, its place in the wave-216b drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable: this one studies
  file. The kit's FIRST-GO checker `tools/test_study_door.py` is absent in this clone
  (`ls tools/` -> `study_freshness_check.py` only, measured this session), so the note
  discharges in-file, as in the landed predecessors.
- **BEST:** extend the same-wave precedent instead of rebuilding the method.
  `studies/git23-wave216-landing-1212.md` (2026-12-12) fixed the bound form (two named
  floors) on a row whose branch SURVIVED the landing, and measured its refill leg;
  `studies/git31-wave216-landing-1212.md` (2026-12-12) replayed the 15-commit pass-2
  cluster, proved 11 of 19 row branches already pruned, and ranked the lander-clock fix
  first. The gap only this file fills: this row is the case where BOTH copies of the
  readiness half fail — the row branch is pruned (0 refs in clone, `git fsck` clean) AND
  the landed READY line names no sha — so READY→LANDED is a 1140 s band whose ceiling
  falls back to the payload's in-file freeze, and the audited payload is itself the
  study whose in-file check record was pushed unfilled (3 "see below" placeholders,
  measured in the landed blob).
- **DATA:** measured 2026-12-12 in this clone at HEAD `6f0e39b` (M/R): squash `d90e916`
  (author == committer = landing bot, both 19:25:24Z; parent `b440e44e`, child
  `e3e8f9f`; 1 file +435; blob `ca3de482` == blob at HEAD; 0 later commits touch the
  path; `git merge-base --is-ancestor d90e916 HEAD` exit 0). Branch `burst/t_…4661d562`
  absent from local refs, remote-tracking refs and reflogs (`git branch -a`, `git
  for-each-ref`, `git reflog show`); `git fsck` reports no unreachable objects. The
  landed blob's READY line names the branch with no sha and its check lines read "see
  below" (3 occurrences). Brief clocks (B): done 19:28:43Z, wave 19:28:43Z–19:29:07Z.
  Code read this run (M): `notes_of` drops the event `at` (`burst/supervisor.py`
  ~100-106) while its docstring says the board keeps it. My row's pickup: branch created
  from origin/main at 20:40:25Z (reflog, R); filed 19:33:00Z (D).
- **PLAN:** (1) stand-down; (2) evidence table with a tier per cell; (3) the age
  decomposed on disjoint legs (filed -> payload freeze -> squash -> LANDED); (4)
  READY→LANDED as a band with both floors named, compared against the two prior bound
  forms; (5) the six-seat wave table, then the 15-commit cluster re-paired (git31's 9 +
  this brief's 6) with lags and the monotonicity test replayed; (6) first-try as a
  bounded negative sharpened by `git log --all --grep`; (7) findings; (8) ranked
  conclusion, winner first; (9) the checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite, and records the output below; (10) READY line naming this
  content commit's sha, in the follow-up commit.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per timestamp, its
  LANDED sha and the wave window; READY→LANDED published only as a band with both floors
  named (no point value anywhere in the file); first-try stated as a bounded negative;
  the six-seat table plus the 15/15 re-paired cluster; >=5 dated sources inside
  thresholds (freshness exit 0); ranked conclusion with a named first step; `git status`
  shows this one studies file as the only path this row adds (the pre-existing
  `opencode.json` edit excluded); full `python3 -m pytest -q` green with its pass count
  on the RESULT line.

## Question

Seat git16's own fill5 row `t_26121217034661d562` — filed 17:03:46Z, squashed by the
lander at 19:25:24Z, flipped done by the hub at 19:28:43Z, the first of the six zeroing
flips of the 19:28:43Z–19:29:07Z wave — carried a 435-line study as its whole payload.
This audit asks: which chain legs are repo-provable for that row, how wide is its
READY→LANDED band and why is it wider than last cut's, was it first-try, where does it
sit in the drain, and what should the fleet do first so the next wave is measured
honestly?

The stamps force: the squash names the row in its subject and is an ancestor of HEAD, so
pairing is git-provable (F1); the board is gitignored and the row branch is pruned, so the
READY second and the READY sha have no copy in this clone (F2); the READY line that
survived inside the landed blob names no sha, so even the sha-rescue path git23 and git31
used is closed (F3); the relayed done second makes squash→LANDED a point, 199 s (F4);
the row is first-try-in-evidence — exactly one commit across all refs names it (F5); the
landed blob's check record was pushed unfilled (F6). The ranked lesson follows F2/F3/F6:
the audit trail's half-life is the prune policy, and a check record that is never filled
discharges nothing.

## Answer in its own terms

What the note chain proves, leg by leg: the claim and SEEN seconds are NIC (the board
lives outside the clone and `notes_of` drops the event `at` even when a note is kept —
`burst/supervisor.py` ~100-106, whose docstring says the board does keep it). The READY
leg is doubly censored here: the hub note that carried `READY <branch> <sha12>` (the push
path posts it itself) is not in the clone, and the row's branch is gone, so no object can
resolve. READY→LANDED is therefore a band, [199 s, 1339 s]: the floor 199 s is
19:28:43Z−19:25:24Z, because a READY names the branch head and the push precedes the
lander's squash; the ceiling 1339 s is 19:28:43Z−19:06:24Z, because the payload could not
have been final before its own session freeze. The band is 1140 s wide — exactly the
squash − freeze leg (proven math: band width = squash − content freeze) — and it is
wider than git23's [194 s, 1201 s] by 133 s because git23's branch survived and fixed the
ceiling at its pushed tip 19:08:33Z, while this row's ceiling falls back to the payload's
in-file freeze. First-try: yes in the bounded sense — `git log --all --grep
t_26121217034661d562` and `git log --all -- studies/git16-wave204b-landing-1212.md`
each return exactly one commit, `d90e916`, and no FIX is relayed in this brief; with the
branch and its reflog gone there is no builder-side object that could contradict it, so
"no FIX round" is first-try-in-evidence, never a hub-side PASS. The one rule that decides
what to do first: a row branch is the only copy of the readiness half that exists once the
hub note drops its `at`, so prune it only after the LANDED note — and have the READY line
carry the sha it names, because for this row both copies failed at once.

## Evidence table — subject row t_26121217034661d562

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | Stand-down for this slug | absent at HEAD `6f0e39b`; `grep -c wave216b` -> 0; `git log --all -- <slug>` -> 0 | M | no row landed this file first; this row writes it | whether a sibling wave216b study lands later |
| E1 | Subject row id + filed second | `t_26121217034661d562`, filed 2026-12-12T17:03:46Z | D | row-id decode (YYMMDDHHMMSS UTC) | the hub's own filed second (NIC) |
| E2 | Claim / SEEN seconds | NIC | NIC | board events are outside the clone (`.gitignore:8`) and `notes_of` drops the event `at` | any hub-side second for this row |
| E3 | READY note: at / by / sha | hub note NIC; landed in-file READY line names branch `burst/t_26121217034661d562` with NO sha | M (blob read) | the row did reach a READY wording; it carries no sha | the push second, the pusher, the sha pushed |
| E4 | READY→LANDED band | [199 s, 1339 s] = [3m19s, 22m19s] | D on M+B | READY ∈ [19:06:24Z, 19:25:24Z]: the push follows the payload's session freeze (P) and precedes the squash (M) | any point READY→LANDED for this row |
| E5 | Land squash | `d90e916`, author == committer = landing bot, 19:25:24Z, parent `b440e44e`, child `e3e8f9f`, +435 -0, 1 file | M | the row's payload was landed as one squash naming the row id | the branch-tip sha or its committer clock (pruned) |
| E6 | LANDED note sha / at | sha = `d90e916` (the squash); at = 2026-12-12T19:28:43Z | M / B | pairing row → commit (F1); the hub flipped the row 199 s after the squash | the note's own `by` and note text (NIC) |
| E7 | Row branch survival | 0 refs in clone (local, remote-tracking, reflog); `git fsck` reports no unreachable objects | M | both the branch and its builder commits are absent here | that the objects never existed — they may live in another clone (git31 flagged the same for 11 of 19) |
| E8 | First-try verdict | exactly 1 commit in `--all` names the row / touches the slug; no FIX relayed | M / B | first-try-in-evidence, bounded negative | a hub-side PASS on FIX history |
| E9 | Payload blob identity | blob `ca3de482` at `d90e916` == at HEAD; 0 later commits touch the path | M | the text cited in this study is the landed text, unchanged to the freeze | any edit made on the pruned tip after the push (none exists in the clone) |
| E10 | Age decomposition | filed 17:03:46Z -> payload freeze 19:06:24Z = 2h02m38s (7358 s, 84.6%); freeze -> squash = 19m00s (1140 s, 13.1%); squash -> LANDED = 3m19s (199 s, 2.3%) | D on M+P+B | the row spent most of its life waiting for a seat, not being worked | when the seat actually started before the in-file freeze |
| E11 | Wave position | 1st of the six zeroing flips in the brief's window; 18th of the 36 first-parent commits since feed `1e04f00` (18:40:28Z); queue position 8 of the 15-commit pass-2 cluster | M / D / B | the row was the first flip that zeroed a seat in this window | why the hub chose this order (no scheduler read) |

## The wave-216b six-seat table (subject rows, their squashes, their flips)

One row per zeroed seat, in queue order (the lander's first-parent order). Squash stamps
are M; done seconds are B (this brief); lag is D. "fill" is the batch label each squash
carries.

| Seat | Row | Batch | Squash (sha12) | Squash time | Hub done_at | Lag (s) | Note |
|---|---|---|---|---|---|---|---|
| git16 | `t_26121217034661d562` | fill5 | `d90e916` | 19:25:24Z | 19:28:43Z | 199 | first flip; this study's subject |
| git15 | `t_261212170344b2bd53` | fill5 | `e3e8f9f` | 19:25:26Z | 19:28:48Z | 202 | |
| git20 | `t_26121217034934ff8b` | fill5 | `01e6b5f` | 19:25:28Z | 19:28:54Z | 206 | |
| git17 | `t_261212172205fd7e2b` | fill17 | `5abdd49` | 19:25:30Z | 19:28:58Z | 208 | |
| git18 | `t_2612121722071f9350` | fill17 | `b36cf91` | 19:25:33Z | 19:29:02Z | 209 | |
| git19 | `t_2612121703477c67a5` | fill17 | `889e9b1` | 19:25:35Z | 19:29:07Z | 212 | last flip; window closes |

Measured on the six: lag min 199, max 212, mean 206.0 s, range 13 s, strictly rising with
queue order; the flips themselves span 24 s (4.0 s per flip) against 11 s of squashes
(1.8 s per squash). The brief's window 19:28:43Z–19:29:07Z is the middle segment
(queue positions 8-13 of 15) of the whole pass-2 flip window 19:28:05Z–19:29:20Z that the
fill19 brief relayed; the earlier fills of that pass (7 squashes) and its last two rows
are outside this brief's window and stay in git31's study.

## The 15-commit pass-2 cluster, re-paired 15/15

git31's brief paired 9 of the 15 squashes and found the lag strictly rising 178-221 s.
This brief's six done seconds complete the pairing. Lags in squash order (each pair =
squash time -> done second):

`178, 183, 187, 188, 191, 194, 196, 199, 202, 206, 208, 209, 212, 216, 221`

Measured on all 15: min 178, max 221, range 43, mean 199.3 s, median 199 s; the sequence
is strictly increasing in queue position (no inversion — git31's monotonicity finding
survives the extension rather than breaking); consecutive lag steps are 1-5 s; a
least-squares slope on the pair is 2.82 s per queue position (proven math on one labelled
pairing, flagged). The flip cadence is 5.0 s per flip (75 s for 15) against 2.13 s per
squash (32 s for 15), a 2.34x ratio — the same ratio git31 measured on the 9 rows it could
pair, now confirmed on the full cluster. Reading: the flip lag is a deterministic function
of queue position, not a per-row trouble signal; a row's lag says where it sat in the
queue, and nothing else.

## Findings

- **F1 (pairing is git-provable).** `d90e916` names `t_26121217034661d562` in its subject
  and `git merge-base --is-ancestor d90e916 HEAD` exits 0, so row → commit is M-tier and
  the payload blob `ca3de482` is byte-identical at HEAD with 0 later commits touching it.
  Every citation of the payload's text below is therefore a citation of the landed text.
- **F2 (the readiness half has no copy in this clone).** `git branch -a`, `git
  for-each-ref` and `git reflog show` each return 0 refs for `…4661d562`, and `git fsck`
  reports no unreachable objects. The hub READY note (posted by the push path with the
  sha of `HEAD`) is outside the clone, and `notes_of` drops the event `at` anyway
  (`burst/supervisor.py` ~100-106). F2 is why this audit's band is wider than git23's:
  git23's branch survived and fixed the ceiling at its pushed tip; this row's ceiling
  falls back to the payload's own session freeze 19:06:24Z (P).
- **F3 (the surviving READY line names no sha).** The landed blob's READY line reads
  "READY burst/t_26121217034661d562 — the content commit carries this study; the branch
  tip at push adds this READY/check record on top of it." No sha12 appears, unlike
  git31's `9fbc70e`. The one artifact of the readiness half that did land cannot resolve
  against any object. A READY line that names no sha buys nothing after the branch dies.
- **F4 (squash→LANDED is a point, READY→LANDED is a band).** 199 s is M+B arithmetic;
  [199 s, 1339 s] is the honest form of the latency. Any sentence quoting a point
  READY→LANDED for this row would invent a hub second, and this study does not write one.
- **F5 (first-try-in-evidence).** Exactly one commit across all refs names the row or
  touches its slug; no FIX appears in this brief's relay. With the builder objects gone,
  the negative bound is as far as evidence goes: first-try in the FIX sense, no PASS on
  hub-side FIX history.
- **F6 (the zeroing payload's own check record was pushed unfilled).** The landed blob
  contains 3 "see below" placeholders (brief CHECK, freshness, full suite) under its
  "## Check lines", and its READY line claims "CHECK output is recorded above per
  done-when 3" where nothing is recorded. The row that zeroed seat git16 discharged
  done-when 3 only in its branch+note half; the in-file half is a placeholder. This study
  fills its own numbers for that reason.
- **F7 (84.6% of the row's age is queue).** filed 17:03:46Z -> payload session freeze
  19:06:24Z = 2h02m38s (7358 s of the 8697 s age); freeze -> squash 19m00s (1140 s);
  squash -> LANDED 3m19s (199 s). The 15-60 min sizing of a study row describes the
  writing, not the wait: the queue leg is 6.5x the writing leg (7358 / 1140). Refill
  urgency (H01) is the lever, not study speed.
- **F8 (the refill leg is measured).** The last zeroing flip 19:29:07Z -> first
  replacement row filed 19:32:58Z = 231 s; the six replacement rows were filed
  19:32:58Z–19:33:06Z (D) and all six branches were created from origin/main at
  20:40:25Z (R, reflog), a queue wait to pickup of 1h07m19s-1h07m27s. This study's wall
  freeze 21:15:37Z is 35m12s after its pickup.
- **F9 (the censor is unchanged).** `notes_of` still drops the event `at` while its
  docstring says the board keeps it; git23's study of the same wave recorded the fifth
  cut and git31's re-measured it. Three consecutive wave studies now report the same drop
  with no red guard. The drop is why no READY point exists for any audited row, on any
  branch-survival outcome.

## Ranked conclusion (first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (git31's weights,
kept so this wave's two fill19 studies and this fill6 study are comparable).

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | Prune a row branch only after its LANDED note is posted, and require the READY line to carry the sha12 the push path already names | 5 | 5 | 5 | 5.00 | This row has no copy of its readiness half (F2/F3); 11 of 19 wave branches were already pruned (git31). A prune-timing change plus one line format is the whole cost. |
| 2 | Keep `at` in `notes_of` (the docstring already promises it) | 4 | 5 | 5 | 4.60 | The standing censor on every READY point (F9); tiny code change, but it cannot resurrect a pruned branch, so it ranks below the prune fix. |
| 3 | Stamp the squash's committer clock into the LANDED note, or post the flip in the same pass as the squash | 5 | 4 | 4 | 4.40 | The flip side is 100% tier-B; the 15/15 re-pairing proves the lag is queue arithmetic, so the stamp turns a B column into M+M. |
| 4 | Gate the flip on a filled in-file check record (no "see below" placeholders in the landed blob) | 4 | 4 | 3 | 3.70 | F6: a row landed with an unfilled check record; a gate is real lander work, so it ranks last of the four. |

**DO THIS FIRST (rule 1):** change the prune policy to LANDED-only — a row branch and its
reflog survive until after the LANDED note is posted, never just the merge — and require
the READY line to quote the sha12 that the push path already puts in the hub note
(`burst/supervisor.py` ~535-538, sha from `git rev-parse HEAD`). Red test first on a
synthetic cluster: build a 15-row fake wave, prune a branch before its flip, and assert
the audit cannot produce even a band floor (red); then with LANDED-only pruning assert
the pushed tip still resolves and the band collapses to a point (green). The score is why
this and not the lander-clock fix first: the clock fix repairs a column, the prune
policy repairs whether the audit trail exists at all.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill6 brief — allocation, six done seconds, wave window, recount probe, context rows, CHECK | 2026-12-12 | row `t_261212193300140211` brief | tool (60 d) | E1/E6-E8; wave table hub column; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, author, parent/child, subject, numstat, blob, ancestor) | 2026-12-12 | `d90e916ef56d8a8f7555e796b7696e50e1cfd8bc` (`git show`/`rev-parse`/`merge-base` this run) | tool (60 d) | E5/E6/E9; F1 |
| S3 | The landed payload itself, cited as text | 2026-12-12 | `studies/git16-wave204b-landing-1212.md` lines 18 (19:06:24Z freeze), 191-201 (bound form), 425-439 (READY line, check placeholders); blob `ca3de482` == HEAD | tool (60 d) | E3/E4/E7; F2/F3/F6; ceiling of the band |
| S4 | Same-wave fill19 sibling study — 15-commit cluster table, 11-of-19 prune count, lag stats, ranked winner, DO THIS FIRST | 2026-12-12 | `studies/git31-wave216-landing-1212.md` | tool (60 d) | prior cut; E11; pass-2 window 19:28:05Z-19:29:20Z; rule-3 score |
| S5 | Same-wave fill19 sibling study — branch-survived case, band [194 s, 1201 s], 52 s refill leg, fifth `notes_of` cut | 2026-12-12 | `studies/git23-wave216-landing-1212.md` | tool (60 d) | E4 comparison; F9 cut count |
| S6 | Same-batch sibling squashes for the wave table | 2026-12-12 | `e3e8f9f`, `01e6b5f`, `5abdd49`, `b36cf91`, `889e9b1` (+ `b440e44e`, `5a2354c`, `3a45066` for the 15 cluster) — `git show`/`rev-parse` this run | tool (60 d) | wave table; 15/15 re-pairing |
| S7 | The six replacement branches and their reflogs (pickup 20:40:25Z) | 2026-12-12 | `burst/t_2612121932589eb2a9`, `…193300140211`, `…1933013cfb9f`, `…19330359706a`, `…1933057c15d2`, `…193306434bd9` — `git reflog` this run | tool (60 d) | F8 refill leg |
| S8 | The drain chain from its feed | 2026-12-12 | `1e04f00..HEAD` = 36 first-parent commits; `d90e916` = 18th — `git rev-list` this run | tool (60 d) | E11 |
| S9 | Note/gate/feeder code re-read this run | 2026-12-12 | `burst/supervisor.py` (~100-106 `notes_of` drops the event `at`; ~535-538 push posts `SEEN:` then `READY <branch> <sha12>`); `superleader/ready_note.py`; `superleader/land_gate.py` | method (2 y) | E2/E3; F2/F3/F9 |
| S10 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1; filed seconds |
| S11 | Freshness-tool rules (60 d tool / 2 y method; reference line; sources section) | 2026-12-12 | `tools/study_freshness_check.py:1-8,73-96` | method (2 y) | this Sources table; CHECK |
| S12 | Prior bound form for a row whose branch survived | 2026-12-12 | `studies/git16-wave204b-landing-1212.md:191-201` (its own audit's 0 s ≤ READY→LANDED ≤ 179 s form) | tool (60 d) | E4 method contrast |

Dated sources inside their class: S1-S12 = 12. Proven math (flagged, any age, not
counted): interval subtraction on one labelled clock; band endpoints from the ordering
"content freeze ≤ READY ≤ squash ≤ LANDED"; band width = squash − content freeze; leg
shares over disjoint legs of one row; min/max/mean/median and the strict-monotonicity test
on one pairing; least-squares slope on one pairing.

## Risks and open questions

- **The done seconds stay B.** They are this brief's relay; a hub read could move the lag
  column by a uniform offset. The squash stamps, blob identity, prune findings, branch
  reflogs and first-try verdict are M/R and do not move with it.
- **The pruned objects may exist elsewhere.** `git fsck` here is clean, but another clone
  could still hold the branch tip and its reflog; git31 flagged the same for 11 of 19
  branches. If the tip surfaces, E3 upgrades from "no sha" to a resolved sha and the
  ceiling tightens toward git23's form; the floor 199 s does not move.
- **The payload's check numbers may live in a hub note.** The in-file placeholders are
  measured facts about the landed blob; whether the push posted the numbers in a note is
  NIC. F6's claim is exactly and only the in-file half.
- **The recount probe's exact second is not relayed.** This brief quotes a
  "leader recount 19:24Z-class probe during filing: OPEN=0 each"; no second is given, so
  none is written here. The OPEN=0 outcome is quoted as relayed, tier B.
- **The queue-wait reading (F7) uses the payload's own freeze as the session start.** The
  payload declares that second as its `date -u` measurement of its session; if the seat
  began work earlier and only froze the clock later, the 7358 s queue leg is an upper
  bound and the true wait is shorter, never longer.
- **`opencode.json` is pre-existing harness state.** It is modified in this worktree
  before this row, stays unstaged, and is not part of any commit below; the
  commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave216b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks below run on this branch; each recorded number is the command's
own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave216b-landing-1212.md` -> 30 (floor >= 5), measured on the content after this record was added.
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave216b-landing-1212.md` -> exit 0, `dated=12 oldest=2026-12-10 reference=2026-12-12`, no STALE line.
- Commit scope: `git show --stat` per commit -> this one studies file only; the pre-existing unstaged `opencode.json` edit is excluded and never added.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 88.86s` (exit 0).

## READY line

READY: branch `burst/t_261212193300140211`, sha `deaaf51` = the first commit carrying
this file complete (the git31-wave216 precedent: the line and the sha it names are never
the same object, so the measured CHECK numbers land in this follow-up commit, and the
brief CHECK count above is re-measured on the final content rather than carried over
from `deaaf51`). Only `studies/git16-wave216b-landing-1212.md` added by this row. CHECK
output recorded above per done-when 3: brief CHECK count filled in on the line it names
(floor >= 5); freshness exit 0 with its summary line quoted; full suite green with its
last line quoted. The pre-existing unstaged `opencode.json` harness edit is excluded from
both commits.