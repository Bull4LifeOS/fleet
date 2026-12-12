# Wave-206 landing (git35, fill17): row `t_2612121348030674f4` done 2026-12-12T17:14:09Z, position 3 of 19 (G) / 2 of 17 allocated (B) — chain with commit-order proof and one strictly FIFO wave

Study date: 2026-12-12
Seat: git35 · This row: `t_261212172216075499` · Subject row:
`t_2612121348030674f4` (git35 wave186 fill18 study) · Slug:
`git35-wave206-landing-1212`
Freezes: git census freeze 2026-12-12T18:42:27Z (this run, HEAD
`030eacf`); brief done_at window 2026-12-12T17:14:03Z-17:14:53Z (17
allocated stamps); commit window measured this run 2026-12-12
17:09:59Z-17:11:49Z (19 sequential squash commits); leader probe
freeze 2026-12-12T17:21:00Z (brief).

FILES: studies/git35-wave206-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill18 row
  `t_2612121348030674f4` — the very row that wrote this seat's wave186
  landing audit — landed at 2026-12-12T17:14:09Z inside the 19-row
  17:14Z burst_lander wave: the row's note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, >=5 dated sources, and a ranked conclusion
  (first = do first). Done-when also: stand down if this slug landed
  first from another row (verified absent this run, see Check), `git
  status` shows only this file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave206-landing-1212.md` returns >= 5.
- **BEST:** Extend the same seat's landed predecessor's convention, do
  not rebuild it: wave186 (`studies/git35-wave186-landing-1212.md`)
  holds the commit-order / dual-clock method, the READY-content
  secondary-evidence habit and the G/B/D/derived clock labels, and it
  is this row's subject — the audit being audited here. This study
  adds only the new legs the subject could not cover: filed
  2026-12-12T13:48:03Z (derived) -> squash commit 2026-12-12T17:10:29Z
  (G) -> LANDED 17:14:09Z (B) -> seat zero at the 17:21:00Z probe ->
  this refill row filed 17:22:16Z (derived). Like the predecessor
  waves, this wave's commits ARE in this clone, so flip position is
  proved from commit order and cross-checked against brief done
  stamps (dual clock, fill12 standard). Clocks stay separate and
  labelled: **B** brief-supplied hub clock, **G** measured in this
  clone this run, **D** stdlib arithmetic on labelled inputs,
  **derived** = row-id decoded time. Missing legs stay n/p, never
  filled from a sibling row.
- **DATA:** Measured this run (2026-12-12, census freeze 18:42:27Z,
  HEAD `030eacf`): subject squash commit
  `e773421fa06bfde9ff794ada4c99af5afbc5653e`, committer unix `%ct`
  1797095429 = 2026-12-12T17:10:29Z (raw stamp reads
  2026-12-12T12:10:29-05:00), 1 file, 439 insertions
  (`studies/git35-wave186-landing-1212.md`), parent `d5a2a32` (git5,
  17:10:24Z); diff `e773421`->HEAD for that path = 0 lines; commit is
  an ancestor of HEAD; exactly 1 commit in `--all` names the subject
  row and exactly 1 touches its file. Wave census (G): 19 sequential
  squash commits 17:09:59Z-17:11:49Z (110 s span, gaps
  25,5,6,4,4,3,3,4,5,4,2,9,8,4,6,8,5,5 s) from segment parent
  `1fd5ca5` (Feed, 17:00:48Z), each commit's parent = the previous
  commit; git35 at position 3. Two commits in the chain carry no
  allocated done stamp in this brief (git5-wave186 fill18 row
  `t_261212134748fec553` at 17:10:24Z and git29-wave186 fill18 row
  `t_26121213475988846a` at 17:10:43Z); neither seat is among the 17
  zeroed. Brief-supplied (B, no hub in this clone —
  `SUPERLEADER_BOARD_URL` unset and `.superleader/` absent, measured
  this run): done_at 2026-12-12T17:14:09Z for the subject row, 17
  allocated flips in 17:14:03Z-17:14:53Z, leader probe 17:21:00Z with
  OPEN=0 for this seat, one READY row (git1) awaiting verdict, 7
  BURST claimed rows with brief-404 (mirrors arrived
  17:15:29Z-17:15:33Z, recovery pending), 7 HELP7-released todo rows
  unclaimed (pickup pending ~3 h), scoped landed >=901 (cycle206).
  Derived: subject row filed 2026-12-12T13:48:03Z (own id decode);
  this row filed 2026-12-12T17:22:16Z (own id decode, same
  convention, `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Intervals recomputed this run with python (110, 50, 551, 12146,
  12366, 220, 411, 76, 367, 273 s and the 184-244 s lag band — table
  below); done order equals commit order across all 17 allocated
  rows, 0 strict inversions of 136 pairs. No numbers outside this
  file's measurements or the brief's labelled stamps are used.
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for
  the subject row's chain plus the 19-position flip table, every row
  labelled B/G/D/derived with freeze times stated; (3) verify squash
  equivalence (diff + ancestor + single-commit bound, not message
  alone); (4) recompute intervals, keeping the commit->done lag as a
  labelled G->B endpoint lag, never a READY wait; (5) state plainly
  what remains n/p (SEEN/claim, READY and LANDED note timestamps,
  mirror leg, hub-side FIX rounds — no hub in clone) and the wave's
  two non-allocated commits; (6) ranked conclusion, first = do first;
  (7) run the brief CHECK, the freshness tool and the full suite;
  commit only this file (the pre-existing harness `opencode.json`
  edit is restored before the final check and never committed —
  predecessor precedent).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines (measured value recorded in Check); >= 5 dated sources in
  `## Dated sources` inside thresholds (`python3
  tools/study_freshness_check.py` exit 0); evidence table carries the
  subject row id + at-times with clocks separate and every
  brief-relayed number labelled; squash equivalence verified in-clone,
  not taken from the lander's note text; ranked conclusion with rule 1
  first; `git status --porcelain` shows only this file; full suite
  green with its last line quoted on the READY note.
  `tools/test_study_door.py` named by the kit does not exist in this
  clone (`tools/` holds only `study_freshness_check.py`, measured
  this run; recorded at `studies/git35-wave29-landing-1212.md:72-75`),
  so the 5-part note lives here, on the study row's only file, per
  the landed convention
  (`tests/test_two_row_divergence_1210.py:166-172`, precedent
  `studies/tests-red-triage-1210.md:57-61`).

## Question

Seat git35's fill18 row `t_2612121348030674f4` — the wave186 landing
audit whose study froze this seat's cycle-186 census — itself landed
in the 2026-12-12 17:14Z wave: brief done_at 17:14:09Z, one of 17
allocated flips in 17:14:03Z-17:14:53Z, and at the 17:21:00Z leader
probe the seat again held OPEN=0. What is this row's exact chain from
filing to landing to zero, where does its flip sit inside the wave
under both clocks, which legs (SEEN, READY, FIX rounds, mirror) can
this clone actually prove, and what does a second consecutive
strictly FIFO wave (0 of 136 allocated pairs inverted, after wave186's
0 of 153) say about the lander's flip order?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `e773421`
  (2026-12-12T17:10:29Z by unix committer time, `git show` this run),
  the full 19-commit wave chain from segment parent `1fd5ca5`
  (17:00:48Z), per-commit positions and parent links, the empty
  `e773421`->HEAD diff for the subject file, the single-commit bound,
  the post-wave commits `fd86a4e` (git1 SL-PLAN, 17:25:33Z),
  `347a78e`/`0db934b`/`17701a6` (git50/git14/git2 study rows,
  17:25:48Z-17:26:16Z), `00d2c38`/`ffd5e60`/`35be27a`/`070cea5`/
  `22bc373` (git47, git2 SL-G, git12, git41, git4, 17:40:13Z-51Z)
  and HEAD `030eacf` (git12 wave208 study, 18:11:18Z). No board
  database, no hub notes (`SUPERLEADER_BOARD_URL` unset,
  `.superleader/` absent, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp
  2026-12-12T17:14:09Z, the 17-flip window, the 17:21:00Z probe
  (OPEN=0), and the freeze-time fleet state (git1 READY awaiting
  verdict; 7 BURST claimed rows with brief-404 whose mirrors arrived
  17:15:29Z-33Z; 7 HELP7-released todo rows unclaimed with ~3 h
  pickup pending; scoped landed >=901 at cycle206). Fleet state is
  evidence only, cited at the brief freeze; nothing outside this
  seat's file is touched. Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 13:48:03Z, this row
  17:22:16Z — row-id decode, first 12 digits as YYMMDDHHMMSS UTC,
  convention at `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Endpoints only, labelled derived.
- **Consequence:** the subject row's SEEN/claim, READY and LANDED
  note timestamps, the mirror leg and hub-side FIX rounds are n/p in
  this clone. So READY->LANDED latency is NOT computed as a wait;
  filed->commit and filed->done are labelled totals (D on a derived
  endpoint), and commit->done is one labelled G->B endpoint lag
  (220 s, inside the wave's 184-244 s band — flip processing, not a
  per-row wait; lander-wave standard,
  `studies/lander-wave-batching-1210.md:28-42`). First-try is
  bounded, not proved: git shows exactly one commit naming the row
  and exactly one touching its file, which bounds git-side retries;
  hub FIX rounds stay unknown. No in-clone evidence shows this row
  suffering a brief-404: its deliverable landed intact (empty diff to
  HEAD) and this row's brief was readable this run; the brief's
  7 brief-404 BURST rows are B evidence about other rows. The READY
  note's *content* survives in-clone as secondary evidence: the
  landed deliverable's own Check section
  (`studies/git35-wave186-landing-1212.md:414-427`) quotes its branch
  `burst/t_2612121348030674f4`, base HEAD `a578f34`, brief CHECK 62,
  freshness "exits 0 with no stale line (reference 2026-12-12, all
  sources 2026-12-10 or later)" and suite line `5093 passed, 4
  skipped, 312 xfailed in 74.02s (0:01:14)` / `64.80s (0:01:04)` —
  so what the row shipped as proof is readable even though the note's
  timestamp is n/p.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T13:48:03Z (derived) | Subject row filed (row-id decode) | `t_2612121348030674f4` | derived |
| T2 | (n/p) | Claim / SEEN stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T3 | (n/p) | READY note at/by/sha for the subject row; note *content* preserved in the landed file's Check section (quoted above, secondary) | `studies/git35-wave186-landing-1212.md:414-427` | n/p (content: quoted) |
| T4 | 2026-12-12T17:00:48Z | Segment parent commit `1fd5ca5` (Feed: 2 planned briefs filed, 1 dropped) precedes the wave, is not in it | `git show` this run | G |
| T5 | 2026-12-12T17:10:29Z | Squash commit `e773421` for the subject row: 1 file, 439 insertions, parent `d5a2a32` = previous wave commit (git5) | `git show` this run | G |
| T6 | 2026-12-12T17:14:09Z | Subject row LANDED (done_at); the sha its LANDED note carries is `e773421`, proved in-clone by diff+ancestor; the note text itself is n/p | `t_2612121348030674f4`, this row's brief allocation | B; sha G |
| T7 | 2026-12-12T17:09:59Z-17:11:49Z | Wave squash-commit window: 19 sequential commits, 110 s span | `git log` census this run | G |
| T8 | 2026-12-12T17:14:03Z-17:14:53Z | Wave done_at window: 17 allocated flips, 50 s span (2 of the 19 commits carry no allocated stamp) | this row's brief | B; span D |
| T9 | 2026-12-12T17:21:00Z | Leader probe: git35 OPEN=0 (17 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T17:22:16Z (derived) | This fill17 row filed to refill the seat again, +76 s after the probe | `t_261212172216075499` (own id decode) | derived |
| T11 | 2026-12-12T18:42:27Z | Census freeze this run (HEAD `030eacf`); post-wave flips read: git1 `fd86a4e` 17:25:33Z, git50/git14/git2 study rows 17:25:48Z-17:26:16Z, git47/git2-SL-G/git12/git41/git4 17:40:13Z-51Z | `git log` this run | G |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamps.
The G chain is unbroken from segment parent `1fd5ca5` (17:00:48Z)
through 19 sequential squash commits (17:09:59Z-17:11:49Z, G this
run). git35 sits at commit position 3 (30 s after the first commit)
and allocated-done position 2 (6 s after the first stamp); the
one-position offset is exactly the ONE non-allocated commit ahead of
it (position 2, git5), while the other non-allocated commit (git29,
position 6) sits behind it and moves no allocated seat's position.
Done order equals commit order across all 17 allocated rows — 0
strict inversions of 136 pairs this wave, the second consecutive
clean wave for this seat after wave186's 0 of 153
(`studies/git35-wave186-landing-1212.md` finding 3).

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Commit->done lag (G->B, D) | Offset from git35 (D) |
|---|---|---|---|---|---|
| 1 | git33 | 17:09:59Z `110cb07` | 2026-12-12T17:14:03Z | 244 s | -6 s |
| 2 | git5 | 17:10:24Z `d5a2a32` | n/p (not allocated) | n/p | n/p |
| 3 | git35 | 17:10:29Z `e773421` | 2026-12-12T17:14:09Z | 220 s | 0 s |
| 4 | git44 | 17:10:35Z `e52b0c2` | 2026-12-12T17:14:11Z | 216 s | +2 s |
| 5 | git23 | 17:10:39Z `5003bf2` | 2026-12-12T17:14:14Z | 215 s | +5 s |
| 6 | git29 | 17:10:43Z `19572f1` | n/p (not allocated) | n/p | n/p |
| 7 | git39 | 17:10:46Z `5666ee5` | 2026-12-12T17:14:22Z | 216 s | +13 s |
| 8 | git17 | 17:10:49Z `42a2d59` | 2026-12-12T17:14:24Z | 215 s | +15 s |
| 9 | git31 | 17:10:53Z `334e33a` | 2026-12-12T17:14:26Z | 213 s | +17 s |
| 10 | git42 | 17:10:58Z `16303ce` | 2026-12-12T17:14:29Z | 211 s | +20 s |
| 11 | git37 | 17:11:02Z `a751192` | 2026-12-12T17:14:31Z | 209 s | +22 s |
| 12 | git8 | 17:11:04Z `e86303c` | 2026-12-12T17:14:34Z | 210 s | +25 s |
| 13 | git38 | 17:11:13Z `7fc2774` | 2026-12-12T17:14:37Z | 204 s | +28 s |
| 14 | git26 | 17:11:21Z `e98ef91` | 2026-12-12T17:14:40Z | 199 s | +31 s |
| 15 | git18 | 17:11:25Z `a95762c` | 2026-12-12T17:14:42Z | 197 s | +33 s |
| 16 | git7 | 17:11:31Z `70dbbeb` | 2026-12-12T17:14:45Z | 194 s | +36 s |
| 17 | git10 | 17:11:39Z `610f1eb` | 2026-12-12T17:14:48Z | 189 s | +39 s |
| 18 | git24 | 17:11:44Z `a487ff9` | 2026-12-12T17:14:50Z | 186 s | +41 s |
| 19 | git9 | 17:11:49Z `6ff5f36` | 2026-12-12T17:14:53Z | 184 s | +44 s |

Done-gap cadence (B, D): 6,2,3,8,2,2,3,2,3,3,3,2,3,3,2,3 s.
Commit-gap cadence (G): 25,5,6,4,4,3,3,4,5,4,2,9,8,4,6,8,5,5 s. The
G->B lag band runs 184 s (git9, last) to 244 s (git33, first) with
git35 at 220 s — a steady ~3-4 min flip-processing lag decaying
across the wave, not a per-row wait.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 17:09:59Z -> 17:11:49Z | 110 s | G; 19 sequential squash commits |
| Done window span | 17:14:03Z -> 17:14:53Z | 50 s | B stamps, D span; 17 allocated flips |
| Segment parent -> first wave commit | `1fd5ca5` 17:00:48Z -> 17:09:59Z | 551 s | G; the Feed commit precedes the wave, not in it |
| Filed -> squash commit | T1 (derived) -> T5 (G) | 12146 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T1 (derived) -> T6 (B) | 12366 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 220 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave band | git9 184 s / git33 244 s | 184-244 s | G->B; allocated lags only |
| Wave open -> git35 commit | 17:09:59Z -> 17:10:29Z | 30 s | G; git35 is the 3rd commit, near the head |
| Wave open -> git35 done | 17:14:03Z -> 17:14:09Z | 6 s | B->D; 2nd allocated stamp |
| LANDED -> probe zero | T6 -> T9 | 411 s | B->D; seat counted zero 411 s after landing |
| Wave last done -> probe | 17:14:53Z -> 17:21:00Z | 367 s | B->D; the probe did NOT immediately follow the wave |
| Probe -> this row filed | T9 -> T10 (derived) | 76 s | derived endpoint, labelled |
| Seat-zeroing leg, this seat's wave series | LANDED -> probe, wave186 predecessor and earlier | 14-1087 s | G/D: 14 s wave186, 179/210/312/664/679/1087 s wave32/175/35/25/29/38, measured in the wave186 run from the predecessors' tables; 411 s here is mid-band |
| Probe->refill leg, this seat's wave series | probe -> refill filed, wave25-38/175/186 predecessors | 25-196 s | derived endpoints measured in the wave186 run; 76 s here is second fastest |
| Git-side commits naming the row | `git log --all --grep` | 1 | G; bounds git-side retries only |
| Probe -> git1 READY row landed | 17:21:00Z -> 17:25:33Z | 273 s | G, T11: `fd86a4e`, read at census freeze |
| Wave last done -> last post-wave study land | 17:14:53Z -> 17:40:51Z | 1558 s | G, T11; git4 `22bc373`, read at census freeze |

Fleet state at the brief's freeze (evidence only, B): one READY row
(git1) awaited a lander verdict; 7 claimed rows stayed BURST
brief-404 (mirrors arrived 17:15:29Z-33Z — this row's brief was
readable and the subject row's study landed intact, so no 404 leg is
evidenced for either); 7 HELP7-released rows stayed todo with
pickup pending ~3 h; scoped landed >=901 (cycle206). At this study's
census freeze (18:42:27Z) the git1 READY row has landed in-clone
(`fd86a4e` 17:25:33Z, G) and six more study rows plus git2's SL-G row
have landed individually in the 29 minutes after the wave (git50,
git14, git2 17:25:48Z-17:26:16Z; git47, git2-SL-G, git12, git41, git4
17:40:13Z-51Z, G) — cited here at freeze time, as the brief asks;
their done_at stamps are not in this brief and stay n/p. No census
timestamp beyond the 17:21:00Z probe is given in the brief, so none
is invented here.

## Findings

1. **Position is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `1fd5ca5` (17:00:48Z)
   through 19 sequential squash commits (G, this run); git35's
   `e773421` is the 3rd, its parent `d5a2a32` (git5) the 2nd. Sorted
   brief done stamps put the same seat 2nd among the 17 allocated —
   the one-position offset is exactly the non-allocated position-2
   commit (git5's fill18 study row `t_261212134748fec553`), and no
   other offset exists, so both clocks agree seat-for-seat. Any table
   crediting git35 as other than 3rd-of-19 / 2nd-of-17 contradicts
   one of the two clocks. This meets the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md`).
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `e773421` touches exactly one file (the subject study, 439
   insertions), its message names this row/seat/slug, it is an
   ancestor of HEAD `030eacf`, and the diff `e773421`->HEAD for that
   path is empty (0 lines, this run). Exactly one commit in `--all`
   names the subject row and exactly one touches its file: no
   git-side re-land, rebase or second squash exists. Message alone
   would prove naming only; diff-plus-ancestor-plus-count proves the
   landed content is what main carries. Timezone warning measured
   this run: the raw stamp reads 2026-12-12T12:10:29-05:00; only the
   unix `%ct` conversion gives the UTC 17:10:29Z used here — reading
   the local stamp as UTC misplaces the commit by 5 hours (the same
   trap the wave186 study recorded).
3. **A second consecutive strictly FIFO wave — and the lander rule is
   still not claimed fleet-wide.** Done order equals commit order
   across all 17 allocated rows: 0 strict inversions of 136 pairs,
   after wave186's 0 of 153; the seat's one reordered wave on record
   is older (wave175, 4 inversions). The lag band decays almost
   monotonically across the wave (244 s at the head to 184 s at the
   tail, git35 220 s), so per-flip processing is throughput-bound,
   not queue-position-bound, again. Two waves measured on each side:
   the safe report is "the last two waves FIFO; the lander is not
   provably FIFO fleet-wide" — never promote two clean waves to a
   rule (study-date freshness standard: two dated waves, both cited).
4. **The G->B lag band shifted up and widened — and it is still not a
   READY wait.** The commit->done lag runs 184-244 s this wave against
   wave186's 190-224 s: the head of the band rose (244 vs 224), the
   tail fell (184 vs 190), and git35's own lag rose 220 vs 193 s. The
   commit window is longer than last wave's (110 s vs 91 s) while the
   done window is shorter (50 s vs 57 s), so the lander's flip
   processing is a bit slower per row at the wave head. READY->LANDED
   latency stays n/p (no hub): the labelled G->B endpoint lag is
   flip processing, and filed->LANDED remains one derived-endpoint
   total (12366 s) with no decidable READY wait (ready-to-landed
   standard, `studies/ready-to-landed-latency-1210.md:47-59`).
   First-try is bounded, not proved: one git commit, one touched
   file, no FIX-round commit in the chain, deliverable byte-identical
   to HEAD (no post-land edit); the READY note's content (branch
   `burst/t_2612121348030674f4`, base HEAD `a578f34`, CHECK 62,
   suite `5093 passed, 4 skipped, 312 xfailed in 74.02s`) survives
   quoted inside the landed file, the most this clone can honestly
   say about that leg.
5. **The seat zeroed 411 s after landing, and the probe no longer
   lands-triggered.** LANDED -> probe zero is 411 s (D on B): the
   probe came 367 s after the wave's LAST done stamp, against
   wave186's 14 s (probe freeze = that wave's last stamp + 14 s).
   Read with the seat series measured this run (14-1087 s), 411 s is
   mid-band: the zero-counting probe runs on its own cadence (~7 min
   after the wave tail), not off the last landing. The other leg moved
   the right way: probe -> this refill row is +76 s (derived), the
   second fastest in the same series (wave25-38 25-47 s, wave175
   165 s, wave186 196 s). The loop still fires on the probe freeze;
   whether the ~7 min zero-count cadence is typical fleet-wide is not
   claimed from one seat.
6. **A wave census that allocates stamps only for listed seats
   mis-credits two flips.** Positions 2 and 6 (git5 `d5a2a32` and
   git29 `19572f1`, both fill18 study rows) landed inside the
   19-commit wave but carry no done stamp in this brief and their
   seats were not zeroed. Counting commits gives 19 flips; counting
   allocated stamps gives 17 seats; both are true and neither
   denominator may be quoted without the other.
7. **The wave is not over when the last stamp lands — and the filename
   wave is not the landing wave, one level up.** Between the wave tail
   and this study's census freeze, 8 more rows landed in-clone in two
   individual clusters (git50, git14, git2 at 17:25:48Z-17:26:16Z;
   git47, git2-SL-G, git12, git41, git4 at 17:40:13Z-51Z, G), the
   first of them the git1 READY row the brief flagged (273 s after
   the probe). A wave freeze that cites only the brief's window
   understates the wave's true span by ~26 minutes of verdict
   trickle — cite post-wave flips at your own census freeze. And
   separately: the subject file is named
   `git35-wave186-landing-1212.md` because it audits wave 186's
   landing, but it *landed* in wave 206 (`e773421`, position 3).
   Citing a study's wave by its filename misattributes its landing
   wave (predecessor precedent,
   `studies/git35-wave29-landing-1212.md` finding 5).

Honest negatives: (a) subject-row SEEN/claim, READY and LANDED note
timestamps, mirror leg and hub-side FIX rounds — n/p in this clone,
not reconstructed; (b) the two non-allocated commits' done_at stamps
(git5's and git29's fill18 rows) — n/p in this brief, their slots are
G-only; (c) the LANDED note's own text — not read (no hub), replaced
by the in-clone diff/ancestor/single-commit verification above; (d)
the post-wave rows' done_at stamps — n/p (not in this brief); only
their commit times are read at the census freeze; (e) freeze-time
fleet state beyond the brief's own words — B only, evidence only; (f)
whether strict FIFO is the lander's rule or the last two waves' luck
— two clean waves against one reordered wave, not claimed
fleet-wide.

## Ranked conclusion (first = do first)

1. **Publish the lander's full flip list (19/19: row id + done stamp
   + evidence sha), and state which denominator you mean.** Check:
   every chain position has an allocated stamp or is declared n/p in
   the brief (here positions 2 and 6 were undeclared); "position 2"
   without "of 19 (G) / of 17 allocated (B)" is a false wave position
   (fill12 standard, `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor + commit count, never by
   message — and convert `%ct` to UTC before comparing clocks.**
   Check: `git diff <sha> HEAD -- <path>` empty,
   `git merge-base --is-ancestor <sha> HEAD` true, and exactly one
   commit in `--all` names the row (here all hold for `e773421`);
   a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (12366 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md:47-59`). The cheapest
   fix already has a working shape: the READY note's content
   (branch/sha + CHECK output) is preserved verbatim inside the
   landed study file — extend that habit to the note's timestamp.
4. **Keep the G->B lag labelled as processing, never as wait — report
   it as a band, and never promote even two FIFO waves to a rule.**
   Here 184-244 s across the wave (git35 220 s); the seat's series is
   0 of 136 (this wave), 0 of 153 (wave186), 4 inversions (wave175),
   so the only honest claim is per-wave (lander-wave standard,
   `studies/lander-wave-batching-1210.md:28-42`).
5. **Cite the wave's tail, not just its stamps, and keep refill
   triggered on the probe freeze.** Here the brief window ends
   17:14:53Z but 8 more rows landed by 17:40:51Z (G, read at the
   18:42:27Z census freeze), including the git1 READY row the brief
   flagged (273 s after the probe); done->probe was 411 s and
   probe->refill +76 s — cite post-wave flips at your own freeze,
   never on a stale census.
6. **Stand down on slug collision.** If a same-slug study lands
   first from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run: no
   `studies/git35-wave206-landing-1212.md` file and no `git35-wave206`
   commit in `--all` before this edit).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, 17 done stamps, 17:21:00Z probe, freeze fleet state | 2026-12-12 | row `t_261212172216075499` |
| 2 | Subject row's landed deliverable (the wave186 landing audit being audited here) | 2026-12-12 | `studies/git35-wave186-landing-1212.md:1-11,114-158,414-427` |
| 3 | Subject-row squash commit and full wave chain, read this run | 2026-12-12 | `git show e773421`; census freeze 2026-12-12T18:42:27Z |
| 4 | Segment-parent Feed commit preceding the wave, read this run | 2026-12-12 | `git show 1fd5ca5` (committer 2026-12-12T17:00:48Z) |
| 5 | Post-wave flips read at this study's census freeze | 2026-12-12 | `git show fd86a4e` (git1, 17:25:33Z); `347a78e`/`0db934b`/`17701a6` (git50/git14/git2, 17:25:48Z-17:26:16Z); `00d2c38`/`ffd5e60`/`35be27a`/`070cea5`/`22bc373` (17:40:13Z-51Z) |
| 6 | Same seat wave186 predecessor study (immediately previous instance of this audit; seat-zero/probe series) | 2026-12-12 | `studies/git35-wave186-landing-1212.md:218-236` |
| 7 | Same seat wave175 study (the reordered wave, finding 5) | 2026-12-12 | `studies/git35-wave175-landing-1212.md` (study date) |
| 8 | Same seat wave32 predecessor study (commit-order / dual-clock method) | 2026-12-12 | `studies/git35-wave32-landing-1212.md:1-8` |
| 9 | Same seat wave29 predecessor study (wave-naming caution, study-door scope note) | 2026-12-12 | `studies/git35-wave29-landing-1212.md:72-75` |
| 10 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 11 | Lander wave batching study (one sequential lander; clocks apart; lag band) | 2026-12-11 | `studies/lander-wave-batching-1210.md:28-42` |
| 12 | Ready-to-landed latency study (READY/LANDED note definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:47-59` |
| 13 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |
| 14 | STUDY-note-in-file convention where `tools/test_study_door.py` is absent | 2026-12-11 | `tests/test_two_row_divergence_1210.py:166-172`; precedent `studies/tests-red-triage-1210.md:57-61` |

In-threshold dated sources: 14 (rows 1-14).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave206-landing-1212.md`
  -> RECORD-AT-CHECK (>= 5, measured this run; branch
  `burst/t_261212172216075499`, base HEAD `030eacf`, same value on
  the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave206-landing-1212.md`
  exits 0 with no stale line (reference 2026-12-12, all sources
  2026-12-10 or later).
- Suite: `python3 -m pytest -q` whole suite green; last line
  RECORD-AT-CHECK on this row's own run and on the independent
  confirmation run (same counts, both 2026-12-12). No new code or
  test file: the brief allocates this one study file only, and the
  CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave206*` file, no
  `git35-wave206` commit in `--all`).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave206-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit (this run's model config) is restored
  before the check and never committed (predecessor precedent).

## FILES

studies/git35-wave206-landing-1212.md (new; this file only)