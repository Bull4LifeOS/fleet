# git15 wave247 landing audit: a 25-squash pass in 99 s zeroed the 21 allocated seats — git15 READY->squash 800 s is 738 s of sweep phase plus a 62 s in-pass offset, the squash->done lag is 203-231 s across the cohort (n=21, a third distinct band), and the pre-READY span fell to 2289 s (2.25x the landing, prior wave 10.05x)

Slug: `studies/git15-wave247-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_26121301515569d7c1` (SL-GOAL fill21, cycle247 replacement; filed
2026-12-13T01:51:55Z by row-id decode). Subject row: `t_261213004955492a39`
(SL-GOAL fill2e, cycle242 replacement; filed 2026-12-13T00:49:55Z by row-id
decode), which delivered `studies/git15-wave242-landing-1212.md` and landed as
squash `18dd16a3815cd1f8d1a44982489054806fec4993` (committer
2026-12-13T01:41:24Z, converted from the stored `-05:00`).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven math
flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave247-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit and not row work (measured
by `git status --porcelain` at row start: ` M opencode.json`; in-tree
precedent `studies/git15-wave242-landing-1212.md:18-24`); it is neither
committed nor reverted here. This row's commits add the study file by explicit
path, never `git add -A`. After this row's commits the branch diff vs base
lists exactly one path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject done `01:45:02Z`, SEEN+READY at
  `01:28:04Z` (no READY sha stated in this brief for any cohort row), leader
  probes `01:46:06Z` + `01:48:55Z` (OPEN=0 each, identical zero-set),
  scoped landed >=1074 (cycle247). The brief gives times without a date; the
  date 2026-12-13 is inferred from sequence (READY < squash < done < probes <
  this row's 01:51:55Z filing, all on the same morning) and confirmed by the
  git committer date of the squash (tier M). No finding rests on the
  scoped-landed total.
- **Git freeze (tier M):** HEAD `325df5331888150e7be391e2b932b7100c932c67`,
  committer 2026-12-13T02:01:05Z (converted from `2026-12-12T21:01:05-05:00`).
- **Wall-clock freeze (tier M):** first measurement this session
  2026-12-13T02:03:56Z (`date -u`); every git measurement below was taken at
  or after that freeze on this worktree.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `ls tools/` shows only `study_freshness_check.py`, the same gap the wave242 predecessor rides at `studies/git15-wave242-landing-1212.md:42,429-432`)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own row `t_261213004955492a39` (SL-GOAL fill2e) land in the 2026-12-13T01:44Z
  burst_lander wave and zero the seat; its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line + READY at/by/sha -> LANDED note
  sha/at) with per-leg clock tiers; READY->LANDED latency; first-try or
  FIX-rounds; >=5 dated sources; ranked fleet lesson, first = do first.
  Done-when: evidence table with row ids + timestamps + LANDED sha; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave247-landing-1212.md`
  >= 5; `git status` shows only this file added by this row; READY note with
  branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), the
  row-id decode, the two-clock decomposition (sweep phase + in-pass offset +
  squash->done lag) and the ranked-conclusion form come from the same-seat
  landed predecessor `studies/git15-wave242-landing-1212.md` (2026-12-13,
  commit `18dd16a` — the very artifact this row's subject delivered). No prior
  study owns this slug or the wave247 pass: `test -e
  studies/git15-wave247-landing-1212.md` failed and `ls studies/*wave247*`
  returned 0 files, measured before the first edit (red CHECK: grep exit 2,
  no such file), so no sibling landing stands this row down.
- **DATA (measured 2026-12-13 on this worktree, branch
  `burst/t_26121301515569d7c1`, before any edit):** the landed squash
  `18dd16a3815cd1f8d1a44982489054806fec4993`, parent
  `809ec0ec203212471f9a9861a0a434ffe3f13396`, 1 file, 469 insertions, committer
  2026-12-13T01:41:24Z (stored `-05:00`, converted); blob
  `86dfcef54669363292949af3239df65602095267` identical at the squash, at HEAD
  and by `git hash-object` this session; exactly one commit in all refs names
  row `t_261213004955492a39` (`git log --all --grep`) and it is the squash; 0
  refs name the row's branch; the artifact-internal builder sha
  (`studies/git15-wave242-landing-1212.md:463`, `05a6700411ec...`) is absent
  from this clone (`git cat-file -t` fails, exit 128). The landing pass is 25
  squashes in 99 s (01:40:22Z-01:42:01Z), of which the brief allocates 21 as
  the zeroed seats; the preceding pass is 3 squashes ending 01:25:22Z and the
  following pass starts 01:55:24Z; inter-pass gaps over the last 120
  first-parent commits (break at >300 s, n=17 gaps) have median 856 s, range
  314-925 s. Brief clocks (label B): done 01:45:02Z, SEEN+READY 01:28:04Z,
  probes 01:46:06Z + 01:48:55Z. Row-id instants are decoded (label D): subject
  2026-12-13T00:49:55Z, this row 2026-12-13T01:51:55Z. Hub-side
  claim/BURST-404/mirror/pulse instants and the hub FIX ledger are NIC:
  `.superleader/` is gitignored and no board artefact exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines; (2) replay the squash and the
  surrounding passes on the first-parent chain; (3) decompose READY->done
  exactly on all 21 brief-allocated rows; (4) grade every chain leg M/B/D/S/NIC,
  interior legs as censor bounds with named anchors; (5) answer first-try from
  the in-clone measures; (6) ranked conclusion reusing the predecessor criteria
  with a stated tiebreak, winner first; (7) checker sub-agent re-runs the brief
  CHECK, the freshness tool and the full suite. No code is written on this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 wave247 slugs; (2) evidence table carries the subject row id, the LANDED
  squash sha with its committer second, and every leg graded; (3) >=5 dated
  sources inside thresholds, tallied; (4) ranked conclusion has criteria
  before scoring, an arithmetic line, a winner and a cross-cycle check;
  (5) interior legs reported as bounds, never invented instants; (6)
  READY->LANDED decomposed exactly on all 21 stated rows; (7) first-try answered
  with the in-clone measures and the NIC boundary named; (8) the brief CHECK
  >= 5 and freshness exit 0; (9) `git status` after this row's commits lists
  only this file by this row; (10) no key, token, person, account or company
  name written anywhere.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

Done-when 0: target file absent on this base — `test -e
studies/git15-wave247-landing-1212.md` failed and the wave247 glob returned 0
files, both measured before the first edit — so no sibling landing stands this
row down and this row writes.

- **DECIDED: mirror-404 conditional — not applicable, proceed.** The brief
  says BURST rows claimed on the 404-mirror are watch-only and, if this row's
  brief showed 404, to wait for BRIEF-MIRROR or a leader slice. My brief is
  readable and allocates the subject row as done 01:45:02Z with its SEEN+READY
  second stated; the landed squash `18dd16a` exists in-clone. The 404-mirror
  is other rows' state, not this row's, so no wait and no rebuild.
- **DECIDED: other open rows — read as context, never touched.** The brief's
  "Scoped landed >=1074 (cycle247)" is a relayed census number (tier B); no
  finding rests on it. This study touches no other row's state.

## Question

The 2026-12-13T01:44Z burst_lander wave zeroed git15's seat for the fifth time
in the visible chain (each time the seat's own study row landed and a
replacement was filed minutes later). **By what chain did row
`t_261213004955492a39` land in the 01:44Z wave, how long was its
READY->LANDED on stated clocks, was it first-try, and which fleet lesson
ranks first?**

## Evidence boundary (read before the tables)

**M (measured in git/code this run, 2026-12-13):** squash identities,
committer seconds, parents, stats, blob equality, ref/sha absence, pass
composition and cadence gaps on the first-parent chain, in-tree constants
and module line refs.

**B (brief/hub-stated, 2026-12-13):** the 21 done seconds, the 21
SEEN+READY seconds, the OPEN=0 probes, the scoped-landed total. These come
from the brief as delivered (a mirror); no board artefact exists in this
clone. Unlike the wave242 brief, this brief states no READY sha for any row.

**S (measured by a prior study at its own freeze):** the wave242 two-clock
decomposition and its 124-126 s lag (n=2) and the wave230 185-195 s lag band
(n=13) per `studies/git15-wave242-landing-1212.md:198-215`;
`studies/wave-landing-order-1210.md`'s ordering rule;
`studies/claim-lease-lifecycle-1210.md`'s pulse mechanism;
`studies/first-seen-duration-drivers-1210.md`'s SEEN semantics.

**D (decoded/derived):** row-id first-12-digits `YYMMDDHHMMSS` UTC instants
(subject 2026-12-13T00:49:55Z, this row 2026-12-13T01:51:55Z), and every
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
| E1 | Subject row `t_261213004955492a39` filed (SL-GOAL fill2e) | 2026-12-13T00:49:55Z | 2289 s before E6; 3089 s before E7 | D: row id first 12 digits |
| E2 | Claim of the subject row | instant NIC; bounded to (E1, E6) | width 2289 s — interior undecided | M-negative/B: no board artefact in clone; the brief names no claim second for this row |
| E3 | BURST-404: brief unreadable on the 404 mirror | instant NIC; not stated for this row in this brief; bounded to (E1, E5) | duration unknown, bounded to [0, 2289] s | B-negative: this brief allocates the row as done with READY stated; the 404-mirror lines concern other rows |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | instant NIC; bounded to (E1, E6) | — | B: this row's own brief is itself a mirror delivery |
| E5 | AGENT-PULSE: row flips to `todo` | instant NIC; bounded to (E2, E6); the allocation phrasing "SEEN+READY" (B) states the row posted SEEN by E6 | — | B + S: pulse mechanism `studies/claim-lease-lifecycle-1210.md` per predecessor |
| E6 | SEEN + READY posted; no READY sha stated in this brief | 2026-12-13T01:28:04Z | 800 s before E7; 1018 s before E8; 162 s after the previous pass's last squash (mixed B/M) | B: this brief, git15 allocation line; artifact-internal builder sha `05a6700411ec...` absent in clone (M-negative, `git cat-file -t` exit 128) |
| E7 | LANDED: squash `18dd16a3815cd1f8d1a44982489054806fec4993`, 1 file, 469 insertions, parent `809ec0ec` | 2026-12-13T01:41:24Z | 62 s after pass start; 218 s before E8; 17th of 25 squashes in the pass | M: `git show 18dd16a` this session |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T01:45:02Z | 218 s after E7; 1018 s after E6 | B: this brief, git15 allocation line |
| E9 | Seat zeroed; leader probes | 2026-12-13T01:46:06Z and 01:48:55Z, OPEN=0 each, identical | 64 s / 233 s after E8 (for the subject done second); probes 169 s apart | B: brief Intent line |
| E10 | This fill21 replacement row filed `t_26121301515569d7c1` | 2026-12-13T01:51:55Z | 180 s after the second probe; 413 s after E8 | D: this row id |
| E11 | Cohort comparator git42: row `t_261213004956b676e5` filed 2026-12-13T00:49:56Z (D); SEEN+READY 2026-12-13T01:27:10Z (B, no sha stated); squash `dc35370d` 2026-12-13T01:40:53Z, 1 file (M); done 2026-12-13T01:44:39Z (B) | see left | READY->pass-start 792 s; in-pass offset 31 s; squash->done 226 s; READY->done 1049 s | D+B+M as labelled per leg; `git show dc35370d` this session |

Chain reading: the only hard clocks on the subject row are the filing decode
(E1), the READY second (E6, B) and the squash second (E7, M); everything
between E1 and E6 is NIC, so the pre-READY span 2289 s is measured while its
cause is named in form (claim/404/mirror/pulse) but not timed. The landing
half (E6->E8, 1018 s) is 2.25x shorter than the pre-READY half (E1->E6,
2289 s): the row spent 38 m 09 s getting to a live READY and 16 m 58 s being
landed.

## Cohort/pass table — the wave247 pass on two clocks (git M vs board B)

The pass is 25 squashes in 99 s (first-parent gaps <=300 s inside the pass):
the 21 brief-allocated squashes plus git6 `64297887` (01:40:22Z, the pass
first), git7 `42b4661f` (01:41:15Z), git3 `d382ce4a` (01:41:33Z) and git5
`92509ab4` (01:42:01Z, the pass last), whose done seconds this brief does not
state, so they are excluded from every lag number below. The preceding pass
(3 squashes, 01:25:16Z-01:25:22Z) and the following pass (starting
01:55:24Z) frame it; pass boundaries are first-parent gaps >300 s.

| # | Seat | Row | Squash (M) | Squash sec (M) | Done sec (B) | Lag squash->done (M+B) | READY sec (B) | READY->pass-start (B+M) | In-pass offset (M) | READY->done (B+B) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git22 | `t_2612122146370a83b4` | `2b88b83c` | 01:40:27Z | 01:44:18Z | 231 s | 01:25:34Z | 888 s | 5 s | 1124 s |
| 2 | git20 | `t_261212235745d21a53` | `fae06468` | 01:40:30Z | 01:44:20Z | 230 s | 01:26:09Z | 853 s | 8 s | 1091 s |
| 3 | git9 | `t_261213003930057640` | `ba3552b2` | 01:40:34Z | 01:44:23Z | 229 s | 01:26:09Z | 853 s | 12 s | 1094 s |
| 4 | git13 | `t_261212235743088fc9` | `a1eed100` | 01:40:37Z | 01:44:27Z | 230 s | 01:26:15Z | 847 s | 15 s | 1092 s |
| 5 | git19 | `t_26121300111838e186` | `5622eac9` | 01:40:41Z | 01:44:30Z | 229 s | 01:26:20Z | 842 s | 19 s | 1090 s |
| 6 | git16 | `t_261213001116192723` | `761ab407` | 01:40:45Z | 01:44:33Z | 228 s | 01:26:42Z | 820 s | 23 s | 1071 s |
| 7 | git10 | `t_26121300393228bbc6` | `a993d773` | 01:40:50Z | 01:44:37Z | 227 s | 01:26:56Z | 806 s | 28 s | 1061 s |
| 8 | git42 | `t_261213004956b676e5` | `dc35370d` | 01:40:53Z | 01:44:39Z | 226 s | 01:27:10Z | 792 s | 31 s | 1049 s |
| 9 | git35 | `t_261213003943df16f5` | `7dc4fb28` | 01:40:58Z | 01:44:41Z | 223 s | 01:27:22Z | 780 s | 36 s | 1039 s |
| 10 | git11 | `t_2612122357424be8e4` | `b57f3b39` | 01:41:02Z | 01:44:44Z | 222 s | 01:27:24Z | 778 s | 40 s | 1040 s |
| 11 | git8 | `t_2612130039291396cb` | `6010161e` | 01:41:06Z | 01:44:47Z | 221 s | 01:27:25Z | 777 s | 44 s | 1042 s |
| 12 | git14 | `t_261213001115682ef7` | `6cb6a9e9` | 01:41:10Z | 01:44:50Z | 220 s | 01:27:41Z | 761 s | 48 s | 1029 s |
| 13 | git33 | `t_261213003940f65e71` | `357ccf07` | 01:41:12Z | 01:44:53Z | 221 s | 01:27:46Z | 756 s | 50 s | 1027 s |
| 14 | git49 | `t_261213003955330de6` | `809ec0ec` | 01:41:18Z | 01:44:58Z | 220 s | 01:27:56Z | 746 s | 56 s | 1022 s |
| 15 | git15 | `t_261213004955492a39` | `18dd16a3` | 01:41:24Z | 01:45:02Z | 218 s | 01:28:04Z | 738 s | 62 s | 1018 s |
| 16 | git23 | `t_2612130039351fe81a` | `9659ca4f` | 01:41:29Z | 01:45:04Z | 215 s | 01:28:11Z | 731 s | 67 s | 1013 s |
| 17 | git26 | `t_2612122233167236fb` | `d2cbc61d` | 01:41:39Z | 01:45:08Z | 209 s | 01:28:15Z | 727 s | 77 s | 1013 s |
| 18 | git17 | `t_261213003934b476a8` | `2fe50d1a` | 01:41:45Z | 01:45:11Z | 206 s | 01:28:33Z | 709 s | 83 s | 998 s |
| 19 | git12 | `t_26121300111375914d` | `c9e44afd` | 01:41:48Z | 01:45:14Z | 206 s | 01:28:45Z | 697 s | 86 s | 989 s |
| 20 | git24 | `t_261212223314d00357` | `a00f75a8` | 01:41:52Z | 01:45:16Z | 204 s | 01:28:47Z | 695 s | 90 s | 989 s |
| 21 | git30 | `t_2612122219358f9217` | `755639af` | 01:41:56Z | 01:45:19Z | 203 s | 01:28:52Z | 690 s | 94 s | 987 s |

The 21 rows above are the brief-allocated cohort in squash order. The four
extra squashes in the same pass (git6 at offset 0 s, git7 at 53 s, git3 at
71 s, git5 at 99 s) carry no done seconds in this brief and are excluded from
every cohort statistic; they are counted only in the pass shape (25 in 99 s).

Wave arithmetic, derived this session (stdlib `datetime`): the pass is 25
squashes in 99 s (01:40:22Z-01:42:01Z); the 21 allocated squash seconds span
89 s (01:40:27Z-01:41:56Z) and their done seconds span 61 s
(01:44:18Z-01:45:19Z) in exactly the same order — 0 inversions in 210 pairs
(the done scan preserves pass order). Cohort READY->done (n=21): median
1039 s, range 987-1124 s, mean 1041.8 s. Cohort squash->done lag (n=21):
median 221 s, range 203-231 s. READY->pass-start (n=21): median 777 s, range
690-888 s. In-pass offset (n=21): median 44 s, range 5-94 s. Inter-pass gaps
around this wave: 900 s into this pass (01:25:22Z -> 01:40:22Z), 803 s out
(01:42:01Z -> 01:55:24Z). Over the last 120 first-parent commits the n=17
inter-pass gaps (break >300 s) have median 856 s, range 314-925 s — the same
~14 min sweep the wave242 audit measured (median 855.5 s, n=14 on 2026-12-13,
S), and no in-tree constant sets it (`burst/supervisor.py:33` NAP_S = 60 is
the empty-queue re-ask).

Decomposition, exact with zero residual on all 21 allocated rows (READY->done
= READY->pass-start + in-pass offset + squash->done lag), shown for the
subject, the comparator, and the cohort extremes:

| Seat | READY (B) | pass start 01:40:22Z − READY | in-pass offset | lag | sum | measured READY->done |
|---|---|---|---|---|---|---|
| git22 | 01:25:34Z | 888 s | 5 s | 231 s | 1124 s | 1124 s |
| git42 | 01:27:10Z | 792 s | 31 s | 226 s | 1049 s | 1049 s |
| git15 | 01:28:04Z | 738 s | 62 s | 218 s | 1018 s | 1018 s |
| git30 | 01:28:52Z | 690 s | 94 s | 203 s | 987 s | 987 s |

Phase anchor (mixed B/M, labelled): the previous pass's last squash is at
01:25:22Z (M); git15's READY at 01:28:04Z (B) is 162 s after it and the
earliest cohort READY (git22, 01:25:34Z) is 12 s after it, so no cohort READY
can have been in that pass and all 21 waited for the next one — 900 s after
the previous pass end, of which 690-888 s remained after their READYs. The
queue collection snapshot second inside a pass is NIC, so "missed by 162 s"
is bounded to the last-squash anchor, not claimed against the snapshot.

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave242-landing-1212.md:1-26,42-103,162-184,317-388`
   (2026-12-13, commit `18dd16a`) — the subject artifact and this row's direct
   predecessor: owns the M/B/S/D/NIC legend, the two-clock decomposition, the
   124-126 s lag (n=2) this wave re-measures at n=21, the ranked criteria, and
   the `opencode.json` scope-note precedent.
2. `studies/git44-wave244-landing-1212.md:1-47` (2026-12-13, commit `828c859`)
   — the latest landed wave audit read for form; its different ranked criteria
   (G/M/D/C/N) are not mixed into this seat's CUT/EVID/COST/CHECK form.
3. `studies/git12-zero-recovery-landing-1212.md` (2026-12-12, commit
   `3f45433`) — owns the `LANDED.sha != READY.sha` normal case and the refill
   trigger shape (per predecessor).
4. `studies/wave-landing-order-1210.md` (2026-12-11, commit `267a088`) —
   owns in-batch landing order and its anchor
   `superleader/landing_process.py:973-992` (re-verified this session at
   `:973,987`, records processed in stored order, no re-sort).
5. `studies/claim-lease-lifecycle-1210.md` (2026-12-11, commit `7943a8e`) —
   owns the pulse as the flip/re-claim pair (per predecessor).
6. `studies/first-seen-duration-drivers-1210.md` (2026-12-11, commit
   `3b2fb98`) — owns SEEN semantics: `notes_of` drops the event `at`
   (re-verified this session at `burst/supervisor.py:102`), so SEEN timing is
   not reconstructable in-clone beyond the brief's second.
7. `studies/done-taxonomy-1210.md` (2026-12-11, commit `5c57765`) — owns
   LANDED-note semantics (per predecessor).
8. `superleader/land_gate.py:140-159` (last touch `2bc5454`, 2026-12-09) —
   the gate that lands on SEEN-before-READY with no intervening FIX
   (re-verified this session at `:147,157`).
9. `superleader/landing_process.py:973,987` (last touch `07cb77c`,
   2026-12-10) — one landing pass, records in stored order, no re-sort.
10. `tools/study_freshness_check.py:1-13` (last touch `1a4a4c6`,
    2026-12-10) — the dated-source freshness rule (tool 60 d / method 2 y).

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Interval subtraction on a single clock (UTC seconds): every delta above is
  a stdlib `datetime` difference of two instants, never of two clocks; spans
  mixing B and M are labelled mixed where used.
- Censor bounds: legs whose interior instants are absent (E2-E5) are reported
  as bounds with anchors named, never as points.
- Queueing decomposition: READY->done = wait-to-pass-start (sweep phase) +
  in-pass offset + squash->done reporting lag; exact, zero residual, n=21.
- Median of a sample reported with n and range (n=21 cohort, n=17 gaps),
  because a mean alone hides the 314 s short gap and the 888 s sweep tail.
- Inversion count over paired orderings (squash order vs done order, 0 in
  210 pairs) as a no-reordering check on the done scan.

## Findings

- **F1. A 25-squash pass in 99 s carried all 21 brief-allocated seats; the
  done seconds are a later scan of the same rows in the same order.** Squashes
  01:40:22Z-01:42:01Z (M), allocated dones 01:44:18Z-01:45:19Z (B), 0
  inversions in 210 pairs. The wave this brief describes is this pass (pass
  boundaries on the first-parent chain, >300 s breaks this session); the 4
  extra squashes in the pass (git3/git5/git6/git7) have no done seconds stated
  in this brief and are excluded from cohort lags, counted only in the pass
  shape.
- **F2. The squash->done lag this wave is 203-231 s (n=21, median 221 s) — a
  third distinct band, above wave242's 124-126 s (n=2) and wave230's 185-195 s
  (n=13, S).** Three waves, three disjoint bands: the lag is a per-wave
  reporting-scan measurement, not a constant of the system, and any audit
  that treats one wave's lag as the fleet lag is wrong by up to ~100 s. On the
  subject row the lag is 218 s of its 1018 s READY->done (21.4 %).
- **F3. READY->done is sweep phase + queue position + lag — exact, zero
  residual, on all 21 stated rows.** The 690-888 s sweep-phase term (READY to
  pass start, median 777 s) is 69.9-79.0 % of each row's READY->done; the
  in-pass offset adds only 5-94 s (median 44 s); the row contributes nothing
  to its own wait beyond being in the queue.
- **F4. Every cohort READY posted just after the previous pass ended (12 s to
  210 s after its last squash at 01:25:22Z, mixed B/M) and therefore waited a
  full sweep.** git15's READY is 162 s after that anchor. This is a phase
  illustration anchored to the last-squash second, not to the NIC collection
  snapshot: even a READY landing seconds after a pass pays the whole ~900 s
  inter-pass gap.
- **F5. The dominant wait is still before the first READY, but the ratio fell
  sharply this cycle.** Filing -> READY is 2289 s (38 m 09 s) on the subject
  row = 2.25x its READY->done (1018 s); wave242 measured 8576 s / 10.05x on
  its subject row (S). The anchor differs in kind, stated plainly: this
  subject was itself a fill2e replacement filed at 00:49:55Z minutes after
  the wave242 probes, so its filing->READY span is a refill-to-READY span, not
  a long-lived row's span. The interior legs (claim/404/mirror/pulse) are NIC
  on this row, so no leg's share is claimed; the span itself is measured
  (D->B).
- **F6. First-try on every in-clone measure; the hub FIX ledger is NIC.**
  Exactly one commit in all refs names the row and it is the squash (1 file,
  469 insertions, no merges); blob `86dfcef5` identical at squash, HEAD and
  hash-object; 0 refs name the row's branch; the artifact-internal builder
  sha `05a6700411ec...` is absent from this clone. The subject artifact's own
  check block records a single green pytest run with no FIX round
  (`studies/git15-wave242-landing-1212.md:443-469`). This brief states no hub
  READY sha for the cohort, so no READY-sha absence claim is made beyond the
  artifact-internal one. No FIX claim is made from the hub side — this is a
  bounded negative, not an affirmative verdict on hub notes.
- **F7. The sweep persists at ~856 s median (n=17, range 314-925 s) and this
  pass is the largest in the measured window (25 squashes).** No constant in
  this clone sets the cadence (`burst/supervisor.py:33` NAP_S = 60). Pass size
  is a count of queued READYs at that sweep (M), not a claimed cause.
- **F8. The refill reaction is again fast and probe-driven.** From the subject
  done (01:45:02Z, B) to probe 1 is 64 s, probe 2 follows 169 s later, and
  this replacement row is filed 180 s after probe 2 (413 s after the subject's
  done). The seat was re-filled by a row whose filing decode is itself the
  evidence (D).

## Ranked conclusion (first = do first)

Criteria, stated before scoring, each 1-5 with 5 best (reused from the
wave242 predecessor, `studies/git15-wave242-landing-1212.md:319-325`):
**CUT** — removes a dominant measured wait; **EVID** — decidable from clocks
and files in this clone; **COST** — cheap to adopt (5 = mechanism already
present, change is a note or a discipline); **CHECK** — verifiable at the
next freeze. Stated tiebreak: on equal totals the option a lead can apply
this wave, with no code and no other team's runner, ranks first.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha and its committer second, and `done` is reported as a separate field — never as the landing second.** | 2 | 5 | 5 | 5 | **17** |
| B | **Drain the landing queue on READY instead of on a ~856 s sweep: a READY row waits for the next pass, not for its own turn.** | 5 | 5 | 2 | 5 | **17** |
| C | **Serve the brief at claim time and alarm on an unreadable one: no claimed row waits hours for a mirror.** | 4 | 3 | 3 | 4 | **14** |
| D | **REJECTED: export hub note timestamps into the worktree so audits stop needing NIC bounds.** | 1 | 2 | 1 | 2 | **6** |

Arithmetic, checked: A = 2+5+5+5 = 17; B = 5+5+2+5 = 17; C = 4+3+3+4 = 14;
D = 1+2+1+2 = 6.

**Winner: A, on the tiebreak — re-measured at n=21, not inherited.** Wave242
ranked the same option first on a 2-row, 124 s lag; this wave re-derives it
on 21 rows where the lag is 203-231 s (median 221 s, 21.4 % of the subject's
READY->done) and is a third disjoint band from the two prior waves (F2) —
which strengthens, not weakens, the case: a per-wave-varying lag presented as
"landing latency" misattributes by a wave-dependent amount. The mechanism is
already present (the pass produces the squash in stored order,
`superleader/landing_process.py:973,987`; the gate lands on SEEN+READY,
`superleader/land_gate.py:147,157` per the lines read this session), so only
the note text and reporting discipline change: COST = 5, and a lead can apply
it this wave with no code. Reporting READY->squash (800 s here) instead of
READY->done (1018 s) removes the misattribution term entirely.

**B is the larger cut and loses only the tiebreak.** It attacks the 690-888 s
sweep-phase term (F3, exact on 21/21 rows; median 777 s, ~74 % of
READY->done) and COST = 2 because no constant in this clone sets the pass
cadence (F7). Second, not rejected: its evidence is the strongest in the
table, now at n=21 rather than n=2.

**C is third** because its target span remains the largest measured one
(2289 s, F5) but its interior attribution is NIC on this row (E2-E5); the 404
leg is not even stated for this subject row in this brief, so its share is
bounded to [0, 2289] s and cannot be scored above EVID = 3.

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

- The squash->done lag: this wave 203-231 s (n=21) vs wave242's 124-126 s
  (n=2) and wave230's 185-195 s (n=13, S). A next-wave lag landing in any band,
  or a fourth, decides whether the band is per-wave scan noise or a moved
  constant — report n with it.
- The sweep-phase term (median 777 s here, n=21) shrinks toward the in-pass
  offset alone (median 44 s here) if the pass is triggered by READY.
- Inter-pass median stays near 856 s (n=17 here) or moves if the cadence
  changes; the 162 s phase-miss cost (F4) is the per-row price of the sweep.
- The pre-READY span stays measured with NIC interiors (2289 s here) — no
  invented instant appears in any future audit.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:1-13`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill21 brief — allocation lines, done/READY seconds (no READY shas), OPEN=0 probes | 2026-12-13 | row `t_26121301515569d7c1` brief | tool | E6, E8, E9, E11; every B clock; cohort table |
| S2 | Landed-commit and pass replay in-clone this session (squash identities, committer seconds, parents, stats, blob equality, ref/sha absence, pass composition, cadence gaps) | 2026-12-13 | `git log`/`git show` this session, freeze 2026-12-13T02:03:56Z | tool | F1, F2, F6, F7; the cohort table |
| S3 | Direct predecessor — `studies/git15-wave242-landing-1212.md` | 2026-12-13 | commit `18dd16a` | tool | subject artifact; tier legend; prior lag bands (S); scope-note precedent; F6 check block |
| S4 | Latest landed wave audit — `studies/git44-wave244-landing-1212.md` | 2026-12-13 | commit `828c859` | tool | form cross-check; criteria not mixed |
| S5 | Fill21 meta-audit — `studies/git12-zero-recovery-landing-1212.md` | 2026-12-12 | commit `3f45433` | tool | LANDED/READY sha distinction |
| S6 | In-batch landing order — `studies/wave-landing-order-1210.md` | 2026-12-11 | commit `267a088` | tool | order ownership; F1 |
| S7 | Pulse as flip/re-claim — `studies/claim-lease-lifecycle-1210.md` | 2026-12-11 | commit `7943a8e` | tool | E5 mechanism |
| S8 | SEEN semantics (`notes_of` drops `at`) — `studies/first-seen-duration-drivers-1210.md` | 2026-12-11 | commit `3b2fb98` | tool | E6; why SEEN timing is B-only |
| S9 | DONE taxonomy, LANDED note shape — `studies/done-taxonomy-1210.md` | 2026-12-11 | commit `5c57765` | tool | A; the LANDED note contract |
| S10 | Landing pass — one pass, records in stored order | 2026-12-10 | `superleader/landing_process.py:973,987` (last touch `07cb77c`) | tool | F1, F7; the pass mechanism |
| S11 | Landing gate — SEEN before READY, no intervening FIX | 2026-12-09 | `superleader/land_gate.py:140-159` (last touch `2bc5454`) | tool | F6; the gate's land rule |
| S12 | Burst supervisor — NAP_S queue poll, `notes_of` | 2026-12-12 | `burst/supervisor.py:33,102` (last touch `d5cdeba`) | tool | F7; E6 NIC boundary |
| S13 | Freshness rule (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py:1-13` (last touch `1a4a4c6`) | tool | this section's threshold |

Dated sources inside their class: S1-S13 = 13 tool sources (all dated
2026-12-09 or later, inside 60 d of 2026-12-13). Total 13 dated sources;
proven math is listed above and not counted here.

## Risks and honest negatives

- **This brief states no READY sha for any cohort row** (the wave242 brief
  stated them). READY-sha legs are therefore NIC here beyond the
  artifact-internal builder sha; no hub READY sha is invented or borrowed.
- **Only one pass is measured.** The n=21 lag/decomposition is exact within
  this pass but all 21 rows share one sweep and one done scan; cross-wave
  claims rest on the S-tier prior bands, labelled as such.
- **READY->squash spans mix B and M clocks; READY->done spans are B+B.** The
  800 s / 218 s figures are labelled mixed and used because the mixing is the
  finding (F2, F4).
- **The claim/404/mirror/pulse instants are NIC, and the 404 leg is not
  stated for this row at all.** The 2289 s pre-READY span is measured; its
  interior attribution is bounded, never pointed. No FIX round is inferred
  from the hub side (F6 is a bounded negative).
- **The brief's bare times carry no date.** 2026-12-13 is inferred from
  sequence plus the squash committer date (stated in Freeze times); if the
  hub date differed, every delta here is date-invariant except E1/E10 filing
  spans, which are decode-anchored.
- **Pass boundaries depend on the >300 s break rule** stated in the cohort
  section; the 314 s gap in the n=17 set shows a possible mid-pass split.
  The median is reported with range and n for that reason.
- **`tools/test_study_door.py`, named by the kit preamble, does not exist in
  this checkout** (`ls tools/` shows only `study_freshness_check.py`) — the
  same gap the wave242 predecessor rides. The FIRST-GO note lives on this
  row's only file accordingly.
- **`opencode.json` is a pre-existing unstaged harness edit**, present before
  this row's first edit and disowned above; it is neither committed nor
  reverted here.
- **No board artefact exists in this clone** (`.superleader/` is gitignored),
  so every hub-side instant is B or NIC.

## FILES

`studies/git15-wave247-landing-1212.md` (new, this file only).

## Check lines

- `test -e studies/git15-wave247-landing-1212.md` before this row's first edit
  -> absent (exit 1); wave247 glob -> 0 files (stand-down, done-when 0);
  brief CHECK before edit -> exit 2, no such file (red).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave247-landing-1212.md`
  -> `54` (exit 0; floor >= 5 met; the Sources table alone carries 13 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave247-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave247-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-13` (exit 0; no STALE — the oldest dated source is 4 days before the reference).
- Commit scope: `git show --stat` on this row's commits -> exactly one path,
  this file; `git status --porcelain` -> only the pre-existing
  `opencode.json` harness edit (disowned above, never committed).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 266.00s (0:04:25)`
  (exit 0, checker sub-agent run at the first commit; a study row changes no
  code, so this is the baseline's own suite).

## READY line

`READY burst/t_26121301515569d7c1 3619771b8ceba0335de9a22003124c66bd5091da`

(the sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave242-landing-1212.md:461-469`. CHECK outputs recorded
above: grep count 54, freshness dated=16 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
