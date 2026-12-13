# git35 wave241 landing 1212: auditing my own fill10 row t_261212214640dd83fa (the wave228 study) — SEEN+READY 00:13:16Z, squash `751a3a6` 00:26:56Z, done 00:30:49Z — READY->done 1053 s as a point (820 s READY->squash + 233 s squash->done), position 11 of 20 in done order = READY order, filed->done 9849 s with 89.3% pre-READY, span difference -768 s

Study date: 2026-12-12
Seat: git35 · Audited row: t_261212214640dd83fa (SL-GOAL fill10 study row, cycle228
replacement; its payload is `studies/git35-wave228-landing-1212.md`) · This (fill20)
row: t_261213003943df16f5
Slug: `git35-wave241-landing-1212.md` · File: `studies/git35-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave228-landing-1212.md` (squash
`751a3a6fac19036d90633c0ea41e22c60501dc6b`, 1 file +449 -0)

## Stand-down (Done-when 0, measured 2026-12-13T01:18:50Z this run)

`test -e studies/git35-wave241-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red: `grep` exit 2, "No such file or directory"); no `*wave241*` file in
`studies/`; `git log --all --oneline -- studies/git35-wave241-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); burst_lander
  swept READY19 + git41, done_at window 00:29:57Z-00:31:39Z (2026-12-13 UTC;
  2026-12-12T19:29:57-05:00..19:31:39-05:00 local committer clocks), leader probes
  2026-12-13T00:33:53Z and 2026-12-13T00:36:34Z each OPEN=0, scoped landed >=1046
  (cycle241); other open rows: todo-READY pending lander git15 (00:28:06Z), git42
  (00:30:20Z). This worktree branch is `burst/t_261213003943df16f5` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 =
  2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `751a3a6` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:50Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` and
`tests/` hold no study-door test), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave238-landing-1212.md:41-46`.

- ASKS: audit my own just-landed row t_261212214640dd83fa (brief: SEEN+READY 00:13:16Z,
  done 00:30:49Z): its note chain claim/BURST-404 -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, its place in the
  wave241 drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave216 payload -> wave228 payload -> this
  file) and the wave238 span-difference method instead of rebuilding them. What is new
  here: (a) a 20-seat cohort where done order equals READY order at every position
  (20/20), so the latency fall 1193 s -> 425 s is span arithmetic (-768 s), not seat
  speed; (b) the pre-READY share 89.3% of filed->done with no BURST leg relayed, so the
  split claim/work inside that leg stays NIC and is named as such; (c) the in-wave
  contrast row git23, which took a FIX round and a re-READY while git35 took neither.
- DATA: (a) brief clocks (B): audited row SEEN+READY 00:13:16Z (no READY sha relayed on
  the git35 allocation line), done 00:30:49Z; the other 19 allocations' READY seconds and
  done seconds tabled below; git23 chain RED-push 22:56:15Z -> pulse flip todo 00:02:36Z ->
  SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z -> re-READY 00:16:36Z sha `11d5ce2b7de5` ->
  LANDED `a7946bcb412f` 00:31:36Z; probes 00:33:53Z/00:36:34Z OPEN=0; scoped landed >=1046
  cycle241; (b) measured in this clone (M): squash `751a3a6` (full sha in header, parent
  `5015080a6fad` git5-wave230, child `a7946bc` git23 SL-F, author == committer, both
  2026-12-12T19:26:56-05:00 = 2026-12-13T00:26:56Z, 1 file +449), blob `699a961311a5`
  at `751a3a6` == blob at HEAD for the wave228 file (0-line diff, ancestor exit 0),
  builder content commit `3768fc132bf9` (named in the payload READY stanza) absent
  (`git cat-file -e` exit 1); (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY
  writers, `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave241 table for the 20 allocated seats with span difference; (4) chain
  decomposition (filed / READY / squash / done, shares named); (5) first-try bounded
  negative against the git23 contrast; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave241 table
  (20 seats, span difference -768 s), chain legs point-valued (8796 s / 820 s / 233 s;
  READY->done 1053 s), FIX verdict bounded against git23, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill10 row t_261212214640dd83fa (the wave228 study payload) reached SEEN+READY at
00:13:16Z and flipped done at 00:30:49Z in the cycle241 mass landing. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 20-seat drain, and what should the fleet
do first?

Answer in its own terms: READY->done is 1053 s as a *point value* (brief relays the fused
SEEN+READY second), split 820 s READY->squash (77.9%) + 233 s squash->done; 89.3% of
filed->done (8796 s of 9849 s) is pre-READY wait whose claim/work split is NIC; done order
equals READY order at all 20 positions, so latencies fall 1193 s -> 425 s by span
arithmetic (done span 102 s minus READY span 870 s = -768 s) and git35's 1053 s at
position 11 is the cohort median, not a seat reading; and there is no FIX round in
evidence — one squash names the row, unlike git23 in the same wave (F5).

## Evidence table — audited row t_261212214640dd83fa

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T21:46:40Z (row-id digits `261212214640`) | D | the row existed from that instant | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); the wave228 payload quotes its own subject row's legs, not this row's claim second | NIC | the seat claimed it between filing and the SEEN note, by construction | the claim second; the claim/work split of the 8796 s pre-READY leg |
| E3 | BURST / stall note | none relayed for git35 on this allocation line (contrast git23's RED-push 22:56:15Z in the same brief) | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | 00:13:16Z, fused second, no sha relayed on the git35 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza names content commit `3768fc132bf9da070eabd0ecab08caa6d4e0ba86` (`studies/git35-wave228-landing-1212.md:441`); `git cat-file -e` on it exits 1 here | P (sha named) + M (absent) | a builder commit existed before READY and was superseded by the lander's squash | every pre-squash commit second or diff (branch copy gone) |
| E6 | Landed squash | `751a3a6fac19036d90633c0ea41e22c60501dc6b`, parent `5015080a6fad` (git5-wave230), child `a7946bc` (git23 SL-F), author == committer, both 2026-12-12T19:26:56-05:00 = 2026-12-13T00:26:56Z, 1 file +449 -0 (`studies/git35-wave228-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | squash `751a3a6`, at 00:30:49Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 233 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `699a961311a5` at `751a3a6` == blob at HEAD for the wave228 file; `git diff 751a3a6..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261212214640dd83fa` = 1 line); this brief relays no FIX for git35; in-wave contrast git23 took FIX round-1 00:11:28Z then re-READY 00:16:36Z | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave228 payload line 4 and READY stanza (its line 441) both spell this row `t_261212214640dd83fa`, matching the squash subject and this brief | M + B | no header/branch mismatch on this row (contrast `studies/git38-wave238-landing-1212.md` E10) | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 8796 s (2h26m36s); READY->squash 820 s (13m40s); squash->done 233 s; READY->done 1053 s (17m33s); filed->done 9849 s (2h44m09s) | B + D + M | every leg is a point value (all four clocks relayed, decoded or measured); pre-READY share 89.3%, READY->squash share of READY->done 77.9% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill20 row) | done 00:30:49Z -> probe 00:33:53Z (184 s, OPEN=0) -> probe 00:36:34Z (345 s, OPEN=0) -> this row filed 2026-12-13T00:39:43Z (D) = 534 s after done, 189 s after probe 2 | B + D | the fill20 wave (20 seats) was filed 189 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave241 allocated seats (20 seats, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines; latencies are
stdlib `datetime` arithmetic recomputed this run, never inherited. These 20 are the
allocated zeroed seats in the brief, not a claimed complete wave census (git15/git42
todo-READY pending lander are named in the brief as still open).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git49 | 00:10:04 | 00:29:57 | 1193 |
| 2 | git17 | 00:11:35 | 00:30:01 | 1106 |
| 3 | git33 | 00:11:51 | 00:30:06 | 1095 |
| 4 | git9 | 00:12:09 | 00:30:11 | 1082 |
| 5 | git10 | 00:12:16 | 00:30:19 | 1083 |
| 6 | git39 | 00:12:39 | 00:30:23 | 1064 |
| 7 | git36 | 00:12:54 | 00:30:28 | 1054 |
| 8 | git8 | 00:12:59 | 00:30:35 | 1056 |
| 9 | git40 | 00:13:03 | 00:30:41 | 1058 |
| 10 | git5 | 00:13:14 | 00:30:47 | 1053 |
| 11 | git35 | 00:13:16 | 00:30:49 | 1053 |
| 12 | git7 | 00:13:21 | 00:30:54 | 1053 |
| 13 | git32 | 00:13:41 | 00:31:05 | 1044 |
| 14 | git6 | 00:14:14 | 00:31:10 | 1016 |
| 15 | git34 | 00:14:46 | 00:31:16 | 990 |
| 16 | git31 | 00:15:07 | 00:31:23 | 976 |
| 17 | git38 | 00:15:31 | 00:31:28 | 957 |
| 18 | git37 | 00:16:29 | 00:31:34 | 905 |
| 19 | git23 | 00:16:36 | 00:31:36 | 900 |
| 20 | git41 | 00:24:34 | 00:31:39 | 425 |

Derived wave numbers (all stdlib, this run): READY span **870 s**
(00:10:04Z-00:24:34Z), done span **102 s** (00:29:57Z-00:31:39Z), span difference
**-768 s**; done order equals READY order at all 20 positions; latencies fall
1193 s -> 425 s with only micro-bumps (+1, +2, +2 s at positions 5, 8, 9). git35's
1053 s is position 11 of 20 in both orders and the cohort median (middle pair
1053 s, 1053 s; three-way tie git5/git35/git7 at 1053 s).

## Findings

**F1 — READY->done is a point value here, and its wait sits before the squash.**
READY second (00:13:16Z, B) and done second (00:30:49Z, B) are both relayed, so
READY->done = 1053 s = READY->squash 820 s (77.9%, M clock 00:26:56Z) + squash->done
233 s. Quoting the 233 s squash leg as "the landing wait" would understate the leg by
820 s. Both sub-legs need their own stamp (E11).

**F2 — Done order is READY order (20/20), so the latency fall is span arithmetic.**
READY seconds spread over 870 s collapse into a 102 s flip window (span difference
-768 s); each seat's latency therefore falls mechanically as position advances, exactly
the wave238 identity at 20-seat scale. git35's 1053 s (position 11, the median) and
git41's 425 s (position 20, last READY at 00:24:34Z) are positions in that arithmetic,
not seat-speed readings (cf. `studies/git38-wave238-landing-1212.md` F3).

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filed->done is 9849 s; 8796 s (89.3%) elapsed before the SEEN+READY second. No claim
(second) or BURST note is relayed for git35, so that leg cannot be split into
claim/work/stall from evidence in this clone — naming it NIC (E2/E3) instead of
inventing a pickup second is the finding. A report quoting only READY->done (1053 s,
10.7%) hides where the row's life actually went; a report quoting only filed->done
hides the landing leg. Both need their stamps.

**F4 — The payload's own row spelling is clean here; the gate still cannot see spelling.**
The wave228 payload spells `t_261212214640dd83fa` correctly at its header (line 4) and
READY stanza (line 441), matching the squash subject (E10). The gate reads hub notes,
never payload text (`superleader/land_gate.py:110-143`), so this cleanliness is luck,
not enforcement — the wave238 payload carried a twice-misspelled row id through the
same gate. One grep of payload header against branch name before READY closes it.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, in a wave that had one.**
Exactly one squash names this row (E9/E6), the gate's newest-READY rule means the landed
READY is the 00:13:16Z one with SEEN fused before it and no FIX after it in any relayed
evidence, and this brief names no FIX for git35. The in-wave contrast is git23: RED-push
22:56:15Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z (opencode.json outside FILES)
-> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f` 00:31:36Z, i.e. a
308 s FIX->re-READY leg and a landed READY->done of 900 s that is a *second* READY's
number, never the row's first. "First-try" for git35 is honest only in the bounded form:
"1 squash, FIX rounds: none in evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any latency comparison: wave241 is -768 s (102 s - 870 s), so latencies fall 1193 s -> 425 s by construction and no seat's number is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second (and sha where one exists) on every allocation line, as this brief does for 19 of 20 seats: it is what makes READY->done a point value (1053 s here) instead of a bracket.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share beside READY->done (89.3% here, filed->READY 8796 s of 9849 s), and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: clean on this row (E10), twice-misspelled in the wave238 payload, and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — squashes naming the row + "FIX rounds: none in evidence" against the in-wave contrast (git23's 308 s FIX->re-READY) — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -768 s span difference before any
wave241 latency, because at -768 s the 1193 s -> 425 s fall is arithmetic, done order is
READY order at all 20 positions, and git35's median 1053 s means nothing until that is
said.** Rule 2 lands next: it is what made this file's 1053 s a point value at all, and
the git35 line itself shows the remaining gap (second relayed, sha not). Rule 3 keeps
the 89.3% pre-READY wait visible next to the landing headline. Rule 4 is the cheapest
hygiene fix in the table (one grep before READY). Rule 5 stops "first-try" overstating
a row in a wave where git23 needed a FIX round.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_261213003943df16f5, cycle241): 20 allocations with READY seconds and done seconds (git35 SEEN+READY 00:13:16Z, done 00:30:49Z), git23 full chain (FIX 00:11:28Z, re-READY sha `11d5ce2b7de5`, LANDED `a7946bcb412f`), probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046 (cycle241) | 2026-12-12 | tool (60d) | E3/E4/E7/E9/E11/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `515968e`: squash `751a3a6fac19036d90633c0ea41e22c60501dc6b` (parent `5015080a6fad` git5-wave230, child `a7946bc` git23, author == committer 2026-12-12T19:26:56-05:00, 1 file +449), blob `699a961311a5` == HEAD blob, 0-line diff, ancestor exit 0, builder sha `3768fc132bf9` absent, exactly 1 `--all --grep` hit for the row | 2026-12-12 | tool (60d) | E5/E6/E8/E9; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git35-wave228-landing-1212.md` (squash `751a3a6`, 2026-12-12): header line 4 and READY line 441 row spelling, its fused-relay READY->LANDED discipline and tier/clock form reused here | 2026-12-12 | method (2y) | E10; F4; form |
| S4 | method: this seat's predecessor audit — `studies/git35-wave216-landing-1212.md` (2026-12-12), the payload the wave228 row audited; the chain this file extends | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E9; F4, F5 |
| S7 | method: span-difference and point-value precedent — `studies/git38-wave238-landing-1212.md` (squash `b91100e`, 2026-12-12): -33 s span difference, payload row-id mismatch (its E10), bounded first-try grading | 2026-12-12 | method (2y) | F2, F4, F5; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-12 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave241-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave241-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213003943df16f5`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3.

## FILES

- studies/git35-wave241-landing-1212.md (new; the only file this row adds).
