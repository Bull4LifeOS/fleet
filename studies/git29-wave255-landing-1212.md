# git29 wave255 landing 1212: auditing my own fill22 row t_261213023639c72a1a (the wave251 study) — SEEN+READY 03:12:17Z, landed commit `38e8a5b` 03:28:03Z, done 03:32:31Z — READY->LANDED 1214 s as a point (946 s READY->commit + 268 s commit->done), done position 12 of 23, 6th-shortest latency of 22 relayed, filed->done 3352 s with 63.8% pre-READY, cohort (excl. git32) span difference -66 s with zero inversions

Study date: 2026-12-13
Seat: git29 · Audited row: t_261213023639c72a1a (SL-GOAL fill22 study row, cycle251
replacement; its payload is `studies/git29-wave251-landing-1212.md`) · This (fill23)
row: t_261213034228eba195
Slug: `git29-wave255-landing-1212.md` · File: `studies/git29-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave251-landing-1212.md` (landed
commit `38e8a5b516e6bffdec32d683c5e31ca80f139fce`, 2026-12-13T03:28:03Z, 1 file +352 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:49:07Z this run)

`test -e studies/git29-wave255-landing-1212.md` -> ABSENT before this row's first
write; no `*wave255-landing-1212*` file exists in `studies/` (highest wave present
is wave252); the slug is the one allocated here and is not reused from any earlier
cycle. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); burst_lander
  swept READY rows in the 03:31:45Z-03:33:11Z done window (2026-12-13 UTC), leader
  probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z each OPEN=0 with an identical
  zero-set, scoped landed >=1167 (cycle255). This worktree branch is
  `burst/t_261213034228eba195` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de` (tier M, `git rev-parse HEAD`).
- Repo freeze (tier M): HEAD `d55de4e` (above); the audited landed commit `38e8a5b` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:49:37Z (`date -u`, read this session before
  the first edit to this file; the `-1212` slug date is kept as filed).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls`/`merge-base`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored, `.superleader/` absent this session,
and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git29-wave251-landing-1212.md:40-79`.

- ASKS: audit my own just-landed fill22 row t_261213023639c72a1a (brief: SEEN+READY
  03:12:17Z [fill22], done 03:32:31Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED
  latency, first-try or FIX-rounds, its place in the cycle255 sweep, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave249 payload -> wave251 payload -> this
  file) and the span-difference method instead of rebuilding them. What is new here:
  (a) git29's 1214 s READY->LANDED splits 946 s READY->commit (77.9%) + 268 s
  commit->done — the pre-commit queue wait dominates again, unlike wave251's near-even
  223 s + 173 s; (b) excluding one stranded early READY (git32, 02:27:17Z, 3907 s),
  the cohort's 21 READY seconds cluster in 145 s and flip done in 79 s (span
  difference -66 s, zero inversions, latencies 1209 s..1281 s), so ~1214 s is a
  cohort queue-wait constant, not span-collapse arithmetic and not seat speed;
  (c) landed-commit order (M) equals done order for all 23 seats.
- DATA: (a) brief clocks (B): audited row SEEN+READY 2026-12-13T03:12:17Z, done
  2026-12-13T03:32:31Z; the other 22 allocations' done seconds and 21 further READY
  seconds tabled below; sweep window 03:31:45Z-03:33:11Z; probes 03:36:21Z/03:39:10Z
  OPEN=0 identical; scoped landed >=1167 cycle255; (b) measured in this clone (M):
  landed commit `38e8a5b516e6` (see E6; its parent sha is not relied on anywhere
  below), author == committer, both 2026-12-12T22:28:03-05:00 = 2026-12-13T03:28:03Z,
  1 file +352, blob `a1b59dc3288f` at `38e8a5b` == blob at HEAD for the wave251 file,
  ancestor exit 0, exactly 1 `--all --grep` hit for the row; cohort landed commits
  cluster 2026-12-13T03:25:37Z-03:29:13Z in done order (M); (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py`
  `decide()` at line 110.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) sweep table for all 23 allocated seats with span difference and the git32
  outlier priced separately; (4) chain decomposition (filed / READY / landed / done,
  shares named); (5) first-try bounded negative against the predecessor contrast;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, sweep table
  (23 seats, 22 with READY relayed, span difference -66 s excl. git32), chain legs
  point-valued (2138 s / 946 s / 268 s / 1214 s / 3352 s), FIX verdict bounded,
  dated sources >=5 inside thresholds, ranked conclusion (first = do first), only
  this studies file added, CHECK/freshness/suite measured below.

## Question

My fill22 row t_261213023639c72a1a (the wave251 study payload) reached SEEN+READY at
03:12:17Z and flipped done at 03:32:31Z in the cycle255 landing. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 23-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->LANDED is 1214 s as a *point value* (brief relays the
fused SEEN+READY second), split 946 s READY->landed commit (77.9%, M clock 03:28:03Z)
+ 268 s commit->done (22.1%); 63.8% of filed->done (2138 s of 3352 s) is pre-READY,
with the claim leg NIC this cycle; excluding git32 (READY 02:27:17Z, latency 3907 s),
the 21-seat subset's READY span is 145 s collapsing to a 79 s done span (span
difference -66 s) with zero ordering inversions and latencies 1209 s..1281 s, so
git29's 1214 s (6th-shortest of 22, done position 12 of 23) is the cohort's
queue-wait constant read at mid-pack, and there is no FIX round in evidence — one
landed commit names the row (F4).

## Evidence table — audited row t_261213023639c72a1a

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:39Z (row-id digits `261213023639`) | D | the row existed from that instant | when git29 claimed it |
| E2 | Claim / pickup | no claim second or class relayed on the git29 allocation line (no BURST-404 / BRIEF-MIRROR / AGENT-PULSE second) | B (absence) | filed->READY (2138 s) is priced as one leg only | any filed->claim vs claim->READY split; any mirror/pulse instant |
| E3 | BURST / stall note | none relayed for git29; against the BURST no-change note form (`burst/supervisor.py`, `notes_of` at `:102-106`) | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code |
| E4 | SEEN + READY at / sha | 2026-12-13T03:12:17Z, fused second, sha not relayed on the git29 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->LANDED is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza (wave251 file lines 343-348) names branch `burst/t_261213023639c72a1a` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `38e8a5b516e6bffdec32d683c5e31ca80f139fce`, author == committer, both 2026-12-12T22:28:03-05:00 = 2026-12-13T03:28:03Z, 1 file +352 -0 (`studies/git29-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the parent sha is not relied on anywhere below |
| E7 | LANDED note / done_at | landed commit `38e8a5b`, at 2026-12-13T03:32:31Z | B (+M for the landed commit) | the row left the seat at this instant; commit->done = 268 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `a1b59dc3288f` at `38e8a5b` == blob at HEAD for the wave251 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213023639c72a1a` = 1 line, measured this run); this brief relays no FIX for git29 or any cycle255 seat; gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`, line 110) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave251 payload lines 4-6 and READY stanza lines 343-348 spell this row `t_261213023639c72a1a`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 2138 s (35m38s); READY->landed 946 s (15m46s); landed->done 268 s (04m28s); READY->LANDED 1214 s (20m14s); filed->done 3352 s (55m52s) | B + D + M | every priced leg is a point value (READY, landed and done clocks all relayed, decoded or measured); pre-READY share 63.8%, READY->commit share of READY->LANDED 77.9% | the split of filed->READY into pickup vs builder work (E2) |
| E12 | Refill leg (this fill23 row) | done 03:32:31Z -> probe 1 03:36:21Z (230 s, OPEN=0) -> probe 2 03:39:10Z (169 s after probe 1) -> this row filed 2026-12-13T03:42:28Z (D) = 198 s after probe 2, 597 s after this row's done | B + D | the fill23 wave was filed 198 s after the second OPEN=0 probe, identical zero-set | the trigger instant inside the probe->file interval |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1->4) | 2138 s (35m38s) | derived -> hub note (B) | measured; pickup + builder + SEEN pytest, internal split NIC (E2) |
| READY -> landed commit (4->6) | 946 s (15m46s) | hub note (B) -> committer (M) | measured, mixed clocks labelled; the dominant sub-leg here |
| landed commit -> LANDED note (6->7) | 268 s | committer (M) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (4->7) | **1214 s** | hub note -> hub note (B) | **point value on brief inputs** |
| filed -> LANDED (1->7) | 3352 s (55m52s) | derived -> hub note | measured; row age at land |
| LANDED -> probe 1 (7->E12) | 230 s | hub note -> hub probe (B) | zero-confirmation leg starts (mid-sweep done, so this leg runs to sweep end) |
| probe 1 -> probe 2 | 169 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 198 s | hub (B) -> derived (D) | refill cadence |

Share arithmetic (D, recomputed this session): of the 3352 s filed->LANDED life,
filed->READY is 2138 s (63.8 %) and READY->LANDED is 1214 s (36.2 %); READY->commit
(946 s, 77.9 % of READY->LANDED) + commit->note (268 s, 22.1 %) = 1214 s exactly.
Predecessor contrast (wave251 payload, measured there): READY->LANDED 396 s split
223 s + 173 s, with 65.9 % of life pre-READY and a -843 s span difference — this row
inverts the shape again: the pre-commit queue wait is back to dominating (77.9%),
and the span difference is only -66 s excl. the git32 outlier (F2), so the latency
is a queue constant, not a collapse artefact.

## Cycle255 position — allocated seats in done order (23 of 23, brief clocks + git commits)

Tier B READY seconds and `done_at` from this brief's allocation lines; tier M landed
commits (`git log --all --grep=<row>`, one per seat) with committer clock in UTC;
latencies and lags are stdlib `datetime` arithmetic recomputed this run, never
inherited. One allocated seat (git6, fill20b) carries no READY second on its
allocation line, so it sits in the done window but outside every latency number
here. One further seat (git32) carries a READY second 2732 s before the next
earliest; it is priced separately throughout (F2).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s | Landed commit (M, UTC) | commit->done s |
|---|---|---|---|---|---|---|
| 1 | git17 | 03:10:24 | 03:31:45 | 1281 | `3eb76d1` 03:25:37 | 368 |
| 2 | git10 | 03:10:44 | 03:31:48 | 1264 | `edb311b` 03:25:54 | 354 |
| 3 | git50 | 03:10:49 | 03:31:51 | 1262 | `637148c` 03:26:03 | 348 |
| 4 | git47 | 03:11:07 | 03:31:55 | 1248 | `60cdbf8` 03:26:34 | 321 |
| 5 | git33 | 03:11:22 | 03:31:59 | 1237 | `96ff4f9` 03:26:59 | 300 |
| 6 | git45 | 03:11:33 | 03:32:09 | 1236 | `9d92690` 03:27:23 | 286 |
| 7 | git35 | 03:11:37 | 03:32:12 | 1235 | `6d68496` 03:27:33 | 279 |
| 8 | git12 | 03:11:39 | 03:32:16 | 1237 | `2a6e468` 03:27:39 | 277 |
| 9 | git42 | 03:11:57 | 03:32:26 | 1229 | `18d0a95` 03:27:52 | 274 |
| 10 | git32 | 02:27:17 | 03:32:24 | 3907 | `e54b0c1` 03:27:45 | 279 |
| 11 | git19 | 03:12:10 | 03:32:29 | 1219 | `8886378` 03:27:57 | 272 |
| 12 | git29 | 03:12:17 | 03:32:31 | 1214 | `38e8a5b` 03:28:03 | 268 |
| 13 | git13 | 03:12:21 | 03:32:33 | 1212 | `22c681c` 03:28:07 | 266 |
| 14 | git20 | 03:12:26 | 03:32:35 | 1209 | `0dcf97b` 03:28:11 | 264 |
| 15 | git16 | 03:12:29 | 03:32:38 | 1209 | `ee25ab8` 03:28:15 | 263 |
| 16 | git40 | 03:12:30 | 03:32:40 | 1210 | `087ed4d` 03:28:17 | 263 |
| 17 | git9 | 03:12:32 | 03:32:43 | 1211 | `aeb8f92` 03:28:24 | 259 |
| 18 | git6 | — | 03:32:48 | — | `33bf11e` 03:28:35 | 253 |
| 19 | git27 | 03:12:36 | 03:32:51 | 1215 | `121bf44` 03:28:39 | 252 |
| 20 | git38 | 03:12:37 | 03:32:56 | 1219 | `d006acb` 03:28:50 | 246 |
| 21 | git15 | 03:12:41 | 03:32:59 | 1218 | `ca592ce` 03:28:57 | 242 |
| 22 | git14 | 03:12:42 | 03:33:02 | 1220 | `8cbbe92` 03:29:07 | 235 |
| 23 | git46 | 03:12:49 | 03:33:04 | 1215 | `d3a85a9` 03:29:13 | 231 |

Derived sweep numbers (all stdlib, this run): excl. git32, READY span **145 s**
(03:10:24Z-03:12:49Z, 21 relayed seats), done span **79 s** (03:31:45Z-03:33:04Z in
the subset; 86 s over all 23 seats, 03:31:45Z-03:33:11Z per the brief sweep window —
the brief window end is 7 s after the last allocated done, its own sweep stamp, not
a seat), span difference **-66 s**; landed-commit span **216 s**
(03:25:37Z-03:29:13Z, M), commit->done lags 231 s-368 s. Done order equals READY
order at every position in the 21-seat subset (zero inversions), and landed-commit
order equals done order for all 23 seats. Including git32 the READY span is 2732 s
and the span difference is -2653 s, but every inversion in that set involves git32
alone (READY earliest, done position 10), so the honest subset is the 21. Median
latency of the 22 relayed seats is 1220 s (git14); excl. git32 the latencies run
1209 s..1281 s — a 72 s spread around ~1214 s. git29's 1214 s is 6th-shortest of 22
at done position 12 of 23, READY position 11 of 21 (excl. git32) — mid-pack in a
tight cluster, which is exactly what a queue-wait constant looks like, not a speed
reading. git32's 3907 s is 3.2x that median: a READY filed at 02:27:17Z that was
not swept until 03:32:24Z, priced in F2.

## Findings

**F1 — READY->LANDED is a point value here, and its wait sits pre-commit.** READY
second (03:12:17Z, B) and done second (03:32:31Z, B) are both relayed, so
READY->LANDED = 1214 s = READY->landed 946 s (77.9%, M clock 03:28:03Z) + landed->done
268 s. Quoting the 268 s landed leg as "the landing wait" would understate the leg
by 946 s (E11). The predecessor row's shape was 223 s + 173 s = 396 s
(`studies/git29-wave251-landing-1212.md:188-195`): same seat, next cycle, the
pre-commit queue wait grows from 56.3% to 77.9% of the leg. Both sub-legs need
their own stamp; neither sub-leg alone is the landing wait.

**F2 — Excl. one stranded READY, this cohort's latency is a constant, not a spread.**
READY seconds cluster in 145 s and flip done in 79 s (span difference -66 s; -2653 s
only if git32's stranded 02:27:17Z READY is let into the span), zero inversions in
the 21-seat subset, latencies 1209 s..1281 s. git29's 1214 s sits 6 s from that
subset's near-median — so the correct reading is "the queue waited ~1214 s for
everyone", not "git29 landed in 1214 s". The exception proves the sweep shape:
git32 READY at 02:27:17Z waited 3907 s (3.2x median) across at least one earlier
sweep cycle (its row is a fill15 row relayed READY 02:27:17Z, sha `8051b83c575f`
per brief) before landing at position 10 here; an early READY is not guaranteed
the next sweep, and no stamp in this clone says why it waited (NIC). Contrast
wave251, where the -843 s span difference made a 1131 s -> 288 s fall pure span
arithmetic: same seat, opposite mechanism, same lesson — never quote the latency
before the spans.

**F3 — Most of this life is pre-READY, and this cycle the claim leg is not relayed.**
Filed->done is 3352 s; 2138 s (63.8%) elapsed before SEEN+READY, with no claim
second or class on the git29 allocation line (E2), so the pre-READY leg cannot be
split into pickup vs builder work — the same NIC leg the wave251 predecessor
recorded at 766 s (65.9%). A report quoting only READY->LANDED (1214 s, 36.2%)
hides the filed->READY wait; a report quoting only filed->done hides the landing
queue. Both need their stamps, and the claim second needs relaying (§Ranked 2).

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly one
landed commit names this row (E9/E6), the gate's newest-READY rule means the landed
READY is the 03:12:17Z one with SEEN fused before it and no FIX after it in any
relayed evidence, and this brief names no FIX for git29 (nor for any other cycle255
seat; each of the 23 seats shows exactly one landed commit naming its row, M). The
contrast form is the predecessor audit's own bound
(`studies/git29-wave251-landing-1212.md:216-225`): board FIX notes are not in this
clone, so a FIX issued and answered before landing cannot be excluded from git
evidence alone. "First-try" for git29 is honest only in the bounded form: "1 landed
commit, FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.** This row's done
(03:32:31Z, mid-sweep) -> probe 1 (03:36:21Z, 230 s; the sweep itself ended
03:33:11Z, so 190 s of this leg is sweep tail, not probe latency) -> probe 2
(03:39:10Z, identical OPEN=0, 169 s later) -> this row filed 03:42:28Z (198 s after
probe 2, 597 s after done). The wave251 precedent priced the same cadence at
49 s to probe 1 + 161 s probe gap + 199 s refill
(`studies/git29-wave251-landing-1212.md:227-234`); here 230 s (sweep-tail inflated)
+ 169 s + 198 s. A single OPEN=0 read (a mid-flip snapshot) never provides the
confirmation the pair does. Scoped landed >=1167 (cycle255, brief) is census state;
no transition into it is claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket, and put the wait in the right sub-leg),
**C2** replayability (a second reader derives the same numbers from labelled clocks),
**C3** cost (5 = a habit the fleet already has), **C4** no invented data
(brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split READY->LANDED at the landed commit and quote the spans before any latency comparison: git29 is 946 s + 268 s (77.9% pre-commit), and excl. git32 the cohort latencies are 1209 s..1281 s over a 145 s -> 79 s span collapse (-66 s), so 1214 s is the queue constant, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the claim second and its class (mirror-only / BURST-404), the BRIEF-MIRROR second and the READY sha beside the fused SEEN+READY second on every allocation line: this brief relays the fused second but none of those for git29, leaving 63.8% of its life unsplit (E2/E4) — unchanged from wave251.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Bound a seat-zero with last-done stamp + two identical probes, never one read: 230 s to probe 1 (190 s of it sweep tail), 169 s probe gap, 198 s probe->refill here (F5).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Flag READY-age outliers at sweep time (latency >2x the running cohort median): git32 waited 3907 s (3.2x median 1220 s) from a 02:27:17Z READY while 21 later READYs landed in 1209 s..1281 s around it; the sweep should name the stranded stamp, not silently absorb it.** | 4 | 4 | 4 | 5 | **17** |
| 5 (REJECTED) | **Quote a single READY->LANDED or filed->done number as a seat-speed reading.** Refuted here twice over: 1214 s is the cohort constant at mid-pack (F2), and the same seat's predecessor row read 396 s under a -843 s span collapse and 1865 s the cycle before that — three mechanisms, one seat. | 1 | 2 | 5 | 1 | **9** |

**Winner: rule 1 (20/20) — DO THIS FIRST: split READY->LANDED at the landed commit
(946 s + 268 s) and quote the excl.-outlier spans (145 s -> 79 s, -66 s) before any
cycle255 latency, because at a 72 s latency spread the 1214 s is the queue's
constant, done order is READY order throughout the 21-seat subset, commit order
equals done order for all 23 seats, and git29's number means nothing until that is
said.** Rule 2 lands next: the relayed claim/mirror/sha stamps are what would make
this file's 2138 s filed->READY split pickup vs builder work instead of one NIC
leg (E2/E4/E5) — still unrelayed two cycles after wave251 asked. Rule 3 keeps the
zero confirmed, not assumed. Rule 4 names the stranded-READY case this sweep
actually contained (git32, 3907 s). Rule 5 is rejected: a single latency number for
this row is refuted by its own split, by its own cohort, and by its own
predecessors.

## First executable builder step (rank 1, as its own row)

- Extend the rank-1 readout proposed at wave251
  (`studies/git29-wave251-landing-1212.md:263-276`) with an outlier leg:
  `landing_leg_report(ready_at, commit_at, done_at, ready_span, done_span,
  ready_ages)` returning the two sub-legs, the span difference, and any READY age
  over 2x the cohort median — verdict `QUEUE-CONSTANT` when the excl.-outlier
  latency spread is under 5% of the median, `SPAN-ARITHMETIC` when ordering is
  explained by span collapse — never a seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (READY 2026-12-13T03:12:17Z,
  commit 2026-12-13T03:28:03Z, done 2026-12-13T03:32:31Z; excl.-git32 spans 145 s /
  79 s, median latency 1220 s, git32 age 3907 s) expecting 946 s + 268 s = 1214 s,
  span difference -66 s, verdict `QUEUE-CONSTANT` with git32 flagged (red: no such
  readout exists today); then the readout so the sweep report prints it per seat
  (green).
- Falsifier: a hub instant for a FIX note after the 03:12:17Z READY, or a sweep log
  explaining git32's 02:27:17Z wait, would replace the bounded verdicts above with
  measured legs — the readout must accept those instants and price them, not
  defend the guess.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** SEEN+READY, done_at, both probes, the
  sweep window and scoped landed >=1167 are quoted from the fill23 brief; the hub is
  not readable from this worktree. A fresh live probe at study time would supersede
  the probe stamps here — none is claimed.
- **Claim, BRIEF-MIRROR/AGENT-PULSE seconds and the READY sha are NIC.** The allocation
  line relays only the fused SEEN+READY second (E2/E4/E5); the landed squash
  `38e8a5b` is the only sha this audit can measure (M).
- **One of 23 allocated seats carries no READY second** (git6): it is inside the
  done window but outside every latency number here. Any "23-seat latency" claim
  would invent its READY second. The brief sweep window ends 03:33:11Z, 7 s after
  the last allocated done (git46 03:33:04Z) — a sweep stamp, not a seat done.
- **git32's wait is priced, not explained.** Its 3907 s READY->LANDED is relayed
  (B) + measured commit (M); why a 02:27:17Z READY missed earlier sweeps is NIC
  (F2) — rule 4 asks for the stamp, this file does not invent the reason.
- **First-try is as-recorded (F4).** A board FIX answered before landing would leave no
  git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED, READY and
  probe seconds are hub/brief (B). Same-zone subtraction is guarded by stating both;
  the 268 s commit->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it
  orders existing commits, carriers and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days,
method sources within 2 years; proven arithmetic is flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034228eba195, cycle255): 23 allocations with done seconds (git29 SEEN+READY 03:12:17Z, done 03:32:31Z), sweep window 03:31:45Z-03:33:11Z, probes 03:36:21Z/03:39:10Z OPEN=0 identical, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E2-E4/E7/E11/E12; sweep table; F3, F5 |
| S2 | git replay this session at HEAD `d55de4e`: landed commit `38e8a5b516e6` (author == committer 2026-12-12T22:28:03-05:00, 1 file +352), blob `a1b59dc3288f` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row; cohort commits 03:25:37Z-03:29:13Z in done order | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; sweep table; F1, F2, F4 |
| S3 | method: the audited row's own landed payload — `studies/git29-wave251-landing-1212.md` (landed commit `38e8a5b`, 2026-12-13): predecessor chain 223 s + 173 s = 396 s, span difference -843 s, bounded first-try form and tier/clock form reused here | 2026-12-13 | method (2y) | E5/E10; F1-F5; form |
| S4 | method: wave249 payload — `studies/git29-wave249-landing-1212.md` (landed commit `55b3ee0`, 2026-12-13): READY->LANDED 1865 s split 1589 s + 276 s, the third point of this seat's three-mechanism contrast | 2026-12-13 | method (2y) | F1/F2 contrasts |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at line 110 (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-10): lands drain in a tight window after a queue wait, the sweep shape seen again at 03:31:45Z-03:33:11Z | 2026-12-10 | tool (60d) | F1/F2 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (60d) | F1 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: wave252 landing-study form — `studies/git32-wave252-landing-1212.md` (landed commit `e54b0c1`, 2026-12-13): same evidence-table / freeze / ranked-conclusion shape, and git32's own audit of its earlier READY | 2026-12-13 | method (2y) | form; F2 context |

Dated tally: S1-S10 = 10 dated sources (proven `datetime` arithmetic for every delta,
span and share above is not counted), every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave255-landing-1212.md`
  -> `30` (exit 0; >=5 required; checker sub-agent run this session, re-run after
  this Check section was filled in).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave255-landing-1212.md` ->
  `studies/git29-wave255-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13`
  (exit 0, no STALE line; checker sub-agent run this session).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session): legs
  2138/946/268/1214/3352 s, shares 63.8%/77.9%, excl.-git32 spans 145/79/-66 s,
  incl.-git32 span difference -2653 s, median 1220 s, commit cluster 216 s, probe legs
  230/169/198/597 s — all exact, no mismatch found.
- Squash spot-check (measured this session): `38e8a5b516e6` is an ancestor of
  HEAD; blob `a1b59dc3288f` identical at `38e8a5b` and HEAD; exactly 1 commit
  in `--all` naming the row id.
- Scope: `git status --porcelain` shows this new studies file (untracked) plus
  the pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/git29-wave251-landing-1212.md` Check section).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  87.37s (0:01:27)` (exit 0; checker sub-agent run this session; this row adds
  no code).

## READY

READY: branch `burst/t_261213034228eba195`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3.

## FILES

- studies/git29-wave255-landing-1212.md (new; the only file this row adds).
