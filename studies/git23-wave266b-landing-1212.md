# git23 wave266b landing 1212: auditing my own fill22c row t_261213054419e90d5d — filed 2026-12-13T05:44:19Z (row-id decode), payload freeze 05:50:01Z, LANDED squash `eb5e510e1611` 2026-12-13T06:11:21Z, done 06:15:20Z (brief) — first-try as relayed (no FIX relayed on any of the 17 allocation lines; the payload builder sha absent in this clone for the third consecutive git23 wave), READY instant not relayed this wave so READY->done is bounded 239-1519 s not a point, squash->done 239 s point-valued, filed->done 1861 s, 4th by done_at of 17 in a 90 s done window

Study date: 2026-12-13
Seat: git23 · Audited row: t_261213054419e90d5d (fill22c SL-GOAL study; its landed payload is
`studies/git23-wave263-landing-1212.md`, 1 file) · This (fill17) row: t_26121306223132ebcd
Slug: `git23-wave266b-landing-1212.md` · File: `studies/git23-wave266b-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave266b-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave266b-landing-1212.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written. This row's brief
is readable in full (git23 allocation line, FILES, Done-when, CHECK present), so the KEEP
"wait for BRIEF-MIRROR" rule is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill17 brief (cycle266 replacements); the burst_lander
  landed git rows (done_at 06:14:37Z-06:16:07Z on 2026-12-13, per the 17 allocation lines),
  zeroing the seventeen allocated seats, leader probes 06:16:59Z and 06:19:38Z each with an
  identical OPEN=0 zero-set, scoped landed >=1306 (cycle266). This worktree branch is
  `burst/t_26121306223132ebcd` at HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` (tier M).
- Repo freeze (tier M): HEAD `7b204c92` (above); the audited squash `eb5e510e1611` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:34:28Z (`date -u`, read this session before the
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
`studies/git23-wave263-landing-1212.md:38-42`.

- ASKS: audit my own just-landed fill22c row t_261213054419e90d5d (payload
  `studies/git23-wave263-landing-1212.md`): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources + ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (git23 wave263, same tiered-table form) instead
  of rebuilding the method. What is new here over wave263: the fill17 brief relays only
  `done_at` per allocation (no SEEN+READY second or sha for git23 or 15 of 17 seats; only
  git21 carries a full chain), so the wave263 headline READY->done cannot be point-valued
  for this row — it is bounded by the payload freeze (earliest possible READY) and the
  squash second (latest possible READY): 239-1519 s. The one point-valued lander leg,
  squash->done, is 239 s (12.8% of the 1861 s filed->done life). The builder chain stays
  unresolvable for a third consecutive git23 wave: the payload first-add sha
  `9a18c8388eb2` is fatal here and the brief relays no hub READY sha at all this wave.
- DATA: (a) brief clocks (B): done 06:15:20Z for git23, 16 sibling done_at seconds
  06:14:37Z-06:16:07Z, git21 full chain (BURST-404 05:27:32Z -> mirror 05:31:29Z ->
  SEEN+READY 05:57:42Z sha `ed529710291c` -> done 06:15:53Z), probes
  06:16:59Z/06:19:38Z OPEN=0 (identical zero-set), scoped landed >=1306 cycle266,
  tranche-2 window 06:14:37Z-06:16:07Z; (b) measured in this clone (M): squash
  `eb5e510e1611` (parent `be097ae9dc8b` git15-wave263, author == committer, both
  2026-12-13T01:11:21-05:00 = 2026-12-13T06:11:21Z, 1 file +283 -0; chain child
  `9dd54a9508ee` git33-wave263 squash 2026-12-13T06:11:25Z), blob `34d2aa42b587` at the
  squash == blob at HEAD for the payload, ancestor exit 0, exactly 1 commit in `--all`
  names the audited row id (the squash itself), payload sha `9a18c8388eb2` fatal
  (`git cat-file`); payload freeze (P) 2026-12-13T05:50:01Z
  (`studies/git23-wave263-landing-1212.md:25-26`); (c) the 17 allocations' done seconds
  from the same brief for the wave266b position table.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell,
  READY legs bounded where the brief is silent; (3) leg decomposition (filed / freeze /
  squash / done, READY bounded); (4) wave266b position of the 17 allocated seats by
  done_at; (5) first-try graded as a bounded negative, builder-chain absence distinguished
  from a FIX; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued or explicitly bounded from relayed/measured clocks with tiers named,
  first-try graded in bounded form with the builder-chain absence measured, 8 counted
  dated sources, ranked conclusion (first = do first), CHECK/freshness/suite measured
  below.

## Question

My fill22c row t_261213054419e90d5d (the wave263 study) went SEEN+READY -> LANDED in the
wave266b sweep. What does its note chain prove, where did its 1861 s of life actually go,
was it first-try, and what should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and exactly one commit in `--all` names this row id (the squash, tier M);
but the fill17 brief relays no READY second or sha for git23 (only `done_at` 06:15:20Z), so
READY->done is not point-valued this wave: READY lies between the payload freeze
2026-12-13T05:50:01Z (P) and the squash 06:11:21Z (M), bounding READY->done to 239-1519 s
and READY->squash to 0-1280 s. The point-valued legs: filed->freeze 342 s, freeze->squash
1280 s (68.8% of the life, but this mixed leg conflates the un-timed READY posting with
lander wait), squash->done 239 s. Git23's done_at is 4th of 17 in a 90 s done window,
43 s after the first done. Unlike wave263's need, the builder chain still does NOT resolve
here — now for the third consecutive git23 wave: the payload first-add
`9a18c8388eb25075edf354df05c21a1f4384a1a3` is fatal in this clone (E5), and this brief
relays no hub READY sha to even quote.

## Evidence table — audited row t_261213054419e90d5d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T05:44:19Z (row-id digits `261213054419`; same instant stated in-tree at `studies/git23-wave263-landing-1212.md:112`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill17 brief for this row (only sibling git21 relays BURST-404 05:27:32Z -> mirror 05:31:29Z) | B-negative | the brief gives this seat no claim-side clocks, so none are quoted; no 404 is relayed for git23 | any claim/pulse second for this row (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | not relayed for git23: the fill17 allocation line gives only done 06:15:20Z; READY bounded to [freeze 05:50:01Z (P), squash 06:11:21Z (M)] | B-negative + P + M (bounds) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch HEAD sha12 at push); the bounds are the honest READY statement this wave | the READY second, by-line, or sha text (NIC: brief silent, hub notes absent here) |
| E4 | Payload freeze | 2026-12-13T05:50:01Z (`studies/git23-wave263-landing-1212.md:25-26`) | P | content was final by then; READY cannot precede it | that the push happened then (bounded only by E5/E3) |
| E5 | Builder chain | payload READY line names `9a18c8388eb25075edf354df05c21a1f4384a1a3` as "the commit that first added this file alone" (`studies/git23-wave263-landing-1212.md:275`); that sha is fatal here (`git cat-file` -> "could not get object info", measured this run); the fill17 brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash) | P (sha text) + B-negative + M-negative | the builder commit is NOT resolvable in this clone (third consecutive git23 wave); the first-add is bounded freeze 05:50:01Z <= push <= squash 06:11:21Z | the builder tip sha, the restate sha, or either commit second (NIC) |
| E6 | READY line inside the payload | names `9a18c8388eb2` (first-add) as the row's sha (`studies/git23-wave263-landing-1212.md:275-277`) where wave263's brief relayed a hub sha for the prior row; this wave no hub sha is relayed to compare | P + B-negative + M-negative | by code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; this wave only the payload text exists here | the hub READY note's sha12 (NIC), or the tip==squash relation (tip NIC) |
| E7 | FIX rounds | none relayed for git23 or any of the 17 allocation lines; exactly 1 commit in `--all` names this row id (the squash, E5), no FIX subject | B-negative + M | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E5) |
| E8 | Landed squash | `eb5e510e1611399f4bf9709baae2584b95d964ff`, parent `be097ae9dc8b` (git15-wave263 squash, row t_261213054408b71c13, 2026-12-13T01:11:18-05:00), author == committer, both 2026-12-13T01:11:21-05:00 = 2026-12-13T06:11:21Z, 1 file +283 -0 (`studies/git23-wave263-landing-1212.md`); chain child `9dd54a9508ee` (git33-wave263) squashed 2026-12-13T06:11:25Z | M | the payload, its single file and its landing instant, 3 s after its parent squash and 4 s before its chain child | the pre-squash builder bytes (tip NIC, E5); E9 covers only squash == HEAD |
| E9 | Squash equivalence | blob `34d2aa42b587` at `eb5e510e1611` == blob at HEAD for the payload; ancestor exit 0 | M | the landed payload is unchanged at this clone's HEAD | builder-tip == squash equality (tip absent here) |
| E10 | LANDED note / done_at | sha `eb5e510e1611`, done 2026-12-13T06:15:20Z, 239 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 239 s point-valued | any hub note second beyond the relayed `done_at` |
| E11 | Leg latencies | filed->freeze 342 s; freeze->squash 1280 s; filed->squash 1622 s; squash->done 239 s; filed->done 1861 s (31m01s); READY->done bounded 239-1519 s; READY->squash bounded 0-1280 s | B + D + M + P | every leg point-valued or bounded with tiers named; squash->done = 12.8% of the life; freeze->squash = 68.8% of the life but is a mixed leg (READY posting + lander wait, E3) | the split of freeze->squash at READY (NIC, E3/E5) and of filed->freeze into claim/wait/work (NIC, E2) |
| E12 | Refill leg (this fill17 row) | done 06:15:20Z -> probe 06:16:59Z (99 s, OPEN=0) -> probe 06:19:38Z (258 s after done, 159 s after probe 1, OPEN=0, identical zero-set) -> this row filed 2026-12-13T06:22:31Z (D) = 431 s after done, 173 s after probe 2 | B + D | this wave was filed 173 s after the second OPEN=0 probe (wave263: 195 s, `studies/git23-wave263-landing-1212.md:112`; wave259b: 152 s there) | the trigger instant inside the probe->file interval |

## Wave position — wave266b allocated seats (17, by done_at)

Tier B done seconds from this brief, tier M squash stamp for git23 only, tier D filing.
Only git21 relays a READY second this wave, so no READY->done cohort can be formed for the
17 from this brief (contrast wave263, where all 22 relayed READY seconds). These
seventeen are the allocated zeroed seats, not a claimed complete wave census. All 17
relay a done second; 1 of 17 (git21) relays SEEN+READY.

| Pos | Seat | done (B) | Note (B) |
|---|---|---|---|
| 1 | git42 | 06:14:37Z | [fill22c] |
| 2 | git32 | 06:14:42Z | [fill22c] |
| 3 | git15 | 06:14:47Z | [fill22c] |
| 4 | git23 | 06:15:20Z | [fill22c] |
| 5 | git33 | 06:15:29Z | [fill22c] |
| 6 | git30 | 06:15:32Z | [fill22c] |
| 7 | git35 | 06:15:36Z | [fill22c] |
| 8 | git14 | 06:15:39Z | [fill22c] |
| 9 | git16 | 06:15:41Z | [fill22c] |
| 10 | git19 | 06:15:48Z | [fill22c] |
| 11 | git17 | 06:15:50Z | [fill22c] |
| 12 | git21 | 06:15:53Z | [fill1l] BURST-404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c` |
| 13 | git20 | 06:15:55Z | [fill22c] |
| 14 | git13 | 06:15:58Z | [fill22c] |
| 15 | git27 | 06:16:01Z | [fill22c] |
| 16 | git25 | 06:16:04Z | [fill22c] |
| 17 | git22 | 06:16:07Z | [fill22c] |

Derived wave numbers (all recomputed this run): done span **90 s**
(06:14:37Z-06:16:07Z, vs 168 s for wave263's 22); git23's done sits **43 s** after the
first done and is 4th of 17 by done_at. The sole READY-timed seat, git21, carries
READY->done 1091 s (05:57:42Z -> 06:15:53Z) with 404->mirror 237 s and mirror->READY
1573 s — but with 16 of 17 READY seconds unrelayed, no cohort claim (bimodal or otherwise)
can be tested this wave, and git23's 239-1519 s bound cannot be placed against git21's
1091 s point. Git23's squash sits 3 s behind its parent squash (git15, `be097ae9dc8b`,
2026-12-13T06:11:18Z, tier M) and 4 s ahead of its chain child (git33, `9dd54a9508ee`,
2026-12-13T06:11:25Z, tier M): squashes were committed in rapid sequence (~06:11:18Z-
06:11:25Z around git23), then done flips posted in the 90 s window above. No allocated
brief line relays a FIX; git23 is first-try as relayed, joining all 16 siblings (tier B
bounded negative: a FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed and the payload is FILES-clean, but the builder chain does not
resolve for the third consecutive git23 wave, and this wave the brief does not even relay
a hub READY sha.** No FIX relayed (E7, B-negative); the only commit in `--all` naming
this row id is the squash (E5, M); the squash diff is the single study file (E8, M).
Wave256 closed this gap by resolving both builder commits in-clone
(`studies/git23-wave256-landing-1212.md:159-167`); wave259b, wave263 and now wave266b
reopen it — wave263 relayed a hub sha that did not resolve, wave266b relays no hub sha at
all and the payload first-add `9a18c8388eb2` (E5) is fatal here, so neither builder second
nor the pushed tip can be priced. Grading must keep the tiers separate: "no FIX" is B,
"one file at the squash" is M, "builder round count" is NIC.

**F2 — With READY unrelayed, READY->done is a 1280 s-wide bound, not a latency: the
wave263 headline cannot be re-measured this wave.** Wave263 point-valued every seat's
READY->done and found a bimodal cohort split (late 1410-1454 s vs early 4854-6121 s
across a 3282 s READY gap). This brief relays READY seconds for 1 of 17 seats (git21,
1091 s), so git23's READY->done is bounded only by freeze and squash: 239-1519 s
(E11). Any ranking of git23 against git21's 1091 s, or against the wave263 cohorts, would
compare a bound to a point — the honest statement is the interval plus the point-valued
legs around it (squash->done 239 s, filed->done 1861 s). The relay regression (22/22
READY seconds last wave, 1/17 this wave) is itself the finding: the audit chain's core
clock was dropped from the allocation lines.

**F3 — The point-valued lander leg is small this wave: squash->done 239 s (12.8% of the
life), against wave263's 516 s (36.5% of READY->done).** READY->squash + squash->done =
READY->done, but with READY bounded the split inside [239,1519] s is unknown (E11); what
is measured is that the done flip posted 239 s after the squash commit, and the squash
chain itself is tight (parent 3 s before, child 4 s after, E8). The seat's work still
ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch
head), so both READY->squash and squash->done are queue/sweep time, not landing work —
but neither may be folded into the other: wave263 measured the post-squash leg at 36.5%
of READY->done, this wave it is a 239 s point against a 1280 s-wide READY->done bound, so
its share of READY->done is itself bounded (239/1519 = 15.7% to 239/239 = 100%), never a
point share.

**F4 — The longest measured leg is the mixed freeze->squash interval (1280 s, 68.8% of
the life), and it cannot be attributed to the lander alone.** Filed->freeze is only
342 s (18.4%) this wave, against 581 s in wave263; freeze->squash 1280 s (68.8%) now
dominates the filed->done life, but READY sits somewhere inside it un-timed (E3), so the
leg blends builder commit/push/posting time with READY->squash lander wait. Quoting
"lander wait 1280 s" would misattribute the builder's un-timed portion to the lander;
quoting the mixed leg as mixed (E11) is the only priced statement available. This is
wave263 F4's standing rule in a new form: quote every leg's share beside the headline,
and name the legs that cannot be split.

**F5 — The refill cadence holds near ~170 s, and the sole fully-relayed chain (git21)
prices the 404->mirror path that git23's line leaves NIC.** Done->probe1 99 s,
probe1->probe2 159 s, probe2->this-row-filed 173 s (E12) — against 195 s (wave263) /
152 s (wave259b): the cadence is "~3 minutes to refill", quoted measured each wave.
Git21 (the only [fill1l] line, 12th by done_at) relays the full chain the other 16 lines
omit: BURST-404 05:27:32Z -> mirror 237 s -> SEEN+READY 1573 s later (404->READY 1810 s)
-> done 1091 s after READY. There is no git23 counterpart to compare: git23's claim leg
is NIC (E2), so no 404 penalty or mirror cost can be priced for this seat this wave.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay READY at/by/sha on every allocation line, and until then quote READY->done as the freeze..squash bound (git23: 239-1519 s) beside the point legs (squash->done 239 s, filed->done 1861 s) — never a point, never a rank against a point-valued neighbour (git21's 1091 s): this wave the relay dropped from 22/22 READY seconds (wave263) to 1/17, and a bound compared to a point is a category error, measured not inferred.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row at the squash second with the bound kept — squash->done point-valued (239 s here), READY->squash bounded (0-1280 s) — because the seat's work ends at READY (`burst/supervisor.py:538`) and the post-squash share of READY->done is itself only bounded (15.7%-100% here), so neither leg may be folded into the other or quoted with a point share.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay builder shas that resolve in the landing clone: third consecutive git23 wave with the builder sha fatal here (`9a18c8388eb2`, E5), and this wave no hub sha relayed at all, so the builder leg stays un-auditable.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline, naming mixed legs as mixed (freeze->squash 1280 s = 68.8% of the 1861 s life here blends un-timed READY posting with lander wait; filed->freeze only 342 s = 18.4%): attributing a mixed leg to one actor misprices both.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay the claim-side chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE instants) on every allocation line as git21's line does (404 05:27:32Z -> mirror +237 s -> READY +1573 s): for the other 16 seats those legs are NIC (E2), so mirror cost cannot be priced or defended.** | 4 | 4 | 3 | 5 | **16** |

**Winner: rule 1 (20/20, tied with rule 2 and winning the tie on this wave's new evidence) —
DO THIS FIRST: restore the READY at/by/sha relay on allocation lines (22/22 in wave263,
1/17 here), and until a row's READY second is relayed, quote its READY->done only as the
freeze..squash bound (git23: 239-1519 s) next to the point legs — because a bound ranked
against git21's point-valued 1091 s would fabricate a seat-speed signal this wave's brief
simply does not carry.** Rule 2 is co-equal in score and lands with it: the 239 s
squash->done point is the only lander leg this wave prices exactly, and its share of
READY->done is bounded, not point-valued (F3). Rule 3 keeps the first-try verdict honest
in both directions (B negative, M payload) and closes the builder-sha NIC gap F1 measures
for the third consecutive wave. Rule 4 keeps leg shares beside every headline and names
the mixed freeze->squash leg (F4). Rule 5 names the instrumentation gap F5 measures: the
claim/mirror legs are relayed for git21 only.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill17 brief (row t_26121306223132ebcd): git23 allocation line (done 06:15:20Z, no READY relayed), 16 sibling allocations with done seconds (git21 full BURST-404 -> mirror -> SEEN+READY line), probes 06:16:59Z/06:19:38Z OPEN=0 identical zero-set, scoped landed >=1306 (cycle266) | 2026-12-13 | tool (60d) | E2, E3, E7, E10-E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `7b204c92`: squash `eb5e510e1611` (parent `be097ae9dc8b`, author == committer 2026-12-13T01:11:21-05:00, 1 file +283 -0), chain child `9dd54a9508ee`, blob `34d2aa42b587` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the row id, builder sha `9a18c8388eb2` fatal | 2026-12-13 | tool (60d) | E5-E9; F1, F3 |
| S3 | tool: landed payload — `studies/git23-wave263-landing-1212.md` at squash `eb5e510e1611` and at HEAD (283 lines, blob `34d2aa42b587`), freeze lines `:25-26`, filing `:112`, READY line `:275` | 2026-12-13 | tool (60d) | E1, E4-E6, E12; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3, E6; F3 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E7; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave263-landing-1212.md` (landed 2026-12-13 at squash `eb5e510e1611`; study date 2026-12-13): bimodal READY cohorts when all READY seconds relayed, 63.5% lander share, 195 s probe->file refill, unresolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E11 leg form; F2, F3 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, bound and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave266b-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave266b-landing-1212.md` -> exit 0, `dated=17` no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 103.24 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121306223132ebcd`; sha `d21bafa4c96fc0d12c9f640f102119897aeb1b7f` — the commit that first added this file alone
(one file). The brief CHECK, freshness and full-suite outputs above go on the row note with
the READY, per Done-when 3. CHECK output: brief CHECK **27** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave266b-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
