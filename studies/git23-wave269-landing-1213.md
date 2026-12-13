# git23 wave269 landing 1213: auditing my own fill17 row t_26121306223132ebcd — filed 2026-12-13T06:22:31Z (row-id decode), payload freeze 06:34:28Z, LANDED squash `6b60bb685931` 2026-12-13T06:56:05Z, done 06:58:34Z (brief) — first-try as relayed (no FIX relayed on any of the 19 allocation lines; the payload builder sha fatal in this clone for the fourth consecutive git23 wave), READY instant not relayed this wave so READY->done is bounded 149-1446 s not a point, squash->done 149 s point-valued, filed->done 2163 s, 2nd by done_at of 19 across two done clusters

Study date: 2026-12-13
Seat: git23 · Audited row: t_26121306223132ebcd (fill17 SL-GOAL study; its landed payload is
`studies/git23-wave266b-landing-1212.md`, 1 file) · This (fill19b) row: t_2612130717458726c3
Slug: `git23-wave269-landing-1213.md` · File: `studies/git23-wave269-landing-1213.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave269-landing-1213.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave269-landing-1213.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written. This row's brief
is readable in full (git23 allocation line, FILES, Done-when, CHECK present), so the KEEP
"wait for BRIEF-MIRROR" rule is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19b brief (cycle269 replacements); the burst_lander
  landed git rows (done_at 06:58:31Z-07:13:36Z on 2026-12-13, per the 19 allocation lines),
  zeroing the nineteen allocated seats, leader probes 07:14:20Z, 07:15:17Z and 07:16:27Z each
  with an identical OPEN=0 zero-set (open total 31), scoped landed >=1364 (cycle269, 21 landed
  since 06:57:13Z BASE). This worktree branch is
  `burst/t_2612130717458726c3` at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (tier M).
- Repo freeze (tier M): HEAD `a987ceb1` (above); the audited squash `6b60bb685931` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T08:40:36Z (`date -u`, read this session before the
  first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**P** = payload-quoted (stated inside the landed file). **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git23-wave266b-landing-1212.md:36-40`.

- ASKS: audit my own just-landed fill17 row t_26121306223132ebcd (payload
  `studies/git23-wave266b-landing-1212.md`): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources + ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (git23 wave266b, same tiered-table form) instead
  of rebuilding the method. What is new here over wave266b: the fill19b brief again relays only
  `done_at` per allocation (no SEEN+READY second or sha for git23 or any of the 19 seats), so
  READY->done stays a bound, not a point — but this wave the done seconds fall into TWO
  clusters (early 06:58:31Z-06:58:56Z, 9 seats, 25 s span; late 07:13:03Z-07:13:36Z, 10
  seats, 33 s span) separated by 847 s, so git23's 2nd-by-done_at is a cluster label, not a
  speed. The point-valued lander leg is again squash->done (149 s, 6.9% of the 2163 s life).
  The builder chain stays unresolvable for a fourth consecutive git23 wave: the payload
  first-add sha `d21bafa4c96f` is fatal here and this brief relays no hub READY sha at all.
  The refill probes this wave are three, not two, and the first probe lands 946 s after this
  row's done (vs ~3 min cadence in prior waves) — a measured cadence break, not a smoothing.
- DATA: (a) brief clocks (B): done 06:58:34Z for git23, 18 sibling done_at seconds
  06:58:31Z-07:13:36Z, probes 07:14:20Z/07:15:17Z/07:16:27Z OPEN=0 identical zero-set
  (open total 31), scoped landed >=1364 (cycle269), 21 landed since 06:57:13Z BASE; (b)
  measured in this clone (M): squash `6b60bb685931` (parent `04b6b1fc52fa` git25-wave266b,
  author == committer, both 2026-12-13T01:56:05-05:00 = 06:56:05Z, 1 file +275 -0; chain
  child `eb74e165ea02` git21-wave266b squash 06:56:10Z), blob `7a6f4cf00496` at the squash
  == blob at HEAD for the payload, ancestor exit 0, exactly 1 commit in `--all` names the
  audited row id (the squash itself), builder sha `d21bafa4c96f` fatal (`git cat-file`);
  payload freeze (P) 06:34:28Z (wall-clock freeze of `studies/git23-wave266b-landing-1212.md`);
  (c) the 19 allocations' done seconds from the same brief for the wave269 position table.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell, READY
  legs bounded where the brief is silent; (3) leg decomposition (filed / freeze / squash /
  done, READY bounded); (4) wave269 position of the 19 allocated seats by done_at; (5)
  first-try graded as a bounded negative, builder-chain absence distinguished from a FIX; (6)
  sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued or explicitly bounded from relayed/measured clocks with tiers named,
  first-try graded in bounded form with the builder-chain absence measured, 8 counted dated
  sources, ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill17 row t_26121306223132ebcd went SEEN+READY -> LANDED in the wave269 sweep. What
does its note chain prove, where did its 2163 s of life actually go, was it first-try, and
what should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and exactly one commit in `--all` names this row id (the squash, tier M);
but the fill19b brief relays no READY second or sha for git23 (or any of the 19 seats), so
READY->done is not point-valued this wave: READY lies between the payload freeze
2026-12-13T06:34:28Z (P) and the squash 06:56:05Z (M), bounding READY->done to 149-1446 s
and READY->squash to 0-1297 s. The point-valued legs: filed->freeze 717 s, freeze->squash
1297 s (60.0% of the life, but this mixed leg conflates the un-timed READY posting with
lander wait), squash->done 149 s (6.9%). Git23's done_at is 2nd of 19 and sits 3 s after the
first done, inside the early cluster; it is a cluster label, not a seat speed. Unlike
wave266b's need, the builder chain still does NOT resolve here — now for the fourth
consecutive git23 wave: the payload first-add `d21bafa4c96f` is fatal in this clone (E5),
and this brief relays no hub READY sha to even quote.

## Evidence table — audited row t_26121306223132ebcd

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:22:31Z (row-id digits `261213062231`; same instant stated in-tree at `studies/git23-wave266b-landing-1212.md:115` as refill instant) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill19b brief for this row (no allocation line carries a claim/pulse clock; none of the 19 lines does) | B-negative | the brief gives this seat no claim-side clocks, so none are quoted; no 404 is relayed for git23 | any claim/pulse second for this row (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | not relayed for git23: the fill19b allocation line gives only done 06:58:34Z; READY bounded to [freeze 06:34:28Z (P), squash 06:56:05Z (M)] | B-negative + P + M (bounds) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch HEAD sha12 at push); the bounds are the honest READY statement this wave | the READY second, by-line, or sha text (NIC: brief silent, hub notes absent here) |
| E4 | Payload freeze | 2026-12-13T06:34:28Z (`studies/git23-wave266b-landing-1212.md` wall-clock freeze line) | P | content was final by then; READY cannot precede it | that the push happened then (bounded only by E5/E3) |
| E5 | Builder chain | payload READY line names `d21bafa4c96fc0d12c9f640f102119897aeb1b7f` as "the commit that first added this file alone" (`studies/git23-wave266b-landing-1212.md:267`); that sha is fatal here (`git cat-file` -> "could not get object info", measured this run); the fill19b brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash) | P (sha text) + B-negative + M-negative | the builder commit is NOT resolvable in this clone (fourth consecutive git23 wave); the first-add is bounded freeze 06:34:28Z <= push <= squash 06:56:05Z | the builder tip sha, the restate sha, or either commit second (NIC) |
| E6 | READY line inside the payload | names `d21bafa4c96f` (first-add) as the row's sha (`studies/git23-wave266b-landing-1212.md:267-269`) where this wave no hub sha is relayed to compare | P + B-negative + M-negative | by code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; this wave only the payload text exists here | the hub READY note's sha12 (NIC), or the tip==squash relation (tip NIC) |
| E7 | FIX rounds | none relayed for git23 or any of the 19 allocation lines; exactly 1 commit in `--all` names this row id (the squash, E5), no FIX subject | B-negative + M | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E5) |
| E8 | Landed squash | `6b60bb6859317281b60a273cdd67763fa89a2e5a`, parent `04b6b1fc52fa` (git25-wave266b squash, row t_26121306223373f831, 2026-12-13T01:55:53-05:00 = 06:55:53Z), author == committer, both 2026-12-13T01:56:05-05:00 = 2026-12-13T06:56:05Z, 1 file +275 -0 (`studies/git23-wave266b-landing-1212.md`); chain child `eb74e165ea02` (git21-wave266b) squashed 2026-12-13T06:56:10Z | M | the payload, its single file and its landing instant, 12 s after its parent squash and 5 s before its chain child | the pre-squash builder bytes (tip NIC, E5); E9 covers only squash == HEAD |
| E9 | Squash equivalence | blob `7a6f4cf00496` at `6b60bb685931` == blob at HEAD for the payload; ancestor exit 0 | M | the landed payload is unchanged at this clone's HEAD | builder-tip == squash equality (tip absent here) |
| E10 | LANDED note / done_at | sha `6b60bb685931`, done 2026-12-13T06:58:34Z, 149 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 149 s point-valued | any hub note second beyond the relayed `done_at` |
| E11 | Leg latencies | filed->freeze 717 s; freeze->squash 1297 s; filed->squash 2014 s; squash->done 149 s; filed->done 2163 s (36m03s); READY->done bounded 149-1446 s; READY->squash bounded 0-1297 s | B + D + M + P | every leg point-valued or bounded with tiers named; squash->done = 6.9% of the life; freeze->squash = 60.0% of the life but is a mixed leg (READY posting + lander wait, E3) | the split of freeze->squash at READY (NIC, E3/E5) and of filed->freeze into claim/wait/work (NIC, E2) |
| E12 | Refill leg (this fill19b row) | done 06:58:34Z -> probe1 07:14:20Z (946 s, OPEN=0) -> probe2 07:15:17Z (57 s after probe1, OPEN=0) -> probe3 07:16:27Z (70 s after probe2, OPEN=0) -> this row filed 2026-12-13T07:17:45Z (D) = 78 s after probe3, 148 s after probe2 (open total 31) | B + D | this wave was filed 78 s after the third OPEN=0 probe (prior waves: 195 s/173 s/152 s after the second probe); the first probe now lands 946 s after this row's done, against ~3 min in prior waves | the trigger instant inside the probe->file interval |

## Wave position — wave269 allocated seats (19, by done_at)

Tier B done seconds from this brief, tier M squash stamp for git23 only, tier D filing. No seat
relays a READY second this wave, so no READY->done cohort can be formed for the 19 from this
brief (contrast wave263, where all 22 relayed READY seconds). These nineteen are the allocated
zeroed seats, not a claimed complete wave census. All 19 relay a done second; 0 of 19 relay
SEEN+READY.

| Pos | Seat | done (B) | Cluster |
|---|---|---|---|
| 1 | git25 | 06:58:31Z | early |
| 2 | git23 | 06:58:34Z | early (audited) |
| 3 | git21 | 06:58:36Z | early |
| 4 | git27 | 06:58:38Z | early |
| 5 | git30 | 06:58:42Z | early |
| 6 | git7 | 06:58:48Z | early |
| 7 | git29 | 06:58:51Z | early |
| 8 | git22 | 06:58:53Z | early |
| 9 | git9 | 06:58:56Z | early |
| 10 | git10 | 07:13:03Z | late |
| 11 | git28 | 07:13:07Z | late |
| 12 | git3 | 07:13:12Z | late |
| 13 | git6 | 07:13:16Z | late |
| 14 | git24 | 07:13:21Z | late |
| 15 | git4 | 07:13:24Z | late |
| 16 | git26 | 07:13:27Z | late |
| 17 | git2 | 07:13:30Z | late |
| 18 | git5 | 07:13:33Z | late |
| 19 | git1 | 07:13:36Z | late |

Derived wave numbers (all recomputed this run): done span **905 s** (06:58:31Z-07:13:36Z,
against 90 s for wave266b's 17 and 168 s for wave263's 22); early cluster span **25 s**
(06:58:31Z-06:58:56Z); late cluster span **33 s** (07:13:03Z-07:13:36Z); inter-cluster
gap **847 s** (06:58:56Z -> 07:13:03Z). Git23's done sits **3 s** after the first done and
is 2nd of 19 by done_at, inside the early cluster. The sole squash-timed seat, git23, carries
squash 06:56:05Z -> done 06:58:34Z = 149 s. With 0 of 19 READY seconds relayed, no cohort
claim (bimodal or otherwise) can be tested this wave, and git23's 149-1446 s bound cannot be
placed against any neighbour's point. Git23's squash sits 12 s after its parent squash
(git25, `04b6b1fc52fa`, 2026-12-13T06:55:53Z, tier M) and 5 s before its chain child
(git21, `eb74e165ea02`, 2026-12-13T06:56:10Z, tier M): squashes were committed in rapid
sequence (~06:55:53Z-06:56:10Z around git23), then done flips posted in the two clusters
above. No allocated brief line relays a FIX; git23 is first-try as relayed, joining all 18
siblings (tier B bounded negative: a FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed and the payload is FILES-clean, but the builder chain does not
resolve for the fourth consecutive git23 wave, and this wave the brief does not even relay
a hub READY sha.** No FIX relayed (E7, B-negative); the only commit in `--all` naming
this row id is the squash (E5, M); the squash diff is the single study file (E8, M).
Wave256 closed this gap by resolving both builder commits in-clone
(`studies/git23-wave256-landing-1212.md`); waves 259b, 263, 266b and now 269 reopen it —
wave263 relayed a hub sha that did not resolve, wave266b and 269 relay no hub sha at all and
the payload first-add `d21bafa4c96f` (E5) is fatal here, so neither builder second nor the
pushed tip can be priced. Grading must keep the tiers separate: "no FIX" is B, "one file at
the squash" is M, "builder round count" is NIC.

**F2 — With READY unrelayed for all 19 seats, READY->done is a 1297 s-wide bound, not a
latency, and the two done clusters make any rank a cluster label.** Wave263 point-valued
every seat's READY->done and found a bimodal cohort split (late 1410-1454 s vs early
4854-6121 s across a 3282 s READY gap). This brief relays READY seconds for 0 of 19 seats,
so git23's READY->done is bounded only by freeze and squash: 149-1446 s (E11), and its
done_at (2nd of 19) sits inside the early cluster of 9 (06:58:31Z-06:58:56Z, 25 s span).
Any ranking of git23 against a neighbour, or against the wave263 cohorts, would compare a
bound to a point or a cluster to a speed — the honest statement is the interval plus the
point-valued legs around it (squash->done 149 s, filed->done 2163 s). The relay regression
(22/22 READY seconds in wave263, 1/17 in wave266b, 0/19 here) is itself the finding: the
audit chain's core clock keeps being dropped from the allocation lines.

**F3 — The point-valued lander leg is small this wave: squash->done 149 s (6.9% of the
life), against wave266b's 239 s (12.8%) and wave263's 516 s (36.5% of READY->done).**
READY->squash + squash->done = READY->done, but with READY bounded the split inside
[149,1446] s is unknown (E11); what is measured is that the done flip posted 149 s after
the squash commit, and the squash chain itself is tight (parent 12 s before, child 5 s
after, E8). The seat's work still ended at READY by construction
(`burst/supervisor.py:538` posts READY at the branch head), so both READY->squash and
squash->done are queue/sweep time, not landing work — but neither may be folded into the
other: wave263 measured the post-squash leg at 36.5% of READY->done, this wave it is a 149 s
point against a 1297 s-wide READY->squash bound, so its share of READY->done is itself only
bounded (149/1446 = 10.3% to 149/149 = 100%), never a point share.

**F4 — The longest measured leg is the mixed freeze->squash interval (1297 s, 60.0% of the
life), and it cannot be attributed to the lander alone.** Filed->freeze is only 717 s
(33.1%) this wave, against 342 s in wave266b and 581 s in wave263; freeze->squash 1297 s
(60.0%) now dominates the filed->done life, but READY sits somewhere inside it un-timed
(E3), so the leg blends builder commit/push/posting time with READY->squash lander wait.
Quoting "lander wait 1297 s" would misattribute the builder's un-timed portion to the
lander; quoting the mixed leg as mixed (E11) is the only priced statement available. This
is wave266b F4's standing rule in a new form: quote every leg's share beside the headline,
and name the legs that cannot be split. The dominant leg has now flipped three waves in a
row (filed->READY in 263, freeze->squash mixed in 266b, freeze->squash mixed again here),
so last wave's habit would misattribute this row.

**F5 — The refill cadence breaks this wave: the first probe lands 946 s after this row's
done, against ~3 min in prior waves, and there are three probes, not two.** Done->probe1
946 s, probe1->probe2 57 s, probe2->probe3 70 s, probe3->this-row-filed 78 s (E12) —
against 195 s/173 s/152 s (probe2->filed, prior waves). The 946 s is not a smoothing
artefact: it is the gap between git23's done (06:58:34Z, early cluster) and the first
leader probe (07:14:20Z), which is also 44 s after the last done of the late cluster. The
refill cadence metric is therefore not comparable across waves without stating which
cluster's done it is measured from. The three probes (07:14:20Z, 07:15:17Z, 07:16:27Z) all
report OPEN=0 with an identical zero-set (open total 31), so the seat stayed zeroed across
the whole probe window, and this row was filed 78 s after the third probe.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay READY at/by/sha on every allocation line, and until then quote READY->done as the freeze..squash bound (git23: 149-1446 s) beside the point legs (squash->done 149 s, filed->done 2163 s) — never a point, never a rank against a point-valued neighbour (none exists this wave): the relay has now dropped from 22/22 (wave263) to 1/17 (wave266b) to 0/19 (this wave), and a bound compared to a point or a cluster to a speed is a category error, measured not inferred.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row at the squash second with the bound kept — squash->done point-valued (149 s here), READY->squash bounded (0-1297 s) — because the seat's work ends at READY (`burst/supervisor.py:538`) and the post-squash share of READY->done is itself only bounded (10.3%-100% here), so neither leg may be folded into the other or quoted with a point share.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay builder shas that resolve in the landing clone: fourth consecutive git23 wave with the builder sha fatal here (`d21bafa4c96f`, E5), and this wave no hub sha relayed at all, so the builder leg stays un-auditable.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline, naming mixed legs as mixed (freeze->squash 1297 s = 60.0% of the 2163 s life blends un-timed READY posting with lander wait; filed->freeze only 717 s = 33.1%): attributing a mixed leg to one actor misprices both, and the dominant leg has flipped three waves running.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay the claim-side chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE instants) on every allocation line, as the wave263 brief did for 4 of 22 seats: for all 19 seats here those legs are NIC (E2), so mirror cost cannot be priced or defended.** | 4 | 4 | 3 | 5 | **16** |

**Winner: rule 1 (20/20, tied with rule 2 and winning the tie on this wave's new evidence) —
DO THIS FIRST: restore the READY at/by/sha relay on allocation lines (22/22 in wave263,
1/17 in wave266b, 0/19 here), and until a row's READY second is relayed, quote its
READY->done only as the freeze..squash bound (git23: 149-1446 s) next to the point legs —
because a bound ranked against a point or a cluster would fabricate a seat-speed signal
this wave's brief simply does not carry.** Rule 2 is co-equal in score and lands with it:
the 149 s squash->done point is the only lander leg this wave prices exactly, and its share
of READY->done is bounded, not point-valued (F3). Rule 3 keeps the first-try verdict honest
in both directions (B negative, M payload) and closes the builder-sha NIC gap F1 measures
for the fourth consecutive wave. Rule 4 keeps leg shares beside every headline and names the
mixed freeze->squash leg (F4). Rule 5 names the instrumentation gap F5 measures: the
claim/mirror legs are relayed for no seat this wave.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill19b brief (row t_2612130717458726c3): git23 allocation line (done 06:58:34Z, no READY relayed), 18 sibling allocations with done seconds (clusters 06:58:31Z-06:58:56Z and 07:13:03Z-07:13:36Z), probes 07:14:20Z/07:15:17Z/07:16:27Z OPEN=0 identical zero-set (open total 31), scoped landed >=1364 (cycle269), 21 landed since 06:57:13Z BASE | 2026-12-13 | tool (60d) | E2, E3, E7, E10-E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `a987ceb1`: squash `6b60bb685931` (parent `04b6b1fc52fa`, author == committer 2026-12-13T01:56:05-05:00, 1 file +275 -0), chain child `eb74e165ea02`, blob `7a6f4cf00496` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the row id, builder sha `d21bafa4c96f` fatal | 2026-12-13 | tool (60d) | E5-E9; F1, F3 |
| S3 | tool: landed payload — `studies/git23-wave266b-landing-1212.md` at squash `6b60bb685931` and at HEAD (275 lines, blob `7a6f4cf00496`), freeze line (wall-clock 06:34:28Z), filing `:115`, READY line `:267` | 2026-12-13 | tool (60d) | E1, E4-E6, E12; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3, E6; F3 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E7; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave266b-landing-1212.md` (landed 2026-12-13 at squash `6b60bb685931`; study date 2026-12-13): 12.8% lander share, READY bound 239-1519 s, 173 s probe->file refill, unresolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E11 leg form; F2, F3 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, bound and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave269-landing-1213.md` -> **25** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave269-landing-1213.md` -> exit 0, `dated=17` no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 102.79 s; ran this session. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130717458726c3`; sha `a7827da317d638264324429355ff76cc990e3939` — the commit that first added this file alone
(one file). The brief CHECK, freshness and full-suite outputs above go on the row note with
the READY, per Done-when 3. CHECK output: brief CHECK **25** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave269-landing-1213.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).