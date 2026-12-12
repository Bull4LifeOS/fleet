# Wave-175 landing (git35, fill23): row `t_2612121034266ea35e` done 2026-12-12T11:43:08Z, position 3 of 25 — chain with commit-order proof and one tail reordering

Study date: 2026-12-12
Seat: git35 · This row: `t_261212114923ae23d0` · Subject row:
`t_2612121034266ea35e` (git35 pool-health charter study, fill38) · Slug:
`git35-wave175-landing-1212`
Freezes: git census freeze 2026-12-12T13:26:22Z (this run, HEAD
`43a2505`); brief wave window 2026-12-12T11:39:53Z-11:40:53Z (25 squash
commits, author time) and 2026-12-12T11:42:44Z-11:44:47Z (25 done_at
stamps); leader probe freeze 2026-12-12T11:46:38Z (brief).

FILES: studies/git35-wave175-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill38 row
  `t_2612121034266ea35e` landed at 2026-12-12T11:43:08Z in the 25-row
  11:42 landing wave: the row's note chain (claim/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Done-when also: stand-down if this slug
  landed first from another row (verified absent this run, see Check),
  `git status` shows only this file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave175-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor's convention, do not
  rebuild it: the wave32 study (`studies/git35-wave32-landing-1212.md`)
  owns the commit-order/dual-clock method. This study adds only the leg
  that predecessor could not cover: filed 10:34:26Z (derived) -> squash
  commit 11:40:00Z (G) -> LANDED 11:43:08Z (B) -> zero at the
  11:46:38Z probe -> this refill row. Like the predecessor wave, this
  wave's commits ARE in this clone, so flip position can be proved from
  commit order and cross-checked against brief done stamps (fill12
  standard, dual clock). Clocks stay separate and labelled: **B**
  brief-supplied hub clock, **G** measured in this clone this run, **D**
  stdlib `datetime` arithmetic on labelled inputs, **derived** = row-id-
  decoded time, labelled wherever used. Missing legs stay n/p, never filled
  from a sibling row.
- **DATA:** Measured this run (2026-12-12, HEAD `43a2505`, freeze
  13:26:22Z): subject commit `bbb03bbd` committer 2026-12-12T11:40:00Z
  (unix `%ct`, UTC; the raw stamp reads 2026-12-12T06:40:00-05:00), 1
  file, 144 insertions, parent `563d3447` (git29, 11:39:57Z); diff of
  that path `bbb03bbd`->HEAD = 0 lines; commit is ancestor of HEAD;
  exactly 1 commit in `--all` names the subject row. Wave census (G): 25
  sequential squash commits 11:39:53Z-11:40:53Z from parent `94b3a106`
  (Feed, 11:30:23Z), each parent = previous commit; git35 at position 3.
  Three commits in the chain carry no allocated done stamp in this brief
  (positions 12 git1 SL-A, 22 git4 SL-F; position 25 git7 IS allocated,
  its SL-X row is its landed row). Brief-supplied (B, no hub access in
  this clone — `SUPERLEADER_BOARD_URL` unset, measured this run): done_at
  2026-12-12T11:43:08Z for the subject row, 25 flips in
  11:42:44Z-11:44:47Z, 23 allocated done stamps, leader probe
  11:46:38Z with OPEN=0 for this seat, 8 READY rows still awaiting
  verdicts at freeze, fill16's 16 claimed-stuck BURST brief-404 rows
  (mirror lag, evidence only), git15 FIX round-1 in flight (11:39:51Z,
  files outside FILES, evidence only), 7 HELP-blocked rows separate, and
  scoped landed >=793 (cycle175). Derived: subject row filed 10:34:26Z
  (own id decode); this row filed 11:49:23Z (its id decode, same
  convention, `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Intervals recomputed this run with `python3 -c` (3934 s, 4122 s,
  188 s, 60 s, 123 s, 7 s, 24 s, 570 s, 210 s, 165 s, 171-234 s —
  table below). One measured reordering in the tail: git5 committed 22nd
  among allocated rows (11:40:51Z) but landed 17th (11:44:13Z), ahead of
  git47/git40/git45/git8 — 4 strict inversions; the lander is not
  strictly FIFO by commit order in this wave.
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for the
  subject row's chain plus the 25-position flip table, every row labelled
  B/G/D/derived with freeze times stated; (3) verify squash equivalence
  (diff + ancestor + parent chain, not message alone); (4) recompute
  intervals, including commit->done lag kept as a labelled G->B endpoint
  lag, never a READY wait; (5) state plainly what remains n/p (SEEN/READY
  stamps, FIX rounds, mirror leg — no hub in clone) and the one tail
  reordering; (6) ranked conclusion, first = do first; (7) run brief
  CHECK, freshness tool and full suite; commit only this file (harness
  `opencode.json` edit restored, never committed — predecessor
  precedent).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines; >= 5 dated sources in `## Dated sources` inside thresholds
  (`python3 tools/study_freshness_check.py` exit 0); evidence table
  carries the subject row id + at-times with clocks separate and every
  brief-relayed number labelled; squash equivalence verified in-clone,
  not taken from the lander's note text; ranked conclusion with rule 1
  first; `git status --porcelain` shows only this file; full suite green
  with its last line quoted on the READY note. `tools/test_study_door.py`
  named by the kit does not exist in this clone (recorded at
  `studies/git35-wave29-landing-1212.md:72-75`), so the 5-part note
  lives here, on the study row's only file, per the landed convention.

## Question

Seat git35's fill38 row `t_2612121034266ea35e` — the pool-health charter
study that froze cycle 168 (open = 11, 38 zero-open seats) — itself landed
in the 2026-12-12T11:43 wave: brief done_at 11:43:08Z, one of 25 flips in
11:42:44Z-11:44:47Z, and at the 11:46:38Z leader probe the seat again held
OPEN=0. What is this row's exact chain from filing to landing to zero, where
does its flip sit inside the wave under both clocks, and which legs (SEEN,
READY, FIX rounds, mirror/brief-404) can this clone actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `bbb03bbd`
  (2026-12-12T11:40:00Z by unix committer time, `git show` this run),
  the full 25-commit wave chain from parent `94b3a106`, per-commit
  positions and parent links, and the empty `bbb03bbd`->HEAD diff for the
  subject file. No board database, no hub notes (`.superleader/` absent;
  `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T11:43:08Z,
  the 25-flip window, the 23 allocated done stamps, the 11:46:38Z probe
  (OPEN=0), and the freeze-time fleet state (8 READY rows awaiting
  verdicts, fill16's 16 claimed-stuck BURST brief-404 rows on mirror lag,
  git15's FIX round-1 in flight with files outside FILES, and 7
  HELP-blocked rows separate). Fleet state is evidence only, cited at the
  brief freeze; nothing outside this seat's file is touched. Labelled B
  everywhere used.
- **Derived:** row-id filing times (subject row 10:34:26Z via its own id
  decode; this row 11:49:23Z via its own id decode). Endpoints only,
  labelled derived.
- **Consequence:** the subject row's SEEN/claim, mirror and READY hub
  stamps, and any FIX rounds on it, are n/p in this clone. So
  READY->LANDED latency is NOT computed as a wait; filed->commit and
  filed->done are labelled totals (D on a derived endpoint), and
  commit->done is one labelled G->B endpoint lag (predecessor convention,
  `studies/git35-wave32-landing-1212.md`). First-try cannot be proved
  from git alone: git shows exactly one commit naming the row, which bounds
  git-side retries, not hub-side FIX rounds. No in-clone evidence shows
  the subject row suffering a brief-404: its deliverable landed intact
  (empty diff to HEAD), and the fill16 brief-404 cohort is B evidence
  about other rows, not this one. The subject row's own study file
  (`studies/git35-pool-health-charter-50-open-1212.md`) is the landed
  deliverable and is byte-identical to HEAD (diff 0 lines, this run).

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T10:34:26Z (derived) | Subject row filed (row-id decode) | `t_2612121034266ea35e` | derived |
| T2 | (n/p) | SEEN / claim / mirror stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T3 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T4 | 2026-12-12T11:40:00Z | Squash commit `bbb03bbd` for the subject row: 1 file, 144 insertions, parent `563d3447` = previous wave commit | `git show` this run | G |
| T5 | 2026-12-12T11:43:08Z | Subject row LANDED (done_at), position 3 of 25 under both G and B | `t_2612121034266ea35e`, this row's brief allocation | B; positions G+D |
| T6 | 2026-12-12T11:39:53Z-11:40:53Z | Wave squash-commit window: 25 sequential commits, 60 s span | `git log --all` census this run | G |
| T7 | 2026-12-12T11:42:44Z-11:44:47Z | Wave done_at window: 25 flips, 123 s span (23 allocated stamps + 2 non-allocated rows n/p) | this row's brief | B; span D |
| T8 | 2026-12-12T11:46:38Z | Leader probe: git35 OPEN=0 (23 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T9 | 2026-12-12T11:49:23Z (derived) | This fill23 row filed to refill the seat again, +165 s after the probe | `t_261212114923ae23d0` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
G chain is unbroken from parent `94b3a106` (Feed, 11:30:23Z) through 25
sequential squash commits (G, this run). git35 sits at position 3 under
both clocks because no non-allocated commit precedes it. The two
non-allocated rows (positions 12 git1 SL-A, 22 git4 SL-F) carry no done
stamp in this brief and stay n/p for those slots; every other position
has an allocated stamp. Position 25 (git7) is allocated — its landed row
is the SL-X commit at that slot.

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git19 | 11:39:53Z `fb4eee31` | 2026-12-12T11:42:44Z | -24 s |
| 2 | git29 | 11:39:57Z `563d3447` | 2026-12-12T11:42:56Z | -12 s |
| 3 | git35 | 11:40:00Z `bbb03bbd` | 2026-12-12T11:43:08Z | 0 s |
| 4 | git33 | 11:40:02Z `e3671d00` | 2026-12-12T11:43:13Z | +5 s |
| 5 | git31 | 11:40:05Z `b11351c5` | 2026-12-12T11:43:16Z | +8 s |
| 6 | git27 | 11:40:08Z `c7b63a87` | 2026-12-12T11:43:19Z | +11 s |
| 7 | git46 | 11:40:10Z `d1985563` | 2026-12-12T11:43:21Z | +13 s |
| 8 | git34 | 11:40:13Z `361a670c` | 2026-12-12T11:43:27Z | +19 s |
| 9 | git32 | 11:40:16Z `5997e6f1` | 2026-12-12T11:43:29Z | +21 s |
| 10 | git36 | 11:40:18Z `8e8175f2` | 2026-12-12T11:43:32Z | +24 s |
| 11 | git37 | 11:40:21Z `bb9b4d0e` | 2026-12-12T11:43:35Z | +27 s |
| 12 | git1 (SL-A) | 11:40:23Z `85233ca6` | n/p (not allocated) | n/p |
| 13 | git44 | 11:40:26Z `7ee7c8c1` | 2026-12-12T11:43:40Z | +32 s |
| 14 | git10 | 11:40:29Z `8dc8eba2` | 2026-12-12T11:43:43Z | +35 s |
| 15 | git50 | 11:40:31Z `689f1cb6` | 2026-12-12T11:43:46Z | +38 s |
| 16 | git41 | 11:40:33Z `5b4843cf` | 2026-12-12T11:43:56Z | +48 s |
| 17 | git48 | 11:40:35Z `c288282b` | 2026-12-12T11:44:02Z | +54 s |
| 18 | git49 | 11:40:38Z `b5d627e9` | 2026-12-12T11:44:13Z | +65 s |
| 19 | git47 | 11:40:40Z `1c1b3e5f` | 2026-12-12T11:44:17Z | +69 s |
| 20 | git40 | 11:40:42Z `78865345` | 2026-12-12T11:44:23Z | +75 s |
| 21 | git45 | 11:40:44Z `94a6ff23` | 2026-12-12T11:44:27Z | +79 s |
| 22 | git4 (SL-F) | 11:40:46Z `05448d74` | n/p (not allocated) | n/p |
| 23 | git8 | 11:40:48Z `efa3b22d` | 2026-12-12T11:44:34Z | +86 s |
| 24 | git5 | 11:40:51Z `5e5ec331` | 2026-12-12T11:44:13Z | +65 s |
| 25 | git7 | 11:40:53Z `b4ff8933` | 2026-12-12T11:44:47Z | +99 s |

Gaps between consecutive allocated done stamps (D): 12,12,5,3,3,2,6,2,3,3,5,3,3,10,6,11,0,4,6,4,7,13 s (the 0 s gap is the git49/git5 tie at 11:44:13Z). Commit gaps (G): 4,3,2,3,3,2,3,3,2,3,5,3,2,2,2,3,13,-11,2,2,4,5 s (the -11 s is git5's commit time sitting 11 s before git47's even though git5 landed 4 s earlier). The G->B endpoint lag runs 171 s (git19) to 234 s (git7), git35 at 188 s — a steady ~3-4 min flip-processing lag, not a per-row wait.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 11:39:53Z -> 11:40:53Z | 60 s | G; 25 sequential squash commits |
| Done window span | 11:42:44Z -> 11:44:47Z | 123 s | B stamps, D span; 25 flips (B count) |
| Window open -> git35 commit | 11:39:53Z -> 11:40:00Z | 7 s | G; git35 is 3rd commit, not first |
| Window open -> git35 done | 11:42:44Z -> 11:43:08Z | 24 s | B->D; 3rd allocated stamp |
| Filed -> squash commit | T1 (derived) -> T4 (G) | 3934 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T1 (derived) -> T5 (B) | 4122 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T4 (G) -> T5 (B) | 188 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave range | git19 first / git7 last allocated | 171 s / 234 s | G->B; allocated lags 171-234 s |
| Segment parent -> first wave commit | `94b3a106` 11:30:23Z -> 11:39:53Z | 570 s | G; Feed precedes the wave, not in it |
| LANDED -> probe zero | T5 -> T8 | 210 s | B->D; seat counted zero 210 s after landing |
| Probe -> this row filed | T8 -> T9 (derived) | 165 s | derived endpoint, labelled |
| Git-side commits naming the row | `git log --all --grep` | 1 | G; bounds git-side retries only |

Fleet state at the brief's freeze (evidence only, B): 8 READY rows still
awaited lander verdicts (git2/git3/git6/git9/git11/git39/git42/git43);
fill16's 16 rows stayed claimed-stuck on BURST brief-404 (mirror lag —
this row's brief was readable and the subject row's study landed intact,
so no 404 leg is evidenced for either); git15's FIX round-1 was in flight
at 11:39:51Z with files outside FILES (evidence only, not verified in
clone); 7 HELP-blocked rows stayed blocked, separate from the landed ones
(git29/git41 blocked rows are those seats' other rows). Scoped landed
>=793 (cycle175). No separate census timestamp is given beyond the
11:46:38Z probe, so none is invented here.

## Findings

1. **Position 3 of 25 is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `94b3a106` through 25
   sequential squash commits (G, this run); git35's `bbb03bbd` is the 3rd,
   its parent `563d3447` (git29) the 2nd. Sorted brief done stamps put
   the same seat 3rd among the 23 allocated, and for git35 both positions
   agree exactly because no non-allocated commit precedes it. Any table
   crediting git35 as other than 3rd contradicts one of the two clocks.
   This meets the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md`) for this wave.
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `bbb03bbd` touches exactly one file (the subject study, 144
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `43a2505`, and the diff `bbb03bbd`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it. Timezone warning
   measured this run: the raw author stamp reads
   2026-12-12T06:40:00-05:00; only the unix `%ct` conversion gives the
   UTC 11:40:00Z used here — reading the local stamp as UTC misplaces
   the commit by 5 hours.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps, the mirror leg and hub FIX rounds
   cannot be read. What is measurable: filed->commit 3934 s and
   filed->done 4122 s (D on a derived filed endpoint), and a labelled
   G->B commit->done lag of 188 s inside the wave range 171-234 s — a
   ~3-4 min flip-processing lag, not a per-row wait (lander-wave
   standard, `studies/lander-wave-batching-1210.md`). Git-side there is
   exactly one commit and no brief-404 damage to the deliverable, but hub
   FIX rounds stay unknown; claim stays bounded at "one git commit, hub
   rounds unknown".
4. **The seat zeroed, was counted, and was refilled.** LANDED -> probe
   zero is 210 s (D on B); probe -> this refill row is +165 s (derived).
   Same drain-fill shape as the predecessor waves. The loop fires on the
   probe freeze; whether the cadence is typical fleet-wide is not claimed
   from one seat.
5. **The lander is not strictly FIFO by commit order in this wave.**
   git5 committed 22nd among the 23 allocated rows (11:40:51Z) but landed
   17th (11:44:13Z), ahead of git47/git40/git45/git8 — 4 strict
   inversions out of 252 strict pairs (all involving git5). Its
   commit->done lag (182 s) sits inside the wave's 171-234 s band, so the
   reordering is a lander scheduling effect, not a stuck row. Any
   analysis that assumes commit order equals land order will mis-attribute
   these four. The G->B lag is therefore reported as a band, never as a
   per-row wait.
6. **Clock discipline is what makes finding 1 possible — and the
   filename wave is not the landing wave.** The commit window (60 s, G)
   and done window (123 s, B) have different spans and cadences, yet
   agree on git35's position. Subtracting them per-row as waits would
   invent a 171-234 s "wait" that is really flip processing. Separately:
   the subject file is named `git35-pool-health-charter-50-open-1212.md`
   because it audits cycle 168, but it *landed* in wave 175
   (`bbb03bbd`, position 3). Citing a study's wave by its filename
   misattributes its landing wave by one cycle (predecessor precedent,
   `studies/git35-wave29-landing-1212.md` finding 5).

Honest negatives: (a) subject-row SEEN/READY stamps, mirror leg and
any FIX rounds — n/p in this clone, not reconstructed; (b) the two
non-allocated commits' done_at stamps (positions 12 git1, 22 git4) —
n/p in this brief; their slots are G-only; (c) the lander's LANDED-note
sha text itself — not read (no hub), replaced by the in-clone
diff/ancestor verification above; (d) freeze-time fleet state beyond the
brief's own words — B only, evidence only; (e) whether the git5
reordering is a one-off or a pattern — one wave measured, not claimed
fleet-wide.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat,
   and state which denominator you mean.** Check: G commit-order position
   equals B done-order position for the seat (here 3/3 for git35), with
   the parent chain unbroken. Publish the lander's full flip list (row id
   + done stamp + evidence sha, 25/25) so non-allocated commits cannot stay
   stamp-less in the brief; "position 3" without "of 25 (G) / of 23
   allocated (B)" is a false wave position (fill12 standard,
   `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor, never by message — and
   convert `%ct` to UTC before comparing clocks.** Check:
   `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `bbb03bbd`); a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (4122 s here) with no decidable READY wait and
   no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md`).
4. **Keep the G->B lag labelled as processing, never as wait — and
   report it as a band, not a per-row value.** Here 171-234 s across the
   wave (git35 188 s); the 4 git5 inversions show commit order is not land
   order, so a per-row "wait" built by subtracting clocks pools
   reordering in as queueing (lander-wave standard,
   `studies/lander-wave-batching-1210.md`).
5. **Keep refill triggered on the probe freeze.** Here probe->refill
   was +165 s (derived) and the seat was counted zero 210 s after
   landing (D on B). Trigger on that freeze, never on a stale census;
   recount wide-vocabulary first.
6. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's done-when 0,
   verified clean this run).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, done stamps, 11:46:38Z probe, freeze fleet state | 2026-12-12 | row `t_261212114923ae23d0` |
| 2 | Subject row's own study (landed deliverable, cycle 168 charter) | 2026-12-12 | `studies/git35-pool-health-charter-50-open-1212.md` |
| 3 | Subject-row squash commit and wave chain, read this run | 2026-12-12 | `git show bbb03bbd`; census freeze 2026-12-12T13:26:22Z |
| 4 | Segment-parent Feed commit, read this run | 2026-12-12 | `git show 94b3a106` (committer 2026-12-12T11:30:23Z) |
| 5 | Same seat wave32 predecessor study (commit-order method) | 2026-12-12 | `studies/git35-wave32-landing-1212.md:1-11,128` |
| 6 | Same seat wave29 predecessor study (two cycles back) | 2026-12-12 | `studies/git35-wave29-landing-1212.md:1-11` |
| 7 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 8 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:28-42` |
| 9 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:47-59` |
| 10 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |

In-threshold dated sources: 10 (rows 1-10).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave175-landing-1212.md`
  -> 58 (>= 5, measured this run; branch
  `burst/t_261212114923ae23d0`, base HEAD `43a2505`, same values on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave175-landing-1212.md`
  exits 0, `dated=14 oldest=2026-12-10 reference=2026-12-12`, no stale line.
- Suite: `python3 -m pytest -q` whole suite green, last line
  `5093 passed, 4 skipped, 312 xfailed in 76.12s (0:01:16)`.
  No new code or test
  file: the brief allocates this one study file only, and the CHECK +
  freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave175*` file).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave175-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave175-landing-1212.md (new; this file only)
