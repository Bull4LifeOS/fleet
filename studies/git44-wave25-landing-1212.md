# Wave-25 landing at 02:13:14Z: git44 fill12cohort row — two lag bands split by a 17 s committer pause

Slug: `git44-wave25-landing-1212` · Date: 2026-12-12 · Seat: git44 · Row: t_261212022443c31075 · Subject row: t_2612120133301df703

FILES: studies/git44-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the just-landed row (git44, `git44-fill12cohort-landing-1212`,
  t_2612120133301df703, brief-stated landed 2026-12-12T02:13:14Z): audit its
  note chain (claim/SEEN -> READY -> LANDED), READY->LANDED latency, first-try
  or FIX-rounds, and squash equivalence of the landed sha. Deliverable: this
  one file — evidence table with timestamps, >=5 dated sources, ranked
  conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) already
  settled the two-clock method and the 01:27 wave's 154-160 s lag band;
  `studies/git37-wave25-landing-1212.md` (2026-12-12) settled the M/B/NIC
  grading for a wave25 subject; `superleader/land_gate.py` (2026-12-09) is
  the in-tree rule a lander mirrors. This study adds only the subject row's
  own landing replay: its position in the 02:09-02:13 wave, the lag-band
  split at the one 17 s committer gap, and the second-cohort test of the
  predecessor's "two cohorts minimum" caveat. No `burst_lander`
  implementation exists in this clone, so hub seconds stay tier B.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `c4e817eaac4819ffc38086eaedc091a8e8b241ac` resolves, is an ancestor of
  HEAD, names seat git44 + the subject row id in its subject, and adds
  exactly the subject study file (1 file, 366 insertions). Git wave: 25
  commits 2026-12-12T02:09:18Z-02:10:27Z (69 s, M). Brief-stated (tier B,
  hub): 25 flips in 2026-12-12T02:12:49Z-02:13:47Z and the subject's LANDED
  second 2026-12-12T02:13:14Z. No board DB in clone, so per-note
  READY / SEEN / FIX seconds for the subject row are absent unless git
  verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2); (2) replay the
  subject commit and the 25-commit wave in git (resolve, ancestor, subject,
  files, committer UTC converted from -05:00); (3) read `land_gate.decide()`
  as the lander-mirror proof set and grade each leg M (git/code) vs B (hub
  brief) vs NOT-IN-CLONE; (4) tabulate the subject's position and lag among
  the 24 brief-enumerated hub flips, naming the 25th wave member (git2 plan,
  hub second n/p); (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  freshness check exits 0 at reference 2026-12-12; `git status` shows only
  this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is untouched, and is excluded from
  the commit); full suite green via `python3 -m pytest -q`.

## Question

What proof could the lander have seen before flipping the subject row at the
brief-stated second 2026-12-12T02:13:14Z, and what does this second landing
of seat git44 prove that the first (01:27:40Z, the subject study's own
subject) did not? This study answers from the gate the lander mirrors plus
the landed commit itself, and says plainly which legs no clone evidence can
supply after the fact.

Freeze times, stated once: git wave window 2026-12-12T02:09:18Z-02:10:27Z
(69 s, tier M); hub flip window 2026-12-12T02:12:49Z-02:13:47Z (58 s,
brief-stated, tier B); subject git committer stamp 2026-12-12T02:09:42Z
(tier M, converted from 2026-12-11T21:09:42-05:00); brief leader probe
2026-12-12T02:24:04Z (tier B); this replay at HEAD `a6c08562` on 2026-12-12.
Brief census at its freeze (tier B, quoted not re-measured): 30 READY rows
awaited verdicts and 7 HELP-blocked rows stayed blocked.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) | The subject row's own content: predecessor subject at 01:27:40Z, 17/17 order agreement, lags 154-160 s, and "two cohorts minimum before any band is promoted to a rule" | It grades the predecessor landing, not its own (2026-12-12T02:13:14Z); this study is that second cohort |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | M/B/NIC grading, gate-leg reconstruction, pair-by-row-id rule for a wave25 subject | Different subject row and wave (01:27); no lag-band split, because that wave had no committer pause |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_fill12_cohort_completion_1210.py` (2026-12-11) | Row-id `YYMMDDHHMMSS` filed clock; <=120 s committer-cluster break | Filed instant used here; cluster = 25 commits, next commit 825 s later (M) |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed (row-id clock `261212013330`) | 2026-12-12T01:33:30Z | D (encoding) | A claim existed by this instant at the latest | Board-visibility time or claim author |
| 2 | Landed commit exists: `c4e817eaac48`, subject names git44 + t_2612120133301df703, 1 file (`studies/git44-fill12cohort-landing-1212.md`, 366 insertions) | committer 2026-12-12T02:09:42Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 3 | Landed commit is ancestor of HEAD `a6c08562fa2b` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 6) |
| 4 | READY note (`READY <branch> <sha>`) naming this commit | second and sha not in clone; the landed file's own READY line is the placeholder form (`studies/git44-fill12cohort-landing-1212.md:366`) | NIC (form: M, `land_gate.py:45-47`) | Nothing alone — it is a required input shape, not evidence it occurred | Its occurrence, second, or sha; READY->LANDED latency is therefore n/p, refused not estimated |
| 5 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T02:13:14Z | B | Position in the wave (table below); commit->hub lag 212 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05) / first-try vs FIX-rounds | no FIX second in clone; the fill24 brief annotates only git14 and git41 as ROUND-2 FIX recoveries, not git44 | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | Consistency with a first-try landing at the brief freeze | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Squash equivalence (READY sha vs landed sha) | branch `burst/t_2612120133301df703` absent from all refs (measured 2026-12-12); landed sha `c4e817eaac48` | M (absence + identity) / NIC (READY sha) | PASS-ID only: same seat, slug, row id, exact allocated file | Exact >=7-char sha-prefix match (`land_gate.py:84-85,142-143`) — the READY sha died with the branch |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4, 5, 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. Intervals (derived):
filed->commit 2172 s, commit->hub 212 s, filed->hub 2384 s.

## Wave position — 24 enumerated hub flips, 25 git commits

All hub seconds tier B (brief, 2026-12-12); commits, committer stamps and
lags computed 2026-12-12 from `git log` (tier M/D). Git position counts all
25 commits; hub position counts the 24 enumerated flips. The 25th wave
member, git2's SL-PLAN commit `fcef317f` at git position 3
(2026-12-12T02:09:23Z), has no enumerated hub second in the brief, so hub
positions after it are stated as "of 24 enumerated", never "of 25".

| Git pos | Seat | Commit (M) | Committer UTC (M) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git42 | `fc96b6a1` | 2026-12-12T02:09:18Z | 2026-12-12T02:12:49Z | 211 |
| 2 | git14 | `22575e3c` | 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 |
| 3 | git2 (plan; hub n/p) | `fcef317f` | 2026-12-12T02:09:23Z | n/p | n/p |
| 4 | git47 | `8aa36102` | 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 |
| 5 | git37 | `2c669ccc` | 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 |
| 6 | git35 | `f3dae454` | 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 |
| 7 | git41 | `e6120e82` | 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 |
| 8 | git11 | `b7d848f9` | 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 |
| 9 | git48 | `d9d1d007` | 2026-12-12T02:09:35Z | 2026-12-12T02:13:07Z | 212 |
| 10 | git16 | `2b656b1f` | 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 |
| 11 | git33 | `756923c6` | 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 |
| 12 | **git44 (subject)** | **`c4e817ea`** | **2026-12-12T02:09:42Z** | **2026-12-12T02:13:14Z** | **212** |
| 13 | git18 | `b067e24b` | 2026-12-12T02:09:59Z | 2026-12-12T02:13:17Z | 198 |
| 14 | git45 | `9be0535e` | 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 |
| 15 | git17 | `a8935644` | 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 |
| 16 | git43 | `23f986fb` | 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 |
| 17 | git36 | `eaa42a58` | 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 |
| 18 | git46 | `8722803c` | 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 |
| 19 | git49 | `9b686e2a` | 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 |
| 20 | git20 | `9bea0b46` | 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 |
| 21 | git50 | `309d0ba6` | 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 |
| 22 | git7 | `fbebe4d7` | 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 |
| 23 | git34 | `44d01fa0` | 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 |
| 24 | git38 | `7fcf00f0` | 2026-12-12T02:10:24Z | 2026-12-12T02:13:42Z | 198 |
| 25 | git32 | `02e686eb` | 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z | 200 |

Checks on this table (computed 2026-12-12): git order with git2 removed
equals hub order for 24/24 enumerated seats; hub gaps are 2-5 s (median 2 s,
23 gaps, sum 58 s = the brief span); committer gaps are 1-3 s except one
17 s gap between git44 (02:09:42Z) and git18 (02:09:59Z); the next commit
after the wave is 825 s later (2026-12-12T02:24:12Z), so the 25-commit
cluster is clean. Lags form two bands split exactly at that pause:
positions 1-12 run 209-212 s, positions 13-25 run 197-200 s. The subject
sits at the top of the first band (212 s, tied with git16/git33/git48), the
last commit before the pause, at git position 12 of 25 and hub position
11 of 24 enumerated.

## Findings

1. **The subject landed first-try as far as any clone evidence can say —
   and no further.** No FIX is stated for t_2612120133301df703 in the
   fill24 brief (only git14/git41 carry ROUND-2 FIX annotations) and no FIX
   note exists in clone (tier B negative + NIC). Verdict: consistent with
   first-try, printed as such, never as a FIX-check PASS.
2. **Two lag bands, split by one committer pause.** Lags are 209-212 s
   before the 17 s gap and 197-200 s after it (D on M+B). The hub cadence
   did not pause (gap git44->git18 is 3 s on the hub clock), so the 17 s
   committer pause compressed into a 14 s lag drop (212 -> 198). A single
   wave lag band would have misreported every second-batch row by ~14 s.
3. **The second cohort refutes promoting the first cohort's band.** The
   predecessor wave (01:27, S1) ran 154-160 s with no pause; this wave runs
   197-212 s overall. The band moved +43 s at the floor and widened from
   6 s to 15 s range. S1's caveat ("two cohorts minimum before any band is
   promoted") is now testable — and the test result is that lag is a
   per-wave, per-batch quantity, not a lander constant.
4. **Order survived the pause; identity is the only squash proof left.**
   Git order (minus the unenumerated git2) equals hub order 24/24 despite
   the pause, so the lander flips in commit order. But the subject branch
   is gone and its READY sha survives only as a placeholder
   (`studies/git44-fill12cohort-landing-1212.md:366`), so squash
   equivalence is PASS-ID (seat + slug + row id + exact file), never
   sha-prefix equality.
5. **Three denominators again, now 25/24/1.** Wave = 25 git commits (M) =
   25 brief flips (B); enumerated hub seconds = 24 (B); the unenumerated
   member is git2's plan commit at git position 3 (M). "11 of 24
   enumerated" (hub) and "12 of 25" (git) are both true for the subject;
   either quoted bare under the other's name is wrong by one.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha), SEEN second, FIX-check result, branch head sha —
   before the burst branch dies. This wave proves the cost again: for the
   subject row on 2026-12-12 the READY sha, SEEN second and FIX check are
   NIC forever from clone evidence, and only the landed commit survives.
2. **Report lag per sub-batch, split at committer gaps > 5 s.** Here the
   split is 209-212 s / 197-200 s at the 17 s pause (2026-12-12, D). A wave
   with a pause has two lags; quoting one band (197-212 s) hides the
   mechanism and misprices the second batch.
3. **Never promote a lag band across waves.** Wave 1 (2026-12-12T01:27Z)
   ran 154-160 s; wave 2 (2026-12-12T02:13Z) ran 197-212 s. Two cohorts now
   exist, and they disagree — so the band is measured per wave, per batch,
   or not quoted.
4. **Enumerate every wave member's hub second, studies and plans alike.**
   The one unenumerated member (git2 plan, git position 3, 2026-12-12)
   forces every hub position to be stated "of 24 enumerated" instead of
   "of 25". One more published second closes it.
5. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Here:
   PASS-ID, gate legs reconstructed, strict leg unverifiable. Never merge
   them into one "verified".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git44-fill12cohort-landing-1212.md` (subject's own landed study: predecessor subject, 154-160 s band, two-cohort caveat, READY placeholder at line 366) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git37-wave25-landing-1212.md` (M/B/NIC grading, gate-leg reconstruction, pair-by-row-id rule) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 45-47, 84-85, 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S5 | `tests/test_fill12_cohort_completion_1210.py` (row-id filed clock, <=120 s cluster break, line 141) | 2026-12-11 | tool (within 60d) |
| S6 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (wave of 25 commits, subject commit `c4e817eaac48` resolve/ancestor/subject/files, branch absence, UTC conversions, order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for row t_261212022443c31075 (hub tier B: 58 s flip window 2026-12-12T02:12:49Z-02:13:47Z, 24 enumerated LANDED seconds incl. subject 02:13:14Z, leader probe 2026-12-12T02:24:04Z, ROUND-2 annotations for git14/git41 only) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S3, S5-S8 are within 60 days of 2026-12-12,
method source S4 within 2 years. Hub note seconds (READY/SEEN/FIX) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this clone,
and no number above rests on an invented timestamp.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one second,
  the committer column (25/25 at 2026-12-12T02:10:27Z, M) keeps completion
  standing; that row's lag and the order claim would need restating.
- git2's hub second (git position 3) and the subject's READY/SEEN/FIX note
  chain are n/p in this clone — refused above, never estimated. Filed
  instant uses the row-id issuer clock, not board-visibility time.
- One wave's two bands are one observation: whether the 17 s pause was a
  lander batch boundary or a push hiccup cannot be told from git/hub
  stamps alone (2026-12-12); the lag split is reported either way.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git44-wave25-landing-1212.md --today 2026-12-12` must exit 0;
`git status` shows only this file added by this row.

## READY line

DONE WHEN: evidence table (subject chain with tiers + 24-row wave table
with timestamps and stated freezes), >=5 dated sources, ranked conclusion
(first = do first), git status shows only this studies file added by this
row, suite green.
READY burst/t_261212022443c31075 <sha in row READY note>
