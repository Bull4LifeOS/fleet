# Wave-28 landing at 03:14:00Z: git44 fill24 wave25-study row — order holds 15/15 paired, lag 216 s in a 201-217 s allocated band (first flip 234 s)

Slug: `git44-wave28-landing-1212` · Date: 2026-12-12 · Seat: git44 · Row: t_26121203163756b585 · Subject row: t_261212022443c31075

FILES: studies/git44-wave28-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the just-landed row (git44, `git44-wave25-landing-1212`,
  t_261212022443c31075, brief-stated landed 2026-12-12T03:14:00Z): audit its
  note chain (claim/SEEN -> READY -> LANDED), READY->LANDED latency,
  first-try or FIX-rounds, and squash equivalence of the landed sha.
  Deliverable: this one file — evidence table with timestamps, >=5 dated
  sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git44-wave25-landing-1212.md` (git44, 2026-12-12) is both the
  subject work and the direct predecessor: it settled the M/B/NIC grading,
  the two-clock replay, and the "never promote a lag band across waves"
  caveat on the 02:13Z wave. `studies/git44-fill12cohort-landing-1212.md`
  (git44, 2026-12-12) settled the earlier 01:27Z cohort. This study adds
  only the subject row's own wave-28 landing replay: its position among
  the 25 git commits of 2026-12-12T03:09:23Z-03:11:07Z and the 25 hub
  flips of 2026-12-12T03:13:17Z-03:14:30Z, and the third-cohort test of
  the lag-band caveat. No `burst_lander` implementation exists in this
  clone, so hub seconds stay tier B.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject commit
  `a6c9e79cc066ab99832bad2405eb12c7401dffb2` resolves, is an ancestor of
  HEAD, names seat git44 + the subject row id in its subject, and adds
  exactly the subject study file (1 file, 248 insertions). Git wave: 25
  commits 2026-12-12T03:09:23Z-03:11:07Z (104 s, M). Brief-stated (tier B,
  hub): 25 flips in 2026-12-12T03:13:17Z-03:14:30Z (73 s) and the
  subject's LANDED second 2026-12-12T03:14:00Z; only the 15 allocated
  seats' hub seconds are enumerated in the brief. No board DB in clone,
  so per-note READY / SEEN / FIX seconds for the subject row are absent
  unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2); (2) replay
  the subject commit and the 25-commit wave in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) read
  `land_gate.decide()` as the lander-mirror proof set and grade each leg
  M (git/code) vs B (hub brief) vs NOT-IN-CLONE; (4) tabulate the
  subject's position and lag against the 15 brief-enumerated hub flips,
  naming the 10 wave members whose hub seconds are not published;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave28-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  freshness check exits 0 at reference 2026-12-12; `git status` shows only
  this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is untouched, and is excluded
  from the commit); full suite green via `python3 -m pytest -q`.
  `tools/test_study_door.py` does not exist in this clone (`tools/`
  holds only `study_freshness_check.py`), so FIRST-GO is discharged by
  this note in the file, as in the landed predecessors; the door itself
  is never claimed to pass.

## Question

What proof could the lander have seen before flipping the subject row at
the brief-stated second 2026-12-12T03:14:00Z, and what does this third
landing of seat git44 (01:27:40Z cohort study, 02:13:14Z wave-25 study,
03:14:00Z wave-28 study) prove that the second did not? This study
answers from the gate the lander mirrors plus the landed commit itself,
tests the predecessor's lag-band caveat on a third wave, and says plainly
which legs no clone evidence can supply after the fact.

Freeze times, stated once: git wave window 2026-12-12T03:09:23Z-03:11:07Z
(104 s, 25 commits, tier M); hub flip window
2026-12-12T03:13:17Z-03:14:30Z (73 s, 25 flips, tier B); subject git
committer stamp 2026-12-12T03:10:24Z (tier M, converted from
2026-12-11T22:10:24-05:00); brief leader probe 2026-12-12T03:16:09Z
(tier B, OPEN=0 for each zeroed seat); this refill row filed
2026-12-12T03:16:37Z (row-id clock, tier D); this replay at HEAD
`a6574fd0` on 2026-12-12. Brief census at its freeze (tier B, quoted not
re-measured): ~35 READY rows still awaited verdicts and 7 HELP-blocked
rows stayed blocked.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git44-wave25-landing-1212.md` (git44, 2026-12-12) | The subject row's own content and its predecessor wave: M/B/NIC grading, two lag bands 209-212 s / 197-200 s split by a 17 s committer pause at 02:13Z, "two cohorts minimum" caveat, READY placeholder at line 248 | It grades the 02:13Z landing, not its own (2026-12-12T03:14:00Z); this study is that third cohort |
| `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) | First-cohort method: predecessor subject at 01:27:40Z, lags 154-160 s, two-cohort caveat | Superseded on method by the wave-25 study; cited here only for the first band in the three-wave comparison |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_fill12_cohort_completion_1210.py` (2026-12-11) and `tests/test_fill23_claim_to_land_1210.py` (2026-12-11) | Row-id `YYMMDDHHMMSS` filed clock (`test_fill23...:99,147`); <=120 s committer-cluster break (`test_fill12...:141`) | Filed instant and clean 25-commit cluster used here |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded
(row-id clock).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed (row-id clock `261212022443`) | 2026-12-12T02:24:43Z | D (encoding) | A claim existed by this instant at the latest | Board-visibility time or claim author |
| 2 | Landed commit exists: `a6c9e79cc066`, subject names git44 + t_261212022443c31075, 1 file (`studies/git44-wave25-landing-1212.md`, 248 insertions) | committer 2026-12-12T03:10:24Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 3 | Landed commit is ancestor of HEAD `a6574fd07902` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 6) |
| 4 | READY note (`READY <branch> <sha>`) naming this commit | second and sha not in clone; the landed file's own READY line is the placeholder form (`studies/git44-wave25-landing-1212.md:248`) | NIC (form: M, `land_gate.py:45-47`) | Nothing alone — it is a required input shape, not evidence it occurred | Its occurrence, second, or sha; READY->LANDED latency is therefore n/p, refused not estimated (bracket: filed->hub 2957 s) |
| 5 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T03:14:00Z | B | Position in the wave (table below); commit->hub lag 216 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05) / first-try vs FIX-rounds | no FIX second in clone; the fill15 brief annotates no FIX round for git44 (its ROUND-2 annotation is git41's recovery study, and the git15 pause note is engine_helper2 evidence only) | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | Consistency with a first-try landing at the brief freeze | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Squash equivalence (READY sha vs landed sha) | branch `burst/t_261212022443c31075` absent from all refs (measured 2026-12-12); landed sha `a6c9e79cc066` | M (absence + identity) / NIC (READY sha) | PASS-ID only: same seat, slug, row id, exact allocated file | Exact >=7-char sha-prefix match (`land_gate.py:84-85,139-143`) — the READY sha died with the branch |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4, 5, 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. Intervals (derived):
filed->commit 2741 s, commit->hub 216 s, filed->hub 2957 s;
hub->leader-probe 129 s, probe->this-row-filed 28 s.

## Wave position — 25 git commits, 15 hub-paired flips

All hub seconds tier B (brief for row t_26121203163756b585, 2026-12-12);
commits, committer stamps and lags computed 2026-12-12 from `git log`
(tier M/D). Git position counts all 25 commits; hub pairing covers only
the 15 allocated seats enumerated in the brief. The 10 unpaired members
(git5, git1, git8, git3, git6, git4, git7, git31, git2, git14) have no
published hub second in the brief, so hub positions are stated "of 15
paired", never "of 25".

| Git pos | Seat | Commit (M) | Committer UTC (M) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git11 | `e056b193` | 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 |
| 2 | git5 (plan; hub n/p) | `c4372597` | 2026-12-12T03:09:33Z | n/p | n/p |
| 3 | git1 (hub n/p) | `be6d1358` | 2026-12-12T03:09:35Z | n/p | n/p |
| 4 | git16 | `8a0e0587` | 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 |
| 5 | git8 (plan; hub n/p) | `1c6ad974` | 2026-12-12T03:09:50Z | n/p | n/p |
| 6 | git3 (hub n/p) | `7e55cf05` | 2026-12-12T03:09:53Z | n/p | n/p |
| 7 | git18 | `e9545e9c` | 2026-12-12T03:09:55Z | 2026-12-12T03:13:32Z | 217 |
| 8 | git20 | `9ff8ba54` | 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 |
| 9 | git41 | `d9e6e213` | 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 |
| 10 | git9 | `527657cf` | 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 |
| 11 | git6 (plan; hub n/p) | `8fa66e75` | 2026-12-12T03:10:17Z | n/p | n/p |
| 12 | git4 (plan; hub n/p) | `62a0031b` | 2026-12-12T03:10:19Z | n/p | n/p |
| 13 | git12 | `67fb637d` | 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 |
| 14 | git7 (plan; hub n/p) | `394792f8` | 2026-12-12T03:10:22Z | n/p | n/p |
| 15 | **git44 (subject)** | **`a6c9e79c`** | **2026-12-12T03:10:24Z** | **2026-12-12T03:14:00Z** | **216** |
| 16 | git10 | `e9b40fcf` | 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 |
| 17 | git31 (hub n/p) | `dabca67e` | 2026-12-12T03:10:29Z | n/p | n/p |
| 18 | git42 | `624ce39a` | 2026-12-12T03:10:32Z | 2026-12-12T03:14:07Z | 215 |
| 19 | git45 | `14fafebe` | 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 |
| 20 | git2 (hub n/p) | `a80e1bbd` | 2026-12-12T03:10:43Z | n/p | n/p |
| 21 | git19 | `60e0769c` | 2026-12-12T03:10:52Z | 2026-12-12T03:14:17Z | 205 |
| 22 | git48 | `88f474bd` | 2026-12-12T03:10:59Z | 2026-12-12T03:14:20Z | 201 |
| 23 | git17 | `0c9320ea` | 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 |
| 24 | git47 | `5f376c64` | 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 |
| 25 | git14 (hub n/p) | `355727ad` | 2026-12-12T03:11:07Z | n/p | n/p |

Checks on this table (computed 2026-12-12): git order restricted to the
15 paired seats equals hub order for 15/15 seats (git11, git16, git18,
git20, git41, git9, git12, git44, git10, git42, git45, git19, git48,
git17, git47 on both clocks); committer gaps are 1-14 s with no single
pause dominating (largest: 14 s git18->git20, 13 s git1->git16, 10 s
git11->git5); the previous commit is 955 s before the wave
(2026-12-12T02:53:28Z) and the next is 826 s after it
(2026-12-12T03:24:53Z), so the 25-commit cluster is clean under the
<=120 s break. Paired lags run 201-234 s (n=15, median 212 s); excluding
the first flip (git11, 234 s) they run 201-217 s (n=14, median 209 s,
range 16 s). The subject sits at git position 15 of 25 and hub position
8 of 15 paired, lag 216 s tied with git16 and git10.

## Findings

1. **The subject landed first-try as far as any clone evidence can say —
   and no further.** No FIX is stated for t_261212022443c31075 in the
   fill15 brief (the only ROUND-2 annotation is git41's recovery study;
   the git15 pause is a separate engine_helper2 row) and no FIX note
   exists in clone (tier B negative + NIC). Verdict: consistent with
   first-try, printed as such, never as a FIX-check PASS.
2. **Order survived again, on a partial pairing.** Git order filtered to
   the 15 published hub seconds equals hub order 15/15 (D on M+B). The
   lander flips in commit order for every seat that can be checked —
   but 10 of 25 members cannot be checked at all from this brief, so
   "15/15 paired" is the strongest true statement, not "25/25".
3. **The third cohort confirms the caveat and adds a first-flip outlier.**
   Allocated-subset lags: wave 1 (2026-12-12T01:27Z, S2) 154-160 s;
   wave 2 (2026-12-12T02:13Z, S1) 197-212 s overall; wave 3
   (2026-12-12T03:14Z, this study) 201-217 s excluding the first flip,
   whose 234 s lag (git11, both clocks' position 1) sits 17-33 s above
   every other paired lag. The floor rose at every wave (+43 s, then
   +4 s excl. first) and the range widened (6 s, then 15 s split by a
   pause, then 16 s excl. first / 33 s incl.). Lag is a per-wave,
   per-batch quantity with a first-flip term — three cohorts now agree
   on that and on nothing else.
4. **No clean two-band split this wave.** Unlike wave 2's single 17 s
   committer pause, wave 3's largest gaps (14 s, 13 s, 10 s) produced no
   matching lag step: lags after each gap stay inside 201-217 s. A
   pause-split rule fitted to wave 2 would have invented bands here.
   The only separated point is position 1 itself.
5. **Refill was fast and measured.** Subject hub flip 03:14:00Z ->
   leader probe 03:16:09Z (129 s, OPEN=0 per seat, tier B) -> this
   study's row filed 03:16:37Z (157 s after the flip, tier D). The
   zeroed git44 seat held a new open row within three minutes of its
   landing — the fill15 mechanism working as briefed, on stated clocks.
6. **Three denominators again, now 25/15/1.** Wave = 25 git commits (M)
   = 25 brief flips (B); hub-paired seconds = 15 (B); the subject's
   basis is 1 landed commit (M). "Git position 15 of 25", "hub position
   8 of 15 paired" and "+43 s into the 73 s hub window (58.9% by time)"
   are each true under their own name and clock; the subject's rank
   among all 25 hub flips is not derivable from the 15 published
   seconds. Quoting any of these bare under another's name is wrong.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Three consecutive git44
   waves (2026-12-12) now prove the same cost: the READY sha, SEEN
   second and FIX check are NIC forever from clone evidence, and only
   the landed commit survives.
2. **Publish all 25 hub seconds per wave, not only the allocated
   subset.** Ten unpaired members (git5, git1, git8, git3, git6, git4,
   git7, git31, git2, git14; 2026-12-12) force every order and band
   claim to shrink to "15 paired". One more published column closes it.
3. **Report lag per wave, with the first flip stated separately.**
   Wave 3 allocated: 201-217 s (median 209 s) plus first flip 234 s
   (2026-12-12, D). Never promote any band across waves — floors
   154 -> 197 -> 201 s across the three 2026-12-12 waves refute it.
4. **Do not fit pause-split bands per wave.** Wave 2's 17 s pause split
   its lags; wave 3's 10-14 s gaps split nothing (2026-12-12, D). Split
   only where the lag data itself steps, and say which gap did it.
5. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Here:
   PASS-ID, gate legs reconstructed, strict leg unverifiable. Never
   merge them into one "verified".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git44-wave25-landing-1212.md` (subject's own landed study: wave-2 bands 209-212 s / 197-200 s, 17 s pause split, READY placeholder at line 248) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git44-fill12cohort-landing-1212.md` (first cohort: 154-160 s band, two-cohort caveat) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 45-47, 84-85, 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) and FIRST-GO (line 12) | 2026-12-10 | method (within 2y) |
| S5 | `tests/test_fill12_cohort_completion_1210.py` (<=120 s cluster break, line 141) and `tests/test_fill23_claim_to_land_1210.py` (row-id filed clock, lines 99,147) | 2026-12-11 | tool (within 60d) |
| S6 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (wave of 25 commits 03:09:23Z-03:11:07Z, subject commit `a6c9e79cc066` resolve/ancestor/subject/files, branch absence, UTC conversions, order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for row t_26121203163756b585 (hub tier B: 73 s flip window 2026-12-12T03:13:17Z-03:14:30Z, 15 enumerated LANDED seconds incl. subject 03:14:00Z, leader probe 2026-12-12T03:16:09Z OPEN=0, ~35 READY awaiting verdicts, 7 HELP-blocked) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S3, S5-S8 are within 60 days of 2026-12-12,
method source S4 within 2 years. Hub note seconds (READY/SEEN/FIX) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this clone,
and no number above rests on an invented timestamp.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one second,
  the committer column (25/25 at 2026-12-12T03:11:07Z, M) keeps completion
  standing; that row's lag and the order claim would need restating.
- The 10 unpaired hub seconds and the subject's READY/SEEN/FIX note chain
  are n/p in this clone — refused above, never estimated. Filed instant
  uses the row-id issuer clock, not board-visibility time.
- git11's 234 s first-flip lag (+17-33 s over the rest, 2026-12-12) has no
  mechanism in evidence: lander warm-up, batch boundary and clock skew all
  fit two timestamps. It is reported as an outlier to state separately,
  not explained.
- The allocated-subset band (201-217 s excl. first) may not be the full
  25-member band; the 10 unpublished seconds could widen it. Finding 3's
  three-wave comparison inherits that caveat for wave 3 only.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave28-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git44-wave28-landing-1212.md --today 2026-12-12` must exit 0;
`git status` shows only this file added by this row.

## READY line

DONE WHEN: evidence table (subject chain with tiers + 25-row wave table
with timestamps and stated freezes), >=5 dated sources, ranked conclusion
(first = do first), git status shows only this studies file added by this
row, suite green.
READY burst/t_26121203163756b585 <sha in row READY note>
