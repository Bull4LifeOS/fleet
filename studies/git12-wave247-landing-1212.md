# git12 wave247 landing 1212: auditing my own fill5e row t_26121300111375914d — SEEN+READY in todo 01:28:45Z, squash `c9e44af` 01:41:48Z, done 01:45:14Z (READY->done 989 s point = READY->squash 783 s + squash->done 206 s), wave247 squash order == done order 21/21 and == READY order bar a 01:26:09Z tie, lags fall 231 s -> 203 s on a -28 s span difference, refill filed 175 s after probe 2

Study date: 2026-12-13
Seat: git12 · Audited row: t_26121300111375914d (SL-GOAL study git12-wave239-landing-1212 [fill5e], cycle239 replacement; its payload is `studies/git12-wave239-landing-1212.md`) · This (fill21) row: t_2612130151503aa8ea
Slug: `git12-wave247-landing-1212.md` · File: `studies/git12-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave239-landing-1212.md` (squash `c9e44afd84b1be72998da1b70584656c5614da1d`, 1 file +280 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave247-landing-1212.md` -> ABSENT before this row's first write
(`ls` exit 2); `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave247-landing-1212.md`
-> exit 2 on the absent file — that is this row's red, before the file exists to turn it
green. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); burst_lander
  swept READY rows done 01:44:18Z-01:45:19Z on 2026-12-13, zeroing the 21 allocated
  seats; leader probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z each OPEN=0,
  identical zero-set; scoped landed >=1074 (cycle247); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `325df5331888150e7be391e2b932b7100c932c67`
  (committer 2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z); all 21 allocated wave247
  squashes are ancestors of HEAD (measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:04:08Z (`date -u`, read this session before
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
as in `studies/git12-wave239-landing-1212.md:39-43` and `studies/git44-wave244-landing-1212.md:15-17`.

- ASKS: audit my own just-landed row t_26121300111375914d (brief: done 01:45:14Z [fill5e]):
  its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds,
  then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave211` -> `git12-wave230` ->
  `git12-wave239` -> this file) and the wave244 method (`studies/git44-wave244-landing-1212.md`)
  instead of rebuilding either. What is new here: (a) the wave239 payload's READY stanza
  carries no timestamp at all, yet the fill21 brief relays a second-precision
  SEEN+READY (01:28:45Z), so READY->done for the subject is a measured point (989 s),
  not the [535 s, 594 s] bracket wave239 measured for its own subject; (b) the wave is
  21 allocated seats, not 5, and every allocated squash is in this clone, so drain
  order (READY vs squash vs done) is fully git-checkable; (c) the 25-squash git segment
  around the wave contains 4 non-allocated squashes, so the brief seat list and the
  git segment are different censuses and must not be pooled.
- DATA: (a) brief clocks (B): subject SEEN+READY in todo 01:28:45Z, done 01:45:14Z;
  20 sibling allocations with SEEN+READY and done seconds (wave table below); probes
  01:46:06Z/01:48:55Z OPEN=0; scoped landed >=1074 cycle247; (b) measured in this clone
  (M): subject squash `c9e44afd84b1` (parent `2fe50d1a99f1` git17, committer
  2026-12-12T20:41:48-05:00 = 01:41:48Z, 1 file +280), blob `3c9a0a0946ec` == HEAD blob,
  ancestor of HEAD exit 0, artefact `6327917fec46` absent (`git cat-file` fatal),
  exactly 1 commit names the subject row across all refs, and 1 commit names each of
  the other 20 allocated rows; (c) payload clocks (P): READY stanza at
  `studies/git12-wave239-landing-1212.md:263-276` (branch + artefact sha, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier per
  cell; (3) wave247 table for the 21 allocated seats with squash stamps from git;
  (4) READY->squash / squash->done split and order comparisons; (5) first-try bounded
  negative wave-wide; (6) payload CHECK re-run; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave247 table
  (21 seats, git squash stamps), READY->done point 989 s split 783 s + 206 s, drain
  order READY==squash==done bar one tie, 9 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill5e row t_26121300111375914d landed in the 01:44:18Z-01:45:19Z sweep at 01:45:14Z,
carrying `studies/git12-wave239-landing-1212.md`. What note chain can honestly be
reconstructed for it, what is its READY->LANDED latency, was it first-try, where does it
sit in the wave247 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M); READY->done is the point 989 s because the
brief relays the READY second (01:28:45Z) even though the payload stanza stamps none
(E5); the 989 s splits into a 783 s lander queue (READY->squash) and a 206 s hub flip
(squash->done); first-try holds in the bounded sense wave-wide — exactly one commit
names each allocated row and no FIX is relayed for the subject (E9); and the drain is
FIFO by READY: squash order == done order 21/21, READY order preserved bar the tied
01:26:09Z pair, lags falling 231 s -> 203 s on a -28 s span difference (F2/F3).

## Evidence table — audited row t_26121300111375914d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:11:13Z (row-id digits `261213001113`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill5e cycle239 replacement naming `studies/git12-wave239-landing-1212.md` as this seat's file; now the subject of this fill21 cycle247 allocation | P (payload header `:4`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no `.superleader/` board state in this clone and `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no seconds for these legs for git12 | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only when `trc == 0`, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_26121300111375914d`, artefact sha `6327917fec469a0e933fc2649f56d09bfdda0283`; payload stanza (`studies/git12-wave239-landing-1212.md:265-267`) carries branch + sha and **no timestamp**; the READY second 2026-12-13T01:28:45Z is brief-relayed (`SEEN+READY in todo`) | P + B + M (code form `burst/supervisor.py:538`) | a READY existed before the squash, naming this branch and this artefact object, at a second-precision instant | the artefact's bytes — `git cat-file 6327917fec46…` is fatal in this clone and the branch ref is absent local and remote |
| E6 | Landed squash | `c9e44afd84b1be72998da1b70584656c5614da1d`, parent `2fe50d1a99f116b01bb0dabb4a49b55aa2266cea` (git17), committer 2026-12-12T20:41:48-05:00 = 01:41:48Z, 1 file +280 -0 (`studies/git12-wave239-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T01:45:14Z (sha `c9e44af` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 206 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `3c9a0a0946ecb5eab19482ffb016ff4d9e35326e` at `c9e44af` == blob at HEAD for the wave239 file; ancestor of HEAD exit 0; no later commit touches the file (`git log --all --follow` = the one squash) | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 20 allocated rows; this brief relays no FIX for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 38 (payload claimed 38); freshness `dated=24 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 24) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave239 F4 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->READY 4652 s; READY->squash 783 s; squash->done 206 s; READY->done 989 s (point, B+M); filing->done 5641 s; READY->done is 17.5% of filing->done | P + B + M + D | every leg is a point value: the brief-relayed READY second (E5) is what wave239's subject lacked | a payload-stamped READY second — the stanza writes none |

## Wave position — wave247 allocated seats (21 commits, git squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief, tier D filing from row-id digits. Lags and ages
are stdlib `datetime` arithmetic recomputed this run, never inherited. Rows are ordered
by done instant, which is also squash order (21/21, measured). These 21 are the brief's
allocated zeroed seats, not a claimed complete squash census: the enclosing 25-squash
git segment 01:40:22Z-01:42:01Z (span 99 s) also carries git6 `6429788` (before the
first allocated squash), git7 `42b4661` (between git33 and git49), git3 `d382ce4`
(between git23 and git26) and git5 `92509ab` (after git30), none of them allocated here.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git22 | `2b88b83cef95` | 01:40:27Z | 01:25:34Z | 01:44:18Z | 231 | 1124 |
| 2 | git20 | `fae06468a154` | 01:40:30Z | 01:26:09Z | 01:44:20Z | 230 | 1091 |
| 3 | git9 | `ba3552b2965d` | 01:40:34Z | 01:26:09Z | 01:44:23Z | 229 | 1094 |
| 4 | git13 | `a1eed100e618` | 01:40:37Z | 01:26:15Z | 01:44:27Z | 230 | 1092 |
| 5 | git19 | `5622eac94499` | 01:40:41Z | 01:26:20Z | 01:44:30Z | 229 | 1090 |
| 6 | git16 | `761ab4075f7b` | 01:40:45Z | 01:26:42Z | 01:44:33Z | 228 | 1071 |
| 7 | git10 | `a993d773844b` | 01:40:50Z | 01:26:56Z | 01:44:37Z | 227 | 1061 |
| 8 | git42 | `dc35370de511` | 01:40:53Z | 01:27:10Z | 01:44:39Z | 226 | 1049 |
| 9 | git35 | `7dc4fb28dbf4` | 01:40:58Z | 01:27:22Z | 01:44:41Z | 223 | 1039 |
| 10 | git11 | `b57f3b39c150` | 01:41:02Z | 01:27:24Z | 01:44:44Z | 222 | 1040 |
| 11 | git8 | `6010161e6955` | 01:41:06Z | 01:27:25Z | 01:44:47Z | 221 | 1042 |
| 12 | git14 | `6cb6a9e97d3d` | 01:41:10Z | 01:27:41Z | 01:44:50Z | 220 | 1029 |
| 13 | git33 | `357ccf07eeb0` | 01:41:12Z | 01:27:46Z | 01:44:53Z | 221 | 1027 |
| 14 | git49 | `809ec0ec2032` | 01:41:18Z | 01:27:56Z | 01:44:58Z | 220 | 1022 |
| 15 | git15 | `18dd16a3815c` | 01:41:24Z | 01:28:04Z | 01:45:02Z | 218 | 1018 |
| 16 | git23 | `9659ca4fbc18` | 01:41:29Z | 01:28:11Z | 01:45:04Z | 215 | 1013 |
| 17 | git26 | `d2cbc61d23d2` | 01:41:39Z | 01:28:15Z | 01:45:08Z | 209 | 1013 |
| 18 | git17 | `2fe50d1a99f1` | 01:41:45Z | 01:28:33Z | 01:45:11Z | 206 | 998 |
| 19 | git12 | `c9e44afd84b1` | 01:41:48Z | 01:28:45Z | 01:45:14Z | 206 | 989 |
| 20 | git24 | `a00f75a8dc5a` | 01:41:52Z | 01:28:47Z | 01:45:16Z | 204 | 989 |
| 21 | git30 | `755639af1160` | 01:41:56Z | 01:28:52Z | 01:45:19Z | 203 | 987 |

Derived wave numbers (all stdlib, this run): squash span **89 s** (01:40:27Z-01:41:56Z),
done span **61 s** (01:44:18Z-01:45:19Z), span difference **-28 s**; READY span **198 s**
(01:25:34Z-01:28:52Z). Lags fall 231 -> 203 s (endpoints, exactly the span difference)
but not strictly: git13 ticks back up to 230 s after git9's 229 s and git33 to 221 s
after git14's 220 s, because squash gaps (2-10 s) and done gaps (2-4 s) jitter
independently. Squash order == done order 21/21 measured; READY order is preserved in
squash/done order except the git20/git9 pair, whose READY seconds tie at 01:26:09Z
(the ordering between tied READYs is a convention, not an inversion). READY->done
ranges 987 s (git30) to 1124 s (git22); READY->squash ranges 783 s (git12) to 893 s
(git22). Refill: last allocated done 01:45:19Z -> probe 1 01:46:06Z (47 s, OPEN=0) ->
probe 2 01:48:55Z (169 s gap, OPEN=0; 216 s after the last done) -> this row filed
2026-12-13T01:51:50Z (D) = 175 s after probe 2, 391 s after the last done.

## Findings

**F1 — The subject's READY leg is a point again, and the point comes from the brief, not
the payload (E5/E11).** Wave239's subject carried a minute-precision READY stamp and
measured a [535 s, 594 s] bracket; this subject's payload stanza stamps no time at all
(`studies/git12-wave239-landing-1212.md:265-267`), yet the fill21 brief relays
`SEEN+READY in todo 01:28:45Z` for git12 — as it does a READY second for all 21
allocations — so READY->done is the point 989 s (783 s to squash + 206 s to done).
Wave239 rule 2 (write the READY second) is therefore implemented at brief-relay tier
and still missing at payload tier: a reader with only the landed file still cannot
price the leg.

**F2 — The drain is FIFO by READY, so READY->done mostly prices queue position.**
Squash order equals done order 21/21 and follows READY order bar the 01:26:09Z tie
(git20/git9). READY->done falls from 1124 s at position 1 to 987 s at position 21 as
READY rank rises; git12's 989 s at position 19 is late-queue arithmetic (its READY is
19th of 21, 12 s after git17), not seat speed. Any per-seat landing-speed ranking from
this wave would rank the queue, not the seats.

**F3 — The lag fall is exactly the span difference, with jitter (wave table).** Done
span 61 s minus squash span 89 s = -28 s, and endpoint lags fall 231 -> 203 s = 28 s by
construction. Inside the wave the fall is not strict (git13 230 s after 229 s, git33
221 s after 220 s): squash gaps of 2-10 s against done gaps of 2-4 s move individual
lags ±1-3 s. The wave239 rule (quote the span difference before any lag comparison)
applies unchanged at 4x the seat count; at -28 s the fall is small enough that the
jitter is the visible part.

**F4 — Two different owners hide inside READY->done, and only the second is uniform.**
READY->squash (the lander queue) ranges 783-893 s across the 21 seats; squash->done
(the hub flip after the push) ranges only 203-231 s and falls smoothly with position.
Pooling them into one 987-1124 s READY->done number hides that the queue leg varies by
110 s while the flip leg varies by 28 s. The subject's split, 783 s + 206 s, is the
tightest queue leg in the wave and a mid-pack flip lag — invisible in the pooled 989 s.

**F5 — First-try in the bounded sense, wave-wide (E9).** Exactly one commit names each
allocated row across all refs and the brief relays no FIX for the subject, so there is
no FIX round after READY in git evidence for any of the 21. The qualifier stands as in
wave239: a hub FIX note with no git trace cannot be excluded from this clone (E3), and
"clean first run" also cannot be claimed for legs this clone cannot read.

**F6 — The payload's own CHECK block reproduces again (E10), and refill is 175 s at
21-seat scale (wave table).** Re-running the landed wave239 artefact's named commands
on its landed blob: `grep -cE` = 38 = claimed 38; freshness `dated=24
oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 24. On refill: probe 2
(01:48:55Z, OPEN=0) -> this row filed (01:51:50Z, D) is 175 s, against wave239's 155 s
for 5 seats — same order of magnitude at 4x the seats, with the caveat that this file
measures only its own row's filing instant, not all 21 refill rows.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a queue/position artefact being read as seat speed), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote drain order before any latency: READY rank, squash==done order (21/21 here), and the -28 s span difference — READY->done falling 1124 s -> 987 s and lags 231 s -> 203 s are then labelled position arithmetic, and git12's 989 s is read as 19th-in-queue, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash: report READY->squash (lander queue, 783-893 s here) and squash->done (hub flip, 203-231 s) separately and tier-labelled (M+B for the flip), never one pooled number.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Write the READY second in the payload READY stanza as well as relaying it on the brief: this subject measures a point only because the brief relays 01:28:45Z — the landed wave239 stanza itself (`:265-267`) still stamps no time.** | 4 | 5 | 4 | 5 | **18** |
| 4 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (21/21) and no FIX relayed, with the hub-note qualifier stated.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Quote the probe->filed refill reaction per wave beside the epoch: 175 s here (probe 2 01:48:55Z -> this row filed 01:51:50Z), because it separates seat-idle faults from in-service mass.** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote drain order (READY rank, squash==done
21/21, span difference -28 s) before quoting any wave247 latency, because at 21 seats
the FIFO drain makes READY->done a queue-position reading and git12's 989 s means
nothing until its 19th-place READY is said.** Rule 2 lands next: it assigns the 783 s
queue leg and the 206 s flip leg to their different owners. Rule 3 closes the last
payload-tier gap wave239 named. Rule 4 stops "first-try" overstating rows whose hub
notes this clone cannot read. Rule 5 keeps refill reaction visible next to service mass.

First executable step (rule 3, as its own builder row — no code in this study row): make
the payload READY stanza template carry the READY second (`YYYY-MM-DDTHH:MM:SSZ`, the
`date -u` the builder already runs for its freeze) beside branch and sha, as the brief
already relays it. Check: the brief CHECK, the freshness tool and `python3 -m pytest -q`
green on that row. No new cap: a stamp format, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_2612130151503aa8ea): sweep done 01:44:18Z-01:45:19Z, subject git12 SEEN+READY in todo 01:28:45Z done 01:45:14Z, 20 sibling allocations with SEEN+READY/done seconds, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1, F6 |
| S2 | git replay this session at HEAD `325df533`: 21 allocated squashes 01:40:27Z-01:41:56Z (subject `c9e44afd84b1`, parent `2fe50d1a99f1`, committer 01:41:48Z, 1 file +280), blob `3c9a0a0946ec` == HEAD blob, ancestors exit 0, artefact fatal, exactly 1 commit names each allocated row; enclosing 25-squash segment 01:40:22Z-01:42:01Z | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F2-F5 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave239-landing-1212.md` (squash `c9e44af`, 2026-12-13): READY stanza lines 265-267 (branch + artefact sha, no timestamp), its [535 s, 594 s] bracket for its subject and its rule 2; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F6 |
| S4 | method: the seat chain before it — `studies/git12-wave230-landing-1212.md` (2026-12-12, landed `2dd8983`) and `studies/git12-wave211-landing-1212.md` (2026-12-12) | 2026-12-12 | method (2y) | chain form; F6 |
| S5 | method: the latest prior wave's freeze/provenance form — `studies/git44-wave244-landing-1212.md` (2026-12-13, landed `828c859`) | 2026-12-13 | method (2y) | form; tier discipline |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` `:532`, SEEN `:537` / READY `:538` writers on green pytest only, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S8 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells can
  be filled and the chain extended; F1-F6 do not depend on them.
- If the brief's `SEEN+READY in todo 01:28:45Z` instant is a todo-snapshot time rather
  than the hub READY note instant, E11's READY legs shift by the snapshot gap; the
  989 s point would become a bracket and F1's "brief tier saves the point" grade would
  soften — the M legs (squash, blob, order) do not move.
- If the artefact commit `6327917fec46…` is recovered from a runner reflog or origin, E5's
  n/p branch-tip leg can be re-measured for squash equivalence; nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken.
- The 21 wave247 rows are the brief's allocated zeroed seats, not a claimed complete
  squash census: 4 further squashes sit inside the same 99 s git segment (git3/git5/
  git6/git7), and a fuller seat census could widen the spans and F3's -28 s would be
  recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second copy
  of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave247-landing-1212.md`
  -> **29** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave247-landing-1212.md`
  -> exit 0, no STALE line, dated count 19 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 38 = claimed 38;
  freshness `dated=24 oldest=2026-12-09 reference=2026-12-13` = claimed 24 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 4652/783/206/989/5641 s; squash
  span 89 s; done span 61 s; span difference -28 s; READY span 198 s; lags 231->203 s
  with +1 s bumps at git13/git33; READY->done 987-1124 s; READY->squash 783-893 s;
  squash==done order 21/21, READY order preserved bar the 01:26:09Z tie; refill
  47 s/169 s/175 s. All match the tables above.
- Identity probes (M): artefact object `6327917fec46…` absent (`git cat-file` fatal);
  exactly 1 commit names the subject row across all refs (and each allocated sibling);
  all 21 wave247 squashes ancestors of HEAD `325df533`.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_2612130151503aa8ea`; artefact sha =
`44c1e76136ad866aeb7dd3c7d1df9a92d22612f4` (the first commit carrying this file complete;
recorded from the live commit in this follow-up READY-record commit, never written by
hand). Only
`studies/git12-wave247-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path staged). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave247-landing-1212.md` = 29
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave247-landing-1212.md` exit 0
(no STALE line, dated count 19; measured this session); full suite `python3 -m pytest -q` last line
carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave247-landing-1212.md (new; the only file this row adds)
