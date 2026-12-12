# Wave-38 landing at 06:30:08Z: git44 wave34-study row — order holds 21/21 paired, subject lag 220 s, first flip 284 s with no outlier step in a 182-284 s band

Slug: `git44-wave38-landing-1212` · Date: 2026-12-12 · Seat: git44 · Row: t_261212052120cf9b6e · This refill row: t_26121206481703077d

FILES: studies/git44-wave38-landing-1212.md (new, this study only)

Stand-down check (2026-12-12): the allocated file is absent from this
worktree and `git log --all -- studies/git44-wave38-landing-1212.md` is
empty; no `*wave38*` file exists in `studies/` (only git44 wave25, wave28,
wave32 and wave34 predecessors). Nothing landed first from another row, so
this study proceeds. The harness-only `opencode.json` delta in `git status`
is not this row's file and is never committed by this row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the just-landed row (git44, `git44-wave34-landing-1212`,
  t_261212052120cf9b6e, brief-stated landed 2026-12-12T06:30:08Z): audit
  its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED sha/at),
  READY->LANDED latency, first-try or FIX-rounds, and brief-404/mirror lag
  if any. Deliverable: this one file — evidence table with timestamps,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else
  changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git44-wave34-landing-1212.md` (git44, 2026-12-12) is both the
  subject work and the direct predecessor: it settled the M/B/NIC/D
  grading, the two-clock replay and the ranked lessons for the 05:14Z
  wave. `studies/git44-wave32-landing-1212.md`,
  `studies/git44-wave28-landing-1212.md`,
  `studies/git44-wave25-landing-1212.md` and
  `studies/git44-fill12cohort-landing-1212.md` (all git44, 2026-12-12)
  settled the four earlier waves. This study adds only the subject row's
  own replay in the 2026-12-12T06:29:22Z-06:30:23Z landing wave: its
  position among the 21 git commits of 2026-12-12T06:24:38Z-06:27:21Z and
  the 21 hub flips the brief enumerates, and the sixth-cohort test of the
  predecessor caveats. No `burst_lander` implementation exists in this
  clone, so hub seconds stay tier B.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T06:53:20Z). Subject commit
  `e2dd1ff6125b6a3d855324ee8919b33fa550fba9` resolves, is an ancestor of
  HEAD, names seat git44 + the subject row id in its subject, and adds
  exactly the subject study file (1 file, 309 insertions). Git wave: 21
  commits 2026-12-12T06:24:38Z-06:27:21Z (163 s, M). Brief-stated (tier B,
  hub): 21 flips in 2026-12-12T06:29:22Z-06:30:23Z (61 s), the subject's
  LANDED second 2026-12-12T06:30:08Z, and all 21 allocated seats' hub
  seconds. No board DB in clone, so per-note claim/SEEN/mirror/READY/FIX
  seconds for the subject row are absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep on the missing file
  exits non-zero, no such file); (2) replay the subject commit and the
  21-commit wave in git (resolve, ancestor, subject, files, committer UTC
  converted from -05:00); (3) read `land_gate.decide()` as the
  lander-mirror proof set and grade each leg M (git/code) vs B (hub
  brief) vs NIC (not in clone); (4) tabulate the subject's position and
  lag against all 21 brief-enumerated hub flips, naming the first and
  last flips separately; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave38-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  freshness check exits 0 at reference 2026-12-12; `git status` shows
  only this studies file added by this row (harness `opencode.json`
  delta excluded, never committed); full suite green via
  `python3 -m pytest -q`. `tools/test_study_door.py` does not exist in
  this clone (`tools/` holds `study_freshness_check.py`), so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors; the
  door itself is never claimed to pass.

## Question

What proof could the lander have seen before flipping the subject row at
the brief-stated second 2026-12-12T06:30:08Z, and what does this sixth
landing of seat git44 (01:27:40Z cohort study, 02:13:14Z wave-25 study,
03:14:00Z wave-28 study, 04:27:14Z wave-32 study, 05:14:06Z wave-34
study, 06:30:08Z this wave) prove that the fifth did not? This study
answers from the gate the lander mirrors plus the landed commit itself,
tests the predecessor's caveats (never promote a lag band across waves;
state the first flip separately; do not fit pause-split bands; publish
all hub seconds) on a sixth wave, and says plainly which legs no clone
evidence can supply after the fact.

Freeze times, stated once: git wave window 2026-12-12T06:24:38Z-06:27:21Z
(163 s, 21 commits, tier M); hub flip window
2026-12-12T06:29:22Z-06:30:23Z (61 s, 21 flips, tier B); subject git
committer stamp 2026-12-12T06:26:28Z (tier M, converted from
2026-12-12T01:26:28-05:00); brief leader probe 2026-12-12T06:47:42Z
(tier B, OPEN=0 for each zeroed seat); this refill row filed
2026-12-12T06:48:17Z (row-id clock, tier D); this replay at HEAD
`406e2828` on 2026-12-12. Brief census at its freeze (tier B, quoted not
re-measured): the claimed pool was mirror-lag BURST rows (fill16b/fill5b
brief-404s) as an "other open rows" note, not a statement about the
subject row; git15 row todo (resumed 2026-12-12T06:25:08Z, seat had not
claimed yet — evidence only, not this row); the 7 HELP-blocked rows
stayed blocked (separate rows; seats git21/git29/git41 each also carry a
separate blocked row, distinct from the landed rows audited here).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git44-wave34-landing-1212.md` (git44, 2026-12-12) | The subject row's own content and its predecessor wave: wave-5 lags 168-259 s (median 207 s, 16 paired of 25), order 16/16 paired, ranked caveats incl. "publish all hub seconds", READY placeholder at line 309 | It grades the 05:14Z landing, not its own (2026-12-12T06:30:08Z); this study is that sixth cohort |
| `studies/git44-wave32-landing-1212.md` (git44, 2026-12-12) | Fourth cohort: lags 149-161 s (median 156.5 s), order 22/22 paired | Cited for the six-wave floor comparison in Findings |
| `studies/git44-wave28-landing-1212.md` (git44, 2026-12-12) | Third cohort: lags 201-217 s excl. first flip 234 s on the 03:14Z wave | Cited for the six-wave floor comparison in Findings |
| `studies/git44-wave25-landing-1212.md` (git44, 2026-12-12) and `studies/git44-fill12cohort-landing-1212.md` (git44, 2026-12-12) | Second cohort: two lag bands split by a 17 s pause at 02:13Z; first cohort at 01:27:40Z: lags 154-160 s | Cited for the six-wave floor comparison in Findings |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_fill12_cohort_completion_1210.py` (2026-12-11) and `tests/test_fill23_claim_to_land_1210.py` (2026-12-11) | Row-id `YYMMDDHHMMSS` filed clock; <=120 s committer-cluster break | Filed instant and clean 21-commit cluster used here |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded
(row-id clock).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed/claimed (row-id clock `261212052120`) | 2026-12-12T05:21:20Z | D (encoding) | A claim existed by this instant at the latest | Board-visibility time, claim author, or any SEEN/mirror second |
| 2 | Landed commit exists: `e2dd1ff6125b`, subject names git44 + t_261212052120cf9b6e, 1 file (`studies/git44-wave34-landing-1212.md`, 309 insertions) | committer 2026-12-12T06:26:28Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 3 | Landed commit is ancestor of HEAD `406e28280acd` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 6) |
| 4 | READY note (`READY <branch> <sha>`, at/by/sha) naming this commit | second, author and sha not in clone; the landed file's own READY line is the placeholder form (`studies/git44-wave34-landing-1212.md:309`) | NIC (form: M, `land_gate.py:45-47`) | Nothing alone — it is a required input shape, not evidence it occurred | Its occurrence, second, author or sha; READY->LANDED latency is therefore n/p, refused not estimated (bracket: filed->commit 3908 s, commit->hub 220 s) |
| 5 | SEEN note between previous READY and the newest READY (mirror leg); brief-404/mirror lag for this row | second not in clone; no mirror-lag leg is stated for the subject row in the brief (its mirror-lag note names the claimed pool of BURST rows generally) | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work, or any brief-404 mirror lag for this row |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T06:30:08Z | B | Position in the wave (table below); commit->hub lag 220 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | No FIX after the newest READY (K05) / first-try vs FIX-rounds | no FIX second in clone; the fill21c brief annotates no FIX round for git44 (its FIX/HELP notes concern other rows: git15 todo resumed 2026-12-12T06:25:08Z, evidence only, and the 7 HELP-blocked rows incl. the separate git21/git29/git41 blocked rows) | NIC (rule: M, `land_gate.py:134-137`; K05 in `burst/KIT_PREAMBLE.txt:28`) | Consistency with a first-try landing at the brief freeze | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Squash equivalence (READY sha vs landed sha) | branch `burst/t_261212052120cf9b6e` absent from all refs (measured 2026-12-12); landed sha `e2dd1ff6125b` | M (absence + identity) / NIC (READY sha) | PASS-ID only: same seat, slug, row id, exact allocated file | Exact >=7-char sha-prefix match (`land_gate.py:84-85,139-143`) — the READY sha died with the branch |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4, 5, 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. Intervals (derived):
filed->commit 3908 s, commit->hub 220 s, filed->hub 4128 s;
hub->leader-probe 1054 s, probe->this-row-filed 35 s, hub->this-row
1089 s.

## Wave position — 21 git commits, 21 hub-paired flips

All hub seconds tier B (brief for refill row t_26121206481703077d,
2026-12-12); commits, committer stamps and lags computed 2026-12-12 from
`git log` (tier M/D). Git position counts all 21 commits; hub pairing
covers all 21 allocated seats enumerated in the brief — no member is
left unpublished this wave. Note the label drift: the 21 landed commits
are labelled `wave34/[fill16b]` (11 seats) and `wave35/[fill23]`
(10 seats) in their subjects, while this refill brief calls the wave
wave38/[fill21c] (cycle151 replacements). Seats are named below by row
id and hub second, never by the drifting wave label.

| Git pos | Seat | Commit (M) | Committer UTC (M) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git24 (first flip) | `8a57cfb3` | 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 |
| 2 | git18 | `3d096327` | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 |
| 3 | git38 | `dd541743` | 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 |
| 4 | git21 | `b0d29177` | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 |
| 5 | git27 | `d76f22ab` | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 |
| 6 | git35 | `399f508b` | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 |
| 7 | git31 | `144e7b7d` | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 |
| 8 | git29 | `6655a05d` | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 |
| 9 | git30 | `8c88275d` | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 |
| 10 | git47 | `b89baef3` | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 |
| 11 | git41 | `7a3ba490` | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 |
| 12 | git48 | `924e5ad6` | 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 |
| 13 | git49 | `45865bad` | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 |
| 14 | git43 | `29be3404` | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 |
| 15 | git45 | `97d7b835` | 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 |
| 16 | **git44 (subject)** | **`e2dd1ff6`** | **2026-12-12T06:26:28Z** | **2026-12-12T06:30:08Z** | **220** |
| 17 | git46 | `085d5c1b` | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 |
| 18 | git50 | `bcaef9f8` | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 |
| 19 | git42 | `c3fe99be` | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 |
| 20 | git3 | `e6349b83` | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 |
| 21 | git6 (last flip) | `3ac874c7` | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 |

Checks on this table (computed 2026-12-12): git order equals hub order
for 21/21 seats (git24, git18, git38, git21, git27, git35, git31, git29,
git30, git47, git41, git48, git49, git43, git45, git44, git46, git50,
git42, git3, git6 on both clocks); committer gaps run 4-15 s; the
previous commit is 535 s before the wave (2026-12-12T06:15:43Z) and the
next is 1559 s after it (2026-12-12T06:53:20Z), so the 21-commit cluster
is clean under the <=120 s break. Paired lags run 182-284 s (n=21,
median 235 s, range 102 s; excl. first flip 182-282 s, median 233 s,
range 100 s), falling monotonically (non-increasing at every step) with
position; the subject sits at git position 16 of 21 and hub position
16 of 21, lag 220 s — 15 s below the paired median.

## Findings

1. **The subject landed first-try as far as any clone evidence can say —
   and no further.** No FIX is stated for t_261212052120cf9b6e in the
   fill21c brief (its notes name other rows: git15 todo resumed
   2026-12-12T06:25:08Z, evidence only, and the 7 HELP-blocked rows are
   separate rows, incl. the separate blocked rows of git21/git29/git41)
   and no FIX note exists in clone (tier B negative + NIC). Verdict:
   consistent with first-try, printed as such, never as a FIX-check PASS.
2. **Order survived again, and this time on the full pairing.** Git
   order equals hub order 21/21 (D on M+B) — the first git44 wave with
   no unpublished member (wave 5 managed only 16 paired of 25). The
   lander flips in commit order for every seat that can be checked,
   and now every seat can be checked. "21/21" is the strongest true
   statement, and unlike wave 5 it needs no "paired" qualifier.
3. **The sixth cohort breaks the floor again — its own floor.** Paired
   lag floors excl. first flip by wave (2026-12-12): wave 1 (01:27Z)
   154 s; wave 2 (02:13Z) 197 s; wave 3 (03:14Z) 201 s; wave 4 (04:27Z)
   149 s; wave 5 (05:14Z) 168 s; wave 6 (06:29Z, this study) 182 s. Six
   cohorts, six floors, no band survives promotion across even two
   consecutive waves. Lag is a per-wave, per-batch quantity; that is
   still the only cross-wave statement the data supports.
4. **The first-flip outlier is gone — the step is 2 s.** Wave 5's
   position-1 lag (git43, 259 s) stood 49 s above the next paired lag;
   wave 6's position-1 lag (git24, 284 s) stands only 2 s above the
   next (git18, 282 s), the smallest opening step in the wave, while
   still sitting 49 s above the median (235 s) purely by drift. Git24's
   commit is not isolated (4 s gap to git18, the wave minimum). The
   "first flip always pays" and "never pays" rules have now each fitted
   and failed in alternating waves; position 1 is arithmetic, not a
   mechanism, and must be stated separately without being styled an
   outlier until its step is measured.
5. **Lag falls down-wave because the hub span is narrower than the git
   span.** Git window 163 s vs hub window 61 s (2026-12-12, M+B), so
   paired lags drift 284 -> 182 s monotonically. The two largest steps
   (git50 216 s -> git42 204 s after a 15 s committer gap with only a
   3 s hub gap; git42 204 s -> git3 191 s after a 15 s committer gap
   with only a 2 s hub gap) are exactly that span arithmetic at the
   wave's maximum git gaps. A pause-split band fitted to either step
   would describe this wave's clocks, not a lander rule; with a maximum
   git gap of 15 s there is no pause to split on in any case.
6. **Refill was slower this wave, and measured.** Subject hub flip
   06:30:08Z -> leader probe 06:47:42Z (1054 s, OPEN=0 per seat, tier B)
   -> this study's row filed 06:48:17Z (1089 s after the flip, 35 s
   after the probe, tier D). Wave 5 refilled in 409 s to its probe;
   wave 6 took 1054 s. The zeroed git44 seat still held a new open row
   about eighteen minutes after its landing — the fill21c mechanism
   working as briefed, on stated clocks, at more than twice wave 5's
   latency. No cause is stated in clone evidence and none is invented
   here.
7. **Three denominators collapse to one this wave: 21/21/1.** Wave = 21
   git commits (M) = 21 brief flips (B); hub-paired seconds = 21 (B);
   the subject's basis is 1 landed commit (M). "Git position 16 of 21",
   "hub position 16 of 21" and "46 s into the 61 s hub window" are each
   true under their own name and clock, and for once the git and hub
   ranks coincide because the pairing is complete. Quoting any of these
   bare under another's name remains wrong in general.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha, author, second), SEEN second, FIX-check
   result, branch head sha — before the burst branch dies. Six
   consecutive git44 waves (2026-12-12) now prove the same cost: the
   READY sha, SEEN second and FIX check are NIC forever from clone
   evidence, and only the landed commit survives.
2. **Publish all hub seconds per wave — kept this wave, make it the
   rule, not the allocation.** Wave 6 enumerated 21 of 21 (2026-12-12,
   tier B) after wave 5 regressed to 16 of 25, and that single change
   is what lets Finding 2 be stated without a qualifier. A brief that
   publishes only its allocated subset forces every order and band
   claim to shrink to "paired"; publish the wave, then allocate.
3. **Report lag per wave, with the first flip stated separately.**
   Wave 6: 182-284 s (median 235 s, first flip 284 s, +2 s above the
   next paired lag — no outlier step) (2026-12-12, D). Never promote
   any band across waves — floors excl. first flip 154 -> 197 -> 201 ->
   149 -> 168 -> 182 s across the six 2026-12-12 waves refute it in
   both directions.
4. **Do not fit pause-split bands per wave.** Wave 2's 17 s pause split
   its lags; waves 4-6's steps are git-span-minus-hub-span arithmetic
   (wave 6: 163 s vs 61 s, max git gap 15 s, 2026-12-12, D). Split only
   where the lag data itself steps before any pause exists, and say
   which span did it.
5. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Here:
   PASS-ID, gate legs reconstructed, strict leg unverifiable. Never
   merge them into one "verified".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git44-wave34-landing-1212.md` (subject's own landed study: wave-5 band 168-259 s median 207 s, order 16/16 paired of 25, ranked caveats, READY placeholder at line 309) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git44-wave32-landing-1212.md` (fourth cohort: 149-161 s median 156.5 s), `studies/git44-wave28-landing-1212.md` (third cohort: 201-217 s excl. first flip 234 s), `studies/git44-wave25-landing-1212.md` (second cohort: pause-split bands) and `studies/git44-fill12cohort-landing-1212.md` (first cohort: 154-160 s) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 45-47, 84-85, 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `burst/KIT_PREAMBLE.txt` lines 16 and 28 (FIRST-GO 5-part STUDY note; K05 FIX-after-READY rule) | 2026-12-12 | method (within 2y) |
| S5 | `tests/test_fill12_cohort_completion_1210.py` (<=120 s cluster break) and `tests/test_fill23_claim_to_land_1210.py` (row-id filed clock) | 2026-12-11 | tool (within 60d) |
| S6 | This round's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (wave of 21 commits 06:24:38Z-06:27:21Z, subject commit `e2dd1ff6125b` resolve/ancestor/subject/files, branch absence from all refs, UTC conversions, order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for refill row t_26121206481703077d (hub tier B: 61 s flip window 2026-12-12T06:29:22Z-06:30:23Z, all 21 enumerated LANDED seconds incl. subject 06:30:08Z and first/last flips git24/git6, leader probe 2026-12-12T06:47:42Z OPEN=0 per seat, git15 todo resumed 06:25:08Z evidence only, 7 HELP-blocked separate incl. git21/git29/git41 separate blocked rows) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S3, S5-S8 are within 60 days of 2026-12-12,
method source S4 within 2 years. Hub note seconds (claim/SEEN/mirror/READY/
FIX) are absent (NIC) wherever graded above; nothing hub-side was
re-measured in this clone, and no number above rests on an invented
timestamp.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one second,
  the committer column (21/21 at 2026-12-12T06:27:21Z, M) keeps completion
  standing; that row's lag and the order claim would need restating.
- The subject's READY/SEEN/FIX note chain is n/p in this clone — refused
  above, never estimated. Filed instant uses the row-id issuer clock,
  not board-visibility time.
- Wave labels drift (commits labelled wave34/wave35, brief wave38): seat
  identity above rests on row ids in commit subjects paired to brief row
  ids, never on the wave label. A reader searching git history for
  "wave38" commits will find none.
- Wave 6's positional lag drift (-102 s = hub span 61 s minus git span
  163 s, 2026-12-12) is arithmetic, not mechanism: why the committer
  spread the commits wider than the hub spread the flips has no evidence
  in clone. It is reported as the drift's size, not explained.
- Refill latency more than doubled wave-to-wave (probe at +1054 s vs
  +409 s, 2026-12-12, tier B/D): whether that is probe cadence, brief
  filing, or seat-claim timing is not separable from clone evidence.
  Finding 6 reports the interval, not a cause.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave38-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git44-wave38-landing-1212.md --today 2026-12-12` must exit 0;
`git status` shows only this file added by this row.

## READY line

DONE WHEN: evidence table (subject chain with tiers + 21-row wave table
with timestamps and stated freezes), >=5 dated sources, ranked conclusion
(first = do first), git status shows only this studies file added by this
row, suite green.
READY burst/t_26121206481703077d <sha in row READY note>
