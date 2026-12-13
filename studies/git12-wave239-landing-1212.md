# git12 wave239 landing 1212: auditing my own fill13 row t_261212220508345a88 — payload STUDY carried a minute-precision READY stamp (2026-12-12T23:50Z, artefact `ec6d61c6f60c`), squash `2dd8983` 23:56:30Z, done 23:59:54Z — READY->done is a bracket [535 s, 594 s] while git16/git19 relay second-precision READYs (682 s, 687 s points), wave239 lags fall 249 s -> 142 s on a -107 s span difference, filing->done 6886 s, refill probe->filed 155 s

Study date: 2026-12-13
Seat: git12 · Audited row: t_261212220508345a88 (SL-GOAL study git12-wave230-landing-1212 [fill13], cycle230 replacement; its payload is `studies/git12-wave230-landing-1212.md`) · This (fill5e) row: t_26121300111375914d
Slug: `git12-wave239-landing-1212.md` · File: `studies/git12-wave239-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave230-landing-1212.md` (squash `2dd89832f5fb5cab52d1dd4e1e428cb3991ee59b`, 1 file +517 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave239-landing-1212.md` -> ABSENT before this row's first write
(`ls` exit 2);
`git log --all --oneline -- studies/git12-wave239-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave239` -> 0. No row landed this slug first, so nothing is stood
down and this file is written. The brief CHECK on the absent file fails (`grep` exit 2) —
that is this row's red, before the file exists to turn it green.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill5e brief (cycle239 replacements); burst_lander
  landed 23:59:41Z-00:00:07Z zeroing git12/git14/git16/git19/git43, leader probes
  2026-12-13T00:06:24Z and 2026-12-13T00:08:38Z each OPEN=0, identical; scoped landed
  >=1019 (cycle239); open >=50 and every-seat >=1 as the restore targets.
- Repo freeze (tier M): HEAD `515968e353b54325358e1757e39c21c7df61283f`
  (git44-wave232 squash, committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z);
  all five wave239 squashes are ancestors of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:19:12Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone (the audited payload's own READY stanza). **NIC** = not in clone,
named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git12-wave230-landing-1212.md:17-23`.

- ASKS: audit my own just-landed row t_261212220508345a88 (brief: done 23:59:54Z [fill13]):
  its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds,
  then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave211` -> `git12-wave230` -> this
  file) and the wave238 method (`studies/git38-wave238-landing-1212.md`) instead of
  rebuilding either. What is new here: (a) the subject's READY stamp is minute-precision
  inside its own payload (2026-12-12T23:50Z), so READY->done is a measured *bracket*
  [535 s, 594 s], not the point wave230 measured for its subject (709 s) — the first
  git12 subject whose READY leg regresses from point to bracket; (b) two wave239 siblings
  (git16, git19) carry second-precision READYs in the same brief, so the bracket is
  graded inside one wave, not across waves; (c) the wave239 lag fall is the largest span
  difference yet on this seat's series (-107 s vs wave238's -33 s).
- DATA: (a) brief clocks (B): subject done 23:59:54Z; git16 READY 23:48:19Z sha
  `6f1bdcf7034d` done 23:59:41Z; git19 READY 23:48:21Z sha `46aa7004d889` done 23:59:48Z;
  git43 done 00:00:00Z; git14 done 00:00:07Z; probes 00:06:24Z/00:08:38Z OPEN=0; scoped
  landed >=1019 cycle239; (b) measured in this clone (M): squash chain
  `2136e28` -> `e051b57` (git16) -> `ff8bd8b` (git19) -> `2dd8983` (git12, full
  `2dd89832f5fb5cab52d1dd4e1e428cb3991ee59b`, parent `ff8bd8bb05c6`, committer
  2026-12-12T18:56:30-05:00 = 23:56:30Z, 1 file +517) -> `cab6886` (git43) -> `ba8c4b8`
  (git14), subject blob `be7f57d6` == HEAD blob, ancestor exit 0, builder sha
  `ec6d61c6f60c…` absent (`git cat-file` fatal), subject branch absent local and remote,
  exactly 1 commit names the row across all refs; (c) payload clocks (P): READY stamp
  2026-12-12T23:50Z + artefact sha from `studies/git12-wave230-landing-1212.md:501-505`.
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier per
  cell; (3) wave239 table for the 5 allocated seats; (4) READY-leg bracket arithmetic;
  (5) first-try bounded negative; (6) payload CHECK re-run; (7) sources; (8) ranked
  lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave239 table
  (5 seats, parent chain), READY->done bracket [535 s, 594 s] beside git16/git19 points
  (682 s, 687 s), 11 dated sources, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill13 row t_261212220508345a88 landed in the 23:59:41Z-00:00:07Z wave at 23:59:54Z,
carrying `studies/git12-wave230-landing-1212.md`. What note chain can honestly be
reconstructed for it, what is its READY->LANDED latency, was it first-try, where does it
sit in the wave239 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M); READY->done is the bracket [535 s, 594 s]
because the payload's own READY stamp is minute-precision (E5), unlike git16/git19 in the
same wave whose brief-relayed READY seconds make points (682 s, 687 s); first-try holds
in the bounded sense — exactly one commit names the row and no FIX is relayed (E9), with
no BURST stall relayed for this row either; and the 249 s -> 142 s lag fall across the
wave is arithmetic on a -107 s span difference (done span 26 s minus squash span 133 s),
not seat speed (F2).

## Evidence table — audited row t_261212220508345a88

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:08Z (row-id digits `261212220508`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill13 cycle230 replacement naming `studies/git12-wave230-landing-1212.md` as this seat's file | P (payload header `:4`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no `.superleader/` board state, no `.jsonl` log, board 401 without the supervisor token, local board file empty (measured this run; same absence recorded at `studies/git12-wave230-landing-1212.md:60-64`) | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only when `trc == 0`, then `READY <branch> <sha12>` (`burst/supervisor.py:536-538`, sha from `git rev-parse HEAD` at `:532`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_261212220508345a88`, artefact sha `ec6d61c6f60cfd309d85d528711d5a5cc1b6e31e`, stamped 2026-12-12T23:50Z — minute precision | P (payload lines 501-505) + M (code form `burst/supervisor.py:538`) | a READY existed before the squash, naming this branch and this artefact object | the READY second (the stamp carries none); the artefact's bytes — `git cat-file ec6d61c6…` is fatal in this clone and the branch ref is absent local and remote |
| E6 | Landed squash | `2dd89832f5fb5cab52d1dd4e1e428cb3991ee59b`, parent `ff8bd8bb05c6` (git19), committer 2026-12-12T18:56:30-05:00 = 23:56:30Z, 1 file +517 -0 (`studies/git12-wave230-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-12T23:59:54Z (sha `2dd8983` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 204 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `be7f57d66053026e4c1642d5b10199fb41984a4c` at `2dd8983` == blob at HEAD for the wave230 file; ancestor of HEAD exit 0; no later commit touches the file (`git log --all --follow` = the one squash) | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row; this brief relays no FIX and no BURST stall for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110-138`) | M + B | a bounded negative for a FIX round after READY, and no relayed failed attempt before it | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 71 (payload claimed 71); freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` exit 0 (payload claimed 21) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave230 F5 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->READY ∈ [6292 s, 6351 s]; READY->squash ∈ [331 s, 390 s]; squash->done 204 s; READY->done ∈ [535 s, 594 s]; filing->done 6886 s = 1h54m46s | P + B + M + D | every leg is bracketed by the minute-precision READY stamp; the bracket width (59 s) is exactly the stamp's missing seconds | a point READY->done — the payload never wrote the second |

## Wave position — wave239 allocated seats (5 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` and
READY seconds from this brief, tier P READY stamp from the subject payload, tier D filing
from row-id digits. Lags and ages are stdlib `datetime` arithmetic recomputed this run,
never inherited. Parent chain is consecutive:
`2136e2878466` (git13, wave238 pos 4) -> git16 `e051b5792249` -> git19 `ff8bd8bb05c6` ->
git12 `2dd89832f5fb` -> git43 `cab68867e453` -> git14 `ba8c4b8a6219`.
These five are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B/P) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git16 | `e051b5792249` | 23:55:32Z | 23:48:19Z sha `6f1bdcf7034d` | 23:59:41Z | 249 | 682 (point) |
| 2 | git19 | `ff8bd8bb05c6` | 23:55:44Z | 23:48:21Z sha `46aa7004d889` | 23:59:48Z | 244 | 687 (point) |
| 3 | git12 | `2dd89832f5fb` | 23:56:30Z | 23:50Z (minute) sha `ec6d61c6f60c` | 23:59:54Z | 204 | [535, 594] |
| 4 | git43 | `cab68867e453` | 23:57:01Z | n/p | 2026-12-13T00:00:00Z | 179 | n/p |
| 5 | git14 | `ba8c4b8a6219` | 23:57:45Z | n/p | 2026-12-13T00:00:07Z | 142 | n/p |

Derived wave numbers (all stdlib, this run): squash span **133 s** (23:55:32Z-23:57:45Z),
done span **26 s** (23:59:41Z-00:00:07Z), span difference **-107 s**; lags fall strictly
249 -> 244 -> 204 -> 179 -> 142 s as the done stamps compress into a 26 s window. Commit
order equals done order, 5/5 measured. Filing->done services: git16 6869 s, git19 6016 s,
git12 6886 s, git43 4169 s, git14 6039 s — git12 is the longest service in the wave by
17 s over git16, not an outlier. Refill: git14 done 00:00:07Z -> probe 1 00:06:24Z
(377 s, OPEN=0) -> probe 2 00:08:38Z (511 s, OPEN=0; probe gap 134 s, identical) ->
this row filed 2026-12-13T00:11:13Z (D) = 155 s after probe 2.

## Findings

**F1 — The subject's READY leg is a bracket, and the bracket is self-inflicted (E5/E11).**
The payload's READY stanza stamps 2026-12-12T23:50Z with no seconds, so READY->done can
only be [535 s, 594 s] and READY->squash [331 s, 390 s]. Wave230's subject carried a
brief-stated READY second and measured a point (709 s, `studies/git12-wave230-landing-1212.md`
E12); wave239's two siblings git16/git19 carry second-precision READYs in this very brief
and measure points (682 s, 687 s). The 59 s bracket width is exactly the seconds the
payload's READY line did not write. Nothing about the landing is slower — git12's bracket
sits inside the siblings' point range — but the audit leg is weaker for a one-token reason.

**F2 — Wave239 lags fall because dones compress, and the fall is the largest yet measured
on this series.** Squash span 133 s collapses to a done span of 26 s: span difference
-107 s, against wave238's -33 s (`studies/git38-wave238-landing-1212.md:117-121`) and the
wave230 band 185-195 s over a 62 s squash span. With the difference at -107 s, lags must
fall 249 -> 142 s across the five seats by construction; git12's 204 s at position 3 is
position arithmetic, not a seat-speed reading. Commit order == done order (5/5) confirms
one drain decision, not per-row requeueing.

**F3 — First-try in the bounded sense, with no relayed failed attempt at all (E9).**
Exactly one commit names the row across all refs, no FIX is relayed for git12, and unlike
wave238's subject there is no BURST stall note in evidence either — the honest grade is
"no FIX round and no stall attempt in evidence", attempt class empty. The qualifier
matters: a hub FIX note with no git trace cannot be excluded from this clone (E3), so
"first-try" unqualified would overclaim.

**F4 — The payload's own CHECK block reproduces for the second straight git12 wave (E10).**
Re-running the landed artefact's named commands on its landed blob: `grep -cE` = 71,
exactly its claimed 71; freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` exit 0,
exactly its claimed 21. The S07 loop named in wave230 F5 (a fault corrected twice becomes
a check) holds: wave211's placeholder counts are now two audits closed.

**F5 — The refill reaction is 155 s and the epoch mass is inside service, not idle (wave
table + E11).** Probe 2 (00:08:38Z, OPEN=0) -> this row filed (00:11:13Z, D) is 155 s;
within the subject's own life, filing->READY ∈ [6292 s, 6351 s] is 91-92% of its 6886 s
service and READY->done at most 594 s is under 9%. A fix aimed at refill speed or
READY-wait would buy minutes against a ~1h55m service; the leg that deserves a stamp is
the pre-READY build, which no relayed clock splits further (NIC).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any lag comparison: wave239 is -107 s (26 s - 133 s), so lags fall 249 s -> 142 s by construction and no seat's 204 s is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Write the READY second, not the minute, in the payload READY stanza — and relay it on the brief: git16/git19 measure points (682 s, 687 s) in this same wave while git12 carries a [535 s, 594 s] bracket for want of 59 s of stamp.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Re-run every audited payload's named CHECK commands on its landed blob: this payload reproduces 71/21 exactly, wave230's reproduced 74/25 — one re-run per wave is the whole check.** | 4 | 5 | 5 | 4 | **18** |
| 4 | **Grade first-try in the bounded form — commits naming the row + FIX relayed + attempt class — never bare "first-try": here 1 commit, no FIX relayed, no attempt class, with the hub-note qualifier stated.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Quote the probe->filed refill reaction per wave beside the epoch: 155 s here (00:08:38Z -> 00:11:13Z), because it separates seat-idle faults from in-service mass.** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -107 s span difference before any
wave239 lag, because at -107 s the 249 s -> 142 s fall is arithmetic, and git12's 204 s
means nothing until that is said.** Rule 2 lands next: it is what turns git12's bracket
into the point its siblings already have, and it costs one stamp token per payload.
Rule 3 keeps the payload CHECK honest on every wave. Rule 4 stops "first-try"
overstating a row whose hub notes this clone cannot read. Rule 5 keeps refill reaction
visible next to service mass.

First executable step (rule 2, as its own builder row — no code in this study row): make
the payload READY stanza template carry the READY second (`YYYY-MM-DDTHH:MM:SSZ`, the
`date -u` the builder already runs for its freeze) instead of a bare minute, and have the
brief relay that second beside the sha as it already does for git16/git19. Check:
`python3 -m pytest -q tests/test_verify_burst_results.py` green, plus the full suite.
No new cap: a stamp format, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill5e brief (row t_26121300111375914d): subject done 23:59:54Z, five allocations with done seconds (git16 23:59:41Z, git19 23:59:48Z, git43 00:00:00Z, git14 00:00:07Z), git16/git19 READY seconds+shas in todo 23:48:19Z/23:48:21Z, probes 00:06:24Z/00:08:38Z OPEN=0, scoped landed >=1019 (cycle239) | 2026-12-13 | tool (60d) | E7; wave table; F1, F5 |
| S2 | git replay this session at HEAD `515968e`: squash chain `2136e28` -> `e051b57` (git16) -> `ff8bd8b` (git19) -> `2dd8983` (git12, full `2dd89832f5fb5cab52d1dd4e1e428cb3991ee59b`, parent `ff8bd8bb05c6`, committer 23:56:30Z, 1 file +517) -> `cab6886` (git43) -> `ba8c4b8` (git14), blob `be7f57d6` == HEAD blob, ancestors exit 0, builder sha fatal, subject branch absent, exactly 1 commit names the row | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F2, F3 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave230-landing-1212.md` (squash `2dd8983`, 2026-12-12): READY stanza lines 501-505 (minute-precision stamp + artefact sha), its 709 s point READY->done (E12), its epoch series; form reused here | 2026-12-12 | method (2y) | E2/E5/E10; F1, F4 |
| S4 | method: the seat chain before it — `studies/git12-wave211-landing-1212.md` (2026-12-12, landed `7cfe4a1`) and `studies/git12-wave208-landing-1212.md` (2026-12-12) | 2026-12-12 | method (2y) | chain form; F4 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): AGENT_S 3600 s / STALL_S 420 s constants (`:34,37`), SEEN `:537` / READY `:538` writers on green pytest only, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-138` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F3 |
| S7 | method: the four clocks that end four different things (420 s stall cut, 3600 s budget, 3600 s report-only horizon, hub lease TTL) — `studies/claim-lease-lifecycle-1210.md` (2026-12-11) | 2026-12-11 | method (2y) | E4 context; F1 |
| S8 | method: the seat-side READY-to-LANDED wait study — `studies/ready-to-landed-wait-1210.md` (2026-12-11) | 2026-12-11 | method (2y) | E11 placement; F1 |
| S9 | method: the immediate prior wave's point-vs-bracket discipline and -33 s span difference — `studies/git38-wave238-landing-1212.md` (2026-12-12) | 2026-12-12 | method (2y) | F1, F2; ranked rule 1 |
| S10 | method: the wave230 sibling whose READY was priced as a bound — `studies/git15-wave216b-landing-1212.md` (2026-12-12) | 2026-12-12 | method (2y) | F1 bracket contrast |
| S11 | tool: study freshness checker (60d tool / 2y method thresholds) + row-id filing decode — `tools/study_freshness_check.py` (2026-12-10), `tests/test_fill23_claim_to_land_1210.py:144-148` (2026-12-11) | 2026-12-10/2026-12-11 | tool (60d) | E1/E10; source classing; CHECK |

Dated tally: S1-S11 = 11 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math, flagged here and excluded from that count. Hub
claim/SEEN/READY note texts are n/p wherever graded above; no number rests on an invented
timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells can
  be filled and the chain extended; F1-F5 do not depend on them.
- If the payload's 2026-12-12T23:50Z READY stamp is a rounded display of a second-precision
  hub READY note, E11's bracket collapses to a point inside [535 s, 594 s]; F1's "self-inflicted"
  grade would soften to "display rounding", but the bracket as written stands.
- If the artefact commit `ec6d61c6…` is recovered from a runner reflog or origin, E5's n/p
  branch-tip leg can be re-measured for squash equivalence; nothing else moves.
- If a FIX round for the audited row is later found, it would appear as a second commit
  naming the row id — E9's one-commit-per-row count would be refuted and F3 would weaken.
- The five wave239 rows are the brief's allocated seats, not a claimed complete wave
  census; a fuller census could widen the spans and F2's -107 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-12/2026-12-13; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second copy
  of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave239-landing-1212.md`
  -> **38** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave239-landing-1212.md`
  -> exit 0, no STALE line (`dated=24 oldest=2026-12-09 reference=2026-12-13`; measured this session).
- Payload re-run (E10/F4): subject artefact CHECK reproduces — `grep -cE` = 71 = claimed 71;
  freshness `dated=21 oldest=2026-12-09 reference=2026-12-12` = claimed 21 (measured this session).
- Derived-number audit (stdlib, this run): lags 249/244/204/179/142 s; squash span 133 s;
  done span 26 s; span difference -107 s; bracket [535 s, 594 s]; git16/git19 READY->done
  682 s/687 s points; services 6869/6016/6886/4169/6039 s; refill 155 s. All match the tables above.
- Identity probes (M): branch ref `burst/t_261212220508345a88` absent; artefact object
  `ec6d61c6…` absent (`git cat-file` fatal); exactly 1 commit names the row across all refs;
  all 5 wave239 squashes ancestors of HEAD `515968e`.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_26121300111375914d`; artefact sha =
`6327917fec469a0e933fc2649f56d09bfdda0283` (the first commit carrying this file complete;
recorded from the live commit in this follow-up READY-record commit, never written by
hand). Only
`studies/git12-wave239-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave239-landing-1212.md` = 38 >= 5
required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave239-landing-1212.md` exit 0 with
`dated=24 oldest=2026-12-09 reference=2026-12-13` and no STALE line; full suite
`python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave239-landing-1212.md (new; the only file this row adds)
