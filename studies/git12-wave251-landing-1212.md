# git12 wave251 landing 1212: auditing my own fill21 row t_2612130151503aa8ea — SEEN+READY in todo 02:14:03Z, squash `8e5d3f8` 02:26:34Z, done 02:29:31Z (READY->done 928 s point = READY->squash 751 s + squash->done 177 s), wave251 squash order == done order 22/22 and == READY order bar a 02:12:16Z tie, lags fall 213 s -> 172 s on a -41 s span difference, refill filed 174 s after probe 2

Study date: 2026-12-13
Seat: git12 · Audited row: t_2612130151503aa8ea (SL-GOAL study git12-wave247-landing-1212 [fill21], cycle247 replacement; its payload is `studies/git12-wave247-landing-1212.md`) · This (fill22) row: t_261213023614e7ef3e
Slug: `git12-wave251-landing-1212.md` · File: `studies/git12-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave247-landing-1212.md` (squash `8e5d3f8af3d0f16ada73248b5254b78287ea26cb`, 1 file +311 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave251-landing-1212.md` -> ABSENT before the first edit to
this file (exit 1); `ls studies/ | grep wave251` -> no files;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave251-landing-1212.md` -> exit 2 on the
absent file — that is this row's red, before the file exists to turn it green. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); burst_lander
  swept READY rows done 02:29:07Z-02:29:52Z on 2026-12-13, zeroing the 22 allocated
  seats; leader probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z each OPEN=0,
  identical zero-set; scoped landed >=1125 (cycle251); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z); all 22 allocated wave251
  squashes are ancestors of HEAD (measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:35Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone (the audited payload's own READY stanza). **NIC** = not in clone,
named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git12-wave247-landing-1212.md:39-43`.

- ASKS: audit my own just-landed row t_2612130151503aa8ea (brief: done 02:29:31Z
  [fill21]): its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX
  rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave211` -> `git12-wave230` ->
  `git12-wave239` -> `git12-wave247` -> this file) instead of rebuilding it. What is new
  here: (a) the wave251 sweep carries 22 allocated seats from four sources (16 fill21
  studies, git21 fill3g, git29/git50 fill20b, and the git5/git18/git28 SL rows whose
  briefs relay no READY second), so the latency census is 19 relayed READYs, not 22;
  (b) the 22 squashes form one contiguous parent chain 02:25:34Z-02:27:00Z with no
  non-allocated commit inside the 02:24:00Z-02:29:00Z window searched in HEAD, unlike
  wave247 whose 25-squash segment carried 4 non-allocated squashes; (c) the last two
  READYs (git29 02:23:14Z, git50 02:25:04Z) land in the same sweep, git50 readying
  30 s before the first squash — READY->done for them (396 s, 288 s) prices the fixed
  sweep epoch, not seat speed; (d) the wave247 payload's READY stanza again stamps no
  time (`studies/git12-wave247-landing-1212.md:296-299`), so wave247 rule 3 is still
  open at payload tier and the point again comes only from the brief relay.
- DATA: (a) brief clocks (B): subject SEEN+READY in todo 02:14:03Z, done 02:29:31Z;
  21 sibling allocations (19 with SEEN+READY and done seconds, git5/git18/git28 with
  done seconds only); probes 02:30:39Z/02:33:20Z OPEN=0; scoped landed >=1125
  cycle251; (b) measured in this clone (M): subject squash `8e5d3f8af3d0` (parent
  `4b4c063c90b3` git16, committer 2026-12-12T21:26:34-05:00 = 02:26:34Z, 1 file +311),
  blob `cf0a1b270c18` == HEAD blob, ancestor of HEAD exit 0, artefact `44c1e76136ad`
  absent (`git cat-file` fatal), exactly 1 commit names the subject row across all
  refs, and 1 commit names each of the other 21 allocated rows; (c) payload clocks
  (P): READY stanza at `studies/git12-wave247-landing-1212.md:296-299` (branch +
  artefact sha, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) wave251 table for the 22 allocated seats with squash stamps from git;
  (4) READY->squash / squash->done split and order comparisons; (5) first-try bounded
  negative wave-wide; (6) payload CHECK re-run; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave251 table
  (22 seats, git squash stamps), READY->done point 928 s split 751 s + 177 s, drain
  order squash==done 22/22 and READY order preserved bar the 02:12:16Z tie, 8 dated
  sources, ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill21 row t_2612130151503aa8ea landed in the 02:29:07Z-02:29:52Z sweep at 02:29:31Z,
carrying `studies/git12-wave247-landing-1212.md`. What note chain can honestly be
reconstructed for it, what is its READY->LANDED latency, was it first-try, where does it
sit in the wave251 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M); READY->done is the point 928 s because the
brief relays the READY second (02:14:03Z) even though the payload stanza stamps none
(E5); the 928 s splits into a 751 s lander queue (READY->squash) and a 177 s hub flip
(squash->done); first-try holds in the bounded sense wave-wide — exactly one commit
names each allocated row and no FIX is relayed for the subject (E9); and the drain is
FIFO by READY into a fixed sweep epoch: squash order == done order 22/22, READY order
preserved bar the tied 02:12:16Z pair (git22/git30), lags falling 213 s -> 172 s on the
-41 s span difference (F2/F3).

## Evidence table — audited row t_2612130151503aa8ea

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:50Z (row-id digits `261213015150`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill21 cycle247 replacement naming `studies/git12-wave247-landing-1212.md` as this seat's file; now the subject of this fill22 cycle251 allocation | P (payload header `studies/git12-wave247-landing-1212.md:4`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`); this brief relays no seconds for these legs for git12 | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_2612130151503aa8ea`, artefact sha `44c1e76136ad866aeb7dd3c7d1df9a92d22612f4`; payload stanza (`studies/git12-wave247-landing-1212.md:296-299`) carries branch + sha and **no timestamp**; the READY second 2026-12-13T02:14:03Z is brief-relayed (`SEEN+READY in todo`) | P + B + M (code form `burst/supervisor.py:538`) | a READY existed before the squash, naming this branch and this artefact object, at a second-precision instant | the artefact's bytes — `git cat-file 44c1e76136ad…` is fatal in this clone and the branch ref is absent local and remote |
| E6 | Landed squash | `8e5d3f8af3d0f16ada73248b5254b78287ea26cb`, parent `4b4c063c90b3997266829541e260218b34e8fbea` (git16), committer 2026-12-12T21:26:34-05:00 = 02:26:34Z, 1 file +311 -0 (`studies/git12-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T02:29:31Z (sha `8e5d3f8` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 177 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `cf0a1b270c18655dd21bf271a63a5310a77a5467` at `8e5d3f8` == blob at HEAD for the wave247 file; ancestor of HEAD exit 0; `git log --all -- studies/git12-wave247-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 21 allocated rows; this brief relays no FIX for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 29 (payload claimed 29); freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 19) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave247 F6 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->READY 1333 s; READY->squash 751 s; squash->done 177 s; READY->done 928 s (point, B+M); filing->done 2261 s; READY->done is 41.0% of filing->done (928/2261) | P + B + M + D | every leg is a point value: the brief-relayed READY second (E5) is what the payload stanza alone could not give | a payload-stamped READY second — the stanza writes none |

## Wave position — wave251 allocated seats (22 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief (n/p for git5/git18/git28, whose SL briefs relay
no READY second), tier D filing from row-id digits. Lags and ages are stdlib `datetime`
arithmetic recomputed this run, never inherited. Rows are ordered by done instant,
which is also squash order (22/22, measured) and follows one contiguous parent chain
(`5134f49200b3` -> git42 -> … -> git50). These 22 are the brief's allocated zeroed
seats; the HEAD log searched over 02:24:00Z-02:29:00Z on 2026-12-13 contains exactly
these 22 commits and no other, so inside that window the allocated census and the git
segment coincide (contrast wave247, whose segment also carried git3/git5/git6/git7).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git42 | `13540f5ca3d5` | 02:25:34Z | 02:10:16Z | 02:29:07Z | 213 | 1131 |
| 2 | git49 | `fce19d09c99a` | 02:25:42Z | 02:10:25Z | 02:29:09Z | 207 | 1124 |
| 3 | git23 | `41a098b0c3c0` | 02:25:53Z | 02:10:46Z | 02:29:11Z | 198 | 1105 |
| 4 | git24 | `f31ebdcf60f0` | 02:26:01Z | 02:10:55Z | 02:29:14Z | 193 | 1099 |
| 5 | git21 | `391268fd893f` | 02:26:07Z | 02:11:51Z | 02:29:16Z | 189 | 1045 |
| 6 | git22 | `f50927d4306d` | 02:26:19Z | 02:12:16Z | 02:29:18Z | 179 | 1022 |
| 7 | git30 | `c3e952e48f67` | 02:26:22Z | 02:12:16Z | 02:29:20Z | 178 | 1024 |
| 8 | git18 | `a8822c4da438` | 02:26:24Z | n/p | 02:29:22Z | 178 | n/p |
| 9 | git28 | `2c1ba68aace1` | 02:26:26Z | n/p | 02:29:24Z | 178 | n/p |
| 10 | git26 | `aabe60d65153` | 02:26:29Z | 02:13:09Z | 02:29:27Z | 178 | 978 |
| 11 | git16 | `4b4c063c90b3` | 02:26:31Z | 02:13:58Z | 02:29:29Z | 178 | 931 |
| 12 | git12 | `8e5d3f8af3d0` | 02:26:34Z | 02:14:03Z | 02:29:31Z | 177 | 928 |
| 13 | git15 | `593f9616223a` | 02:26:36Z | 02:14:10Z | 02:29:33Z | 177 | 923 |
| 14 | git20 | `f547624303d3` | 02:26:40Z | 02:14:33Z | 02:29:35Z | 175 | 902 |
| 15 | git14 | `73a16aff746b` | 02:26:43Z | 02:16:01Z | 02:29:37Z | 174 | 816 |
| 16 | git17 | `2c82c765cb37` | 02:26:45Z | 02:16:44Z | 02:29:39Z | 174 | 775 |
| 17 | git19 | `8f3581600d4f` | 02:26:48Z | 02:16:47Z | 02:29:42Z | 174 | 775 |
| 18 | git11 | `9b32b85f28f5` | 02:26:50Z | 02:17:12Z | 02:29:44Z | 174 | 752 |
| 19 | git13 | `20f07ba26161` | 02:26:52Z | 02:17:15Z | 02:29:46Z | 174 | 751 |
| 20 | git5 | `4b5d5ae3c2b1` | 02:26:54Z | n/p | 02:29:48Z | 174 | n/p |
| 21 | git29 | `55b3ee0be239` | 02:26:57Z | 02:23:14Z | 02:29:50Z | 173 | 396 |
| 22 | git50 | `50e7c3a0d496` | 02:27:00Z | 02:25:04Z | 02:29:52Z | 172 | 288 |

Derived wave numbers (all stdlib, this run): squash span **86 s** (02:25:34Z-02:27:00Z),
done span **45 s** (02:29:07Z-02:29:52Z), span difference **-41 s**; READY span **888 s**
over the 19 relayed READYs (02:10:16Z-02:25:04Z). Lags fall 213 -> 172 s (endpoints,
exactly the span difference) and are monotonic non-increasing down the whole table —
plateaus at 178 s (git30/git18/git28/git26/git16), 177 s (git12/git15) and 174 s
(git14/git17/git19/git11/git13/git5), no uptick. Squash order == done order 22/22
measured; READY order is preserved in squash/done order except the git22/git30 pair,
whose READY seconds tie at 02:12:16Z (the ordering between tied READYs is a
convention, not an inversion; their READY->done values cross by 2 s for the same
reason). READY->done ranges 288 s (git50) to 1131 s (git42); READY->squash ranges
116 s (git50) to 918 s (git42). Refill: last done 02:29:52Z -> probe 1 02:30:39Z
(47 s, OPEN=0) -> probe 2 02:33:20Z (161 s gap, OPEN=0; 208 s after the last done) ->
this row filed 2026-12-13T02:36:14Z (D) = 174 s after probe 2, 382 s after the last done.

## Findings

**F1 — The subject's READY point still comes from the brief, not the payload (E5/E11).**
The wave247 payload stanza (`studies/git12-wave247-landing-1212.md:296-299`) carries
branch + artefact sha and no timestamp — the same gap wave247 F1 named in its own
subject, still open in the successor payload that wave247's rule 3 said to fix. The
fill22 brief again relays a second-precision READY (02:14:03Z) for git12, as it does
for 19 of 22 allocations, so READY->done is again the point 928 s (751 s to squash +
177 s to done). The lesson repeats because the stanza template did not change: a
reader with only the landed file still cannot price the leg.

**F2 — READY->done prices the fixed sweep epoch and READY rank, not seat speed.**
Squash order equals done order 22/22 and follows READY order bar the 02:12:16Z tie.
Because every done lands in one 45 s sweep while READYs spread over 888 s,
READY->done is mostly (sweep epoch − READY instant): it falls from 1131 s (git42,
READY rank 1/19) to 288 s (git50, rank 19/19) down the queue. git50 readied at
02:25:04Z, 30 s before the first squash at 02:25:34Z, and lands last at 02:29:52Z —
its 288 s is a late READY meeting a fixed sweep, not the fastest seat. git12's 928 s
at position 12/22 (READY rank 10/19) is queue arithmetic the same way.

**F3 — The lag fall is exactly the span difference, here without jitter (wave table).**
Done span 45 s minus squash span 86 s = -41 s, and endpoint lags fall 213 -> 172 s =
41 s by construction. Unlike wave247, no lag ticks back up: the sequence decreases
or plateaus at every step (178 s ×5, 177 s ×2, 174 s ×6 in the tail). The plateaus
are the visible structure — squash gaps of 2-12 s against done gaps of 2-3 s let
consecutive lags coincide — so even here the equality with the span difference is
an endpoints identity, not a per-seat law.

**F4 — Two different owners hide inside READY->done, and the queue leg dominates.**
READY->squash (the lander queue) ranges 116-918 s (802 s spread, driven by when each
READY met the sweep); squash->done (the hub flip after the push) ranges only
172-213 s (41 s spread) and falls smoothly with position. Pooling them into one
288-1131 s READY->done number hides that the queue leg varies by 802 s while the
flip leg varies by 41 s. The subject's split, 751 s + 177 s, is mid-queue on the
first leg and a plateau lag on the second — invisible in the pooled 928 s.

**F5 — First-try in the bounded sense, wave-wide (E9).** Exactly one commit names
each allocated row across all refs and the brief relays no FIX for the subject, so
there is no FIX round after READY in git evidence for any of the 22. The qualifier
stands as in wave247: a hub FIX note with no git trace cannot be excluded from this
clone (E3), and "clean first run" also cannot be claimed for legs this clone cannot
read. The 3 SL rows (git5/git18/git28) are in the same one-commit census despite
their payloads being reference edits, not studies.

**F6 — The payload's own CHECK block reproduces again (E10), and refill is 174 s at
22-seat scale (wave table).** Re-running the landed wave247 artefact's named commands
on its landed blob: `grep -cE` = 29 = claimed 29; freshness `dated=19
oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 19. On refill: probe 2
(02:33:20Z, OPEN=0) -> this row filed (02:36:14Z, D) is 174 s, against wave247's
175 s and wave239's 155 s — the same order of magnitude across sweep sizes, with the
caveat that this file measures only its own row's filing instant, not all 22 refill
rows. The late-READY capture (git50 READY 30 s before the sweep's first squash)
also shows the sweep, not the seats, sets the done epoch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a queue/sweep-epoch artefact being read as seat speed), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote drain order and the sweep epoch before any latency: READY rank (of the relayed set), squash==done order (22/22 here), the -41 s span difference, and the fixed done window 02:29:07Z-02:29:52Z — READY->done falling 1131 s -> 288 s is then labelled sweep-position arithmetic, and git12's 928 s is read as 10th-readyed/12th-done, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash: report READY->squash (lander queue, 116-918 s here) and squash->done (hub flip, 172-213 s) separately and tier-labelled (M+B for the flip), never one pooled number.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Write the READY second in the payload READY stanza as well as relaying it on the brief: this subject measures a point only because the brief relays 02:14:03Z — the landed wave247 stanza (`:296-299`) still stamps no time, two successors running now.** | 4 | 5 | 4 | 5 | **18** |
| 4 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (22/22) and no FIX relayed, with the hub-note qualifier stated.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Quote the probe->filed refill reaction per wave beside the epoch: 174 s here (probe 2 02:33:20Z -> this row filed 02:36:14Z), because it separates seat-idle faults from in-service mass.** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote drain order (READY rank 10/19,
squash==done 22/22, span difference -41 s) and the sweep epoch before quoting any
wave251 latency, because at 22 seats with an 888 s READY spread against a 45 s done
window, READY->done is a sweep-position reading and git12's 928 s means nothing
until its queue rank is said.** Rule 2 lands next: it assigns the 751 s queue leg
and the 177 s flip leg to their different owners. Rule 3 closes the last
payload-tier gap wave247 named and wave247's own payload still carries. Rule 4
stops "first-try" overstating rows whose hub notes this clone cannot read. Rule 5
keeps refill reaction visible next to service mass.

First executable step (rule 3, as its own builder row — no code in this study row):
make the payload READY stanza template carry the READY second (`YYYY-MM-DDTHH:MM:SSZ`,
the `date -u` the builder already runs for its freeze) beside branch and sha, as the
brief already relays it. Check: the brief CHECK, the freshness tool and
`python3 -m pytest -q` green on that row. No new cap: a stamp format, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_261213023614e7ef3e): sweep done 02:29:07Z-02:29:52Z, subject git12 SEEN+READY in todo 02:14:03Z done 02:29:31Z, sibling allocations with SEEN+READY/done seconds (git5/git18/git28 done only), probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1, F2, F6 |
| S2 | git replay this session at HEAD `fead2d08`: 22 allocated squashes 02:25:34Z-02:27:00Z in one parent chain (subject `8e5d3f8a`, parent `4b4c063c`, committer 02:26:34Z, 1 file +311), blob `cf0a1b270c18` == HEAD blob, ancestors exit 0, artefact fatal, exactly 1 commit names each allocated row; HEAD log 02:24:00Z-02:29:00Z contains exactly these 22 | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F2-F5 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave247-landing-1212.md` (squash `8e5d3f8`, 2026-12-13): READY stanza lines 296-299 (branch + artefact sha, no timestamp), its 989 s point for its subject and its rule 3; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F6 |
| S4 | method: the seat chain before it — `studies/git12-wave239-landing-1212.md` (2026-12-13, landed `c9e44af`), `studies/git12-wave230-landing-1212.md` (2026-12-12, landed `2dd8983`) and `studies/git12-wave211-landing-1212.md` (2026-12-12) | 2026-12-12 | method (2y) | chain form; F6 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` `:102`, SEEN `:537` / READY `:538` writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |

Dated tally: S1-S8 = 8 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells
  can be filled and the chain extended; F1-F6 do not depend on them.
- If the brief's `SEEN+READY in todo 02:14:03Z` instant is a todo-snapshot time rather
  than the hub READY note instant, E11's READY legs shift by the snapshot gap; the
  928 s point would become a bracket and F1's "brief tier saves the point" grade
  would soften — the M legs (squash, blob, order) do not move.
- If the artefact commit `44c1e76136ad…` is recovered from a runner reflog or origin,
  E5's n/p branch-tip leg can be re-measured for squash equivalence; nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken.
- The 22 wave251 rows are the brief's allocated zeroed seats; the claim that the
  02:24:00Z-02:29:00Z HEAD window carries no other commit is a searched-window claim
  (2026-12-13, this session), not a whole-day census: commits outside that window
  could widen spans on a fuller recount, and F3's -41 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave251-landing-1212.md`
  -> **31** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave251-landing-1212.md`
  -> exit 0, no STALE line, dated count 18 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 29 = claimed 29;
  freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` = claimed 19 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 1333/751/177/928/2261 s and
  41.0% share; squash span 86 s; done span 45 s; span difference -41 s; READY span
  888 s over 19 relayed READYs; lags 213->172 s monotonic non-increasing with
  plateaus at 178/177/174 s; READY->done 288-1131 s; READY->squash 116-918 s;
  squash==done order 22/22, READY order preserved bar the 02:12:16Z git22/git30 tie;
  refill 47 s/161 s/174 s; git50 READY 30 s before the first squash. All match the
  tables above.
- Identity probes (M): artefact object `44c1e76136ad…` absent (`git cat-file` fatal);
  exactly 1 commit names the subject row across all refs (and each allocated sibling);
  all 22 wave251 squashes ancestors of HEAD `fead2d08`; HEAD log window
  02:24:00Z-02:29:00Z on 2026-12-13 contains exactly the 22 allocated squashes.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_261213023614e7ef3e`; artefact sha = `f496f7a3845369098b398e368bc4c6fab2ae060f`
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git12-wave251-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path staged). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave251-landing-1212.md` = 31
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave251-landing-1212.md` exit 0
(no STALE line, dated count 18; measured this session); full suite `python3 -m pytest -q` last
line carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave251-landing-1212.md (new; the only file this row adds)
