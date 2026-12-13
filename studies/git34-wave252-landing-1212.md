# git34 wave252 landing 1212: auditing my own fill20b row t_2612130210345db822 (the wave249 study) — SEEN+READY 02:32:09Z, landed commit `fead2d08` 02:41:29Z, done 02:44:22Z — READY->done 733 s as a point (560 s READY->landed + 173 s landed->done), position 15 of 15 in both READY and done order (14 of 14 in the cluster), filed->done 2028 s with 63.9% pre-READY, span difference -251 s for the 14-seat cluster (-3669 s only with the git43 outlier named)

Study date: 2026-12-12 (fleet local date of the 1212 slug; hub stamps below are
2026-12-13 UTC)
Seat: git34 · Audited row: t_2612130210345db822 (SL-GOAL fill20b study row,
cycle249 replacement; its payload is `studies/git34-wave249-landing-1212.md`) ·
This (fill15) row: t_261213025234bef7b2
Slug: `git34-wave252-landing-1212.md` · File: `studies/git34-wave252-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave249-landing-1212.md`
(landed commit `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, 1 file +294 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:04:19Z this run)

`test -e studies/git34-wave252-landing-1212.md` -> ABSENT before this row's first
write (brief CHECK red: `grep` exit 2, "No such file or directory");
`git log --all --oneline -- studies/git34-wave252-landing-1212.md | wc -l` -> 0;
no `*wave252*` file for this slug in `studies/`. No row landed this slug first,
so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15 brief (cycle252 replacements); the
  burst_lander landed git rows with done_at 02:43:41Z-02:44:22Z on 2026-12-13
  (15 seats allocated above), leader probes 2026-12-13T02:47:23Z and
  2026-12-13T02:49:52Z identical, OPEN=0 each; scoped landed >=1140 (cycle252).
  This worktree branch is `burst/t_261213025234bef7b2` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z (tier M) — the audited
  row's own landed commit is this checkout's HEAD.
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited landed commit is
  HEAD itself (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:19Z (`date -u`, read this
  session before the first edit to this file; the fleet study date stays
  2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored
`.gitignore:8`, and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's
only file, as in `studies/git34-wave249-landing-1212.md:49-51`.

- ASKS: audit my own just-landed fill20b row t_2612130210345db822 (brief:
  SEEN+READY 02:32:09Z, done 02:44:22Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place in the
  wave252 tranche drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit chain (wave241 payload -> wave249 payload
  -> this file) and the span-difference method instead of rebuilding them.
  What is new here: (a) the headline span difference (-3669 s) is again almost
  entirely one seat — git43's allocation line relays a READY second of
  01:30:19Z (tagged fill5e) 3418 s before the next seat's, so the honest cohort
  form is the 14-seat cluster at -251 s with git43 named; (b) git34's READY
  second is the last of the 15 and its done second is also the last, so its
  733 s is the cluster minimum and position 15 of 15 in both orders — a
  position in the drain arithmetic, not a speed reading; (c) done order
  matches READY order at 9 of 14 cluster positions, the sole mover being
  git46 (READY position 9 -> done position 13, displacing four seats by one;
  removing git46 aligns the other 13); (d) the pre-READY share is
  63.9% of filed->done, the same rounded share as the wave249 audit, with no
  claim/BURST leg relayed, so the split inside that leg stays NIC.
- DATA: (a) brief clocks (B): audited row SEEN+READY 02:32:09Z (no READY sha
  relayed on the git34 allocation line), done 02:44:22Z; all 15 allocations
  relay a READY second, 4 of 15 relay a sha (git32 `8051b83c575f`, git39
  `d3836a0ec7c1`, git40 `c259aaab0c7e`, git43 `ad308ecca962`); sweep window
  02:43:41Z-02:44:22Z; probes 02:47:23Z/02:49:52Z OPEN=0; scoped landed >=1140
  cycle252; (b) measured in this clone (M): landed commit `fead2d08ae95`
  (parent `fe98e10b2bb5`, author == committer, both
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z, 1 file +294), blob
  `dc84834081f5` at `fead2d08` == blob at HEAD for the wave249 file, ancestor
  exit 0, exactly 1 `--all --grep` hit for the row; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave252 table for the 15 allocated seats with the cluster-14 span
  difference and the git43 outlier named; (4) chain decomposition (filed /
  READY / landed / done, shares named); (5) first-try bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave252 table (15 seats, cluster span difference -251 s, headline -3669 s
  with outlier named), chain legs point-valued (1295 s / 560 s / 173 s;
  READY->done 733 s), FIX verdict bounded, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill20b row t_2612130210345db822 (the wave249 study payload) reached
SEEN+READY at 02:32:09Z and flipped done at 02:44:22Z in the cycle252 sweep
landing. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 15-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 733 s as a *point value* (brief relays
the fused SEEN+READY second), split 560 s READY->landed (76.4%) + 173 s
landed->done; 63.9% of filed->done (1295 s of 2028 s) is pre-READY wait whose
claim/work split is NIC; among the 14 cluster seats done order matches READY
order at 9 of 14 positions, the sole mover being git46 (whose slip displaces
four seats by one); the READY span
collapses from 292 s to a 41 s done span in the cluster (span difference
-251 s), and the 15-seat headline span difference (-3669 s) is a single-seat
artefact — git43's relayed READY second sits 3418 s before the next seat —
so latencies read off the headline span are arithmetic with one outlier, not
seat speeds; git34's 733 s (position 15 of 15 in both orders, the cluster
minimum) is a position in that arithmetic; and there is no FIX round in
evidence — one landed commit names the row (F5).

## Evidence table — audited row t_2612130210345db822

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:34Z (row-id digits `261213021034`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); no BRIEF-MIRROR/claim second relayed on the git34 allocation line | NIC | the seat claimed it between filing and the SEEN note, by construction | the claim second; the claim/work split of the 1295 s pre-READY leg |
| E3 | BURST / stall note | none relayed for git34 on this allocation line; no BURST/404 leg is relayed for any of the 15 wave252 allocations | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s, and the BURST writers at `:178`/`:527`/`:540`, are the door's forms, never instants here) |
| E4 | SEEN + READY at / sha | 02:32:09Z, fused second, no sha relayed on the git34 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza names the branch `burst/t_2612130210345db822` and defers the pushed-tip sha to the row note (`studies/git34-wave249-landing-1212.md:287-289`); that note is not in this clone | P (form) + NIC (pushed-tip sha/bytes) | a builder branch and READY stanza existed before READY, superseded by the landed commit | the pushed tip's sha or bytes (lander-rewritten) |
| E6 | Landed commit | `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, parent `fe98e10b2bb5`, author == committer, both 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z, 1 file +294 -0 (`studies/git34-wave249-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `fead2d08`, done_at 02:44:22Z; no LANDED-note second relayed beyond `done_at` | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 173 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `dc84834081f5` at `fead2d08` == blob at HEAD for the wave249 file; ancestor exit 0 (HEAD is `fead2d08` itself in this checkout) | M | the bytes the lander landed are the bytes in this tree; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130210345db822` = 1 line); this brief relays no FIX for git34 or any wave252 seat; the gate holds on FIX-after-READY (`superleader/land_gate.py:137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave249 payload lines 7, 28 and 287 all spell this row `t_2612130210345db822`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 1295 s (21m35s); READY->landed 560 s (9m20s); landed->done 173 s; READY->done 733 s (12m13s); filed->done 2028 s (33m48s) | B + D + M | every leg is a point value (all four clocks relayed, decoded or measured); pre-READY share 63.9%, READY->landed share of READY->done 76.4% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill15 row) | done 02:44:22Z -> probe 02:47:23Z (181 s, OPEN=0) -> probe 02:49:52Z (330 s after done, 149 s after probe 1) -> this row filed 2026-12-13T02:52:34Z (D) = 492 s after done, 162 s after probe 2 | B + D | the fill15 wave (15 seats) was filed 162 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave252 allocated seats (15 allocated, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines;
latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. git43's line relays a READY second of 01:30:19Z tagged [fill5e]
with sha `ad308ecca962`, 3418 s before the next seat's READY second; it is
tabulated first below (done order) but excluded from the cluster form, which
covers the other 14 seats whose READY seconds sit in the 02:27:17Z-02:32:09Z
window. This is the allocated zeroed set in the brief, not a claimed complete
wave census.

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git32 | 02:27:17 | 02:43:41 | 984 |
| 2 | git40 | 02:27:39 | 02:43:45 | 966 |
| 3 | git39 | 02:28:06 | 02:43:50 | 944 |
| 4 | git37 | 02:29:14 | 02:43:53 | 879 |
| 5 | git43 | 01:30:19 (fill5e line) | 02:43:55 | 4416 |
| 6 | git31 | 02:29:48 | 02:43:58 | 850 |
| 7 | git41 | 02:30:02 | 02:44:01 | 839 |
| 8 | git47 | 02:30:03 | 02:44:04 | 841 |
| 9 | git38 | 02:30:09 | 02:44:06 | 837 |
| 10 | git44 | 02:30:30 | 02:44:09 | 819 |
| 11 | git45 | 02:30:37 | 02:44:11 | 814 |
| 12 | git36 | 02:30:55 | 02:44:14 | 799 |
| 13 | git48 | 02:31:08 | 02:44:16 | 788 |
| 14 | git46 | 02:30:29 | 02:44:20 | 831 |
| 15 | git34 | 02:32:09 | 02:44:22 | 733 |

Derived wave numbers (all stdlib, this run): 15-seat READY span **3710 s**
(01:30:19Z-02:32:09Z), done span **41 s** (02:43:41Z-02:44:22Z), span
difference **-3669 s**; done order matches READY order at 9 of the 14 cluster
positions (1-8 and 14), the sole mover being git46 (READY position 9 of 14 ->
done position 13 of 14, displacing git44/git45/git36/git48 by one each). The -3669 s headline is one seat: git43's READY second is
3418 s before the next seat (02:27:17Z) while its done second is 14 s after
that seat's, contributing 3418 s of the 3669 s. Excluding git43, the 14-seat
cluster READY span is 292 s and done span 41 s, span difference **-251 s**
(exactly the cluster's first-to-last latency fall 984 s -> 733 s); latencies
in done order fall with only two micro-bumps (+2 s at git47, +43 s at git46).
git34's 733 s is position 15 of 15 in both READY and done order (14 of 14 in
the cluster), the lowest latency of the cluster (sorted 733 s..984 s, median
838 s).

## Findings

**F1 — READY->done is a point value here, and its wait sits before the landed
commit.** READY second (02:32:09Z, B) and done second (02:44:22Z, B) are both
relayed, so READY->done = 733 s = READY->landed 560 s (76.4%, M clock
02:41:29Z) + landed->done 173 s. Quoting the 173 s landed leg as "the landing
wait" would understate the leg by 560 s. Both sub-legs need their own stamp
(E11).

**F2 — The headline span difference is a single-seat artefact; quote the
cluster form with the outlier named.** The 15-seat span difference is
-3669 s, of which git43 alone contributes 3418 s (3418 s READY gap before the
cluster, 14 s done gap). The 14-seat cluster form is -251 s (292 s -> 41 s).
Any "latencies fell 3669 s" sentence is really "one allocation line relayed a
READY second from over an hour earlier"; git34's 733 s at position 15 of 15 in
both orders is a position in the cluster arithmetic, not a seat reading.
Unlike wave249 (done order = READY order at 17 of 17 positions, ties
included), wave252 has one mover: git46 slips from READY position 9 to done
position 13 in the cluster, a +43 s bump in done order
(`studies/git34-wave249-landing-1212.md:163-172` records the wave249 form).

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filed->done is 2028 s; 1295 s (63.9% — the same rounded share as the wave249
audit's 3108 s of 4863 s) elapsed before the SEEN+READY second. No claim
(second) or BURST note is relayed for git34, so that leg cannot be split into
claim/work/stall from evidence in this clone — naming it NIC (E2/E3) instead
of inventing a pickup second is the finding. A report quoting only
READY->done (733 s, 36.1%) hides where the row's life actually went; a report
quoting only filed->done hides the landing leg. Both need their stamps.

**F4 — The payload's own row spelling is clean here; the gate still cannot see
spelling.** The wave249 payload spells `t_2612130210345db822` correctly at
its header (line 7), branch freeze (line 28) and READY stanza (line 287),
matching the landed subject (E10). The gate reads hub notes, never payload
text (`superleader/land_gate.py:110-143`), so this cleanliness is luck, not
enforcement. One grep of payload header against branch name before READY
closes it.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly
one landed commit names this row (E9/E6), the gate's newest-READY rule means
the landed READY is the 02:32:09Z one with SEEN fused before it and no FIX
after it in any relayed evidence, and this brief names no FIX for git34 (nor
for any other wave252 seat). The contrast form comes from the predecessor
waves, where a seat needed a FIX round-1 before landing
(`studies/git35-wave247-landing-1212.md`, via the wave249 audit at
`studies/git34-wave249-landing-1212.md:214-216`) — in wave252 no such leg is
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
| 1 | **Quote the span difference with outliers named before any latency comparison: wave252 headline is -3669 s (41 s - 3710 s) but 3418 s of it is git43 alone, so the honest form is the 14-seat cluster -251 s (41 s - 292 s) with git43 named; no seat's latency is a speed reading until that is said.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second (and sha where one exists) on every allocation line, as this brief does for the second on 15 of 15 seats: it is what makes READY->done a point value (733 s here) instead of a bracket, and the sha gap (4 of 15 relayed; git34's line none) shows the remaining hole.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share beside READY->done (63.9% here, filed->READY 1295 s of 2028 s), and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: clean on this row (E10), and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the span difference with the
outlier named (-3669 s headline, -251 s cluster, git43 contributing 3418 s)
before any wave252 latency, because at those numbers the latency fall is
arithmetic, done order is READY order at 9 of 14 cluster positions with
git46 the sole mover, and git34's 733 s — last in both orders, the cluster
minimum — means nothing until that is said.** Rule 2 lands next: it is what
made this file's 733 s a point value at all, and the git34 line shows the
remaining gap (second relayed, sha not — E5). Rule 3 keeps the 63.9%
pre-READY wait visible next to the landing headline. Rule 4 is the cheapest
hygiene fix in the table (one grep before READY). Rule 5 stops "first-try"
overstating a row whose FIX absence is a bounded negative, not a hub read.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15 brief (row t_261213025234bef7b2, cycle252): 15 allocations with done seconds 02:43:41Z-02:44:22Z (git34 SEEN+READY 02:32:09Z, done 02:44:22Z; git43 line relays READY 01:30:19Z sha ad308ecca962 tagged fill5e), probes 02:47:23Z/02:49:52Z OPEN=0, scoped landed >=1140 (cycle252) | 2026-12-12 | tool (60d) | E3/E4/E7/E9/E11/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `fead2d08`: landed commit `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (parent `fe98e10b2bb5`, author == committer 2026-12-12T21:41:29-05:00, 1 file +294), blob `dc84834081f5` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row | 2026-12-12 | tool (60d) | E5/E6/E8/E9; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git34-wave249-landing-1212.md` (landed commit `fead2d08`, 2026-12-12): header line 7, branch freeze line 28 and READY lines 287-289 row spelling and deferred sha, its span-difference and tier/clock form reused here | 2026-12-12 | method (2y) | E5/E10; F2, F4; form |
| S4 | method: this seat's predecessor payload — `studies/git34-wave241-landing-1212.md` (landed commit `0812e98`, 2026-12-12), the payload the wave249 row audited; the chain this file extends | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | method: span-difference and tie precedent two waves back — `studies/git35-wave247-landing-1212.md` (landed commit `caa9d06`, 2026-12-12): -137 s span difference, the tie flip, FIX-round contrast form quoted via the wave249 audit | 2026-12-12 | method (2y) | F2, F5; ranking |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, BURST writers `:178`/`:527`/`:540`, `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds (`:137`), READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E9; F4, F5 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-12 reference date;
no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave252-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git34-wave252-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T03:04:19Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave252-landing-1212.md` -> `28`
  on the committed file (>=5, Done-when 1; restated after this section was filled).
- `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git34-wave252-landing-1212.md`
  -> `studies/git34-wave252-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 158.80s (0:02:38)`.

## READY

READY: branch `burst/t_261213025234bef7b2`; sha to be recorded on the row note
after the commit that adds this file alone (one file added; pre-existing
`opencode.json` harness edit left uncommitted and unstaged). CHECK/freshness/
suite outputs go on the row note with the READY, per Done-when 3.

## FILES

- studies/git34-wave252-landing-1212.md (new; the only file this row adds).
