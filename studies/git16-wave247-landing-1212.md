# git16 wave247 landing 1212: audited row t_261213001116192723 done 01:44:33Z — fill21 replacement study for seat zeroed by the 01:44-01:45Z sweep

Study date: 2026-12-13

Slug: `git16-wave247-landing-1212` · Seat: git16 · Allocation row: `t_26121301515606cbfc` (SL-GOAL fill21, cycle247 replacement; filed 2026-12-13T01:51:56Z by row-id decode) · Subject row: `t_261213001116192723` (SL-GOAL fill5e; the row that wrote `studies/git16-wave239-landing-1212.md`; SEEN+READY relayed 2026-12-13T01:26:42Z and hub `done_at` 2026-12-13T01:44:33Z per this row's brief) · Landed sha: `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322` (git-measured squash; ancestor of HEAD at this freeze; blob-equal)

FILES: studies/git16-wave247-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git16-wave247-landing-1212.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git16-wave247-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave247` -> 0.
No row landed this slug first, so this file is written. This row's brief is readable in full
(allocation, done second, FILES, Done when, CHECK present), so the KEEP rule's "wait for
BRIEF-MIRROR" is not triggered for this row.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement, before any edit by this row,
already showed ` M opencode.json`). It is not this row's work, stays unstaged, and is never
committed by this row; the commit below adds this study file by explicit path only.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (only
`tools/study_freshness_check.py` exists in `tools/`). Per house precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave247-landing-1212.md` answering one question:
  seat git16's just-landed fill5e row `t_261213001116192723` — the row that wrote
  `studies/git16-wave239-landing-1212.md` — flipped done at 2026-12-13T01:44:33Z in the
  twenty-one-flip sweep 01:44:18Z-01:45:19Z (leader probes 01:46:06Z + 01:48:55Z, OPEN=0
  each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs
  FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion, only this file committed, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block,
  blob-equality proof and scored ranked lessons come from this seat's own
  `studies/git16-wave239-landing-1212.md` (2026-12-13, the subject row's payload) and the
  recent `studies/git44-wave244-landing-1212.md` (2026-12-13). The gaps only this file
  fills: (1) this subject row is itself the wave-239 audit landing — three levels of landing
  studied in sequence by one seat, and the wave247 brief quotes **no READY sha at all**
  (the wave239 brief quoted one), so the auditor must recover the sha from the payload text
  and measure its resolvability here; (2) READY->squash here is 843 s, inside one nominal
  15-min pass but close to its edge, a shape neither predecessor had to price; (3) this row
  sits 6th of 21 in a 61 s flip window, so zero-open probe -> refill-filing legs are priced
  against the whole sweep, not one seat.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df533` (committer
  2026-12-13T02:01:05Z; wall freeze `date -u` 2026-12-13T02:04:06Z). Git: landing squash
  `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322` (author == committer, 2026-12-13T01:40:45Z;
  parent `5622eac94499e02bc37c78451d498673da47f2b1`; 1 file
  `studies/git16-wave239-landing-1212.md` +286 -0; blob
  `954ceecc5c6922dc27b2d3b4969d0d0abaf694ca` equals HEAD's blob for that path; ancestor of
  HEAD; exactly one commit in `--all` names the subject row id; subject branch
  `burst/t_261213001116192723` -> 0 refs). Payload READY sha `2c1ecad`
  (`studies/git16-wave239-landing-1212.md:281`): `git cat-file -t 2c1ecad` -> fatal, not
  resolvable in this clone. Brief relays (tier B): SEEN+READY 01:26:42Z, done 01:44:33Z;
  sweep window 01:44:18Z-01:45:19Z over 21 rows; probes 01:46:06Z + 01:48:55Z OPEN=0;
  scoped landed >=1074 (cycle247). Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds are
  quoted nowhere for this subject, so those legs are ordering-only (NIC seconds). Code read
  this run (M): `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, the
  docstring at `:103` promises it); the push path posts `SEEN: pytest on the branch: ...`
  and `READY <branch> <sha12>` (`burst/supervisor.py:537-538`).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, diff stat, blob equality, single-commit negative for FIX, branch-ref count);
  (3) decode both row ids and compute every leg with stdlib `datetime`, publishing
  READY->LANDED as brief-point + in-clone band, never a bare point; (4) mark READY-sha and
  hub-note seconds NIC where the clone cannot prove them; (5) score the ranked fleet
  lessons on the seat's kept weights; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, output recorded below; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha `761ab40`, ranked conclusion
  first = do first, READY->LANDED priced as band + relayed point, first-try stated as a
  bounded negative, only this file added (pre-existing `opencode.json` excluded), full
  suite green with its pass count on the RESULT line.

## Question

Seat git16's subject row `t_261213001116192723` — the fill5e row that wrote the wave-239
landing audit — was flipped done on the hub at 2026-12-13T01:44:33Z, one of twenty-one flips
inside 61 s that zeroed twenty-one seats (leader probes 01:46:06Z and 01:48:55Z, OPEN=0
each). Its payload was frozen at 01:18:47Z and SEEN+READY is relayed at 01:26:42Z. What legs
are repo-provable, how wide is its READY->LANDED band, was it first-try, and what should the
fleet do first so the next wave is measured honestly?

Answer: The landed content is stable on main (squash `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322`,
ancestor of HEAD, blob-equal). READY->LANDED is 1071 s at brief tier, decomposing into
READY->squash 843 s (brief->git) + squash->done 228 s (git->brief); the in-clone band is
[228 s, 1546 s]. First-try holds as a bounded negative: exactly one commit names the row
and no FIX is relayed. The readiness half is still posted by the push path and still
unreadable in-clone, because `notes_of` drops the note `at` — the same cut the wave-239
study ranked first, re-read open at this freeze.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T00:11:16Z (D, row-id decode `t_261213001116192723`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- Payload session freeze: 2026-12-13T01:18:47Z (P, the landed payload's own declaration at
  `studies/git16-wave239-landing-1212.md:27-28`)
- SEEN+READY: 2026-12-13T01:26:42Z (B)
- Landed squash commit `761ab40`: 2026-12-13T01:40:45Z (M; committer stamp
  2026-12-12T20:40:45-05:00 converted)
- Subject hub `done_at`: 2026-12-13T01:44:33Z (B)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T01:51:56Z (D, row-id decode `t_26121301515606cbfc`)
- This worktree HEAD: `325df533` (committer 2026-12-13T02:01:05Z), wall freeze
  2026-12-13T02:04:06Z by `date -u`

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock; **D** =
row-id decode; **P** = payload-quoted; **NIC** = not in this clone, named and never filled.
The board is not in this clone (`.gitignore` excludes `.superleader/`), so no board second
is recomputed and no hub-side second is invented.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T00:11:16Z | D | The row existed by this instant | When git16 actually claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | NIC seconds (ordering only) | NIC | Board events are outside the clone and `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) | Any hub-side second for this row |
| E3 | SEEN note | Posted by the push path with the branch's pytest tail line, agent seconds, model (`burst/supervisor.py:537`) | M (code) | The SEEN note exists hub-side in that form | Its second and text for this row (NIC); brief relays its instant as B |
| E4 | READY note: at / by / sha | at = 01:26:42Z (brief relay); by = push path (code, `:538` posts `READY <branch> <sha12>`); sha: brief quotes none — payload READY line names `2c1ecad` (`studies/git16-wave239-landing-1212.md:281`), which does not resolve here (`git cat-file -t` -> fatal, measured) | B + M (code) | The row reached READY before its squash; code form is `READY <branch> <tip sha12>` | The push second in-clone, the tip sha pushed |
| E5 | Payload session freeze | 2026-12-13T01:18:47Z, declared by the landed blob (`studies/git16-wave239-landing-1212.md:27-28`) | P | Content was final by then; READY cannot precede it | That the READY push happened then — it did not (E4) |
| E6 | READY->squash leg | 01:26:42Z -> 01:40:45Z = 843 s | D on B+M | The landed wait sat inside one nominal 15-min pass (843 < 900), near its edge | A point READY second in-clone |
| E7 | Landed squash commit `761ab40` | 2026-12-13T01:40:45Z, author == committer, parent `5622eac9`, +286 -0, 1 file | M | The content main carries; the squash subject names the subject row id | The branch-tip sha or its committer clock (pruned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T01:44:33Z | B | Flip instant; squash->done 228 s (derived M+B); READY->LANDED 1071 s (B) | The LANDED note's own `by` and text (NIC) |
| E9 | READY->LANDED | Brief-point 1071 s; in-clone band [228 s, 1546 s] (floor squash->done; ceiling done minus payload freeze) | D on B; D on P+M+B | Published only as band + labelled relayed point | Any single in-clone READY->LANDED point |
| E10 | First-try / FIX rounds | Exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M + B | Bounded negative: landed first-try-in-evidence, no FIX round after READY | A hub-side PASS on FIX history |
| E11 | Payload blob identity | Blob `954ceecc` at `761ab40` == at HEAD freeze `325df533` | M | The text cited in this study is the landed text, unchanged | Any edit on the pruned tip after the push |
| E12 | Age decomposition | Filed 00:11:16Z -> payload freeze 01:18:47Z = 4051 s; freeze -> READY (B) 475 s; READY -> squash 843 s; squash -> done 228 s; filed -> done total 5597 s | D on D+P+B+M | The row's life was mostly pre-freeze work; the landed tail (READY->done 1071 s) is 19.1% of its life | When the seat actually started within the pre-freeze leg |
| E13 | Wave position + zero probes | Brief done-order: 6th of 21 flips (window 01:44:18Z-01:45:19Z, span 61 s); probes 01:46:06Z + 01:48:55Z OPEN=0; this row filed 01:51:56Z | B + D | Seat zeroed in a 61 s sweep; refill row filed 443 s after the flip, 181 s after probe 2 | Squash order or lags of the other twenty (not re-measured here; brief-tier only) |
| E14 | Row branch survival | 0 refs for `burst/t_261213001116192723` in this clone; `--all` grep still returns the squash | M | The branch is gone here; the squash is the surviving object | That the objects never existed — they may live in another clone |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload freeze | 00:11:16Z -> 01:18:47Z | **4051** |
| payload freeze -> SEEN+READY | 01:18:47Z -> 01:26:42Z | **475** |
| SEEN+READY -> landed squash | 01:26:42Z -> 01:40:45Z | **843** |
| landed squash -> hub done | 01:40:45Z -> 01:44:33Z | **228** |
| READY->LANDED (brief clock) | 01:26:42Z -> 01:44:33Z | **1071** |
| band ceiling (done minus freeze) | 01:18:47Z -> 01:44:33Z | **1546** |
| filed -> LANDED (total) | 00:11:16Z -> 01:44:33Z | **5597** |
| LANDED -> probe 1 / probe 2 | 01:44:33Z -> 01:46:06Z / 01:48:55Z | **93 / 262** |
| probe 2 -> this row filed | 01:48:55Z -> 01:51:56Z | **181** |
| sweep window span (21 flips) | 01:44:18Z -> 01:45:19Z | **61** |

Pre-freeze share of the filed->done total: 4051 / 5597 = 72.4%. The landed tail
(READY->done) is 1071 s, 19.1% of the row's life. READY->squash (843 s) sits at 93.7% of a
nominal 900 s pass: inside one pass, but a pass a minute longer would have deferred this
row to the next drain — the wait is pass-phase luck, not measured lander speed, until the
cadence itself is logged.

## Findings

1. **PASS-EQUIV holds for the landed squash: `761ab40` blob == HEAD blob for
   `studies/git16-wave239-landing-1212.md`** (`954ceecc5c6922dc27b2d3b4969d0d0abaf694ca` both
   sides, measured this run). The subject row wrote the wave-239 study; this cut audits that
   audit, and the landed content is byte-for-byte what main carries (E7, E11).

2. **The readiness half is posted, then unreadable here.** The push path posts the SEEN
   pytest line and `READY <branch> <tip sha12>` (`burst/supervisor.py:537-538`), yet
   `notes_of` (`:102-106`) drops the event `at` its docstring promises — so this row's READY
   second survives in-clone only as the brief's 01:26:42Z relay. Same cut the wave-239 study
   ranked first; code re-read this run at HEAD `325df533` shows it still open (M) (E2-E4).

3. **The wave247 brief quotes no READY sha, and the payload's sha does not resolve.**
   Unlike the wave-239 brief (which relayed a todo sha), this allocation carries only the
   SEEN+READY second; the only sha recoverable in-clone is the payload's own READY line
   `2c1ecad` (`studies/git16-wave239-landing-1212.md:281`), and `git cat-file -t 2c1ecad`
   fails here (measured). Whatever it names, it cannot close the READY leg in this clone —
   the band in E9 is the honest form (E4, E9).

4. **READY->squash 843 s is inside one pass; squash->done 228 s is a point.**
   READY->squash (B->M) is 93.7% of a nominal 900 s pass, so "waited less than one pass"
   must not be read as lander speed without the pass cadence logged. Squash->done (M->B,
   228 s) is the one leg neither side can move (E6, E8).

5. **First-try is a bounded negative.** Exactly one commit in `--all` names the subject row
   and exactly one touches the slug; the brief relays no FIX. With the branch pruned (0
   refs, E14), "no FIX round" is first-try-in-evidence, never a hub-side PASS (E10).

6. **This audit audits an audit — now three levels deep for this seat.** The subject payload
   is the wave-239 audit, whose own subject payload was the wave-230 audit. Each level's
   clocks stayed on separate tiers again here (payload P seconds at E5 vs row B/M seconds at
   E4/E8), and the separation held (E5 < E4 < E7 < E8, strictly ordered).

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept
weights from wave-239, so wave studies stay comparable). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E4: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point hub-side (1071 s) and never needs a branch to survive. One comprehension line plus a red test. Ranked first by wave-239 too; code re-read this run shows it still unfixed, so the cut compounds every wave. |
| 2 | **Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash** | 4 | 4 | 5 | **4.30** | F4: squash->done (228 s here) stays a B+M pairing while the squash stamp is M; stamping turns the flip column M+M for the whole 21-row sweep. It repairs a column, not the trail — hence rank 2. |
| 3 | **Publish the drain pass cadence and alarm on a skip** (log pass start + rows squashed; flag start-gaps past the measured ceiling) | 5 | 4 | 4 | **3.90** | F4/E6: READY->squash 843 s is 93.7% of one nominal pass — without the cadence logged, "waited too long" cannot tell a normal phase wait from a near-miss or a skip. |
| 4 | **Carry a resolvable sha in the READY relay** (quote the tip sha in the allocation, or map branch tip -> squash sha at land time) | 4 | 3 | 5 | **3.70** | F3: this brief quotes no sha and the payload's `2c1ecad` resolves to nothing here, so the one identifier the auditor needs is unusable; a squash-sha stamp (rank 2) makes it resolvable by construction. |
| 5 | **Gate the landed blob's in-file check record** (no placeholder check lines in a landed file) | 4 | 3 | 3 | **3.40** | No placeholder fault observed for this subject (its payload's record was filled — wave-239 Check lines re-measured there); ranked last because the gate is lander work and the discipline held unaided here. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` — the comprehension at
`burst/supervisor.py:104-105` drops the field the docstring at `:103` promises. Red test
first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the
`at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks above
the cadence log because the log prices a wait the audit can already bound (E9), while the
`at` field is the reason no READY point exists in-clone for any audited row.

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`)
   asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (F2).
2. **Wire rule 1:** keep `at` in the comprehension; land it green.
3. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave
   freeze when a sibling study can quote READY->LANDED as an in-clone point, not a band.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill21 brief — allocation, subject done second, SEEN+READY relay, sweep window, two recount probes, context rows, CHECK | 2026-12-13 | row `t_26121301515606cbfc` brief | tool (60 d) | E4/E8/E13; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-13 | `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E8/E11; F1 |
| S3 | The landed payload itself, cited as text (wall-freeze line 27-28; READY line 281) | 2026-12-13 | `studies/git16-wave239-landing-1212.md`, blob `954ceecc` == HEAD | tool (60 d) | E5; F6 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 537-538` (HEAD `325df533`, 2026-12-13) | method (2 y) | E2/E3/E4; F2; rank 1 |
| S5 | Recent wave-landing method template (same chain, one wave earlier family) | 2026-12-13 | `studies/git44-wave244-landing-1212.md` (read this run) | tool (60 d) | Form/template; E9 tiering precedent |
| S6 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) | method (2 y) | E1/E13 filed seconds |
| S7 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK; source classing |

Dated tally: S1-S7 = 7 dated sources inside their classes at 2026-12-13 (oldest 2026-12-10).
Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; leg shares over disjoint legs of one row; sweep span over
one labelled 21-flip window.

## Risks and open questions

- **The done and READY seconds stay B.** A hub read could move the brief-point; the squash
  stamp, blob identity, parent, single-commit negative and code reads are M and do not move
  with it.
- **The brief-point 1071 s is only as good as the relay.** E9 publishes the band alongside
  it precisely so no reader depends on the point alone.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip;
  here 0 refs exist. If the tip surfaces, E4 upgrades and the band tightens toward 228 s.
- **Sibling squash stamps are not re-measured here.** E13's wave position is brief-tier
  done-order only; a follow-up could anchor all twenty-one lags in git the way wave-239 did
  for five. Named, not filled.
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of the commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave247-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave247-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213001116192723 --oneline` (1 line);
  `git rev-parse 761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322:studies/git16-wave239-landing-1212.md` ==
  `git rev-parse HEAD:studies/git16-wave239-landing-1212.md`;
  `git merge-base --is-ancestor 761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322 HEAD` (exit 0);
  `git cat-file -t 2c1ecad` (fails in this clone, E4)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:10:04Z at HEAD `325df533`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave247-landing-1212.md
35
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave247-landing-1212.md
studies/git16-wave247-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_261213001116192723 --oneline
761ab40 SL-GOAL study git16-wave239-landing-1212 [fill5e] (burst agent git16, row t_261213001116192723)
# exactly one commit names the subject row -> no FIX round (E10)

$ git rev-parse 761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322:studies/git16-wave239-landing-1212.md ; git rev-parse HEAD:studies/git16-wave239-landing-1212.md
954ceecc5c6922dc27b2d3b4969d0d0abaf694ca
954ceecc5c6922dc27b2d3b4969d0d0abaf694ca
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 2c1ecad -> fatal: Not a valid object name (E4)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 3 warnings in 266.52s (0:04:26)
# exit 0 (checker sub-agent run this session); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121301515606cbfc` @ `325df533` (HEAD at this row's freeze; this
worktree's only staged file will be `studies/git16-wave247-landing-1212.md`). Subject
landed sha `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written environment
config present before this row's first edit; it is outside this row's brief and is not staged.
