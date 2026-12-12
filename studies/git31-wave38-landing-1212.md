# git31 wave38 landing 2026-12-12: commit->flip 250s, 7th of 21 commits, FIFO flip order 21/21

Study date: 2026-12-12
Row studied: t_261212054937248079 (git31, SL-GOAL fill23 cycle146 replacements: study git31-wave35-landing-1212)
This row: t_261212064805432902 (git31, SL-GOAL fill21c cycle151 replacements: study git31-wave38-landing-1212)
Slug: git31-wave38-landing-1212
Question: how did git31's just-landed row travel claim -> READY -> LANDED in the
2026-12-12 wave38 burst landing (21 flips 2026-12-12T06:29:22Z-06:30:23Z), what
were the measured latencies, was it first-try, and what is the ranked fleet lesson?

Freeze: hub flips are frozen at this row's brief (wave38: 21 flips
2026-12-12T06:29:22Z-06:30:23Z, all 21 allocated in this brief; leader probe
2026-12-12T06:47:42Z OPEN=0 per seat). Git facts are frozen at this clone's HEAD
406e28280acdd68a4f510f0145e637b0b03983a1 (2026-12-12T06:53:20Z) and at audit run
2026-12-12T06:56:48Z (`date -u`, this run). Stand-down probe before writing:
`studies/git31-wave38-landing-1212.md` absent and
`git log --all -- studies/git31-wave38-landing-1212.md` empty (2026-12-12).
Slug warning: this slug names the landing wave (38) of the row studied; the file
that row landed is `studies/git31-wave35-landing-1212.md`, whose own subject
landed in wave35. Rely on row ids + timestamps below, never on slug numbers.

## STUDY note (FIRST-GO, written with the first edit on this row)

- ASKS: audit git31's row t_261212054937248079 from claim/SEEN/mirror through
  READY (at/by/sha) to its LANDED note; measure READY->LANDED latency,
  first-try vs FIX rounds, brief-404/mirror lag; give >=5 dated sources and a
  ranked fleet lesson.
- BEST: re-measure the chain from git (commit sha/time/parent/position in the
  batch) and bound the hub legs the clone cannot see, instead of relaying the
  brief's flip times as if they were READY times.
- DATA: git artifacts 2026-12-12 (commit `144e7b7`, batch
  `1bea9e64..3ac874c`, 21 commits), the landed predecessor study
  `studies/git31-wave35-landing-1212.md`, `burst/supervisor.py` (why hub stamps
  are censored), `tools/study_freshness_check.py` (60d class). The door check
  named in the kit preamble, `tools/test_study_door.py`, is absent in this
  clone (checked 2026-12-12), so this note is embedded here as in the
  predecessor studies.
- PLAN: (1) pin commit, batch position, base from git; (2) place the brief's
  LANDED flip 2026-12-12T06:29:37Z in the wave; (3) bound READY->LANDED and
  state which legs are censored and why; (4) check FIX/404 evidence in git;
  (5) rank lessons with the first step executable now.
- DONE-10/10: evidence table with timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion (first = do first), `git status` shows only this file,
  CHECK lines measured (grep date count, freshness, pytest).

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Row studied exists and carried git31 flag fill23 | t_261212054937248079, "SL-GOAL study git31-wave35-landing-1212 [fill23] (burst agent git31, row t_261212054937248079)" | git subject of 144e7b7, read 2026-12-12 |
| E2 | Landed commit (the LANDED sha) | `144e7b7de58463f54b3ee9d5f66b25fca4293882`, 1 file, +178 lines `studies/git31-wave35-landing-1212.md` | `git show 144e7b7`, read 2026-12-12 |
| E3 | Commit instant (UTC) | 2026-12-12T06:25:27Z (local stamp 2026-12-12T01:25:27-05:00) | git committer date, read 2026-12-12 |
| E4 | Batch base | parent of first batch commit = `1bea9e646745e200dff10484fc78b0c739180140` at 2026-12-12T06:15:43Z | `git rev-parse 8a57cfb^`, read 2026-12-12 |
| E5 | Batch slice | 21 commits `1bea9e64..3ac874c` (both ends inclusive), 2026-12-12T06:24:38Z-06:27:21Z (163s span); the 21 subjects are exactly the 21 seats allocated in this brief | git log slice, computed 2026-12-12 |
| E6 | Own position in commit batch | 7th of 21; 49s after first commit, 114s before last commit | arithmetic on E3/E5, computed 2026-12-12 |
| E7 | LANDED flip (hub done) | 2026-12-12T06:29:37Z per this row's brief allocation ("done 06:29:37Z") | brief, received 2026-12-12 |
| E8 | Commit->flip latency | 250s (2026-12-12T06:25:27Z -> 2026-12-12T06:29:37Z); decomposition 114s (batch remainder) + 121s (queue gap E10) + 15s (own flip offset E9) = 250s | arithmetic on E3/E7/E9/E10, computed 2026-12-12 |
| E9 | Flip position in wave | 7th of the 21 flips listed in this brief (sorted by brief times); 15s after first flip 2026-12-12T06:29:22Z (git24, named FIRST flip in the brief), 46s before last flip 2026-12-12T06:30:23Z (git6, named LAST flip in the brief) | brief times, computed 2026-12-12 |
| E10 | Batch->flip gap | last commit 2026-12-12T06:27:21Z -> first flip 2026-12-12T06:29:22Z = 121s (queue/census before flips); 121s is 48% of the 250s in E8 | arithmetic on E5/E7, computed 2026-12-12 |
| E11 | FIFO order preserved | Flip order of the 21 brief-listed rows exactly equals their commit order (21/21 observable pairs; no unlisted flips in this wave, unlike wave35) | arithmetic on E5/E9 lists, computed 2026-12-12 |
| E12 | First-try in git | exactly 1 commit touches the landed file; exactly 1 commit greps for t_261212054937248079 (`144e7b7`); no later FIX commit for this row | `git log --all -- studies/git31-wave35-landing-1212.md` and `--grep`, read 2026-12-12 |
| E13 | Ancestry | 144e7b7 is an ancestor of this clone's HEAD 406e282 (2026-12-12T06:53:20Z), 15 commits behind it | `git merge-base --is-ancestor`, read 2026-12-12 |
| E14 | Hub legs censored | supervisor's `notes_of` drops the `at` stamp; SEEN then READY are posted right after the push (`READY <branch> <sha12>`); the land gate decides on the newest READY, holds on a FIX after READY, and requires a SEEN | `burst/supervisor.py:102-105`, `:490-491`; `superleader/land_gate.py:134-159`, read 2026-12-12 |
| E15 | Predecessor generations (same seat) | wave27 subject 212s, wave28 subject 216s, wave32 subject 150s (42s batch span, 107s gap), wave35 subject 229s (115s span, 130s gap) — all commit->flip, read 2026-12-12 | `studies/git31-wave35-landing-1212.md` E15/F6 |
| E16 | Fleet state at freeze (context) | Brief at freeze: probe 2026-12-12T06:47:42Z OPEN=0 per seat for all 21; HELP-blocked 7 still blocked on separate rows; claimed pool noted as mirror-lag BURST rows (fill16b/fill5b brief-404s, other cohort). This brief's allocation lists a separate blocked row for git21/git29/git41, not for git31 | brief, received 2026-12-12 |

Note on E9/E11: flip order and positions are computed from the brief's
allocation times (2026-12-12), not re-fetched from the hub in this clone.

## Findings

- **F1 commit->flip 250s is the honest latency; READY->LANDED is only bounded.**
  READY is posted after the push (`burst/supervisor.py:490-491`, read
  2026-12-12) and its stamp is dropped by `notes_of` (:102-105), so the exact
  READY->LANDED interval is censored: READY->LANDED lies in (0, 250s]. The
  250s is an upper bound, and E10 shows most of it is the shared queue wait,
  not this row's own delay.
- **F2 the wave landed as two tight bursts with a queue gap between them.**
  Git commits: 21 in 163s (2026-12-12T06:24:38Z-06:27:21Z). Hub flips: 21 in
  61s (06:29:22Z-06:30:23Z). Gap batch-end -> first flip: 121s. git31 sat
  early-mid batch in both bursts (commit #7 at +49s, flip #7 at +15s), so its
  individual latency is the batch's latency, not a per-row effect.
- **F3 FIFO: flip order preserved commit order for every observable pair.**
  21 of 21 flips follow their relative commit order (E11), and the brief's
  independently named FIRST (git24, 06:29:22Z) and LAST (git6, 06:30:23Z)
  flips match the computed ends. The lander behaves as a queue, so a row's
  flip rank is predictable from its commit rank — here exactly, with no
  unlisted-flip residue (contrast wave35, E15 predecessor).
- **F4 first-try, no FIX round visible in git.** One commit for the row's file
  and one grep hit for the row id (E12); the brief lists no FIX for git31 in
  wave38. A hub-only FIX that produced no new commit cannot be excluded from
  this clone; that residue is stated, not assumed away.
- **F5 no brief-404/mirror lag for this row.** The landed file is present and
  reachable from HEAD (E13) and this row's brief was readable; the mirror-lag
  BURST cohort named in the brief (E16) is a different pool. Note the batch
  itself mixes fill23 and fill16b subjects (E5) and all 21 landed, so any
  404 lag hit those seats before this batch, not during it.
- **F6 generational variance is batch shape, not seat speed.** Same seat,
  five landings: 212s (wave27 subject), 216s (wave28), 150s (wave32: 42s
  commit span, 107s gap), 229s (wave35: 115s commit span, 130s gap), 250s
  (wave38: 163s commit span, 121s gap) — E15 + E8. The widest commit span
  yet (163s) produced the longest leg despite a mid-range queue gap; queue
  position and batch width explain the trend, not the seat.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | git commit 144e7b7de584 (row subject, landed file stat) | 2026-12-12 | artifact, 0d (60d) | E1-E3, E12 |
| S2 | git batch slice 1bea9e64..3ac874c | 2026-12-12 | artifact, 0d (60d) | E4-E6, E10, E11 |
| S3 | this row's brief (wave38 flips, done times, probe 06:47:42Z OPEN=0) | 2026-12-12 | data, 0d (60d) | E7, E9, E16 |
| S4 | studies/git31-wave35-landing-1212.md (predecessor study, wave35 subject) | 2026-12-12 | study, 0d (60d) | E15, F6 |
| S5 | studies/git31-wave32-landing-1212.md (predecessor's predecessor) | 2026-12-12 | study, 0d (60d) | E15 (via S4), F6 |
| S6 | burst/supervisor.py notes_of + SEEN/READY posting; superleader/land_gate.py decide() | 2026-12-12 | tool/code, 0d (60d) | E14, F1 |
| S7 | tools/study_freshness_check.py (60d tool/data class) | 2026-12-12 | tool, 0d (60d) | class in this table |
| S8 | git HEAD 406e28280acd + ancestry check | 2026-12-12 | artifact, 0d (60d) | E13 |
| S9 | arithmetic on E3/E5/E7/E9/E10 (interval subtraction, order comparison) | 2026-12-12 | proven math, any age (not counted) | E6, E8, E10, E11 |

9 dated sources (S1-S8 data/artifact/study/tool, all 2026-12-12, within the
60-day class), plus proven math S9 not counted against the brief's >=5.
No source older than 2026-12-12 is load-bearing.

## Ranked conclusion (first = do first)

1. **Report commit->flip, and bound READY->LANDED, never a point estimate.**
   The hub stamp is dropped by `notes_of` (`burst/supervisor.py:102-105`,
   2026-12-12), so any exact READY->LANDED second is invented. This is true
   fleet-wide, every wave.
2. **Read the batch, not the row.** git31's 250s decomposes into 114s batch
   remainder + 121s shared queue gap (48%) + 15s flip offset (E8). Per-seat
   latency league tables from wave landings measure queue position, not seat
   speed.
3. **Use the FIFO check before claiming a flip rank.** Commit order predicted
   flip order 21/21 here (E11) and matched the brief's named FIRST/LAST
   flips (E9); where the brief lists every flip, the rank is exact (7th),
   not bounded.
4. **Verify the LANDED sha in git ancestry, not from the flip note.** E13
   (ancestor of HEAD, 2026-12-12) is the evidence; the hub note text is not
   in this clone at all.
5. **Label first-try as "in git" when hub notes are censored.** E12 proves no
   FIX commit; it cannot prove no hub FIX note (F4).
6. **Compare generations by batch shape.** 229s vs 250s for the same seat is
   a 115s->163s commit-span and 130s->121s gap change (F6), not a seat
   regression; state the slug trap (freeze paragraph) so the next reader
   does not misdate by a wave.

First executable step: R1+R2 in the next landing audit brief template —
require "commit->flip seconds + batch position + censored-legs statement" and
forbid point READY->LANDED numbers. No code change in this row (docs only).

## Risks and open questions

- Claim/SEEN timestamps and the exact READY instant for
  t_261212054937248079 are not in this clone (hub-only, dropped by
  `notes_of`, `burst/supervisor.py:102-105`, read 2026-12-12). The audit
  therefore bounds rather than narrates those legs.
- Flip order E9/E11 rests on brief-relayed times (2026-12-12), not a hub
  fetch; this wave at least lists all 21 flips, so no rank is left bounded.
- A hub-only FIX with no commit would be invisible here (F4); probability is
  low because the landed file's own CHECK block recorded a clean pass, but
  "low" is not "zero".
- The brief freeze (probe 2026-12-12T06:47:42Z) precedes this clone's HEAD
  (406e282, 2026-12-12T06:53:20Z); rows landed or claimed between those
  times are outside this study's scope by construction.

## FILES

- `studies/git31-wave38-landing-1212.md` (this file, new). Nothing else.

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave38-landing-1212.md`
  -> 52 (brief CHECK requires >=5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git31-wave38-landing-1212.md`
  -> exit 0, `dated=11 oldest=2026-12-12 reference=2026-12-12`, 2026-12-12.
- `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed in 125.58s,
  measured 2026-12-12 (independent checker re-run recorded on the row).
- Arithmetic recomputed 2026-12-12: commit->flip 250s (114+121+15); batch span
  163s; batch-end->first-flip 121s; flip span 61s; FIFO order 21/21.
- `git status` before commit showed only this file added plus pre-existing
  harness-dirtied `opencode.json` (excluded from the add), 2026-12-12.
