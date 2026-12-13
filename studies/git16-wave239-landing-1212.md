# Wave-239 landing 23:59:41Z-00:00:07Z: git16's fill13 row `t_2612122205123b52c8` reached SEEN+READY in todo at 23:48:19Z (brief relay, sha `6f1bdcf7034d`, unresolved in this clone), was squashed as `e051b57` at 23:55:32Z and flipped done at 23:59:41Z — READY->squash 433 s, squash->done 249 s, READY->done 682 s (brief-point) inside an in-clone band of [249 s, 1653 s]; first-try in evidence (exactly 1 commit names the row)

Study date: 2026-12-13
Seat: git16 · Subject (audited) row: `t_2612122205123b52c8` (SL-GOAL fill13 study row,
filed 2026-12-12T22:05:12Z by row-id decode) · This (fill5e) row: `t_261213001116192723`
(filed 2026-12-13T00:11:16Z by decode)
Slug: `studies/git16-wave239-landing-1212.md` · Vehicle landed by the subject row:
`studies/git16-wave230-landing-1212.md` (lander squash `e051b5792249da86ff1d4be3667e08810f2a3579`,
2026-12-12T23:55:32Z, 1 file +448 -0; blob `9d52cd746a73fc0ef8c10787da5ab2398de02795`,
byte-identical at HEAD freeze, measured this session).

FILES: `studies/git16-wave239-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:

- Brief freeze (tier B): this row's fill5e brief (row `t_261213001116192723`). Its wave
  window is hub `done_at` 2026-12-12T23:59:41Z-2026-12-13T00:00:07Z over five rows; its
  allocation for this seat is `t_2612122205123b52c8` done 23:59:41Z, "SEEN+READY in todo
  23:48:19Z sha 6f1bdcf7034d [fill13]"; its recount probes are two, quoted verbatim: "leader
  probes 00:06:24Z + 00:08:38Z identical: OPEN=0 each". Context it relays: scoped landed
  >=1019 (cycle239); READY pending lander git50/git46 claimed + git23/git45/git48 todo;
  each study 15-60 min; "Restores open >=50 and every-seat >=1".
- Repo freeze (tier M): this worktree HEAD `515968e353b54325358e1757e39c21c7df61283f`,
  committer 2026-12-13T01:10:19Z (converted from its `-05:00` stamp). The five wave-239
  squashes are its measured ancestors in first-parent order `e051b57` -> `ff8bd8b` ->
  `2dd8983` -> `cab6886` -> `ba8c4b8` (2026-12-12T23:55:32Z-23:57:45Z).
- Wall-clock freeze of this study (tier M/R): measured 2026-12-13T01:18:47Z (`date -u`)
  in this session, after HEAD's committer stamp; the last measurement with every check run
  is recorded in the Check lines below, stated at its own instant there.
- Subject-row clocks (each tier named where used): filed 2026-12-12T22:05:12Z (tier D,
  row-id decode); payload session freeze 2026-12-12T23:32:08Z (tier P, the landed payload's
  own declaration at `studies/git16-wave230-landing-1212.md:30`); SEEN+READY in todo
  2026-12-12T23:48:19Z (tier B, this brief); lander squash 2026-12-12T23:55:32Z (tier M,
  commit committer, converted from `-05:00`); hub `done_at` 2026-12-12T23:59:41Z (tier B).
- The board is not in this clone: `.gitignore:8` excludes `.superleader/` (wave-230
  precedent, `studies/git16-wave230-landing-1212.md:40-42`). So no board clock is recomputed
  and no hub-side second is invented; every hub instant below is B or NIC.

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git16-wave239-landing-1212.md` -> absent at this session's first checks.
- `ls studies/ | grep -c wave239` -> 0.
- `git log --all --oneline -- studies/git16-wave239-landing-1212.md` (before this row) -> 0.
- No sibling or prior row landed this slug first, so nothing is stood down and this file
  proceeds. (Other seats' wave-239 studies may land while this row works; this probe is
  stated at its instant and is not re-measured later.)
- Brief mirror: this row's brief is readable in full here — allocation, five done seconds,
  FILES, Done when and CHECK are all present — so the KEEP rule's "wait for BRIEF-MIRROR"
  is not triggered for this row. The 404-mirror rows the brief names are other rows; their
  relayed state is recorded as state at freeze, not re-derived.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement already showed ` M opencode.json`,
before any edit by this row). It is not this row's work, stays unstaged, and is never
committed by this row; the commit below adds this study file by explicit path only
(in-tree precedent `studies/git16-wave230-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git16's just-landed fill13 row `t_2612122205123b52c8` (done
  23:59:41Z, first flip of the five that zeroed five seats in 26 s) on labelled clocks: its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> the SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX rounds, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable: this one
  studies file. `tools/test_study_door.py` is absent in this clone (measured: only
  `tools/study_freshness_check.py` of the pair exists), so the note discharges in-file, as
  in the landed predecessors.
- **BEST:** extend the same-seat precedent instead of rebuilding the method.
  `studies/git16-wave230-landing-1212.md` (the subject row's own payload) fixed the bound
  form (two named floors, tier per cell, weights truth 0.40 / meas 0.30 / cost 0.30) and
  ranked "keep `at` in `notes_of`" first; `studies/git38-wave238-landing-1212.md` carried
  the same chain one wave later. The gap only this file fills: this subject row is the
  wave-230 audit itself landing — so the audit-of-an-audit chain is now two levels deep for
  git16, and the brief supplies a READY *point* (23:48:19Z) the wave-230 subject never had
  in evidence, letting the band be priced against a relayed point instead of pass cadence
  alone.
- **DATA:** measured 2026-12-13 in this clone at HEAD `515968e` (committer 01:10:19Z, M/R):
  squash `e051b57` (author == committer, 2026-12-12T23:55:32Z; parent `2136e28`; +448 -0;
  blob `9d52cd74` == blob at HEAD). `git log --all --grep=t_2612122205123b52c8` -> exactly
  1 commit; `git cat-file -t 6f1bdcf7034d` -> "Not a valid object name" (the brief's todo
  sha does not resolve here); row branch `burst/t_2612122205123b52c8` -> 0 refs. Brief
  clocks (B): SEEN+READY in todo 23:48:19Z, done 23:59:41Z, probes 00:06:24Z + 00:08:38Z
  OPEN=0. Code read this run (M): `notes_of` still drops the event `at`
  (`burst/supervisor.py:102-106`, docstring at `:103` promises it); the push path posts
  `SEEN: pytest on the branch: ...` and `READY <branch> <sha12>` (`burst/supervisor.py:537-538`).
- **PLAN:** (1) stand-down; (2) evidence table with a tier per cell; (3) READY->LANDED as
  brief-point 682 s and in-clone band [249 s, 1653 s], never a bare point; (4) the five-seat
  wave table in squash order with lags; (5) first-try as a bounded negative; (6) findings;
  (7) ranked conclusion, winner first; (8) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, output recorded below; (9) READY line naming branch
  and content sha in the follow-up commit.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per timestamp, LANDED
  sha `e051b57` and the wave window; READY->LANDED published as band + relayed point, each
  labelled; first-try stated as a bounded negative; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with a named first step; `git status` shows this
  one studies file as the only path this row adds (pre-existing `opencode.json` excluded);
  full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git16's fill13 row `t_2612122205123b52c8` — filed 22:05:12Z, its payload frozen at
23:32:08Z, SEEN+READY relayed in todo at 23:48:19Z, squashed at 23:55:32Z and flipped done
at 23:59:41Z, the first of the five flips that zeroed five seats inside 26 s — carried a
448-line audit of the wave-230 landing as its whole payload. This audit asks: which chain
legs are repo-provable for that row, how wide is its READY->LANDED band and what does the
brief's relayed READY point add, was it first-try, where does it sit in the wave-239 drain,
and what should the fleet do first so the next wave is measured honestly?

The stamps force: the squash names the row in its subject and is an ancestor of HEAD, so
pairing is git-provable (F1); the push path's code shows the SEEN pytest line and the
`READY <branch> <tip sha12>` note were posted, but `notes_of` still drops the note `at`, so
that point survives only as this brief's relay (F2); the brief's todo sha `6f1bdcf7034d`
does not resolve in this clone, so no object here can close the band (F3); the relayed
done second makes squash->done a point, 249 s (F4); the row is first-try-in-evidence —
exactly one commit across all refs names it (F5). The one rule that decides what to do
first: **the readiness half belongs on the board, not on the branch — so keep the note's
`at` and the audit trail never needs a branch to survive.**

## Answer in its own terms

Leg by leg: the claim, BURST-404, BRIEF-MIRROR and AGENT-PULSE seconds are NIC (board
outside the clone; `notes_of` drops the event `at` even when a note is kept —
`burst/supervisor.py:102-106`). The SEEN and READY halves are posted by the push path —
`SEEN: pytest on the branch: <tail line> (agent <n> s, model <m>)` and
`READY <branch> <sha12 of git rev-parse HEAD>` (`burst/supervisor.py:537-538`) — so the
brief's "SEEN+READY in todo 23:48:19Z" relay is the hub-side trace of exactly those two
notes; in-clone their seconds stay B. READY->LANDED has two honest forms here: the
brief-point, 23:59:41Z - 23:48:19Z = 682 s (433 s READY->squash + 249 s squash->done), and
the in-clone band [249 s, 1653 s]: the floor is squash->done as a point on M+B clocks; the
ceiling is done minus the payload freeze, because a READY cannot precede final content.
First-try: yes in the bounded sense — one commit names the row, one commit touches the
slug, and no FIX is relayed in this brief; with the branch gone, "no FIX round" is
first-try-in-evidence, never a hub-side PASS.

## Evidence table — subject row t_2612122205123b52c8

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | Stand-down for this slug | absent; `grep -c wave239` -> 0; `git log --all -- <slug>` -> 0 before this row | M | no row landed this file first; this row writes it | whether a sibling wave-239 study lands later |
| E1 | Subject row id + filed second | `t_2612122205123b52c8`, filed 2026-12-12T22:05:12Z | D | row-id decode (YYMMDDHHMMSS UTC) | the hub's own filed second (NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | NIC | NIC | board events are outside the clone (`.gitignore:8`) and `notes_of` drops the event `at` | any hub-side second for this row |
| E3 | SEEN note | posted by the push path with the branch's pytest tail line, agent seconds, model | M (code) | the SEEN note exists hub-side in that form, `burst/supervisor.py:537` | its second and text for this row (NIC); brief relays its instant as B |
| E4 | READY note: at / by / sha | at = 23:48:19Z (brief relay, "in todo"); by = push path (code); sha = `6f1bdcf7034d` (brief), which does not resolve here (`git cat-file -t` -> fatal); in-file READY line of the payload names content sha `3f642ea` (text read, resolution unmeasured) | B + M (code/blob) | the row reached READY before its squash; code form is `READY <branch> <tip sha12>` (`:538`) | the push second in-clone, the tip sha pushed |
| E5 | Payload session freeze | 2026-12-12T23:32:08Z, declared by the landed blob (line 30 of the payload) | P | content was final by then; READY cannot precede it | that the READY push happened then — it did not (E4) |
| E6 | READY->squash leg | 23:48:19Z -> 23:55:32Z = 433 s | D on B+M | the landed wait was under half a nominal 15-min pass | a point READY second in-clone |
| E7 | Land squash | `e051b57`, author == committer, 23:55:32Z, parent `2136e28`, +448 -0, 1 file | M | the payload landed as one squash naming the row id | the branch-tip sha or its committer clock (pruned) |
| E8 | LANDED note sha / at | sha = `e051b57` (the squash); at = 2026-12-12T23:59:41Z | M / B | pairing row -> commit (F1); hub flipped the row 249 s after the squash | the note's own `by` and note text (NIC) |
| E9 | READY->LANDED | brief-point 682 s; in-clone band [249 s, 1653 s] (floor squash->done; ceiling done - payload freeze) | D on B; D on P+M+B | published only as band + labelled relayed point | any single in-clone READY->LANDED point |
| E10 | First-try verdict | exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M / B | first-try-in-evidence, bounded negative | a hub-side PASS on FIX history |
| E11 | Payload blob identity | blob `9d52cd74` at `e051b57` == at HEAD freeze `515968e` | M | the text cited in this study is the landed text, unchanged | any edit on the pruned tip after the push (none exists in the clone) |
| E12 | Age decomposition | filed 22:05:12Z -> payload freeze 23:32:08Z = 5216 s; freeze -> READY (B) 971 s; READY -> squash 433 s; squash -> done 249 s; filed -> done total 6869 s | D on D+P+B+M | the row's life was mostly pre-freeze work; the landed tail (READY->done) is 682 s, 9.9% of its life | when the seat actually started within the pre-freeze leg |
| E13 | Wave position | 1st of the five flips; 1st of the five squashes (parent chain measured); probes 2026-12-13T00:06:24Z + 00:08:38Z OPEN=0 each (B) | M / B | lead of the queue that zeroed five seats in 26 s of flips | why the hub chose this order (no scheduler read) |
| E14 | Row branch survival | 0 refs for `burst/t_2612122205123b52c8` in this clone; `--all` grep still returns the squash | M | the branch is gone here; the squash is the surviving object | that the objects never existed — they may live in another clone |

## The wave-239 table (five subject rows, their squashes, their flips)

One row per zeroed seat, in squash order (first-parent parent chain, measured). Squash
stamps are M; done seconds are B (this brief); lag is D. "fill" is the batch label each
squash carries.

| Seat | Row | Batch | Squash (sha12) | Squash time (2026-12-12) | Hub done_at | Lag (s) | Note |
|---|---|---|---|---|---|---|---|
| git16 | `t_2612122205123b52c8` | fill13 | `e051b57` | 23:55:32Z | 23:59:41Z | 249 | this study's subject; SEEN+READY in todo 23:48:19Z (brief) |
| git19 | `t_2612122219327d87a3` | fill11 | `ff8bd8b` | 23:55:44Z | 23:59:48Z | 244 | child of `e051b57` |
| git12 | `t_261212220508345a88` | fill13 | `2dd8983` | 23:56:30Z | 23:59:54Z | 204 | |
| git43 | `t_261212225031b7424f` | fill1h | `cab6886` | 23:57:01Z | 2026-12-13T00:00:00Z | 179 | |
| git14 | `t_2612122219286877cc` | fill11 | `ba8c4b8` | 23:57:45Z | 2026-12-13T00:00:07Z | 142 | last flip; window closes |

Measured on the five: lag min 142, max 249, mean 203.6 s, range 107 s. The squashes span
133 s (mean gap 33.25 s); the flips span 26 s. Lag falls as queue position rises
(249, 244, 204, 179, 142 — strictly decreasing in squash order): the hub flipped the queue
faster than the lander squashed it, so later rows waited less — the same pass-arithmetic
shape the wave-230 table measured flat (lag range 10 s over thirteen), here compressed
into five.

## Findings

- **F1 (pairing is git-provable).** `e051b57`'s subject names the row id, its parent is the
  prior drain tip, and it is an ancestor of HEAD; the prompt's LANDED sha is this squash.
- **F2 (the readiness half is posted, then unreadable here).** The push path posts the SEEN
  pytest line and `READY <branch> <tip sha12>` (`burst/supervisor.py:537-538`), yet
  `notes_of` (`:102-106`) drops the event `at` its docstring promises — so this row's
  READY second survives in-clone only as the brief's "in todo 23:48:19Z" relay. Same cut
  the wave-230 study ranked first; still open at this freeze (code re-read this run, M).
- **F3 (the relayed sha does not resolve).** `git cat-file -t 6f1bdcf7034d` -> fatal: the
  todo sha the brief carries is not an object in this clone. Whatever it names (branch tip
  or content commit), it cannot be used here to close the READY leg — the band in E9 is
  the honest form.
- **F4 (squash->done is a point, 249 s).** M squash stamp minus B flip stamp. The five lags
  (142-249 s, mean 203.6 s) are one labelled pairing; no point READY->LANDED follows from
  them without E9's band.
- **F5 (first-try-in-evidence).** Exactly one commit in `--all` names the subject row and
  exactly one touches the slug; the brief relays no FIX. Bounded negative only (E10).
- **F6 (this audit audits an audit).** The subject payload is itself the wave-230 landing
  audit, whose own subject was a wave-216b audit: three levels of landing studied in
  sequence by one seat, each level's clocks kept on separate tiers (payload P seconds vs
  row B/M seconds) — the separation held again here (E5 vs E4/E8).

## Ranked conclusion (first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (the predecessor's
weights, kept so wave studies stay comparable). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|---|
| 1 | Keep the note `at` in `notes_of` — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E4: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point hub-side (682 s) and never needs a branch to survive. One comprehension line plus a red test. Ranked first in wave-230 too; still unfixed at this freeze, so the cut compounds. |
| 2 | Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash | 4 | 4 | 5 | **4.30** | F4: the flip side of every lag stays tier-B while the squash is M; stamping turns a B column into M+M for the whole wave (five lags here). It repairs a column, not the trail — hence rank 2. |
| 3 | Publish the drain pass cadence and alarm on a skip (log pass start + rows squashed; flag start-gaps past the measured ceiling) | 5 | 4 | 4 | **3.90** | E6: this row's READY->squash wait was 433 s — inside one nominal pass; without the cadence logged, "waited too long" alarms cannot tell a normal phase wait from a skip. |
| 4 | Carry a resolvable sha in the todo/READY relay (map branch tip -> squash sha at land time) | 4 | 3 | 5 | **3.70** | F3: the relayed `6f1bdcf7034d` resolves to nothing here, so the one sha the brief hands the auditor is unusable; a squash-sha stamp (rank 2) makes it resolvable by construction. |
| 5 | Gate the landed blob's in-file check record (no placeholder check lines in a landed file) | 4 | 3 | 3 | **3.40** | No placeholder fault observed for this subject (its payload's record was filled — wave-230 E16 re-measured it); ranked last because the gate is lander work and the discipline held unaided here. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` — the comprehension at
`burst/supervisor.py:104-105` drops the field the docstring at `:103` promises. Red test
first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the
`at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks
above the cadence log because the log prices a wait the audit can already bound (E9), while
the `at` field is the reason no READY point exists in-clone for any audited row — the fifth
consecutive wave study on this seat to report the same cut.

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`)
   asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (F2).
2. **Wire rule 1:** keep `at` in the comprehension; land it green.
3. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave
   freeze when a sibling study can quote READY->LANDED as an in-clone point, not a band.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5e brief — allocation, five done seconds, wave window, two recount probes, context rows, CHECK | 2026-12-13 | row `t_261213001116192723` brief | tool (60 d) | E4/E8/E13; wave table hub column; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-12 | `e051b5792249da86ff1d4be3667e08810f2a3579` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E8/E11; F1 |
| S3 | The landed payload itself, cited as text (freeze line 30; READY line 440) | 2026-12-12 | `studies/git16-wave230-landing-1212.md`, blob `9d52cd74` == HEAD | tool (60 d) | E5; F6 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-12 | `burst/supervisor.py:102-106, 537-538` (commit `d5cdeba`, 2026-12-12) | method (2 y) | E2/E3/E4; F2; rank 1 |
| S5 | Same-wave sibling squashes (parent chain + committer stamps) | 2026-12-12 | `ff8bd8b`, `2dd8983`, `cab6886`, `ba8c4b8` (`git log` this run) | tool (60 d) | wave table; F4 |
| S6 | Immediate predecessor wave study (same chain, one wave earlier) | 2026-12-12 | `studies/git38-wave238-landing-1212.md` (commit `b91100e`) | tool (60 d) | BEST/F6 context |
| S7 | Earlier same-seat fill study (method continuity) | 2026-12-11 | `studies/git16-fill7-landing-1212.md` (commit `2b656b1`, landed 2026-12-12 UTC) | tool (60 d) | method continuity |
| S8 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1 filed seconds |

Dated sources inside their class: S1-S8 = 8 sources (the freshness tool counts 10 dated
tokens across them, since S4 and S7 each carry a second date — see Check lines). Proven
math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; leg shares over disjoint legs of one row; min/max/mean over
one labelled pairing; flip span vs squash span over one wave.

## Risks and open questions

- **The done and READY seconds stay B.** A hub read could move the lag column; the squash
  stamps, blob identity, parent chain and code reads are M and do not move with it.
- **The brief-point 682 s is only as good as the relay.** E9 publishes the band alongside
  it precisely so no reader depends on the point alone.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip;
  here 0 refs exist. If the tip surfaces, E4 upgrades and the band tightens toward 249 s.
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of any commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave239-landing-1212.md (new, this file only)

## Check lines

Filled after the checks ran on this branch (checker sub-agent, this session); each
recorded number is the command's own output, measured 2026-12-13:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave239-landing-1212.md`
  -> 33 on the final file (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave239-landing-1212.md`
  -> exit 0, `dated=10 oldest=2026-12-10 reference=2026-12-13`, no STALE line.
- Commit scope: `git show --stat` per commit -> this one studies file only; the
  pre-existing unstaged `opencode.json` edit is excluded and never added.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 136.60s`
  (exit 0, checker sub-agent run this session).

## READY line

READY: branch `burst/t_261213001116192723`, sha `2c1ecad` = the content commit carrying
this file complete with its measured check record (the line and the sha it names are never
the same object, so this follow-up commit carries only this READY line; the brief CHECK
count above was re-measured on the final content, 33, rather than carried over). Only
`studies/git16-wave239-landing-1212.md` added by this row. The pre-existing unstaged
`opencode.json` harness edit is excluded.
