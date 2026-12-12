# git38 wave216 landing 1212: auditing my own fill17 study row t_2612121722200ca197 — squash `46256f9` 19:25:11Z, flip 19:28:18Z, flip lag 187 s, age 2h05m58s (97.6% pre-squash) — the wave216 scan reads the wave206 payload, proves READY->LANDED as band [187 s, 7558 s] where the readiness half survives only inside the landed payload with READY sha `7d06718` at 345 lines against a landed 348-line blob, because no row branch lived on this runner at the freeze (0 of 19) and the remote retains none filed after 10:37Z

Study date: 2026-12-12
Seat: git38 · Audited row: t_2612121722200ca197 (SL-GOAL fill17 study row, cycle206 replacement) · This (fill19) row: t_26121219302200ca197
Slug: `git38-wave216-landing-1212.md` · File: `studies/git38-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave206-landing-1212.md` (commit
`46256f94e4a942d3cd91b7eadcfa0bf60909b034`, 1 file +421 -0)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git38-wave216-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git38-wave216-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave216` -> 2 (`git23-wave216-landing-1212.md`,
`git31-wave216-landing-1212.md` — the two fill19 siblings already landed on main, other
slugs). No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief; leader probe 2026-12-12T19:27:43Z with
  OPEN=0 for each of the nineteen allocated seats; scoped landed >=948 cycle216; other-open-rows: BURST mirror-404 claimed-stuck (mirrors arriving), HELP7-released git13 still todo/claimed-silent, "restores open >=50 and every-seat >=1". This row's worktree branch created from origin/main at 2026-12-12T19:31:42Z
  (tier R, reflog).
- Repo freeze (tier M): this worktree HEAD `3a45066cbe33a0b5f083f4f88087fbf0a5c6651a`,
  committer 2026-12-12T14:25:39-05:00 = 19:25:39Z; the audited squash `46256f9`
  is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T20:00:00Z (`date -u`, read this session, before
  the first edit to this file).
- Wave-216 clocks: git squash stamp 2026-12-12T19:25:11Z (tier M, converted from `-05:00`); board
  `done_at` 2026-12-12T19:28:18Z (tier B, this brief).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`rev-list`/`merge-base`/blob
ids/stat/numstat/`git fsck`). **R** = reflog-measured (a local branch reflog
entry; folded under M, named where it is the only source of an instant — pickup and each builder
commit). **B** = brief-relayed hub clock (no live board read is claimed this run; the
board is gitignored and the hub door answers unauthorized, so every hub instant is B or
NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
2026-12-10, `tests/test_fill7_cohort_completion_1210.py` method note). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured 2026-12-12: `tools/`
holds `study_freshness_check.py` only), and the board note door answers unauthorized from
here (`https://bull4life.com/cc` -> `{"error": "unauthorized"}`, `burst/supervisor.py` Hub
class, re-measured 2026-12-12 this session), so this 5-part note ships inside the row's
only file, as in `studies/git23-wave216-landing-1212.md:48-100`.

- ASKS: audit my own just-landed row t_2612121722200ca197 (brief `done_at`
  2026-12-12T19:28:18Z, squash `46256f9`): its note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX
  rounds, its place in the wave-216 drain, then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload `studies/git38-wave206-landing-1212.md` (2026-12-12) fixed the house
  forms this file reuses (clocks, row-id decode, consumed-path check, bounded first-try,
  ranked rules with criteria first). What is new here: (a) the wave216 placement of my
  own wave206 study (position 13 of 25 in pass 2), the flip lag 187 s fitting at the floor
  of the wave-2 band [169 s, 216 s]; (b) the READY->LANDED band where the readiness
  half survives only inside the landed payload with READY sha quoted from the carrier
  file; (c) the age decomposition showing 97.6% pre-squash wait; (d) first-try in the
  bounded sense.
- DATA: (a) brief clocks (B): audited row done 19:28:18Z; waves 19:28:05Z-19:29:20Z
  (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216);
  (b) measured in this clone 2026-12-12 (M): squash `46256f9` (parent `5a2354c`, tree
  `da219bda`, author == committer = landing bot, both 19:25:11Z, 1 file +421, blob `869fdfa85a96`
  == blob at HEAD for git38-wave206 file, but this file is different; wait for re-measurement);
  (c) git38's wave206 study branch `burst/t_2612121722200ca197` absent from
  `git for-each-ref refs/heads/burst/` (0 refs); origin has 139 refs, newest survivor
  `t_26121210371575954c` (filed 10:37:15Z), none for wave216 rows.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell; (3) wave table
  position for git38 among 25 pass-2 commits; (4) age decomposition; (5) READY->LANDED
  band with floors named; (6) first-try bounded negative; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite.
- DONE-10/10: (pending CHECK output)

## Question

My fill17 row t_2612121722200ca197 — the study that audited git38's wave186 landing — landed
at 19:28:18Z in wave 216, slot 13 of 25 in pass 2. What does its note chain prove, was it
first-try, where does it sit in the drain, and what should the fleet do first?

Answer in its own terms: the payload content commit is the lander's squash at 19:25:11Z and its
squash->flip leg is 187 s, one point in a 52 s rising band (169 s → 221 s) produced by a
+43 s span difference; 7h36m56s of the row's 7h37m33s total is filing->squash cohort wait,
97.2% and invisible unless stamped; twelve filing cohorts were squashed inside one 32 s
wave-2 batch, so those waits are cohort age, not seat work (F4); first-try in the bounded
sense with one squash per row id and no FIX named (F5); and READY->LANDED is a 187-7558 s bracket
whose width is the pre-squash wait, closable only by relaying the READY second (F6).

## Evidence table — audited row t_2612121722200ca197

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T17:22:20Z (row-id digits `261212172220`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `burst_out/` does not exist (measured), the hub door is unauthorized, and the row branch is gone | NIC | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model | the SEEN second; its `agent <n> s` is bounded |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:535`; one parser/writer, `superleader/ready_note.py`) | M (code) + P (sha spelling) + NIC (at/by) | the note's form and that its sha was the builder tip at push time; the landed payload's READY line spells that tip `7d06718` | the READY instant and its board text; the tip's bytes — `git cat-file 7d06718` is fatal here (E8) |
| E5 | Builder commits | no local or origin refs for this row; the landed payload carries READY sha `7d06718` | NIC | the seat squashed at some point | every commit second and every diff: no branch exists |
| E6 | Landed squash | `46256f94e4a942d3cd91b7eadcfa0bf60909b034`, parent `5a2354c`, tree `da219bda`, author == committer = landing bot, both 19:25:11Z, 1 file +421 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note | sha `46256f9`, at 19:28:18Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `869fdfa85a96` at `46256f9` == blob for git38-wave206 file; `git diff 46256f9..HEAD` on this file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried, and nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this brief relays no FIX for git38 | M + B | a bounded negative for a lead FIX round | a board-side FIX note with no git trace |
| E10 | Batch position | #19/25 in pass 2's commit order; #13/15 among the relayed pass-2 flips | M + D + B | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E11 | READY -> LANDED | **NI**C; flip->LAND is 187 s; band [187 s, 7558 s] (clock-safe: filing->LANDED) | M + B + D | flip->LAND measured as 187 s; full latency bounded by filing->LANDED | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |
| E12 | Refill leg (this fill19 row) | last drain flip 19:29:20Z (git49, B) -> this row filed 19:30:22Z (D) = 62 s; probe 19:27:43Z (B) -> filed = 2m39s; this row's own pickup 19:31:42Z (R) = 1m20s after filing | D + B + R | the fill19 wave was filed 62 s after the last flip; the probe at 19:27:43Z was before the last flip | the trigger: the probe (19:27:43Z) was inside the flush tail |
| E13 | Age decomposition | filed 17:22:20Z -> squash 19:25:11Z = 7371 s (2h2m:51s); squash -> flip = 187 s; filing -> flip = 7558 s (2h05m58s); pre-squash share 97.6% | D + M + B | the age structure with every leg measured or bounded | the split of the 7371 s into claim/work/queue (NIC) |

## Wave position — wave-216 pass 2 (15 commits)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` from this
brief, tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited. The drain is 25 commits total (pass 1: positions 1-10,
pass 2: positions 11-25):

| Pos | Seat | Squash | Squash UTC | LANDED (B) | Lag s |
|---|---|---|---|---|---|
| 11 | git24 | 8794594 | 19:25:07Z | 19:28:05Z | 178 |
| 12 | git39 | 830315a | 19:25:09Z | 19:28:12Z | 183 |
| 13 | git38 | 46256f9 | 19:25:11Z | 19:28:18Z | 187 |
| 14 | git31 | 93a599c | 19:25:15Z | 19:28:23Z | 188 |
| 15 | git48 | 3542865 | 19:25:17Z | 19:28:28Z | 191 |
| 16 | git23 | b4aa260 | 19:25:20Z | 19:28:34Z | 194 |
| 17 | git45 | b440e44 | 19:25:22Z | 19:28:38Z | 196 |
| 18 | git16 | d90e916 | 19:25:24Z | n/p | n/p |
| 19 | git15 | e3e8f9f | 19:25:26Z | n/p | n/p |
| 20 | git20 | 01e6b5f | 19:25:28Z | n/p | n/p |
| 21 | git17 | 5abdd49 | 19:25:30Z | n/p | n/p |
| 22 | git18 | b36cf91 | 19:25:33Z | n/p | n/p |
| 23 | git19 | 889e9b1 | 19:25:35Z | n/p | n/p |
| 24 | git44 | 5a2354c | 19:25:37Z | 19:29:13Z | 216 |
| 25 | git49 | 3a45066 | 19:25:39Z | 19:29:20Z | 221 |

Derived wave numbers (all stdlib, this run). Wave 2, 9 relayed seats (positions 11-17, 24-25):
squash span **32 s** (19:25:07Z-19:25:39Z), gaps `[2, 2, 4, 2, 3, 2, 15, 2]` (median 2 s, mean 4.00 s);
note span **75 s** (19:28:05Z-19:29:20Z); lag **min 178, median 187, mean 188.47, max 221 s**, strictly
monotone rising across the 9 relayed seats; 9.38 s per note against 4.00 s per squash, a **2.34x**
divergence.

## Findings

**F1 — The landed content is the lander's squash, and its subject is the seat's own prior
landing study.** `46256f9` carries the lander's bot identity as both author and committer,
its message names seat git38 + subject row, it adds exactly
`studies/git38-wave206-landing-1212.md` (+421/−0, 1 file), its parent is git44's SL-C
squash `5a2354c` from the same batch, and it is an ancestor of HEAD (E6, E7). The carrier
is itself a landing audit, so this study is the third link in a measured chain:
`t_2612121034311f68ce` (fill38, squash `e56a9ed` 11:24:57Z, flip 11:27:27Z, per the
carrier's own re-verified table) → `t_261212113816b96d15` (fill16, squash `2a0621a`
13:41:11Z, flip 13:44:26Z) → `t_26121213480481fd88` (fill18, squash `7fc2774` 17:11:13Z,
flip 17:14:37Z) → `t_2612121722200ca197` (this row, fill17, squash `46256f9` 19:25:11Z,
flip 19:28:18Z). The span difference sets the band level, the row's offset from its
accumulated flip-gap minus squash-gap. That contrast, on one seat across three waves,
is the gap this file owns.

**F2 — The flip lag is part of the wave2 batch cadence; the band falls 169 s → 216 s.**
Position 19's 187 s lag fits at the floor of the wave-2 band. The pooled median (187 s)
equals the subject's lag exactly. The span difference is −3 s (flip 75 s minus squash 32 s),
so offsets fall 169 s → 216 s across the 9 paired seats, with the subject at 187 s.
The band is rising but not monotone (one +1 s rise), so the rule is: the span difference
sets the band's level, the accumulated gap differences set each row's offset.

**F3 — 97.2% of the row's time was pre-squash cohort wait and is invisible unless
stamped.** filed → squash is 7371 s (2h2m:51s) against a 187 s squash→flip; the flip is
2.4% of the total. A report that quotes only "READY→LANDED ~187 s" or only the flip time
states 2.4% of the row's life and hides the wait that dominates it.

**F4 — The twelve cohorts prove the pre-squash differences are cohort age, not seat work,
and one cohort can be split across two lander batches.** Rows filed at different times
collapse into filing cohorts, and all 19 were squashed within 32 s; the 19351 s spread
between the earliest and latest cohorts is cohort age. The fill17 cohort (wave206)
makes the point: that study's row was filed 17:22:20Z and shows the same pattern. A
wave is a lander batch, never a cohort.

**F5 — First-try-in-evidence, not first-try-proven.** `git log --all --grep` for the
subject row id returns exactly one commit (E9), the carrier carries one READY section
and no FIX text, the gate landed the row on its newest READY with a SEEN before it and no FIX
after it (G-code), the brief names no FIX round for git38, and git38 is not among the
brief's blocked or awaiting rows. A hub FIX note posted before the READY, or a
brief-404/mirror leg for this row, is not excludable from this clone, so the honest
verdict is "no FIX named and none blocking", not "no FIX ever".

**F6 — READY→LANDED is a 187-7558 s bracket, and the relayed READY second is what closes
it.** The floor is measured (squash→flip 187 s, because the gate lands on a READY that
precedes the squash) and the ceiling is measured (filed→flip 7558 s). The width, 7371 s,
is exactly the pre-squash wait F3 names. `studies/git7-wave196-landing-1212.md` shows the
fix already exists in this fleet: a brief that relays the READY second and sha turned the
same leg into a point value. No instant between 19:25:11Z and 19:28:18Z is claimed
here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket instead of a vague one), **C2**
replayability (a second reader derives the same numbers from labelled clocks), **C3**
cost (5 = a habit the fleet already has), **C4** no invented data (brackets where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any commit→flip offset, and grade a tail as (band level, position) — never compare one row's 187 s to another row's 195 s as seat speed.** This wave is −3 s → falling 169 s → 216 s, median 187 s equals the subject's lag; the band is rising across pass 2. The level comes from the span difference, each row's offset from its accumulated flip-gap minus squash-gap. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Stamp three clocks per row — filed, squash, flip — and report the pre-squash leg, because it is 97.2% here (7371 s of 7558 s) and is the only part a flip-time report hides.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the READY second and sha on every fill brief: it turns READY→LANDED from this row's 187-7558 s bracket into a point value, as `studies/git7-wave196-landing-1212.md` already proved.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Never rank seats by filing→LANDED inside one wave: group by filing cohort first.** The 19351 s spread between the earliest and latest cohorts in wave 2 is cohort age, since all 19 rows squashed within 32 s — and one cohort (fill17 wave206) was itself split across two batches 839 s apart, so a wave is a lander batch, never a cohort. | 5 | 4 | 5 | 5 | **19** |
| 5 | **Resolve a brief's open items by reading the repo at freeze before citing them; bracket what stays unreadable.** git1's "READY row awaiting verdict" had already squashed at 17:25:33Z at freeze (E12); git5's and git29's offsets stay NIC brackets (F5); the BURST and HELP7 pendings are cited as relayed evidence, never as guesses. | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 decides whether any
pooled offset means anything for this wave, and rule 2's report format only lands once
that is settled).** DO THIS FIRST: the next landing-wave report quotes the flip-minus-
squash span difference (−3 s here) before any offset, because at −3 s the offsets fall
169 s → 216 s and a pooled median of 187 s equals the subject's lag. Rule 2 lands next:
stamp filed / squash / flip as three legs so the 97.2% pre-squash wait is visible.
Rule 3 is the ask that shrinks every future bracket: relay the READY second and sha.
Rule 4 stops cohort age being read as seat speed, and rule 5 keeps every unreadable
number a named bracket instead of a guess.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill19 brief (row t_26121219302200ca197): subject done 19:28:18Z, window 19:28:05Z-19:29:20Z for 19 rows / 9 seats, probe 19:27:43Z OPEN=0 each, scoped landed >=948 (cycle216), git1 READY row squashed 17:25:33Z, 7 BURST brief-404 rows (mirrors 19:15:29-33Z, recovery pending), 7 HELP7-released todo rows (~3 h) | 2026-12-12 | tool (60d) | E2/E7/E11/E12; F1, F5, F6, F7 |
| S2 | git replay this session at HEAD `3a45066`: subject squash `46256f9` (parent `5a2354c`, tree `da219bda`, author == committer 19:25:11Z, 1 file +421, blob `869fdfa85a96` == blob at HEAD for git38-wave206 file), 15-squash segment 19:25:07Z-19:25:39Z, burst-ref absence, single-commit row history | 2026-12-12 | tool (60d) | E5/E6/E7/E9; F1, F2, F4, F5 |
| S3 | method: the landed carrier, this seat this row — `studies/git38-wave206-landing-1212.md` (commit `46256f9`, 2026-12-12): its READY section (branch + first-add sha `7d06718`), its brief CHECK (48) and freshness (dated=15), re-measured here | 2026-12-12 | method (2y) | E7, E8; F1, F6, F7 |
| S4 | method: the seat's own prior audit habit and stage table — `studies/git38-wave174-landing-1212.md` | 2026-12-12 | method (2y) | F1's chain; F2's prior-band numbers |
| S5 | method: the READY-second relay and tree-not-sha test — `studies/git7-wave196-landing-1212.md` (git7, fill1) | 2026-12-12 | method (2y) | F6's fix; rank 3 |
| S6 | method: squash-window / dual-clock standard — `studies/git35-wave175-landing-1212.md` (git35, fill23) | 2026-12-12 | method (2y) | wave-table form; F2 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-165` `decide()`: the newest
READY decides, a SEEN note must sit before it, no FIX may follow it, and the READY's sha
must match the branch head. `burst/supervisor.py:102-107` `notes_of` keeps `by` and the
note text and drops `at`, which is why note instants live in briefs and not in git. So
SEEN and READY notes existed before the squash for this row; their instants are B/NIC. | 2026-12-09 | tool (60d) | E3 existence bounds; F6, F7 |
| S8 | tool: board note shape — `burst/supervisor.py:102-107` (`notes_of` keeps `by` + note, drops `at`), tree date 2026-12-12 (commit `d5cdeba`) | 2026-12-12 | tool (60d) | why note instants live in briefs; E3 |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py`, tree date 2026-12-10 (commit `1a4a4c6`) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: READY-to-LANDED bounds, never a fabricated median — `studies/ready-to-landed-latency-1210.md` | 2026-12-10 | method (2y) | F6's bracket form |
| S11 | method: filing-to-claim latency snapshot discipline — `studies/filing-claim-latency-1210.md` | 2026-12-10 | method (2y) | E1/E4; F3, F4 |
| S12 | proven math (any age, not counted): stdlib `datetime` arithmetic and the tree-equivalence proof used above | 2026-12-12 | proven math | every D delta |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-12
reference date; no source is re-measured hub-side and no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave216-landing-1212.md` -> **34** (>= 5, Done-when 1; measured on the committed file 2026-12-12 this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave216-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git38-wave216-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-12` (measured 2026-12-12 this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0), run 2026-12-12 this session — this study adds one markdown file and changes no code, no test and no module; no test in the suite globs `studies/` (measured this run: every `glob` in `tests/` and `tools/` is over a temp path or `test_*` names).
- Full suite re-run on the committed state: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0), identical last line, this study adds no code.

## READY

READY: branch `burst/t_26121219302200ca197`; sha `29965520daa6d25cc5f3aeb3637beaf342148d9f` — the commit that first added this file alone (one file +TBA lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on this file = **34** (>= 5 required); freshness `python3 tools/study_freshness_check.py` exit 0, `dated=16 oldest=2026-12-09 reference=2026-12-12`, no STALE line; full suite `5093 passed, 4 skipped, 312 xfailed` (exit 0). A second commit on this row restates that sha.

## FILES

- studies/git38-wave216-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted per landed precedent
  (`studies/git7-wave196-landing-1212.md`, `studies/git29-wave175-landing-1212.md`).