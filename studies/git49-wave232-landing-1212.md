# git49 wave232 landing: audited row t_2612121930428c9405 filed 19:30:42Z -> BURST-404 19:31:22Z -> worktree 19:31:42Z -> payload written after 19:58:34Z -> todo scan 22:25:40Z -> squash 8f1682c 22:25:41Z -> LANDED 22:28:28Z — the fast leg is 168 s (1 s lander + 167 s board flip), the row's real cost is a 2h54m pre-squash queue, and the landed payload still carries two unfilled X placeholders in its own CHECK output

Study date: 2026-12-12
Seat: git49 · This (fill5d, cycle232 replacements) row: `t_261212223321bf019b` ·
Audited row: `t_2612121930428c9405` (SL-GOAL fill19, cycle216 replacements, seat git49;
the row that wrote `studies/git49-wave216-landing-1212.md`) · Audited row's landed
sha: `8f1682c` (git-measured) · LANDED note: 2026-12-12T22:28:28Z (brief-relayed).
Slug: `git49-wave232-landing-1212` · File: `studies/git49-wave232-landing-1212.md`
FILES: this one file (new — the only path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured 2026-12-12T23:40:50Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit). It is not row work, is
left untouched, and is not staged or committed by this row — the same in-tree
precedent the seat's last cuts recorded (`studies/git44-wave216-landing-1212.md:13-22`
and `:515-520`, `studies/git44-wave206-landing-1212.md:12-19`,
`studies/git12-wave208-landing-1212.md` Scope note, quoted by the landed sibling
S7 below).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-12T23:40:50Z): `ls tools/` holds only `study_freshness_check.py`, and the
same absence is recorded in-tree at `tests/test_fill23_claim_to_land_1210.py:83-87` and
`tests/test_help_expansion_grounds_1210.py:110-113`. Per those precedents the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool
and the full suite; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_2612121930428c9405` (fill19, cycle216 replacements; the payload
  `studies/git49-wave216-landing-1212.md`): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), the READY->LANDED latency or an honest bound, first-try vs FIX rounds, the
  fast leg the brief names (todo at 22:25:40Z scan -> landed 22:28:28Z), its place in
  the 22:28Z landing wave, then >= 5 dated sources and a ranked fleet lesson (first =
  do first). Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table + LANDED sha; one file only in
  `git status`; READY note with branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The immediate predecessor is this row's own
  just-landed payload `studies/git49-wave216-landing-1212.md` (quoted in-tree, blob
  `d884efb8`): its two-clock method, tiered evidence table, squash three-way test,
  bracketed-latency rule and scored ranked lessons are reused cell for cell; the
  landed sibling `studies/git44-wave216-landing-1212.md` (payload of this wave's 5th
  squash, row t_2612121930330afdc2) supplies the sha/READY-note/follow-up-commit and
  `opencode.json` scope conventions. What is new here and owned by this file:
  (1) a BURST-404-recovered row audited for the first cut in this seat's series — the
  404 -> worktree leg is quoted by the payload (its own reflog) because the branch is
  pruned, so the 20 s gap is P, not a live re-read; (2) the fast leg is timed across
  B -> M -> B clocks for the first time (todo scan -> squash -> LANDED note), which
  splits it into a 1 s lander leg and a 167 s board-flip leg; (3) the batch is 5 deep,
  so its flip-lag band (163-209 s) and squash/note rates can be held against both
  prior waves' divergence ratios (2.91x at depth 15, 1.53x at depth 10); (4) a landed
  payload is graded against its own done-when for the first time in the series: its
  CHECK section carries two literal `X` placeholders; (5) this row's own pickup is
  reflog-measured (2026-12-12T23:02:42Z), turning the refill leg into a measured
  queue number.
- **DATA:** measured 2026-12-12 in this clone before this edit, at HEAD == origin/main
  `f27405c` (committer 2026-12-12T22:56:21Z). Git: landing squash `8f1682c` (author ==
  committer = landing bot, both 22:25:41Z; parent `ba2021b` git26's squash 22:25:33Z;
  1 file `studies/git49-wave216-landing-1212.md` +148; blob `d884efb8` == blob at HEAD;
  `git diff 8f1682c HEAD` on that file = 0 lines; `git merge-base --is-ancestor 8f1682c
  HEAD` exit 0). Batch replay: 5 consecutive first-parent squashes 22:25:33Z-22:26:07Z
  (git26, git49, git24, git48, git44). Absences measured this run: `git for-each-ref`
  grep for `t_2612121930428c9405` = 0 hits; the fleet repo's
  `.git/logs/refs/heads/burst/` holds 10 reflogs, all live rows, the audited row's
  absent; `burst_out/` absent (git23 measured 4 transcripts at 22:25:49Z, S10);
  `.superleader/board.db` 0 rows; `git fsck` 0 dangling. Payload quotes (P): leader
  probe 19:27:43Z (OPEN=0 each of nineteen seats, landed >=948 cycle216), this row's
  worktree branch created 19:31:42Z (reflog), wall-clock freeze 19:58:34Z read before
  its first edit. Brief relays (B): BURST-404 origin 19:31:22Z; todo at 22:25:40Z
  scan; done 22:28:28Z; leader probes 22:28:43Z + 22:30:57Z identical OPEN=0;
  scoped landed >=1002 cycle232. This row: filed 22:33:21Z (D), worktree created
  23:02:42Z (R, `.git/worktrees/t_261212223321bf019b/logs/HEAD` epoch 1797116562).
  Code read this run: `burst/supervisor.py:102-106,109-135,465-480,526-541,575-627`,
  `superleader/ready_note.py`, `superleader/land_gate.py`.
- **PLAN:** (1) stand-down probe before the first body line (done below);
  (2) evidence table E1-E14 with a provenance tier per cell and n/p named, never
  filled; (3) derived intervals and the age decomposition from the two clocks;
  (4) the fast leg split: todo scan -> squash (1 s) -> LANDED note (167 s);
  (5) the 22:25Z batch table with squash gaps, note gaps, lag band and rates;
  (6) findings F1-F6; (7) sources S1-S11 with age classes; (8) score the ranked
  lessons; (9) the checker sub-agent runs the brief CHECK, the freshness tool and the
  full suite; (10) a follow-up commit carries the measured CHECK numbers and the
  READY note, which names the previous commit's sha so the line and the sha are never
  the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table carries
  the audited row id, the LANDED sha `8f1682c` and a tier per cell with claim/SEEN/
  READY instants published as n/p; READY->LANDED ships as the bound [167 s, 8994 s]
  with both clocks named and never a fake point; first-try is a bounded negative
  (1 landing squash names the row, no FIX relayed); the fast leg is split 1 s + 167 s
  with the measured 1 s gap stated as measured-even-if-unexplained; the batch table
  carries both spans, both gap series and the lag band; >= 5 dated sources (11
  carried) inside their age classes; the ranked conclusion has a scored winner and a
  first executable step; the brief CHECK count is recorded verbatim (>= 5) on the
  READY line with the freshness exit and the suite's last line.

## Stand-down (Done-when 0, measured 2026-12-12T23:40:50Z, before the first body line)

`test -e studies/git49-wave232-landing-1212.md` -> absent;
`git log --all --oneline -- studies/git49-wave232-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.
(Other seats' wave232 studies may land while this row works; this probe is stated at
its instant and is not re-measured later.)

## Question

Seat git49's row `t_2612121930428c9405` — the fill19 payload
`studies/git49-wave216-landing-1212.md` — was flipped done on the hub at
2026-12-12T22:28:28Z inside the burst lander's 22:25Z wave, after a BURST-404 at
19:31:22Z and a todo-side flip at 22:25:40Z. What was its note chain, how long did
READY->LANDED take (or what bound holds), was it first-try, how fast was the fast leg
the brief names, and what does the wave say about the lander?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
squash-equivalent and blob-identical (F1). READY->LANDED is n/p and ships as the
bound **[167 s, 8994 s]** — the `notes_of` censor plus three absences (branch ref,
branch reflog, transcripts) leave no sha to read (F5). First-try is a bounded
negative: one squash names the row and no FIX is relayed (F5). The fast leg is
**168 s**, of which the lander's share is **1 s** and the board flip+note is 167 s
(F3). The row's real cost is a 2h54m pre-squash queue: dispatch collapsed to 60 s
where the predecessor cut needed 7889 s (F4). The batch is 5 deep and its flush queue
does not build — lag band 163-209 s against wave 2's rising 178-221 s (F6). The
payload that landed still carries two unfilled `X` placeholders in its own CHECK
output (F7).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill5d brief `t_261212223321bf019b` — the
  five-seat allocation for the 22:28Z landing wave (git24, git26, git44, git48,
  git49), the BURST-404 origin 19:31:22Z and the todo 22:25:40Z scan for the
  audited row, the five `done_at` seconds 22:28:23Z-22:28:36Z, leader probes
  2026-12-12T22:28:43Z and 2026-12-12T22:30:57Z identical (OPEN=0 for each of the
  five seats), scoped landed >= 1002 cycle232, and the common-audit ask.
- Repo freeze (tier M): this worktree HEAD == origin/main tip `f27405c`, committer
  2026-12-12T22:56:21Z; the audited row's squash `8f1682c` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T23:40:50Z (`date -u`, read this session
  before the first edit to this file).
- Audited row's own clocks: filed 2026-12-12T19:30:42Z (tier D); BURST-404 note
  19:31:22Z (tier B); worktree branch created 19:31:42Z (tier P, payload-quoted
  reflog); payload wall-clock freeze 19:58:34Z, read before its first edit (tier P);
  squash 22:25:41Z (tier M); todo-side flip 22:25:40Z (tier B); LANDED note
  22:28:28Z (tier B).
- This row's own clocks: filed 22:33:21Z (tier D); worktree created 23:02:42Z
  (tier R, reflog epoch 1797116562); probes 22:28:43Z + 22:30:57Z (tier B).
- Lander clock convention: every landing squash in this wave carries a `-05:00`
  local stamp; it is converted to UTC once here and never repeated per cell.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/
`merge-base`/blob ids/`stat`/`diff`/`fsck`/`for-each-ref`). **R** = reflog-measured
(a local worktree reflog entry; folded under M, named where it is the only source of
an instant). **B** = brief-relayed hub clock (no live board read is claimed this run;
`.superleader/` holds no board rows measured this session, so every hub instant is B
or n/p). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_2612121930428c9405 (2026-12-12, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 19:30:42Z (row-id digits `261212193042`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Leader probe quoted by the payload | 19:27:43Z, OPEN=0 for each of nineteen seats, landed >= 948 cycle216 | P | the fill19 wave was filed against a zero-seat probe 2m59s before the row itself | the probe's own freshness (the flush tail) |
| E3 | BURST-404 note | 19:31:22Z; template `BURST git49: the brief ... is not readable by this seat (HTTP 404); the row waits until its brief_rel names a brief the seat can read` | B + M | the row waited 40 s after filing on the brief-artifact mirror; no worktree and no agent turn followed it (`burst/supervisor.py:470-477`, BRIEF-FIRST `:758-762`) | the claim note's own second; which mirror path was missing |
| E4 | Worktree / branch `burst/t_2612121930428c9405` created from origin/main | 19:31:42Z — 20 s after E3 | P | the brief became readable and the seat opened its worktree 20 s after the 404 | re-live this run: the branch ref, its reflog and `burst_out/` are all absent (E14), so E4 is quoted, not re-measured |
| E5 | SEEN + READY notes | n/p; templates measured: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` and `READY <branch> <sha12>` (`burst/supervisor.py:536-538`), posted on green in that order | M + n/p | the chain's carrier exists, is machine-written and carries the pytest tail, agent seconds, model and the kept tip's sha12 | both notes' instants, this row's pytest tail, model and READY sha — hub-side, and `notes_of` drops the event `at` (`:102-106`) |
| E6 | Payload written | first edit after 19:58:34Z (the payload's own wall-clock freeze, "read this session, before the first edit to this file") | P | the seat's work was done and on disk 26m52s+ after its worktree opened | the READY push second; the agent turn's length |
| E7 | Landed squash | `8f1682c`, author == committer = landing bot, both 22:25:41Z; parent `ba2021b` (git26's squash, 22:25:33Z); 1 file `studies/git49-wave216-landing-1212.md` +148; blob `d884efb8` | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-amend bytes; the branch tip sha the READY note named |
| E8 | Squash equivalence | blob at `8f1682c:studies/...` == blob at HEAD (`d884efb8`); `git diff 8f1682c HEAD` on that file = 0 lines; `git merge-base --is-ancestor 8f1682c HEAD` exit 0 | M | the lander squashed exactly the pushed tip and nothing was lost after landing | equality against the seat's READY-time bytes |
| E9 | Todo-side flip | 22:25:40Z — 1 s before the squash | B | the row was re-exposed on the todo side immediately before the lander took it | which writer flipped it and why (no RELEASE/RE-DISPATCH writer exists in `burst/` or `superleader/`, measured) |
| E10 | LANDED note | sha `8f1682c` (the squash; a LANDED note is `LANDED <branch> <sha>`, `superleader/ready_note.py:110,122-128`), at 22:28:28Z | B (+M sha) | the row left the seat at this instant and the note names this squash | any hub note second beyond the relayed `done_at` |
| E11 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --grep`); this brief relays no FIX; the 404 wait and the todo flip are not FIX rounds (`burst/supervisor.py:109-120`) | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E12 | Batch position | 2nd of 5 squashes (22:25:33Z-22:26:07Z); git26, git49, git24, git48, git44 | M + B | both clocks agree the wave is exactly these five seats | pool speed: squash gaps are queue cadence, not seat effort |
| E13 | READY -> LANDED | n/p as a point; bound **[167 s, 8994 s]** | M + B + P | the floor is the measured flip leg (E10 - E7); the ceiling is E6's pre-first-edit floor -> E10 | the READY second itself: the censor (E5) plus the pruned branch leaves no sha |
| E14 | Absences measured this run | `git for-each-ref` grep `t_2612121930428c9405` = 0 hits; fleet repo `.git/logs/refs/heads/burst/` holds 10 reflogs, all live rows, the audited row's absent; `burst_out/` absent (git23 measured 4 transcripts at 22:25:49Z — `studies/git23-wave222-landing-1212.md:241,310`); `.superleader/` board rows 0; `git fsck --no-progress` 0 dangling | M | the readiness half of the chain cannot be re-read from git in this clone | any hub-side note the mirror never carried |
| E15 | The landed payload's own CHECK | lines 137-138 of blob `d884efb8` carry literal `**X**` and `dated=X` where the done-when required numbers | M | a study payload landed with its own CHECK output unfilled | whether the seat ever ran the checks (no transcript survives to say) |
| E16 | Refill leg (this row) | probes 22:28:43Z + 22:30:57Z (B) -> filed 22:33:21Z (D) -> worktree created 23:02:42Z (R): pickup 29m21s after filing | B + D + R | the fill5d wave was filed on the zero-seat probes and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 19:30:42Z (E1) -> claim attempt <= 19:31:22Z -> BURST-404
19:31:22Z (E3) -> [BRIEF-MIRROR or AGENT-PULSE note: n/p, not relayed] -> worktree
19:31:42Z (E4) -> SEEN + READY notes: instants n/p (E5) -> payload written after
19:58:34Z (E6) -> todo-side flip 22:25:40Z (E9) -> squash 8f1682c 22:25:41Z (E7) ->
LANDED note 22:28:28Z (E10). The hub legs (claim, BRIEF-MIRROR/AGENT-PULSE, SEEN,
READY post, todo-flip post, LANDED post) are board-side and absent from this clone;
the git legs are complete and are the only clocks subtracted below.

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| dispatch: filed -> worktree created | 19:30:42Z -> 19:31:42Z | **60** | 0.6% | D + P |
| — of which the 404 wait: filed -> BURST-404 note | 19:30:42Z -> 19:31:22Z | 40 | 0.4% | D + B |
| — of which the mirror leg: 404 -> worktree | 19:31:22Z -> 19:31:42Z | 20 | 0.2% | B + P |
| work: worktree -> READY push | 19:31:42Z -> (n/p) | **>= 1612** (26m52s floor from E6) | >= 15.1% | P |
| queue: READY push -> squash | (n/p) -> 22:25:41Z | **<= 8827** | <= 82.8% | derived bound |
| pre-squash block: worktree -> squash | 19:31:42Z -> 22:25:41Z | **10439** (2h53m59s) | 97.9% | P + M |
| flip: squash -> LANDED note | 22:25:41Z -> 22:28:28Z | **167** (2m47s) | 1.6% | M + B |
| total: filed -> LANDED note | 19:30:42Z -> 22:28:28Z | **10666** (2h57m46s) | 100% | D + B |

**The fast leg the brief names (E9 -> E10, two clocks):** todo-side flip 22:25:40Z ->
LANDED note 22:28:28Z = **168 s (2m48s)**, split by the git clock into
**1 s (0.6%) lander** (22:25:40Z -> 22:25:41Z squash) and **167 s (99.4%) board
flip+note** (22:25:41Z -> 22:28:28Z). The 1 s gap is measured; its cause is n/p in
this clone — no writer of a todo-side flip exists in `burst/` or `superleader/`
(grep measured), so the ordering "scan, then squash" is stated, not explained.

READY->LANDED (E13): the floor 167 s is the flip leg because the READY post precedes
the squash by the push path (`burst/supervisor.py:536-538` then `:176`); the ceiling
8994 s is E10 - E6 (22:28:28Z - 19:58:34Z), because the READY post cannot precede the
payload it certifies. A point value does not exist here and is not invented.

## Wave table — the 22:25Z landing batch replayed from `main` (git-measured) joined to this brief's relayed `done_at`

| Pos | Seat | Row (fill) | Squash | Squash UTC | `done_at` (B) | Lag s | Row age s (D->B) |
|---|---|---|---|---|---|---:|---:|
| 1 | git26 | `t_261212184914dc27ee` (fill7) | `ba2021b` | 22:25:33Z | 22:28:23Z | 170 | 13149 |
| **2** | **git49 (audited)** | **`t_2612121930428c9405` (fill19)** | **`8f1682c`** | **22:25:41Z** | **22:28:28Z** | **167** | **10666** |
| 3 | git24 | `t_2612121930145dd6d0` (fill19) | `1d31a34` | 22:25:48Z | 22:28:31Z | 163 | 10697 |
| 4 | git48 | `t_26121219304076d931` (fill19) | `28cc55d` | 22:25:59Z | 22:28:34Z | 175 | 10620 |
| 5 | git44 | `t_2612121930330afdc2` (fill19) | `d419ab7` | 22:26:07Z | 22:28:36Z | 209 | 10683 |

Derived batch numbers (all stdlib, this run): squash span **34 s** (22:25:33Z-22:26:07Z),
gaps `[8, 7, 11, 8]` (median 7.5, mean 8.5 s per squash); note span **13 s**
(22:28:23Z-22:28:36Z), gaps `[5, 3, 3, 2]` (mean 3.25 s per note); flip lag **min 163,
median 170, mean 176.8, max 209 s, not monotone** (`170, 167, 163, 175, 209`). Note
rate 3.25 s against squash rate 8.5 s — a **0.38x** ratio, the queue draining rather
than building, against wave 2's building 2.91x at depth 15 and wave 1's flat 1.53x at
depth 10 (both replayed in `studies/git44-wave216-landing-1212.md:243-253`). The four
fill19 ages cluster at 10620-10697 s (spread 77 s, mean 10666.5); the fill7 row git26
carries 13149 s from an 18:49:14Z filing — filing time, not seat effort, sets the age.

## Findings

**F1 — Identity and squash equivalence are measured three ways (E7/E8).** The landed
sha `8f1682c` is on `main` and an ancestor of HEAD (`git merge-base --is-ancestor
8f1682c HEAD` exits 0; HEAD == origin/main `f27405c` at this freeze). It is a squash,
not a merge: its parent is the batch's previous squash `ba2021b`, so the audited row's
branch is reachable only through the lander's rewrite. The decisive cell is the blob:
`8f1682c:studies/git49-wave216-landing-1212.md` and `HEAD:studies/...` are the same
object `d884efb8`, and `git diff 8f1682c HEAD` on the file is 0 lines, so what landed
is byte-for-byte what the push carried. The landed payload re-verifies against its own
claims at this freeze (E15 is the exception, graded in F7).

**F2 — The BURST-404 is a wait, not a failure, and it cost 40 s of dispatch (E3/E4).**
The only 404 the burst seat catches is the brief read:
`burst/supervisor.py:470-477` notes "the row waits until its brief_rel names a brief
the seat can read" and returns `nobrief`, and BRIEF-FIRST (`:758-762`) guarantees no
worktree and no agent turn on that path. The payload's own reflog quote puts the
worktree at 19:31:42Z, 20 s after the 404 note — the mirror healed without a FIX,
without a RELEASE and without a new row. Dispatch is therefore bounded at 60 s from
filing to worktree, and the row id bounds the first claim attempt to <= 40 s after
filing.

**F3 — The fast leg is 168 s and the lander's share of it is 1 s (E9/E7/E10).** The
todo-side flip at 22:25:40Z precedes the squash at 22:25:41Z by one second, and the
board's flip+note takes the remaining 167 s. A recovery that looks like "a stalled row
landed in under three minutes" is, on the git clock, an instantaneous squash of an
already-pushed tip plus the standing board-flush delay. Any plan that treats the
~2h57m row age as seat work is reading the wrong leg.

**F4 — Dispatch is fixed; the queue is the whole cost (intervals table).** Against the
predecessor cut for this seat (`studies/git49-wave216-landing-1212.md` lines 60-63:
filing 17:01:04Z, dispatch 7889 s = 91.8%, queue 1002 s, flip 221 s, age 8596 s): the
dispatch leg collapsed 132x (7889 s -> 60 s, 91.8% -> 0.6%), the flip leg shrank
221 s -> 167 s, the age grew 24% (8596 s -> 10666 s), and the pre-squash block is now
97.9% of the age with the queue leg at <= 8827 s, at least 8.8x its predecessor. The
seat did its work inside 26m52s+; the row then waited 2h29m or more for the lander.
The next improvement belongs in the READY->squash queue, not in dispatch and not in
the seat.

**F5 — READY->LANDED is n/p and ships as [167 s, 8994 s]; first-try is a bounded
negative (E5/E13/E14/E11).** The censor is measured, not assumed: `notes_of` keeps
only `by` and `note` and drops the event's `at` (`burst/supervisor.py:102-106`), the
board holds no rows in this clone, and the three refs that could carry a READY sha —
the branch ref, its reflog, the transcript directory `burst_out/` — are all absent
this run (E14; git23 measured the transcripts present at 22:25:49Z and they are gone
now). The upper bound is anchored to the payload's own pre-first-edit wall-clock freeze
(E6). Landing: exactly one squash in `--all` names the row and no FIX is relayed, so
first-try holds in the bounded sense; the 404 wait and the todo flip are not FIX rounds
(`burst/supervisor.py:109-120`).

**F6 — The 22:25Z batch is 5 deep and its flush queue does not build (wave table).**
Its lag band (163-209 s, mean 176.8, not monotone) sits below wave 2's rising band
(178-221 s, mean 194.9, the build a 2.91x note/squash rate produces) and overlaps wave
1's flat band (169-190 s, mean 181.8, 1.53x). The mechanism the ratios name is queue
depth, not lander speed: at depth 5 with notes posting faster than squashes (0.38x)
the queue drains and the lag stays flat. This batch's 209 s outlier is its last flip,
the same tail position that carried wave 2's 221 s maximum.

**F7 — The landed payload fails its own done-when, and the land path did not catch it
(E15).** Lines 137-138 of the landed blob read `-> **X** (>= 5, Done-when 1)` and
`dated=X` — the CHECK output the row's own Done-when 1 and 3 required, shipped
unfilled through the SEEN/READY notes and the land gate to `main`. Nothing in the
push or land path re-reads a study payload's CHECK section (measured: `burst/` and
`superleader/` parse the READY's branch and sha, never the file's own numbers). The
fix is a check, not a sentence: a land-side pre-check that fails red on an unfilled
placeholder, green when the numbers are present.

## Sources (dated; reference date 2026-12-12)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
arithmetic flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5d brief: five-seat allocation, BURST-404 origin 19:31:22Z, todo 22:25:40Z scan, done 22:28:28Z, probes 22:28:43Z + 22:30:57Z (OPEN=0 each), landed >= 1002 cycle232 | 2026-12-12 | data (0d) | E3, E9, E10, E16; the wave table's hub column |
| S2 | Landing squash `8f1682c` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff` this clone) | 2026-12-12T22:25:41Z | tool/git (0d) | E7, E8; F1, F3, F4 |
| S3 | Batch replay `git log --first-parent 3a45066..HEAD` — the five squashes, their parents and clocks | 2026-12-12 | tool/git (0d) | E12; wave table; F6 |
| S4 | The audited row's landed payload `studies/git49-wave216-landing-1212.md` (blob `d884efb8`, landed by `8f1682c`): its row header, the 19:27:43Z probe it quotes, its 19:31:42Z reflog branch creation, its 19:58:34Z pre-edit freeze, its dispatch 7889 s / queue 1002 s / flip 221 s predecessor numbers | 2026-12-12 | tool (0d, quoting P values) | E2, E4, E6; F2, F4, F5 |
| S5 | `studies/git44-wave216-landing-1212.md` (landed sibling, payload of this batch's 5th squash `d419ab7`): the wave-1/wave-2 replay bands and ratios, the sha/READY-note/follow-up-commit convention, the `opencode.json` scope precedent, its 22:25:49Z transcript measurement | 2026-12-12 | tool (0d) | wave-table comparison; F6, F7; conventions |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:109-135` (FIX/RELEASE/RE-DISPATCH vocabulary), `:465-480` (worktree after brief read), `:526-541` (SEEN/READY templates), `:758-762` (BRIEF-FIRST no-worktree) | 2026-12-12 | method (0d) | E3, E5; F2, F5, F7 |
| S7 | `superleader/ready_note.py:98-99,110,122-128` — a LANDED note is `LANDED <branch> <sha>` | 2026-12-12 | method (0d) | E10 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-10 | method (2y) | E1; row ages |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes the CHECK is graded by | 2026-12-12 | tool (0d) | CHECK |
| S10 | Absence measurements this run: `git for-each-ref` 0 hits for the row; fleet repo `.git/logs/refs/heads/burst/` = 10 reflogs, all live rows; `burst_out/` absent; `.superleader/` 0 board rows; `git fsck` 0 dangling | 2026-12-12 | tool (0d) | E14; F5 |
| S11 | This worktree's reflog `.git/worktrees/t_261212223321bf019b/logs/HEAD` (epoch 1797116562 = 23:02:42Z) — this row's own pickup | 2026-12-12 | tool/git (0d) | E16 |

Dated tally: S1-S11 = 11 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven arithmetic (duration, span, gap,
mean, share, ratio on the dated clocks above) is flagged and excluded. No instant
above is invented: the claim note, the BRIEF-MIRROR/AGENT-PULSE note, the SEEN and
READY posts, the todo-flip post and any hub second beyond the relayed `done_at` are
n/p and never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from this seat's series for comparability: comparability (compares
like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **When a landing wave zeroes a seat whose last row is READY-but-unlanded, recover by re-exposing the row and letting the lander take the existing tip — never re-file a study for a payload already on a branch.** Measured: todo flip 22:25:40Z -> squash 22:25:41Z = 1 s of lander time (F3); the four sibling seats of this batch recovered on the same wave with no new agent turn (F6). | 5 | 5 | 5 | **5.00** |
| 2 | **Read seat freeness from the squash cluster, not the hub done column.** Measured: the 22:28:43Z and 22:30:57Z probes read OPEN=0 for each of the five seats 15 s-2m29 s after those seats' `done_at`, and this fill5d wave was filed on that reading — the same mid-flush probe failure the predecessor cut ranked #1, one cycle later (its F1; here E16 and the wave table). | 5 | 5 | 4 | **4.70** |
| 3 | **Fail the land path red on an unfilled placeholder in a study payload's own CHECK output.** Measured: the landed blob ships `-> **X**` and `dated=X` in the CHECK its own done-when required (F7); nothing in `burst/` or `superleader/` parses a payload's numbers today. | 4 | 4 | 5 | **4.30** |
| 4 | **Put the next improvement in the READY->squash queue; dispatch and the seat are already fast.** Measured: dispatch 7889 s -> 60 s and the seat's work inside 26m52s+, while the queue leg is >= 8.8x its predecessor and 97.9% of the row age is pre-squash (F4); the flip leg itself is 167 s and flat at batch depth 5 (F6). | 4 | 4 | 4 | **4.00** |
| 5 (REJECTED) | **File a fresh study row for every seat a landing wave zeroes, always.** Refuted by F3/F6: the audited payload was already complete on its branch; a fresh row would add a ~2h57m age for bytes that existed, and the measured recovery is re-exposure (rule 1). | 2 | 2 | 2 | **2.20** |

**Winner: rule 1 (5.00).** DO THIS FIRST: a leader or engine-side recovery for a
READY-but-unlanded row re-exposes it (a todo-side flip or a release that the seat does
not need to answer, since the tip already exists) and lets the lander's next wave take
the existing branch — one row, no new study, one second of lander work. Rule 2 is the
same row's second half: the zero-seat probe reads the squash cluster. Rule 3 is a
check-building row (a red test on a synthetic payload carrying a placeholder, then the
land-side pre-check), not a study-row edit. Rule 4 needs no code in this row at all.

## Risks / what would refute this study

- If a hub export or a later brief publishes this row's claim, BRIEF-MIRROR, SEEN or
  READY post instants, the [167 s, 8994 s] bound collapses to a point, the work/queue
  split of the 10439 s pre-squash block becomes exact, and F4's ">= 8.8x" could move;
  the 60 s dispatch and the 20 s mirror leg stand either way.
- If the 22:25:40Z todo-side flip was a lead RELEASE or RE-DISPATCH rather than a scan,
  the fast leg's causality changes (a send-back the seat never answered, because the
  lander took the tip 1 s later) but the 168 s measurement stands; the writer of that
  note is not in this clone and is not named.
- If the lander's `-05:00` stamp is a fixed offset applied at commit creation rather
  than its local zone, the batch's 34 s and 13 s spans become constant shifts; the
  per-row flip lags are differences of the two clocks and are unaffected, and F3's 1 s
  lander leg would become a 0-or-offset cell rather than a measured one.
- If the audited row's pruned branch is recovered from a reflog or a second clone, E4's
  19:31:42Z and the payload-quoted E6 become live re-reads, and E5's READY sha may
  resolve, turning F5's bracket into a point.
- If a sibling row lands this slug first (stand-down), this file is the stand-down
  loser and writes nothing more; measured absent at 2026-12-12T23:40:50Z at build
  start and stated once there.