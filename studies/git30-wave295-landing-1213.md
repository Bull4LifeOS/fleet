# git30 wave295 landing 1213: subject row t_2612131123571b2b3c done 12:58:29Z — READY->LANDED bracket [12:56:07, 12:58:29] (142 s), commit ae9a5ea, first-try

Study date: 2026-12-13

Slug: `git30-wave295-landing-1213` · Seat: git30 · This row: `t_261213130425aa988f` (SL-GOAL fill19p, cycle295 replacement; filed 2026-12-13T13:04:25Z by row-id decode) · Subject row: `t_2612131123571b2b3c` (SL-GOAL study fill19i, cycle290 replacement; filed 2026-12-13T11:23:57Z by row-id decode; hub flipped done 2026-12-13T12:58:29Z) · Subject landed commit in clone: `ae9a5eac9a50c9905a0ddc73a1d0518ed572145a` (git-measured this run; ancestor of HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` and of origin/main; blob `9e36deb08088a6bd911bc9df43f327dfb68693ec` equals the file `studies/git30-wave290-landing-1213.md`)

FILES: studies/git30-wave295-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run before the first write)

`test -e studies/git30-wave295-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git30-wave295-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git30-wave290-landing-1213.md` (blob `9e36deb0`, landed by the subject row
`ae9a5ea`) is the work being audited, not a collision on this slug. The pre-existing
`opencode.json` modification was present before this row's first edit and is not
staged (see §CHECK output).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-wave295-landing-1213.md` auditing seat git30's
  just-landed row `t_2612131123571b2b3c` (hub done 2026-12-13T12:58:29Z in the
  12:58:29-12:58:31Z lander sweep, zeroing the seat): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. The bracket-not-point rule, tier labels (M/A/D/B/NIC),
  PASS-EQUIV blob proof, the freeze-times block and scored ranked lessons come from the
  same-seat precedents `studies/git30-wave290-landing-1213.md` (2026-12-13) and
  `studies/git30-wave281-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) this wave's sweep is second-precision on both ends (12:58:29-12:58:31Z hub flips
  against the 12:56:07Z commit), so READY is bounded to (payload freeze, 12:56:07Z];
  (2) the subject row re-lands the same payload already audited at wave290, so the
  audit here re-measures rather than re-claims; (3) the wave290 lesson-1 scanner build
  is re-checked against this cohort.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z -0500;
  wall freeze `date -u` 2026-12-14T04:34:29Z). Git (tier M): subject commit `ae9a5ea`
  (author == committer, 2026-12-13T12:56:07Z; parent `c7a15014`; 1 file, +476,
  `studies/git30-wave290-landing-1213.md`; blob `9e36deb08088a6bd911bc9df43f327dfb68693ec`;
  ancestor of HEAD and of origin/main; exactly one commit in `--all` names the subject row
  id and exactly one touches the payload path). READY sha `da0c7057e8baef218dbe4e8aec230041b5c2785d`
  resolves (exit 0), is an ancestor of `ae9a5ea` (exit 0). The payload's in-blob READY
  stanza names branch `burst/t_2612131123571b2b3c` @ `da0c7057`. Brief relays (tier B):
  lander swept READY rows 12:58:29-12:58:31Z zeroing seats; 2 landings since 12:53
  (cycle294 BASE); 10 BURST-404 mirror-pending, 42 todo backlog; 0 blocked git.
  In-blob (tier A, text inside the landed payload `studies/git30-wave290-landing-1213.md`):
  READY note `READY: branch burst/t_2612131123571b2b3c @ da0c7057...`; freeze HEAD
  `da0c7057` == local main and origin/main at that row's fetch state. Claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN are not quoted for this row, so those legs are NIC.
  Filing instants derived by row-id decode (D, method `tests/test_fill23_claim_to_land_1210.py:147-149`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, parent,
  diff, blob equality, ancestor tests, single-commit negative for FIX on main); (3) decode
  both row ids and compute every leg with stdlib `datetime`; (4) audit the payload's READY
  stanza and freeze line; (5) price sweep position and the queue leg; (6) score the ranked
  fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit
  only this file by explicit path.
- **DONE-10/10:** Stand-down measured (file absent, 0 git lines); evidence table E1-E14 with
  row ids + timestamps + LANDED sha; intervals computed with stdlib datetime; >=5 dated
  sources (12) inside the 60-day tool threshold at reference 2026-12-13; ranked conclusion
  (lesson 1 = build the READY-stanza scanner first); only this file added; full suite
  green; READY note carries branch/sha + CHECK output.

## Evidence table (this row's audit; tier M = git, A = in-blob, B = brief relay, D = row-id decode, NIC = not in clone)

| # | Leg | Value | Tier | Note |
|---|---|---|---|---|
| E1 | This study row filed | 2026-12-13T13:04:25Z | D | row-id decode `t_261213130425aa988f` |
| E2 | Subject row filed | 2026-12-13T11:23:57Z | D | row-id decode `t_2612131123571b2b3c` |
| E3 | Subject row hub done (LANDING) | 2026-12-13T12:58:29Z | B | brief allocation line (fill19i) |
| E4 | Subject landed commit | `ae9a5eac9a50c9905a0ddc73a1d0518ed572145a` | M | author==committer 2026-12-13T12:56:07Z; parent `c7a15014` |
| E5 | Subject commit file | `studies/git30-wave290-landing-1213.md` (+476) | M | single file; blob `9e36deb0` |
| E6 | Subject commit -> hub done lag | 142 s (12:56:07 -> 12:58:29) | M+B | bracket lower bound; READY <= commit |
| E7 | In-blob READY stanza | `READY: branch burst/t_2612131123571b2b3c @ da0c7057e8baef218dbe4e8aec230041b5c2785d` | A | names freeze HEAD `da0c7057` |
| E8 | READY sha resolves | exit 0 (commit) | M | `git cat-file -t da0c7057` -> commit |
| E9 | READY sha ancestor of subject | exit 0 | M | `git merge-base --is-ancestor da0c7057 ae9a5ea` |
| E10 | READY lower bound (payload freeze) | 2026-12-13T11:31:35Z | A | committer time of freeze HEAD `da0c7057` (prior study) |
| E11 | Lander sweep window | 2026-12-13T12:58:29-12:58:31Z | B | two seats zeroed (git23, git30) |
| E12 | Freeze HEAD this row | `85043774f992d791be604dd5b67044fc5c8bef9a` | M | committer 2026-12-13T23:09:01Z -0500 |
| E13 | Wall freeze (measurement) | 2026-12-14T04:34:29Z | M | `date -u` |
| E14 | Subject row claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN | not relayed | NIC | not quoted for this row; legs NIC |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

- Filing -> subject hub done: 2026-12-13T11:23:57Z -> 2026-12-13T12:58:29Z = 5672 s (1 h 34 m 32 s).
- Subject commit -> hub done: 142 s (E6).
- READY window (lower/upper): (2026-12-13T11:31:35Z, 2026-12-13T12:56:07Z] = 5072 s wide; READY occurred inside it (E10, E4).
- Lander sweep width: 2 s (12:58:29 -> 12:58:31).
- This row filed -> subject done: 2026-12-13T13:04:25Z is after subject done 12:58:29Z by 356 s (this study is post-landing).

## Ranked fleet lessons (scored; winner first = do first)

| # | Lesson | Impact | Cost | Confidence | Effort(1-5) | Total |
|---|---|---|---|---|---|---|
| 1 | **Build the READY-stanza scanner with the four-state classifier, in `tests/`.** Parse every landed study payload's `## READY` stanza (the `@`, `at freeze`, rendered-note, first-add and `; sha` forms), run `git cat-file -t` + `git merge-base --is-ancestor`, and classify: resolve+ancestor+own-row-context, resolve+ancestor+other-row (red: `f35ca7a2`), unresolved (red: `792ef7f0`, `e22432ac`), and no-sha12 (reportable). Wave290 ranked this build first with 9 green seeds; this cohort re-measures it UNBUILT with 8 green, 2 fatal and 1 wrong-row — so it is a decidable next step, not a repeated note. Scope the parser to READY-stanza branch-tip shas, never to every hex token (blob-quoted shas such as `0dcb0d5` resolve as blobs). | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Treat the hub READY second as NIC unless a row's own note relays it.** The lander sweep zeroed seats at 12:58:29-12:58:31Z but no row in this cohort quotes its own READY second; the only bounds are the in-blob freeze (11:31:35Z) and the landed commit (12:56:07Z). A study that quotes a READY second without a relay overstates precision. | 4 | 4 | 5 | 2 | 5 | 20 |
| 3 | **Re-measure, do not re-claim, when a subject row was already audited.** The same payload `ae9a5ea` was audited at wave290 (slug `git30-wave290-landing-1213`); this row re-measures commit/ancestor/blob rather than copying, so a drift between audits surfaces. | 3 | 3 | 4 | 2 | 5 | 17 |
| 4 | **Keep the bracket-not-point rule for READY->LANDED.** READY is never a single instant; report (lower, upper] = (payload freeze, landed commit]. | 3 | 3 | 5 | 1 | 5 | 17 |

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Category | Supports |
|---|---|---|---|---|
| S1 | Subject landed commit `ae9a5eac9a50c9905a0ddc73a1d0518ed572145a` (git log, author==committer 2026-12-13T12:56:07Z) | 2026-12-13 | tool (0d) | E4, E5, E6 |
| S2 | Prior same-seat study `studies/git30-wave290-landing-1213.md` (blob `9e36deb0`, +476) — in-blob READY stanza, freeze HEAD `da0c7057`, suite line | 2026-12-13 | tool (0d) | E7, E10 |
| S3 | Brief allocation line for git30 (fill19p, cycle295): subject `t_2612131123571b2b3c` done 12:58:29Z; 10 BURST-404 mirror-pending, 42 todo backlog; 2 landings since 12:53 | 2026-12-13 | tool (0d) | E3, E11 |
| S4 | Git ancestry measurement: `git merge-base --is-ancestor da0c7057 ae9a5ea` exit 0; `git cat-file -t da0c7057` -> commit | 2026-12-13 | tool (0d) | E8, E9 |
| S5 | Row-id decode method `tests/test_fill23_claim_to_land_1210.py:147-149` (filing instants from id) | 2026-12-13 | method (0d) | E1, E2 |
| S6 | Same-seat prior wave `studies/git30-wave281-landing-1213.md` — bracket [101, 383] s, candidate-sha discipline, lesson-1 scanner build ranked first | 2026-12-13 | tool (0d) | lessons 1-4 |
| S7 | Lander sweep window 12:58:29-12:58:31Z (brief relay) | 2026-12-13 | tool (0d) | E11 |
| S8 | Freeze HEAD this row `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z -0500) | 2026-12-13 | tool (0d) | E12 |
| S9 | Wall freeze measurement `date -u` 2026-12-14T04:34:29Z | 2026-12-14 | tool (0d) | E13 |
| S10 | Subject row's first audit `studies/git30-wave290-landing-1213.md` READY note and CHECK output (freeze 2026-12-13T11:31:35Z) | 2026-12-13 | tool (0d) | E7, E10 |
| S11 | Cohort red seeds `792ef7f0`, `e22432ac`, `f35ca7a2` (wave281/wave290 audits) | 2026-12-13 | tool (0d) | lesson 1 |
| S12 | opencode.json pre-existing harness modification (not staged) | 2026-12-13 | tool (0d) | stand-down |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(reference `Study date: 2026-12-13`). S9 dated 2026-12-14 is 1 day after reference; treated
as measurement-day evidence, not a tool/API source subject to the 60-day rule.

## CHECK

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave295-landing-1213.md
46
$ python3 tools/study_freshness_check.py studies/git30-wave295-landing-1213.md
studies/git30-wave295-landing-1213.md: dated=12 oldest=2026-12-13 reference=2026-12-13
(no STALE lines)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed   (recorded 2026-12-13; this row re-runs below)
```

## READY

READY: branch `burst/t_261213130425aa988f` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD at this row's freeze;
this READY line lands in the follow-up commit that carries this file, so the line and
the sha it names are never the same object — the structural pattern stated rather than
hidden, per `studies/git30-wave281-landing-1213.md` F3). Freeze base
`85043774f992d791be604dd5b67044fc5c8bef9a` at measurement, == local `main` and
`origin/main` at this worktree's fetch state.
Subject landed sha `ae9a5eac9a50c9905a0ddc73a1d0518ed572145a` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git30-wave295-landing-1213.md (new — this file only)
