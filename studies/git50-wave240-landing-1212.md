# git50 wave240 landing 1212: auditing my own fill3d row t_26121221322591a0ae — SEEN+READY 2026-12-12T23:59:43Z sha `a9f66b6c5108`, squash `5865783` 2026-12-13T00:11:17Z, done 00:14:55Z — READY->done 912 s as a point (694 s + 218 s), wave240 lag 218 s position 3/7 in a falling 233 s -> 164 s band (span difference -69 s), filing->done 9750 s with 90.7% before READY

Study date: 2026-12-13
Seat: git50 · Audited row: t_26121221322591a0ae (SL-GOAL fill3d study row, cycle227 replacements; its
payload is `studies/git50-wave227-landing-1212.md`) · This (fill7d) row: t_261213002302bc0f83
Slug: `git50-wave240-landing-1212.md` · File: `studies/git50-wave240-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave227-landing-1212.md` (squash
`5865783fb7656f58b535fae3cb97b8010f0ea73e`, 1 file +515 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave240-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git50-wave240-landing-1212.md` -> 0 lines. No row landed
this slug first, so nothing is stood down and this file is written. This row's brief was
readable in the task text, so no BRIEF-MIRROR wait applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7d brief (cycle240 replacements); burst_lander flips
  2026-12-13T00:14:38Z-00:15:21Z zeroed git1/git3/git4/git45/git46/git48/git50, leader probes
  2026-12-13T00:18:13Z and 2026-12-13T00:20:30Z each OPEN=0, scoped landed >=1026 (cycle240);
  other open rows per brief: READY19 pending lander at last scan, git23 FIX round-1 re-READY
  00:16:36Z sha `11d5ce2b7de5`. This worktree branch is `burst/t_261213002302bc0f83` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 =
  2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `5865783` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:19:14Z (`date -u`, read this session before the
  first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief relays
  clock times, not dates. Dates are pinned by bracketing measured/decoded instants: the git50
  SEEN+READY 23:59:43Z falls between filing 2026-12-12T21:32:25Z (D) and the squash
  2026-12-13T00:11:17Z (M), so it is 2026-12-12T23:59:43Z; the done 00:14:55Z falls after
  that squash, so it is 2026-12-13T00:14:55Z. Same bracketing for the sibling READY/done
  times in the wave table. A same-date assumption across midnight would misplace every leg.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` receives `{'by', 'at', 'data': {'note'}}` and drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **S** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git50-wave227-landing-1212.md:48-119`.

- ASKS: audit my own just-landed row t_26121221322591a0ae (brief: SEEN+READY 23:59:43Z sha
  `a9f66b6c5108`, done 00:14:55Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave240 drain, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit chain (`git50-wave216` -> `git50-wave227` -> this file)
  instead of rebuilding the method. What is new here: (a) the wave grows to seven allocated
  seats, so the span-difference identity and the READY-clock/seat-shape split wave227 proved
  on n=3 are re-measured on n=7 (relayed READY seconds on 4 of 7); (b) the READY->done leg
  crosses midnight (READY 2026-12-12, done 2026-12-13), which forces the date-bracketing
  rule into the open; (c) the subject payload's own deferred CHECK count (49) is re-run a
  second wave running and reproduces, with one reference-date caveat (E10).
- DATA: (a) brief clocks (B): SEEN+READY 23:59:43Z sha `a9f66b6c5108`, done 00:14:55Z, flips
  00:14:38Z-00:15:21Z, probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed >=1026 cycle240,
  sibling READY seconds/shas for git48 (23:55:00Z `79da6d915dc0`), git45 (23:57:09Z
  `f1182bb39939`), git46 (00:04:21Z `07089d268f15`); (b) measured in this clone (M): squash
  `5865783` (parent `3bfdcee`, tree `14ca064a`, author == committer = landing identity, both
  2026-12-12T19:11:17-05:00 = 2026-12-13T00:11:17Z, 1 file +515), blob at `5865783` == blob at
  HEAD for the wave227 file (ancestor exit 0, diff 0 lines), builder sha `a9f66b6c5108`
  absent (`git cat-file` fatal, exit 128), 0 refs for the row id, exactly 1 commit naming
  the row id, sibling squashes read the same way; (c) row-id filing decode (D, S6).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave240 table for the 7 allocated seats with span identity; (4) READY-clock vs
  commit-clock spread split; (5) first-try bounded negative; (6) payload CHECK re-run;
  (7) sources; (8) ranked lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave240 table
  (7 seats, parent chain, -69 s span difference), READY->done point value 912 s decomposed
  694 s + 218 s, 11 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill3d row t_26121221322591a0ae posted SEEN+READY at 23:59:43Z and landed in wave240 at
00:14:55Z. What does its note chain prove, what is the READY->LANDED latency, was it first-try
or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 912 s = READY->squash 694 s +
squash->done 218 s, because this brief relays the READY second and sha; 90.7% of
filing->done (8838 s of 9750 s) elapsed before READY was even posted, so the landing leg is
a tenth of the row's life; its squash->flip lag 218 s sits in wave240's falling
233 s -> 164 s band (flip span 43 s minus squash span 112 s = -69 s, lags fall by
construction); and there is no FIX round in evidence — one relayed READY->LANDED, graded
bounded (F5).

## Evidence table — audited row t_26121221322591a0ae

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T21:32:25Z (row-id digits `261212213225`) | D | the row existed from that instant; its own predecessor study records the same decode (`studies/git50-wave227-landing-1212.md:29`) | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR | no carrier in this clone: 0 refs named the row id (measured), board not in clone; this brief relays no BURST-404 origin for git50 (contrast git3 `fill11` / git4 `fill10` allocations) | NIC | the seat claimed it between filing and READY, by construction; the 404 shape, when it happens, is a board-side wait (`burst/supervisor.py:469-476`), never a seat fault | claim, BURST or mirror seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at / sha | 2026-12-12T23:59:43Z (date bracketed, see Freeze), sha `a9f66b6c5108` | B (at/sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from the branch head) | the SEEN pytest tail text (not relayed for this row); the builder tip's bytes |
| E4 | Builder sha resolvability | `git cat-file -t a9f66b6c5108` fatal (exit 128); `git log --all --grep=a9f66b6c5108` 0 lines | M | the READY sha is a branch-side pre-squash identifer, gone with the branch — normal lander shape, not a loss | equality of branch bytes vs squash bytes (branch-side leg refused, F4) |
| E5 | Landed squash | `5865783fb7656f58b535fae3cb97b8010f0ea73e`, parent `3bfdceeeb10c` (git45), tree `14ca064a`, author == committer = landing identity, both 2026-12-12T19:11:17-05:00 = 2026-12-13T00:11:17Z, 1 file +515 -0 (`studies/git50-wave227-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `5865783`, at 2026-12-13T00:14:55Z (date bracketed) | B (+M for the sha) | the row left the seat at this instant; squash->flip = 218 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `700fff6ddcfafb6d91e01c8c1ab9a60830517ac0` at `5865783` == blob at HEAD for the wave227 file; `git diff 5865783 HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row; this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:110-138`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Latencies | filing->READY 8838 s; READY->squash 694 s; squash->done 218 s; READY->done 912 s; filing->done 9750 s (2h42m30s); pre-READY share 90.7%, READY->done share 9.3% | B + D + M | every leg is a point value (READY/done relayed, dates bracketed, squash measured); READY->squash is 76.1% of READY->done | the split of filing->READY into claim/work/wait (NIC) |
| E10 | Payload CHECK re-run | wave227 file: brief CHECK `grep -cE` = **49** dated lines on blob `700fff6d`, exactly its own deferred claim (`studies/git50-wave227-landing-1212.md:471-474`); freshness exit 0, `dated=16 oldest=2026-12-10`, reproducing its dated count (its claimed reference `2026-12-12` re-runs as today's date — the file pins no REF-matching date line, so the tool falls back to run date) | M + S | the deferred-count form survives a second-wave re-run; only the freshness reference label drifts with run date | that a pinned reference would have read 2026-12-12 — it would, by construction (R4) |
| E11 | Refill leg (this fill7d row) | done 00:14:55Z -> probe 00:18:13Z (198 s, OPEN=0) -> probe 2026-12-13T00:20:30Z (335 s, OPEN=0) -> this row filed 2026-12-13T00:23:02Z (D) = 487 s after done, 152 s after probe 2 | B + D | the fill7d wave was filed 152 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave240 allocated seats (7 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` and
READY seconds from this brief, tier D filing from row-id digits. Lags and ages are stdlib
`datetime` arithmetic recomputed this run, never inherited. Parent chain is consecutive:
`ba8c4b8` -> git48 `381a886` -> git45 `3bfdcee` -> git50 `5865783` -> git46 `82bfac3` ->
git1 `c3f356b` -> git4 `48c2e6f` -> git3 `de94799`.
These seven are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git48 | `381a886d5a97` | 00:10:45Z | 23:55:00Z | 00:14:38Z | 233 | 1178 |
| 2 | git45 | `3bfdceeeb10c` | 00:11:03Z | 23:57:09Z | 00:14:50Z | 227 | 1061 |
| 3 | git50 | `5865783fb765` | 00:11:17Z | 23:59:43Z | 00:14:55Z | 218 | 912 |
| 4 | git46 | `82bfac384f2e` | 00:11:33Z | 00:04:21Z | 00:15:01Z | 208 | 640 |
| 5 | git1 | `c3f356b668a4` | 00:11:56Z | not relayed | 00:15:09Z | 193 | NIC |
| 6 | git4 | `48c2e6f9c379` | 00:12:24Z | not relayed | 00:15:16Z | 172 | NIC |
| 7 | git3 | `de94799` | 00:12:37Z | not relayed | 00:15:21Z | 164 | NIC |

READY dates bracketed as in Freeze (2026-12-12 for 23:55/23:57/23:59, 2026-12-13 for
00:04:21); all squash/done dates 2026-12-13.

Derived wave numbers (all stdlib, this run): squash span **112 s** (00:10:45Z-00:12:37Z),
flip span **43 s** (00:14:38Z-00:15:21Z), span difference **-69 s**; lags fall strictly
233 -> 227 -> 218 -> 208 -> 193 -> 172 -> 164 s as READY seconds spread over 561 s
(23:55:00Z-00:04:21Z, the four relayed seats) collapse into a 43 s flip window. Order is
identical on both clocks (position 3/7 for git50 either way). For the four relayed seats,
READY->done falls 1178 -> 1061 -> 912 -> 640 s (spread 538 s) while their lags fall only
233 -> 208 s (spread 25 s): the READY clock is seat-shaped, the commit clock is
lander-shaped — the wave227 split (232 s spread vs 2 s lag spread on n=3), re-measured on
n=4 relayed of n=7.

## Findings

**F1 — READY->done is a point value again, and it decomposes 694 s + 218 s.**
READY->squash (694 s, 76.1%) is the lander queue wait; squash->flip (218 s, 23.9%) is the
flip lag. Quoting only the sum (912 s) hides which part a fleet change could move; quoting
only the lag hides the queue. Both sub-legs need their own stamp (E9) — the same discipline
wave227 asked for, now carrying a midnight crossing (F3).

**F2 — Wave240 lags fall because flips compress, not because later seats are faster.**
READY span 561 s -> squash span 112 s -> flip span 43 s. With the span difference at -69 s
(43 - 112), the squash->flip lags decrease 233 s -> 164 s across the seven seats by
construction: each seat's lag is the accumulated flip-gap minus squash-gap. git50's 218 s
is position 3 of 7 in that arithmetic (median lag 208 s at position 4), not a seat-speed
reading.

**F3 — Relayed clock times without dates are a midnight hazard the squash clock defuses.**
This brief relays 23:59:43Z and 00:14:55Z with no dates. Read same-date, READY->done would
be negative by a day; bracketed by filing (D) and squash (M) the dates pin themselves and
the leg is +912 s. Every cross-midnight wave brief will hit this; the bracketing rule is
two lines of arithmetic on clocks the brief already carries, so there is no excuse for the
negative-reading failure mode.

**F4 — The payload CHECK re-measures clean, second wave running — with a label caveat.**
The wave227 payload claimed no own-file count in advance (deferred form) and stated 49 in
its CHECK block; re-running `grep -cE` on its landed blob at this freeze reproduces 49
exactly (E10), and freshness reproduces `dated=16` exit 0. The one drift: its claimed
freshness reference `2026-12-12` re-runs as the run date `2026-12-13`, because the file
pins no line the checker's REF pattern matches (`Slug:` line carrying `Date:` mid-line does
not match the anchored pattern). Deferred counts are honest; unpinned references are not —
pin a `Study date:` line so the reference is a file property, not a calendar accident.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one squash names this row (E8), the gate's newest-READY rule means the landed READY
is the 23:59:43Z one with SEEN before it and no FIX after it in any relayed evidence, and
this brief names no FIX for git50. The honest grade is "one relayed READY->LANDED, FIX
rounds: none in evidence" — attempt history before READY (E2) is NIC and stays NIC, and the
builder sha `a9f66b6c5108` is unresolvable by lander design (E4), so branch-byte equality
is refused with evidence rather than claimed.

## Ranked conclusion (first = do first)

Weights unchanged from this seat's chain (`studies/git50-wave227-landing-1212.md:366-368`),
so scores stay comparable across waves: latency cut 0.35, cost/risk 0.25, measurability
0.20, board load 0.15. Scores 1-5, justified by F1-F5.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Quote the span difference (flip span minus squash span) before any lag comparison, and rank waves on the commit clock: wave240 is -69 s (43 s - 112 s), so lags fall 233 s -> 164 s by construction and git50's 218 s means nothing until that is said; the READY clock's 538 s spread is seat-shaped, the lag's 69 s is lander-shaped (F2).** | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the SEEN+READY second and sha for every allocated seat on fill briefs: this brief relays 4 of 7 (git48/git45/git50/git46), leaving git1/git3/git4 READY->done NIC; a point value for all 7 costs three relayed seconds.** | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Bracket-assign calendar dates to relayed clock times (filing/squash pin READY to 2026-12-12 and done to 2026-12-13 here), never assume same-date across a 00:00 crossing (F3).** | 4 | 5 | 5 | 3 | **4.10** |
| 4 | **Keep the deferred CHECK-count form and pin a `Study date:` line the freshness REF pattern matches: the count 49 reproduced, but the reference drifted 2026-12-12 -> 2026-12-13 by run date alone (F4/E10).** | 4 | 5 | 4 | 3 | **3.90** |
| 5 | **Grade landings bounded — squashes naming the row + "FIX rounds: none in evidence" + builder-sha resolvability — never bare "first-try" (F5).** | 3 | 5 | 4 | 4 | **3.70** |

**Winner: rule 1 (5.00). DO THIS FIRST: print the -69 s span difference (43 s flip span
minus 112 s squash span) before any wave240 lag, because at -69 s the 233 s -> 164 s fall
is arithmetic and git50's 218 s is position, not speed.** Rule 2 lands next: it is what
made this file's 912 s a point value, and the three unrelayed seats are the only NICs left
in the wave table. Rule 3 is the cheapest correctness fix (dates by bracketing, no new
data). Rule 4 keeps the next re-run's freshness reference reproducible. Rule 5 stops
"first-try" overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill7d brief (row t_261213002302bc0f83, 2026-12-13): audited row done 00:14:55Z with SEEN+READY 23:59:43Z sha `a9f66b6c5108`, seven allocations with done/READY seconds and shas, probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed >=1026 (cycle240) | 2026-12-13 | tool (60d) | E3/E6/E8/E9/E11; F1, F3, F5 |
| S2 | git replay this session at HEAD `515968e` (2026-12-13): squash chain `ba8c4b8` -> `381a886` (git48) -> `3bfdcee` (git45) -> `5865783` (git50, full `5865783fb7656f58b535fae3cb97b8010f0ea73e`, parent `3bfdceeeb10c`, tree `14ca064a`, 1 file +515) -> `82bfac3` (git46) -> `c3f356b` (git1) -> `48c2e6f` (git4) -> `de94799` (git3), blob `700fff6d` == HEAD blob, ancestor exit 0, diff 0 lines, builder sha `a9f66b6c5108` fatal, 0 refs for the row id, 1 commit naming the row | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F1, F2, F4, F5; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave227-landing-1212.md` (squash `5865783`, 2026-12-12): deferred CHECK count 49 at lines 471-474, freshness claim lines 475-480, weights lines 366-368, filing decode line 29, its 232 s READY->done point value | 2026-12-12 | method (2y) | E1/E10; F1, F4; ranked weights |
| S4 | method: the seat chain before it — `studies/git50-wave216-landing-1212.md` and `studies/git50-wave186-landing-1212.md` (git50 landing audits, 2026-12-12) | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | method: span-difference and point-value precedent — `studies/git38-wave238-landing-1212.md` (2026-12-12: span difference -33 s, lags falling by construction, relayed READY second closes a bracket) | 2026-12-12 | method (2y) | F2; ranked rule 1 |
| S6 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (file date 2026-12-10) | 2026-12-10 | method (2y) | E1/E11; wave filing ages |
| S7 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at `:102-106`, brief-404 BURST note / `nobrief` at `:469-476`, SEEN `:537` / READY `:538` writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S8 | tool: lander decision gate — `superleader/land_gate.py:50,110-138` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E8; F5 |
| S9 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F1 decomposition contrast |
| S10 | tool: study freshness checker (60d tool / 2y method thresholds, REF-pattern reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | E10; F4; source classing; CHECK |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E11; wave table |

Dated tally: S1-S11 = 11 dated sources (S11 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave240-landing-1212.md`
  -> **38** (>= 5, Done-when 1; measured this session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave240-landing-1212.md`
  -> exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured
  this session; the pinned Study date line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0,
  measured this session by the checker sub-agent re-running the whole suite; this study
  adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213002302bc0f83`; sha `7a2bebd2b89614ca1792293f4143f391deb31da7`
— the commit that first added this file alone (one file +247 lines). CHECK output: brief
CHECK **38** >= 5 required; freshness exit 0 `dated=23` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates
that sha with these measured outputs, per Done-when 3.

## FILES

- studies/git50-wave240-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
