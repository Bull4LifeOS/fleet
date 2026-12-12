# Wave-186 landing (git35, fill18): row `t_261212114923ae23d0` done 2026-12-12T13:44:33Z, position 15 of 19 (G) / 14 of 18 allocated (B) — chain with commit-order proof and one strictly FIFO wave

Study date: 2026-12-12
Seat: git35 · This row: `t_2612121348030674f4` · Subject row:
`t_261212114923ae23d0` (git35 wave175 fill23 study) · Slug:
`git35-wave186-landing-1212`
Freezes: git census freeze 2026-12-12T16:34:57Z (this run, HEAD
`a578f34`); brief done_at window 2026-12-12T13:43:50Z-13:44:47Z (18
allocated stamps); commit window measured this run 2026-12-12
13:40:06Z-13:41:37Z (19 sequential squash commits); leader probe
freeze 2026-12-12T13:44:47Z (brief).

FILES: studies/git35-wave186-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its fill23 row
  `t_261212114923ae23d0` landed at 2026-12-12T13:44:33Z inside the
  19-row 13:43Z burst_lander wave: the row's note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, >=5 dated sources, and a ranked conclusion
  (first = do first). Done-when also: stand down if this slug landed
  first from another row (verified absent this run, see Check), `git
  status` shows only this file added, and the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-wave186-landing-1212.md` returns >= 5.
- **BEST:** Extend the same seat's landed predecessor's convention, do
  not rebuild it: the wave32 study
  (`studies/git35-wave32-landing-1212.md`) owns the commit-order /
  dual-clock method, and the wave175 study — this row's own subject
  deliverable — is the direct previous instance of the same audit.
  This study adds only the new leg the subject could not cover: filed
  11:49:23Z (derived) -> squash commit 13:41:20Z (G) -> LANDED
  13:44:33Z (B) -> seat zero at the 13:44:47Z probe -> this refill
  row filed 13:48:03Z (derived). Like the predecessor waves, this
  wave's commits ARE in this clone, so flip position is proved from
  commit order and cross-checked against brief done stamps (fill12
  standard, dual clock). Clocks stay separate and labelled: **B**
  brief-supplied hub clock, **G** measured in this clone this run,
  **D** stdlib arithmetic on labelled inputs, **derived** = row-id
  decoded time, labelled wherever used. Missing legs stay n/p, never
  filled from a sibling row.
- **DATA:** Measured this run (2026-12-12, census freeze 16:34:57Z,
  HEAD `a578f34`): subject squash commit `406be38`, committer unix
  `%ct` 1797082880 = 2026-12-12T13:41:20Z (raw stamp reads
  2026-12-12T08:41:20-05:00), 1 file, 362 insertions, parent
  `a46a9a7` (git29, 13:41:16Z); diff `406be38`->HEAD for that path =
  0 lines; commit is an ancestor of HEAD; exactly 1 commit in `--all`
  names the subject row and exactly 1 touches its file. Wave census
  (G): 19 sequential squash commits 13:40:06Z-13:41:37Z (91 s span,
  gaps 7,9,6,5,3,3,4,4,5,7,6,6,5,4,4,4,5,4 s) from segment parent
  `43a2505` (SL-X I-s03, 12:40:05Z), each commit's parent = the
  previous commit; git35 at position 15. One commit in the chain
  carries no allocated done stamp in this brief (position 2, git11's
  fill8 study row `t_26121212021398c545`); its seat is not among the
  18 zeroed. Brief-supplied (B, no hub in this clone —
  `SUPERLEADER_BOARD_URL` unset and `.superleader/` absent, measured
  this run): done_at 2026-12-12T13:44:33Z for the subject row, 18
  allocated flips in 13:43:50Z-13:44:47Z, leader probe 13:44:47Z
  with OPEN=0 for this seat, READY rows git20 and git11-plan awaiting
  verdicts at the brief freeze, fill16's 10 claimed-stuck BURST
  brief-404 rows (mirror lag), git15's row stuck after an rc125
  doors failure at 13:43:35Z (evidence only), 7 HELP-blocked rows
  separate from the landed ones, and scoped landed >=827 (cycle186).
  Derived: subject row filed 2026-12-12T11:49:23Z (own id decode);
  this row filed 2026-12-12T13:48:03Z (own id decode, same
  convention, `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Intervals recomputed this run with python (91, 57, 3601, 6717,
  6910, 193, 74, 43, 14, 196 s and the 190-224 s lag band — table
  below). No reordering this wave: done order equals commit order
  across all 18 allocated rows, 0 strict inversions of 153 pairs.
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for
  the subject row's chain plus the 19-position flip table, every row
  labelled B/G/D/derived with freeze times stated; (3) verify squash
  equivalence (diff + ancestor + single-commit bound, not message
  alone); (4) recompute intervals, keeping the commit->done lag as a
  labelled G->B endpoint lag, never a READY wait; (5) state plainly
  what remains n/p (SEEN/claim, READY and LANDED note timestamps,
  mirror leg, hub-side FIX rounds — no hub in clone) and the wave's
  one non-allocated commit; (6) ranked conclusion, first = do first;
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

Seat git35's fill23 row `t_261212114923ae23d0` — the wave175 landing
audit whose study froze cycle 175 — itself landed in the 2026-12-12
13:43Z wave: brief done_at 13:44:33Z, one of 18 allocated flips in
13:43:50Z-13:44:47Z, and at the 13:44:47Z leader probe the seat again
held OPEN=0. What is this row's exact chain from filing to landing to
zero, where does its flip sit inside the wave under both clocks, which
legs (SEEN, READY, FIX rounds, mirror) can this clone actually prove,
and what does one strictly FIFO wave (0 of 153 allocated pairs
inverted) say after the predecessor wave's 4 inversions?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's squash commit `406be38`
  (2026-12-12T13:41:20Z by unix committer time, `git show` this run),
  the full 19-commit wave chain from segment parent `43a2505`
  (12:40:05Z), per-commit positions and parent links, the empty
  `406be38`->HEAD diff for the subject file, the single-commit bound,
  the post-wave commits `eca83e9` (git20, 13:54:57Z) and `787251a`
  (git11-plan, 13:55:01Z), and the absent git15 landing in the window.
  No board database, no hub notes (`SUPERLEADER_BOARD_URL` unset,
  `.superleader/` absent, measured this run).
- **Brief-supplied (B):** the LANDED done_at stamp
  2026-12-12T13:44:33Z, the 18-flip window, the 13:44:47Z probe
  (OPEN=0), and the freeze-time fleet state (git20 and git11-plan
  READY, fill16's 10 brief-404 claimed-stuck rows, git15's rc125
  doors failure at 13:43:35Z leaving it claimed, 7 HELP-blocked rows
  separate, scoped landed >=827 at cycle186). Fleet state is evidence
  only, cited at the brief freeze; nothing outside this seat's file is
  touched. Labelled B everywhere used.
- **Derived:** row-id filing times (subject row 11:49:23Z, this row
  13:48:03Z — row-id decode, first 12 digits as YYMMDDHHMMSS UTC,
  convention at `tests/test_fill23_claim_to_land_1210.py:147-148`).
  Endpoints only, labelled derived.
- **Consequence:** the subject row's SEEN/claim, READY and LANDED
  note timestamps, the mirror leg and hub-side FIX rounds are n/p in
  this clone. So READY->LANDED latency is NOT computed as a wait;
  filed->commit and filed->done are labelled totals (D on a derived
  endpoint), and commit->done is one labelled G->B endpoint lag
  (193 s, inside the wave's 190-224 s band — flip processing, not a
  per-row wait; lander-wave standard,
  `studies/lander-wave-batching-1210.md:28-42`). First-try is
  bounded, not proved: git shows exactly one commit naming the row
  and exactly one touching its file, which bounds git-side retries;
  hub FIX rounds stay unknown. No in-clone evidence shows this row
  suffering a brief-404: its deliverable landed intact (empty diff to
  HEAD) and this row's brief was readable this run; the fill16
  brief-404 cohort is B evidence about other rows. The READY note's
  *content* survives in-clone as secondary evidence: the landed
  deliverable's own Check section (`studies/git35-wave175-landing-1212.md:342-349`)
  quotes its branch `burst/t_261212114923ae23d0`, base HEAD
  `43a2505`, brief CHECK 58, freshness `dated=14
  oldest=2026-12-10 reference=2026-12-12` and suite line
  `5093 passed, 4 skipped, 312 xfailed in 76.12s` — so what the row
  shipped as proof is readable even though the note's timestamp
  is n/p.

## Evidence table: subject-row chain

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T11:49:23Z (derived) | Subject row filed (row-id decode) | `t_261212114923ae23d0` | derived |
| T2 | (n/p) | Claim / SEEN stamp for the subject row; brief-404 leg not evidenced in clone | no hub notes in clone | n/p |
| T3 | (n/p) | READY note at/by/sha for the subject row; note *content* preserved in the landed file's Check section (quoted above, secondary) | `studies/git35-wave175-landing-1212.md:342-349` | n/p (content: quoted) |
| T4 | 2026-12-12T12:40:05Z | Segment parent commit `43a2505` (SL-X I-s03) precedes the wave, is not in it | `git show` this run | G |
| T5 | 2026-12-12T13:41:20Z | Squash commit `406be38` for the subject row: 1 file, 362 insertions, parent `a46a9a7` = previous wave commit | `git show` this run | G |
| T6 | 2026-12-12T13:44:33Z | Subject row LANDED (done_at); the sha its LANDED note carries is `406be38`, proved in-clone by diff+ancestor; the note text itself is n/p | `t_261212114923ae23d0`, this row's brief allocation | B; sha G |
| T7 | 2026-12-12T13:40:06Z-13:41:37Z | Wave squash-commit window: 19 sequential commits, 91 s span | `git log` census this run | G |
| T8 | 2026-12-12T13:43:50Z-13:44:47Z | Wave done_at window: 18 allocated flips, 57 s span (19th commit, git11's fill8 row, carries no allocated stamp) | this row's brief | B; span D |
| T9 | 2026-12-12T13:44:47Z | Leader probe: git35 OPEN=0 (18 seats zeroed in this brief, this seat among them) | this row's brief (intent) | B |
| T10 | 2026-12-12T13:48:03Z (derived) | This fill18 row filed to refill the seat again, +196 s after the probe | `t_2612121348030674f4` (own id decode) | derived |
| T11 | 2026-12-12T16:34:57Z | Census freeze this run (HEAD `a578f34`); post-wave flips read: git20 `eca83e9` 13:54:57Z, git11-plan `787251a` 13:55:01Z; no git15 commit in the window | `git log` this run | G |

## Flip order within the wave (both clocks)

Commit positions from the in-clone parent chain (G); done_at stamps
from the brief allocations (B); offsets D from git35's own stamps.
The G chain is unbroken from segment parent `43a2505` (12:40:05Z)
through 19 sequential squash commits (13:40:06Z-13:41:37Z, G this
run). git35 sits at commit position 15 (74 s after the first commit)
and allocated-done position 14 (43 s after the first stamp); the
two positions differ by exactly the one non-allocated commit
(position 2, git11). Done order equals commit order across all 18
allocated rows — 0 strict inversions of 153 pairs this wave, against
the predecessor wave's 4 (`studies/git35-wave175-landing-1212.md`,
finding 5).

| Pos. (G) | Seat | Commit (G) | Done_at (B) | Commit->done lag (G->B, D) | Offset from git35 (D) |
|---|---|---|---|---|---|
| 1 | git2 | 13:40:06Z `f13d8bc` | 2026-12-12T13:43:50Z | 224 s | -74 s |
| 2 | git11 | 13:40:13Z `2f2cec3` | n/p (not allocated) | n/p | n/p |
| 3 | git23 | 13:40:22Z `b469c96` | 2026-12-12T13:43:56Z | 214 s | -58 s |
| 4 | git32 | 13:40:28Z `207a33e` | 2026-12-12T13:43:59Z | 211 s | -52 s |
| 5 | git41 | 13:40:33Z `031f743` | 2026-12-12T13:44:02Z | 209 s | -47 s |
| 6 | git8 | 13:40:36Z `1147bc7` | 2026-12-12T13:44:05Z | 209 s | -44 s |
| 7 | git17 | 13:40:39Z `c3f1fb6` | 2026-12-12T13:44:07Z | 208 s | -41 s |
| 8 | git26 | 13:40:43Z `ec65d0a` | 2026-12-12T13:44:11Z | 208 s | -37 s |
| 9 | git5 | 13:40:47Z `875e7ef` | 2026-12-12T13:44:13Z | 206 s | -33 s |
| 10 | git44 | 13:40:52Z `344ac1f` | 2026-12-12T13:44:17Z | 205 s | -28 s |
| 11 | git50 | 13:40:59Z `7a5cb77` | 2026-12-12T13:44:19Z | 200 s | -21 s |
| 12 | git14 | 13:41:05Z `e6c34ab` | 2026-12-12T13:44:22Z | 197 s | -15 s |
| 13 | git38 | 13:41:11Z `2a0621a` | 2026-12-12T13:44:26Z | 195 s | -9 s |
| 14 | git29 | 13:41:16Z `a46a9a7` | 2026-12-12T13:44:30Z | 194 s | -4 s |
| 15 | git35 | 13:41:20Z `406be38` | 2026-12-12T13:44:33Z | 193 s | 0 s |
| 16 | git47 | 13:41:24Z `7437969` | 2026-12-12T13:44:37Z | 193 s | +4 s |
| 17 | git4 | 13:41:28Z `63ba517` | 2026-12-12T13:44:42Z | 194 s | +8 s |
| 18 | git43 | 13:41:33Z `1829908` | 2026-12-12T13:44:44Z | 191 s | +13 s |
| 19 | git25 | 13:41:37Z `a963a12` | 2026-12-12T13:44:47Z | 190 s | +17 s |

Done-gap cadence (B, D): 6,3,3,3,2,4,2,4,2,3,4,4,3,4,5,2,3 s.
Commit-gap cadence (G): 7,9,6,5,3,3,4,4,5,7,6,6,5,4,4,4,5,4 s. The
G->B lag band runs 190 s (git25) to 224 s (git2) with git35 at
193 s — a steady ~3-4 min flip-processing lag, decaying slowly across
the wave, not a per-row wait.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From -> To | Seconds | Prov. / reading |
|---|---|---|---|
| Commit window span | 13:40:06Z -> 13:41:37Z | 91 s | G; 19 sequential squash commits |
| Done window span | 13:43:50Z -> 13:44:47Z | 57 s | B stamps, D span; 18 allocated flips |
| Segment parent -> first wave commit | `43a2505` 12:40:05Z -> 13:40:06Z | 3601 s | G; the SL-X row precedes the wave, not in it |
| Filed -> squash commit | T1 (derived) -> T5 (G) | 6717 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Filed -> LANDED (subject row) | T1 (derived) -> T6 (B) | 6910 s | derived endpoint, labelled total only |
| Commit -> LANDED (endpoint lag) | T5 (G) -> T6 (B) | 193 s | G->B labelled lag, not a wait claim |
| Commit->done lag, wave band | git25 190 s / git2 224 s | 190-224 s | G->B; allocated lags only |
| Wave open -> git35 commit | 13:40:06Z -> 13:41:20Z | 74 s | G; git35 is the 15th commit, not the first |
| Wave open -> git35 done | 13:43:50Z -> 13:44:33Z | 43 s | B->D; 14th allocated stamp |
| LANDED -> probe zero | T6 -> T9 | 14 s | B->D; seat counted zero 14 s after landing |
| Probe -> this row filed | T9 -> T10 (derived) | 196 s | derived endpoint, labelled |
| Seat-zeroing leg, this seat's wave series | LANDED -> probe, wave32/35/38/175 predecessors | 179-1087 s | G/D measured this run from the predecessor studies' tables; 14 s here is the shortest |
| Probe->refill leg, this seat's wave series | probe -> refill filed, wave25/29/32/35/38/175 | 25-165 s | derived endpoints, measured this run; 196 s here is the longest |
| Git-side commits naming the row | `git log --all --grep` | 1 | G; bounds git-side retries only |
| Post-wave READY flips, read at census freeze | git20 `eca83e9` 13:54:57Z; git11-plan `787251a` 13:55:01Z | 622 s / 674 s after probe | G, T11 |

Fleet state at the brief's freeze (evidence only, B): two READY rows
awaited lander verdicts (git20, git11-plan); fill16's 10 rows stayed
claimed-stuck on BURST brief-404 (mirror lag — this row's brief was
readable and the subject row's study landed intact, so no 404 leg is
evidenced for either); git15's row stayed claimed after an rc125
doors failure at 13:43:35Z (no commit in the wave window names a
git15 row, G this run, consistent); 7 HELP-blocked rows stayed
blocked, separate from the landed ones (the git29/git41 seats' other
rows; git4's READY-flipped blocked row likewise separate); scoped
landed >=827 (cycle186). At this study's census freeze (16:34:57Z)
the two READY rows have landed in-clone (git20 13:54:57Z, git11-plan
13:55:01Z, G) — cited here at freeze time, as the brief asks; their
done_at stamps are not in this brief and stay n/p. No census
timestamp beyond the 13:44:47Z probe is given in the brief, so none
is invented here.

## Findings

1. **Position is proved, not asserted — under both clocks.**
   The in-clone parent chain runs unbroken from `43a2505` (12:40:05Z)
   through 19 sequential squash commits (G, this run); git35's
   `406be38` is the 15th, its parent `a46a9a7` (git29) the 14th.
   Sorted brief done stamps put the same seat 14th among the 18
   allocated — the one-commit offset is exactly the non-allocated
   position-2 commit (git11's fill8 row `t_26121212021398c545`), and
   no other offset exists, so both clocks agree seat-for-seat. Any
   table crediting git35 as other than 15th-of-19 / 14th-of-18
   contradicts one of the two clocks. This meets the fill12
   commit-order standard (`studies/own-fill12-burst-first-1210.md`).
2. **Squash equivalence verified in-clone, not on the lander's word.**
   `406be38` touches exactly one file (the subject study, 362
   insertions), its message names this row/seat/slug, it is an
   ancestor of HEAD `a578f34`, and the diff `406be38`->HEAD for that
   path is empty (0 lines, this run). Exactly one commit in `--all`
   names the subject row and exactly one touches its file: no
   git-side re-land, rebase or second squash exists. Message alone
   would prove naming only; diff-plus-ancestor-plus-count proves the
   landed content is what main carries. Timezone warning measured
   this run: the raw stamp reads 2026-12-12T08:41:20-05:00; only the
   unix `%ct` conversion gives the UTC 13:41:20Z used here — reading
   the local stamp as UTC misplaces the commit by 5 hours.
3. **This wave is strictly FIFO — and that does not repeal the last
   wave's inversions.** Done order equals commit order across all 18
   allocated rows: 0 strict inversions of 153 pairs, against the
   predecessor wave's 4 (all involving its git5,
   `studies/git35-wave175-landing-1212.md` finding 5). The lag band
   still decays slowly across the wave (224 s at the head to 190 s at
   the tail, git35 193 s), so per-flip processing is throughput-bound,
   not queue-position-bound, this time. One wave measured on each
   side: the safe report is "this wave FIFO; lander is not
   provably FIFO fleet-wide" — never promote one clean wave to a rule
   (study-date freshness standard: two dated waves, both cited).
4. **READY->LANDED latency and a hub-proved first-try are n/p for
   this row — and stay n/p.** No hub access in this clone (board URL
   unset, measured this run), so SEEN/READY/LANDED note timestamps,
   the mirror leg and hub FIX rounds cannot be read. What is
   measurable: filed->commit 6717 s and filed->done 6910 s (D on a
   derived filed endpoint), and a labelled G->B commit->done lag of
   193 s inside the wave band 190-224 s — a ~3-4 min flip-processing
   lag, not a per-row wait (`studies/lander-wave-batching-1210.md:28-42`).
   First-try is bounded, not proved: one git commit, one touched
   file, no FIX-round commit in the chain, and the deliverable
   byte-identical to HEAD (no post-land edit). The claim stays
   bounded at "one git commit, hub rounds unknown" — exactly the
   predecessor's wording, and the READY note's content (branch
   `burst/t_261212114923ae23d0`, base HEAD `43a2505`, CHECK 58,
   suite `5093 passed, 4 skipped, 312 xfailed in 76.12s`) survives
   quoted inside the landed file, which is the most this clone can
   honestly say about that leg.
5. **The seat zeroed 14 s after landing and was refilled 196 s after
   the probe.** LANDED -> probe zero is 14 s (D on B) — the shortest
   seat-zeroing leg in this seat's wave series measured this run
   (wave32 179 s, wave35 312 s, wave175 210 s, wave25 664 s, wave29
   679 s, wave38 1087 s: the probe freeze is this wave's last done
   stamp, so the flip and the zero sit 14 s apart). The other leg
   moved the wrong way: probe -> this refill row is +196 s (derived),
   the LONGEST in the same series (wave25-38 were 25-47 s, wave175
   165 s) — the zero was caught fastest and the refill was filed
   slowest of the seven waves measured. The loop fires on the probe
   freeze either way; whether the cadence is typical fleet-wide is
   not claimed from one seat.
6. **A wave census that allocates stamps only for listed seats
   mis-credits one flip.** Position 2 (git11, `2f2cec3`, fill8 study
   row `t_26121212021398c545`) landed inside the 19-commit wave but
   carries no done stamp in this brief and its seat was not zeroed —
   it held the SL-PLAN READY row `t_261212120249a2c9d6`, which landed
   13:55:01Z (G, read at the census freeze). Counting commits gives
   19 flips; counting allocated stamps gives 18 seats; both are true
   and neither denominator may be quoted without the other.
7. **Clock discipline is what makes finding 1 possible — and the
   filename wave is not the landing wave, one level up.** The commit
   window (91 s, G) and done window (57 s, B) have different spans
   and cadences, yet agree on git35's position once the single
   non-allocated commit is removed. Subtracting them per-row as waits
   would invent a 190-224 s "wait" that is really flip processing.
   Separately: the subject file is named
   `git35-wave175-landing-1212.md` because it audits wave 175's
   landing, but it *landed* in wave 186 (`406be38`, position 15).
   Citing a study's wave by its filename misattributes its landing
   wave (predecessor precedent,
   `studies/git35-wave29-landing-1212.md` finding 5).

Honest negatives: (a) subject-row SEEN/claim, READY and LANDED note
timestamps, mirror leg and hub-side FIX rounds — n/p in this clone,
not reconstructed; (b) the position-2 commit's done_at stamp (git11's
fill8 row) — n/p in this brief, its slot is G-only; (c) the LANDED
note's own text — not read (no hub), replaced by the in-clone
diff/ancestor/single-commit verification above; (d) git20's and
git11-plan's done_at stamps — n/p (not in this brief); only their
commit times are read at the census freeze; (e) freeze-time fleet
state beyond the brief's own words — B only, evidence only; (f)
whether strict FIFO is the lander's rule or this wave's luck — one
clean wave against one reordered wave, not claimed fleet-wide.

## Ranked conclusion (first = do first)

1. **Publish the lander's full flip list (19/19: row id + done stamp
   + evidence sha), and state which denominator you mean.** Check:
   every chain position has an allocated stamp or is declared n/p in
   the brief (here position 2 git11 was undeclared); "position 14"
   without "of 19 (G) / of 18 allocated (B)" is a false wave position
   (fill12 standard, `studies/own-fill12-burst-first-1210.md`).
2. **Verify every squash by diff + ancestor + commit count, never by
   message — and convert `%ct` to UTC before comparing clocks.**
   Check: `git diff <sha> HEAD -- <path>` empty,
   `git merge-base --is-ancestor <sha> HEAD` true, and exactly one
   commit in `--all` names the row (here all hold for `406be38`);
   a -05:00 local stamp read as UTC errs by 5 hours.
3. **Stamp SEEN/READY/LANDED per row in the checker note, or latency
   splits stay n/p forever.** Without them, filed->LANDED remains one
   derived-endpoint total (6910 s here) with no decidable READY wait
   and no provable first-try (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md:47-59`). The cheapest
   fix already has a working shape: the READY note's content
   (branch/sha + CHECK output) is preserved verbatim inside the
   landed study file — extend that habit to the note's timestamp.
4. **Keep the G->B lag labelled as processing, never as wait — report
   it as a band, and never promote one FIFO wave to a rule.** Here
   190-224 s across the wave (git35 193 s); the predecessor wave's
   4 inversions and this wave's 0 of 153 are both measured, so the
   only honest claim is per-wave (lander-wave standard,
   `studies/lander-wave-batching-1210.md:28-42`).
5. **Keep refill triggered on the probe freeze, and cite post-wave
   flips at your own freeze.** Here done->probe was 14 s (D on B) and
   probe->refill +196 s (derived); the two READY rows the brief
   flagged (git20, git11-plan) had landed by this study's census
   freeze 16:34:57Z (G commits 13:54:57Z / 13:55:01Z) — cite them
   then, never on a stale census.
6. **Stand down on slug collision.** If a same-slug study lands
   first from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run: no `wave186` file in
   `studies/` and no `wave186` commit in `--all` before this edit).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later,
inside the 60-day and 2-year thresholds applied by the freshness
checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, done stamps, 13:44:47Z probe, freeze fleet state | 2026-12-12 | row `t_2612121348030674f4` |
| 2 | Subject row's landed deliverable (the wave175 landing audit being audited here) | 2026-12-12 | `studies/git35-wave175-landing-1212.md:1-11,132-214,342-349` |
| 3 | Subject-row squash commit and full wave chain, read this run | 2026-12-12 | `git show 406be38`; census freeze 2026-12-12T16:34:57Z |
| 4 | Segment-parent SL-X commit preceding the wave, read this run | 2026-12-12 | `git show 43a2505` (committer 2026-12-12T12:40:05Z) |
| 5 | Post-wave READY flips read at this study's census freeze | 2026-12-12 | `git show eca83e9` (git20, 13:54:57Z); `git show 787251a` (git11-plan, 13:55:01Z) |
| 6 | Same seat wave32 predecessor study (commit-order / dual-clock method) | 2026-12-12 | `studies/git35-wave32-landing-1212.md:1-8` |
| 7 | Same seat wave29 predecessor study (wave-naming caution, study-door scope note) | 2026-12-12 | `studies/git35-wave29-landing-1212.md:72-75` |
| 8 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md` (study date) |
| 9 | Lander wave batching study (one sequential lander; clocks apart; lag band) | 2026-12-11 | `studies/lander-wave-batching-1210.md:28-42` |
| 10 | Ready-to-landed latency study (READY/LANDED note definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:47-59` |
| 11 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |
| 12 | STUDY-note-in-file convention where `tools/test_study_door.py` is absent | 2026-12-11 | `tests/test_two_row_divergence_1210.py:166-172`; precedent `studies/tests-red-triage-1210.md:57-61` |

In-threshold dated sources: 12 (rows 1-12).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave186-landing-1212.md`
  -> 62 (>= 5, measured this run; branch
  `burst/t_2612121348030674f4`, base HEAD `a578f34`, same value on the
  READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave186-landing-1212.md`
  exits 0 with no stale line (reference 2026-12-12, all sources
  2026-12-10 or later).
- Suite: `python3 -m pytest -q` whole suite green; last line
  `5093 passed, 4 skipped, 312 xfailed in 74.02s (0:01:14)` on this
  row's own run and `5093 passed, 4 skipped, 312 xfailed in 64.80s
  (0:01:04)` on the independent confirmation run (same counts, both
  2026-12-12). No new code or test file: the brief allocates this one
  study file only, and the CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-wave186*` file, no
  `wave186` commit in `--all`).
- Scope: `git status --porcelain` shows only
  `studies/git35-wave186-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-wave186-landing-1212.md (new; this file only)