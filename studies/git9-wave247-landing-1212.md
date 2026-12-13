# git9 wave247 landing 1212: auditing my own fill20 row t_261213003930057640 (the wave241 study) — SEEN+READY 01:26:09Z, landed commit `ba3552b` 01:40:34Z, done 01:44:23Z — READY->done 1094 s as a point (865 s READY->landed + 229 s landed->done), position 3 of 21 in done order and one half of the exact 01:26:09Z READY tie with git20, filed->done 3893 s with 71.9% pre-READY, span difference -137 s

Study date: 2026-12-13
Seat: git9 · Audited row: t_261213003930057640 (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git9-wave241-landing-1212.md`) · This (fill21)
row: t_261213015145173538
Slug: `git9-wave247-landing-1212.md` · File: `studies/git9-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git9-wave241-landing-1212.md` (landed
commit `ba3552b2965d9b97ae2e8dbce40fde72b13fe1fc`, 1 file +310 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git9-wave247-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red: grep exit 2, "No such file or directory"); `git log --all --oneline
-- studies/git9-wave247-landing-1212.md` -> 0 lines. No row landed this slug first, so
nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); burst_lander
  swept READY rows (done_at 01:44:18Z-01:45:19Z on 2026-12-13), zeroing twenty-one
  seats; leader probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z each OPEN=0,
  scoped landed >=1074 (cycle247). This worktree branch is
  `burst/t_261213015145173538` at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (tier M).
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited landed commit `ba3552b`
  is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:15Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC) on stdlib `datetime`
arithmetic. **P** = quoted by a landed payload in this clone. **NIC** = not in clone,
named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git9-wave241-landing-1212.md:45-48`.

- ASKS: audit my own just-landed fill20 row t_261213003930057640 (brief: SEEN+READY
  01:26:09Z, done 01:44:23Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds, its place in the wave247 drain, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain (wave228 payload -> wave241 payload -> this
  file) instead of rebuilding the method. What is new here: (a) git9 is one half of the
  wave's only exact READY-second tie (git9/git20 both 01:26:09Z) and its done order
  (git20 01:44:20Z before git9 01:44:23Z) reverses the brief's listing — the tie the
  fused-second form cannot order, now measured from inside the tie; (b) the audited
  row's own payload-recorded builder sha `9b5af81f` can be re-measured one cycle later
  (fatal in this clone, branch gone — the dead-pointer trap on the auditor itself,
  second consecutive git9 row); (c) the 21-seat cohort READY span 198 s -> done span
  61 s (span difference -137 s), so git9's 1094 s is span arithmetic at position 3,
  not seat speed.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:26:09Z (no READY sha relayed
  on the git9 allocation line), done 01:44:23Z; the other 20 allocations' READY
  seconds and done seconds tabled below; sweep window 01:44:18Z-01:45:19Z; probes
  01:46:06Z/01:48:55Z OPEN=0; scoped landed >=1074 cycle247; (b) measured in this
  clone (M): landed commit `ba3552b2965d` (parent `fae06468a154` git20, child
  `a1eed100e618` git13, author == committer 2026-12-12T20:40:34-05:00 =
  2026-12-13T01:40:34Z, 1 file +310), blob `cfac186b650c` at `ba3552b` == blob at HEAD
  for the wave241 file, ancestor exit 0, exactly 1 `--all --grep` hit for the row,
  payload-recorded builder sha `9b5af81f14d303c3ce48854e87e64ee1f2daf335` fatal
  (`git cat-file -t`), subject branch ref fatal (`git rev-parse --verify`); (c) code
  form: `burst/supervisor.py:537-538` SEEN-then-READY writers (`SEEN: pytest on the
  branch: ...`, then `READY <branch> <sha12>`), `superleader/land_gate.py` `decide()`
  (newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches
  branch head).
- PLAN: (1) stand-down check (done first, brief CHECK red recorded); (2) evidence
  table with a tier per cell; (3) wave247 table for the 21 allocated seats with span
  difference; (4) chain decomposition (filed / READY / landed / done, shares named);
  (5) first-try bounded negative against the predecessor wave's git23 contrast;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave247 table
  (21 seats, span difference -137 s), chain legs point-valued (2799 s / 865 s / 229 s;
  READY->done 1094 s), FIX verdict bounded, dated sources >=5 inside thresholds,
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill20 row t_261213003930057640 (the wave241 study payload) reached SEEN+READY at
01:26:09Z and flipped done at 01:44:23Z in the cycle247 mass landing. What does its
note chain prove, how long was READY->LANDED and where inside it did the wait sit, was
it first-try or FIX rounds, where did it sit in the 21-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->done is 1094 s as a *point value* (brief relays the
fused SEEN+READY second), split 865 s READY->landed (79.1%) + 229 s landed->done;
71.9% of filed->done (2799 s of 3893 s) is pre-READY wait whose claim/work split is
NIC; done order matches READY order at 19 of 21 positions (the exception is the exact
01:26:09Z READY tie git9/git20 — git9 is inside that exception), READY span 198 s
collapses to a 61 s done span (span difference -137 s), so latencies fall
1124 s -> 987 s by span arithmetic and git9's 1094 s (position 3 in done order, the
cohort's second-largest latency) is a position in that arithmetic, not a seat reading;
and there is no FIX round in evidence — one landed commit names the row (F5).

## Evidence table — audited row t_261213003930057640

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:30Z (row-id digits `261213003930`); the wave241 payload header (`studies/git9-wave241-landing-1212.md:4-7`) states the same row id | D + P | the row existed from that instant | when git9 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | no seconds relayed for this row in the fill21 brief (allocation line gives SEEN+READY + done only); board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); code forms exist — BURST-404 + `nobrief` return, SEEN/READY writers (`burst/supervisor.py:537-538`) | NIC (seconds) + M (code form) | the chain opened before the relayed READY second, by construction | any of the opening instants, or the split of the 2799 s pre-READY leg |
| E3 | SEEN + READY at / sha | 2026-12-13T01:26:09Z fused second (brief), no sha relayed on the git9 line. Code order (M): `SEEN: pytest on the branch: ...` then `READY <branch> <sha12>` back-to-back after a green pytest (`burst/supervisor.py:537-538`); gate needs SEEN before the newest READY, no FIX after it, sha prefix-matching branch head (`superleader/land_gate.py` `decide()`) | B (second) + M (order/form) | SEEN precedes READY in code order; a fused second is that code's normal shape, so READY->done is a point value | separate SEEN and READY seconds; the READY sha's prefix-match (branch gone, E4) |
| E4 | Builder commits (payload-recorded) | wave241 payload READY stanza (`studies/git9-wave241-landing-1212.md:297-304`, 2026-12-13) quotes add-commit `9b5af81f14d303c3ce48854e87e64ee1f2daf335` on branch `burst/t_261213003930057640`; `git cat-file -t 9b5af81f...` fatal this run; `git rev-parse --verify burst/t_261213003930057640` fatal | P (quoted sha) + M (absent now) | the builder committed before READY, and its sha is now a dead pointer (gate prefix-match unre-verifiable post-landing) | the builder tip's bytes or commit second |
| E5 | Landed commit | `ba3552b2965d9b97ae2e8dbce40fde72b13fe1fc`, parent `fae06468a154` (git20), child `a1eed100e618` (git13, whose parent is `ba3552b`), author == committer 2026-12-12T20:40:34-05:00 = 2026-12-13T01:40:34Z, 1 file +310 -0 (`studies/git9-wave241-landing-1212.md`), subject names seat git9 + row id | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten; branch copy gone, E4) |
| E6 | LANDED note / done_at | landed commit `ba3552b`, done 2026-12-13T01:44:23Z (brief); landed->done = 229 s | B (at) + M (sha/clock) | the row left the seat at this instant; READY->done = 1094 s as a point value on named clocks | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `cfac186b650cb64132f4208f52012bbfbc4f5c63` at `ba3552b` == blob at HEAD for the wave241 file; path log = 1 commit (the create); `git merge-base --is-ancestor ba3552b HEAD` exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213003930057640` = 1 line); this brief relays no FIX for git9 or any wave247 seat. Positive control: the predecessor brief relayed git23's full FIX chain in wave241 (RED-push -> FIX round-1 -> re-READY -> LANDED) — FIXes are relayed when present (`studies/git9-wave241-landing-1212.md:117`) | M + B | a bounded negative: zero FIX rounds in evidence for git9; first-try-in-evidence | a hub FIX note with no git trace (NIC) |
| E9 | Payload row-id spelling | wave241 payload header (line 6) and READY stanza (line 297, `branch burst/t_261213003930057640`) both spell this row `t_261213003930057640`, matching the landed subject and this brief | M + B (P for payload lines) | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E10 | Chain latencies | filed->READY 2799 s (46m39s, 71.9% of filed->done); READY->landed 865 s (14m25s, 79.1% of READY->done); landed->done 229 s; READY->done 1094 s (18m14s); filed->done 3893 s (1h04m53s) | B + D + M | every leg is a point value (all four clocks relayed, decoded or measured); 865 + 229 = 1094 exactly | the split of filed->READY into claim/mirror/work (NIC, E2) |
| E11 | Wave247 frame + FIFO/tie test | done window 01:44:18Z-01:45:19Z (61 s); probes 01:46:06Z + 01:48:55Z OPEN=0; scoped landed >=1074 (cycle247); READY span 198 s -> done span 61 s (span difference -137 s); done order == READY order at 19/21 positions, sole exception the exact 01:26:09Z tie (git20 done 01:44:20Z before git9 01:44:23Z, +3 s micro-bump); cohort median latency 1039 s, mean 1041.8 s (table below) | B + M + D | the lander sweep processed the queue in READY-arrival order modulo the tie; git9 is 3rd in done order, tied 2nd in READY order | per-seat processing speed (no such leg is measured); a complete wave census beyond the 21 allocated seats |
| E12 | Refill leg (this fill21 row) | audited done 01:44:23Z -> probe 01:46:06Z (103 s, OPEN=0) -> probe 01:48:55Z (272 s after done, 169 s after probe 1) -> this row filed 2026-12-13T01:51:45Z (D, row-id digits `261213015145`) = 442 s after done, 170 s after probe 2 | B + D | the fill21 wave (21 seats) was filed 170 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave247 allocated seats (21 seats, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines; latencies are
stdlib `datetime` arithmetic recomputed this run, never inherited. Rows are listed in
done order. These 21 are the allocated zeroed seats in the brief, not a claimed
complete wave census (the brief names other READY rows as still pending the lander at
last scan).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git22 | 01:25:34 | 01:44:18 | 1124 |
| 2 | git20 | 01:26:09 | 01:44:20 | 1091 |
| 3 | git9 | 01:26:09 | 01:44:23 | 1094 |
| 4 | git13 | 01:26:15 | 01:44:27 | 1092 |
| 5 | git19 | 01:26:20 | 01:44:30 | 1090 |
| 6 | git16 | 01:26:42 | 01:44:33 | 1071 |
| 7 | git10 | 01:26:56 | 01:44:37 | 1061 |
| 8 | git42 | 01:27:10 | 01:44:39 | 1049 |
| 9 | git35 | 01:27:22 | 01:44:41 | 1039 |
| 10 | git11 | 01:27:24 | 01:44:44 | 1040 |
| 11 | git8 | 01:27:25 | 01:44:47 | 1042 |
| 12 | git14 | 01:27:41 | 01:44:50 | 1029 |
| 13 | git33 | 01:27:46 | 01:44:53 | 1027 |
| 14 | git49 | 01:27:56 | 01:44:58 | 1022 |
| 15 | git15 | 01:28:04 | 01:45:02 | 1018 |
| 16 | git23 | 01:28:11 | 01:45:04 | 1013 |
| 17 | git26 | 01:28:15 | 01:45:08 | 1013 |
| 18 | git17 | 01:28:33 | 01:45:11 | 998 |
| 19 | git12 | 01:28:45 | 01:45:14 | 989 |
| 20 | git24 | 01:28:47 | 01:45:16 | 989 |
| 21 | git30 | 01:28:52 | 01:45:19 | 987 |

Derived wave numbers (all stdlib, this run): READY span **198 s**
(01:25:34Z-01:28:52Z), done span **61 s** (01:44:18Z-01:45:19Z), span difference
**-137 s**; done order matches READY order at 19 of 21 positions — the sole exception
is the exact READY-second tie at 01:26:09Z (git20/git9, both READY at the same fused
second, done 3 s apart: git20 01:44:20Z before git9 01:44:23Z, so git9's latency
1094 s sits +3 s above git20's 1091 s and above git13's 1092 s despite those READY
seconds being equal/later); latencies fall 1124 s -> 987 s with only micro-bumps
(+3 s at git9, +1 s at git11, +2 s at git8 in done order) and exact ties
(git23/git26 at 1013 s, git12/git24 at 989 s). Sorted latencies run 987 s..1124 s;
median 1039 s, mean 1041.8 s. git9's 1094 s is the cohort's second-largest latency
(after git22's 1124 s) purely as position 3 of the span arithmetic (E11).

## Findings

**F1 — READY->done is a point value here, and its wait sits before the landed commit.**
READY second (01:26:09Z, B) and done second (01:44:23Z, B) are both relayed, so
READY->done = 1094 s = READY->landed 865 s (79.1%, M clock 01:40:34Z) + landed->done
229 s. Quoting the 229 s landed leg as "the landing wait" would understate the leg
4.78x (1094 / 229, E10). Both sub-legs need their own stamp.

**F2 — The latency fall is span arithmetic; git9 sits inside the wave's only ordering
exception, an exact READY tie.** READY seconds spread over 198 s collapse into a 61 s
flip window (span difference -137 s, exactly the 1124 s -> 987 s fall in first-to-last
latency); each seat's latency therefore falls mechanically as position advances. Done
order equals READY order except at the 01:26:09Z tie (git9/git20, same fused second,
done 3 s apart) — a tie the fused-second form cannot order, not a seat-speed reading.
git9's 1094 s (done position 3, second-largest latency, +3 s micro-bump over its tie
partner) is a position in that arithmetic.

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filed->done is 3893 s; 2799 s (71.9%) elapsed before the SEEN+READY second. No claim,
BURST-404, BRIEF-MIRROR or AGENT-PULSE second is relayed for git9 (E2), so that leg
cannot be split into cohort-wait / mirror-wait / work from evidence in this clone —
naming it NIC instead of inventing a pickup second is the finding. A report quoting
only READY->done (1094 s, 28.1%) hides where the row's life actually went.

**F4 — The payload's own row spelling is clean here; the gate still cannot see spelling.**
The wave241 payload spells `t_261213003930057640` correctly at its header (line 6) and
READY stanza (line 297), matching the landed subject (E9). The gate reads hub notes,
never payload text (`superleader/land_gate.py` `decide()`), so this cleanliness is luck,
not enforcement. One grep of payload header against branch name before READY closes it.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, and the READY sha
is already a dead pointer.** Exactly one landed commit names this row (E5/E8), the
gate's newest-READY rule means the landed READY is the 01:26:09Z one with SEEN fused
before it and no FIX after it in any relayed evidence, and this brief names no FIX for
git9 (nor for any other wave247 seat). The positive control is the predecessor wave,
where git23 needed a FIX round-1 and a re-READY before landing
(`studies/git9-wave241-landing-1212.md:117,151`) — in wave247 no such leg is relayed
for any seat, which is itself the bounded claim. "First-try" for git9 is honest only
in the bounded form: "1 landed commit, FIX rounds: none in evidence." Separately, the
payload-recorded builder sha `9b5af81f...` is fatal in this clone and the subject
branch ref is gone (E4): the wave241 payload's own dead-pointer warning re-measures
on its own sha one cycle later, so landing integrity rests on the squash carriers
(subject row id, single-create path log, blob equality, ancestor check), as prescribed
in `studies/git9-wave241-landing-1212.md:202-211`.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a misread), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has / one relayed second), **C4** no invented data (brackets/NIC where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any latency comparison: wave247 is -137 s (61 s - 198 s), so latencies fall 1124 s -> 987 s by construction and no seat's number is a speed reading — including git9's second-largest 1094 s at done position 3.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done into READY->landed + landed->done on every row and never quote the landed leg as the wait: git9 is 865 s + 229 s = 1094 s, and the 229 s tail alone understates it 4.78x.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the READY second (and sha where one exists) on every allocation line, as this brief does for all 21 seats: it is what makes READY->done a point value (1094 s here) instead of a bracket — and name fused-second ties explicitly (git9/git20 01:26:09Z), because a fused second cannot order them.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **State the pre-READY share next to every wave latency (git9: 2799 s = 71.9% of filed->done) and name its split NIC when claim/mirror seconds are not relayed, instead of attributing it to speed or mirror lag.** | 5 | 4 | 5 | 5 | **19** |
| 5 | **Grade first-try on named carriers only (squash count, path log, blob equality, ancestor) plus the brief's FIX-relay record as positive control, and treat every READY sha as a dead pointer after landing (row `9b5af81f` fatal, branch gone, this run): verify by squash carriers, never by re-resolving the burst branch.** | 4 | 5 | 4 | 5 | **18** |

**Winner: rule 1 (20/20, tied with rule 2 — DO THIS FIRST: quote the -137 s span
difference before any wave247 latency, because at -137 s the 1124 s -> 987 s fall is
arithmetic, done order is READY order at 19 of 21 positions (sole exception: the
01:26:09Z tie git9 sits inside), and git9's 1094 s means "3rd in line", nothing more).**
Rule 2 lands with it: the 865 s + 229 s split is what keeps the 229 s tail from being
quoted as the wait. Rule 3 is what made the 1094 s a point value at all, and its tie
clause names the remaining gap (second relayed, sha not — E3/E4). Rule 4 keeps the
71.9% pre-READY leg visible and honestly unsplit. Rule 5 is why "first-try-in-evidence"
is a grade and not a guess, and it retires the READY sha as post-landing evidence.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_261213015145173538, cycle247): 21 allocations with SEEN+READY seconds and done seconds (git9 SEEN+READY 01:26:09Z, done 01:44:23Z), sweep window 01:44:18Z-01:45:19Z, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E10/E11/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `fead2d08`: landed commit `ba3552b2965d9b97ae2e8dbce40fde72b13fe1fc` (parent `fae06468a154` git20, child `a1eed100e618` git13, author == committer 2026-12-12T20:40:34-05:00, 1 file +310), blob `cfac186b650c` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row, builder sha `9b5af81f` + subject branch fatal | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git9-wave241-landing-1212.md` (landed commit `ba3552b`, 2026-12-13): header line 6 and READY lines 297-304 row spelling + builder sha `9b5af81f`, dead-pointer warning and span-difference / tier form reused here | 2026-12-13 | method (2y) | E1/E4/E9; F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git9-wave228-landing-1212.md` (landed commit `65f62a8`, 2026-12-13), the payload the wave241 row audited; the chain this file extends | 2026-12-13 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` read this run (2026-12-13): `notes_of` drops `at` :102-106, `STALL_S = 7*60` :36, SEEN then READY writers `SEEN: pytest on the branch: ...` / `READY <branch> <sha12>` :537-538 | 2026-12-13 | tool (60d) | E2/E3; F1, F3 |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` read 2026-12-13: newest READY decides, SEEN before it, FIX after it holds the row, READY sha prefix-matches branch head | 2026-12-13 | tool (60d) | E3/E8; F4, F5 |
| S7 | method: span-difference lag discipline — `studies/git38-wave238-landing-1212.md` (2026-12-12): -33 s span difference explained a falling lag ladder on n=4; the form `studies/git9-wave241-landing-1212.md:213-219` extends to n=20 | 2026-12-12 | method (2y) | F2; ranked rule 1 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py:4-8`, read 2026-12-13 | 2026-12-13 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E10/E11/E12; wave table |

Dated tally: S1-S8 = 8 dated sources >= 5 required (S9 proven math not counted
toward the 5), every tool source inside the 60-day threshold at the 2026-12-13
reference date; no number above rests on an invented timestamp.

## Risks and open questions

- **The hub done/READY seconds stay B until a board note quote lands.** If a board
  read contradicts E3 (01:26:09Z) or E6 (01:44:23Z), the 1094 s point, the tie reading
  and the 71.9% share move; the git-measured carriers (E5/E7/E8) do not.
- **SEEN and READY seconds are relayed fused.** 1094 s is the point if the relay
  names the READY second and an upper bound if it names the SEEN second (E3);
  the tie at 01:26:09Z inherits that caveat for both seats equally (F2).
- **The pre-READY split is NIC for git9 (E2/F3).** Claim, BURST-404, BRIEF-MIRROR
  and AGENT-PULSE instants are neither relayed for this row nor present in the clone;
  the 2799 s leg must not be attributed to any one cause.
- **The tie is the wave's edge case.** git20/git9 share the fused READY second but
  land 3 s apart; any READY-order ranking of the pair is a listing artefact, and the
  honest statement is "tied READY, git20 flipped first" (E11/F2).
- **READY rows still pending the lander at last scan are outside this census.** The
  FIFO/tie result covers the 21 allocated seats with relayed READYs; whether other
  READY rows landed after the window in READY order is not claimed here.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave247-landing-1212.md` -> **26** (>= 5, Done-when 1; measured this session, exit 0, re-run by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave247-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-12 reference=2026-12-13`, no STALE line (measured this session, re-run by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 194.94s** (exit 0, measured this session by the checker; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213015145173538`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit restored uncommitted and unstaged). CHECK output: brief CHECK **26** >= 5 required;
freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0), per Done-when 3.

## FILES

- studies/git9-wave247-landing-1212.md (new; the only file this row adds).
