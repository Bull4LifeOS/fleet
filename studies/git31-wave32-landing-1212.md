# git31 wave32 landing 2026-12-12: commit->flip 150s, 5th flip in a 54s hub wave

Study date: 2026-12-12
Row studied: t_261212032350e26cd6 (git31, SL-GOAL fill2 cycle131 replacements: study git31-wave28-landing-1212)
This row: t_2612120431014ddc95 (git31, SL-GOAL fill22 cycle138 replacements)
Slug: git31-wave32-landing-1212
Question: how did git31's just-landed row travel claim -> READY -> LANDED in the
2026-12-12 wave32 burst landing, what were the measured latencies, was it
first-try, and what is the ranked fleet lesson?

Freeze: hub flips are frozen at this row's brief (wave32: 25 flips
2026-12-12T04:26:47Z-2026-12-12T04:27:41Z; leader probe 2026-12-12T04:30:34Z
OPEN=0 per seat; 11 READY rows still awaited verdicts at brief time). Git facts
are frozen at this clone's HEAD f4ea304727ec (2026-12-12T04:53:05Z) and at
audit run 2026-12-12T04:56:01Z (`date -u`, this run). Stand-down probe before
writing: `studies/git31-wave32-landing-1212.md` absent, `git log --all -- <file>`
empty (2026-12-12). Slug trap: this study's slug names the LANDING wave (32);
the landed file studies wave28, whose subject row was itself a wave27 landing
(`studies/git31-wave28-landing-1212.md:20-25`, read 2026-12-12).

## STUDY note (FIRST-GO, written with the first edit on this row)

- ASKS: audit git31's row t_261212032350e26cd6 from claim/SEEN/mirror through
  READY (at/by/sha) to its LANDED note; measure READY->LANDED latency,
  first-try vs FIX rounds, brief-404/mirror lag; give >=5 dated sources and a
  ranked fleet lesson.
- BEST: re-measure the chain from git (commit sha/time/parent/position in the
  batch) and bound the hub legs the clone cannot see, instead of relaying the
  brief's flip times as if they were READY times.
- DATA: git artifacts 2026-12-12 (`10432f7`, batch `eef03fd..8cf267b` on base
  `3adb381`), the landed predecessor study `studies/git31-wave28-landing-1212.md`,
  sibling studies `git1-wave29`/`git2-wave30` (structure), `burst/supervisor.py`
  (why hub stamps are censored), `tools/study_freshness_check.py` (60d class).
- PLAN: (1) pin commit, batch position, base from git; (2) place the brief's
  LANDED flip 2026-12-12T04:26:57Z in the wave; (3) bound READY->LANDED and
  state which legs are censored and why; (4) check FIX/404 evidence in git;
  (5) rank lessons with the first step executable now.
- DONE-10/10: evidence table with timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion (first = do first), `git status` shows only this file,
  CHECK lines measured (grep date count, freshness, pytest).

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Row studied exists and carried git31 flag fill2 | t_261212032350e26cd6, "SL-GOAL study git31-wave28-landing-1212 [fill2] (burst agent git31, row t_261212032350e26cd6)" | git subject of 10432f7, read 2026-12-12 |
| E2 | Landed commit (the LANDED sha) | `10432f788464ea86a963faaef6eb547a0503c8e2`, 1 file, +205 lines `studies/git31-wave28-landing-1212.md` | `git show 10432f7`, read 2026-12-12 |
| E3 | Commit instant (UTC) | 2026-12-12T04:24:27Z (local stamp 2026-12-11T23:24:27-05:00) | git committer date, read 2026-12-12 |
| E4 | Batch base | parent of first batch commit = `3adb38101f92` at 2026-12-12T04:14:26Z | `git log -1 --format=%P eef03fd`, read 2026-12-12 |
| E5 | Batch slice | 25 commits `eef03fd..8cf267b`, 2026-12-12T04:24:18Z-2026-12-12T04:25:00Z (42s span) | git log slice, computed 2026-12-12 |
| E6 | Own position in batch | 5th of 25; own commit 9s after first commit | arithmetic on E3/E5, computed 2026-12-12 |
| E7 | LANDED flip (hub done) | 2026-12-12T04:26:57Z per this row's brief allocation ("done 04:26:57Z") | brief, received 2026-12-12 |
| E8 | Commit->flip latency | 150s (04:24:27Z -> 04:26:57Z) | arithmetic on E3/E7, computed 2026-12-12 |
| E9 | Flip position in wave | 5th of 25 flips; 10s after first flip 04:26:47Z, 44s before last flip 04:27:41Z; flip prefetches are not hub-fetched here, order read from brief-times list | brief times, computed 2026-12-12 |
| E10 | Batch->flip gap | last commit 04:25:00Z -> first flip 04:26:47Z = 107s (queue/census before flips) | arithmetic on E5/E7, computed 2026-12-12 |
| E11 | First-try in git | exactly 1 commit touches the landed file; no later FIX commit for row t_261212032350e26cd6 | `git log --all -- studies/git31-wave28-landing-1212.md`, read 2026-12-12 |
| E12 | Ancestry | 10432f7 is an ancestor of this clone's HEAD f4ea304 (32 commits behind it on 2026-12-12) | `git merge-base --is-ancestor`, read 2026-12-12 |
| E13 | Hub legs censored | supervisor's `notes_of` drops the `at` stamp; READY note written right after push (`READY <branch> <sha12>`) with no timing recorded locally | `burst/supervisor.py:102-105`, `:486-491`, read 2026-12-12 |
| E14 | Predecessor's own audit (subject of the landed file) | wave27 row commit dabca67 at 2026-12-12T03:10:29Z -> flip 2026-12-12T03:14:05Z = 216s; 17th of 25 in its batch | `studies/git31-wave28-landing-1212.md:63-75`, read 2026-12-12 |

Note on E9 wording: flip order is computed from the brief's allocation times
(sorted 2026-12-12 list); it is not re-fetched from the hub in this clone.

## Findings

- **F1 commit->flip 150s is the honest latency; READY->LANDED is only bounded.**
  READY is posted after the push (`burst/supervisor.py:486-491`, read
  2026-12-12) and its stamp is dropped by `notes_of` (:102-105), so the exact
  READY->LANDED interval is censored: READY->LANDED lies in (0, 150s]. The
  150s is an upper bound, and the wave structure (F2) shows most of it is the
  shared queue wait, not this row's own delay.
- **F2 the wave landed as two tight bursts with a queue gap between them.**
  Git commits: 25 in 42s (04:24:18Z-04:25:00Z). Hub flips: 25 in 54s
  (04:26:47Z-04:27:41Z). Gap batch-end -> first flip: 107s. git31 sat 5th in
  both bursts (commit #5 at +9s, flip #5 at +10s), so its individual latency
  is the batch's latency, not a per-row effect.
- **F3 first-try, no FIX round visible in git.** One commit for the row's file
  (E11), no follow-up commit naming t_261212032350e26cd6, and the brief lists
  no FIX for git31 in wave32. A hub-only FIX that produced no new commit cannot
  be excluded from this clone; that residue is stated, not assumed away.
- **F4 no brief-404/mirror lag for this row.** The landed file is present and
  reachable from HEAD (E12); the fill16 cohort's 404 lag named in the brief is
  a different cohort and this seat's mirror clearly caught up before the flip.
- **F5 the slug names the landing wave, the content audits an earlier wave.**
  The landed file is `...-wave28-...` but its row landed in wave32; its subject
  landed in wave27. Three waves in one stack. Any reader who greps "wave28"
  expecting the 03:xx wave will misdate this row by ~90 minutes unless the
  freeze paragraph (above) is read first.
- **F6 recursion is consistent across generations.** The predecessor measured
  its subject at 216s commit->flip, 17th of 25 (`studies/git31-wave28-landing-1212.md:63-75`,
  read 2026-12-12). This row: 150s, 5th of 25. Same mechanism
  (batch commit, queue gap, flip burst), faster queue position. The lesson is
  about the batch, not about either seat.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | git commit 10432f788464 (row subject, landed file stat) | 2026-12-12 | artifact, 0d (60d) | E1-E3, E11 |
| S2 | git batch slice eef03fd..8cf267b on base 3adb381 | 2026-12-12 | artifact, 0d (60d) | E4-E6, E10 |
| S3 | this row's brief (wave32 flips, done times, probe 04:30:34Z OPEN=0) | 2026-12-12 | data, 0d (60d) | E7, E9 |
| S4 | studies/git31-wave28-landing-1212.md (predecessor study, subject wave27) | 2026-12-12 | study, 0d (60d) | E14, F5, F6 |
| S5 | burst/supervisor.py notes_of + SEEN/READY posting | 2026-12-12 | tool/code, 0d (60d) | E13, F1 |
| S6 | studies/git2-wave30-landing-1212.md + git1-wave29 (sibling format/freeze precedent) | 2026-12-12 | study, 0d (60d) | structure, freeze |
| S7 | tools/study_freshness_check.py (60d tool/data class) | 2026-12-12 | tool, 0d (60d) | class in this table |
| S8 | git HEAD f4ea304727ec + ancestry check | 2026-12-12 | artifact, 0d (60d) | E12 |
| S9 | arithmetic on E3/E5/E7 (interval subtraction) | 2026-12-12 | proven math, any age (not counted) | E6, E8, E10 |

9 dated sources (S1-S8 data/artifact/study/tool, all 2026-12-12, within the
60-day class), plus proven math S9 not counted against the brief's >=5.
No source older than 2026-12-12 is load-bearing.

## Ranked conclusion (first = do first)

1. **Report commit->flip, and bound READY->LANDED, never a point estimate.**
   The hub stamp is dropped by `notes_of` (`burst/supervisor.py:102-105`,
   2026-12-12), so any exact READY->LANDED second is invented. This is true
   fleet-wide, every wave.
2. **Read the batch, not the row.** git31 was 5th in both bursts; its 150s is
   the shared 107s queue gap plus burst order. Per-seat latency league tables
   from wave landings measure queue position, not seat speed.
3. **State the slug trap in every landing study's freeze paragraph.** Slug =
   landing wave here; content audited wave28/wave27. Misreading costs ~90 min
   of false dating (F5).
4. **Verify the LANDED sha in git ancestry, not from the flip note.** E12
   (ancestor of HEAD, 2026-12-12) is the evidence; the hub note text is not
   in this clone at all.
5. **Label first-try as "in git" when hub notes are censored.** E11 proves no
   FIX commit; it cannot prove no hub FIX note (F3).
6. **Keep probes dated.** The 04:30:34Z OPEN=0 probe (brief, 2026-12-12) is
   what makes "zeroed seats" a fact rather than a relayed impression.

First executable step: R1+R2 in the next landing audit brief template —
require "commit->flip seconds + batch position + censored-legs statement" and
forbid point READY->LANDED numbers. No code change in this row (docs only).

## Risks and open questions

- Claim/SEEN timestamps and the exact READY instant for
  t_261212032350e26cd6 are not in this clone (hub-only, dropped by
  `notes_of`, `burst/supervisor.py:102-105`, read 2026-12-12). The audit
  therefore bounds rather than narrates those legs.
- Flip order E9 rests on brief-relayed times (2026-12-12), not a hub fetch;
  if the brief list is unsorted or off, position 5 could shift by a place.
- 11 READY rows awaited verdicts at brief freeze (2026-12-12); their later
  fate is outside this study's scope and freeze.
- A hub-only FIX with no commit would be invisible here (F3); probability is
  low because the landed file's own CHECK block recorded a clean pass, but
  "low" is not "zero".

## FILES

- `studies/git31-wave32-landing-1212.md` (this file, new). Nothing else.

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave32-landing-1212.md`
  -> 49 (brief CHECK requires >=5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git31-wave32-landing-1212.md`
  -> exit 0, `dated=11 oldest=2026-12-12 reference=2026-12-12`, 2026-12-12.
- `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed (checker run,
  2026-12-12); last line recorded in this row's READY note.
- Arithmetic recomputed 2026-12-12: commit->flip 150s; batch span 42s;
  batch-end->first-flip 107s; flip span 54s.
- `git status` before commit showed only this file added plus pre-existing
  harness-dirtied `opencode.json` (excluded from the add), 2026-12-12.
