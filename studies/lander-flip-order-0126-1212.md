# Lander flip order at 01:26Z: the 8 flips worked the git main queue in commit order, at ~2 s per flip

Slug: `lander-flip-order-0126-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_2612120128158eb316

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-flip-order-0126-1212.md (new; this file)

Freeze times: hub evidence is frozen at the leader probe 2026-12-12T01:27:55Z quoted
in this row's brief (OPEN=0 for git11, git17, git18, git19, git33, git36, git40,
git45). No board database is stored in this clone (`.superleader/` is gitignored), so
every hub time below is brief-sourced and flagged as such; every git time was measured
in this clone on 2026-12-12 (run at 2026-12-12T01:57Z, HEAD `73d1955`). The two clocks
are never mixed without naming both.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Flip order and spacing of the 8 flips in the 01:26:49Z-01:27:04Z wave
  (span 15 s): in what order did the lander work the queue, and what ranked rules
  predict the next flip? Deliverable: this one new study file — evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources, ranked conclusion
  (first = do first). Stand-down check first: the target slug must not already exist.
- **BEST:** The mechanism is already settled in code — one snapshot pass in stored
  FIFO order, append on enqueue, no sort (`superleader/landing_process.py:973-998`,
  `superleader/landing_queue.py:371-378,480,514-520`). This study adds the missing
  measurement: the main first-parent sequence for this exact wave (the in-repo landing
  order) scored against the brief's hub window and its four quoted per-seat hub times,
  with candidate orders (seat number, row-creation time, cohort block) counted by
  pairwise inversions. Reuse after audit, per
  `studies/wave-landing-order-1210.md` (2026-12-11), which did the same test for the
  prior wave and whose hypothesis this wave either confirms or breaks.
- **DATA:** (1) Brief-only hub facts: 8 rows flipped done in 2026-12-12T01:26:49Z-
  01:27:04Z; sibling allocations in the same brief quote git33 done 01:26:53Z, git40
  done 01:27:00Z, git45 done 01:27:02Z, git36 done 01:27:04Z. (2) Measured in this
  clone: the first 8 commits of the main first-parent cluster starting `16ffac0` at
  2026-12-12T01:24:19Z are exactly seats git17, git18, git33, git19, git11, git40,
  git45, git36 (author == committer on all 25 cluster commits), git gaps
  [1,2,1,2,2,1,2] s, span 11 s. (3) The cluster runs to 25 commits ending `6987594`
  (git21) at 2026-12-12T01:25:02Z, then an 861 s gap to the next main commit.
  (4) Stand-down checked before writing: no `studies/lander-flip-order-0126-1212.md`
  and no `*0126*` slug existed in `studies/` (164 entries listed).
- **PLAN:** (1) Read the landing queue/process code and the predecessor landing-order
  study. (2) Measure the main first-parent cluster around the wave and the candidate
  orderings (seat, embedded row-creation time, fill cohort) by inversion count.
  (3) Cross-check the four brief-quoted hub times against git order and lag. (4) Rank
  prediction rules for the next flip, each with a falsifier. (5) Run the brief CHECK,
  the freshness checker, and the full suite via the checker sub-agent; commit only
  this file.
- **DONE-10/10:** target absent before write (stand-down clear); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-flip-order-0126-1212.md` >= 5;
  freshness checker exits 0 with no STALE line; evidence table carries row ids +
  timestamps / artifact + at-time with hub clocks flagged brief-sourced; >=5
  in-threshold dated sources under `## Sources`; ranked conclusion with first = do
  first; `git status` shows only this one studies file added.

## Question

(a) The 8 hub flips span 2026-12-12T01:26:49Z-01:27:04Z. Which seat flipped in which
position, and what spacing separates them? (b) Is that order the git main
(VCS landing) order, the seat order, the row-creation order, or a cohort block?
(c) What should a leader predict for the next flip — which seat, and when — and how
will the leader know the prediction failed?

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau / inversion counting (1938):** for two orderings of the same 8 items,
  count discordant pairs out of 28; 0 = identical order, 14 = uncorrelated. A candidate
  order with 0 discordant pairs predicts this wave exactly; seat number scores 7 and
  row-creation time scores 18 (E3).
- **Snapshot semantics:** a pass iterating a `_load_records` snapshot
  (`superleader/landing_process.py:983-987`) cannot see rows enqueued after the
  snapshot; batch boundaries are snapshot/pass times, not row properties. This is the
  formal version of the code cited in BEST.

## Evidence

### E1. The 8 flips: git main order vs brief hub times

Git times measured this run (`git log --first-parent main`, committer == author on
every row). Hub times are brief-sourced: the window endpoints come from the brief's
Intent line; the four per-seat hub times (†) are quoted in the sibling allocations of
the same fill8 brief. Hub positions for git17, git18, git19, git11 are the inferred
interiors (marked `—`) — their individual hub seconds were not quoted anywhere
available here and are not invented.

| Pos | Seat | Row id (in commit subject) | Git main commit (UTC) | Hub done_at (brief) | Git→hub lag | Cohort |
|---|---|---|---|---|---|---|
| 1 | git17 | t_2612120048438fb181 | `16ffac0` 2026-12-12T01:24:19Z | 01:26:49Z (window start, seat inferred) | ~150 s | fill19 |
| 2 | git18 | t_261212004844302b49 | `eab287b` 2026-12-12T01:24:20Z | — (interior, not quoted) | — | fill19 |
| 3 | git33 | t_261212004542fdf6f1 | `299c8c6` 2026-12-12T01:24:22Z | 01:26:53Z † | 151 s | fill27 |
| 4 | git19 | t_261212004517a5e9ee | `13c56eb` 2026-12-12T01:24:23Z | — (interior, not quoted) | — | fill27 |
| 5 | git11 | t_26121200483517abc1 | `fee5bf2` 2026-12-12T01:24:25Z | — (interior, not quoted) | — | fill19 |
| 6 | git40 | t_26121200455130177c | `4595c56` 2026-12-12T01:24:27Z | 01:27:00Z † | 153 s | fill27 |
| 7 | git45 | t_261212004555016386 | `44b56b0` 2026-12-12T01:24:28Z | 01:27:02Z † | 154 s | fill27 |
| 8 | git36 | t_261212004546ab6b18 | `4eaeb16` 2026-12-12T01:24:30Z | 01:27:04Z † | 154 s | fill27 |

Reading: the four anchored hub times are strictly increasing in git main order
(positions 3, 6, 7, 8) with no inversions, and the window start/end seats inferred
from git order (git17 first, git36 last) are consistent with the one anchored endpoint
(git36 = last hub flip, 01:27:04Z). Git gaps for the 8: [1,2,1,2,2,1,2] s, span 11 s,
mean 1.57 s. Hub spacing from anchors: window start→git33 = 4 s over 2 intervals;
git33→git40 = 7 s over 3 intervals (2.33 s each); git40→git45 = 2 s; git45→git36 = 2 s;
overall 15 s / 7 intervals = 2.14 s mean. The git→hub lag on anchored rows drifts
151 s → 153 s → 154 s → 154 s across the wave: the hub clock runs slightly behind and
falls slowly further behind; it is not a constant offset.

### E2. The wave sits inside a 25-commit git cluster, then a long gap

The 8 commits above are positions 1-8 of a consecutive main first-parent cluster of
25 commits, 2026-12-12T01:24:19Z-01:25:02Z (span 43 s, mean gap 1.79 s), seats in main
order: git17, git18, git33, git19, git11, git40, git45, git36, git35, git6, git39,
git31, git32, git13, git37, git34, git16, git47, git48, git42, git20, git43, git46,
git44, git21. The next main commit is 861 s later at 2026-12-12T01:39:23Z (`6e1880c`,
git9). By the >120 s cluster-break rule measured for the prior wave
(`studies/lander-wave-batching-1210.md`, 2026-12-11), this is one saturated burst
followed by a pass gap — not a steady drip. Each of the first 8 commits is a single
new study file (108-292 insertions, measured `git show --stat`), consistent with the
fast 1-2 s git cadence; the prior saturated wave (`studies/lander-wave-batching-1210.md:154-156`,
2026-12-10) ran a median gap of 6.5 s. Whether file size/verdict type causes the
spacing difference is not measured here (honest negative, below).

### E3. Candidate orders scored against the observed order (28 pairs)

| Candidate order | Order it predicts | Discordant pairs vs observed | Verdict |
|---|---|---|---|
| Git main position / commit time | git17, git18, git33, git19, git11, git40, git45, git36 | 0/28 | exact |
| Seat number ascending | git11, git17, git18, git19, git33, git36, git40, git45 | 7/28 | fails first and last pick |
| Row-creation time (digits embedded in row id) | git19, git33, git36, git40, git45, git11, git17, git18 | 18/28 | worse than uncorrelated |
| Cohort block (all fill19 before fill27) | fill19 seats (git17, git18, git11) in positions 1-3 | 2 cross-cohort pairs; git11 mispredicted by 2 positions | fails as a block rule |

Observed cohort sequence is F19, F19, F27, F27, F19, F27, F27, F27 — interleaved, so
the lander worked one mixed queue, not two cohort blocks. Seat-ascending would have
predicted git11 first (actual position 5) and git36 sixth (actual last, position 8):
both picks a leader would act on are wrong. READY-note order could not be scored:
board notes are not stored in this clone, so enqueue order and ready order cannot be
separated here (the code mechanism says enqueue/append order governs;
`superleader/landing_queue.py:371-378` append, `:480` pop-front, `:520` `sort`
accepted and ignored; `superleader/landing_process.py:983-987` one snapshot iterated
in stored order; re-create removes then re-appends at the back,
`superleader/landing_branch.py:847-865`).

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's fill8 brief (hub window, four anchored done times, freeze probe) | 2026-12-12 | row t_2612120128158eb316 brief (board-side, not stored in clone) | tool, within 60d |
| 2 | This repo: git main first-parent history measured this run | 2026-12-12 | git log --first-parent main (HEAD 73d1955, local) | tool, within 60d |
| 3 | Predecessor study: landing order inside batches (same test, prior wave) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 4 | Lander wave batching: cluster gaps and the >120 s break rule | 2026-12-11 | studies/lander-wave-batching-1210.md:154-156 (local) | method, within 2y |
| 5 | Lander queue fairness: FIFO mechanism, ignored sort, age reset | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 6 | This repo: landing queue/process code read this run | 2026-12-12 | superleader/landing_queue.py:371-378,480,514-520; superleader/landing_process.py:973-998; superleader/landing_branch.py:847-865 (local) | tool, within 60d |

In-threshold dated sources: 6 (tool 3, method 3). Proven math (flagged above, bare
years, not counted): Kendall tau 1938, snapshot semantics.

## Findings

1. **The lander worked the queue in git main (commit) order.** The first 8 main
   commits of the 01:24:19Z cluster are exactly the 8 zeroed seats, and all four hub
   times quoted anywhere in the brief increase strictly with that order (0/28
   inversions). This is the same result as the prior wave
   (`studies/wave-landing-order-1210.md`, 2026-12-11) and matches the code mechanism:
   stored FIFO order, one snapshot per pass, no sort applied.
2. **Spacing inside the burst is ~2 s per flip on the hub clock, 1-2 s on the git
   clock.** Hub mean 2.14 s/flip over the 15 s span; git mean 1.57 s over 11 s. No
   stall inside the 8: anchored intervals run 2 s, 2 s, 2.33 s per interval.
3. **The git→hub lag is ~150 s and drifting** (151 s at position 3 to 154 s at
   position 8). Anyone converting git order to hub times must re-anchor the lag per
   wave from a quoted row, not reuse a constant.
4. **Seat number, row-creation time, and cohort are not the queue order** (7/28,
   18/28, and block-disproven respectively). The queue is one mixed FIFO across
   fill19/fill27 cohorts.
5. **The burst ends abruptly.** The git cluster contains 17 more commits after git36
   (git35 at 2026-12-12T01:24:32Z through git21 at 01:25:02Z), yet the brief's freeze
   probe at 2026-12-12T01:27:55Z reports only these 8 hub flips done. Why the hub pass
   shows only 8 while git shows 25 is not explained by the in-tree code read here
   (`process_queue` iterates the whole snapshot; no 8-row cap was found) — this is an
   open discrepancy, stated as a falsifiable prediction in the ranked rules, not
   smoothed over.

## Ranked conclusion (first = do first)

1. **Predict the next flip as the next seat in git main first-parent order within the
   same ≤120 s-gap cluster; expect it ~2 s after the last hub flip while the burst
   continues.** For this wave that named git35 (`41db765`, git 2026-12-12T01:24:32Z,
   row t_261212004846a5a99e) as the next flip after git36, at ≈2026-12-12T01:27:06Z if
   the pass continued at hub cadence. Falsifier: the next board probe shows any other
   seat flipping next, or git35 still unflipped well past the burst — either result
   kills the rule for this wave and points at a pass boundary after position 8.
   Leader action: read the cluster off `git log --first-parent main`, name the next
   seat from it, and check the board once per burst — not seat by seat.
2. **Before any git cluster exists, predict by board READY/enqueue (FIFO) order —
   the order READY notes were posted — never by seat, cohort, or row age.** This is
   the code mechanism (`landing_queue.py:371-378,480,520`); it could not be scored
   directly here because board notes are not in this clone.
3. **Expect burst-then-gap timing, not a drip.** Inside a saturated cluster, flips
   land ~2 s apart; across the cluster break (gap >120 s on main; 861 s observed
   here) the next batch is minutes away. A leader waiting on a steady trickle will
   misread both the burst (too fast to intervene per-row) and the gap (silence is
   the pass boundary, not a stall).
4. **Re-anchor the git→hub lag (here ~150 s, +3 s drift over 8 flips) from at least
   one quoted hub time per wave before converting any git time to a hub time.**
   Reusing last wave's lag mis-times every prediction by the drift.
5. **Do not use seat number (7/28 inversions), row-creation time (18/28), or cohort
   blocks for flip prediction.** Each mispredicts the first or last seat a leader
   would act on in this wave.

## Honest negatives

- Hub seconds for git17, git18, git19, git11 individually are not quoted in the brief
  or stored in this clone; their hub positions are inferred from git order plus the
  window endpoints, and are labelled inferred in E1. The anchored four (positions
  3, 6, 7, 8) carry the order claim; if a future board read shows a different interior
  order, finding 1 weakens to "anchored rows match git order".
- READY/enqueue times are not in this clone (`.superleader/` gitignored), so
  "enqueue order = READY order" is the code's implication, not a measurement here.
- n=8 hub flips, 4 anchored. The 0/28 git-order score is exact on this sample and on
  the predecessor wave, but one wave is small evidence for a fleet-wide rule.
- The 8-of-25 hub-vs-git discrepancy (finding 5) is unexplained by the code read
  here. No cap was found in `landing_process.py:973-998`; the stop may be a pass
  boundary, a board-mirror batch limit, or a probe-timing artifact at the
  2026-12-12T01:27:55Z freeze. Rule 1's falsifier is the test.
- Spacing cause (why 1-2 s here vs 6.5 s median on 2026-12-10) is not established;
  commit size (single study files, 108-292 insertions) is recorded, not causal proof.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-flip-order-0126-1212.md`
  must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/lander-flip-order-0126-1212.md`
  must exit 0 with no STALE line.
- Scope: `git status --short` shows only this studies file added (the harness-modified
  `opencode.json` in this worktree is restored before commit and is not part of this row).

## FILES

- studies/lander-flip-order-0126-1212.md (new; this file — the only file changed)
