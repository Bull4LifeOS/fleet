# git38 wave249 landing 1212: auditing my own fill20 row t_2612130039480e005b — SEEN+READY 01:32:36Z (exact, no sha relayed), squash `95b3f32` 01:57:28Z, done 02:00:53Z — READY->done 1697 s as a point (1492 s READY->squash + 205 s squash->done), filed->done 4865 s with 65.1% pre-READY, position 16 of 20 in squash order = done order = READY order (17 relayed), span difference -81 s

Study date: 2026-12-13
Seat: git38 · Audited row: t_2612130039480e005b (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git38-wave241-landing-1212.md`) · This (fill20b)
row: t_2612130210382f4e3e
Slug: `git38-wave249-landing-1212.md` · File: `studies/git38-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave241-landing-1212.md` (squash
`95b3f32c67a584fed0130c06682588e5597e2865`, 1 file +255 -0)

## Stand-down (Done-when 0, measured 2026-12-13T02:17:38Z this run)

`test -e studies/git38-wave249-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git38-wave249-landing-1212.md` -> 0 lines;
brief CHECK red before the write (`grep` exit 2, "No such file or directory"). No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements for the seats
  zeroed by the 02:00-02:01Z tranche-2 sweep); burst_lander done window
  02:00:00Z-02:01:02Z, leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z
  each OPEN=0 (identical zero-set), scoped landed >=1098 (cycle249), other-open-rows:
  READY1 pending git5. This worktree branch is `burst/t_2612130210382f4e3e` at HEAD
  `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M).
- Repo freeze (tier M): HEAD `5134f49` (above); the audited squash `95b3f32` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:18:33Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled. There is no **B~** here: this brief relays
git38's READY second exact (01:32:36Z, no tilde), unlike the wave241 brief whose tilde
downgraded its audited row (`studies/git38-wave241-landing-1212.md:98,165-171`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave241-landing-1212.md:40-75`.

- ASKS: audit my own just-landed fill20 row t_2612130039480e005b (brief: SEEN+READY
  01:32:36Z, done 02:00:53Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave249 tranche-2 sweep, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave238 payload -> wave241 payload -> this
  file) instead of rebuilding the method. What is new here: (a) the READY second is relayed
  exact, so READY->done is a point value (where the wave241 audit of the predecessor row
  had to carry a `~`); (b) the twenty allocated squashes are not one isolated parent chain
  — three non-allocated squashes (git27, git25, git28) interleave inside the sweep, and
  the first allocated squash's parent is git5's squash 803 s earlier; (c) READY order,
  squash order and done order are identical over the 17 seats whose READY second is
  relayed, ties included, while the three SL-PLAN seats (git3/git6/git7, positions 18-20)
  relay no READY second at all; (d) git44's READY second (01:39:39Z) sits 423 s after
  git38's and single-handedly stretches the READY span from 221 s to 644 s.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:32:36Z with no READY sha on the
  git38 allocation line (sha relayed only for git43 `ad308ecca962`, git44 `7ed91e35ec08`,
  git50 `62a9f12197f2`), done 02:00:53Z; the other 19 allocations' done seconds and 16
  further READY seconds tabled below; sweep done window 02:00:00Z-02:01:02Z; probes
  02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098 cycle249; (b) measured in this clone
  (M): squash `95b3f32` (parent `1bf58149` git48, tree `1615ae89`, author == committer,
  both 2026-12-12T20:57:28-05:00 = 2026-12-13T01:57:28Z, 1 file +255), blob `f3a0e700298f`
  at `95b3f32` == blob at HEAD for the wave241 file (0-line diff, ancestor exit 0),
  exactly 1 `--all --grep` hit per allocated row (20 of 20 measured), payload READY sha
  `9d56c737...` fatal to `git cat-file`, subject branch absent local and among 169
  remote-tracking refs (0 named `003948`); (c) code form: `burst/supervisor.py:537-538`
  SEEN-then-READY writers, `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave249 table for the 20 allocated seats with squash stamps, span differences and
  order identity; (4) chain decomposition (filed / READY / squash / done, shares named);
  (5) first-try bounded negative and the two-sha join graded as in wave241; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave249 table
  (20 seats, orders identical, span difference -81 s), chain legs point-valued
  (3168 s / 1492 s / 205 s; READY->done 1697 s), FIX verdict bounded, dated sources >=5
  inside thresholds, ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill20 row t_2612130039480e005b (the wave241 study payload) reached SEEN+READY at
01:32:36Z and flipped done at 02:00:53Z in the tranche-2 sweep. What does its note chain
prove, how long was READY->LANDED and where inside it did the wait sit, was it first-try
or FIX rounds, where did it sit in the 20-seat sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 1697 s as a *point value* (this brief relays the
READY second exact), split 1492 s READY->squash (87.9%, of which 1368 s is wait for the
sweep's first squash at 01:55:24Z and 124 s is position) + 205 s squash->done; 65.1% of
filed->done (3168 s of 4865 s) is pre-READY whose claim/work split is NIC; squash order,
done order and (for the 17 relayed) READY order are the same order — git38 is 16 of 20 in
both squash and done order, its 205 s lag sits inside a 195-276 s band falling by span
arithmetic (squash span 143 s, done span 62 s, difference -81 s), and its 1697 s
READY->done is the lowest of the 16-seat non-outlier cohort purely because its READY
second is the latest of those sixteen; and there is no FIX round in evidence — one squash
names the row (F5).

## Evidence table — audited row t_2612130039480e005b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:48Z (row-id digits `261213003948`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR/AGENT-PULSE leg | no carrier in this clone: board gitignored (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no claim second and no BURST/MIRROR/PULSE note for git38; subject branch `burst/t_2612130039480e005b` absent local and among 169 remote-tracking refs (0 named `003948`, measured) | NIC + B (absence) | the seat claimed it between filing and SEEN+READY, by construction | any 404/mirror/pulse leg; the claim/work split of the 3168 s pre-READY leg |
| E3 | SEEN + READY at / sha | 01:32:36Z exact (no `~`), no sha relayed on the git38 allocation line (sha relayed only for git43/git44/git50 of the 20) | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha `[:12]` at `:538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E4) |
| E4 | Builder commits | payload READY stanza (`studies/git38-wave241-landing-1212.md:249`, tier P): first-add sha `9d56c7374da42e4ac80038ba40df14740ff9706a`, "the commit that first added this file alone (one file +258 lines)" | P + M (absence) | at least one builder commit existed before READY and named itself in the payload | that sha's bytes or parentage: `git cat-file -t 9d56c737...` is fatal in this clone, and no hub sha is relayed to join it against (E3) |
| E5 | Landed squash | `95b3f32c67a584fed0130c06682588e5597e2865`, parent `1bf58149fa13` (git48), tree `1615ae89`, author == committer, both 2026-12-12T20:57:28-05:00 = 2026-12-13T01:57:28Z, 1 file +255 -0 (`studies/git38-wave241-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id in `--all` | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | squash `95b3f32`, at 02:00:53Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 205 s | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `f3a0e700298f80271d65ea6d12511652914e50f5` at `95b3f32` == blob at HEAD for the wave241 file; `git diff 95b3f32..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against the builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row; this brief relays no BURST and no FIX for git38 (its only pending note is git5 READY1, another seat's row); the gate holds on FIX-after-READY (`superleader/land_gate.py:110-143`, `decide()` at `:110`) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Interleaved sweep (not an isolated chain) | between the 20 allocated squashes sit git27 `7e2b584d` at 01:55:38Z (parent of git32), git25 `ac9ac38a` at 01:56:01Z (parent of git50) and git28 `78284ee8` at 01:56:22Z (parent of git39), all tier M `show`; the first allocated squash (git29, 01:55:24Z) has git5-wave241 `92509ab4` (01:42:01Z) as parent, 803 s earlier | M | the allocated twenty are a subset of one larger landing stream, not a consecutive chain; positions here are positions *among the allocated twenty*, stated as such | a complete wave census (git5's pending READY1 row lands outside this set) |
| E10 | Payload internal clocks | wave241 payload freezes: HEAD committer 2026-12-13T01:10:19Z, wall freeze 2026-12-13T01:19:24Z (`studies/git38-wave241-landing-1212.md:23-29`, tier P) | P + B + M | READY 01:32:36Z is 792 s after the payload's wall freeze and squash 01:57:28Z is a further 1492 s on: the payload's own clocks and the hub clocks are monotonic with this row's READY second between writing and landing | the builder's bench seconds inside 01:32:36Z (the SEEN note text is NIC, E2/E3) |
| E11 | Chain latencies | filed->READY 3168 s (52m48s); READY->squash 1492 s (24m52s) = 1368 s wait-to-first-squash + 124 s position; squash->done 205 s; READY->done 1697 s (28m17s); filed->squash 4660 s; filed->done 4865 s (1h21m05s) | D + B + M | every leg is a point value (filed decoded, READY relayed exact, squash measured, done relayed); pre-READY share 65.1%, READY->squash share of READY->done 87.9% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill20b row) | done 02:00:53Z -> probe 02:04:48Z (235 s, OPEN=0) -> probe 2026-12-13T02:07:27Z (394 s after done, 159 s after probe 1, OPEN=0) -> this row filed 2026-12-13T02:10:38Z (D) = 585 s after done, 191 s after probe 2 | B + D | the fill20b wave was filed 191 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave249 allocated seats (20 seats, one landing stream)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY seconds
(17 of 20 relayed) and `done_at` from this brief, tier D filing where used. Latencies are
stdlib `datetime` arithmetic recomputed this run, never inherited. Squash order and done
order are identical over all twenty; READY order (17 relayed, ties git31/git36 at
01:30:57Z and git45/git46 at 01:31:07Z kept in brief listing order) is the same order.
Parent of each squash is the previous landing in the stream, allocated or interleaved
(E9): git5 `92509ab4` -> git29 `ec7c5162` -> git40 `65a91468` -> git27 `7e2b584d` ->
git32 `b983563f` -> git47 `bf48b38c` -> git41 `635a8775` -> git43 `b02ee8de` ->
git25 `ac9ac38a` -> git50 `9d0f5691` -> git28 `78284ee8` -> git39 `9ed04fc0` ->
git31 `a9bff7d3` -> git36 `d6990123` -> git45 `e5cc6b33` -> git46 `def99f1c` ->
git34 `0812e98e` -> git37 `8833b6d3` -> git48 `1bf58149` -> git38 `95b3f32c` ->
git44 `828c859c` -> git6 `e3047f90` -> git7 `7f81077b` -> git3 `2f0206f2`. These twenty
are the allocated zeroed seats, not a claimed complete wave census (E9).

| Pos | Seat | Squash | Squash UTC (M) | READY (B) | done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git29 | `ec7c51622338` | 01:55:24Z | 01:28:55Z | 02:00:00Z | 276 | 1865 |
| 2 | git40 | `65a914682b8e` | 01:55:27Z | 01:28:58Z | 02:00:02Z | 275 | 1864 |
| 3 | git32 | `b983563fd849` | 01:55:46Z | 01:29:39Z | 02:00:11Z | 265 | 1832 |
| 4 | git47 | `bf48b38cd682` | 01:55:50Z | 01:29:54Z | 02:00:13Z | 263 | 1819 |
| 5 | git41 | `635a8775dd9a` | 01:55:54Z | 01:30:09Z | 02:00:19Z | 265 | 1810 |
| 6 | git43 | `b02ee8de4e88` | 01:55:58Z | 01:30:19Z sha `ad308ecca962` | 02:00:22Z | 264 | 1803 |
| 7 | git50 | `9d0f56916d8e` | 01:56:13Z | 01:30:35Z sha `62a9f12197f2` | 02:00:27Z | 254 | 1792 |
| 8 | git39 | `9ed04fc04baf` | 01:56:30Z | 01:30:53Z | 02:00:33Z | 243 | 1780 |
| 9 | git31 | `a9bff7d31be7` | 01:56:34Z | 01:30:57Z | 02:00:35Z | 241 | 1778 |
| 10 | git36 | `d69901233d1d` | 01:56:49Z | 01:30:57Z | 02:00:38Z | 229 | 1781 |
| 11 | git45 | `e5cc6b339f9e` | 01:57:06Z | 01:31:07Z | 02:00:40Z | 214 | 1773 |
| 12 | git46 | `def99f1c4b72` | 01:57:11Z | 01:31:07Z | 02:00:43Z | 212 | 1776 |
| 13 | git34 | `0812e98ef6a8` | 01:57:16Z | 01:31:30Z | 02:00:45Z | 209 | 1755 |
| 14 | git37 | `8833b6d3fc7c` | 01:57:21Z | 01:31:53Z | 02:00:48Z | 207 | 1735 |
| 15 | git48 | `1bf58149fa13` | 01:57:24Z | 01:32:24Z | 02:00:51Z | 207 | 1707 |
| 16 | git38 | `95b3f32c67a5` | 01:57:28Z | 01:32:36Z | 02:00:53Z | 205 | 1697 |
| 17 | git44 | `828c859ca4a1` | 01:57:32Z | 01:39:39Z sha `7ed91e35ec08` | 02:00:55Z | 203 | 1276 |
| 18 | git6 | `e3047f909b4b` | 01:57:36Z | none relayed (SL-PLAN r39) | 02:00:58Z | 202 | — |
| 19 | git7 | `7f81077bd77d` | 01:57:43Z | none relayed (SL-PLAN r39) | 02:01:00Z | 197 | — |
| 20 | git3 | `2f0206f29246` | 01:57:47Z | none relayed (SL-PLAN r39) | 02:01:02Z | 195 | — |

Derived wave numbers (all stdlib, this run): squash span **143 s**
(01:55:24Z-01:57:47Z), done span **62 s** (02:00:00Z-02:01:02Z), span difference (done
minus squash) **-81 s**; lags fall 276 s -> 195 s (median 221.5 s) with a single +2 s bump
at git41 (263 s -> 265 s). READY span over the 17 relayed seconds is **644 s**
(01:28:55Z-01:39:39Z), but 423 s of that is git44 alone: without it the span is 221 s
(01:28:55Z-01:32:36Z) and git44's READY->done 1276 s sits 421 s below git38's 1697 s
although its squash is 4 s and its done 3 s after git38's. READY->done over the 17 relayed
runs 1276-1865 s (median 1780 s); READY->squash over the 16 non-outlier seats runs
1492-1589 s — a 97 s band — because each is (first-squash 01:55:24Z minus READY) plus its
position offset. git38's 1492 s is the band's floor only because its READY second is the
latest of those sixteen.

## Findings

**F1 — READY->done 1697 s is a point value, and 87.9% of it sits before the squash.**
READY second (01:32:36Z, B exact) and done second (02:00:53Z, B) and the squash stamp
(01:57:28Z, M) are all pinned, so the split 1492 s + 205 s is exact arithmetic, not a
bracket. Quoting the 205 s squash->done leg as "the landing wait" would understate the
post-READY leg by 1492 s; quoting 1697 s without the split would hide that the wait is
1368 s of sweep-start + 124 s of position (E11, wave table).

**F2 — Three orders coincide; the latency fall is span arithmetic, and one READY second
(outlier git44) explains the only break.** Squash order = done order over all 20, and =
READY order over the 17 relayed (ties at 01:30:57Z git31/git36 and 01:31:07Z git45/git46
resolve in listing order in both later clocks). The 1865 s -> 1697 s fall across positions
1-16 is the -81 s span difference plus position, not seat speed; git44 breaks the pattern
at 1276 s solely because its READY second is 423 s later than git38's while its squash
follows git38's by 4 s. The three SL-PLAN seats at positions 18-20 relay no READY second,
so their READY legs cannot be placed in the order at all — the identity is provable only
for 17 of 20.

**F3 — The largest leg is pre-READY (65.1%), carrier-less in this clone.** Filed->done is
4865 s; 3168 s elapsed before the SEEN+READY second, with no claim second and no
BURST-404/BRIEF-MIRROR/AGENT-PULSE leg relayed or present (E2). The payload's own wall
freeze (01:19:24Z, E10) proves at least the last 792 s of that leg is bench work after
writing began; the split before it stays NIC. A headline quoting only READY->done (1697 s,
34.9%) hides where this row's life actually went.

**F4 — The sha join got worse, not better: payload sha absent, hub sha not relayed.**
In wave241 the audited row had a hub READY sha (`d7d21b1a3a19`) to join against its
payload sha; here the brief relays a sha for only 3 of 20 seats (git43, git44, git50) and
not for git38, while the payload's own READY sha `9d56c737...` is fatal to `git cat-file`
(E3/E4). The only provable join is row id -> squash `95b3f32` (M). A reader joining by
sha alone fails twice over; joining by row id + squash succeeds. Relay-the-sha is still
the cheapest fix in this table and this brief shows it applied to 3 seats and not 17.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in evidence.**
Exactly one squash names this row (E8), the gate's newest-READY rule means the landed
READY is the 01:32:36Z one with SEEN fused before it and no FIX after it in any relayed
evidence (`superleader/land_gate.py:110-143`), and this brief — which names git5's pending
READY1 row explicitly — narrates no failure leg for git38. "First-try in evidence, claim
leg NIC" is provable; bare "first-try" is not (E2).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/tildes/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span decomposition before any READY->done or lag comparison in a mass landing: wave249 squash span 143 s, done span 62 s (difference -81 s), lags 195-276 s; git38's 1697 s = 1368 s wait-to-first-squash + 124 s position + 205 s flip lag, and its orders coincide (squash = done = READY over 17 relayed).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha beside the second on every allocation line: this brief relays a sha for only 3 of 20 seats (git43/git44/git50) and none for git38, whose payload sha `9d56c737...` is absent in-clone — leaving row id + squash as the only join.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share beside READY->done (65.1% here, filed->READY 3168 s of 4865 s), and name its claim/BURST/mirror split NIC until a claim second is relayed.** | 5 | 4 | 5 | 4 | **18** |
| 4 | **Name interleaving instead of claiming an isolated chain: git27/git25/git28 squashes sit between the allocated twenty (positions stated among the 20, E9), and git44's READY second (423 s after git38's) is called out as the span outlier it is.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + squash/FIX counts in evidence — never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: decompose every wave249 READY->done into
wait-to-first-squash + position + flip lag before comparing seats, because at span
difference -81 s with three coincident orders, git38's 1697 s and 205 s lag are sweep
arithmetic, not seat readings.** Rule 2 lands next: one relayed sha per allocation line
restores the payload-to-hub join this row lacks (3 of 20 relayed here). Rule 3 keeps the
65.1% pre-READY share visible. Rule 4 stops an allocated subset being read as a complete
wave (3 interleaved squashes, git44's outlier second). Rule 5 stops "first-try"
overstating a chain whose claim leg is not in the clone.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_2612130210382f4e3e, cycle249): 20 allocations with done seconds (git38 SEEN+READY 01:32:36Z, done 02:00:53Z; sha relayed only for git43/git44/git50), sweep done window 02:00:00Z-02:01:02Z, probes 02:04:48Z/02:07:27Z OPEN=0, scoped landed >=1098 (cycle249) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `5134f49`: 20 allocated squashes (git38 `95b3f32c67a584fed0130c06682588e5597e2865`, parent `1bf58149fa13`, tree `1615ae89`, 1 file +255), interleaves git27 `7e2b584d`/git25 `ac9ac38a`/git28 `78284ee8` and git5 parent `92509ab4`, blob `f3a0e700298f` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit per allocated row, payload sha `9d56c737...` fatal, subject branch absent local/remote-tracking | 2026-12-13 | tool (60d) | E4/E5/E7/E8/E9; wave table; F1, F2, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave241-landing-1212.md` (squash `95b3f32`, 2026-12-13 UTC): header line 5 row id, lines 23-29 freeze clocks, line 249 READY stanza naming first-add sha `9d56c737...` | 2026-12-13 | method (2y) | E4/E10; F3, F4 |
| S4 | method: the seat chain before it — `studies/git38-wave238-landing-1212.md` (squash `b91100e`, 2026-12-13 UTC) and the span-difference method at the next wave — `studies/git35-wave247-landing-1212.md` (landed commit `caa9d06`, 2026-12-13 UTC) | 2026-12-13 | method (2y) | chain form; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S` :36, `notes_of` drops `at` :102-106, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E2/E3; F3, F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` and `studies/ready-to-landed-wait-1210.md` (2026-12-12 committer clock) | 2026-12-12 | method (2y) | E3/E11 classing; F1 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave249-landing-1212.md` -> **22** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave249-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130210382f4e3e`; sha `47c8673107b68a2e4a446cf285bf8cecb0d0da71` — the commit that first added this file alone (one file +274 lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **22** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs. The pre-existing `opencode.json` harness edit is left uncommitted and unstaged.

## FILES

- studies/git38-wave249-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness edit present before this row's
  first edit, left uncommitted (never staged by this row).
