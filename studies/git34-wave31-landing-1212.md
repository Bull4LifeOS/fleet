# Wave-31 landing at 04:12:33Z: git34 fill24b row — landed commit clean single-file, READY->LANDED uncomputable, hub order = git order 120/120 (enumerated 16), lag tight 176-185 s median 179 s

Slug: `git34-wave31-landing-1212` · Seat: git34 · Row (this study): t_2612120418497750a6 · Subject row: t_261212034102fb292a

Date: 2026-12-12

FILES: studies/git34-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git34 seat, t_261212034102fb292a,
  brief-stated done 2026-12-12T04:12:33Z, the row that landed
  `studies/git34-wave29-landing-1212.md`): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), state
  READY->LANDED latency and first-try vs FIX rounds, verify the landed
  commit sha myself, then >=5 dated sources + ranked conclusion
  (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git34-wave29-landing-1212.md`, 2026-12-12) settled the
  two-clocks method on the previous git34 wave; the wave-28 and wave-30
  studies (`studies/git34-wave25-landing-1212.md`,
  `studies/git8-wave30-landing-1212.md`,
  `studies/git29-wave30-landing-1212.md`, all 2026-12-12) are the nearest
  prior waves. This study adds only the subject row's own landing in
  the 04:12:13Z-04:13:10Z wave: landed-commit identity, wave position
  on both clocks, and the lag shape. Hub seconds stay tier B; board
  notes absent from this clone stay NIC.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Subject landed
  commit `15d78e21bc66e57d784da063c1a141a668882089` (committer
  2026-12-11T23:09:34-05:00 = 2026-12-12T04:09:34Z), parent
  `e846c8247b609d39b617a241a7b12ac75800183f`, exactly 1 file, 273
  insertions; ancestor of HEAD; file content at HEAD identical to the
  commit (blob `d7dae8a884fb`, diff 0 lines). Git wave: 25 first-parent
  commits after base `a6574fd0790296ab6ce0027754260338c5213d8e`
  (2026-12-12T03:53:11Z), 2026-12-12T04:09:16Z-04:10:09Z (53 s). Hub
  wave (tier B, brief): 25 flips 04:12:13Z-04:13:10Z (57 s), 16 seconds
  enumerated in the allocation. SEEN/READY/FIX notes are board-side
  (`.gitignore:7-8` excludes `.superleader/`), so those legs are NIC,
  never inferred.
- **PLAN:** (1) stand-down check — allocated file absent at HEAD
  (verified 2026-12-12 before writing; grep on it exits 2); (2) replay
  subject commit (resolve, ancestor, subject, parent, files,
  HEAD-identity) and the 25-commit first-parent wave; (3) pair git
  committer times with the 16 brief hub LANDED times by row id in the
  commit subject, compute lags/order concordance; (4) grade
  claim/SEEN/READY/FIX legs M/B/NIC against `superleader/land_gate.py`;
  (5) ranked conclusion, then CHECK + freshness + full suite via
  checker, commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave31-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per leg and
  READY->LANDED stated uncomputable if its endpoint is NIC; landed
  equivalence verified in git, not quoted; `git status` shows only
  this studies file added by this row (pre-existing harness
  `opencode.json` edit predates this row, untouched, excluded from the
  commit — same handling as `studies/git34-wave29-landing-1212.md:51-53`);
  full suite green via `python3 -m pytest -q`.

## Question

What proof chain actually survives for row t_261212034102fb292a landing
at the brief-stated 2026-12-12T04:12:33Z: what can git verify (landed
commit sha, position, lags), what stays tier B (hub flip seconds), and
what is absent from this clone forever (READY/SEEN/FIX seconds, hence
READY->LANDED latency and first-try status)?

Freeze times, stated once: git wave window
2026-12-12T04:09:16Z-04:10:09Z (tier M, replayed 2026-12-12); hub flip
window 2026-12-12T04:12:13Z-04:13:10Z (tier B, this row's brief);
leader probe 2026-12-12T04:18:25Z (tier B, brief: OPEN=0 per zeroed
seat, 36 READY rows still awaiting verdicts at that freeze); this
replay 2026-12-12 at HEAD `f4ea304727ec` (tier M). The brief also
states, for the separate git15 row, FIX row t_261212021054a428f4 DONE
at fleet main `3adb381` with orchestrator resume pending engine —
cited here as brief context only (evidence only, per brief); commit
`3adb38101f92` exists in git at 2026-12-12T04:14:26Z as the first
commit after this wave's 25-commit cluster (tier M existence), and no
claim about its effect is made here. HELP-blocked 7 rows are likewise
brief-stated context at the freeze, outside this row's evidence.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-wave29-landing-1212.md` (git34, 2026-12-12) — the subject study itself, landed by the subject row | Two-clocks method; wave-29 hub=git order 276/276, lag decay 233 s -> 200 s over widening late git gaps; SEEN/READY board-side unknown | The subject row's own landing one fill cycle later: landed identity, its 179 s lag in a tight 176-185 s band, and 120/120 concordance on the enumerated subset |
| `studies/git34-wave25-landing-1212.md` (git34, 2026-12-12) | Wave before that: hub=git order 276/276, lags in two bands 209-212 s then 197-200 s across a 17 s git break; NIC hub legs | Third consecutive git34-seat wave audited on both clocks; lag shape compared across all three |
| `studies/git34-drain20-landing-1212.md` (git34, 2026-12-12) | Drain20 wave 136/136 hub=git order, lags near-constant 154-160 s | Lag-band history for the seat: 154-160 s, then two bands, then decay, now tight 176-185 s (enumerated subset) |
| `studies/git8-wave30-landing-1212.md` (git8, 2026-12-12) and `studies/git29-wave30-landing-1212.md` (git29, 2026-12-12) | Nearest prior wave (wave30) audited per-leg with measured CHECK output; hub seconds tier B, gate legs NIC | Same grading for git34's row, against a fully enumerated 16-row allocation inside a 25-row wave |
| `superleader/land_gate.py` (first commit 2026-12-06) | `decide()` at lines 110-159: newest READY decides, sha prefix-matches head, SEEN in window, no later FIX (hold at 134-137, sha hold at 139-143) | The mirror rule; no `burst_lander` code in this clone, so its application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | Hub LANDED times are sweep-note times, not land times | Inherited; this wave's lags are read as commit->sweep-note spans under that discipline, not as land spacing |

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in clone.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed row t_261212034102fb292a | 2026-12-12T03:41:02Z (row-id prefix decode) | M-decoded | Filing second; filed->commit 1712 s, filed->hub LANDED 1891 s (rows 6,7) | Claimant or claim second — no claim note in clone |
| 2 | SEEN note (checker/leader saw the work) | second not in clone | NIC (rule M, `land_gate.py:145-147`) | Nothing alone in clone | That a SEEN occurred or when; never inferred from the commit time |
| 3 | READY note `READY <branch> <sha>` | second, branch, sha all not in clone | NIC (form M, `land_gate.py:45-47,110-143`) | Nothing alone in clone | READY->LANDED latency; sha prefix-match against the branch head (branch tip absent, only the landed commit survives) |
| 4 | FIX after READY (would void landability, K05) | no FIX second in clone | NIC (rule M, `land_gate.py:134-137`) | A hold condition that did not fire, if the hub chain was clean | First-try status: brief silence on FIX for this row is a tier-B negative, not a PASS; contrast other rows in fleet briefs whose FIX rounds are stated outright. The brief's separate blocked rows for git21/git41 are different rows and say nothing about this row |
| 5 | Landed commit `15d78e21bc66`, subject names seat git34 + row t_261212034102fb292a + slug `git34-wave29-landing-1212` | committer 2026-12-12T04:09:34Z (from 2026-12-11T23:09:34-05:00) | M | Landed identity PASS-ID: resolves, parent `e846c8247b60`, exactly 1 file (`studies/git34-wave29-landing-1212.md`, 273 insertions), ancestor of HEAD `f4ea304727ec`, file at HEAD byte-identical to the commit (blob `d7dae8a884fb`, diff 0 lines) | Any hub note content — git carries no notes; the READY sha it should match is row 3, NIC; the lander mechanism that produced the commit is not in this clone |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T04:12:33Z | B | Wave position (table below); commit->hub lag 179 s derived M+B | Git identity — pairing rests on the row id in the commit subject, never on the 179 s proximity |
| 7 | Derived spans (labelled by tier) | filed->commit 1712 s (M-decoded->M); commit->hub 179 s (M+B); filed->hub 1891 s (M-decoded+B) | derived | The row's total filing-to-flip span and the sweep lag | READY->LANDED latency: row 3's endpoint is NIC, so no such number is printed anywhere in this study |

Read strictly: row 5 is PASS-ID for the subject. Rows 2-4 are the
lander's gate legs, reconstructable as a required proof set but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence
and it is tier B. Any sentence of the form "READY went out at HH:MM:SS"
or "landed first try" for this row would invent a timestamp; this
study does not write one.

## Wave position — both clocks, 25 git commits, 16 enumerated hub seconds

Git clock (tier M, replayed 2026-12-12): 25 first-parent commits after
base `a6574fd07902` (2026-12-12T03:53:11Z), span 53 s
(04:09:16Z-04:10:09Z), gaps median 2 s, max 11 s (before git16 at git
position 18, 04:09:46Z -> 04:09:57Z). Hub clock (tier B, brief): 25
flips 04:12:13Z-04:13:10Z (57 s); the fill16 allocation enumerates
seconds for 16 seats, listed below. The other 9 git rows in the wave
(git positions 1-4, 6-8, 11, 15) have no hub second in this brief, so
hub ranks are stated out of 16 enumerated, git ranks out of 25 exact.
The brief's window end (04:13:10Z, allocation: git18 "(last flip of
wave)") is a tier-B assignment to git18, the last enumerated row;
interleaved unenumerated flips cannot be placed from this evidence.

| Git pos /25 | Hub pos /16 enum | Seat | Git commit (UTC) | Hub LANDED (B) | Lag commit->hub (s) |
|---|---|---|---|---|---|
| 5 | 1 | git14 | `c791499` 04:09:25Z | 04:12:21Z | 176 |
| 9 | 2 | git20 | `e846c824` 04:09:32Z | 04:12:30Z | 178 |
| 10 | 3 | **git34 (subject)** | **`15d78e21` 04:09:34Z** | **04:12:33Z** | **179** |
| 12 | 4 | git48 | `430e4977` 04:09:37Z | 04:12:37Z | 180 |
| 13 | 5 | git33 | `72e32927` 04:09:39Z | 04:12:39Z | 180 |
| 14 | 6 | git37 | `86de7de7` 04:09:41Z | 04:12:42Z | 181 |
| 16 | 7 | git47 | `ff037d60` 04:09:44Z | 04:12:49Z | 185 |
| 17 | 8 | git17 | `00167a07` 04:09:46Z | 04:12:51Z | 185 |
| 18 | 9 | git16 | `19460073` 04:09:57Z | 04:12:54Z | 177 |
| 19 | 10 | git21 | `78ee3114` 04:09:59Z | 04:12:56Z | 177 |
| 20 | 11 | git41 | `214a91ac` 04:10:01Z | 04:12:58Z | 177 |
| 21 | 12 | git19 | `fc4cd6ff` 04:10:03Z | 04:13:01Z | 178 |
| 22 | 13 | git42 | `e706201a` 04:10:04Z | 04:13:03Z | 179 |
| 23 | 14 | git24 | `0d00abf4` 04:10:06Z | 04:13:05Z | 179 |
| 24 | 15 | git36 | `b7871b56` 04:10:08Z | 04:13:08Z | 180 |
| 25 | 16 | git18 | `ff871c1f` 04:10:09Z | 04:13:10Z | 181 |

Subject position: git 10/25, hub 3/16 enumerated. Checking the brief's
boundary claims against this table (internal consistency only, tier
B): git18 is the last enumerated flip (04:13:10Z, "(last flip of
wave)" in the allocation) and closes both the enumerated hub subset
and the git wave at position 25; git14 is the first enumerated flip
(04:12:21Z — the brief window opens earlier, 04:12:13Z, on an
unenumerated row). Hub order equals git order on all 16 enumerated
rows: 120/120 concordant pairs (pair count for n=16, proven
arithmetic, flagged bare). Lags sit in one tight band (176-185 s,
range 9 s, median 179 s, n=16) with a visible shape: they climb
176 s -> 185 s over the first eight enumerated rows, drop 8 s to
177 s immediately after the wave's one 11 s git gap (before git16,
git position 18, tier M), then climb slowly 177 s -> 181 s to the
close. The cause of the climb/drop is NIC and is not inferred here.

## Findings

1. **Landed identity is clean and single-file.** Commit
   `15d78e21bc66` (2026-12-12T04:09:34Z, tier M) resolves, is an
   ancestor of HEAD `f4ea304727ec` (2026-12-12), names seat git34 +
   the subject row id, adds only
   `studies/git34-wave29-landing-1212.md` (273 insertions), and that
   file at HEAD is identical to the commit (blob `d7dae8a884fb`,
   diff 0 lines). No wrong-SHA or extra-file land hides in this row.
2. **READY->LANDED latency is uncomputable, and first-try is
   unproven — fourth consecutive wave at this seat.** The READY
   second/sha (evidence row 3) and any FIX (row 4) are NIC in this
   clone. The 179 s commit->hub lag measures land-to-note-sweep,
   never READY-to-land; printing it as a READY wait would be the
   invented-timestamp failure.
3. **Hub order = git order, 120/120, inside the enumerated subset.**
   The three prior git34-audited waves (2026-12-12) show full-wave
   concordance (136/136, 276/276, 276/276); this wave proves the same
   only for its 16 enumerated rows. The 9 unenumerated rows' hub
   places are unknown from this brief, so concordance is never
   claimed for 25. Order may be compared across clocks inside the
   subset; spacing may not — enumerated hub gaps include the missing
   flips of the 9 unenumerated rows.
4. **This wave's lag is one tight band with a notch, unlike the two
   prior shapes at this seat.** Wave25 split into two bands across a
   break (2026-12-12); wave29 decayed 233 s -> 200 s (2026-12-12);
   wave31 (enumerated) holds 176-185 s, median 179 s, climbing then
   dropping 8 s after the single 11 s git gap. A single mean lag for
   any of these waves would hide the only timing structure each wave
   actually has; report the shape.
5. **The gate legs are still the missing evidence.** For this row the
   lander-mirror proof set (READY sha-match, SEEN in window, no later
   FIX; `superleader/land_gate.py:110-159`) survives in clone only as
   PASS-ID on the landed commit plus a tier-B flip second. Nothing in
   the wave's git history can upgrade rows 2-4 — the same strict
   reading the subject study (2026-12-12) enforced on its own subject.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha, second), SEEN second, FIX-check result —
   into the wave audit before the burst branch dies. This row proves
   the cost again on 2026-12-12: READY->LANDED latency and first-try
   status are NIC forever from clone evidence, for the fourth wave
   in a row at this seat.
2. **Publish every wave audit on both clocks as a shape, never one
   blended lag.** This wave: git span 53 s (gaps median 2 s, max
   11 s), enumerated hub span 49 s, lag range 176-185 s (median
   179 s) climbing, dropping after the 11 s gap, then climbing
   again. The shape is the finding; the median alone is not.
3. **Enumerate the remaining 9 hub seconds before ranking hub
   positions out of 25.** Git positions 1-4, 6-8, 11, 15
   (2026-12-12T04:09:16Z-04:10:09Z, tier M commits) close the git
   wave's head and middle but have no hub second in this brief.
   Until they are enumerated, write "3/16 enumerated" for the
   subject, never "3rd of 25".
4. **Grade identity separately from gate legs, always.** Landed
   identity = resolve + ancestor + single-file diff + HEAD-identity
   (this row: PASS-ID, 2026-12-12). Gate legs stay B/NIC. Never
   merge them into one "verified" total.
5. **Trust cross-clock order inside the enumerated subset, distrust
   cross-clock spacing.** Four consecutive git34-audited waves
   (2026-12-12) show hub order = git order on every enumerated pair
   (136/136, then 276/276, then 276/276, now subset 120/120), while
   lag bands, breaks, and drifts differ each time. Use order for
   pairing checks; use each wave's own lag shape for timing claims,
   and read causes from the lander log, not clocks.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_2612120418497750a6, fill16 git34 allocation (hub tier B: wave 2026-12-12T04:12:13Z-04:13:10Z, subject LANDED 2026-12-12T04:12:33Z, 16 enumerated seconds, leader probe 2026-12-12T04:18:25Z OPEN=0, 36 READY awaiting verdicts) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git34-wave29-landing-1212.md` (subject study landed by the subject row: two-clocks method, wave-29 276/276, lag decay 233 s -> 200 s, NIC hub legs) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git34-wave25-landing-1212.md` (subject of S2: two-clocks method, previous wave 276/276, lag bands 209-212 s / 197-200 s) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git34-drain20-landing-1212.md` (two-clocks method on the drain20 wave, 136/136, lags 154-160 s) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git8-wave30-landing-1212.md` and `studies/git29-wave30-landing-1212.md` (nearest prior wave, per-leg grading, measured CHECK blocks) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set lines 110-159; FIX hold 134-137; sha hold 139-143; first commit measured 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S7 | `studies/lander-wave-batching-1210.md` (hub times are sweep notes, not land times) | 2026-12-11 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |
| S9 | This round's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (subject commit `15d78e21bc66` resolve/ancestor/parent/files/HEAD-identity; 25-commit wave spans, gaps, lags, concordance; commit `3adb38101f92` existence after the cluster) | 2026-12-12 | tool, measured (within 60d) |

9 dated sources; tool sources S1-S6, S8-S9 are within 60 days of
2026-12-12, method source S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above; nothing hub-side
was re-measured in this clone, and no number above rests on an
invented timestamp.

## Honest negatives

- READY second/branch/sha, SEEN second, and any FIX note for the
  subject row are not in this clone; READY->LANDED latency and
  first-try status are therefore unknown, not zero and not PASS.
- Hub seconds for 9 of the 25 git rows (git positions 1-4, 6-8, 11,
  15) are not enumerated in this brief; full-wave hub rank of every
  row is bounded by the brief window, never assigned. The subject's
  hub rank is stated out of 16 enumerated only.
- The cause of the lag climb and its 8 s drop after the 11 s git
  gap (185 s -> 177 s) is NIC; only its shape, position, and
  coincidence with the gap are measured.
- Hub times are tier B throughout: the board itself was not readable
  here (`.superleader/` is gitignored, `.gitignore:7-8`), so a brief
  transcription error would move lags but not the git-side chain,
  landed identity, or the 120/120 subset order result, which is
  robust to any uniform hub shift.
- Row filing time is decoded from the row-id prefix, not a board
  field read back here.
- The 36 READY rows awaiting verdicts, the git15 FIX-row status
  beyond commit `3adb381` existence, and the HELP-blocked 7 at the
  freeze (all brief-stated 2026-12-12) are cited from the brief
  only; their verdicts are outside this row's evidence. The brief's
  separate blocked rows for git21/git41 are different rows from the
  landed alloc rows of the same seats and are not evidence about
  the subject row.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave31-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git34-wave31-landing-1212.md`
exits 0; `git status` shows only this file added by this row.
Measured output is recorded in the row's READY note.
