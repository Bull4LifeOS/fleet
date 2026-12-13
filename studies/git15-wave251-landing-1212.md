# git15 wave251 landing audit: a 22-squash pass in 86 s zeroed the 22 allocated seats — git15 READY->squash 746 s is 684 s of sweep phase plus a 62 s in-pass offset, the squash->done lag is 172-213 s (n=22, median 177.5 s, falling monotonically across the pass) and the pre-READY span fell to 1335 s (1.45x the landing)

Slug: `studies/git15-wave251-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_261213023619b25dba` (SL-GOAL fill22, cycle251 replacement; filed
2026-12-13T02:36:19Z by row-id decode). Subject row: `t_26121301515569d7c1`
(SL-GOAL fill21, cycle247 replacement; filed 2026-12-13T01:51:55Z by row-id
decode), which delivered `studies/git15-wave247-landing-1212.md` and landed as
squash `593f9616223ace72567fcf47c93f6b4044b73b15` (committer
2026-12-13T02:26:36Z, converted from the stored `-05:00`).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven math
flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave251-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit and not row work (measured
by `git status --porcelain` at row start: ` M opencode.json`; in-tree
precedent `studies/git15-wave247-landing-1212.md:18-24`); it is neither
committed nor reverted here. This row's commits add the study file by explicit
path, never `git add -A`. After this row's commits the branch diff vs base
lists exactly one path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject done `02:29:33Z`, SEEN+READY at
  `02:14:10Z` (no READY sha stated in this brief for any cohort row), leader
  probes `02:30:39Z` + `02:33:20Z` (OPEN=0 each, identical zero-set),
  scoped landed >=1125 (cycle251). The brief gives times without a date; the
  date 2026-12-13 is inferred from sequence (READY < squash < done < probes <
  this row's 02:36:19Z filing, all on the same morning) and confirmed by the
  git committer dates of the squashes (tier M). No finding rests on the
  scoped-landed total.
- **Git freeze (tier M):** HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`,
  committer 2026-12-13T02:41:29Z (converted from `2026-12-12T21:41:29-05:00`).
- **Wall-clock freeze (tier M):** first measurement this session
  2026-12-13T03:03:52Z (`date -u`); every git measurement below was taken at
  or after that freeze on this worktree.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `ls tools/` shows only `study_freshness_check.py`, the same gap the wave247 predecessor rides at `studies/git15-wave247-landing-1212.md:42,479-482`)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own row `t_26121301515569d7c1` (SL-GOAL fill21) land in the 2026-12-13T02:29Z
  burst_lander wave and zero the seat; its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line + READY at/by/sha -> LANDED note
  sha/at) with per-leg clock tiers; READY->LANDED latency; first-try or
  FIX-rounds; >=5 dated sources; ranked fleet lesson, first = do first.
  Done-when: evidence table with row ids + timestamps + LANDED sha; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave251-landing-1212.md`
  >= 5; `git status` shows only this file added by this row; READY note with
  branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), the
  row-id decode, the two-clock decomposition (sweep phase + in-pass offset +
  squash->done lag) and the ranked-conclusion form come from the same-seat
  landed predecessor `studies/git15-wave247-landing-1212.md` (2026-12-13,
  commit `593f9616` — the very artifact this row's subject delivered). No prior
  study owns this slug or the wave251 pass: `test -e
  studies/git15-wave251-landing-1212.md` failed and `ls studies/*251*`
  returned 0 files, measured before the first edit (red CHECK: grep exit 2,
  no such file), so no sibling landing stands this row down.
- **DATA (measured 2026-12-13 on this worktree, branch
  `burst/t_261213023619b25dba`, before any edit):** the landed squash
  `593f9616223ace72567fcf47c93f6b4044b73b15`, parent
  `8e5d3f8af3d0f16ada73248b5254b78287ea26cb`, 1 file, 518 insertions, committer
  2026-12-13T02:26:36Z (stored `-05:00`, converted); blob
  `f7dd48cb448a6932fcddf009dd50abc583594f09` identical at the squash and at HEAD;
  exactly one commit in all refs names row `t_26121301515569d7c1`
  (`git log --all --grep`) and it is the squash; the artifact-internal builder
  sha (`studies/git15-wave247-landing-1212.md:512`, `3619771b8ceb...`) is absent
  from this clone (`git cat-file -t` fails, exit 128). The landing pass is 22
  squashes in 86 s (02:25:34Z-02:27:00Z), exactly the brief-allocated seats;
  the preceding commit is a Feed single at 02:16:05Z and the following pass
  starts 02:40:26Z; inter-pass gaps over the last 160 first-parent commits
  (break at >300 s, n=20 gaps) have median 804.5 s, range 314-925 s. Brief
  clocks (label B): done 02:29:33Z, SEEN+READY 02:14:10Z, probes 02:30:39Z +
  02:33:20Z. Row-id instants are decoded (label D): subject
  2026-12-13T01:51:55Z, this row 2026-12-13T02:36:19Z. Hub-side
  claim/BURST-404/mirror/pulse instants and the hub FIX ledger are NIC:
  `.superleader/` is gitignored and no board artefact exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines; (2) replay the squash and the
  surrounding passes on the first-parent chain; (3) decompose READY->done
  exactly on all 22 brief-allocated rows (19 with READY seconds stated);
  (4) grade every chain leg M/B/D/S/NIC, interior legs as censor bounds with
  named anchors; (5) answer first-try from the in-clone measures; (6) ranked
  conclusion reusing the predecessor criteria with a stated tiebreak, winner
  first; (7) checker sub-agent re-runs the brief CHECK, the freshness tool and
  the full suite. No code is written on this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 wave251 slugs; (2) evidence table carries the subject row id, the LANDED
  squash sha with its committer second, and every leg graded; (3) >=5 dated
  sources inside thresholds, tallied; (4) ranked conclusion has criteria
  before scoring, an arithmetic line, a winner and a cross-cycle check;
  (5) interior legs reported as bounds, never invented instants; (6)
  READY->LANDED decomposed exactly on all 19 READY-stated rows; (7) first-try
  answered with the in-clone measures and the NIC boundary named; (8) the
  brief CHECK >= 5 and freshness exit 0; (9) `git status` after this row's
  commits lists only this file by this row; (10) no key, token, person,
  account or company name written anywhere.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

Done-when 0: target file absent on this base — `test -e
studies/git15-wave251-landing-1212.md` failed and the wave251 glob returned 0
files, both measured before the first edit — so no sibling landing stands this
row down and this row writes.

- **DECIDED: mirror-404 conditional — not applicable, proceed.** My brief is
  readable and allocates the subject row as done 02:29:33Z with its SEEN+READY
  second stated; the landed squash `593f9616` exists in-clone. The 404-mirror
  described in the brief concerns other rows' state, not this row's, so no
  wait and no rebuild.
- **DECIDED: other open rows — read as context, never touched.** The brief's
  "Scoped landed >=1125 (cycle251)" is a relayed census number (tier B); no
  finding rests on it. This study touches no other row's state.

## Question

The 2026-12-13T02:29Z burst_lander wave zeroed git15's seat for the sixth time
in the visible chain (each time the seat's own study row landed and a
replacement was filed minutes later). **By what chain did row
`t_26121301515569d7c1` land in the 02:29Z wave, how long was its
READY->LANDED on stated clocks, was it first-try, and which fleet lesson
ranks first?**

## Evidence boundary (read before the tables)

**M (measured in git/code this run, 2026-12-13):** squash identities,
committer seconds, parents, stats, blob equality, ref/sha absence, pass
composition and cadence gaps on the first-parent chain, in-tree constants
and module line refs.

**B (brief/hub-stated, 2026-12-13):** the 22 done seconds, 19 SEEN+READY
seconds (none stated for git5/git18/git28), the OPEN=0 probes, the
scoped-landed total. These come from the brief as delivered (a mirror); no
board artefact exists in this clone. This brief states no READY sha for any
row.

**S (measured by a prior study at its own freeze):** the wave247 lag band
203-231 s (n=21, median 221 s), the wave242 band 124-126 s (n=2) and the
wave230 band 185-195 s (n=13) per `studies/git15-wave247-landing-1212.md:312-317`;
`studies/wave-landing-order-1210.md`'s ordering rule;
`studies/claim-lease-lifecycle-1210.md`'s pulse mechanism;
`studies/first-seen-duration-drivers-1210.md`'s SEEN semantics.

**D (decoded/derived):** row-id first-12-digits `YYMMDDHHMMSS` UTC instants
(subject 2026-12-13T01:51:55Z, this row 2026-12-13T02:36:19Z), and every
arithmetic span below, computed with stdlib `datetime` this session.

**NIC (not in clone; absence reported, never filled):** the claim instant,
the BURST-404 instant (not stated for this row in this brief), the
BRIEF-MIRROR instant, the AGENT-PULSE flip instant, the hub FIX ledger, the
hub READY shas (unstated in this brief), the lander pass's queue collection
snapshot second. Each interior leg is reported as a censor bound with its
anchors named, never as a point.

## Evidence table — git15 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_26121301515569d7c1` filed (SL-GOAL fill21) | 2026-12-13T01:51:55Z | 1335 s before E6; 2258 s before E8 | D: row id first 12 digits |
| E2 | Claim of the subject row | instant NIC; bounded to (E1, E6) | width 1335 s — interior undecided | M-negative/B: no board artefact in clone; the brief names no claim second for this row |
| E3 | BURST-404: brief unreadable on the 404 mirror | instant NIC; not stated for this row in this brief; bounded to (E1, E5) | duration unknown, bounded to [0, 1335] s | B-negative: this brief allocates the row as done with READY stated; the 404-mirror lines concern other rows |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | instant NIC; bounded to (E1, E6) | — | B: this row's own brief is itself a mirror delivery |
| E5 | AGENT-PULSE: row flips to `todo` | instant NIC; bounded to (E2, E6); the allocation phrasing "SEEN+READY" (B) states the row posted SEEN by E6 | — | B + S: pulse mechanism `studies/claim-lease-lifecycle-1210.md` per predecessor |
| E6 | SEEN + READY posted; no READY sha stated in this brief | 2026-12-13T02:14:10Z | 746 s before E7; 923 s before E8; 115 s before the Feed single at 02:16:05Z (mixed B/M) | B: this brief, git15 allocation line; artifact-internal builder sha `3619771b8ceb...` absent in clone (M-negative, `git cat-file -t` exit 128) |
| E7 | LANDED: squash `593f9616223ace72567fcf47c93f6b4044b73b15`, 1 file, 518 insertions, parent `8e5d3f8a` (git12's squash, the pass predecessor) | 2026-12-13T02:26:36Z | 62 s after pass start; 177 s before E8; 13th of 22 squashes in the pass | M: `git show 593f9616` this session |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T02:29:33Z | 177 s after E7; 923 s after E6 | B: this brief, git15 allocation line |
| E9 | Seat zeroed; leader probes | 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each, identical | 66 s / 227 s after E8 (for the subject done second); probes 161 s apart | B: brief Intent line |
| E10 | This fill22 replacement row filed `t_261213023619b25dba` | 2026-12-13T02:36:19Z | 179 s after the second probe; 406 s after E8 | D: this row id |
| E11 | Cohort comparator git42: row `t_2612130152146991d6` filed 2026-12-13T01:52:14Z (D); SEEN+READY 2026-12-13T02:10:16Z (B, no sha stated); squash `13540f5c` 2026-12-13T02:25:34Z, 1 file (M); done 2026-12-13T02:29:07Z (B) | see left | READY->pass-start 918 s; in-pass offset 0 s; squash->done 213 s; READY->done 1131 s | D+B+M as labelled per leg; `git show 13540f5c` this session |

Chain reading: the only hard clocks on the subject row are the filing decode
(E1), the READY second (E6, B) and the squash second (E7, M); everything
between E1 and E6 is NIC, so the pre-READY span 1335 s is measured while its
cause is named in form (claim/404/mirror/pulse) but not timed. The landing
half (E6->E8, 923 s) is 1.45x shorter than the pre-READY half (E1->E6, 1335 s):
the row spent 22 m 15 s getting to a live READY and 15 m 23 s being landed.

## Cohort/pass table — the wave251 pass on two clocks (git M vs board B)

The pass is 22 squashes in 86 s (first-parent gaps <=300 s inside the pass):
exactly the 22 brief-allocated seats, no extras. The preceding commit is a
Feed single at 02:16:05Z (`5134f492`) and the following pass starts at
02:40:26Z; pass boundaries are first-parent gaps >300 s.

| # | Seat | Row | Squash (M) | Squash sec (M) | Done sec (B) | Lag squash->done (M+B) | READY sec (B) | READY->pass-start (B+M) | In-pass offset (M) | READY->done (B+B) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git42 | `t_2612130152146991d6` | `13540f5c` | 02:25:34Z | 02:29:07Z | 213 s | 02:10:16Z | 918 s | 0 s | 1131 s |
| 2 | git49 | `t_2612130152164b9cb9` | `fce19d09` | 02:25:42Z | 02:29:09Z | 207 s | 02:10:25Z | 909 s | 8 s | 1124 s |
| 3 | git23 | `t_261213015205048f74` | `41a098b0` | 02:25:53Z | 02:29:11Z | 198 s | 02:10:46Z | 888 s | 19 s | 1105 s |
| 4 | git24 | `t_2612130152060a681e` | `f31ebdcf` | 02:26:01Z | 02:29:14Z | 193 s | 02:10:55Z | 879 s | 27 s | 1099 s |
| 5 | git21 | `t_261213013645f3ea8f` | `391268fd` | 02:26:07Z | 02:29:16Z | 189 s | 02:11:51Z | 823 s | 33 s | 1045 s |
| 6 | git22 | `t_26121301520399a330` | `f50927d4` | 02:26:19Z | 02:29:18Z | 179 s | 02:12:16Z | 798 s | 45 s | 1022 s |
| 7 | git30 | `t_261213015210923074` | `c3e952e4` | 02:26:22Z | 02:29:20Z | 178 s | 02:12:16Z | 798 s | 48 s | 1024 s |
| 8 | git18 | `t_26121302010015c850` | `a8822c4d` | 02:26:24Z | 02:29:22Z | 178 s | — (unstated) | — | 50 s | — |
| 9 | git28 | `t_261213020106435711` | `2c1ba68a` | 02:26:26Z | 02:29:24Z | 178 s | — (unstated) | — | 52 s | — |
| 10 | git26 | `t_261213015208be0670` | `aabe60d6` | 02:26:29Z | 02:29:27Z | 178 s | 02:13:09Z | 745 s | 55 s | 978 s |
| 11 | git16 | `t_26121301515606cbfc` | `4b4c063c` | 02:26:31Z | 02:29:29Z | 178 s | 02:13:58Z | 696 s | 57 s | 931 s |
| 12 | git12 | `t_2612130151503aa8ea` | `8e5d3f8a` | 02:26:34Z | 02:29:31Z | 177 s | 02:14:03Z | 691 s | 60 s | 928 s |
| 13 | git15 | `t_26121301515569d7c1` | `593f9616` | 02:26:36Z | 02:29:33Z | 177 s | 02:14:10Z | 684 s | 62 s | 923 s |
| 14 | git20 | `t_26121301520178c0f5` | `f5476243` | 02:26:40Z | 02:29:35Z | 175 s | 02:14:33Z | 661 s | 66 s | 902 s |
| 15 | git14 | `t_2612130151534ebb4f` | `73a16aff` | 02:26:43Z | 02:29:37Z | 174 s | 02:16:01Z | 573 s | 69 s | 816 s |
| 16 | git17 | `t_26121301515821bb65` | `2c82c765` | 02:26:45Z | 02:29:39Z | 174 s | 02:16:44Z | 530 s | 71 s | 775 s |
| 17 | git19 | `t_26121301520055bc3e` | `8f358160` | 02:26:48Z | 02:29:42Z | 174 s | 02:16:47Z | 527 s | 74 s | 775 s |
| 18 | git11 | `t_261213015148afed05` | `9b32b85f` | 02:26:50Z | 02:29:44Z | 174 s | 02:17:12Z | 502 s | 76 s | 752 s |
| 19 | git13 | `t_261213015152640e84` | `20f07ba2` | 02:26:52Z | 02:29:46Z | 174 s | 02:17:15Z | 499 s | 78 s | 751 s |
| 20 | git5 | `t_261213021606e5c389` | `4b5d5ae3` | 02:26:54Z | 02:29:48Z | 174 s | — (unstated) | — | 80 s | — |
| 21 | git29 | `t_261213021028b2a450` | `55b3ee0b` | 02:26:57Z | 02:29:50Z | 173 s | 02:23:14Z | 140 s | 83 s | 396 s |
| 22 | git50 | `t_2612130210553c04f3` | `50e7c3a0` | 02:27:00Z | 02:29:52Z | 172 s | 02:25:04Z | 30 s | 86 s | 288 s |

Wave arithmetic, derived this session (stdlib `datetime`): the pass is 22
squashes in 86 s (02:25:34Z-02:27:00Z); their done seconds span 45 s
(02:29:07Z-02:29:52Z) in exactly the same order — 0 inversions in 231 pairs
(the done scan preserves pass order). Cohort READY->done (n=19 READY-stated):
median 928 s, range 288-1131 s, mean 882.4 s. Cohort squash->done lag (n=22):
median 177.5 s, range 172-213 s, mean 181.2 s. READY->pass-start (n=19):
median 691 s, range 30-918 s. In-pass offset (n=22): median 58.5 s, range
0-86 s. Inter-pass gaps around this wave: 569 s into this pass (Feed single
02:16:05Z -> pass start 02:25:34Z), 806 s out (02:27:00Z -> 02:40:26Z). Over
the last 160 first-parent commits the n=20 inter-pass gaps (break >300 s)
have median 804.5 s, range 314-925 s — the same ~13-14 min sweep the wave247
audit measured (median 856 s, n=17 on 2026-12-13, S), and no in-tree constant
sets it (`burst/supervisor.py:33` NAP_S = 60 is the empty-queue re-ask).

Decomposition, exact with zero residual on all 19 READY-stated rows
(READY->done = READY->pass-start + in-pass offset + squash->done lag), shown
for the subject, the comparator, and the cohort extremes:

| Seat | READY (B) | pass start 02:25:34Z − READY | in-pass offset | lag | sum | measured READY->done |
|---|---|---|---|---|---|---|
| git42 | 02:10:16Z | 918 s | 0 s | 213 s | 1131 s | 1131 s |
| git15 | 02:14:10Z | 684 s | 62 s | 177 s | 923 s | 923 s |
| git13 | 02:17:15Z | 499 s | 78 s | 174 s | 751 s | 751 s |
| git50 | 02:25:04Z | 30 s | 86 s | 172 s | 288 s | 288 s |

Phase anchor (mixed B/M, labelled): the preceding mini-pass ends at
02:10:43Z (M, 5 squashes 02:10:23Z-02:10:43Z); git42's READY at 02:10:16Z (B)
is 27 s *before* that anchor and git49's at 02:10:25Z is 18 s before it, while
git23's at 02:10:46Z is 3 s after and git15's at 02:14:10Z is 207 s after. So
unlike wave247, not every READY simply missed the last pass-end: the two
earliest READYs precede the anchor yet still waited through the 569 s gap
into this pass. The queue collection snapshot second inside a pass is NIC,
so "missed by 27 s" is bounded to the last-squash anchor, not claimed against
the snapshot. Either way the sweep phase dominates: 30-918 s remains after
READY for the 19 stated rows.

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave247-landing-1212.md:1-26,42-103,302-358,435-518`
   (2026-12-13, commit `593f9616`) — the subject artifact and this row's direct
   predecessor: owns the M/B/S/D/NIC legend, the two-clock decomposition, the
   203-231 s lag (n=21) this wave re-measures at n=22, the ranked criteria, and
   the `opencode.json` scope-note precedent.
2. `studies/git15-wave242-landing-1212.md:1-26,319-388`
   (2026-12-13, commit `18dd16a`) — owns the 124-126 s lag (n=2) and the
   criteria form reused here (per predecessor).
3. `studies/git44-wave244-landing-1212.md:1-47` (2026-12-13, commit `828c859`)
   — the landed wave audit read for form; its different ranked criteria are
   not mixed into this seat's CUT/EVID/COST/CHECK form.
4. `studies/wave-landing-order-1210.md` (2026-12-11, commit `267a088`) —
   owns in-batch landing order and its anchor
   `superleader/landing_process.py:973-987` (re-verified this session at
   `:973,987`, records processed in stored order, no re-sort).
5. `studies/claim-lease-lifecycle-1210.md` (2026-12-11, commit `7943a8e`) —
   owns the pulse as the flip/re-claim pair (per predecessor).
6. `studies/first-seen-duration-drivers-1210.md` (2026-12-11, commit
   `3b2fb98`) — owns SEEN semantics: `notes_of` drops the event `at`
   (re-verified this session at `burst/supervisor.py:102`), so SEEN timing is
   not reconstructable in-clone beyond the brief's second.
7. `studies/done-taxonomy-1210.md` (2026-12-11, commit `5c57765`) — owns
   LANDED-note semantics (per predecessor).
8. `superleader/land_gate.py:137-159` (last touch `2bc5454`, 2026-12-09) —
   the gate that lands on SEEN-before-READY with no intervening FIX
   (re-verified this session at `:147,157`).
9. `superleader/landing_process.py:973,987` (last touch `07cb77c`,
   2026-12-10) — one landing pass, records in stored order, no re-sort.
10. `tools/study_freshness_check.py:1-9` (last touch `1a4a4c6`,
    2026-12-10) — the dated-source freshness rule (tool 60 d / method 2 y).

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Interval subtraction on a single clock (UTC seconds): every delta above is
  a stdlib `datetime` difference of two instants, never of two clocks; spans
  mixing B and M are labelled mixed where used.
- Censor bounds: legs whose interior instants are absent (E2-E5) are reported
  as bounds with anchors named, never as points.
- Queueing decomposition: READY->done = wait-to-pass-start (sweep phase) +
  in-pass offset + squash->done reporting lag; exact, zero residual, n=19.
- Median of a sample reported with n and range (n=22 cohort, n=20 gaps),
  because a mean alone hides the 30 s late-READY tail on git50.
- Inversion count over paired orderings (squash order vs done order, 0 in
  231 pairs) as a no-reordering check on the done scan.

## Findings

- **F1. A 22-squash pass in 86 s carried all 22 brief-allocated seats; the
  done seconds are a later scan of the same rows in the same order.** Squashes
  02:25:34Z-02:27:00Z (M), allocated dones 02:29:07Z-02:29:52Z (B), 0
  inversions in 231 pairs. Unlike wave247 there are no extra squashes in the
  pass to exclude: pass membership and brief allocation coincide exactly (M+B).
- **F2. The squash->done lag this wave is 172-213 s (n=22, median 177.5 s) —
  a fourth median band, and it falls monotonically across the pass.** The lag
  sequence is non-increasing from 213 s (git42) to 172 s (git50): the done
  scan advances ~2 s per row over a 45 s span while the squash pass advances
  ~4 s per row over 86 s, so the lag compresses by 41 s from pass head to
  tail. The median (177.5 s) sits below wave230's 185-195 s (n=13, S), below
  wave247's 203-231 s (n=21, S), and above wave242's 124-126 s (n=2, S). The
  lag is a per-wave — indeed per-position-in-pass — reporting-scan
  measurement, not a constant of the system, and any audit that treats one
  wave's lag as the fleet lag is wrong by up to ~90 s. On the subject row the
  lag is 177 s of its 923 s READY->done (19.2 %).
- **F3. READY->done is sweep phase + queue position + lag — exact, zero
  residual, on all 19 READY-stated rows.** The 30-918 s sweep-phase term
  (READY to pass start, median 691 s) is the dominant term for the 17
  fill21/fill3g rows (499-918 s); the two fill20b rows (git29, git50) READY'd
  140 s and 30 s before pass start and show the sweep term collapsing when a
  READY lands just before a pass. The in-pass offset adds only 0-86 s
  (median 58.5 s); the row contributes nothing to its own wait beyond being
  in the queue.
- **F4. The phase anchor is murkier this wave than in wave247.** The two
  earliest READYs (git42 02:10:16Z, git49 02:10:25Z, B) precede the previous
  mini-pass's last squash (02:10:43Z, M) by 27 s and 18 s yet still waited
  for the 02:25:34Z pass; git15's READY is 207 s after that anchor. This is
  a phase illustration anchored to the last-squash second, not to the NIC
  collection snapshot: even a READY landing seconds before a pass ends can
  pay the whole ~569 s gap into the next one.
- **F5. The dominant wait is still before the first READY, but the ratio fell
  again.** Filing -> READY is 1335 s (22 m 15 s) on the subject row = 1.45x
  its READY->done (923 s); wave247 measured 2289 s / 2.25x and wave242
  8576 s / 10.05x on their subject rows (S). The anchor differs in kind,
  stated plainly: this subject was itself a fill21 replacement filed at
  01:51:55Z minutes after the wave247 probes, so its filing->READY span is a
  refill-to-READY span, not a long-lived row's span. Across the cohort the
  19 READY-stated spans run 766-2106 s (median 1322 s; git21 at 2106 s filed
  earliest at 01:36:45Z, git29/git50 at 766/849 s are the fill20b rows filed
  02:10:28Z/02:10:55Z). The interior legs (claim/404/mirror/pulse) are NIC
  on this row, so no leg's share is claimed; the span itself is measured
  (D->B).
- **F6. First-try on every in-clone measure; the hub FIX ledger is NIC.**
  Exactly one commit in all refs names the row and it is the squash (1 file,
  518 insertions, no merges); blob `f7dd48cb` identical at squash and HEAD;
  the artifact-internal builder sha `3619771b8ceb...`
  (`studies/git15-wave247-landing-1212.md:512`) is absent from this clone
  (`git cat-file -t` exit 128). The subject artifact's own check block records
  a single green pytest run with no FIX round
  (`studies/git15-wave247-landing-1212.md:493-518`). This brief states no hub
  READY sha for the cohort, so no READY-sha absence claim is made beyond the
  artifact-internal one. No FIX claim is made from the hub side — this is a
  bounded negative, not an affirmative verdict on hub notes.
- **F7. The sweep persists at ~805 s median (n=20, range 314-925 s) and this
  pass is exactly the allocated set (22 squashes, no extras).** No constant
  in this clone sets the cadence (`burst/supervisor.py:33` NAP_S = 60). Pass
  size is a count of queued READYs at that sweep (M), not a claimed cause.
- **F8. The refill reaction is again fast and probe-driven.** From the subject
  done (02:29:33Z, B) to probe 1 is 66 s, probe 2 follows 161 s later, and
  this replacement row is filed 179 s after probe 2 (406 s after the subject's
  done). The seat was re-filled by a row whose filing decode is itself the
  evidence (D).

## Ranked conclusion (first = do first)

Criteria, stated before scoring, each 1-5 with 5 best (reused from the
wave247 predecessor, `studies/git15-wave247-landing-1212.md:360-366`):
**CUT** — removes a dominant measured wait; **EVID** — decidable from clocks
and files in this clone; **COST** — cheap to adopt (5 = mechanism already
present, change is a note or a discipline); **CHECK** — verifiable at the
next freeze. Stated tiebreak: on equal totals the option a lead can apply
this wave, with no code and no other team's runner, ranks first.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha and its committer second, and `done` is reported as a separate field — never as the landing second.** | 2 | 5 | 5 | 5 | **17** |
| B | **Drain the landing queue on READY instead of on a ~805 s sweep: a READY row waits for the next pass, not for its own turn.** | 5 | 5 | 2 | 5 | **17** |
| C | **Serve the brief at claim time and alarm on an unreadable one: no claimed row waits hours for a mirror.** | 4 | 3 | 3 | 4 | **14** |
| D | **REJECTED: export hub note timestamps into the worktree so audits stop needing NIC bounds.** | 1 | 2 | 1 | 2 | **6** |

Arithmetic, checked: A = 2+5+5+5 = 17; B = 5+5+2+5 = 17; C = 4+3+3+4 = 14;
D = 1+2+1+2 = 6.

**Winner: A, on the tiebreak — re-measured at n=22, not inherited.** Wave247
ranked the same option first on a 21-row, 221 s median lag; this wave
re-derives it on 22 rows where the lag is 172-213 s (median 177.5 s, 19.2 %
of the subject's READY->done) and — the new evidence this wave adds — falls
monotonically from 213 s to 172 s across the pass itself (F2), which no
constant landing latency can do. A per-position-in-pass varying lag presented
as "landing latency" misattributes by a position-dependent amount of up to
41 s within one wave and ~90 s across waves. The mechanism is already
present (the pass produces the squash in stored order,
`superleader/landing_process.py:973,987`; the gate lands on SEEN+READY,
`superleader/land_gate.py:147,157` per the lines read this session), so only
the note text and reporting discipline change: COST = 5, and a lead can apply
it this wave with no code. Reporting READY->squash (746 s here) instead of
READY->done (923 s) removes the misattribution term entirely.

**B is the larger cut and loses only the tiebreak.** It attacks the sweep-phase
term (F3, exact on 19/19 READY-stated rows; median 691 s, 74.1 % of the
subject's READY->done) and COST = 2 because no constant in this clone sets
the pass cadence (F7). Second, not rejected: its evidence is the strongest in
the table, now at n=22 for the pass shape. The git29/git50 rows are the
control case: READYs 140 s and 30 s before pass start cut their
READY->done to 396 s and 288 s without any other change.

**C is third** because its target span remains the largest measured one
(1335 s, F5) but its interior attribution is NIC on this row (E2-E5); the 404
leg is not even stated for this subject row in this brief, so its share is
bounded to [0, 1335] s and cannot be scored above EVID = 3.

### Winner recipe (lead practice; first step first)

1. On the LANDED note write `LANDED <squash sha> <committer second>` and keep
   the row's `done` second as its own named field.
2. Report landing latency as READY->squash; keep READY->done only as a
   labelled two-clock span; never average the two.
3. On every refill row record the pre-READY span (filing decode -> first
   READY) with interior legs NIC-marked, so the censor bound survives.
4. Carry the decomposition into the next wave per row with n, as in the
   cohort table above.
5. Escalate B with F3's term and file C as its own row (a brief-mirror
   alarm), citing these measured numbers.

### First executable step (next landing, no new code)

Post SEEN and READY exactly as today; when the squash appears add one note:
`LANDED <squash sha> <committer second>`; report latency as READY->squash.
**Red/green:** a latency quoted as READY->done, or a LANDED note without a
squash sha, fails by its own stamps.

### Measurable check (next wave)

- The squash->done lag: this wave 172-213 s (n=22, median 177.5 s), falling
  monotonically across the pass, vs wave247's 203-231 s (n=21), wave242's
  124-126 s (n=2) and wave230's 185-195 s (n=13, S). A next-wave lag landing
  in any band, or a fifth, decides whether the band is per-wave scan noise or
  a moved constant — report n and the head->tail slope with it.
- The sweep-phase term (median 691 s here, n=19) shrinks toward the in-pass
  offset alone (median 58.5 s here) if the pass is triggered by READY.
- Inter-pass median stays near 805 s (n=20 here) or moves if the cadence
  changes; the 27 s phase-miss cost (F4) is the per-row price of the sweep.
- The pre-READY span stays measured with NIC interiors (1335 s here) — no
  invented instant appears in any future audit.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:1-9`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22 brief — allocation lines, done/READY seconds (no READY shas), OPEN=0 probes | 2026-12-13 | row `t_261213023619b25dba` brief | tool | E6, E8, E9, E11; every B clock; cohort table |
| S2 | Landed-commit and pass replay in-clone this session (squash identities, committer seconds, parents, stats, blob equality, ref/sha absence, pass composition, cadence gaps) | 2026-12-13 | `git log`/`git show` this session, freeze 2026-12-13T03:03:52Z | tool | F1, F2, F6, F7; the cohort table |
| S3 | Direct predecessor — `studies/git15-wave247-landing-1212.md` | 2026-12-13 | commit `593f9616` | tool | subject artifact; tier legend; prior lag bands (S); scope-note precedent; F6 check block |
| S4 | Grand-predecessor — `studies/git15-wave242-landing-1212.md` | 2026-12-13 | commit `18dd16a` | tool | criteria form; prior lag band (S) |
| S5 | Latest landed wave audit — `studies/git44-wave244-landing-1212.md` | 2026-12-13 | commit `828c859` | tool | form cross-check; criteria not mixed |
| S6 | In-batch landing order — `studies/wave-landing-order-1210.md` | 2026-12-11 | commit `267a088` | tool | order ownership; F1 |
| S7 | Pulse as flip/re-claim — `studies/claim-lease-lifecycle-1210.md` | 2026-12-11 | commit `7943a8e` | tool | E5 mechanism |
| S8 | SEEN semantics (`notes_of` drops `at`) — `studies/first-seen-duration-drivers-1210.md` | 2026-12-11 | commit `3b2fb98` | tool | E6; why SEEN timing is B-only |
| S9 | DONE taxonomy, LANDED note shape — `studies/done-taxonomy-1210.md` | 2026-12-11 | commit `5c57765` | tool | A; the LANDED note contract |
| S10 | Landing pass — one pass, records in stored order | 2026-12-10 | `superleader/landing_process.py:973,987` (last touch `07cb77c`) | tool | F1, F7; the pass mechanism |
| S11 | Landing gate — SEEN before READY, no intervening FIX | 2026-12-09 | `superleader/land_gate.py:137-159` (last touch `2bc5454`) | tool | F6; the gate's land rule |
| S12 | Burst supervisor — NAP_S queue poll, `notes_of` | 2026-12-12 | `burst/supervisor.py:33,102` (last touch `d5cdeba`) | tool | F7; E6 NIC boundary |
| S13 | Freshness rule (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py:1-9` (last touch `1a4a4c6`) | tool | this section's threshold |

Dated sources inside their class: S1-S13 = 13 tool sources (all dated
2026-12-09 or later, inside 60 d of 2026-12-13). Total 13 dated sources;
proven math is listed above and not counted here.

## Risks and honest negatives

- **This brief states no READY sha for any cohort row** (as in wave247).
  READY-sha legs are therefore NIC here beyond the artifact-internal builder
  sha; no hub READY sha is invented or borrowed.
- **The three special rows (git5 SL-C, git18 SL-A, git28 SL-G) carry no
  READY second in this brief.** Their decomposition legs are NIC beyond the
  squash/done pair; they enter the lag and offset statistics (n=22) but no
  READY->done statistic (n=19).
- **Only one pass is measured.** The n=22 lag/decomposition is exact within
  this pass but all 22 rows share one sweep and one done scan; cross-wave
  claims rest on the S-tier prior bands, labelled as such.
- **READY->squash spans mix B and M clocks; READY->done spans are B+B.** The
  746 s / 177 s figures are labelled mixed and used because the mixing is the
  finding (F2, F4).
- **The claim/404/mirror/pulse instants are NIC, and the 404 leg is not
  stated for this row at all.** The 1335 s pre-READY span is measured; its
  interior attribution is bounded, never pointed. No FIX round is inferred
  from the hub side (F6 is a bounded negative).
- **The brief's bare times carry no date.** 2026-12-13 is inferred from
  sequence plus the squash committer dates (stated in Freeze times); if the
  hub date differed, every delta here is date-invariant except E1/E10 filing
  spans, which are decode-anchored.
- **Pass boundaries depend on the >300 s break rule** stated in the cohort
  section; the 314 s gap in the n=20 set shows a possible mid-pass split.
  The median is reported with range and n for that reason.
- **`tools/test_study_door.py`, named by the kit preamble, does not exist in
  this checkout** (`ls tools/` shows only `study_freshness_check.py`) — the
  same gap the wave247 predecessor rides. The FIRST-GO note lives on this
  row's only file accordingly.
- **`opencode.json` is a pre-existing unstaged harness edit**, present before
  this row's first edit and disowned above; it is neither committed nor
  reverted here.
- **No board artefact exists in this clone** (`.superleader/` is gitignored),
  so every hub-side instant is B or NIC.

## FILES

`studies/git15-wave251-landing-1212.md` (new, this file only).

## Check lines

- `test -e studies/git15-wave251-landing-1212.md` before this row's first edit
  -> absent (exit 1); wave251 glob -> 0 files (stand-down, done-when 0);
  brief CHECK before edit -> exit 2, no such file (red).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave251-landing-1212.md`
  -> `54` (exit 0; floor >= 5 met; the Sources table alone carries 13 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave251-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave251-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-13` (exit 0; no STALE — the oldest dated source is 4 days before the reference).
- Commit scope: `git show --stat` on this row's commits -> exactly one path,
  this file; `git status --porcelain` -> only the pre-existing
  `opencode.json` harness edit (disowned above, never committed).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 162.47s (0:02:42)`
  (exit 0, checker sub-agent run at the first commit; a study row changes no
  code, so this is the baseline's own suite).

## READY line

`READY burst/t_261213023619b25dba 252ee8338bea0cb47ab27522e2bb71abdb08b542`

(the sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave247-landing-1212.md:510-518`. CHECK outputs recorded
above: grep count 54, freshness dated=16 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
