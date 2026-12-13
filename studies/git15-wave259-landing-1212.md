# git15 wave259 landing audit: subject row READY 2026-12-13T03:59:46Z -> squash `d2c9db8` 04:26:27Z (1601 s) -> done 04:30:23Z (READY->done 1837 s, exact 1601+236) — the 25 sweep rows' READYs spread 976 s yet their dones land inside 73 s, so `done_at` is a batch flip second, not a landing-work second

Slug: `studies/git15-wave259-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_261213044720171f78` (SL-GOAL fill25, cycle259 replacements;
filed 2026-12-13T04:47:20Z by row-id decode). Subject row:
`t_2612130342182daab9` (SL-GOAL fill23, cycle255 replacement; filed
2026-12-13T03:42:18Z by row-id decode), which delivered
`studies/git15-wave255-landing-1212.md` and landed as squash
`d2c9db86bdaa45c3ce9759f5f39d801051fe6ed4` (committer
2026-12-12T23:26:27-05:00 = 2026-12-13T04:26:27Z).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven
math flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave259-landing-1212.md` (new; the only file this row
adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (at row start `git status --porcelain` showed
` M opencode.json`, `git diff --stat` = 1 file, 1 insertion, 1 deletion), the
same in-tree precedent as `studies/git15-wave255-landing-1212.md:18-24`. It
is not row work and no commit of this row touches it; this row's commits add
the study file by explicit path. A temporary `GATES.md` ledger written at
row start is deleted before the first commit, so the committed diff lists
exactly one path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject SEEN+READY `03:59:46Z`, done
  `04:30:23Z`; the burst sweep's 25 allocated rows done
  `04:29:42Z`-`04:30:55Z`; leader probes `04:42:03Z` + `04:44:14Z`
  (OPEN=0 each, identical zero-set); scoped landed >=1229 (cycle259). The
  brief states times of day; the date 2026-12-13 is confirmed by the git
  committer dates of the squashes (tier M) and bounded by this row's own
  04:47:20Z filing decode.
- **Git freeze (tier M):** HEAD at row start
  `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  `2026-12-12T23:44:37-05:00` = 2026-12-13T04:44:37Z (that commit is itself
  a squash of the same sweep family). The subject squash `d2c9db8` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this
  session).
- **Wall-clock freeze (tier M):** first `date -u` this session
  2026-12-13T05:04:24Z; every git measurement below was taken at or after
  that freeze on this worktree.

## Stand-down (Done-when 0), measured before the first edit

`test -e studies/git15-wave259-landing-1212.md` exited 1 (absent) and the
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the slug exited 2
(red, no such file) before this row's first write; glob for `*wave259*`
under `studies/` returned 0 files. No sibling row has landed this slug
first, so this row writes. Stand-down is per-file: the other twenty-four
wave259 studies are separate slugs, not stand-down triggers for git15.

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** Audit the just-landed seat row's note chain (claim / BURST-404
  -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at) with timestamps; READY->LANDED latency; first-try
  or FIX-rounds; >=5 dated sources; ranked fleet conclusion (first = do
  first). Never invent a number the brief or the clone does not state.
- **BEST:** Decompose READY->done exactly into READY->squash (mixed B+M
  clocks, labelled) + squash->done, and read the subject against the
  other 24 rows of the same sweep (same batch, so pass effects cancel),
  instead of quoting one pooled latency.
- **DATA:** (B) fill25 brief allocation line for git15 (SEEN+READY
  03:59:46Z, done 04:30:23Z) and the 24 sibling allocation lines; (M) git
  log/show/cat-file on this worktree (squash second, chain neighbours,
  blob equality, READY-sha resolution); (D) row-id filing decode;
  (NIC) hub-side claim/mirror/pulse instants and the hub FIX ledger — no
  board artefact exists in this clone.
- **PLAN:** (1) stand-down glob; (2) evidence table with per-leg clock
  tiers and NIC bounds; (3) cohort table of all 25 rows from the brief's
  own seconds, latencies computed by script (python3, datetime) this
  session; (4) ranked options scored on stated criteria with sums
  checked; (5) dated sources inside the 60-day tool window.
- **DONE-10/10:** (done-when 0) stand-down measured, file absent;
  (done-when 1) evidence table with LANDED sha, >=5 dated sources,
  ranked conclusion; (done-when 2) committed diff = this one file only;
  (done-when 3) READY line with this row's branch + first-commit sha and
  the CHECK outputs recorded below. Freshness checker and full pytest
  green (Check lines).

## Question

For the git15 row that the 04:29-04:30Z sweep landed, what does each leg
of its note chain actually measure, how much of its READY->done span was
sweep wait versus landing work, was it first-try on the evidence in this
clone, and which fleet lesson should be taken first?

## Evidence boundary (tiers, never pooled)

- **B (brief/hub-stated, 2026-12-13):** the 25 done seconds, the 25
  SEEN+READY seconds, the two OPEN=0 probe seconds, scoped landed
  >=1229. The brief states no READY sha for the subject row (it states
  shas for git12, git20, git47 only).
- **M (measured in this clone this session):** squash commit `d2c9db8`
  (committer second, parent, stat, blob), chain neighbours, ancestor-of-
  HEAD, READY-sha resolution, single-commit file history.
- **D (decode):** filing seconds from the row ids (`t_2612130342182daab9`
  -> 2026-12-13T03:42:18Z; this row `t_261213044720171f78` ->
  2026-12-13T04:47:20Z).
- **NIC (not in clone):** the subject row's claim instant, BURST-404
  instant, BRIEF-MIRROR instant, AGENT-PULSE instant, hub FIX ledger,
  hub LANDED-note text, and the lander pass's start second. `.superleader/`
  is gitignored, so no board artefact is readable here (precedent
  `studies/git15-wave255-landing-1212.md:540-544`). Every NIC leg is
  bounded between its neighbouring stated instants, never pointed.

## Evidence table (subject row `t_2612130342182daab9`)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Filed (row-id decode) | 2026-12-13T03:42:18Z | — | D; `studies/git15-wave255-landing-1212.md:4-5` |
| E2 | Claim | NIC; bounded (E1, E6) | unknown, in [0, 1048] s | B-negative: no board artefact in clone |
| E3 | BURST-404: brief unreadable on the 404 mirror | NIC; bounded (E1, E6); not stated for this row in this brief | unknown, in [0, 1048] s | B-negative |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | NIC; bounded (E1, E6) | — | B-negative; mirror mechanism only, no instant claimed |
| E5 | AGENT-PULSE: row flips to `todo` | NIC; bounded (E2, E6); by E6 the row had posted SEEN (allocation phrasing "SEEN+READY", B) | — | B |
| E6 | SEEN + READY posted; builder READY sha `1f7f259e2a3fd6850607448837a52889fb982833` (artifact-internal, `studies/git15-wave255-landing-1212.md:569`) does not resolve in this clone (`git cat-file -t` exit 128, M) | 2026-12-13T03:59:46Z | 1048 s after E1; 1601 s before E7; 1837 s before E8 | B (this brief, git15 allocation) + M (sha non-resolution) |
| E7 | LANDED: squash `d2c9db86bdaa45c3ce9759f5f39d801051fe6ed4`, 1 file, 575 insertions, parent `9cc53946` (git40's wave255 squash); neighbouring squashes git35 04:26:22Z and git13 04:26:31Z (M) | 2026-12-13T04:26:27Z | 3 s after predecessor squash, 4 s before successor squash | M: `git show d2c9db8` (committer `2026-12-12T23:26:27-05:00` converted) |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T04:30:23Z | 236 s after E7; 1837 s after E6 | B (this brief) |
| E9 | Leader probes OPEN=0, identical zero-set, twice | 2026-12-13T04:42:03Z and 04:44:14Z | 700 s and 891 s after E8 (first probe) | B (this brief, Intent) |
| E10 | Landed blob equals HEAD blob; `git log --follow` for the subject study file lists exactly one commit (`d2c9db8`) | measured 2026-12-13T05:04:24Z+ | blob `40d3576097...` both sides | M: `git rev-parse`, `git log --follow` |

Decomposition check (zero residual, by construction on stated clocks):
READY->done 1837 s = READY->squash 1601 s + squash->done 236 s
(1601 + 236 = 1837). Filed->READY (1048 s) is 57.1% of READY->done and
65.5% of READY->squash; squash->done (236 s) is 12.8% of READY->done.
Filed->done total = 2885 s (48 m 05 s).

## Cohort table (all 25 sweep rows, brief seconds tier B; latencies computed this session)

| Seat | Group | SEEN+READY (B) | Done (B) | READY->done (derived) |
|---|---|---|---|---|
| git11 | fill22b | 04:09:33Z | 04:30:35Z | 21m02s (1262 s) |
| git12 | fill23 | 03:56:04Z | 04:30:00Z | 33m56s (2036 s) |
| git13 | fill23 | 04:01:01Z | 04:30:25Z | 29m24s (1764 s) |
| git14 | fill23 | 04:01:54Z | 04:30:31Z | 28m37s (1717 s) |
| **git15 (subject)** | **fill23** | **03:59:46Z** | **04:30:23Z** | **30m37s (1837 s)** |
| git18 | fill22b | 04:10:14Z | 04:30:40Z | 20m26s (1226 s) |
| git19 | fill23 | 03:55:34Z | 04:29:45Z | 34m11s (2051 s) |
| git20 | fill23 | 03:56:19Z | 04:30:07Z | 33m48s (2028 s) |
| git21 | fill22b | 04:11:20Z | 04:30:49Z | 19m29s (1169 s) |
| git22 | fill22b | 04:10:49Z | 04:30:42Z | 19m53s (1193 s) |
| git27 | fill23 | 03:55:16Z | 04:29:42Z | 34m26s (2066 s) |
| git31 | fill22b | 04:11:24Z | 04:30:51Z | 19m27s (1167 s) |
| git32 | fill23 | 03:55:51Z | 04:29:52Z | 34m01s (2041 s) |
| git33 | fill23 | 03:56:32Z | 04:30:14Z | 33m42s (2022 s) |
| git35 | fill23 | 03:57:05Z | 04:30:19Z | 33m14s (1994 s) |
| git36 | fill22b | 04:09:38Z | 04:30:38Z | 21m00s (1260 s) |
| git38 | fill23 | 03:56:37Z | 04:30:16Z | 33m39s (2019 s) |
| git39 | fill22b | 04:11:32Z | 04:30:55Z | 19m23s (1163 s) |
| git40 | fill23 | 03:57:49Z | 04:30:21Z | 32m32s (1952 s) |
| git41 | fill22b | 04:10:52Z | 04:30:47Z | 19m55s (1195 s) |
| git44 | fill22b | 04:08:54Z | 04:30:33Z | 21m39s (1299 s) |
| git45 | fill23 | 04:01:50Z | 04:30:28Z | 28m38s (1718 s) |
| git46 | fill23 | 03:56:28Z | 04:30:11Z | 33m43s (2023 s) |
| git47 | fill23 | 03:55:39Z | 04:29:48Z | 34m09s (2049 s) |
| git49 | fill22b | 04:10:52Z | 04:30:45Z | 19m53s (1193 s) |

Cohort arithmetic (computed this session, python3 datetime, tier B+B):
READY seconds span 976 s (03:55:16Z-04:11:32Z); done seconds span 73 s
(04:29:42Z-04:30:55Z) — a 13.4x compression. fill23 (n=15): READY->done
1717-2066 s, mean 1954 s, median 2022 s. fill22b (n=10): 1163-1299 s,
mean 1212 s, median 1194 s (mean of the two middle values 1193, 1195).
The two bands are disjoint and both sit inside the same 73 s done
window: the band gap measures when each group READY'd, not how fast
either was landed. Subject pair example: git27 READY'd 270 s before the
subject (03:55:16Z vs 03:59:46Z) yet was done only 41 s earlier
(04:29:42Z vs 04:30:23Z).

## Findings

- **F1. READY->done decomposes exactly; the squash->done tail is the
  misattribution term.** 1837 = 1601 + 236, zero residual. Quoting
  READY->done as landing latency overstates the git-measured landing
  wait by the 236 s flip lag (12.8% here). The squash committer second
  (M) is the only landing instant the clone can verify.
- **F2. `done_at` in this sweep is a batch flip, not per-row work.**
  25 READYs spread over 976 s collapse into 73 s of dones. Any
  per-row "landing speed" read off `done_at` mostly re-measures the
  sweep's phase, not the row or the lander. This holds for the whole
  cohort, not only the subject.
- **F3. The subject's in-pass position is seconds; its wait was before
  the pass segment.** Neighbouring squashes sit 3 s before and 4 s
  after the subject squash (M), and observed squash activity already
  exists at 04:26:22Z, 1596 s after the subject READY. The pass start
  is NIC, so the pre-pass wait is bounded below by that 1596 s, never
  pointed. Contrast wave255, where the subject's in-pass offset was
  200 s (`studies/git15-wave255-landing-1212.md:1`): offset shape varies
  by wave and must be measured per wave from chain neighbours.
- **F4. Earlier READY bought almost no earlier done.** fill23 READYs
  (03:55-04:02Z) paid a median 2022 s; fill22b READYs (04:09-04:11Z)
  paid a median 1194 s, in the same done window. The subject sat
  mid-band (1837 s) purely because its READY second was mid-band.
- **F5. The pre-READY span is the largest single leg and its interior
  is NIC.** Filed->READY 1048 s exceeds READY->squash's in-pass part
  by two orders of magnitude (seconds, F3) and is 57.1% of
  READY->done. Claim/BURST-404/mirror/pulse interiors are bounded to
  [0, 1048] s jointly; no leg inside is pointed, and none is needed
  for the ranked lesson below.
- **F6. First-try on every in-clone measure; hub FIX rounds are NIC.**
  The subject study file has exactly one commit in its history (E10),
  the landed blob equals the HEAD blob (E10), and the subject study's
  own check block records a single green pytest run
  (`studies/git15-wave255-landing-1212.md:563`). No FIX round is
  visible in the clone. Against that: the builder READY sha
  `1f7f259e...` does not resolve here (E6, exit 128), and the hub FIX
  ledger is not in this clone, so "no FIX round" is not claimed for
  the hub side — only that nothing in the landed artifact evidences
  one.

## Ranked conclusion (first = do first)

Criteria, scored 1-5 as labelled judgement (5 best): **EVID** =
decisiveness of this wave's evidence for the option; **REUSE** = fleet-
wide reuse across seats/waves; **COST** = cheapness to adopt (5 =
cheapest); **CHECK** = how directly the outcome can be re-measured.

| # | Option | EVID | REUSE | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha + committer second, and latency is reported READY->squash with `done` kept as a separate field — never `done_at` as the landing second.** | 5 | 5 | 5 | 5 | **20** |
| C | Record filed->READY (1048 s here) with NIC-marked interiors on every refill row, so the pre-READY leg stops being invisible in landing audits. | 4 | 4 | 5 | 4 | **17** |
| B | Drain the landing queue on READY instead of on the sweep cadence, so an early READY's wait is its own turn, not the next pass. | 5 | 5 | 2 | 4 | **16** |

Arithmetic: A 5+5+5+5=20; C 4+4+5+4=17; B 5+5+2+4=16. Winner on total:
**A** — it removes the 236 s misattribution (F1) and the done-window
illusion (F2) with a note-format change only. B has the largest raw
gain (F2/F4: up to ~2000 s of sweep-phase wait per early READY) but it
is a lander behaviour change whose code is not in this clone, so it is
ranked by measured gain per cost (kit rule: pick by measured score per
cost), after the two measurement fixes that make B's benefit provable.

### Winner recipe (A, then C; B when the lander is next touched)

1. On the LANDED note write `LANDED <squash sha> <committer second>`
   and keep `done` as its own field.
2. Report landing latency as READY->squash; quote READY->done only
   alongside the squash->done lag it contains.
3. On every refill row record filed->READY with interior legs
   NIC-marked (option C), so F5's largest leg stays measured.

### First executable step

Next landing of any seat row: add the one LANDED note line above and
report that row's READY->squash from the squash committer second.

### Measurable check

**Red:** a LANDED note without a squash sha + committer second, or a
latency quoted as READY->done with no lag term. **Green:** the note
carries both, and READY->squash recomputed from the two stated seconds
matches the quoted value exactly (as 1601 s does here).

## Sources (8 dated tool sources; all after 2026-10-14)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief — intent, probes, all 25 allocation lines (READY/done seconds) | 2026-12-13 | row `t_261213044720171f78` | tool | E6, E8, E9; cohort table; F2, F4 |
| S2 | Subject study itself — slug/filing lines, READY line, check block, NIC boundary | 2026-12-13 | `studies/git15-wave255-landing-1212.md` (squash `d2c9db8`) | tool | E1, E6 (READY sha), F6 |
| S3 | Subject squash commit — committer second, parent, stat | 2026-12-13 | `d2c9db86bdaa45c3ce9759f5f39d801051fe6ed4` (04:26:27Z) | tool | E7, E10; F1, F3 |
| S4 | Same-sweep mechanics precedent (fill22b seat) — stand-down, chain-neighbour, and scoring shape | 2026-12-13 | `studies/git31-wave256-landing-1212.md` | tool | format; F3 contrast |
| S5 | Prior wave of this seat — pre-READY span shape and LANDED-note contract | 2026-12-13 | `studies/git15-wave251-landing-1212.md` (squash `ca592ce5`, 03:28:57Z) | tool | F5 lineage; option A contract |
| S6 | Study freshness thresholds (60 d tool / 2 y method) | 2026-12-10 | `tools/study_freshness_check.py` (last touch `2026-12-10T14:27:49-05:00`) | tool | Source dating rule |
| S7 | Landing gate (SEEN before READY, no intervening FIX), as cited in S2's sources table | 2026-12-09 | `superleader/land_gate.py` (last touch `2bc5454`) | tool | F6 boundary |
| S8 | fill23 claim-to-land test home of the STUDY-note/done-when shape | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`) | tool | STUDY note shape |

Tally: S1-S8 = 8 dated tool sources (>= 5 required); oldest dated
source 2026-12-09, inside the 60-day window at the 2026-12-13 reference.

## Risks and honest negatives

- **Hub-side seconds are tier B only.** SEEN+READY and done seconds come
  from the brief; no board artefact in this clone corroborates them.
  Every latency mixing B and M clocks is labelled as such.
- **Filing seconds are decoded (D), not observed.** If the row-id clock
  is not UTC filing time, E1 and the 1048 s pre-READY span move; no
  finding's ranking rests on the interior legs.
- **The pass start is NIC.** F3 bounds the pre-pass wait below (1596 s to
  the first observed neighbouring squash); it does not point it.
- **First-try is an in-clone claim (F6).** The hub FIX ledger and the
  non-resolving builder READY sha (exit 128) bound what can be said;
  no hub-side FIX claim, positive or negative, is made.
- **n=1 subject, n=25 cohort.** Subject-leg findings (F1, F3, F5) are
  exact for this row; fleet generality rests on the cohort (F2, F4),
  whose seconds are tier B.
- **`opencode.json` is a pre-existing unstaged harness edit**, present
  before this row's first edit and disowned in the scope note; no
  commit of this row touches it.

## FILES

`studies/git15-wave259-landing-1212.md` (new, this file only).

## Check lines

- Stand-down (done-when 0): `test -e studies/git15-wave259-landing-1212.md`
  before first edit -> exit 1; brief CHECK before edit -> exit 2 (red);
  `*wave259*` glob -> 0 files.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave259-landing-1212.md`
  -> `32` (exit 0; floor >= 5 met; the Sources table alone carries 8
  dated sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave259-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave259-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-13`
  (exit 0; no STALE — the oldest dated source is 4 days before the
  reference).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 153.88s (0:02:33)`
  (exit 0, checker sub-agent run; a study row changes no code, so this
  is the baseline's own suite).
- Commit scope: `git status --porcelain` before commit -> only this
  study file added by this row. The disowned pre-existing
  `opencode.json` harness edit (scope note above) is restored unstaged
  and never committed; the temporary `GATES.md` ledger is deleted
  before commit, so the committed diff lists exactly one path.

## READY line

`READY burst/t_261213044720171f78 9dd3a0afe6b1705a524b68b9b89d1acbcb408b4f`

(the sha above is this study's first commit on the branch; this READY
line lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave255-landing-1212.md:569-575`. CHECK outputs recorded
above: grep count 32, freshness dated=11 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
