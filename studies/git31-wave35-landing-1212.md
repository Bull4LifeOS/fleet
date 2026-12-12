# git31 wave35 landing 2026-12-12: commit->flip 229s, 13th of 25 commits, FIFO flip order 23/23

Study date: 2026-12-12
Row studied: t_2612120431014ddc95 (git31, SL-GOAL fill22 cycle138 replacements: study git31-wave32-landing-1212)
This row: t_261212054937248079 (git31, SL-GOAL fill23 cycle146 replacements: study git31-wave35-landing-1212)
Slug: git31-wave35-landing-1212
Question: how did git31's just-landed row travel claim -> READY -> LANDED in the
2026-12-12 wave35 burst landing (25 flips 2026-12-12T05:43:28Z-05:44:26Z), what
were the measured latencies, was it first-try, and what is the ranked fleet lesson?

Freeze: hub flips are frozen at this row's brief (wave35: 25 flips
2026-12-12T05:43:28Z-2026-12-12T05:44:26Z, 23 of them allocated in this brief;
leader probe 2026-12-12T05:48:55Z OPEN=0 per seat; ~10 READY rows still awaited
verdicts at brief time). Git facts are frozen at this clone's HEAD
7b37e40f2c6dad7ae796213c70ba3b337bb9fb43 (2026-12-12T05:52:54Z) and at audit run
2026-12-12T05:56:12Z (`date -u`, this run). Stand-down probe before writing:
`studies/git31-wave35-landing-1212.md` absent and
`git log --all -- studies/git31-wave35-landing-1212.md` empty (2026-12-12).
Slug warning: this slug names the landing wave (35) of the row studied; the file
that row landed is `studies/git31-wave32-landing-1212.md`, whose own subject
landed in wave32. Rely on row ids + timestamps below, never on slug numbers.

## STUDY note (FIRST-GO, written with the first edit on this row)

- ASKS: audit git31's row t_2612120431014ddc95 from claim/SEEN/mirror through
  READY (at/by/sha) to its LANDED note; measure READY->LANDED latency,
  first-try vs FIX rounds, brief-404/mirror lag; give >=5 dated sources and a
  ranked fleet lesson.
- BEST: re-measure the chain from git (commit sha/time/parent/position in the
  batch) and bound the hub legs the clone cannot see, instead of relaying the
  brief's flip times as if they were READY times.
- DATA: git artifacts 2026-12-12 (commit `572c534`, batch
  `627154f..e528875` on base `2ca394da9218`), the landed predecessor study
  `studies/git31-wave32-landing-1212.md`, `burst/supervisor.py` (why hub stamps
  are censored), `tools/study_freshness_check.py` (60d class). The door check
  named in the kit preamble, `tools/test_study_door.py`, is absent in this
  clone (checked 2026-12-12), so this note is embedded here as in the
  predecessor studies.
- PLAN: (1) pin commit, batch position, base from git; (2) place the brief's
  LANDED flip 2026-12-12T05:43:58Z in the wave; (3) bound READY->LANDED and
  state which legs are censored and why; (4) check FIX/404 evidence in git;
  (5) rank lessons with the first step executable now.
- DONE-10/10: evidence table with timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion (first = do first), `git status` shows only this file,
  CHECK lines measured (grep date count, freshness, pytest).

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Row studied exists and carried git31 flag fill22 | t_2612120431014ddc95, "SL-GOAL study git31-wave32-landing-1212 [fill22] (burst agent git31, row t_2612120431014ddc95)" | git subject of 572c534, read 2026-12-12 |
| E2 | Landed commit (the LANDED sha) | `572c534e0e3d0f5314398a668664d6b5025b3de7`, 1 file, +166 lines `studies/git31-wave32-landing-1212.md` | `git show 572c534`, read 2026-12-12 |
| E3 | Commit instant (UTC) | 2026-12-12T05:40:09Z (local stamp 2026-12-12T00:40:09-05:00) | git committer date, read 2026-12-12 |
| E4 | Batch base | parent of first batch commit = `2ca394da9218bd1890518bd5d74f194689c8fd85` at 2026-12-12T05:28:00Z | `git rev-parse 627154f^`, read 2026-12-12 |
| E5 | Batch slice | 25 commits `627154f^..e528875` (both ends inclusive), 2026-12-12T05:39:23Z-2026-12-12T05:41:18Z (115s span) | git log slice, computed 2026-12-12 |
| E6 | Own position in commit batch | 13th of 25; 46s after first commit, 69s before last commit | arithmetic on E3/E5, computed 2026-12-12 |
| E7 | LANDED flip (hub done) | 2026-12-12T05:43:58Z per this row's brief allocation ("done 05:43:58Z") | brief, received 2026-12-12 |
| E8 | Commit->flip latency | 229s (2026-12-12T05:40:09Z -> 2026-12-12T05:43:58Z); decomposition 69s (batch remainder) + 130s (queue gap E10) + 30s (own flip offset E9) = 229s | arithmetic on E3/E7/E9/E10, computed 2026-12-12 |
| E9 | Flip position in wave | 11th of the 23 flips listed in this brief (sorted by brief times); 30s after first flip 2026-12-12T05:43:28Z, 28s before last listed flip 2026-12-12T05:44:26Z. True rank of 25 is bounded 11-13: commit rows git4 (#6) and git9 (#11) have no flip time in this brief | brief times, computed 2026-12-12 |
| E10 | Batch->flip gap | last commit 2026-12-12T05:41:18Z -> first flip 2026-12-12T05:43:28Z = 130s (queue/census before flips); 130s is 57% of the 229s in E8 | arithmetic on E5/E7, computed 2026-12-12 |
| E11 | FIFO order preserved | Flip order of the 23 brief-listed rows exactly equals their commit order (23/23 observable pairs); git31 is commit #13 and listed-flip #11 only because git4/git9 flips are unlisted here | arithmetic on E5/E9 lists, computed 2026-12-12 |
| E12 | First-try in git | exactly 1 commit touches the landed file; exactly 1 commit greps for t_2612120431014ddc95 (`572c534`); no later FIX commit for this row | `git log --all -- studies/git31-wave32-landing-1212.md` and `--grep`, read 2026-12-12 |
| E13 | Ancestry | 572c534 is an ancestor of this clone's HEAD 7b37e40 (2026-12-12T05:52:54Z), 13 commits behind it | `git merge-base --is-ancestor`, read 2026-12-12 |
| E14 | Hub legs censored | supervisor's `notes_of` drops the `at` stamp; SEEN then READY are posted right after the push (`READY <branch> <sha12>`); the land gate decides on the newest READY, holds on a FIX after READY, and requires a SEEN | `burst/supervisor.py:102-105`, `:490-491`; `superleader/land_gate.py:134-159`, read 2026-12-12 |
| E15 | Predecessor generations (same seat) | wave32 landing audited by the landed file: commit->flip 150s, 5th of 25 (`studies/git31-wave32-landing-1212.md:52-56`); wave28 landing: 216s, 17th of 25 (`studies/git31-wave28-landing-1212.md`, E14 row) — all read 2026-12-12 | predecessor studies, read 2026-12-12 |
| E16 | Fleet state at freeze (context) | Brief at freeze: probe 2026-12-12T05:48:55Z OPEN=0 per seat; ~10 READY rows awaited verdicts; Fill16b rows claimed-stuck on BURST brief-404 (mirror lag, other cohort); HELP-blocked 7 on separate rows. This brief's allocation lists no separate blocked row for git31 (unlike git13/git21/git28/git29) | brief, received 2026-12-12 |

Note on E9/E11: flip order and positions are computed from the brief's
allocation times (2026-12-12), not re-fetched from the hub in this clone.

## Findings

- **F1 commit->flip 229s is the honest latency; READY->LANDED is only bounded.**
  READY is posted after the push (`burst/supervisor.py:490-491`, read
  2026-12-12) and its stamp is dropped by `notes_of` (:102-105), so the exact
  READY->LANDED interval is censored: READY->LANDED lies in (0, 229s]. The
  229s is an upper bound, and E10 shows most of it is the shared queue wait,
  not this row's own delay.
- **F2 the wave landed as two tight bursts with a queue gap between them.**
  Git commits: 25 in 115s (2026-12-12T05:39:23Z-05:41:18Z). Hub flips: 25 in
  58s (05:43:28Z-05:44:26Z). Gap batch-end -> first flip: 130s. git31 sat
  mid-batch in both bursts (commit #13 at +46s, listed flip #11 at +30s), so
  its individual latency is the batch's latency, not a per-row effect.
- **F3 FIFO: flip order preserved commit order for every observable pair.**
  23 of 23 brief-listed flips follow their relative commit order (E11). The
  lander behaves as a queue, so a row's flip rank is predictable from its
  commit rank — git31's inferred 25-flip rank is 13 (= its commit rank), but
  that stays an inference until the git4/git9 flip times are seen (E9).
- **F4 first-try, no FIX round visible in git.** One commit for the row's file
  and one grep hit for the row id (E12); the brief lists no FIX for git31 in
  wave35. A hub-only FIX that produced no new commit cannot be excluded from
  this clone; that residue is stated, not assumed away.
- **F5 no brief-404/mirror lag for this row.** The landed file is present and
  reachable from HEAD (E13) and this row's brief was readable; the Fill16b
  404 lag named in the brief (E16) is a different cohort and this seat's
  mirror clearly caught up before the flip.
- **F6 generational variance is batch shape, not seat speed.** Same seat,
  four landings: 212s (wave27 subject), 216s (wave28), 150s (wave32: 42s
  commit span, 107s gap), 229s (wave35: 115s commit span, 130s gap) — E15.
  The two widest batches produced the two longest legs; position in the
  queue explains the rest.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | git commit 572c534e0e3d (row subject, landed file stat) | 2026-12-12 | artifact, 0d (60d) | E1-E3, E12 |
| S2 | git batch slice 627154f^..e528875 on base 2ca394da9218 | 2026-12-12 | artifact, 0d (60d) | E4-E6, E10 |
| S3 | this row's brief (wave35 flips, done times, probe 05:48:55Z OPEN=0) | 2026-12-12 | data, 0d (60d) | E7, E9, E16 |
| S4 | studies/git31-wave32-landing-1212.md (predecessor study, wave32 subject) | 2026-12-12 | study, 0d (60d) | E15, F6 |
| S5 | studies/git31-wave28-landing-1212.md (predecessor's predecessor) | 2026-12-12 | study, 0d (60d) | E15, F6 |
| S6 | burst/supervisor.py notes_of + SEEN/READY posting; superleader/land_gate.py decide() | 2026-12-12 | tool/code, 0d (60d) | E14, F1 |
| S7 | tools/study_freshness_check.py (60d tool/data class) | 2026-12-12 | tool, 0d (60d) | class in this table |
| S8 | git HEAD 7b37e40f2c6d + ancestry check | 2026-12-12 | artifact, 0d (60d) | E13 |
| S9 | arithmetic on E3/E5/E7/E9/E10 (interval subtraction, order comparison) | 2026-12-12 | proven math, any age (not counted) | E6, E8, E10, E11 |

9 dated sources (S1-S8 data/artifact/study/tool, all 2026-12-12, within the
60-day class), plus proven math S9 not counted against the brief's >=5.
No source older than 2026-12-12 is load-bearing.

## Ranked conclusion (first = do first)

1. **Report commit->flip, and bound READY->LANDED, never a point estimate.**
   The hub stamp is dropped by `notes_of` (`burst/supervisor.py:102-105`,
   2026-12-12), so any exact READY->LANDED second is invented. This is true
   fleet-wide, every wave.
2. **Read the batch, not the row.** git31's 229s decomposes into 69s batch
   remainder + 130s shared queue gap (57%) + 30s flip offset (E8). Per-seat
   latency league tables from wave landings measure queue position, not seat
   speed.
3. **Use the FIFO check before claiming a flip rank.** Commit order predicted
   flip order 23/23 here (E11); state ranks as listed-flip rank + bounds
   (11th of 23 listed, 11-13 of 25) and mark the inferred 13th as inference.
4. **Verify the LANDED sha in git ancestry, not from the flip note.** E13
   (ancestor of HEAD, 2026-12-12) is the evidence; the hub note text is not
   in this clone at all.
5. **Label first-try as "in git" when hub notes are censored.** E12 proves no
   FIX commit; it cannot prove no hub FIX note (F4).
6. **Compare generations by batch shape.** 150s vs 229s for the same seat is
   a 42s->115s commit-span and 107s->130s gap change (F6), not a seat
   regression; state the slug trap (freeze paragraph) so the next reader
   does not misdate by a wave.

First executable step: R1+R2 in the next landing audit brief template —
require "commit->flip seconds + batch position + censored-legs statement" and
forbid point READY->LANDED numbers. No code change in this row (docs only).

## Risks and open questions

- Claim/SEEN timestamps and the exact READY instant for
  t_2612120431014ddc95 are not in this clone (hub-only, dropped by
  `notes_of`, `burst/supervisor.py:102-105`, read 2026-12-12). The audit
  therefore bounds rather than narrates those legs.
- Flip order E9/E11 rests on brief-relayed times (2026-12-12), not a hub
  fetch; the git4/git9 flips (commit #6/#11) are unlisted in this brief, so
  git31's true 25-flip rank is bounded 11-13, not pinned.
- ~10 READY rows awaited verdicts at brief freeze (2026-12-12, E16); their
  later fate is outside this study's scope and freeze.
- A hub-only FIX with no commit would be invisible here (F4); probability is
  low because the landed file's own CHECK block recorded a clean pass, but
  "low" is not "zero".

## FILES

- `studies/git31-wave35-landing-1212.md` (this file, new). Nothing else.

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave35-landing-1212.md`
  -> 51 (brief CHECK requires >=5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git31-wave35-landing-1212.md`
  -> exit 0, `dated=11 oldest=2026-12-12 reference=2026-12-12`, 2026-12-12.
- `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed in 104.38s,
  measured 2026-12-12 (independent checker re-run recorded on the row).
- Arithmetic recomputed 2026-12-12: commit->flip 229s (69+130+30); batch span
  115s; batch-end->first-flip 130s; flip span 58s; FIFO order 23/23.
- `git status` before commit showed only this file added plus pre-existing
  harness-dirtied `opencode.json` (excluded from the add), 2026-12-12.
