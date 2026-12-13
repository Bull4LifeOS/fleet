# git15 wave255 landing audit: a 25-squash pass in 224 s zeroed the 23 allocated seats (plus 2 extras) — git15 READY->squash 976 s is 776 s of sweep phase plus a 200 s in-pass offset, the squash->done lag is 231-368 s (n=23, median 268 s, falling head-to-tail with one +2 s exception) and the pre-READY span rose to 2182 s (1.79x the landing)

Slug: `studies/git15-wave255-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_2612130342182daab9` (SL-GOAL fill23, cycle255 replacement; filed
2026-12-13T03:42:18Z by row-id decode). Subject row: `t_261213023619b25dba`
(SL-GOAL fill22, cycle251 replacement; filed 2026-12-13T02:36:19Z by row-id
decode), which delivered `studies/git15-wave251-landing-1212.md` and landed as
squash `ca592ce56116e2f858d1c6d49837d4ebc9a5f9b5` (committer
2026-12-13T03:28:57Z, converted from the stored `-05:00`).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven math
flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave255-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit and not row work (measured
by `git status --porcelain` at row start: ` M opencode.json`; in-tree
precedent `studies/git15-wave251-landing-1212.md:18-24`); it is neither
committed nor reverted here. This row's commits add the study file by explicit
path, never `git add -A`. After this row's commits the branch diff vs base
lists exactly one path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject done `03:32:59Z`, SEEN+READY at
  `03:12:41Z` (no READY sha stated in this brief for the subject row; READY
  shas are stated for git10 and git32 only), leader probes `03:36:21Z` +
  `03:39:10Z` (OPEN=0 each, identical zero-set), scoped landed >=1167
  (cycle255). The brief gives times without a date; the date 2026-12-13 is
  inferred from sequence (READY < squash < done < probes < this row's
  03:42:18Z filing, all on the same morning) and confirmed by the git
  committer dates of the squashes (tier M). No finding rests on the
  scoped-landed total.
- **Git freeze (tier M):** HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`,
  committer 2026-12-13T03:29:21Z (converted from `2026-12-12T22:29:21-05:00`) —
  itself the last squash of the audited pass.
- **Wall-clock freeze (tier M):** first measurement this session
  2026-12-13T03:54:54Z (`date -u`); every git measurement below was taken at
  or after that freeze on this worktree.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `ls tools/` shows only `study_freshness_check.py`, the same gap the wave251 predecessor rides at `studies/git15-wave251-landing-1212.md:42,492-495`)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own row `t_261213023619b25dba` (SL-GOAL fill22) land in the
  2026-12-13T03:31-03:33Z burst_lander wave and zero the seat; its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line + READY
  at/by/sha -> LANDED note sha/at) with per-leg clock tiers; READY->LANDED
  latency; first-try or FIX-rounds; >=5 dated sources; ranked fleet lesson,
  first = do first. Done-when: evidence table with row ids + timestamps +
  LANDED sha; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave255-landing-1212.md`
  >= 5; `git status` shows only this file added by this row; READY note with
  branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), the
  row-id decode, the two-clock decomposition (sweep phase + in-pass offset +
  squash->done lag) and the ranked-conclusion form come from the same-seat
  landed predecessor `studies/git15-wave251-landing-1212.md` (2026-12-13,
  commit `ca592ce5` — the very artifact this row's subject delivered). No prior
  study owns this slug or the wave255 pass: `test -e
  studies/git15-wave255-landing-1212.md` failed and the wave255 glob returned
  0 files, measured before the first edit (red CHECK: grep exit 2, no such
  file), so no sibling landing stands this row down.
- **DATA (measured 2026-12-13 on this worktree, branch
  `burst/t_2612130342182daab9`, before any edit):** the landed squash
  `ca592ce56116e2f858d1c6d49837d4ebc9a5f9b5`, parent
  `d006acb54c199c8dfddbbcaa8551c96c7c04cb9a`, 1 file, 531 insertions, committer
  2026-12-13T03:28:57Z (stored `-05:00`, converted); blob
  `0101dc96e478739eeae3056bdba00005f402c820` identical at the squash and at HEAD;
  exactly one commit in all refs names row `t_261213023619b25dba`
  (`git log --all --grep`) and it is the squash; the artifact-internal builder
  sha (`studies/git15-wave251-landing-1212.md:525`, `252ee8338bea...`) is absent
  from this clone (`git cat-file -t` fails, exit 128). The landing pass is 25
  squashes in 224 s (03:25:37Z-03:29:21Z): the 23 brief-allocated seats plus
  git1 interior (03:27:17Z) and git5 tail (03:29:21Z); the preceding commit is
  a Feed single at 03:16:15Z and no later commit exists in this clone;
  inter-pass gaps over the last 160 first-parent commits (break at >300 s,
  n=15 gaps) have median 786 s, range 322-1732 s. Brief clocks (label B): done
  03:32:59Z, SEEN+READY 03:12:41Z, probes 03:36:21Z + 03:39:10Z. Row-id
  instants are decoded (label D): subject 2026-12-13T02:36:19Z, this row
  2026-12-13T03:42:18Z. Hub-side claim/BURST-404/mirror/pulse instants and the
  hub FIX ledger are NIC: `.superleader/` is gitignored and no board artefact
  exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines; (2) replay the squash and the
  surrounding pass on the first-parent chain; (3) decompose READY->done
  exactly on all 22 READY-stated allocated rows (git6 unstated), flagging the
  git32 clock conflict instead of smoothing it; (4) grade every chain leg
  M/B/D/S/NIC, interior legs as censor bounds with named anchors; (5) answer
  first-try from the in-clone measures; (6) ranked conclusion reusing the
  predecessor criteria with a stated tiebreak, winner first; (7) checker
  sub-agent re-runs the brief CHECK, the freshness tool and the full suite.
  No code is written on this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 wave255 slugs; (2) evidence table carries the subject row id, the LANDED
  squash sha with its committer second, and every leg graded; (3) >=5 dated
  sources inside thresholds, tallied; (4) ranked conclusion has criteria
  before scoring, an arithmetic line, a winner and a cross-cycle check;
  (5) interior legs reported as bounds, never invented instants; (6)
  READY->LANDED decomposed exactly on all 22 READY-stated rows with the git32
  conflict flagged, not hidden; (7) first-try answered with the in-clone
  measures and the NIC boundary named; (8) the brief CHECK >= 5 and freshness
  exit 0; (9) `git status` after this row's commits lists only this file by
  this row; (10) no key, token, person, account or company name written
  anywhere.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

Done-when 0: target file absent on this base — `test -e
studies/git15-wave255-landing-1212.md` failed and the wave255 glob returned 0
files, both measured before the first edit — so no sibling landing stands this
row down and this row writes.

- **DECIDED: mirror-404 conditional — not applicable, proceed.** My brief is
  readable and allocates the subject row as done 03:32:59Z with its SEEN+READY
  second stated; the landed squash `ca592ce5` exists in-clone. The 404-mirror
  described in the brief concerns other rows' state, not this row's, so no
  wait and no rebuild.
- **DECIDED: other open rows — read as context, never touched.** The brief's
  "Scoped landed >=1167 (cycle255)" is a relayed census number (tier B); no
  finding rests on it. This study touches no other row's state.

## Question

The 2026-12-13T03:31-03:33Z burst_lander wave zeroed git15's seat for the
seventh time in the visible chain (each time the seat's own study row landed
and a replacement was filed minutes later). **By what chain did row
`t_261213023619b25dba` land in the 03:31-03:33Z wave, how long was its
READY->LANDED on stated clocks, was it first-try, and which fleet lesson
ranks first?**

## Evidence boundary (read before the tables)

**M (measured in git/code this run, 2026-12-13):** squash identities,
committer seconds, parents, stats, blob equality, ref/sha absence, pass
composition and cadence gaps on the first-parent chain, in-tree constants
and module line refs.

**B (brief/hub-stated, 2026-12-13):** the 23 done seconds, 22 SEEN+READY
seconds (none stated for git6), READY shas for git10 (`b099be323ab1`) and
git32 (`8051b83c575f`) only, the OPEN=0 probes, the scoped-landed total.
These come from the brief as delivered (a mirror); no board artefact exists
in this clone. This brief states no READY sha for the subject row.

**S (measured by a prior study at its own freeze):** the wave251 lag band
172-213 s (n=22, median 177.5 s), the wave247 band 203-231 s (n=21, median
221 s), the wave242 band 124-126 s (n=2) and the wave230 band 185-195 s
(n=13) per `studies/git15-wave251-landing-1212.md:298-313`;
`studies/wave-landing-order-1210.md`'s ordering rule;
`studies/claim-lease-lifecycle-1210.md`'s pulse mechanism;
`studies/first-seen-duration-drivers-1210.md`'s SEEN semantics.

**D (decoded/derived):** row-id first-12-digits `YYMMDDHHMMSS` UTC instants
(subject 2026-12-13T02:36:19Z, this row 2026-12-13T03:42:18Z), and every
arithmetic span below, computed with stdlib `datetime` this session.

**NIC (not in clone; absence reported, never filled):** the claim instant,
the BURST-404 instant (not stated for this row in this brief), the
BRIEF-MIRROR instant, the AGENT-PULSE flip instant, the hub FIX ledger, the
hub READY shas (unstated in this brief for the subject row), the lander pass's
queue collection snapshot second. Each interior leg is reported as a censor
bound with its anchors named, never as a point.

## Evidence table — git15 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261213023619b25dba` filed (SL-GOAL fill22) | 2026-12-13T02:36:19Z | 2182 s before E6; 3400 s before E8 | D: row id first 12 digits |
| E2 | Claim of the subject row | instant NIC; bounded to (E1, E6) | width 2182 s — interior undecided | M-negative/B: no board artefact in clone; the brief names no claim second for this row |
| E3 | BURST-404: brief unreadable on the 404 mirror | instant NIC; not stated for this row in this brief; bounded to (E1, E5) | duration unknown, bounded to [0, 2182] s | B-negative: this brief allocates the row as done with READY stated; the 404-mirror lines concern other rows |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | instant NIC; bounded to (E1, E6) | — | B: this row's own brief is itself a mirror delivery |
| E5 | AGENT-PULSE: row flips to `todo` | instant NIC; bounded to (E2, E6); the allocation phrasing "SEEN+READY" (B) states the row posted SEEN by E6 | — | B + S: pulse mechanism `studies/claim-lease-lifecycle-1210.md` per predecessor |
| E6 | SEEN + READY posted; no READY sha stated in this brief for this row | 2026-12-13T03:12:41Z | 976 s before E7; 1218 s before E8; 214 s before the Feed single at 03:16:15Z (mixed B/M) | B: this brief, git15 allocation line; artifact-internal builder sha `252ee8338bea...` absent in clone (M-negative, `git cat-file -t` exit 128) |
| E7 | LANDED: squash `ca592ce56116e2f858d1c6d49837d4ebc9a5f9b5`, 1 file, 531 insertions, parent `d006acb5` (git38's squash, the pass predecessor) | 2026-12-13T03:28:57Z | 200 s after pass start; 242 s before E8; 21st of 23 allocated squashes (22nd of 25 in the pass) | M: `git show ca592ce5` this session |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T03:32:59Z | 242 s after E7; 1218 s after E6 | B: this brief, git15 allocation line |
| E9 | Seat zeroed; leader probes | 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z, OPEN=0 each, identical | 202 s / 371 s after E8 (for the subject done second); probes 169 s apart | B: brief Intent line |
| E10 | This fill23 replacement row filed `t_2612130342182daab9` | 2026-12-13T03:42:18Z | 188 s after the second probe; 559 s after E8 | D: this row id |
| E11 | Cohort comparator git42: row `t_261213023642a74a90` filed 2026-12-13T02:36:42Z (D); SEEN+READY 2026-12-13T03:11:57Z (B, no sha stated); squash `18d0a955` 2026-12-13T03:27:52Z, 1 file (M); done 2026-12-13T03:32:26Z (B) | see left | READY->pass-start 820 s; in-pass offset 135 s; squash->done 274 s; READY->done 1229 s | D+B+M as labelled per leg; `git show 18d0a955` this session |

Chain reading: the only hard clocks on the subject row are the filing decode
(E1), the READY second (E6, B) and the squash second (E7, M); everything
between E1 and E6 is NIC, so the pre-READY span 2182 s is measured while its
cause is named in form (claim/404/mirror/pulse) but not timed. The landing
half (E6->E8, 1218 s) is 1.79x shorter than the pre-READY half (E1->E6,
2182 s): the row spent 36 m 22 s getting to a live READY and 20 m 18 s being
landed.

## Cohort/pass table — the wave255 pass on two clocks (git M vs board B)

The pass is 25 squashes in 224 s (first-parent gaps <=300 s inside the pass):
the 23 brief-allocated seats plus git1 (`34ddc681`, 03:27:17Z, offset 100 s,
between git33 and git45) and git5 (`d55de4eb`, 03:29:21Z, offset 224 s, the
pass tail and this clone's HEAD). The preceding commit is a Feed single at
03:16:15Z (`f09ef1db`) and no following commit exists in this clone at the
git freeze; pass boundaries are first-parent gaps >300 s. Pass start below
is the first allocated squash, git17 at 03:25:37Z.

| # | Seat | Row | Squash (M) | Squash sec (M) | Done sec (B) | Lag squash->done (M+B) | READY sec (B) | READY->pass-start (B+M) | In-pass offset (M) | READY->done (B+B) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git17 | `t_26121302362283bc2d` | `3eb76d1d` | 03:25:37Z | 03:31:45Z | 368 s | 03:10:24Z | 913 s | 0 s | 1281 s |
| 2 | git10 | `t_2612130151474f1cc0` | `edb311bf` | 03:25:54Z | 03:31:48Z | 354 s | 03:10:44Z | 893 s | 17 s | 1264 s |
| 3 | git50 | `t_261213023645615af2` | `637148c9` | 03:26:03Z | 03:31:51Z | 348 s | 03:10:49Z | 888 s | 26 s | 1262 s |
| 4 | git47 | `t_261213025252467e73` | `60cdbf81` | 03:26:34Z | 03:31:55Z | 321 s | 03:11:07Z | 870 s | 57 s | 1248 s |
| 5 | git33 | `t_2612130224126ac4c5` | `96ff4f9a` | 03:26:59Z | 03:31:59Z | 300 s | 03:11:22Z | 855 s | 82 s | 1237 s |
| 6 | git45 | `t_26121302524961211b` | `9d92690d` | 03:27:23Z | 03:32:09Z | 286 s | 03:11:33Z | 844 s | 106 s | 1236 s |
| 7 | git35 | `t_261213022413839ccb` | `6d68496e` | 03:27:33Z | 03:32:12Z | 279 s | 03:11:37Z | 840 s | 116 s | 1235 s |
| 8 | git12 | `t_261213023614e7ef3e` | `2a6e4684` | 03:27:39Z | 03:32:16Z | 277 s | 03:11:39Z | 838 s | 122 s | 1237 s |
| 9 | git32 | `t_2612130252325b7b8f` | `e54b0c12` | 03:27:45Z | 03:32:24Z | 279 s | 02:27:17Z | 3500 s | 128 s | 3907 s |
| 10 | git42 | `t_261213023642a74a90` | `18d0a955` | 03:27:52Z | 03:32:26Z | 274 s | 03:11:57Z | 820 s | 135 s | 1229 s |
| 11 | git19 | `t_2612130236266b5924` | `88863786` | 03:27:57Z | 03:32:29Z | 272 s | 03:12:10Z | 807 s | 140 s | 1219 s |
| 12 | git29 | `t_261213023639c72a1a` | `38e8a5b5` | 03:28:03Z | 03:32:31Z | 268 s | 03:12:17Z | 800 s | 146 s | 1214 s |
| 13 | git13 | `t_261213023616f1752f` | `22c681c6` | 03:28:07Z | 03:32:33Z | 266 s | 03:12:21Z | 796 s | 150 s | 1212 s |
| 14 | git20 | `t_2612130236270402dd` | `0dcf97b5` | 03:28:11Z | 03:32:35Z | 264 s | 03:12:26Z | 791 s | 154 s | 1209 s |
| 15 | git16 | `t_2612130236216edeba` | `ee25ab85` | 03:28:15Z | 03:32:38Z | 263 s | 03:12:29Z | 788 s | 158 s | 1209 s |
| 16 | git40 | `t_2612130252416a2ccb` | `087ed4d1` | 03:28:17Z | 03:32:40Z | 263 s | 03:12:30Z | 787 s | 160 s | 1210 s |
| 17 | git9 | `t_261213015145173538` | `aeb8f92a` | 03:28:24Z | 03:32:43Z | 259 s | 03:12:32Z | 785 s | 167 s | 1211 s |
| 18 | git6 | `t_261213021025507b66` | `33bf11e2` | 03:28:35Z | 03:32:48Z | 253 s | — (unstated) | — | 178 s | — |
| 19 | git27 | `t_2612130224106a01d5` | `121bf447` | 03:28:39Z | 03:32:51Z | 252 s | 03:12:36Z | 781 s | 182 s | 1215 s |
| 20 | git38 | `t_261213025238934b96` | `d006acb5` | 03:28:50Z | 03:32:56Z | 246 s | 03:12:37Z | 780 s | 193 s | 1219 s |
| 21 | git15 | `t_261213023619b25dba` | `ca592ce5` | 03:28:57Z | 03:32:59Z | 242 s | 03:12:41Z | 776 s | 200 s | 1218 s |
| 22 | git14 | `t_261213023618b28966` | `8cbbe92d` | 03:29:07Z | 03:33:02Z | 235 s | 03:12:42Z | 775 s | 210 s | 1220 s |
| 23 | git46 | `t_261213025250de4eea` | `d3a85a99` | 03:29:13Z | 03:33:04Z | 231 s | 03:12:49Z | 768 s | 216 s | 1215 s |

Wave arithmetic, derived this session (stdlib `datetime`): the allocated
pass is 23 squashes in 216 s (03:25:37Z-03:29:13Z), 224 s including the two
extras; their done seconds span 79 s (03:31:45Z-03:33:04Z) in exactly the
same order — 0 inversions in 253 pairs (the done scan preserves pass order).
Cohort READY->done (n=22 READY-stated): median 1219.5 s, range 1209-3907 s,
mean 1350.3 s; excluding the git32 outlier (n=21): median 1219 s, range
1209-1281 s, mean 1228.6 s. Cohort squash->done lag (n=23): median 268 s,
range 231-368 s, mean 278.3 s. READY->pass-start (n=22): median 803.5 s,
range 768-3500 s; excluding git32 (n=21): median 800 s, range 768-913 s,
mean 818.8 s. In-pass offset (n=23): median 146 s, range 0-216 s. Inter-pass
gaps around this wave: 562 s into this pass (Feed single 03:16:15Z -> pass
start 03:25:37Z); no following commit exists in this clone at the git
freeze, so the out-gap is unmeasured here. Over the last 160 first-parent
commits the n=15 inter-pass gaps (break >300 s) have median 786 s, range
322-1732 s — the same ~13 min sweep the wave251 audit measured (median
804.5 s, n=20 on 2026-12-13, S), and no in-tree constant sets it
(`burst/supervisor.py:33` NAP_S = 60 is the empty-queue re-ask).

Decomposition, exact with zero residual on all 22 READY-stated rows
(READY->done = READY->pass-start + in-pass offset + squash->done lag), shown
for the subject, the comparator, and the cohort extremes:

| Seat | READY (B) | pass start 03:25:37Z − READY | in-pass offset | lag | sum | measured READY->done |
|---|---|---|---|---|---|---|
| git17 | 03:10:24Z | 913 s | 0 s | 368 s | 1281 s | 1281 s |
| git42 | 03:11:57Z | 820 s | 135 s | 274 s | 1229 s | 1229 s |
| git15 | 03:12:41Z | 776 s | 200 s | 242 s | 1218 s | 1218 s |
| git46 | 03:12:49Z | 768 s | 216 s | 231 s | 1215 s | 1215 s |
| git32 | 02:27:17Z | 3500 s | 128 s | 279 s | 3907 s | 3907 s |

Phase anchor (mixed B/M, labelled): every READY-stated row's READY second
(03:10:24Z-03:12:49Z, B) precedes the preceding Feed single at 03:16:15Z (M)
by 206-351 s — git15's READY by 214 s — and still waited through the 562 s
gap into the 03:25:37Z pass. The queue collection snapshot second inside a
pass is NIC, so "no READY simply arrived late" is bounded to the stated
seconds, not claimed against the snapshot. Either way the sweep phase
dominates: 768-913 s remains after READY for the 21 in-band stated rows
(git32's 3500 s is flagged separately, in Risks).

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave251-landing-1212.md:1-26,42-103,298-442,444-531`
   (2026-12-13, commit `ca592ce5`) — the subject artifact and this row's direct
   predecessor: owns the M/B/S/D/NIC legend, the two-clock decomposition, the
   172-213 s lag (n=22) this wave re-measures at n=23, the ranked criteria, and
   the `opencode.json` scope-note precedent.
2. `studies/git15-wave247-landing-1212.md` (2026-12-13, commit `593f9616`)
   — owns the 203-231 s lag (n=21) and the criteria form reused here (per
   predecessor).
3. `studies/git15-wave242-landing-1212.md` (2026-12-13, commit `18dd16a`)
   — owns the 124-126 s lag (n=2) and the criteria origin (per predecessor).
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
  in-pass offset + squash->done reporting lag; exact, zero residual, n=22.
- Median of a sample reported with n and range (n=23 cohort, n=15 gaps),
  because a mean alone hides the git32 outlier and the 3500 s tail.
- Inversion count over paired orderings (squash order vs done order, 0 in
  253 pairs) as a no-reordering check on the done scan.

## Findings

- **F1. A 25-squash pass in 224 s carried all 23 brief-allocated seats plus
  two extras; the done seconds are a later scan of the same rows in the same
  order.** Squashes 03:25:37Z-03:29:21Z (M): 23 allocated (03:25:37Z-03:29:13Z)
  plus git1 interior at 03:27:17Z and git5 tail at 03:29:21Z, neither in this
  brief's allocation; allocated dones 03:31:45Z-03:33:04Z (B), 0 inversions
  in 253 pairs. Unlike wave251, pass membership and brief allocation do not
  coincide exactly — two extra squashes ride the same sweep (M+B).
- **F2. The squash->done lag this wave is 231-368 s (n=23, median 268 s) —
  a fifth median band, and it falls across the pass with one exception.** The
  lag sequence falls from 368 s (git17) to 231 s (git46) with a single +2 s
  uptick at git32 (277 s -> 279 s): the done scan advances ~3.4 s per row
  over a 79 s span while the squash pass advances ~9.5 s per row over 216 s,
  so the lag compresses by 137 s from pass head to tail. The median (268 s)
  sits above wave247's 203-231 s (n=21, S), above wave251's 172-213 s (n=22,
  S), above wave230's 185-195 s (n=13, S), and above wave242's 124-126 s
  (n=2, S). The lag is a per-wave — indeed per-position-in-pass — reporting-
  scan measurement, not a constant of the system, and any audit that treats
  one wave's lag as the fleet lag is now wrong by up to ~140 s across bands.
  On the subject row the lag is 242 s of its 1218 s READY->done (19.9 %).
- **F3. READY->done is sweep phase + queue position + lag — exact, zero
  residual, on all 22 READY-stated rows.** The 768-913 s sweep-phase term
  (READY to pass start, median 800 s excluding git32) is the dominant term
  for every in-band row; unlike wave251 there is no late-READY control case
  this wave — the latest READY (git46, 03:12:49Z) still preceded pass start
  by 768 s. The in-pass offset adds 0-216 s (median 146 s, n=23); the row
  contributes nothing to its own wait beyond being in the queue. git32's
  3500 s term is the sole outlier and its READY second is itself in conflict
  with its filing decode (Risks), so it is excluded from the in-band median
  and reported alongside, never smoothed away.
- **F4. No READY this wave simply missed the pass by seconds — every READY
  predates the preceding Feed single yet still paid the whole gap.** All 22
  READY seconds (03:10:24Z-03:12:49Z, B) precede the Feed single at
  03:16:15Z (M) by 206-351 s, and the pass started 562 s after that single.
  This is a phase illustration anchored to stated seconds, not to the NIC
  collection snapshot: even a READY landing minutes before a pass ends can
  pay the whole ~562 s gap into the next one, and this wave adds no repair
  (no row READY'd inside the gap to show the short path).
- **F5. The dominant wait is still before the first READY, and the ratio rose
  again.** Filing -> READY is 2182 s (36 m 22 s) on the subject row = 1.79x
  its READY->done (1218 s); wave251 measured 1335 s / 1.45x, wave247 2289 s /
  2.25x and wave242 8576 s / 10.05x on their subject rows (S). The anchor
  differs in kind, stated plainly: this subject was itself a fill22
  replacement filed at 02:36:19Z minutes after the wave251 probes, so its
  filing->READY span is a refill-to-READY span, not a long-lived row's span.
  Across the cohort the 21 usable READY-stated spans run 1095-4847 s
  (median 2144 s; git9/git10 at 4847/4737 s filed earliest at 01:51:45Z/
  01:51:47Z, the five fill15 rows at 1095-1199 s filed 02:52:38Z-02:52:52Z).
  The interior legs (claim/404/mirror/pulse) are NIC on this row, so no leg's
  share is claimed; the span itself is measured (D->B). git32's span is
  excluded: its brief READY second precedes its filing decode (Risks).
- **F6. First-try on every in-clone measure; the hub FIX ledger is NIC.**
  Exactly one commit in all refs names the row and it is the squash (1 file,
  531 insertions, no merges); blob `0101dc96` identical at squash and HEAD;
  the artifact-internal builder sha `252ee8338bea...`
  (`studies/git15-wave251-landing-1212.md:525`) is absent from this clone
  (`git cat-file -t` exit 128), as are the two brief-stated READY shas for
  git10 (`b099be323ab1`) and git32 (`8051b83c575f`). The subject artifact's
  own check block records a single green pytest run with no FIX round
  (`studies/git15-wave251-landing-1212.md:508-521`). This brief states no hub
  READY sha for the subject row, so no READY-sha absence claim is made for
  the subject beyond the artifact-internal one. No FIX claim is made from
  the hub side — this is a bounded negative, not an affirmative verdict on
  hub notes.
- **F7. The sweep persists at ~786 s median (n=15, range 322-1732 s) and this
  pass carries two extras beyond the allocation.** No constant in this clone
  sets the cadence (`burst/supervisor.py:33` NAP_S = 60). Pass size is a
  count of queued READYs at that sweep (M), not a claimed cause; the two
  extras (git1, git5) show the sweep drains the whole READY queue, not just
  one brief's allocation.
- **F8. The refill reaction is again fast and probe-driven.** From the subject
  done (03:32:59Z, B) to probe 1 is 202 s, probe 2 follows 169 s later, and
  this replacement row is filed 188 s after probe 2 (559 s after the subject's
  done). The seat was re-filled by a row whose filing decode is itself the
  evidence (D).

## Ranked conclusion (first = do first)

Criteria, stated before scoring, each 1-5 with 5 best (reused from the
wave251 predecessor, `studies/git15-wave251-landing-1212.md:364-370`):
**CUT** — removes a dominant measured wait; **EVID** — decidable from clocks
and files in this clone; **COST** — cheap to adopt (5 = mechanism already
present, change is a note or a discipline); **CHECK** — verifiable at the
next freeze. Stated tiebreak: on equal totals the option a lead can apply
this wave, with no code and no other team's runner, ranks first.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha and its committer second, and `done` is reported as a separate field — never as the landing second.** | 2 | 5 | 5 | 5 | **17** |
| B | **Drain the landing queue on READY instead of on a ~786 s sweep: a READY row waits for the next pass, not for its own turn.** | 5 | 5 | 2 | 5 | **17** |
| C | **Serve the brief at claim time and alarm on an unreadable one: no claimed row waits hours for a mirror.** | 4 | 3 | 3 | 4 | **14** |
| D | **REJECTED: export hub note timestamps into the worktree so audits stop needing NIC bounds.** | 1 | 2 | 1 | 2 | **6** |

Arithmetic, checked: A = 2+5+5+5 = 17; B = 5+5+2+5 = 17; C = 4+3+3+4 = 14;
D = 1+2+1+2 = 6.

**Winner: A, on the tiebreak — re-measured at n=23, not inherited.** Wave251
ranked the same option first on a 22-row, 177.5 s median lag; this wave
re-derives it on 23 rows where the lag is 231-368 s (median 268 s, 19.9 % of
the subject's READY->done) and — the new evidence this wave adds — the
head-to-tail compression widened to 137 s within one pass (F2), with the
median band now the fifth distinct band across five measured waves
(124-126 s, 172-213 s, 185-195 s, 203-231 s, 231-368 s), which no constant
landing latency can do. A per-position-in-pass varying lag presented as
"landing latency" misattributes by a position-dependent amount of up to
137 s within one wave and ~140 s across waves. The mechanism is already
present (the pass produces the squash in stored order,
`superleader/landing_process.py:973,987`; the gate lands on SEEN+READY,
`superleader/land_gate.py:147,157` per the lines read this session), so only
the note text and reporting discipline change: COST = 5, and a lead can apply
it this wave with no code. Reporting READY->squash (976 s here) instead of
READY->done (1218 s) removes the misattribution term entirely.

**B is the larger cut and loses only the tiebreak.** It attacks the
sweep-phase term (F3, exact on 22/22 READY-stated rows; median 800 s
excluding the flagged git32 second; the subject's own 776 s is 63.7 % of its
READY->done) and
COST = 2 because no constant in this clone sets the pass cadence (F7).
Second, not rejected: its evidence is the strongest in the table, now at
n=23 for the pass shape with zero late-READY control rows this wave (F4).
The wave251 git29/git50 rows remain the control case from the S tier:
READYs 140 s and 30 s before pass start cut their READY->done to 396 s and
288 s without any other change.

**C is third** because its target span remains the largest measured one
(2182 s, F5) but its interior attribution is NIC on this row (E2-E5); the 404
leg is not even stated for this subject row in this brief, so its share is
bounded to [0, 2182] s and cannot be scored above EVID = 3.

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

- The squash->done lag: this wave 231-368 s (n=23, median 268 s), falling
  head-to-tail by 137 s across the pass with one +2 s exception, vs wave251's
  172-213 s (n=22), wave247's 203-231 s (n=21), wave230's 185-195 s (n=13)
  and wave242's 124-126 s (n=2, S). A next-wave lag landing in any band, or a
  sixth, decides whether the band is per-wave scan noise or a moved
  constant — report n and the head->tail slope with it.
- The sweep-phase term (median 800 s here excluding the flagged git32
  second, n=21) shrinks toward the in-pass offset alone (median 146 s here)
  if the pass is triggered by READY.
- Inter-pass median stays near 786 s (n=15 here) or moves if the cadence
  changes; every READY in this wave paid the whole gap (F4).
- The pre-READY span stays measured with NIC interiors (2182 s here) — no
  invented instant appears in any future audit.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:1-9`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill23 brief — allocation lines, done/READY seconds, READY shas for git10/git32 only, OPEN=0 probes | 2026-12-13 | row `t_2612130342182daab9` brief | tool | E6, E8, E9, E11; every B clock; cohort table |
| S2 | Landed-commit and pass replay in-clone this session (squash identities, committer seconds, parents, stats, blob equality, ref/sha absence, pass composition, cadence gaps) | 2026-12-13 | `git log`/`git show` this session, freeze 2026-12-13T03:54:54Z | tool | F1, F2, F6, F7; the cohort table |
| S3 | Direct predecessor — `studies/git15-wave251-landing-1212.md` | 2026-12-13 | commit `ca592ce56116e2f858d1c6d49837d4ebc9a5f9b5` | tool | subject artifact; tier legend; prior lag bands (S); scope-note precedent; F6 check block |
| S4 | Grand-predecessor — `studies/git15-wave247-landing-1212.md` | 2026-12-13 | commit `593f9616` | tool | criteria form; prior lag band (S) |
| S5 | Earlier predecessor — `studies/git15-wave242-landing-1212.md` | 2026-12-13 | commit `18dd16a` | tool | criteria origin; prior lag band (S) |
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

- **git32's brief READY second conflicts with its filing decode.** The brief
  states git32 SEEN+READY at 02:27:17Z (B) with READY sha `8051b83c575f`,
  but row `t_2612130252325b7b8f` decodes to filed 2026-12-13T02:52:32Z (D) —
  the READY second precedes the filing by 1515 s, which cannot stand on a
  single clock. Either the brief second belongs to an earlier incarnation of
  the seat's row or the decode differs for this id; this clone cannot decide
  (NIC). The decomposition uses the B seconds as stated (3500 s sweep term,
  zero residual) and flags the row: its pre-READY span is excluded from F5
  statistics, and its sweep term is excluded from the in-band median. If the
  READY second is wrong, the wave's sole 3500 s outlier is an artefact of
  the brief, not a measured wait.
- **This brief states READY shas for only two cohort rows** (git10, git32),
  and neither sha exists in this clone (`git cat-file -t` fails for both).
  READY-sha legs are therefore NIC here beyond the artifact-internal builder
  sha; no hub READY sha is invented or borrowed.
- **git6 carries no READY second in this brief.** Its decomposition legs are
  NIC beyond the squash/done pair; it enters the lag and offset statistics
  (n=23) but no READY->done statistic (n=22).
- **Only one pass is measured.** The n=23 lag/decomposition is exact within
  this pass but all 23 rows share one sweep and one done scan; cross-wave
  claims rest on the S-tier prior bands, labelled as such.
- **READY->squash spans mix B and M clocks; READY->done spans are B+B.** The
  976 s / 242 s figures are labelled mixed and used because the mixing is the
  finding (F2, F4).
- **The claim/404/mirror/pulse instants are NIC, and the 404 leg is not
  stated for this row at all.** The 2182 s pre-READY span is measured; its
  interior attribution is bounded, never pointed. No FIX round is inferred
  from the hub side (F6 is a bounded negative).
- **The brief's bare times carry no date.** 2026-12-13 is inferred from
  sequence plus the squash committer dates (stated in Freeze times); if the
  hub date differed, every delta here is date-invariant except E1/E10 filing
  spans, which are decode-anchored.
- **Pass boundaries depend on the >300 s break rule** stated in the cohort
  section; the 322 s gap in the n=15 set shows a possible mid-pass split.
  The median is reported with range and n for that reason. The pass tail
  (git5) is this clone's HEAD, so the out-gap is unmeasured.
- **`tools/test_study_door.py`, named by the kit preamble, does not exist in
  this checkout** (`ls tools/` shows only `study_freshness_check.py`) — the
  same gap the wave251 predecessor rides. The FIRST-GO note lives on this
  row's only file accordingly.
- **`opencode.json` is a pre-existing unstaged harness edit**, present before
  this row's first edit and disowned above; it is neither committed nor
  reverted here.
- **No board artefact exists in this clone** (`.superleader/` is gitignored),
  so every hub-side instant is B or NIC.

## FILES

`studies/git15-wave255-landing-1212.md` (new, this file only).

## Check lines

- `test -e studies/git15-wave255-landing-1212.md` before this row's first edit
  -> absent (exit 1); wave255 glob -> 0 files (stand-down, done-when 0);
  brief CHECK before edit -> exit 2, no such file (red).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave255-landing-1212.md`
  -> `55` (exit 0; floor >= 5 met; the Sources table alone carries 13 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave255-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave255-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-13` (exit 0; no STALE — the oldest dated source is 4 days before the reference).
- Commit scope: `git show --stat` on this row's commits -> exactly one path,
  this file; `git status --porcelain` -> only the pre-existing
  `opencode.json` harness edit (disowned above, never committed).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 90.87s (0:01:30)`
  (exit 0, checker sub-agent run at the first commit; a study row changes no
  code, so this is the baseline's own suite).

## READY line

`READY burst/t_2612130342182daab9 1f7f259e2a3fd6850607448837a52889fb982833`

(the sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave251-landing-1212.md:523-531`. CHECK outputs recorded
above: grep count 55, freshness dated=16 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
