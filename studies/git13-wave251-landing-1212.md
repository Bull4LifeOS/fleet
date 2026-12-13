# git13 wave251 landing 1212: auditing my own fill21 row t_261213015152640e84 — SEEN+READY 02:17:15Z (2026-12-13), squash `20f07ba` 02:26:52Z, done 02:29:46Z — READY->done 751 s is 3rd of 19 READY-relayed seats as span arithmetic (READY span 888 s -> done span 45 s, diff -843 s), filed->READY 1523 s unsplittable, the mirror image of wave247's 19th-of-21

Study date: 2026-12-13
Seat: git13 · Audited (just-landed) row: t_261213015152640e84 (SL-GOAL fill21 study row, cycle247 replacement; its payload is `studies/git13-wave247-landing-1212.md`, landed squash `20f07ba26161a3a6d5aee4e6e5f644772f773247`, 1 file +190) · This (fill22) row: t_261213023616f1752f (filed 2026-12-13T02:36:16Z by row-id decode)
Slug: `git13-wave251-landing-1212.md` · File: `studies/git13-wave251-landing-1212.md`

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present in `git status` before this row's first edit). It is not row work, is not staged, and is not committed by this row; the same precedent is recorded in the audited payload at `studies/git13-wave247-landing-1212.md:7`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test ! -e studies/git13-wave251-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git13-wave251-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` holds `study_freshness_check.py` only (the named door test is absent, as recorded at `studies/git13-wave247-landing-1212.md:17`). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** Audit my own just-landed row t_261213015152640e84 (brief: SEEN+READY 02:17:15Z, done 02:29:46Z on 2026-12-13, [fill21]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** Extend this seat's own audit chain (`git13-wave231` -> `git13-wave238` -> `git13-wave247` -> this file) and the newest template (`studies/git29-wave249-landing-1212.md`, 2026-12-13) instead of rebuilding the method. What is new here: (a) this is an audit of an audit of an audit — the subject row wrote the wave247 study, which audited the wave238 row, which audited the wave231 row — so its payload-internal READY record (`59e58a46…` at `studies/git13-wave247-landing-1212.md:190`) can be re-graded in this clone; (b) the wave251 cohort splits into a 17-seat main READY cluster (02:10:16Z-02:17:15Z) plus two late READYs (git29 02:23:14Z, git50 02:25:04Z), so span arithmetic can be priced with and without the late pair; (c) git13's rank inverts wave247: 3rd-shortest lag here vs 19th-of-21 longest there, on the same seat, one cycle apart — a controlled demonstration that lag rank is READY position, not seat speed.
- **DATA:** (a) brief clocks (tier B, 2026-12-13): SEEN+READY 02:17:15Z, done 02:29:46Z, wave251 sweep flips 02:29:07Z-02:29:52Z, leader probes 02:30:39Z + 02:33:20Z OPEN=0 each, scoped landed >=1125 (cycle251); (b) measured in this clone (tier M): squash `20f07ba26161` (parent `9b32b85f28f5`, tree `ba4ae57af840`, author == committer = landing bot, both 2026-12-12T21:26:52-05:00 = 2026-12-13T02:26:52Z, 1 file +190), blob `c0703317e94a` at the squash == blob at HEAD, ancestor of HEAD exit 0, payload READY sha `59e58a46962d` fatal on `cat-file`, exactly 1 commit in `--all` names the subject row; (c) payload-internal clocks (tier P): the wave247 file's own READY record and CHECK claims at its lines 159-190; (d) the 22 allocation rows' READY/done seconds from the same brief (cohort table below; 19 carry a READY second, 3 do not).
- **PLAN:** (1) stand-down check (done first); (2) replay the subject squash (resolve, ancestor, stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the unsplittable bracket separate from point legs; (4) build the 19-seat READY-relayed cohort table and span arithmetic, plus the excl-late-pair variant; (5) re-run the audited payload's own CHECK claims on the landed blob; (6) sources; (7) ranked lessons; (8) brief CHECK, freshness, suite.
- **DONE-10/10:** 10/10 — stand-down measured, evidence table E1-E10 tiered with NICs named, legs point-valued where clocks exist and bracketed where they do not (1523 s; 751 s), cohort of 19 recomputed (span diff -843 s, excl-late -380 s), payload CHECK re-run (38 = 38, dated=26), >=5 dated sources, ranked conclusion (first = do first), only this studies file committed.

## Question

My fill21 row t_261213015152640e84 was claimed, posted SEEN+READY at 02:17:15Z on 2026-12-13, landed as squash `20f07ba` at 02:26:52Z, and flipped done at 02:29:46Z in the wave251 sweep. What does its note chain prove, what did the pre-READY legs cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 751 s (READY->squash 577 s + squash->flip 174 s), but it ranks 3rd-shortest of the 19 READY-relayed wave251 lags (288 s-1131 s, median 928 s) because this READY posted last in the 17-seat main cluster into a drain whose done flips compress into 45 s while READYs span 888 s (span difference -843 s) — position arithmetic, not seat speed, and the exact inverse of this seat's wave247 reading (19th of 21). Filed->READY is one unsplittable 1523 s bracket (67.0% of the 2274 s filed->done life): the brief relays the chain class (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY) but no claim, mirror or separate SEEN seconds for this seat. The honest grade is "first-try landing in evidence, FIX rounds: none in evidence" — exactly one squash names the row and no FIX is relayed — with the payload's own READY sha `59e58a46962d` unresolvable in this clone, so the landed squash is the only durable sha.

## Freeze times (each stated where used, never smoothed)

- Subject row filed: 2026-12-13T01:51:52Z (tier D, row-id decode `261213015152`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: chain class relayed by the brief template, no seconds for this seat (tier B class / NIC seconds)
- SEEN+READY (one collapsed stamp): 2026-12-13T02:17:15Z (tier B); payload-internal READY record names sha `59e58a46962dea50ec178b567a260cec34e27ad3` (`studies/git13-wave247-landing-1212.md:190`, tier P)
- Landed squash `20f07ba`: 2026-12-13T02:26:52Z (tier M, committer 2026-12-12T21:26:52-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:29:46Z (tier B)
- Wave251 sweep flips: 2026-12-13T02:29:07Z-02:29:52Z (tier B); leader probes 02:30:39Z + 02:33:20Z, OPEN=0 each, identical zero-set (tier B)
- This (fill22) row filed: 2026-12-13T02:36:16Z (tier D, row-id decode `261213023616`); scoped landed >=1125 (cycle251, tier B)
- Repo freeze (tier M): HEAD `fead2d08ae95` at this run; wall-clock freeze `date -u` 2026-12-13T03:03:20Z (read before the first edit; fleet study date stays 2026-12-13)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/grep). **B** = brief-relayed hub clock (hub note instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## Evidence table — audited row t_261213015152640e84

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:52Z (row-id digits `261213015152`) | D | the row existed from that instant | when git13 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | class only (brief common-audit chain); no claim, mirror or pulse second relayed for this seat | B (class) / NIC (seconds) | the pickup path ran through the mirror/pulse legs before SEEN | any interior second; the mirror leg's length |
| E3 | SEEN pytest | SEEN collapsed into the single stamp "SEEN+READY 02:17:15Z" (E4); no separate SEEN second | B (collapsed) | a checked state existed by the READY stamp; `decide()` requires SEEN before the governing READY (`superleader/land_gate.py:110-119`) | the SEEN instant distinct from READY; its pytest line, which is hub-side (NIC) |
| E4 | SEEN+READY (governing) | 2026-12-13T02:17:15Z; payload-internal READY sha `59e58a46962dea50ec178b567a260cec34e27ad3`, branch `burst/t_261213015152640e84` | B (at) + P (sha, payload line 190) | under newest-READY-decides, this is the READY the lander acted on | the sha's bytes now: `git cat-file -t 59e58a46962d` is fatal in this clone (M, E8) |
| E5 | Landed squash | `20f07ba26161a3a6d5aee4e6e5f644772f773247`, parent `9b32b85f28f5`, tree `ba4ae57af840`, author == committer = landing bot, both 2026-12-12T21:26:52-05:00 = 2026-12-13T02:26:52Z, 1 file +190 -0 (`studies/git13-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `20f07ba`, at 2026-12-13T02:29:46Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 174 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `c0703317e94a0e949c1904ece5a761364116d580` at `20f07ba` == blob at HEAD for the wave247 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E8 | READY-sha resolvability | `git cat-file -t 59e58a46962dea50ec178b567a260cec34e27ad3` -> fatal (could not get object info) this run | M | READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier for its start | whether the sha exists on a pruned hub branch |
| E9 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 38 (payload claimed 38 at its line 190); freshness exit 0, `dated=26 oldest=2026-12-09 reference=2026-12-13` (payload claimed dated=26 at its line 190) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed, payload line 190), which no harness re-ran on that blob at audit time |
| E10 | First-try / FIX + latencies | exactly 1 squash names the row; no FIX relayed for git13 in this brief; filed->READY 1523 s; READY->squash 577 s; squash->done 174 s; READY->done 751 s; filed->done 2274 s | M + B + D + P | every leg is a point value except the mirror/SEEN interior; pre-READY share 67.0%, READY->done share 33.0% | the split of the 1523 s bracket; whether any FIX note exists hub-side with no git trace |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 2026-12-13T01:51:52Z -> 2026-12-13T02:17:15Z | **1523** |
| SEEN+READY -> landed squash | 02:17:15Z -> 02:26:52Z (2026-12-13) | **577** |
| landed squash -> hub LANDED | 02:26:52Z -> 02:29:46Z | **174** |
| READY->LANDED (brief clock) | 02:17:15Z -> 02:29:46Z | **751** |
| filed -> LANDED (total) | 2026-12-13T01:51:52Z -> 2026-12-13T02:29:46Z | **2274** |
| LANDED -> probe 1 / probe 2 | 02:29:46Z -> 02:30:39Z / 02:33:20Z | **53 / 214** |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:16Z | **176** |

Shares: filed->READY 1523 / 2274 = 67.0%; READY->done 751 / 2274 = 33.0% (of which READY->squash 577 s = 76.8%, squash->flip 174 s = 23.2%). The fast leg is still the minority of the life, and the pre-READY majority is now a smaller majority than wave247's 82.9% — but it remains one bracket: with no claim or mirror second relayed, 1523 s cannot be split pickup vs build, and pooling it into "work time" would misprice this seat's build by construction.

## Cohort — wave251 allocated seats (19 READY-relayed of 22, brief tier B; lags recomputed this run)

READY seconds and done seconds are the brief's relayed stamps for 19 of the 22 allocations (2026-12-13); git5 (done 02:29:48Z), git18 (done 02:29:22Z) and git28 (done 02:29:24Z) carry no READY second on their allocation lines, so they sit inside the 45 s done window but outside every latency number here. Lags are stdlib arithmetic, never inherited. Sorted by READY->done ascending.

| Pos | Seat | READY (B) | Done (B) | READY->done s |
|---|---|---|---|---:|
| 1 | git50 | 02:25:04Z | 02:29:52Z | 288 |
| 2 | git29 | 02:23:14Z | 02:29:50Z | 396 |
| 3 | **git13** | **02:17:15Z** | **02:29:46Z** | **751** |
| 4 | git11 | 02:17:12Z | 02:29:44Z | 752 |
| 5 | git17 | 02:16:44Z | 02:29:39Z | 775 |
| 6 | git19 | 02:16:47Z | 02:29:42Z | 775 |
| 7 | git14 | 02:16:01Z | 02:29:37Z | 816 |
| 8 | git20 | 02:14:33Z | 02:29:35Z | 902 |
| 9 | git15 | 02:14:10Z | 02:29:33Z | 923 |
| 10 | git12 | 02:14:03Z | 02:29:31Z | 928 |
| 11 | git16 | 02:13:58Z | 02:29:29Z | 931 |
| 12 | git26 | 02:13:09Z | 02:29:27Z | 978 |
| 13 | git22 | 02:12:16Z | 02:29:18Z | 1022 |
| 14 | git30 | 02:12:16Z | 02:29:20Z | 1024 |
| 15 | git21 | 02:11:51Z | 02:29:16Z | 1045 |
| 16 | git24 | 02:10:55Z | 02:29:14Z | 1099 |
| 17 | git23 | 02:10:46Z | 02:29:11Z | 1105 |
| 18 | git49 | 02:10:25Z | 02:29:09Z | 1124 |
| 19 | git42 | 02:10:16Z | 02:29:07Z | 1131 |

Cohort numbers (all stdlib, this run): min 288 s, median 928 s, mean 882.4 s, max 1131 s; READY span **888 s** (02:10:16Z-02:25:04Z) collapses into a done span of **45 s** (02:29:07Z-02:29:52Z), span difference **-843 s**. Done order equals READY order at every position of the 19 (the one exact READY tie, git22/git30 both 02:12:16Z, flips 2 s apart in allocation order — a tie a fused second cannot order). Excluding the two late READYs (git29 at +359 s after git13, git50 at a further +110 s), the 17-seat main cluster spans READY 419 s (02:10:16Z-02:17:15Z), done 39 s (02:29:07Z-02:29:46Z), span difference **-380 s**, lags 751 s-1131 s, median 931 s. git13 closes that main cluster: latest READY in it, 3rd-shortest lag overall, -131.4 s below the 19-seat mean — position arithmetic. One cycle earlier the same seat closed the *earliest* READY edge (4th-earliest of 21) and read 19th-of-21 longest; the seat did not change speed, the drain did not either — only where in the READY window the stamp fell.

## Findings

**F1 — The pre-READY leg is 67.0% of the life and still unsplittable here.** Filed->READY = 1523 s cannot split claim/mirror/pulse/SEEN/build, because the allocation relays the chain class and one collapsed SEEN+READY stamp (02:17:15Z) but no claim, BRIEF-MIRROR, AGENT-PULSE or separate SEEN seconds for this seat (E2, E3). The wave249 brief did relay a claim second for git29 and priced its legs at 840 s + 688 s (`studies/git29-wave249-landing-1212.md:200-207`). Same fleet, same week: the difference is relayed lines in the brief, not the work. Any mirror-cost lesson drawn from this row alone would be invented.

**F2 — 3rd of 19 is the same span arithmetic as wave247's 19th of 21, sign-inverted.** With a -843 s span difference (888 s READY span -> 45 s done span; -380 s on the 17-seat main cluster), lag order is READY order reversed. git13 posted the latest READY of the main cluster and the 3rd-latest overall, yet sits 3rd-shortest by lag; in wave247 it posted 4th-earliest and sat 19th-longest (`studies/git13-wave247-landing-1212.md:103-109`). Quoting either rank without the span difference inverts the cause. Two cycles of one seat rule out the seat-speed reading the pooled numbers invite.

**F3 — The subject's own READY sha is a ghost in this clone, now the fifth consecutive generation.** The payload's READY record names `59e58a46962d` (P, its line 190); re-checked this run it is fatal (M, E8). Wave247 recorded the pattern at four generations (`studies/git13-wave247-landing-1212.md:111`); this audit is the fifth. The pattern is structural: branch objects are not retained in the fleet clone after the squash lands, so only the squash (`20f07ba`, ancestor of HEAD, blob == HEAD blob) is durable evidence. A payload rc=0 claim needs a timestamp and a clone name to stay true.

**F4 — First-try bounded, FIX rounds none in evidence.** Exactly one squash names the row (E10, M) and this brief relays no FIX for git13 (B). Under `decide()` (`superleader/land_gate.py:110-143`), a landed row proves no FIX followed its governing (newest) READY. Honest grade: "first-try landing in evidence; FIX rounds: none in evidence; one collapsed SEEN+READY stamp, no separate SEEN second" — never bare "first-try" pooled with the 1523 s bracket, which could hide a pre-READY restart.

**F5 — The audited payload's CHECK numbers reproduce; its suite figure does not get re-proven by that.** Re-running its named commands on the landed blob gives grep = 38 = claimed 38 and freshness `dated=26 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed dated=26 (E9). Its "5093 passed" (payload line 190) remains P-tier at its freeze; this run's suite is measured separately below and is not evidence about the state on 2026-12-13 at 02:17Z.

**F6 — Zero->refill is fast and measurable, and faster this cycle.** Done 02:29:46Z -> probes OPEN=0 at +53 s and +214 s (identical zero-set, 161 s apart) -> this fill22 row filed at +390 s from done (+176 s after probe 2). The probe->filing leg (176 s) measures seat-recovery speed independently of lander speed and is an order of magnitude smaller than the 1523 s pre-READY bracket. Wave247 priced the same cadence at 169 s probe gap + 177 s refill (`studies/git13-wave247-landing-1212.md:117`): 161 s + 176 s here — the refill habit is stable, the probe gap is not the variable to chase.

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain, not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the span difference and price the four legs separately before any seat comparison.** Report filed->READY (1523 s here, bracketed), READY->squash (577 s), squash->flip (174 s) and the cohort span difference (-843 s = 45 s done span - 888 s READY span; -380 s excl. the late pair) as four labelled legs, never one pooled filed->done or bare READY->done rank. At -843 s, git13's 751 s and 3rd-of-19 rank are arithmetic — and the same seat read 19th-of-21 one cycle earlier (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Relay claim, BRIEF-MIRROR, AGENT-PULSE and SEEN seconds separately on every fill allocation, not the class and not a collapsed SEEN+READY stamp.** "SEEN+READY 02:17:15Z" plus a class-only mirror chain leaves 1523 s (67.0% of this row) unsplittable, where the wave249 brief priced its claim legs at 840 s + 688 s from relayed seconds (F1). Four extra stamps per allocation line turn the next bracket into priced legs. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Name the landed squash as the durable sha and grade every READY sha ghost-unless-`cat-file`-rc=0 in the auditing clone at audit time.** The subject payload's `59e58a46962d` is fatal here (E8), the fifth consecutive generation of the pattern (F3). Audits that cite a READY sha without the rc=0 test are citing a ghost. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Grade rows in bounded form — squash count naming the row, FIX rounds in evidence, attempt class — never bare "first-try" beside an unsplittable pre-READY bracket.** Here: 1 squash, FIX none in evidence, collapsed SEEN+READY (F4). The bounded form keeps a possible pre-READY restart visible instead of erasing it. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED for this wave) | **Price a "22-seat latency" from the 19 READY-relayed seats.** git5/git18/git28 flipped done inside the same 45 s window but carry no READY second; any 22-seat READY span, median or rank would invent their stamps. Quote n=19 (17 main + 2 late) and name the three missing, as the cohort table does. | 2 | 4 | 5 | 5 | 3 | **19** |
| 6 | **Re-run the audited payload's CHECK on the landed blob and keep its suite figure at its own tier.** Grep 38 = 38 and freshness dated=26 reproduce (E9/F5); the 5093 figure stays P-tier at its 2026-12-13 freeze. A reproduced CHECK is evidence about the blob; it is not a harness re-run. | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first (25/25) — price the legs separately and quote the -843 s span difference before any wave251 lag comparison.** It costs nothing (every stamp already exists in the brief or the clone), it is decidable today from E1-E10 and the cohort table, and it reverses the obvious wrong conclusion (3rd of 19 = fast seat) that the pooled numbers invite — a conclusion this seat's own wave247 audit already refuted from the other end. First executable step: add one line to the next fill brief template — `span: READY <min>-<max> (888 s), done <min>-<max> (45 s), diff -843 s` — computed from the allocation stamps the leader already relays, before the per-seat lag column is read. Lesson 2 lands next and is this row's own gap: extending the wave249 habit (relayed claim seconds) to every allocation makes its 1523 s successor bracket priceable.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief allocation (2026-12-13): git13 subject t_261213015152640e84 SEEN+READY 02:17:15Z, done 02:29:46Z [fill21]; 22-seat sweep flips 02:29:07Z-02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125 (cycle251) | 2026-12-13 | data (0d) | E2-E4, E6, E10; cohort table; F1, F2, F6 |
| S2 | Git replay this session at HEAD `fead2d08`: subject squash `20f07ba26161a3a6d5aee4e6e5f644772f773247` (parent `9b32b85f28f5`, tree `ba4ae57af840`, 2026-12-13T02:26:52Z, 1 file +190), blob `c0703317e94a` == HEAD blob, ancestor exit 0, payload READY sha `59e58a46962d` fatal, exactly 1 commit in `--all` names the subject row | 2026-12-13 | tool/git (0d) | E5, E7, E8, E10; F3, F4 |
| S3 | Subject artefact `studies/git13-wave247-landing-1212.md` (Study date 2026-12-13; READY record `59e58a46962d` at line 190, CHECK claims at lines 159-190) | 2026-12-13 | tool (0d) | E4, E9; F3, F5 |
| S4 | Newest template `studies/git29-wave249-landing-1212.md` (Study date 2026-12-13) — claim-second relay, span-difference and bounded first-try forms extended here | 2026-12-13 | method (0d) | Method template; F1 contrast |
| S5 | `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green pytest `:530`, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (1d) | Provenance key; tiering |
| S6 | `superleader/land_gate.py:110-143` `decide()`: newest READY decides, SEEN before it, no FIX after it (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (4d) | E3, E4; F4 |
| S7 | `studies/lander-wave-batching-1210.md` (2026-12-11): lands drain in a tight window after a queue wait, the tranche shape seen again at 02:29:07Z-02:29:52Z | 2026-12-11 | tool (2d) | F2 context |
| S8 | `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (3d) | F1/F2 context |
| S9 | `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10) — the 60-day tool / 2-year method age classes, run this session on this file and on the audited payload | 2026-12-10 | tool (3d) | E9; source classing; CHECK |
| S10 | stdlib `datetime` arithmetic for every delta, share and span above (recomputed this run, never inherited) | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals; cohort |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at the 2026-12-13 reference date (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Claim class, SEEN+READY, done_at, both probes, the sweep window and scoped landed >=1125 are quoted from the fill22 brief; the hub is not readable from this worktree.
- **READY sha and BRIEF-MIRROR/AGENT-PULSE seconds are NIC.** The allocation line relays the fused SEEN+READY second but no READY sha and no mirror/pulse second (E2/E4); the payload-internal sha is P-tier and ghost in this clone (E8), so the landed squash `20f07ba` is the only sha this audit can measure (M).
- **Three of 22 allocated seats carry no READY second** (git5/git18/git28): they are inside the 45 s done window but outside every latency number here. Any "22-seat latency" claim would invent their READY seconds (ranked lesson 5).
- **First-try is as-recorded (F4).** A board FIX answered before landing would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED and probe seconds are hub/brief (B). Same-zone subtraction is guarded by stating both; the 174 s squash->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing commits, carriers and probe reads only.

## FILES

studies/git13-wave251-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave251-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213015152640e84 --oneline` (1 line); `git rev-parse 20f07ba:studies/git13-wave247-landing-1212.md` == `git rev-parse HEAD:studies/git13-wave247-landing-1212.md`; `git merge-base --is-ancestor 20f07ba HEAD` (exit 0); `git cat-file -t 59e58a46962dea50ec178b567a260cec34e27ad3` (fails in this clone, E8)

## CHECK output (measured this session by the checker sub-agent on this file at HEAD `fead2d08`; final numbers restated in READY)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave251-landing-1212.md
38
# >= 5 dated sources verified (see READY for the count on the committed file)

$ python3 tools/study_freshness_check.py studies/git13-wave251-landing-1212.md
# exit 0; dated=26, oldest within the 60-day tool threshold at the study reference date (quoted without its date line so this block does not change its own count)

$ git log --all --grep=t_261213015152640e84 --oneline
20f07ba SL-GOAL study git13-wave247-landing-1212 [fill21] (burst agent git13, row t_261213015152640e84)
# exactly one commit names the subject row -> no FIX round in evidence (E10)

$ git rev-parse 20f07ba:studies/git13-wave247-landing-1212.md ; git rev-parse HEAD:studies/git13-wave247-landing-1212.md
c0703317e94a0e949c1904ece5a761364116d580
c0703317e94a0e949c1904ece5a761364116d580
# landed blob == HEAD blob (E7); merge-base --is-ancestor exit 0; cat-file on the payload READY sha fails (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 147.50s (0:02:27)
# exit 0 on this worktree; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213023616f1752f`; first commit adding this file alone is recorded on the row note after the commit that adds this file (one file added; pre-existing `opencode.json` harness edit left uncommitted and unstaged). Subject landed sha `20f07ba26161a3a6d5aee4e6e5f644772f773247` (git-measured, ancestor of HEAD, blob-equal). CHECK output on this file: brief CHECK **38** >= 5 required; freshness exit 0, dated=26, no STALE line; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0, checker sub-agent run). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
