# Middle of the 25-wave: git32 wave25-study row — blob-proven landing at position 14/25, READY leg still not in clone

Slug: `git32-wave29-landing-1212` · Date: 2026-12-12 · Seat: git32 · Row (this study): t_261212034058a4668c · Subject row: t_261212022427e95c06

FILES: studies/git32-wave29-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Fill24b git32 allocation: the subject row t_261212022427e95c06
  (subject study `studies/git32-wave25-landing-1212.md`, [fill24]) done
  2026-12-12T03:29:23Z in the burst_lander wave 2026-12-12T03:28:45Z-03:29:55Z
  (25 rows landed 2026-12-12 per the brief; leader probe 2026-12-12T03:40:27Z
  OPEN=0 per the twenty-four allocated seats). Deliverable: this one file —
  the subject row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at) with timestamps, READY->LANDED latency graded honestly, first-try
  vs FIX rounds, >=5 dated sources, ranked conclusion (first = do first).
  Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git32-wave25-landing-1212.md` (2026-12-12) already tables the
  prior wave and the row-id decode rule; `studies/git8-wave27-landing-1212.md`
  (2026-12-12) settles the distinction-table and stage-duration forms;
  `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors. This
  study adds only the subject row's reconstruction on a later HEAD:
  blob-level squash equivalence, the full 25-position git table against the
  brief's 24 hub seconds, and the tapered-lag split. No `burst_lander` code
  or board DB is in this clone, so hub seconds stay tier B and are never
  upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject commit
  `6533d20d71a4ea223bc5d02b6c5145e88cc23cf8` resolves, is an ancestor of HEAD,
  names seat git32 + subject row id in its subject, and adds exactly
  `studies/git32-wave25-landing-1212.md` (1 file, 239 insertions); that
  file's blob at HEAD is the identical blob
  `e0a1827fcd6788f0938561d39b94241ceae1adea`. Brief-stated (tier B, hub): wave
  window 2026-12-12T03:28:45Z-03:29:55Z (70 s), subject LANDED
  2026-12-12T03:29:23Z, leader probe 2026-12-12T03:40:27Z with OPEN=0 for the
  twenty-four allocated seats. No board DB in clone (`.gitignore` excludes
  `.superleader/`), so claim/SEEN/READY/FIX seconds for the subject row are
  absent unless git verifies them — they do not.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; absent before this write, and
  `git log --all --oneline -- studies/git32-wave29-landing-1212.md` empty);
  (2) replay the subject commit and the whole 25-commit git block in git
  (resolve, ancestor, subject, files, blob equality, committer UTC converted
  from -05:00); (3) grade each chain leg M (git/code) vs B (hub brief) vs NIC
  (not in clone), reading `land_gate.decide()` as the lander-mirror proof set;
  (4) tabulate all 25 git positions against the 24 brief-stated hub seconds
  and compute order concordance, lags, and creation/seat rank correlations;
  (5) ranked conclusion, then brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave29-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  >=5 dated in-threshold sources under `## Sources`; ranked conclusion with
  first = do first; `git status` shows only this studies file added by this
  row (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

`tools/test_study_door.py` does not exist in this checkout (`tools/` holds
only `study_freshness_check.py`), so this in-file STUDY note is the FIRST-GO
record, following the predecessor practice
(`studies/git32-wave25-landing-1212.md:7-54`, 2026-12-12).

## Question

The brief states the subject row flipped at 2026-12-12T03:29:23Z, mid-wave.
What can a clone verify about that claim — the landed sha, squash
equivalence, the READY->LANDED interval, and whether this row needed FIX
rounds — and which legs stay unverifiable no matter how carefully the git
history is replayed?

Freeze times, stated once: git wave window 2026-12-12T03:24:53Z-03:26:33Z
(100 s, tier M, converted from -05:00 stamps); hub flip window
2026-12-12T03:28:45Z-03:29:55Z (70 s, brief-stated, tier B); subject git
committer stamp 2026-12-12T03:25:35Z (tier M); leader probe
2026-12-12T03:40:27Z (tier B, OPEN=0 per allocated seat); this replay at HEAD
`a6574fd0` on 2026-12-12, freeze 2026-12-12T03:57:05Z.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git32-wave25-landing-1212.md` (git32, 2026-12-12) | The subject study itself: the *previous* wave's order recompute, row-id creation decode (`t_YYMMDDHHMMSS...`), two-clocks rule, READY n=0 there | It audits the *previous* wave; it cannot audit its own landing (this wave, position 14/25) |
| `studies/git8-wave27-landing-1212.md` (git8, 2026-12-12) | Fill20 canonical form: provenance key, stage durations, distinction table for successive rows from one seat | Template reused; subject, wave, and positions here are this row's |
| `studies/git32-drain18-landing-1212.md` (git32, 2026-12-12) | Subject-of-subject study (row t_26121201331887afee, landed 2026-12-12 in the wave before last); two-clocks rule origin | Supplies the third row of the distinction table below; its landing is not this study's subject |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git32 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_26121201331887afee (subject-of-subject) | 2026-12-12T01:33:18Z | `studies/git32-drain18-landing-1212.md` | `02e686ebcb7e` 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z (last flip of prior wave) |
| **t_261212022427e95c06 (subject of this study)** | **2026-12-12T02:24:27Z** | **`studies/git32-wave25-landing-1212.md`** | **`6533d20d71a4` 2026-12-12T03:25:35Z** | **2026-12-12T03:29:23Z (pos 14/24 allocated, tier B)** |
| t_261212034058a4668c (this fill24b row) | 2026-12-12T03:40:58Z | `studies/git32-wave29-landing-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 51-77 minutes; the subject
row's own file is the audit of the first row, not of itself.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone. Creation instants
decoded from row-id prefix are M-derived (decode rule: subject study,
2026-12-12).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed (id prefix `t_261212022427...`) | 2026-12-12T02:24:27Z | M-derived | A filing instant consistent with the decode rule used by every predecessor study | A claim/SEEN note second — claim time is not filing time |
| 2 | Claim / SEEN note | second not in clone | NIC (rule form: M, `land_gate.py:51,145-147`) | Nothing alone in clone | That a checker saw the work before READY |
| 3 | READY note (`READY <branch> <sha>`) at/by/sha | second, author, and sha not in clone; no `burst/t_261212022427e95c06` ref in this clone | NIC (form: M, `land_gate.py:45-47,62-67`) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence, second, or sha; only row 4 corroborates that *some* sha matched |
| 4 | Landed commit `6533d20d71a4ea223bc5d02b6c5145e88cc23cf8`, subject names git32 + t_261212022427e95c06, parent `6bbca5e290f1` (git33, pos 13), 1 file (`studies/git32-wave25-landing-1212.md`, 239 insertions) | committer 2026-12-12T03:25:35Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; `git log --all --grep=<row>` returns exactly this one commit; path history for that file is this single commit | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence of the landed sha | blob `e0a1827fcd6788f0938561d39b94241ceae1adea` at `6533d20d` == blob at HEAD `a6574fd0`; `6533d20d` is an ancestor of HEAD | M | The lander's sha (brief: LANDED note sha) names content byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T03:29:23Z | B | Position 14 in both clocks (table below); apparent git->hub lag vs row 4 is 228 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone; brief names no FIX for this row | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | A hold condition that did not fire *as far as the landed history shows*: exactly one landed commit for the row and its file | A per-row first-try pass: a FIX round before the landed READY would leave no git trace, so "no FIX stated" is a tier-B negative, never printed as PASS. Contrast same-wave cohorts whose round-2 FIX recoveries the briefs state explicitly (tier B) |
| 8 | READY->LANDED latency | READY second NIC (row 3) | NIC | — | Any number. The 228 s git->hub lag (row 6) is a different interval on a different clock and must not be relabelled as READY latency |

Derived intervals that *are* licensed (tiers labelled): filed->git
3668 s (M-derived), filed->hub 3896 s (M+B-derived), git->hub 228 s (M+B),
hub->probe 664 s (B+B), probe->this-row-filed 31 s (B+M-derived: current row
filed 2026-12-12T03:40:58Z). Read strictly: rows 4-5 are PASS-ID for the
subject, stronger than the subject-line checks predecessors had to settle
for, because the blob — not the message — matches HEAD. Rows 2, 3, 7, 8 are
the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 6 is the only landing-second evidence and it is tier B.

## Wave table — all 25 git positions vs the 24 brief-stated hub seconds

Git side tier M (this clone, HEAD `a6574fd0`); hub side tier B (brief
allocation, 2026-12-12). Lag = hub - git, derived across tiers. The 25th git
commit (git6, position 25) has no hub second in the allocation — git6 is not
one of the twenty-four zeroed seats this fill replaces — so its lag is never
assigned, only bounded below by its neighbours (>198 s if its hub flip
followed position 24's).

| Pos (git) | Seat | Commit | Git (M) | Hub LANDED (B) | Git->hub lag (derived) |
|---|---|---|---|---|---|
| 1 | git36 | `6fcf5e0cd363` | 2026-12-12T03:24:53Z | 2026-12-12T03:28:45Z | 232 s |
| 2 | git13 | `5ce4a3824090` | 2026-12-12T03:24:56Z | 2026-12-12T03:28:48Z | 232 s |
| 3 | git26 | `08cce03e60e8` | 2026-12-12T03:24:58Z | 2026-12-12T03:28:51Z | 233 s |
| 4 | git49 | `dbba457a8ec4` | 2026-12-12T03:25:01Z | 2026-12-12T03:28:54Z | 233 s |
| 5 | git39 | `a7e3029178fb` | 2026-12-12T03:25:04Z | 2026-12-12T03:28:57Z | 233 s |
| 6 | git23 | `4f03f7afc487` | 2026-12-12T03:25:07Z | 2026-12-12T03:28:59Z | 232 s |
| 7 | git1 | `07ef445c81d1` | 2026-12-12T03:25:09Z | 2026-12-12T03:29:02Z | 233 s |
| 8 | git37 | `278dd3beee3b` | 2026-12-12T03:25:12Z | 2026-12-12T03:29:05Z | 233 s |
| 9 | git35 | `c262a9678553` | 2026-12-12T03:25:15Z | 2026-12-12T03:29:08Z | 233 s |
| 10 | git38 | `246c51c1e438` | 2026-12-12T03:25:18Z | 2026-12-12T03:29:11Z | 233 s |
| 11 | git34 | `38ed789cd8de` | 2026-12-12T03:25:21Z | 2026-12-12T03:29:14Z | 233 s |
| 12 | git46 | `d05d9b962aa2` | 2026-12-12T03:25:25Z | 2026-12-12T03:29:17Z | 232 s |
| 13 | git33 | `6bbca5e290f1` | 2026-12-12T03:25:31Z | 2026-12-12T03:29:20Z | 229 s |
| 14 | **git32 (subject)** | **`6533d20d71a4`** | **2026-12-12T03:25:35Z** | **2026-12-12T03:29:23Z** | **228 s** |
| 15 | git43 | `a60d7a449f85` | 2026-12-12T03:25:38Z | 2026-12-12T03:29:26Z | 228 s |
| 16 | git27 | `e746074c75f1` | 2026-12-12T03:25:41Z | 2026-12-12T03:29:29Z | 228 s |
| 17 | git28 | `8658839faede` | 2026-12-12T03:25:45Z | 2026-12-12T03:29:32Z | 227 s |
| 18 | git21 | `eb0cfe72c4d3` | 2026-12-12T03:25:48Z | 2026-12-12T03:29:35Z | 227 s |
| 19 | git30 | `59dfaf829be3` | 2026-12-12T03:25:54Z | 2026-12-12T03:29:38Z | 224 s |
| 20 | git40 | `59c38b0edfe7` | 2026-12-12T03:26:00Z | 2026-12-12T03:29:41Z | 221 s |
| 21 | git50 | `3f1d0c0777b8` | 2026-12-12T03:26:11Z | 2026-12-12T03:29:44Z | 213 s |
| 22 | git25 | `5cb792f6e077` | 2026-12-12T03:26:15Z | 2026-12-12T03:29:46Z | 211 s |
| 23 | git22 | `55e7985bc014` | 2026-12-12T03:26:27Z | 2026-12-12T03:29:49Z | 202 s |
| 24 | git24 | `1a1c07f407ac` | 2026-12-12T03:26:31Z | 2026-12-12T03:29:51Z | 200 s |
| 25 | git6 | `8818f13a4127` | 2026-12-12T03:26:33Z | not in allocation | — (>198 s bound only) |

Computed 2026-12-12 from the table above: git span 100 s (gaps 2-4 s, except
three 6 s gaps and 11 s before pos 21 / 12 s before pos 23); hub span for the
24 allocated rows 70 s (gaps uniformly 2-3 s); lags n=24 range 200-233 s,
median 230.5 s, mean 226.2 s. Hub order == git order on all 24 allocated rows
(276/276 concordant pairs, Kendall tau +1.000, n=24; bare-year method,
subject study 2026-12-12). Secondary rank checks, same n-convention: seat
number vs git position tau -0.101 (n=24 allocated) / -0.167 (n=25); row-creation
(id-prefix decode) vs git position tau +0.138 (n=24) / +0.207 (n=25) — weak,
and sign-unstable against predecessor waves, so neither is a landing-order
rule. The brief's boundary claims check out as stated at tier B: git36 first
flip 2026-12-12T03:28:45Z and git24 last of the allocated twenty-four at
2026-12-12T03:29:51Z, with git6 measurably last in git but outside the
allocation. Pre-wave quiet: previous commit `355727ad1f54` at
2026-12-12T03:11:07Z, 826 s before the block's first commit (tier M).

## Stage durations (computed 2026-12-12, stdlib `datetime` from rows 1/4/6)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 2026-12-12T02:24:27Z -> 03:25:35Z | **3668 s = 61m08s** (94.2% of filed->LANDED) | M-derived -> M |
| commit -> LANDED note | 03:25:35Z -> 03:29:23Z | **228 s = 3m48s** (5.8%) | M -> B |
| **filed -> LANDED (total)** | 02:24:27Z -> 03:29:23Z | **3896 s = 64m56s** | M-derived -> B |
| filed -> claim | inside [filed, commit] | bracket 0-3668 s | rows 1-2 |
| READY -> LANDED | READY instant NIC (row 3); READY follows filing, precedes LANDED | bracket 0-3896 s; **not** the 228 s leg above | rows 1/3/6 |
| LANDED -> zero-seat probe | 03:29:23Z -> 03:40:27Z | 664 s = 11m04s | B -> B |
| LANDED -> refill row filed | 03:29:23Z -> 03:40:58Z | 695 s | B -> M-derived |

## Findings

1. **A mid-wave landing is byte-proven at exactly one leg, and it is the
   leg that matters most.** Blob equality (row 5) upgrades the usual
   subject-line identity check: `6533d20d` is not merely *named* like the
   subject file, its tree entry is byte-identical to HEAD's. Squash
   equivalence is verified without trusting the lander's note text at all.
2. **READY->LANDED latency for this row is unknowable from the clone, and
   the tempting substitute is wrong.** No READY second exists in git
   (rows 3/8). The 228 s figure is git-commit->hub-note lag — two clocks,
   two events — and printing it as "READY latency" would invent the very
   timestamp the brief asks to audit. Filed->git 3668 s and filed->hub
   3896 s are the outer bounds the clone can honestly state.
3. **First-try vs FIX rounds: NIC, with a bounded negative.** Exactly one
   landed commit touches the subject row and its file (row 4), so no
   *landed* rework exists. A pre-READY FIX round would be invisible here.
   The correct sentence is "no FIX round is stated or landed", never
   "landed first try".
4. **The wave's lag is a taper, not a constant — and the median hides it.**
   Positions 1-12 lag a tight 232-233 s; positions 13-18 taper 229->227 s;
   positions 19-24 fall 224->200 s as git gaps widen (6 s, then 11 s and
   12 s) while hub gaps stay uniformly 2-3 s. One median (230.5 s) describes
   only the first segment; the segment split is the finding. The subject at
   position 14 (228 s) sits in the middle segment, 4-5 s below the head
   cluster — a clock-pacing artefact, not a seat-speed signal.
5. **Order is preserved, spacing is not evidence.** Hub order equals git
   order on 276/276 pairs (n=24), yet hub gaps (2-3 s) do not track git gaps
   (2-12 s): the 12 s git pause before git22 compresses to a 3 s hub gap.
   Pair by row id, rank by position, and never derive identity from
   proximity — the predecessor rule (2026-12-12) survives its fourth wave
   unchanged.
6. **Neither seat nor creation predicts position in this wave.** Seat tau
   -0.101 (n=24) / -0.167 (n=25) is noise; creation tau +0.138/+0.207 is
   weak and sign-unstable across waves (predecessors flipped sign,
   2026-12-12). The subject is itself a counterexample to FIFO: filed
   2026-12-12T02:24:27Z, among the earliest filings of the cohort, it lands
   14th — behind rows filed minutes later.
7. **The 7 READY rows at freeze are a separate, next block — corroborated
   in git, distinct from this wave.** The brief states 7 READY rows
   (git2/git3/git4/git5/git7/git8/git29) still awaited verdicts at its
   freeze (tier B). In git they land as a 7-commit block
   2026-12-12T03:39:14Z-03:39:26Z (12 s span, tier M), 362 s after the
   supervisor FIX commit `405c3d3cb493` (2026-12-12T03:33:12Z, tier M) and
   819 s after the subject commit. Counting main commits
   2026-12-12T03:20Z-03:54Z reconciles exactly: 25 (this wave) + 1
   (supervisor FIX) + 7 (READY block) + 1 (Feed HEAD `a6574fd0`) = 34.
   None of those seven rows is the subject row; merging the blocks would
   corrupt both waves' censuses.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result — before the
   burst branch dies. Four waves now prove the cost: for the subject row
   the gate legs are NIC forever from clone evidence, and only the landed
   blob survives.
2. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `e0a1827fcd67`, 2026-12-12) is the strongest identity a clone can state;
   make it the standard landed-sha check.
3. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 200-233 s, tapered by segment) as READY->LANDED time.
4. **Report wave lags per segment, not as one median.** Split at internal
   git gaps >5 s (here: 232-233 s for positions 1-12, 227-229 s for 13-18,
   200-224 s for 19-24, 2026-12-12); a single median across the taper
   describes no actual row past position 12.
5. **Grade "first-try" claims as NIC unless a FIX ledger exists.** One
   landed commit proves no landed rework; it cannot prove no pre-READY FIX
   round. Print the bounded negative, never the PASS.
6. **Keep READY-block landings in their own census.** A block that lands
   minutes after a supervisor FIX (here 362 s later, 2026-12-12) is a
   different cohort from the wave before it; counting them together
   inflates wave size and corrupts every lag and tau computed from it.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_261212034058a4668c, fill24b git32 allocation (subject row t_261212022427e95c06 done 2026-12-12T03:29:23Z; wave 2026-12-12T03:28:45Z-03:29:55Z; 24 hub seconds; leader probe 2026-12-12T03:40:27Z; 7 READY rows git2/git3/git4/git5/git7/git8/git29) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (subject commit `6533d20d71a4` resolve/ancestor/blob/files; 25-commit block; supervisor FIX `405c3d3cb493`; 7-commit READY block; UTC conversions; lag/order/tau arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `studies/git32-wave25-landing-1212.md` (the subject study landed by this row; row-id decode rule; two-clocks rule; evidence-table form) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git8-wave27-landing-1212.md` (fill20 canonical form: provenance key, stage durations, distinction table, READY-bracket discipline) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git32-drain18-landing-1212.md` (subject-of-subject study, row t_26121201331887afee; landed in the prior wave) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 110-159) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement) | 2026-12-10 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp. Kendall tau is
cited by bare year only as proven math and is not counted as a dated source.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave29-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git32-wave29-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.
