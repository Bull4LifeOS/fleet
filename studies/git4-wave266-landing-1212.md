# git4 wave266 landing 1212: audited row t_261213040148bf358d done 06:07:10Z — commit->hub 225 s, READY->LANDED bounded [225, 7522] s (SL-E E-c6)

Study date: 2026-12-13

Slug: `git4-wave266-landing-1212` · Seat: git4 · Allocation row: `t_2612130614006ba5cd` (SL-GOAL fill20c, cycle266 replacement; filed 2026-12-13T06:14:00Z by row-id decode) · Subject row: `t_261213040148bf358d` (SL-E E-c6 finish-line-endpoint; filed 2026-12-13T04:01:48Z by row-id decode; hub done 2026-12-13T06:07:10Z per this row's brief allocation) · Landed sha: `4ffc79b25431f276f3336151b1f0197e8118a078` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git4-wave266-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`ls studies/git4-wave266-landing-1212.md` -> absent before this write (exit 2);
`git log --all --oneline -- studies/git4-wave266-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave266*` study
exists in `studies/` at this freeze for any seat.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence
recorded at `studies/git25-wave250-landing-1212.md:18-22` and
`studies/git4-wave256-landing-1212.md:18-27`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git4-wave256-landing-1212.md:23-27`. This
row adds no code, so the brief CHECK grep is the red/green test: red = file
absent (above), green = count >= 5 with the evidence table present.

- **ASKS:** One new file `studies/git4-wave266-landing-1212.md` auditing seat
  git4's just-landed row `t_261213040148bf358d` (SL-E E-c6, done 06:07:10Z,
  zeroing the seat in the 06:05:43Z-06:07:10Z sweep; leader probes 06:08:09Z +
  06:11:06Z OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze
  block, blob/ancestor proofs, mutation-red replay and scored ranked lessons
  come from the same-file predecessors `studies/git25-wave250-landing-1212.md`
  (2026-12-13, the `cf4b68b` C6 landing this row's note cites) and this seat's
  `studies/git4-wave256-landing-1212.md` (2026-12-13). The gaps only this file
  fills: (1) the allocation relays no SEEN/READY second or sha for git4 — 6 of
  20 allocated lines relay SEEN+READY seconds (git10, git34, git37, git43,
  git48, git50), git4's does not — so READY->LANDED is a labelled bound, never
  a point borrowed from a neighbour; (2) this is the second consecutive
  pin-strengthening C6 row on the same file (`cf4b68b` pinned "an install";
  this row pins the conditional phrase), so lesson-level recurrence must be
  priced separately from row-level first-try; (3) git4 is the last allocated
  squash and the last allocated hub flip of the sweep, so its 225 s lag is
  pass-end position, not seat speed.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z), wall freeze `date -u`
  2026-12-13T06:19:52Z at stand-down. Git: landed squash
  `4ffc79b25431f276f3336151b1f0197e8118a078` (author == committer, stored
  2026-12-13T01:03:25-05:00 = 2026-12-13T06:03:25Z; parent
  `313392d92bcca5712e86117374d639a6c33ca0cf` (git5); 2 files +22/-16);
  ancestor of HEAD and of `main`; both payload blobs equal at squash == HEAD
  == `main`; 0 later commits touch either payload path; exactly one commit in
  `--all` names the subject row id. Pin test green in-tree this run (5
  passed); mutated copy outside the worktree (conditional phrase removed from
  rule 14 and checklist line only): 2 failed, 3 passed. Brief relays (tier B):
  hub done 06:07:10Z; sweep window 06:05:43Z-06:07:10Z; probes 06:08:09Z +
  06:11:06Z identical zero-set, OPEN=0 each; scoped landed >=1289 (cycle266).
  No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN or READY second/sha is
  quoted for this row in the allocation. The pre-existing `opencode.json`
  modification is harness-written environment config present before this
  row's first edit; it is outside the brief and will not be staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, parent, stat, diff hunks, blob equality vs HEAD/main, ancestor
  checks, single-commit negative for FIX); (3) decode both row ids and compute
  every leg with stdlib `datetime`, bounding READY->LANDED instead of
  inventing it; (4) price the allocated sweep position (git4 last squash,
  last flip; parent git5 immediately before it) and the C6 recurrence on the
  same file; (5) re-run the mutation-red proof on a copy outside the
  worktree; (6) score the ranked fleet lessons; (7) run the brief CHECK, the
  freshness tool and the full suite (checker sub-agent); (8) commit only this
  file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED bounded and labelled (not pointed); ranked conclusion
  first = do first; only this file added; full suite green.

## Question

Seat git4's subject row `t_261213040148bf358d` — the SL-E E-c6 row that closed
the conditional-phrase pin gap on rule 14 of
`skills/superleader/references/verification-landing.md` — was flipped done on
the hub at 2026-12-13T06:07:10Z, the last flip of the
06:05:43Z-06:07:10Z sweep that zeroed twenty seats (leader probes 06:08:09Z
and 06:11:06Z, identical zero-set, OPEN=0 each). Unlike six sibling lines in
the same allocation, its line quotes no SEEN/READY second and no READY sha.
What is its note chain, what is its READY->LANDED latency, was it first-try or
a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on `main` (commit
`4ffc79b25431f276f3336151b1f0197e8118a078`, ancestor of HEAD and of `main`,
both payload blobs equal at all three refs; 2 files, +22/-16).
READY->LANDED is **not a point value for this row** — no READY second or sha
is relayed for git4 — but it is a labelled bracket **[225, 7522] s** (floor:
squash->hub 225 s; ceiling: filed-decode -> hub done 7522 s). First-try holds
only as a bounded negative for FIX (exactly one `--all` commit names the row;
no FIX in the brief chain) — at lesson level this is the next C6 landing on
the same file after `cf4b68b`, 13972 s earlier, and the two must not be
pooled. The payload changes zero rule words: it renews the STUDY note and
strengthens the pin, and removing the newly pinned conditional phrase now
fails 2 of 5 pin tests (re-measured this run).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:01:48Z (D, row-id decode `t_261213040148bf358d`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN note -> READY note: no seconds, no byline, no sha quoted for this row in the allocation (B ordering only, NIC seconds)
- Landed squash commit `4ffc79b2`: 2026-12-13T06:03:25Z (M; git stores 2026-12-13T01:03:25-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:07:10Z (B)
- Sweep window (allocated dones): 2026-12-13T06:05:43Z-06:07:10Z, twenty seats zeroed (B)
- Leader zero-open probes: 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:14:00Z (D, row-id decode `t_2612130614006ba5cd`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T06:19:52Z by `date -u` at stand-down

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = text present in a landed file in this clone;
**NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:01:48Z | D | The row existed by this instant | When git4 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds quoted; no opening class named for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Any claim, mirror or pulse instant; filed->build leg stays unpriced beyond E1/E6 |
| E3 | SEEN pytest line | no SEEN second or text quoted for git4; supervisor writes SEEN then READY on green (`burst/supervisor.py:537-538`) | B/NIC + M (code form) | The writer's form only: a green check precedes READY in code order | That this row's SEEN note existed with any particular text/second; no suite count for this row is carried in the clone (the landed STUDY note's own red/green claim is P, E10) |
| E4 | READY at/by/sha | none relayed for git4 (6 of 20 allocated lines relay SEEN+READY seconds — git10 03:10:44Z sha `b099be323ab1`, git34 05:15:02Z sha `36a103796c1d`, git37 05:16:43Z sha `2bdcc9adc5e1`, git43 05:15:27Z, git48 05:17:10Z sha `beb3066d4307`, git50 05:15:58Z after BURST404 04:11:10Z -> mirror — all belonging to those rows, not this one) | B/NIC | READY->LANDED cannot be quoted as a point for this row; bounded in E8 | READY instant, byline, or sha text; blob equivalence of any builder sha |
| E5 | Builder state before landing | no builder ref or builder commit second quoted for this row; `git log --all --grep=t_261213040148bf358d` returns only the squash | M/NIC | Builder-round count and builder->squash equivalence are not resolvable in this clone at this freeze | Any builder instant; substituting a builder second for READY |
| E6 | Landed squash commit `4ffc79b2` | 2026-12-13T06:03:25Z; parent `313392d9` (git5, squash +7 s / hub +3 s before this row); 2 files +22/-16; blobs `55c4770f…` (reference) and `3f6c41fb…` (pin test) equal at squash == HEAD == `main`; ancestor of HEAD and of `main`; 0 later commits touch either path | M | The content `main` carries; last allocated squash of the sweep | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:07:10Z; commit->flip 225 s (derived M+B); last allocated flip of the sweep | B | Flip instant at window end; squash->done floor for E8 | Per-seat READY->LANDED point value |
| E8 | READY->LANDED latency | bracket **[225, 7522] s** (READY after filing E1 and — under the land-gate order, newest READY decides before landing, `superleader/land_gate.py:110-147` — no later than the squash E6) | D/M+B (derived) | A labelled bound, never a point: 225 s is squash->done, 7522 s is filed->done | A point value; any neighbour's READY second (E4) borrowed into this row |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213040148bf358d` = exactly 1 commit (the squash) in this clone; no FIX in brief chain | M + B | Bounded negative: no FIX round after READY is evidenced at row level (gate holds on post-READY FIX, `superleader/land_gate.py:134-137`) | A hub FIX note with no git trace; builder-round count (E5) |
| E10 | Payload shape + pin bite | reference diff = STUDY-note renewal only (lines 1-33; rule 14 text unchanged at `verification-landing.md:74-76`, checklist `:127`); pin test adds `"where the project has no users or release yet"` to the rule assertion (`tests/audit/test_verification_landing_c06.py:110`) and to the checklist matcher (`:129`), plus `"never at a release"`/`"new users adopting"` (`:133-134`) and tightens `"install"` -> `"an install"` (`:132`); builder's landed note records the pre-fix red proof as a no-op (`verification-landing.md:19-21`: phrase removed, pin still 5/5, file restored); in-tree pin suite 5 passed this run; mutated copy outside the worktree (conditional phrase removed from rule 14 + checklist only): 2 failed, 3 passed | M + P | This row strengthened the pin and renewed the note; it reworded nothing. The pin now goes red without the conditional phrase (re-measured this run) | The builder's original red run as-run (its file was restored before the edit, per its note) |
| E11 | Sweep position + zero->refill | allocated squash span 05:56:58Z (git18) -> 06:03:25Z (git4) = 387 s; allocated flip span 06:05:43Z (git18) -> 06:07:10Z (git4) = 87 s; span difference -300 s; git18 squash->hub 525 s vs git4 225 s; probes 06:08:09Z + 06:11:06Z OPEN=0; this study row filed 06:14:00Z | M + B + D | One lander pass in two stages: git4 last on commits and last on flips, its lag the smallest of the measured ends because it is last, not fastest; LANDED->probe1 59 s, probe2->refill-filing 174 s, LANDED->this row filed 410 s | Any individual READY->LANDED point (E8); leader intent |
| E12 | C6 recurrence on the same file | 27 commits touch `verification-landing.md` in `--all` at this freeze; latest five: `eb4a6fc` 2026-12-12T14:25:42Z, `b517aa8` 2026-12-12T18:40:13Z, `d70e0c0` 2026-12-13T01:25:22Z, `cf4b68b` 2026-12-13T02:10:33Z, `4ffc79b` 2026-12-13T06:03:25Z | M | `cf4b68b`->`4ffc79b` gap 13972 s; second consecutive pin-strengthening row on the file (install pin, then conditional pin) | Why the case kept being re-rowed (no FAIL/FIX note for the prior wordings is in this clone) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed squash | 04:01:48Z -> 06:03:25Z (2026-12-13) | **7297** |
| landed squash -> hub LANDED | 06:03:25Z -> 06:07:10Z | **225** |
| filed -> LANDED (total) | 04:01:48Z -> 06:07:10Z | **7522** |
| READY->LANDED (bounded, E8) | READY in (04:01:48Z, 06:03:25Z] -> hub LANDED 06:07:10Z | **[225, 7522]** |
| prev C6 `cf4b68b` -> this squash | 02:10:33Z -> 06:03:25Z (2026-12-13) | **13972** |
| allocated squash span / flip span / span difference | 05:56:58Z-06:03:25Z / 06:05:43Z-06:07:10Z / 87 - 387 | **387 / 87 / -300** |
| git5 squash -> git4 squash / git5 hub -> git4 hub | 06:03:18Z -> 06:03:25Z / 06:07:07Z -> 06:07:10Z | **7 / 3** |
| first allocated squash->hub (git18) vs this row | 05:56:58Z -> 06:05:43Z vs E7 | **525 / 225** |
| LANDED -> probe 1 / probe 2 | 06:07:10Z -> 06:08:09Z / 06:11:06Z | **59 / 236** |
| probe 1 -> probe 2 | 06:08:09Z -> 06:11:06Z | **177** |
| probe 2 -> this row filed | 06:11:06Z -> 06:14:00Z | **174** |
| LANDED -> this row filed | 06:07:10Z -> 06:14:00Z | **410** |

squash->hub is 225 / 7522 = 3.0% of filed->LANDED; 97.0% (7297 s) elapsed
before the squash existed. The allocated squash span (387 s) compresses to an
87 s flip span (-300 s): flips are bunched at pass end, so a row's
commit->hub lag mostly measures its position in the pass (git18 first: 525 s;
git4 last: 225 s), not work done after its commit. Borrowing a neighbour's
READY second would still be invented — and for the six neighbours whose
READY seconds are relayed, those seconds belong to rows filed hours earlier
(E4), so the borrowing error would be sized in hours, not seconds.

## Findings

1. **PASS-EQUIV holds for both payload files: squash blob == HEAD blob ==
   `main` blob** for `skills/superleader/references/verification-landing.md`
   (`55c4770fdc9ae04d23d4f4e81c5adfc25c333017`) and for
   `tests/audit/test_verification_landing_c06.py`
   (`3f6c41fbe456cc08f2fdca5cc299b9c53bca9b9e`); `4ffc79b2` is an ancestor of
   HEAD and `main`, and no commit in `4ffc79b2..HEAD` touches either path, so
   what `main` carries is what this row landed (E6).

2. **The landed change renews the STUDY note and strengthens the pin; it
   rewords no rule word.** The reference diff is confined to the FIRST-GO note
   (lines 1-33); rule 14, its marker, its Why line and its checklist line are
   byte-identical before and after (`verification-landing.md:74-76,127`). The
   test diff adds the conditional phrase to the rule assertion (`:110`), the
   conditional phrase plus `"never at a release"` and `"new users adopting"`
   to the checklist matcher (`:129,133-134`), and tightens `"install"` to
   `"an install"` (`:132`) (E10).

3. **The pin now bites on the conditional phrase, re-measured this run.**
   In-tree: `python3 -m pytest -q tests/audit/test_verification_landing_c06.py`
   -> 5 passed. On a copy outside the worktree with
   `where the project has no users or release yet` removed from rule 14 and
   the checklist line only: 2 failed, 3 passed
   (`test_c06_rule_14_commands_finish_line_endpoint`,
   `test_c06_exactly_one_matching_quick_checklist_line`). The builder's note
   records the pre-fix shape as a no-op (5/5 with the phrase removed,
   `verification-landing.md:19-21`); the post-fix red is now independently
   reproduced, so the DONE-10/10 line "failing without the conditional phrase
   and passing with it" (`verification-landing.md:31-32`) is verified, not
   relayed (E10).

4. **READY->LANDED latency is NIC for this row — the bound is the finding.**
   The allocation quotes SEEN+READY instants for six neighbours and none for
   git4, and hub note seconds do not enter this clone (`notes_of`,
   `burst/supervisor.py:102-106`, keeps `by`/`note`, drops `at`). Quoting
   225 s (squash->hub) as READY->LANDED understates it by construction;
   quoting 7522 s overstates it the same way. Labelled honestly:
   READY->LANDED in [225, 7522] s, point value NIC (E4, E7, E8).

5. **The lander landed this row at the tail of one pass: last squash, last
   flip, parent immediately before it.** Parent `313392d9` (git5) precedes by
   7 s on commit stamps and 3 s on hub flips. Across the allocated twenty,
   squash stamps span 387 s while hub flips span 87 s (-300 s), and the two
   measured squash->hub lags fall from 525 s (first) to 225 s (last) — pass
   bookkeeping cadence, not per-seat speed. Within a pass, per-row lag
   differences measure position (E6, E11).

6. **First-try is a bounded negative at row level, recurrence at lesson
   level.** Exactly one commit in `--all` names `t_261213040148bf358d` and
   the brief chain names no FIX note, so no FIX round after READY is evidenced
   (consistent with `superleader/land_gate.py:134-137` holding on a
   post-READY FIX). But 27 commits touch the same reference file in `--all`,
   and the last two C6 landings (`cf4b68b` 02:10:33Z, `4ffc79b` 06:03:25Z,
   gap 13972 s) are consecutive pin strengthenings — "first-try" for the row
   must not be pooled into "the C6 rule landed first-try" (E9, E12).

7. **Zero->refill legs split cleanly.** LANDED 06:07:10Z (last flip) ->
   probe OPEN=0 at +59 s and +236 s -> this fill20c row filed at +410 s
   (174 s after probe 2). The probe->filing leg is the queue metric,
   independent of how long the subject row lived (E11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the READY at/by/sha on every allocation line, or label it NIC.** This allocation relayed SEEN+READY seconds for 6 of 20 seats and none for git4, forcing a [225, 7522] s bracket where a quoted second would have read as a point. One second + sha per line collapses the bracket and is decidable from the hub note the lander already acted on (F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **For a same-case recurrence row, require a mutation-red proof as DONE-WHEN.** This row is the model: zero rule words changed, one conditional phrase pinned, and removing it now fails 2 of 5 pin tests (re-measured, F3) where the pre-fix pin passed 5/5 without it (E10). A re-rowed rule whose DONE-WHEN names only new wording is reword churn priced as progress (F2, F6). | 5 | 4 | 5 | 4 | 5 | **23** |
| 3 | **Quote sweep position before lag: git4 is last squash and last flip of the allocated twenty, its 225 s lag sitting at the end of a -300 s span-difference pass (387 s squash span, 87 s flip span; first-seat lag 525 s).** Position, not seat speed — and exclude no-READY seats from READY statistics while keeping their labelled lag leg (F5). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Track probe legs separately: LANDED->probe-1 (+59 s here, smallest because git4 flipped last) and probe-2->refill-filing (+174 s).** The total (+410 s to this row) hides which queue stage moves (F7). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Carry `at` through the note export when sub-minute latency matters.** `notes_of` (`burst/supervisor.py:102-106`) drops `at`, which is exactly why this row's hub-note seconds are NIC in the clone. One field kept would make READY->LANDED measurable in-clone for every future wave (F4). | 3 | 5 | 5 | 3 | 2 | **18** |

**Winner: lesson 1 first — relay the READY at/by/sha on every allocation
line (or label NIC), and quote READY->LANDED only from that row's own
READY.** It is the only move that converts this row's 7297 s-wide bracket
into a point value next cycle, it costs one quoted second per seat, and
this sweep proves the omission is systematic (14 of 20 lines relay no READY
second), not a one-off typo. Lesson 2 ties lesson 3 on total but wins its
tie-break on G over lesson 3; lesson 1 wins outright.

**REJECTED:** quoting 225 s (squash->done) or 7522 s (filed->done) as
READY->LANDED; borrowing a neighbour seat's READY second (the six relayed
ones belong to rows filed hours earlier, E4); importing another wave's
span difference; pooling row-level first-try into a lesson-level C6 claim
(F6).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named. Per `tools/study_freshness_check.py:30,73-77` the
tool limit is 60 days from the reference date; only dates under this heading
are counted by that tool.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20c brief allocation: git4 subject `t_261213040148bf358d` done 06:07:10Z (SL-E row, no SEEN/READY relayed); six neighbours' SEEN+READY seconds quoted for those rows only; sweep 06:05:43Z-06:07:10Z; probes 06:08:09Z + 06:11:06Z OPEN=0; scoped landed >=1289 (cycle266) | 2026-12-13 | data (0d) | E2-E4, E7, E11 |
| S2 | Landed squash `4ffc79b25431f276f3336151b1f0197e8118a078` (`git show -s --format=fuller`, `--stat`, parent, blob ids at squash/HEAD/`main`, `merge-base --is-ancestor` HEAD and `main`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E6, E9, F1 |
| S3 | Landed diff + landed STUDY note, `skills/superleader/references/verification-landing.md:2-32,74-76,127` (diff confined to lines 1-33; rule text unchanged) | 2026-12-13 | tool (0d) | E10, F2 |
| S4 | Pin test `tests/audit/test_verification_landing_c06.py:103-138` plus this run's replays: in-tree 5 passed; mutated copy (conditional phrase removed from rule + checklist) 2 failed, 3 passed | 2026-12-13 | tool (0d) | E10, F2, F3 |
| S5 | C6 recurrence on the same file: `git log --all -- skills/superleader/references/verification-landing.md` this run (27 commits; latest five `eb4a6fc`, `b517aa8`, `d70e0c0`, `cf4b68b`, `4ffc79b`) | 2026-12-13 | tool/git (0d) | E12, F6 |
| S6 | Same-file predecessor audits: `studies/git25-wave250-landing-1212.md` (the `cf4b68b` landing) and `studies/git4-wave256-landing-1212.md` (this seat's prior wave) — tier discipline, blob proof, pass-lag pricing | 2026-12-13 | tool (0d) | Method template, E11/E12 context |
| S7 | `superleader/land_gate.py:110-147` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8, E9 |
| S8 | `burst/supervisor.py:102-106,537-538` (last commit 2026-12-12) — `notes_of` drops `at`; SEEN-then-READY writers on green pytest | 2026-12-12 | method (1d) | E3, lesson 5 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day tool / 2-year method age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bracket widths and sweep-span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git4-wave266-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave266-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213040148bf358d --oneline` (1 line in this clone); `git rev-parse 4ffc79b2:skills/superleader/references/verification-landing.md` == `git rev-parse HEAD:…` == `git rev-parse main:…` (and the same for `tests/audit/test_verification_landing_c06.py`); `git merge-base --is-ancestor 4ffc79b2 HEAD` and `--is-ancestor 4ffc79b2 main` (exit 0); scope via `git status --porcelain` and, after commit, `git show --stat --format='' HEAD` (1 file).

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T06:19:52Z at HEAD `0a7a21b`, checker sub-agent run filled after verification)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave266-landing-1212.md
38
# counted before this block was filled; the freshness output line below adds one matching line

$ python3 tools/study_freshness_check.py studies/git4-wave266-landing-1212.md
studies/git4-wave266-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213040148bf358d --oneline
4ffc79b SL-E E-c6-finish-line-endpoint (burst agent git4, row t_261213040148bf358d)
# exactly one commit names the subject row -> no FIX round at row level (E9); merge-base --is-ancestor vs HEAD and main both exit 0 (E6)

$ python3 -m pytest -q tests/audit/test_verification_landing_c06.py
5 passed in 0.08s
# mutated copy outside the worktree (conditional phrase removed from rule 14 + checklist only): 2 failed, 3 passed (E10/F3)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 166.57s (0:02:46)
# suite passes; this row adds one studies file and no code
# independent datetime recomputation of every Derived interval leg: all match (7297 / 225 / 7522 / 13972 / 387 / 87 / -300 / 7 / 3 / 525 / 59 / 236 / 177 / 174 / 410 s)
```

## READY

READY: branch `burst/t_2612130614006ba5cd` @ `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (HEAD at this row's freeze; this file is the only path committed for this row). Subject landed sha `4ffc79b25431f276f3336151b1f0197e8118a078` (git-measured, ancestor of HEAD and of `main`, both payload blobs equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged — commit by explicit `studies/` path only, so the committed scope is this one file.

## FILES

studies/git4-wave266-landing-1212.md (new — this file only)
