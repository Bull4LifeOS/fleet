# SL-GOAL study: git7 in the 25-wave landing 02:12:49Z-02:13:47Z (fill24) — rank 21 of 24 allocated on both clocks, lag 198 s in the second subcluster

Slug: `git7-wave25-landing-1212` · Study date: 2026-12-12 · Seat: git7 · Row: t_2612120224157b21d3 · Subject row: t_2612120150154bce6c

FILES: studies/git7-wave25-landing-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git7-wave25-landing-1212.md` auditing this seat's
  just-landed row `t_2612120150154bce6c` (brief-stated done 2026-12-12T02:13:38Z):
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Done-when: evidence table with timestamps + LANDED sha, >=5 dated
  sources, ranked conclusion, brief CHECK passes, `git status` shows only this one
  studies file added, READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, git-first. This seat's subject deliverable
  `studies/git7-feeder-landing-1212.md` (commit `fbebe4d7db88`, 2026-12-12) already
  fixes the three-clock discipline this audit reuses, and the same-wave analog
  `studies/git37-wave25-landing-1212.md` (commit `2c669cccb9c8`, 2026-12-12) fixes the
  wave-table shape. What no prior file holds: git7's own rank and lag inside the
  2026-12-12T02:09:18Z-02:10:27Z commit window / 2026-12-12T02:12:49Z-02:13:47Z LANDED
  wave, the squash check on `fbebe4d7db88`, and the placeholder-READY finding in the
  subject file. Gap = this seat's chain audit, measured from git committer clocks
  (Tier A, this clone) separated from brief-supplied LANDED clocks (Tier B).
- DATA: measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Stand-down first: allocated file
  absent, `git log --all -- studies/git7-wave25-landing-1212.md` empty — slug free,
  brief CHECK red first (grep exit 2, 2026-12-12). All 24 brief LANDED seconds joined
  to the 25 commits of the window by row id in the commit subject; lags are stdlib
  `datetime` subtractions run this session. No board DB in clone: SEEN/BURST/mirror
  notes and the READY instant are not in evidence and stay unknown, never estimated.
  Freeze: leader probe 2026-12-12T02:24:04Z (OPEN=0 per seat, fill24 brief).
  `tools/test_study_door.py` named in FIRST-GO does not exist in this checkout
  (`tools/` holds `study_freshness_check.py`), so per in-tree precedent
  (`studies/git7-feeder-landing-1212.md:139`, 2026-12-12) the STUDY note ships here.
- PLAN: (1) verify stand-down + slug free; (2) replay the wave window from git
  (commit clock, parent chain, files); (3) join brief LANDED seconds by row id,
  compute lags/ranks/gaps with tiers labelled; (4) audit git7's chain leg by leg,
  squash-verify `fbebe4d7db88` against parent diff + HEAD blob; (5) state
  READY->LANDED and first-try honestly (unknown where the clone is silent);
  (6) ranked conclusion; (7) checker re-runs brief CHECK, freshness tool, full suite.
- DONE-10/10: file exists; evidence table carries row id + timestamps + LANDED sha
  with clock quality per row; >=5 dated sources inside thresholds (freshness tool
  exits 0 at --today 2026-12-12); `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  ranked conclusion first item = do first; `git status` shows only
  `studies/git7-wave25-landing-1212.md` added by this row; READY line carries
  branch + sha resolving to a commit listing this file; full suite green.

## Question

Where exactly does git7's landed row `t_2612120150154bce6c` sit in the
2026-12-12T02:12:49Z-02:13:47Z burst_lander wave, what does its note chain prove
and not prove (READY instant/sha, first-try), is the landed squash
`fbebe4d7db88` the content the subject file describes, and which audit lesson
should the next seat act on first?

Definitions (three clocks, never pooled):

- **Commit clock** = committer time of the landing commit on main, UTC from git
  (`%cI` converted from -05:00). Tier A: re-runnable here.
- **LANDED clock** = board LANDED-note instant quoted in the fill24 brief
  allocations. Tier B: brief-supplied; no board DB in this clone.
- **READY clock** = instant of the row's READY note. Not in this clone for this
  row — unknown, never derived.
- **Id clock** = filing instant decoded from the row id prefix
  (`t_` + YYMMDDHHMMSS). Tier D: derived, labelled wherever used; not a note.
- **Lag** = LANDED minus commit, a labelled cross-tier difference, not work time.

Freeze times: wave commit window 2026-12-12T02:09:18Z-2026-12-12T02:10:27Z
(Tier A); allocated LANDED window 2026-12-12T02:12:49Z-02:13:47Z, 58 s (Tier B);
leader probe 2026-12-12T02:24:04Z with OPEN=0 per seat (Tier B, fill24 brief);
this replay at HEAD `a6c08562fa2b` on 2026-12-12, committer 2026-12-12T02:53:28Z.

## Evidence table — git7 chain audit, tiers kept separate

| Link | Evidence | Instant / value | Tier · quality |
|---|---|---|---|
| Row filed | id `t_2612120150154bce6c` decodes to 2026-12-12T01:50:15Z; subject commit subject names seat git7 + this row id | 2026-12-12T01:50:15Z | Tier D (id decode), corroborated by Tier A subject |
| SEEN / BURST / mirror notes | repo grep `t_2612120150154bce6c`: only `studies/git7-feeder-landing-1212.md:4,154` (2026-12-12) | not in evidence | honest negative — board notes not in clone |
| READY note text | `studies/git7-feeder-landing-1212.md:154` (2026-12-12): `READY burst/t_2612120150154bce6c <sha-of-this-commit>` | instant not quoted anywhere in clone | Tier A text; sha is a placeholder, never a real branch sha |
| READY sha resolves? | placeholder `<sha-of-this-commit>` names no object at all | not resolvable by construction | Tier A negative — branch equivalence unverifiable here |
| FIX rounds | no FIX text for this row in clone or in fill24 brief allocations (contrast git14/git41 round-2 rows, FIX seconds brief-stated 2026-12-12) | none stated | Tier B negative; board first-try stays unknown |
| Commit (squash landing) | `fbebe4d7db8816c4fced5878e6aec044901798bb` subject `SL-GOAL study git7-feeder-landing-1212 [fill21] (burst agent git7, row t_2612120150154bce6c)`, parent `309d0ba673cb` (git50), 1 file, 154 insertions | committer 2026-12-12T02:10:20Z | Tier A |
| LANDED note | fill24 brief allocation: git7 `t_2612120150154bce6c` done 2026-12-12T02:13:38Z | 2026-12-12T02:13:38Z | Tier B (brief) |
| Lag | stdlib subtraction this run: 02:13:38Z - 02:10:20Z | **198 s** (allocated range 197-212 s, bimodal — see wave table) | cross-tier labelled |
| Squash contents | `git show --stat fbebe4d7db88`: `studies/git7-feeder-landing-1212.md \| 154 ++++`; blob `b65d27997dd5` identical in `fbebe4d7db88` and at HEAD `a6c08562fa2b`; `git merge-base --is-ancestor fbebe4d7db88 HEAD` = yes | landed file = subject file, unchanged since | Tier A |

## Wave replay — 25 commits, 24 allocated LANDED seconds

All 25 window commits resolved this run (2026-12-12). Commit order and LANDED
order are identical for the 24 allocated rows (24/24 same rank pairs). The commit
window holds one extra: git2's `SL-PLAN round 28` commit `fcef317fe36b` at
2026-12-12T02:09:23Z (3rd commit), which has no LANDED second in the fill24
allocations. Denominators are therefore kept separate: git7 is **21st of 24
allocated** on both clocks and **22nd of 25** in the commit window — never
"22nd of 24".

| Rank alloc. | Seat · row | Landed sha (12) | Commit (A) 2026-12-12 | LANDED (B) 2026-12-12 | Lag |
|---|---|---|---|---|---|
| 1 | git42 · t_261212013327a15f12 | `fc96b6a1cf25` | 02:09:18Z | 02:12:49Z | 211 s |
| 2 | git14 · t_2612120048395b90af | `22575e3c6fb1` | 02:09:21Z | 02:12:51Z | 210 s |
| — | git2 plan · t_261212015250a40174 (extra, no alloc. LANDED) | `fcef317fe36b` | 02:09:23Z | — | — |
| 3 | git47 · t_2612120133339631fc | `8aa3610236b6` | 02:09:26Z | 02:12:55Z | 209 s |
| 4 | git37 · t_261212013323ec7403 | `2c669cccb9c8` | 02:09:28Z | 02:12:58Z | 210 s |
| 5 | git35 · t_261212013322d4c9b7 | `f3dae454da97` | 02:09:30Z | 02:13:00Z | 210 s |
| 6 | git41 · t_26121200484947d669 | `e6120e826a01` | 02:09:31Z | 02:13:02Z | 211 s |
| 7 | git11 · t_26121201281266665c | `b7d848f963f5` | 02:09:33Z | 02:13:04Z | 211 s |
| 8 | git48 · t_261212013335926c3e | `d9d1d007d869` | 02:09:35Z | 02:13:07Z | 212 s |
| 9 | git16 · t_261212013311fb12f9 | `2b656b1f557e` | 02:09:38Z | 02:13:10Z | 212 s |
| 10 | git33 · t_261212012819097bfa | `756923c60c3e` | 02:09:40Z | 02:13:12Z | 212 s |
| 11 | git44 · t_2612120133301df703 | `c4e817eaac48` | 02:09:42Z | 02:13:14Z | 212 s |
| 12 | git18 · t_2612120128158eb316 | `b067e24b512f` | 02:09:59Z | 02:13:17Z | 198 s |
| 13 | git45 · t_2612120128241e591c | `9be0535ec56a` | 02:10:02Z | 02:13:20Z | 198 s |
| 14 | git17 · t_26121201281402fb03 | `a8935644e53a` | 02:10:04Z | 02:13:22Z | 198 s |
| 15 | git43 · t_261212013328f73331 | `23f986fb4e50` | 02:10:06Z | 02:13:24Z | 198 s |
| 16 | git36 · t_261212012820a548f9 | `eaa42a5802a5` | 02:10:09Z | 02:13:26Z | 197 s |
| 17 | git46 · t_26121201333145ff32 | `8722803c43eb` | 02:10:11Z | 02:13:29Z | 198 s |
| 18 | git49 · t_261212015040e99078 | `9b686e2a19b7` | 02:10:13Z | 02:13:31Z | 198 s |
| 19 | git20 · t_2612120133133ac6ba | `9bea0b464db5` | 02:10:15Z | 02:13:33Z | 198 s |
| 20 | git50 · t_261212015041802af6 | `309d0ba673cb` | 02:10:18Z | 02:13:35Z | 197 s |
| **21** | **git7 · t_2612120150154bce6c** | **`fbebe4d7db88`** | **02:10:20Z** | **02:13:38Z** | **198 s** |
| 22 | git34 · t_2612120133200ac05e | `44d01fa0a3cb` | 02:10:22Z | 02:13:40Z | 198 s |
| 23 | git38 · t_26121201503814bc16 | `7fcf00f04ae2` | 02:10:24Z | 02:13:42Z | 198 s |
| 24 | git32 · t_26121201331887afee | `02e686ebcb7e` | 02:10:27Z | 02:13:47Z | 200 s |

Commit gaps in window order (s): 3,2,3,2,2,1,2,2,3,2,2,**17**,3,2,2,3,2,2,2,3,2,2,2,3
(span 69 s). LANDED gaps for the 24 allocated (s): 2,4,3,2,2,2,3,3,2,2,3,3,2,2,2,3,2,2,2,3,2,2,5
(span 58 s, 2026-12-12T02:12:49Z-02:13:47Z). Lags are **bimodal**: allocated
ranks 1-11 run 209-212 s (median 211 s, n=11); ranks 12-24 run 197-200 s
(median 198 s, n=13). The step sits exactly at the single 17 s commit gap
(git44 02:09:42Z -> git18 02:09:59Z, 2026-12-12). The pooled mean (203.9 s,
n=24) describes no actual subcluster and must not be quoted as the wave lag.

Cohort context at freeze (Tier B, fill24 brief, probe 2026-12-12T02:24:04Z):
30 READY rows still awaited verdicts (READYs 2026-12-12T02:04Z-02:14Z); git15's
row was PAUSED with a separate FIX row (not touched here, evidence only); 7
HELP-blocked rows stayed blocked. None of these is in the 24-row denominator
above.

READY->LANDED latency: **not computable from this clone** — the READY instant
is not quoted in the subject file or anywhere else in-repo. Computable
neighbours (labelled, never substituted): commit->LANDED lag 198 s; id-clock
filed 2026-12-12T01:50:15Z -> commit 2026-12-12T02:10:20Z = 1205 s (Tier D->A);
id-clock filed -> LANDED 2026-12-12T02:13:38Z = 1403 s (Tier D->B). Any
READY->LANDED number for this row would be invented; it is left unknown.

First-try: **unknown from board evidence, no retry in git evidence.** One
landed commit carries this row (`fbebe4d7db88`), the subject file carries a
single READY line with no FIX text, and the fill24 brief gives git14/git41
explicit round-2 FIX->READY chains in this same wave but none for git7. That
proves "no second landing and no stated FIX", not "first board try".

Squash equivalence, verified not assumed: `fbebe4d7db88` is a single-parent
commit on the wave's first-parent chain (parent git50 `309d0ba673cb` at
2026-12-12T02:10:18Z, child git34 `44d01fa0a3cb` at 2026-12-12T02:10:22Z), its
diff vs parent is exactly the subject study file (154 insertions, 0 other
files), its blob `b65d27997dd5` is byte-identical at HEAD `a6c08562fa2b`, and
it is an ancestor of HEAD. The branch object behind the READY line cannot be
re-diffed: the subject file's READY line carries the placeholder
`<sha-of-this-commit>`, not a sha. Equivalence of the *landed content* to the
file on main is proven; equivalence to the deleted branch is unverifiable.

## Findings

1. **git7 is 21st of 24 allocated on both clocks, in the second lag subcluster.**
   Commit 2026-12-12T02:10:20Z (Tier A) and LANDED 2026-12-12T02:13:38Z
   (Tier B) rank identically (21/24 allocated, 22/25 commits). Lag 198 s =
   the median of ranks 12-24 (197-200 s) and 13 s below the first
   subcluster's median (211 s). First-parent neighbours sandwich it at 2 s on
   each side on the commit clock (git50 `309d0ba673cb` before, git34
   `44d01fa0a3cb` after).
2. **The wave lag is bimodal; the pooled mean is a fiction.** One 17 s commit
   gap (git44 -> git18, 2026-12-12) splits lags 209-212 s (n=11, median 211 s)
   from 197-200 s (n=13, median 198 s) while LANDED gaps stay 2-5 s. This is
   consistent with the lander pausing ~17 s between two squash passes
   (inference from committer stamps, labelled as such) — LANDED rank measures
   queue position, never agent speed, and a single mean lag (203.9 s) would
   misstate every row in the wave.
3. **The subject READY line records no sha — placeholder, not evidence.** The
   landed file's only READY text (`studies/git7-feeder-landing-1212.md:154`,
   2026-12-12) is `READY burst/t_2612120150154bce6c <sha-of-this-commit>`.
   Unlike the predecessor wave's dangling real sha (`7c8577948d25`,
   `studies/git7-feeder-landing-1212.md:33`), here there is nothing to resolve:
   branch-vs-landed equivalence is permanently unverifiable from the clone,
   and only the landed-sha + blob check (Tier A) carries the landing.
4. **Git identity for the subject is clean and single-file.** `fbebe4d7db88`
   resolves, sits on the first-parent chain between its allocated neighbours,
   is an ancestor of HEAD `a6c08562fa2b`, adds only the subject study
   (154 insertions), and its blob is unchanged at HEAD. No wrong-row or
   extra-file landing hides in this row.
5. **READY->LANDED and board first-try stay honestly unknown.** No READY
   instant, SEEN/BURST note, or FIX note for `t_2612120150154bce6c` exists
   in-clone (grep: only the subject file's own lines 4 and 154, 2026-12-12).
   The lander gate legs (`superleader/land_gate.py:110-159`, 2026-12-09) —
   newest READY, sha prefix-match, SEEN in window, no later FIX — are
   reconstructable as a required proof set, not observable as occurrences.

## Ranked conclusion (first = do first)

1. **Split every wave lag at its pauses before quoting any centre.** Recount
   first: sort commit gaps; if a gap exceeds ~3x the median gap (here 17 s vs
   2 s), report subclusters (209-212 s median 211 s, n=11; 197-200 s median
   198 s, n=13) and never the pooled mean. A pooled "average lag" for this
   wave would be wrong for all 24 rows.
2. **Record the real READY sha (and READY/SEEN seconds) in the landed file.**
   A `<sha-of-this-commit>` placeholder (`studies/git7-feeder-landing-1212.md:154`,
   2026-12-12) destroys branch-equivalence proof at landing time; the real
   branch head costs one line and is unrecoverable after the branch dies.
3. **State the denominator before any rank.** This window is 25 commits but 24
   allocated LANDED seconds (git2 plan `fcef317fe36b`, 2026-12-12T02:09:23Z,
   has no allocation second): write "21 of 24 allocated (22 of 25 commits)",
   never a bare ordinal.
4. **Keep clocks tiered and pair by row id.** Commit (A), LANDED (B), id-decode
   (D) instants are different clocks; git7's lag is a labelled cross-tier
   198 s, its READY->LANDED latency is unknown (NIC), and pairing rests on
   the row id in the commit subject, not on clock proximity.
5. **Squash-verify the landed sha before interpreting position.** Resolve it,
   check parent diff (1 file here) + blob identity at HEAD + ancestry; only
   then read rank/lag as queue evidence. (`fbebe4d7db88` passes all three,
   2026-12-12.)

## Sources

Reference date: 2026-12-12 (study date above). Thresholds: tool/model/api
60 days, method 2 years (`tools/study_freshness_check.py:4-8`, 2026-12-12).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill24 brief for row t_2612120224157b21d3 (allocations: 24 LANDED seconds incl. git7 02:13:38Z; probe OPEN=0; 30 READY awaiting verdicts) | 2026-12-12 | git7 allocation `t_2612120150154bce6c`; probe 2026-12-12T02:24:04Z | tool (60d) | Tier B LANDED clocks, wave membership, freeze, cohort state |
| 2 | Wave git replay, this clone at HEAD `a6c08562fa2b` (committer clocks, parents, stats) | 2026-12-12 | commits `fc96b6a1cf25`..`02e686ebcb7e`, span 2026-12-12T02:09:18Z-02:10:27Z | tool (60d) | Tier A commit clocks, gaps, order, lag arithmetic |
| 3 | Subject landed study (this seat's fill21 deliverable) | 2026-12-12 | commit `fbebe4d7db88`, `studies/git7-feeder-landing-1212.md:4,33,139,154` | tool (60d) | READY placeholder text, clock discipline, dangling-sha contrast |
| 4 | Same-wave analog study (git37, fill17) | 2026-12-12 | commit `2c669cccb9c8`, `studies/git37-wave25-landing-1212.md` | tool (60d) | Wave-table shape, gate-leg grading (NIC discipline) |
| 5 | Predecessor landing audited by the subject (this seat, fill19) | 2026-12-12 | commit `fd738b38feb9` at 2026-12-12T01:39:54Z, `studies/overnight-feeder-lands-1210.md` | tool (60d) | Seat's prior-wave lag pattern (177-182 s), READY-line precedent |
| 6 | Landing gate mirror (`decide()`: newest READY, sha prefix-match, SEEN in window, no later FIX) | 2026-12-09 | commit `2bc54545dafc`, `superleader/land_gate.py:110-159` | tool (60d) | Required proof set the lander mirrors; legs graded NIC above |
| 7 | Dating spec | 2026-12-10 | commit `1a4a4c6cc213`, `tools/study_freshness_check.py:4-8,30` | tool (60d) | Freshness thresholds in CHECK below |
| 8 | Kit preamble (K05 FIX-after-READY hold; FIRST-GO STUDY-note rule) | 2026-12-10 | commit `fa806a7c952b`, `burst/KIT_PREAMBLE.txt` | method (2y) | First-try/FIX reading; STUDY-note placement |

Foundational (not counted above): interval arithmetic over named instants
(stdlib `datetime`); a rank preserved on two clocks proves queue order, not
causation — definitions, any age.

## Risks and limits

- Tier B dependence: all LANDED instants, the 2026-12-12T02:24:04Z probe, and
  the cohort counts (30 READY awaiting verdicts, 7 HELP-blocked) come from the
  fill24 brief; the board itself is not in this clone. If a board export
  contradicts a brief second, Tier A replay above stands and only the lag
  column and ranks-by-LANDED change.
- The git2-plan extra commit has no allocation LANDED second in the brief, so
  its lag is unstated; it affects only the 25-commit denominator, never the
  24-row allocated ranks.
- READY/SEEN/FIX unknowns are structural here (no board fetch), not evidence
  of absence on the board. The 17 s pause interpretation (two squash passes)
  is an inference from committer stamps, labelled in Finding 2.
- Scope: timing/attribution audit only; it does not judge the subject study's
  content.

## Row handoff note

- Prior work reused: subject study `studies/git7-feeder-landing-1212.md`
  (commit `fbebe4d7db88`), same-wave analog `studies/git37-wave25-landing-1212.md`
  (`2c669cccb9c8`), predecessor `studies/overnight-feeder-lands-1210.md`
  (`fd738b38feb9`), gate `superleader/land_gate.py` (`2bc54545dafc`).
- Gap researched: git7's chain + rank in the 2026-12-12T02:09:18Z-02:13:47Z
  wave — 21/24 allocated on both clocks, lag 198 s (second subcluster,
  197-200 s), squash-verified, READY line a placeholder with no resolvable sha.
- First executable step (follow-up): none required for this row; ranked item 1
  (split lags at pauses) is the recipe for the next wave audit.
- Only file changed: `studies/git7-wave25-landing-1212.md` (new).

## FILES

studies/git7-wave25-landing-1212.md (new, this file only)

## CHECK

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave25-landing-1212.md` (must print >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/git7-wave25-landing-1212.md --today 2026-12-12` (must exit 0)
CHECK (replay): `git show -s --format='%H %s' fbebe4d7db88` + wave span 2026-12-12T02:09:18Z-02:10:27Z (25 commits)
CHECK (suite): `python3 -m pytest -q`

## READY line

READY burst/t_2612120224157b21d3 <sha-of-this-commit>
