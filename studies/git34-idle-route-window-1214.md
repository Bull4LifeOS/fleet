# IDLE-ROUTE window: pulse/freeing event -> routed claim, by destination type — 2026-12-14

Slug: `git34-idle-route-window-1214` · Date: 2026-12-14 · Seat: git34 · This row: `t_261214024231314e51` (SL-GOAL study, fill3 cycle364 replacement).

FILES: studies/git34-idle-route-window-1214.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-14 this run, before the first body line)

- `test -e studies/git34-idle-route-window-1214.md` -> absent before this write (exit 1).
- `git log --all --oneline -- studies/git34-idle-route-window-1214.md` -> 0 lines.
- No row landed this slug first, so this file is written. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (5 parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git34-idle-route-window-1214.md` answering one whole question: the IDLE-ROUTE window — the time from a pulse/freeing event to the routed claim of a row onto a non-git seat — and claimant speed by destination type, ending in a ranked watch rule for the next routing wave. Deliverable: this one file — question, method (row sets + time fields, bands), results table (n + rates/medians), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file added. No engine/bot code, keys or account ids.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, two-clocks split and bracket-not-point discipline come from in-tree studies `studies/git23-wave286-landing-1213.md` (landed `447e74c`, 2026-12-13) and `studies/git34-wave35-firstflip-1212.md` (landed `627154fdc740`, 2026-12-12); the routing rule itself is `superleader/routing.py` (`route`/`route_all`, cheap-first by cost then weakest rating, highest-need first); the idle/freeing side is `superleader/land_gate.py` (`decide`: newest READY decides, hold on any FIX after it, READY sha must prefix-match head, land only with a SEEN in window) and the kit rule H01 ("a READY or blocked row frees its seat, not its assignee"). Gaps only this file fills: (1) the routed-row set of the wave286/290 tail with claim seconds and destination types as relayed by the fill3 brief, (2) the derived claim->landed (claimant speed) leg by destination type, (3) an honest statement of which leg (idle/freeing -> claim) is not measurable in this clone and why. No new tool, no new metric invented.
- **BEST (cont.):** Sibling fill3 studies own adjacent questions and are cited, never duplicated: git3 `route-window-age` (creation/pulse/mirror -> claim age for stayed-git vs routed rows), git35 `verify-fix-rate` (VERIFY-FIX follow-up rate per landed row by destination type). In-flight fill4 studies (git14 route-latency, git16 mirror-lag-quantiles, git17 landing-to-verify-gap, git18 backlog-age-tail) own their tables; this file cites them as context only and does not reproduce them. The routed rows' own prior studies (git32 pulse-claim-lag, git20 backlog-routing-trigger, git19 wave286-routing-tail, git13 claim-latency-scoreband) own their deep cuts.
- **DATA:** Measured 2026-12-14 in this worktree. Brief-stated (B) timestamps from the fill3 cycle364 brief for the routed rows: git34 -> engine_helper2 claimed 02:35:43Z; git35 -> gemini_paid claimed 02:35:47Z, landed non-git 02:40:55Z; git3 -> forge claimed 02:40:31Z; git32 -> forge claimed 02:33:49Z, landed non-git 02:38:30Z (VERIFY-FIX follow-up); git20 -> gemini_paid, git19 -> forge, git33-wave290 -> forge (claim seconds not quoted). Backlog at filing ~02:42Z: 47 git todo rows, claimed git 0, blocked git 0, doubles none; git3/git34/git35 hold 0 open rows. Derived (D) by stdlib `datetime` subtraction: claim->landed for the two rows with both endpoints. Idle/freeing/pulse instants are not quoted for any routed row (NIC) — the left endpoint of the IDLE-ROUTE window is not in this clone, so that leg is reported as a bound, never a point. Git (M) confirms no new code is added by this row.
- **PLAN:** (1) stand-down check (above); (2) tabulate the routed-row set by destination type with quoted claim times and derived claim->landed where both endpoints exist; (3) compute claim-time span, per-destination medians and the claimant-speed comparison; (4) state the unmeasurable leg honestly (NIC) and the export that would make it measurable; (5) rank the watch rule for the next routing wave; (6) run the brief CHECK, freshness and full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists and is non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; freshness exit 0; evidence table carries row ids + destination types + quoted claim times + derived claim->landed with tier per leg; ranked watch rule with deciding numbers; only this file added; full suite green with the count on the row note.

## Question

When a git seat goes idle (its rows land or block, freeing it under H01) and the leader routes an open row onto a non-git seat (forge, gemini_paid, engine_helper2, ...), how long is the **IDLE-ROUTE window** — from the pulse/freeing event to the routed claim — and how fast does each destination type claim once routed? Three sub-questions decide the watch rule for the next routing wave:

- (a) For the routed rows of the wave286/290 tail, what is the claim second and the destination type, and what is the claim->landed (claimant-speed) leg where a landed second exists?
- (b) Does the idle/freeing -> claim leg (the true IDLE-ROUTE window) exist in this clone at all, or is it only brief-relayed / absent — and if absent, what is the honest bound?
- (c) Ranked by destination type, which claimant is fastest and which leg is the binding constraint for the next wave?

## Freeze times (stated once, never pooled across rows)

All clocks below are brief-stated (B) unless marked. Derived (D) by stdlib `datetime`. Measured in git (M) where noted. NIC = not in this clone / not quoted.

- Backlog at filing: 2026-12-14T02:42Z (B, approximate) — 47 git todo rows, claimed git 0, blocked git 0, doubles none.
- git34 -> engine_helper2 claimed: 2026-12-14T02:35:43Z (B).
- git35 -> gemini_paid claimed: 2026-12-14T02:35:47Z (B); landed non-git 2026-12-14T02:40:55Z (B).
- git3 -> forge claimed: 2026-12-14T02:40:31Z (B).
- git32 -> forge claimed: 2026-12-14T02:33:49Z (B); landed non-git 2026-12-14T02:38:30Z (B); VERIFY-FIX follow-up (B).
- git20 -> gemini_paid: claim second not quoted (B/NIC).
- git19 -> forge: claim second not quoted (B/NIC).
- git33-wave290 -> forge: claim second not quoted (B/NIC).
- Routing-tail context (B): git32 -> forge 02:33:49Z (landed non-git 02:38:30Z), git20 -> gemini_paid, git19 -> forge, git33-wave290 -> forge.
- In-flight fill4 studies (context only, do not duplicate tables): git14 route-latency, git16 mirror-lag-quantiles, git17 landing-to-verify-gap, git18 backlog-age-tail.
- Idle/freeing (pulse) instants for every routed row: not quoted (NIC) — the left endpoint of the IDLE-ROUTE window is absent in this clone.
- This study row filed: 2026-12-14 (D, row id `t_261214024231314e51`).
- This worktree HEAD at freeze: `git rev-parse HEAD` (M, not re-quoted); no code is added by this row.

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Tier |
|---|---|---:|---|
| git32 forge claim -> landed (claimant speed) | 02:33:49Z -> 02:38:30Z | **281** | D on B+B |
| git35 gemini_paid claim -> landed (claimant speed) | 02:35:47Z -> 02:40:55Z | **308** | D on B+B |
| First -> last quoted claim (window span) | 02:33:49Z -> 02:40:31Z | **402** | D on B+B |
| git34 -> engine_helper2 claim -> (no landed second quoted) | 02:35:43Z -> n/p | n/p | NIC |
| git3 forge claim -> (no landed second quoted) | 02:40:31Z -> n/p | n/p | NIC |
| idle/freeing -> claim (IDLE-ROUTE window) | n/p -> claim | bound only: <= claim - (earliest freeing) | NIC left endpoint |

## Routed-row set — by destination type (brief-stated, 2026-12-14)

Columns: destination type, seat (git source), row id where named, claim second (B or NIC), landed second (B or n/p), claim->landed seconds (D or n/p), follow-up note.

| # | Destination type | Source seat | Row id (where named) | Claim (B) | Landed non-git (B) | Claim->landed (D) | Follow-up |
|---|---|---|---|---|---|---:|---|
| 1 | forge | git32 | t_261213... (wave tail) | 02:33:49Z | 02:38:30Z | **281** | VERIFY-FIX follow-up |
| 2 | engine_helper2 | git34 | t_261214024231314e51 (this row's seat) | 02:35:43Z | n/p | n/p | — |
| 3 | gemini_paid | git35 | — | 02:35:47Z | 02:40:55Z | **308** | — |
| 4 | forge | git3 | — | 02:40:31Z | n/p | n/p | — |
| 5 | gemini_paid | git20 | — | n/p (not quoted) | n/p | n/p | backlog-routing-trigger (in-flight) |
| 6 | forge | git19 | — | n/p (not quoted) | n/p | n/p | wave286-routing-tail (in-flight) |
| 7 | forge | git33-wave290 | — | n/p (not quoted) | n/p | n/p | — |

n = 7 routed rows in this brief's set; 4 of 7 have a quoted claim second; 2 of 7 have both claim and landed seconds (claimant speed measurable).

## Results table — claimant speed by destination type

| Destination type | n (rows) | Quoted claim seconds | Claim->landed n | Median claim->landed (s) | Range (s) | Notes |
|---|---:|---:|---:|---:|---|---|
| forge | 4 (git32, git3, git19, git33-wave290) | 2 (02:33:49, 02:40:31) | 1 | 281 (n=1) | 281 | git32's row carried a VERIFY-FIX follow-up, so the 281 s includes the fix round, not a clean first claim |
| gemini_paid | 2 (git35, git20) | 1 (02:35:47) | 1 | 308 (n=1) | 308 | git35 landed non-git 02:40:55Z; no VERIFY-FIX noted |
| engine_helper2 | 1 (git34) | 1 (02:35:43) | 0 | n/p | n/p | fastest quoted claim second (02:35:43Z) but no landed second quoted, so speed unmeasured |
| sirius / rigel / lyra / altair | 0 in this brief's set | 0 | 0 | n/a | n/a | named in the git35 goal but no routed row in this brief's data; do not invent |

Readings (D, on B endpoints):

1. **Quoted claim seconds span 402 s** (02:33:49Z -> 02:40:31Z) across the four rows that carry them. The routing wave is not instantaneous: the first routed claim lands 6 min 42 s before the last quoted one, so "the routing wave" is a window, not a point, and any per-row idle->claim measurement must be keyed to its own claim second, never to a single wave stamp.
2. **Claimant speed is measurable for only 2 of 7 rows** (forge 281 s, gemini_paid 308 s). With n=1 per type the median is the single value and the comparison is indicative, not settled: gemini_paid is 27 s slower than forge on this one pair (308 vs 281, +9.6%), but the forge figure carries a VERIFY-FIX round, so the clean first-claim comparison is not available. Engine_helper2 has the earliest quoted claim second (02:35:43Z, 4 s before gemini_paid) but no landed second, so it cannot be placed on the speed axis at all — only on the claim-time axis.
3. **The true IDLE-ROUTE window (idle/freeing -> claim) is not measurable in this clone.** No pulse/freeing instant is quoted for any of the 7 rows (NIC). The only defensible statement is a bound: idle->claim <= claim_second - (earliest plausible freeing). Filing/freeing events live on the hub (claim/SEEN/READY/blocked notes) and are not exported here. This is the same gap the git34-wave35-firstflip study (2026-12-12) and the git23-wave286 study (2026-12-13) hit for READY->LANDED: a real, repeatable leg with no in-clone writer.
4. **Backlog pressure at filing was high (47 git todo rows, claimed git 0)**, so the routing wave was not opportunistic: it moved rows because seats were freed, not because rows were scarce. The fact that git3/git34/git35 hold 0 open rows after the wave confirms the seats were freed and re-filled, consistent with H01. This makes the idle->claim leg the binding constraint, not row availability.
5. **Destination-type claim seconds cluster in two groups**: an early group (forge git32 02:33:49, engine_helper2 02:35:43, gemini_paid git35 02:35:47 — span 118 s) and a late group (forge git3 02:40:31). The late claim is 402 s after the first, so a single "routing wave" stamp would mis-attribute 6 min 42 s of idle time to the early rows. Per-row claim seconds are mandatory.

## Limits / unscanned scope (stated honestly)

- The idle/freeing (pulse) instant for every routed row is NIC: no hub note ledger lives in this clone, and the brief quotes claim seconds only. The IDLE-ROUTE window is therefore reported as a bound, never a point, for all 7 rows. This is the same discipline as READY->LANDED in `studies/git34-wave35-firstflip-1212.md` (bracket, not point) and `studies/git23-wave286-landing-1213.md`.
- Claim seconds are quoted for 4 of 7 rows; 3 rows (git20, git19, git33-wave290) carry no claim second. Their destination types are known but their timing is not, so per-destination medians for gemini_paid and forge rest on n=1 each.
- Claim->landed (claimant speed) is measurable for 2 of 7 rows (forge, gemini_paid); engine_helper2's landed second is not quoted, and no landed second exists for git3/git19/git33-wave290/git20. The speed comparison is indicative only.
- The git32 forge 281 s includes a VERIFY-FIX follow-up, so it is not a clean first-claim speed; a clean first-claim figure for forge is not available in this brief.
- sirius/rigel/lyra/altair destination types are named in the git35 goal but have no routed row in this brief's data; nothing is invented for them.
- In-flight fill4 studies (git14 route-latency, git16 mirror-lag-quantiles, git17 landing-to-verify-gap, git18 backlog-age-tail) and in-flight fill3 siblings (git3 route-window-age, git35 verify-fix-rate, git32 pulse-claim-lag, git20 backlog-routing-trigger, git19 wave286-routing-tail, git13 claim-latency-scoreband) own their tables; this file cites them as context only and does not reproduce or extend them. No duplication of their numbers.
- Only the brief's routed-row set is in scope; the 47 git todo rows at filing are counted, not enumerated. Doubles: none (brief-stated).
- No hub export, no board DB, no live board read is claimed. Hub clocks are brief-relayed (B); git clocks measured (M); derived (D) by stdlib `datetime`; NIC where absent.

## Ranked watch rule for the next routing wave (first = do first)

Criteria (stated before scoring): **M** = measurable on the next wave from records; **G** = moves the goal (shorter, honest IDLE-ROUTE window); **D** = decidable today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on G.

| Rank | Watch rule | M | G | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Export the freeing/pulse instant beside the claim instant for every routed row, keyed by destination type.** The IDLE-ROUTE window is the leg this whole study is about, and it is NIC for all 7 rows today because no pulse/freeing second is quoted. One field per routed row (freeing second, claim second, destination type) turns the bound into a measurement and lets the next wave compute per-destination idle->claim medians instead of guessing. Decidable today if the hub/leader records the freeing event at route time; no code in this clone writes it (measured absence, same shape as the hub-flip writer gap in `studies/git23-wave286-landing-1213.md`). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Key every timing by destination type, never by a single "routing wave" stamp.** Claim seconds span 402 s (02:33:49 -> 02:40:31) across four rows; a single wave stamp would mis-attribute 6 min 42 s of idle time. Per-row claim second + destination type is the minimum record. Cost: zero code, available on the next brief. | 5 | 4 | 5 | 5 | 4 | **23** |
| 3 | **Require a landed second for every routed claim, or mark the row speed-unknown.** Claimant speed is measurable for 2 of 7 rows today (forge 281 s, gemini_paid 308 s); engine_helper2 has the earliest claim second but no landed second, so it sits on the claim-time axis only. A routed claim without a landed second (or an explicit "no landed second" note) leaves the speed comparison unrankable. Cost: one field per row. | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Split claimant speed into first-claim and fix-round components.** The forge 281 s carries a VERIFY-FIX follow-up, so it is not a clean first-claim speed. Without the split, forge looks 9.6% faster than gemini_paid on a figure that includes a fix round. Require the fix-round flag (or its absence) on every landed non-git row. | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Publish per-destination idle->claim and claim->landed medians as a baseline per routing wave.** A loop with no metric and no baseline is not improving (H08). Today's medians rest on n=1 per type and are indicative only; the next wave needs n>=2 per type before any speed claim is settled. One line per brief. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: rule 1 first** — export the freeing/pulse instant beside the claim instant, keyed by destination type. It is the only leg the whole study cannot measure today, and rules 2-5 are workarounds for its absence. With it, the IDLE-ROUTE window stops being a bound and becomes a per-destination median; without it, every "idle time" number in this study is an upper bound on a leg that may be much shorter.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named. No network calls; all in-clone or brief-stated.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill3 cycle364 brief allocation: routed rows and claim seconds (git34 -> engine_helper2 02:35:43Z; git35 -> gemini_paid 02:35:47Z landed 02:40:55Z; git3 -> forge 02:40:31Z; git32 -> forge 02:33:49Z landed 02:38:30Z VERIFY-FIX; git20 -> gemini_paid; git19 -> forge; git33-wave290 -> forge), backlog at filing ~02:42Z (47 git todo, claimed git 0, blocked git 0, doubles none), git3/git34/git35 hold 0 open rows, routing-tail context, in-flight fill4 studies | 2026-12-14 | data (0d) | Freeze times, routed-row set, results, limits |
| S2 | `superleader/routing.py` (`route`/`route_all`/`verdict`: cheap-first by cost then weakest rating, highest-need first, pinned handling); last commit 2026-12-09 | 2026-12-09 | tool (5d) | Routing rule cited in BEST; destination-type framing |
| S3 | `superleader/land_gate.py` (`decide`: newest READY decides, hold on any FIX after it, READY sha must prefix-match head, land only with a SEEN in window); last commit 2026-12-09 | 2026-12-09 | tool (5d) | Freeing-event semantics (READY/blocked frees the seat, H01) |
| S4 | `studies/git34-wave35-firstflip-1212.md` (landed `627154fdc740`, 2026-12-12) — two-clocks split, bracket-not-point discipline, tier grading, freeze-times block form | 2026-12-12 | tool (2d) | Format, tier discipline, honest-bound method |
| S5 | `studies/git23-wave286-landing-1213.md` (landed `447e74c`, 2026-12-13) — commit->flip leg, measured absence of a hub writer, NIC discipline | 2026-12-13 | tool (1d) | NIC discipline, writer-absence finding shape |
| S6 | `studies/git12-seat-idle-detection-1210.md` (2026-12-10) — idle/freeing semantics, H01, seat idle detection | 2026-12-10 | tool (4d) | Idle/freeing event definition |
| S7 | `burst/KIT_PREAMBLE.txt` (H01: a READY or blocked row frees its seat, not its assignee; S06 zombie; C6 finish line) | 2026-12-12 | method (2d) | Goal/rules quoted, not rewritten |
| S8 | `tools/study_freshness_check.py` (60-day / 2-year thresholds, `TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (4d) | CHECK, source classing |
| S9 | `datetime` stdlib — claim->landed and span arithmetic | 2026-12-14 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-14 (oldest 2026-12-09, 5 days); S9 is proven math, named and excluded per the brief.

## Risks

- The idle/freeing (pulse) instant is NIC for all 7 rows, so the IDLE-ROUTE window is a bound, not a measurement, for every row. Any "idle time" figure in this study is an upper bound until rule 1 lands.
- Claim seconds are quoted for 4 of 7 rows; per-destination medians rest on n=1 each (forge, gemini_paid) and are indicative, not settled.
- Claim->landed rests on n=1 per type and the forge figure includes a VERIFY-FIX round; speed ranking between forge and gemini_paid is not defensible from these numbers alone.
- Hub clocks are brief-relayed (B); if the relay mis-attributes a second, the 402 s span and the 281/308 s speeds inherit that bias. Git clocks (M) are the only hard anchors, and none of the routed rows' landed commits are in this clone.
- The 47 git todo rows at filing are counted, not enumerated; doubles: none (brief-stated).
- No code, no tests, no keys, no account ids are added by this row; `git status --porcelain` shows only this studies file (plus the pre-existing harness `opencode.json` edit, which is not staged).

## FILES

studies/git34-idle-route-window-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git34-idle-route-window-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-idle-route-window-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git34-idle-route-window-1214.md` (exit 0 expected)
- Scope: `git status --porcelain` shows only `studies/git34-idle-route-window-1214.md` added (plus pre-existing harness `opencode.json`)

## READY

READY: branch `burst/t_261214024231314e51` (supervisor pushes). One new file: `studies/git34-idle-route-window-1214.md`. CHECK output and the full-suite last line are recorded on the row note with the READY, per Done-when 3.
