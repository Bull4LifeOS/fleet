# git16 wave255 landing 1212: audited row t_2612130236216edeba done 03:32:38Z — fill23 replacement study for seat zeroed by the 03:31-03:33Z sweep

Study date: 2026-12-13

Slug: `git16-wave255-landing-1212` · Seat: git16 · This row: `t_261213034219afc1fc`
(SL-GOAL fill23, cycle255 replacement; filed 2026-12-13T03:42:19Z by row-id decode) ·
Subject row: `t_2612130236216edeba` (SL-GOAL fill22, cycle251 replacement; the row that
wrote `studies/git16-wave251-landing-1212.md`; SEEN+READY relayed 2026-12-13T03:12:29Z
and hub `done_at` 2026-12-13T03:32:38Z per this row's brief) · Landed sha:
`ee25ab85e490e46d502214fe14773e0cfd67fbee` (git-measured squash; ancestor of HEAD at
this freeze; blob-equal)

FILES: studies/git16-wave255-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git16-wave255-landing-1212.md` -> ABSENT before this write (measured:
`ls studies/git16-wave255-landing-1212.md` -> No such file);
`git log --all --oneline -- studies/git16-wave255-landing-1212.md` -> 0 lines;
grep `wave255` repo-wide -> 0 matches (this run, 2026-12-13).
No row landed this slug first, so this file is written. This row's brief is readable in
full (allocation for git16, done second, SEEN+READY relay, FILES, Done-when, CHECK
present), so the KEEP rule's "wait for BRIEF-MIRROR" is not triggered for this row.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement, before any edit by this row,
already showed ` M opencode.json`). It is not this row's work, stays unstaged, and is
never committed by this row; the commit below adds this study file by explicit path only
(the same pre-existing state the wave251 audit recorded for its seat).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (only
`tools/study_freshness_check.py` exists in `tools/`). Per house precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave255-landing-1212.md` answering one question:
  seat git16's just-landed fill22 row `t_2612130236216edeba` — the row that wrote
  `studies/git16-wave251-landing-1212.md` (this seat's wave251 audit) — flipped done at
  2026-12-13T03:32:38Z in the twenty-three-flip sweep 03:31:45Z-03:33:11Z (leader probes
  03:36:21Z + 03:39:10Z, OPEN=0 each, brief-relayed). What is its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked
  fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file
  committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block,
  blob-equality proof and scored ranked lessons come from this seat's own
  `studies/git16-wave251-landing-1212.md` (2026-12-13, the subject row's payload) and the
  sibling `studies/git47-wave252-landing-1212.md` (2026-12-13, next wave). The gaps only
  this file fills: (1) this subject row is itself the wave-251 audit landing — four levels
  of landing studied in sequence by one seat — and its payload's READY line names its
  freeze HEAD `fead2d0`, again not a branch tip; (2) READY->squash here (946 s) crosses the
  nominal 900 s pass figure the wave251 study relayed, while the eleven fill22 seats'
  READY->squash legs cluster at 913-985 s and their squash order equals their done order
  11/11 (M+B, measured this run) — pass-like clustering with no pass cadence logged in the
  clone; (3) this row sits 15th of 23 in an 86 s flip window, tied-minimum READY->LANDED
  (1209 s) of the twenty-two seats whose READY relay the brief quotes.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `d55de4eb` (committer
  2026-12-13T03:29:21Z; wall freeze `date -u` 2026-12-13T03:49:27Z). Git: landing squash
  `ee25ab85e490e46d502214fe14773e0cfd67fbee` (author == committer,
  2026-12-13T03:28:15Z, stamped 2026-12-12T22:28:15-05:00; parent
  `0dcf97b559bed98ad200be879044eaddc346130c`; 1 file
  `studies/git16-wave251-landing-1212.md` +323 -0; blob
  `8bdbf27e5d3a68a5fa063cff5c81c9f945bde2ae` equals HEAD's blob for that path; ancestor of
  HEAD; exactly one commit in `--all` names the subject row id; subject branch
  `burst/t_2612130236216edeba` -> 0 refs). Payload freeze 2026-12-13T03:05:33Z at HEAD
  `fead2d08` (`studies/git16-wave251-landing-1212.md:291`); its READY line (`:319`) names
  branch `burst/t_2612130236216edeba` @ `fead2d0` and labels that sha the freeze HEAD.
  Brief relays (tier B): SEEN+READY 03:12:29Z, done 03:32:38Z; sweep window
  03:31:45Z-03:33:11Z over 23 rows; probes 03:36:21Z + 03:39:10Z OPEN=0; scoped landed
  >=1167 (cycle255). Cohort READY->done legs computed from the brief's 23-row allocation
  list (22 seats quote a READY relay; git6 quotes done only, so git6 is excluded from
  READY legs, never filled). Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds are quoted
  nowhere for this subject, so those legs are ordering-only (NIC seconds). Code read this
  run (M): `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, the
  docstring at `:103` promises it); the push path posts `SEEN: pytest on the branch: ...`
  and `READY <branch> <sha12>` (`burst/supervisor.py:537-538`); a repo grep for a 900 s
  lander cadence in `burst/` finds no pass interval (only `COOL_S` at `:273` and a test
  assert at `:857`), so pass cadence stays NIC and the 900 s figure is used below only as
  the wave251 study's relayed nominal, labelled as such.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, diff stat, blob equality, single-commit negative for FIX, branch-ref count,
  payload-sha identity); (3) decode both row ids and compute every leg with stdlib
  `datetime`, publishing READY->LANDED as brief-point + in-clone band, never a bare point;
  (4) anchor the eleven fill22 sibling squash stamps in git and test squash-order ==
  done-order on that subset; (5) mark READY-sha/tip, hub-note seconds and pass cadence NIC
  where the clone cannot prove them; (6) score the ranked fleet lessons on the seat's kept
  weights (correctly summed here); (7) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, output recorded below; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha `ee25ab85`, ranked conclusion
  first = do first, READY->LANDED priced as band + relayed point, first-try stated as a
  bounded negative, only this file added (pre-existing `opencode.json` excluded), full
  suite green with its pass count on the RESULT line.

## Question

Seat git16's subject row `t_2612130236216edeba` — the fill22 row that wrote the wave-251
landing audit — was flipped done on the hub at 2026-12-13T03:32:38Z, one of twenty-three
flips inside 86 s that zeroed twenty-three seats (leader probes 03:36:21Z and 03:39:10Z,
OPEN=0 each, brief-relayed). Its payload was frozen at 2026-12-13T03:05:33Z and
SEEN+READY is relayed at 03:12:29Z. What legs are repo-provable, how wide is its
READY->LANDED band, was it first-try, and what should the fleet do first so the next wave
is measured honestly?

Answer: The landed content is stable on main (squash
`ee25ab85e490e46d502214fe14773e0cfd67fbee`, ancestor of HEAD, blob-equal). READY->LANDED is
1209 s at brief tier, decomposing into READY->squash 946 s (brief->git) + squash->done
263 s (git->brief); the in-clone band is [263 s, 1625 s]. First-try holds as a bounded
negative: exactly one commit names the row and no FIX is relayed. New this wave: the
eleven fill22 seats in the sweep squashed in the same order they flipped (11/11, M+B) with
READY->squash clustered at 913-985 s, so the wait looks pass-shaped — but no pass cadence
is logged in the clone, so "waited just over one nominal pass" must not be read as lander
speed. The readiness half is still posted by the push path and still unreadable in-clone,
because `notes_of` drops the note `at` — the same cut the wave-251 (and wave-247) study
ranked first, re-read open at this freeze.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:21Z (D, row-id decode `t_2612130236216edeba`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- Payload session freeze: 2026-12-13T03:05:33Z (P, the landed payload's own checker-freeze
  declaration at `studies/git16-wave251-landing-1212.md:291`, HEAD `fead2d08`)
- SEEN+READY: 2026-12-13T03:12:29Z (B)
- Landed squash commit `ee25ab85`: 2026-12-13T03:28:15Z (M; committer stamp
  2026-12-12T22:28:15-05:00 converted)
- Subject hub `done_at`: 2026-12-13T03:32:38Z (B)
- Leader zero-open probes: 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T03:42:19Z (D, row-id decode `t_261213034219afc1fc`)
- This worktree HEAD: `d55de4eb` (committer 2026-12-13T03:29:21Z), wall freeze
  2026-12-13T03:49:27Z by `date -u`

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock; **D** =
row-id decode; **P** = payload-quoted; **NIC** = not in this clone, named and never filled.
The board is not in this clone (`.gitignore` excludes `.superleader/`), so no board second
is recomputed and no hub-side second is invented.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:21Z | D | The row existed by this instant | When git16 actually claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | NIC seconds (ordering only) | NIC | Board events are outside the clone and `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) | Any hub-side second for this row |
| E3 | SEEN note | Posted by the push path with the branch's pytest tail line, agent seconds, model (`burst/supervisor.py:537`) | M (code) | The SEEN note exists hub-side in that form | Its second and text for this row (NIC); brief relays its instant as B |
| E4 | READY note: at / by / sha | at = 03:12:29Z (brief relay); by = push path (code, `:538` posts `READY <branch> <sha12>`); sha: brief quotes none — payload READY line names `fead2d0` (`studies/git16-wave251-landing-1212.md:319`) and labels it that row's freeze HEAD, i.e. the base commit, not the branch tip | B + M (code+P) | The row reached READY before its squash; the payload sha is identified as freeze base, not tip | The pushed tip sha and push second (NIC) |
| E5 | Payload session freeze | 2026-12-13T03:05:33Z, declared by the landed blob (`studies/git16-wave251-landing-1212.md:291`) | P | Content was final by then; READY cannot precede it | That the READY push happened then — it did not (E4) |
| E6 | READY->squash leg | 03:12:29Z -> 03:28:15Z = 946 s | D on B+M | The landed wait sat just past the wave251 study's relayed nominal 900 s pass (105.1% of that nominal, cadence itself NIC) | A point READY second in-clone; any pass-start instant |
| E7 | Landed squash commit `ee25ab85` | 2026-12-13T03:28:15Z, author == committer, parent `0dcf97b5`, +323 -0, 1 file | M | The content main carries; the squash subject names the subject row id | The branch-tip sha or its committer clock (pruned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T03:32:38Z | B | Flip instant; squash->done 263 s (derived M+B); READY->LANDED 1209 s (B) | The LANDED note's own `by` and text (NIC) |
| E9 | READY->LANDED | Brief-point 1209 s; in-clone band [263 s, 1625 s] (floor squash->done; ceiling done minus payload freeze) | D on B; D on P+M+B | Published only as band + labelled relayed point | Any single in-clone READY->LANDED point |
| E10 | First-try / FIX rounds | Exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M + B | Bounded negative: landed first-try-in-evidence, no FIX round after READY | A hub-side PASS on FIX history |
| E11 | Payload blob identity | Blob `8bdbf27e` at `ee25ab85` == at HEAD freeze `d55de4eb` | M | The text cited in this study is the landed text, unchanged | Any edit on the pruned tip after the push |
| E12 | Age decomposition | Filed 02:36:21Z -> payload freeze 03:05:33Z = 1752 s; freeze -> READY (B) 416 s; READY -> squash 946 s; squash -> done 263 s; filed -> done total 3377 s | D on D+P+B+M | The row's life was just over half pre-freeze work (51.9%); the landed tail (READY->done 1209 s) is 35.8% of its life | When the seat actually started within the pre-freeze leg |
| E13 | Wave position + zero probes | Brief done-order: 15th of 23 flips (window 03:31:45Z-03:33:11Z, span 86 s, min/max of the brief's 23-allocation list); probes 03:36:21Z + 03:39:10Z OPEN=0; this row filed 03:42:19Z | B + D | Seat zeroed mid-sweep; refill row filed 189 s after probe 2, 581 s after the flip | Squash order of the other twelve seats outside the fill22 subset (not re-measured here) |
| E14 | Row branch survival | 0 refs for `burst/t_2612130236216edeba` in this clone; `--all` grep still returns the squash | M | The branch is gone here; the squash is the surviving object | That the objects never existed — they may live in another clone |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload freeze | 02:36:21Z -> 03:05:33Z | **1752** |
| payload freeze -> SEEN+READY | 03:05:33Z -> 03:12:29Z | **416** |
| SEEN+READY -> landed squash | 03:12:29Z -> 03:28:15Z | **946** |
| landed squash -> hub done | 03:28:15Z -> 03:32:38Z | **263** |
| READY->LANDED (brief clock) | 03:12:29Z -> 03:32:38Z | **1209** |
| band ceiling (done minus freeze) | 03:05:33Z -> 03:32:38Z | **1625** |
| filed -> LANDED (total) | 02:36:21Z -> 03:32:38Z | **3377** |
| LANDED -> probe 1 / probe 2 | 03:32:38Z -> 03:36:21Z / 03:39:10Z | **223 / 392** |
| probe 2 -> this row filed | 03:39:10Z -> 03:42:19Z | **189** |
| sweep window span (23 flips, brief min/max) | 03:31:45Z -> 03:33:11Z | **86** |

Pre-freeze share of the filed->done total: 1752 / 3377 = 51.9%. The landed tail
(READY->done) is 1209 s, 35.8% of the row's life — versus 41.3% for the wave251 subject,
because this row's whole life (3377 s) is longer, even though its absolute tail (1209 s)
grew from 931 s. READY->squash (946 s) sits at 105.1% of the nominal 900 s pass figure
the previous wave relayed: past one nominal pass, with the cadence itself unlogged in the
clone, so "waited just over one pass" must not be read as lander speed.

## Cohort legs (fill22 subset anchored in git; full-sweep READY legs brief-tier)

The eleven fill22 seats inside this sweep have git squash stamps (M) in this clone and
brief READY/done relays (B). Their squash order equals their done order 11/11 — the same
FIFO shape the wave252 study measured for its wave (15/15).

| Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---|---|---|---|---|---|---|
| git17 | 03:10:24Z | 03:25:37Z | 03:31:45Z | 913 | 368 | 1281 |
| git50 | 03:10:49Z | 03:26:03Z | 03:31:51Z | 914 | 348 | 1262 |
| git12 | 03:11:39Z | 03:27:39Z | 03:32:16Z | 960 | 277 | 1237 |
| git42 | 03:11:57Z | 03:27:52Z | 03:32:26Z | 955 | 274 | 1229 |
| git19 | 03:12:10Z | 03:27:57Z | 03:32:29Z | 947 | 272 | 1219 |
| git29 | 03:12:17Z | 03:28:03Z | 03:32:31Z | 946 | 268 | 1214 |
| git13 | 03:12:21Z | 03:28:07Z | 03:32:33Z | 946 | 266 | 1212 |
| git20 | 03:12:26Z | 03:28:11Z | 03:32:35Z | 945 | 264 | 1209 |
| git16 | 03:12:29Z | 03:28:15Z | 03:32:38Z | 946 | 263 | 1209 |
| git15 | 03:12:41Z | 03:28:57Z | 03:32:59Z | 976 | 242 | 1218 |
| git14 | 03:12:42Z | 03:29:07Z | 03:33:02Z | 985 | 235 | 1220 |

Full sweep (brief-tier, stdlib `datetime` over the 23-row allocation): READY->done for the
22 seats quoting a READY relay runs 1209 s (git16 and git20, tied minimum) to 1281 s,
median 1219 s excluding the one outlier below; git6 quotes no READY relay and contributes
no READY leg. The outlier is git32 (fill15): READY 02:27:17Z -> done 03:32:24Z = 3907 s,
about 3.2x that median. It is named here, never pooled into the median, and its cause
(no FIX relayed, no skip logged in-clone) is NIC.

## Findings

1. **PASS-EQUIV holds for the landed squash: `ee25ab85` blob == HEAD blob for
   `studies/git16-wave251-landing-1212.md`** (`8bdbf27e5d3a68a5fa063cff5c81c9f945bde2ae`
   both sides, measured this run). The subject row wrote the wave-251 study; this cut
   audits that audit, and the landed content is byte-for-byte what main carries (E7, E11).

2. **The readiness half is posted, then unreadable here.** The push path posts the SEEN
   pytest line and `READY <branch> <tip sha12>` (`burst/supervisor.py:537-538`), yet
   `notes_of` (`:102-106`) drops the event `at` its docstring promises — so this row's
   READY second survives in-clone only as the brief's 03:12:29Z relay. Same cut checked
   in wave-247 and wave-251; code re-read this run at HEAD `d55de4eb` shows it still open
   (M) (E2-E4).

3. **FIFO through the flip, 11/11 on the fill22 subset.** Squash stamps (M) and done
   relays (B) for git17, git50, git12, git42, git19, git29, git13, git20, git16, git15,
   git14 increase in the same order (cohort table). READY->squash clusters at 913-985 s
   and squash->done at 235-368 s, so the flip column preserves squash order even though
   the two columns sit on different clocks. This repeats the wave252 study's 15/15 FIFO
   finding on an independent wave (E6, E8, cohort table).

4. **The wait is pass-shaped but the pass is unlogged.** Eleven READY->squash legs inside
   a 72 s band (913-985 s) with squash stamps spanning 210 s (03:25:37Z-03:29:07Z) is the
   shape of one drain pass working a queue, not eleven independent waits. But no pass
   start, cadence or skip is recorded in the clone (grep this run: no lander interval in
   `burst/`), so neither "946 s is 105.1% of a pass" nor "the lander is slow/fast" can be
   priced from this evidence (E6, F3).

5. **The payload sha again names the base, not the tip.** The wave251 payload's READY line
   (`studies/git16-wave251-landing-1212.md:319`) names `burst/t_2612130236216edeba` @
   `fead2d0` and labels that sha HEAD at its freeze. As in wave-251's own audit of wave-247,
   a resolvable sha in a READY line therefore does not identify the pushed tip; without the
   tip mapped to the squash, the READY leg cannot close in-clone and the band in E9 is the
   honest form (E4, E9).

6. **First-try is a bounded negative.** Exactly one commit in `--all` names the subject row
   and exactly one touches the slug; the brief relays no FIX. With the branch pruned (0
   refs, E14), "no FIX round" is first-try-in-evidence, never a hub-side PASS (E10).

7. **One stale-ready outlier, named not pooled.** git32's READY->done is 3907 s against a
   1219 s median for the other twenty-one quoted legs. Whether it waited through skipped
   passes or a FIX round trip is NIC in-clone; pooling it would move the mean to 1350 s
   and hide exactly the tail a lander alarm should see (cohort legs).

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept
weights from wave-239/247/251, so wave studies stay comparable; sums recomputed correctly
here). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E4: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point hub-side (1209 s) and never needs a branch to survive. One comprehension line plus a red test. Ranked first by wave-239, wave-247 and wave-251 too; code re-read this run shows it still unfixed, so the cut compounds every wave. |
| 2 | **Log the drain pass cadence and squash sequence** (pass start + per-row squash stamp order; alarm on a start-gap past the measured ceiling) | 5 | 5 | 4 | **4.70** | F3/F4: squash order == done order 11/11 and READY->squash clusters 913-985 s, but no pass start exists in-clone, so the cluster cannot be priced as phase wait vs skip. The squash stamps already exist in git; the pass-start line is the missing half. |
| 3 | **Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash** | 4 | 4 | 4 | **4.00** | F3: squash->done (263 s here, 235-368 s for the subset) stays a B+M pairing while the squash stamp is M; stamping turns the flip column M+M for the whole 23-row sweep and makes the FIFO check above pure-git. It repairs a column, not the trail — hence rank 3. |
| 4 | **Carry a resolvable branch-tip sha in the READY relay, mapped to the squash sha at land time** | 4 | 3 | 4 | **3.70** | F5: this payload's READY sha is its freeze base (`fead2d0`), not the tip, for the second straight wave; a squash-sha stamp (rank 3) makes the mapping resolvable by construction. |
| 5 | **Flag stale-ready outliers instead of pooling them** (report median + named tail; alarm past 2x the quoted-leg median) | 3 | 4 | 4 | **3.60** | F7: git32 at 3907 s is 3.2x the 1219 s median of the other quoted legs; a pooled mean (1350 s) hides the one tail that might be a skipped pass. Cheap reporting rule, but it only diagnoses — ranks 1-3 prevent. |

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
| S1 | This row's fill23 brief — allocation, subject done second, SEEN+READY relay, sweep window, two recount probes, context rows, CHECK (2026-12-13) | 2026-12-13 | row `t_261213034219afc1fc` brief | tool (60 d) | E4/E8/E13; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-13 | `ee25ab85e490e46d502214fe14773e0cfd67fbee` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E11; F1 |
| S3 | The landed payload itself, cited as text (checker-freeze line 291; READY line 319) | 2026-12-13 | `studies/git16-wave251-landing-1212.md`, blob `8bdbf27e` == HEAD | tool (60 d) | E5; F5 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 537-538` (HEAD `d55de4eb`, 2026-12-13) | method (2 y) | E2/E3/E4; F2; rank 1 |
| S5 | Sibling wave-landing study (next wave; FIFO 15/15 + same tiering) | 2026-12-13 | `studies/git47-wave252-landing-1212.md` (read this run via reader sub-agent) | tool (60 d) | Form/template; F3 precedent |
| S6 | READY->LANDED latency method (leg decomposition, pooling trap) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2 y) | Leg definitions; E9 form |
| S7 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) | method (2 y) | E1/E13 filed seconds |
| S8 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK; source classing |

Dated tally: S1-S8 = 8 dated sources inside their classes at 2026-12-13 (oldest 2026-12-10).
Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; leg shares over disjoint legs of one row; sweep span over
one labelled 23-flip window; order-equality over the eleven labelled squash/done pairs.

## Risks and open questions

- **The done and READY seconds stay B.** A hub read could move the brief-point; the squash
  stamp, blob identity, parent, single-commit negative, FIFO order and code reads are M
  and do not move with it.
- **The brief-point 1209 s is only as good as the relay.** E9 publishes the band alongside
  it precisely so no reader depends on the point alone.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip;
  here 0 refs exist. If the tip surfaces, E4 upgrades and the band tightens toward 263 s.
- **`fead2d0` must not be misread as a tip.** The payload itself labels it freeze HEAD
  (`studies/git16-wave251-landing-1212.md:319`); any future auditor must check the resolved
  object's subject/date, not resolvability alone (F5).
- **Pass cadence is NIC.** The 900 s nominal is the wave251 study's relayed figure, found
  nowhere as a lander interval in `burst/` this run; F4's clustering is measured, its
  cause (one pass vs several) is not.
- **git32's 3907 s tail is unexplained in-clone.** No FIX relay and no skip log are quoted
  for it; named as an outlier (F7), not attributed.
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of the commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave255-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave255-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave255-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130236216edeba --oneline` (1 line);
  `git rev-parse ee25ab85e490e46d502214fe14773e0cfd67fbee:studies/git16-wave251-landing-1212.md` ==
  `git rev-parse HEAD:studies/git16-wave251-landing-1212.md`;
  `git merge-base --is-ancestor ee25ab85e490e46d502214fe14773e0cfd67fbee HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:52:17Z at HEAD `d55de4eb`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave255-landing-1212.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave255-landing-1212.md
studies/git16-wave255-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_2612130236216edeba --oneline
ee25ab8 SL-GOAL study git16-wave251-landing-1212 [fill22] (burst agent git16, row t_2612130236216edeba)
# exactly one commit names the subject row -> no FIX round (E10)

$ git rev-parse ee25ab85e490e46d502214fe14773e0cfd67fbee:studies/git16-wave251-landing-1212.md ; git rev-parse HEAD:studies/git16-wave251-landing-1212.md
8bdbf27e5d3a68a5fa063cff5c81c9f945bde2ae
8bdbf27e5d3a68a5fa063cff5c81c9f945bde2ae
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 112.63s (0:01:52)
# exit 0 (checker sub-agent run this session); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213034219afc1fc` @ `d55de4eb` (HEAD at this row's freeze; this
worktree's only staged file will be `studies/git16-wave255-landing-1212.md`). Subject
landed sha `ee25ab85e490e46d502214fe14773e0cfd67fbee` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written environment
config present before this row's first edit; it is outside this row's brief and is not staged.
