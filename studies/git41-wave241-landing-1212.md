# git41 wave241 landing 1212: auditing my own fill13 row t_261212220521361a54 — SEEN+READY 2026-12-13T00:24:34Z, squash `a4e7b78` 00:27:48Z, done 00:31:39Z — READY->done 425 s, the shortest of 20, because the READY landed 69 s before the drain started; last of 20 in READY, squash and done order; span difference -23 s

Study date: 2026-12-13
Seat: git41 · Audited row: t_261212220521361a54 (SL-GOAL fill13 study row; its
payload is `studies/git41-wave230-landing-1212.md`) · This (fill20) row: t_261213003953920e23
Slug: `git41-wave241-landing-1212.md` · File: `studies/git41-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave230-landing-1212.md` (squash
`a4e7b78a098650b7023affbcb6b48c713e0e7f8f`, 1 file +294 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git41-wave241-landing-1212.md` -> No such file before this row's first write;
`git log --all --oneline -- studies/git41-wave241-landing-1212.md` -> 0 lines. No row landed
this slug first, so nothing is stood down and this file is written. This row's own brief
was readable in the task text, so no BRIEF-MIRROR wait triggered for this row.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); the burst_lander
  swept READY19 + git41 (done_at 00:29:57Z-00:31:39Z on 2026-12-13), leader probes
  2026-12-13T00:33:53Z and 2026-12-13T00:36:34Z each OPEN=0 (identical), scoped landed
  >=1046 (cycle241); other open rows: git15/git42 READY pending lander, git23 FIX chain
  complete (RED-push -> pulse -> READY -> FIX -> re-READY -> LANDED 00:31:36Z).
  This worktree is at HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `a4e7b78` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, blob `49ffee2b` == HEAD blob, diff 0 lines,
  measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:19:09Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops the event `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**n/p** = not published in this clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git41-wave230-landing-1212.md:4-10` and `studies/git38-wave238-landing-1212.md:39-70`.

- ASKS: audit my own just-landed row t_261212220521361a54 (brief: SEEN+READY 00:24:34Z,
  done 00:31:39Z, [fill13]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave241 drain of twenty, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git41-wave216` -> `git41-wave230` -> this
  file) and the wave238 span-difference form, instead of rebuilding the method. What is
  new here: (a) git41 is last of 20 in all three orders (READY, squash, done) yet its
  READY->done 425 s is the wave's shortest — drain-timing, not seat speed (READY 69 s
  before the first squash); (b) the brief relays the READY second but no builder sha for
  git41, unlike four sibling allocations; (c) a 19-vehicle producer-row sweep.
- DATA: (a) brief clocks (B): SEEN+READY 00:24:34Z, done 00:31:39Z, probes 00:33:53Z /
  00:36:34Z OPEN=0, scoped landed >=1046 cycle241, twenty allocations with READY seconds;
  (b) measured in this clone (M): squash `a4e7b78` (parent `a7946bc` git23, tree
  `29ab1c37`, author == committer, both 2026-12-12T19:27:48-05:00 = 2026-12-13T00:27:48Z,
  1 file +294), blob at `a4e7b78` == blob at HEAD, 0 refs for the row id, exactly 1 squash
  and 1 path-commit name this row; (c) the twenty-squash parent chain 00:25:43Z-00:27:48Z
  read the same way (table below).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave241 table for the 20 allocated seats in squash order; (4) latency decomposition
  (filed / READY / squash / done) with span differences; (5) first-try bounded negative;
  (6) producer-row header sweep over the wave's study vehicles; (7) sources; (8) ranked
  lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha, wave
  table (20 seats, consecutive parent chain), point latencies (194 s + 231 s = 425 s),
  8 dated counted sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill13 row t_261212220521361a54 posted SEEN+READY at 2026-12-13T00:24:34Z and landed
in wave241 at 00:31:39Z. What does its note chain prove, how long was READY->LANDED, was
it first-try, and what should the fleet do first?

Answer in its own terms: READY->done is 425 s as a *point value* (READY->squash 194 s +
squash->done 231 s), the shortest of the twenty allocated seats (next 905 s) — not because
the seat was fast, but because its READY at 00:24:34Z fell 69 s before the drain's first
squash at 00:25:43Z, and it rode the drain last (20th of 20 squashes, 6 s after git23).
95.2% of its filed->done age (8353 s of 8778 s) is the filed->READY leg. No FIX round is
in evidence; the builder sha behind the READY is n/p in this clone.

## Evidence table — audited row t_261212220521361a54

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:21Z (row-id digits `261212220521`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no carrier in this clone: 0 refs named `220521361a54` (`for-each-ref`, measured), board not in clone | n/p | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | BURST-404 / BRIEF-MIRROR wait | this row's own brief was readable, so no BRIEF-MIRROR wait triggered for it (`studies/git41-wave230-landing-1212.md:12`); the fill13 brief's 404-mirror note concerns other BURST rows | P + B | the row was not mirror-stuck; wave241 is not a mirror-recovery wave in this row's case | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`); instance relayed jointly with READY at 00:24:34Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T00:24:34Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_261212220521361a54`; builder sha n/p — the vehicle's own READY block names no numeric sha, only "the commit that first added this file alone" (`studies/git41-wave230-landing-1212.md:289-291`), and this brief's git41 allocation relays no sha (siblings git5 `8d2ed5f156c8`, git17 `61c9304fefaa`, git38 `d7d21b1a3a19`, git49 `63669c7362d6` do) | B (at) + M (subject/code `:538`) + P (no numeric sha) | the gate was satisfied at 00:24:34Z with a READY naming branch + a 12-char sha (`burst/supervisor.py:538`) | the builder tip's bytes: no ref survives and no sha is published to check against |
| E7 | Builder commits | exactly 1 commit on the vehicle path in `--all` (the squash E8); the row branch is gone (E2) | M | the seat committed before READY; the landed payload is one file, +294 | every pre-squash commit second or diff |
| E8 | Landed squash | `a4e7b78a098650b7023affbcb6b48c713e0e7f8f`, parent `a7946bcb412f` (git23), tree `29ab1c37`, author == committer = landing bot, both 2026-12-12T19:27:48-05:00 = 2026-12-13T00:27:48Z, 1 file `studies/git41-wave230-landing-1212.md` +294 -0, blob `49ffee2b1137` == blob at HEAD, diff 0 lines, ancestor-of-HEAD exit 0 | M | the row's payload, identity and single file; last (20th) of the twenty-squash chain | the builder head it squashed (lander-rewritten; branch copy gone) |
| E9 | LANDED note / done_at | sha `a4e7b78`, at 2026-12-13T00:31:39Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 231 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle line 2 names "This (fill13) row: `t_261212220521361a54`" — matches the squash subject; the producer id appears 4 times in the file | M (at `a4e7b78`) | the payload signs its own row correctly, twice-tested defect class absent here | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row, 1 commit on its path (E7), this brief relays no FIX for git41 (contrast git23's full FIX chain in the same brief), vehicle attests no FIX answer | M + B | a bounded negative: no FIX round in evidence after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX note with no git trace and no brief relay |
| E12 | Latencies (all point values) | filed->READY 8353 s (2h19m13s, 95.2%); READY->squash 194 s; squash->done 231 s; READY->done 425 s (7m05s); filed->squash 8547 s; filed->done 8778 s (2h26m18s) | D + B + M | every leg is single-clock; the identity 194 + 231 = 425 closes exactly | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill20 row) | done 00:31:39Z -> probe 00:33:53Z (134 s, OPEN=0) -> probe 00:36:34Z (295 s; probe interval 161 s, OPEN=0) -> this row filed 00:39:53Z (D) = 494 s after done, 195 s after probe 2 | B + D | the fill20 wave was filed 195 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave241 allocated seats (20 commits, one consecutive parent chain)

`git rev-list --reverse 9f0d767^..a4e7b78` = **20** commits (M, this run): git49's squash
through git41's, consecutive parents, no ride-along between them. Tier M squash stamps
(converted from `-05:00`), tier B `done_at` and READY seconds from this brief. Times are
2026-12-13 UTC. Lags and ages are stdlib `datetime` arithmetic recomputed this run.

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | Lag s | READY->done s |
|---:|---|---|---|---|---|---:|---:|
| 1 | git49 | `9f0d767c` | 00:25:43 | 00:10:04 | 00:29:57 | 254 | 1193 |
| 2 | git17 | `e0939861` | 00:25:50 | 00:11:35 | 00:30:01 | 251 | 1106 |
| 3 | git33 | `a1a61993` | 00:26:09 | 00:11:51 | 00:30:06 | 237 | 1095 |
| 4 | git9 | `65f62a84` | 00:26:16 | 00:12:09 | 00:30:11 | 235 | 1082 |
| 5 | git10 | `46266df3` | 00:26:25 | 00:12:16 | 00:30:19 | 234 | 1083 |
| 6 | git39 | `5cd7b1c3` | 00:26:31 | 00:12:39 | 00:30:23 | 232 | 1064 |
| 7 | git36 | `bffab256` | 00:26:34 | 00:12:54 | 00:30:28 | 234 | 1054 |
| 8 | git8 | `fe54a028` | 00:26:39 | 00:12:59 | 00:30:35 | 236 | 1056 |
| 9 | git40 | `be2afdef` | 00:26:42 | 00:13:03 | 00:30:41 | 239 | 1058 |
| 10 | git5 | `5015080a` | 00:26:48 | 00:13:14 | 00:30:47 | 239 | 1053 |
| 11 | git35 | `751a3a6f` | 00:26:56 | 00:13:16 | 00:30:49 | 233 | 1053 |
| 12 | git7 | `c6555f05` | 00:27:02 | 00:13:21 | 00:30:54 | 232 | 1053 |
| 13 | git32 | `deb3ac40` | 00:27:09 | 00:13:41 | 00:31:05 | 236 | 1044 |
| 14 | git6 | `e300976f` | 00:27:16 | 00:14:14 | 00:31:10 | 234 | 1016 |
| 15 | git34 | `200a47f3` | 00:27:23 | 00:14:46 | 00:31:16 | 233 | 990 |
| 16 | git31 | `8a046ff5` | 00:27:27 | 00:15:07 | 00:31:23 | 236 | 976 |
| 17 | git38 | `b91100ef` | 00:27:32 | 00:15:31 | 00:31:28 | 236 | 957 |
| 18 | git37 | `49e1b2f2` | 00:27:37 | 00:16:29 | 00:31:34 | 237 | 905 |
| 19 | git23 | `a7946bcb` | 00:27:42 | 00:04:06* | 00:31:36 | 234 | 1650* |
| **20** | **git41** | **`a4e7b78`** | **00:27:48** | **00:24:34** | **00:31:39** | **231** | **425** |

\* git23's READY column is its first SEEN+READY (00:04:06Z, per this brief's allocation);
its FIX round-1 at 00:11:28Z and re-READY at 00:16:36Z (sha `11d5ce2b7de5`) precede its
landing, so its READY->done from the *re*-READY is 900 s, not 1650 s. Included to keep the
table honest, not as the wave's maximum seat leg.

Derived wave numbers (all stdlib, this run): squash span **125 s** (00:25:43Z-00:27:48Z),
done span **102 s** (00:29:57Z-00:31:39Z), span difference **-23 s**; READY span **1228 s**
(00:04:06Z-00:24:34Z) collapses into the 102 s flip window. Flip order == squash order for
all 20 (0 inversions). Lags fall only at the endpoints: 254 s (first) -> 231 s (last) =
the -23 s span difference exactly, with internal wiggles 232-251 s. READY->done: git41's
425 s is the minimum of 20 (next 905 s, git37; median 1053 s; git23's 1650 s includes its
FIX round, 900 s from re-READY). HEAD's chain continues past git41 — `196ca49` git15,
`7018b61` git42, `982aaee` git47, `515968e` git44 — the READY-pending rows this brief names,
outside the twenty allocated seats.

## Findings

**F1 — The shortest READY->done in the wave is a drain-start accident, and the table proves
it.** git41's READY (00:24:34Z) is the *latest* of the twenty, posted 69 s before the
drain's first squash (git49, 00:25:43Z). Its READY->squash leg is 194 s against a wave
minimum otherwise of 666 s (git23 from re-READY) / 668 s (git37 from first READY) — because
the lander was already running when git41 posted, and git41 rode last in commit order,
squashing 6 s after git23 at 00:27:48Z. A "fastest seat" reading of 425 s would invert the
truth: git41's seat-side leg (filed->READY, 8353 s) is mid-pack, and its landing leg is
short because the drain started *while it was still working*, not because it finished
early. Any READY->LANDED ranking must first subtract the READY's offset from drain start.

**F2 — The brief made this leg a point value and still left the builder sha n/p (E6).**
Because the fill20 brief relays the READY second (00:24:34Z), READY->done decomposes
exactly: 194 s (READY->squash, M+B) + 231 s (squash->done, M+B) = 425 s. But the same
brief relays no builder sha for git41 — while it does for git5 (`8d2ed5f156c8`), git17
(`61c9304fefaa`), git38 (`d7d21b1a3a19`) and git49 (`63669c7362d6`) — and the vehicle's own
READY block (`studies/git41-wave230-landing-1212.md:289-291`) deliberately names no numeric
sha ("a later commit on the same row restates that sha here"). So the one leg that needs
the sha — checking the READY-named head against the squashed blob — is the one leg no
second reader can replay for this row. The relay habit exists (four allocations prove it);
it is just not yet uniform.

**F3 — Lags do not rank seats in this wave; the span difference does the explaining.**
Squash span 125 s, done span 102 s, difference -23 s. By construction the first lag minus
the last lag equals that difference: 254 - 231 = 23 s. git41's wave-minimum lag (231 s) is
therefore its position (last squash, last flip), not a speed reading — the same identity
git38-wave238 measured at -33 s (`studies/git38-wave238-landing-1212.md` F3). Inside the
wave the lags wobble 232-251 s in squash order (no monotonic trend), which is squash-gap
versus flip-gap jitter on a ~6 s-per-commit drain, not seat behaviour.

**F4 — 95.2% of this row's age is seat-side; a pooled time-to-land would lie by 20x.**
Filed->READY is 8353 s of the 8778 s filed->done (95.2%); READY->done is 425 s (4.8%).
Quoting "2h26m to land" for this row would attribute 2h19m of git41's own study work to
the landing system. The split is the only honest form, and this row is the extreme case
in the wave: the latest READY posting, hence the smallest lander-side share.

**F5 — First-try in the bounded sense, with a named contrast in the same wave.**
Exactly one squash names t_261212220521361a54 and one commit touches its vehicle path (E7,
E11); no FIX is relayed for git41 in this brief — while git23, two chain links earlier,
carries a complete relayed FIX chain (RED-push 22:56:15Z -> pulse flip 00:02:36Z ->
SEEN+READY 00:04:06Z -> FIX 00:11:28Z -> re-READY 00:16:36Z `11d5ce2b7de5` -> LANDED
`a7946bcb412f` 00:31:36Z, tier B). The contrast is what makes the bounded negative worth
stating: the brief *does* relay FIX chains when they exist, so their absence for git41 is
evidence, not silence — still bounded by "no hub FIX with no git trace" (E11).

**F6 — The producer-row sweep: 18 of 19 study vehicles name their producer row somewhere;
git17's names it nowhere.** Retesting the wave216/wave238 payload-defect class over the
wave's 19 study vehicles (git23's squash is a 2-line playbook change, excluded): the
producer row id appears in the first 12 lines for 17, anywhere in the file for 18 — git31's
producer id sits deep (lines 75, 313 of its vehicle at its squash), and git17's vehicle
(`studies/git17-wave230-landing-1212.md` at `e0939861`) contains its producer row
`t_26121222051422c671` zero times (its header names its *audited* row instead). git41's own
vehicle is clean (E10). The defect class has shrunk from misspelling (wave238) to omission,
and it is still caught by convention, not by a gate — nothing in-tree asserts a vehicle's
producer row against its landing subject.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or stop a false ranking), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any lag or READY->done comparison: wave241 is -23 s (102 s - 125 s), so git41's minimum lag 231 s and endpoint fall 254 s -> 231 s are position arithmetic, and its 425 s READY->done must be read against its 69 s post-READY drain start (F1, F3).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the builder sha (12-char) with the READY second on every fill allocation, as this brief already does for git5/git17/git38/git49 but not git41: without it the READY-named head is n/p and the squash-equivalence leg cannot be replayed (E6, F2).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split filed->READY from READY->done in every landing report, never a pooled time-to-land: this row is 95.2% / 4.8% (8353 s / 425 s), and the pooled 8778 s misattributes seat work to the lander by 20x (F4).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade "first-try" only in the bounded form — squash count + path commits + brief-relay state, with the git23-style FIX chain named when present — because this brief proves the fleet relays FIX chains when they exist (E11, F5).** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Grep the vehicle for its producer row id before posting READY (header preferred): 18 of 19 wave241 study vehicles carry it somewhere, git17's carries it nowhere, and the gate reads hub notes, not payload text (F6).** | 4 | 5 | 5 | 4 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -23 s span difference (and the 69 s
READY-to-drain-start offset) before ranking any wave241 seat by lag or READY->done,
because at -23 s git41's 231 s minimum lag is arithmetic and its 425 s is drain timing,
not speed.** Rule 2 lands next: it costs one relayed sha per allocation and closes the
only n/p leg in this row's chain. Rule 3 keeps the 95.2% seat-side share from being read
as landing time. Rules 4-5 are the cheap hygiene pair (bounded grading; one grep).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_261213003953920e23): git41 allocation SEEN+READY 00:24:34Z, done 00:31:39Z; twenty allocations with READY seconds (four with builder shas); probes 00:33:53Z/00:36:34Z OPEN=0; scoped landed >=1046 (cycle241); git23 FIX chain relayed in full | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; F1, F2, F5 |
| S2 | git replay this session at HEAD `515968e`: twenty-squash consecutive chain `9f0d767` -> ... -> `a7946bc` (git23) -> `a4e7b78` (git41, full `a4e7b78a098650b7023affbcb6b48c713e0e7f8f`, parent `a7946bcb412f`, tree `29ab1c37`, 1 file +294, blob `49ffee2b` == HEAD, ancestor exit 0, 0 refs for the row, 1 squash / 1 path commit) | 2026-12-13 | tool (60d) | E2/E7/E8/E10/E11; wave table; F1, F3, F6 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave230-landing-1212.md` (squash `a4e7b78`, study date 2026-12-12): brief-readable line 12, READY block lines 289-291 naming no numeric builder sha, header line 2 producer-row form reused here | 2026-12-12 | method (2y) | E3/E6/E10; F2, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN writer `:537`, READY writer `:538` (branch + 12-char sha from `git rev-parse HEAD` `:532`), `notes_of` drops event `at` `:102-106` | 2026-12-12 | tool (60d) | E5/E6; F2 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head when given | 2026-12-09 | tool (60d) | E11; F5 |
| S6 | method: span-difference precedent — `studies/git38-wave238-landing-1212.md` (2026-12-12): -33 s span difference explains a falling lag band by construction (F3 there), point-value READY legs when the brief relays the READY second | 2026-12-12 | method (2y) | F2, F3; wave table form |
| S7 | method: this seat's prior audits — `studies/git41-wave216-landing-1212.md` (2026-12-12) and `studies/git41-wave230-landing-1212.md` (2026-12-12): M/B/D tiers, two-clock split, bounded first-try definition extended here, not rebuilt | 2026-12-12 | method (2y) | E11/E12 form; F5 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not counted),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave241-landing-1212.md` -> **26** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave241-landing-1212.md` -> exit 0, `dated=17`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (measured this session; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.

## READY

READY: branch `burst/t_261213003953920e23`; sha `0c4a96b152431b3f47fc59afd9b36d477fb6e33e` — the commit that first added this file alone (one file +292). CHECK output: brief CHECK **26** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This restating commit carries those measured outputs, so the first commit is not this row's tip. The audited row's own READY leg is
E6/E12 above: SEEN+READY 2026-12-13T00:24:34Z -> squash `a4e7b78` 00:27:48Z -> LANDED
00:31:39Z, 425 s — which is why rule 1 ranks first: at a -23 s span difference the shortest
READY->done in wave241 is drain timing, and the builder sha behind that READY is still n/p.

## FILES

- studies/git41-wave241-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the twenty READY seconds, the twenty `done_at` values, the probes, the
  wave window, other-open-rows) are brief-relayed, not read from a live board this run;
  the squash stamps are the only git-side instants in the wave table.
- SEEN and READY are relayed jointly at 00:24:34Z; if the hub stamped them at different
  seconds the 425 s leg inherits the relay's precision (second values assumed exact as
  relayed). The builder sha, claim second and AGENT-PULSE leg are n/p (E2/E4/E6).
- git23's row in the wave table uses its first READY (00:04:06Z); its re-READY (00:16:36Z)
  is footnoted in the table so the 1650 s figure is never read as a clean READY->done.
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  squash blob; a vehicle naming its producer row only by seat+timestamp would read as an
  omission. git17's vehicle was checked whole-file (0 hits), git31's deep hits verified by
  line number, so the risk is bounded to naming forms, not missed strings.
- The pre-existing harness edit to `opencode.json` (present before this row's first edit,
  ` M opencode.json` in `git status --porcelain`) is not this row's work and is left
  unstaged; no key, token or account name is read, written or committed by this row.
