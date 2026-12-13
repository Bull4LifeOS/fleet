# git34 wave259b landing 1212: auditing my own fill22b row t_261213035718eff021 (the wave256 study) — SEEN+READY 04:13:05Z, landed commit `eb9bf0c` 04:41:26Z, done 04:47:18Z — READY->done 2053 s as a point (1701 s READY->landed + 352 s landed->done), position 6 of 9 timed in both READY and done order (6 of 10 by done overall), span difference -187 s with done order exactly READY order on all 9 timed seats, filed->done 3000 s with 31.6% pre-READY, 1 landed commit naming the row in this clone and its builder object absent, no FIX in evidence

Study date: 2026-12-13
Seat: git34 · Audited row: t_261213035718eff021 (SL-GOAL fill22b study row,
cycle256 replacement; its payload is `studies/git34-wave256-landing-1212.md`) ·
This (fill10b) row: t_261213045504a2b092
Slug: `git34-wave259b-landing-1212.md` · File: `studies/git34-wave259b-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave256-landing-1212.md`
(landed commit `eb9bf0c87a14f967e13a916fc40b4c20efd3fccd`, 1 file +363 -0)

## Stand-down (Done-when 0, measured 2026-12-13T05:04:17Z this run)

`test -e studies/git34-wave259b-landing-1212.md` -> exit 1 (ABSENT before this
row's first write); `ls studies/*wave259*` -> no files;
`git log --all --oneline -- studies/git34-wave259b-landing-1212.md | wc -l` -> 0.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill10b brief (cycle259 replacements); the
  burst_lander landed git rows (brief headline done_at window
  04:46:41Z-04:47:36Z on 2026-12-13, and the 10 allocation lines below span
  exactly 04:46:41Z-04:47:36Z — headline and allocations agree this wave, see
  F4), leader probes 2026-12-13T04:50:16Z and 2026-12-13T04:52:22Z identical
  zero-set, OPEN=0 each; scoped landed >=1239 (cycle259). This worktree branch
  is `burst/t_261213045504a2b092` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`.
- Repo freeze (tier M): HEAD `aa0879d` (above, the git37 wave256 landed commit);
  the audited landed commit `eb9bf0c` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run); the payload-claimed
  builder commit `94bdb5b8` is NOT in this clone (`git show` -> bad object,
  ancestor exit 128) — see E5, never smoothed into a measured leg.
- Wall-clock freeze (tier M): 2026-12-13T05:04:17Z (`date -u`, read this
  session before the first edit to this file). The slug keeps the fleet day
  `1212`; every clock below is stated in UTC with its date, never smoothed
  into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this
run; hub note instants are not in this clone — the board dir `.superleader/`
is gitignored and `notes_of` drops `at`, `burst/supervisor.py:102-105`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/`
holds only `study_freshness_check.py`), so this 5-part note ships inside the
row's only file, as in `studies/git34-wave256-landing-1212.md:48-50`.

- ASKS: audit my own just-landed fill22b row t_261213035718eff021 (brief:
  SEEN+READY 04:13:05Z, done 04:47:18Z; its payload is the wave256 study): its
  note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, its place in the wave259b drain, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave249 payload -> wave252 payload
  -> wave256 payload -> this file) and the span-difference method instead of
  rebuilding them. What is new here: (a) done order again equals READY order
  exactly (9 of 9 timed, 0 inversions) and the -187 s span difference
  (238 s -> 51 s) is again cohort compression, with git34 carrying the exact
  median lag (2053 s of 1903-2090 s) by position 6 of 9 in both orders;
  (b) the evidence form regressed against the wave256 audit — the brief relays
  a sha for 0 of 10 seats (was 1 of 22) and this clone holds no builder object
  for the audited row (payload-claimed `94bdb5b8` is a bad object here), where
  last wave the builder commit survived in-clone blob-equal to the landed
  commit, so E4/E5 here rest on payload self-report (tier P), not git objects;
  (c) the pre-READY share falls again to 31.6% (947 s of 3000 s) from 42.4%,
  but this time the wait leg genuinely shrank (1455 s -> 947 s) while
  READY->done grew slightly (1980 s -> 2053 s) — the opposite composition from
  last wave, when both legs grew; (d) the brief headline window agrees with
  its allocation lines to the second this wave (no 2 s gap as in wave256);
  (e) the builder->READY sub-leg (83 s last wave) is unmeasurable here (NIC).
- DATA: (a) brief clocks (B): audited row SEEN+READY 04:13:05Z (no sha on the
  git34 line), done 04:47:18Z; 10 allocations, 9 with READY seconds, 0 with a
  sha (git37 SEEN-only at 04:29:14Z, READY per notes); headline window
  04:46:41Z-04:47:36Z equals the allocation span; probes 04:50:16Z/04:52:22Z
  OPEN=0; scoped landed >=1239 cycle259; (b) measured in this clone (M):
  landed commit `eb9bf0c87a14` (parent `281a96dddd6d`, author == committer
  landing bot, 2026-12-12T23:41:26-05:00 = 2026-12-13T04:41:26Z, 1 file
  +363), blob `e5dcc4f4a0a0` == blob at HEAD for the wave256 file, landed
  ancestor exit 0, builder object `94bdb5b8` bad object (exit 128), exactly
  1 `--all` commit names the row (the landed commit); (c) code form:
  `burst/supervisor.py:532` sha from `git rev-parse HEAD`, `:537-538`
  SEEN-then-READY writers, `superleader/land_gate.py:110` `decide()` with
  the FIX hold at `:137`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave259b table for the 9 timed seats plus the 1 untimed seat
  named (READY span, done span, span difference, order, lag band); (4) chain
  decomposition (filed / READY / landed / done, shares named, builder leg
  NIC); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave259b table (9 timed seats, spans 238 s -> 51 s = -187 s, exact READY
  order, lags 1903-2090 s), chain legs point-valued where clocks exist
  (947 s / 1701 s / 352 s; READY->done 2053 s; filed->done 3000 s) with the
  builder leg named NIC, untimed seat and 0-of-10 sha denominator named,
  FIX verdict bounded, >=5 dated sources in-threshold, ranked conclusion
  (first = do first), only this studies file added, CHECK/freshness/suite
  measured below.

## Question

My fill22b row t_261213035718eff021 (the wave256 study payload) reached
SEEN+READY at 04:13:05Z and flipped done at 04:47:18Z in the cycle259 sweep
landing. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 10-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 2053 s (34m13s) as a *point value*
(the brief relays the fused SEEN+READY second), split 1701 s READY->landed
(82.9%) + 352 s landed->done; 31.6% of filed->done (947 s of 3000 s) is
pre-READY wait whose claim/work split is NIC. This wave again needs no
outlier split: the 9 timed READY seconds spread over 238 s collapse into a
51 s done window (span difference -187 s) and flips run in exact READY order
at 9 of 9 positions, so every timed lag falls from 2090 s to 1903 s by
position — git34, 6th READY and 6th done of the timed seats, carries the
exact median lag 2053 s by position, not by speed. One seat is untimed
(git37 relays a SEEN second only, READY per notes), no allocation line relays
a sha (0 of 10), and the builder object this row's payload names (`94bdb5b8`)
is absent from this clone, so the builder leg is NIC where the wave256 audit
measured 83 s. There is no FIX round in evidence: exactly one landed commit
names this row in this clone and the brief relays no FIX for any seat.

## Evidence table — audited row t_261213035718eff021

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:18Z (row-id digits `261213035718`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone (board not in clone, `.superleader/` gitignored) and no second relayed for git34 in this brief; `notes_of` drops `at` (`burst/supervisor.py:102-105`) | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second inside the 947 s pre-READY leg |
| E3 | SEEN pytest line | form only: the supervisor takes the sha from `git rev-parse HEAD`, pushes, then writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` and READY in the next statement (`burst/supervisor.py:532`, `:537-538`); the brief relays "SEEN+READY 04:13:05Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, so a fused second makes READY->done a point value | the pytest tail, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T04:13:05Z (B); no sha relayed for git34 in this brief (no allocation line in this wave relays a sha, 0 of 10); the landed payload names the builder sha `94bdb5b87f83997ce7ee77071456e5130bb690bc` in its READY stanza (`studies/git34-wave256-landing-1212.md:348-356`) | B (at) + P (sha as quoted by the landed payload) + NIC (hub note text, builder object) | the row was READY at a named second; the payload's own READY stanza is the only in-clone carrier of its builder sha | that the hub READY note named `94bdb5b8` (the note itself is not in this clone, and the object is absent, E5) |
| E5 | Builder commits | payload-claimed (`studies/git34-wave256-landing-1212.md:348-356`, tier P): first commit `94bdb5b8` added the file alone, a second commit restated it with measured CHECK outputs; measured in this clone (M): object `94bdb5b8` absent (`git show` bad object, ancestor exit 128), 0 builder commits naming the row in `--all` (the 1 matching commit is the landed commit, E6) | P + M (absence) | the clone cannot verify any builder commit, parent, clock or count for this row — the builder->READY sub-leg measured at 83 s in the wave256 audit is NIC here | the builder commit count, its clock, or a builder->READY gap; any pre-commit work seconds (E2) |
| E6 | Landed commit | `eb9bf0c87a14f967e13a916fc40b4c20efd3fccd`, parent `281a96dddd6d2902a144c8eee84264edbd3f3108`, author == committer landing bot, both 2026-12-12T23:41:26-05:00 = 2026-12-13T04:41:26Z, 1 file +363 -0 (`studies/git34-wave256-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head as pushed (lander-replayed onto a different parent) |
| E7 | LANDED note / done_at | landed commit `eb9bf0c`, done_at 2026-12-13T04:47:18Z; no LANDED-note second relayed beyond `done_at` | B (done_at) + M (sha) | the row left the seat at this instant; landed->done = 352 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `e5dcc4f4a0a07bf634dd1f5dedcf3f1fc86bb316` at landed `eb9bf0c` == blob at HEAD for the wave256 file; landed ancestor of HEAD exit 0; builder-object comparison impossible (E5) | M | the landed bytes survive intact at HEAD, and the +363 count in the landed commit matches the payload's own file length | equality against the builder's committed bytes (NIC, E5) — last wave this leg was blob-proven at builder == landed == HEAD |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=261213035718eff021` = 1 line: the landed commit); the payload reports 2 builder commits (tier P, E5) and no FIX; this brief relays no FIX for git34 and itemises no FIX-round contrast chain for any of the 10 seats; the gate holds on FIX-after-READY (`superleader/land_gate.py:137`) | M + P + B | a bounded negative for a FIX round after READY in every relayed carrier, and a landed payload reporting a clean two-commit build | a hub FIX note with no git trace; builder-commit first-try in the git-object form the wave256 audit had |
| E10 | Payload row-id spelling | wave256 payload lines 6, 26, 310 and 348 all spell this row `t_261213035718eff021`, matching the landed commit subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 947 s (15m47s); READY->landed 1701 s (28m21s); landed->done 352 s (5m52s); READY->done 2053 s (34m13s); filed->done 3000 s (50m00s); builder->READY NIC (E5) | B + D + M | every priced leg with a clock is a point value; pre-READY share 31.6%, READY->landed share of READY->done 82.9% | the split of filed->READY into claim/mirror/pulse/work (NIC, E2) or any builder-clock leg (NIC, E5) |
| E12 | Refill leg (this fill10b row) | done 04:47:18Z -> probe 1 04:50:16Z (178 s, OPEN=0) -> probe 2 04:52:22Z (304 s after done, 126 s after probe 1) -> this row filed 2026-12-13T04:55:04Z (D, digits `261213045504`) = 466 s after done, 162 s after probe 2 | B + D | the fill10b wave (10 seats) was filed 162 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave259b allocated seats (10 allocated, 9 timed, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines;
latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. The 9 timed seats are tabulated below in done order; done order
equals READY order at all 9 positions (0 inversions). One seat is untimed
and excluded from every timed span: git37 (done 04:47:36Z, last of the 10;
SEEN 04:29:14Z relayed with "READY per notes" but no READY second — its
READY->done is at most the 1102 s SEEN->done bound, never a point value).
The timed denominator is 9 of 10, stated wherever a timed number is used.
This is the allocated zeroed set in the brief, not a claimed complete wave
census. No allocation line relays a sha (0 of 10).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git43 | 04:11:51 | 04:46:41 | 2090 |
| 2 | git30 | 04:12:25 | 04:46:59 | 2074 |
| 3 | git23 | 04:12:47 | 04:47:08 | 2061 |
| 4 | git28 | 04:12:50 | 04:47:12 | 2062 |
| 5 | git48 | 04:13:04 | 04:47:15 | 2051 |
| 6 | git34 | 04:13:05 | 04:47:18 | 2053 |
| 7 | git25 | 04:13:28 | 04:47:21 | 2033 |
| 8 | git24 | 04:14:44 | 04:47:25 | 1961 |
| 9 | git26 | 04:15:49 | 04:47:32 | 1903 |

Untimed seat (done order within the 10): git37 done 04:47:36Z is last of 10.
It carries no READY->done lag anywhere in this file.

Derived wave numbers (all stdlib, this run): timed READY span **238 s**
(04:11:51Z git43 -> 04:15:49Z git26), timed done span **51 s**
(04:46:41Z-04:47:32Z), span difference **-187 s**; the all-10 done span is
55 s (to git37 at 04:47:36Z) and equals the brief headline window exactly.
Median timed lag 2053 s (git34 itself), mean 2032.0 s, lag range
1903-2090 s — exactly 187 s wide, the span difference itself, because the
first READY is the first done and the last READY is the last done. Lags in
done order fall with only two micro-bumps (+1 s at git28, whose READY trails
git23 by 3 s while its done trails by 4 s; +2 s at git34, whose READY trails
git48 by 1 s while its done trails by 3 s), each where a local done gap beats
the local READY gap. No READY gap exceeds 76 s (git25 -> git24) and none is a
carryover gap: unlike wave252 (-3669 s headline, git43 contributing 3418 s)
this wave has no outlier to split out — the cohort form and the timed form
are the same 9 seats. git34's 2053 s is position 6 of 9 in both READY and
done order, and 6 of 10 by done overall (git37's untimed flip is last). The
mean inter-done gap on the timed seats is 51/8 = 6.4 s.

## Findings

**F1 — READY->done is a point value here, and 82.9% of it sits before the
landed commit.** READY second (04:13:05Z, B), landed clock (04:41:26Z, M)
and done second (04:47:18Z, B) are all relayed or measured, so READY->done =
2053 s = READY->landed 1701 s (82.9%) + landed->done 352 s (17.1%), closing
exactly. Quoting the 352 s landed leg as "the landing wait" would understate
the leg 5.8x. The builder->READY sub-leg the wave256 audit could see (83 s,
`burst/supervisor.py:532-538` push + pytest + SEEN/READY form) is NIC here
(E5): the one sub-leg inside READY's start that git clocks saw last wave is
invisible this wave.

**F2 — No outlier this wave again: the -187 s span difference is cohort
compression, and git34's lag is position arithmetic.** With 0 inversions in
9 timed seats, ranking timed seats by READY->done ranks them by READY time
reversed: the lag fall 2090 s -> 1903 s is the READY span (238 s) minus the
done span (51 s), identically. git34 (READY 6th, done 6th of the timed
seats, median lag) sits at 2053 s because five seats READY'd before it into
a drain that flipped in READY order starting 04:46:41Z. Any per-seat speed
reading inside this wave is noise under its own arithmetic — the spread to
explain is the 187 s band, and the band is the span difference.

**F3 — The priced leg fell to 31.6% pre-READY, and this time both readings
of the legs agree the wait shrank.** Filed->READY is 947 s of the 3000 s
filing->done (E11), against 42.4% in the wave256 audit of this seat
(1455 s of 3435 s) and 63.9% in the two audits before it (both as recorded
in the wave256 payload at `studies/git34-wave256-landing-1212.md:219-229`).
Against that wave256 audit the legs moved oppositely: pre-READY shrank
1455 s -> 947 s (-508 s) while READY->done grew 1980 s -> 2053 s (+73 s).
Last wave the share fell while *both* legs grew, so the share alone
misread; this wave the share fall is mostly a genuine wait shrink. Quoting
either the share or one leg alone still hides the other leg — report both
legs in seconds beside any share. The split *inside* filed->READY (claim /
BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC (E2).

**F4 — The denominator and sha relay regressed (9 of 10 timed, 0 of 10
shas), while the headline window now agrees with its allocations.** git37
relays a done second and a SEEN second (04:29:14Z) with READY "per notes" —
a bound (READY->done <= 1102 s), not a lag; the same seat was the SEEN-only
seat in wave256 too. No allocation line relays a sha for any seat, where
wave256 relayed 1 of 22 (git39). And the brief headline window
(04:46:41Z-04:47:36Z, 55 s) opens and closes exactly on its earliest and
latest allocation lines (git43, git37): the timed done span quoted here
(51 s) and the all-10 span (55 s) both recompute from the allocations, and
a reader recomputing from the headline alone gets the all-10 span, never a
span no allocation supports. Name the denominator and the window source,
or the arithmetic carries the first defect silently.

**F5 — First-try in the bounded sense, in a weaker evidence form than last
wave: 1 landed commit in-clone, builder commits payload-reported only.**
Exactly one `--all` commit names this row (E9) and it is the landed commit;
the two builder commits exist in this clone only as the landed payload's own
READY stanza (E5, tier P), with the named builder object absent. The gate's
newest-READY rule means the landed READY is the 04:13:05Z one with SEEN
fused before it and no FIX after it in any relayed evidence
(`superleader/land_gate.py:110`, `:137`). Honest grade: "landed commits in
clone: 1, builder commits: payload-reported 2 (objects NIC), FIX rounds:
none in evidence; pre-READY interior NIC" — weaker than wave256's
blob-proven builder leg, never bare "first-try".

**F6 — Payload spelling is clean; the gate still cannot see it (E10).** The
wave256 payload spells `t_261213035718eff021` at its header (line 6), branch
freeze (line 26), source table (line 310) and READY stanza (line 348),
matching the landed commit subject. The gate reads hub notes, never payload
text (`superleader/land_gate.py:110` `decide()`), so this cleanliness remains
seat discipline, not a checked invariant. One grep of payload header against
branch name before READY closes it — the same habit graded in F6 of the
wave256 audit, still the cheapest hygiene in this table.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (04:50:16Z, 178 s after git34's done;
04:52:22Z, 304 s after done). This fill10b row was filed 162 s after the
second probe (466 s after git34's done). The batch-plus-two-probes shape is
the same recovery unit graded in wave238, wave241, wave247, wave251, wave252
and wave256: land the wave, confirm with two probes, refill in one ordered
batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability
(a second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets/NIC
where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference with its denominator before any wave259b lag comparison: timed -187 s on 9 of 10 seats (51 s - 238 s, flips in exact READY order, lags 1903-2090 s) and the all-10 done span 55 s — so git34's 2053 s (6th READY, 6th done, the median) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief, and keep the builder object reachable from the landed clone: this wave relays a sha for 0 of 10 seats and the audited row's builder object is absent here, so its builder leg is NIC where wave256 proved it blob-equal — a brief-format and fetch change, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report both legs in seconds beside any share: pre-READY fell to 31.6% (947 s of 3000 s) from 42.4% while the legs moved oppositely (1455 s -> 947 s and 1980 s -> 2053 s) — a share quoted alone cannot say whether the wait shrank or the landing leg grew.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Stamp READY->landed and landed->done as separate legs: 1701 s vs 352 s here (82.9% / 17.1% of READY->done), so the 352 s flip leg is never quoted as the whole landing wait.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row in clone, builder commits with their evidence tier named, "FIX rounds: none in evidence", interior NIC — and grep the payload header against the branch name before READY (clean here at 4 sites; the gate reads hub notes, never payload text).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -187 s timed span
difference with the 9-of-10 denominator (all-10 done span 55 s, untimed
git37 named) before any wave259b lag, because at an exact READY-order flip
the 2090 s -> 1903 s lag fall is arithmetic, and git34's 2053 s means
nothing until that is said.** Rule 2 lands next and is this wave's new
finding: with 0 of 10 shas relayed and the audited builder object absent
from the landed clone, the chain's middle leg rests on payload self-report
(tier P) — the only leg of the twelve that regressed against wave256.
Rule 3 keeps the wait visible beside the landing headline — in seconds,
because this wave's share fall and last wave's share fall have opposite
leg compositions. Rule 4 stops the 352 s landed leg understating a 2053 s
READY->done by 5.8x. Rule 5 is the cheapest hygiene in the table (one grep
before READY, five waves proven on this seat's payloads).

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill10b brief (row t_261213045504a2b092, cycle259): audited row SEEN+READY 04:13:05Z, done 04:47:18Z (no sha relayed for git34; no sha relayed for any seat), 10 allocations (9 READY seconds, git37 SEEN-only), headline window 04:46:41Z-04:47:36Z, probes 04:50:16Z/04:52:22Z OPEN=0, scoped landed >=1239 (cycle259) | 2026-12-13 | row `t_261213045504a2b092` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F3, F4, F7; wave table |
| S2 | git replay this session at HEAD `aa0879d`: landed `eb9bf0c87a14` (parent `281a96dddd6d`, both stamps 2026-12-12T23:41:26-05:00 = 2026-12-13T04:41:26Z, 1 file +363), blob `e5dcc4f4a0a0` identical at landed and HEAD, landed ancestor exit 0, builder object `94bdb5b8` bad object (ancestor exit 128), exactly 1 `--all` commit names the audited row | 2026-12-13 | `git show`/`git log --all` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1, F5 |
| S3 | method + payload: the audited row's own landed payload — `studies/git34-wave256-landing-1212.md` (landed commit `eb9bf0c`, study date 2026-12-13): header line 6, branch freeze line 26, READY stanza lines 348-356 naming builder sha `94bdb5b8`, its F3 leg history (63.9% / 42.4% shares) quoted in F3 | 2026-12-13 | `studies/git34-wave256-landing-1212.md` lines 6, 26, 348 | Method, within 2 y | E4/E5/E10; F3, F6; form |
| S4 | method + predecessor payload: `studies/git34-wave252-landing-1212.md` (landed commit `6cdef9b`, 2026-12-13T03:46:37Z): the payload the wave256 row audited, with the bounded first-try form reused here | 2026-12-13 | `studies/git34-wave252-landing-1212.md` (commit `6cdef9b`) | Method, within 2 y | E11 chain; F5 |
| S5 | method + predecessor payload: `studies/git34-wave249-landing-1212.md` (landed commit `fead2d08`, 2026-12-12): this seat's chain two points back, 63.9% pre-READY share form | 2026-12-12 | `studies/git34-wave249-landing-1212.md` (commit `fead2d08`) | Method, within 2 y | F3 contrast; chain form |
| S6 | method: carryover-split audit — `studies/git17-wave255-landing-1212.md` (landed commit `1d13db1`, study date 2026-12-13): the outlier-split span method (-66 s cohort / -2653 s full-timed) that this wave's no-outlier reading contrasts against | 2026-12-13 | `studies/git17-wave255-landing-1212.md` | Method, within 2 y | F2; wave table denominators |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, `notes_of` drops `at` `:102-105`, `STALL_S = 7*60` `:36` | 2026-12-12 | `burst/supervisor.py:36,102-105,532,537-538` | Tool/data, within 60 d | E2/E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at `:137`, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110,137` (commit `2bc5454`) | Tool/data, within 60 d | E9; F5, F6 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F1 band; two-leg form |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the
>=5 (S11 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave259b-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave259b-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T05:04:17Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave259b-landing-1212.md`
  -> `29` on the committed file (>=5, Done-when 1; restated after this
  section was filled).
- `python3 tools/study_freshness_check.py studies/git34-wave259b-landing-1212.md`
  -> `studies/git34-wave259b-landing-1212.md: dated=26 oldest=2026-12-09 reference=2026-12-13`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 167.29s (0:02:47)`, exit 0.

## READY

READY: branch `burst/t_261213045504a2b092`; sha
`030bf2775e7a4e46e622f95e56de1e0f7933265c` — the commit that first added this
file alone (one file added; pre-existing `opencode.json` harness edit left
uncommitted and unstaged). CHECK output: brief CHECK **29** (>= 5 required);
freshness exit 0, dated=26, no STALE line; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0) — full text
in the CHECK output section above, per Done-when 3. This second commit
restates that sha with the measured outputs. Audited row's landed commit
`eb9bf0c87a14f967e13a916fc40b4c20efd3fccd` (git-measured, blob-equal to HEAD);
its payload-claimed builder commit `94bdb5b8` is absent from this clone (E5).

## FILES

- studies/git34-wave259b-landing-1212.md (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git status --porcelain` measured 2026-12-13:
  ` M opencode.json`), left uncommitted and never staged.
