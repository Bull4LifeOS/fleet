# git7 wave175 landing audit: 25th (last) flip of a 25-commit chunk, 234 s commit->note, and a landed artifact that was a one-line note restamp two later filings overwrote

Slug: `studies/git7-wave175-landing-1212.md` · Study date: 2026-12-12 · Seat: git7 ·
Subject row: `t_2612120954462ca3e0` (git7, `SL-X I-s07: a repeated fault gets a check, not a note`;
board done 2026-12-12T11:44:47Z per this row's brief, the last flip of the quoted
wave window) · This row: `t_2612121149061b32f8` (git7, SL-GOAL fill23 / cycle175
replacements).

Freeze times, each stated on the line that uses it (never smoothed):
brief-relayed wave window 2026-12-12T11:42:44Z-11:44:47Z (123 s, 23 allocated done
times) and leader probe 2026-12-12T11:46:38Z (OPEN=0 for git7); git-measured chunk
2026-12-12T11:39:53Z-11:40:53Z (25 commits, 60 s); repo freeze in this worktree
HEAD `a963a122f71f` (committer 2026-12-12T13:41:37Z) with `origin/main` at
`19b9c24d5e8f` (committer 2026-12-12T14:40:18Z, 28 commits ahead of HEAD, measured
this session); wall-clock freeze of this study 2026-12-12T14:55:36Z UTC
(`date -u`, measured this session). The hub board is not in this clone, so no hub
clock is recomputed here.

Stand-down (Done-when 0): `studies/git7-wave175-landing-1212.md` was absent at
build start (measured 2026-12-12: direct path check returned no such file, and
`ls studies/*wave175*` listed the other seats' files only), so no sibling row
landed this slug first and nothing is stood down.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git7's own just-landed row `t_2612120954462ca3e0` end to end on
  labelled clocks — filing -> claim/SEEN -> READY (at/by/sha) -> squash ->
  board LANDED note — with the exact SHA, the READY->LANDED latency or an
  honest bound, a first-try vs FIX-rounds verdict, whether any brief-404 /
  mirror lag touched this row, >=5 dated sources inside thresholds, and a
  ranked fleet lesson (first = do first). One new file only: this slug. The
  seat's own separate blocked row is not named for git7 in this brief
  (contrast git29/git41), and that is stated, not assumed.
- BEST: reuse-after-audit of the landed sibling studies for this very window
  — `studies/git5-wave175-landing-1212.md` (labelled B/G/D clocks, squash
  verified mechanically, position-not-speed reading) and
  `studies/git29-wave175-landing-1212.md` (the 25-commit chunk replay, the
  171-234 s commit->note band, the READY-second absence) — then measure only
  what is new for this row: its landed artifact is a one-line restate of a
  STUDY note, and the same file was touched by six more same-title filings
  on 2026-12-12. The gap this file owns is that recurrence.
- DATA (all measured 2026-12-12 in this clone unless labelled B): squash
  `b4ff8933ad0bd16af319aeea84a7ee2036e5fd72`, committer
  2026-12-12T06:40:53-05:00 = 11:40:53Z, 1 file / +1/-1
  (`skills/superleader/references/self-improvement-retro.md`), single parent
  `5e5ec3311ba4` (git5's fill38 study squash, 11:40:51Z), position 25 of the
  25-commit chunk (`git rev-list --count 94b3a106dde5..b4ff8933ad0b` = 25);
  the diff's only content is the STUDY note's row-id line re-stamped from
  `t_261212075314785ec8` to this row id; rule 3, the `<!-- exam-case: S07 -->`
  marker (exactly once, line 26) and the checklist line (line 82) unchanged
  at that blob. Row-id decode `261212095446` = 2026-12-12T09:54:46Z (D).
  `tools/test_study_door.py` does not exist in this checkout (`tools/` holds
  only `study_freshness_check.py`), so per in-tree precedent
  (`studies/git29-wave175-landing-1212.md:23-30`) this note ships inside the
  deliverable and the operative checks are the freshness tool, the brief
  CHECK and the full suite.
- PLAN: (1) stand-down check (done); (2) evidence table with a provenance
  tier per cell (B brief-relayed / G git-measured / D derived / absent);
  (3) recompute every interval with stdlib `datetime`; (4) squash
  equivalence by ancestor + blob read, and audit *what* the landed diff
  actually changed; (5) the same-file S07 recurrence table from
  `git log -- <path>`; (6) first-try and brief-404 verdicts as far as
  evidence reaches; (7) ranked fleet lessons, winner first; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  its output is recorded below.
- DONE-10/10: evidence table carrying row ids, timestamps and the LANDED sha
  with freeze times stated; READY->LANDED reported as a bound (never an
  invented instant); first-try/FIX and mirror-lag verdicts stated as far as
  evidence reaches and labelled where they are evidence statements rather
  than hub facts; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion with the winner first; `git status` shows only this one
  studies file added (the `opencode.json` harness edit is pre-existing, left
  uncommitted, per landed precedent `studies/git29-wave175-landing-1212.md`);
  full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git7's subject row `t_2612120954462ca3e0` was flipped done at
2026-12-12T11:44:47Z on the hub-note clock — the last of the 23 allocated
flips inside a 25-commit git chunk — leaving git7 at OPEN=0 by the
2026-12-12T11:46:38Z probe. Its landed commit `b4ff8933ad0b` carries committer
time 11:40:53Z and changed exactly one line. Which legs are repo-provable, what
is READY->LANDED when no READY second exists in this clone, was this first-try,
did any brief-404 / mirror lag touch it, and — the part no sibling study owns —
what did that one landed line actually do to the file, and what happened to it
afterwards?

Answer the stamps force (each measured this session): the squash is on main,
ancestor-tested and its blob read (F1); commit->note is 234 s, the largest of
the n=23 band 171-234 s because this row is last in both orderings (F2);
READY->LANDED has no point value here, only 234 s < x <= 7081 s (F3); the
verdicts are first-try-in-evidence and no mirror leg named (F4); and the landed
artifact was a one-line restate of a STUDY note — the seventh same-title filing
on that file that day, and the fifth answer given as a note rather than a check
(F5).

## Evidence boundary (read before the tables)

- **Git-measured (label G)** — read from commit objects in this clone,
  2026-12-12: the squash `b4ff8933ad0b` (parent, committer, stat, blob), the
  25-commit chunk from first parent `94b3a106dde5` (Feed commit, 11:30:23Z) to
  and including `b4ff8933ad0b`, the six other commits touching
  `skills/superleader/references/self-improvement-retro.md` on 2026-12-12,
  HEAD `a963a12` (13:41:37Z) and `origin/main` `19b9c24` (14:40:18Z).
- **Brief-relayed (label B)** — this row's fill23 brief (row
  `t_2612121149061b32f8`): the subject row's done time 2026-12-12T11:44:47Z,
  the quoted window 11:42:44Z-11:44:47Z for 25 landed git rows, the leader
  probe 11:46:38Z with OPEN=0 for each allocated seat, 8 READY rows awaiting
  verdicts (git2/git3/git6/git9/git11/git39/git42/git43), 16 fill16 rows
  claimed BURST brief-404 (mirror lag), git15's FIX round-1 in flight, the 7
  HELP-blocked rows, and scoped landed >= 793 (cycle175). No board file in this
  clone carries them, so they are quoted, never recomputed.
- **Derived from the row id (label D)** — the first 12 digits as YYMMDDHHMMSS
  UTC: subject filed 2026-12-12T09:54:46Z; this refill row filed
  2026-12-12T11:49:06Z. D clocks are labelled and no finding rests on one
  alone.
- **Gate-coded (label G-code)** — `superleader/land_gate.py:100-159` requires
  a SEEN note before the newest READY, no FIX after it, and the READY naming
  the branch head. So hub-side SEEN and READY notes must have existed before
  the squash; their instants and the READY sha are not in this clone.
- **Absent (named, never filled)** — claim/SEEN/READY instants, READY
  at/by/sha, any FIX note text, the READY branch object
  `burst/t_2612120954462ca3e0` (measured absent: `git branch -a` has no hit),
  and any BURST-404/mirror leg for this row. Each absence bounds a named
  claim; none is read as a measured zero.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_2612120954462ca3e0` filed (id-stamped) | 09:54:46Z | 0 (origin) | D: row id |
| E2 | Claim / SEEN / mirror / READY legs (at/by/sha) | not in clone | — | Absent (boundary); existence of SEEN+READY before E5 is G-code (`land_gate.py:100-159`) |
| E3 | READY branch object `burst/t_2612120954462ca3e0` | not in clone | — | G: `git branch -a`, no hit, measured 2026-12-12 |
| E4 | Squash `b4ff8933ad0bd16af319aeea84a7ee2036e5fd72` on main: `SL-X I-s07: a repeated fault gets a check, not a note (burst agent git7, row t_2612120954462ca3e0)`, 1 file / +1 / -1, parent `5e5ec3311ba4` | 11:40:53Z | 6367 s after E1 | G: `git show` / `git log` this session |
| E5 | Landed artifact at E4: `skills/superleader/references/self-improvement-retro.md` — the STUDY note's row-id line re-stamped from `t_261212075314785ec8`; rule 3, the S07 marker (exactly once) and the checklist line byte-identical | 11:40:53Z | see F5: content superseded 919 s later | G: `git show b4ff8933ad0b` + blob read |
| E6 | Board LANDED flip for the subject row (brief done time) | 11:44:47Z | 234 s after E4; 7081 s after E1 | B: fill23 brief allocation (git7) |
| E7 | Chunk position: 25 of 25 commits, 11:39:53Z-11:40:53Z (60 s); predecessor #24 git5 at 11:40:51Z (gap 2 s), chunk first parent `94b3a106dde5` (11:30:23Z); the range holds exactly 25 commits, every one attributed to a git seat and row in its subject, so no non-seat commit interleaves (git-measured) | 11:40:53Z | 2 s after #24; 60 s after #1 | G: `git rev-list` / `git log --first-parent` |
| E8 | Wave position in board order: 23rd of the 23 allocated done times (last flip) | 11:44:47Z | 123 s after the first allocated done 11:42:44Z | B + G-derived: allocation times + chunk order |
| E9 | Leader probe freeze: OPEN=0 for git7 | 11:46:38Z | 111 s after E6; 345 s after E4 | B: fill23 brief intent |
| E10 | This refill row `t_2612121149061b32f8` filed (the seat's replacement work) | 11:49:06Z | 148 s after E9; 259 s after E6 | D: row id; deltas vs B clocks |
| E11 | Repo freeze in this worktree: HEAD `a963a122f71f` (git25 wave174 study) | 13:41:37Z | 7010 s after E6 | G: `git show -s HEAD` this session |
| E12 | Repo freeze, remote tip: `origin/main` `19b9c24d5e8f` (git19 wave175 study), 28 commits ahead of HEAD | 14:40:18Z | 10 531 s after E6 | G: `git log -1 origin/main` this session |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed -> squash 6367 s = 106 min 07 s (E1 -> E4).
- squash -> board LANDED note 234 s (E4 -> E6).
- filed -> board LANDED note 7081 s = 118 min 01 s (E1 -> E6).
- squash -> probe 345 s; board note -> probe 111 s; board note -> this row's
  filing 259 s.
- **READY->LANDED: no point value exists in this clone.** A READY must fall
  after filing and before the squash (G-code), so
  234 s < READY->LANDED <= 7081 s. The lower bound is the squash->board leg
  itself; the upper bound is filed->board. Reporting a point value would
  invent a hub second.
- First-try verdict: **first-try-in-evidence, not first-try-proven.** No FIX
  note is named for this row in the brief or in the clone
  (`git log --grep t_2612120954462ca3e0` returns exactly one commit, E4), and
  the landed diff carries no test or brief-404 marker. A hub-side FIX before
  the squash cannot be excluded from this clone, so "no FIX" is an evidence
  statement.
- Brief-404 / mirror verdict: **none named for this row; the lag is therefore
  unmeasurable, never zero.** The brief's mirror-lag context names the 16
  fill16 rows and git15's FIX round; git7's allocation carries no such label,
  and this row's brief was readable, so no mirror leg exists to measure.
- Separate blocked row: **none named for git7.** The brief records separate
  blocked rows for the git29 and git41 seats, and its HELP-blocked count of 7
  matches the earlier in-tree freeze that lists git13/git21/git28/git29/git41/
  git5/git6 and not git7 (`studies/fill19-fill27-landed-rate-1212.md:74-76`,
  dated 2026-12-12, quoted at the brief freeze). git7's row is not conflated
  with any blocked row.

## What the landed line actually changed (the part no sibling study owns)

The subject row is the SL-X I-s07 row for git7. Its whole diff is one swapped
row id inside an HTML-comment STUDY note at the top of
`skills/superleader/references/self-improvement-retro.md` — the same change
shape the four preceding same-title filings of that day made, and the same
change the seat had already landed 6950 s earlier.

| # | Squash (G) | Seat / row | Diff stat in the file | What changed |
|---|---|---|---|---|
| 1 | 03:39:20Z `3fbb10a` | git2 / t_26121202532583d7e3 | +9 / -0 | STUDY note block added; rule 3 untouched |
| 2 | 04:39:30Z `d67e425` | git7 / t_26121203531115f31b | +3 / -3 | note re-stamped to the new row id; DATA/PLAN lines edited |
| 3 | 07:24:47Z `f0b6dc3` | git7 / t_261212065320328199 | +2 / -2 | note re-stamped; one DATA line edited |
| 4 | 09:45:03Z `64612b0` | git7 / t_261212075314785ec8 | +1 / -1 | row-id line only |
| 5 | **11:40:53Z `b4ff8933ad0b`** | **git7 / t_2612120954462ca3e0 (subject)** | **+1 / -1** | **row-id line only** |
| 6 | 11:56:12Z `1198c3a` | git4 / t_261212114533b92213 | +1 / -1 | row-id line only; overwrites the subject's content 919 s after it landed |
| 7 | 14:10:50Z `163cc8d` | git1 / t_2612121230210aef4b | +16/-11 doc, +91/-14 test | rule 3 and the checklist line reworded to state each guarantee once, and the pin test `tests/audit/test_self_improvement_retro_s07.py` replaced with tests that fail on a duplicated or dropped guarantee |

Read: six filings answered the same "repeated fault gets a check, not a note"
with edits to a note in the file (a sentence written into a file — the very
thing rule 3, as it then stood, forbids); the seventh answered with a check.
The subject row is the middle of the three one-line re-stamps, and its landed
content did not survive the next same-file commit: 1198c3a replaced that STUDY
note 919 s later, and 163cc8d rewrote rule 3 itself 8997 s after the squash.
The subject row's own STUDY note claims the pin test passes at baseline (7
passed); the pin test file it names existed before this row (`e95b595`,
2026-12-10, added by git4) and is the carrier the seventh filing extended.

## Cohort batch table — the 25-commit chunk (one lander pass)

Squash times are G (committer UTC); done times are B (fill23 brief); the two
seats absent from the fill23 allocation are named from the chunk itself.

| Pos | Seat | Row | Squash (G) | Board done (B) | commit->note | Filed (D) -> squash |
|---|---|---|---|---|---|---|
| 1 | git19 | t_261212103359c01fdf | 11:39:53Z | 11:42:44Z | 171 s | 3954 s |
| 2 | git29 | t_26121210341626cd01 | 11:39:57Z | 11:42:56Z | 179 s | 3941 s |
| 3 | git35 | t_2612121034266ea35e | 11:40:00Z | 11:43:08Z | 188 s | 3934 s |
| 4 | git33 | t_261212103423e2056e | 11:40:02Z | 11:43:13Z | 191 s | 3939 s |
| 5 | git31 | t_261212103419fa05e9 | 11:40:05Z | 11:43:16Z | 191 s | 3946 s |
| 6 | git27 | t_261212103413e61a53 | 11:40:08Z | 11:43:19Z | 191 s | 3955 s |
| 7 | git46 | t_261212103444077f9c | 11:40:10Z | 11:43:21Z | 191 s | 3926 s |
| 8 | git34 | t_261212103424e948d1 | 11:40:13Z | 11:43:27Z | 194 s | 3949 s |
| 9 | git32 | t_2612121034215e3374 | 11:40:16Z | 11:43:29Z | 193 s | 3955 s |
| 10 | git36 | t_261212103428cb512b | 11:40:18Z | 11:43:32Z | 194 s | 3950 s |
| 11 | git37 | t_26121210342926f3bf | 11:40:21Z | 11:43:35Z | 194 s | 3952 s |
| 12 | git1 | t_2612120954099eeb72 | 11:40:23Z | not in brief allocation | — | 6374 s |
| 13 | git44 | t_2612121034413eb0bf | 11:40:26Z | 11:43:40Z | 194 s | 3945 s |
| 14 | git10 | t_261212095457903338 | 11:40:29Z | 11:43:43Z | 194 s | 6332 s |
| 15 | git50 | t_2612121034518617b8 | 11:40:31Z | 11:43:46Z | 195 s | 3940 s |
| 16 | git41 | t_261212103436a3a7ed | 11:40:33Z | 11:43:56Z | 203 s | 3957 s |
| 17 | git48 | t_2612121034476dd1b5 | 11:40:35Z | 11:44:02Z | 207 s | 3948 s |
| 18 | git49 | t_2612121034496c1985 | 11:40:38Z | 11:44:13Z | 215 s | 3949 s |
| 19 | git47 | t_2612121034467dea3c | 11:40:40Z | 11:44:17Z | 217 s | 3954 s |
| 20 | git40 | t_261212103435013f15 | 11:40:42Z | 11:44:23Z | 221 s | 3967 s |
| 21 | git45 | t_261212103443d06ec0 | 11:40:44Z | 11:44:27Z | 223 s | 3961 s |
| 22 | git4 | t_261212095427687639 | 11:40:46Z | not in brief allocation | — | 6379 s |
| 23 | git8 | t_2612120954577e11ca | 11:40:48Z | 11:44:34Z | 226 s | 6351 s |
| 24 | git5 | t_26121210334933ef4a | 11:40:51Z | 11:44:42Z | 231 s | 4022 s |
| 25 | **git7** | **t_2612120954462ca3e0** | **11:40:53Z** | **11:44:47Z** | **234 s** | **6367 s** |

Read: 25 commits landed in a 60 s span; their 23 allocated done times span
123 s, so the wave board time is a batch stamp, not lander work per row. The
allocated lags fall monotonically across commit order (234 -> 171 s), and the
subject row owns the largest lag precisely because it is last — position, not
seat speed. The 25-commit range holds two rows absent from this brief's
allocation (git1 at #12, git4 at #22): those two seats were refilled by other
fill rows (git1 fill178, git4 fill2b, both measured in this clone's history),
which is why 25 landed rows zeroed 23 seats. Filed->squash clusters by filing
wave, not by seat: the 09:54 wave (git7 6367 s, git8 6351 s, git10 6332 s,
git1 6374 s, git4 6379 s) and the 10:33 wave (3926-4022 s) all landed inside
the same 60 s squash batch, so filed->done grades the queue, never the seat.

## Findings

**F1 — The landing is on main and the squash is equivalent to its own diff.**
`b4ff8933ad0b` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0,
measured 2026-12-12), its single parent is git5's squash `5e5ec3311ba4`, its
stat is exactly one file, and the blob it landed
(`669d88fb0138c2d42cb7c78c8e054aaf969ca5a3`) is readable at that commit and
differs from the HEAD blob (`3e2caaf010197080199dee253bbbdf0c2bf8e49f`) only
because two later same-file commits changed it. The subject line carries seat
+ row id, the surviving join key after a squash. The READY branch object is
absent from this clone, so no READY-tree -> squash-tree diff is possible;
equivalence rests on the squash-to-main read.

**F2 — The last flip carries the largest commit->note lag, and that is
position.** Subject lag 234 s (11:40:53Z squash -> 11:44:47Z note) is the
top of the n=23 allocated band 171-234 s; across commit order the lags fall
234 -> 171 s with ties at 194 s and 191 s, and note order equals commit order
23/23. This matches the sibling cut's reading (`studies/git29-wave175-landing-1212.md`:
same band, same falling shape) and cannot be separated from batch note
flushing in this clone. The commit span (60 s) and the note span (123 s) are
separate legs (2.05x); neither is a per-row lander time.

**F3 — READY->LANDED is bounded, not measured.** The READY instant, sha, and
by are absent (E2/E3), and `notes_of` drops `at` (`burst/supervisor.py:102-106`),
so board consumers cannot recover it either. Bounds: 234 s < READY->LANDED
<= 7081 s. A point value today would be invented. This is a standing
instrumentation gap across cuts for this seat, not a one-off.

**F4 — First-try-in-evidence; mirror lag unmeasurable.** Exactly one commit
carries the row id, no FIX note is named for it anywhere in the brief or the
clone, and no brief-404 label touches git7's allocation. A hub-side FIX round
before the squash is not excludable from this clone, so the honest verdict is
"no FIX named" rather than "no FIX".

**F5 — The repeated fault the row was filed for recurred inside the row's own
answers.** The subject row's title is "a repeated fault gets a check, not a
note"; the file answers that fault with six note edits and one check (table
above). The subject row is the middle one-line re-stamp, 6950 s after the seat
had already landed the same one-line change for a previous row id, and its
landed content survived only 919 s before the next same-file commit
re-stamped it. The check that answered the fault arrived at 14:10:50Z, 8997 s
after this row's squash, from a different seat (git1). Grading this row as
"landed, done" on the brief's done time alone would score a restate as
progress; grading it as "fixed the fault" would be false. The measurable
statement: for the whole 2026-12-12 sequence on that file, restates = 6,
checks = 1.

**F6 — Honest negatives.** (a) Claim/SEEN/READY instants, READY sha/by, FIX
texts and the READY branch object are absent (E2/E3); every leg touching them
is bounded or named absent. (b) git7 has no separate blocked row named in this
brief (contrast git29/git41); the HELP-blocked freeze is quoted, not
re-measured, and decays as verdicts land. (c) The 8 READY rows, the 16 fill16
BURST-404 rows and git15's FIX round are brief-relayed at the 11:46:38Z
freeze; by this study's repo freeze (14:40:18Z) several of those seats' own
studies are already on `origin/main` (git3, git9, git39 wave176 studies, plus
fill23 siblings git10/git19/git31/git36/git37/git40/git46/git48, measured), so
those counts are freeze state, never current state. (d) No hub clock is
recomputed anywhere in this file.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row `t_2612121149061b32f8`): git7 allocation done 11:44:47Z, 25 landed rows, window 11:42:44Z-11:44:47Z, probe 11:46:38Z OPEN=0, 8 READY rows, 16 fill16 brief-404, git15 FIX round, HELP-blocked 7, landed >= 793 | 2026-12-12 | method (2y) | E6, E8, E9; F4; F6 |
| S2 | squash `b4ff8933ad0b` `git show` / `git log` / `git rev-list` / `git merge-base --is-ancestor` / blob reads re-measured in this worktree | 2026-12-12 | tool (60d) | E4, E5, E7; F1; cohort table |
| S3 | landed artifact `skills/superleader/references/self-improvement-retro.md` at `b4ff8933ad0b` and at HEAD (rule 3, S07 marker count, checklist line) | 2026-12-12 | tool (60d) | E5; F5; the recurrence table |
| S4 | the file's full commit history on 2026-12-12 (`git log -- <path>`: `3fbb10a`, `d67e425`, `f0b6dc3`, `64612b0`, `b4ff8933ad0b`, `1198c3a`, `163cc8d`) | 2026-12-12 | tool (60d) | F5; recurrence table |
| S5 | pin test `tests/audit/test_self_improvement_retro_s07.py` (added `e95b595`, 2026-12-10; extended by `163cc8d`, 2026-12-12) | 2026-12-10 / 2026-12-12 | tool (60d) | F5 (the check vs the restates) |
| S6 | `studies/git29-wave175-landing-1212.md` (25-commit chunk replay, 171-234 s band, falling shape, READY-second absence) | 2026-12-12 | tool (60d) | F2, F3; cohort band |
| S7 | `studies/git5-wave175-landing-1212.md` (labelled B/G/D clocks, squash verified mechanically, position-not-speed reading) | 2026-12-12 | tool (60d) | evidence-boundary form; F2; cohort table |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74-76` (2026-12-12T01:27:04Z freeze listing the 7 HELP-blocked rows, git7 not among them) | 2026-12-12 | tool (60d) | separate-blocked-row verdict |
| S9 | `superleader/land_gate.py:100-159` (SEEN before READY, no FIX after, READY names head) | 2026-12-12 (in tree) | tool (60d) | E2 existence bound; F3 |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) | 2026-12-12 (in tree) | tool (60d) | F3 |
| S11 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds) | 2026-12-12 (in tree) | tool (60d) | sources classing; CHECK |

In-threshold dated sources: S1-S11 = 11 (>= 5 required), all dated inside the
60-day tool threshold at the 2026-12-12 reference (the row-id filing decode in
S1 is a method statement carried by the brief, and every arithmetic leg below
is proven math).

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): filed->squash 6367 s; squash->note
  234 s; filed->note 7081 s; note->probe 191 s; squash->probe 345 s;
  note->this-row filing 208 s; chunk commit span 60 s; allocated note span
  123 s; chunk commit span / note span = 2.05x.
- Little's law: one lander pass serving 25 READY rows means a row's
  filed->done time is dominated by queue age at batch time; the cluster split
  (09:54 wave 6332-6379 s vs 10:33 wave 3926-4022 s into one 60 s batch) is the
  measurable term, not seat throughput.
- Rule of three: one wave175 chunk (n=25, one pass) supports no rate claim;
  the 171-234 s band is an observation on this batch, not a distribution.

## Ranked conclusion (first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

1. **R1 — Gate a restate before it lands: a diff that only rewrites a note,
   a comment or a rule's own restatement in a reference file is not a change,
   and must fail a check first.** Evidence: the S07 file took six
   note-editing filings on 2026-12-12 before one check answered it, and the
   subject row is the middle one-line re-stamp of three (F5). Action: extend
   the existing pin test surface so that a change to
   `skills/superleader/references/self-improvement-retro.md` that leaves rule
   3, its marker and the checklist line untouched — i.e. a STUDY-note
   re-stamp — fails red, and a change that alters a guarantee or its pin
   fails green. This is the kit's own S07 rule, measured on the kit's own
   file, and it is cheap. (5 / 5 / 5 -> 5.00)
2. **R2 — Make the READY leg clone-visible: keep `at` in `notes_of`
   (`burst/supervisor.py:102-106`) and stamp `commit_at` on LANDED notes, so
   READY->LANDED is measured, not bounded.** For this row it is only
   234 s < x <= 7081 s (F3); the sibling cut names the same gap as its rank 1
   (S6), which is corroboration, not duplication. (5 / 4 / 5 -> 4.70)
3. **R3 — Read the chunk from git, not the allocation list, and report commit
   span and note span as separate legs.** 25 commits in the range, two of them
   seats other fill rows refilled (git1 fill178, git4 fill2b), so "25 landed,
   23 zeroed" is a measurement, not an allocation artefact; and the falling
   234 -> 171 s shape must never be read as the last seat being slow (F1, F2).
   (4 / 5 / 4 -> 4.30)
4. R4 — **Refuted: rank a seat on its wave lag or its filed->done leg.** The
   last flip's 234 s is the band's top only because of position (F2), and the
   09:54 filing legs (6332-6379 s) landed in the same 60 s batch as the 10:33
   legs (3926-4022 s) (cohort table). Report spans and legs; do not publish a
   seat speed trend from one batch. (1 / 2 / 5 -> 2.50)

## FILES

- studies/git7-wave175-landing-1212.md (new; the only file in the committed
  diff. The `opencode.json` modification is a pre-existing harness seat edit,
  present before this row's first edit, left uncommitted per landed precedent
  `studies/git29-wave175-landing-1212.md` and `studies/git5-wave33-landing-1212.md`.)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave175-landing-1212.md`
  -> `46` (exit 0; >= 5 required) — recorded with the suite last line on
  the row's READY note (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git7-wave175-landing-1212.md`
  -> exit 0, no STALE line (checker sub-agent run, 2026-12-12).
- Squash spot-checks (this session): `git merge-base --is-ancestor b4ff8933ad0b HEAD`
  exit 0; blob `669d88fb0138c2d42cb7c78c8e054aaf969ca5a3` at `b4ff8933ad0b`;
  `git rev-list --count 94b3a106dde5..b4ff8933ad0b` = 25;
  `git branch -a` has no `burst/t_2612120954462ca3e0`.
- Arithmetic spot-checks (stdlib `datetime`, recomputed 2026-12-12):
  09:54:46Z -> 11:40:53Z = 6367 s; 11:40:53Z -> 11:44:47Z = 234 s;
  09:54:46Z -> 11:44:47Z = 7081 s; chunk span 60 s; allocated note span
  123 s; lags 171-234 s (n=23).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  68.10s` (exit 0; checker sub-agent run, 2026-12-12).

## READY

READY burst/t_2612121149061b32f8 (branch `burst/t_2612121149061b32f8`; the head
sha is the tip commit that adds only `studies/git7-wave175-landing-1212.md` —
verify with `git log -1 --oneline` on the branch, subject `t_2612121149061b32f8:
audit git7's wave175 landing ...`, since this file records checks run before the
final amend). CHECK output carried on the row note: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave175-landing-1212.md` = `46`
(exit 0, >= 5 required), freshness
`python3 tools/study_freshness_check.py studies/git7-wave175-landing-1212.md` exit 0
with no STALE line, and full suite `5093 passed, 4 skipped, 312 xfailed` (exit 0).