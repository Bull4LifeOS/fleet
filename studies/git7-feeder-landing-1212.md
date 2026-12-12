# SL-GOAL study: git7 feeder landing 01:42:54Z (fill21) — one study file, median of the 23-wave, lag exactly 180 s

Study date: 2026-12-12
Seat: git7 · Row: t_2612120150154bce6c · Slug: `git7-feeder-landing-1212`
Landed row audited: t_26121200483046f401 · LANDED sha `fd738b38feb9` · LANDED 2026-12-12T01:42:54Z

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git7-feeder-landing-1212.md` auditing this seat's landed row `t_26121200483046f401` (LANDED `fd738b38feb9` at 2026-12-12T01:42:54Z): its full note chain (SEEN/BURST/mirror -> READY at/by -> LANDED note sha/at), READY->LANDED latency, first-try or not, then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when: evidence table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion, brief CHECK passes, `git status` shows only this one studies file added, READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, git-first. This seat's landed deliverable `studies/overnight-feeder-lands-1210.md` (commit `fd738b38feb9`, 2026-12-12) already fixes the three-clock discipline this audit reuses. What no prior file holds: the 2026-12-12T01:39:23Z-01:43:19Z 23-wave replay itself, git7's rank inside it, and the squash check on the predecessor's READY sha. Gap = the wave replay + chain audit, measured from git committer clocks (Tier A, this clone) separated from brief-supplied LANDED clocks (Tier B).
- DATA: measured this run at HEAD `73d19559f212` (committer 2026-12-12T01:52:47Z). Stand-down first: `studies/git7-feeder-landing-1212.md` absent, no `*1212*` slug in `studies/` — slug free. All 23 brief-quoted LANDED shas resolved in this clone; committer clocks + files-touched read per commit; lags are stdlib `datetime` subtractions run this session (commit span 54 s, LANDED span 55 s, lags 177-182 s, mean 180.0 s). No board DB in this clone: SEEN/BURST/mirror notes and the READY instant are not in evidence and stay unknown, never estimated. Freeze: leader probe 2026-12-12T01:49:57Z (OPEN=0 per seat, fill21 brief).
- PLAN: (1) verify stand-down + slug free; (2) replay the 23-wave from git (commit clock, landed clock, lag, order); (3) audit git7's chain row by row with clock tiers, squash-verify `fd738b38feb9` against its parent and HEAD blob; (4) state READY->LANDED and first-try honestly (unknown where the clone is silent); (5) rank landing-audit recipes on stated criteria; (6) checker re-runs brief CHECK, freshness tool, full suite.
- DONE-10/10: file exists; evidence table carries row id + timestamps + LANDED sha with clock quality per row; >=5 dated sources inside thresholds (freshness tool exits 0 at --today 2026-12-12); `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; ranked conclusion first item = do first; `git status` shows only `studies/git7-feeder-landing-1212.md` added; READY line carries branch + sha resolving to a commit listing this file; full suite green.

## Question

Where exactly does git7's landed row `t_26121200483046f401` sit in the 2026-12-12 01:42:24Z-01:43:19Z burst_lander wave of 23, what does its note chain prove and not prove (READY instant, first-try), is the brief's LANDED sha `fd738b38feb9` the squash of the predecessor READY, and which audit recipe should the next seat run first?

Definitions (three clocks, never pooled):

- **Commit clock** = committer time of the landing commit on main, UTC from git (`%ct`). Tier A: re-runnable here.
- **LANDED clock** = board LANDED-note instant quoted in the fill21 brief allocations. Tier B: brief-supplied; no board DB in this clone.
- **READY clock** = instant of the row's READY note. Not in this clone for this row (see chain audit) — unknown, never derived.
- **Lag** = LANDED minus commit, a labelled cross-tier difference, not a duration of work.
- **Freeze** = leader probe 2026-12-12T01:49:57Z. HEAD `73d19559f212` (2026-12-12T01:52:47Z) is a boundary check only.

## Evidence table — git7 chain audit, tiers kept separate

| Link | Evidence | Instant / value | Tier · quality |
|---|---|---|---|
| Row created (fill19) | commit subject tag `[fill19]`, row `t_26121200483046f401` in `fd738b38feb9` | filed before the 2026-12-12T00:47Z census the deliverable studies | Tier A subject; filing instant not in clone |
| SEEN / BURST / mirror notes | repo grep `t_26121200483046f401`: only `studies/overnight-feeder-lands-1210.md:4,76,158` | not in evidence | honest negative — board notes not fetched here |
| READY note | `studies/overnight-feeder-lands-1210.md:158`: `READY burst/t_26121200483046f401 7c8577948d25` | instant not quoted anywhere in clone | Tier A text; READY instant unknown |
| READY sha resolves? | `git cat-file -t 7c8577948d25` -> `fatal: Not a valid object name` (this run) | dangling in this clone | Tier A negative |
| Commit (squash landing) | `fd738b38feb9` subject `SL-GOAL study overnight-feeder-lands-1210 [fill19] (burst agent git7, row t_26121200483046f401)`, parent `3c742d487693` (git23), 1 file, 158 insertions | committer 2026-12-12T01:39:54Z | Tier A |
| LANDED note | fill21 brief allocation: `LANDED fd738b38feb9 01:42:54Z` on 2026-12-12 | 2026-12-12T01:42:54Z | Tier B (brief) |
| Lag | stdlib subtraction this run: 01:42:54Z - 01:39:54Z | **180 s** (wave range 177-182 s, mean 180.0 s, n=23) | cross-tier labelled |
| Squash contents | `git show --stat fd738b38feb9`: `studies/overnight-feeder-lands-1210.md \| 158 ++++`; blob `cdf7ca0154ef` identical in `fd738b38feb9` and at HEAD (`git diff fd738..HEAD` on the file = 0 lines) | landed file = predecessor file, unchanged since | Tier A |

READY->LANDED latency: **not computable from this clone** — the READY instant is not quoted in the predecessor file or anywhere else in-repo, so no latency is stated. The computable neighbours are the wave's commit->LANDED lag (180 s for git7) and the predecessor study's own lag pattern on its quoted rows (107-141 s, `studies/overnight-feeder-lands-1210.md:58`, 2026-12-12). Any READY->LANDED number for this row would be invented; it is left unknown.

First-try: **unknown from board evidence, no retry in git evidence.** One landed commit carries this row (`fd738b38feb9`), the seat has exactly one landing in the 23-wave (contrast git1/git2, two each in the same brief), and the predecessor file carries a single READY line with no FIX text in-clone. That proves "no second landing and no in-repo FIX", not "first board try" — the board chain is not in this clone.

Squash equivalence, verified not assumed: `fd738b38feb9` is a single-parent commit on the wave's first-parent chain (parent git23 `3c742d487693`, child git50 `36fcd0ae3e73` at 2026-12-12T01:39:56Z), its diff vs parent is exactly the predecessor study file (158 insertions, 0 other files), and that blob is byte-identical at HEAD. The original branch object `7c8577948d25` named in the READY line is absent from this clone, so equivalence to the *branch* cannot be re-diffed here; equivalence of the *landed content* to the file the READY line describes is proven by the blob match.

## Evidence table — the 23-wave replay (commit clock Tier A, LANDED clock Tier B)

All 23 brief shas resolved this run. Commit order and LANDED order are identical (23/23 same rank pairs); git7 is 13th of 23 on both clocks — the exact median.

| Rank (both clocks) | Seat · row | Landed sha | Commit clock (UTC) | LANDED clock (UTC) | Lag |
|---|---|---|---|---|---|
| 1 | git9 · t_261211215248a03303 | `6e1880cfd509` | 2026-12-12T01:39:23Z | 2026-12-12T01:42:24Z | 181 s |
| 2 | git49 · t_26121200460082ac25 | `98f054574295` | 2026-12-12T01:39:25Z | 2026-12-12T01:42:26Z | 181 s |
| 3 | git38 · t_2612120045479e722b | `8be1396346d5` | 2026-12-12T01:39:27Z | 2026-12-12T01:42:29Z | 182 s |
| 4 | git22 · t_261212004522a56b25 | `f7a66787a5b7` | 2026-12-12T01:39:30Z | 2026-12-12T01:42:31Z | 181 s |
| 5 | git2 · t_261212004825b55676 | `159dda8d6eb3` | 2026-12-12T01:39:33Z | 2026-12-12T01:42:34Z | 181 s |
| 6 | git28 · t_261212004534edfc3a | `5b8b09c47b64` | 2026-12-12T01:39:36Z | 2026-12-12T01:42:36Z | 180 s |
| 7 | git27 · t_261212004532878223 | `a5d18746708a` | 2026-12-12T01:39:39Z | 2026-12-12T01:42:39Z | 180 s |
| 8 | git25 · t_2612120045285e5d92 | `87faff5f5fa3` | 2026-12-12T01:39:41Z | 2026-12-12T01:42:41Z | 180 s |
| 9 | git26 · t_261212004530ec9689 | `21ebbb8d138f` | 2026-12-12T01:39:45Z | 2026-12-12T01:42:44Z | 179 s |
| 10 | git12 · t_26121200483698e2e4 | `be3d159d8780` | 2026-12-12T01:39:48Z | 2026-12-12T01:42:47Z | 179 s |
| 11 | git1 · t_2612120048236faaa1 | `e3486638b0cb` | 2026-12-12T01:39:50Z | 2026-12-12T01:42:49Z | 179 s |
| 12 | git23 · t_2612120045246746fb | `3c742d487693` | 2026-12-12T01:39:52Z | 2026-12-12T01:42:51Z | 179 s |
| **13** | **git7 · t_26121200483046f401** | **`fd738b38feb9`** | **2026-12-12T01:39:54Z** | **2026-12-12T01:42:54Z** | **180 s** |
| 14 | git50 · t_26121200460258dbd4 | `36fcd0ae3e73` | 2026-12-12T01:39:56Z | 2026-12-12T01:42:57Z | 181 s |
| 15 | git24 · t_26121200452639ad78 | `d4f9f656ecd4` | 2026-12-12T01:39:58Z | 2026-12-12T01:42:59Z | 181 s |
| 16 | git30 · t_2612120045381a6e6a | `5cb2a0a11068` | 2026-12-12T01:40:00Z | 2026-12-12T01:43:02Z | 182 s |
| 17 | git29 · t_261212004536987739 | `adfdcc628796` | 2026-12-12T01:40:07Z | 2026-12-12T01:43:04Z | 177 s |
| 18 | git10 · t_261212004833238e5f | `ea076dbd4182` | 2026-12-12T01:40:09Z | 2026-12-12T01:43:07Z | 178 s |
| 19 | git4 · t_2612120048278985d0 | `f6a726079911` | 2026-12-12T01:40:11Z | 2026-12-12T01:43:09Z | 178 s |
| 20 | git3 · t_26121121524049cd45 | `dd02060e10a7` | 2026-12-12T01:40:12Z | 2026-12-12T01:43:11Z | 179 s |
| 21 | git8 · t_2612120048317a3112 | `e3fb2b3b81f5` | 2026-12-12T01:40:14Z | 2026-12-12T01:43:14Z | 180 s |
| 22 | git1 · t_261212005258556aec | `03c3e1340312` | 2026-12-12T01:40:16Z | 2026-12-12T01:43:17Z | 181 s |
| 23 | git2 · t_26121200530046ab32 | `b2ce2e3a36b6` | 2026-12-12T01:40:17Z | 2026-12-12T01:43:19Z | 182 s |

Cohort context (Tier B, fill21 brief): the 3 FIX->todo rows git5 `t_261212004828d58736`, git14 `t_2612120048395b90af`, git41 `t_26121200484947d669` are not in the wave; git7's seat kept no FIX row.

## Findings

1. **git7 is the median landing of the wave, on both clocks.** Rank 13/23 by commit clock (2026-12-12T01:39:54Z) and by LANDED clock (2026-12-12T01:42:54Z), lag 180 s = wave mean (180.0 s, n=23). Its first-parent neighbours are git23 before (`3c742d487693`, 2026-12-12T01:39:52Z) and git50 after (`36fcd0ae3e73`, 2026-12-12T01:39:56Z) — a 2 s sandwich on each side.
2. **The wave is a lander queue, not 23 independent finishes.** Commit gaps in queue order: 2,2,3,3,3,3,2,4,3,2,2,2,2,2,2,7,2,2,1,2,2,1 s (span 54 s); LANDED gaps preserve the same order exactly (span 55 s, 2026-12-12T01:42:24Z-01:43:19Z). The ~180 s lag is uniform (177-182 s) — the lander squash-commits the queue, waits ~3 minutes, then flips LANDED notes in queue order. LANDED rank therefore measures queue position, never agent speed; READY->LANDED latency computed from LANDED notes alone would credit/blame agents for lander queue time.
3. **The predecessor READY sha is dangling here — landed sha is the only verifiable handle.** `7c8577948d25` (`studies/overnight-feeder-lands-1210.md:158`, 2026-12-12) is not an object in this clone, while the brief's `fd738b38feb9` resolves, sits on the first-parent chain, and its blob `cdf7ca0154ef` is unchanged at HEAD `73d19559f212`. Audits must verify the landed sha; a READY sha quoted inside a landed file proves the author's claim at write time, nothing verifiable later.
4. **git7's landing is the wave's smallest-risk shape: one study file.** 158 insertions, 1 file, no code, no other paths (`git show --stat fd738b38feb9`). 22 of 23 wave commits touch exactly 1 file (git27 touches 2); no wave commit carries a second retry of the same row — the two double landings are two distinct rows per seat in the brief (git2 at ranks 5 and 23, git1 at ranks 11 and 22).
5. **READY->LANDED and first-try stay honestly unknown for this row.** No READY instant and no SEEN/BURST/mirror note for `t_26121200483046f401` exists in-clone (grep hits only the predecessor study). Filling either from the 180 s wave lag would be invention — the lag is lander queue time (Finding 2), not row age.

## Sources

Reference date: 2026-12-12 (study date above). Thresholds: tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:4-8`, commit `1a4a4c6`, 2026-12-10).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill21 brief allocations (LANDED shas + instants, probe OPEN=0) | 2026-12-12 | git7 allocation: `t_26121200483046f401 LANDED fd738b38feb9 01:42:54Z`; probe 2026-12-12T01:49:57Z | tool (60d) | Tier B LANDED clocks, wave membership, freeze |
| 2 | Wave git replay, this clone (committer clocks, stats, parents) | 2026-12-12 | commits `6e1880cfd509`..`b2ce2e3a36b6`, span 2026-12-12T01:39:23Z-01:40:17Z | tool (60d) | Tier A commit clocks, gaps, order, lag arithmetic |
| 3 | Predecessor study (this seat's landed deliverable) | 2026-12-12 | commit `fd738b38feb9`, `studies/overnight-feeder-lands-1210.md:4,58,158` | tool (60d) | READY line content, prior lag pattern, row identity |
| 4 | Wave-18 feeder predecessor (git1, fill17) | 2026-12-11 | commit `74c11ed`, `tests/test_wave18_feeder_rows_1210.py:81-99` | tool (60d) | 52 s burst baseline; feeder definition |
| 5 | Drain-20 composition predecessor (git34, fill15) | 2026-12-11 | commit `7142020`, `tests/test_drain20_composition_1210.py:1-25` | tool (60d) | git-log replay shape reused here |
| 6 | Dating spec | 2026-12-10 | commit `1a4a4c6`, `tools/study_freshness_check.py:4-8,30,73-77` | tool (60d) | freshness thresholds in the Check line |

Foundational (not counted above): interval arithmetic over named instants (stdlib `datetime`); a rank preserved on two clocks proves queue order, not causation — definitions, any age.

## Ranked recipe — auditing any seat's landing from a fresh clone

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| R1 Verifiability | 0.35 | Every quoted sha resolves in-clone; dangling handles named as such |
| R2 Clock honesty | 0.25 | Commit / LANDED / READY clocks separate; unknowns stay unknown |
| R3 Squash proof | 0.20 | Landed content tied to parent diff + blob identity, not to the READY claim |
| R4 Re-runnability | 0.10 | Later seat replays from git alone plus labelled brief clocks |
| R5 Cost | 0.10 | One replay + one table; no board access needed |

### Options scored

| Option | R1 | R2 | R3 | R4 | R5 | Weighted |
|---|---|---|---|---|---|---|
| A. Git replay + brief LANDED join (separate columns), verify landed sha on first-parent chain + blob vs HEAD, READY sha checked for resolvability | 5 | 5 | 5 | 5 | 4 | **4.90** |
| B. Trust brief LANDED sha + instant as relayed | 3 | 3 | 1 | 2 | 5 | 2.70 |
| C. Trust READY sha quoted inside the landed file | 1 | 2 | 2 | 1 | 5 | 1.85 |
| D. Filename presence on main as landing proof | 2 | 1 | 1 | 4 | 4 | 1.95 |

### Winner — do first

**Option A — do first.** Steps: (1) resolve the brief LANDED sha (`git cat-file`/`git show`); if it does not resolve, stop and say so. (2) Replay the wave window in UTC committer clocks; join brief LANDED instants in their own labelled column; compute lags as labelled differences. (3) Check order preservation and lag uniformity before interpreting any rank as behaviour. (4) Squash-check: diff vs parent + blob identity at HEAD; separately test whether the file's quoted READY sha resolves — report dangling READY shas as unverifiable, never as failures of the landing. (5) Leave READY instant / first-try unknown unless a board source is actually in hand.

Measurable check: recount = 23 commits, span 54 s, lags 177-182 s (mean 180.0 s), order identical on both clocks; git7 at rank 13/13, lag 180 s; `git cat-file -t 7c8577948d25` fails while `fd738b38feb9` resolves with blob `cdf7ca0154ef` at HEAD.

## Risks and limits

- Tier B dependence: all LANDED instants and the 2026-12-12T01:49:57Z probe come from the fill21 brief; the board itself is not in this clone. If a board export contradicts a brief instant, Tier A replay above stands and only the lag column changes.
- READY/first-try unknowns are structural here (no board fetch), not evidence of absence on the board.
- Scope: timing/attribution audit only; it does not judge the predecessor study's content.

## Row handoff note

- Prior work reused: `studies/overnight-feeder-lands-1210.md` (this seat, commit `fd738b38feb9`), wave-18 feeder (`74c11ed`), drain-20 (`7142020`), dating spec (`1a4a4c6`).
- Gap researched: git7's chain + rank in the 2026-12-12 01:39:23Z-01:43:19Z wave — median (13/23) on both clocks, lag 180 s, squash-verified, READY sha dangling in-clone.
- First executable step (follow-up): none required; Option A above is the recipe for the next landing audit.
- Only file changed: `studies/git7-feeder-landing-1212.md` (new). `tools/test_study_door.py` named in FIRST-GO does not exist in this checkout (`tools/` holds only `study_freshness_check.py`), so per in-tree precedent the STUDY note ships at the top of this file.

## FILES

studies/git7-feeder-landing-1212.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-feeder-landing-1212.md` (must print >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/git7-feeder-landing-1212.md --today 2026-12-12` (must exit 0)
CHECK (replay): `git show -s --format='%H %s' fd738b38feb9` + wave span 2026-12-12T01:39:23Z-01:40:17Z (23 commits)
CHECK (suite): `python3 -m pytest -q`

## READY line

READY burst/t_2612120150154bce6c <sha-of-this-commit>
