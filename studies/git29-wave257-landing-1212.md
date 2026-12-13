# git29 wave257 landing 1212: auditing my own fill23 row t_261213034228eba195 (the wave255 study) — done 04:01:52Z, landed commit `a9fd428` 03:58:41Z, but the brief's quoted SEEN+READY 03:12:17Z predates the row's filing 03:42:28Z, so READY->LANDED is bracketed (191, 1164) s not a point, filed->landed 973 s + landed->done 191 s = filed->done 1164 s, 3rd of 7 allocated seats on both commit and done clocks, commit order == done order 7/7

Study date: 2026-12-13
Seat: git29 · Audited row: t_261213034228eba195 (SL-GOAL fill23 study row,
cycle255 replacement; its payload is `studies/git29-wave255-landing-1212.md`) ·
This row: t_2612130410229683fc (SL-GOAL fill7e, cycle257 replacements)
Slug: `git29-wave257-landing-1212.md` · File: `studies/git29-wave257-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave255-landing-1212.md`
(landed commit `a9fd428d9677c70b6a2b6798f95425a6b81dd029`,
2026-12-12T22:58:41-05:00 = 2026-12-13T03:58:41Z, 1 file +377 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`studies/git29-wave257-landing-1212.md` was absent before this row's first write
(`ls` -> No such file or directory) and no commit in `--all` names it
(`git log --all --oneline -- studies/git29-wave257-landing-1212.md` -> 0 lines);
no `*wave257*` file exists in `studies/` (highest wave is wave256). No sibling
row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7e brief (cycle257 replacements):
  burst_lander landed git rows with done_at 2026-12-13T04:01:16Z-04:02:04Z,
  leader probes 2026-12-13T04:04:57Z and 2026-12-13T04:07:30Z each OPEN=0 with
  an identical zero-set (2026-12-13), scoped landed >=1204 (cycle257).
  Other open rows at that freeze: READY15 pending lander (claimed) and
  BURST20x404 decisive claimed (claimed at checker scan) — cited, not audited.
- Repo freeze (tier M): HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` this run; the audited landed
  commit `a9fd428` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:04:43Z (`date -u`, read this
  session before the first edit to this file; the `-1212` slug date is kept
  as filed).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls`/`merge-base`
/blob ids, stdlib `datetime` arithmetic recomputed this run).
**B** = brief-relayed hub clock (hub instants are not in this clone — the board
dir is gitignored, `.superleader/` absent this session, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my seat's just-landed row t_261213034228eba195 (brief: done
  04:01:52Z, "(SEEN+READY 03:12:17Z) [fill23]"): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, its place in the cycle257 sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers. Done when: evidence table + LANDED sha,
  >=5 dated sources, ranked conclusion, only this studies file added, brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- BEST: extend this seat's audit chain (wave251 payload -> wave255 payload ->
  this file) and the tier/clock discipline instead of rebuilding them. What is
  new here: this cycle's allocation line quotes a SEEN+READY second
  (03:12:17Z) that is the *predecessor* row's READY
  (`studies/git29-wave255-landing-1212.md:1` and `:105-108`, 2026-12-13) and
  predates the audited row's filing (03:42:28Z, D) by 1811 s — so the honest
  READY->LANDED for the audited row is a bracket, (191, 1164) s, never the
  naive 2975 s a literal reading of the brief gives.
- DATA: (a) brief clocks (B, 2026-12-13): audited row done 04:01:52Z; the
  other 6 allocations' done seconds and git2/git8 READY seconds + shas;
  sweep window 04:01:16Z-04:02:04Z; probes 04:04:57Z/04:07:30Z OPEN=0
  identical; scoped landed >=1204 cycle257; (b) measured in this clone (M):
  landed commit `a9fd428d9677`, author == committer
  2026-12-12T22:58:41-05:00 = 2026-12-13T03:58:41Z, 1 file +377, blob
  `9594624679da` at `a9fd428` == blob at HEAD, ancestor exit 0, exactly 1
  `--all --grep` hit for the audited row; the 7 allocated seats' landed
  commits cluster 03:57:47Z-03:59:20Z; git2/git8 brief READY shas
  `c29195a63bf2` / `52a9e3d6b21d` are absent from this clone (`git cat-file -t`
  exit 128 each); (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY
  writers, `superleader/land_gate.py` `decide()` at line 110.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, the 03:12:17Z discrepancy priced against the row-id decode;
  (3) 7-seat cohort table in done order from brief clocks + git commits;
  (4) chain decomposition (filed / landed / done exact; READY bracketed);
  (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered with
  the brief-second discrepancy named, cohort table (7 seats), chain legs
  exact where clocks exist (973 s / 191 s / 1164 s) and bracketed where they
  do not ((191, 1164) s), FIX verdict bounded, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill23 row t_261213034228eba195 (the wave255 study payload) flipped done at
04:01:52Z in the cycle257 landing, and its brief allocation line quotes
"SEEN+READY 03:12:17Z". What does its note chain prove, how long was
READY->LANDED and where inside it did the wait sit, was it first-try or FIX
rounds, where did it sit in the 7-seat drain, and what should the fleet do
first?

Answer in its own terms: the quoted 03:12:17Z cannot be this row's READY —
it is the predecessor row t_261213023639c72a1a's fused SEEN+READY second
(`studies/git29-wave255-landing-1212.md:1`, 2026-12-13), and it precedes this
row's filing (2026-12-13T03:42:28Z, D) by 1811 s. The audited row's own
SEEN, READY second and READY sha are NIC this cycle. What is exact:
filed->landed 973 s (M commit 03:58:41Z) + landed->done 191 s = filed->done
1164 s; READY->LANDED is therefore bracketed in (191, 1164) s. In the
7-seat allocated cohort git29 is 3rd on both the commit clock
(03:57:47Z-03:59:20Z, 93 s span) and the done clock (span 17 s), commit order
== done order 7/7, and there is no FIX round in evidence — one landed commit
names the row.

## Evidence table — audited row t_261213034228eba195

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:28Z (row-id digits `261213034228`) | D | the row existed from that instant; also `studies/git29-wave255-landing-1212.md:116` (2026-12-13) | when git29 claimed it |
| E2 | Claim / pickup | no claim second or class relayed on the git29 allocation line (no BURST-404 / BRIEF-MIRROR / AGENT-PULSE second) | B (absence) | filed->done (1164 s) is the only pre-landing leg priced whole | any filed->claim vs claim->READY split |
| E3 | BURST / stall note | none relayed for git29; `notes_of` drops `at` (`burst/supervisor.py:102-106`) | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed |
| E4 | SEEN + READY at / sha | own second and sha NIC. The brief's quoted 03:12:17Z is the predecessor row's fused second (`studies/git29-wave255-landing-1212.md:1,105-108`, 2026-12-13), 1811 s before this row's filing (E1) | B (misattributed) + D (refutation) | the allocation-line stamp is not this row's READY clock; READY->LANDED can only be bracketed (E11) | the row's READY instant or builder tip |
| E5 | Builder commits | payload READY stanza (`studies/git29-wave255-landing-1212.md:370-373`, 2026-12-13) names branch `burst/t_261213034228eba195` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | pre-landing commit seconds or diffs |
| E6 | Landed commit | `a9fd428d9677c70b6a2b6798f95425a6b81dd029`, author == committer, both 2026-12-12T22:58:41-05:00 = 2026-12-13T03:58:41Z, 1 file +377 -0 (`studies/git29-wave255-landing-1212.md`) | M | payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `a9fd428`, at 2026-12-13T04:01:52Z | B (+M for the commit) | the row left the seat at this instant; commit->done = 191 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `9594624679da` at `a9fd428` == blob at HEAD for the wave255 file; ancestor exit 0 | M | the lander landed exactly what the push carried | equality against builder pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213034228eba195` = 1 line, measured this run); this brief relays no FIX for git29 or any cycle257 seat; gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`, line 110) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave255 payload lines 4-6 and READY stanza 370-373 spell this row `t_261213034228eba195`, matching the landed subject and branch | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->landed 973 s; landed->done 191 s; filed->done 1164 s (exact sum); READY->LANDED in (191, 1164) s (bracket: READY after filing E1, before the landed commit E6); naive brief reading 03:12:17Z->04:01:52Z = 2975 s REFUTED by E1/E4 | B + D + M | every exact leg is point-valued; the READY leg is honestly bracketed, width 973 s == filed->landed | the READY instant itself (NIC, E4) |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> landed commit (1->6) | 973 s (16m13s) | derived (D) -> committer (M) | measured, mixed clocks labelled |
| landed commit -> LANDED note (6->7) | 191 s | committer (M) -> hub note (B) | measured; sweep lag |
| filed -> LANDED (1->7) | 1164 s (19m24s) | derived -> hub note | measured; row age at land |
| READY -> LANDED (4->7) | **(191, 1164) s bracket** | hub note (NIC) -> hub note (B) | **not a point value this cycle (E4)** |
| LANDED -> probe 1 (7->refill) | 185 s | hub note -> hub probe (B) | zero-confirmation leg starts |
| probe 1 -> probe 2 | 153 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 172 s | hub (B) -> derived (D, 2026-12-13T04:10:22Z) | refill cadence |

Share arithmetic (D, recomputed this session, 2026-12-13): filed->landed
973 s is 83.6% of the 1164 s filed->done life and landed->done 191 s is
16.4%; 973 + 191 = 1164 exactly. Predecessor contrast (wave255 payload,
2026-12-13): READY->LANDED was a 1214 s point (946 s + 268 s) over a 3352 s
life — the same seat, one cycle earlier, had both READY clocks relayed;
this cycle the READY clock is misattributed instead (F1). The naive 2975 s
reading would overstate filed->done by 1811 s — exactly the
predecessor-READY-to-filing gap.

## Cycle257 position — allocated seats in done order (7 of 7 relayed)

Tier B done seconds from this brief's allocation lines; tier M landed
commits (`git log --all --grep=<row>`, exactly 1 per seat) with committer
clock in UTC; latencies are stdlib `datetime` arithmetic recomputed this
run (2026-12-13), never inherited. Brief READY seconds are shown as relayed
and flagged where the row-id decode refutes them as the row's own clock
(F1). git2/git8 are fill2 rows whose relayed READY seconds postdate their
filings and are plausible own clocks; their relayed READY shas
`c29195a63bf2` / `52a9e3d6b21d` do not resolve in this clone (exit 128),
so they are builder tips the lander rewrote, not landed commits.

| Pos (done order) | Seat | Brief-quoted SEEN+READY (B) | done (B) | Landed commit (M, UTC) | commit->done s |
|---|---|---|---|---|---|
| 1 | git2 [fill2] | 03:38:38 sha `c29195a63bf2` | 04:01:47 | `01ca175` 03:57:47 | 240 |
| 2 | git8 [fill2] | 03:39:18 sha `52a9e3d6b21d` | 04:01:50 | `d308184` 03:58:18 | 212 |
| 3 | git29 [fill23] | 03:12:17 † | 04:01:52 | `a9fd428` 03:58:41 | 191 |
| 4 | git16 [fill23] | — (none relayed) | 04:01:55 | `3eaa10b` 03:58:52 | 183 |
| 5 | git50 [fill23] | 03:10:49 † | 04:01:59 | `4957b95` 03:59:00 | 179 |
| 6 | git42 [fill23] | 03:11:57 † | 04:02:01 | `a8ec925` 03:59:15 | 166 |
| 7 | git17 [fill23] | 03:10:24 † | 04:02:04 | `1d13db1` 03:59:20 | 164 |

† Refuted as the row's own READY second: each fill23 row was filed
2026-12-13T03:42:21Z-03:42:44Z (D), after the quoted second, and each quoted
second is that seat's wave255-subject READY (e.g. git29:
`studies/git29-wave255-landing-1212.md:1`, 2026-12-13). git16's line relays
no READY second at all — the only honest fill23 allocation line this cycle.

Derived cohort numbers (all stdlib this run, 2026-12-13): landed-commit span
93 s (03:57:47Z-03:59:20Z, M); allocated-subset done span 17 s
(04:01:47Z-04:02:04Z, B) — the brief's sweep window 04:01:16Z-04:02:04Z
(48 s, B) is wider, so seats outside this allocation also flipped in the
sweep and are not priced here; subset span difference -76 s; commit->done
lags 164 s..240 s falling monotonically with done order; landed-commit
order == done order at all 7 positions (zero inversions on the M/B clocks).
git29 sits 3rd of 7 on both clocks, commit->done 191 s (16.4% of its life).

## Findings

**F1 — The brief-quoted READY second is refuted for 4 of 5 fill23 seats, and
the audited row's READY->LANDED is a bracket, not a point.** git29's quoted
03:12:17Z precedes its filing 03:42:28Z by 1811 s (E1/E4); the same holds for
git50 (03:10:49Z vs filed 03:42:44Z), git42 (03:11:57Z vs 03:42:37Z) and
git17 (03:10:24Z vs 03:42:21Z), and each quoted second is documented in-clone
as that seat's wave255-subject READY (2026-12-13). Only git16 relays no
second. A literal latency off the quoted stamp (2975 s for git29) would be
predecessor-READY -> this-done arithmetic dressed as this row's wait. The
honest price is the E11 bracket (191, 1164) s. The git2/git8 fill2 lines,
whose seconds postdate filing, show the form the fill23 lines should have
taken.

**F2 — The exact legs are short and lander-shaped.** Filed->landed 973 s +
landed->done 191 s = 1164 s filed->done, against the predecessor row's
3352 s life one cycle earlier (wave255, 2026-12-13). The wait does not sit
in a long pre-commit queue this cycle: the whole life is 19m24s and the
post-commit sweep lag is the smaller sub-leg (16.4%). Quoting the 191 s
landed leg as "the landing wait" would still understate READY->LANDED,
whose bracket runs to 1164 s (E11/F1) — both sub-legs need their own stamp.

**F3 — Cohort order is exact, spans collapse, no seat-speed reading.**
Commit span 93 s collapses to a 17 s allocated-subset done span (span
difference -76 s), commit order == done order 7/7, lags fall 240 s -> 164 s
in done order (F-table). git29's 191 s is the 3rd lag in a queue-shaped
sequence, not a speed: the same seat read 268 s in cycle255 (wave255,
2026-12-13) and 173 s in the wave251 cycle it audited — three lags, one
seat, queue position each time.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6); the payload READY stanza
names the right branch and defers its sha honestly (E5, lines 370-373 of
`studies/git29-wave255-landing-1212.md`, 2026-12-13); the gate's newest-READY
rule (`superleader/land_gate.py` `decide()`, line 110) means any FIX after
READY would have held the land, and this brief names no FIX for git29 (nor
for any cycle257 seat; each of the 7 shows exactly one landed commit, M).
Board FIX notes are not in this clone, so "first-try" is honest only as:
"1 landed commit, FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.**
Audited done (04:01:52Z, B) -> probe 1 (04:04:57Z, 185 s) -> probe 2
(04:07:30Z, 153 s later, identical OPEN=0) -> this row filed 04:10:22Z
(172 s after probe 2, 510 s after the audited done). The wave255 precedent
priced the same cadence at 230 s + 169 s + 198 s (2026-12-13); here
185 s + 153 s + 172 s. Scoped landed >=1204 (cycle257, B) is census state;
no transition into it is claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or a tight bracket, and refuse a
refuted stamp), **C2** replayability (a second reader derives the same
numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every allocation-line READY stamp against the row-id filing decode before quoting any latency: filed <= READY < done, else bracket it NIC. This cycle 4 of 5 fill23 lines fail the check and would price a 2975 s fiction for git29; the row's honest leg is (191, 1164) s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->LANDED at the landed commit and quote spans before latencies: git29 is 973 s filed->landed + 191 s landed->done (83.6%/16.4% of its 1164 s life), cohort commit span 93 s -> done span 17 s with order preserved 7/7, so lags are queue position, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the row's own SEEN+READY second and READY sha (post-filing) on every allocation line, as the git2/git8 fill2 lines do: this brief relays them for git2/git8 but a predecessor's second for 4 fill23 seats and none for git16, leaving the READY leg NIC (E4).** | 5 | 4 | 4 | 5 | **18** |
| 4 | **Bound a seat-zero with last-done stamp + two identical probes, never one read: 185 s to probe 1, 153 s probe gap, 172 s probe->refill here (F5).** | 5 | 4 | 5 | 5 | **19** |
| 5 (REJECTED) | **Quote the brief's quoted READY second literally as the row's READY->LANDED point (2975 s for git29).** Refuted by the row-id decode (E1/E4): the stamp precedes filing by 1811 s and belongs to the predecessor row. | 1 | 1 | 5 | 1 | **8** |

**Winner: rule 1 (20/20, tied with rule 2 on score, ranked first because it
gates rule 2) — DO THIS FIRST: check filed <= READY < done on every
allocation line before any latency is quoted, because this cycle the check
fails on 4 of 5 fill23 lines and the failure is silent — the quoted seconds
look like a tight READY cluster (03:10:24Z-03:12:17Z) until the decode says
every one of them predates its row.** Rule 2 lands with it: the exact legs
(973 s + 191 s) and the span collapse (93 s -> 17 s, order preserved) are
what make the bracket interpretable. Rule 3 is the upstream fix the brief
generator owes the next cycle. Rule 4 keeps the zero confirmed, not assumed
(F5). Rule 5 is rejected: its 2975 s is refuted arithmetic, off by exactly
the 1811 s predecessor gap.

## First executable builder step (rank 1, as its own row)

- Extend the rank-1 readout proposed at wave255
  (`studies/git29-wave255-landing-1212.md:279-296`, 2026-12-13) with a
  stamp-validity leg: `landing_leg_report(filed_at, ready_at, commit_at,
  done_at, ...)` returning `STAMP-INVALID` (with the filed->ready delta
  signed) whenever `ready_at < filed_at`, and otherwise the two sub-legs
  plus the span figures — verdict never a seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (filed
  2026-12-13T03:42:28Z, brief-quoted READY 2026-12-13T03:12:17Z, commit
  2026-12-13T03:58:41Z, done 2026-12-13T04:01:52Z) expecting `STAMP-INVALID`
  at -1811 s and the (191, 1164) s bracket (red: no such readout exists
  today); then the predecessor row's inputs (READY 2026-12-13T03:12:17Z,
  commit 2026-12-13T03:28:03Z, done 2026-12-13T03:32:31Z) expecting the
  946 s + 268 s point split (green).
- Falsifier: a hub instant for this row's own READY note (post-filing) would
  replace the bracket with a point split — the readout must accept that
  instant and price it, not defend the guess.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Done seconds, the sweep
  window, both probes and scoped landed >=1204 are quoted from the fill7e
  brief (2026-12-13); the hub is not readable from this worktree. A fresh
  live probe at study time would supersede the probe stamps here — none is
  claimed.
- **The brief's fill23 READY stamps are refuted as own-row clocks (F1).**
  Whether the generator copied each seat's wave255-subject second or this
  brief's parenthetical means something else is NIC; what is measured (D+M,
  2026-12-13) is only that the stamps predate filing. No latency in this
  file rests on them.
- **Own READY second, READY sha and builder tip are NIC** (E4/E5). The
  landed squash `a9fd428` is the only sha this audit can measure (M);
  git2/git8's relayed READY shas do not resolve in-clone (exit 128).
- **Cohort is the 7 allocated seats only.** The brief sweep window
  (04:01:16Z-04:02:04Z) is 31 s wider at the front than the allocated done
  span, so unallocated seats flipped too; no whole-sweep span or median is
  claimed here, and READY15 / BURST20x404 rows are cited at freeze tier B
  only.
- **First-try is as-recorded (F4).** A board FIX answered before landing
  would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); READY-adjacent
  and probe seconds are hub/brief (B); filing is a row-id decode (D). The
  191 s commit->done lag inherits any uniform skew between the git and hub
  clocks.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing commits, stamps and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py`: tool sources within 60
days, method sources within 2 years; proven arithmetic is flagged and not
counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill7e brief (row t_2612130410229683fc, cycle257): 7 allocations with done seconds (git29 done 04:01:52Z, quoted SEEN+READY 03:12:17Z [fill23]; git2/git8 with READY seconds + shas), sweep window 04:01:16Z-04:02:04Z, probes 04:04:57Z/04:07:30Z OPEN=0 identical, scoped landed >=1204 (cycle257), READY15 pending, BURST20x404 claimed | 2026-12-13 | tool (60d) | E2-E4/E7/E11; cohort table; F1, F5 |
| S2 | git replay this session at HEAD `aa0879d`: landed commit `a9fd428d9677` (author == committer 2026-12-12T22:58:41-05:00, 1 file +377), blob `9594624679da` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row; cohort commits 03:57:47Z-03:59:20Z in done order; git2/git8 READY shas exit 128 | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; cohort table; F1-F4 |
| S3 | method: predecessor payload — `studies/git29-wave255-landing-1212.md` (landed commit `a9fd428`, 2026-12-13): audited row filed 03:42:28Z, predecessor READY 03:12:17Z split 946 s + 268 s = 1214 s, READY stanza lines 370-373, tier/clock form reused here | 2026-12-13 | method (2y) | E1/E4/E5/E10/E11; F1-F5; form |
| S4 | method: wave251 payload — `studies/git29-wave251-landing-1212.md` (landed commit `38e8a5b`, 2026-12-13): READY->LANDED 396 s split 223 s + 173 s, the same seat's earlier-cycle contrast | 2026-12-13 | method (2y) | F2/F3 contrasts |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at line 110 (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-10): lands drain in a tight window after a queue wait, the sweep shape seen again at 04:01:16Z-04:02:04Z | 2026-12-10 | tool (60d) | F2/F3 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced against relayed seconds | 2026-12-10 | tool (60d) | F1/F2 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: wave256 landing-study form — `studies/git37-wave256-landing-1212.md` and `studies/git26-wave256-landing-1212.md` (2026-12-13): bounded READY legs where the second is NIC, freeze/stamp discipline reused here | 2026-12-13 | method (2y) | form; F1 context |

Dated tally: S1-S10 = 10 dated sources (proven `datetime` arithmetic for
every delta, span and share above is not counted), every tool source inside
the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave257-landing-1212.md` -> `55` (exit 0; >=5 required;
  checker sub-agent run this session, 2026-12-13).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave257-landing-1212.md` ->
  `studies/git29-wave257-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13`
  (exit 0, no STALE line; checker sub-agent run this session, 2026-12-13).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session,
  2026-12-13): legs 973/191/1164 s, shares 83.6%/16.4%, bracket
  (191, 1164) s, naive reading 2975 s, refutation gap 1811 s, cohort spans
  93/17/-76 s (subset), probe legs 185/153/172/510 s — all exact.
- Squash spot-check (measured this session, 2026-12-13): `a9fd428d9677` is
  an ancestor of HEAD; blob `9594624679da` identical at `a9fd428` and HEAD;
  exactly 1 commit in `--all` naming the audited row id; exactly 1 per
  allocated cohort row too.
- Scope: `git status --porcelain` shows this new studies file plus the
  pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/git29-wave255-landing-1212.md` Check section, 2026-12-13).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 157.62s (0:02:37)` (exit 0; checker sub-agent run this session,
  2026-12-13; this row adds no code).

## READY

READY: branch `burst/t_2612130410229683fc`; sha to be recorded on the row
note after the commit that adds this file alone (one file added;
pre-existing `opencode.json` harness edit left uncommitted and unstaged).
CHECK/freshness/suite outputs go on the row note with the READY, per
Done-when 3.

## FILES

- studies/git29-wave257-landing-1212.md (new; the only file this row adds).
