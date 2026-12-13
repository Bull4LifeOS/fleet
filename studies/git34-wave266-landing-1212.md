# git34 wave266 landing 1212: auditing my own fill10b row t_261213045504a2b092 (the wave259b study) — SEEN+READY 05:15:02Z sha `36a103796c1d` (brief-relayed, object absent), landed commit `15ca4a8` 05:57:19Z, done 06:05:47Z — READY->done 3045 s as a point (2537 s READY->landed + 508 s landed->done), position 1 of 16 core in both READY and done order (core span difference -76 s, exact READY order on all 16), filed->done 4243 s with 28.2% pre-READY, timed-18 span difference -9988 s is an outlier artefact (git10/git18 split out), 1 landed commit naming the row in this clone, both builder shas absent as objects, no FIX in evidence

Study date: 2026-12-13
Seat: git34 · Audited row: t_261213045504a2b092 (SL-GOAL fill10b study row,
cycle259 replacement; its payload is `studies/git34-wave259b-landing-1212.md`) ·
This (fill20c) row: t_261213061408ef4e01
Slug: `git34-wave266-landing-1212.md` · File: `studies/git34-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave259b-landing-1212.md`
(landed commit `15ca4a8856f1a3bf0936403af1dd7e495e831bd7`, 1 file +360 -0)

## Stand-down (Done-when 0, measured 2026-12-13T06:19:54Z this run)

`test -e studies/git34-wave266-landing-1212.md` -> exit 1 (ABSENT before this
row's first write); `ls studies/*wave266*` -> no files in this clone;
`git log --all --oneline -- studies/git34-wave266-landing-1212.md | wc -l` -> 0.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); the
  burst_lander landed git rows (brief headline done_at window
  06:05:43Z-06:07:10Z on 2026-12-13, and the 20 allocation lines below span
  exactly 06:05:43Z-06:07:10Z — headline and allocations agree this wave),
  leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z identical
  zero-set, OPEN=0 each; scoped landed >=1289 (cycle266). This worktree branch
  is `burst/t_261213061408ef4e01` at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`.
- Repo freeze (tier M): HEAD `0a7a21b` (above); the audited landed commit
  `15ca4a8` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run); the brief-relayed builder sha `36a103796c1d` and the
  payload-named builder sha `030bf2775e7a` are both NOT in this clone
  (`git cat-file -t` -> fatal bad object) — see E4/E5, never smoothed into a
  measured leg.
- Wall-clock freeze (tier M): 2026-12-13T06:19:54Z (`date -u`, read this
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
row's only file, as in `studies/git34-wave259b-landing-1212.md:47-51`.

- ASKS: audit my own just-landed fill10b row t_261213045504a2b092 (brief:
  SEEN+READY 05:15:02Z sha `36a103796c1d`, done 06:05:47Z; its payload is the
  wave259b study): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED
  latency, first-try or FIX-rounds, its place in the wave266 drain, then >=5
  dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave249 -> wave252 -> wave256 ->
  wave259b payload -> this file) and the span-difference method instead of
  rebuilding them. What is new here: (a) the core16 again flips in exact
  READY order (16 of 16, span difference -76 s: 148 s -> 72 s) and git34 is
  position 1 in both orders carrying the maximum core lag 3045 s by position,
  not speed; (b) the two split-out seats are the story the timed-18 span
  hides: git18 READY'd at 05:58:28Z for a 435 s lag (a late cohort of one)
  and git10's relayed READY second (03:10:44Z) predates its own row-id filing
  decode (03:42:11Z) by 1887 s, so its relayed 10527 s lag cannot be a
  same-row lag — the timed-18 span difference (-9988 s) is an artefact of
  mixing three cohorts; (c) shas relayed improve to 4 of 20 (was 0 of 10),
  yet both builder shas for this row (brief `36a103796c1d`, payload
  `030bf2775e7a`) are absent as objects in the landed clone, so the builder
  leg stays NIC for the second wave running; (d) the pre-READY share falls
  again to 28.2% (1198 s of 4243 s) from 31.6%, but this time *both* legs grew
  (filed->READY 947 s -> 1198 s, READY->done 2053 s -> 3045 s) — the share
  alone misreads again; (e) the landed commit clock is now measurable in
  this clone (05:57:19Z) and splits READY->done 2537 s + 508 s.
- DATA: (a) brief clocks (B): audited row SEEN+READY 05:15:02Z sha
  `36a103796c1d`, done 06:05:47Z; 20 allocations, 18 with READY seconds
  (git4/git5 done-only), 4 with a sha (git10, git34, git37, git48); headline
  window 06:05:43Z-06:07:10Z equals the allocation span; probes
  06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289 cycle266; (b) measured in
  this clone (M): landed commit `15ca4a8856f1` (parent `e9d15123febd`, author
  == committer landing bot, 2026-12-13T00:57:19-05:00 = 2026-12-13T05:57:19Z,
  1 file +360), blob `3769900ff16a` == blob at HEAD for the wave259b file,
  landed ancestor exit 0, brief sha `36a103796c1d` and payload sha
  `030bf2775e7a` both bad objects, exactly 1 `--all` commit names the row
  (the landed commit); (c) code form: `burst/supervisor.py:532` sha from
  `git rev-parse HEAD`, `:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110` `decide()` with the FIX hold at `:137`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave266 table for all 20 seats with the cohort split named (core
  16 timed, git18 late, git10 anomalous, git4/git5 untimed); (4) chain
  decomposition (filed / READY / landed / done, shares named, builder leg
  NIC); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave266 table (20 allocated: 16 core timed, 1 late, 1 anomalous, 2 untimed;
  core spans 148 s -> 72 s = -76 s, exact READY order, core lags 2969-3045 s),
  chain legs point-valued where clocks exist (1198 s / 2537 s / 508 s;
  READY->done 3045 s; filed->done 4243 s) with the builder leg named NIC,
  sha denominator 4 of 20 named, FIX verdict bounded, >=5 dated sources
  in-threshold, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill10b row t_261213045504a2b092 (the wave259b study payload) reached
SEEN+READY at 05:15:02Z and flipped done at 06:05:47Z in the cycle266 sweep
landing. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 20-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 3045 s (50m45s) as a *point value*
(the brief relays the fused SEEN+READY second), split 2537 s READY->landed
(83.3%) + 508 s landed->done; 28.2% of filed->done (1198 s of 4243 s) is
pre-READY wait whose claim/work split is NIC. The wave266 drain needs its
cohort split said before any lag is quoted: the 16-seat core that READY'd
05:15:02Z-05:17:30Z flips in exact READY order into a 72 s done window
(span difference -76 s), and git34 — 1st READY, 1st done of the core —
carries the maximum core lag 3045 s by position, not by speed. Outside the
core, git18 READY'd late (05:58:28Z, lag 435 s), git10's relayed READY second
predates its filing decode, and git4/git5 relay done seconds only. Both
builder shas for this row are absent as objects in this clone, so the builder
leg is NIC, as it was in the wave259b audit. There is no FIX round in
evidence: exactly one landed commit names this row in this clone and the
brief relays no FIX for any seat.

## Evidence table — audited row t_261213045504a2b092

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:55:04Z (row-id digits `261213045504`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone (board not in clone, `.superleader/` gitignored) and no second relayed for git34 in this brief; `notes_of` drops `at` (`burst/supervisor.py:102-105`) | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second inside the 1198 s pre-READY leg |
| E3 | SEEN pytest line | form only: the supervisor takes the sha from `git rev-parse HEAD`, pushes, then writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` and READY in the next statement (`burst/supervisor.py:532`, `:537-538`); the brief relays "SEEN+READY 05:15:02Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, so a fused second makes READY->done a point value | the pytest tail, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T05:15:02Z, sha `36a103796c1d` (first 12 chars as relayed) (B); the landed payload names a different builder sha `030bf2775e7a4e46e622f95e56de1e0f7933265c` as the commit that first added its file (`studies/git34-wave259b-landing-1212.md:344-351`) | B (at + brief sha) + P (payload sha) + NIC (hub note text, both objects) | the row was READY at a named second with a named sha; the two shas differ, consistent with the payload reporting its first-add commit while the hub READY names the later HEAD (the payload's second commit restates it, `:350-351`) — inference, not measurement | that either sha's object exists here (both are bad objects in this clone, E5), or which commit the hub READY note actually named |
| E5 | Builder commits | payload-claimed (`studies/git34-wave259b-landing-1212.md:344-353`, tier P): first commit `030bf2775e7a` added the file alone, a second commit restated it with measured CHECK outputs; measured in this clone (M): both `030bf2775e7a` and brief sha `36a103796c1d` absent (`git cat-file -t` fatal bad object), 0 builder commits naming the row in `--all` (the 1 matching commit is the landed commit, E6) | P + M (absence) | the clone cannot verify any builder commit, parent, clock or count for this row — the builder->READY sub-leg is NIC, as in the wave259b audit where the payload sha `94bdb5b8` was likewise absent | the builder commit count, its clock, or a builder->READY gap; any pre-commit work seconds (E2) |
| E6 | Landed commit | `15ca4a8856f1a3bf0936403af1dd7e495e831bd7`, parent `e9d15123febd039eb83b47cf27073be4a63cd60f`, author == committer landing bot, both 2026-12-13T00:57:19-05:00 = 2026-12-13T05:57:19Z, 1 file +360 -0 (`studies/git34-wave259b-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head as pushed (lander-replayed onto a different parent) |
| E7 | LANDED note / done_at | landed commit `15ca4a8`, done_at 2026-12-13T06:05:47Z; no LANDED-note second relayed beyond `done_at` | B (done_at) + M (sha) | the row left the seat at this instant; landed->done = 508 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `3769900ff16a0dc2fe6e4447841235dd891cd6b3` at landed `15ca4a8` == blob at HEAD for the wave259b file; landed ancestor of HEAD exit 0; builder-object comparison impossible (E5) | M | the landed bytes survive intact at HEAD, and the +360 count in the landed commit matches the payload's own file length | equality against the builder's committed bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=261213045504a2b092` = 1 line: the landed commit); the payload reports 2 builder commits (tier P, E5) and no FIX; this brief relays no FIX for git34 and itemises no FIX-round contrast chain for any of the 20 seats; the gate holds on FIX-after-READY (`superleader/land_gate.py:137`) | M + P + B | a bounded negative for a FIX round after READY in every relayed carrier, and a landed payload reporting a clean two-commit build | a hub FIX note with no git trace; builder-commit first-try in the git-object form |
| E10 | Payload row-id spelling | wave259b payload lines 6, 26, 305 and 344 all spell this row `t_261213045504a2b092`, matching the landed commit subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 1198 s (19m58s); READY->landed 2537 s (42m17s); landed->done 508 s (8m28s); READY->done 3045 s (50m45s); filed->done 4243 s (70m43s); builder->READY NIC (E5) | B + D + M | every priced leg with a clock is a point value; pre-READY share 28.2%, READY->landed share of READY->done 83.3% | the split of filed->READY into claim/mirror/pulse/work (NIC, E2) or any builder-clock leg (NIC, E5) |
| E12 | Refill leg (this fill20c row) | done 06:05:47Z -> probe 1 06:08:09Z (142 s, OPEN=0) -> probe 2 06:11:06Z (319 s after done, 177 s after probe 1) -> this row filed 2026-12-13T06:14:08Z (D, digits `261213061408`) = 501 s after done, 182 s after probe 2 | B + D | the fill20c wave (20 seats) was filed 182 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave266 allocated seats (20 allocated, 18 timed, 16 core; brief clocks)

Cohorts named before any lag is compared: **core16** (READY 05:15:02Z-
05:17:30Z) flips in exact READY order (16 of 16 positions, one READY-second
tie at 05:15:58Z between git50/git46 resolved in done order the same way);
**git18** READY'd at 05:58:28Z, 43 min after the core stopped; **git10**
relays READY 03:10:44Z, which is 1887 s *before* its row-id filing decode
03:42:11Z, so its relayed lag is not a same-row lag and is excluded from the
core arithmetic on that evidence alone; **git4/git5** relay done seconds
only (READY per notes, untimed here). All-20 done span 87 s
(06:05:43Z-06:07:10Z) recomputes exactly from the allocations and equals
the brief headline window.

| Pos (core READY order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git34 | 05:15:02Z | 06:05:47Z | 3045 |
| 2 | git44 | 05:15:17Z | 06:05:55Z | 3038 |
| 3 | git43 | 05:15:27Z | 06:05:58Z | 3031 |
| 4 | git31 | 05:15:51Z | 06:06:14Z | 3023 |
| 5 | git50 | 05:15:58Z | 06:06:17Z | 3019 |
| 6 | git46 | 05:15:58Z | 06:06:22Z | 3024 |
| 7 | git36 | 05:15:59Z | 06:06:25Z | 3026 |
| 8 | git41 | 05:16:05Z | 06:06:29Z | 3024 |
| 9 | git38 | 05:16:14Z | 06:06:31Z | 3017 |
| 10 | git39 | 05:16:16Z | 06:06:34Z | 3018 |
| 11 | git47 | 05:16:19Z | 06:06:37Z | 3018 |
| 12 | git40 | 05:16:39Z | 06:06:42Z | 3003 |
| 13 | git37 | 05:16:43Z | 06:06:46Z | 3003 |
| 14 | git45 | 05:17:04Z | 06:06:50Z | 2986 |
| 15 | git48 | 05:17:10Z | 06:06:53Z | 2983 |
| 16 | git49 | 05:17:30Z | 06:06:59Z | 2969 |
| — | git18 (late) | 05:58:28Z | 06:05:43Z | 435 |
| — | git10 (anomalous, see text) | 03:10:44Z | 06:06:11Z | 10527 as relayed |
| — | git5 (untimed) | — | 06:07:07Z | — |
| — | git4 (untimed) | — | 06:07:10Z | — |

Core arithmetic: READY span 148 s, done span 72 s, span difference -76 s;
core lags 2969-3045 s (spread 76 s, median 3018.5 s); git34 carries the
maximum lag because it READY'd first into a drain that flipped in READY
order. Timed-18 arithmetic (core + git18 + git10): READY span 10064 s, done
span 76 s, span difference -9988 s — a number that measures cohort mixing,
not drain speed, and is quoted here only to be retired.

## Findings

**F1 — READY->done is a point value here, and 83.3% of it sits before the
landed commit.** READY second (05:15:02Z, B), landed clock (05:57:19Z, M)
and done second (06:05:47Z, B) are all relayed or measured, so READY->done =
3045 s = READY->landed 2537 s (83.3%) + landed->done 508 s (16.7%), closing
exactly. Quoting the 508 s landed leg as "the landing wait" would understate
the leg 6.0x. The builder->READY sub-leg the wave256 audit could see (83 s,
`burst/supervisor.py:532-538` push + pytest + SEEN/READY form) is NIC here
(E5) for the second wave running on this seat's chain.

**F2 — No outlier inside the core; the outliers are the cohorts beside it.**
With 0 inversions in 16 core seats, ranking core seats by READY->done ranks
them by READY time reversed: the lag fall 3045 s -> 2969 s is the READY span
(148 s) minus the done span (72 s), identically. git34 (READY 1st, done 1st
of the core) sits at 3045 s because it READY'd first into a drain that
flipped in READY order starting 06:05:47Z for the core. Any per-seat speed
reading inside the core is noise under its own arithmetic — the spread to
explain is the 76 s band, and the band is the span difference. The two seats
outside the core are not speed outliers either: git18 joined the drain late
(435 s lag from a 05:58:28Z READY) and git10's relayed READY second cannot
belong to the same row filing (E-wave-text). Quoting the timed-18 span
difference (-9988 s) without the split would report cohort mixing as a
fleet result.

**F3 — The priced leg fell to 28.2% pre-READY, and the share again hides
that both legs grew.** Filed->READY is 1198 s of the 4243 s filing->done
(E11), against 31.6% in the wave259b audit of this seat's predecessor row
(947 s of 3000 s). Against that audit both legs grew: pre-READY 947 s ->
1198 s (+251 s) and READY->done 2053 s -> 3045 s (+992 s, of which
READY->landed grew 1701 s -> 2537 s). The share fell while the wait leg
grew in absolute seconds, so the share alone misreads for the second wave
running — report both legs in seconds beside any share. The split *inside*
filed->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays
NIC (E2).

**F4 — The denominator improved (18 of 20 timed, 4 of 20 shas) and acquired
a new defect: an impossible READY second.** git4/git5 relay done seconds
with READY "per notes" — bounds, not lags. Shas relayed rose from 0 of 10 in
wave259b to 4 of 20 here (git10 `b099be323ab1`, git34 `36a103796c1d`, git37
`2bdcc9adc5e1`, git48 `beb3066d4307`), yet the one sha this audit can check
against the clone (`36a103796c1d`) is not an object here (E5). And git10's
relayed READY second (03:10:44Z) precedes its row-id filing decode
(03:42:11Z) by 1887 s: either the relayed second belongs to a predecessor
row or the brief line is corrupt — on the evidence in this clone it cannot
price a same-row lag. Name the denominator, the sha count and any
decode-inconsistent clock, or the arithmetic carries the defect silently.

**F5 — First-try in the bounded sense, in the same weaker evidence form as
last wave: 1 landed commit in-clone, builder commits payload-reported only.**
Exactly one `--all` commit names this row (E9) and it is the landed commit;
the two builder commits exist in this clone only as the landed payload's own
READY stanza (E5, tier P), with both named builder shas absent as objects.
The gate's newest-READY rule means the landed READY is the 05:15:02Z one with
SEEN fused before it and no FIX after it in any relayed evidence
(`superleader/land_gate.py:110`, `:137`). Honest grade: "landed commits in
clone: 1, builder commits: payload-reported 2 (objects NIC), FIX rounds:
none in evidence; pre-READY interior NIC" — weaker than wave256's
blob-proven builder leg, never bare "first-try".

**F6 — Payload spelling is clean; the gate still cannot see it (E10).** The
wave259b payload spells `t_261213045504a2b092` at its header (line 6), branch
freeze (line 26), source table (line 305) and READY stanza (line 344),
matching the landed commit subject. The gate reads hub notes, never payload
text (`superleader/land_gate.py:110` `decide()`), so this cleanliness remains
seat discipline, not a checked invariant. One grep of payload header against
branch name before READY closes it — the same habit graded in F6 of the
wave259b and wave256 audits.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (06:08:09Z, 142 s after git34's done;
06:11:06Z, 319 s after done). This fill20c row was filed 182 s after the
second probe (501 s after git34's done). The batch-plus-two-probes shape is
the same recovery unit graded in wave259b and the audits before it: land the
wave, confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability
(a second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets/NIC
where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split the cohorts before quoting any wave lag: core16 span difference -76 s (72 s - 148 s, exact READY order, lags 2969-3045 s, git34 1st/1st carrying the max by position), git18 late (435 s), git10 decode-inconsistent (excluded), git4/git5 untimed — never the timed-18 -9988 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Validate every relayed READY second against the row-id filing decode before it prices a lag: git10's 03:10:44Z precedes its 03:42:11Z decode by 1887 s, and a brief-format check (READY >= filed) catches it at filing cost.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Keep the builder object reachable from the landed clone: this wave relays shas for 4 of 20 seats (up from 0 of 10) yet both shas named for the audited row are absent here, so its builder leg is NIC for the second wave running — a fetch change, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Report both legs in seconds beside any share: pre-READY fell to 28.2% (1198 s of 4243 s) from 31.6% while both legs grew (947 s -> 1198 s and 2053 s -> 3045 s) — a share quoted alone cannot say whether the wait shrank.** | 5 | 5 | 5 | 4 | **19** |
| 5 | **Stamp READY->landed and landed->done as separate legs: 2537 s vs 508 s here (83.3% / 16.7% of READY->done), so the 508 s flip leg is never quoted as the whole landing wait.** | 5 | 4 | 5 | 4 | **18** |
| 6 | **Grade landing rows in the bounded form — landed commits naming the row in clone, builder commits with their evidence tier named, "FIX rounds: none in evidence", interior NIC — and grep the payload header against the branch name before READY (clean here at 4 sites; the gate reads hub notes, never payload text).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the cohort split with the
-76 s core span difference (16 of 20 seats timed as core, git18 late, git10
decode-inconsistent excluded, git4/git5 untimed) before any wave266 lag,
because at an exact READY-order flip the 3045 s -> 2969 s core lag fall is
arithmetic, and the timed-18 -9988 s measures which cohorts were mixed, not
how fast the drain ran.** Rule 2 lands next and is this wave's new finding: a
relayed READY second that predates its own row's filing decode prices a lag
(10527 s) that never existed, and the check costs one subtraction at brief
filing. Rule 3 keeps the chain's middle leg provable — the sha relay improved
to 4 of 20 and the builder leg is still NIC. Rule 4 keeps the wait visible
beside the headline — in seconds, because this wave's share fall accompanies
growth in both legs. Rule 5 stops the 508 s landed leg understating a 3045 s
READY->done by 6.0x. Rule 6 is the cheapest hygiene in the table (one grep
before READY, graded clean on this seat's payloads since wave256).

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_261213061408ef4e01, cycle266): audited row SEEN+READY 05:15:02Z sha `36a103796c1d`, done 06:05:47Z, 20 allocations (18 READY seconds, git4/git5 done-only; 4 shas: git10, git34, git37, git48), headline window 06:05:43Z-06:07:10Z, probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266) | 2026-12-13 | row `t_261213061408ef4e01` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F2, F3, F4, F7; wave table |
| S2 | git replay this session at HEAD `0a7a21b`: landed `15ca4a8856f1` (parent `e9d15123febd`, both stamps 2026-12-13T00:57:19-05:00 = 2026-12-13T05:57:19Z, 1 file +360), blob `3769900ff16a` identical at landed and HEAD, landed ancestor exit 0, brief sha `36a103796c1d` and payload sha `030bf2775e7a` bad objects, exactly 1 `--all` commit names the audited row | 2026-12-13 | `git show`/`git log --all` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1, F5 |
| S3 | method + payload: the audited row's own landed payload — `studies/git34-wave259b-landing-1212.md` (landed commit `15ca4a8`, study date 2026-12-13): header line 6, branch freeze line 26, READY stanza lines 344-353 naming builder sha `030bf2775e7a`, its leg history (31.6% pre-READY share, 2053 s READY->done) quoted in F3 | 2026-12-13 | `studies/git34-wave259b-landing-1212.md` lines 6, 26, 344 | Method, within 2 y | E4/E5/E10; F3, F6; form |
| S4 | method + predecessor payload: `studies/git34-wave256-landing-1212.md` (landed commit `eb9bf0c`, 2026-12-13T04:41:26Z): the payload the wave259b row audited, with the blob-proven builder leg (83 s) this wave contrasts against | 2026-12-13 | `studies/git34-wave256-landing-1212.md` (commit `eb9bf0c`) | Method, within 2 y | E11 chain; F1, F5 |
| S5 | method: carryover-split audit — `studies/git17-wave255-landing-1212.md` (landed commit `1d13db1`, 2026-12-13T03:59:20Z): the cohort-split span method (-66 s cohort vs full-timed) that this wave's core/late/anomalous split extends | 2026-12-13 | `studies/git17-wave255-landing-1212.md` | Method, within 2 y | F2; wave table denominators |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, `notes_of` drops `at` `:102-105`, `STALL_S = 7*60` `:36` | 2026-12-12 | `burst/supervisor.py:36,102-105,532,537-538` | Tool/data, within 60 d | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at `:137`, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110,137` (commit `2bc5454`) | Tool/data, within 60 d | E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F1 band; two-leg form |
| S10 | method: wave263 cohort audit of the fill10b generation — `studies/git23-wave263-landing-1212.md` (study date 2026-12-13): the sibling-seat audit of the same fill10b READY cohort, whose hub-sha vs landed-sha distinction this wave's E4 follows | 2026-12-13 | `studies/git23-wave263-landing-1212.md` | Method, within 2 y | E4; F4 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the
>=5 (S11 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave266-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave266-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T06:19:54Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave266-landing-1212.md`
  -> `29` on the committed file (>=5, Done-when 1; restated after this
  section was filled).
- `python3 tools/study_freshness_check.py studies/git34-wave266-landing-1212.md`
  -> `studies/git34-wave266-landing-1212.md: dated=26 oldest=2026-12-09 reference=2026-12-13`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 71.35s (0:01:11)`, exit 0.

## READY

READY: branch `burst/t_261213061408ef4e01`; sha
`75b49d67fbc44175a691492155dcf44f2c5b1ae8` — the commit
that first added this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **29**
(>= 5 required); freshness exit 0, dated=26, no STALE line; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0) — full text in the CHECK
output section above, per Done-when 3.
This second commit restates that sha with the measured outputs. Audited row's
landed commit `15ca4a8856f1a3bf0936403af1dd7e495e831bd7` (git-measured,
blob-equal to HEAD); its brief-relayed builder sha `36a103796c1d` and
payload-named builder sha `030bf2775e7a` are absent from this clone (E5).

## FILES

- studies/git34-wave266-landing-1212.md (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git status --porcelain` measured 2026-12-13:
  only that file dirty besides this new studies file) and is left uncommitted.
