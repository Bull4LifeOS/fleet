# Wave-35 landing (git35, fill23): row `t_261212043104c9fd64` done 2026-12-12T05:43:43Z, position 7 of 25 (G) / 6 of 23 allocated (B) — chain with commit-order proof

Study date: 2026-12-12
Seat: git35 · This row: `t_26121205494265e245` · Subject row:
`t_261212043104c9fd64` (git35-wave32 study, fill22) · Slug:
`git35-wave35-landing-1212`
Freezes: git census freeze 2026-12-12T05:56:51Z (this run, HEAD
`7b37e40`); brief wave window 2026-12-12T05:43:28Z-05:44:26Z (25 flips,
done_at stamps); leader probe freeze 2026-12-12T05:48:55Z (brief).

FILES: studies/git35-wave35-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill22 row
  `t_261212043104c9fd64` landed at 2026-12-12T05:43:43Z in the 25-row
  05:44 landing wave: the row's note chain (claim/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Done-when also: stand-down if this slug
  landed first from another row (verified absent this run, see Check),
  `git status` shows only this file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave35-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild
  it: `studies/git35-wave32-landing-1212.md` (fill22) owns this subject
  row's own work and froze before its landing wave. This study adds only
  the leg that predecessor could not cover: filed 04:31:04Z (derived) ->
  squash commit -> LANDED 05:43:43Z -> zero at the 05:48:55Z probe ->
  this refill row. Like the predecessor wave, this wave's commits ARE in
  this clone, so flip position can be proved from commit order and
  cross-checked against brief done stamps (fill12 standard, dual
  clock). Clocks stay separate and labelled: **B** brief-supplied hub
  clock, **G** measured in this clone this run, **D** stdlib `datetime`
  arithmetic on labelled inputs, **derived** = row-id-decoded time,
  labelled wherever used. Missing legs stay n/p, never filled from a
  sibling row. Naming trap kept explicit: study files are named for the
  wave they audit, not the wave that lands them — the subject file
  `git35-wave32-landing-1212.md` landed in wave35.
- **DATA:** Measured this run (2026-12-12, HEAD `7b37e40`, freeze
  05:56:51Z): subject commit `61db0ba` committer 2026-12-12T05:39:49Z
  (unix `%ct`, UTC; the raw stamp reads 2026-12-12T00:39:49-05:00),
  1 file, 365 insertions, parent `1ef064a` (`git show`); diff of that
  path `61db0ba`->HEAD = 0 lines; commit is ancestor of HEAD; exactly 1
  commit in `--all` names the subject row. Wave census (G): 25
  sequential squash commits 05:39:23Z-05:41:18Z from parent `2ca394da`
  (KIT-REACH-BURST, 05:28:00Z), each parent = previous commit;
  git35 at position 7. Two interleaved commits carry no stamp in
  this brief (positions 6, 11). Brief-supplied (B, no hub access
  in this clone — `SUPERLEADER_BOARD_URL` unset, measured this run):
  done_at 2026-12-12T05:43:43Z for the subject row, 25 flips in
  05:43:28Z-05:44:26Z, 23 allocated done stamps, leader probe
  05:48:55Z with OPEN=0 for this seat, ~10 READY rows still awaiting
  verdicts at freeze, fill16b rows claimed-stuck on BURST brief-404
  (mirror lag, evidence only), git15 repo todo re-offered with FIX
  closed on fleet main `3adb381` (orchestrator resume pending engine,
  evidence only), and 7 HELP-blocked rows separate. Derived: subject
  row filed 04:31:04Z (predecessor T10, own id decode); this row filed
  05:49:42Z (its id decode, same convention,
  `tests/test_fill23_claim_to_land_1210.py:147-148`). Intervals
  recomputed this run with `python3 -c` (115 s, 58 s, 26 s, 15 s,
  4125 s, 4359 s, 234 s, 683 s, 312 s, 47 s — table below).
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for the
  subject row's chain plus the 25-position flip table, every row
  labelled B/G/D/derived with freeze times stated; (3) verify squash
  equivalence (diff + ancestor + parent chain, not message alone);
  (4) recompute intervals, including commit->done lag kept as a labelled
  G->B endpoint lag, never a READY wait; (5) state plainly what remains
  n/p (SEEN/READY stamps, FIX rounds, mirror leg — no hub in clone);
  (6) ranked conclusion, first = do first; (7) run brief CHECK,
  freshness tool and full suite; commit only this file (harness
  `opencode.json` edit restored, never committed — predecessor
  precedent).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines; >= 5 dated sources in `## Dated sources` inside thresholds
  (`python3 tools/study_freshness_check.py` exit 0); evidence table
  carries the subject row id + at-times with clocks separate and every
  brief-relayed number labelled; squash equivalence verified in-clone,
  not taken from the lander's note text; ranked conclusion with rule 1
  first; `git status --porcelain` shows only this file; full suite
  green with its last line quoted on the READY note.
  `tools/test_study_door.py` named by the kit does not exist in this
  clone (recorded at `studies/git35-wave32-landing-1212.md:81-84`),
  so the 5-part note lives here, on the study row's only file, per the
  landed convention.

## Question

Seat git35's fill22 row `t_261212043104c9fd64` — the wave-32 landing
study of the row that landed 2026-12-12T04:27:35Z — itself landed in the
2026-12-12T05:44 wave: brief done_at 05:43:43Z, one of 25 flips in
05:43:28Z-05:44:26Z, and at the 05:48:55Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, and
which legs (SEEN, READY, FIX rounds, mirror/brief-404) can this clone
actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `61db0ba`
  (2026-12-12T05:39:49Z by unix committer time, `git show` this run),
  the full 25-commit wave chain from parent `2ca394da`, per-commit
  positions and parent links, and the empty `61db0ba`->HEAD diff for
  the subject file. No board database, no hub notes (`.superleader/`
  absent; `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T05:43:43Z,
  the 25-flip window, the 23 allocated done stamps, the 05:48:55Z probe
  (OPEN=0), and the freeze-time fleet state (~10 READY rows awaiting
  verdicts, fill16b rows claimed-stuck on BURST brief-404 on mirror
  lag, git15 todo re-offered with FIX closed on fleet main `3adb381` —
  orchestrator resume pending engine, evidence only — and 7
  HELP-blocked rows separate). Fleet state is evidence only, cited at
  the brief freeze; nothing outside this seat's file is touched.
  Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 04:31:04Z via
  predecessor T10; this row 05:49:42Z via its own id decode). Endpoints
  only, labelled derived.
- **Consequence:** the subject row's SEEN/claim, mirror and READY hub
  stamps, and any FIX rounds on it, are n/p in this clone. So
  READY->LANDED latency is NOT computed as a wait; filed->commit and
  filed->done are labelled totals (D on a derived endpoint), and
  commit->done is one labelled G->B endpoint lag (predecessor
  convention, `studies/git35-wave32-landing-1212.md`). First-try cannot
  be proved from git alone: git shows exactly one commit naming the
  row, which bounds git-side retries, not hub-side FIX rounds. No
  in-clone evidence shows the subject row suffering a brief-404: its
  deliverable landed intact (empty diff to HEAD), and the fill16b
  brief-404 cohort is B evidence about other rows, not this one.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T04:27:35Z | Predecessor's subject row landed (fill24b row, position 22 of the wave32 wave); the fill22 subject row is filed to study it | `t_2612120341036bbef7`; predecessor T6 | B (carried by predecessor, G position) |
| T2 | 2026-12-12T04:31:04Z (derived) | Subject row filed (209 s, D, after T1 lands) | `t_261212043104c9fd64`, predecessor T10 | derived |
| T3 | (n/p) | SEEN / claim / mirror stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T4 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T5 | 2026-12-12T05:39:49Z | Squash commit `61db0ba` for the subject row: 1 file, 365 insertions, parent `1ef064a` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T05:43:43Z | Subject row LANDED (done_at), position 7 of 25 under G, 6 of 23 allocated under B; offset 0 s reference | `t_261212043104c9fd64`, this row's brief allocation | B; positions G+D |
| T7 | 2026-12-12T05:39:23Z-05:41:18Z | Wave squash-commit window: 25 sequential commits, 115 s span | `git log --all` census this run | G |
| T8 | 2026-12-12T05:43:28Z-05:44:26Z | Wave done_at window: 25 flips, 58 s span (23 allocated stamps + 2 interleaved stamps n/p) | this row's brief | B; span D |
| T9 | 2026-12-12T05:48:55Z | Leader probe: git35 OPEN=0 (23 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T05:49:42Z (derived) | This fill23 row filed to refill the seat again, +47 s after the probe | `t_26121205494265e245` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
G order restricted to the 23 allocated rows equals the B order
seat-for-seat (23/23, measured this run). The two commits with no
stamp in this brief sit interleaved, not at the tail: position 6
(git4 `1ef064a`, row `t_261212044800e900ee`) and position 11
(git9 SL-PLAN `5cdc6a2`, row `t_261212045310f90bc4`). Only the first
precedes git35, which is exactly why its G position (7) exceeds its
allocated B position (6) by 1; every allocated seat after position 11
sits 2 ahead under G. Their done stamps stay n/p in this brief; no
stamp is reconstructed for them here. The segment parent `2ca394da`
(KIT-REACH-BURST, 2026-12-12T05:28:00Z, G) precedes the first wave
commit by 683 s; it is the kit-preamble merge, not a wave flip, and
the brief lists git15's FIX on fleet main `3adb381` as a separate
closed item (evidence only), not a wave flip.

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git34 | 05:39:23Z `627154f` | 2026-12-12T05:43:28Z | -15 s |
| 2 | git18 | 05:39:27Z `d090a73` | 2026-12-12T05:43:32Z | -11 s |
| 3 | git32 | 05:39:36Z `75bc166` | 2026-12-12T05:43:34Z | -9 s |
| 4 | git13 | 05:39:39Z `c4052dd` | 2026-12-12T05:43:36Z | -7 s |
| 5 | git20 | 05:39:42Z `de7b064` | 2026-12-12T05:43:39Z | -4 s |
| 6 | git4 | 05:39:45Z `1ef064a` | n/p (not allocated) | n/p |
| 7 | git35 | 05:39:49Z `61db0ba` | 2026-12-12T05:43:43Z | 0 s |
| 8 | git39 | 05:39:51Z `126f406` | 2026-12-12T05:43:46Z | +3 s |
| 9 | git26 | 05:39:54Z `f2f0a79` | 2026-12-12T05:43:48Z | +5 s |
| 10 | git24 | 05:39:58Z `4f2a28d` | 2026-12-12T05:43:51Z | +8 s |
| 11 | git9 (PLAN) | 05:40:02Z `5cdc6a2` | n/p (not allocated) | n/p |
| 12 | git19 | 05:40:06Z `7f60ab7` | 2026-12-12T05:43:56Z | +13 s |
| 13 | git31 | 05:40:09Z `572c534` | 2026-12-12T05:43:58Z | +15 s |
| 14 | git12 | 05:40:13Z `164373f` | 2026-12-12T05:44:00Z | +17 s |
| 15 | git40 | 05:40:18Z `dd679f0` | 2026-12-12T05:44:03Z | +20 s |
| 16 | git3 | 05:40:22Z `8d7799b` | 2026-12-12T05:44:06Z | +23 s |
| 17 | git17 | 05:40:26Z `e84fd84` | 2026-12-12T05:44:08Z | +25 s |
| 18 | git27 | 05:40:34Z `55a39e8` | 2026-12-12T05:44:10Z | +27 s |
| 19 | git6 | 05:40:41Z `4f75c7b` | 2026-12-12T05:44:12Z | +29 s |
| 20 | git29 | 05:40:49Z `7c41464` | 2026-12-12T05:44:15Z | +32 s |
| 21 | git30 | 05:40:54Z `616c824` | 2026-12-12T05:44:17Z | +34 s |
| 22 | git21 | 05:41:01Z `4bc3a2f` | 2026-12-12T05:44:19Z | +36 s |
| 23 | git22 | 05:41:06Z `0dc8334` | 2026-12-12T05:44:21Z | +38 s |
| 24 | git23 | 05:41:12Z `3f18963` | 2026-12-12T05:44:24Z | +41 s |
| 25 | git28 | 05:41:18Z `e528875` | 2026-12-12T05:44:26Z | +43 s |

Gaps between consecutive allocated done stamps (D): 4,2,2,3,4,3,2,3,
5,2,2,3,3,2,2,2,3,2,2,2,3,2 s. The 5 s gap (git24->git19) falls
exactly where the second unallocated commit interleaves (position
11), and the 4 s gap git20->git35 covers the first (position 6).
Commit gaps (G): 4,9,3,3,3,4,2,3,4,4,4,3,4,5,4,4,8,7,8,5,7,5,6,6 s.
The G->B endpoint lag shrinks across the wave, 245 s (git34/git18)
to 188 s (git28), git35 at 234 s — by 57 s, exactly the difference
between the G span (115 s) and the B span (58 s): a steady ~3-4 min
flip-processing lag whose B clock runs compressed against G, not a
per-row wait.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 05:39:23Z -> 05:41:18Z | 115 s | G; 25 sequential squash commits |
| Done window span | 05:43:28Z -> 05:44:26Z | 58 s | B stamps, D span; 25 flips (B count) |
| Window open -> git35 commit | 05:39:23Z -> 05:39:49Z | 26 s | G; git35 is 7th commit, not first |
| Window open -> git35 done | 05:43:28Z -> 05:43:43Z | 15 s | B->D; 6th allocated stamp |
| Filed -> squash commit | T2 (derived) -> T5 (G) | 4125 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T2 (derived) -> T6 (B) | 4359 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 234 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave range | git34 first / git28 last allocated | 245 s / 188 s | G->B; allocated lags 188-245 s, shrinking 57 s |
| Segment parent -> first wave commit | `2ca394da` 05:28:00Z -> 05:39:23Z | 683 s | G; kit-preamble merge precedes the wave, not in it |
| LANDED -> probe zero | T6 -> T9 | 312 s | B->D; seat counted zero 312 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 47 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): ~10 READY rows
still awaited lander verdicts; fill16b rows stayed claimed-stuck on
BURST brief-404 (mirror lag — this row's brief was readable and the
subject row's study landed intact, so no 404 leg is evidenced for
either); git15's todo was re-offered with its FIX closed on fleet main
`3adb381` (orchestrator resume pending engine per brief); 7
HELP-blocked rows stayed blocked, separate from the landed ones
(git13/git21/git28/git29 blocked rows are those seats' other rows; no
separate blocked row is allocated against git35 in this brief). No
separate census timestamp is given beyond the 05:48:55Z probe, so none
is invented here.

## Findings

1. **Position 7 of 25 is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `2ca394da` through 25
   sequential squash commits (G, this run); git35's `61db0ba` is the
   7th, its parent `1ef064a` (git4) the 6th. Sorted brief done
   stamps put the same seat 6th among the 23 allocated, and the
   allocated orders agree seat-for-seat (23/23). The 1-position
   difference for git35 is exactly the one interleaved unallocated
   commit before it (position 6, git4); the second (position 11,
   git9) pushes every later allocated seat to a 2-position G lead.
   Any table crediting git35 as 6th of the full wave (or 7th of the
   allocated set) contradicts one of the two clocks. This meets the
   fill12 commit-order standard (`studies/own-fill12-burst-first-1210.md`)
   for a fourth consecutive git35 wave (predecessor counted third, G).
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `61db0ba` touches exactly one file (the predecessor study, 365
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `7b37e40`, and the diff `61db0ba`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it. Timezone warning
   measured this run: the raw author stamp reads
   2026-12-12T00:39:49-05:00; only the unix `%ct` conversion gives the
   UTC 05:39:49Z used here — reading the local stamp as UTC misplaces
   the commit by 5 hours.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps, the mirror leg and hub FIX rounds
   cannot be read. What is measurable: filed->commit 4125 s and
   filed->done 4359 s (D on a derived filed endpoint), and a labelled
   G->B commit->done lag of 234 s inside the wave range 188-245 s — a
   ~3-4 min flip-processing lag, not a per-row wait (lander-wave
   standard, `studies/lander-wave-batching-1210.md`). Git-side there
   is exactly one commit and no brief-404 damage to the deliverable,
   but hub FIX rounds stay unknown; claim stays bounded at "one git
   commit, hub rounds unknown".
4. **The seat zeroed, was counted, and was refilled — sixth cycle.**
   LANDED -> probe zero is 312 s (D on B); probe -> this refill row is
   +47 s (derived). Same drain-fill shape as the predecessor waves
   (179 s / +30 s in wave32, D on B carried by predecessor), now a sixth cycle for the same seat:
   fill19 row landed 01:27:06Z, fill17 row landed 02:13:00Z, fill24
   row landed 03:29:08Z, fill24b row landed 04:27:35Z, fill22 row
   landed 05:43:43Z (prior four carried by the predecessor, B), fill23
   row filed 05:49:42Z (derived). The loop fires on the probe freeze;
   whether the cadence is typical fleet-wide is not claimed from one
   seat.
5. **Clock discipline is what makes finding 1 possible — and the
   filename wave is not the landing wave.** The commit window (115 s,
   G) and done window (58 s, B) have different spans and cadences, yet
   agree on allocated order seat-for-seat. Subtracting them per-row as
   waits would invent a 188-245 s "wait" that is really flip
   processing, and would hide that this lag shrank 57 s across the
   wave because the B clock is compressed. Separately: the subject
   file is named `git35-wave32-landing-1212.md` because it audits
   wave32, but it *landed* in wave35 (`61db0ba`, position 7). Citing a
   study's wave by its filename misattributes its landing wave by one
   cycle.

Honest negatives: (a) subject-row SEEN/READY stamps, mirror leg and
any FIX rounds — n/p in this clone, not reconstructed; (b) the two
interleaved commits' done_at stamps (positions 6, 11) — n/p in
this brief; their slots are G-only; (c) the lander's LANDED-note sha
text itself — not read (no hub), replaced by the in-clone
diff/ancestor verification above; (d) freeze-time fleet state beyond
the brief's own words — B only, evidence only.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat,
   and state which denominator you mean.** Check: G commit-order
   position equals B done-order position for n/n allocated rows (here
   23/23 allocated agree; wave positions differ by the 2 interleaved
   unallocated commits), with the parent chain unbroken. Publish the
   lander's full flip list (row id + done stamp + evidence sha, 25/25)
   so interleaved PLAN/study commits cannot stay stamp-less in the
   brief; "6th" without "of 23 allocated" is a false wave position
   (fill12 standard, `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor, never by message — and
   convert `%ct` to UTC before comparing clocks.** Check:
   `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `61db0ba`); a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (4359 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md`).
4. **Keep the G->B lag labelled as processing, never as wait.** Here
   188-245 s across the wave (git35 234 s), shrinking 57 s because the
   B span is compressed; report it as the lander's flip lag. Any
   per-row "READY wait" built by subtracting clocks pools processing
   in as queueing (lander-wave standard,
   `studies/lander-wave-batching-1210.md`).
5. **Keep refill triggered on the probe freeze.** Here probe->refill
   was +47 s (derived) and the seat was counted zero 312 s after
   landing (D on B). Trigger on that freeze, never on a stale census;
   recount wide-vocabulary first.
6. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, done stamps, 05:48:55Z probe, freeze fleet state | 2026-12-12 | row `t_26121205494265e245` |
| 2 | Subject row's own work (predecessor study, T10 filing leg) | 2026-12-12 | `studies/git35-wave32-landing-1212.md:1-11,141` |
| 3 | Subject-row squash commit and wave chain, read this run | 2026-12-12 | `git show 61db0ba`; census freeze 2026-12-12T05:56:51Z |
| 4 | Segment-parent kit commit, read this run | 2026-12-12 | `git show 2ca394da` (committer 2026-12-12T05:28:00Z) |
| 5 | Same seat wave29 predecessor study (three cycles back) | 2026-12-12 | `studies/git35-wave29-landing-1212.md:1-11` |
| 6 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 7 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:29-40` |
| 8 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:51-59` |
| 9 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |

In-threshold dated sources: 9 (rows 1-9).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave35-landing-1212.md`
  -> 59 (>= 5, measured this run; branch
  `burst/t_26121205494265e245`, base HEAD `7b37e40`, same values on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave35-landing-1212.md`
  exits 0, `dated=13 oldest=2026-12-10 reference=2026-12-12`, no stale line.
- Suite: `python3 -m pytest -q` whole suite green, last line
  `5069 passed, 4 skipped, 309 xfailed in 105.00s (0:01:44)` (checker
  sub-agent run this row, re-run by the builder after the final edit).
  No new code or test
  file: the brief allocates this one study file only, and the CHECK +
  freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave35*` file, no
  `wave35` file in the tree).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave35-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave35-landing-1212.md (new; this file only)
