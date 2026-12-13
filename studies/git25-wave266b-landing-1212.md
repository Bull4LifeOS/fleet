# git25 wave266b landing 1212: auditing my own fill22c row t_26121305442352469d (the wave263 study) — filed 05:44:23Z, landed commit `8ac2eb1` 06:11:53Z, done 06:16:04Z — filed->landed 1650 s + landed->done 251 s = filed->done 1901 s, position 16 of 17 by both landed and done (0 inversions, landed span 41 s -> done span 90 s), own READY second NIC (brief relays done only for 16 of 17; payload quotes builder sha `5c416856` absent in this clone), 1 landed commit naming the row, no FIX in evidence, git21 fill1l cohort split out

Study date: 2026-12-13
Seat: git25 · Audited row: t_26121305442352469d (SL-GOAL fill22c study row,
cycle263 replacement; its payload is `studies/git25-wave263-landing-1212.md`) ·
This (fill17) row: t_26121306223373f831
Slug: `git25-wave266b-landing-1212.md` · File: `studies/git25-wave266b-landing-1212.md`
Vehicle landed by the audited row: `studies/git25-wave263-landing-1212.md`
(landed commit `8ac2eb1c470de482ac74ed737138d90ec7de1740`, 1 file +386 -0)

## Stand-down (Done-when 0, measured 2026-12-13T06:34:08Z this run)

`test -e studies/git25-wave266b-landing-1212.md` -> ABSENT before this row's
first write to it; `ls studies/*wave266b*` -> no files in this clone;
`git log --all --oneline -- studies/git25-wave266b-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill17 brief (cycle266 replacements); the
  burst_lander landed git rows (brief headline done_at window
  06:14:37Z-06:16:07Z on 2026-12-13, and the 17 allocation lines span exactly
  06:14:37Z-06:16:07Z — headline and allocations agree), leader probes
  2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z identical zero-set, OPEN=0
  each; scoped landed >=1306 (cycle266). This worktree branch is
  `burst/t_26121306223373f831` at HEAD
  `7b204c92b2fc3cfe3efba6d22895582a66932f81`.
- Repo freeze (tier M): HEAD `7b204c9` (above); the audited landed commit
  `8ac2eb1` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run); the payload-quoted builder sha
  `5c416856c5015ffec21c42adca1c07cea1a38f0e` is NOT in this clone
  (`git cat-file -t` exit 128) — see E4/E5, never smoothed into a measured leg.
- Wall-clock freeze (tier M): 2026-12-13T06:34:08Z (`date -u`, read this
  session before the first write to this file). The slug keeps the fleet day
  `1212`; every clock below is stated in UTC with its date, never smoothed
  into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this
run; hub note instants are not in this clone — the board dir is not in this
checkout and `notes_of` drops `at`, `burst/supervisor.py:102-105`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `ls tools/`
holds only `study_freshness_check.py`), so this 5-part note ships inside the
row's only file, as in `studies/git25-wave263-landing-1212.md:48-54`.

- ASKS: audit my own just-landed fill22c row t_26121305442352469d (brief:
  done 06:16:04Z; its payload is the wave263 study): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, its place in the wave266b drain, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave256 -> wave259b -> wave263
  payload -> this file) and the cohort-split method of
  `studies/git34-wave266-landing-1212.md` instead of rebuilding them. What is
  new here: (a) this wave's brief relays a READY second + sha for only 1 of
  17 seats (git21's itemised fill1l chain: BURST404 05:27:32Z -> mirror
  05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`), a regression from
  wave266's 18 of 20 timed / 4 shas, so READY->LANDED is NIC for the 16
  fill22c seats including git25 and must be bounded, never point-priced;
  (b) the landed sweep is measurable in this clone (17 commits,
  06:11:14Z-06:11:55Z, 41 s span) and flips in exact landed order into the
  90 s done span (0 inversions), so git25 at position 16 of 17 by both
  clocks carries its 251 s landed->done leg by position, not speed;
  (c) git21 is a different cohort (filed 05:26:30Z, fill1l, BURST404 leg)
  landed in the same sweep — quoting a filed->done span over all 17 mixes it;
  (d) the payload-quoted builder sha `5c416856` is again absent as an object
  here, the third wave running on this seat's chain (wave263's `b3210062`
  likewise), so the builder leg stays NIC.
- DATA: (a) brief clocks (B): audited row done 06:16:04Z; 17 allocations
  (done seconds for all 17; READY+sha relayed only for git21), headline
  window 06:14:37Z-06:16:07Z equals the allocation span; probes
  06:16:59Z/06:19:38Z OPEN=0; scoped landed >=1306 cycle266; (b) measured in
  this clone (M): landed commit `8ac2eb1` (parent `f97f4b4`, author ==
  committer landing bot, 2026-12-13T01:11:53-05:00 = 2026-12-13T06:11:53Z,
  1 file +386), blob `616b80ea` == blob at HEAD for the wave263 file, landed
  ancestor exit 0, payload builder sha `5c416856` bad object, exactly 1
  `--all` commit names the row, and all 17 landed stamps replayed
  `git log --all --grep=<row id>` (1 commit each, landed order == done
  order); (c) code form: `burst/supervisor.py:530-540` pytest + sha from
  `git rev-parse HEAD` + SEEN/READY writers, `superleader/land_gate.py`
  `decide()` with the FIX hold.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave266b table for all 17 seats with the cohort split named
  (core 16 fill22c, git21 fill1l separate); (4) chain decomposition
  (filed / landed / done point-valued, READY legs bounded, builder leg NIC);
  (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave266b table (17 allocated: 16 fill22c + git21 fill1l split out; landed
  span 41 s, done span 90 s, 0 inversions, exact order), chain legs
  point-valued where clocks exist (1650 s / 251 s / 1901 s) with READY and
  builder legs named NIC/bounded, READY-relay denominator 1 of 17 named,
  FIX verdict bounded, >=5 dated sources in-threshold, ranked conclusion
  (first = do first), only this studies file added, CHECK/freshness/suite
  measured below.

## Question

My fill22c row t_26121305442352469d (the wave263 study payload) was filed
2026-12-13T05:44:23Z (D) and flipped done at 06:16:04Z (B) in the cycle266
sweep landing. What does its note chain prove, how long was READY->LANDED,
was it first-try or FIX rounds, where did it sit in the 17-seat drain, and
what should the fleet do first?

Answer in its own terms: READY->LANDED cannot be point-priced for this row.
This brief relays no READY second for git25 (done seconds only, as for 16 of
17 seats), and the landed payload quotes a builder sha but no READY second
(E4/E5), so READY->done is bounded in [251, 1901] s and READY->landed in
[0, 1650] s. What is point-valued is filing->landed 1650 s (D filing to M
landed clock 06:11:53Z) + landed->done 251 s = filing->done 1901 s. The
17-seat drain needs its cohort split said first: git21 is a fill1l row filed
05:26:30Z with an itemised BURST404 chain, landed in the same 41 s sweep as
the 16 fill22c seats filed 05:44:05Z-05:44:39Z; landed order equals done
order exactly (0 inversions), so git25 — 16th by both clocks — carries near-
maximum landed->done legs (251 s of a 203-252 s band, median 247 s) by
position, not by speed. There is no FIX round in evidence: exactly one
landed commit names this row in this clone and the brief relays no FIX for
any seat.

## Evidence table — audited row t_26121305442352469d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T05:44:23Z (row-id digits `261213054423`) | D | the row existed from that instant | when git25 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed for git25 in this brief; this allocation is a bare done line, unlike git21's itemised chain in the same brief (BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z); `notes_of` drops `at` (`burst/supervisor.py:102-105`) | NIC | the seat took the row between filing and the landed commit, by construction | any claim, mirror, pulse or pickup-work split second inside the 1650 s filed->landed leg |
| E3 | SEEN pytest line | form only: the supervisor runs `pytest -q` (`burst/supervisor.py:530`), takes sha from `git rev-parse HEAD` (`:532`), writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`:537-538`); the landed payload's CHECK section quotes a green full suite (`5093 passed, 4 skipped, 312 xfailed`, `studies/git25-wave263-landing-1212.md:362-364`) | B (form) + P (suite line) | a SEEN-shaped green-suite event preceded READY on the builder branch, and the payload asserts the same pass count this clone's suite later reproduced in the wave266 audits | the SEEN note's timestamp, pytest tail, agent seconds or model, or that the payload's quoted line is the hub note text |
| E4 | READY at / sha | own at: NIC (no READY second relayed for git25 in this brief; shas relayed for 0 of the 16 fill22c seats, git21's `ed529710291c` excepted). The payload READY stanza quotes branch `burst/t_26121305442352469d` @ sha `5c416856c5015ffec21c42adca1c07cea1a38f0e` "the commit that first added this file alone" (`studies/git25-wave263-landing-1212.md:372-377`) | P (payload sha, no second) + NIC (hub note) | the row was READY with a named builder sha in the payload's own terms; the gate's shape (SEEN fused before READY) is the code's normal form (`burst/supervisor.py:537-538`) | this row's READY second, its `by`, or that `5c416856` was the branch head the gate saw (E5: the object is absent here) |
| E5 | Builder commits | payload-quoted only: first commit `5c416856c501` added the file alone (380 insertions), a second commit restated it with measured CHECK outputs (`studies/git25-wave263-landing-1212.md:372-377`); measured in this clone (M): `5c416856c501` absent (`git cat-file -t` exit 128), 0 builder commits naming the row in `--all` (the 1 matching commit is the landed commit, E6) | P + M (absence) | the clone cannot verify any builder commit, parent, clock or count for this row — the builder->READY sub-leg is NIC, as in the wave263 audit where the payload sha `b3210062` was likewise absent | the builder commit count, its clock, or a builder->READY gap; any pre-commit work seconds (E2) |
| E6 | Landed commit | `8ac2eb1c470de482ac74ed737138d90ec7de1740`, parent `f97f4b48b4eca21682780fc757529902bc8be65a` (the git27 landed commit, E-wave), author == committer landing bot, both 2026-12-13T01:11:53-05:00 = 2026-12-13T06:11:53Z, 1 file +386 -0 (`studies/git25-wave263-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head as pushed (lander-replayed onto the git27 parent) |
| E7 | LANDED note / done_at | landed commit `8ac2eb1`, done_at 2026-12-13T06:16:04Z; no LANDED-note second relayed beyond `done_at` | B (done_at) + M (sha) | the row left the seat at this instant; landed->done = 251 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `616b80ea01551ea500aa0fd6d1ede298ab45c08c` at landed `8ac2eb1` == blob at HEAD for the wave263 file (386 lines); landed ancestor of HEAD exit 0; builder-object comparison impossible (E5) | M | the landed bytes survive intact at HEAD, and the +386 count matches the payload's own file length | equality against the builder's committed bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_26121305442352469d` = 1 line: the landed commit); the payload reports 2 builder commits (tier P, E5) and no FIX; this brief relays no FIX for git25 and itemises no FIX-round contrast chain for any of the 17 seats; the gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`, FIX loop) | M + P + B | a bounded negative for a FIX round after READY in every relayed carrier, and a landed payload reporting a clean two-commit build | a hub FIX note with no git trace; builder-commit first-try in the git-object form |
| E10 | Payload row-id spelling | wave263 payload lines 6, 29, 336 and 372 all spell this row `t_26121305442352469d`, matching the landed commit subject and this brief (grep = 4 hits this run) | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->landed 1650 s (27m30s); landed->done 251 s (4m11s); filed->done 1901 s (31m41s); READY->landed in [0, 1650] s and READY->done in [251, 1901] s (bounded by filing/landed/done clocks); builder->READY NIC (E5). The identity 1650 + 251 = 1901 closes exactly | D + M + B | every priced leg with a clock is a point value; landed->done is 13.2% of filed->done | the split of filed->landed into claim/mirror/pulse/work/READY-queue (NIC, E2/E4) or any builder-clock leg (NIC, E5) |
| E12 | Refill leg (this fill17 row) | done 06:16:04Z -> probe 1 06:16:59Z (55 s after done, OPEN=0) -> probe 2 06:19:38Z (214 s after done, 159 s after probe 1, OPEN=0) -> this row filed 2026-12-13T06:22:23Z (D, digits `261213062233`) = 165 s after probe 2, 379 s after done | B + D | the fill17 wave (17 seats) was filed 165 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave266b allocated seats (17 allocated, 16 fill22c + git21 split out; brief done clocks B, landed stamps M)

Cohorts named before any lag is compared: **core16 fill22c** (filed
05:44:05Z-05:44:39Z by row-id decode) and **git21 fill1l** (filed
05:26:30Z, the only seat whose allocation itemises a note chain:
BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha
`ed529710291c`, so git21 READY->landed = 831 s is the wave's only READY leg
— its own cohort, quoted as a single-seat line, never pooled into core
spans). All 17 landed commits replayed this run land in exact done order
(0 inversions). All-17 landed span 41 s (06:11:14Z-06:11:55Z), done span
90 s (06:14:37Z-06:16:07Z), span difference +49 s; the landed->done legs
203-252 s rise with position (median 247 s), which is position arithmetic,
not per-seat speed. READY relays: 1 of 17 (git21 only), shas relayed: 1 of
17 (`ed529710291c`, git21) — against wave266's 18 of 20 timed and 4 shas.

| Pos (landed = done order) | Seat | Cohort | done (B) | Landed (M) | landed->done s |
|---|---|---|---|---|---|
| 1 | git42 | fill22c | 06:14:37Z | `ab27b9c` 06:11:14Z | 203 |
| 2 | git32 | fill22c | 06:14:42Z | `06e132d` 06:11:16Z | 206 |
| 3 | git15 | fill22c | 06:14:47Z | `be097ae` 06:11:18Z | 209 |
| 4 | git23 | fill22c | 06:15:20Z | `eb5e510` 06:11:21Z | 239 |
| 5 | git33 | fill22c | 06:15:29Z | `9dd54a9` 06:11:25Z | 244 |
| 6 | git30 | fill22c | 06:15:32Z | `44ecf3b` 06:11:27Z | 245 |
| 7 | git35 | fill22c | 06:15:36Z | `4b95a73` 06:11:29Z | 247 |
| 8 | git14 | fill22c | 06:15:39Z | `70fb049` 06:11:32Z | 247 |
| 9 | git16 | fill22c | 06:15:41Z | `965106e` 06:11:34Z | 247 |
| 10 | git19 | fill22c | 06:15:48Z | `fd454ad` 06:11:39Z | 249 |
| 11 | git17 | fill22c | 06:15:50Z | `44e0a6c` 06:11:41Z | 249 |
| 12 | git21 | fill1l | 06:15:53Z | `b7ca6f4` 06:11:45Z | 248 |
| 13 | git20 | fill22c | 06:15:55Z | `752f521` 06:11:47Z | 248 |
| 14 | git13 | fill22c | 06:15:58Z | `d9b4414` 06:11:49Z | 249 |
| 15 | git27 | fill22c | 06:16:01Z | `f97f4b4` 06:11:51Z | 250 |
| 16 | git25 | fill22c | 06:16:04Z | `8ac2eb1` 06:11:53Z | 251 |
| 17 | git22 | fill22c | 06:16:07Z | `18ed46c` 06:11:55Z | 252 |

Single-seat git21 line (tier B clocks, tier M landed): READY 05:57:42Z ->
landed 06:11:45Z = 831 s; filed 05:26:30Z -> landed 2715 s. Quoted alone
because its cohort has one member this wave; pooling it into a filed->done
span would stretch that span by its 1073 s earlier filing and measure
cohort mixing, not drain speed.

## Findings

**F1 — READY->LANDED is NIC for 16 of 17 seats this wave: the relay
denominator regressed.** Wave266 relayed READY seconds for 18 of 20 seats
and shas for 4 (`studies/git34-wave266-landing-1212.md:226-236`); this
wave266b brief relays a READY second and sha for git21 only (`ed529710291c`
at 05:57:42Z), done seconds for the other 16. For git25 the payload quotes
a builder sha with no READY second (E4), so READY->landed is bounded in
[0, 1650] s and READY->done in [251, 1901] s (E11) — never point-priced.
The one priced READY leg (git21, 831 s, single-seat cohort) proves the
form still works when the relay carries it. Name the denominator (1 of 17
timed, 1 sha) wherever a wave266b READY number is quoted, or the missing
leg reads as zero wait.

**F2 — No inversions; git25's near-maximum leg is its position.** Landed
order equals done order for all 17 seats (table above), so ranking seats
by landed->done ranks them by landed time: the 203 s -> 252 s rise is the
done span (90 s) minus the landed span (41 s), identically. git25 (16th by
both clocks) sits at 251 s, 4 s above the 247 s median, because it landed
second-to-last into a drain flipping in landed order. Any per-seat speed
reading inside this wave is noise under its own arithmetic — the band to
explain is the 49 s span difference.

**F3 — Filed->done fell to 1901 s on this seat, and 86.8% of it is the
un-split filed->landed leg.** Against the wave263 audit of this seat's
predecessor row (filed->done 2523 s = 2118 s + 405 s,
`studies/git25-wave263-landing-1212.md:110-113`), both legs shrank here:
filed->landed 2118 s -> 1650 s and landed->done 405 s -> 251 s. But the
1650 s leg still contains claim/mirror/pulse/work plus the READY queue
(E2/E4 NIC), so the improvement cannot be attributed to any one step —
report the legs in seconds with their NIC interior named, as here.

**F4 — The builder leg stays NIC for the third wave running on this
seat's chain, and the landed parent shows why it matters.** The wave263
payload quoted `b3210062` (absent), this payload quotes `5c416856`
(absent, E5); the landed commit's parent is git27's landed commit
`f97f4b4` (E6), i.e. the lander replayed this payload onto the previous
seat's landing. The blob survives intact (E8, `616b80ea` at landed and
HEAD), so the payload is provable — but no builder commit, clock or count
is, and a pre-READY retry on the builder branch would leave no trace here.
Reachable builder objects (or a landed-body builder-sha line the clone
can resolve) close this without new measurement.

**F5 — First-try in the bounded sense, in the same weaker evidence form:
1 landed commit in-clone, builder commits payload-reported only.**
Exactly one `--all` commit names this row (E9) and it is the landed
commit; the two builder commits exist here only as the landed payload's
own READY stanza (E5, tier P), with its named builder sha absent as an
object. The gate's newest-READY rule means the landed READY is the one
with SEEN fused before it and no FIX after it in any relayed evidence
(`superleader/land_gate.py` `decide()`). Honest grade: "landed commits in
clone: 1, builder commits: payload-reported 2 (objects NIC), FIX rounds:
none in evidence; filed->landed interior NIC" — never bare "first-try".

**F6 — Payload spelling is clean; the gate still cannot see it (E10).**
The wave263 payload spells `t_26121305442352469d` at its header (line 6),
branch freeze (line 29), source table (line 336) and READY stanza
(line 372), matching the landed commit subject. The gate reads hub notes,
never payload text (`superleader/land_gate.py` `decide()`), so this
cleanliness remains seat discipline, not a checked invariant. One grep of
payload header against branch name before READY closes it — the same habit
graded clean on this seat's payloads since wave256.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes
read OPEN=0 for every seat, identical (06:16:59Z, 55 s after git25's done;
06:19:38Z, 214 s after done). This fill17 row was filed 165 s after the
second probe (379 s after git25's done). The batch-plus-two-probes shape
is the same recovery unit graded in wave263 and the audits before it:
land the wave, confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no
invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay READY at + sha for every seat in the landed brief: this wave carries 1 of 17 timed (git21 only) against wave266's 18 of 20, so READY->landed is NIC for 16 seats including git25 (bounded [0, 1650] s) — one line per allocation restores the point value.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split cohorts before quoting any wave266b span: core16 fill22c (filed 05:44:05Z-05:44:39Z) flips in exact landed order (41 s -> 90 s, +49 s), git21 fill1l (filed 05:26:30Z, READY->landed 831 s) is a single-seat line — never a pooled filed->done span.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Keep the builder object reachable from the landed clone: the payload sha `5c416856` is absent here for the third wave running on this seat's chain, so its builder leg is NIC — a fetch/`ls-remote` line at landing, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Report both legs in seconds beside any share: landed->done is 251 s (13.2% of filed->done 1901 s) while the 1650 s filed->landed leg's interior is NIC — the share alone cannot say where the wait sits.** | 5 | 5 | 5 | 4 | **19** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row in clone, builder commits with their evidence tier named, "FIX rounds: none in evidence", interior NIC — and grep the payload header against the branch name before READY (clean here at 4 sites; the gate reads hub notes, never payload text).** | 5 | 4 | 5 | 4 | **18** |
| 6 | **Keep the two-probe refill: OPEN=0 confirmed at 06:16:59Z and 06:19:38Z, refill row filed 165 s after probe 2 — the recovery unit this fleet already runs.** | 4 | 5 | 5 | 4 | **18** |

**Winner: rule 1 (20/20, tied with rule 2; rule 1 first because it restores
the missing leg) — DO THIS FIRST: put READY at + sha on every allocation
line of the landed brief, because this wave's 1-of-17 relay (against 18 of
20 last wave) is the only reason READY->LANDED is NIC for 16 seats, and
the cost is one already-existing hub note per seat.** Rule 2 lands beside
it: the 41 s -> 90 s span pair is exact-order position arithmetic over the
core16, and git21's 1073 s earlier filing would corrupt any pooled span.
Rule 3 keeps the chain's middle leg provable — the blob proves the landed
payload, the builder leg is still NIC. Rule 4 keeps the wait visible in
seconds beside any share. Rule 5 is the cheapest hygiene in the table (one
grep before READY, graded clean on this seat's payloads since wave256).
Rule 6 is already fleet habit; it is listed last only because this wave
changed nothing about it.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill17 brief (row t_26121306223373f831, cycle266 replacements): audited row done 06:16:04Z, 17 allocations (done seconds all 17; READY+sha relayed only for git21 fill1l: BURST404 05:27:32Z, mirror 05:31:29Z, SEEN+READY 05:57:42Z sha `ed529710291c`), headline window 06:14:37Z-06:16:07Z, probes 06:16:59Z/06:19:38Z OPEN=0, scoped landed >=1306 (cycle266) | 2026-12-13 | row `t_26121306223373f831` brief (hub) | Tool/data, within 60 d | E1/E2/E7/E9/E11/E12; F1, F7; wave table |
| S2 | git replay this session at HEAD `7b204c9`: landed `8ac2eb1c470d` (parent `f97f4b48b4ec`, both stamps 2026-12-13T01:11:53-05:00 = 2026-12-13T06:11:53Z, 1 file +386), blob `616b80ea` identical at landed and HEAD, landed ancestor exit 0, payload sha `5c416856c501` bad object, exactly 1 `--all` commit names the audited row; all 17 landed stamps replayed 06:11:14Z-06:11:55Z in done order | 2026-12-13 | `git show`/`git log --all` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1-F5; wave table |
| S3 | method + payload: the audited row's own landed payload — `studies/git25-wave263-landing-1212.md` (landed commit `8ac2eb1`, study date 2026-12-13): header line 6, branch freeze line 29, CHECK lines 362-364 (5093 passed), READY stanza lines 372-377 naming builder sha `5c416856c501`, its leg history (2118 s + 405 s = 2523 s predecessors) quoted in F3 | 2026-12-13 | `studies/git25-wave263-landing-1212.md` lines 6, 29, 336, 362-377 | Method, within 2 y | E3/E4/E5/E10; F3, F5, F6; form |
| S4 | method: wave266 cohort-split audit — `studies/git34-wave266-landing-1212.md` (landed commit `53716bf`, 2026-12-13T06:26:20Z): the 18-of-20 timed / 4-sha denominator and READY-before-filing check this wave contrasts against (F1/F4) | 2026-12-13 | `studies/git34-wave266-landing-1212.md` (commit `53716bf`) | Method, within 2 y | F1, F4; wave denominators |
| S5 | method + predecessor: `studies/git25-wave259b-landing-1212.md` (squash `56bdbbc`, 2026-12-13T05:30:15Z): the payload the wave263 row audited, with the seat chain's earlier leg history | 2026-12-13 | `studies/git25-wave259b-landing-1212.md` (commit `56bdbbc`) | Method, within 2 y | E11 chain; F3, F5 |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): pytest at `:530`, sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, `notes_of` drops `at` `:102-105` | 2026-12-12 | `burst/supervisor.py:102-105,530-540` | Tool/data, within 60 d | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha must match branch head when given | 2026-12-09 | `superleader/land_gate.py` `decide()` (commit `2bc5454`) | Tool/data, within 60 d | E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | method: wave266b sibling audit form — `studies/git34-wave266-landing-1212.md` cohort table and E1-E12 shape reused here, cross-checked against `studies/git25-wave263-landing-1212.md` (386 lines, landed `8ac2eb1`) | 2026-12-13 | `studies/git34-wave266-landing-1212.md`; `studies/git25-wave263-landing-1212.md` | Method, within 2 y | form; F2 span method |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share, bound and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the
>=5 (S10 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave266b-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave266b-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T06:34:08Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave266b-landing-1212.md`
  -> `26` on the file as checked (>=5, Done-when 1; restated after this
  section was filled).
- `python3 tools/study_freshness_check.py studies/git25-wave266b-landing-1212.md`
  -> `studies/git25-wave266b-landing-1212.md: dated=23 oldest=2026-12-09 reference=2026-12-13`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 97.15s (0:01:37)`, exit 0.

## READY

READY: branch `burst/t_26121306223373f831`; sha
`8891f93b731c2b0a34a9bf33e35fb664cc58e170` — the commit
that first added this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **28**
(>= 5 required); freshness exit 0, dated=23, no STALE line; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0) — full text in the CHECK
output section above, per Done-when 3.
This second commit restates that sha with the measured outputs. Audited row's
landed commit `8ac2eb1c470de482ac74ed737138d90ec7de1740` (git-measured,
blob-equal to HEAD); its payload-quoted builder sha `5c416856c501` is absent
from this clone (E5).

## FILES

- studies/git25-wave266b-landing-1212.md (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first write (`git status --porcelain` measured 2026-12-13:
  only that file dirty besides this new studies file) and is left uncommitted.
