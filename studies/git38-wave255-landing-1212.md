# git38 wave255 landing 1212: auditing my own fill15 row t_261213025238934b96 — SEEN+READY 03:12:37Z (exact, no sha relayed), squash `d006acb` 03:28:50Z, done 03:32:56Z — READY->done 1219 s as a point (973 s READY->squash + 246 s squash->done), filed->done 2418 s with 49.6% pre-READY, position 20 of 23 in squash order = done order (READY order over 21 valid = same order, with git32's stale relay -1515 s before filing and git6's unrelayed READY named NIC), span difference -137 s

Study date: 2026-12-13
Seat: git38 · Audited row: t_261213025238934b96 (SL-GOAL fill15 study row, cycle252
replacement; its payload is `studies/git38-wave252-landing-1212.md`) · This (fill23)
row: t_2612130342344027c1
Slug: `git38-wave255-landing-1212.md` · File: `studies/git38-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave252-landing-1212.md` (squash
`d006acb54c199c8dfddbbcaa8551c96c7c04cb9a`, 1 file +283 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:48:44Z this run)

`test -e studies/git38-wave255-landing-1212.md` -> ABSENT before this row's first write;
no `wave255` slug exists in `studies/` for any seat (measured this run); brief CHECK red
before the write (grep exit 2, file absent). No row landed this slug first, so nothing
is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements for the seats
  zeroed by the 03:31-03:33Z sweep wave); burst_lander done window
  03:31:45Z-03:33:11Z, leader probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z
  each OPEN=0 (identical zero-set), scoped landed >=1167 (cycle255). This worktree
  branch is `burst/t_2612130342344027c1` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`, committer
  2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z (tier M).
- Repo freeze (tier M): HEAD `d55de4eb` (above), which is itself the trailing squash
  after the 23 allocated squashes of this wave; the audited squash `d006acb` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:48:44Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:7-8`, and `notes_of`
drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled. There is no **B~** here for git38: this
brief relays its READY second exact (03:12:37Z, no tilde) — but the git32 line relays a
second that predates that row's filing, so git32's READY is tier B-invalid, not B~
(E9/F6), and git6's READY second is not relayed at all (NIC, E3).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave252-landing-1212.md:45-90`.

- ASKS: audit my own just-landed fill15 row t_261213025238934b96 (brief: SEEN+READY
  03:12:37Z, done 03:32:56Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave255 sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave249 payload -> wave252 payload -> this
  file) instead of rebuilding the method. What is new here: (a) the 23 allocated
  squashes sit in a 25-commit stream slice with exactly two extras — the git1-wave246
  interleave between git33 and git45 and the git5-wave251 trailing squash at HEAD
  after git46; (b) one allocated READY second (git32, 02:27:17Z, sha `8051b83c575f`) is
  ordering-impossible again — it predates that row's decoded filing (02:52:32Z) by
  1515 s and is byte-identical to the predecessor wave's git32 relay, so it must be
  quarantined from every cohort statistic, and git6's READY second is unrelayed (NIC);
  (c) squash order = done order over all 23, and = READY order over the 21 valid
  seconds; (d) git38's READY->done 1219 s is exactly the 21-seat valid median (1219 s)
  purely by sweep arithmetic (780 s wait-to-first-squash + 193 s position + 246 s
  flip lag).
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:12:37Z with no READY sha on the
  git38 allocation line (sha relayed only for git10 `b099be323ab1` and for git32's
  stale `8051b83c575f`), done 03:32:56Z; the other 22 allocations' done seconds and
  READY seconds (21 valid, git32 stale, git6 unrelayed) tabled below; sweep done window
  03:31:45Z-03:33:11Z; probes 03:36:21Z/03:39:10Z OPEN=0; scoped landed >=1167
  cycle255; (b) measured in this clone (M): squash `d006acb` (parent `121bf447` git27,
  tree `c57b940b`, author == committer, both 2026-12-12T22:28:50-05:00 =
  2026-12-13T03:28:50Z, 1 file +283), blob `b65f70184e10` at `d006acb` == blob at HEAD
  for the wave252 file (0-line diff, ancestor exit 0), `f09ef1db..HEAD` = exactly 25
  commits (23 allocated + git1 interleave + git5 trailing), payload READY sha
  `ad1830a0...` fatal to `git cat-file`, subject branch absent local and among 186
  branch lines (0 named `025238934b96`); (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave255 table for the 23 allocated seats with squash stamps, span differences and
  order identity, git32 quarantined and git6 named NIC; (4) chain decomposition
  (filed / READY / squash / done, shares named); (5) first-try bounded negative and the
  two-sha join graded as in wave252; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave255 table
  (23 seats, orders identical over valid seconds, span difference -137 s), chain legs
  point-valued (1199 s / 973 s / 246 s; READY->done 1219 s), FIX verdict bounded,
  git32 anomaly quarantined with its -1515 s proof, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill15 row t_261213025238934b96 (the wave252 study payload) reached SEEN+READY at
03:12:37Z and flipped done at 03:32:56Z in the 03:31-03:33Z sweep. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 23-seat sweep, and what should the
fleet do first?

Answer in its own terms: READY->done is 1219 s as a *point value* (this brief relays the
READY second exact, and git38's ordering is valid), split 973 s READY->squash (79.8%, of
which 780 s is wait for the sweep's first allocated squash at 03:25:37Z and 193 s is
position) + 246 s squash->done; 49.6% of filed->done (1199 s of 2418 s) is pre-READY
whose claim/work split is NIC; squash order, done order and (for the 21 valid relayed
seconds) READY order are the same order — git38 is 20 of 23 in squash/done and 18 of
21 in valid READY (git32's stale second excluded ahead of it, git6 unrelayed before
it), its 246 s lag sits in a 231-368 s band falling by span arithmetic (squash span
216 s, done span over the 23 allocated 79 s, difference -137 s), and its 1219 s
READY->done is exactly the 21-seat valid median (1219 s) because its READY second is
the median region's own; the two breaks in the relayed READY order are git32, whose
relayed READY second (02:27:17Z) predates its row's filing (02:52:32Z, D) by 1515 s
and is the previous wave's git32 second+sha verbatim (excluded from every cohort
number below), and git6, whose READY second this brief does not relay at all (NIC);
and there is no FIX round in evidence — one squash names the row (E8).

## Evidence table — audited row t_261213025238934b96

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:38Z (row-id digits `261213025238`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR/AGENT-PULSE leg | no carrier in this clone: board gitignored (`.gitignore:7-8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no claim second and no BURST/MIRROR/PULSE note for git38; subject branch `burst/t_261213025238934b96` absent local and among 186 branch lines (0 named `025238934b96`, measured) | NIC + B (absence) | the seat claimed it between filing and SEEN+READY, by construction | any 404/mirror/pulse leg; the claim/work split of the 1199 s pre-READY leg |
| E3 | SEEN + READY at / sha | 03:12:37Z exact (no `~`), no sha relayed on the git38 allocation line (sha relayed for git10 `b099be323ab1` and git32's stale `8051b83c575f` of the 23; git6's READY second unrelayed) | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha `[:12]` at `:538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E4); git6's READY second |
| E4 | Builder commits | payload READY stanza (`studies/git38-wave252-landing-1212.md:277`, tier P): first-add sha `ad1830a0389c5cb827bdbd67549c3dc4ad192387`, "the commit that first added this file alone (one file +286 lines)" — but the landed squash carries +283 lines (E5, M), a 3-line P-vs-M discrepancy | P + M (absence) | at least one builder commit existed before READY and named itself in the payload | that sha's bytes or parentage: `git cat-file -t ad1830a0...` is fatal in this clone, and no hub sha is relayed to join it against (E3) |
| E5 | Landed squash | `d006acb54c199c8dfddbbcaa8551c96c7c04cb9a`, parent `121bf4472ae2` (git27), tree `c57b940b`, author == committer, both 2026-12-12T22:28:50-05:00 = 2026-12-13T03:28:50Z, 1 file +283 -0 (`studies/git38-wave252-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in the HEAD slice names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | squash `d006acb`, at 03:32:56Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 246 s | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `b65f70184e1038f2fbe1030bb2b73a505c6f831d` at `d006acb` == blob at HEAD for the wave252 file; `git diff d006acb..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against the builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly one landing squash names the row in the HEAD slice and exactly one `--all --grep` hit names the row id (measured); this brief relays no BURST and no FIX for git38; the gate holds on FIX-after-READY (`superleader/land_gate.py:110-143`, `decide()` at `:110`) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Wave stream is a 25-commit slice, plus the git32 anomaly | `git log f09ef1db..HEAD` (first allocated squash's parent `f09ef1db` = Feed brief-filing, 2026-12-12T22:16:15-05:00 = 2026-12-13T03:16:15Z) yields exactly 25 commits — the 23 allocated squashes, the git1-wave246 interleave (`34ddc68`) between git33 and git45, and the git5-wave251 trailing squash at HEAD after git46 (M). Against that stream, git32's relayed READY 02:27:17Z + sha `8051b83c575f` predates its filing 02:52:32Z (D) by 1515 s and matches the predecessor wave's git32 line verbatim (`studies/git32-wave252-landing-1212.md:119-120,163`; `studies/git38-wave252-landing-1212.md:148`) | M + D + P | the allocated twenty-three sit in one measured slice whose two extras are named, so positions are stream positions, not subset guesses; git32's relayed second cannot be this row's READY and is quarantined (F6) | git32's true READY second (NIC; its squash/done legs are valid); git6's READY second (NIC, E3) |
| E10 | Payload internal clocks | wave252 payload freezes: HEAD committer 2026-12-13T02:41:29Z, wall freeze 2026-12-13T03:04:27Z (`studies/git38-wave252-landing-1212.md:24-31`, tier P) | P + B + M | READY 03:12:37Z is 490 s after the payload's wall freeze and squash 03:28:50Z is a further 973 s on: the payload's own clocks and the hub clocks are monotonic with this row's READY second between writing and landing | the builder's bench seconds inside 03:12:37Z (the SEEN note text is NIC, E2/E3) |
| E11 | Chain latencies | filed->READY 1199 s (19m59s); READY->squash 973 s (16m13s) = 780 s wait-to-first-squash + 193 s position; squash->done 246 s; READY->done 1219 s (20m19s); filed->squash 2172 s; filed->done 2418 s (40m18s) | D + B + M | every leg is a point value (filed decoded, READY relayed exact, squash measured, done relayed); pre-READY share 49.6%, READY->squash share of READY->done 79.8% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill23 row) | done 03:32:56Z -> probe 2026-12-13T03:36:21Z (205 s, OPEN=0) -> probe 2026-12-13T03:39:10Z (374 s after done, 169 s after probe 1, OPEN=0) -> this row filed 2026-12-13T03:42:34Z (D) = 578 s after done, 204 s after probe 2 | B + D | the fill23 wave was filed 204 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave255 allocated seats (23 seats, one 25-commit stream slice)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY seconds
(22 relayed, 21 valid, 1 stale, git6 unrelayed) and `done_at` from this brief, tier D
filing where used. Latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. Squash order and done order are identical over all 23; READY order over the
21 valid seconds is the same order. Parent of each squash is the previous landing in the
stream, allocated with only the two named extras (E9): git17 `3eb76d1d` -> git10
`edb311bf` -> git50 `637148c9` -> git47 `60cdbf81` -> git33 `96ff4f9a` -> git1 `34ddc681`
(interleave, not allocated) -> git45 `9d92690d` -> git35 `6d68496e` -> git12 `2a6e4684`
-> git32 `e54b0c12` -> git42 `18d0a955` -> git19 `88863786` -> git29 `38e8a5b5` ->
git13 `22c681c6` -> git20 `0dcf97b5` -> git16 `ee25ab85` -> git40 `087ed4d1` -> git9
`aeb8f92a` -> git6 `33bf11e2` -> git27 `121bf447` -> git38 `d006acb5` -> git15
`ca592ce5` -> git14 `8cbbe92d` -> git46 `d3a85a99` -> git5 `d55de4eb` (trailing, not
allocated, HEAD). The parent of the first allocated squash is `f09ef1db` (Feed filing,
03:16:15Z, M).

| Pos | Seat | Squash | Squash UTC (M) | READY (B) | done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git17 | `3eb76d1d51d2` | 03:25:37Z | 03:10:24Z | 03:31:45Z | 368 | 1281 |
| 2 | git10 | `edb311bf0cbd` | 03:25:54Z | 03:10:44Z sha `b099be323ab1` | 03:31:48Z | 354 | 1264 |
| 3 | git50 | `637148c91854` | 03:26:03Z | 03:10:49Z | 03:31:51Z | 348 | 1262 |
| 4 | git47 | `60cdbf811bc9` | 03:26:34Z | 03:11:07Z | 03:31:55Z | 321 | 1248 |
| 5 | git33 | `96ff4f9a4a12` | 03:26:59Z | 03:11:22Z | 03:31:59Z | 300 | 1237 |
| 6 | git45 | `9d92690d139e` | 03:27:23Z | 03:11:33Z | 03:32:09Z | 286 | 1236 |
| 7 | git35 | `6d68496e24c3` | 03:27:33Z | 03:11:37Z | 03:32:12Z | 279 | 1235 |
| 8 | git12 | `2a6e468492c7` | 03:27:39Z | 03:11:39Z | 03:32:16Z | 277 | 1237 |
| 9 | git32 | `e54b0c127285` | 03:27:45Z | 02:27:17Z* sha `8051b83c575f`* | 03:32:24Z | 279 | 3907* |
| 10 | git42 | `18d0a955b37e` | 03:27:52Z | 03:11:57Z | 03:32:26Z | 274 | 1229 |
| 11 | git19 | `888637865728` | 03:27:57Z | 03:12:10Z | 03:32:29Z | 272 | 1219 |
| 12 | git29 | `38e8a5b516e6` | 03:28:03Z | 03:12:17Z | 03:32:31Z | 268 | 1214 |
| 13 | git13 | `22c681c6838d` | 03:28:07Z | 03:12:21Z | 03:32:33Z | 266 | 1212 |
| 14 | git20 | `0dcf97b559be` | 03:28:11Z | 03:12:26Z | 03:32:35Z | 264 | 1209 |
| 15 | git16 | `ee25ab85e490` | 03:28:15Z | 03:12:29Z | 03:32:38Z | 263 | 1209 |
| 16 | git40 | `087ed4d14ebc` | 03:28:17Z | 03:12:30Z | 03:32:40Z | 263 | 1210 |
| 17 | git9 | `aeb8f92a41f5` | 03:28:24Z | 03:12:32Z | 03:32:43Z | 259 | 1211 |
| 18 | git6 | `33bf11e2d14b` | 03:28:35Z | — NIC | 03:32:48Z | 253 | — |
| 19 | git27 | `121bf4472ae2` | 03:28:39Z | 03:12:36Z | 03:32:51Z | 252 | 1215 |
| 20 | git38 | `d006acb54c19` | 03:28:50Z | 03:12:37Z | 03:32:56Z | 246 | 1219 |
| 21 | git15 | `ca592ce56116` | 03:28:57Z | 03:12:41Z | 03:32:59Z | 242 | 1218 |
| 22 | git14 | `8cbbe92d14c4` | 03:29:07Z | 03:12:42Z | 03:33:02Z | 235 | 1220 |
| 23 | git46 | `d3a85a99818e` | 03:29:13Z | 03:12:49Z | 03:33:04Z | 231 | 1215 |

Derived wave numbers (all stdlib, this run): allocated squash span **216 s**
(03:25:37Z-03:29:13Z), allocated done span **79 s** (03:31:45Z-03:33:04Z; the brief's
sweep window runs to 03:33:11Z = 86 s including the trailing git5 squash's flip),
span difference (done minus squash) **-137 s**; lags fall 368 s -> 231 s across
positions 1-23 (median 268 s over all 23). READY span over the 21 valid seconds is
**145 s** (03:10:24Z-03:12:49Z); including git32's stale second it inflates to
2732 s, an 18.8x distortion from one stale relay. READY->done over the 21 valid seats
runs 1209-1281 s (median 1219 s); READY->squash over the same 21 runs 910-985 s
(median 947 s) — because each is (first-squash 03:25:37Z minus READY) plus its
position offset. git38's 1219 s sits exactly on that valid median because its READY
second (03:12:37Z) is itself in the median region: the wave's middle READY, middle
squash and middle done are all git38's neighbours (git19/git27 around it), not a
seat-speed reading. *git32's READY->done 3907 s is arithmetically correct from the
relayed clocks and substantively void: its numerator includes 1515 s before the row
existed (E9/F6).

## Findings

**F1 — READY->done 1219 s is a point value, and 79.8% of it sits before the squash.**
READY second (03:12:37Z, B exact), done second (03:32:56Z, B) and the squash stamp
(03:28:50Z, M) are all pinned and ordering-valid, so the split 973 s + 246 s is exact
arithmetic, not a bracket. Quoting the 246 s squash->done leg as "the landing wait"
would understate the post-READY leg by 973 s; quoting 1219 s without the split would
hide that the wait is 780 s of sweep-start + 193 s of position (E11, wave table).

**F2 — Three orders coincide over valid seconds; the latency fall is span arithmetic.**
Squash order = done order over all 23, and = READY order over the 21 valid (no ties to
resolve this wave). The 1281 s -> 1209 s compression across positions 1-23 (valid) is
the -137 s span difference plus the 145 s READY span compressing into the stream, not
seat speed. git38 at position 20 of 23 in squash/done (18 of 21 in valid READY) is
late-wave by construction in all three orders.

**F3 — The largest leg is pre-READY (49.6%), carrier-less in this clone.** Filed->done
is 2418 s; 1199 s elapsed before the SEEN+READY second, with no claim second and no
BURST-404/BRIEF-MIRROR/AGENT-PULSE leg relayed or present (E2). The payload's own wall
freeze (03:04:27Z, E10) proves at least the last 490 s of that leg is bench work after
writing began; the split before it stays NIC. A headline quoting only READY->done
(1219 s, 50.4%) hides where this row's life actually went.

**F4 — The sha join is still the weak leg: 2 of 23 relayed (1 stale), git38's payload
sha absent, and a 3-line count mismatch.** This brief relays a sha for git10
(`b099be323ab1`, valid) and git32 (`8051b83c575f`, stale per F6) and not for git38,
while the payload's own READY sha `ad1830a0...` is fatal to `git cat-file` (E4) and
its claimed "+286 lines" disagrees with the squash's +283 (M). The only provable join
is row id -> squash `d006acb` (M). A reader joining by sha alone fails twice over;
joining by row id + squash succeeds. Relay-the-sha remains the cheapest fix in this
table and this brief shows it applied (validly) to 1 seat of 23.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in
evidence.** Exactly one squash names this row in the HEAD slice and one `--all
--grep` hit names the row id (E8), the gate's newest-READY rule means the landed
READY is the 03:12:37Z one with SEEN fused before it and no FIX after it in any
relayed evidence (`superleader/land_gate.py:110-143`), and this brief narrates no
failure leg for git38. "First-try in evidence, claim leg NIC" is provable; bare
"first-try" is not (E2).

**F6 — The git32 relay is ordering-impossible and must be quarantined before any
cohort statistic.** Its relayed READY second (02:27:17Z) + sha (`8051b83c575f`) is
identical to the predecessor wave's git32 line (`studies/git32-wave252-landing-1212.md:119-120,163`:
SEEN+READY 02:27:17Z sha `8051b83c575f` for the row audited there) and predates this
row's decoded filing (02:52:32Z) by 1515 s (E9). Taken at face value it breaks READY
order (position 1 in READY, 9 in squash/done), inflates the READY span 145 s ->
2732 s and puts a void 3907 s at the head of the READY->done distribution. Excluding
it (and naming git6's unrelayed second NIC), all three orders coincide exactly. This
is the second consecutive wave on this seat with a verbatim stale relay (wave252:
git43 -2426 s); a one-line decode check (READY >= filed) at brief-writing time would
have caught both; without the quarantine, every wave statistic that touches READY is
wrong by construction while looking precise.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/tildes/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span decomposition before any READY->done or lag comparison in a mass landing: wave255 allocated squash span 216 s, done span 79 s (difference -137 s), lags 231-368 s; git38's 1219 s = 780 s wait-to-first-squash + 193 s position + 246 s flip lag, and its orders coincide (squash = done = READY over 21 valid).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quarantine ordering-impossible READY relays before cohort statistics: decode the row filing and drop any READY second before it (git32 here: -1515 s, previous wave's second+sha verbatim; second consecutive wave with one) from READY order, spans and medians, naming its true second NIC.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY sha beside the second on every allocation line: this brief relays a sha for only 2 of 23 seats (1 valid) and none for git38, whose payload sha `ad1830a0...` is absent in-clone (and claims +286 lines against the squash's +283) — leaving row id + squash as the only join.** | 5 | 5 | 3 | 5 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (49.6% here, filed->READY 1199 s of 2418 s), and name its claim/BURST/mirror split NIC until a claim second is relayed.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + squash/FIX counts in evidence — and state slice completeness from the parent..HEAD count (here exactly 25: 23 allocated + git1 interleave + git5 trailing), never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: decompose every wave255 READY->done into
wait-to-first-squash + position + flip lag before comparing seats, because at span
difference -137 s with three coincident (valid) orders, git38's 1219 s and 246 s lag
are sweep arithmetic, not seat readings.** Rule 2 lands next and is this wave's
recurring lesson: one stale relay (git32, the second wave running) silently corrupts
every READY-touching cohort number until a decode check quarantines it. Rule 3
restores the payload-to-hub sha join (1 of 23 validly relayed here). Rule 4 keeps the
49.6% pre-READY share visible. Rule 5 stops "first-try" overstating a chain whose
claim leg is not in the clone, and credits the verified 25-commit slice completeness.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_2612130342344027c1, cycle255): 23 allocations with done seconds (git38 SEEN+READY 03:12:37Z, done 03:32:56Z; sha relayed only for git10 `b099be323ab1` and git32 `8051b83c575f`), sweep done window 03:31:45Z-03:33:11Z, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E12; wave table; F1-F3, F5, F6 |
| S2 | git replay this session at HEAD `d55de4eb`: 23 allocated squashes in the `f09ef1db..HEAD` slice (git38 `d006acb54c199c8dfddbbcaa8551c96c7c04cb9a`, parent `121bf4472ae2`, tree `c57b940b`, 1 file +283), slice = exactly 25 commits (git1 interleave + git5 trailing named), blob `b65f70184e10` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row, payload sha `ad1830a0...` fatal, subject branch absent local/branch lines | 2026-12-13 | tool (60d) | E4/E5/E7/E8/E9; wave table; F1, F2, F4, F5, F6 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave252-landing-1212.md` (squash `d006acb`, 2026-12-13 UTC): header clocks lines 24-31, READY stanza line 277 naming first-add sha `ad1830a0...` (+286 claimed) | 2026-12-13 | method (2y) | E4/E10; F4 |
| S4 | method: the seat chain before it — `studies/git38-wave249-landing-1212.md` (squash `9bb3b6e`, 2026-12-13 UTC), the predecessor wave's git32 relay verbatim at `studies/git32-wave252-landing-1212.md:119-120,163` and `studies/git38-wave252-landing-1212.md:148` (2026-12-13 UTC) | 2026-12-13 | method (2y) | E9; F2, F6 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` :102-106, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E2/E3; F3, F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` and `studies/ready-to-landed-wait-1210.md` (2026-12-10 committer clock) | 2026-12-10 | method (2y) | E3/E11 classing; F1 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave255-landing-1212.md` -> **24** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave255-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130342344027c1`; sha `041bd2c1a58e629b15c8f41d5aa9e4befad998d3` — the commit that first added this file alone (one file +304 lines). The brief CHECK, freshness tool and full-suite outputs go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **24** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs. The pre-existing `opencode.json` harness edit is left uncommitted and unstaged.

## FILES

- studies/git38-wave255-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness edit present before this row's
  first edit, left uncommitted (never staged by this row).
