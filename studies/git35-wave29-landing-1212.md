# Wave-29 landing (git35, fill24b): row `t_261212022432a6c568` done 2026-12-12T03:29:08Z, position 9 of 25 — chain with commit-order proof

Study date: 2026-12-12
Seat: git35 · This row: `t_2612120341036bbef7` · Subject row:
`t_261212022432a6c568` (git35-wave25 study, fill24) · Slug:
`git35-wave29-landing-1212`
Freezes: git census freeze 2026-12-12T03:57:20Z (this run, HEAD
`a6574fd`); brief wave window 2026-12-12T03:28:45Z-03:29:55Z (25 flips,
done_at stamps); leader probe freeze 2026-12-12T03:40:27Z (brief).

FILES: studies/git35-wave29-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill24 row
  `t_261212022432a6c568` landed at 2026-12-12T03:29:08Z in the 25-row
  03:29 landing wave: the row's note chain (claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  >=5 dated sources, ranked conclusion (first = do first). Done-when
  also: stand-down if this slug landed first from another row (verified
  absent this run, see Check), `git status` shows only this file added,
  and the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave29-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild
  it: `studies/git35-wave25-landing-1212.md` (fill24) owns this subject
  row's own work and froze before its landing wave. This study adds only
  the leg that predecessor could not cover: filed 02:24:32Z (derived) ->
  squash commit -> LANDED 03:29:08Z -> zero at the 03:40:27Z probe ->
  this refill row. Like the predecessor wave, this wave's commits ARE in
  this clone, so flip position can be proved from commit order and
  cross-checked against brief done stamps (fill12 standard, dual
  clock). Clocks stay separate and labelled: **B** brief-supplied hub
  clock, **G** measured in this clone this run, **D** stdlib `datetime`
  arithmetic on labelled inputs, **derived** = row-id-decoded time,
  labelled wherever used. Missing legs stay n/p, never filled from a
  sibling row.
- **DATA:** Measured this run (2026-12-12, HEAD `a6574fd`, freeze
  03:57:20Z): subject commit `c262a96` committer 2026-12-12T03:25:15Z,
  1 file, 320 insertions, parent `278dd3b` (`git show`); diff of that
  path `c262a96`->HEAD = 0 lines; commit is ancestor of HEAD; exactly 1
  commit in `--all` names the subject row. Wave census (G): 25
  sequential squash commits 03:24:53Z-03:26:33Z from parent `355727a`,
  each parent = previous commit; git35 at position 9. Brief-supplied
  (B, no hub access in this clone — `SUPERLEADER_BOARD_URL` unset,
  measured this run): done_at 2026-12-12T03:29:08Z for the subject row,
  25 flips in 03:28:45Z-03:29:55Z, 24 allocated done stamps, leader
  probe 03:40:27Z with OPEN=0 for this seat, 7 READY rows still awaiting
  verdicts at freeze (git2/git3/git4/git5/git7/git8/git29). Derived:
  subject row filed 02:24:32Z (predecessor T10, own id decode); this
  row filed 03:41:03Z (its id decode, same convention,
  `tests/test_fill23_claim_to_land_1210.py:147-148`). Intervals
  recomputed this run with `python3 -c` (100 s, 70 s, 22 s, 23 s,
  3643 s, 3876 s, 233 s, 679 s, 36 s — table below).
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
  clone (recorded at `studies/git35-wave25-landing-1212.md:71-74`),
  so the 5-part note lives here, on the study row's only file, per the
  landed convention.

## Question

Seat git35's fill24 row `t_261212022432a6c568` — the wave-25 landing
study of the row that landed 2026-12-12T02:13:00Z — itself landed in the
2026-12-12T03:29 wave: brief done_at 03:29:08Z, one of 25 flips in
03:28:45Z-03:29:55Z, and at the 03:40:27Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, and
which legs (SEEN, READY, FIX rounds) can this clone actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `c262a96`
  (2026-12-12T03:25:15Z, `git show` this run), the full 25-commit wave
  chain from parent `355727a`, per-commit positions and parent links,
  and the empty `c262a96`->HEAD diff for the subject file. No board
  database, no hub notes (`.superleader/` absent;
  `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T03:29:08Z,
  the 25-flip window, the 24 allocated done stamps, the 03:40:27Z probe
  (OPEN=0), and the freeze-time fleet state (7 READY rows awaiting
  verdicts, git15 pause applied with its FIX landed on fleet main
  `405c3d3` — supervisor patch, proof pending next burst run, evidence
  only — and 7 HELP-blocked rows separate). Fleet state is evidence
  only, cited at the brief freeze; nothing outside this seat's file is
  touched. Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 02:24:32Z via
  predecessor T10; this row 03:41:03Z via its own id decode). Endpoints
  only, labelled derived.
- **Consequence:** the subject row's SEEN and READY hub stamps, and any
  FIX rounds on it, are n/p in this clone. So READY->LANDED latency is
  NOT computed as a wait; filed->commit and filed->done are labelled
  totals (D on a derived endpoint), and commit->done is one labelled
  G->B endpoint lag (predecessor convention,
  `studies/git35-wave25-landing-1212.md`). First-try cannot be proved
  from git alone: git shows exactly one commit naming the row, which
  bounds git-side retries, not hub-side FIX rounds.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T02:13:00Z | Predecessor's subject row landed (fill17 row, position 6 of that wave); the fill24 subject row is filed to study it | `t_261212013322d4c9b7`; predecessor T6 | B (carried by predecessor) |
| T2 | 2026-12-12T02:24:32Z (derived) | Subject row filed (692 s after T1 lands) | `t_261212022432a6c568`, predecessor T10 | derived |
| T3 | (n/p) | SEEN / claim stamp for the subject row | no hub notes in clone | n/p |
| T4 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T5 | 2026-12-12T03:25:15Z | Squash commit `c262a96` for the subject row: 1 file, 320 insertions, parent `278dd3b` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T03:29:08Z | Subject row LANDED (done_at), position 9 of 25 under both clocks; offset 0 s reference | `t_261212022432a6c568`, this row's brief allocation | B; position G+D |
| T7 | 2026-12-12T03:24:53Z-03:26:33Z | Wave squash-commit window: 25 sequential commits, 100 s span | `git log --all` census this run | G |
| T8 | 2026-12-12T03:28:45Z-03:29:55Z | Wave done_at window: 25 flips, 70 s span (24 allocated stamps + git6 slot, stamp n/p) | this row's brief | B; span D |
| T9 | 2026-12-12T03:40:27Z | Leader probe: git35 OPEN=0 (24 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T03:41:03Z (derived) | This fill24b row filed to refill the seat again, +36 s after the probe | `t_2612120341036bbef7` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
two orders agree seat-for-seat across all 24 allocated rows. The one
commit with no brief stamp is position 25 (git6's SL-G row
`t_2612120253140d8cbe`): its done stamp is n/p in this brief, and it
sits after the last allocated stamp (git24 03:29:51Z) inside the brief
window end 03:29:55Z — a 4 s gap against a 3 s cadence, consistent with
the G slot, not a stamp reconstructed here. The supervisor patch
`405c3d3` (2026-12-12T03:33:12Z, G, parent `8818f13` = position 25) is
NOT part of this sequential landing chain; the brief lists it as the
git15 FIX landed separately, proof pending the next burst run.

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git36 | 03:24:53Z `6fcf5e0` | 2026-12-12T03:28:45Z | -23 s |
| 2 | git13 | 03:24:56Z `5ce4a38` | 2026-12-12T03:28:48Z | -20 s |
| 3 | git26 | 03:24:58Z `08cce03` | 2026-12-12T03:28:51Z | -17 s |
| 4 | git49 | 03:25:01Z `dbba457` | 2026-12-12T03:28:54Z | -14 s |
| 5 | git39 | 03:25:04Z `a7e3029` | 2026-12-12T03:28:57Z | -11 s |
| 6 | git23 | 03:25:07Z `4f03f7a` | 2026-12-12T03:28:59Z | -9 s |
| 7 | git1 | 03:25:09Z `07ef445` | 2026-12-12T03:29:02Z | -6 s |
| 8 | git37 | 03:25:12Z `278dd3b` | 2026-12-12T03:29:05Z | -3 s |
| 9 | git35 | 03:25:15Z `c262a96` | 2026-12-12T03:29:08Z | 0 s |
| 10 | git38 | 03:25:18Z `246c51c` | 2026-12-12T03:29:11Z | +3 s |
| 11 | git34 | 03:25:21Z `38ed789` | 2026-12-12T03:29:14Z | +6 s |
| 12 | git46 | 03:25:25Z `d05d9b9` | 2026-12-12T03:29:17Z | +9 s |
| 13 | git33 | 03:25:31Z `6bbca5e` | 2026-12-12T03:29:20Z | +12 s |
| 14 | git32 | 03:25:35Z `6533d20` | 2026-12-12T03:29:23Z | +15 s |
| 15 | git43 | 03:25:38Z `a60d7a4` | 2026-12-12T03:29:26Z | +18 s |
| 16 | git27 | 03:25:41Z `e746074` | 2026-12-12T03:29:29Z | +21 s |
| 17 | git28 | 03:25:45Z `8658839` | 2026-12-12T03:29:32Z | +24 s |
| 18 | git21 | 03:25:48Z `eb0cfe7` | 2026-12-12T03:29:35Z | +27 s |
| 19 | git30 | 03:25:54Z `59dfaf8` | 2026-12-12T03:29:38Z | +30 s |
| 20 | git40 | 03:26:00Z `59c38b0` | 2026-12-12T03:29:41Z | +33 s |
| 21 | git50 | 03:26:11Z `3f1d0c0` | 2026-12-12T03:29:44Z | +36 s |
| 22 | git25 | 03:26:15Z `5cb792f` | 2026-12-12T03:29:46Z | +38 s |
| 23 | git22 | 03:26:27Z `55e7985` | 2026-12-12T03:29:49Z | +41 s |
| 24 | git24 | 03:26:31Z `1a1c07f` | 2026-12-12T03:29:51Z | +43 s |
| 25 | git6 | 03:26:33Z `8818f13` | n/p (not allocated) | n/p |

Gaps between consecutive allocated done stamps (D): 3,3,3,3,2,3,3,3,3,
3,3,3,3,3,3,3,3,3,3,3,2,3,2 s. Commit gaps (G): 3,2,3,3,3,2,3,3,3,3,
4,6,4,3,3,4,3,6,6,11,4,12,4,2 s. The commit clock widens late in the
wave (11 s before position 21, 12 s before position 23) while the done
clock holds a 2-3 s cadence — the clocks run at different cadences but
keep the same order.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 03:24:53Z -> 03:26:33Z | 100 s | G; 25 sequential squash commits |
| Done window span | 03:28:45Z -> 03:29:55Z | 70 s | B stamps + brief window end, D span; 25 flips (B count) |
| Window open -> git35 commit | 03:24:53Z -> 03:25:15Z | 22 s | G; git35 is 9th commit, not first |
| Window open -> git35 done | 03:28:45Z -> 03:29:08Z | 23 s | B->D; same slot under the hub clock |
| Filed -> squash commit | T2 (derived) -> T5 (G) | 3643 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T2 (derived) -> T6 (B) | 3876 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 233 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave ends | git36 first / git24 last allocated | 232 s / 200 s | G->B; same ~3.5 min processing lag at both ends (git6 stamp n/p) |
| LANDED -> probe zero | T6 -> T9 | 679 s | B->D; seat counted zero 679 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 36 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): 7 READY rows
still awaited lander verdicts (git2/git3/git4/git5/git7/git8/git29);
git15's pause was applied and its FIX landed on fleet main `405c3d3`
(supervisor patch, in-clone committer 2026-12-12T03:33:12Z, G; proof
pending next burst run per brief); 7 HELP-blocked rows stayed blocked,
separate from the landed ones (git13/git21/git28 blocked rows are their
seats' other rows). No separate census timestamp is given beyond the
03:40:27Z probe, so none is invented here.

## Findings

1. **Position 9 of 25 is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `355727a` through 25
   sequential squash commits (G, this run); git35's `c262a96` is the
   9th, its parent `278dd3b` the 8th. Sorted brief done stamps put the
   same seat 9th among the 24 allocated (git6's position-25 stamp n/p).
   This meets the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md`) for a second consecutive
   git35 wave. Any table crediting git35 as earlier than 9th in this
   wave contradicts both clocks.
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `c262a96` touches exactly one file (the predecessor study, 320
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `a6574fd`, and the diff `c262a96`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps and hub FIX rounds cannot be read.
   What is measurable: filed->commit 3643 s and filed->done 3876 s (D on
   a derived filed endpoint), and a labelled G->B commit->done lag of
   233 s that matches the wave start (232 s first) — a ~3.5 min
   flip-processing lag, not a per-row wait; the last allocated lag is
   200 s. Git-side there is exactly one commit, but hub FIX rounds stay
   unknown; claim stays bounded at "one git commit, hub rounds unknown".
4. **The seat zeroed, was counted, and was refilled — fourth cycle.**
   LANDED -> probe zero is 679 s (D on B); probe -> this refill row is
   +36 s (derived). Same drain-fill shape as the predecessor wave
   (664 s / +28 s there), now a fourth cycle for the same seat: fill19
   row landed 01:27:06Z, fill17 row landed 02:13:00Z, fill24 row landed
   03:29:08Z, fill24b row filed 03:41:03Z. The loop fires on the probe
   freeze; whether the cadence
   is typical fleet-wide is not claimed from one seat.
5. **Clock discipline is what makes finding 1 possible.** The commit
   window (100 s, G) and done window (70 s, B) have different spans and
   cadences, yet agree on order seat-for-seat. Subtracting them
   per-row as waits would invent a ~200-233 s "wait" that is really flip
   processing (lander-wave standard,
   `studies/lander-wave-batching-1210.md:32-40`); keeping them apart
   turns the same data into a position proof. The widening late commit
   gaps (up to 12 s) against a steady 2-3 s done cadence show the hub
   clock absorbing commit-clock slack.

Honest negatives: (a) subject-row SEEN/READY stamps and any FIX
rounds — n/p in this clone, not reconstructed; (b) git6's done_at
stamp (position 25) — n/p in the brief; its slot is G-only; (c) the
lander's LANDED-note sha text itself — not read (no hub), replaced by
the in-clone diff/ancestor verification above; (d) freeze-time fleet
state beyond the brief's own words — B only, evidence only.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat.**
   Check: G commit-order position equals B done-order position for
   n/n allocated rows (here 24/24 allocated + 1 G-only slot), with the
   parent chain unbroken. Publish the lander's full flip list (row id +
   done stamp + evidence sha, 25/25) so the git6-class slot cannot stay
   stamp-less; position claims need a complete ordered list, not an
   allocation excerpt (fill12 standard,
   `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor, never by message.**
   Check: `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `c262a96`). A message match proves naming; only the diff proves the
   landed bytes are what main carries.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (3876 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md:46-59`).
4. **Keep refill triggered on the probe freeze.** Here probe->refill
   was +36 s (derived) and the seat was counted zero 679 s after
   landing (D on B). Trigger on that freeze, never on a stale census;
   recount wide-vocabulary first.
5. **Label B/G/D/derived on every number and refuse n/p legs.** The
   233 s G->B lag, the 3643 s derived-endpoint leg and the git6 slot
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
| 1 | This row's brief: wave window, done stamps, 03:40:27Z probe, freeze fleet state | 2026-12-12 | row `t_2612120341036bbef7` |
| 2 | Same seat predecessor study (subject row's own work, T10 filing leg) | 2026-12-12 | `studies/git35-wave25-landing-1212.md:1-11,125` |
| 3 | Subject-row squash commit and wave chain, read this run | 2026-12-12 | `git show c262a96`; census freeze 2026-12-12T03:57:20Z |
| 4 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 5 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:32-40` |
| 6 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:46-59` |
| 7 | Fill19/fill27 landed-rate study (wave census form) | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` (study date) |
| 8 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave29-landing-1212.md`
  -> 58 (>= 5, measured this run; branch
  `burst/t_2612120341036bbef7`, base HEAD `a6574fd`, same values on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave29-landing-1212.md`
  exits 0, `dated=11 oldest=2026-12-10 reference=2026-12-12`, no stale line.
- Suite: `python3 -m pytest -q` whole suite green, last line
  `5069 passed, 4 skipped, 309 xfailed in 174.52s (0:02:54)` (checker
  sub-agent run this row; re-run after final edit). No new code or test
  file: the brief allocates this
  one study file only, and the CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave29*` file, no
  `wave29` commit subject in `--all`).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave29-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave29-landing-1212.md (new; this file only)
