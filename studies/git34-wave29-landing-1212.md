# Wave-29 landing at 03:29:14Z: git34 wave25 row — squash clean, READY->LANDED uncomputable, hub order = git order 276/276, lag drifts 233->200 s

Slug: `git34-wave29-landing-1212` · Seat: git34 · Row (this study): t_261212034102fb292a · Subject row: t_26121202243029339f

Date: 2026-12-12

FILES: studies/git34-wave29-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git34 seat, t_26121202243029339f, brief-stated
  done 2026-12-12T03:29:14Z, the row that landed
  `studies/git34-wave25-landing-1212.md`): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), state
  READY->LANDED latency and first-try vs FIX rounds, verify the landed
  squash sha myself, then >=5 dated sources + ranked conclusion
  (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git34-wave25-landing-1212.md`, 2026-12-12) settled the
  two-clocks method on the previous wave; `studies/git34-drain20-landing-1212.md`
  (2026-12-12) is the wave before that. This study adds only the subject
  row's own landing in the 03:28:45Z-03:29:55Z wave: git replay, squash
  equivalence, wave position on both clocks, and the lag drift. Hub
  seconds stay tier B; board notes absent from this clone stay NIC.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject squash commit
  `38ed789cd8de1cd78b15d1dd592ac53e8166d2df` (committer
  2026-12-12T03:25:21Z after -05:00 conversion), parent
  `246c51c1e4385d9e64b22ce6b51177ad4df8233d`, exactly 1 file, 249 insertions;
  ancestor of HEAD; file content at HEAD identical to the commit (diff
  0 lines). Git wave: 25 first-parent commits after base
  `355727ad1f542773eccd439b8d67f41088b55b39`, 2026-12-12T03:24:53Z-03:26:33Z
  (100 s). Hub wave (tier B, brief): 25 flips 03:28:45Z-03:29:55Z (70 s),
  24 seconds enumerated in the allocation. SEEN/READY/FIX notes are
  board-side (`.gitignore` excludes `.superleader/`), so those legs are
  NIC, never inferred.
- **PLAN:** (1) stand-down check — allocated file absent at HEAD
  (verified 2026-12-12 before writing); (2) replay subject commit
  (resolve, ancestor, subject, parent, files, HEAD-identity) and the
  25-commit first-parent wave; (3) pair git committer times with the
  24 brief hub LANDED times by row id in the commit subject, compute
  lags/gaps/order concordance; (4) grade claim/SEEN/READY/FIX legs
  M/B/NIC against `superleader/land_gate.py`; (5) ranked conclusion,
  then CHECK + freshness + full suite via checker, commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave29-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per leg and
  READY->LANDED stated uncomputable if its endpoint is NIC; squash
  equivalence verified in git, not quoted; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json`
  edit predates this row, untouched, excluded from the commit); full
  suite green via `python3 -m pytest -q`.

## Question

What proof chain actually survives for row t_26121202243029339f landing
at the brief-stated 2026-12-12T03:29:14Z: what can git verify (squash
sha, position, lags), what stays tier B (hub flip seconds), and what is
absent from this clone forever (READY/SEEN/FIX seconds, hence
READY->LANDED latency and first-try status)?

Freeze times, stated once: git wave window
2026-12-12T03:24:53Z-03:26:33Z (tier M, replayed 2026-12-12); hub flip
window 2026-12-12T03:28:45Z-03:29:55Z (tier B, this row's brief);
leader probe 2026-12-12T03:40:27Z (tier B, brief: OPEN=0 per zeroed
seat, and 7 READY rows still awaiting verdicts for git2/git3/git4/git5/
git7/git8/git29 at that freeze); this replay 2026-12-12 at HEAD
`a6574fd0790` (tier M). The brief also cites a supervisor FIX patch on
fleet main, `405c3d3` (2026-12-12T03:33:12Z, tier M existence in git),
for the separate git15 row; proof of its effect is a later burst run,
not claimed here.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-wave25-landing-1212.md` (git34, 2026-12-12) — the subject study itself, landed by the subject row | Two-clocks method; previous wave hub=git order 276/276, lags in two bands 209-212 s then 197-200 s across a 17 s git break; SEEN/READY board-side unknown | The subject row's own landing one wave later: squash identity, its 233 s lag in the tight early band, and 276/276 concordance again |
| `studies/git34-drain20-landing-1212.md` (git34, 2026-12-12) | Wave before that (2026-12-12T01:24:19Z-01:25:02Z git / 01:26:49Z-01:27:42Z hub) hub=git order 136/136, lags near-constant 154-160 s | Third consecutive git34-seat wave audited on both clocks; lag behaviour compared across all three |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | Gate legs graded M/B/NIC for one named landing; position stated only inside the enumerated subset | Same grading for git34's row, against a fully enumerated 24-row allocation plus one unenumerated git row |
| `studies/wave25-audit-complete-1210.md` (git37, 2026-12-12) | Pair by row id, never by wall clock; strict evidence legs 0/25 clone-verifiable on the earlier wave | Applied unchanged; this wave enumerates hub seconds for 24/25 git rows |
| `superleader/land_gate.py` (first commit 2026-12-06) | `decide()` at lines 110-159: newest READY decides, sha prefix-matches head, SEEN in window, no later FIX (hold at 134-137, sha hold at 139-143) | The mirror rule; no `burst_lander` code in this clone, so its application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) and `studies/git8-lander-queue-fairness-1210.md` (2026-12-10) | Hub LANDED times are sweep-note times, not land times; queue order needs an enqueue stamp readable at audit time | Inherited; this wave's lag drift is read under that discipline, not as land spacing |

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in clone.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed row t_26121202243029339f | 2026-12-12T02:24:30Z (row-id prefix decode) | M-decoded | Filing second; filed->commit 3651 s, filed->hub LANDED 3884 s (rows 6,7) | Claimant or claim second — no claim note in clone |
| 2 | SEEN note (checker/leader saw the work) | second not in clone | NIC (rule M, `land_gate.py:145-147`) | Nothing alone in clone | That a SEEN occurred or when; never inferred from the commit time |
| 3 | READY note `READY <branch> <sha>` | second, branch, sha all not in clone | NIC (form M, `land_gate.py:45-47,110-143`) | Nothing alone in clone | READY->LANDED latency; sha prefix-match against the branch head (branch tip absent, only the squash survives) |
| 4 | FIX after READY (would void landability, K05) | no FIX second in clone | NIC (rule M, `land_gate.py:134-137`) | A hold condition that did not fire, if the hub chain was clean | First-try status: brief silence on FIX for this row is a tier-B negative, not a PASS; contrast other rows in fleet briefs whose FIX rounds are stated outright |
| 5 | Landed squash commit `38ed789cd8de`, subject names seat git34 + row t_26121202243029339f + slug `git34-wave25-landing-1212` | committer 2026-12-12T03:25:21Z (from 2026-12-11T22:25:21-05:00) | M | Squash equivalence PASS-ID: resolves, parent `246c51c1e438`, exactly 1 file (`studies/git34-wave25-landing-1212.md`, 249 insertions), ancestor of HEAD `a6574fd0790`, file at HEAD byte-identical to the commit (diff 0 lines) | Any hub note content — git carries no notes; the READY sha it should match is row 3, NIC |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T03:29:14Z | B | Wave position (table below); commit->hub lag 233 s derived M+B | Git identity — pairing rests on the row id in the commit subject, never on the 233 s proximity |
| 7 | Derived spans (labelled by tier) | filed->commit 3651 s (M-decoded->M); commit->hub 233 s (M+B); filed->hub 3884 s (M-decoded+B) | derived | The row's total filing-to-flip span and the sweep lag | READY->LANDED latency: row 3's endpoint is NIC, so no such number is printed anywhere in this study |

Read strictly: row 5 is PASS-ID for the subject. Rows 2-4 are the
lander's gate legs, reconstructable as a required proof set but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence
and it is tier B. Any sentence of the form "READY went out at HH:MM:SS"
or "landed first try" for this row would invent a timestamp; this
study does not write one.

## Wave position — both clocks, 25 git commits, 24 enumerated hub seconds

Git clock (tier M, replayed 2026-12-12): 25 first-parent commits after
base `355727ad1f54` (2026-12-12T03:11:07Z), span 100 s (03:24:53Z-
03:26:33Z), gaps median 3 s, max 12 s (before git22 at position 23,
03:26:27Z). Hub clock (tier B, brief): 25 flips in 70 s
(03:28:45Z-03:29:55Z); the allocation enumerates seconds for 24 seats.
The 25th git row, git6's commit `8818f13` at git position 25
(2026-12-12T03:26:33Z, row t_2612120253140d8cbe in its subject), has no
hub second in this brief, so hub ranks are stated out of 24 enumerated,
git ranks out of 25 exact. The brief window's last second (03:29:55Z)
is therefore unassigned here, not attributed to git6 by inference.

| Git pos /25 | Seat | Git commit (UTC) | Git gap (s) | Hub LANDED (B) | Hub gap (s) | Lag commit->hub (s) |
|---|---|---|---|---|---|---|
| 1 | git36 | `6fcf5e0` 03:24:53Z | — | 03:28:45Z | — | 232 |
| 2 | git13 | `5ce4a38` 03:24:56Z | 3 | 03:28:48Z | 3 | 232 |
| 3 | git26 | `08cce03` 03:24:58Z | 2 | 03:28:51Z | 3 | 233 |
| 4 | git49 | `dbba457` 03:25:01Z | 3 | 03:28:54Z | 3 | 233 |
| 5 | git39 | `a7e3029` 03:25:04Z | 3 | 03:28:57Z | 3 | 233 |
| 6 | git23 | `4f03f7a` 03:25:07Z | 3 | 03:28:59Z | 2 | 232 |
| 7 | git1 | `07ef445` 03:25:09Z | 2 | 03:29:02Z | 3 | 233 |
| 8 | git37 | `278dd3b` 03:25:12Z | 3 | 03:29:05Z | 3 | 233 |
| 9 | git35 | `c262a96` 03:25:15Z | 3 | 03:29:08Z | 3 | 233 |
| 10 | git38 | `246c51c` 03:25:18Z | 3 | 03:29:11Z | 3 | 233 |
| 11 | **git34 (subject)** | **`38ed789` 03:25:21Z** | **3** | **03:29:14Z** | **3** | **233** |
| 12 | git46 | `d05d9b9` 03:25:25Z | 4 | 03:29:17Z | 3 | 232 |
| 13 | git33 | `6bbca5e` 03:25:31Z | 6 | 03:29:20Z | 3 | 229 |
| 14 | git32 | `6533d20` 03:25:35Z | 4 | 03:29:23Z | 3 | 228 |
| 15 | git43 | `a60d7a4` 03:25:38Z | 3 | 03:29:26Z | 3 | 228 |
| 16 | git27 | `e746074` 03:25:41Z | 3 | 03:29:29Z | 3 | 228 |
| 17 | git28 | `8658839` 03:25:45Z | 4 | 03:29:32Z | 3 | 227 |
| 18 | git21 | `eb0cfe7` 03:25:48Z | 3 | 03:29:35Z | 3 | 227 |
| 19 | git30 | `59dfaf8` 03:25:54Z | 6 | 03:29:38Z | 3 | 224 |
| 20 | git40 | `59c38b0` 03:26:00Z | 6 | 03:29:41Z | 3 | 221 |
| 21 | git50 | `3f1d0c0` 03:26:11Z | 11 | 03:29:44Z | 3 | 213 |
| 22 | git25 | `5cb792f` 03:26:15Z | 4 | 03:29:46Z | 2 | 211 |
| 23 | git22 | `55e7985` 03:26:27Z | 12 | 03:29:49Z | 3 | 202 |
| 24 | git24 | `1a1c07f` 03:26:31Z | 4 | 03:29:51Z | 2 | 200 |
| 25 | git6 (unenumerated) | `8818f13` 03:26:33Z | 2 | not enumerated | — | — |

Subject position: git 11/25, hub 11/24 enumerated (the unenumerated
git6 row follows it in both clocks' available evidence). Checking the
brief's boundary claims against this table (internal consistency only,
tier B): git36 is the first flip (03:28:45Z, "(first flip of wave
window)" in the allocation) and git24 the last enumerated flip
(03:29:51Z). Hub order equals git order on all 24 enumerated rows:
276/276 concordant pairs (pair count for n=24, proven arithmetic,
flagged bare). Lags do not form one band: the first 12 enumerated
rows sit at 232-233 s, then the lag decays through the wave to
200 s at git24 (range 33 s, median 230.5 s for n=24). The decay
tracks the widening late git gaps (11 s and 12 s at positions 21 and
23, tier M) while hub gaps stay 2-3 s (tier B); the cause is not in
clone evidence (NIC) and is not inferred here.

## Findings

1. **Squash equivalence is clean and single-file.** Commit
   `38ed789cd8de` (2026-12-12T03:25:21Z, tier M) resolves, is an
   ancestor of HEAD `a6574fd0790` (2026-12-12), names seat git34 +
   the subject row id, adds only `studies/git34-wave25-landing-1212.md`
   (249 insertions), and that file at HEAD is identical to the commit
   (diff 0 lines). No wrong-SHA or extra-file land hides in this row.
2. **READY->LANDED latency is uncomputable, and first-try is
   unproven.** The READY second/sha (evidence row 3) and any FIX
   (row 4) are NIC in this clone. The 233 s commit->hub lag measures
   land-to-note-sweep, never READY-to-land; printing it as a READY
   wait would be the invented-timestamp failure. Brief silence on FIX
   for git34 is a tier-B negative, not a first-try PASS.
3. **Hub order = git order, 276/276, for the third consecutive wave
   this seat has audited.** Drain20 wave 136/136 (2026-12-12, git34
   subject study), wave25 276/276 (2026-12-12), wave29 276/276
   (2026-12-12, this study). Order may be compared across clocks;
   spacing may not — hub gaps (median 3 s) are sweep spacing.
4. **One lag number for this wave would mislead, differently than
   last wave.** Wave25 lags split into two bands across one 17 s git
   break (2026-12-12); wave29 lags decay 233 s -> 200 s across the
   widening late git gaps (11 s, 12 s; 2026-12-12, tier M gaps, tier
   B lags). The subject sits in the tight early band (233 s, positions
   1-12 at 232-233 s). Wave audits must report the drift shape, not
   average over it.
5. **The gate legs are still the missing evidence.** For this row the
   lander-mirror proof set (READY sha-match, SEEN in window, no later
   FIX; `superleader/land_gate.py:110-159`) survives in clone only as
   PASS-ID on the landed commit plus tier-B flip second. Nothing in
   the wave's git history can upgrade rows 2-4.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha, second), SEEN second, FIX-check result —
   into the wave audit before the burst branch dies. This row proves
   the cost again on 2026-12-12: READY->LANDED latency and first-try
   status are NIC forever from clone evidence, for the third wave in
   a row at this seat.
2. **Publish every wave audit on both clocks as a shape, never one
   blended lag.** This wave: git span 100 s (gaps median 3 s, max
   12 s), enumerated hub span 66 s, lag range 200-233 s decaying from
   a tight 232-233 s opening band. A single mean lag (or median
   230.5 s) would hide the decay that is the wave's only timing
   surprise.
3. **Enumerate the 25th row's hub second before ranking hub
   positions.** git6's commit `8818f13` (2026-12-12T03:26:33Z, tier M)
   closes the git wave at position 25 but has no hub second in this
   brief; the window end 03:29:55Z stays unassigned. Until it is
   enumerated, write "11/24 enumerated" for the subject, never
   "11th of 25".
4. **Grade identity separately from gate legs, always.** Squash
   equivalence = resolve + ancestor + single-file diff + HEAD-identity
   (this row: PASS-ID, 2026-12-12). Gate legs stay B/NIC. Never merge
   them into one "verified" total — the discipline the subject study
   (2026-12-12) and its predecessors (2026-12-12) both enforce.
5. **Trust cross-clock order, distrust cross-clock spacing.** Three
   consecutive git34-audited waves (2026-12-12) show hub order = git
   order on every enumerated pair (136/136, then 276/276, then
   276/276), while lag bands, breaks, and drifts differ each time.
   Use order for pairing checks; use each wave's own lag shape for
   timing claims, and read causes from the lander log, not clocks.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_261212034102fb292a, fill24b git34 allocation (hub tier B: wave 2026-12-12T03:28:45Z-03:29:55Z, subject LANDED 2026-12-12T03:29:14Z, 24 enumerated seconds, leader probe 2026-12-12T03:40:27Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git34-wave25-landing-1212.md` (subject study landed by the subject row: two-clocks method, previous wave 276/276, lag bands 209-212 s / 197-200 s, NIC hub legs) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git34-drain20-landing-1212.md` (subject of S2: two-clocks method on the drain20 wave, 136/136, lags 154-160 s) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git37-wave25-landing-1212.md` (twin grading: M/B/NIC legs, enumerated-subset positions) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` (`decide()` proof set lines 110-159; FIX hold 134-137; sha hold 139-143; first commit measured 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub times are sweep notes, not land times) | 2026-12-11 | method (within 2y) |
| S7 | `studies/git8-lander-queue-fairness-1210.md` (queue mechanism, stamp `enqueued_at`) | 2026-12-10 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |
| S9 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (subject commit `38ed789cd8de` resolve/ancestor/parent/files/HEAD-identity; 25-commit wave spans, gaps, lags, concordance; supervisor patch `405c3d3` existence) | 2026-12-12 | tool, measured (within 60d) |

9 dated sources; tool sources S1-S5, S8-S9 are within 60 days of
2026-12-12, method sources S6-S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above; nothing hub-side
was re-measured in this clone, and no number above rests on an
invented timestamp.

## Honest negatives

- READY second/branch/sha, SEEN second, and any FIX note for the
  subject row are not in this clone; READY->LANDED latency and
  first-try status are therefore unknown, not zero and not PASS.
- The hub LANDED second for the 25th git row (git6 commit `8818f13`,
  row t_2612120253140d8cbe) is not enumerated in this brief; full-wave hub
  rank of every row is bounded by the window, never assigned. The
  brief window end 2026-12-12T03:29:55Z is not attributed to it here.
- The cause of the lag decay (233 s -> 200 s) is NIC; only its shape,
  position, and correlation with the widening late git gaps are
  measured.
- Hub times are tier B throughout: the board itself was not readable
  here (`.superleader/` is gitignored), so a brief transcription error
  would move lags but not the git-side chain, squash equivalence, or
  the 276/276 order result, which is robust to any uniform hub shift.
- Row filing time is decoded from the row-id prefix, not a board
  field read back here.
- The 7 READY rows awaiting verdicts at the freeze (git2/git3/git4/
  git5/git7/git8/git29, brief-stated 2026-12-12) and the git15
  supervisor patch status beyond commit existence are cited from the
  brief only; their verdicts are outside this row's evidence.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave29-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git34-wave29-landing-1212.md`
exits 0; `git status` shows only this file added by this row.
