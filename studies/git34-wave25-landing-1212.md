# Wave-25 landing at 02:13:40Z: git34 drain20 row — squash clean, READY->LANDED uncomputable, hub order = git order 276/276

Slug: `git34-wave25-landing-1212` · Date: 2026-12-12 · Seat: git34 · Row: t_26121202243029339f · Subject row: t_2612120133200ac05e

FILES: studies/git34-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git34, `git34-drain20-landing-1212` [fill17],
  t_2612120133200ac05e, brief-stated done 2026-12-12T02:13:40Z): reconstruct
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  state READY->LANDED latency and first-try vs FIX rounds, verify the
  landed squash sha myself, then >=5 dated sources + ranked conclusion
  (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git34-drain20-landing-1212.md`, 2026-12-12) settled the
  two-clocks drain-order method on the previous wave; the twin
  `studies/git37-wave25-landing-1212.md` (2026-12-12) graded the gate legs
  for its own subject row. This study adds only the subject row's own
  landing in the 2026-12-12T02:12:49Z-02:13:47Z wave: git replay, squash
  equivalence, wave position on both clocks, and the lag break. Hub
  seconds stay tier B; board notes absent from this clone stay NIC.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject squash commit
  `44d01fa0a3cbfe8293157c0ae71f8490543e28ac` (committer
  2026-12-12T02:10:22Z after -05:00 conversion), parent `fbebe4d7db8816c4fced5878e6aec044901798bb`,
  exactly 1 file, 339 insertions; ancestor of HEAD; file content at HEAD
  identical to the commit (diff 0 lines). Git wave: 25 first-parent
  commits after base `73d19559f212892c985e7a4aca96bf4cb9c04d9e`,
  2026-12-12T02:09:18Z-02:10:27Z (69 s). Hub wave (tier B, brief):
  25 flips 2026-12-12T02:12:49Z-02:13:47Z (58 s), 24 seconds enumerated
  in the allocation. SEEN/READY/FIX notes are board-side (`.gitignore`
  excludes `.superleader/`), so those legs are NIC, never inferred.
- **PLAN:** (1) stand-down check — allocated file absent at HEAD
  (verified 2026-12-12 before writing); (2) replay subject commit
  (resolve, ancestor, subject, parent, files, HEAD-identity) and the
  25-commit first-parent wave; (3) pair git committer times with the
  24 brief hub LANDED times by row id in the commit subject, compute
  lags/gaps/order concordance; (4) grade claim/SEEN/READY/FIX legs
  M/B/NIC against `superleader/land_gate.py`; (5) ranked conclusion,
  then CHECK + freshness + full suite via checker, commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per leg and
  READY->LANDED stated uncomputable if its endpoint is NIC; squash
  equivalence verified in git, not quoted; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json`
  edit predates this row, untouched, excluded from the commit); full
  suite green via `python3 -m pytest -q`.

## Question

What proof chain actually survives for row t_2612120133200ac05e landing
at the brief-stated 2026-12-12T02:13:40Z: what can git verify (squash
sha, position, lags), what stays tier B (hub flip seconds), and what is
absent from this clone forever (READY/SEEN/FIX seconds, hence
READY->LANDED latency and first-try status)?

Freeze times, stated once: git wave window
2026-12-12T02:09:18Z-02:10:27Z (tier M, replayed 2026-12-12); hub flip
window 2026-12-12T02:12:49Z-02:13:47Z (tier B, this row's brief);
leader probe 2026-12-12T02:24:04Z (tier B, brief: OPEN=0 per zeroed
seat); this replay 2026-12-12 at HEAD `a6c08562fa2b` (tier M).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-drain20-landing-1212.md` (git34, 2026-12-12) — the subject study itself | Two-clocks method; previous wave (2026-12-12T01:24:19Z-01:25:02Z git / 01:26:49Z-01:27:42Z hub) hub=git order 136/136, lags near-constant 154-160 s; SEEN/READY board-side unknown | The subject row's own landing one wave later: squash identity, its lag break, and 276/276 concordance |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | Gate legs graded M/B/NIC for one named landing; position stated only inside the enumerated subset | Same grading for git34's row, against a fully enumerated 24-row allocation plus one unenumerated git row |
| `studies/wave25-audit-complete-1210.md` (git37, 2026-12-12) | Pair by row id, never by wall clock; strict evidence legs 0/25 clone-verifiable on the earlier wave | Applied unchanged; this wave at last enumerates hub seconds for 24/25 git rows |
| `superleader/land_gate.py` (2026-12-09) | `decide()` at lines 110-159: newest READY decides, sha prefix-matches head, SEEN in window, no later FIX (hold at 134-137, sha hold at 139-143) | The mirror rule; no `burst_lander` code in this clone, so its application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) and `studies/git8-lander-queue-fairness-1210.md` (2026-12-10) | Hub LANDED times are sweep-note times, not land times; queue order needs an enqueue stamp readable at audit time | Inherited; this wave's lag break is read under that discipline, not as land spacing |

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in clone.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed row t_2612120133200ac05e | 2026-12-12T01:33:20Z (row-id prefix decode) | M-decoded | Filing second; filed->commit 2222 s, filed->hub LANDED 2420 s (rows 6,7) | Claimant or claim second — no claim note in clone |
| 2 | SEEN note (checker/leader saw the work) | second not in clone | NIC (rule M, `land_gate.py:145-147`) | Nothing alone in clone | That a SEEN occurred or when; never inferred from the commit time |
| 3 | READY note `READY <branch> <sha>` | second, branch, sha all not in clone | NIC (form M, `land_gate.py:45-47,64-67,139-143`) | Nothing alone in clone | READY->LANDED latency; sha prefix-match against the branch head (branch tip absent, only the squash survives) |
| 4 | FIX after READY (would void landability, K05) | no FIX second in clone | NIC (rule M, `land_gate.py:134-137`) | A hold condition that did not fire, if the hub chain was clean | First-try status: brief silence on FIX for this row is a tier-B negative, not a PASS; contrast git14/git41 in this same brief, whose FIX rounds are stated outright |
| 5 | Landed squash commit `44d01fa0a3cb`, subject names seat git34 + row t_2612120133200ac05e | committer 2026-12-12T02:10:22Z (from 2026-12-11T21:10:22-05:00) | M | Squash equivalence PASS-ID: resolves, parent `fbebe4d7db88`, exactly 1 file (`studies/git34-drain20-landing-1212.md`, 339 insertions), ancestor of HEAD `a6c08562fa2b`, file at HEAD byte-identical to the commit (diff 0 lines) | Any hub note content — git carries no notes; the READY sha it should match is row 3, NIC |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T02:13:40Z | B | Wave position (table below); commit->hub lag 198 s derived M+B | Git identity — pairing rests on the row id in the commit subject, never on the 198 s proximity |
| 7 | Derived spans (labelled by tier) | filed->commit 2222 s (M-decoded->M); commit->hub 198 s (M+B); filed->hub 2420 s (M-decoded+B) | derived | The row's total filing-to-flip span and the sweep lag | READY->LANDED latency: row 3's endpoint is NIC, so no such number is printed anywhere in this study |

Read strictly: row 5 is PASS-ID for the subject. Rows 2-4 are the
lander's gate legs, reconstructable as a required proof set but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence
and it is tier B. Any sentence of the form "READY went out at HH:MM:SS"
or "landed first try" for this row would invent a timestamp; this
study does not write one.

## Wave position — both clocks, 25 git commits, 24 enumerated hub seconds

Git clock (tier M, replayed 2026-12-12): 25 first-parent commits after
base `73d19559f212` (2026-12-12T01:52:47Z), span 69 s (02:09:18Z-
02:10:27Z), gaps mostly 2-3 s (median 2 s) with one 17 s break between
git44 (02:09:42Z) and git18 (02:09:59Z). Hub clock (tier B, brief):
25 flips in 58 s (02:12:49Z-02:13:47Z); the allocation enumerates
seconds for 24 seats. The 25th git row, git2's plan commit
`fcef317fe36b` at git position 3, has no hub second in this brief, so
hub ranks are stated out of 24 enumerated, git ranks out of 25 exact.

| Git pos /25 | Seat | Git commit (UTC) | Git gap (s) | Hub LANDED (B) | Hub gap (s) | Lag commit->hub (s) |
|---|---|---|---|---|---|---|
| 1 | git42 | `fc96b6a` 02:09:18Z | — | 02:12:49Z | — | 211 |
| 2 | git14 | `22575e3` 02:09:21Z | 3 | 02:12:51Z | 2 | 210 |
| 3 | git2 (plan row) | `fcef317` 02:09:23Z | 2 | not enumerated | — | — |
| 4 | git47 | `8aa3610` 02:09:26Z | 3 | 02:12:55Z | 4 | 209 |
| 5 | git37 | `2c669cc` 02:09:28Z | 2 | 02:12:58Z | 3 | 210 |
| 6 | git35 | `f3dae45` 02:09:30Z | 2 | 02:13:00Z | 2 | 210 |
| 7 | git41 | `e6120e8` 02:09:31Z | 1 | 02:13:02Z | 2 | 211 |
| 8 | git11 | `b7d848f` 02:09:33Z | 2 | 02:13:04Z | 2 | 211 |
| 9 | git48 | `d9d1d00` 02:09:35Z | 2 | 02:13:07Z | 3 | 212 |
| 10 | git16 | `2b656b1` 02:09:38Z | 3 | 02:13:10Z | 3 | 212 |
| 11 | git33 | `756923c` 02:09:40Z | 2 | 02:13:12Z | 2 | 212 |
| 12 | git44 | `c4e817e` 02:09:42Z | 2 | 02:13:14Z | 2 | 212 |
| 13 | git18 | `b067e24` 02:09:59Z | 17 | 02:13:17Z | 3 | 198 |
| 14 | git45 | `9be0535` 02:10:02Z | 3 | 02:13:20Z | 3 | 198 |
| 15 | git17 | `a893564` 02:10:04Z | 2 | 02:13:22Z | 2 | 198 |
| 16 | git43 | `23f986f` 02:10:06Z | 2 | 02:13:24Z | 2 | 198 |
| 17 | git36 | `eaa42a5` 02:10:09Z | 3 | 02:13:26Z | 2 | 197 |
| 18 | git46 | `8722803` 02:10:11Z | 2 | 02:13:29Z | 3 | 198 |
| 19 | git49 | `9b686e2` 02:10:13Z | 2 | 02:13:31Z | 2 | 198 |
| 20 | git20 | `9bea0b4` 02:10:15Z | 2 | 02:13:33Z | 2 | 198 |
| 21 | git50 | `309d0ba` 02:10:18Z | 3 | 02:13:35Z | 2 | 197 |
| 22 | git7 | `fbebe4d` 02:10:20Z | 2 | 02:13:38Z | 3 | 198 |
| 23 | **git34 (subject)** | **`44d01fa` 02:10:22Z** | **2** | **02:13:40Z** | **2** | **198** |
| 24 | git38 | `7fcf00f` 02:10:24Z | 2 | 02:13:42Z | 2 | 198 |
| 25 | git32 | `02e686e` 02:10:27Z | 3 | 02:13:47Z | 5 | 200 |

Subject position: git 23/25, hub 22/24 enumerated (the unenumerated
git2 row precedes it in git order). Checking the brief's boundary
claims against this table (internal consistency only, tier B): git42
is the first flip (02:12:49Z) and git32 the last (02:13:47Z), as
stated. Hub order equals git order on all 24 enumerated rows:
276/276 concordant pairs (pair count for n=24, proven arithmetic,
flagged bare). Lags cluster in two bands split exactly at the 17 s
git break: 209-212 s for the 11 enumerated rows before it, 197-200 s
for the 13 after it; the subject sits in the second band at 198 s.
The cause of the break is not in clone evidence (NIC) and is not
inferred here.

## Findings

1. **Squash equivalence is clean and single-file.** Commit
   `44d01fa0a3cb` (2026-12-12T02:10:22Z, tier M) resolves, is an
   ancestor of HEAD `a6c08562fa2b` (2026-12-12), names seat git34 +
   the subject row id, adds only `studies/git34-drain20-landing-1212.md`
   (339 insertions), and that file at HEAD is identical to the commit
   (diff 0 lines). No wrong-SHA or extra-file land hides in this row.
2. **READY->LANDED latency is uncomputable, and first-try is
   unproven.** The READY second/sha (evidence row 3) and any FIX
   (row 4) are NIC in this clone. The 198 s commit->hub lag measures
   land-to-note-sweep, never READY-to-land; printing it as a READY
   wait would be the invented-timestamp failure. The brief states FIX
   rounds outright for git14 and git41; its silence for git34 is a
   tier-B negative, not a first-try PASS.
3. **Hub order = git order, 276/276, at fuller enumeration than any
   predecessor wave.** 24 of 25 git rows carry brief hub seconds
   (previous waves: 17 stated in the subject study's wave); order
   agrees on every pair. Order may be compared across clocks; spacing
   may not — hub gaps (median 2 s) are sweep spacing.
4. **One lag number for this wave would mislead.** Lags step from
   209-212 s to 197-200 s across the single 17 s git gap between
   git44 and git18 (2026-12-12, tier M gap, tier B lags). The subject
   study's previous wave had one near-constant band (154-160 s,
   2026-12-12); this wave has two. Wave audits must report the break,
   not average over it.
5. **The gate legs are still the missing evidence.** For this row the
   lander-mirror proof set (READY sha-match, SEEN in window, no later
   FIX; `superleader/land_gate.py:110-159`, 2026-12-09) survives in
   clone only as PASS-ID on the landed commit plus tier-B flip
   second. Nothing in the wave's git history can upgrade rows 2-4.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha, second), SEEN second, FIX-check result —
   into the wave audit before the burst branch dies. This row proves
   the cost again on 2026-12-12: READY->LANDED latency and first-try
   status are NIC forever from clone evidence.
2. **Publish every wave audit on both clocks with lag bands and
   breaks named, never one blended lag.** This wave: git span 69 s
   with a 17 s break, hub span 58 s, lag bands 209-212 s then
   197-200 s. A single mean lag would hide the break that is the
   wave's only timing surprise.
3. **Grade identity separately from gate legs, always.** Squash
   equivalence = resolve + ancestor + single-file diff + HEAD-identity
   (this row: PASS-ID, 2026-12-12). Gate legs stay B/NIC. Never merge
   them into one "verified" total — the discipline the subject study
   (2026-12-12) and its twin (2026-12-12) both enforce.
4. **Enumerate the whole wave before ranking hub positions.** This
   brief enumerates 24/25 seconds (2026-12-12, tier B); git2's plan
   row at git position 3 has no hub second stated. Until it does,
   write "22/24 enumerated" for the subject, never "22nd of 25".
5. **Read the 17 s break from the lander log, not from clocks.** The
   break sits between git44 and git18 on the git clock only
   (2026-12-12, tier M); whether it was a pause, a batch boundary, or
   a slow squash is NIC here. Assign it a log line at land time or
   leave it named-but-unexplained, as here.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_26121202243029339f, fill24 git34 allocation (hub tier B: wave 2026-12-12T02:12:49Z-02:13:47Z, subject LANDED 2026-12-12T02:13:40Z, 24 enumerated seconds, leader probe 2026-12-12T02:24:04Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git34-drain20-landing-1212.md` (subject study: two-clocks method, previous wave 136/136, lags 154-160 s, NIC hub legs) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git37-wave25-landing-1212.md` (twin grading: M/B/NIC legs, enumerated-subset positions) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/wave25-audit-complete-1210.md` (pair-by-row-id rule, strict-leg honesty) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` (`decide()` proof set lines 110-159; FIX hold 134-137; sha hold 139-143) | 2026-12-09 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub times are sweep notes, not land times) | 2026-12-11 | method (within 2y) |
| S7 | `studies/git8-lander-queue-fairness-1210.md` (queue mechanism, stamp `enqueued_at`) | 2026-12-10 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |
| S9 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject commit `44d01fa0a3cb` resolve/ancestor/parent/files/HEAD-identity; 25-commit wave spans, gaps, lags, concordance) | 2026-12-12 | tool, measured (within 60d) |

9 dated sources; tool sources S1-S5, S8-S9 are within 60 days of
2026-12-12, method sources S6-S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above; nothing hub-side
was re-measured in this clone, and no number above rests on an
invented timestamp.

## Honest negatives

- READY second/branch/sha, SEEN second, and any FIX note for the
  subject row are not in this clone; READY->LANDED latency and
  first-try status are therefore unknown, not zero and not PASS.
- The hub LANDED second for the 25th git row (git2 plan commit
  `fcef317fe36b`) is not enumerated in this brief; full-wave hub rank
  of every row is bounded by the window, never assigned.
- The cause of the 17 s git break between git44 and git18 is NIC;
  only its position and size are measured.
- Hub times are tier B throughout: the board itself was not readable
  here (`.superleader/` is gitignored), so a brief transcription error
  would move lags but not the git-side chain, squash equivalence, or
  the 276/276 order result, which is robust to any uniform hub shift.
- Row filing time is decoded from the row-id prefix, not a board
  field read back here.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git34-wave25-landing-1212.md`
exits 0; `git status` shows only this file added by this row.
