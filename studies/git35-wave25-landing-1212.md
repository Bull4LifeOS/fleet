# Wave-25 landing (git35, fill24): row `t_261212013322d4c9b7` done 2026-12-12T02:13:00Z, position 6 of 25 — chain with commit-order proof

Study date: 2026-12-12
Seat: git35 · This row: `t_261212022432a6c568` · Subject row:
`t_261212013322d4c9b7` (git35-drainfill study, fill17) · Slug:
`git35-wave25-landing-1212`
Freezes: git census freeze 2026-12-12T02:57:45Z (this run, HEAD
`a6c0856`); brief wave window 2026-12-12T02:12:49Z-02:13:47Z (25 flips,
done_at stamps); leader probe freeze 2026-12-12T02:24:04Z (brief).

FILES: studies/git35-wave25-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill17 row
  `t_261212013322d4c9b7` landed at 2026-12-12T02:13:00Z in the 25-row
  02:13 landing wave: the row's note chain (claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  >=5 dated sources, ranked conclusion (first = do first). Done-when
  also: stand-down if this slug landed first from another row (verified
  absent this run, see Check), `git status` shows only this file added,
  and the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave25-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild
  it: `studies/git35-drainfill-landing-1212.md` (fill17) owns this
  subject row's own work and froze before its landing wave. This study
  adds only the leg that predecessor could not cover: filed 01:33:22Z
  (derived) -> squash commit -> LANDED 02:13:00Z -> zero at the
  02:24:04Z probe -> this refill row. Unlike the predecessor wave, this
  wave's commits ARE in this clone, so flip position can be proved from
  commit order and cross-checked against brief done stamps (fill12
  standard, dual clock). Clocks stay separate and labelled: **B**
  brief-supplied hub clock, **G** measured in this clone this run, **D**
  stdlib `datetime` arithmetic on labelled inputs, **derived** =
  row-id-decoded time, labelled wherever used. Missing legs stay n/p,
  never filled from a sibling row.
- **DATA:** Measured this run (2026-12-12, HEAD `a6c0856`, freeze
  02:57:45Z): subject commit `f3dae45` committer 2026-12-12T02:09:30Z,
  1 file, 279 insertions, parent `2c669cc` (`git show`); diff of that
  path `f3dae45`->HEAD = 0 lines; commit is ancestor of HEAD; exactly 1
  commit in `--all` names the subject row. Wave census (G): 25
  sequential squash commits 02:09:18Z-02:10:27Z from parent `73d1955`,
  each parent = previous commit; git35 at position 6. Brief-supplied
  (B, no hub access in this clone — `SUPERLEADER_BOARD_URL` unset,
  measured this run): done_at 2026-12-12T02:13:00Z for the subject row,
  25 flips in 02:12:49Z-02:13:47Z, 24 allocated done stamps, leader
  probe 02:24:04Z with OPEN=0 for this seat, 30 READY rows awaiting
  verdicts at freeze. Derived: subject row filed 01:33:22Z (predecessor
  T7, own id decode); this row filed 02:24:32Z (its id decode, same
  convention, `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Intervals recomputed this run with `python3 -c` (69 s, 58 s, 12 s,
  210 s, 2168 s, 2378 s, 664 s, 28 s — table below).
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for the
  subject row's chain plus the 25-position flip table, every row
  labelled B/G/D/derived with freeze times stated; (3) verify squash
  equivalence (diff + ancestor + parent chain, not message alone);
  (4) recompute intervals, including commit->done lag kept as a labelled
  G->B endpoint lag, never a READY wait; (5) state plainly what remains
  n/p (SEEN/READY stamps, FIX rounds — no hub in clone); (6) ranked
  conclusion, first = do first; (7) run brief CHECK, freshness tool and
  full suite; commit only this file (harness `opencode.json` edit
  restored, never committed — predecessor precedent).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines; >= 5 dated sources in `## Dated sources` inside thresholds
  (`python3 tools/study_freshness_check.py` exit 0); evidence table
  carries the subject row id + at-times with clocks separate and every
  brief-relayed number labelled; squash equivalence verified in-clone,
  not taken from the lander's note text; ranked conclusion with rule 1
  first; `git status --porcelain` shows only this file; full suite
  green with its last line quoted on the READY note.
  `tools/test_study_door.py` named by the kit does not exist in this
  clone (recorded at `studies/git35-drainfill-landing-1212.md:62-65`),
  so the 5-part note lives here, on the study row's only file, per the
  landed convention.

## Question

Seat git35's fill17 row `t_261212013322d4c9b7` — the drain-fill study of
the row that landed 2026-12-12T01:27:06Z — itself landed in the
2026-12-12T02:13 wave: brief done_at 02:13:00Z, one of 25 flips in
02:12:49Z-02:13:47Z, and at the 02:24:04Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, and
which legs (SEEN, READY, FIX rounds) can this clone actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `f3dae45`
  (2026-12-12T02:09:30Z, `git show` this run), the full 25-commit wave
  chain from parent `73d1955`, per-commit positions and parent links,
  and the empty `f3dae45`->HEAD diff for the subject file. No board
  database, no hub notes (`.superleader/` absent;
  `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T02:13:00Z,
  the 25-flip window, the 24 allocated done stamps, the 02:24:04Z probe
  (OPEN=0), and the freeze-time fleet state (30 READY rows awaiting
  verdicts, git15 PAUSED + its FIX row separate, 7 HELP-blocked rows).
  Fleet state is evidence only, cited at the brief freeze; nothing
  outside this seat's file is touched. Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 01:33:22Z via
  predecessor T7; this row 02:24:32Z via its own id decode). Endpoints
  only, labelled derived.
- **Consequence:** the subject row's SEEN and READY hub stamps, and any
  FIX rounds on it, are n/p in this clone. So READY->LANDED latency is
  NOT computed as a wait; filed->commit and filed->done are labelled
  totals (D on a derived endpoint), and commit->done is one labelled
  G->B endpoint lag (predecessor convention,
  `studies/git35-drainfill-landing-1212.md:95-99`). First-try cannot be
  proved from git alone: git shows exactly one commit naming the row,
  which bounds git-side retries, not hub-side FIX rounds.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T01:27:06Z | Predecessor's subject row landed (first flip of wave 2); the fill17 subject row is filed to study it | `t_261212004846a5a99e`; predecessor T4 | B (carried by predecessor) |
| T2 | 2026-12-12T01:33:22Z (derived) | Subject row filed (376 s after T1 lands) | `t_261212013322d4c9b7`, predecessor T7 | derived |
| T3 | (n/p) | SEEN / claim stamp for the subject row | no hub notes in clone | n/p |
| T4 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T5 | 2026-12-12T02:09:30Z | Squash commit `f3dae45` for the subject row: 1 file, 279 insertions, parent `2c669cc` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T02:13:00Z | Subject row LANDED (done_at), position 6 of 25 under both clocks; offset 0 s reference | `t_261212013322d4c9b7`, this row's brief allocation | B; position G+D |
| T7 | 2026-12-12T02:09:18Z-02:10:27Z | Wave squash-commit window: 25 sequential commits, 69 s span | `git log --all` census this run | G |
| T8 | 2026-12-12T02:12:49Z-02:13:47Z | Wave done_at window: 25 flips, 58 s span (24 allocated stamps + git2 slot, stamp n/p) | this row's brief | B; span D |
| T9 | 2026-12-12T02:24:04Z | Leader probe: git35 OPEN=0 (24 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T02:24:32Z (derived) | This fill24 row filed to refill the seat again, +28 s after the probe | `t_261212022432a6c568` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
two orders agree seat-for-seat across all 24 allocated rows. The one
commit with no brief stamp is position 3 (git2's SL-PLAN row
`t_261212015250a40174`): its done stamp is n/p in this brief, and it
sits inside the widest early done-gap (git14 02:12:51Z -> git47
02:12:55Z = 4 s, against a 2 s cadence) — consistent with the G slot,
not a stamp reconstructed here.

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git42 | 02:09:18Z `fc96b6a` | 2026-12-12T02:12:49Z | -11 s |
| 2 | git14 | 02:09:21Z `22575e3` | 2026-12-12T02:12:51Z | -9 s |
| 3 | git2 | 02:09:23Z `fcef317` | n/p (not allocated) | n/p |
| 4 | git47 | 02:09:26Z `8aa3610` | 2026-12-12T02:12:55Z | -5 s |
| 5 | git37 | 02:09:28Z `2c669cc` | 2026-12-12T02:12:58Z | -2 s |
| 6 | git35 | 02:09:30Z `f3dae45` | 2026-12-12T02:13:00Z | 0 s |
| 7 | git41 | 02:09:31Z `e6120e8` | 2026-12-12T02:13:02Z | +2 s |
| 8 | git11 | 02:09:33Z `b7d848f` | 2026-12-12T02:13:04Z | +4 s |
| 9 | git48 | 02:09:35Z `d9d1d00` | 2026-12-12T02:13:07Z | +7 s |
| 10 | git16 | 02:09:38Z `2b656b1` | 2026-12-12T02:13:10Z | +10 s |
| 11 | git33 | 02:09:40Z `756923c` | 2026-12-12T02:13:12Z | +12 s |
| 12 | git44 | 02:09:42Z `c4e817e` | 2026-12-12T02:13:14Z | +14 s |
| 13 | git18 | 02:09:59Z `b067e24` | 2026-12-12T02:13:17Z | +17 s |
| 14 | git45 | 02:10:02Z `9be0535` | 2026-12-12T02:13:20Z | +20 s |
| 15 | git17 | 02:10:04Z `a893564` | 2026-12-12T02:13:22Z | +22 s |
| 16 | git43 | 02:10:06Z `23f986f` | 2026-12-12T02:13:24Z | +24 s |
| 17 | git36 | 02:10:09Z `eaa42a5` | 2026-12-12T02:13:26Z | +26 s |
| 18 | git46 | 02:10:11Z `8722803` | 2026-12-12T02:13:29Z | +29 s |
| 19 | git49 | 02:10:13Z `9b686e2` | 2026-12-12T02:13:31Z | +31 s |
| 20 | git20 | 02:10:15Z `9bea0b4` | 2026-12-12T02:13:33Z | +33 s |
| 21 | git50 | 02:10:18Z `309d0ba` | 2026-12-12T02:13:35Z | +35 s |
| 22 | git7 | 02:10:20Z `fbebe4d` | 2026-12-12T02:13:38Z | +38 s |
| 23 | git34 | 02:10:22Z `44d01fa` | 2026-12-12T02:13:40Z | +40 s |
| 24 | git38 | 02:10:24Z `7fcf00f` | 2026-12-12T02:13:42Z | +42 s |
| 25 | git32 | 02:10:27Z `02e686e` | 2026-12-12T02:13:47Z | +47 s (last flip of the wave, brief) |

Gaps between consecutive allocated done stamps (D): 2,4,3,2,2,2,3,3,2,2,
3,3,2,2,2,3,2,2,2,3,2,2,5 s. Two wider gaps carry information the
allocation does not spell out: the 4 s gap at position 3 holds the G
git2 slot, and the commit clock shows a matching 17 s commit gap
before position 13 (02:09:42Z -> 02:09:59Z, G) against a 3 s done gap
there — the clocks run at different cadences but keep the same order.
The git5 commit `e61e76f` (02:11:31Z, parent `73d1955`, this run) is
NOT part of this sequential chain; the brief lists it among the 30
READY rows awaiting verdicts at freeze, a separate round-2 matter.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 02:09:18Z -> 02:10:27Z | 69 s | G; 25 sequential squash commits |
| Done window span | 02:12:49Z -> 02:13:47Z | 58 s | B stamps, D span; 25 flips (B count) |
| Window open -> git35 commit | 02:09:18Z -> 02:09:30Z | 12 s | G; git35 is 6th commit, not first |
| Window open -> git35 done | 02:12:49Z -> 02:13:00Z | 11 s | B->D; same slot under the hub clock |
| Filed -> squash commit | T2 (derived) -> T5 (G) | 2168 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T2 (derived) -> T6 (B) | 2378 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 210 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave ends | git42 first / git32 last | 211 s / 200 s | G->B; same ~3.5 min processing lag at both ends |
| LANDED -> probe zero | T6 -> T9 | 664 s | B->D; seat counted zero 664 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 28 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): 30 READY rows
still awaited lander verdicts (READYs 02:04-02:14Z, git5 round-2
`e61e76f` among them); git15's PAUSED row and its FIX row
`t_261212021054a428f4` are separate and untouched here; 7 HELP-blocked
rows stayed blocked. No separate census timestamp is given beyond the
02:24:04Z probe era, so none is invented here.

## Findings

1. **Position 6 of 25 is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `73d1955` through 25
   sequential squash commits (G, this run); git35's `f3dae45` is the
   6th, its parent `2c669cc` the 5th. Sorted brief done stamps put the
   same seat 6th among the 24 allocated (git2's position-3 stamp n/p).
   This meets the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md`) that the predecessor wave
   could not meet in-clone (predecessor finding 2, `n/p` G leg). Any
   table crediting git35 as earlier than 6th in this wave contradicts
   both clocks.
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `f3dae45` touches exactly one file (the predecessor study, 279
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `a6c0856`, and the diff `f3dae45`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps and hub FIX rounds cannot be read.
   What is measurable: filed->commit 2168 s and filed->done 2378 s (D on
   a derived filed endpoint), and a labelled G->B commit->done lag of
   210 s that matches the wave ends (211 s first, 200 s last) — a
   ~3.5 min flip-processing lag, not a per-row wait. Unlike git14 and
   git41 in this same wave (round-2 FIX recoveries per their brief
   allocations), git35's row is not flagged round-2 anywhere in this
   clone; claim stays bounded at "one git commit, hub rounds unknown".
4. **The seat zeroed, was counted, and was refilled — third cycle.**
   LANDED -> probe zero is 664 s (D on B); probe -> this refill row is
   +28 s (derived). Same drain-fill shape as the predecessor wave
   (346 s / +30 s there), now repeated for the same seat a second time
   running: fill19 row landed 01:27:06Z, fill17 row landed 02:13:00Z,
   fill24 row filed 02:24:32Z. The loop fires on the probe freeze;
   whether the cadence is typical fleet-wide is not claimed from one
   seat.
5. **Clock discipline is what makes finding 1 possible.** The commit
   window (69 s, G) and done window (58 s, B) have different spans and
   cadences, yet agree on order seat-for-seat. Subtracting them
   per-row as waits would invent a ~200 s "wait" that is really flip
   processing (lander-wave standard,
   `studies/lander-wave-batching-1210.md:32-40`); keeping them apart
   turns the same data into a position proof.

Honest negatives: (a) subject-row SEEN/READY stamps and any FIX
rounds — n/p in this clone, not reconstructed; (b) git2's done_at
stamp (position 3) — n/p in the brief; its slot is G-only; (c) the
lander's LANDED-note sha text itself — not read (no hub), replaced by
the in-clone diff/ancestor verification above; (d) freeze-time fleet
state beyond the brief's own words — B only, evidence only.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat.**
   Check: G commit-order position equals B done-order position for
   n/n allocated rows (here 24/24 allocated + 1 G-only slot), with the
   parent chain unbroken. Publish the lander's full flip list (row id +
   done stamp + evidence sha, 25/25) so the git2-class slot cannot stay
   stamp-less; position claims need a complete ordered list, not an
   allocation excerpt (fill12 standard,
   `studies/own-fill12-burst-first-1210.md:93-99`).
2. **Verify every squash by diff + ancestor, never by message.**
   Check: `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `f3dae45`). A message match proves naming; only the diff proves the
   landed bytes are what main carries.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (2378 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md:46-59`).
4. **Keep refill triggered on the probe freeze.** Here probe->refill
   was +28 s (derived) and the seat was counted zero 664 s after
   landing (D on B). Trigger on that freeze, never on a stale census;
   recount wide-vocabulary first.
5. **Label B/G/D/derived on every number and refuse n/p legs.** The
   210 s G->B lag, the 2168 s derived-endpoint leg and the git2 slot
   are each useful only while labelled; unlabelled, they poison every
   latency table built on them.
6. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, done stamps, 02:24:04Z probe, freeze fleet state | 2026-12-12 | row `t_261212022432a6c568` |
| 2 | Same seat predecessor study (subject row's own work, T7 filing leg) | 2026-12-12 | `studies/git35-drainfill-landing-1212.md:7-11,111` |
| 3 | Subject-row squash commit and wave chain, read this run | 2026-12-12 | `git show f3dae45`; census freeze 2026-12-12T02:57:45Z |
| 4 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 5 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:32-40` |
| 6 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:46-59` |
| 7 | Fill19/fill27 landed-rate study (wave census form) | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` (study date) |
| 8 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave25-landing-1212.md`
  -> >= 5 (measured this run; output quoted on the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave25-landing-1212.md`
  exits 0, reference 2026-12-12, no stale line.
- Suite: `python3 -m pytest -q` whole suite green (last line quoted on
  the READY note). No new code or test file: the brief allocates this
  one study file only, and the CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave25*` file).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave25-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave25-landing-1212.md (new; this file only)
