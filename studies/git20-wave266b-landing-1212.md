# SL-GOAL study git20-wave266b-landing-1212 [fill17] — audit of row t_2612130544165ae55a (seat git20): filed 05:44:16Z (D) -> no SEEN+READY second or sha relayed on the git20 line (B, absence) -> LANDED squash `752f521` 06:11:47Z (M) -> done 06:15:55Z (B); READY->LANDED is a bracket [0, 1651] s, never a point; position 13 of 17 in commit and flip order; 1 of 17 allocation lines relays a second (git21, passing decode), omission is the second failure shape after wave263's stale copies

Study date: 2026-12-13
Seat: git20 · Audited row: `t_2612130544165ae55a` (SL-GOAL fill22c study row, cycle263 replacement; its payload is `studies/git20-wave263-landing-1212.md`; this cycle266 fill17 brief labels the git20 line `[fill22c]`, matching the landed subject) · This (fill17) row: `t_261213062226d1b7be`
Slug: `git20-wave266b-landing-1212.md` · File: `studies/git20-wave266b-landing-1212.md`
Vehicle landed by the audited row: `studies/git20-wave263-landing-1212.md` (landed commit `752f521a9af66f0dd20ea5181f66cc80405794de`, 1 file +406 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git20-wave266b-landing-1212.md` -> No such file or directory (exit 2) before this row's first write; `git log --all --oneline -- studies/git20-wave266b-landing-1212.md` -> 0 lines. No row landed this slug first, so nothing is stood down and this file is written. The pre-existing harness `opencode.json` modification in this worktree is left unstaged and uncommitted (only this studies file is added; see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill17 brief (cycle266 replacements); the burst_lander landed git rows with `done_at` 06:14:37Z-06:16:07Z (2026-12-13 UTC), zeroing seventeen seats (git13, git14, git15, git16, git17, git19, git20, git21, git22, git23, git25, git27, git30, git32, git33, git35, git42); leader probes 06:16:59Z and 06:19:38Z identical zero-set (OPEN=0 each); scoped landed >=1306 (cycle266).
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, committer 2026-12-13T03:11:14-05:00 = 08:11:14Z (tier M), subject "SL-GOAL rebrief git1-cycle272-landing-1213 [rebrief1]"; the audited landed commit `752f521` is an ancestor of HEAD (blob equality E8, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T08:40:46Z (`date -u`, read this session before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids). **B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py` definitions). **P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `ls` exit 2; `tools/study_freshness_check.py` is the only file in `tools/`), so this 5-part note ships inside the row's only file, as in `studies/git20-wave263-landing-1212.md:19-26`. This row adds one markdown file and no code, so no new test is written for it; the brief CHECK, the freshness tool and the full suite (via the checker sub-agent) are its tests.

- ASKS: audit my own just-landed fill22c row `t_2612130544165ae55a` (brief: done 06:15:55Z, no SEEN+READY second or sha on the git20 line; its payload is the wave263 study): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds, its place among the seventeen allocated wave266b seats, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers — and never reuse the predecessor's rejected relayed clock (the wave263 audit rejected 03:56:19Z / `bebf41659158` as `t_261213044725155f66`'s predecessor's clock, `studies/git20-wave263-landing-1212.md:126`).
- BEST: extend this seat's own audit chain (wave259 payload -> wave263 payload -> this file) and the tier/span method, instead of rebuilding them. What is new here, measured against those predecessors: (a) the relay fault changed shape — wave263 relayed a stale seat-keyed second on 16/22 lines (6/22 passing decode), wave266b relays a second on only 1/17 lines (git21, passing decode; the other 16 relay `done_at` only), against wave266's 18/20 relayed seconds in the same cycle (`studies/git34-wave266-landing-1212.md:80`); (b) git20's READY->LANDED is therefore a bracket [0, 1651] s, with filed->landed 1651 s and landed->done 248 s as the measured legs; (c) the 17-commit train is the tightest this chain has measured (41 s commit span, 90 s flip span, order preserved 17/17, two parent segments 9+8).
- DATA: (a) brief clocks (B): audited row done 06:15:55Z `[fill22c]`, no READY second/sha on the git20 line; only the git21 line relays a chain (BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`, `[fill1l]`); sweep window 06:14:37Z-06:16:07Z; probes 06:16:59Z/06:19:38Z OPEN=0; scoped landed >=1306 cycle266 (consistent with wave266's >=1289 plus this 17-seat tranche, P+B arithmetic, S5); (b) measured in this clone (M): landed commit `752f521a9af6` (parent `b7ca6f4c9193`, author == committer, both 2026-12-13T01:11:47-05:00 = 06:11:47Z, 1 file +406), blob `5cdc7ff13647` at `752f521` == blob at HEAD, exactly 1 `--all --grep` hit per allocated row (17/17), relayed git21 builder sha `ed529710291c` absent as an object (`git cat-file -t` exit 128); (c) code form: `burst/supervisor.py:102-106` `notes_of` drops `at`, `:36` `STALL_S`, `:537-538` SEEN/READY `hub.note` pair; `superleader/land_gate.py:110` `decide()`, `:137` FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) replay the audited commit and the 16 sibling allocated commits (resolve, parent chain, diff, blob equality, single-commit negative for FIX); (3) decode filing for this row and test what the brief relays against it; (4) census all 17 wave266b allocation lines for relayed seconds/shas; (5) evidence table tiered cell by cell; (6) cohort table with segments, spans and lags; (7) sources; (8) ranked lessons; (9) CHECK, freshness, suite via the checker sub-agent; (10) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with every unrelayed leg named NIC and bounded (READY->LANDED in [0, 1651] s), cohort table (17 seats, two parent-chain segments 9+8, order preserved 17/17), legs as bracket+points (filed->landed 1651 s, landed->done 248 s), FIX verdict bounded, dated sources >=5 inside thresholds, ranked conclusion (first = do first), only this studies file added, CHECK/freshness/suite measured below.

## Question

My fill22c row `t_2612130544165ae55a` (the wave263 study payload) flipped done at 06:15:55Z in the cycle266 tranche-2 sweep that zeroed seventeen seats. Unlike the git21 line, its allocation relays no SEEN+READY second and no READY sha. What does its note chain prove, what is READY->LANDED, was it first-try or FIX rounds, where did it sit among the allocated seats, and what should the fleet do first?

Answer in its own terms: the chain's hub-note legs are unrelayed for this row, so READY->LANDED is a bracket [0, 1651] s, not a point — the honest legs are filed->landed 1651 s (06:11:47Z commit minus 05:44:16Z filing) and landed->done 248 s (filed->done 1899 s). Position is 13 of 17 in both commit and flip order. Fleet-wide this allocation relayed a second on only 1 of 17 lines (git21, the sole passing point: READY->landed 843 s); wave263's fault was a stale second, wave266b's is an omitted one, and wave266 in the same cycle relayed 18/20 — the generator gate wave263 ranked first is still absent and the omission is its second failure shape. There is no FIX round in evidence — one landed commit names this row, as it does all 17.

## Evidence table — audited row t_2612130544165ae55a

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T05:44:16Z (row-id digits `261213054416`) | D | the row existed from that instant; the validity test every relayed second must pass | when git20 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git20 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->landed |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git20 on this allocation line; the brief's 404-mirror wait-note names fill22c/fill20c claimed/todo rows generally, and only the git21 line relays a BURST404 -> mirror pair (05:27:32Z -> 05:31:29Z, B) | B (absence for git20) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall instant (`burst/supervisor.py:36` `STALL_S = 7*60` s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays **none** for git20 (no second, no sha on the git20 line; contrast git21's 05:57:42Z + `ed529710291c`); the payload's READY stanza defers the sha to the row note (wave263 payload, READY section `:392-400`); the allocation row's builder tip `59061856dd1f7c77484357dbb5071a8e7c404f21` is quoted there but resolves to no object in this clone | B (absence) + P + M (code form `:537-538`) | the SEEN/READY pair's shape is hub-note form only; this allocation simply did not relay it for 16 of 17 seats, so no point leg exists to test | the true READY second (only bounded: E11); the READY sha; the SEEN pytest tail text (hub note seconds/text are not in this clone) |
| E5 | Builder commits | the wave263 payload's READY stanza defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_2612130544165ae55a` resolves here (`git cat-file -t 59061856…` exit 128, measured) | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `752f521a9af66f0dd20ea5181f66cc80405794de`, parent `b7ca6f4c91933289eb893d43af86099b01b57c24` (git21 wave263, `b7ca6f4`, 06:11:45Z), author == committer "B4L Fleet", both 2026-12-13T01:11:47-05:00 = 2026-12-13T06:11:47Z, 1 file +406 -0 (`studies/git20-wave263-landing-1212.md`); subject labels the row `[fill22c]`, matching this brief's git20 label | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `752f521`, done 06:15:55Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 248 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none on the git20 line; the only in-clone candidate carrying the file is `752f521`, E6) |
| E8 | Landed equivalence | blob `5cdc7ff13647…` at `752f521` == blob at HEAD for the wave263 file; `git merge-base --is-ancestor 752f521 HEAD` exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130544165ae55a` = 1 line, `752f521`); this brief relays no FIX for git20; fleet-wide the same count is 1 for all 17 allocated rows (measured this run) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave263 payload header (`studies/git20-wave263-landing-1212.md:3-5`) spells this row `t_2612130544165ae55a`, matching the landed subject and this brief's row id; subject `[fill22c]` == brief `[fill22c]` | M + B + P | no header/branch/label mismatch on this row; the relay fault here is omission (E4), not a stale copy | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->landed 1651 s (M+D); landed->done 248 s (B+M); filed->done 1899 s; true filed->READY and READY->landed each in **[0, 1651] s**, summing to 1651 s — a bracket, because no READY second is relayed (E4). The one passing point in this allocation, git21, is READY->landed 843 s (05:57:42Z -> 06:11:45Z, B+M) | D + M + B | the landed leg is measured; the pre-READY/READY-leg split is honestly bounded, not pointed | the split of filed->landed into claim/work/READY-wait |
| E12 | Refill leg (this fill17 row) | done 06:15:55Z -> probe 06:16:59Z (64 s, OPEN=0) -> probe 06:19:38Z (223 s after done, 159 s after probe 1) -> this row filed 2026-12-13T06:22:26Z (D, row-id digits `261213062226`) = 391 s after done, 168 s after probe 2 | B + D | the fill17 wave (17 allocated seats) was filed 168 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the 17 seats in wave266b (brief flips, git-measured commits)

Tier B `done_at` from this brief's allocation lines (only git21 also relays a SEEN+READY second/sha); tier M commit seconds and parent links measured this run; tier D filings decoded this run. Commit order below is also flip order (17/17 preserved). Parent chain: two consecutive segments — positions 1-9 (git42 parent `6d15f914`, SL-X git1 row `t_26121305465105722f`, 06:11:12Z) and positions 10-17 (git19 parent `0252f00b`, git12 wave263 row `t_2612130544033dd84e`, 06:11:37Z) — measured this run; the single segment break is the only non-allocated immediate parent inside positions 1-17.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | Filed (D) | SEEN+READY (B) | READY-filed s | Verdict |
|---|---|---|---|---|---|---:|---|---|---:|---|
| 1 | git42 | `t_2612130544390ea60e` | `ab27b9c` | 06:11:14 | 06:14:37 | 203 | 05:44:39 | — | — | n/p (omitted) |
| 2 | git32 | `t_2612130544342881a2` | `06e132d` | 06:11:16 | 06:14:42 | 206 | 05:44:34 | — | — | n/p (omitted) |
| 3 | git15 | `t_261213054408b71c13` | `be097ae` | 06:11:18 | 06:14:47 | 209 | 05:44:08 | — | — | n/p (omitted) |
| 4 | git23 | `t_261213054419e90d5d` | `eb5e510` | 06:11:21 | 06:15:20 | 239 | 05:44:19 | — | — | n/p (omitted) |
| 5 | git33 | `t_261213054435982fe8` | `9dd54a9` | 06:11:25 | 06:15:29 | 244 | 05:44:35 | — | — | n/p (omitted) |
| 6 | git30 | `t_26121305443165b1e8` | `44ecf3b` | 06:11:27 | 06:15:32 | 245 | 05:44:31 | — | — | n/p (omitted) |
| 7 | git35 | `t_261213054437cb080d` | `4b95a73` | 06:11:29 | 06:15:36 | 247 | 05:44:37 | — | — | n/p (omitted) |
| 8 | git14 | `t_261213054406c4f778` | `70fb049` | 06:11:32 | 06:15:39 | 247 | 05:44:06 | — | — | n/p (omitted) |
| 9 | git16 | `t_261213054409ced5d7` | `965106e` | 06:11:34 | 06:15:41 | 247 | 05:44:09 | — | — | n/p (omitted) |
| 10 | git19 | `t_261213054414da5034` | `fd454ad` | 06:11:39 | 06:15:48 | 249 | 05:44:14 | — | — | n/p (omitted) |
| 11 | git17 | `t_261213054411bb445c` | `44e0a6c` | 06:11:41 | 06:15:50 | 249 | 05:44:11 | — | — | n/p (omitted) |
| 12 | git21 | `t_261213052630304f92` | `b7ca6f4` | 06:11:45 | 06:15:53 | 248 | 05:26:30 | 05:57:42 | +1872 | PASS |
| 13 | **git20 (this seat)** | `t_2612130544165ae55a` | `752f521` | 06:11:47 | 06:15:55 | 248 | 05:44:16 | — | — | n/p (omitted) |
| 14 | git13 | `t_261213054405ecf41d` | `d9b4414` | 06:11:49 | 06:15:58 | 249 | 05:44:05 | — | — | n/p (omitted) |
| 15 | git27 | `t_261213054426370cc0` | `f97f4b4` | 06:11:51 | 06:16:01 | 250 | 05:44:26 | — | — | n/p (omitted) |
| 16 | git25 | `t_26121305442352469d` | `8ac2eb1` | 06:11:53 | 06:16:04 | 251 | 05:44:23 | — | — | n/p (omitted) |
| 17 | git22 | `t_261213054418816914` | `18ed46c` | 06:11:55 | 06:16:07 | 252 | 05:44:18 | — | — | n/p (omitted) |

Derived cohort numbers (all stdlib `datetime`, computed this run): commit span **41 s** (06:11:14Z-06:11:55Z), flip span **90 s** (06:14:37Z-06:16:07Z), span difference **+49 s**; lags 203-252 s (first 203 s, last 252 s, git20 248 s = 26 s tail to last commit + 162 s dwell last-commit->first-flip + 59 s flush first-flip->git20 flip, verified); order preservation 17/17. Filed->landed legs run 1595-1664 s across the sixteen fill22c rows (git20 1651 s) and 2715 s for git21, whose filing (05:26:30Z, `[fill1l]`) predates the fill22c wave by ~18 min. All 17 landed commits: author == committer, one `--all --grep` hit each, blob at the landed commit == blob at HEAD for every payload (measured this run).

### Wave266b relay census — all 17 allocation lines tested for a relayed second (B)

Each allocation line in this brief was checked for a relayed SEEN+READY second (and sha): **17 of 17 lines relay a `done_at`; 1 relays a second (git21); 16 relay none.** The sole relayed second passes decode: git21 filed 05:26:30Z (D), SEEN+READY 05:57:42Z is +1872 s, its full relayed chain is BURST404 05:27:32Z (+62 s after filing) -> BRIEF-MIRROR 05:31:29Z (+237 s) -> SEEN+READY 05:57:42Z (+1573 s), READY->landed 843 s and READY->done 1091 s as points; its relayed builder sha `ed529710291c` resolves to no object in this clone (`git cat-file -t` exit 128, measured this run) and is not its landed squash `b7ca6f4` — a builder tip superseded by landing, a different tier (E5/E6). Contrast the two preceding waves in this chain: wave263 relayed a second on 22/22 lines but 16 predated filing (6/22 passing, ten exact predecessor copies, `studies/git35-wave263-landing-1212.md:174-196`); wave266 (same cycle, earlier tranche) relayed seconds on 18/20 lines (`studies/git34-wave266-landing-1212.md:80`). Wave266b relayed 1/17. No brief-generator gate for "READY second present, >= filed, keyed by row id" was found in this clone (searched `tools/` and `tests/` this run; `tools/` holds only `study_freshness_check.py`) — the omission is the un-gated state taking its second shape, exactly what a completeness gate catches and a decode-only gate on present seconds would miss entirely.

## Findings

**F1 — This row's READY->LANDED is a bracket, not a point: no second was relayed at all.** The git20 line carries `done_at` 06:15:55Z (B) and nothing else; the payload's READY stanza defers its sha to a hub note not in this clone (E4/E5). The honest legs are filed->landed 1651 s and landed->done 248 s; filed->READY and READY->landed each lie in [0, 1651] s. Any audit quoting a READY point for this row — above all the predecessor's rejected 03:56:19Z — invents it.

**F2 — The relay fault changed shape across three waves: stale (wave263) -> omitted (wave266b), in the same cycle as a complete wave266.** Wave259 measured 25/25 passing decode by hand; wave263 measured 6/22 with seat-keyed stale copies; wave266b measures 1/17 relayed (the one relayed line passing, git21), while wave266 earlier in cycle266 relayed 18/20. A habit measured good, then stale, then absent is not a property of the generator — it is luck, and which shape the next wave gets is unmeasured until someone re-runs this census by hand. The completeness half of the gate matters as much as the decode half.

**F3 — One tight train, two segments, perfect order preservation.** The 17 commits land 06:11:14Z-06:11:55Z (41 s) and flip 06:14:37Z-06:16:07Z (90 s), commit order == flip order 17/17, parent chain in two segments (9+8) broken by git12's wave263 commit `0252f00b` (06:11:37Z) between positions 9 and 10. git20's lag 248 s decomposes exactly as 26 s tail to last commit + 162 s dwell last-commit->first-flip + 59 s flush first-flip->git20 flip; quoting cohort "speed" without the segment/span arithmetic misattributes the +49 s span expansion (the mirror image of wave263's -208 s compression).

**F4 — Sixteen brackets and one point must never be pooled.** The sixteen fill22c rows admit only brackets [0, filed->landed] with filed->landed 1595-1664 s (a 69 s spread — sweep timing, not seat speed); git21 alone admits points (READY->landed 843 s, READY->done 1091 s) and its filed->landed 2715 s is an outlier only because its `[fill1l]` filing predates the wave. Pooling the point with the brackets into one READY->LANDED statistic mixes populations and is invalid; so is ranking seats by the 203-252 s lags, which are flush position.

**F5 — First-try in the bounded sense, fleet-wide: zero FIX rounds in evidence, and builder shas are not landed shas.** Exactly one landed commit names each of the 17 rows (E9), and this brief names no FIX for any of them. The one relayed READY sha (`ed529710291c`, git21) resolves to no object in this clone (exit 128) and matches no landed commit — it is a builder tip superseded by landing, a different tier from the LANDED sha (`b7ca6f4` there, `752f521` here). Any audit checking a relayed sha against the landed squash sha false-fails; the tiers must stay distinct.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain, C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Lock presence + decode into the brief generator as one gate: every allocation line relays its SEEN+READY second and builder sha keyed by exact row id (never by seat), validated >= the row's decoded filing, else the line relays an explicit `n/p` and the leg is reported as a bracket.** Wave259 proved the habit can reach 25/25 by hand; wave263 proves it goes stale (6/22) without the gate; wave266b proves a decode-only gate is not enough — the second vanished on 16/17 lines in the same cycle where wave266 relayed 18/20. One presence check + one decode compare per line (`tests/test_fill23_claim_to_land_1210.py` definitions); red on wave266b's 16 omitted lines and wave263's git35 -3032 s line, green on git21's relayed chain. The S07-shaped fix, now refuted twice in two shapes. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Report READY->landed as a bracket whenever no validated READY second is relayed: [0, filed->landed].** git20: [0, 1651] s, never a transplanted predecessor point. The one validated row keeps points (git21 843 s); the sixteen omitted rows keep brackets (filed->landed 1595-1664 s). Never pool points and brackets into one fleet statistic. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote segment structure, spans and order preservation before any cohort latency comparison: wave266b commit span 41 s, flip span 90 s, difference +49 s, lags 203-252 s, two parent segments 9+8 broken by git12's `0252f00b`; state the train's segments when it is not one.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Adopt git21's relayed line as the template shape — BURST404 -> mirror -> SEEN+READY second + sha, all B-tier — and keep its sha tier distinct: `ed529710291c` is a builder tip (absent object, exit 128), never the landed squash (`b7ca6f4`); a relayed second without its sha (or vice versa) relays as `n/p`.** | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row (1 each, 17/17 here) + "FIX rounds: none in evidence" — never bare "first-try"; keep relayed builder READY shas distinct from landed squash shas.** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead because rule 1 is the check that makes every other leg in every future wave trustworthy) — DO THIS FIRST: gate presence, row-id keying and decode of every relayed READY second.** This is the S07-shaped fix refuted twice (wave263 stale, wave266b omitted): build the check that fails red on the fault first, then green, never only a sentence in notes.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (cycle266 replacements): 17-seat allocation with row ids, done/commit seconds, `[fill22c]`/`[fill1l]` tags (git20 line: `t_2612130544165ae55a` done 06:15:55Z, no READY second/sha; git21 line: BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`); flips 06:14:37Z-06:16:07Z; probes 06:16:59Z + 06:19:38Z OPEN=0; scoped landed >=1306 | 2026-12-13 | data (0d) | E4, E6, E7, E9, E10, E11, E12, cohort |
| S2 | Landing squash `752f521a9af66f0dd20ea5181f66cc80405794de` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E6, E8, E9, F1, F5 |
| S3 | Subject artefact `studies/git20-wave263-landing-1212.md` (the file the subject row wrote; wall-freeze wording `:49-50` / `:129`, predecessor READY identity `:123` / `:145` / `:314`, builder READY line `:392-400`) | 2026-12-13 | tool (0d) | E4, E5, E10, F1, F5 |
| S4 | Predecessor form — `studies/git20-wave263-landing-1212.md` structure, tiers and its lesson 1/2, re-priced here as a filing guard and a bound | 2026-12-13 | method (0d) | structure, lessons 1-3 |
| S5 | Seat chain before it — `studies/git20-wave259-landing-1212.md` and `studies/git20-wave255-landing-1212.md` via S3/S4: session-freeze convention this file extends | 2026-12-13 | method (0d) | E8 tiering, F5 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:36` (`STALL_S`), `:474` (404 BURST note), `:537-538` (SEEN then READY writers, READY sha `[:12]`) — re-read this session | 2026-12-13 | tool (0d) | E2, E3, E4 |
| S7 | `superleader/land_gate.py:110` (`decide()`), `:137` (hold on FIX after READY) — re-read this session | 2026-12-13 | tool (0d) | E9, F5 |
| S8 | `tools/study_freshness_check.py` — 60-day / 2-year age classes | 2026-12-13 | method (0d) | source classing, CHECK |
| S9 | stdlib `datetime` — leg decomposition, filing-decode guard, cohort span/median arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, E11, E12, cohort |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-13); S9 is proven math, named and excluded per the brief. No number above rests on an invented timestamp; every hub second not relayed by S1 is marked NIC, and every relayed READY second that fails the filing guard is rejected by name (E4/E11), never silently dropped.

## Risks and what would refute this study

- If hub notes for `t_2612130544165ae55a` surface with a FIX after READY, F5's bounded negative falls and the row regrades as a FIX-round landing; the git half (one squash) would still hold, which is why the grade is stated in two carriers.
- If row-id decode does not encode filing time for the allocation rows, E11's guard weakens — but the decode is the family convention (wave259 filed stamps at `:119`/`:128` decode identically), git20's case is independently proven by the payload's own identity claim (E4/E10), and a refutation would have to move 16 filings at once.
- If the brief's READY column was intended as predecessor-subject clocks for `[fill22c]` seats (a labelling choice, not a join bug), lesson 1 still stands as worded — relay each clock labelled by the row it belongs to — but F2's "16/17 defect" count would regrade as a labelling defect. Either way the face lags must not be pooled, which is the load-bearing claim.
- If a sibling wave266b squash stamp later contradicts its brief-tier done second by more than the flip tail (248 s here), the cohort done-span figures must be recomputed at tier M; git20's own legs are already git-anchored at the squash end.
- The wall-freeze leg (F3) rests on the cohort's measured commit/flip instants and the payload's self-stated freeze at `studies/git20-wave263-landing-1212.md:49-50` / `:129`; if the builder's session in fact wrote the file before taking that freeze, the 1282 s leg would contain only checks/commits — the study states the bound rather than resolving it, and the lessons ask only for honest READY labelling.

## FILES

studies/git20-wave266b-landing-1212.md (new — this file only). The `opencode.json` modification is a pre-existing harness seat edit present before this row's first edit, left uncommitted (never staged by this row).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave266b-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130544165ae55a --oneline` (1 line); `git rev-parse 752f521:studies/git20-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave263-landing-1212.md`; `git merge-base --is-ancestor 752f521 HEAD` (exit 0); `git cat-file -t 59061856dd1f7c77484357dbb5071a8e7c404f21` (fails in this clone, E5); `git status --porcelain` shows only this file added (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:40:46Z at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave266b-landing-1212.md
21
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git20-wave266b-landing-1212.md
studies/git20-wave266b-landing-1212.md: dated=11 oldest=2026-12-13 reference=2026-12-13
# exit 0; dated count above is the final-state run

$ git log --all --grep=t_2612130544165ae55a --oneline
752f521 SL-GOAL study git20-wave263-landing-1212 [fill22c] (burst agent git20, row t_2612130544165ae55a)
# exactly one commit names the subject row -> no FIX round after READY (E9)

$ git rev-parse 752f521:studies/git20-wave263-landing-1212.md ; git rev-parse HEAD:studies/git20-wave263-landing-1212.md
5cdc7ff136471df944e72a579a3ecfff1a019f9c
5cdc7ff136471df944e72a579a3ecfff1a019f9c
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 59061856dd1f7c77484357dbb5071a8e7c404f21 -> fatal: could not get object info (exit 128, E5)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave266b-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 87.08s (0:01:27)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_261213062226d1b7be` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git20-wave266b-landing-1212.md`). Subject landed sha `752f521a9af66f0dd20ea5181f66cc80405794de` (E6, blob-equal to HEAD). CHECK output: brief CHECK 21 >= 5 required; freshness exit 0 (final-state re-run); full suite 5093 passed, 4 skipped, 312 xfailed in 87.08s (exit 0, checker sub-agent). The pre-existing `opencode.json` modification is a harness seat edit present before this row's first edit, left uncommitted (never staged by this row).
