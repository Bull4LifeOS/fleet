# git11 wave251 landing 1212: audited row t_261213015148afed05 — SEEN+READY 2026-12-13T02:17:12Z (brief tier B) -> squash `9b32b85` 02:26:50Z (git tier M) -> done 02:29:44Z (B): READY->done 752 s point (578 s queue + 174 s flip), 16th of 19 READY-known and 18th of 22 in squash and done orders, READY span 888 s compressing to an 86 s squash span and a 45 s done span, first-try in the bounded FIX sense at this freeze — and the first-try grep itself now decays once audit commits name the audited row in their subject (git12's subject row already returns 2 hits)

Study date: 2026-12-13
Seat: git11 · Audited row: t_261213015148afed05 (SL-GOAL fill21; its payload is
`studies/git11-wave247-landing-1212.md`) · This (fill22) row: t_2612130236131adfce
Slug: `git11-wave251-landing-1212` · File: `studies/git11-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave247-landing-1212.md` (squash
`9b32b85f28f5eeb870de9389dab2e5b846798df9`, parent `8f3581600d4f59bdc9e0411489c008aaf3bc6c07`,
tree `81271eb89e575457d5735324ff1e1b2bd3464279`, 1 file +314 -0, tier M)

FILES: `studies/git11-wave251-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git11-wave251-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git11-wave251-landing-1212.md` -> 0 lines; no
`*wave251*` file for git11 exists in `studies/` in this clone. No row landed this slug
first, so nothing is stood down and this file is written. (Another seat's wave251 audit,
git12's, exists on its own branch in `--all` — S10 — but not on this clone's HEAD and
never under this slug; that is checked, not assumed.)

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill22 brief — the burst_lander landed git rows
  (`done_at` 2026-12-13T02:29:07Z-02:29:52Z), zeroing the twenty-two allocated seats;
  leader probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z identical zero-set,
  OPEN=0 each; scoped landed >=1125 (cycle251); restores open >=50 and every-seat >=1.
  Its allocation relays the audited row's SEEN+READY at 02:17:12Z with done 02:29:44Z
  [fill21], and the other twenty-one seats' pairs used in the wave table below.
- Repo freeze (tier M): this worktree HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  measured this run; the audited squash `9b32b85` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T03:12:50Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13
  (the recent `-1212` studies in this tree use 2026-12-13 under a `-1212` slug).
- Subject clocks: filed 2026-12-13T01:51:48Z (tier D, row-id decode
  `261213015148`); SEEN+READY 2026-12-13T02:17:12Z (B); squash committer
  2026-12-13T02:26:50Z (M, converted from `2026-12-12T21:26:50-05:00`); done
  2026-12-13T02:29:44Z (B); probes 02:30:39Z + 02:33:20Z (B); this row filed
  2026-12-13T02:36:13Z (D, decode `261213023613`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
ancestor check). **B** = brief-relayed hub clock (no live board read is claimed; hub
note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` ->
No such file or directory; `tools/` holds only `study_freshness_check.py`), so this
5-part note ships inside the row's only file, as in
`studies/git11-wave247-landing-1212.md:49-92`. No claim is made that the named door
test passes; the operative checks are the brief CHECK, the freshness tool and the
full suite.

- ASKS: audit this seat's just-landed row t_261213015148afed05 (brief: SEEN+READY
  02:17:12Z, done 02:29:44Z) [fill21]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED note sha/at,
  the READY->LANDED latency, first-try or FIX rounds, its place in the wave251 drain
  of twenty-two seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + note timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave247-landing-1212.md`, which audited the fill4d predecessor) and
  the mass-sweep queue/flip split of `studies/git11-wave247-landing-1212.md`
  (2026-12-13, n=21), updated to this cut's n=22. What is new here: READY is relayed
  for only 19 of 22 seats (the three SL rows git5/git18/git28 carry no READY second in
  the allocation, so their queue leg is NIC); the flip leg is non-increasing in squash
  order at every one of 21 steps; and a sibling wave251 audit commit already pollutes
  its subject row's first-try grep (2 hits where its squash is 1) — the replay method
  itself now needs a freeze stamp.
- DATA: (a) brief clocks (B): SEEN+READY 02:17:12Z, done 02:29:44Z, sweep window
  02:29:07Z-02:29:52Z, probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125
  cycle251, plus the other twenty-one allocations' done seconds and 18 further
  READY seconds; (b) measured in this clone (M): squash `9b32b85` (parent
  `8f358160`, tree `81271eb8`, author == committer = B4L Fleet, both
  2026-12-12T21:26:50-05:00 = 2026-12-13T02:26:50Z, 1 file +314), blob at squash ==
  blob at HEAD (`3910f88d49d4`, see E7), ancestor exit 0, exactly 1 commit in `--all`
  names the audited row id at the 2026-12-13T03:12:50Z wall freeze, no ref names the
  row branch, and the payload quotes no builder sha at all (E4); (c) the other
  twenty-one squashes read the same way by row id (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave251 table for the 22 allocated seats (READY B where relayed, squash M,
  done B); (4) latency decomposition (filing / queue / flip legs, span differences,
  cohort split); (5) first-try bounded negative with its grep freeze; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave251
  table (22 seats, squash seconds git-measured, 3 queue legs NIC), latencies
  point-valued (578 s / 174 s / 752 s / 2276 s), 10 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill21 row t_261213015148afed05 posted SEEN+READY at 02:17:12Z and landed in
wave251 at 02:29:44Z, one of twenty-two seats zeroed in a 45 s sweep window. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 752 s as a *point value* (READY->squash
578 s + squash->flip 174 s) — not a seat-speed reading: READY seconds spread over
888 s (19 known) collapse through an 86 s squash span into a 45 s done span (span
difference -843 s), the squash order and the done order are identical for all 22
seats, and the flip leg never rises once in squash order (213 s -> 172 s), so
position in the sweep sets both legs. 67.0% of filing->done (1524 s of 2276 s) is
pre-READY wait with no measurable split in this clone; and there is no FIX round
and no relayed stall for this row at this freeze (F4).

## Evidence table — audited row t_261213015148afed05

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:48Z (row-id digits `261213015148`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only; no seconds for this row in the brief allocation or in this clone (board not in clone, `.superleader/` gitignored) | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second; the claim->work split |
| E3 | SEEN + READY at | 2026-12-13T02:17:12Z | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`) | the pytest tail text or agent/model seconds on the SEEN note |
| E4 | READY sha / builder tip | no builder sha is quoted anywhere in the payload — its READY stanza defers the sha to the row note (`studies/git11-wave247-landing-1212.md:306-307`); no ref names `burst/t_261213015148afed05` (`git show-ref` empty for the id, measured) | M (absence) | the payload does not self-contain its builder tip; the branch copy is gone from this clone | the builder tip's identity or bytes — strictly less recoverable than the predecessor cut, whose payload quoted `db48c2b` (P) |
| E5 | Landed squash | `9b32b85f28f5eeb870de9389dab2e5b846798df9`, parent `8f3581600d4f59bdc9e0411489c008aaf3bc6c07`, tree `81271eb89e575457d5735324ff1e1b2bd3464279`, author == committer = B4L Fleet, both 2026-12-12T21:26:50-05:00 = 2026-12-13T02:26:50Z, 1 file +314 -0 (`studies/git11-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the destroyed leg, E4) |
| E6 | LANDED note / done_at | sha `9b32b85`, at 2026-12-13T02:29:44Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 174 s, inside the 02:29:07Z-02:29:52Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `3910f88d49d4497825eee4a37e0160106b34bf30` at `9b32b85` == blob at HEAD for the wave247 file; ancestor exit 0 | M | the lander squashed exactly what the current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 commit in `--all` names the row at the 2026-12-13T03:12:50Z freeze (`--grep` = 1 hit, `wc -l` measured); this brief relays no FIX and no stall/BURST attempt for git11 | M + B | a bounded negative for a FIX round after READY at this freeze (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-117` `decide()`) — freeze-stamped because the count decays (F4, S10) | a hub FIX note with no git trace; any failed attempt before the SEEN note; the count at any later freeze |
| E9 | Latencies (subject) | filing->READY 1524 s; READY->squash 578 s; squash->done 174 s; READY->done 752 s (12m32s); filing->done 2276 s (37m56s); pre-READY share 67.0%, READY->done share 33.0% | B + D + M | every leg is a point value (READY and done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=22) | READY span 888 s (19 known: 02:10:16Z-02:25:04Z; main cluster of 17 within 419 s, 02:10:16Z-02:17:15Z, plus the fill20b pair git29/git50 at 02:23:14Z/02:25:04Z) -> squash span 86 s (02:25:34Z-02:27:00Z, all 22) -> done span 45 s (02:29:07Z-02:29:52Z, all 22); git11 is 16th of 19 READY-known (16th of 17 in the main cluster), 18th of 22 in squash and in done orders; queue (n=19) 116-918 s median 751 s, flip (n=22) 172-213 s median 177.5 s, total (n=19) 288-1131 s median 928 s | B + M | the sweep compresses spans (-802 s into squash, -41 s into flip, -843 s overall) and git11's legs are its late-READY position, not a speed | any per-seat speed ranking from these legs (position is set by the READY second) |
| E11 | Refill leg (this fill22 row) | done 02:29:44Z -> probe 02:30:39Z (55 s, OPEN=0) -> probe 02:33:20Z (161 s later, OPEN=0) -> this row filed 2026-12-13T02:36:13Z (D) = 389 s after done, 173 s after probe 2 | B + D | the fill22 wave was filed 173 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave251 table — the 22 allocated seats (READY B where relayed, squash M, done B)

Squash seconds are the committer stamps of the single squash naming each subject row
id, converted to UTC this run; READY and done seconds are the brief relays. Queue =
squash - READY; flip = done - squash; total = done - READY. Rows in squash order —
which is also the done order for all 22 seats (verified this run). READY is not
relayed for the three SL rows (git5/git18/git28), so their queue and total are NIC.
The audited seat is the git11 row.

| Pos | Seat | READY (B) | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | git42 | 02:10:16 | 02:25:34 | 02:29:07 | 918 | 213 | 1131 | `13540f5ca3d5` |
| 2 | git49 | 02:10:25 | 02:25:42 | 02:29:09 | 917 | 207 | 1124 | `fce19d09c99a` |
| 3 | git23 | 02:10:46 | 02:25:53 | 02:29:11 | 907 | 198 | 1105 | `41a098b0c3c0` |
| 4 | git24 | 02:10:55 | 02:26:01 | 02:29:14 | 906 | 193 | 1099 | `f31ebdcf60f0` |
| 5 | git21 | 02:11:51 | 02:26:07 | 02:29:16 | 856 | 189 | 1045 | `391268fd893f` |
| 6 | git22 | 02:12:16 | 02:26:19 | 02:29:18 | 843 | 179 | 1022 | `f50927d4306d` |
| 7 | git30 | 02:12:16 | 02:26:22 | 02:29:20 | 846 | 178 | 1024 | `c3e952e48f67` |
| 8 | git18 | NIC | 02:26:24 | 02:29:22 | NIC | 178 | NIC | `a8822c4da438` |
| 9 | git28 | NIC | 02:26:26 | 02:29:24 | NIC | 178 | NIC | `2c1ba68aace1` |
| 10 | git26 | 02:13:09 | 02:26:29 | 02:29:27 | 800 | 178 | 978 | `aabe60d65153` |
| 11 | git16 | 02:13:58 | 02:26:31 | 02:29:29 | 753 | 178 | 931 | `4b4c063c90b3` |
| 12 | git12 | 02:14:03 | 02:26:34 | 02:29:31 | 751 | 177 | 928 | `8e5d3f8af3d0` |
| 13 | git15 | 02:14:10 | 02:26:36 | 02:29:33 | 746 | 177 | 923 | `593f9616223a` |
| 14 | git20 | 02:14:33 | 02:26:40 | 02:29:35 | 727 | 175 | 902 | `f547624303d3` |
| 15 | git14 | 02:16:01 | 02:26:43 | 02:29:37 | 642 | 174 | 816 | `73a16aff746b` |
| 16 | git17 | 02:16:44 | 02:26:45 | 02:29:39 | 601 | 174 | 775 | `2c82c765cb37` |
| 17 | git19 | 02:16:47 | 02:26:48 | 02:29:42 | 601 | 174 | 775 | `8f3581600d4f` |
| 18 | **git11** | **02:17:12** | **02:26:50** | **02:29:44** | **578** | **174** | **752** | **`9b32b85f28f5`** |
| 19 | git13 | 02:17:15 | 02:26:52 | 02:29:46 | 577 | 174 | 751 | `20f07ba26161` |
| 20 | git5 | NIC | 02:26:54 | 02:29:48 | NIC | 174 | NIC | `4b5d5ae3c2b1` |
| 21 | git29 | 02:23:14 | 02:26:57 | 02:29:50 | 223 | 173 | 396 | `55b3ee0be239` |
| 22 | git50 | 02:25:04 | 02:27:00 | 02:29:52 | 116 | 172 | 288 | `50e7c3a0d496` |

Summary (stdlib `datetime` recomputation over the table): READY span 888 s (n=19
known; main cluster 419 s), squash span 86 s, done span 45 s (span differences
-802 s, -41 s, -843 s overall); queue 116-918 s (range 802 s, median 751 s), flip
172-213 s (range 41 s, median 177.5 s over n=22), total 288-1131 s (range 843 s,
median 928 s). Git11 (`9b32b85f28f5`, 18th in squash and done orders) has queue
578 s, flip 174 s, total 752 s. The queue leg carries 802 s of the 843 s total
range because the earliest READY waits longest for the squash burst; the flip leg
is tight because it is the sweep's note phase after the burst. Two cohort shapes
sit inside the READY span: the main 17 (READY 02:10:16Z-02:17:15Z, queue 577-918 s
median 753 s, total 751-1131 s median 931 s) and the fill20b pair filed later
(git29/git50, READY 02:23:14Z/02:25:04Z, queue 223 s/116 s) — pooling the 888 s
READY span mixes a filing wave with a late pair, while the squash and done spans
(86 s / 45 s) are single-burst quantities. The one READY tie (git22/git30 at
02:12:16Z) resolves in squash order git22 then git30, the same order as the done
notes.

## Findings

- **F1 — Position, not speed, near the tail of the main cluster.** READY->done
  752 s = queue 578 s (READY B -> squash M) + flip 174 s (squash M -> done B) (E9).
  Git11 is the latest READY of the main 17 by one seat (16th of 17; git13 READY 3 s
  later at 02:17:15Z lands 1 s sooner overall, 751 s, because its squash is 2 s
  later at the same 174 s flip). Against the known-19 medians (queue 751 s, total
  928 s) git11 is -173 s / -176 s — mechanically, because a READY at 02:17:12Z
  cannot queue for a burst that starts at 02:25:34Z for more than 578 s (E10). The
  predecessor cut on this seat (n=21) was the median seat at 1040 s; the two must
  not be pooled — sweep size, READY cohort and position all differ.
- **F2 — Span compression with a bimodal READY span.** READY over 888 s collapse
  to an 86 s squash span and a 45 s done span (E10, wave table). Earliest READY
  (git42, 02:10:16Z) mechanically carries the largest queue (918 s) and total
  (1131 s); the latest known READY (git50, 02:25:04Z) the smallest (116 s / 288 s).
  Any ranking of seats by READY->done in a mass sweep ranks their READY second,
  not their speed — and the 888 s READY span itself pools the main cluster (419 s)
  with the late fill20b pair, so even the span must be split by cohort.
- **F3 — The flip leg is sweep pacing, monotone in squash order.** Flip in squash
  order reads 213, 207, 198, 193, 189, 179, 178 x5, 177, 177, 175, 174 x6, 173, 172:
  non-increasing at all 21 steps (measured this run over the wave table). The done
  notes follow the squash burst at roughly 2 s spacing while early squashes are
  6-12 s apart, so the first seats' flips absorb the gap and the tail settles at
  174 s. Flip is therefore an order statistic of the sweep, never a per-seat
  attribute — stronger evidence this cut than the predecessor's range-only claim
  (41 s range here, 28 s at n=21; the value moves with burst spacing, not seats).
- **F4 — First-try, bounded and freeze-stamped; the grep method is decaying.** At
  the 2026-12-13T03:12:50Z freeze exactly one commit in `--all` names the audited
  row (the squash, E5/E8); the brief relays no FIX note and no stall attempt for
  git11, and the gate would have held a FIX-after-READY landing
  (`superleader/land_gate.py:110-117`). But the same grep for git12's audited row
  now returns 2 hits: its squash `8e5d3f8` plus the wave251 audit commit
  `f496f7a3845369098b398e368bc4c6fab2ae060f` (2026-12-13T03:04:14Z, parent this
  clone's HEAD `fead2d08`, on branch `burst/t_261213023614e7ef3e`, S10), whose
  subject names the audited row. Every audit commit that names its subject in the
  subject line permanently inflates that row's future first-try counts; counts are
  only evidence with a freeze stamp and a squash-form subject filter.
- **F5 — Pre-READY share is a filing-wave artefact, never pool it.** Filing->done
  is 2276 s, of which filing->READY is 1524 s (67.0%) (E9) — against 83.8% on this
  seat's predecessor cut, where the row was filed 89 min before READY rather than
  25 min. The share measures when the wave filed the row, not how fast the seat
  worked; its internal split stays NIC in this clone (E2). Publish it beside the
  headline, split by cohort, and never trend it across cuts.
- **F6 — Destroyed builder leg, payload not self-contained.** The audited payload
  quotes no builder sha (E4): its READY stanza defers the sha to the row note
  (`studies/git11-wave247-landing-1212.md:306-307`), the builder object is not
  recoverable here and no branch ref survives. What survives is blob-level: the
  squash blob `3910f88d49d4` equals HEAD's blob for the path (E7). READY sha and
  squash sha remain separate labelled clocks; this cut cannot even name the first.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave241/wave247 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new
evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Freeze-stamp and subject-scope every first-try grep; keep the audited row id out of audit commit subjects.** New this cut (F4): git11's row returns exactly 1 `--grep` hit at the 2026-12-13T03:12:50Z freeze, but git12's audited row already returns 2 — its squash plus audit commit `f496f7a` (2026-12-13T03:04:14Z), whose subject names its subject. An unstamped count taken next cycle will read a landed audit as a second landing attempt and manufacture a FIX round that never happened. Replay form: `git log --all --grep=<row> --format='%H %cI %s'` filtered to the squash subject form, with the freeze instant printed beside the count. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Publish queue, flip, total and the span differences per mass sweep — split by READY cohort — and never rank seats by READY->done.** Proved a third consecutive mass cut, with a new sharpening: queue carries 802 s of the 843 s total range (116-918 s, median 751 s) while flip is non-increasing in squash order at all 21 steps (213 s -> 172 s, F3), i.e. flip is burst pacing, not a seat leg. READY span 888 s pools the main 17 (419 s) with the fill20b pair; squash 86 s -> done 45 s (-843 s) makes git11's 752 s a position (16th READY-known, 18th of 22). Pooling flip across sweep sizes (174 s tail here, 221 s median at n=21, 233 s at n=20) manufactures a trend out of burst spacing. | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Keep the three clocks tiered, and relay a READY second for every seat or mark it NIC explicitly.** This cut is point-valued for git11 only because all three clocks exist (752 s = 578 s + 174 s); the three SL rows (git5/git18/git28) arrived with done and squash measurable but no READY second in the allocation, so 3 of 22 queue legs are NIC and every queue median is n=19, not n=22 (E10). A one-word NIC in the allocation beats a silent gap a reader must discover. | 3 | 5 | 4 | 5 | 4 | **21** |
| 4 | **Report the pre-READY share beside every filing->done headline, split by cohort, never pooled.** 67.0% here (1524 s of 2276 s, E9) vs 83.8% on this seat's predecessor: the share tracks the wave's filing instant, and its internal split is NIC in this clone (E2). A filing->done ranking without the share rewards rows filed late, not rows landed fast. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Keep the payload self-contained before the first push: builder sha and CHECK outputs in the first pushed bytes.** Regressed on this seat: the wave247 payload quotes no builder sha at all (F6, E4) — only the squash blob survives for equality (E7). Ranked last only because predecessor cuts already asked it twice. | 4 | 4 | 4 | 4 | 1 | **17** |

**Winner: rule 1 (23/25) — DO THIS FIRST: freeze-stamp and subject-scope the
first-try grep, and keep audited row ids out of audit commit subjects.** First
executable step: (a) the replay in E8 is the template — the next landing study for
any seat prints its grep count with the wall-freeze instant and filters to squash
subjects (`SL-GOAL`/`SL-` landing forms), so later audit commits cannot inflate it;
(b) audit commits name only their own row id in the subject (this row's commit does);
(c) rules 2-5 are reporting rules on the next landing studies, no code and no new
rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief (t_2612130236131adfce): audited row t_261213015148afed05 SEEN+READY 02:17:12Z done 02:29:44Z [fill21]; the other twenty-one allocations' done seconds and 18 further READY seconds (git5/git18/git28 SL rows relay no READY second); sweep window 02:29:07Z-02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0 identical; scoped landed >=1125 (cycle251); READY remainder git32/git39/git40 pending lander; BURST rows on 404-mirror wait for BRIEF-MIRROR | 2026-12-13 | data (0d) | E3, E6, E9-E11; wave table READY/done columns; F1-F2 |
| S2 | Landed squash `9b32b85f28f5eeb870de9389dab2e5b846798df9` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `8f358160`, tree `81271eb8`, author == committer 2026-12-12T21:26:50-05:00 = 2026-12-13T02:26:50Z, 1 file `studies/git11-wave247-landing-1212.md` +314 -0, blob `3910f88d49d4` == blob at HEAD, ancestor exit 0, no ref names the row branch | 2026-12-13 | tool/git (0d) | E4-E8; F4, F6 |
| S3 | Wave251 squash sequence (tool/git, this clone, 2026-12-13): the twenty-one companion squashes read by `git log --all --grep <row id>` per allocated row (exactly 1 hit each at this freeze, git12 excepted per S10), committer stamps 02:25:34Z-02:27:00Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F3; wave table squash column |
| S4 | Subject payload `studies/git11-wave247-landing-1212.md` (Study date line in that file: 2026-12-13): its identity as this row's vehicle at `:4-9`, predecessor latencies at `:121`, READY stanza deferring the sha to the row note at `:306-307` | 2026-12-13 | tool (0d) | E4, E9; F5-F6; audit-of-audit chain |
| S5 | Predecessor method: `studies/git11-wave247-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=21, span compression, tiered freeze/evidence form, single-squash bounded negative | 2026-12-13 | method (0d) | F1-F3; Ranked conclusion criteria |
| S6 | Mass-sweep method: `studies/git34-wave241-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=20, flip as mass-sweep note-phase wait | 2026-12-13 | method (0d) | F1, F3 |
| S7 | Newest-cycle cohort form: `studies/git48-wave249-landing-1212.md` (Study date 2026-12-13): cohort tables, probe->refill legs, replay-proof CHECK form | 2026-12-13 | method (0d) | E10-E11; wave table shape |
| S8 | Latency bounds discipline: `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10) | 2026-12-10 | method (3d) | leg framing; F1 |
| S9 | Push-path and gate code (tool, this clone): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then `READY <branch> <sha12>` writers); `superleader/land_gate.py:110-117` (`decide()`: newest READY decides, no FIX after it) | 2026-12-13 | tool (0d) | E2-E3, E8; F4 |
| S10 | Grep-decay exhibit (tool/git, this clone, 2026-12-13): audit commit `f496f7a3845369098b398e368bc4c6fab2ae060f` (committer 2026-12-13T03:04:14Z, parent `fead2d08` = this clone's HEAD, adds `studies/git12-wave251-landing-1212.md`, on `burst/t_261213023614e7ef3e`, not an ancestor of HEAD) — its subject names audited row t_2612130151503aa8ea, so `--grep` for that row returns 2 hits where the squash count is 1; `tools/study_freshness_check.py:2-8` (60-day tool / 2-year method thresholds) | 2026-12-13 | tool/git (0d) | E8; F4; Ranked rule 1; CHECK |

Dated tally: S1-S10 = 10 dated sources, every tool/data source inside the 60-day
threshold and every method source inside the 2-year threshold at the 2026-12-13
reference. No number above rests on an invented timestamp: hub seconds without a
relay are NIC (E2, E10), and the builder tip absent from this clone is named,
never filled (E4). Stdlib `datetime` arithmetic (proven math, any age, not
counted) produced every delta, span, median and share above.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill22 brief, cited at its 2026-12-13T02:33:20Z probe and never
re-measured: READY remainder pending the lander (git32/git39/git40, READY
02:27-02:28Z at last scan) plus the BURST404 claimed remainder (fill3g/fill20b/
fill4e mirrors); a claimed row whose brief reports 404 waits for BRIEF-MIRROR
rather than rebuilding the brief; scoped landed >=1125 (cycle251). None of these
is this row's work and none is re-counted here.

## Risks

- Hub instants (the READY 02:17:12Z, the done_at 02:29:44Z, both probes, the
  twenty-one companions' relays, scoped landed) are brief-relayed, not read from
  a live board this run.
- The builder tip is not quoted by the payload and the object is absent in this
  clone (E4); "first-try" is a bounded negative about FIX rounds at the stated
  freeze, not a push count, and the push count is NIC.
- The first-try grep count decays by construction (F4): any later reader
  re-running E8's replay without the freeze stamp will get a larger number for
  rows whose audits have since landed naming them.
- Filing instants rest on the row-id decode (S1 allocation ids); the pre-READY
  share inherits that proxy, and its internal split is NIC (E2).
- The git22/git30 READY tie at 02:12:16Z makes READY positions 6-7 order-dependent
  on the tie-break; git11's position (16th READY-known, no tie at 02:17:12Z) is
  unaffected.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave251-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave251-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-10 or later).
- Replay proofs: `git log --all --grep=t_261213015148afed05 --oneline` (1 line at
  the 2026-12-13T03:12:50Z freeze; see F4 on decay);
  `git rev-parse 9b32b85:studies/git11-wave247-landing-1212.md` ==
  `git rev-parse HEAD:studies/git11-wave247-landing-1212.md`;
  `git merge-base --is-ancestor 9b32b85 HEAD` (exit 0);
  `git show-ref` names no ref for `t_261213015148afed05`.
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one
  markdown file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave251-landing-1212.md
41
$ python3 tools/study_freshness_check.py studies/git11-wave251-landing-1212.md
studies/git11-wave251-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 81.69s (0:01:21) (checker sub-agent run: same counts, exit 0)
```

## READY

READY: branch `burst/t_2612130236131adfce`; sha recorded on the row note with the
CHECK outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed
sha `9b32b85f28f5eeb870de9389dab2e5b846798df9` (git-measured, ancestor of HEAD,
blob-equal). The harness-written `opencode.json` modification present in this
worktree is outside this row's FILES and is not staged by this row.

## FILES

- studies/git11-wave251-landing-1212.md (new; the only file this row adds).
