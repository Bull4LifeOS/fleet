# Wave-38 landing (git35, fill21c): row `t_26121205494265e245` done 2026-12-12T06:29:35Z, position 6 of 21 (G and B) — chain with commit-order proof

Study date: 2026-12-12
Seat: git35 · This row: `t_261212064807f3d7e2` · Subject row:
`t_26121205494265e245` (git35-wave35 study, fill23) · Slug:
`git35-wave38-landing-1212`
Freezes: git census freeze 2026-12-12T06:57:12Z (this run, HEAD
`406e282`); brief wave window 2026-12-12T06:29:22Z-06:30:23Z (21 flips,
done_at stamps); leader probe freeze 2026-12-12T06:47:42Z (brief).

FILES: studies/git35-wave38-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill23 row
  `t_26121205494265e245` landed at 2026-12-12T06:29:35Z in the 21-row
  06:29 landing wave (cycle151 replacements, fill21c): the row's note
  chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, >=5 dated sources, ranked conclusion (first = do first).
  Done-when also: stand-down if this slug landed first from another row
  (verified absent this run, see Check), `git status` shows only this
  file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave38-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild
  it: `studies/git35-wave35-landing-1212.md` (fill23, itself the subject
  row of this study) owns the chain up to its own filing and froze
  before its landing wave. This study adds only the leg that predecessor
  could not cover: filed 05:49:42Z (derived) -> squash commit
  `399f508` 06:25:15Z -> LANDED 06:29:35Z -> zero at the 06:47:42Z probe
  -> this refill row. Like wave35, this wave's commits ARE in this
  clone, so flip position can be proved from commit order and
  cross-checked against brief done stamps (fill12 standard, dual
  clock). Clocks stay separate and labelled: **B** brief-supplied hub
  clock, **G** measured in this clone this run, **D** stdlib `datetime`
  arithmetic on labelled inputs, **derived** = row-id-decoded time,
  labelled wherever used. Missing legs stay n/p, never filled from a
  sibling row. Naming trap kept explicit: study files are named for the
  wave they audit, not the wave that lands them — the subject file
  `git35-wave35-landing-1212.md` landed in the wave38 segment.
- **DATA:** Measured this run (2026-12-12, HEAD `406e282`, freeze
  06:57:12Z): subject commit `399f508` committer 2026-12-12T06:25:15Z
  (unix `%ct`, UTC; the raw stamp reads 2026-12-12T01:25:15-05:00),
  1 file, 377 insertions, parent `d76f22a` (git27 wave35) (`git show`);
  diff of that path `399f508`->HEAD = 0 lines; commit is ancestor of
  HEAD; exactly 1 commit in `--all` names the subject row. Wave census
  (G): 21 sequential squash commits 06:24:38Z-06:27:21Z whose first
  parent `1bea9e6` is the git40-wave35 commit at 06:15:43Z, each parent
  = previous commit (chain verified unbroken this run); git35 at
  position 6. No interleaved unallocated commit in this segment.
  Brief-supplied (B, no hub access in this clone —
  `SUPERLEADER_BOARD_URL` unset, measured this run): done_at
  2026-12-12T06:29:35Z for the subject row, 21 flips in
  06:29:22Z-06:30:23Z (git24 first, git6 last), leader probe
  2026-12-12T06:47:42Z with OPEN=0 for this seat, claimed pool is
  mirror-lag BURST rows (fill16b/fill5b brief-404s, evidence only),
  git15 row todo resumed 06:25:08Z (seat has not claimed yet, evidence
  only), and 7 HELP-blocked rows still blocked (no separate blocked
  row allocated against git35 in this brief). Derived: subject row
  filed 05:49:42Z (predecessor T10, own id decode); this row filed
  06:48:07Z (its id decode, same convention,
  `tests/test_fill23_claim_to_land_1210.py:147`). Intervals recomputed
  this run with `python3 -c` (163 s, 61 s, 37 s, 13 s, 2133 s, 2393 s,
  260 s, 535 s, 1087 s, 25 s — table below).
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for
  the subject row's chain plus the 21-position flip table, every row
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
  clone (recorded at `studies/git35-wave35-landing-1212.md:82-85`),
  so the 5-part note lives here, on the study row's only file, per the
  landed convention.

## Question

Seat git35's fill23 row `t_26121205494265e245` — the wave-35 landing
study of the row that landed 2026-12-12T05:43:43Z — itself landed in
the 2026-12-12T06:29 wave: brief done_at 06:29:35Z, one of 21 flips in
06:29:22Z-06:30:23Z, and at the 06:47:42Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, and
which legs (SEEN, READY, FIX rounds, mirror/brief-404) can this clone
actually prove?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `399f508`
  (2026-12-12T06:25:15Z by unix committer time, `git show` this run),
  the full 21-commit wave segment from parent `1bea9e6`, per-commit
  positions and parent links, and the empty `399f508`->HEAD diff for
  the subject file. No board database, no hub notes (`.superleader/`
  absent; `SUPERLEADER_BOARD_URL` unset, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp 2026-12-12T06:29:35Z,
  the 21-flip window, the 21 allocated done stamps, the 06:47:42Z probe
  (OPEN=0), and the freeze-time fleet state (claimed pool is mirror-lag
  BURST rows, fill16b/fill5b brief-404s; git15 row todo resumed
  06:25:08Z with seat not yet claimed; 7 HELP-blocked rows still
  blocked, separate). Fleet state is evidence only, cited at the brief
  freeze; nothing outside this seat's file is touched. Labelled B
  everywhere used.
- **Derived:** row-id filing times (subject row 05:49:42Z via
  predecessor T10; this row 06:48:07Z via its own id decode). Endpoints
  only, labelled derived.
- **Consequence:** the subject row's SEEN/claim, mirror and READY hub
  stamps, and any FIX rounds on it, are n/p in this clone. So
  READY->LANDED latency is NOT computed as a wait; filed->commit and
  filed->done are labelled totals (D on a derived endpoint), and
  commit->done is one labelled G->B endpoint lag (predecessor
  convention, `studies/git35-wave35-landing-1212.md`). First-try cannot
  be proved from git alone: git shows exactly one commit naming the
  row, which bounds git-side retries, not hub-side FIX rounds. No
  in-clone evidence shows the subject row suffering a brief-404: its
  deliverable landed intact (empty diff to HEAD), and the brief-404
  cohort named in this brief (fill16b/fill5b BURST rows) is B evidence
  about other rows, not this one — though 11 of the 21 wave38 seats
  are fill16b rows whose own commits are in the same segment (G) and
  also landed intact in-clone.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T05:43:43Z | Predecessor's subject row landed in the wave35 wave; the fill23 subject row is filed to study it | `t_261212043104c9fd64`; predecessor T6 | B (carried by predecessor, G position) |
| T2 | 2026-12-12T05:49:42Z (derived) | Subject row filed (359 s, D, after T1 lands) | `t_26121205494265e245`, predecessor T10 | derived |
| T3 | (n/p) | SEEN / claim / mirror stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T4 | (n/p) | READY note at/by/sha for the subject row | no hub notes in clone | n/p |
| T5 | 2026-12-12T06:25:15Z | Squash commit `399f508` for the subject row: 1 file, 377 insertions, parent `d76f22a` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T06:29:35Z | Subject row LANDED (done_at), position 6 of 21 under both G and B; offset 0 s reference | `t_26121205494265e245`, this row's brief allocation | B; positions G+D |
| T7 | 2026-12-12T06:24:38Z-06:27:21Z | Wave squash-commit window: 21 sequential commits, 163 s span | `git log --all` census this run | G |
| T8 | 2026-12-12T06:29:22Z-06:30:23Z | Wave done_at window: 21 flips, 61 s span (21 allocated stamps, git24 first, git6 last) | this row's brief | B; span D |
| T9 | 2026-12-12T06:47:42Z | Leader probe: git35 OPEN=0 (21 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T06:48:07Z (derived) | This fill21c row filed to refill the seat again, +25 s after the probe | `t_261212064807f3d7e2` (own id decode) | derived |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamp. The
G order equals the B order seat-for-seat (21/21, measured this run):
this segment has no interleaved unallocated commit, unlike wave35
where two such commits sat at positions 6 and 11. git35 is therefore
6th under both clocks and of 21 under both denominators — the two
positions the wave35 study had to keep apart coincide here. The
segment parent `1bea9e6` (git40 wave35 study, 2026-12-12T06:15:43Z, G)
precedes the first wave38 commit by 535 s; it is the tail of the
preceding sub-burst (06:09:55Z-06:15:43Z), not a wave38 flip, and the
brief lists git15's resumed todo (06:25:08Z, seat not yet claimed) as
a separate still-open item (evidence only), not a wave flip.

| Pos. (G=B) | Seat | Commit (G) | Done_at (B) | Offset from git35 (D) |
|---|---|---|---|---|
| 1 | git24 | 06:24:38Z `8a57cfb` | 2026-12-12T06:29:22Z | -13 s |
| 2 | git18 | 06:24:42Z `3d09632` | 2026-12-12T06:29:24Z | -11 s |
| 3 | git38 | 06:24:50Z `dd54174` | 2026-12-12T06:29:27Z | -8 s |
| 4 | git21 | 06:24:59Z `b0d2917` | 2026-12-12T06:29:29Z | -6 s |
| 5 | git27 | 06:25:10Z `d76f22a` | 2026-12-12T06:29:32Z | -3 s |
| 6 | git35 | 06:25:15Z `399f508` | 2026-12-12T06:29:35Z | 0 s |
| 7 | git31 | 06:25:27Z `144e7b7` | 2026-12-12T06:29:37Z | +2 s |
| 8 | git29 | 06:25:35Z `6655a05` | 2026-12-12T06:29:41Z | +4 s |
| 9 | git30 | 06:25:44Z `8c88275` | 2026-12-12T06:29:43Z | +6 s |
| 10 | git47 | 06:25:50Z `b89baef` | 2026-12-12T06:29:46Z | +8 s |
| 11 | git41 | 06:25:55Z `7a3ba49` | 2026-12-12T06:29:50Z | +11 s |
| 12 | git48 | 06:26:01Z `924e5ad` | 2026-12-12T06:29:52Z | +13 s |
| 13 | git49 | 06:26:09Z `45865ba` | 2026-12-12T06:29:57Z | +15 s |
| 14 | git43 | 06:26:13Z `29be340` | 2026-12-12T06:30:01Z | +18 s |
| 15 | git45 | 06:26:22Z `97d7b83` | 2026-12-12T06:30:05Z | +21 s |
| 16 | git44 | 06:26:28Z `e2dd1ff` | 2026-12-12T06:30:08Z | +22 s |
| 17 | git46 | 06:26:34Z `085d5c1` | 2026-12-12T06:30:12Z | +25 s |
| 18 | git50 | 06:26:39Z `bcaef9f` | 2026-12-12T06:30:15Z | +28 s |
| 19 | git42 | 06:26:54Z `c3fe99b` | 2026-12-12T06:30:18Z | +31 s |
| 20 | git3 | 06:27:09Z `e6349b8` | 2026-12-12T06:30:20Z | +33 s |
| 21 | git6 | 06:27:21Z `3ac874c` | 2026-12-12T06:30:23Z | +36 s |

Gaps between consecutive done stamps (D): 2,3,2,3,3,2,4,2,3,4,2,5,4,4,3,4,3,3,2,3 s.
Commit gaps (G): 4,8,9,11,5,12,8,9,6,5,6,8,4,9,6,6,5,15,15,12 s.
The G->B endpoint lag shrinks monotonically across the wave, 284 s
(git24) to 182 s (git6), git35 at 260 s — by 102 s, exactly the
difference between the G span (163 s) and the B span (61 s): a steady
~3-5 min flip-processing lag whose B clock runs compressed against G,
not a per-row wait. Composition (G, from commit subjects): 10 fill23
rows (git24/git18/git21/git27/git35/git31/git29/git30/git3/git6) and
11 fill16b rows (git38/git47/git41/git48/git49/git43/git45/git44/
git46/git50/git42), interleaved in one segment.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 06:24:38Z -> 06:27:21Z | 163 s | G; 21 sequential squash commits |
| Done window span | 06:29:22Z -> 06:30:23Z | 61 s | B stamps, D span; 21 flips (B count) |
| Window open -> git35 commit | 06:24:38Z -> 06:25:15Z | 37 s | G; git35 is 6th commit |
| Window open -> git35 done | 06:29:22Z -> 06:29:35Z | 13 s | B->D; 6th stamp |
| Filed -> squash commit | T2 (derived) -> T5 (G) | 2133 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T2 (derived) -> T6 (B) | 2393 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 260 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave range | git24 first / git6 last | 284 s / 182 s | G->B; lags 182-284 s, shrinking 102 s |
| Segment parent -> first wave commit | `1bea9e6` 06:15:43Z -> 06:24:38Z | 535 s | G; prior sub-burst tail precedes the wave, not in it |
| LANDED -> probe zero | T6 -> T9 | 1087 s | B->D; seat counted zero 1087 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 25 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): the claimed pool
was mirror-lag BURST rows (fill16b/fill5b brief-404s — this row's brief
was readable and the subject row's study landed intact, so no 404 leg
is evidenced for either; the 11 fill16b seats in this wave also landed
intact in-clone, G); git15's row stayed todo (resumed 06:25:08Z, seat
not yet claimed, evidence only); 7 HELP-blocked rows stayed blocked,
separate from the landed ones (git21/git29/git41 blocked rows are
those seats' other rows; no separate blocked row is allocated against
git35 in this brief). No separate census timestamp is given beyond the
06:47:42Z probe, so none is invented here.

## Findings

1. **Position 6 of 21 is proved, not asserted — under both clocks, with
   no denominator caveat.** The in-clone parent chain runs unbroken
   from `1bea9e6` through 21 sequential squash commits (G, this run,
   chain check true); git35's `399f508` is the 6th, its parent
   `d76f22a` (git27) the 5th. Sorted brief done stamps put the same
   seat 6th of 21, and the orders agree seat-for-seat (21/21) — unlike
   wave35 (23 allocated agree, 25-commit wave, git35 G7/B6). The first
   flip counted is git24 (`8a57cfb`, 06:29:22Z B) and the last is git6
   (`3ac874c`, 06:30:23Z B), matching this brief's labelled first/last
   allocations. This meets the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md`) for a fifth consecutive
   git35 wave (predecessor counted fourth, G).
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `399f508` touches exactly one file (the predecessor study, 377
   insertions), its message names this row/seat/slug, it is an ancestor
   of HEAD `406e282`, and the diff `399f508`->HEAD for that path is
   empty (0 lines, this run). Message alone would prove naming only;
   diff-plus-ancestor proves the landed content is what main carries.
   Exactly one commit in `--all` names the subject row: no git-side
   re-land, rebase or second squash exists for it. Timezone warning
   measured this run: the raw author stamp reads
   2026-12-12T01:25:15-05:00; only the unix `%ct` conversion gives the
   UTC 06:25:15Z used here — reading the local stamp as UTC misplaces
   the commit by 5 hours.
3. **READY->LANDED latency and first-try are n/p for this row — and
   stay n/p.** No hub access in this clone (board URL unset, measured
   this run), so SEEN/READY stamps, the mirror leg and hub FIX rounds
   cannot be read. What is measurable: filed->commit 2133 s and
   filed->done 2393 s (D on a derived filed endpoint), and a labelled
   G->B commit->done lag of 260 s inside the wave range 182-284 s — a
   ~3-5 min flip-processing lag, not a per-row wait (lander-wave
   standard, `studies/lander-wave-batching-1210.md`). Git-side there
   is exactly one commit and no brief-404 damage to the deliverable,
   but hub FIX rounds stay unknown; claim stays bounded at "one git
   commit, hub rounds unknown". Note the build leg halved against the
   predecessor cycle (filed->done 2393 s here vs 4359 s in wave35, D):
   one seat, two cycles — evidence of a shorter cycle, not a fleet
   rate.
4. **The seat zeroed, was counted, and was refilled — sixth landed row
   in the chain, refill on the probe freeze.** LANDED -> probe zero is
   1087 s (D on B), much longer than wave35's 312 s; probe -> this
   refill row is +25 s (derived), tighter than wave35's +47 s (D on B
   carried by predecessor). Same drain-fill shape, slower probe leg:
   LANDED stamps at 06:29-06:30Z were only counted zero at the
   06:47:42Z probe, so the seat sat uncounted for ~18 min while the
   refill itself fired 25 s after the probe. Chain for this seat
   (prior five carried by the predecessor, B; G positions there):
   fill19 row landed 01:27:06Z, fill17 row landed 02:13:00Z, fill24 row
   landed 03:29:08Z, fill24b row landed 04:27:35Z, fill22 row landed
   05:43:43Z, fill23 row landed 06:29:35Z (this study); fill21c row
   filed 06:48:07Z (derived). Whether the probe cadence is typical
   fleet-wide is not claimed from one seat.
5. **Clock discipline is what makes finding 1 possible — and the
   filename wave is not the landing wave.** The commit window (163 s,
   G) and done window (61 s, B) have different spans and cadences, yet
   agree on order seat-for-seat. Subtracting them per-row as waits
   would invent a 182-284 s "wait" that is really flip processing, and
   would hide that this lag shrank 102 s across the wave because the B
   clock is compressed (the largest shrink yet for this seat: 57 s in
   wave35). Separately: the subject file is named
   `git35-wave35-landing-1212.md` because it audits wave35, but it
   *landed* in the wave38 segment (`399f508`, position 6). Citing a
   study's wave by its filename misattributes its landing wave — here
   by three wave numbers.

Honest negatives: (a) subject-row SEEN/READY stamps, mirror leg and
any FIX rounds — n/p in this clone, not reconstructed; (b) the
lander's LANDED-note sha text itself — not read (no hub), replaced by
the in-clone diff/ancestor verification above; (c) freeze-time fleet
state beyond the brief's own words — B only, evidence only; (d) the
parent sub-burst's own flip stamps (06:09:55Z-06:15:43Z commits) —
outside this brief's allocation, not reconstructed here.

## Ranked conclusion (first = do first)

1. **Credit flip position only when both clocks agree seat-for-seat,
   and state which denominator you mean.** Check: G commit-order
   position equals B done-order position for n/n allocated rows (here
   21/21 agree and denominators coincide at 21, so "6th of 21" needs
   no caveat — the clean case wave35 could not make). Publish the
   lander's full flip list (row id + done stamp + evidence sha, 21/21)
   so positions never rest on the brief's allocation order alone;
   keep naming the first and last flips from the stamps (here git24
   first, git6 last), not from commit subjects (fill12 standard,
   `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor, never by message — and
   convert `%ct` to UTC before comparing clocks.** Check:
   `git diff <sha> HEAD -- <path>` empty and
   `git merge-base --is-ancestor <sha> HEAD` true (here both hold for
   `399f508`); a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (2393 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md`).
4. **Keep the G->B lag labelled as processing, never as wait.** Here
   182-284 s across the wave (git35 260 s), shrinking 102 s because the
   B span is compressed; report it as the lander's flip lag. Any
   per-row "READY wait" built by subtracting clocks pools processing
   in as queueing (lander-wave standard,
   `studies/lander-wave-batching-1210.md`).
5. **Keep refill triggered on the probe freeze — and shorten the probe
   gap.** Here probe->refill was +25 s (derived) but LANDED->probe was
   1087 s: the trigger is fast once fired, the counting is slow.
   Trigger on that freeze, never on a stale census; recount
   wide-vocabulary first, and do not let a landed wave sit uncounted
   for ~18 min.
6. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, done stamps, 06:47:42Z probe, freeze fleet state | 2026-12-12 | row `t_261212064807f3d7e2` |
| 2 | Subject row's own work (predecessor study, T10 filing leg) | 2026-12-12 | `studies/git35-wave35-landing-1212.md:1-11` |
| 3 | Subject-row squash commit and wave segment, read this run | 2026-12-12 | `git show 399f508`; census freeze 2026-12-12T06:57:12Z |
| 4 | Segment-parent commit (prior sub-burst tail), read this run | 2026-12-12 | `git show 1bea9e6` (committer 2026-12-12T06:15:43Z) |
| 5 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 6 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:1-8` |
| 7 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:1-8` |
| 8 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave38-landing-1212.md`
  -> 56 (>= 5, measured this run; branch
  `burst/t_261212064807f3d7e2`, base HEAD `406e282`, same values on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave38-landing-1212.md`
  exits 0, `dated=12 oldest=2026-12-10 reference=2026-12-12`, no stale line.
- Suite: `python3 -m pytest -q` whole suite — last line quoted on the
  READY note (checker sub-agent run this row, re-run by the builder
  after the final edit). No new code or test file: the brief allocates
  this one study file only, and the CHECK + freshness tool are its
  tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave38*` file, no
  `wave38` file in the tree).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave38-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave38-landing-1212.md (new; this file only)
