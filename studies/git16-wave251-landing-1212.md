# git16 wave251 landing 1212: audited row t_26121301515606cbfc done 02:29:29Z — fill22 replacement study for seat zeroed by the 02:29Z sweep

Study date: 2026-12-13

Slug: `git16-wave251-landing-1212` · Seat: git16 · This row: `t_2612130236216edeba` (SL-GOAL fill22, cycle251 replacement; filed 2026-12-13T02:36:21Z by row-id decode) · Subject row: `t_26121301515606cbfc` (SL-GOAL fill21, cycle247; the row that wrote `studies/git16-wave247-landing-1212.md`; SEEN+READY relayed 2026-12-13T02:13:58Z and hub `done_at` 2026-12-13T02:29:29Z per this row's brief) · Landed sha: `4b4c063c90b3997266829541e260218b34e8fbea` (git-measured squash; ancestor of HEAD at this freeze; blob-equal)

FILES: studies/git16-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git16-wave251-landing-1212.md` -> ABSENT before this write (measured:
`ls studies/git16-wave251-landing-1212.md` -> No such file);
`git log --all --oneline -- studies/git16-wave251-landing-1212.md` -> 0 lines;
grep `wave251` repo-wide -> 0 matches (reader sub-agent, 2026-12-13).
No row landed this slug first, so this file is written. This row's brief is readable in
full (allocation, done second, FILES, Done-when, CHECK present), so the KEEP rule's
"wait for BRIEF-MIRROR" is not triggered for this row.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement, before any edit by this row,
already showed ` M opencode.json`, model string only). It is not this row's work, stays
unstaged, and is never committed by this row; the commit below adds this study file by
explicit path only (same pre-existing state the wave247 audit recorded for its seat).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (only
`tools/study_freshness_check.py` exists in `tools/`). Per house precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave251-landing-1212.md` answering one question:
  seat git16's just-landed fill21 row `t_26121301515606cbfc` — the row that wrote
  `studies/git16-wave247-landing-1212.md` — flipped done at 2026-12-13T02:29:29Z in the
  twenty-two-flip sweep 02:29:07Z-02:29:52Z (leader probes 02:30:39Z + 02:33:20Z, OPEN=0
  each, brief-relayed). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its
  READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson
  (first = do first)? Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file
  committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block,
  blob-equality proof and scored ranked lessons come from this seat's own
  `studies/git16-wave247-landing-1212.md` (2026-12-13, the subject row's payload) and the
  sibling `studies/git11-wave247-landing-1212.md` (2026-12-13, same fill21 wave). The gaps
  only this file fills: (1) this subject row is itself the wave-247 audit landing — three
  levels of landing studied in sequence by one seat — and its payload's READY sha
  `325df533` **does** resolve here (unlike wave-239's), but resolves to the base main
  commit, not to a branch tip, so "resolvable" must not be read as "the pushed tip";
  (2) READY->squash here is 753 s (83.7% of a nominal 900 s pass), a second consecutive
  wave inside one pass but not near its edge; (3) this row sits 11th of 22 in a 45 s flip
  window, so zero-open probe -> refill-filing legs are priced against the whole sweep.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08` (committer
  2026-12-13T02:41:29Z; wall freeze `date -u` 2026-12-13T03:03:09Z). Git: landing squash
  `4b4c063c90b3997266829541e260218b34e8fbea` (author == committer,
  2026-12-13T02:26:31Z; parent `aabe60d65153ffbe56a6996382dde5bff3d4ffa0`; 1 file
  `studies/git16-wave247-landing-1212.md` +306 -0; blob
  `d386852d9ff79daa31debb9ae2a36d0d103a6d08` equals HEAD's blob for that path; ancestor of
  HEAD; exactly one commit in `--all` names the subject row id; subject branch
  `burst/t_26121301515606cbfc` -> 0 refs). Payload READY sha `325df533`
  (`studies/git16-wave247-landing-1212.md:302`): `git cat-file -t 325df533` -> `commit`,
  and its subject is `Feed: 4 planned briefs filed as board rows, 0 dropped`
  (2026-12-12T21:01:05-05:00) — a main-base commit, not the subject branch tip. Brief
  relays (tier B): SEEN+READY 02:13:58Z, done 02:29:29Z; sweep window 02:29:07Z-
  02:29:52Z over 22 rows; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125
  (cycle251). Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds are quoted nowhere for
  this subject, so those legs are ordering-only (NIC seconds). Code read this run (M):
  `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, the docstring at
  `:103` promises it); the push path posts `SEEN: pytest on the branch: ...` and
  `READY <branch> <sha12>` (`burst/supervisor.py:537-538`).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, diff stat, blob equality, single-commit negative for FIX, branch-ref count,
  payload-sha resolvability + identity); (3) decode both row ids and compute every leg
  with stdlib `datetime`, publishing READY->LANDED as brief-point + in-clone band, never
  a bare point; (4) mark READY-sha/tip and hub-note seconds NIC where the clone cannot
  prove them; (5) score the ranked fleet lessons on the seat's kept weights (correctly
  summed here); (6) checker sub-agent runs the brief CHECK, the freshness tool and the
  full suite, output recorded below; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha `4b4c063`, ranked conclusion
  first = do first, READY->LANDED priced as band + relayed point, first-try stated as a
  bounded negative, only this file added (pre-existing `opencode.json` excluded), full
  suite green with its pass count on the RESULT line.

## Question

Seat git16's subject row `t_26121301515606cbfc` — the fill21 row that wrote the wave-247
landing audit — was flipped done on the hub at 2026-12-13T02:29:29Z, one of twenty-two
flips inside 45 s that zeroed twenty-two seats (leader probes 02:30:39Z and 02:33:20Z,
OPEN=0 each, brief-relayed). Its payload was frozen at 2026-12-13T02:10:04Z and
SEEN+READY is relayed at 02:13:58Z. What legs are repo-provable, how wide is its
READY->LANDED band, was it first-try, and what should the fleet do first so the next wave
is measured honestly?

Answer: The landed content is stable on main (squash
`4b4c063c90b3997266829541e260218b34e8fbea`, ancestor of HEAD, blob-equal). READY->LANDED is
931 s at brief tier, decomposing into READY->squash 753 s (brief->git) + squash->done
178 s (git->brief); the in-clone band is [178 s, 1165 s]. First-try holds as a bounded
negative: exactly one commit names the row and no FIX is relayed. The readiness half is
still posted by the push path and still unreadable in-clone, because `notes_of` drops the
note `at` — the same cut the wave-247 (and wave-239) study ranked first, re-read open at
this freeze. New this wave: the payload's READY sha resolves, but to the base commit —
resolvability alone does not identify the pushed tip.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:51:56Z (D, row-id decode `t_26121301515606cbfc`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- Payload session freeze: 2026-12-13T02:10:04Z (P, the landed payload's own checker-freeze
  declaration at `studies/git16-wave247-landing-1212.md:274`, HEAD `325df533`)
- SEEN+READY: 2026-12-13T02:13:58Z (B)
- Landed squash commit `4b4c063`: 2026-12-13T02:26:31Z (M; committer stamp
  2026-12-12T21:26:31-05:00 converted)
- Subject hub `done_at`: 2026-12-13T02:29:29Z (B)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T02:36:21Z (D, row-id decode `t_2612130236216edeba`)
- This worktree HEAD: `fead2d08` (committer 2026-12-13T02:41:29Z), wall freeze
  2026-12-13T03:03:09Z by `date -u`

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock; **D** =
row-id decode; **P** = payload-quoted; **NIC** = not in this clone, named and never filled.
The board is not in this clone (`.gitignore` excludes `.superleader/`), so no board second
is recomputed and no hub-side second is invented.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:51:56Z | D | The row existed by this instant | When git16 actually claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | NIC seconds (ordering only) | NIC | Board events are outside the clone and `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) | Any hub-side second for this row |
| E3 | SEEN note | Posted by the push path with the branch's pytest tail line, agent seconds, model (`burst/supervisor.py:537`) | M (code) | The SEEN note exists hub-side in that form | Its second and text for this row (NIC); brief relays its instant as B |
| E4 | READY note: at / by / sha | at = 02:13:58Z (brief relay); by = push path (code, `:538` posts `READY <branch> <sha12>`); sha: brief quotes none — payload READY line names `325df533` (`studies/git16-wave247-landing-1212.md:302`), which resolves here (`git cat-file -t` -> commit, measured) but is the base main commit (`Feed: 4 planned briefs…`, 2026-12-12T21:01:05-05:00), not the branch tip | B + M (code+git) | The row reached READY before its squash; the payload sha is resolvable in-clone | That `325df533` is the pushed tip (it is the freeze-time HEAD/base); the pushed tip sha and push second stay NIC |
| E5 | Payload session freeze | 2026-12-13T02:10:04Z, declared by the landed blob (`studies/git16-wave247-landing-1212.md:274`) | P | Content was final by then; READY cannot precede it | That the READY push happened then — it did not (E4) |
| E6 | READY->squash leg | 02:13:58Z -> 02:26:31Z = 753 s | D on B+M | The landed wait sat inside one nominal 15-min pass (753 < 900), at 83.7% of it | A point READY second in-clone |
| E7 | Landed squash commit `4b4c063` | 2026-12-13T02:26:31Z, author == committer, parent `aabe60d6`, +306 -0, 1 file | M | The content main carries; the squash subject names the subject row id | The branch-tip sha or its committer clock (pruned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T02:29:29Z | B | Flip instant; squash->done 178 s (derived M+B); READY->LANDED 931 s (B) | The LANDED note's own `by` and text (NIC) |
| E9 | READY->LANDED | Brief-point 931 s; in-clone band [178 s, 1165 s] (floor squash->done; ceiling done minus payload freeze) | D on B; D on P+M+B | Published only as band + labelled relayed point | Any single in-clone READY->LANDED point |
| E10 | First-try / FIX rounds | Exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M + B | Bounded negative: landed first-try-in-evidence, no FIX round after READY | A hub-side PASS on FIX history |
| E11 | Payload blob identity | Blob `d386852d` at `4b4c063` == at HEAD freeze `fead2d08` | M | The text cited in this study is the landed text, unchanged | Any edit on the pruned tip after the push |
| E12 | Age decomposition | Filed 01:51:56Z -> payload freeze 02:10:04Z = 1088 s; freeze -> READY (B) 234 s; READY -> squash 753 s; squash -> done 178 s; filed -> done total 2253 s | D on D+P+B+M | The row's life was ~half pre-freeze work (48.3%); the landed tail (READY->done 931 s) is 41.3% of its life — a much larger tail share than wave247's subject | When the seat actually started within the pre-freeze leg |
| E13 | Wave position + zero probes | Brief done-order: 11th of 22 flips (window 02:29:07Z-02:29:52Z, span 45 s, min/max of the brief's 22-allocation list); probes 02:30:39Z + 02:33:20Z OPEN=0; this row filed 02:36:21Z | B + D | Seat zeroed mid-sweep; refill row filed 181 s after probe 2, 412 s after the flip | Squash order or lags of the other twenty-one (not re-measured here; brief-tier only) |
| E14 | Row branch survival | 0 refs for `burst/t_26121301515606cbfc` in this clone; `--all` grep still returns the squash | M | The branch is gone here; the squash is the surviving object | That the objects never existed — they may live in another clone |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload freeze | 01:51:56Z -> 02:10:04Z | **1088** |
| payload freeze -> SEEN+READY | 02:10:04Z -> 02:13:58Z | **234** |
| SEEN+READY -> landed squash | 02:13:58Z -> 02:26:31Z | **753** |
| landed squash -> hub done | 02:26:31Z -> 02:29:29Z | **178** |
| READY->LANDED (brief clock) | 02:13:58Z -> 02:29:29Z | **931** |
| band ceiling (done minus freeze) | 02:10:04Z -> 02:29:29Z | **1165** |
| filed -> LANDED (total) | 01:51:56Z -> 02:29:29Z | **2253** |
| LANDED -> probe 1 / probe 2 | 02:29:29Z -> 02:30:39Z / 02:33:20Z | **70 / 231** |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:21Z | **181** |
| sweep window span (22 flips, brief min/max) | 02:29:07Z -> 02:29:52Z | **45** |

Pre-freeze share of the filed->done total: 1088 / 2253 = 48.3%. The landed tail
(READY->done) is 931 s, 41.3% of the row's life — versus 19.1% for the wave247 subject,
because this row's whole life (2253 s) is far shorter, not because its tail grew in
absolute terms (931 s vs 1071 s). READY->squash (753 s) sits at 83.7% of a nominal 900 s
pass: inside one pass, with more headroom than wave247's 843 s (93.7%), but "waited less
than one pass" must not be read as lander speed without the pass cadence logged.

## Findings

1. **PASS-EQUIV holds for the landed squash: `4b4c063` blob == HEAD blob for
   `studies/git16-wave247-landing-1212.md`** (`d386852d9ff79daa31debb9ae2a36d0d103a6d08`
   both sides, measured this run). The subject row wrote the wave-247 study; this cut
   audits that audit, and the landed content is byte-for-byte what main carries (E7, E11).

2. **The readiness half is posted, then unreadable here.** The push path posts the SEEN
   pytest line and `READY <branch> <tip sha12>` (`burst/supervisor.py:537-538`), yet
   `notes_of` (`:102-106`) drops the event `at` its docstring promises — so this row's
   READY second survives in-clone only as the brief's 02:13:58Z relay. Same cut checked
   in wave-239 and wave-247; code re-read this run at HEAD `fead2d08` shows it still open
   (M) (E2-E4).

3. **The wave251 brief quotes no READY sha, and the payload's sha resolves to the wrong
   object.** Unlike wave-239 (payload sha unresolvable), this subject's payload names
   `325df533` (`studies/git16-wave247-landing-1212.md:302`), which resolves here — but to
   the base main commit at its freeze (`Feed: 4 planned briefs filed as board rows, 0
   dropped`, 2026-12-12T21:01:05-05:00), and the payload itself labels it "HEAD at this
   row's freeze". Resolvable is therefore not sufficient: without the branch tip mapped
   to the squash, the READY leg cannot close in-clone and the band in E9 is the honest
   form (E4, E9).

4. **READY->squash 753 s is inside one pass; squash->done 178 s is a point.**
   READY->squash (B->M) is 83.7% of a nominal 900 s pass, so "waited less than one pass"
   must not be read as lander speed without the pass cadence logged. Squash->done (M->B,
   178 s) is the one leg neither side can move (E6, E8).

5. **First-try is a bounded negative.** Exactly one commit in `--all` names the subject row
   and exactly one touches the slug; the brief relays no FIX. With the branch pruned (0
   refs, E14), "no FIX round" is first-try-in-evidence, never a hub-side PASS (E10).

6. **This audit audits an audit — now four levels deep for this seat.** The subject payload
   is the wave-247 audit, whose own subject payload was the wave-239 audit, whose subject
   was the wave-230 audit. Each level's clocks stayed on separate tiers again here
   (payload P seconds at E5 vs row B/M seconds at E4/E8), and the separation held
   (E5 < E4 < E7 < E8, strictly ordered).

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept
weights from wave-239/247, so wave studies stay comparable; sums recomputed correctly
here). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E4: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point hub-side (931 s) and never needs a branch to survive. One comprehension line plus a red test. Ranked first by wave-239 and wave-247 too; code re-read this run shows it still unfixed, so the cut compounds every wave. |
| 2 | **Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash** | 4 | 4 | 5 | **4.30** | F4: squash->done (178 s here) stays a B+M pairing while the squash stamp is M; stamping turns the flip column M+M for the whole 22-row sweep. It repairs a column, not the trail — hence rank 2. |
| 3 | **Publish the drain pass cadence and alarm on a skip** (log pass start + rows squashed; flag start-gaps past the measured ceiling) | 4 | 4 | 4 | **4.00** | F4/E6: READY->squash 753 s is 83.7% of one nominal pass — without the cadence logged, "waited too long" cannot tell a normal phase wait from a near-miss or a skip. |
| 4 | **Carry a resolvable branch-tip sha in the READY relay, mapped to the squash sha at land time** | 4 | 3 | 4 | **3.70** | F3: this brief quotes no sha and the payload's `325df533` resolves to the base commit, not the tip, so the one identifier the auditor needs is unusable as a tip proof; a squash-sha stamp (rank 2) makes the mapping resolvable by construction. |
| 5 | **Gate the landed blob's in-file check record** (no placeholder check lines in a landed file) | 4 | 3 | 3 | **3.40** | No placeholder fault observed for this subject (its payload's record was filled — wave-247 check lines re-measured there); ranked last because the gate is lander work and the discipline held unaided here. |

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
| S1 | This row's fill22 brief — allocation, subject done second, SEEN+READY relay, sweep window, two recount probes, context rows, CHECK (2026-12-13) | 2026-12-13 | row `t_2612130236216edeba` brief | tool (60 d) | E4/E8/E13; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-13 | `4b4c063c90b3997266829541e260218b34e8fbea` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E8/E11; F1 |
| S3 | The landed payload itself, cited as text (checker-freeze line 274; READY line 302) | 2026-12-13 | `studies/git16-wave247-landing-1212.md`, blob `d386852d` == HEAD | tool (60 d) | E5; F6 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 537-538` (HEAD `fead2d08`, 2026-12-13) | method (2 y) | E2/E3/E4; F2; rank 1 |
| S5 | Sibling wave-landing method template (same chain, same fill21 wave) | 2026-12-13 | `studies/git11-wave247-landing-1212.md` (read this run via reader sub-agent) | tool (60 d) | Form/template; E9 tiering precedent |
| S6 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) | method (2 y) | E1/E13 filed seconds |
| S7 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK; source classing |

Dated tally: S1-S7 = 7 dated sources inside their classes at 2026-12-13 (oldest 2026-12-10).
Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; leg shares over disjoint legs of one row; sweep span over
one labelled 22-flip window.

## Risks and open questions

- **The done and READY seconds stay B.** A hub read could move the brief-point; the squash
  stamp, blob identity, parent, single-commit negative and code reads are M and do not move
  with it.
- **The brief-point 931 s is only as good as the relay.** E9 publishes the band alongside
  it precisely so no reader depends on the point alone.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip;
  here 0 refs exist. If the tip surfaces, E4 upgrades and the band tightens toward 178 s.
- **`325df533` resolving must not be misread.** It is the freeze-time base HEAD (payload
  `:302` labels it so), not evidence of the pushed tip; any future auditor must check the
  resolved object's subject/date, not resolvability alone (F3).
- **Sibling squash stamps are not re-measured here.** E13's wave position is brief-tier
  done-order only; a follow-up could anchor all twenty-two lags in git the way earlier
  waves did for a subset. Named, not filled.
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of the commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave251-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave251-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121301515606cbfc --oneline` (1 line);
  `git rev-parse 4b4c063c90b3997266829541e260218b34e8fbea:studies/git16-wave247-landing-1212.md` ==
  `git rev-parse HEAD:studies/git16-wave247-landing-1212.md`;
  `git merge-base --is-ancestor 4b4c063c90b3997266829541e260218b34e8fbea HEAD` (exit 0);
  `git cat-file -t 325df533` (resolves to the base commit, E4/F3 — not a tip proof)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:05:33Z at HEAD `fead2d0`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave251-landing-1212.md
40
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave251-landing-1212.md
studies/git16-wave251-landing-1212.md: dated=15 oldest=2026-12-10 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_26121301515606cbfc --oneline
4b4c063 SL-GOAL study git16-wave247-landing-1212 [fill21] (burst agent git16, row t_26121301515606cbfc)
# exactly one commit names the subject row -> no FIX round (E10)

$ git rev-parse 4b4c063c90b3997266829541e260218b34e8fbea:studies/git16-wave247-landing-1212.md ; git rev-parse HEAD:studies/git16-wave247-landing-1212.md
d386852d9ff79daa31debb9ae2a36d0d103a6d08
d386852d9ff79daa31debb9ae2a36d0d103a6d08
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 325df533 -> commit; subject 'Feed: 4 planned briefs filed as board rows, 0 dropped' (E4/F3)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 98.12s (0:01:38)
# exit 0 (checker sub-agent run this session); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130236216edeba` @ `fead2d0` (HEAD at this row's freeze; this
worktree's only staged file will be `studies/git16-wave251-landing-1212.md`). Subject
landed sha `4b4c063c90b3997266829541e260218b34e8fbea` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written environment
config present before this row's first edit; it is outside this row's brief and is not staged.
