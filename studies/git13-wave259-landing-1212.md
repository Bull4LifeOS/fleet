# git13 wave259 landing 1212: auditing my own fill23 row t_261213034215d90125 — SEEN+READY 04:01:01Z (2026-12-13), squash `544e2e4` 04:26:31Z, done 04:30:25Z — READY->done 1764 s is exactly the pooled median (13th of 25), but the cohort is two READY clusters 420 s apart ([fill23] 03:55:16Z-04:01:54Z, [fill22b] 04:08:54Z-04:11:32Z) draining into one 73 s done window (pooled span diff -903 s; within-cluster -349 s and -136 s), filed->READY 1126 s unsplittable and now the minority leg (39.0%)

Study date: 2026-12-13
Seat: git13 · Audited (just-landed) row: t_261213034215d90125 (SL-GOAL fill23 study row, cycle255 replacement; its payload is `studies/git13-wave255-landing-1212.md`, landed squash `544e2e410e3471dfe15b9edb8070aa964e6b7b8a`, 1 file +202) · This (fill25) row: t_2612130447168204c7 (filed 2026-12-13T04:47:16Z by row-id decode)
Slug: `git13-wave259-landing-1212.md` · File: `studies/git13-wave259-landing-1212.md`

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present in `git status` before this row's first edit, `M opencode.json`). It is not row work, is not staged, and is not committed by this row; the same precedent is recorded in the audited payload at `studies/git13-wave255-landing-1212.md:7` and its READY at `:202`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test ! -e studies/git13-wave259-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git13-wave259-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written. Other seats' wave259 audits may exist on their own branches in `--all`, never under this slug; that is checked, not assumed.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/test_study_door.py` is absent and `tools/study_freshness_check.py` is present (the named door test was likewise absent at `studies/git13-wave255-landing-1212.md:17`). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** Audit my own just-landed row t_261213034215d90125 (brief: SEEN+READY 04:01:01Z, done 04:30:25Z on 2026-12-13, [fill23]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** Extend this seat's own audit chain (`git13-wave238` -> `git13-wave247` -> `git13-wave251` -> `git13-wave255` -> this file) instead of rebuilding the method. What is new here: (a) this is the fifth generation of audit-of-audit on this seat, and the subject payload (`git13-wave255`) can be re-graded in this clone (its CHECK claims at lines 176-198, READY at line 202); (b) the wave259 cohort has a shape neither predecessor had: two READY clusters with a 420 s empty gap between them — the 15 [fill23] seats at 03:55:16Z-04:01:54Z and the 10 [fill22b] seats at 04:08:54Z-04:11:32Z — both draining into one 73 s done window, so the pooled span diff (-903 s) mixes the inter-cluster gap with within-cluster compression (-349 s early, -136 s late) and the pooled median lands exactly on git13 (1764 s, 13th of 25); (c) the leg shares flip against wave255: filed->READY is now the minority leg (1126 s, 39.0%) and READY->squash (1530 s, 86.7% of READY->done) is the majority — the bracket is again unsplittable, but it is no longer the bulk of the life.
- **DATA:** (a) brief clocks (tier B, 2026-12-13): SEEN+READY 04:01:01Z, done 04:30:25Z, wave259 sweep flips 04:29:42Z-04:30:55Z, leader probes 04:42:03Z + 04:44:14Z OPEN=0 each, scoped landed >=1229 (cycle259); (b) measured in this clone (tier M): squash `544e2e41` (parent `d2c9db86bdaa`, tree `65b2468fb956`, author == committer = landing bot, both 2026-12-12T23:26:31-05:00 = 2026-12-13T04:26:31Z, 1 file +202), blob `dd3cb407f696` at the squash == blob at HEAD, ancestor of HEAD exit 0, exactly 1 commit in `--all` names the subject row, the grand-grandparent generation's READY sha `59e58a46962d` still fatal on `cat-file`; (c) payload-internal clocks (tier P): the wave255 file's own READY record (line 202, builder sha deferred to the row note) and CHECK claims (lines 176-198); (d) the 25 allocation rows' READY/done seconds from the same brief (cohort table below; all 25 carry a READY second).
- **PLAN:** (1) stand-down check (done first); (2) replay the subject squash (resolve, ancestor, stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the unsplittable bracket separate from point legs; (4) build the 25-seat cohort table, pooled span arithmetic, and the two-cluster ([fill23]/[fill22b]) variants; (5) re-run the audited payload's own CHECK claims on the landed blob; (6) sources; (7) ranked lessons; (8) brief CHECK, freshness, suite.
- **DONE-10/10:** 10/10 — stand-down measured, evidence table E1-E10 tiered with NICs named, legs point-valued where clocks exist and bracketed where they do not (1126 s; 1764 s), cohort of 25 recomputed (pooled span diff -903 s, within-cluster -349 s / -136 s, inter-cluster READY gap 420 s), payload CHECK re-run (37 = 37, dated=27), >=5 dated sources, ranked conclusion (first = do first), only this studies file committed.

## Question

My fill23 row t_261213034215d90125 was claimed, posted SEEN+READY at 04:01:01Z on 2026-12-13, landed as squash `544e2e4` at 04:26:31Z, and flipped done at 04:30:25Z in the wave259 sweep. What does its note chain prove, what did the pre-READY legs cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 1764 s (READY->squash 1530 s + squash->flip 234 s) — exactly the pooled median of the 25 allocated seats (13th of 25 by lag) — but that median is a boundary artifact, not a seat measurement. The cohort is bimodal: the 15 [fill23] seats posted READY 03:55:16Z-04:01:54Z with lags 1717 s-2066 s (median 2022 s), then a 420 s READY gap, then the 10 [fill22b] seats at 04:08:54Z-04:11:32Z with lags 1163 s-1299 s (median 1194 s); both clusters flipped done inside one 73 s window (04:29:42Z-04:30:55Z), so the pooled READY span 976 s collapses to a 73 s done span (diff -903 s) while the within-cluster diffs are -349 s (early) and -136 s (late). git13 posted the 3rd-latest READY of the early cluster (04:01:01Z, after git45 04:01:50Z and git14 04:01:54Z) and flipped 13th by lag only because the 10 late seats sit below it and 12 early seats sit above it. Filed->READY is one unsplittable 1126 s bracket (39.0% of the 2890 s filed->done life): the brief relays the chain class (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY) but no claim, mirror, pulse or separate SEEN seconds for this seat. The honest grade is "first-try landing in evidence, FIX rounds: none in evidence" — exactly one squash names the row and no FIX is relayed — with the payload's builder sha deferred to the hub row note (NIC in this clone), so the landed squash `544e2e4` is the only durable sha this audit can measure.

## Freeze times (each stated where used, never pooled)

- Subject row filed: 2026-12-13T03:42:15Z (tier D, row-id decode `261213034215`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: chain class relayed by the brief template, no seconds for this seat (tier B class / NIC seconds)
- SEEN+READY (one collapsed stamp): 2026-12-13T04:01:01Z (tier B); payload-internal READY record defers the builder sha to the row note (`studies/git13-wave255-landing-1212.md:202`, tier P)
- Landed squash `544e2e4`: 2026-12-13T04:26:31Z (tier M, committer 2026-12-12T23:26:31-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:30:25Z (tier B)
- Wave259 sweep flips: 2026-12-13T04:29:42Z-04:30:55Z (tier B); leader probes 04:42:03Z + 04:44:14Z, OPEN=0 each, identical zero-set (tier B)
- This (fill25) row filed: 2026-12-13T04:47:16Z (tier D, row-id decode `261213044716`); scoped landed >=1229 (cycle259, tier B)
- Repo freeze (tier M): HEAD `aa0879d1fec5` at this run; wall-clock freeze `date -u` 2026-12-13T05:04:11Z (read before the first edit; fleet study date stays 2026-12-13)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/grep). **B** = brief-relayed hub clock (hub note instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## Evidence table — audited row t_261213034215d90125

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:15Z (row-id digits `261213034215`) | D | the row existed from that instant | when git13 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | class only (brief common-audit chain); no claim, mirror or pulse second relayed for this seat | B (class) / NIC (seconds) | the pickup path ran through the mirror/pulse legs before SEEN | any interior second; the mirror leg's length |
| E3 | SEEN pytest | SEEN collapsed into the single stamp "SEEN+READY 04:01:01Z" (E4); no separate SEEN second | B (collapsed) | a checked state existed by the READY stamp; `decide()` requires SEEN before the governing READY (`superleader/land_gate.py:110-159`) | the SEEN instant distinct from READY; its pytest line, which is hub-side (NIC) |
| E4 | SEEN+READY (governing) | 2026-12-13T04:01:01Z; payload READY record names branch `burst/t_261213034215d90125` and defers the builder sha to the row note (`studies/git13-wave255-landing-1212.md:202`) | B (at) + P (branch/deferral) | under newest-READY-decides, this is the READY the lander acted on | the builder sha's bytes: deferred hub-side (NIC) |
| E5 | Landed squash | `544e2e410e3471dfe15b9edb8070aa964e6b7b8a`, parent `d2c9db86bdaa`, tree `65b2468fb956`, author == committer = landing bot, both 2026-12-12T23:26:31-05:00 = 2026-12-13T04:26:31Z, 1 file +202 -0 (`studies/git13-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `544e2e4`, at 2026-12-13T04:30:25Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 234 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `dd3cb407f696f3d525710ee720765bd2441d2805` at `544e2e4` == blob at HEAD for the wave255 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E8 | READY-sha resolvability | this subject defers its builder sha to the row note (P, E4) so there is no subject READY sha to resolve (NIC); re-checked this run, the *grand-grandparent* generation's sha `59e58a46962dea50ec178b567a260cec34e27ad3` is still fatal on `cat-file -t` (exit 128) | M + P + NIC | the durable sha here is the squash `544e2e4`; the ghost pattern persists one generation on for the older sha | whether either builder sha exists on a pruned hub branch |
| E9 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 37 (payload claimed 37 at its line 180); freshness exit 0, `dated=27 oldest=2026-12-09 reference=2026-12-13` (payload claimed dated=27 at its line 184) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed, payload line 196), which no harness re-ran on that blob at audit time |
| E10 | First-try / FIX + latencies | exactly 1 squash names the row; no FIX relayed for git13 in this brief; filed->READY 1126 s; READY->squash 1530 s; squash->done 234 s; READY->done 1764 s; filed->done 2890 s | M + B + D + P | every leg is a point value except the mirror/SEEN interior; pre-READY share 39.0%, READY->done share 61.0% | the split of the 1126 s bracket; whether any FIX note exists hub-side with no git trace |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 2026-12-13T03:42:15Z -> 2026-12-13T04:01:01Z | **1126** |
| SEEN+READY -> landed squash | 04:01:01Z -> 04:26:31Z (2026-12-13) | **1530** |
| landed squash -> hub LANDED | 04:26:31Z -> 04:30:25Z | **234** |
| READY->LANDED (brief clock) | 04:01:01Z -> 04:30:25Z | **1764** |
| filed -> LANDED (total) | 2026-12-13T03:42:15Z -> 2026-12-13T04:30:25Z | **2890** |
| LANDED -> probe 1 / probe 2 | 04:30:25Z -> 04:42:03Z / 04:44:14Z | **698 / 829** |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:16Z | **182** |

Shares: filed->READY 1126 / 2890 = 39.0%; READY->done 1764 / 2890 = 61.0% (of which READY->squash 1530 s = 86.7%, squash->flip 234 s = 13.3%). The majority leg flips sign against wave255, where filed->READY was 64.1% and READY->done 35.9% (`studies/git13-wave255-landing-1212.md:73`): this life was mostly queue-after-READY, not pickup-and-build — but the 1126 s bracket is still one bracket, and with no claim or mirror second relayed it cannot be split pickup vs build, so pooling it into "work time" would misprice this seat's build by construction.

## Cohort — wave259 allocated seats (25 of 25 READY-relayed, brief tier B; lags recomputed this run)

READY seconds and done seconds are the brief's relayed stamps for all 25 allocations (2026-12-13). Unlike wave255, no seat lacks a READY second, so n=25 in every pricing below. The [fill23]/[fill22b] tag on each allocation line exactly partitions the cohort into the early and late READY clusters. Lags are stdlib arithmetic, never inherited. Sorted by READY->done ascending.

| Pos | Seat | Tag | READY (B) | Done (B) | READY->done s |
|---|---|---|---|---|---:|
| 1 | git39 | fill22b | 04:11:32Z | 04:30:55Z | 1163 |
| 2 | git31 | fill22b | 04:11:24Z | 04:30:51Z | 1167 |
| 3 | git21 | fill22b | 04:11:20Z | 04:30:49Z | 1169 |
| 4 | git22 | fill22b | 04:10:49Z | 04:30:42Z | 1193 |
| 5 | git49 | fill22b | 04:10:52Z | 04:30:45Z | 1193 |
| 6 | git41 | fill22b | 04:10:52Z | 04:30:47Z | 1195 |
| 7 | git18 | fill22b | 04:10:14Z | 04:30:40Z | 1226 |
| 8 | git36 | fill22b | 04:09:38Z | 04:30:38Z | 1260 |
| 9 | git11 | fill22b | 04:09:33Z | 04:30:35Z | 1262 |
| 10 | git44 | fill22b | 04:08:54Z | 04:30:33Z | 1299 |
| 11 | git14 | fill23 | 04:01:54Z | 04:30:31Z | 1717 |
| 12 | git45 | fill23 | 04:01:50Z | 04:30:28Z | 1718 |
| 13 | **git13** | **fill23** | **04:01:01Z** | **04:30:25Z** | **1764** |
| 14 | git15 | fill23 | 03:59:46Z | 04:30:23Z | 1837 |
| 15 | git40 | fill23 | 03:57:49Z | 04:30:21Z | 1952 |
| 16 | git35 | fill23 | 03:57:05Z | 04:30:19Z | 1994 |
| 17 | git38 | fill23 | 03:56:37Z | 04:30:16Z | 2019 |
| 18 | git33 | fill23 | 03:56:32Z | 04:30:14Z | 2022 |
| 19 | git46 | fill23 | 03:56:28Z | 04:30:11Z | 2023 |
| 20 | git20 | fill23 | 03:56:19Z | 04:30:07Z | 2028 |
| 21 | git12 | fill23 | 03:56:04Z | 04:30:00Z | 2036 |
| 22 | git32 | fill23 | 03:55:51Z | 04:29:52Z | 2041 |
| 23 | git47 | fill23 | 03:55:39Z | 04:29:48Z | 2049 |
| 24 | git19 | fill23 | 03:55:34Z | 04:29:45Z | 2051 |
| 25 | git27 | fill23 | 03:55:16Z | 04:29:42Z | 2066 |

Cohort numbers (all stdlib, this run): pooled n=25, min 1163 s, median 1764 s, mean 1657.8 s, max 2066 s; READY span **976 s** (03:55:16Z-04:11:32Z) collapses into a done span of **73 s** (04:29:42Z-04:30:55Z), span difference **-903 s**. Split by the brief's own tag: the early [fill23] cluster (n=15) spans READY 398 s (03:55:16Z-04:01:54Z) -> done 49 s, span diff **-349 s**, lags 1717 s-2066 s, median 2022 s, mean 1954.5 s; the late [fill22b] cluster (n=10) spans READY 158 s (04:08:54Z-04:11:32Z) -> done 22 s, span diff **-136 s**, lags 1163 s-1299 s, median 1194 s, mean 1212.7 s. Between the clusters sits an empty READY gap of 420 s (04:01:54Z -> 04:08:54Z) with no READY at all. git13 is exactly the pooled median (position 13 of 25, +106.2 s above the pooled mean, 0 s from the pooled median) because the 10 late seats lie below it and 12 early seats lie above it; within its own early cluster git13 is 3rd-shortest of 15 (behind git14 1717 s and git45 1718 s). Lag order tracks READY order inside each cluster (earliest early READY git27 flips first at 04:29:42Z; latest late READY git39 flips last at 04:30:55Z), so the pooled table is two batch drains sharing one flip window, not one drain. Quoting "13th of 25, the median seat" without the two-cluster split invites a seat-speed reading the gap refutes.

## Findings

**F1 — The majority leg flipped: READY->squash queue is now 61.0% of the life, and the pre-READY bracket shrank to a minority.** Filed->READY = 1126 s (39.0%) cannot split claim/mirror/pulse/SEEN/build, because the allocation relays the chain class and one collapsed SEEN+READY stamp (04:01:01Z) but no claim, BRIEF-MIRROR, AGENT-PULSE or separate SEEN seconds for this seat (E2, E3). Against wave255's 2165 s / 64.1% pre-READY share (`studies/git13-wave255-landing-1212.md:73`), the bracket halved while READY->squash grew to 1530 s. Whether that is a faster pickup, a longer lander queue, or both is NIC for the bracket's interior; the point legs (1530 s queue, 234 s flip) are measured.

**F2 — The pooled median is a two-cluster boundary artifact; the pooled span diff (-903 s) is mostly the inter-cluster gap.** Within-cluster span diffs are -349 s (early) and -136 s (late); the 420 s empty READY gap between clusters is what stretches the pooled READY span to 976 s. git13's 1764 s is the pooled median only arithmetically (10 below, 12 above); inside its own cluster it is 3rd-shortest of 15, -258 s below the early-cluster median. Any wave259 latency claim must state both cluster diffs and the gap, or state n=15 / n=10 separately.

**F3 — The brief's own [fill23]/[fill22b] tags are the cluster labels, already relayed.** Every early-cluster seat carries [fill23] and every late-cluster seat carries [fill22b] on its allocation line (cohort table, Tag column), so the split costs nothing to quote: the leader already prints it. No seat crosses clusters (latest early READY 04:01:54Z vs earliest late READY 04:08:54Z). The gap is therefore a relayed fact priced here, not a reconstruction.

**F4 — The durable sha is the squash; this generation again defers the builder sha instead of ghosting it.** The wave255 payload's READY record defers its builder sha to the row note (P, `studies/git13-wave255-landing-1212.md:202`), so E8 is NIC here rather than a fresh ghost — while its grand-grandparent `59e58a46962d` is *still* fatal in this clone this run (M, exit 128), the seventh generation of the pattern on this seat chain. Branch objects are not retained in the fleet clone after the squash lands (`544e2e4`, ancestor of HEAD, blob `dd3cb407` == HEAD blob, is the only sha this audit can measure). A deferred sha is NIC; a quoted sha without a `cat-file` rc=0 test at audit time is a ghost risk.

**F5 — First-try bounded, FIX rounds none in evidence — and the raw grep is clean this generation.** Exactly one commit in `--all` names the row (E10, M), and it is the squash-form landing itself; unlike wave256 where the raw `--grep` counted the builder commit as well (`studies/git11-wave256-landing-1212.md:219-230`), here raw count == squash count == 1. This brief relays no FIX for git13 (B). Under `decide()` (`superleader/land_gate.py:110-159`), a landed row proves no FIX followed its governing (newest) READY. Honest grade: "first-try landing in evidence; FIX rounds: none in evidence; one collapsed SEEN+READY stamp, no separate SEEN second" — never bare "first-try" pooled with the 1126 s bracket, which could hide a pre-READY restart.

**F6 — The audited payload's CHECK numbers reproduce; its suite figure does not get re-proven by that.** Re-running its named commands on the landed blob gives grep = 37 = claimed 37 and freshness `dated=27 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed dated=27 (E9). Its "5093 passed" (payload line 196) remains P-tier at its freeze; this run's suite is measured separately below and is not evidence about the state on 2026-12-13 at 04:01Z.

**F7 — Zero->refill is fast, but the probe legs moved later this cycle.** Done 04:30:25Z -> probes OPEN=0 at +698 s and +829 s (identical zero-set, 131 s apart) -> this fill25 row filed at +1011 s from done (+182 s after probe 2, row-id decode). Wave255 priced done->probes at +228 s/+397 s with a 169 s probe gap and a 185 s refill leg; wave251 and wave247 priced refill legs of 176 s / 177 s (per `studies/git13-wave255-landing-1212.md:120`). The refill leg is stable (176-185 s across four cycles, 182 s here); what changed is detection: the first probe lands 698 s after done here vs 228 s in wave255. The brief relays no cause for the later probes (NIC), so F7 prices the legs without explaining the shift.

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain, not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the cluster span diffs and the inter-cluster gap before any pooled median or seat comparison.** Report the legs separately (filed->READY 1126 s bracketed, READY->squash 1530 s, squash->flip 234 s), then READY spans per tag ([fill23] 398 s -> done 49 s, diff -349 s; [fill22b] 158 s -> done 22 s, diff -136 s), the empty READY gap (420 s, 04:01:54Z-04:08:54Z), and only then the pooled diff (-903 s). At -903 s pooled, git13's 1764 s / 13th-of-25 "median" is a boundary artifact of two drains sharing one 73 s flip window. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Print the per-tag READY/done spans in the fill brief header, from stamps the leader already relays.** The [fill23]/[fill22b] tags already partition the cohort exactly (F3); one header line per wave (`span: [fill23] READY 03:55:16Z-04:01:54Z (398 s) done 49 s; [fill22b] READY 04:08:54Z-04:11:32Z (158 s) done 22 s; gap 420 s`) makes the next audit's F2 arithmetic a read, not a reconstruction, and stops a pooled-median claim before it is written. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Name the landed squash as the durable sha; treat a deferred builder sha as NIC and a quoted one as ghost-unless-`cat-file`-rc=0 in the auditing clone at audit time.** This generation defers (E4/E8); its grand-grandparent `59e58a46962d` is still fatal here (M), the seventh generation of the pattern. Audits citing a READY sha without the rc=0 test cite a ghost. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Grade rows in bounded form — squash-form count naming the row, FIX rounds in evidence, attempt class — never bare "first-try" beside an unsplittable pre-READY bracket.** Here: raw `--grep` count 1 == squash count 1 (unlike wave256's raw 2), FIX none in evidence, collapsed SEEN+READY (F5). The bounded form keeps a possible pre-READY restart visible instead of erasing it. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Re-run the audited payload's CHECK on the landed blob and keep its suite figure at its own tier.** Grep 37 = 37 and freshness dated=27 reproduce (E9/F6); the 5093 figure stays P-tier at its 2026-12-13 freeze. A reproduced CHECK is evidence about the blob; it is not a harness re-run. | 3 | 5 | 5 | 5 | 4 | **22** |
| 6 (REJECTED for this wave) | **Price a "25-seat median latency" from the pooled cohort.** git13's pooled median (1764 s) is exactly the boundary between the late cluster (max 1299 s) and the early cluster (min 1717 s); it measures cluster sizes (10 below, 12 above, git13 the hinge), not lander speed. Quote n=15 early and n=10 late separately, as the cohort table does. | 2 | 4 | 5 | 5 | 3 | **19** |

**Winner: lesson 1 first (24/25, tied with lesson 2 on score, ahead on the tie-break order stated in the wave259 audit chain — lesson 1 is the reading rule, lesson 2 is the printing rule that serves it) — price the legs separately, quote both cluster span diffs (-349 s, -136 s) and the 420 s gap before the pooled -903 s, before any wave259 lag comparison.** It costs nothing (every stamp already exists in the brief or the clone), it is decidable today from E1-E10 and the cohort table, and it reverses the obvious wrong conclusion (13th of 25 = median seat; -903 s = extreme compression) that either pooled number invites. First executable step: add the per-tag span line of lesson 2 to the next fill brief template, computed from the allocation stamps the leader already relays, before the per-seat lag column is read.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief allocation (2026-12-13): git13 subject t_261213034215d90125 SEEN+READY 04:01:01Z, done 04:30:25Z [fill23]; 25-seat sweep flips 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0; scoped landed >=1229 (cycle259) | 2026-12-13 | data (0d) | E2-E4, E6, E10; cohort table; F1-F3, F7 |
| S2 | Git replay this session at HEAD `aa0879d1fec5`: subject squash `544e2e410e3471dfe15b9edb8070aa964e6b7b8a` (parent `d2c9db86bdaa`, tree `65b2468fb956`, 2026-12-13T04:26:31Z, 1 file +202), blob `dd3cb407` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the subject row, grand-grandparent READY sha `59e58a46962d` still fatal (exit 128) | 2026-12-13 | tool/git (0d) | E5, E7, E8, E10; F4, F5 |
| S3 | Subject artefact `studies/git13-wave255-landing-1212.md` (Study date 2026-12-13; READY record at line 202, CHECK claims at lines 176-198) | 2026-12-13 | tool (0d) | E4, E9; F4, F6 |
| S4 | Predecessor audits `studies/git13-wave251-landing-1212.md` and newest-form `studies/git11-wave256-landing-1212.md` (Study dates 2026-12-13) — span-diff, bounded first-try and ghost-sha forms extended here; wave256 raw-grep caveat at its lines 219-230 | 2026-12-13 | method (0d) | Method template; F4, F5, F7 contrast |
| S5 | `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, pytest `:537`, SEEN `:537` / READY `:538` writers | 2026-12-12 | tool (1d) | Provenance key; tiering |
| S6 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (4d) | E3, E4; F5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11): row-id decode definition (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | tool (2d) | E1; freeze times; F7 |
| S8 | `studies/lander-wave-batching-1210.md` (file date 2026-12-11; git touch 2026-12-10): lands drain in a tight window after a queue wait, the tranche shape seen again at 04:29:42Z-04:30:55Z | 2026-12-11 | tool (2d) | F1/F2 context |
| S9 | `studies/ready-to-landed-latency-1210.md` (file date 2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (3d) | F1/F2 context |
| S10 | `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10) — the 60-day tool / 2-year method age classes, run this session on this file and on the audited payload | 2026-12-10 | tool (3d) | E9; source classing; CHECK |
| S11 | stdlib `datetime` arithmetic for every delta, share and span above (recomputed this run, never inherited) | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals; cohort |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at the 2026-12-13 reference date (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Claim class, SEEN+READY, done_at, both probes, the sweep window and scoped landed >=1229 are quoted from the fill25 brief; the hub is not readable from this worktree.
- **READY sha and BRIEF-MIRROR/AGENT-PULSE seconds are NIC.** The allocation line relays the fused SEEN+READY second but no READY sha and no mirror/pulse second (E2/E4); the payload defers its builder sha to the hub row note (P, E8), so the landed squash `544e2e4` is the only sha this audit can measure (M).
- **The inter-cluster READY gap has no relayed cause.** The 420 s empty gap and the two tags are brief-tier facts; why no seat posted READY 04:01:55Z-04:08:53Z (a second claim wave, a pause, a sweep boundary) is not relayed (NIC), so F2/F3 price the shape without explaining it. The later first probe (+698 s vs +228 s in wave255) is likewise priced without a cause (F7).
- **First-try is as-recorded (F5).** A board FIX answered before landing would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED and probe seconds are hub/brief (B). Same-zone subtraction is guarded by stating both; the 234 s squash->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing commits, carriers and probe reads only.

## FILES

studies/git13-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave259-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213034215d90125 --oneline` (1 line); `git rev-parse 544e2e4:studies/git13-wave255-landing-1212.md` == `git rev-parse HEAD:studies/git13-wave255-landing-1212.md`; `git merge-base --is-ancestor 544e2e4 HEAD` (exit 0); `git cat-file -t 59e58a46962dea50ec178b567a260cec34e27ad3` (fails in this clone, E8)

## CHECK output (measured this session by the checker sub-agent on this file at HEAD `aa0879d1fec5`; final numbers restated in READY)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave259-landing-1212.md
38
# >= 5 dated sources verified (see READY for the count on the committed file)

$ python3 tools/study_freshness_check.py studies/git13-wave259-landing-1212.md
# exit 0; dated=29, oldest within the 60-day tool threshold at the study reference date (quoted without its date line so this block does not change its own count)

$ git log --all --grep=t_261213034215d90125 --oneline
544e2e4 SL-GOAL study git13-wave255-landing-1212 [fill23] (burst agent git13, row t_261213034215d90125)
# exactly one commit names the subject row -> no FIX round in evidence (E10)

$ git rev-parse 544e2e4:studies/git13-wave255-landing-1212.md ; git rev-parse HEAD:studies/git13-wave255-landing-1212.md
dd3cb407f696f3d525710ee720765bd2441d2805
dd3cb407f696f3d525710ee720765bd2441d2805
# landed blob == HEAD blob (E7); merge-base --is-ancestor exit 0; cat-file on the grand-grandparent READY sha fails (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 160.56s (0:02:40)
# exit 0 on this worktree (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130447168204c7`; first commit adding this file alone is recorded on the row note after the commit that adds this file (one file added; pre-existing `opencode.json` harness edit left uncommitted and unstaged). Subject landed sha `544e2e410e3471dfe15b9edb8070aa964e6b7b8a` (git-measured, ancestor of HEAD, blob-equal). CHECK output on this file: brief CHECK **38** >= 5 required; freshness exit 0, dated=29, no STALE line; full suite **5093 passed, 4 skipped, 312 xfailed in 160.56s (0:02:40)** (exit 0, checker sub-agent run). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
