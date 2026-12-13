# git41 wave259 landing 1212: auditing my own fill22b row t_261213035725c49fa1 (the wave256 study) — SEEN+READY 2026-12-13T04:10:52Z, squash `e4108885` 04:27:13Z, done 04:30:47Z — READY->done 1195 s as a point (981 s READY->squash + 214 s squash->done), 569 s below the 1764 s median of 25, position 22 of 25 in squash and done order (tied 21st in READY order at 04:10:52Z with git49), span differences -903 s (READY->done) and -37 s (squash->done), filed->done 2002 s with 49.0% in READY->squash

Study date: 2026-12-13
Seat: git41 · Audited row: t_261213035725c49fa1 (SL-GOAL fill22b study row, cycle256;
its payload is `studies/git41-wave256-landing-1212.md`) · This (fill25) row:
t_261213044744182976
Slug: `git41-wave259-landing-1212.md` · File: `studies/git41-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave256-landing-1212.md` (squash
`e41088853e46efcc76270b8621c59105e22c29a4`, 1 file +356 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave259-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git41-wave259-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. This row's
own brief was readable in the task text, so no BRIEF-MIRROR wait triggered for this
row. Stand-down check was also the red run of this row's CHECK: the brief's
`grep -cE` on the absent file exited 2 before the first write (measured this run).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements); the
  burst_lander landed git rows (done_at 04:29:42Z-04:30:55Z on 2026-12-13, the sweep
  this row audits; the twenty-five allocation `done_at` values below span that same
  window), leader probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z each OPEN=0
  (identical zero-set), scoped landed >=1229 (cycle259); other open rows: READY
  remainder pending lander (git23, git24, git25, git26, git28, git30, git34, git43,
  git48, 9 seats, plus git37 SEEN 04:29:14Z), BURST rows claimed/todo on the
  404-mirror (fill22b/fill7e briefs).
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z — a later fill22b squash
  (git37-wave256), not the last audited squash, so the audited segment below is an
  ancestor segment of HEAD (every allocated squash's parent is the previous commit
  in the segment, checked for all twenty-five this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:43Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops the event `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**n/p** = not published in this clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git41-wave256-landing-1212.md:46-87`.

- ASKS: audit my own just-landed fill22b row t_261213035725c49fa1 (brief: SEEN+READY
  04:10:52Z, done 04:30:47Z, [fill22b]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, its place in the cycle259 sweep of
  twenty-five, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave252 -> wave256 -> this file) and its
  span-difference form, instead of rebuilding the method. What is new here, against
  wave256: (a) the twenty-five allocated squashes are exactly consecutive (25 commits,
  0 ride-alongs), where wave256's segment held two ride-alongs; (b) all 25 seats relay
  a usable READY second this cycle (wave256: 20 of 22), but only 3 of 25 relay a
  builder-sha prefix; (c) git41 shares its READY second 04:10:52Z with git49 — the
  one apparent READY-order inversion is a tie the squash clock breaks; (d) the
  audited builder branch ref and its payload-named builder commit are NOT in this
  clone this run (wave256 found its audited row's ref surviving), so the builder-tip
  leg is n/p here and first-try grading drops back to the bounded form.
- DATA: (a) brief clocks (B): SEEN+READY 04:10:52Z, done 04:30:47Z, probes
  04:42:03Z / 04:44:14Z OPEN=0, scoped landed >=1229 cycle259, twenty-five
  allocations with `done_at` and READY seconds for all twenty-five, 12-char
  builder-sha prefixes for git12 (`1fc2c0d5987f`), git20 (`bebf41659158`) and git47
  (`44840c12a075`) only; (b) measured in this clone (M): squash `e4108885` (parent
  `5b6183ca` git49, tree `f341c59b`, author == committer, both
  2026-12-12T23:27:13-05:00 = 2026-12-13T04:27:13Z, 1 file +356), blob `b12c385e`
  at the squash == blob at HEAD, audited branch ref absent, payload-named builder
  commit `fcd38227` absent (`cat-file` exit 1), exactly 1 squash per allocated row,
  each touching exactly 1 path (15 wave255 vehicles + 10 wave256 vehicles); (c) the
  25-commit segment `c4d3a916^..d1136446` (04:25:33Z-04:27:23Z) read the same way
  (table below), plus a producer-row sweep over the twenty-five vehicles.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) sweep table for the 25 allocated seats in squash order, parent links checked;
  (4) latency decomposition (filed / READY / squash / done) with both span
  differences and the git41/git49 READY tie named; (5) first-try bounded negative,
  checked against branch-ref and builder-object presence; (6) producer-row sweep;
  (7) sources; (8) ranked lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha,
  sweep table (25 allocated in an exactly-consecutive 25-commit segment), point
  latencies (807 s + 981 s + 214 s; READY->done 1195 s), span differences -903 s
  and -37 s, 8 dated counted sources, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill22b row t_261213035725c49fa1 (the wave256 study payload) posted SEEN+READY at
2026-12-13T04:10:52Z and landed in the cycle259 sweep at 04:30:47Z. What does its note
chain prove, how long was READY->LANDED, was it first-try, where did it sit in the
sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 1195 s as a *point value* (READY->squash
981 s + squash->done 214 s), 569 s below the 1764 s median of all 25 seats — 22nd of
25 in squash and done order, tied 21st in READY order (git41 and git49 both relay
04:10:52Z; the squash clock breaks the tie git49 first). 49.0% of filed->done
(981 s of 2002 s) is the READY->squash drain wait. The two span differences are
-903 s (done span 73 s minus READY span 976 s) and -37 s (done span 73 s minus
squash span 110 s), so the READY->done fall from first seat to last is span
arithmetic, not seat speed. No seat is excluded this cycle — all 25 relay a READY
second (F4). No FIX round is in evidence, in the bounded sense of E11 — and unlike
wave256, the builder ref/commit do not survive in this clone (E2/E6/E7).

## Evidence table — audited row t_261213035725c49fa1

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:25Z (row-id digits `261213035725`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no claim second in this clone (board not in clone, `notes_of` drops `at`, `burst/supervisor.py:102-106`); the builder branch ref `refs/remotes/origin/burst/t_261213035725c49fa1` is absent this run (`rev-parse --verify` finds nothing) — unlike wave256, where the audited row's ref survived | n/p + M (ref absent) | the seat claimed and pushed this row's branch (the squash exists, E8) | the claim second; the pickup-to-work split of the 807 s leg; any builder tip |
| E3 | BURST-404 / BRIEF-MIRROR wait | the vehicle's own stand-down line says this row's brief was readable, so no BRIEF-MIRROR wait triggered (`studies/git41-wave256-landing-1212.md:13-18` at its squash); the fill25 brief's 404-mirror note concerns other BURST rows, and the git41 allocation line relays no mirror leg | P + B | the row was not mirror-stuck | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`); instance relayed jointly with READY at 04:10:52Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T04:10:52Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_261213035725c49fa1` (code form `burst/supervisor.py:538` writes branch + 12-char sha from branch HEAD) — this brief's git41 allocation relays no sha (only git12, git20, git47 of 25 relay one, F4); the vehicle's READY block instead names the first-added commit `fcd38227f54f7270a2e00e61967a36a4cac3f1cb` (`studies/git41-wave256-landing-1212.md:314-316`), but that object is absent in this clone (`cat-file -e` exit 1, E7) and the branch ref is absent (E2) | B (at) + M (subject/code `:538`, ref/object absence) + P (first-added sha string) | the gate was satisfied at 04:10:52Z; the 12-char form the hub note carried is the code's form | the exact 12-char string the hub READY note carried (n/p in clone); the builder tip at READY time, which is not replayable this run |
| E7 | Builder commits | `git log --all` on the vehicle path names exactly 1 commit this run: the squash `e4108885` (E8); the payload-named builder commit `fcd38227` is not reachable in this clone (`cat-file -e` exit 1) — so no builder-commit sequence (first commit / restate shape) can be replayed here, unlike wave256's E7 | M | what is absent in this clone, stated as absence | the builder commit count, their seconds, or a restate habit for this row |
| E8 | Landed squash | `e41088853e46efcc76270b8621c59105e22c29a4`, parent `5b6183ca` (git49), tree `f341c59b`, author == committer = landing bot, both 2026-12-12T23:27:13-05:00 = 2026-12-13T04:27:13Z, 1 file `studies/git41-wave256-landing-1212.md` +356 -0, blob `b12c385e` == blob at HEAD, 22nd of the 25 allocated squashes (F3) | M | the row's payload, identity and single file | the builder head it squashed (builder tip n/p, E6/E7) |
| E9 | LANDED note / done_at | sha `e4108885`, at 2026-12-13T04:30:47Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 214 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle producer row `t_261213035725c49fa1` appears 3 times in the file at its squash, at lines 6, 290, 314 (header first) | M (at `e4108885`) | the payload signs its own row correctly, in the header | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row and it touches exactly 1 path (E8, swept over all twenty-five allocations this run); the gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) — but no hub FIX note stream is in this clone and the builder commits are unreplayable here (E7), so the absence is graded in the bounded form, weaker than wave256's ref-backed form | M + B | a bounded negative: no FIX round in evidence after READY | a hub FIX note with no git trace; any pre-READY restate shape |
| E12 | Latencies (all point values) | filed->READY 807 s (40.3%); READY->squash 981 s; squash->done 214 s; READY->done 1195 s; filed->done 2002 s. Identity 981 + 214 = 1195 closes exactly | D + B + M | every leg is single-clock; the split 807 / 981 / 214 is the honest form (40.3% / 49.0% / 10.7% of filed->done) | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill25 row) | done 04:30:47Z -> probe 04:42:03Z (676 s, OPEN=0) -> probe 04:44:14Z (807 s after done; probe interval 131 s, OPEN=0) -> this row filed 2026-12-13T04:47:44Z (D, row-id digits `261213044744`) = 210 s after probe 2 | B + D | the fill25 wave was filed 210 s after the second identical OPEN=0 probe (7 s later than wave256's 203 s refill lag — stated as a difference of lags, not a speed) | the trigger instant inside the probe->file interval |

## Wave position — cycle259 sweep, twenty-five allocated seats (exactly-consecutive 25-commit segment)

`git rev-list --reverse c4d3a916^..d1136446` bounded by the brief's done window gives
**25** commits (tier M, this run): exactly the twenty-five allocated squashes, no
ride-alongs. Every allocated squash's parent is the previous commit in the segment
(checked for all twenty-five; the first's parent is `b921d1c7`, outside the segment).
The last allocated squash `d1136446` (git39) is not HEAD (HEAD `aa0879d1` is a later
git37-wave256 squash). Tier M squash stamps (converted from `-05:00`), tier B
`done_at` and READY seconds from this brief. Times are 2026-12-13 UTC. Lags are
stdlib `datetime` arithmetic recomputed this run. git41 is 22nd of 25 in squash and
done order, and tied 21st in READY order (git49 shares 04:10:52Z, F2).

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | R->S s | S->D s | R->D s |
|---:|---|---|---|---|---|---:|---:|---:|
| 1 | git27 | `c4d3a916` | 04:25:33 | 03:55:16 | 04:29:42 | 1817 | 249 | 2066 |
| 2 | git19 | `bae33271` | 04:25:36 | 03:55:34 | 04:29:45 | 1802 | 249 | 2051 |
| 3 | git47 | `25ec8af0` | 04:25:39 | 03:55:39 | 04:29:48 | 1800 | 249 | 2049 |
| 4 | git32 | `38e1ddd1` | 04:25:45 | 03:55:51 | 04:29:52 | 1794 | 247 | 2041 |
| 5 | git12 | `9ba8085b` | 04:25:53 | 03:56:04 | 04:30:00 | 1789 | 247 | 2036 |
| 6 | git20 | `9bf31d6e` | 04:26:01 | 03:56:19 | 04:30:07 | 1782 | 246 | 2028 |
| 7 | git46 | `19888981` | 04:26:05 | 03:56:28 | 04:30:11 | 1777 | 246 | 2023 |
| 8 | git33 | `ad849b2c` | 04:26:14 | 03:56:32 | 04:30:14 | 1782 | 240 | 2022 |
| 9 | git38 | `4bbdce56` | 04:26:20 | 03:56:37 | 04:30:16 | 1783 | 236 | 2019 |
| 10 | git35 | `1b0c9e2c` | 04:26:22 | 03:57:05 | 04:30:19 | 1757 | 237 | 1994 |
| 11 | git40 | `9cc53946` | 04:26:24 | 03:57:49 | 04:30:21 | 1715 | 237 | 1952 |
| 12 | git15 | `d2c9db86` | 04:26:27 | 03:59:46 | 04:30:23 | 1601 | 236 | 1837 |
| 13 | git13 | `544e2e41` | 04:26:31 | 04:01:01 | 04:30:25 | 1530 | 234 | 1764 |
| 14 | git45 | `834b6c4f` | 04:26:35 | 04:01:50 | 04:30:28 | 1485 | 233 | 1718 |
| 15 | git14 | `6268c63e` | 04:26:43 | 04:01:54 | 04:30:31 | 1489 | 228 | 1717 |
| 16 | git44 | `fa3c44ac` | 04:26:52 | 04:08:54 | 04:30:33 | 1078 | 221 | 1299 |
| 17 | git11 | `66df4831` | 04:26:56 | 04:09:33 | 04:30:35 | 1043 | 219 | 1262 |
| 18 | git36 | `bf40ec7a` | 04:27:02 | 04:09:38 | 04:30:38 | 1044 | 216 | 1260 |
| 19 | git18 | `050ff9d4` | 04:27:06 | 04:10:14 | 04:30:40 | 1012 | 214 | 1226 |
| 20 | git22 | `2b8bdf02` | 04:27:09 | 04:10:49 | 04:30:42 | 980 | 213 | 1193 |
| 21 | git49 | `5b6183ca` | 04:27:11 | 04:10:52 | 04:30:45 | 979 | 214 | 1193 |
| **22** | **git41** | **`e4108885`** | **04:27:13** | **04:10:52** | **04:30:47** | **981** | **214** | **1195** |
| 23 | git21 | `758ab552` | 04:27:16 | 04:11:20 | 04:30:49 | 956 | 213 | 1169 |
| 24 | git31 | `eb18fdca` | 04:27:18 | 04:11:24 | 04:30:51 | 954 | 213 | 1167 |
| 25 | git39 | `d1136446` | 04:27:23 | 04:11:32 | 04:30:55 | 951 | 212 | 1163 |

Derived sweep numbers (all recomputed this run): squash span **110 s**
(04:25:33Z-04:27:23Z, all 25), done span **73 s** (04:29:42Z-04:30:55Z, all 25),
squash->done span difference **-37 s** (73 - 110: the first lag 249 s minus the last
212 s = 37 exactly). READY span over all 25 is **976 s** (03:55:16Z-04:11:32Z) and
the matching done span is **73 s**, so the READY->done span difference is **-903 s**
(73 - 976: the first latency 2066 s minus the last 1163 s = 903 exactly). Squash
order equals done order for all 25 (0 inversions). READY order equals both except
for the one tied pair: git41 and git49 both relay READY 04:10:52Z, and the squash
clock breaks the tie git49 (04:27:11Z) before git41 (04:27:13Z) — so with the tie
named there are 0 strict inversions, and 1 apparent inversion if the tie is broken
by allocation order instead. READY->done over all 25: minimum 1163 s (git39),
median 1764 s, maximum 2066 s (git27); git41's 1195 s is the 6th smallest and
569 s below the median. READY->squash: 951 s (git39) to 1817 s (git27), median
1530 s; git41's 981 s is 549 s below that median. Squash->done: 212 s to 249 s,
median 234 s; git41's 214 s is 20 s below that median. Filed->READY: median 832 s;
git41's 807 s is 25 s below it.

## Findings

**F1 — Both span differences are negative; git41's short READY->done is drain
position, not seat speed (1195 s = median 1764 s - 569 s).**
By construction, first latency minus last latency equals the span difference: for
READY->done, 2066 - 1163 = 903 s = 976 s READY span compressed to a 73 s done span;
for squash->done, 249 - 212 = 37 s = 110 s squash span compressed to 73 s. git41
sits 22nd of 25 in squash/done order (tied 21st in READY order), so its 1195 s is
near the short end because the drain reached it late, not because the seat was fast:
its own seat-side leg (filed->READY 807 s) is only 25 s below the 832 s median.
Quoting a rank or a median gap without the span differences would still manufacture
a "fast" seat out of drain position.

**F2 — FIFO held for all 25, with one READY-second tie; the tail squash->done is a
near-constant ~213 s flush.**
Done order equals squash order for all 25 (0 inversions). The only apparent
READY-order inversion is the git41/git49 tie at 04:10:52Z, broken consistently by
both later clocks (git49 squash 04:27:11Z/done 04:30:45Z before git41
04:27:13Z/04:30:47Z). From git22 (20th) to git39 (25th), squash->done spans only
212 s-214 s — after the lander squashes, the row leaves the seat after a flush of
about three and a half minutes regardless of which seat built it. The early seats'
249 s lags are the flush starting at the first done stamp 04:29:42Z, not seat time.
The honest split for any seat is therefore READY->squash (drain wait) versus
squash->done (flush), never the pooled READY->done as a speed figure.

**F3 — This sweep's segment is exactly the 25 allocated squashes: no ride-alongs,
unlike wave256's 24-commit segment with two.**
The segment `c4d3a916^..d1136446` contains 25 commits and every one is an allocated
squash (tier M); every parent link is direct (checked for all 25). The last
allocated squash is not HEAD. "22nd of 25" needs no segment bound this cycle
beyond naming the segment — the population named and the segment coincide, which
wave256 could not claim. A future sweep must still bound its segment before quoting
positions, because whether ride-alongs exist is measured, not assumed.

**F4 — Relay completeness improved on READY seconds (25/25, all pass
filed < READY < done) but builder-sha prefixes reach only 3/25.**
Validation (tier D+B): all 25 relayed READY seconds satisfy filed < READY < done on
their own row clocks (every filed->READY and READY->done leg is positive) — no seat
had to be excluded this cycle, unlike wave256's git4/git37. But a 12-char
builder-sha prefix is relayed for only git12 (`1fc2c0d5987f`), git20
(`bebf41659158`) and git47 (`44840c12a075`); git41's own sha is payload- and
code-form-only (E6), and its named builder commit is absent in this clone (E7).
The git41/git49 tie at 04:10:52Z also shows the relay's second precision is the
limit: two seats genuinely posted READY within the same relayed second, so any
READY-order claim finer than the tie is invented. The relay habit exists
seat-by-seat; it is not yet validated seat-by-seat.

**F5 — 49.0% of this row's age is drain wait; the seat-side leg is 40.3%.**
Filed->READY is 807 s of the 2002 s filed->done (40.3%); READY->squash is 981 s
(49.0%, drain wait); squash->done is 214 s (10.7%, flush). Against the previous
cycle's audited row for this seat (37.2% / 57.1% / 5.7%, tier P+D), the drain-wait
share fell because this row reached READY later in a compressed READY span and its
squash came sooner after READY — not because seat work changed shape. Quoting
"33 minutes to land" would charge git41's own 13 minutes of study work (filed
03:57:25Z to READY 04:10:52Z) to the landing system, and quoting READY->done
1195 s as seat speed would charge the 981 s drain wait to the seat. The split,
never the pool, is the honest form.

**F6 — Bounded first-try with a producer sweep clean 25/25, but builder replay
regressed this run: ref and named commit absent.**
Exactly one squash names each of the twenty-five allocated rows (swept this run,
tier M); all 25 vehicles touch exactly one path each (15 wave255 + 10 wave256
study files). For git41 the builder commits cannot be replayed in this clone (E7):
the branch ref is absent (E2) and the payload-named builder commit `fcd38227` is
absent (`cat-file` exit 1) — the opposite of wave256, where the previous audited
row's ref survived with tip `43f56fc5` in-clone. Ref survival is therefore
clone-and-time dependent, never a standing property to cite without re-measuring.
Producer-row sweep over the 25 vehicles at their squashes (tier M): every vehicle
names its producer row id in the file at least once — 0 producer-absent vehicles
(wave256 had one non-study exception). git41's own vehicle is clean (E10: header
line 6, 3 hits). The gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`),
so the bounded negative in E11 stands for all 25 in the same limited form.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a false ranking), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote both span differences and name any READY tie before any comparison: core READY->done span difference -903 s (73 s minus 976 s, so the 2066 s -> 1163 s fall is arithmetic) and squash->done -37 s (73 s minus 110 s), and name the git41/git49 READY tie at 04:10:52Z (squash breaks it git49 first) — because ranking the tie by allocation order manufactures an inversion, and ranking by READY->done manufactures a fast seat from drain position (F1, F2).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split filed->READY from READY->squash from squash->done in every landing report, never a pooled time-to-land: this row is 807 s / 981 s / 214 s (40.3% seat-side, 49.0% drain wait, 10.7% flush), and the pooled 2002 s misattributes both the seat's work and the drain wait (F2, F5).** | 5 | 4 | 5 | 5 | **19** |
| 3 | **Sanity-validate every relayed allocation leg before use — filed < READY < done on the row's own clocks, and count what the relay carries: this cycle all 25 READY seconds pass and none is excluded, but a builder-sha prefix reaches only 3/25 (git12, git20, git47) (F4, E6).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Bound the chain segment before quoting positions: name the 25-commit segment `c4d3a916`..`d1136446` and measure whether ride-alongs exist (this cycle 0; wave256 had 2), because the population named decides the position (F3).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade "first-try" only in the bounded form — squash count + touched paths + producer sweep — and re-measure branch-ref/object presence before calling a sha replayable or lost: git41's ref and named builder commit are absent this run (E2/E7), while the 25/25 producer sweep is clean (F6).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -903 s and -37 s span differences
(and name the git41/git49 READY tie) before ranking any cycle259 seat by READY->done
or lag, because at -903 s the latency fall is span arithmetic and the tied pair has no
READY order to invert.** Rule 2 lands next (tied 19 with rule 3, ordered first because
it keeps the 49.0% drain-wait share from being read as seat time): the split is
already computed for every seat in the table above. Rule 3 closes the relay legs:
this cycle it would flag the 22 missing builder-sha prefixes before the brief
shipped, even though every READY second passed. Rules 4-5 are the cheap hygiene
pair (name the segment and measure ride-alongs; bounded grading + ref-presence
re-measurement).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill25 brief (row t_261213044744182976): twenty-five allocations with done_at 04:29:42Z-04:30:55Z, READY seconds for all twenty-five (git41/git49 tied at 04:10:52Z), builder-sha prefixes for git12 (`1fc2c0d5987f`), git20 (`bebf41659158`), git47 (`44840c12a075`) only, git41 SEEN+READY 04:10:52Z done 04:30:47Z; probes 04:42:03Z/04:44:14Z OPEN=0; scoped landed >=1229 (cycle259) | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; wave table; F1, F2, F4, F5 |
| S2 | git replay this session at HEAD `aa0879d1`: 25-commit segment `c4d3a916` -> ... -> `d1136446` (04:25:33Z-04:27:23Z, 0 ride-alongs, HEAD is a later git37-wave256 squash), audited squash `e41088853e46efcc76270b8621c59105e22c29a4` (parent `5b6183ca`, tree `f341c59b`, 1 file +356, blob `b12c385e` == HEAD, branch ref absent, named builder commit `fcd38227` absent exit 1, 1 squash + 1 file per allocated row, producer sweep 25/25) | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; wave table; F1, F2, F3, F6 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave256-landing-1212.md` (squash `e4108885`, study date 2026-12-13): brief-readable stand-down lines 13-18, READY block lines 314-316 naming builder sha `fcd38227f54f7270a2e00e61967a36a4cac3f1cb`, span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E3/E6/E7/E10; F1, F5, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops event `at` `:102-106`, SEEN writer `:537`, READY writer `:538` (branch + 12-char sha) | 2026-12-12 | tool (60d) | E2/E5/E6; F4 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after READY holds (`:134-137`), READY sha must match branch head when given (`:139-143`) | 2026-12-09 | tool (60d) | E11; F6 |
| S6 | method: span-difference and fused-second precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12, line 3): READY->done as a point value from a fused SEEN+READY second, span difference explaining a latency fall by construction, bounded first-try grading | 2026-12-12 | method (2y) | E12 form; F1, F2, F6 |
| S7 | method: row-id filing decode and leg definitions — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10 (lines 147-148); READY/re-READY and LANDED-commit/note term definitions | 2026-12-11 | method (2y) | E1/E12/E13; F5 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not counted),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave259-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave259-landing-1212.md` -> exit 0, `dated=17`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (measured this session by the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.
- CHECK output (measured, not claimed): `27` dated-pattern lines; freshness exit 0 `dated=17`; suite summary above; first commit stat = 1 file, this studies file only.

## READY

READY: branch `burst/t_261213044744182976`; sha
`ca4a574e922667b41442e4a87c4659851c645bf7` — the commit that first added this file
alone (one file +358).
CHECK output: brief CHECK **27** >= 5 required; freshness exit 0 `dated=17` no
STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A restating
commit carries those outputs, so the first commit is not this row's tip.
The audited row's own READY leg is E6/E12 above: SEEN+READY
2026-12-13T04:10:52Z -> squash `e4108885` 04:27:13Z -> LANDED 04:30:47Z,
1195 s — which is why rule 1 ranks first: at the -903 s span difference (and with
the git41/git49 READY tie named) the sweep's latency fall is position arithmetic,
and this cycle the segment is exactly the 25 allocated squashes (F3).

## FILES

- studies/git41-wave259-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the twenty-five READY seconds, the twenty-five `done_at` values, the
  probes, scoped landed >=1229) are brief-relayed, not read from a live board this
  run; the squash stamps are the only git-side instants in the wave table.
- SEEN and READY are relayed jointly; if the hub stamped them at different seconds
  the 1195 s leg inherits the relay's precision (second values assumed exact as
  relayed). The claim second and AGENT-PULSE leg are n/p (E2/E4). The exact 12-char
  READY string on the hub note is n/p in this clone (E6).
- The git41/git49 READY tie is genuine at relay precision: both seats relay
  04:10:52Z. Any READY->squash or READY->done comparison between them inherits that
  tie; only the squash/done clocks separate them (F2).
- The audited row's builder tip is not replayable in this clone (ref absent, named
  commit absent, E2/E7). That absence is measured this run only; the objects may
  exist on another clone or ref, and no claim is made beyond this clone. First-try
  grading for git41 is therefore the bounded form (E11), weaker than a ref-backed
  replay.
- The segment bound `c4d3a916^..d1136446` is defined by this brief's done window
  (04:29:42Z-04:30:55Z) cross-read against parent links; a ride-along whose
  `done_at` fell outside that window would not be in the allocated twenty-five by
  construction, so the sweep is the brief's twenty-five inside the measured
  segment, not a claimed complete census of everything the lander touched that
  night. (Measured: the segment contains exactly the 25 allocated squashes — F3.)
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  squash blob; a vehicle naming its row only in a coded or abbreviated form would
  read as 0 hits (none did this cycle — F6).
- The pre-existing harness edit to `opencode.json` (present before this row's first
  edit, ` M opencode.json` in `git status --porcelain`) is not this row's work and is
  left unstaged; no key, token or account name is read, written or committed by this
  row.
