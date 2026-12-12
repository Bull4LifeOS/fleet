# Wave-32 landing at 04:27:14Z: git44 fill15 wave28-study row — order holds 22/22 paired, lag 156 s in a 149-161 s band (first flip 149 s, no outlier)

Slug: `git44-wave32-landing-1212` · Date: 2026-12-12 · Seat: git44 · Row: t_261212043114204955 · Subject row: t_26121203163756b585

FILES: studies/git44-wave32-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the just-landed row (git44, `git44-wave28-landing-1212`,
  t_26121203163756b585, brief-stated landed 2026-12-12T04:27:14Z): audit its
  note chain (claim/SEEN -> READY -> LANDED), READY->LANDED latency,
  first-try or FIX-rounds, and squash equivalence of the landed sha.
  Deliverable: this one file — evidence table with timestamps, >=5 dated
  sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git44-wave28-landing-1212.md` (git44, 2026-12-12) is both the
  subject work and the direct predecessor: it settled the M/B/NIC grading,
  the two-clock replay, and the ranked lessons (capture lander-visible
  proof at flip time; publish all hub seconds; never promote a lag band
  across waves) on the 03:14Z wave. `studies/git44-wave25-landing-1212.md`
  (git44, 2026-12-12) settled the 02:13Z wave and
  `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) the
  01:27Z cohort. This study adds only the subject row's own wave-32
  landing replay: its position among the 25 git commits of
  2026-12-12T04:24:18Z-04:25:00Z and the 25 hub flips of
  2026-12-12T04:26:47Z-04:27:41Z, and the fourth-cohort test of the
  predecessor caveats. No `burst_lander` implementation exists in this
  clone, so hub seconds stay tier B.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Subject commit
  `fad9ff4e5aefe79caf0fcb71540c397089133146` resolves, is an ancestor of
  HEAD, names seat git44 + the subject row id in its subject, and adds
  exactly the subject study file (1 file, 278 insertions). Git wave: 25
  commits 2026-12-12T04:24:18Z-04:25:00Z (42 s, M). Brief-stated (tier B,
  hub): 25 flips in 2026-12-12T04:26:47Z-04:27:41Z (54 s) and the
  subject's LANDED second 2026-12-12T04:27:14Z; 22 allocated seats'
  hub seconds are enumerated in the brief. No board DB in clone, so
  per-note READY / SEEN / FIX seconds for the subject row are absent
  unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2); (2) replay
  the subject commit and the 25-commit wave in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) read
  `land_gate.decide()` as the lander-mirror proof set and grade each leg
  M (git/code) vs B (hub brief) vs NOT-IN-CLONE; (4) tabulate the
  subject's position and lag against the 22 brief-enumerated hub flips,
  naming the 3 wave members whose hub seconds are not published;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave32-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  freshness check exits 0 at reference 2026-12-12; `git status` shows only
  this studies file added by this row; full suite green via
  `python3 -m pytest -q`. `tools/test_study_door.py` does not exist in
  this clone (`tools/` holds only `study_freshness_check.py`), so
  FIRST-GO is discharged by this note in the file, as in the landed
  predecessors; the door itself is never claimed to pass.

## Question

What proof could the lander have seen before flipping the subject row at
the brief-stated second 2026-12-12T04:27:14Z, and what does this fourth
landing of seat git44 (01:27:40Z cohort study, 02:13:14Z wave-25 study,
03:14:00Z wave-28 study, 04:27:14Z wave-32 study) prove that the third
did not? This study answers from the gate the lander mirrors plus the
landed commit itself, tests the predecessor's three caveats (never
promote a lag band across waves; state the first flip separately; do not
fit pause-split bands) on a fourth wave, and says plainly which legs no
clone evidence can supply after the fact.

Freeze times, stated once: git wave window 2026-12-12T04:24:18Z-04:25:00Z
(42 s, 25 commits, tier M); hub flip window
2026-12-12T04:26:47Z-04:27:41Z (54 s, 25 flips, tier B); subject git
committer stamp 2026-12-12T04:24:38Z (tier M, converted from
2026-12-11T23:24:38-05:00); brief leader probe 2026-12-12T04:30:34Z
(tier B, OPEN=0 for each zeroed seat); this refill row filed
2026-12-12T04:31:14Z (row-id clock, tier D); this replay at HEAD
`f4ea3047` on 2026-12-12. Brief census at its freeze (tier B, quoted not
re-measured): 11 READY rows still awaited verdicts and 7 HELP-blocked
rows stayed blocked; 16 fill16 rows were claimed-stuck on a brief-404
mirror lag (evidence only, not this row).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git44-wave28-landing-1212.md` (git44, 2026-12-12) | The subject row's own content and its predecessor wave: M/B/NIC grading, lags 201-217 s excl. first flip 234 s on the 03:14Z wave, three ranked caveats carried into this study, READY placeholder at line 278 | It grades the 03:14Z landing, not its own (2026-12-12T04:27:14Z); this study is that fourth cohort |
| `studies/git44-wave25-landing-1212.md` (git44, 2026-12-12) | Second cohort: two lag bands 209-212 s / 197-200 s split by a 17 s committer pause at 02:13Z | Cited for the four-wave floor comparison in Findings |
| `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) | First cohort at 01:27:40Z: lags 154-160 s, two-cohort caveat | Cited for the four-wave floor comparison in Findings |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_fill12_cohort_completion_1210.py` (2026-12-11) and `tests/test_fill23_claim_to_land_1210.py` (2026-12-11) | Row-id `YYMMDDHHMMSS` filed clock (`test_fill23...:147`); <=120 s committer-cluster break (`test_fill12...:12`) | Filed instant and clean 25-commit cluster used here |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded
(row-id clock).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed (row-id clock `261212031637`) | 2026-12-12T03:16:37Z | D (encoding) | A claim existed by this instant at the latest | Board-visibility time or claim author |
| 2 | Landed commit exists: `fad9ff4e5aef`, subject names git44 + t_26121203163756b585, 1 file (`studies/git44-wave28-landing-1212.md`, 278 insertions) | committer 2026-12-12T04:24:38Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 3 | Landed commit is ancestor of HEAD `f4ea304727ec` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 6) |
| 4 | READY note (`READY <branch> <sha>`) naming this commit | second and sha not in clone; the landed file's own READY line is the placeholder form (`studies/git44-wave28-landing-1212.md:278`) | NIC (form: M, `land_gate.py:45-47`) | Nothing alone — it is a required input shape, not evidence it occurred | Its occurrence, second, or sha; READY->LANDED latency is therefore n/p, refused not estimated (bracket: filed->hub 4237 s) |
| 5 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T04:27:14Z | B | Position in the wave (table below); commit->hub lag 156 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05) / first-try vs FIX-rounds | no FIX second in clone; the fill22 brief annotates no FIX round for git44 (its FIX notes concern the separate git15 row, closed at fleet main `3adb381`, and the 7 HELP-blocked rows, which are separate rows) | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | Consistency with a first-try landing at the brief freeze | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Squash equivalence (READY sha vs landed sha) | branch `burst/t_26121203163756b585` absent from all refs (measured 2026-12-12); landed sha `fad9ff4e5aef` | M (absence + identity) / NIC (READY sha) | PASS-ID only: same seat, slug, row id, exact allocated file | Exact >=7-char sha-prefix match (`land_gate.py:84-85,139-143`) — the READY sha died with the branch |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4, 5, 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. Intervals (derived):
filed->commit 4081 s, commit->hub 156 s, filed->hub 4237 s;
hub->leader-probe 200 s, probe->this-row-filed 40 s.

## Wave position — 25 git commits, 22 hub-paired flips

All hub seconds tier B (brief for row t_261212043114204955, 2026-12-12);
commits, committer stamps and lags computed 2026-12-12 from `git log`
(tier M/D). Git position counts all 25 commits; hub pairing covers the
22 allocated seats enumerated in the brief. The 3 unpaired members
(git8 plan, git2, git9 plan) have no published hub second in the brief,
so hub positions are stated "of 22 paired", never "of 25".

| Git pos | Seat | Commit (M) | Committer UTC (M) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git32 (first flip) | `eef03fdc` | 2026-12-12T04:24:18Z | 2026-12-12T04:26:47Z | 149 |
| 2 | git28 | `8e9677b4` | 2026-12-12T04:24:20Z | 2026-12-12T04:26:49Z | 149 |
| 3 | git45 | `54610a3a` | 2026-12-12T04:24:23Z | 2026-12-12T04:26:52Z | 149 |
| 4 | git38 | `43a710ae` | 2026-12-12T04:24:25Z | 2026-12-12T04:26:54Z | 149 |
| 5 | git31 | `10432f78` | 2026-12-12T04:24:27Z | 2026-12-12T04:26:57Z | 150 |
| 6 | git39 | `95fc788e` | 2026-12-12T04:24:28Z | 2026-12-12T04:26:59Z | 151 |
| 7 | git13 | `dbef6232` | 2026-12-12T04:24:30Z | 2026-12-12T04:27:01Z | 151 |
| 8 | git43 | `cf96fd00` | 2026-12-12T04:24:31Z | 2026-12-12T04:27:03Z | 152 |
| 9 | git49 | `ff3039e4` | 2026-12-12T04:24:33Z | 2026-12-12T04:27:07Z | 154 |
| 10 | git50 | `4890b430` | 2026-12-12T04:24:35Z | 2026-12-12T04:27:09Z | 154 |
| 11 | git8 (plan; hub n/p) | `f3920975` | 2026-12-12T04:24:37Z | n/p | n/p |
| 12 | **git44 (subject)** | **`fad9ff4e`** | **2026-12-12T04:24:38Z** | **2026-12-12T04:27:14Z** | **156** |
| 13 | git2 (hub n/p) | `cf2d5640` | 2026-12-12T04:24:40Z | n/p | n/p |
| 14 | git9 (plan; hub n/p) | `ab61862c` | 2026-12-12T04:24:41Z | n/p | n/p |
| 15 | git26 | `cad1420e` | 2026-12-12T04:24:43Z | 2026-12-12T04:27:20Z | 157 |
| 16 | git11 | `9b8a6fe7` | 2026-12-12T04:24:45Z | 2026-12-12T04:27:22Z | 157 |
| 17 | git40 | `90e10493` | 2026-12-12T04:24:46Z | 2026-12-12T04:27:25Z | 159 |
| 18 | git30 | `b08d92ba` | 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z | 159 |
| 19 | git27 | `b9cc0787` | 2026-12-12T04:24:50Z | 2026-12-12T04:27:29Z | 159 |
| 20 | git46 | `e762be17` | 2026-12-12T04:24:52Z | 2026-12-12T04:27:31Z | 159 |
| 21 | git25 | `f1afd6cc` | 2026-12-12T04:24:53Z | 2026-12-12T04:27:33Z | 160 |
| 22 | git35 | `3a34c260` | 2026-12-12T04:24:55Z | 2026-12-12T04:27:35Z | 160 |
| 23 | git29 | `3035305c` | 2026-12-12T04:24:56Z | 2026-12-12T04:27:37Z | 161 |
| 24 | git12 | `e3556857` | 2026-12-12T04:24:58Z | 2026-12-12T04:27:39Z | 161 |
| 25 | git23 (last flip) | `8cf267b4` | 2026-12-12T04:25:00Z | 2026-12-12T04:27:41Z | 161 |

Checks on this table (computed 2026-12-12): git order restricted to the
22 paired seats equals hub order for 22/22 seats (git32, git28, git45,
git38, git31, git39, git13, git43, git49, git50, git44, git26, git11,
git40, git30, git27, git46, git25, git35, git29, git12, git23 on both
clocks); committer gaps are 1-3 s with no pause at all (largest: 3 s
git28->git45); the previous commit is 592 s before the wave
(2026-12-12T04:14:26Z) and the next is 875 s after it
(2026-12-12T04:39:35Z), so the 25-commit cluster is clean under the
<=120 s break. Paired lags run 149-161 s (n=22, median 156.5 s, range
12 s), rising monotonically with position (first four tied at 149 s,
last three tied at 161 s); there is no first-flip outlier this wave.
The subject sits at git position 12 of 25 and hub position 11 of 22
paired, lag 156 s, exactly the paired median (156.5 s).

## Findings

1. **The subject landed first-try as far as any clone evidence can say —
   and no further.** No FIX is stated for t_26121203163756b585 in the
   fill22 brief (its FIX/HELP notes name other rows: git15 closed, and
   the 7 HELP-blocked rows are separate) and no FIX note exists in clone
   (tier B negative + NIC). Verdict: consistent with first-try, printed
   as such, never as a FIX-check PASS.
2. **Order survived again, on a fuller pairing than any prior wave.**
   Git order filtered to the 22 published hub seconds equals hub order
   22/22 (D on M+B), up from 15/15 paired in wave 3. The lander flips in
   commit order for every seat that can be checked — but 3 of 25 members
   (git8 plan, git2, git9 plan) still cannot be checked from this brief,
   so "22/22 paired" is the strongest true statement, not "25/25".
3. **The fourth cohort breaks the floor again — downward.** Paired-subset
   lag floors by wave (2026-12-12): wave 1 (01:27Z) 154 s; wave 2
   (02:13Z) 197 s; wave 3 (03:14Z) 201 s excl. first flip; wave 4
   (04:27Z, this study) 149 s. Four cohorts, four floors, no band
   survives promotion across even two consecutive waves — wave 4's whole
   149-161 s band sits below wave 3's floor. Lag is a per-wave,
   per-batch quantity; that is now the only cross-wave statement the
   data supports.
4. **No first-flip outlier this wave.** Wave 3's position-1 lag (git11,
   234 s) stood 17-33 s above its band; wave 4's position-1 lag (git32,
   149 s) is tied with the next three seats at the band floor. A
   "first flip always pays a warm-up term" rule fitted to wave 3 would
   have invented a +17-33 s correction here. The first-flip term is
   wave-specific when it exists at all.
5. **No pause-split is possible, and none is needed.** Wave 4's largest
   committer gap is 3 s (git28->git45), yet lags drift smoothly
   149 -> 161 s across the wave — exactly the hub window (54 s) minus
   the git window (42 s). The drift is positional (the hub span is wider
   than the git span), not pause-driven; wave 2's 17 s pause-split rule
   would have found no split here and wave 3's 10-14 s gaps split
   nothing either. Two of four waves refute pause-fitting.
6. **Refill was fast and measured.** Subject hub flip 04:27:14Z ->
   leader probe 04:30:34Z (200 s, OPEN=0 per seat, tier B) -> this
   study's row filed 04:31:14Z (240 s after the flip, 40 s after the
   probe, tier D). The zeroed git44 seat held a new open row four
   minutes after its landing — the fill22 mechanism working as briefed,
   on stated clocks.
7. **Three denominators again, now 25/22/1.** Wave = 25 git commits (M)
   = 25 brief flips (B); hub-paired seconds = 22 (B); the subject's
   basis is 1 landed commit (M). "Git position 12 of 25", "hub position
   11 of 22 paired" and "27 s into the 54 s hub window (50.0% by time)"
   are each true under their own name and clock; the subject's rank
   among all 25 hub flips is not derivable from the 22 published
   seconds. Quoting any of these bare under another's name is wrong.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Four consecutive git44
   waves (2026-12-12) now prove the same cost: the READY sha, SEEN
   second and FIX check are NIC forever from clone evidence, and only
   the landed commit survives.
2. **Publish all 25 hub seconds per wave, not only the allocated
   subset.** Publication improved (22 of 25 enumerated here vs 15 of 25
   in wave 3, 2026-12-12) but 3 members (git8 plan, git2, git9 plan)
   still force every order and band claim to shrink to "22 paired".
   One more published column closes it.
3. **Report lag per wave, with the first flip stated separately.**
   Wave 4 allocated: 149-161 s (median 156.5 s, first flip 149 s tied
   at the floor) (2026-12-12, D). Never promote any band across waves —
   floors 154 -> 197 -> 201 -> 149 s across the four 2026-12-12 waves
   refute it in both directions.
4. **Do not fit pause-split bands per wave.** Wave 2's 17 s pause split
   its lags; wave 3's 10-14 s gaps and wave 4's max 3 s gap split
   nothing (2026-12-12, D). Split only where the lag data itself steps,
   and say which gap did it.
5. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Here:
   PASS-ID, gate legs reconstructed, strict leg unverifiable. Never
   merge them into one "verified".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git44-wave28-landing-1212.md` (subject's own landed study: wave-3 band 201-217 s excl. first flip 234 s, ranked caveats, READY placeholder at line 278) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git44-wave25-landing-1212.md` (second cohort: 209-212 s / 197-200 s bands, 17 s pause split) and `studies/git44-fill12cohort-landing-1212.md` (first cohort: 154-160 s band) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 45-47, 84-85, 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) and FIRST-GO | 2026-12-10 | method (within 2y) |
| S5 | `tests/test_fill12_cohort_completion_1210.py` (<=120 s cluster break, line 12) and `tests/test_fill23_claim_to_land_1210.py` (row-id filed clock, line 147) | 2026-12-11 | tool (within 60d) |
| S6 | This round's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (wave of 25 commits 04:24:18Z-04:25:00Z, subject commit `fad9ff4e5aef` resolve/ancestor/subject/files, branch absence, UTC conversions, order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for row t_261212043114204955 (hub tier B: 54 s flip window 2026-12-12T04:26:47Z-04:27:41Z, 22 enumerated LANDED seconds incl. subject 04:27:14Z, leader probe 2026-12-12T04:30:34Z OPEN=0, 11 READY awaiting verdicts, 7 HELP-blocked) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S3, S5-S8 are within 60 days of 2026-12-12,
method source S4 within 2 years. Hub note seconds (READY/SEEN/FIX) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this clone,
and no number above rests on an invented timestamp.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one second,
  the committer column (25/25 at 2026-12-12T04:25:00Z, M) keeps completion
  standing; that row's lag and the order claim would need restating.
- The 3 unpaired hub seconds and the subject's READY/SEEN/FIX note chain
  are n/p in this clone — refused above, never estimated. Filed instant
  uses the row-id issuer clock, not board-visibility time.
- Wave 4's positional lag drift (+12 s = hub span 54 s - git span 42 s,
  2026-12-12) is arithmetic, not mechanism: why the hub spread the flips
  wider than the committer spread the commits has no evidence in clone.
  It is reported as the drift's size, not explained.
- The allocated-subset band (149-161 s) may not be the full 25-member
  band; the 3 unpublished seconds could widen it. Finding 3's four-wave
  comparison inherits that caveat for every wave.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave32-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git44-wave32-landing-1212.md --today 2026-12-12` must exit 0;
`git status` shows only this file added by this row.

## READY line

DONE WHEN: evidence table (subject chain with tiers + 25-row wave table
with timestamps and stated freezes), >=5 dated sources, ranked conclusion
(first = do first), git status shows only this studies file added by this
row, suite green.
READY burst/t_261212043114204955 <sha in row READY note>
