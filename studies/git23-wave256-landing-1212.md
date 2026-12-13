# git23 wave256 landing 1212: auditing my own fill22 row t_2612130236322baf43 — filed 2026-12-13T02:36:32Z (row-id decode), SEEN+READY 03:13:11Z, LANDED squash `104e79cb4c4b` 2026-12-13T03:42:40Z, done 03:48:57Z — first-try as relayed (no FIX on any of the 22 allocation lines; two pre-READY builder commits only), READY->done 2146 s (18th-shortest of the 20 timed seats, 3rd-longest), READY->squash 1769 s (82.4% of READY->done), filed->READY 2199 s = 50.6% of filing->done 4345 s, 3rd by done_at of 22

Study date: 2026-12-13
Seat: git23 · Audited row: t_2612130236322baf43 (fill22 SL-GOAL study; its landed payload is
`studies/git23-wave251-landing-1212.md`, 1 file) · This (fill22b) row: t_261213035706fb10b3
Slug: `git23-wave256-landing-1212.md` · File: `studies/git23-wave256-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave256-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave256-landing-1212.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written. This row's brief
is readable in full (git23 allocation line, FILES, Done-when, CHECK present), so the KEEP
"wait for BRIEF-MIRROR" rule is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22b brief (cycle256 replacements); the burst_lander
  landed git rows (done_at 03:48:52Z-03:50:09Z on 2026-12-13, per the 22 allocation lines),
  zeroing the twenty-two allocated seats, leader probes 03:51:09Z and 03:54:02Z each with an
  identical OPEN=0 zero-set, scoped landed >=1192 (cycle256). This worktree branch is
  `burst/t_261213035706fb10b3` at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (tier M).
- Repo freeze (tier M): HEAD `1d13db1c` (above); the audited squash `104e79cb4c4b` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T04:03:55Z (`date -u`, read this session before the
  first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**P** = payload-quoted (stated inside the landed file). **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds
`study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git23-wave251-landing-1212.md:35-37`.

- ASKS: audit my own just-landed fill22 row t_2612130236322baf43 (brief chain: SEEN+READY
  2026-12-13T03:13:11Z -> LANDED squash `104e79cb4c4b`, done 03:48:57Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave251, same tiered-table form) instead
  of rebuilding the method. What is new here over wave251: the builder chain is resolvable
  in this clone this wave — remote branch tip `da6114985508` (a pre-READY restate commit,
  2026-12-13T03:07:10Z) survives and its payload tree is byte-identical to the squash,
  where wave251's audited builder sha was absent (`studies/git23-wave251-landing-1212.md:91`);
  and the READY spread over the 20 timed seats (590 s) now sits against a far tighter
  done window (77 s), so the sweep inversion of wave251 repeats at a new scale while two
  seats (git4, git37) relay no READY second at all.
- DATA: (a) brief clocks (B): SEEN+READY 03:13:11Z, done 03:48:57Z, probes
  03:51:09Z/03:54:02Z OPEN=0 (identical zero-set), scoped landed >=1192 cycle256, 21
  sibling allocation lines; (b) measured in this clone (M): squash `104e79cb4c4b` (parent
  `e0b56c20cd89` git21-wave251, author == committer, both 2026-12-12T22:42:40-05:00 =
  2026-12-13T03:42:40Z, 1 file +252 -0; child chain `fc7580331742` git37-wave252 squash
  2026-12-13T03:43:03Z), blob `a410480690db` at the squash == blob at HEAD for the
  payload, ancestor exit 0, exactly 3 commits in `--all` name the audited row id (builder
  `7486a00b41fe` 2026-12-13T03:07:02Z, restate `da6114985508` 03:07:10Z = remote branch
  tip, squash `104e79cb4c4b`); payload freeze (P) 2026-12-13T03:03:34Z at HEAD
  `fead2d08` (`studies/git23-wave251-landing-1212.md:23-24`); (c) the 21 sibling
  allocations' SEEN+READY/done seconds (20 timed; git4 and git37 relay no READY second)
  from the same brief for the wave256 band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / freeze / builder tip / READY / squash / done);
  (4) wave256 position of the 22 allocated seats by done_at and READY->done;
  (5) first-try graded as a bounded negative, restate commit distinguished from FIX;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued from relayed or measured clocks with tiers named, first-try graded in
  bounded form with the builder chain resolved in git, 8 counted dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22 row t_2612130236322baf43 went SEEN+READY -> LANDED in the wave256 sweep. What does
its note chain prove, where did its 4345 s of life actually go, was it first-try, and what
should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, the two builder commits (03:07:02Z, 03:07:10Z) both precede the relayed
READY second (03:13:11Z), and the squash payload is byte-identical to the builder tip
(tier M); READY->done is 2146 s, 18th-shortest of the 20 timed seats (3rd-longest) yet 3rd
by done_at of all 22; 1769 s of READY->done (82.4%) is READY->squash lander wait; and the
longest leg remains filing->READY, 2199 s = 50.6% of 4345 s, of which the in-clone-visible
part (freeze->tip 216 s, tip->READY 361 s) can now be priced for the first time at this seat.

## Evidence table — audited row t_2612130236322baf43

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:32Z (row-id digits `261213023632`; same instant stated in-tree at `studies/git23-wave251-landing-1212.md:96`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill22b brief for this row | B-negative | the brief gives this seat no claim-side clocks, so none are quoted | any claim/pulse second (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | 2026-12-13T03:13:11Z, both notes that second (brief relay); READY sha12 text not relayed | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch HEAD sha12 at push, `:533-538`); same-second posting is the code's normal shape | the READY note's sha text (NIC: brief relays none; code implies the tip sha12, see E6) |
| E4 | Payload freeze | 2026-12-13T03:03:34Z at HEAD `fead2d08ae95` (`studies/git23-wave251-landing-1212.md:19-24`) | P | content was final by then; READY cannot precede it | that the push happened then — it did not (E5) |
| E5 | Builder chain | `7486a00b41fe` 2026-12-13T03:07:02Z (parent `fead2d08`, 1 file +252 -0), then `da6114985508` 03:07:10Z restate (1 file, 2+/2-: CHECK count 27->28 and READY sha named); remote branch `origin/burst/t_2612130236322baf43` tip == `da6114985508` | M | both builder commits are resolvable in this clone and predate the relayed READY second by 361 s; the tip is the restate commit | the push second itself (NIC; bounded by tip commit 03:07:10Z <= push <= READY 03:13:11Z) |
| E6 | READY line inside the payload | names `7486a00b41fe` as "the commit that first added this file alone" and states a second commit restates it (`studies/git23-wave251-landing-1212.md:246`) | P + M | the payload's sha is the FIRST builder commit, resolvable here — unlike wave251's audited predecessor, whose builder sha was fatal (wave251 E5) | the hub READY note's sha12 (NIC): by code form (`burst/supervisor.py:538`) it would be the pushed tip `da6114985508`, not the first-add commit the payload names |
| E7 | FIX rounds | none relayed for git23 or any of the 22 allocation lines; exactly 3 commits in `--all` name this row id (E5 builder pair + squash `104e79cb4c4b`), no FIX subject | B-negative + M | as relayed, the row landed on its first READY (first-try, bounded); the restate commit is not a FIX round — it precedes READY and only corrects the payload's own CHECK count/sha lines | that a FIX with no brief trace never existed (hub notes are not in this clone) |
| E8 | Landed squash | `104e79cb4c4bad3c9b28f3e1debc6e114a152ce6`, parent `e0b56c20cd89` (git21-wave251 squash, 2026-12-12T22:42:18-05:00), author == committer, both 2026-12-12T22:42:40-05:00 = 2026-12-13T03:42:40Z, 1 file +252 -0 (`studies/git23-wave251-landing-1212.md`); chain child `fc7580331742` (git37-wave252) squashed 2026-12-13T03:43:03Z | M | the payload, its single file and its landing instant, 22 s after its parent squash and 23 s before its chain child | the pre-squash builder bytes beyond the tip tree (E9 makes this moot for the payload path) |
| E9 | Squash equivalence | blob `a410480690db` at `104e79cb4c4b` == blob at HEAD for the payload; ancestor exit 0; `git diff da6114985508 104e79cb4c4b -- <payload>` empty; `7486a00b41fe`->squash diff = exactly the 4-line restate (2+/2-) | M | the lander squashed the builder tip's payload byte-for-byte, and only the restate lines differ from the first-add commit | equality of any other path (none touched: 1-file diffs throughout) |
| E10 | LANDED note / done_at | sha `104e79cb4c4b`, done 2026-12-13T03:48:57Z, 377 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 377 s | any hub note second beyond the relayed `done_at` |
| E11 | Leg latencies | filed->freeze 1622 s; freeze->tip 216 s; tip->READY 361 s; filed->READY 2199 s; READY->squash 1769 s; squash->done 377 s; READY->done 2146 s; filed->done 4345 s (1h12m25s) | B + D + M + P | every leg a point value (tier-mixed, named per leg); READY->squash = 82.4% of READY->done; filed->READY = 50.6% of the life | the split of filed->freeze / freeze->READY into claim/wait/work/push beyond the tip bounds (NIC, E2/E5) |
| E12 | Refill leg (this fill22b row) | done 03:48:57Z -> probe 03:51:09Z (132 s, OPEN=0) -> probe 03:54:02Z (305 s, OPEN=0, identical zero-set) -> this row filed 2026-12-13T03:57:06Z (D) = 429 s after done, 184 s after probe 2 | B + D | the fill22b wave was filed 184 s after the second OPEN=0 probe (wave251: 192 s, `studies/git23-wave251-landing-1212.md:96`; wave247: 190 s there) | the trigger instant inside the probe->file interval |

## Wave position — wave256 allocated seats (22, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`). These twenty-two are the
allocated zeroed seats, not a claimed complete wave census. Two seats relay no READY second
(git4 SL-PLAN, git37 SEEN-only at 03:13:18Z), so they carry no latency and are counted in
the 22 but not in the 20 timed seats.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git26 | 03:12:59Z | 03:48:52Z | 2153 |
| 2 | git21 | 03:13:07Z | 03:48:54Z | 2147 |
| 3 | git23 | 03:13:11Z | 03:48:57Z | 2146 |
| 4 | git37 | — (SEEN 03:13:18Z only) | 03:49:00Z | — |
| 5 | git18 | 03:13:21Z | 03:49:02Z | 2141 |
| 6 | git36 | 03:13:29Z | 03:49:04Z | 2135 |
| 7 | git49 | 03:13:29Z | 03:49:09Z | 2140 |
| 8 | git30 | 03:13:31Z | 03:49:11Z | 2140 |
| 9 | git31 | 03:13:44Z | 03:49:13Z | 2129 |
| 10 | git39 | 03:13:47Z | 03:49:18Z | 2131 |
| 11 | git41 | 03:13:49Z | 03:49:23Z | 2134 |
| 12 | git24 | 03:14:04Z | 03:49:30Z | 2126 |
| 13 | git48 | 03:14:05Z | 03:49:35Z | 2130 |
| 14 | git43 | 03:14:57Z | 03:49:38Z | 2081 |
| 15 | git25 | 03:15:06Z | 03:49:41Z | 2075 |
| 16 | git28 | 03:15:25Z | 03:49:46Z | 2061 |
| 17 | git34 | 03:16:49Z | 03:49:49Z | 1980 |
| 18 | git44 | 03:19:02Z | 03:49:51Z | 1849 |
| 19 | git22 | 03:19:35Z | 03:49:54Z | 1819 |
| 20 | git7 | 03:20:59Z | 03:49:58Z | 1739 |
| 21 | git11 | 03:22:49Z | 03:50:06Z | 1637 |
| 22 | git4 | — (not relayed) | 03:50:09Z | — |

Derived wave numbers (all recomputed this run): done span **77 s** (03:48:52Z-03:50:09Z);
READY seconds spread **590 s** (03:12:59Z-03:22:49Z); READY->done range **1637-2153 s**
(516 s band), median 2129.5 s over the 20 timed seats. Git23's 2146 s is 18th-shortest of
the 20 (3rd-longest, 1 s behind git21's 2147 s and 7 s behind git26's 2153 s) yet its
done_at is 3rd of 22 and its READY second is also 3rd-earliest of the 20 (git26 03:12:59Z,
git21 03:13:07Z, git23 03:13:11Z): the top of the table is one mechanical cluster where the
earliest READY seconds take the longest headline latencies, because the done flips compress
into the 77 s sweep window. Git23's squash sits 22 s behind its parent squash (git21,
`e0b56c20cd89`, 2026-12-13T03:42:18Z, tier M) and 23 s ahead of its chain child (git37,
`fc7580331742`, 2026-12-13T03:43:03Z, tier M): squashes were committed in rapid sequence,
then done flips posted in the 77 s window above. No allocated brief line relays a FIX;
git23 is first-try as relayed, joining all 21 siblings (tier B bounded negative: a sibling
FIX with no brief trace would not show). Git4 and git37 relay no READY second, so even
their first-try grade rests on the same bounded negative with one fewer clock.

## Findings

**F1 — First-try as relayed, the payload is FILES-clean, and this wave the builder chain
resolves.** No FIX relayed (E7, B-negative); the only pre-squash commits are the first-add
`7486a00b41fe` and its 8-seconds-later restate `da6114985508` (E5, M), both before the
READY second; the squash diff is the single study file and its payload tree equals the
builder tip's (E8/E9, M). This closes the gap wave251 could only name: there, the audited
builder sha was "absent here (`git cat-file` fatal)" (`studies/git23-wave251-landing-1212.md:91`).
Here the remote branch tip survives in-clone and the restate is visible as exactly 4 lines
— a CHECK-count correction, not a FIX round. Grading must still keep the tiers separate:
"no FIX" is B, "one file, tip-identical" is M.

**F2 — READY->done 2146 s is 82.4% lander wait, and the wait's internal order is now
visible.** READY->squash (1769 s) + squash->done (377 s) compose the headline; the seat's
work ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch
head). Wave251 measured the same split at 82.1% (907 s of 1105 s) — the lander share is
stable to a third of a point across waves while the absolute tail roughly doubled
(1105 s -> 2146 s) because this wave's READY seconds sit ~590 s wide against a 77 s done
window (F3). The squash chain itself is tight: parent 22 s before, child 23 s after (E8),
so the 1769 s is queue/batch wait before the drain, not landing work.

**F3 — The sweep inversion repeats, at a tighter scale: rank by READY order, never by
done_at or by READY->done.** READY seconds span 590 s, done seconds 77 s — a 7.7x ratio
(wave251: 888 s vs 45 s). Git23 is 3rd-earliest by READY second, 3rd by done_at, and
3rd-longest by READY->done; the top three latencies (2153/2147/2146 s) differ by 7 s total,
which is less than the 22-23 s squash-chain spacing. Wave251's warning stands with new
numbers (`studies/git23-wave251-landing-1212.md:166-175`): in a sweep both rankings are
artefacts of flip order, and READY->done is mechanically the inverted READY ranking.

**F4 — The longest leg is still filing->READY (2199 s, 50.6%), but 577 s of it is now
priced in-clone.** For the fourth consecutive git23 audit the pre-READY leg dominates the
row's life (wave251: 50.4%; wave247: 74.2% there). What is new: the payload freeze (P,
03:03:34Z) plus the two builder commits (M) split the leg into filed->freeze 1622 s
(37.3% of the life, still NIC-split — E2 relays no claim-side clocks), freeze->tip 216 s
(commit + checker + restate), and tip->READY 361 s (push + SEEN/READY posting, B-bounded).
The dominant leg is no longer a single uninstrumented block; its last 577 s is.

**F5 — The refill cadence holds at ~190 s, and the payload's READY sha names the first-add
commit, not the tip.** Done->probe2->this-row-filed: probe2->filed is 184 s this wave
against 192 s (wave251) and 190 s (wave247) (E12) — three consecutive waves inside 8 s,
stated B+D so it can be compared rather than felt. The payload's READY line names
`7486a00b41fe` (first-add) while the code form would post the pushed tip `da6114985508`
in the hub READY note (E6): both shas resolve here, but an auditor quoting only the
payload sha would name a commit that is not the branch tip. Naming both — first-add and
tip — costs one clause and removes the mismatch class wave251 recorded when its builder
sha did not resolve at all.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split every landed row's READY->done at the squash second — READY->squash (1769 s here, 82.4%) and squash->done (377 s) quoted separately — because the seat's work ends at READY (`burst/supervisor.py:538`) and the first leg is lander-queue time, not builder speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Never rank seats by done_at or by READY->done in a sweep (git23: 3rd of 22 by done_at, 3rd-earliest by READY, yet 3rd-longest by READY->done at 2146 s, 1-7 s behind the two seats ahead of it): with a 77 s done window against a 590 s READY spread both numbers are sweep artefacts.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file and tip-identical (M)" — and name both builder shas when they differ (first-add `7486a00b41fe`, pushed tip `da6114985508`): a restate commit before READY is not a FIX round, and a payload sha naming the first-add commit must not be quoted as the tip.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote the longest-leg share beside every row latency (filed->READY 50.4%-class here: 2199 s of 4345 s, still the largest leg for the fourth git23 audit running), splitting the priced tail (freeze->tip 216 s + tip->READY 361 s) from the NIC claim-side head.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay claim-side clocks (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE) and a READY second for every allocated seat (git4 and git37 relay none here) on allocation lines as routinely as done_at: without them the dominant leg's head (1622 s filed->freeze) and 2 of 22 seats stay NIC and un-auditable.** | 4 | 5 | 3 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote READY->squash and squash->done separately on
every landing audit, because 82.4% of this row's headline latency is lander wait and no
seat-speed conclusion survives without the split.** Rule 2 lands next: this wave proves both
rankings invert mechanically again, with the top three latencies inside 7 s. Rule 3 keeps
the first-try verdict honest in both directions (B negative, M payload) and closes the
first-add-vs-tip sha mismatch F5 measures. Rule 4 keeps the 50.6% pre-READY leg visible
next to every latency headline. Rule 5 names the instrumentation gap F4 measures: the
dominant leg's head and the two untimed seats carry no relayed clocks to audit against.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22b brief (row t_261213035706fb10b3): git23 allocation line (SEEN+READY 03:13:11Z, done 03:48:57Z), 21 sibling allocations with READY/done seconds (git4/git37 done-only), probes 03:51:09Z/03:54:02Z OPEN=0 identical zero-set, scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E2-E4, E7, E10-E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `1d13db1c`: squash `104e79cb4c4b` (parent `e0b56c20cd89`, author == committer 2026-12-12T22:42:40-05:00, 1 file +252 -0), builder `7486a00b41fe`/`da6114985508`, remote tip `da6114985508`, blob `a410480690db` == HEAD blob, ancestor exit 0, neighbour squashes `e0b56c20`/`fc758033` | 2026-12-13 | tool (60d) | E5-E9; F1, F2, F5 |
| S3 | tool: landed payload — `studies/git23-wave251-landing-1212.md` at squash `104e79cb4c4b` and at HEAD (252 lines, blob `a410480690db`), freeze lines `:19-24`, READY line `:246`, prior refill instant `:96` | 2026-12-13 | tool (60d) | E1, E4, E6, E12; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E2, E3, E6; F2 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E7; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave251-landing-1212.md` (landed 2026-12-13 at squash `104e79cb4c4b`; study date 2026-12-12): 82.1% lander share, sweep-inversion ranking warning, 192 s probe->file refill, tiered evidence form reused here | 2026-12-12 | method (2y) | F2-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (last touch `e5d9399`, 2026-12-10) | 2026-12-10 | method (2y) | E11 leg form; F2 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave256-landing-1212.md` -> **33** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave256-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 142.40 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213035706fb10b3`; sha `ce88074205eb9a9239e314f2583f768c0c5a8863` — the commit that first added this file alone (one file). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **33** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave256-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
