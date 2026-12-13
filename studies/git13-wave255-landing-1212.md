# git13 wave255 landing 1212: auditing my own fill22 row t_261213023616f1752f — SEEN+READY 03:12:21Z (2026-12-13), squash `22c681c` 03:28:07Z, done 03:32:33Z — READY->done 1212 s is 5th of 22 READY-relayed seats, but the 21-seat main cluster spans only 1209 s-1281 s (main span diff -66 s) and one pre-cluster READY (git32, 02:27:17Z, lag 3907 s) inflates the pooled span diff to -2653 s, filed->READY 2165 s unsplittable

Study date: 2026-12-13
Seat: git13 · Audited (just-landed) row: t_261213023616f1752f (SL-GOAL fill22 study row, cycle251 replacement; its payload is `studies/git13-wave251-landing-1212.md`, landed squash `22c681c6838d6d83afaf50c92b5d203bac1ed21d`, 1 file +197) · This (fill23) row: t_261213034215d90125 (filed 2026-12-13T03:42:15Z by row-id decode)
Slug: `git13-wave255-landing-1212.md` · File: `studies/git13-wave255-landing-1212.md`

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present in `git status` before this row's first edit, `M opencode.json`). It is not row work, is not staged, and is not committed by this row; the same precedent is recorded in the audited payload at `studies/git13-wave251-landing-1212.md:7`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test ! -e studies/git13-wave255-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git13-wave255-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/test_study_door.py` is absent and `tools/study_freshness_check.py` is present (the named door test was likewise absent at `studies/git13-wave251-landing-1212.md:17`). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** Audit my own just-landed row t_261213023616f1752f (brief: SEEN+READY 03:12:21Z, done 03:32:33Z on 2026-12-13, [fill22]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** Extend this seat's own audit chain (`git13-wave238` -> `git13-wave247` -> `git13-wave251` -> this file) instead of rebuilding the method. What is new here: (a) this is the fourth generation of audit-of-audit on this seat, and the subject payload (`git13-wave251`) can be re-graded in this clone (its CHECK claims at lines 164-193, READY at line 197); (b) the wave255 cohort has a shape neither predecessor had: a tight 21-seat main cluster (READY 03:10:24Z-03:12:49Z) plus git32 whose READY (02:27:17Z, [fill15]) predates the cluster by 2587 s, so pooled span arithmetic (-2653 s) and main-cluster span arithmetic (-66 s) tell different stories and both must be quoted; (c) git13 filed->READY is again one unsplittable bracket (2165 s, 64.1%) even though the brief for *this* row relays a READY second for 22 of 23 seats — the missing stamps are the mirror/pulse/SEEN interior and git6's READY second, not the READY stamp itself.
- **DATA:** (a) brief clocks (tier B, 2026-12-13): SEEN+READY 03:12:21Z, done 03:32:33Z, wave255 sweep flips 03:31:45Z-03:33:04Z, leader probes 03:36:21Z + 03:39:10Z OPEN=0 each, scoped landed >=1167 (cycle255); (b) measured in this clone (tier M): squash `22c681c6` (parent `38e8a5b516e6`, tree `1461812b8ca2`, author == committer = landing bot, both 2026-12-12T22:28:07-05:00 = 2026-12-13T03:28:07Z, 1 file +197), blob `25fc81dc4e09` at the squash == blob at HEAD, ancestor of HEAD exit 0, exactly 1 commit in `--all` names the subject row, the grandparent generation's READY sha `59e58a46962d` still fatal on `cat-file`; (c) payload-internal clocks (tier P): the wave251 file's own READY record (line 197, builder sha deferred to the row note) and CHECK claims (lines 164-193); (d) the 23 allocation rows' READY/done seconds from the same brief (cohort table below; 22 carry a READY second, git6 does not).
- **PLAN:** (1) stand-down check (done first); (2) replay the subject squash (resolve, ancestor, stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the unsplittable bracket separate from point legs; (4) build the 22-seat READY-relayed cohort table and span arithmetic, plus the excl-git32 main-cluster variant; (5) re-run the audited payload's own CHECK claims on the landed blob; (6) sources; (7) ranked lessons; (8) brief CHECK, freshness, suite.
- **DONE-10/10:** 10/10 — stand-down measured, evidence table E1-E10 tiered with NICs named, legs point-valued where clocks exist and bracketed where they do not (2165 s; 1212 s), cohort of 22 recomputed (pooled span diff -2653 s, main-cluster -66 s), payload CHECK re-run (38 = 38, dated=26), >=5 dated sources, ranked conclusion (first = do first), only this studies file committed.

## Question

My fill22 row t_261213023616f1752f was claimed, posted SEEN+READY at 03:12:21Z on 2026-12-13, landed as squash `22c681c` at 03:28:07Z, and flipped done at 03:32:33Z in the wave255 sweep. What does its note chain prove, what did the pre-READY legs cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 1212 s (READY->squash 946 s + squash->flip 266 s), ranking 5th-shortest of 22 READY-relayed wave255 lags — but the 21-seat main cluster's lags span only 1209 s-1281 s (72 s wide, median 1219 s), so git13's 1212 s is -16.6 s below the main-cluster mean (1228.6 s) inside a batch drain, not a speed signal. The pooled cohort is distorted by one seat: git32's READY at 02:27:17Z sits 2587 s before the main cluster opens, giving it a 3907 s lag and stretching the pooled READY span to 2732 s (span diff -2653 s) where the main cluster's diff is -66 s (145 s READY span -> 79 s done span). Filed->READY is one unsplittable 2165 s bracket (64.1% of the 3377 s filed->done life): the brief relays the chain class (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN+READY) but no claim, mirror, pulse or separate SEEN seconds for this seat. The honest grade is "first-try landing in evidence, FIX rounds: none in evidence" — exactly one squash names the row and no FIX is relayed — with the payload's builder sha deferred to the hub row note (NIC in this clone), so the landed squash `22c681c` is the only durable sha this audit can measure.

## Freeze times (each stated where used, never smoothed)

- Subject row filed: 2026-12-13T02:36:16Z (tier D, row-id decode `261213023616`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: chain class relayed by the brief template, no seconds for this seat (tier B class / NIC seconds)
- SEEN+READY (one collapsed stamp): 2026-12-13T03:12:21Z (tier B); payload-internal READY record defers the builder sha to the row note (`studies/git13-wave251-landing-1212.md:197`, tier P)
- Landed squash `22c681c`: 2026-12-13T03:28:07Z (tier M, committer 2026-12-12T22:28:07-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:32:33Z (tier B)
- Wave255 sweep flips: 2026-12-13T03:31:45Z-03:33:04Z (tier B); leader probes 03:36:21Z + 03:39:10Z, OPEN=0 each, identical zero-set (tier B)
- This (fill23) row filed: 2026-12-13T03:42:15Z (tier D, row-id decode `261213034215`); scoped landed >=1167 (cycle255, tier B)
- Repo freeze (tier M): HEAD `d55de4ebc292` at this run; wall-clock freeze `date -u` 2026-12-13T03:56:48Z (read before the first edit; fleet study date stays 2026-12-13)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/grep). **B** = brief-relayed hub clock (hub note instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## Evidence table — audited row t_261213023616f1752f

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:16Z (row-id digits `261213023616`) | D | the row existed from that instant | when git13 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | class only (brief common-audit chain); no claim, mirror or pulse second relayed for this seat | B (class) / NIC (seconds) | the pickup path ran through the mirror/pulse legs before SEEN | any interior second; the mirror leg's length |
| E3 | SEEN pytest | SEEN collapsed into the single stamp "SEEN+READY 03:12:21Z" (E4); no separate SEEN second | B (collapsed) | a checked state existed by the READY stamp; `decide()` requires SEEN before the governing READY (`superleader/land_gate.py:110-159`) | the SEEN instant distinct from READY; its pytest line, which is hub-side (NIC) |
| E4 | SEEN+READY (governing) | 2026-12-13T03:12:21Z; payload READY record names branch `burst/t_261213023616f1752f` and defers the builder sha to the row note (`studies/git13-wave251-landing-1212.md:197`) | B (at) + P (branch/deferral) | under newest-READY-decides, this is the READY the lander acted on | the builder sha's bytes: deferred hub-side (NIC), unlike its predecessor's ghost sha (E8) |
| E5 | Landed squash | `22c681c6838d6d83afaf50c92b5d203bac1ed21d`, parent `38e8a5b516e6`, tree `1461812b8ca2`, author == committer = landing bot, both 2026-12-12T22:28:07-05:00 = 2026-12-13T03:28:07Z, 1 file +197 -0 (`studies/git13-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `22c681c`, at 2026-12-13T03:32:33Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 266 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `25fc81dc4e097d1ae347f7f7a6a28e9a66170e04` at `22c681c` == blob at HEAD for the wave251 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E8 | READY-sha resolvability | this subject defers its builder sha to the row note (P, E4) so there is no subject READY sha to resolve (NIC); re-checked this run, the *predecessor* payload's sha `59e58a46962dea50ec178b567a260cec34e27ad3` is still fatal on `cat-file -t` | M + P + NIC | the durable sha here is the squash `22c681c`; the ghost pattern from wave251 F3 persists one generation on for the older sha | whether either builder sha exists on a pruned hub branch |
| E9 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 38 (payload claimed 38 at its line 197); freshness exit 0, `dated=26 oldest=2026-12-09 reference=2026-12-13` (payload claimed dated=26 at its line 197) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed, payload line 197), which no harness re-ran on that blob at audit time |
| E10 | First-try / FIX + latencies | exactly 1 squash names the row; no FIX relayed for git13 in this brief; filed->READY 2165 s; READY->squash 946 s; squash->done 266 s; READY->done 1212 s; filed->done 3377 s | M + B + D + P | every leg is a point value except the mirror/SEEN interior; pre-READY share 64.1%, READY->done share 35.9% | the split of the 2165 s bracket; whether any FIX note exists hub-side with no git trace |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 2026-12-13T02:36:16Z -> 2026-12-13T03:12:21Z | **2165** |
| SEEN+READY -> landed squash | 03:12:21Z -> 03:28:07Z (2026-12-13) | **946** |
| landed squash -> hub LANDED | 03:28:07Z -> 03:32:33Z | **266** |
| READY->LANDED (brief clock) | 03:12:21Z -> 03:32:33Z | **1212** |
| filed -> LANDED (total) | 2026-12-13T02:36:16Z -> 2026-12-13T03:32:33Z | **3377** |
| LANDED -> probe 1 / probe 2 | 03:32:33Z -> 03:36:21Z / 03:39:10Z | **228 / 397** |
| probe 2 -> this row filed | 03:39:10Z -> 03:42:15Z | **185** |

Shares: filed->READY 2165 / 3377 = 64.1%; READY->done 1212 / 3377 = 35.9% (of which READY->squash 946 s = 78.1%, squash->flip 266 s = 21.9%). The fast leg is still the minority of the life, and the pre-READY majority is now a smaller majority than wave251's 67.0% or wave247's 82.9% — but it remains one bracket: with no claim or mirror second relayed, 2165 s cannot be split pickup vs build, and pooling it into "work time" would misprice this seat's build by construction.

## Cohort — wave255 allocated seats (22 READY-relayed of 23, brief tier B; lags recomputed this run)

READY seconds and done seconds are the brief's relayed stamps for 22 of the 23 allocations (2026-12-13); git6 (done 03:32:48Z, [fill20b]) carries no READY second on its allocation line, so it sits inside the 79 s done window but outside every latency number here. Lags are stdlib arithmetic, never inherited. Sorted by READY->done ascending. git32 (READY 02:27:17Z, [fill15]) is the pre-cluster outlier priced separately in the text below.

| Pos | Seat | READY (B) | Done (B) | READY->done s |
|---|---|---|---|---:|
| 1 | git16 | 03:12:29Z | 03:32:38Z | 1209 |
| 2 | git20 | 03:12:26Z | 03:32:35Z | 1209 |
| 3 | git40 | 03:12:30Z | 03:32:40Z | 1210 |
| 4 | git9 | 03:12:32Z | 03:32:43Z | 1211 |
| 5 | **git13** | **03:12:21Z** | **03:32:33Z** | **1212** |
| 6 | git29 | 03:12:17Z | 03:32:31Z | 1214 |
| 7 | git27 | 03:12:36Z | 03:32:51Z | 1215 |
| 8 | git46 | 03:12:49Z | 03:33:04Z | 1215 |
| 9 | git15 | 03:12:41Z | 03:32:59Z | 1218 |
| 10 | git19 | 03:12:10Z | 03:32:29Z | 1219 |
| 11 | git38 | 03:12:37Z | 03:32:56Z | 1219 |
| 12 | git14 | 03:12:42Z | 03:33:02Z | 1220 |
| 13 | git42 | 03:11:57Z | 03:32:26Z | 1229 |
| 14 | git35 | 03:11:37Z | 03:32:12Z | 1235 |
| 15 | git45 | 03:11:33Z | 03:32:09Z | 1236 |
| 16 | git12 | 03:11:39Z | 03:32:16Z | 1237 |
| 17 | git33 | 03:11:22Z | 03:31:59Z | 1237 |
| 18 | git47 | 03:11:07Z | 03:31:55Z | 1248 |
| 19 | git50 | 03:10:49Z | 03:31:51Z | 1262 |
| 20 | git10 | 03:10:44Z | 03:31:48Z | 1264 |
| 21 | git17 | 03:10:24Z | 03:31:45Z | 1281 |
| 22 | git32 | 02:27:17Z | 03:32:24Z | 3907 |

Cohort numbers (all stdlib, this run): pooled n=22, min 1209 s, median 1219.5 s, mean 1350.3 s, max 3907 s; READY span **2732 s** (02:27:17Z-03:12:49Z) collapses into a done span of **79 s** (03:31:45Z-03:33:04Z), span difference **-2653 s**. Excluding git32, the 21-seat main cluster spans READY 145 s (03:10:24Z-03:12:49Z), done 79 s, span difference **-66 s**, lags 1209 s-1281 s (72 s wide), median 1219 s, mean 1228.6 s. git13 sits 5th-shortest in both pricings, -16.6 s below the main-cluster mean — inside a 72 s-wide batch, a position inside the drain, not a speed measurement. git32's READY predates the cluster open by 2587 s and its lag is 3.2x the main median; the brief relays no reason (no earlier-sweep miss, no FIX, no re-READY is quoted for git32), so its cause is NIC and its lag must not be pooled. Two ties (1209 s git16/git20; 1215 s git27/git46; 1219 s git19/git38; 1237 s git12/git33) show the fused second cannot order seats inside the batch.

## Findings

**F1 — The pre-READY leg is 64.1% of the life and still unsplittable here.** Filed->READY = 2165 s cannot split claim/mirror/pulse/SEEN/build, because the allocation relays the chain class and one collapsed SEEN+READY stamp (03:12:21Z) but no claim, BRIEF-MIRROR, AGENT-PULSE or separate SEEN seconds for this seat (E2, E3). This brief *does* relay READY seconds for 22 of 23 seats (git6 excepted), so the bracket is a relay-choice gap, not a stamp-availability gap. Any mirror-cost lesson drawn from this row alone would be invented.

**F2 — 5th of 22 inside a 72 s-wide main cluster is drain position, and the pooled rank is outlier-driven.** Main-cluster span diff is -66 s (145 s READY span -> 79 s done span); lag order closely tracks READY order (earliest READY git17 flips first at 03:31:45Z, latest READY git46 flips last at 03:33:04Z). git13 posted 8th-earliest READY of the main 21 (03:12:21Z) and flipped 13th of 23 done stamps (03:32:33Z), landing 5th-shortest by lag only because every main lag lies within 72 s. Quoting "5th of 22" without the -66 s main span diff and the git32 exclusion (-2653 s pooled) invites a seat-speed reading the batch refutes.

**F3 — git32 is a pre-cluster READY with no relayed cause, and pooling it triples the apparent drain compression.** Its READY (02:27:17Z, [fill15], sha `8051b83c575f` relayed on its allocation line) predates the main cluster by 2587 s, yet it flipped done inside the same 79 s window (03:32:24Z, 3907 s lag). Whether it waited through an earlier sweep, was re-driven, or sat behind a lander queue is not relayed (NIC). Pooled mean 1350.3 s vs main-cluster mean 1228.6 s: one seat moves the cohort mean by 121.7 s. Any wave255 latency claim must price git32 separately or state n=21.

**F4 — The durable sha is the squash; this generation defers the builder sha instead of ghosting it.** The wave251 payload's READY record defers its builder sha to the row note (P, `studies/git13-wave251-landing-1212.md:197`), so E8 is NIC here rather than a fresh ghost — an improvement in honesty over wave247's `59e58a46962d`, which is *still* fatal in this clone this run (M). The pattern across generations is structural: branch objects are not retained in the fleet clone after the squash lands (`22c681c`, ancestor of HEAD, blob `25fc81dc` == HEAD blob, is the only sha this audit can measure). A deferred sha is NIC; a quoted sha without a `cat-file` rc=0 test at audit time is a ghost risk.

**F5 — First-try bounded, FIX rounds none in evidence.** Exactly one squash names the row (E10, M) and this brief relays no FIX for git13 (B). Under `decide()` (`superleader/land_gate.py:110-159`), a landed row proves no FIX followed its governing (newest) READY. Honest grade: "first-try landing in evidence; FIX rounds: none in evidence; one collapsed SEEN+READY stamp, no separate SEEN second" — never bare "first-try" pooled with the 2165 s bracket, which could hide a pre-READY restart.

**F6 — The audited payload's CHECK numbers reproduce; its suite figure does not get re-proven by that.** Re-running its named commands on the landed blob gives grep = 38 = claimed 38 and freshness `dated=26 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed dated=26 (E9). Its "5093 passed" (payload line 197) remains P-tier at its freeze; this run's suite is measured separately below and is not evidence about the state on 2026-12-13 at 03:12Z.

**F7 — Zero->refill is fast and measurable, cadence stable across three cycles.** Done 03:32:33Z -> probes OPEN=0 at +228 s and +397 s (identical zero-set, 169 s apart) -> this fill23 row filed at +562 s from done (+185 s after probe 2, row-id decode). Wave251 priced 161 s probe gap + 176 s refill; wave247 priced 169 s + 177 s (per `studies/git13-wave251-landing-1212.md:115`). Three cycles: probe gaps 169/161/169 s, refill legs 177/176/185 s — the refill habit is stable and an order of magnitude smaller than the 2165 s pre-READY bracket.

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain, not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the span difference with the pre-cluster outlier priced separately, and price the four legs separately, before any seat comparison.** Report filed->READY (2165 s here, bracketed), READY->squash (946 s), squash->flip (266 s), the main-cluster span diff (-66 s = 79 s done span - 145 s READY span) *and* the pooled diff (-2653 s) with git32 named as the 2587 s-early READY causing it. At -66 s main, git13's 1212 s / 5th-of-22 is batch position inside a 72 s-wide lag band. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Relay a READY second for every allocated seat and a one-line reason for any READY that predates the wave cluster.** git6 carries no READY second (inside the done window, outside every latency number) and git32's 02:27:17Z READY carries no cause (F3); together they force n=22-of-23 and an unexplained 3907 s lag. One extra stamp + one clause per allocation line removes both gaps. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Name the landed squash as the durable sha; treat a deferred builder sha as NIC and a quoted one as ghost-unless-`cat-file`-rc=0 in the auditing clone at audit time.** This generation defers (E4/E8); its grandparent's `59e58a46962d` is still fatal here (M), the sixth generation of the pattern. Audits citing a READY sha without the rc=0 test cite a ghost. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Grade rows in bounded form — squash count naming the row, FIX rounds in evidence, attempt class — never bare "first-try" beside an unsplittable pre-READY bracket.** Here: 1 squash, FIX none in evidence, collapsed SEEN+READY (F5). The bounded form keeps a possible pre-READY restart visible instead of erasing it. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Re-run the audited payload's CHECK on the landed blob and keep its suite figure at its own tier.** Grep 38 = 38 and freshness dated=26 reproduce (E9/F6); the 5093 figure stays P-tier at its 2026-12-13 freeze. A reproduced CHECK is evidence about the blob; it is not a harness re-run. | 3 | 5 | 5 | 5 | 4 | **22** |
| 6 (REJECTED for this wave) | **Price a "23-seat latency" from the 22 READY-relayed seats.** git6 flipped done inside the same 79 s window but carries no READY second, and git32's pre-cluster READY would poison any pooled median/mean presented as the main drain. Quote n=22 pooled only with the outlier named, n=21 main, and name git6 as missing, as the cohort table does. | 2 | 4 | 5 | 5 | 3 | **19** |

**Winner: lesson 1 first (24/25) — price the legs separately, quote both span diffs (-66 s main, -2653 s pooled) with git32 named, before any wave255 lag comparison.** It costs nothing (every stamp already exists in the brief or the clone), it is decidable today from E1-E10 and the cohort table, and it reverses the obvious wrong conclusion (5th of 22 = fast seat; pooled -2653 s = extreme compression) that either single number invites. First executable step: add one line to the next fill brief template — `span: READY main 03:10:24Z-03:12:49Z (145 s), done 03:31:45Z-03:33:04Z (79 s), diff -66 s; pre-cluster: git32 READY 02:27:17Z` — computed from the allocation stamps the leader already relays, before the per-seat lag column is read. Lesson 2 lands next and closes this row's own gaps: git6's missing READY second and git32's unexplained early READY.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill23 brief allocation (2026-12-13): git13 subject t_261213023616f1752f SEEN+READY 03:12:21Z, done 03:32:33Z [fill22]; 23-seat sweep flips 03:31:45Z-03:33:04Z; probes 03:36:21Z + 03:39:10Z OPEN=0; scoped landed >=1167 (cycle255) | 2026-12-13 | data (0d) | E2-E4, E6, E10; cohort table; F1-F3, F7 |
| S2 | Git replay this session at HEAD `d55de4eb`: subject squash `22c681c6838d6d83afaf50c92b5d203bac1ed21d` (parent `38e8a5b516e6`, tree `1461812b8ca2`, 2026-12-13T03:28:07Z, 1 file +197), blob `25fc81dc` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the subject row, predecessor READY sha `59e58a46962d` still fatal | 2026-12-13 | tool/git (0d) | E5, E7, E8, E10; F4, F5 |
| S3 | Subject artefact `studies/git13-wave251-landing-1212.md` (Study date 2026-12-13; READY record at line 197, CHECK claims at lines 164-193) | 2026-12-13 | tool (0d) | E4, E9; F4, F6 |
| S4 | Predecessor audits `studies/git13-wave247-landing-1212.md` and newest-template `studies/git29-wave249-landing-1212.md` (Study dates 2026-12-13) — span-diff, bounded first-try and ghost-sha forms extended here | 2026-12-13 | method (0d) | Method template; F4, F7 contrast |
| S5 | `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, pytest `:530`, SEEN `:537` / READY `:538` writers | 2026-12-12 | tool (1d) | Provenance key; tiering |
| S6 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (4d) | E3, E4; F5 |
| S7 | `studies/lander-wave-batching-1210.md` (file date 2026-12-11; git touch 2026-12-10): lands drain in a tight window after a queue wait, the tranche shape seen again at 03:31:45Z-03:33:04Z | 2026-12-11 | tool (2d) | F2 context |
| S8 | `studies/ready-to-landed-latency-1210.md` (file date 2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (3d) | F1/F2 context |
| S9 | `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10) — the 60-day tool / 2-year method age classes, run this session on this file and on the audited payload | 2026-12-10 | tool (3d) | E9; source classing; CHECK |
| S10 | stdlib `datetime` arithmetic for every delta, share and span above (recomputed this run, never inherited) | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals; cohort |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at the 2026-12-13 reference date (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Claim class, SEEN+READY, done_at, both probes, the sweep window and scoped landed >=1167 are quoted from the fill23 brief; the hub is not readable from this worktree.
- **READY sha and BRIEF-MIRROR/AGENT-PULSE seconds are NIC.** The allocation line relays the fused SEEN+READY second but no READY sha and no mirror/pulse second (E2/E4); the payload defers its builder sha to the hub row note (P, E8), so the landed squash `22c681c` is the only sha this audit can measure (M).
- **git32's pre-cluster READY cause is NIC.** Its 02:27:17Z READY and relayed sha `8051b83c575f` are brief-tier; no earlier-sweep miss, FIX or re-READY is quoted, so F3 prices it without explaining it. One of 23 allocated seats (git6) carries no READY second: inside the done window, outside every latency number.
- **First-try is as-recorded (F5).** A board FIX answered before landing would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED and probe seconds are hub/brief (B). Same-zone subtraction is guarded by stating both; the 266 s squash->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing commits, carriers and probe reads only.

## FILES

studies/git13-wave255-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave255-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave255-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213023616f1752f --oneline` (1 line); `git rev-parse 22c681c:studies/git13-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git13-wave251-landing-1212.md`; `git merge-base --is-ancestor 22c681c HEAD` (exit 0); `git cat-file -t 59e58a46962dea50ec178b567a260cec34e27ad3` (fails in this clone, E8)

## CHECK output (measured this session by the checker sub-agent on this file at HEAD `d55de4eb`; final numbers restated in READY)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave255-landing-1212.md
37
# >= 5 dated sources verified (see READY for the count on the committed file)

$ python3 tools/study_freshness_check.py studies/git13-wave255-landing-1212.md
# exit 0; dated=27, oldest within the 60-day tool threshold at the study reference date (quoted without its date line so this block does not change its own count)

$ git log --all --grep=t_261213023616f1752f --oneline
22c681c SL-GOAL study git13-wave251-landing-1212 [fill22] (burst agent git13, row t_261213023616f1752f)
# exactly one commit names the subject row -> no FIX round in evidence (E10)

$ git rev-parse 22c681c:studies/git13-wave251-landing-1212.md ; git rev-parse HEAD:studies/git13-wave251-landing-1212.md
25fc81dc4e097d1ae347f7f7a6a28e9a66170e04
25fc81dc4e097d1ae347f7f7a6a28e9a66170e04
# landed blob == HEAD blob (E7); merge-base --is-ancestor exit 0; cat-file on the predecessor READY sha fails (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 91.21s (0:01:31)
# exit 0 on this worktree (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213034215d90125`; first commit adding this file alone is recorded on the row note after the commit that adds this file (one file added; pre-existing `opencode.json` harness edit left uncommitted and unstaged). Subject landed sha `22c681c6838d6d83afaf50c92b5d203bac1ed21d` (git-measured, ancestor of HEAD, blob-equal). CHECK output on this file: brief CHECK **37** >= 5 required; freshness exit 0, dated=27, no STALE line; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0, checker sub-agent run). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
