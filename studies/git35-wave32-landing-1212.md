# Wave-32 landing (git35, fill22): row `t_2612120341036bbef7` done 2026-12-12T04:27:35Z, position 22 of 25 (G) / 19 of 22 allocated (B) — chain with commit-order proof

Study date: 2026-12-12
Seat: git35 · This row: `t_261212043104c9fd64` · Subject row:
`t_2612120341036bbef7` (git35-wave29 study, fill24b) · Slug:
`git35-wave32-landing-1212`
Freezes: git census freeze 2026-12-12T04:56:15Z (this run, HEAD
`f4ea304`); brief wave window 2026-12-12T04:26:47Z-04:27:41Z (25 flips,
done_at stamps); leader probe freeze 2026-12-12T04:30:34Z (brief).

FILES: studies/git35-wave32-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill24b row
  `t_2612120341036bbef7` landed at 2026-12-12T04:27:35Z in the 25-row
  04:27 landing wave: the row's note chain (claim/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Done-when also: stand-down if this slug
  landed first from another row (verified absent this run, see Check),
  `git status` shows only this file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave32-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild
  it: `studies/git35-wave29-landing-1212.md` (fill24b) owns this subject
  row's own work and froze before its landing wave. This study adds only
  the leg that predecessor could not cover: filed 03:41:03Z (derived) ->
  squash commit -> LANDED 04:27:35Z -> zero at the 04:30:34Z probe ->
  this refill row. Like the predecessor wave, this wave's commits ARE in
  this clone, so flip position can be proved from commit order and
  cross-checked against brief done stamps (fill12 standard, dual
  clock). Clocks stay separate and labelled: **B** brief-supplied hub
  clock, **G** measured in this clone this run, **D** stdlib `datetime`
  arithmetic on labelled inputs, **derived** = row-id-decoded time,
  labelled wherever used. Missing legs stay n/p, never filled from a
  sibling row. Naming trap kept explicit: study files are named for the
  wave they audit, not the wave that lands them — the subject file
  `git35-wave29-landing-1212.md` landed in wave32.
- **DATA:** Measured this run (2026-12-12, HEAD `f4ea304`, freeze
  04:56:15Z): subject commit `3a34c26` committer 2026-12-12T04:24:55Z
  (unix `%ct`, UTC; the raw stamp reads 2026-12-11T23:24:55-05:00),
  1 file, 330 insertions, parent `f1afd6c` (`git show`); diff of that
  path `3a34c26`->HEAD = 0 lines; commit is ancestor of HEAD; exactly 1
  commit in `--all` names the subject row. Wave census (G): 25
  sequential squash commits 04:24:18Z-04:25:00Z from parent `3adb381`
  (the git15 FIX patch, 04:14:26Z), each parent = previous commit;
  git35 at position 22. Three interleaved commits carry no stamp in
  this brief (positions 11, 13, 14). Brief-supplied (B, no hub access
  in this clone — `SUPERLEADER_BOARD_URL` unset, measured this run):
  done_at 2026-12-12T04:27:35Z for the subject row, 25 flips in
  04:26:47Z-04:27:41Z, 22 allocated done stamps, leader probe
  04:30:34Z with OPEN=0 for this seat, 11 READY rows still awaiting
  verdicts at freeze, fill16's 16 claimed-stuck brief-404 rows (mirror
  lag, evidence only), git15 FIX closed on fleet main `3adb381`, and
  7 HELP-blocked rows separate. Derived: subject row filed 03:41:03Z
  (predecessor T10, own id decode); this row filed 04:31:04Z (its id
  decode, same convention,
  `tests/test_fill23_claim_to_land_1210.py:147-148`). Intervals
  recomputed this run with `python3 -c` (42 s, 54 s, 37 s, 48 s,
  2632 s, 2792 s, 160 s, 179 s, 30 s — table below).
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
  clone (recorded at `studies/git35-wave29-landing-1212.md:72-75`),
  so the 5-part note lives here, on the study row's only file, per the
  landed convention.

## Question

Seat git35's fill24b row `t_2612120341036bbef7` — the wave-29 landing
study of the row that landed 2026-12-12T03:29:08Z — itself landed in the
2026-12-12T04:27 wave: brief done_at 04:27:35Z, one of 25 flips in
04:26:47Z-04:27:41Z, and at the 04:30:34Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, and
which legs (SEEN, READY, FIX rounds, mirror/brief-404) can this clone
actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `3a34c26`
  (2026-12-12T04:24:55Z by unix committer time, `git show` this run),
  the full 25-commit wave chain from parent `3adb381`, per-commit
  positions and parent links, and the empty `3a34c26`->HEAD diff for
  the subject file. No board database, no hub notes (`.superleader/`
  absent; `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T04:27:35Z,
  the 25-flip window, the 22 allocated done stamps, the 04:30:34Z probe
  (OPEN=0), and the freeze-time fleet state (11 READY rows awaiting
  verdicts, fill16's 16 claimed-stuck BURST brief-404 rows on mirror
  lag, git15's FIX closed on fleet main `3adb381` — orchestrator resume
  pending engine, evidence only — and 7 HELP-blocked rows separate).
  Fleet state is evidence only, cited at the brief freeze; nothing
  outside this seat's file is touched. Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 03:41:03Z via
  predecessor T10; this row 04:31:04Z via its own id decode). Endpoints
  only, labelled derived.
- **Consequence:** the subject row's SEEN/claim, mirror and READY hub
  stamps, and any FIX rounds on it, are n/p in this clone. So
  READY->LANDED latency is NOT computed as a wait; filed->commit and
  filed->done are labelled totals (D on a derived endpoint), and
  commit->done is one labelled G->B endpoint lag (predecessor
  convention, `studies/git35-wave29-landing-1212.md`). First-try cannot
  be proved from git alone: git shows exactly one commit naming the
  row, which bounds git-side retries, not hub-side FIX rounds. No
  in-clone evidence shows the subject row suffering a brief-404: its
  deliverable landed intact (empty diff to HEAD), and the fill16
  brief-404 cohort is B evidence about other rows, not this one.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T03:29:08Z | Predecessor's subject row landed (fill24 row, position 9 of the wave29 wave); the fill24b subject row is filed to study it | `t_261212022432a6c568`; predecessor T6 | B (carried by predecessor, G position) |
| T2 | 2026-12-12T03:41:03Z (derived) | Subject row filed (715 s after T1 lands) | `t_2612120341036bbef7`, predecessor T10 | derived |
| T3 | (n/p) | SEEN / claim / mirror stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T4 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T5 | 2026-12-12T04:24:55Z | Squash commit `3a34c26` for the subject row: 1 file, 330 insertions, parent `f1afd6c` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T04:27:35Z | Subject row LANDED (done_at), position 22 of 25 under G, 19 of 22 allocated under B; offset 0 s reference | `t_2612120341036bbef7`, this row's brief allocation | B; positions G+D |
| T7 | 2026-12-12T04:24:18Z-04:25:00Z | Wave squash-commit window: 25 sequential commits, 42 s span | `git log --all` census this run | G |
| T8 | 2026-12-12T04:26:47Z-04:27:41Z | Wave done_at window: 25 flips, 54 s span (22 allocated stamps + 3 interleaved stamps n/p) | this row's brief | B; span D |
| T9 | 2026-12-12T04:30:34Z | Leader probe: git35 OPEN=0 (22 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T04:31:04Z (derived) | This fill22 row filed to refill the seat again, +30 s after the probe | `t_261212043104c9fd64` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
G order restricted to the 22 allocated rows equals the B order
seat-for-seat (22/22, measured this run). The three commits with no
stamp in this brief sit interleaved, not at the tail: position 11
(git8 SL-PLAN `f392097`, row `t_261212035314ef4d4a`), position 13
(git2 `cf2d564`, row `t_2612120351486f3969`) and position 14 (git9
SL-PLAN `ab61862`, row `t_261212035314a0cd39`). All three precede
git35, which is exactly why its G position (22) exceeds its allocated
B position (19) by 3. Their done stamps stay n/p in this brief; no
stamp is reconstructed for them here. The git15 FIX patch `3adb381`
(2026-12-12T04:14:26Z, G) is the segment's parent, landed 592 s before
the first wave commit; the brief lists it as a separate closed FIX
(orchestrator resume pending engine, evidence only), not a wave flip.

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git32 | 04:24:18Z `eef03fd` | 2026-12-12T04:26:47Z | -48 s |
| 2 | git28 | 04:24:20Z `8e9677b` | 2026-12-12T04:26:49Z | -46 s |
| 3 | git45 | 04:24:23Z `54610a3` | 2026-12-12T04:26:52Z | -43 s |
| 4 | git38 | 04:24:25Z `43a710a` | 2026-12-12T04:26:54Z | -41 s |
| 5 | git31 | 04:24:27Z `10432f7` | 2026-12-12T04:26:57Z | -38 s |
| 6 | git39 | 04:24:28Z `95fc788` | 2026-12-12T04:26:59Z | -36 s |
| 7 | git13 | 04:24:30Z `dbef623` | 2026-12-12T04:27:01Z | -34 s |
| 8 | git43 | 04:24:31Z `cf96fd0` | 2026-12-12T04:27:03Z | -32 s |
| 9 | git49 | 04:24:33Z `ff3039e` | 2026-12-12T04:27:07Z | -28 s |
| 10 | git50 | 04:24:35Z `4890b43` | 2026-12-12T04:27:09Z | -26 s |
| 11 | git8 (PLAN) | 04:24:37Z `f392097` | n/p (not allocated) | n/p |
| 12 | git44 | 04:24:38Z `fad9ff4` | 2026-12-12T04:27:14Z | -21 s |
| 13 | git2 | 04:24:40Z `cf2d564` | n/p (not allocated) | n/p |
| 14 | git9 (PLAN) | 04:24:41Z `ab61862` | n/p (not allocated) | n/p |
| 15 | git26 | 04:24:43Z `cad1420` | 2026-12-12T04:27:20Z | -15 s |
| 16 | git11 | 04:24:45Z `9b8a6fe` | 2026-12-12T04:27:22Z | -13 s |
| 17 | git40 | 04:24:46Z `90e1049` | 2026-12-12T04:27:25Z | -10 s |
| 18 | git30 | 04:24:48Z `b08d92b` | 2026-12-12T04:27:27Z | -8 s |
| 19 | git27 | 04:24:50Z `b9cc078` | 2026-12-12T04:27:29Z | -6 s |
| 20 | git46 | 04:24:52Z `e762be1` | 2026-12-12T04:27:31Z | -4 s |
| 21 | git25 | 04:24:53Z `f1afd6c` | 2026-12-12T04:27:33Z | -2 s |
| 22 | git35 | 04:24:55Z `3a34c26` | 2026-12-12T04:27:35Z | 0 s |
| 23 | git29 | 04:24:56Z `3035305` | 2026-12-12T04:27:37Z | +2 s |
| 24 | git12 | 04:24:58Z `e355685` | 2026-12-12T04:27:39Z | +4 s |
| 25 | git23 | 04:25:00Z `8cf267b` | 2026-12-12T04:27:41Z | +6 s |

Gaps between consecutive allocated done stamps (D): 2,3,2,3,2,2,2,4,2,
5,6,2,3,2,2,2,2,2,2,2,2 s. The 4 s, 5 s and 6 s gaps fall exactly where
the three unallocated commits interleave (git49->git50 neighbourhood
excepted, see table) — the B clock's slack matches the G clock's
interleaved slots. Commit gaps (G): 2,3,2,2,1,2,1,2,2,2,1,2,1,2,2,1,
2,2,2,1,2,1,2,2 s. The G->B endpoint lag widens monotonically across
the allocated rows, 149 s (git32) to 161 s (git23), git35 at 160 s —
a steady ~2.5 min flip-processing lag, not a per-row wait.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 04:24:18Z -> 04:25:00Z | 42 s | G; 25 sequential squash commits |
| Done window span | 04:26:47Z -> 04:27:41Z | 54 s | B stamps, D span; 25 flips (B count) |
| Window open -> git35 commit | 04:24:18Z -> 04:24:55Z | 37 s | G; git35 is 22nd commit, not first |
| Window open -> git35 done | 04:26:47Z -> 04:27:35Z | 48 s | B->D; 19th allocated stamp |
| Filed -> squash commit | T2 (derived) -> T5 (G) | 2632 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T2 (derived) -> T6 (B) | 2792 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 160 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave range | git32 first / git23 last allocated | 149 s / 161 s | G->B; allocated lags 149-161 s, monotonic |
| Segment parent -> first wave commit | `3adb381` 04:14:26Z -> 04:24:18Z | 592 s | G; git15 FIX patch precedes the wave, not in it |
| LANDED -> probe zero | T6 -> T9 | 179 s | B->D; seat counted zero 179 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 30 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): 11 READY rows
still awaited lander verdicts; fill16's 16 rows stayed claimed-stuck on
BURST brief-404 (mirror lag — this row's brief was readable and the
subject row's study landed intact, so no 404 leg is evidenced for
either); git15's FIX was closed with fleet main `3adb381` (in-clone
committer 2026-12-12T04:14:26Z, G; orchestrator resume pending engine
per brief); 7 HELP-blocked rows stayed blocked, separate from the
landed ones (git13/git28/git29 blocked rows are their seats' other
rows). No separate census timestamp is given beyond the 04:30:34Z
probe, so none is invented here.

## Findings

1. **Position 22 of 25 is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `3adb381` through 25
   sequential squash commits (G, this run); git35's `3a34c26` is the
   22nd, its parent `f1afd6c` (git25) the 21st. Sorted brief done
   stamps put the same seat 19th among the 22 allocated, and the
   allocated orders agree seat-for-seat (22/22). The 3-position
   difference is exactly the three interleaved unallocated commits
   (positions 11, 13, 14, all before git35), not a clock disagreement.
   Any table crediting git35 as 19th of the full wave (or 22nd of the
   allocated set) contradicts one of the two clocks. This meets the
   fill12 commit-order standard (`studies/own-fill12-burst-first-1210.md`)
   for a third consecutive git35 wave.
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `3a34c26` touches exactly one file (the predecessor study, 330
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `f4ea304`, and the diff `3a34c26`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it. Timezone warning
   measured this run: the raw author stamp reads
   2026-12-11T23:24:55-05:00; only the unix `%ct` conversion gives the
   UTC 04:24:55Z used here — reading the local stamp as UTC misplaces
   the commit by 5 hours.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps, the mirror leg and hub FIX rounds
   cannot be read. What is measurable: filed->commit 2632 s and
   filed->done 2792 s (D on a derived filed endpoint), and a labelled
   G->B commit->done lag of 160 s inside the wave range 149-161 s — a
   ~2.5 min flip-processing lag, not a per-row wait (lander-wave
   standard, `studies/lander-wave-batching-1210.md`). Git-side there
   is exactly one commit and no brief-404 damage to the deliverable,
   but hub FIX rounds stay unknown; claim stays bounded at "one git
   commit, hub rounds unknown".
4. **The seat zeroed, was counted, and was refilled — fifth cycle.**
   LANDED -> probe zero is 179 s (D on B); probe -> this refill row is
   +30 s (derived). Same drain-fill shape as the predecessor waves
   (679 s / +36 s in wave29), now a fifth cycle for the same seat:
   fill19 row landed 01:27:06Z, fill17 row landed 02:13:00Z, fill24 row
   landed 03:29:08Z, fill24b row landed 04:27:35Z, fill22 row filed
   04:31:04Z. The loop fires on the probe freeze; whether the cadence
   is typical fleet-wide is not claimed from one seat.
5. **Clock discipline is what makes finding 1 possible — and the
   filename wave is not the landing wave.** The commit window (42 s,
   G) and done window (54 s, B) have different spans and cadences, yet
   agree on allocated order seat-for-seat. Subtracting them per-row as
   waits would invent a 149-161 s "wait" that is really flip
   processing. Separately: the subject file is named
   `git35-wave29-landing-1212.md` because it audits wave29, but it
   *landed* in wave32 (`3a34c26`, position 22). Citing a study's wave
   by its filename misattributes its landing wave by one cycle.

Honest negatives: (a) subject-row SEEN/READY stamps, mirror leg and
any FIX rounds — n/p in this clone, not reconstructed; (b) the three
interleaved commits' done_at stamps (positions 11, 13, 14) — n/p in
this brief; their slots are G-only; (c) the lander's LANDED-note sha
text itself — not read (no hub), replaced by the in-clone
diff/ancestor verification above; (d) freeze-time fleet state beyond
the brief's own words — B only, evidence only.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat,
   and state which denominator you mean.** Check: G commit-order
   position equals B done-order position for n/n allocated rows (here
   22/22 allocated agree; wave positions differ by the 3 interleaved
   unallocated commits), with the parent chain unbroken. Publish the
   lander's full flip list (row id + done stamp + evidence sha, 25/25)
   so interleaved PLAN/study commits cannot stay stamp-less in the
   brief; "19th" without "of 22 allocated" is a false wave position
   (fill12 standard, `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor, never by message — and
   convert `%ct` to UTC before comparing clocks.** Check:
   `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `3a34c26`); a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (2792 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md`).
4. **Keep the G->B lag labelled as processing, never as wait.** Here
   149-161 s monotonic across the wave (git35 160 s); report it as the
   lander's flip lag. Any per-row "READY wait" built by subtracting
   clocks pools processing in as queueing (lander-wave standard,
   `studies/lander-wave-batching-1210.md`).
5. **Keep refill triggered on the probe freeze.** Here probe->refill
   was +30 s (derived) and the seat was counted zero 179 s after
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
| 1 | This row's brief: wave window, done stamps, 04:30:34Z probe, freeze fleet state | 2026-12-12 | row `t_261212043104c9fd64` |
| 2 | Same seat predecessor study (subject row's own work, T10 filing leg) | 2026-12-12 | `studies/git35-wave29-landing-1212.md:1-11,128` |
| 3 | Subject-row squash commit and wave chain, read this run | 2026-12-12 | `git show 3a34c26`; census freeze 2026-12-12T04:56:15Z |
| 4 | Segment-parent git15 FIX patch commit, read this run | 2026-12-12 | `git show 3adb381` (committer 2026-12-12T04:14:26Z) |
| 5 | Same seat wave25 predecessor study (two cycles back) | 2026-12-12 | `studies/git35-wave25-landing-1212.md:1-11` |
| 6 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 7 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:28-42` |
| 8 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:47-59` |
| 9 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |

In-threshold dated sources: 9 (rows 1-9).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave32-landing-1212.md`
  -> 59 (>= 5, measured this run; branch
  `burst/t_261212043104c9fd64`, base HEAD `f4ea304`, same values on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave32-landing-1212.md`
  exits 0, `dated=13 oldest=2026-12-10 reference=2026-12-12`, no stale line.
- Suite: `python3 -m pytest -q` whole suite green, last line
  `5069 passed, 4 skipped, 309 xfailed in 159.52s (0:02:39)` (checker
  sub-agent run this row, re-run by the builder after the final edit).
  No new code or test
  file: the brief allocates this one study file only, and the CHECK +
  freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave32*` file, no
  `wave32` file in the tree).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave32-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave32-landing-1212.md (new; this file only)
