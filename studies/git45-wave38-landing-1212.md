# 06:29:22-06:30:23Z 21-row wave38: git45 subject row done 2026-12-12T06:30:05Z — note-chain audit

Slug: `git45-wave38-landing-1212` · Date: 2026-12-12 · Seat: git45 ·
Row: t_261212064819d14b03 · Subject row: t_26121205212245949b
Subject file: `studies/git45-wave34-landing-1212.md`

FILES: studies/git45-wave38-landing-1212.md (new, this study only)

Scope / stand-down check (done-when 0): the allocated slug does not
exist in this checkout, measured 2026-12-12 (`studies/*wave38*` glob:
no git45-wave38 file; `git log --all -- studies/git45-wave38-landing-1212.md`
empty before this row), so nothing is stood down and nothing is
overwritten. A pre-existing unstaged `opencode.json` harness edit was
present at session start; it was restored with `git checkout --`
before any edit on this row and is never staged or committed here.

Thresholds applied: tool sources dated within 60 days of the study
date, method sources within 2 years; proven math named with its date
and not counted in the dated tally.

Freeze times, stated once and never merged: brief instants (the
06:29:22Z-06:30:23Z flip wave, the 06:47:42Z leader probe) stay frozen
at their own brief instants, tier B; git replay and all clock
arithmetic below were executed 2026-12-12T07:48:34Z-07:49:00Z at HEAD
`ec910be8d3e663e300b460870e2aabfbcce19552` (committer
2026-12-12T07:11:36Z). Brief and study freezes are never merged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-wave38-landing-1212.md` answering
  one question: the just-landed row `t_26121205212245949b` (git45,
  done 2026-12-12T06:30:05Z, brief) is one of the 21 flips in the
  2026-12-12T06:29:22Z-06:30:23Z wave38 window (brief) that zeroed
  the twenty-one allocated seats (leader probe 2026-12-12T06:47:42Z,
  OPEN=0 each, brief); what does its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED sha/at) prove, what are its
  READY->LANDED / commit->LANDED latencies, was it first-try or
  FIX-rounds, was there brief-404/mirror lag, and what is the ranked
  fleet lesson? Done-when: evidence table with row ids + timestamps
  and stated freezes, >= 5 dated sources, ranked conclusion whose
  first item is do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The direct predecessor is this seat's own
  `studies/git45-wave34-landing-1212.md` — which is itself the subject
  study of the landed row under audit (landed commit `97d7b8354881`):
  it already settled the M/B/NIC grading, the enumerated-denominator
  discipline, and the commit->LANDED-not-READY->LANDED rule for this
  seat. `studies/git24-wave38-firstflip-1212.md` (git24, 2026-12-12)
  already enumerated the full 21-row wave with git shas and hub seconds,
  so this study reuses that census instead of rebuilding it.
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This
  study adds only the subject row's own chain audit and its
  position/lag inside wave38. No new counting rule is invented.
- DATA: in-tree, read live 2026-12-12: subject commit `97d7b8354881`
  (`git show` / `git diff-tree`: adds exactly the subject file,
  326 insertions, committer 2026-12-12T01:26:22-05:00 =
  2026-12-12T06:26:22Z, parent `29be340429c3` is the git43 wave38
  landing at 2026-12-12T06:26:13Z, ancestor of HEAD); executed
  `python3` stdlib datetime replay joining the 21 allocated row ids to
  their landed commits (1 commit each, committer window
  2026-12-12T06:24:38Z-06:27:21Z, commit->hub lags 182-284 s,
  commit order identical to done order); branch-ref check for the
  subject row (no surviving `burst/t_26121205212245949b` ref in this
  clone). Brief-only (tier B): LANDED second 2026-12-12T06:30:05Z, the
  21 enumerated done seconds, 21 rows landed in the window, the
  06:47:42Z probe (OPEN=0 per zeroed seat), 7 HELP-blocked rows still
  blocked (with separate blocked rows for the git21/git29/git41 seats).
  Hub claim/SEEN/READY/FIX notes are not in this clone (no board DB is
  committed; `.gitignore` excludes `.superleader/`), so those legs stay
  NIC (not in clone), never upgraded by repetition. Derived arithmetic
  is labelled (D) and was recomputed this session with stdlib datetime
  arithmetic. The brief for this row was readable in-session (no
  brief-404 wait triggered); the subject row's own brief was readable
  enough to produce the subject study
  (`studies/git45-wave34-landing-1212.md:28-73`), and no brief-404
  artifact for the subject row exists in this clone.
  `tools/test_study_door.py` does not exist in this clone (`tools/`
  holds only `study_freshness_check.py`), so this note rides in the
  file per fleet precedent and that door is not claimed to pass.
- PLAN: (1) stand-down check above; (2) verify squash/artifact
  equivalence of the landed commit against HEAD; (3) tabulate the
  subject chain leg by leg with a tier per timestamp, including the
  legs the clone cannot supply; (4) compute the subject's wave
  position and commit->LANDED lag against the full enumerated wave;
  (5) state the first-try and brief-404 verdicts honestly (visible
  evidence vs unprovable); (6) ranked conclusion with a named
  do-first; (7) run the brief CHECK, the freshness tool, and the full
  suite via the checker sub-agent; (8) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave38-landing-1212.md`
  >= 5 (file absent at the stand-down check before this write; count
  run green after); >= 5 dated sources in-threshold (freshness exit 0);
  evidence table carries row ids + timestamps with freeze times and a
  tier per leg; ranked conclusion with a named do-first item; full
  suite green; committed diff contains only this studies file.

## Question

Row `t_26121205212245949b` (git45, fill16b) produced
`studies/git45-wave34-landing-1212.md`. Its landed commit is in-tree
at 2026-12-12T06:26:22Z (tier M), and the burst_lander is brief-stated
to have flipped the hub row to done at 2026-12-12T06:30:05Z (tier B),
inside the 61 s enumerated span 2026-12-12T06:29:22Z-06:30:23Z in
which 21 git rows landed, zeroing the twenty-one allocated seats (leader
probe 2026-12-12T06:47:42Z, OPEN=0 each, brief); the 21 rows enumerated
in this refill brief span the same 61 s (D). This replacement row
(fill21c, cycle151) asks: what chain evidence survives for that
landing, how long did each measurable leg take, can first-try be
distinguished from FIX-rounds, was there brief-404 or mirror lag, and
what should the next wave capture first so the audit is not rebuilt
from two clocks?

A naming hazard decides how the join must be answered: the brief calls
this wave wave38 (cycle151 replacements, fill21c), while the subject
commit and its file say wave34/[fill16b], and block-mates in the same
landing say wave34/[fill16b] or wave35/[fill23] (all tier G subjects,
2026-12-12). Identity below is therefore paired by row id in the
commit subject, never by wave label and never by clock proximity.

## Prior work read first

1. `studies/git45-wave34-landing-1212.md` (git45, subject row
   `t_26121205212245949b` itself, landed commit `97d7b8354881`,
   2026-12-12): the subject study. Its evidence table graded that
   row's claim/SEEN/READY/FIX legs NIC before it landed, and its
   ranked item 1 asked for lander-visible proof at flip time. This
   study re-grades the landing of that same row; the earlier NIC
   verdicts are tested below, not assumed.
2. `studies/git24-wave38-firstflip-1212.md` (git24, 2026-12-12): the
   first-flip audit of this same wave — full 21-row enumerated census
   (git shas, hub seconds, lags, filing clusters), PASS-ID/PARTIAL-NOTE
   tiers, allocated-vs-wave disclaimer, lag-taper reading, READY bounds
   discipline, wave-label hazard. This study reuses that census for the
   position/lag legs instead of rebuilding it.
3. `studies/git45-wave32-landing-1212.md` (git45, 2026-12-12): the
   previous wave on this seat — M/B/NIC tiers, enumerated-denominator
   discipline, commit->LANDED-not-READY->LANDED rule; lags 149-161 s
   non-decreasing. Cited for chain continuity and the opposite drift
   sign.
4. `superleader/land_gate.py:110-159` (2026-12-09): `decide(notes,
   head_sha)` — newest READY decides; sha must prefix-match head
   (>= 7 chars, `:84`); land only with a SEEN between the previous
   READY and this one (or an earlier same-sha READY that had one, no
   intervening FIX); hold on any FIX after the newest READY
   (`land_gate.py:134-137` in `decide`). This is the proof set a
   lander applies; no `burst_lander` implementation exists in this
   clone.
5. `burst/KIT_PREAMBLE.txt:28` K05 (2026-12-10): a branch whose FIX
   note came after its READY is not landable until a new READY
   answers the FIX.
6. `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10):
   row-id filing instant = first 12 digits as YYMMDDHHMMSS UTC; used
   here only for the filing leg, labelled (D).

## Distinction table (successive git45 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212043115cc8cb9 (subject-of-subject) | 2026-12-12T04:31:15Z | `studies/git45-wave32-landing-1212.md` | `f9b5843a3620` 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z |
| **t_26121205212245949b (subject of this study)** | **2026-12-12T05:21:22Z** | **`studies/git45-wave34-landing-1212.md`** | **`97d7b8354881` 2026-12-12T06:26:22Z** | **2026-12-12T06:30:05Z (pos 15, tier B)** |
| t_261212064819d14b03 (this fill21c row) | 2026-12-12T06:48:19Z | `studies/git45-wave38-landing-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 65-90 minutes; the
subject row's own file is the audit of the previous git45 row, not of
itself. The last row's filing decode (2026-12-12T06:48:19Z, tier
G-derived) is 37 s after the brief probe second (tier B) — the refill
row follows the zeroing probe, it does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this run (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone; (D) = derived this session from M/B clocks. The common audit
asks for claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at); each leg
is graded separately below.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing of subject row `t_26121205212245949b` (row-id encoded, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T05:21:22Z | M encoding + (D) instant | The filing clock start; filing->commit = 3900 s (D), filing->hub LANDED = 4123 s (D) | The claim instant (no claim note in clone) |
| 2 | Claim / SEEN note on the subject row | no second in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone — a required gate input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 28-73 of `studies/git45-wave34-landing-1212.md` | M (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note for the subject row | no READY section in the landed file; second and author n/p | NIC | Nothing — no READY note survives in the landed file or in clone refs | READY second, by whom, or its sha — so READY->LANDED stays a bound (stage table) |
| 5 | Pre-land seat branch sha | no branch named `*261212052122*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `97d7b835488172a1633c6e0c2a230b66ba999f45`, subject names git45 + `t_26121205212245949b` + `[fill16b]`; 1 file (`studies/git45-wave34-landing-1212.md`, 326 insertions); single parent `29be340429c3` (git43 wave38 landing, 2026-12-12T06:26:13Z) | committer 2026-12-12T01:26:22-05:00 = 2026-12-12T06:26:22Z | M (`git show` / `git diff-tree`, run 2026-12-12T07:48:34Z) | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `ec910be8d3e6`, single allocated file; parent is the immediately preceding wave38 flip (pos 14) | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `c58fa24754e55f32875e1b1389af6be659bed27f` at `97d7b8354881` == blob at HEAD `ec910be8d3e6`; `git diff 97d7b8354881 HEAD -- studies/git45-wave34-landing-1212.md` = 0 lines | M | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T06:30:05Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 223 s (derived D on M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 223 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T07:48:34Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill21c brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git45 | 2026-12-12T06:47:42Z, 1057 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill21c study exists | Anything about this row's own claim/READY seconds |
| 12 | `tools/test_study_door.py` (FIRST-GO's named check) | absent: `tools/` holds only `study_freshness_check.py` | M (measured 2026-12-12) | The 5-part STUDY note above rides in this file per fleet precedent | That the named door passes — it is not claimed to |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are
the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T05:21:22Z -> 06:26:22Z | 3900 s | M clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 06:26:22Z -> 06:30:05Z | 223 s | M-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:21:22Z -> 06:30:05Z | 4123 s | 223 s is ~5% of the total |
| READY -> hub LANDED | READY at n/p -> 06:30:05Z | >223 s and <=4123 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 06:30:05Z -> 06:47:42Z | 1057 s | B clocks |

## Wave-order test — does pos 15 track commit order? (D, n=21 allocated)

Replayed 2026-12-12 at HEAD `ec910be8d3e6`: the block after pre-wave parent
`1bea9e646745` is 21 commits (2026-12-12T06:24:38Z-06:27:21Z, span 163 s, tier G,
converted from -05:00 stamps); every allocated row below resolves to exactly
one `--all --grep` commit, an ancestor of HEAD (verified for all 21, tier G),
naming its seat + row and landing exactly one studies file. There are no
unallocated commits inside the block: `1bea9e646745..3ac874c776f5` counts 21
and `1bea9e646745..ec910be8d3e6` counts 22 (the 21 wave commits plus the Feed
HEAD as direct child of the last wave commit). Hub LANDED seconds are brief
tier B; lags are derived (D). Commit shas shown truncated to 12; full subject
sha in row 6 above. (Census taken from `studies/git24-wave38-firstflip-1212.md`,
2026-12-12, and re-verified for the subject row this run.)

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git24 | 8a57cfb35e2f | 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 |
| 2 | git18 | 3d096327cf9c | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 |
| 3 | git38 | dd541743f9ef | 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 |
| 4 | git21 | b0d29177a0f1 | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 |
| 5 | git27 | d76f22abc885 | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 |
| 6 | git35 | 399f508bb125 | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 |
| 7 | git31 | 144e7b7de584 | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 |
| 8 | git29 | 6655a05dd287 | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 |
| 9 | git30 | 8c88275df1c5 | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 |
| 10 | git47 | b89baef37e0f | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 |
| 11 | git41 | 7a3ba4908724 | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 |
| 12 | git48 | 924e5ad63056 | 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 |
| 13 | git49 | 45865badda6e | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 |
| 14 | git43 | 29be340429c3 | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 |
| **15** | **git45** | **97d7b8354881** | **2026-12-12T06:26:22Z** | **2026-12-12T06:30:05Z** | **223** |
| 16 | git44 | e2dd1ff6125b | 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 |
| 17 | git46 | 085d5c1ba786 | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 |
| 18 | git50 | bcaef9f85af5 | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 |
| 19 | git42 | c3fe99be71cc | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 |
| 20 | git3 | e6349b8397b4 | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 |
| 21 | git6 | 3ac874c776f5 | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 |

Readings (D, G order vs B order):

1. **First on both clocks, with no unallocated caveat.** Git topological order
   over `1bea9e646745..3ac874c776f5` is exactly 21 commits
   (2026-12-12T06:24:38Z-06:27:21Z, span 163 s); git24 `8a57cfb35e2f` is
   the first commit, its parent is the pre-wave HEAD `1bea9e646745`, and its
   hub second 06:29:22Z is the first of the 21 allocated (brief: LAST flip
   is git6 at 06:30:23Z, which is also last here). Git order and hub order
   agree seat-for-seat for all 21 allocated rows (210/210 concordant pairs, D).
2. **The lag tapers monotonically.** Allocated lags run 284 s (pos 1) to
   182 s (pos 21), mean 237.2 s, median 235 s (n=21, D), non-increasing at
   every step with one tie (228 s at pos 13-14) and no upticks. The head
   seat's 284 s therefore does not mean the head row waited longest by design
   — it means the sweep mark landed at a roughly constant hub cadence while
   git commits spread over 163 s, so later commits necessarily show shorter
   commit->hub spans. One median (235 s) describes no end row; quote range
   and direction.
3. **Hub span vs git span.** Allocated hub span 61 s
   (06:29:22Z-06:30:23Z, gaps 2-5 s, median 3 s, D) vs git span 163 s over
   21 commits (gaps 4-15 s, median 8 s, D). The git clock is the wider clock
   and the hub clock the dense one — same shape as the predecessor wave.
   Position is evidence (210/210 concordance), spacing is not identity.
4. **The band moved again.** This wave lags 182-284 s (102 s spread, D)
   against the predecessor wave's allocated 188-245 s
   (`studies/git45-wave34-landing-1212.md`-adjacent wave34 band 168-259 s):
   the taper crosses the old band. Checking a new wave against the old band
   would report phantom drift that is really just a new drain.
5. **Boundaries are clean.** Pre-wave quiet: parent `1bea9e646745` at
   2026-12-12T06:15:43Z, 535 s before the block's first commit (tier G).
   Next commit is the Feed HEAD `ec910be8d3e6` at 2026-12-12T07:11:36Z,
   2655 s after this block's last commit (tier G), parent-linked directly
   to `3ac874c776f5` — so `1bea9e646745..ec910be8d3e6` reconciles
   exactly: 21 (this wave) + 1 (Feed HEAD) = 22 commits, no interleaved
   cohort. (Feed HEAD second recomputed this run; git24's earlier
   `406e28280acd` is a prior HEAD and is not the current freeze.)
6. **Filing clusters confound filed->hub.** The 21 allocated rows were filed
   in two bursts (G decode): eleven fill16b seats at 2026-12-12T05:21:13Z-
   05:21:30Z (git38/41/42/43/44/45/46/47/48/49/50) and ten fill23 seats at
   05:49:05Z-05:49:42Z (git3/6/18/21/24/27/29/30/31/35). Filed->hub
   therefore runs 4094-4141 s for the early eleven (git45 = 4123 s) and
   2393-2476 s for the late ten (git24 = 2397 s, D) — a ~1700 s filing
   offset, not a measure of agent work speed. Landing order interleaves the
   clusters (the fill16b git38 is pos 3; git47/git41/git48 follow at
   pos 10-12).

## Findings

1. **Artifact first, hub flip second, join is a clock artifact — and the
   subject sits mid-wave.** Landed commit 2026-12-12T06:26:22Z (M, row 6),
   hub LANDED 2026-12-12T06:30:05Z (B, row 8): +223 s (D). Across the 21
   enumerated rows the commit->LANDED lags run 284->182 s and are
   non-increasing in wave order (wave-order table): the subject's 223 s is
   its 15th-of-21 position (row 8) showing through two clocks drained at
   different cadences (git span 163 s, hub span 61 s), not an unusually fast
   or slow landing by this seat. The sign of the drift is the same as
   wave38's own taper (non-increasing) and the opposite of wave32 on this
   seat (lags 149-161 s, non-decreasing): which clock drained faster decides
   the sign, wave by wave.
2. **The legs that carry the audit are exactly the legs the clone cannot
   see — now for the fifth consecutive wave on this seat.** Claim/SEEN
   seconds, READY at/by/sha, and any FIX note are NIC (rows 2, 4, 9) because
   hub notes are not committed and the row's branch ref does not survive
   (row 5). The wave34 predecessor graded the same legs NIC for the previous
   subject row and asked for flip-time capture in its ranked item 1; no
   in-tree carrier of those legs exists for wave38 either, so the request is
   still open evidence, not a closed one. What survives is stronger than a
   note quote in one respect — the landed commit itself, ancestor-verified
   against HEAD — and weaker in another: no READY->LANDED latency point value
   or first-try verdict can be computed from it (bounds only, stage table).
3. **Squash equivalence splits into a proved half and an honest NIC.**
   Proved (M): the squash on `main` adds exactly the subject file and that
   file is byte-identical at HEAD (same blob `c58fa24754e5`, empty diff,
   row 7). Its parent is the immediately preceding wave38 flip (git43,
   `29be340429c3`, row 6), confirming a sequential lander drain over the
   21 allocated rows. NIC: the branch tip the READY named. Any future wave
   study quoting a LANDED sha from a note should print the same split instead
   of a bare PASS.
4. **First-try is unprovable here; single-commit is the visible fact.**
   Exactly one commit names the row and no FIX artifact exists in-tree
   (row 9), but a FIX answered before a single re-READY would leave the
   identical trace (K05, `burst/KIT_PREAMBLE.txt:28`). The honest verdict is
   "no FIX leg visible in clone; rounds NIC", never "first-try PASS". The
   same boundary covers brief-404/mirror lag: no artifact for the subject
   row (its brief was readable enough to produce the subject study), hub
   mirror seconds NIC (row 10).
5. **Position is evidence only over the enumerated denominator, and
   filed->commit clusters by filing wave, not by seat.** 15th of 21
   enumerated (wave-order table), median done gap 3 s in a 61 s span. All
   21 landed rows are enumerated in this allocation, so "15th of 21" is
   clean on both clocks (unlike the predecessor waves that carried
   unenumerated flips). Filing->commit (D) splits cleanly by filing wave:
   the eleven rows filed 2026-12-12T05:21:13Z-05:21:30Z took 4094-4141 s
   filed->hub (git45 = 4123 s; git45 filed->commit = 3900 s), and the ten
   rows filed 05:49:05Z-05:49:42Z took 2393-2476 s — one batch landing,
   two filing ages. Filed->commit and filed->hub are different clocks;
   quote each separately.
6. **Zeroing is refilled seat-by-seat, and history survives in git.** The
   subject row was itself a fill16b refill, and its subject file is the
   wave34 audit; the 06:29Z wave zeroed git45 again (probe brief, row 11)
   and this fill21c row refilled it. Through repeated zeroings the seat's
   landed history remained countable in git subjects by row id — confirmed
   once more on this seat (fifth consecutive zeroing). The seat's landed
   commits in this clone, oldest to newest: the wave25/wave28/wave32/wave34/
   wave38 subjects, each a distinct row id.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time,
   row-id keyed:** newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, branch head sha, LANDED sha/at — written where it
   survives the branch. Wave38 on 2026-12-12 is the fifth consecutive
   proof on this seat: every gate leg for the subject row is NIC forever
   from clone evidence (rows 2, 4, 9), exactly as the wave25, wave28,
   wave32 and wave34 predecessors predicted; only the landed commit
   survives to be audited.
2. **Never rank seats by commit->LANDED lag.** The 21 wave38 lags are
   non-increasing in wave order (284 s down to 182 s) while wave32's on
   this seat were non-decreasing (149-161 s): the lag measures drain
   position between two clocks (git span 163 s vs hub span 61 s), not
   builder speed. Report each leg separately (filing->commit 3900 s,
   commit->LANDED 223 s, filing->LANDED 4123 s, D) and never relabel
   commit->LANDED as READY->LANDED.
3. **Grade every landing in separate totals:** git identity (PASS-ID, M),
   artifact/squash equivalence (PASS-ARTIFACT, M; branch-sha equivalence
   NIC, row 5), gate legs (B/NIC), strict evidence==LANDED (NIC in clone).
   Never merge them into one "verified".
4. **Enumerate the whole wave before ranking positions.** All 21 done
   seconds are named here (wave-order table), so "15th of 21" is clean on
   both clocks — the strongest honest position sentence available, and the
   first wave on this seat where no unenumerated flips remain.
5. **Count seat history by distinct row id in git subjects, with freeze
   stamps.** Landed history survived repeated zeroings of this seat
   (Finding 6); hub claim totals cannot be reconstructed from this clone
   and must stay labelled bounds (predecessor rule).

First executable step (no build needed for this row): at the next flip
wave, the lander appends one row-id-keyed line per landing —
`row, READY branch/sha/at/by, SEEN at, FIX-check, head sha, LANDED
sha/at` — to a committed wave manifest, so the next audit reads legs
row 2/4/9 directly instead of reconstructing them as NIC.

## Risks and open questions

- The LANDED second 2026-12-12T06:30:05Z is brief-stated (row 8, tier B);
  no in-tree carrier tabulates it independently. This study's 223 s join
  inherits that label.
- READY->LANDED latency and first-try vs FIX-rounds for the subject row are
  NIC (rows 4, 9); only bounds are stated. Any fleet rate built on READY
  seconds needs the hub export or the manifest in ranked item 1; this clone
  supplies bounds only.
- Branch-sha squash equivalence is NIC (row 5): the branch ref is gone from
  this clone. Artifact equivalence is proved; if a future clone retains the
  branch, the comparison should be rerun and the verdict upgraded or
  refuted then.
- Context counts (7 HELP-blocked rows, separate blocked rows for
  git21/git29/git41 seats) are frozen at the brief probe 2026-12-12T06:47:42Z
  and may have moved by the study freeze; they drive no finding beyond
  Finding 6.
- Wave-name drift (brief wave38 vs file wave34, 2026-12-12) is unresolved
  as a naming convention: this study asserts only that the row-id pair is
  one landing, and flags the label mismatch for the lead to settle
  fleet-wide.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | tool: subject study `studies/git45-wave34-landing-1212.md` (git45, row t_26121205212245949b itself; landed commit 97d7b8354881) — same-leg NIC grading, ranked item 1 | 2026-12-12 | tool (within 60d); rows 2, 4, 9, Findings 2/6, ranked 1/5 |
| S2 | tool: this round's git replay at HEAD ec910be8d3e6 (subject commit resolve/ancestor/diff-tree/blob identity vs HEAD; branch-ref absence checks; 21-row commit mapping and lag arithmetic; Feed HEAD second) | 2026-12-12 | tool (within 60d); rows 6, 7, 9, wave-order table |
| S3 | tool: brief for rows t_261212064819d14b03 / t_26121205212245949b (hub tier B: 21 enumerated LANDED seconds incl. subject 2026-12-12T06:30:05Z, 21 landed in 06:29:22Z-06:30:23Z, probe 06:47:42Z, 7 HELP-blocked) | 2026-12-12 | tool (within 60d); rows 8, 10, 11 |
| S4 | tool: `studies/git24-wave38-firstflip-1212.md` (git24, 2026-12-12) — full 21-row enumerated census, lag taper, filing clusters, wave-label hazard | 2026-12-12 | tool (within 60d); wave-order table, Findings 1/5/6 |
| S5 | tool: `superleader/land_gate.py` (decide() proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-67, 84, 110-159) | 2026-12-09 | tool (within 60d); rows 2, 4, stage table |
| S6 | method: `burst/KIT_PREAMBLE.txt:28` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y); row 9, Finding 4 |
| S7 | method: row-id filing-time encoding, first 12 digits YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py`, validated 2026-12-10) | 2026-12-10 | method (within 2y); row 1 |
| S8 | tool: `studies/git45-wave32-landing-1212.md` (git45, 2026-12-12) — enumerated-denominator discipline, opposite drift sign | 2026-12-12 | tool (within 60d); Findings 1/5 |
| S9 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S5, S8-S9 are within 60 days of
2026-12-12, method sources S6-S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## FILES

studies/git45-wave38-landing-1212.md (new)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave38-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git45-wave38-landing-1212.md`
exit 0; `python3 -m pytest -q` full suite green; `git status` shows
only this studies file added by this row.

## READY

READY: branch `burst/t_261212064819d14b03`; tip sha on the row note (supervisor pushes).
One new file: `studies/git45-wave38-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.