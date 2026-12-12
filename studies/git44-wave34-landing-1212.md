# Wave-34 landing at 05:14:06Z: git44 wave32-study row — order holds 16/16 paired, subject lag 210 s, first flip 259 s outlier in a 168-259 s paired band

Slug: `git44-wave34-landing-1212` · Date: 2026-12-12 · Seat: git44 · Row: t_261212043114204955 · This refill row: t_261212052120cf9b6e

FILES: studies/git44-wave34-landing-1212.md (new, this study only)

Stand-down check (2026-12-12): the allocated file is absent from this
worktree and `git log --all -- studies/git44-wave34-landing-1212.md` is
empty; no `*wave34*` file exists in `studies/` (only git44 wave25, wave28
and wave32 predecessors). Nothing landed first from another row, so this
study proceeds. The harness-only `opencode.json` delta in `git status` is
not this row's file and is never committed by this row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the just-landed row (git44, `git44-wave32-landing-1212`,
  t_261212043114204955, brief-stated landed 2026-12-12T05:14:06Z): audit its
  note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED sha/at),
  READY->LANDED latency, first-try or FIX-rounds, and brief-404/mirror lag
  if any. Deliverable: this one file — evidence table with timestamps,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else
  changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git44-wave32-landing-1212.md` (git44, 2026-12-12) is both the
  subject work and the direct predecessor: it settled the M/B/NIC/D grading,
  the two-clock replay and the ranked lessons for the 04:27Z wave.
  `studies/git44-wave28-landing-1212.md`, `studies/git44-wave25-landing-1212.md`
  and `studies/git44-fill12cohort-landing-1212.md` (all git44, 2026-12-12)
  settled the three earlier waves. This study adds only the subject row's
  own replay in the 2026-12-12T05:13:55Z-05:14:52Z landing wave: its position
  among the 25 git commits of 2026-12-12T05:09:36Z-05:12:04Z and the 16 hub
  flips the brief enumerates, and the fifth-cohort test of the predecessor
  caveats. No `burst_lander` implementation exists in this clone, so hub
  seconds stay tier B.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T05:52:54Z). Subject commit
  `263e872a08dfff37d28161b06a315c6724017b91` resolves, is an ancestor of
  HEAD, names seat git44 + the subject row id in its subject, and adds
  exactly the subject study file (1 file, 294 insertions). Git wave: 25
  commits 2026-12-12T05:09:36Z-05:12:04Z (148 s, M). Brief-stated (tier B,
  hub): 25 flips in 2026-12-12T05:13:55Z-05:14:52Z (57 s), the subject's
  LANDED second 2026-12-12T05:14:06Z, and 16 allocated seats' hub seconds.
  No board DB in clone, so per-note claim/SEEN/mirror/READY/FIX seconds for
  the subject row are absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2);
  (2) replay the subject commit and the 25-commit wave in git (resolve,
  ancestor, subject, files, committer UTC converted from -05:00);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) tabulate the subject's position and lag against the 16
  brief-enumerated hub flips, naming the 9 wave members whose hub seconds
  are not published; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave34-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  freshness check exits 0 at reference 2026-12-12; `git status` shows only
  this studies file added by this row (harness `opencode.json` delta
  excluded, never committed); full suite green via `python3 -m pytest -q`.
  `tools/test_study_door.py` does not exist in this clone (`tools/` holds
  only `study_freshness_check.py`), so FIRST-GO is discharged by this note
  in the file, as in the landed predecessors; the door itself is never
  claimed to pass.

## Question

What proof could the lander have seen before flipping the subject row at
the brief-stated second 2026-12-12T05:14:06Z, and what does this fifth
landing of seat git44 (01:27:40Z cohort study, 02:13:14Z wave-25 study,
03:14:00Z wave-28 study, 04:27:14Z wave-32 study, 05:14:06Z this wave)
prove that the fourth did not? This study answers from the gate the
lander mirrors plus the landed commit itself, tests the predecessor's
caveats (never promote a lag band across waves; state the first flip
separately; do not fit pause-split bands) on a fifth wave, and says
plainly which legs no clone evidence can supply after the fact.

Freeze times, stated once: git wave window 2026-12-12T05:09:36Z-05:12:04Z
(148 s, 25 commits, tier M); hub flip window
2026-12-12T05:13:55Z-05:14:52Z (57 s, 25 flips, tier B); subject git
committer stamp 2026-12-12T05:10:36Z (tier M, converted from
2026-12-12T00:10:36-05:00); brief leader probe 2026-12-12T05:20:55Z
(tier B, OPEN=0 for each zeroed seat); this refill row filed
2026-12-12T05:21:20Z (row-id clock, tier D); this replay at HEAD
`7b37e40f` on 2026-12-12. Brief census at its freeze (tier B, quoted not
re-measured): 35 READY rows still awaited verdicts; git15 row
t_261210102432740d25 was re-offered todo by site at 2026-12-12T05:13:35Z
(pause ask stands) with its FIX closed at main `3adb381` (evidence only,
not this row); the 7 HELP-blocked rows stayed blocked (separate rows).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git44-wave32-landing-1212.md` (git44, 2026-12-12) | The subject row's own content and its predecessor wave: wave-4 lags 149-161 s (median 156.5 s), order 22/22 paired, three ranked caveats carried into this study, READY placeholder at line 294 | It grades the 04:27Z landing, not its own (2026-12-12T05:14:06Z); this study is that fifth cohort |
| `studies/git44-wave28-landing-1212.md` (git44, 2026-12-12) | Third cohort: lags 201-217 s excl. first flip 234 s on the 03:14Z wave | Cited for the five-wave floor comparison in Findings |
| `studies/git44-wave25-landing-1212.md` (git44, 2026-12-12) and `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) | Second cohort: two lag bands split by a 17 s pause at 02:13Z; first cohort at 01:27:40Z: lags 154-160 s | Cited for the five-wave floor comparison in Findings |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_fill12_cohort_completion_1210.py` (2026-12-11) and `tests/test_fill23_claim_to_land_1210.py` (2026-12-11) | Row-id `YYMMDDHHMMSS` filed clock (`test_fill23...:147` in predecessor grading); <=120 s committer-cluster break (`test_fill12...:12`) | Filed instant and clean 25-commit cluster used here |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded
(row-id clock).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed/claimed (row-id clock `261212043114`) | 2026-12-12T04:31:14Z | D (encoding) | A claim existed by this instant at the latest | Board-visibility time, claim author, or any SEEN/mirror second |
| 2 | Landed commit exists: `263e872a08df`, subject names git44 + t_261212043114204955, 1 file (`studies/git44-wave32-landing-1212.md`, 294 insertions) | committer 2026-12-12T05:10:36Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 3 | Landed commit is ancestor of HEAD `7b37e40f2c6d` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 6) |
| 4 | READY note (`READY <branch> <sha>`, at/by/sha) naming this commit | second, author and sha not in clone; the landed file's own READY line is the placeholder form (`studies/git44-wave32-landing-1212.md:294`) | NIC (form: M, `land_gate.py:45-47`) | Nothing alone — it is a required input shape, not evidence it occurred | Its occurrence, second, author or sha; READY->LANDED latency is therefore n/p, refused not estimated (bracket: filed->commit 2362 s, commit->hub 210 s) |
| 5 | SEEN note between previous READY and the newest READY (mirror leg) | second not in clone; no mirror-lag leg is stated for this row in the brief | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work, or any brief-404 mirror lag for this row |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T05:14:06Z | B | Position in the wave (table below); commit->hub lag 210 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05) / first-try vs FIX-rounds | no FIX second in clone; the fill16b brief annotates no FIX round for git44 (its FIX/HELP notes concern the separate git15 row, closed at main `3adb381`, and the 7 HELP-blocked rows) | NIC (rule: M, `land_gate.py:134-137`; K05 in `burst/KIT_PREAMBLE.txt:28`) | Consistency with a first-try landing at the brief freeze | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Squash equivalence (READY sha vs landed sha) | branch `burst/t_261212043114204955` absent from all refs (measured 2026-12-12); landed sha `263e872a08df` | M (absence + identity) / NIC (READY sha) | PASS-ID only: same seat, slug, row id, exact allocated file | Exact >=7-char sha-prefix match (`land_gate.py:84-85,139-143`) — the READY sha died with the branch |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4, 5, 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. Intervals (derived):
filed->commit 2362 s, commit->hub 210 s, filed->hub 2572 s;
hub->leader-probe 409 s, probe->this-row-filed 25 s, hub->this-row 434 s.

## Wave position — 25 git commits, 16 hub-paired flips

All hub seconds tier B (brief for refill row t_261212052120cf9b6e,
2026-12-12); commits, committer stamps and lags computed 2026-12-12 from
`git log` (tier M/D). Git position counts all 25 commits; hub pairing
covers the 16 allocated seats enumerated in the brief. The 9 unpaired
members (git3, git11 plan, git6, git1, git2, git5, git8 plan, git10 plan,
git7 plan) have no published hub second in the brief, so hub positions
are stated "of 16 paired", never "of 25".

| Git pos | Seat | Commit (M) | Committer UTC (M) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git43 (first flip) | `7d7ea9b3` | 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 |
| 2 | git3 (hub n/p) | `ee878194` | 2026-12-12T05:10:23Z | n/p | n/p |
| 3 | git11 (plan; hub n/p) | `33b6915e` | 2026-12-12T05:10:28Z | n/p | n/p |
| 4 | git6 (hub n/p) | `09fc1e44` | 2026-12-12T05:10:32Z | n/p | n/p |
| 5 | **git44 (subject)** | **`263e872a`** | **2026-12-12T05:10:36Z** | **2026-12-12T05:14:06Z** | **210** |
| 6 | git14 | `c51e579a` | 2026-12-12T05:10:41Z | 2026-12-12T05:14:09Z | 208 |
| 7 | git48 | `34d25e5f` | 2026-12-12T05:10:43Z | 2026-12-12T05:14:11Z | 208 |
| 8 | git42 | `18b72065` | 2026-12-12T05:10:45Z | 2026-12-12T05:14:13Z | 208 |
| 9 | git1 (hub n/p) | `6cc55768` | 2026-12-12T05:10:48Z | n/p | n/p |
| 10 | git16 | `11a0f534` | 2026-12-12T05:10:50Z | 2026-12-12T05:14:18Z | 208 |
| 11 | git46 | `a12b573f` | 2026-12-12T05:10:53Z | 2026-12-12T05:14:20Z | 207 |
| 12 | git2 (hub n/p) | `7943344d` | 2026-12-12T05:10:55Z | n/p | n/p |
| 13 | git47 | `378c0a9e` | 2026-12-12T05:10:58Z | 2026-12-12T05:14:25Z | 207 |
| 14 | git50 | `6c04e9eb` | 2026-12-12T05:11:01Z | 2026-12-12T05:14:28Z | 207 |
| 15 | git5 (hub n/p) | `b3991b91` | 2026-12-12T05:11:10Z | n/p | n/p |
| 16 | git37 | `61459a3c` | 2026-12-12T05:11:18Z | 2026-12-12T05:14:32Z | 194 |
| 17 | git36 | `fee45e20` | 2026-12-12T05:11:21Z | 2026-12-12T05:14:34Z | 193 |
| 18 | git38 | `cb972cfd` | 2026-12-12T05:11:23Z | 2026-12-12T05:14:37Z | 194 |
| 19 | git8 (plan; hub n/p) | `c40b384d` | 2026-12-12T05:11:36Z | n/p | n/p |
| 20 | git45 | `f9b5843a` | 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z | 178 |
| 21 | git10 (plan; hub n/p) | `eb4fa29c` | 2026-12-12T05:11:48Z | n/p | n/p |
| 22 | git33 | `060ee118` | 2026-12-12T05:11:51Z | 2026-12-12T05:14:46Z | 175 |
| 23 | git41 | `1c48d82a` | 2026-12-12T05:11:54Z | 2026-12-12T05:14:48Z | 174 |
| 24 | git7 (plan; hub n/p) | `e205d197` | 2026-12-12T05:11:57Z | n/p | n/p |
| 25 | git49 (last flip) | `4f6b3fa4` | 2026-12-12T05:12:04Z | 2026-12-12T05:14:52Z | 168 |

Checks on this table (computed 2026-12-12): git order restricted to the
16 paired seats equals hub order for 16/16 seats (git43, git44, git14,
git48, git42, git16, git46, git47, git50, git37, git36, git38, git45,
git33, git41, git49 on both clocks); committer gaps run 2-13 s except the
opening 47 s (git43->git3); the previous commit is 991 s before the wave
(2026-12-12T04:53:05Z) and the next is 956 s after it
(2026-12-12T05:28:00Z), so the 25-commit cluster is clean under the
<=120 s break. Paired lags run 168-259 s (n=16, median 207 s, range
91 s; excl. first flip 168-210 s, range 42 s), falling with position;
the subject sits at git position 5 of 25 and hub position 2 of 16
paired, lag 210 s — the highest lag excl. the first flip, 3 s above the
paired median.

## Findings

1. **The subject landed first-try as far as any clone evidence can say —
   and no further.** No FIX is stated for t_261212043114204955 in the
   fill16b brief (its FIX/HELP notes name other rows: git15 closed at
   main `3adb381`, re-offered 2026-12-12T05:13:35Z, and the 7 HELP-blocked
   rows are separate) and no FIX note exists in clone (tier B negative +
   NIC). Verdict: consistent with first-try, printed as such, never as a
   FIX-check PASS.
2. **Order survived again, on a thinner pairing than the last wave.**
   Git order filtered to the 16 published hub seconds equals hub order
   16/16 (D on M+B), down from 22/22 paired in the 04:27Z wave. The
   lander flips in commit order for every seat that can be checked —
   but 9 of 25 members (git3, git11 plan, git6, git1, git2, git5,
   git8 plan, git10 plan, git7 plan) cannot be checked from this brief,
   so "16/16 paired" is the strongest true statement, not "25/25".
3. **The fifth cohort breaks the floor again — its own floor.** Paired-
   subset lag floors excl. first flip by wave (2026-12-12): wave 1
   (01:27Z) 154 s; wave 2 (02:13Z) 197 s; wave 3 (03:14Z) 201 s; wave 4
   (04:27Z) 149 s; wave 5 (05:14Z, this study) 168 s. Five cohorts, five
   floors, no band survives promotion across even two consecutive waves.
   Lag is a per-wave, per-batch quantity; that is now the only cross-wave
   statement the data supports.
4. **The first-flip outlier is back.** Wave 4's position-1 lag (git32,
   149 s) tied its band floor; wave 5's position-1 lag (git43, 259 s)
   stands 49 s above the next paired lag (subject git44, 210 s) and
   52 s above the paired median (207 s). Git43's commit is also isolated
   by the wave's largest opening gap (47 s to git3), yet hub-flipped
   only 11 s before git44. That is positional arithmetic, not a
   mechanism: the "first flip always pays" and "never pays" rules each
   fitted one wave and would have been wrong on the next.
5. **Lag falls down-wave because the hub span is narrower than the git
   span.** Git window 148 s vs hub window 57 s (2026-12-12, M+B), so
   paired lags drift 210 -> 168 s. The two visible steps (git50 207 s ->
   git37 194 s after 9 s + 8 s committer gaps at positions 14-16, with
   only a 4 s hub gap 05:14:28Z->05:14:32Z; git38 194 s -> git45 178 s
   after a 13 s committer gap, hub gap 4 s) are exactly that span
   arithmetic. A pause-split band fitted to either step would describe
   this wave's clocks, not a lander rule; wave 2's pause split, wave 4's
   no-split and this wave's span drift together leave no split rule
   standing.
6. **Refill was fast and measured.** Subject hub flip 05:14:06Z ->
   leader probe 05:20:55Z (409 s, OPEN=0 per seat, tier B) -> this
   study's row filed 05:21:20Z (434 s after the flip, 25 s after the
   probe, tier D). The zeroed git44 seat held a new open row about
   seven minutes after its landing — the fill16b mechanism working as
   briefed, on stated clocks.
7. **Three denominators again, now 25/16/1.** Wave = 25 git commits (M)
   = 25 brief flips (B); hub-paired seconds = 16 (B); the subject's
   basis is 1 landed commit (M). "Git position 5 of 25", "hub position
   2 of 16 paired" and "11 s into the 57 s hub window" are each true
   under their own name and clock; the subject's rank among all 25 hub
   flips is not derivable from the 16 published seconds. Quoting any of
   these bare under another's name is wrong.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha, author, second), SEEN second, FIX-check
   result, branch head sha — before the burst branch dies. Five
   consecutive git44 waves (2026-12-12) now prove the same cost: the
   READY sha, SEEN second and FIX check are NIC forever from clone
   evidence, and only the landed commit survives.
2. **Publish all 25 hub seconds per wave, not only the allocated
   subset.** Publication regressed here (16 of 25 enumerated vs 22 of
   25 in the 04:27Z wave, 2026-12-12) and 9 members (git3, git11 plan,
   git6, git1, git2, git5, git8 plan, git10 plan, git7 plan) force every
   order and band claim to shrink to "16 paired". One more published
   column closes it.
3. **Report lag per wave, with the first flip stated separately.**
   Wave 5 allocated: 168-259 s (median 207 s, first flip 259 s, +49 s
   above the next paired lag) (2026-12-12, D). Never promote any band
   across waves — floors excl. first flip 154 -> 197 -> 201 -> 149 ->
   168 s across the five 2026-12-12 waves refute it in both directions.
4. **Do not fit pause-split bands per wave.** Wave 2's 17 s pause split
   its lags; wave 4's max 3 s gap split nothing; wave 5's steps are
   git-span-minus-hub-span arithmetic (148 s vs 57 s, 2026-12-12, D).
   Split only where the lag data itself steps, and say which span did it.
5. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Here:
   PASS-ID, gate legs reconstructed, strict leg unverifiable. Never
   merge them into one "verified".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git44-wave32-landing-1212.md` (subject's own landed study: wave-4 band 149-161 s median 156.5 s, order 22/22 paired, ranked caveats, READY placeholder at line 294) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git44-wave28-landing-1212.md` (third cohort: 201-217 s excl. first flip 234 s), `studies/git44-wave25-landing-1212.md` (second cohort: pause-split bands) and `studies/git44-fill12cohort-landing-1212.md` (first cohort: 154-160 s) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 45-47, 84-85, 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `burst/KIT_PREAMBLE.txt` lines 16 and 28 (FIRST-GO 5-part STUDY note; K05 FIX-after-READY rule) | 2026-12-12 | method (within 2y) |
| S5 | `tests/test_fill12_cohort_completion_1210.py` (<=120 s cluster break) and `tests/test_fill23_claim_to_land_1210.py` (row-id filed clock) | 2026-12-11 | tool (within 60d) |
| S6 | This round's git replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (wave of 25 commits 05:09:36Z-05:12:04Z, subject commit `263e872a08df` resolve/ancestor/subject/files, branch absence from all refs, UTC conversions, order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for refill row t_261212052120cf9b6e (hub tier B: 57 s flip window 2026-12-12T05:13:55Z-05:14:52Z, 16 enumerated LANDED seconds incl. subject 05:14:06Z and first/last flips, leader probe 2026-12-12T05:20:55Z OPEN=0, 35 READY awaiting verdicts, git15 re-offer 05:13:35Z, 7 HELP-blocked) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S3, S5-S8 are within 60 days of 2026-12-12,
method source S4 within 2 years. Hub note seconds (claim/SEEN/mirror/READY/
FIX) are absent (NIC) wherever graded above; nothing hub-side was
re-measured in this clone, and no number above rests on an invented
timestamp.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one second,
  the committer column (25/25 at 2026-12-12T05:12:04Z, M) keeps completion
  standing; that row's lag and the order claim would need restating.
- The 9 unpaired hub seconds and the subject's READY/SEEN/FIX note chain
  are n/p in this clone — refused above, never estimated. Filed instant
  uses the row-id issuer clock, not board-visibility time.
- Wave 5's positional lag drift (-42 s excl. first flip = hub span 57 s
  minus git span 148 s, 2026-12-12) is arithmetic, not mechanism: why the
  committer spread the commits wider than the hub spread the flips has
  no evidence in clone. It is reported as the drift's size, not explained.
- The allocated-subset band (168-259 s) may not be the full 25-member
  band; the 9 unpublished seconds could widen it. Finding 3's five-wave
  comparison inherits that caveat for every wave.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave34-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git44-wave34-landing-1212.md --today 2026-12-12` must exit 0;
`git status` shows only this file added by this row.

## READY line

DONE WHEN: evidence table (subject chain with tiers + 25-row wave table
with timestamps and stated freezes), >=5 dated sources, ranked conclusion
(first = do first), git status shows only this studies file added by this
row, suite green.
READY burst/t_261212052120cf9b6e <sha in row READY note>
