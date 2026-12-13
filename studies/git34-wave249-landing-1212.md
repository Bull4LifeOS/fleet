# git34 wave249 landing 1212: auditing my own fill20 row t_2612130039424a1964 (the wave241 study) — SEEN+READY 01:31:30Z, landed commit `0812e98` 01:57:16Z, done 02:00:45Z — READY->done 1755 s as a point (1546 s READY->landed + 209 s landed->done), position 13 of 17 in both READY and done order among the READY-relayed seats, filed->done 4863 s with 63.9% pre-READY, span difference -168 s for the 16-seat cluster (-589 s only with the git44 outlier named)

Study date: 2026-12-12 (fleet local date of the 1212 slug; hub stamps below are
2026-12-13 UTC)
Seat: git34 · Audited row: t_2612130039424a1964 (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git34-wave241-landing-1212.md`) · This (fill20b)
row: t_2612130210345db822
Slug: `git34-wave249-landing-1212.md` · File: `studies/git34-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave241-landing-1212.md` (landed
commit `0812e98ef6a86421eefa8d35e049520cb23119d0`, 1 file +423 -0)

## Stand-down (Done-when 0, measured 2026-12-13T02:18:43Z this run)

`test -e studies/git34-wave249-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red: `grep` exit 2, "No such file or directory");
`git log --all --oneline -- studies/git34-wave249-landing-1212.md | wc -l` -> 0; no
`*wave249*` file in `studies/`. No row landed this slug first, so nothing is stood
down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements); the
  burst_lander landed git rows with done_at 02:00:00Z-02:01:02Z on 2026-12-13
  (20 seats allocated below), leader probes 2026-12-13T02:04:48Z and
  2026-12-13T02:07:27Z identical, OPEN=0 each; scoped landed >=1098 (cycle249).
  Other open row named at that freeze (tier B): git5 READY 01:55:35Z, sole
  tranche-2 remainder at checker close. This worktree branch is
  `burst/t_2612130210345db822` at HEAD
  `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M).
- Repo freeze (tier M): HEAD `5134f492` (above); the audited landed commit
  `0812e98` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:18:43Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-12 per
  the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — the board dir is gitignored `.gitignore:8`, and
`notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a
landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's only
file, as in `studies/git35-wave247-landing-1212.md:41-46`.

- ASKS: audit my own just-landed fill20 row t_2612130039424a1964 (brief:
  SEEN+READY 01:31:30Z, done 02:00:45Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place in the
  wave249 tranche-2 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit chain (wave234 payload -> wave241 payload
  -> this file) and the span-difference method instead of rebuilding them. What
  is new here: (a) the headline span difference (-589 s) is almost entirely one
  seat — git44's READY second sits 423 s after the next seat, so the honest
  cohort form is the 16-seat cluster at -168 s with the outlier named;
  (b) among the 17 READY-relayed seats READY order and done order agree at
  every position, ties included (unlike the wave247 tie flip); (c) the
  pre-READY share is 63.9% of filed->done with no claim/BURST leg relayed, so
  the split inside that leg stays NIC and is named as such.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:31:30Z (no READY sha
  relayed on the git34 allocation line), done 02:00:45Z; 17 allocations relay
  READY seconds, 3 (git3/git6/git7, SL-PLAN round 39) relay done seconds only;
  sweep window 02:00:00Z-02:01:02Z; probes 02:04:48Z/02:07:27Z OPEN=0; scoped
  landed >=1098 cycle249; (b) measured in this clone (M): landed commit
  `0812e98ef6a8` (parent `def99f1c4b72`, author == committer, both
  2026-12-12T20:57:16-05:00 = 2026-12-13T01:57:16Z, 1 file +423), blob
  `b149e2a0713c` at `0812e98` == blob at HEAD for the wave241 file, ancestor
  exit 0, exactly 1 `--all --grep` hit for the row; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave249 table for the 17 READY-relayed seats with the cluster-16
  span difference and the git44 outlier named; (4) chain decomposition (filed /
  READY / landed / done, shares named); (5) first-try bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave249 table (17 seats, cluster span difference -168 s, headline -589 s
  with outlier named), chain legs point-valued (3108 s / 1546 s / 209 s;
  READY->done 1755 s), FIX verdict bounded, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill20 row t_2612130039424a1964 (the wave241 study payload) reached
SEEN+READY at 01:31:30Z and flipped done at 02:00:45Z in the cycle249 tranche-2
mass landing. What does its note chain prove, how long was READY->LANDED and
where inside it did the wait sit, was it first-try or FIX rounds, where did it
sit in the 20-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1755 s as a *point value* (brief relays
the fused SEEN+READY second), split 1546 s READY->landed (88.1%) + 209 s
landed->done; 63.9% of filed->done (3108 s of 4863 s) is pre-READY wait whose
claim/work split is NIC; among the 17 READY-relayed seats done order matches
READY order at all 17 positions, ties included; the READY span collapses from
221 s to a 53 s done span in the 16-seat cluster (span difference -168 s), and
the 17-seat headline span difference (-589 s) is a single-seat artefact —
git44's READY second is 423 s after the next seat — so latencies read off the
headline span are arithmetic with one outlier, not seat speeds; git34's 1755 s
(position 13 of 17 in both orders) is a position in that arithmetic; and there
is no FIX round in evidence — one landed commit names the row (F5).

## Evidence table — audited row t_2612130039424a1964

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:42Z (row-id digits `261213003942`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); no BRIEF-MIRROR/claim second relayed on the git34 allocation line | NIC | the seat claimed it between filing and the SEEN note, by construction | the claim second; the claim/work split of the 3108 s pre-READY leg |
| E3 | BURST / stall note | none relayed for git34 on this allocation line; no BURST/404 leg is relayed for any of the 20 wave249 allocations | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | 01:31:30Z, fused second, no sha relayed on the git34 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza names the branch `burst/t_2612130039424a1964`, first-added sha `3dce49e6728f45578e687364758849d53f2ee81e`, and defers the pushed-tip sha to the row note (`studies/git34-wave241-landing-1212.md:417-423`); that note is not in this clone | P (form) + NIC (pushed-tip sha/bytes) | at least two builder-side commits existed (first-added + restating tip) before READY, superseded by the landed commit | the pushed tip's sha or bytes (lander-rewritten) |
| E6 | Landed commit | `0812e98ef6a86421eefa8d35e049520cb23119d0`, parent `def99f1c4b72`, author == committer, both 2026-12-12T20:57:16-05:00 = 2026-12-13T01:57:16Z, 1 file +423 -0 (`studies/git34-wave241-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `0812e98`, done_at 02:00:45Z; no LANDED-note second relayed beyond `done_at` | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 209 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `b149e2a0713c` at `0812e98` == blob at HEAD for the wave241 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130039424a1964` = 1 line); this brief relays no FIX for git34 or any wave249 seat; the gate holds on FIX-after-READY (`superleader/land_gate.py:137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave241 payload line 4 (header) and READY stanza (line 417) both spell this row `t_2612130039424a1964`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 3108 s (51m48s); READY->landed 1546 s (25m46s); landed->done 209 s; READY->done 1755 s (29m15s); filed->done 4863 s (1h21m03s) | B + D + M | every leg is a point value (all four clocks relayed, decoded or measured); pre-READY share 63.9%, READY->landed share of READY->done 88.1% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill20b row) | done 02:00:45Z -> probe 02:04:48Z (243 s, OPEN=0) -> probe 02:07:27Z (402 s after done, 159 s after probe 1) -> this row filed 2026-12-13T02:10:34Z (D) = 589 s after done, 187 s after probe 2 | B + D | the fill20b wave (20 seats) was filed 187 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave249 allocated seats (17 READY-relayed of 20, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines; latencies
are stdlib `datetime` arithmetic recomputed this run, never inherited. These 17
are the allocated seats whose READY second the brief relays; git3 (done
02:01:02Z), git6 (02:00:58Z) and git7 (02:01:00Z) relay done seconds only and
close the all-20 done order at positions 18-20. This is the allocated zeroed
set in the brief, not a claimed complete wave census (the brief names git5,
READY 01:55:35Z, as still pending the lander at the freeze).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git29 | 01:28:55 | 02:00:00 | 1865 |
| 2 | git40 | 01:28:58 | 02:00:02 | 1864 |
| 3 | git32 | 01:29:39 | 02:00:11 | 1832 |
| 4 | git47 | 01:29:54 | 02:00:13 | 1819 |
| 5 | git41 | 01:30:09 | 02:00:19 | 1810 |
| 6 | git43 | 01:30:19 | 02:00:22 | 1803 |
| 7 | git50 | 01:30:35 | 02:00:27 | 1792 |
| 8 | git39 | 01:30:53 | 02:00:33 | 1780 |
| 9 | git31 | 01:30:57 | 02:00:35 | 1778 |
| 10 | git36 | 01:30:57 | 02:00:38 | 1781 |
| 11 | git45 | 01:31:07 | 02:00:40 | 1773 |
| 12 | git46 | 01:31:07 | 02:00:43 | 1776 |
| 13 | git34 | 01:31:30 | 02:00:45 | 1755 |
| 14 | git37 | 01:31:53 | 02:00:48 | 1735 |
| 15 | git48 | 01:32:24 | 02:00:51 | 1707 |
| 16 | git38 | 01:32:36 | 02:00:53 | 1697 |
| 17 | git44 | 01:39:39 | 02:00:55 | 1276 |

Derived wave numbers (all stdlib, this run): 17-seat READY span **644 s**
(01:28:55Z-01:39:39Z), done span **55 s** (02:00:00Z-02:00:55Z), span difference
**-589 s**; done order matches READY order at all 17 positions, including both
exact READY-second ties (git31/git36 at 01:30:57Z and git45/git46 at 01:31:07Z,
each preserved in done order) — no tie flip. The -589 s headline is one seat:
git44's READY second is 423 s after the next seat (01:32:36Z) while its done
second is 2 s after that seat's, contributing 421 s of the 589 s. Excluding
git44, the 16-seat cluster READY span is 221 s and done span 53 s, span
difference **-168 s** (exactly the cluster's first-to-last latency fall
1865 s -> 1697 s); latencies in done order fall with only micro-bumps (+3 s at
git36, +3 s at git46). git34's 1755 s is position 13 of 17 in both orders, the
5th-lowest latency of the 17 (sorted 1276 s..1865 s, median 1780 s); including
the three done-only seats, git34 is also position 13 of 20 in done order
(the SL-PLAN rows all land after it).

## Findings

**F1 — READY->done is a point value here, and its wait sits before the landed
commit.** READY second (01:31:30Z, B) and done second (02:00:45Z, B) are both
relayed, so READY->done = 1755 s = READY->landed 1546 s (88.1%, M clock
01:57:16Z) + landed->done 209 s. Quoting the 209 s landed leg as "the landing
wait" would understate the leg by 1546 s. Both sub-legs need their own stamp
(E11).

**F2 — The headline span difference is a single-seat artefact; quote the
cluster form with the outlier named.** The 17-seat span difference is -589 s,
of which git44 alone contributes 421 s (423 s READY gap after the cluster,
2 s done gap). The 16-seat cluster form is -168 s (221 s -> 53 s). Any
"latencies fell 589 s" sentence is really "one seat READY'd 423 s late";
git34's 1755 s at position 13 of 17 in both orders is a position in the
cluster arithmetic, not a seat reading. Strictly better than wave247 here:
done order equals READY order at 17 of 17 positions, both READY ties included
(`studies/git35-wave247-landing-1212.md:149-157` records the wave247 tie flip;
there is none to record here).

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filed->done is 4863 s; 3108 s (63.9%) elapsed before the SEEN+READY second. No
claim (second) or BURST note is relayed for git34, so that leg cannot be split
into claim/work/stall from evidence in this clone — naming it NIC (E2/E3)
instead of inventing a pickup second is the finding. A report quoting only
READY->done (1755 s, 36.1%) hides where the row's life actually went; a report
quoting only filed->done hides the landing leg. Both need their stamps.

**F4 — The payload's own row spelling is clean here; the gate still cannot see
spelling.** The wave241 payload spells `t_2612130039424a1964` correctly at its
header (line 4) and READY stanza (line 417), matching the landed subject
(E10). The gate reads hub notes, never payload text
(`superleader/land_gate.py:110-143`), so this cleanliness is luck, not
enforcement. One grep of payload header against branch name before READY
closes it.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly
one landed commit names this row (E9/E6), the gate's newest-READY rule means the
landed READY is the 01:31:30Z one with SEEN fused before it and no FIX after it
in any relayed evidence, and this brief names no FIX for git34 (nor for any
other wave249 seat). The contrast form comes from the predecessor waves, where
a seat needed a FIX round-1 and a 308 s FIX->re-READY leg before landing
(`studies/git35-wave247-landing-1212.md:190-198`) — in wave249 no such leg is
relayed for any seat, which is itself the bounded claim. "First-try" for git34
is honest only in the bounded form: "1 landed commit, FIX rounds: none in
evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or a tight bracket), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 =
a habit the fleet already has), **C4** no invented data (brackets/NIC where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference with outliers named before any latency comparison: wave249 headline is -589 s (55 s - 644 s) but 421 s of it is git44 alone, so the honest form is the 16-seat cluster -168 s (53 s - 221 s) with git44 named; no seat's latency is a speed reading until that is said.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second (and sha where one exists) on every allocation line, as this brief does for 17 of 20 seats: it is what makes READY->done a point value (1755 s here) instead of a bracket, and the 3 done-only seats (git3/git6/git7) show the gap it leaves.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share beside READY->done (63.9% here, filed->READY 3108 s of 4863 s), and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: clean on this row (E10), and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the span difference with the
outlier named (-589 s headline, -168 s cluster, git44 contributing 421 s)
before any wave249 latency, because at those numbers the latency fall is
arithmetic, done order is READY order at 17 of 17 positions, and git34's 1755 s
means nothing until that is said.** Rule 2 lands next: it is what made this
file's 1755 s a point value at all, and the git34 line shows the remaining gap
(second relayed, sha not — E5). Rule 3 keeps the 63.9% pre-READY wait visible
next to the landing headline. Rule 4 is the cheapest hygiene fix in the table
(one grep before READY). Rule 5 stops "first-try" overstating a row whose FIX
absence is a bounded negative, not a hub read.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_2612130210345db822, cycle249): 20 allocations with done seconds 02:00:00Z-02:01:02Z (git34 SEEN+READY 01:31:30Z, done 02:00:45Z), probes 02:04:48Z/02:07:27Z OPEN=0, scoped landed >=1098 (cycle249), git5 READY 01:55:35Z sole pending | 2026-12-12 | tool (60d) | E3/E4/E7/E9/E11/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `5134f492`: landed commit `0812e98ef6a86421eefa8d35e049520cb23119d0` (parent `def99f1c4b72`, author == committer 2026-12-12T20:57:16-05:00, 1 file +423), blob `b149e2a0713c` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row | 2026-12-12 | tool (60d) | E5/E6/E8/E9; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git34-wave241-landing-1212.md` (landed commit `0812e98`, 2026-12-12): header line 4 and READY lines 417-423 row spelling and first-added sha, its span-difference and tier/clock form reused here | 2026-12-12 | method (2y) | E5/E10; F2, F4; form |
| S4 | method: this seat's predecessor payload — `studies/git34-wave234-landing-1212.md` (landed commit `200a47f`, 2026-12-12), the payload the wave241 row audited; the chain this file extends | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | method: span-difference and tie precedent at the previous wave — `studies/git35-wave247-landing-1212.md` (landed commit `caa9d06`, 2026-12-12): -137 s span difference, the 01:26:09Z tie flip git34 does not have, FIX-round contrast form | 2026-12-12 | method (2y) | F2, F5; ranking |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds (`:137`), READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E9; F4, F5 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-12 reference date;
no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave249-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git34-wave249-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T02:18:43Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave249-landing-1212.md` -> `28`
  on the committed file (>=5, Done-when 1; restated after this section was filled).
- `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git34-wave249-landing-1212.md`
  -> `studies/git34-wave249-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 217.31s (0:03:37)`.

## READY

READY: branch `burst/t_2612130210345db822`; sha to be recorded on the row note
after the commit that adds this file alone (one file added; pre-existing
`opencode.json` harness edit left uncommitted and unstaged). CHECK/freshness/
suite outputs go on the row note with the READY, per Done-when 3.

## FILES

- studies/git34-wave249-landing-1212.md (new; the only file this row adds).
