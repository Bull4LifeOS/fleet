# Last flip of the 25-wave: git32 drain18 row — blob-proven landing, READY leg still not in clone

Slug: `git32-wave25-landing-1212` · Date: 2026-12-12 · Seat: git32 · Row: t_261212022427e95c06 · Subject row: t_26121201331887afee

FILES: studies/git32-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Fill24 git32 allocation: the subject row t_26121201331887afee
  (subject study `studies/git32-drain18-landing-1212.md`, [fill17]) landed
  2026-12-12T02:13:47Z, the last flip of the 25-row burst_lander wave
  2026-12-12T02:12:49Z-02:13:47Z that zeroed the seats. Deliverable: this one
  file — the subject row's note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at) with timestamps, READY->LANDED latency graded honestly,
  first-try vs FIX rounds, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git32-drain18-landing-1212.md` (2026-12-12) already tables the
  prior wave and the row-id decode rule; `studies/git37-wave25-landing-1212.md`
  (2026-12-12) settles the tiered evidence-table form; `superleader/land_gate.py`
  (2026-12-09) is the rule a lander mirrors. This study adds only the subject
  row's reconstruction on a later HEAD: blob-level squash equivalence, the
  full 25-position git table against the brief's 24 hub seconds, and the
  two-segment lag split. No `burst_lander` code or board DB is in this clone,
  so hub seconds stay tier B and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `02e686ebcb7e1ce6d9f493881179d268d92b121b` resolves, is an ancestor of HEAD,
  names seat git32 + subject row id in its subject, and adds exactly
  `studies/git32-drain18-landing-1212.md` (1 file, 372 insertions); that
  file's blob at HEAD is the identical blob `00c0747832309f8ef8f2fc95567c30a08d8b1101`.
  Brief-stated (tier B, hub): wave window 2026-12-12T02:12:49Z-02:13:47Z
  (58 s), subject LANDED 2026-12-12T02:13:47Z, leader probe 2026-12-12T02:24:04Z
  with OPEN=0 for the twenty-four allocated seats. No board DB in clone
  (`.gitignore` excludes `.superleader/`), so claim/SEEN/READY/FIX seconds
  for the subject row are absent unless git verifies them — they do not.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; absent before this write); (2) replay the subject
  commit and the whole 25-commit git block in git (resolve, ancestor,
  subject, files, blob equality, committer UTC converted from -05:00);
  (3) grade each chain leg M (git/code) vs B (hub brief) vs NIC (not in
  clone), reading `land_gate.decide()` as the lander-mirror proof set;
  (4) tabulate all 25 git positions against the 24 brief-stated hub seconds
  and compute order concordance, lags, and creation/seat rank correlations;
  (5) ranked conclusion, then brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  >=5 dated in-threshold sources under `## Sources`; ranked conclusion with
  first = do first; `git status` shows only this studies file added by this
  row (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The brief states the subject row flipped last, at 2026-12-12T02:13:47Z. What
can a clone verify about that claim — the landed sha, squash equivalence, the
READY->LANDED interval, and whether this row needed FIX rounds — and which
legs stay unverifiable no matter how carefully the git history is replayed?

Freeze times, stated once: git wave window 2026-12-12T02:09:18Z-02:10:27Z
(69 s, tier M, converted from -05:00 stamps); hub flip window
2026-12-12T02:12:49Z-02:13:47Z (58 s, brief-stated, tier B); subject git
committer stamp 2026-12-12T02:10:27Z (tier M); leader probe 2026-12-12T02:24:04Z
(tier B, OPEN=0 per allocated seat); this replay at HEAD `a6c08562` on
2026-12-12, freeze 2026-12-12T02:57:23Z.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git32-drain18-landing-1212.md` (git32, 2026-12-12) | The subject study itself: prior-wave order recompute, row-id creation decode (`t_YYMMDDHHMMSS...`), two-clocks rule, READY n=0 there | It audits the *previous* wave; it cannot audit its own landing (this wave, position 25/25) |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | Tiered evidence-table form; lander proof was READY+SEEN+no-FIX+sha-match, not "audit"; pair by row id only | Template reused; subject, wave, and positions here are this row's |
| `studies/git42-wave18proof-landing-1212.md` (git42, 2026-12-12) | First flip of this same 25-wave (position 1/25 git, 2026-12-12T02:12:49Z tier B): three-SHA table form | The opposite end of the same wave; this study supplies the last-flip end and the full-wave table |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code is in this clone, so its application here is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone. Creation instants
decoded from row-id prefix are M-derived (decode rule: subject study,
2026-12-12).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed (id prefix `t_261212013318...`) | 2026-12-12T01:33:18Z | M-derived | A filing instant consistent with the decode rule used by every predecessor study | A claim/SEEN note second — claim time is not filing time |
| 2 | Claim / SEEN note | second not in clone | NIC (rule form: M, `land_gate.py:51,145-147`) | Nothing alone in clone | That a checker saw the work before READY |
| 3 | READY note (`READY <branch> <sha>`) at/by/sha | second, author, and sha not in clone; burst ref for this row absent (404-class, verified by absence in local refs 2026-12-12) | NIC (form: M, `land_gate.py:45-47,62-67`) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence, second, or sha; only row 4 corroborates that *some* sha matched |
| 4 | Landed commit `02e686ebcb7e1ce6d9f493881179d268d92b121b`, subject names git32 + t_26121201331887afee, 1 file (`studies/git32-drain18-landing-1212.md`, 372 insertions) | committer 2026-12-12T02:10:27Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; path history for that file is this single commit | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence of the landed sha | blob `00c0747832309f8ef8f2fc95567c30a08d8b1101` at `02e686e` == blob at HEAD `a6c08562`; `02e686e` is an ancestor of HEAD | M | The lander's sha (brief: "LANDED shas are the lander's note text") names content byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T02:13:47Z | B | Last position in the wave (table below); apparent git->hub lag vs row 4 is 200 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | A hold condition that did not fire *as far as the landed history shows*: exactly one landed commit for the file | A per-row first-try pass: a FIX round before the landed READY would leave no git trace, so "no FIX stated" is a tier-B negative, never printed as PASS. Contrast same-wave git14/git41, whose round-2 FIX recoveries the brief states explicitly (tier B) |
| 8 | READY->LANDED latency | READY second NIC (row 3) | NIC | — | Any number. The 200 s git->hub lag (row 6) is a different interval on a different clock and must not be relabelled as READY latency |

Derived intervals that *are* licensed (tiers labelled): filed->git
2229 s (M-derived), filed->hub 2429 s (M+B-derived), git->hub 200 s (M+B).
Read strictly: rows 4-5 are PASS-ID for the subject, stronger than the
subject-line checks predecessors had to settle for, because the blob —
not the message — matches HEAD. Rows 2, 3, 7, 8 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 6 is the
only landing-second evidence and it is tier B.

## Wave table — all 25 git positions vs the 24 brief-stated hub seconds

Git side tier M (this clone, HEAD `a6c08562`); hub side tier B (brief
allocation, 2026-12-12). Lag = hub - git, derived across tiers. The 25th
git commit (git2, position 3) has no hub second in the allocation — git2 is
not one of the twenty-four zeroed seats this fill replaces — so its lag is
never assigned, only bounded by its neighbours.

| Pos (git) | Seat | Commit | Git (M) | Hub LANDED (B) | Git->hub lag (derived) |
|---|---|---|---|---|---|
| 1 | git42 | `fc96b6a1cf25` | 2026-12-12T02:09:18Z | 2026-12-12T02:12:49Z | 211 s |
| 2 | git14 | `22575e3c6fb1` | 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 s |
| 3 | git2 | `fcef317fe36b` | 2026-12-12T02:09:23Z | not in allocation | — |
| 4 | git47 | `8aa3610236b6` | 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 s |
| 5 | git37 | `2c669cccb9c8` | 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 s |
| 6 | git35 | `f3dae454da97` | 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 s |
| 7 | git41 | `e6120e826a01` | 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 s |
| 8 | git11 | `b7d848f963f5` | 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 s |
| 9 | git48 | `d9d1d007d869` | 2026-12-12T02:09:35Z | 2026-12-12T02:13:07Z | 212 s |
| 10 | git16 | `2b656b1f557e` | 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 s |
| 11 | git33 | `756923c60c3e` | 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 s |
| 12 | git44 | `c4e817eaac48` | 2026-12-12T02:09:42Z | 2026-12-12T02:13:14Z | 212 s |
| 13 | git18 | `b067e24b512f` | 2026-12-12T02:09:59Z | 2026-12-12T02:13:17Z | 198 s |
| 14 | git45 | `9be0535ec56a` | 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 s |
| 15 | git17 | `a8935644e53a` | 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 s |
| 16 | git43 | `23f986fb4e50` | 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 s |
| 17 | git36 | `eaa42a5802a5` | 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 s |
| 18 | git46 | `8722803c43eb` | 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 s |
| 19 | git49 | `9b686e2a19b7` | 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 s |
| 20 | git20 | `9bea0b464db5` | 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 s |
| 21 | git50 | `309d0ba673cb` | 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 s |
| 22 | git7 | `fbebe4d7db88` | 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 s |
| 23 | git34 | `44d01fa0a3cb` | 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 s |
| 24 | git38 | `7fcf00f04ae2` | 2026-12-12T02:10:24Z | 2026-12-12T02:13:42Z | 198 s |
| 25 | **git32 (subject)** | **`02e686ebcb7e`** | **2026-12-12T02:10:27Z** | **2026-12-12T02:13:47Z** | **200 s** |

Computed 2026-12-12 from the table above: git span 69 s (gaps 1-3 s except
one 17 s gap between positions 12 and 13); hub span for the 24 allocated
rows 58 s; lags n=24 range 197-212 s, median 199 s. Hub order == git order
on all 24 allocated rows (276/276 concordant pairs, Kendall tau +1.000,
n=24; bare-year method, subject study 2026-12-12). Secondary rank checks,
same n-convention: seat number vs git position tau +0.093 (n=25, no
signal); row-creation (id-prefix decode) vs git position tau +0.167
(n=25) / +0.254 (n=24 allocated) — weakly positive here, against the
predecessor waves where the same statistic flipped sign, so neither is a
landing-order rule. The brief's boundary claims check out as stated:
git42 first flip (tier B) and git32 last flip of the wave (tier B, and
measurably last in git).

## Findings

1. **The last flip is the best-proven landing in the wave, at exactly one
   leg.** Blob equality (row 5) upgrades the usual subject-line identity
   check: `02e686e` is not merely *named* like the subject file, its tree
   entry is byte-identical to HEAD's. Squash equivalence is verified
   without trusting the lander's note text at all.
2. **READY->LANDED latency for this row is unknowable from the clone, and
   the tempting substitute is wrong.** No READY second exists in git
   (row 3/8). The 200 s figure is git-commit->hub-note lag — two clocks,
   two events — and printing it as "READY latency" would invent the very
   timestamp the brief asks to audit. Filed->git 2229 s and filed->hub
   2429 s are the outer bounds the clone can honestly state.
3. **First-try vs FIX rounds: NIC, with a bounded negative.** Exactly one
   landed commit touches the subject file (row 4), so no *landed* rework
   exists. A pre-READY FIX round (as git14/git41 needed in this same wave,
   brief-stated 2026-12-12) would be invisible here. The correct sentence
   is "no FIX round is stated or landed", never "landed first try".
4. **The wave landed in two segments, and the lag cluster shows it.**
   Segment 1 (positions 1-12, git gaps 1-3 s) lags 209-212 s; a 17 s git
   pause; segment 2 (positions 13-25) lags 197-198 s — except the subject
   at 200 s, because its hub gap from git38 is 5 s (the largest allocated
   hub gap) against a 3 s git gap. One median (199 s) hides both segments;
   the segment split is the finding.
5. **Order is preserved, spacing is not evidence.** Hub order equals git
   order on 276/276 pairs (n=24), yet hub gaps (2-5 s) do not track git
   gaps (1-17 s): the 17 s git pause compresses to a 3 s hub gap. Pair by
   row id, rank by position, and never derive identity from proximity —
   the predecessor rule (2026-12-12) survives its third wave unchanged.
6. **Neither seat nor creation predicts position in this wave.** Seat tau
   +0.093 (n=25) is noise; creation tau +0.167/+0.254 is weak and
   sign-unstable across waves (predecessors: -0.733 in one cohort,
   +0.500 in another, 2026-12-12). The subject itself is the counterexample
   to FIFO and to LIFO: filed 2026-12-12T01:33:18Z, a mid-pack filing
   instant, it lands 25th — behind rows filed at 2026-12-12T01:50:41Z.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result — before the
   burst branch dies. This wave proves the cost a third time: for the
   last row of the wave the gate legs are NIC forever from clone evidence,
   and only the landed blob survives.
2. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `00c074783230`, 2026-12-12) is the strongest identity a clone can
   state; make it the standard landed-sha check.
3. **State READY latency only when a READY second exists; otherwise
   print filed->git and filed->hub bounds and label the leg NIC.**
   Never relabel git->hub lag (here 197-212 s, median 199 s) as
   READY->LANDED time.
4. **Report wave lags per segment, not as one median.** A >10 s internal
   git gap splits the sweep (here: 209-212 s before, 197-200 s after,
   2026-12-12); a single median across the join describes no actual row.
5. **Grade "first-try" claims as NIC unless a FIX ledger exists.** One
   landed commit proves no landed rework; it cannot prove no pre-READY
   FIX round (same-wave git14/git41 needed one, tier B, 2026-12-12).

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_261212022427e95c06, fill24 git32 allocation (subject row t_26121201331887afee done 2026-12-12T02:13:47Z; wave 2026-12-12T02:12:49Z-02:13:47Z; 24 hub seconds; leader probe 2026-12-12T02:24:04Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject commit `02e686ebcb7e` resolve/ancestor/blob/files; 25-commit block; UTC conversions; lag/order/tau arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `studies/git32-drain18-landing-1212.md` (the subject study landed by this row; row-id decode rule; two-clocks rule) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git37-wave25-landing-1212.md` (tiered evidence-table form; lander proof set; pair-by-row-id rule) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git42-wave18proof-landing-1212.md` (first flip of this wave, position 1/25; three-SHA form) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 110-159) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement) | 2026-12-10 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp. Kendall tau and
Spearman rho are cited by bare year only (1938 / 1904) as proven math and
are not counted as dated sources.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git32-wave25-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

