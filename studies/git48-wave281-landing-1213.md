# git48 wave281 landing 1213: subject row t_261213091446125cfa landed at commit afafb831 (2026-12-13T09:40:51Z), done in the 09:43-09:44Z sweep — READY->LANDED bracket [129, 989] s (tightened by the payload's own freeze 09:27:31Z; naive [129, 1754] s), first-try (no FIX-round relayed), payload 394 lines (largest of the sixteen), position 6 of 16 in a proven linear 43 s sweep

Study date: 2026-12-13

Slug: `git48-wave281-landing-1213` · Seat: git48 · This (fill19e, cycle281 replacement) row: `t_261213095441727674` (filed 2026-12-13T09:54:41Z by row-id decode) · Subject row: `t_261213091446125cfa` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:46Z by row-id decode) · Landed commit in clone: `afafb83164a97357dbc4c5fd48f70ed47a12e6c0` (git-measured this run; parent `7647cf10946651aae5e8257314687a638adf75b6`; 1 file +394; blob `feda3f56` equal at squash and HEAD; ancestor exit 0)

FILES: studies/git48-wave281-landing-1213.md (new; this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first body edit)

- **ASKS** — (1) Replay my just-landed row's note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at) from what this clone can price, marking every hub leg NIC rather than inventing it. (2) Price READY->LANDED honestly: bracket or point, and split the bracket's causes. (3) First-try or FIX-rounds for the subject row. (4) >= 5 dated sources. (5) One ranked fleet lesson, first = do first.
- **BEST** — Reuse the landed tiered-evidence form (this seat's `studies/git48-wave279-landing-1213.md` and the wave281 siblings `studies/git47-wave281-landing-1213.md`, `studies/git50-wave281-landing-1213.md`): six-column evidence table, M/B/P/D/NIC tiers, stdlib-`datetime` derived intervals, scored ranked conclusion, freshness CHECK. No new module is built (K12: the repository already carries 1000+ studies and the freshness checker; extend the form, never rewrite another module).
- **DATA** — This clone at HEAD `815c9aed` (branch `burst/t_261213095441727674`; in-clone `main` ref `c1d3673a` is stale, the worktree was reset to `origin/main`). Measurable: subject squash `afafb831` plus the other fifteen subject squashes, all on main, all 1 file each; subject blob `feda3f56` equal at squash and HEAD; 0 surviving burst refs for all sixteen subject row ids; my row id decodes to 2026-12-13T09:54:41Z. Hub note instants (claim, BURST-404, mirror, SEEN, READY, LANDED second) are not in this clone: B/NIC.
- **PLAN** — Measure the legs the clone can price (filed decode, squash, blob/ancestor/one-commit proofs, sweep position, sweep shape) and mark the rest NIC; tighten READY->done with the payload's own in-artefact freeze as a lower bound on READY; price the whole sixteen-seat cohort; state freeze times once; score lessons on stated criteria; commit the STUDY note first (this commit), then the measured body, then the READY restate with measured CHECK outputs.
- **DONE-10/10** — Done-when 0: stand-down measured before the first write (below). 1: evidence table with timestamps + LANDED sha, >= 5 dated sources, ranked conclusion. 2: git status clean but for the pre-existing `opencode.json` edit (harness-written environment config, present before this row's first edit, never staged). 3: READY note with branch/sha + CHECK outputs, in-file and restated.

## Stand-down (Done-when 0)

Measured 2026-12-13 this run, before the first write of this file:

- `git log --all --diff-filter=A --format='%H %s' -- studies/git48-wave281-landing-1213.md` -> empty: no commit in this clone's `--all` first-adds my slug.
- `git ls-tree --name-only HEAD studies/ | grep wave281` -> `git23`, `git26`, `git29`, `git44`, `git47`, `git50` wave281 studies already in HEAD's tree; my slug is absent.
- Conclusion: no stand-down. This row writes its allocated file. (Six sibling seats landed their wave281 studies before my freeze; none of them is this slug.)

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:46Z (D, row-id decode `t_261213091446125cfa`; minute precision, up to 60 s decode slack).
- Claim / BURST-404: no seconds quoted for this row (B/NIC; ordering only — the brief relays the wave-level counts: 18 BURST 404 mirror-pending at 09:23Z with 10+ converted).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC; ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`).
- Payload freeze (in-artefact): 2026-12-13T09:27:31Z at HEAD `3ab064f` (P — quoted by the landed payload's own CHECK output block; the builder's wall clock at its last suite run, hence a lower bound on the READY note that follows it).
- READY note at/by/sha: no seconds and no sha quoted for this row (B/NIC); `git for-each-ref` matching `261213091446` -> empty, so no burst branch survives and there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — `git log --all --grep=t_261213091446125cfa --oneline` returns exactly one line, the main squash itself.
- Landed commit `afafb831`: 2026-12-13T09:40:51Z (M; committer 2026-12-13T04:40:51-05:00; parent `7647cf10946651aae5e8257314687a638adf75b6`; 1 file changed, 394 insertions).
- Subject hub LANDED note / done_at: 2026-12-13T09:43:00Z-09:44:00Z (B — the sweep window relayed by the brief; exact second NIC).
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B).
- This study row filed: 2026-12-13T09:54:41Z (D, row-id decode `t_261213095441727674`).
- Sweep pass: sixteen seats, squashes 2026-12-13T09:40:36Z-09:41:19Z (M — 43 s span, linear parent chain, one 1-file commit each); hub done window 09:43:00Z-09:44:00Z (B).
- This worktree freeze: HEAD `815c9aed1fe2e1d7b6a4684b5f010a133c84915a` (committer 2026-12-13T10:46:38Z); wall-clock freeze by `date -u` quoted in §CHECK output.

## Provenance key

- **M** — measured in git this run (commit metadata, blob ids, refs, `--all` greps).
- **B** — brief-relayed hub clock or count (leader probe, sweep window, other-open-rows lines).
- **P** — quoted by a landed payload itself (in-artefact text, agent-stated instant).
- **D** — derived by stdlib arithmetic or row-id decode from M/P/B values.
- **NIC** — not in this clone / not quoted; named and never filled.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row filed | 2026-12-13T09:14:46Z | D | The row existed by this minute; upper bound on the claim instant | The claim instant itself (up to 60 s decode slack) |
| E2 | Claim | not relayed | B/NIC | Ordering only (claim precedes BURST-404 per the chain form) | Any claim instant |
| E3 | BURST-404 | wave counts only: 18 mirror-pending at 09:23Z, 10+ converted | B/NIC | The wave hit mirror failures; this row's own 404-state is unrelayed | Whether this row 404'd, when, or its retry count |
| E4 | BRIEF-MIRROR / AGENT-PULSE | not relayed | B/NIC | Ordering only | Any mirror/pulse instant |
| E5 | SEEN pytest line | not relayed (writer form `burst/supervisor.py:537-538`) | B/NIC | The note exists in the chain form | Its second, or the suite result it carried |
| E6 | Payload freeze (builder's last check) | 2026-12-13T09:27:31Z at HEAD `3ab064f` | P | The builder was still working at this instant; lower bound on READY | That the builder did not pause afterwards (bound only widens) |
| E7 | READY note at/by/sha | none quoted; 0 surviving refs | B/NIC | The READY leg is unverifiable in-clone for this row | The READY instant, its author, or its sha |
| E8 | Renewal commit on branch | none; exactly 1 commit in `--all` names the row (the squash) | M | The row produced one landable commit and no post-READY fix commit | Whether a FIX round happened on the hub (no FIX-round relayed) |
| E9 | Landed commit | `afafb83164a97357dbc4c5fd48f70ed47a12e6c0`, 2026-12-13T09:40:51Z, parent `7647cf10`, 1 file +394 | M | The payload landed on main at this instant | The hub LANDED note second (window B only) |
| E10 | Blob / ancestor proofs | blob `feda3f56f4dc2a880514a2d2905216f17ae7bbdd` equal at squash and HEAD; `git merge-base --is-ancestor afafb831 HEAD` exit 0 | M | The landed payload is intact and on the ancestry of this worktree | Any hub-side state |
| E11 | Sweep position | 6th of 16 in the linear chain (09:40:36Z-09:41:19Z) | M | The sweep was a single linear pass; this row landed mid-pass | The READY order that drove it (NIC) |
| E12 | LANDED note / done_at | 2026-12-13T09:43:00Z-09:44:00Z sweep | B | The row left its seat inside that minute window | The exact second |
| E13 | Leader zero-open probe | 2026-12-13T09:48Z, OPEN=0 each, open total 26 | B | The sixteen seats were zero and 26 rows open when probed | Per-seat internals |
| E14 | This study row filed | 2026-12-13T09:54:41Z | D | Replacement rows followed the probe by ~6 min | Per-seat assignment order |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as evidence)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> squash | 09:14:46Z -> 09:40:51Z | **1565** |
| payload freeze -> squash | 09:27:31Z -> 09:40:51Z | **800** |
| squash -> done | 09:40:51Z -> 09:43:00Z / 09:44:00Z | **[129, 189]** |
| filed -> done | 09:14:46Z -> 09:43:00Z / 09:44:00Z | **[1694, 1754]** (1565 + 129 = 1694; 1565 + 189 = 1754; identity closes) |
| READY -> done, naive | READY NIC; READY >= filed, READY <= squash | **[129, 1754]** |
| READY -> done, tightened | READY >= payload freeze 09:27:31Z (E6, P) | **[129, 989]** (800 + 189 = 989; identity closes) |
| sweep span / mean gap | 09:40:36Z -> 09:41:19Z, 16 commits | **43** s span; 43/15 = **2.87** s mean gap |

## Question

What does my just-landed row's note chain show about READY->LANDED latency and first-try status — and what should the fleet do first?

**Answer.** This clone prices the lander half of the chain exactly and the builder half through one in-artefact instant. Measured: the squash `afafb831` at 2026-12-13T09:40:51Z, done in the 09:43:00Z-09:44:00Z sweep (B), so the lander leg is **[129, 189] s**; the row was filed 09:14:46Z (D) and its payload's own freeze is 09:27:31Z (P). READY->done is therefore a bracket, never a point: naive **[129, 1754] s**, tightened by the payload freeze to **[129, 989] s**. Exactly one commit in `--all` names the row and it is the squash (M); no FIX-round is relayed and no renewal commit exists — first-try as far as this clone can test, with the hub chain NIC. The READY sha was never relayed and no burst branch survives (0 refs), so the sha is unresolvable post-hoc. First move: stop quoting the bracket as a latency (split it at the filing batch) and build the READY-sha red test five waves have carried in prose.

## Wave position — the sixteen allocated seats, by the sweep

Subject rows (each seat's just-landed fill19c/d row, which landed that seat's wave279 or wave279b study); `filed` is a row-id decode (D), `squash` and `UTC` are git-measured (M), intervals are D from M+B (sweep window 09:43:00Z-09:44:00Z, B).

| Pos | Seat | Subject row | filed (D) | Squash (M) | UTC (M) | Payload lines | squash->done [s] | filed->done [s] |
|---|---|---|---|---|---|---|---|---|
| 1 | git45 | t_2612130914411192c4 | 09:14:41Z | `1f8a07b` | 09:40:36Z | 329 | [144, 204] | [1699, 1759] |
| 2 | git50 | t_2612130914493dbb35 | 09:14:49Z | `abbf03c` | 09:40:40Z | 330 | [140, 200] | [1691, 1751] |
| 3 | git49 | t_261213091448791b1e | 09:14:48Z | `62c869f` | 09:40:42Z | 207 | [138, 198] | [1692, 1752] |
| 4 | git47 | t_26121309144579b624 | 09:14:45Z | `cea11fb` | 09:40:44Z | 196 | [136, 196] | [1695, 1755] |
| 5 | git46 | t_26121309144389ea6f | 09:14:43Z | `7647cf1` | 09:40:47Z | 224 | [133, 193] | [1697, 1757] |
| 6 | **git48** | t_261213091446125cfa | 09:14:46Z | `afafb83` | 09:40:51Z | **394** | **[129, 189]** | [1694, 1754] |
| 7 | git43 | t_26121309143865a4de | 09:14:38Z | `450efcd` | 09:40:55Z | 329 | [125, 185] | [1702, 1762] |
| 8 | git41 | t_261213091437a45c12 | 09:14:37Z | `444fb42` | 09:40:57Z | 344 | [123, 183] | [1703, 1763] |
| 9 | git44 | t_26121309144044ff64 | 09:14:40Z | `216b788` | 09:41:00Z | 192 | [120, 180] | [1700, 1760] |
| 10 | git26 | t_261213091924da6d14 | 09:19:24Z | `fd663db` | 09:41:04Z | 341 | [116, 176] | [1416, 1476] |
| 11 | git23 | t_26121309192125bbbf | 09:19:21Z | `6bbf0f9` | 09:41:07Z | 169 | [113, 173] | [1419, 1479] |
| 12 | git25 | t_2612130919220e2cde | 09:19:22Z | `e1eb1a5` | 09:41:09Z | 367 | [111, 171] | [1418, 1478] |
| 13 | git42 | t_26121309194358acf2 | 09:19:43Z | `0f0ae44` | 09:41:13Z | 304 | [107, 167] | [1397, 1457] |
| 14 | git28 | t_261213091435014d8e | 09:14:35Z | `fd5af9b` | 09:41:15Z | 352 | [105, 165] | [1705, 1765] |
| 15 | git29 | t_26121309192501bb09 | 09:19:25Z | `7dbb6aa` | 09:41:17Z | 379 | [103, 163] | [1415, 1475] |
| 16 | git30 | t_2612130919279e93b6 | 09:19:27Z | `fdf552f` | 09:41:19Z | 369 | [101, 161] | [1413, 1473] |

- The sixteen squashes form one linear parent chain on main (`54a96444` -> `1f8a07b` -> ... -> `fdf552f`), each 1 file; span 43 s, mean gap 2.87 s (M).
- Payload lines: min 169 (git23), max **394 (git48, this study's subject — the largest of the sixteen)**, median 329.5, mean 301.6 (D). First-half positions 1-9 mean 282.8 vs second-half 10-16 mean 325.9: no size/order effect detectable at n=16.

## Replacement wave by this freeze (the refill loop, measured)

The sixteen fill19e replacement rows (this row `t_261213095441727674` filed 09:54:41Z among them) followed the 09:48Z zero-open probe by about six minutes (D). Six of the sixteen seats had landed their wave281 studies by this worktree's freeze (HEAD `815c9aed`, 10:46:38Z):

| Seat | Row filed (D) | Squash (M) | UTC (M) | filed -> squash | Payload (M) |
|---|---|---|---|---|---|
| git23 | 09:54:20Z | `447e74c` | 10:41:37Z | 2837 s | +338 |
| git26 | 09:54:23Z | `e7ae93f` | 10:41:16Z | 2813 s | +331 |
| git29 | 09:54:27Z | `a448e2b` | 10:41:41Z | 2834 s | +333 |
| git44 | 09:54:34Z | `a613ea2` | 10:40:59Z | 2785 s | +203 |
| git47 | 09:54:39Z | `af5a4ba` | 10:41:35Z | 2816 s | +162 |
| git50 | 09:54:44Z | `faae8ba` | 10:41:27Z | 2803 s | +142 |

- filed -> squash: n=6, min 2785 s, max 2837 s, mean **2814.7 s (46 m 55 s)**, spread 52 s (D from M).
- Squash span 10:40:59Z-10:41:41Z = 42 s (M) — the replacement wave lands in bursts of the same shape as the subject sweep it replaces.
- Ten seats (git25, git28, git30, git41, git42, git43, git45, git46, git48, git49) were in flight at this freeze; the refill means above are n=6, never 16.

## Findings

- **F1 — the chain replays from git alone.** One commit in `--all` names the subject row (the squash), 1 file +394, blob `feda3f56` equal at squash and HEAD, ancestor exit 0, 0 surviving burst refs. Everything the hub holds between claim and READY is NIC in this clone; the squash is the only proof-grade object (M).
- **F2 — the READY sha is unresolvable for all sixteen seats.** 0 of 16 subject row ids has any surviving ref (`git for-each-ref`, 256 refs at this run, none match), and no allocation line relays a READY sha (0/16 this wave). Post-hoc, no quoted sha could ever be resolved against the clone (M).
- **F3 — the bracket's upper half is a filing-batch artifact, not seat speed.** The sixteen subject rows come from two filing waves: ten fill19c rows filed 09:14:35Z-09:14:49Z with filed->done lows [1691, 1705] s and uppers [1751, 1765] s; six fill19d rows filed 09:19:21Z-09:19:43Z with lows [1397, 1419] s and uppers [1457, 1479] s. The clusters are separated by 272 s at their filing edges (09:14:49Z -> 09:19:21Z) and 284.8 s between cluster filing means — entirely when the row was filed, not how fast the seat worked. Ranking seats on the naive bracket would fabricate a speed signal (D from M+B).
- **F4 — every study can tighten its own bracket.** The payload's in-artefact freeze (09:27:31Z, P) bounds READY from below, narrowing this row's READY->done from [129, 1754] s to [129, 989] s — 47% of the width removed with no new data source (D from P).
- **F5 — the sweep is a linear pass, and its order is not the filing order.** Sixteen 1-file commits, parent-chained, 43 s span, mean gap 2.87 s; squash->done lows fall monotonically 144 -> 101 s across the pass. The earliest-filed subject (git28, 09:14:35Z) landed 14th; the latest-filed (git30, 09:19:27Z) landed 16th; git45, filed 5 s before git48, landed 1st while git48 landed 6th. Order follows the READY order (NIC), not filing (M for both orders).
- **F6 — first-try, as far as the clone can test.** Exactly one commit names the row in `--all`; no FIX-after-READY renewal commit exists; no FIX-round is relayed by the brief. The hub chain that would prove it is NIC (M+B).
- **F7 — the refill loop runs at ~47 min, not minutes.** Zero-open probe 09:48Z (B) -> replacement rows filed 09:54:20Z-09:54:44Z (D, ~6 min) -> six of sixteen squashed 10:40:59Z-10:41:41Z (M), filed->squash mean 2814.7 s (D). The seat-zeroing is real and the recovery is real, both with numbers (M+B+D).
- **F8 — payload size is not a sweep artifact.** 394 lines is the cohort max against mean 301.6 and median 329.5; first-half vs second-half position means (282.8 vs 325.9) show no monotone size effect at n=16 (D).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = a habit the fleet already has); **N** = not an unchanged repeat (S02: a step that failed 3+ wakes in prose is reformed, not retried as-is). Rank by G first, then total; ties inside a G band broken on N.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Split every READY->done quote at its filing batch and price only the lander leg (squash->done 101-144 s, measured this wave); add the payload-freeze lower bound (READY >= the payload's own CHECK freeze, always in-artefact) to narrow the upper half.** The naive bracket compared fill19d seats as ~272-285 s "faster" than fill19c seats on a pure filing-wave artifact (F3); this row's own quote tightens [129, 1754] -> [129, 989] s (F4). Cost: one sentence per study. Gain: no fabricated seat-speed signal, and the upper half becomes a testable bound. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Build the red test the last five waves have ranked in prose: resolve every quoted READY sha (allocation line and payload stanza) against the clone; fail when the sha does not resolve, its tree does not carry that payload's path, or its subject names another row; treat "no sha quoted" as a reportable state, not a pass.** No test in `tests/` resolves a quoted READY sha against the clone this run, and 0 of 16 seats has any surviving branch (F2) — the absence is the norm, so the test must report it, not skip it. A fault corrected twice in prose gets a check (S07). | 5 | 5 | 4 | 3 | 4 | **21** |
| 3 | **Make the READY-sha relay structural: the lander already writes the sha (`burst/supervisor.py:537-538`); the brief relay drops it (0/16 this wave; 22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16 across waves 263/266b/269/279b/281, quoted by the sibling payloads).** One field per allocation line turns every future bracket into a point. Ranked below 2 only because it depends on a relay change while 2 is decidable today. | 4 | 5 | 5 | 5 | 2 | **21** |
| 4 | **Track the zero-open refill loop as the seat-health metric: probe -> replacement-filing lag (~6 min this wave) and filing -> squash lag (mean 2814.7 s, n=6); sweep order is READY order, not filing order (git28 filed first, landed 14th).** The row's own intent is open >= 50 and every-seat >= 1; these two lags are its only measured pulse (F7). | 4 | 4 | 4 | 4 | 4 | **20** |
| 5 | **Keep the squash chain as the replay object and grade PASS-EQUIV per leg (one commit per row, 1 file, blob-equal at HEAD, ancestor exit 0 — sixteen measured); never pool legs.** Upkeep that keeps every future study replayable at zero cost (F1). | 3 | 5 | 5 | 5 | 4 | **20** |

**Winner: lesson 1 first (24, the only G=5 with N=5 this wave) — do the split-and-tighten quote form in every study from this wave on, because this wave's own numbers show the naive bracket fabricates seat speed from the filing batch (F3) and the payload freeze halves the bracket width for free (F4).** Lesson 2 is the standing S07 obligation and outranks lesson 3 on decidability; lesson 3 is the root fix but an unchanged repeat of the relay gap already ranked by the wave279 and wave281 sibling studies, scored down on N by rule.

## Risks

- Hub legs NIC: every instant between claim and READY is unverifiable in-clone; the brackets rest on the B relays (sweep window) and the P in-artefact freeze.
- The payload freeze is agent-stated wall clock (P): the READY lower bound assumes the supervisor's READY note follows the builder's last artifact; a pause after the last check only widens the bound, never falsifies it.
- Row-id decode is minute precision: every D instant carries up to 60 s of slack; seconds are quoted only where M/P instants exist.
- Refill means are n=6 (six of sixteen replacement seats landed by this freeze); ten seats, including this row, were in flight.
- The in-clone `main` ref (`c1d3673a`) is stale relative to this worktree's base (`815c9aed`, origin/main at the reset); cohort squashes were measured from `--all` objects, which include both.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief: git48 allocation line (just-landed row, landing study), lander swept READY rows 09:43-09:44Z zeroing sixteen seats, leader probe 09:48Z OPEN=0 open total 26, other-open-rows lines (23 landed since 09:27Z cycle280 BASE; 7 READY at 09:23Z now landed; 18 BURST 404 mirror-pending at 09:23Z with 10+ converted; git8 SL-PLAN landed 08:58:52Z) | 2026-12-13 | data (0d) | E3, E12, E13, E14; F7; wave and replacement tables |
| S2 | Git replay this run at HEAD `815c9aed`: subject squash `afafb831` (2026-12-13T09:40:51Z, committer 04:40:51-05:00, parent `7647cf10`, 1 file +394), blob `feda3f56f4dc2a880514a2d2905216f17ae7bbdd` equal at squash and HEAD, `git merge-base --is-ancestor afafb831 HEAD` exit 0, exactly 1 commit in `--all` names the subject row, 0 of 256 refs at this run match it | 2026-12-13 | tool/git (0d) | E7-E11; F1, F2, F6 |
| S3 | The sixteen-subject linear sweep: squashes `1f8a07b`..`fdf552f` on main, 2026-12-13T09:40:36Z-09:41:19Z (43 s span, mean gap 2.87 s, parent-chained, 1 file each); payload line counts 169-394 (wc -l) | 2026-12-13 | tool/git (0d) | E11; F5, F8; wave table |
| S4 | Subject payload `studies/git48-wave279-landing-1213.md` (394 lines, blob `feda3f56`): its CHECK output freeze 2026-12-13T09:27:31Z at HEAD `3ab064f`, suite tail `5093 passed, 4 skipped, 312 xfailed in 100.84s`, its own subject (fill15b) `243700a` done 08:59:18Z | 2026-12-13 | in-artefact (0d) | E6; F4; tightened bracket |
| S5 | Replacement wave by this freeze: squashes `a613ea2` (git44), `e7ae93f` (git26), `faae8ba` (git50), `af5a4ba` (git47), `447e74c` (git23), `a448e2b` (git29) at 2026-12-13T10:40:59Z-10:41:41Z, 1 file each, with row-id decodes filed 09:54:20Z-09:54:44Z | 2026-12-13 | tool/git (0d) | F7; replacement table |
| S6 | Tool: burst supervisor note writers — `burst/supervisor.py:537-538` (SEEN then READY-with-sha), `:102-106` (`notes_of` drops the event `at`); last touch `d5cdeba`, 2026-12-12 | 2026-12-12 | tool (1d) | E4, E5, E7; lesson 3 |
| S7 | Tool: lander gate — `superleader/land_gate.py` `decide()` (newest READY decides, FIX-after-READY hold, sha prefix-match); last touch `2bc5454`, 2026-12-09 | 2026-12-09 | tool (4d) | E8, E12; F6 |
| S8 | Tool: READY-note writer form — `superleader/ready_note.py:49-65` (`READY <branch> <sha12>`, sha >= 7 hex else ValueError); last touch `8d95d45`, 2026-12-08 | 2026-12-08 | tool (5d) | E7 form; lessons 2, 3 |
| S9 | Method: row-id first-12-digits YYMMDDHHMMSS UTC decode — `tests/test_fill23_claim_to_land_1210.py:147-149`; last touch `ba08c52`, 2026-12-11 | 2026-12-11 | method (2d) | E1, E14; all D instants |
| S10 | Tool: study freshness checker (60-day tool / 2-year method classes, `TOOL_LIMIT_DAYS = 60`) — `tools/study_freshness_check.py`; last touch `1a4a4c6`, 2026-12-10 | 2026-12-10 | tool (3d) | source classing; CHECK |
| S11 | Method: seat precedent and relay-decline counts quoted by landed payloads — `studies/git47-wave281-landing-1213.md` and `studies/git50-wave281-landing-1213.md` (22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16 across waves 263/266b/269/279b/281) and `studies/git48-wave279-landing-1213.md` (tiered-evidence form, cohort table); `studies/ready-to-landed-latency-1210.md` (leg definitions) | 2026-12-13 / 2026-12-10 | method (2y) | lessons 1-3; form |
| S12 | Proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, bound, mean, median and rank above | 2026-12-13 | proven math | derived intervals; cohort stats |

Dated tally: S1-S11 = 11 dated sources (S12 proven math, named and excluded per the brief); oldest 2026-12-08, five days inside the 60-day tool threshold at the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave281-landing-1213.md` (Done-when 1: >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave281-landing-1213.md` (60d tool / 2y method classes).
- Suite: `python3 -m pytest -q` (this row adds one studies file and no code).
- Replay proofs: `git log --all --grep=t_261213091446125cfa --oneline` (1 line, the squash); blob equality `feda3f56` at squash and HEAD; `git merge-base --is-ancestor afafb831 HEAD` exit 0; `git for-each-ref | grep 261213091446` empty; the sixteen-squash linear chain; stand-down commands above.

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T11:14:25Z, this row's HEAD `2c45203`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave281-landing-1213.md
34
# brief CHECK before this output block was appended; the count on the final state
# (this block included) is quoted in the READY restate below and re-verified there

$ python3 tools/study_freshness_check.py studies/git48-wave281-landing-1213.md
studies/git48-wave281-landing-1213.md: dated=24 oldest=2026-12-08 reference=2026-12-13
# exit 0; 24 dated sources inside the Sources section, none STALE (oldest 5 days vs the 60d tool limit)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 89.46s
# exit 0 (background run, log /tmp/opencode/final_suite.log); identical tail to the
# pre-row baseline 5093 passed, 4 skipped, 312 xfailed: this row adds one studies
# file and no code

$ git log --all --grep=t_261213091446125cfa --oneline
afafb83 SL-GOAL study git48-wave279-landing-1213 [fill19c] (burst agent git48, row t_261213091446125cfa)
# exactly one commit names the subject row in --all, and it is the main squash

$ git rev-parse afafb831:studies/git48-wave279-landing-1213.md ; git rev-parse HEAD:studies/git48-wave279-landing-1213.md
feda3f56f4dc2a880514a2d2905216f17ae7bbdd
feda3f56f4dc2a880514a2d2905216f17ae7bbdd
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor afafb831 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD

$ git for-each-ref | grep 261213091446 || echo "none"
none
# no burst branch survives for the subject row
```

## READY

READY: branch `burst/t_261213095441727674`; sha `c400534985660ee8cb978858d457c07850519ead` — the commit that first carried this study's measured body on this branch (the commit before it is the FIRST-GO STUDY note; the one after it tightens two phrases; this restating commit carries the measured outputs). This READY block lands in a later commit than the sha it names, so the line and the sha it names are never the same object — the structural pattern stated, not hidden, per `studies/git48-wave279-landing-1213.md`. CHECK output carried with the READY note on the row, per Done-when 3: brief CHECK on the final state **37** >= 5 required; freshness exit 0 `dated=24 oldest=2026-12-08` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** exit 0. Subject landed sha `afafb83164a97357dbc4c5fd48f70ed47a12e6c0` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commits are made by explicit `studies/` path only.

## FILES

studies/git48-wave281-landing-1213.md (new — this file only). The pre-existing `opencode.json` modification was present before this row's first edit and is not part of this row; `git status --porcelain` after this row's commits shows ` M opencode.json` only.