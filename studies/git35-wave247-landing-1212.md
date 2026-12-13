# git35 wave247 landing 1212: auditing my own fill20 row t_261213003943df16f5 (the wave241 study) — SEEN+READY 01:27:22Z, landed commit `7dc4fb2` 01:40:58Z, done 01:44:41Z — READY->done 1039 s as a point (816 s READY->landed + 223 s landed->done), position 9 of 21 in both READY and done order and the cohort median latency, filed->done 3898 s with 73.3% pre-READY, span difference -137 s

Study date: 2026-12-12
Seat: git35 · Audited row: t_261213003943df16f5 (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git35-wave241-landing-1212.md`) · This (fill21)
row: t_26121301521339042d
Slug: `git35-wave247-landing-1212.md` · File: `studies/git35-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave241-landing-1212.md` (landed
commit `7dc4fb28dbf49f09d04651018abe809a84a87451`, 1 file +250 -0)

## Stand-down (Done-when 0, measured 2026-12-13T02:04:16Z this run)

`test -e studies/git35-wave247-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red: `ls` exit 2, "No such file or directory"); no `*wave247*` file in
`studies/`; `git log --all --oneline -- studies/git35-wave247-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); burst_lander
  swept READY rows, done_at window 01:44:18Z-01:45:19Z (2026-12-13 UTC;
  2026-12-12T19:44:18-05:00..19:45:19-05:00 local committer clocks), leader probes
  2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z each OPEN=0, scoped landed >=1074
  (cycle247). This worktree branch is `burst/t_26121301521339042d` at HEAD
  `325df5331888150e7be391e2b932b7100c932c67`, committer 2026-12-12T21:01:05-05:00 =
  2026-12-13T02:01:05Z (tier M).
- Repo freeze (tier M): HEAD `325df53` (above); the audited landed commit `7dc4fb2` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:04:16Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls-tree`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git35-wave241-landing-1212.md:42-46`.

- ASKS: audit my own just-landed fill20 row t_261213003943df16f5 (brief: SEEN+READY
  01:27:22Z, done 01:44:41Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds, its place in the wave247 drain, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain (wave228 payload -> wave241 payload -> this
  file) and the span-difference method instead of rebuilding them. What is new here:
  (a) a 21-seat cohort with READY span 198 s collapsing to a 61 s done span (span
  difference -137 s), so the latency fall 1124 s -> 987 s is span arithmetic, not seat
  speed; (b) the one ordering wrinkle the wave241 cohort did not have — an exact
  READY-second tie (git9/git20 both 01:26:09Z) whose done order (git20 then git9)
  reverses the READY listing, with 19 of 21 positions otherwise matching between
  orders; (c) the pre-READY share 73.3% of filed->done with no claim/BURST leg relayed,
  so the split inside that leg stays NIC and is named as such.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:27:22Z (no READY sha relayed
  on the git35 allocation line), done 01:44:41Z; the other 20 allocations' READY
  seconds and done seconds tabled below; sweep window 01:44:18Z-01:45:19Z; probes
  01:46:06Z/01:48:55Z OPEN=0; scoped landed >=1074 cycle247; (b) measured in this
  clone (M): landed commit `7dc4fb28dbf4` (parent `dc35370de511`, author == committer,
  both 2026-12-12T20:40:58-05:00 = 2026-12-13T01:40:58Z, 1 file +250), blob
  `64fde5f17f24` at `7dc4fb2` == blob at HEAD for the wave241 file (0-line diff,
  ancestor exit 0), exactly 1 `--all --grep` hit for the row; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-143`
  `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave247 table for the 21 allocated seats with span difference; (4) chain
  decomposition (filed / READY / landed / done, shares named); (5) first-try bounded
  negative against the predecessor wave's git23 contrast; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave247 table
  (21 seats, span difference -137 s), chain legs point-valued (2859 s / 816 s / 223 s;
  READY->done 1039 s), FIX verdict bounded, dated sources >=5 inside thresholds,
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill20 row t_261213003943df16f5 (the wave241 study payload) reached SEEN+READY at
01:27:22Z and flipped done at 01:44:41Z in the cycle247 mass landing. What does its
note chain prove, how long was READY->LANDED and where inside it did the wait sit, was
it first-try or FIX rounds, where did it sit in the 21-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->done is 1039 s as a *point value* (brief relays the
fused SEEN+READY second), split 816 s READY->landed (78.5%) + 223 s landed->done;
73.3% of filed->done (2859 s of 3898 s) is pre-READY wait whose claim/work split is
NIC; done order matches READY order at 19 of 21 positions (the exception is the exact
01:26:09Z READY tie git9/git20, flipped in done order), READY span 198 s collapses to
a 61 s done span (span difference -137 s), so latencies fall 1124 s -> 987 s by span
arithmetic and git35's 1039 s (position 9 of 21 in both orders, the cohort median
latency) is a position in that arithmetic, not a seat reading; and there is no FIX
round in evidence — one landed commit names the row (F5).

## Evidence table — audited row t_261213003943df16f5

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:43Z (row-id digits `261213003943`) | D | the row existed from that instant | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); no BRIEF-MIRROR/claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the SEEN note, by construction | the claim second; the claim/work split of the 2859 s pre-READY leg |
| E3 | BURST / stall note | none relayed for git35 on this allocation line; no BURST/404 leg is relayed for any of the 21 wave247 allocations | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | 01:27:22Z, fused second, no sha relayed on the git35 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza names the branch `burst/t_261213003943df16f5` and defers the sha to the row note (`studies/git35-wave241-landing-1212.md:243-246`); that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `7dc4fb28dbf49f09d04651018abe809a84a87451`, parent `dc35370de511`, author == committer, both 2026-12-12T20:40:58-05:00 = 2026-12-13T01:40:58Z, 1 file +250 -0 (`studies/git35-wave241-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `7dc4fb2`, at 01:44:41Z | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 223 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `64fde5f17f24` at `7dc4fb2` == blob at HEAD for the wave241 file; `git diff 7dc4fb2..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213003943df16f5` = 1 line); this brief relays no FIX for git35 or any wave247 seat; predecessor-wave contrast git23 took FIX round-1 then re-READY (`studies/git35-wave241-landing-1212.md:186-191`) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave241 payload line 6 (header) and READY stanza (line 243) both spell this row `t_261213003943df16f5`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 2859 s (47m39s); READY->landed 816 s (13m36s); landed->done 223 s; READY->done 1039 s (17m19s); filed->done 3898 s (1h04m58s) | B + D + M | every leg is a point value (all four clocks relayed, decoded or measured); pre-READY share 73.3%, READY->landed share of READY->done 78.5% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill21 row) | done 01:44:41Z -> probe 01:46:06Z (85 s, OPEN=0) -> probe 01:48:55Z (254 s after done, 169 s after probe 1) -> this row filed 2026-12-13T01:52:13Z (D) = 452 s after done, 198 s after probe 2 | B + D | the fill21 wave (21 seats) was filed 198 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave247 allocated seats (21 seats, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines; latencies are
stdlib `datetime` arithmetic recomputed this run, never inherited. These 21 are the
allocated zeroed seats in the brief, not a claimed complete wave census (the brief
names other READY rows as still pending the lander at last scan).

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
is the exact READY-second tie at 01:26:09Z (git20/git9), whose done order (git20
01:44:20Z before git9 01:44:23Z) reverses the brief's listing order; latencies fall
1124 s -> 987 s with only micro-bumps (+3 s at git9, +1 s at git11, +2 s at git8 in
done order) and one exact tie (git23/git26 at 1013 s, git12/git24 at 989 s). git35's
1039 s is position 9 of 21 in both orders and the cohort median latency (sorted
latencies run 987 s..1124 s; the 11th of 21 is 1039 s).

## Findings

**F1 — READY->done is a point value here, and its wait sits before the landed commit.**
READY second (01:27:22Z, B) and done second (01:44:41Z, B) are both relayed, so
READY->done = 1039 s = READY->landed 816 s (78.5%, M clock 01:40:58Z) + landed->done
223 s. Quoting the 223 s landed leg as "the landing wait" would understate the leg by
816 s. Both sub-legs need their own stamp (E11).

**F2 — The latency fall is span arithmetic; the only ordering exception is a tie.**
READY seconds spread over 198 s collapse into a 61 s flip window (span difference
-137 s, exactly the 1124 s -> 987 s fall in first-to-last latency); each seat's latency
therefore falls mechanically as position advances. Done order equals READY order
except at the 01:26:09Z tie (git20/git9, both READY at the same fused second, done
3 s apart) — a tie the fused-second form cannot order, not a seat-speed reading.
git35's 1039 s (position 9, also the median) and git30's 987 s (position 21) are
positions in that arithmetic.

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filed->done is 3898 s; 2859 s (73.3%) elapsed before the SEEN+READY second. No claim
(second) or BURST note is relayed for git35, so that leg cannot be split into
claim/work/stall from evidence in this clone — naming it NIC (E2/E3) instead of
inventing a pickup second is the finding. A report quoting only READY->done (1039 s,
26.7%) hides where the row's life actually went; a report quoting only filed->done
hides the landing leg. Both need their stamps.

**F4 — The payload's own row spelling is clean here; the gate still cannot see spelling.**
The wave241 payload spells `t_261213003943df16f5` correctly at its header (line 6) and
READY stanza (line 243), matching the landed subject (E10). The gate reads hub notes,
never payload text (`superleader/land_gate.py:110-143`), so this cleanliness is luck,
not enforcement. One grep of payload header against branch name before READY closes it.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6), the gate's newest-READY rule means
the landed READY is the 01:27:22Z one with SEEN fused before it and no FIX after it in
any relayed evidence, and this brief names no FIX for git35 (nor for any other
wave247 seat). The contrast form comes from the predecessor wave, where git23 needed
a FIX round-1 and a 308 s FIX->re-READY leg before landing
(`studies/git35-wave241-landing-1212.md:186-191`) — in wave247 no such leg is relayed
for any seat, which is itself the bounded claim. "First-try" for git35 is honest only
in the bounded form: "1 landed commit, FIX rounds: none in evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any latency comparison: wave247 is -137 s (61 s - 198 s), so latencies fall 1124 s -> 987 s by construction and no seat's number is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second (and sha where one exists) on every allocation line, as this brief does for all 21 seats: it is what makes READY->done a point value (1039 s here) instead of a bracket, and it exposes ties a fused second cannot order.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share beside READY->done (73.3% here, filed->READY 2859 s of 3898 s), and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: clean on this row (E10), and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -137 s span difference before any
wave247 latency, because at -137 s the 1124 s -> 987 s fall is arithmetic, done order
is READY order at 19 of 21 positions (sole exception: the 01:26:09Z tie), and git35's
median 1039 s means nothing until that is said.** Rule 2 lands next: it is what made
this file's 1039 s a point value at all, and the git35 line shows the remaining gap
(second relayed, sha not — E5). Rule 3 keeps the 73.3% pre-READY wait visible next to
the landing headline. Rule 4 is the cheapest hygiene fix in the table (one grep
before READY). Rule 5 stops "first-try" overstating a row whose FIX absence is a
bounded negative, not a hub read.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_26121301521339042d, cycle247): 21 allocations with READY seconds and done seconds (git35 SEEN+READY 01:27:22Z, done 01:44:41Z), sweep window 01:44:18Z-01:45:19Z, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-12 | tool (60d) | E3/E4/E7/E9/E11/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `325df53`: landed commit `7dc4fb28dbf49f09d04651018abe809a84a87451` (parent `dc35370de511`, author == committer 2026-12-12T20:40:58-05:00, 1 file +250), blob `64fde5f17f24` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit for the row | 2026-12-12 | tool (60d) | E5/E6/E8/E9; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git35-wave241-landing-1212.md` (landed commit `7dc4fb2`, 2026-12-12): header line 6 and READY line 243 row spelling, its span-difference and tier/clock form reused here | 2026-12-12 | method (2y) | E5/E10; F2, F4; form |
| S4 | method: this seat's predecessor payload — `studies/git35-wave228-landing-1212.md` (landed commit `751a3a6`, 2026-12-12), the payload the wave241 row audited; the chain this file extends | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E9; F4, F5 |
| S7 | method: span-difference precedent at the next waves — `studies/git38-wave238-landing-1212.md` (landed commit `b91100e`, 2026-12-12) and `studies/git44-wave244-landing-1212.md` (landed commit `828c859`, 2026-12-12): point-value discipline and bounded first-try grading | 2026-12-12 | method (2y) | F2, F5; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-12 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave247-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave247-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121301521339042d`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3.

## FILES

- studies/git35-wave247-landing-1212.md (new; the only file this row adds).
