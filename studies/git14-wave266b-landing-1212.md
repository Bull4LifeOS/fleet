# git14 wave266b landing 1212: audited row `t_261213054406c4f778` done 06:15:39Z

Study date: 2026-12-13

Slug: `git14-wave266b-landing-1212` · Seat: git14 · Subject row: `t_261213054406c4f778` (SL-GOAL fill22c, cycle263 replacement; filed 2026-12-13T05:44:06Z; deliverable `studies/git14-wave263-landing-1212.md`; hub done 2026-12-13T06:15:39Z) · Allocation row: `t_2612130622185f65de` (filed 2026-12-13T06:22:18Z) · Landed squash: `70fb0492f7f2dd2ac81ef19af1a28f96645a5a99` (git-measured; ancestor of HEAD/origin/main/main, all `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`)

FILES: studies/git14-wave266b-landing-1212.md (new; this file only)

## Stand-down check

`test -e studies/git14-wave266b-landing-1212.md` -> absent before this write; `git log --all --oneline -- studies/git14-wave266b-landing-1212.md` -> 0 lines. No stand-down.

## STUDY note (FIRST-GO, five parts)

`tools/test_study_door.py` absent (same as peers); note ships in-file; operative checks are brief CHECK, freshness tool, full suite.

- ASKS: new file auditing seat git14's landed row `t_261213054406c4f778` (done 06:15:39Z): note chain, READY->LANDED latency, first-try/FIX, >=5 dated sources + ranked lesson. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK >= 5; full suite green.
- BEST: extend, don't rebuild. Tier discipline (M/B/D/NIC), freeze-times, cohort table, bracket-vs-point grading, builder-sha-absence proof, scored lessons from `studies/git14-wave263-landing-1212.md` and `studies/git27-wave266b-landing-1212.md`. New this cycle: allocation quotes only done_at for git14 (06:15:39Z) and no interior seconds, so BURST-404/mirror/AGENT-PULSE/READY are all NIC (omission form); READY->LANDED is bracket [247, 1893] s; payload READY stanza names freeze HEAD `068963b1` (05:46:54Z) which lacks the study file, and embedded builder sha `e377ebed...` is absent in clone.
- DATA: HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T08:11:14Z). Squash `70fb0492f7f2dd2ac81ef19af1a28f96645a5a99` (committer 2026-12-13T06:11:32Z; parent `4b95a73e`; 1 file +416; blob `4ab10e9a` == HEAD; ancestor of HEAD/origin/main/main; `git log --all --grep=t_261213054406c4f778` = 1 commit; no origin READY ref; `e377ebed...` not an object). Brief (B): done 06:15:39Z; probes 06:16:59Z + 06:19:38Z OPEN=0; scoped landed >=1306. No BURST-404/mirror/AGENT-PULSE/READY second quoted -> NIC.
- PLAN: (1) stand-down; (2) replay squash; (3) decode row ids + legs with datetime; (4) position in 17-squash sweep (8th); (5) score lessons; (6) CHECK + freshness + suite; (7) commit only this file.
- DONE-10/10: file exists; CHECK >=5; freshness exit 0; evidence table with row ids+timestamps+LANDED sha bracket [247,1893] s; ranked conclusion first=do first; only this file added; suite green.

## Question

Seat git14's subject row `t_261213054406c4f778` flipped done 2026-12-13T06:15:39Z, one of seventeen seats zeroed by tranche-2 landings. What is its note chain, READY->LANDED latency, first-try or FIX, and what does the cycle say about the lander?

Answer: Landed study stable (squash `70fb049...`, ancestor of HEAD and both mains, blob-equal to HEAD). READY->LANDED is **not point-valued**: no READY second relayed in either brief, so honest grade is bracket **[247, 1893] s** (squash->done point 247 s; filed->done point 1893 s), with filed->squash 1646 s (86.9% of row life) the leg no headline quotes. Interior legs (claim, BURST-404, mirror, AGENT-PULSE, SEEN, READY at/by/sha) all NIC — omission form of relay fault, safer than wave263's 16 invalid seconds but leaving 16 of 17 seats bracket-only and cohort READY median unquotable (n=1, git21's validated 1091 s). First-try: bounded negative at squash level only (one commit names the row; brief names no FIX note; land gate holds unless newest READY has SEEN before it and no FIX after it, `superleader/land_gate.py:110-115,134-143`); but with no builder commit in clone, a builder-side FIX round before squash cannot be excluded. Payload READY stanza again names worktree freeze HEAD `068963b1` (05:46:54Z) which lacks the study file, and embedded builder sha `e377ebed...` absent in clone — recurring defect since wave251.

## Freeze times

- Subject row filed: 2026-12-13T05:44:06Z (D)
- Claim/BURST-404: NIC (no instant relayed)
- BRIEF-MIRROR: NIC
- SEEN+READY at/by/sha: NIC (brief relays SEEN+READY for only git21, 05:57:42Z, sha `ed529710291c`)
- READY sha named in payload: branch `@ HEAD at freeze` = `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (M; freeze HEAD of wave263 payload, `studies/git14-wave263-landing-1212.md:40-41`; committer 2026-12-13T05:46:54Z; does not contain study file, fatal measured)
- Builder sha embedded in payload READY stanza: `e377ebed0533d7a42c1918b1a053e348c1bf07e8` (M-text, `studies/git14-wave263-landing-1212.md:408`; `cat-file` fatal in clone)
- Landed squash `70fb049`: 2026-12-13T06:11:32Z (M)
- Subject hub LANDED / done_at: 2026-12-13T06:15:39Z (B)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 06:19:38Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:22:18Z (D)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T08:11:14Z, == origin/main == local main)

## Evidence table

Tiers: M=measured in git; B=brief-relayed hub clock; D=row-id decode; NIC=not in clone/not quoted.

| # | Chain step | Value | Tier | Proves | Cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T05:44:06Z | D | row existed by this instant | claim second |
| E2 | Claim/BURST-404 | no instant relayed (brief relays BURST-404->mirror only for git16/git17/git29/git42) | NIC | honest negative: pre-squash life 1646 s cannot be split | any BURST/mirror/pulse instant |
| E3 | BRIEF-MIRROR/AGENT-PULSE | no instant relayed | NIC+NIC | honest negative | mirror->READY; pulse second |
| E4 | SEEN pytest line | no second relayed (brief relays SEEN+READY only for git21, 05:57:42Z) | NIC | honest negative | SEEN text; builder->READY leg |
| E5 | READY at/by/sha | no second or sha relayed | NIC | honest negative: READY bounded (05:44:06Z, 06:11:32Z] by filing+squash | own READY second/sha/text; `at` dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E6 | Landed squash `70fb049` | 2026-12-13T06:11:32Z; parent `4b95a73e` (git35, 06:11:29Z); 1 file +416; blob `4ab10e9a` == HEAD; ancestor of HEAD/origin/main/main; `git log --all -- <path>` = squash only | M | content landed line carries; unchanged since landing | hub notes text; builder commit |
| E7 | Hub LANDED flip (done_at) | 2026-12-13T06:15:39Z | B | flip instant; bracket [247,1893] s | READY->LANDED to the second |
| E8 | Latencies | filed->squash 1646 s; squash->flip 247 s; filed->done 1893 s (31m33s); READY->done bounded (247,1893] | D on B+M | all quotable legs point or honest bound; 1646+247=1893 closes | point READY->LANDED (NIC, E5) |
| E9 | First-try/FIX | `git log --all --grep=t_261213054406c4f778` = 1 commit; no FIX in brief; builder sha `e377ebed...` absent (`cat-file` fatal) | M+B | bounded negative at squash level: one landed commit, no FIX note after READY (`superleader/land_gate.py:134-137`) | builder-level first-try (no builder commit in clone) |
| E10 | Position in 17-squash sweep | commit order == hub order over 17: git42 `ab27b9c` 06:11:14Z first ... git14 `70fb049` 06:11:32Z 8th (+18s) ... git22 `18ed46c` 06:11:55Z last; git35 `4b95a73` 06:11:29Z before (-3s), git16 `965106e` 06:11:34Z after (+2s); hub dones git35 06:15:36Z (-3s), git14 06:15:39Z, git16 06:15:41Z (+2s); squash->hub 203-252 s; sweep span 41 s | M+B | 17 squashes back-to-back, subject 8th in both orders; filed->squash 1646 s is queue wait, not per-row work | per-row speed ranking |
| E11 | Payload self-reference | landed file is wave263 study auditing `t_2612130447179f6f88`; CHECK freeze 05:36:24Z; READY line names freeze HEAD `068963b1` (`studies/git14-wave263-landing-1212.md:40-41,408`); freeze HEAD lacks study file; embedded builder sha `e377ebed...` absent | M | audits study of a landing; payload unchanged since landing | whether wave263 lessons acted on |
| E12 | Zero-open probes + refill | probes 06:16:59Z + 06:19:38Z OPEN=0; this row filed 06:22:18Z | B+D | 17 seats zeroed; probes +80s/+239s after flip; refill +409s after flip, +170s after probe2 | leader intent/other rows |

## Derived intervals

| Leg | From->To | Seconds |
|---|---|---|
| filed -> landed squash | 05:44:06Z -> 06:11:32Z | 1646 |
| landed squash -> hub LANDED | 06:11:32Z -> 06:15:39Z | 247 |
| filed -> LANDED (total) | 05:44:06Z -> 06:15:39Z | 1893 |
| LANDED -> probe1/probe2 | 06:15:39Z -> 06:16:59Z / 06:19:38Z | 80 / 239 |
| probe2 -> this row filed | 06:19:38Z -> 06:22:18Z | 170 |
| LANDED -> this row filed | 06:15:39Z -> 06:22:18Z | 409 |
| READY -> LANDED (bracket) | (05:44:06Z, 06:11:32Z] -> 06:15:39Z | [247, 1893] |
| READY -> first of 17 squashes (lower bound) | 06:11:14Z -> 06:11:32Z | 18 |
| previous squash (git35) -> this commit | 06:11:29Z -> 06:11:32Z | 3 |
| this commit -> next squash (git16) | 06:11:32Z -> 06:11:34Z | 2 |
| freeze HEAD (068963b1) -> landed squash | 05:46:54Z -> 06:11:32Z | 1478 |

READY->squash is 1646 s (whole filed->squash leg); squash->hub is 247/1893 = 13.0% of filed->done. Predecessor cycles on this seat: wave259 subject 2411+536=2947 s (81.8/18.2); wave263 subject (this row's own replacement) 1646+247=1893 s (86.9/13.1). Split moved with position in sweep: 8th of 17 in 41 s sweep, so most of filed->squash is queue wait for pass to start; squash->hub is ordered 203-252 s recording sweep behind commits. Filed->READY NIC this cycle (no relayed second), so build/check leg after mirror cannot be priced; only priced leg is filed->squash, dominated by pass-start wait.

## Findings

1. PASS-EQUIV holds on landed line: squash == HEAD blob (`4ab10e9a` both sides); squash ancestor of HEAD/origin/main/main (all `a987ceb`). No later commit touches file. Builder side NIC: no builder commit, no origin READY ref, payload-embedded READY sha `e377ebed...` not an object (E5, E6, E9).
2. Landed change is wave263 study itself, one new file +416/-0. Diff touches only `studies/git14-wave263-landing-1212.md`; no code/rule text. Audits subject `t_2612130447179f6f88` (E11).
3. READY->LANDED not point-valued; bracket is honest grade. No READY second relayed in either brief, so READY->LANDED cannot be a point: bracket [247,1893] s (squash->done point 247 s; filed->done point 1893 s), with filed->squash 1646 s (86.9% of row life) the leg no headline quotes. Unlike wave263's trap (predecessor's READY priced against this flip, naive 6121 s), this wave no relayed second to misuse — bracket is correct grade, not substitute for missing second. Only validated READY->done point in cohort is git21's 1091 s (n=1 of 17).
4. READY-sha defect persists in fourth form on this seat. Wave263 payload READY line (`:408`) names branch `@ HEAD at freeze` = `068963b1` (05:46:54Z), which does not contain study file (fatal measured); embeds builder sha `e377ebed...` absent in clone (`cat-file` fatal). For git14 no sha quoted at all in either brief, so audit still cannot replay tip. Naming without retaining buys nothing in-clone; keeping ref/object one extra cycle costs one ref and closes leg NIC four cycles (E5).
5. Lander sweep: 17 squashes in 41 s, subject 8th, hub order identical. git times git42 06:11:14Z ... git14 06:11:32Z ... git22 06:11:55Z; hub dones 06:14:37Z ... git14 06:15:39Z ... 06:16:07Z same seat order. Neighbours agree in both clocks (git35 -3s git/-3s hub; git16 +2s/+2s). Squash->hub 203-252 s across 17 — recording sweep behind commits (E10).
6. First-try same weaker bounded negative; interior legs NIC this cycle. One commit carries row id (squash); brief names no FIX note -> no FIX round after READY at hub level (`superleader/land_gate.py:134-137`); but with no builder commit in clone, builder-side FIX round before squash cannot be excluded. No BURST-404/mirror/AGENT-PULSE/READY seconds quoted for this row in either brief, so filed->READY (1646 s at most) cannot be split into claim/wait/work/build/check; `notes_of` (`burst/supervisor.py:102-106`) drops `at` field, same mechanism recorded wave251/256/259 (E2-E5).
7. Zero->refill: both probe legs tight. LANDED 06:15:39Z -> probe OPEN=0 at +80s and +239s -> fill17 row filed +409s (170s after probe2). Filing leg consistently tight (~3 min) while detection swings; pooling hides which half moved (E12).

## Cohort table — wave266b 17 allocated seats, one landed chain

Tier M commit columns replayed at HEAD `a987ceb`; tier B done_at from fill17 brief; filed D (row-id decode); filed->commit and lag derived. Sorted by landed commit; allocated commit order == done order 17/17. 18-commit parent segment `ab27b9c`..`18ed46c` (06:11:14Z-06:11:55Z) with one ride-along git12 `0252f00` (06:11:37Z).

| Pos | Seat | Fill | Row id | Landed commit | Commit UTC | Filed | Filed->commit s | done_at | Lag s |
|---:|---|---|---|---|---|---|---:|---|---:|
| 1 | git42 | fill22c | t_2612130544390ea60e | ab27b9c | 06:11:14 | 05:44:39 | 1595 | 06:14:37 | 203 |
| 2 | git32 | fill22c | t_2612130544342881a2 | 06e132d | 06:11:16 | 05:44:34 | 1602 | 06:14:42 | 206 |
| 3 | git15 | fill22c | t_261213054408b71c13 | be097ae | 06:11:18 | 05:44:08 | 1630 | 06:14:47 | 209 |
| 4 | git23 | fill22c | t_261213054419e90d5d | eb5e510 | 06:11:21 | 05:44:19 | 1622 | 06:15:20 | 239 |
| 5 | git33 | fill22c | t_261213054435982fe8 | 9dd54a9 | 06:11:25 | 05:44:35 | 1610 | 06:15:29 | 244 |
| 6 | git30 | fill22c | t_26121305443165b1e8 | 44ecf3b | 06:11:27 | 05:44:31 | 1616 | 06:15:32 | 245 |
| 7 | git35 | fill22c | t_261213054437cb080d | 4b95a73 | 06:11:29 | 05:44:37 | 1612 | 06:15:36 | 247 |
| 8 | **git14 (this)** | fill22c | **t_261213054406c4f778** | **70fb049** | **06:11:32** | **05:44:06** | **1646** | **06:15:39** | **247** |
| 9 | git16 | fill22c | t_261213054409ced5d7 | 965106e | 06:11:34 | 05:44:09 | 1645 | 06:15:41 | 247 |
| — | git12 (ride-along) | fill22c | t_2612130544033dd84e | 0252f00 | 06:11:37 | 05:44:03 | 1654 | n/p | n/p |
| 10 | git19 | fill22c | t_261213054414da5034 | fd454ad | 06:11:39 | 05:44:14 | 1645 | 06:15:48 | 249 |
| 11 | git17 | fill22c | t_261213054411bb445c | 44e0a6c | 06:11:41 | 05:44:11 | 1650 | 06:15:50 | 249 |
| 12 | git21 | fill1l | t_261213052630304f92 | b7ca6f4 | 06:11:45 | 05:26:30 | 2715 | 06:15:53 | 248 |
| 13 | git20 | fill22c | t_2612130544165ae55a | 752f521 | 06:11:47 | 05:44:16 | 1651 | 06:15:55 | 248 |
| 14 | git13 | fill22c | t_261213054405ecf41d | d9b4414 | 06:11:49 | 05:44:05 | 1664 | 06:15:58 | 249 |
| 15 | git27 | fill22c | t_261213054426370cc0 | f97f4b4 | 06:11:51 | 05:44:26 | 1645 | 06:16:01 | 250 |
| 16 | git25 | fill22c | t_26121305442352469d | 8ac2eb1 | 06:11:53 | 05:44:23 | 1650 | 06:16:04 | 251 |
| 17 | git22 | fill22c | t_261213054418816914 | 18ed46c | 06:11:55 | 05:44:18 | 1657 | 06:16:07 | 252 |

Derived cohort: commit span 41 s (06:11:14Z-06:11:55Z); flip span 90 s (06:14:37Z-06:16:07Z); span diff +49 s; dwell 162 s; lags n=17 min 203 max 252 band 49 s = span diff exactly, median 247 s (git14 on median); git14 lag = 23 s tail + 162 s dwell + 62 s flush = 247 s. Filed->commit for 16 fill22c seats: 1595-1664 s, band 69 s, median 1645 s (git14 1646 s on median); git21 2715 s is exception (filed 05:26:30Z, 1071 s before fill22c filings 05:44:03Z-05:44:39Z; extra age is mirror wait, not seat time). Valid READY->commit points: n=1 (git21, 843 s) — no median quotable. All 17 allocated landed commits: one per row in --all, 1 file each, ancestors of HEAD.

Cross-wave: wave266b commit 41s/flip 90s/dwell 162s/lags 203-252s, READY points n=1 of 17 (16 absent, 0 invalid); wave263 commit 376s/flip 168s/dwell 146s/lags 314-536s, valid READY->commit 874-932s (n=6 of 22, 16 invalid); wave266 commit 387s/done 87s, clean READY->done 2969-3045s (n=16 of 18, 2 failures). Dwell stays 138-162 s across three waves while relay form keeps changing: lander post-commit wait stable, relay is not.

## Payload audit

`git show 70fb049`: one file `studies/git14-wave263-landing-1212.md`, 416 insertions. Payload audits wave263 subject `t_2612130447179f6f88`. CHECK tail `5093 passed, 4 skipped, 312 xfailed` (`:399-416`). READY stanza names branch `burst/t_261213054406c4f778` at sha `e377ebed...` and states sha resolves in-clone (`:408-412`); measured this run object does not resolve (`cat-file` fatal) — builder sha survives as string, not evidence (E9). git21's `ed529710291c` likewise absent.

## Ranked fleet lessons (scored; winner first)

Criteria: G=moves goal passing+gain (C6/C14); M=measurable; D=decidable today; C=cost (5 smallest); N=not unchanged repeat (S02). Ties break on G.

| Rank | Lesson | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Do this first — retain the READY-tip object until audit cycle finishes, not only name its sha. Naming fix adopted 3 cycles (wave262 `19b83afcdacc`, wave263 `e377ebed...`, fill17 one sha for one seat) while object survives in none of clones measured: git21 `ed529710291c` and git14 `e377ebed...` both `cat-file` fatal this run; wave263 payload READY stanza claims sha "resolves in-clone" while it does not (E5, E9). Naming without retaining buys nothing in-clone; keeping ref/object one extra cycle costs one ref and closes leg NIC four cycles on this seat. | 5 | 5 | 5 | 5 | 3 | 23 |
| 2 | Relay the SEEN+READY second (or explicit n/p) for every seat in allocation line, validated `filed < READY < commit < done` before brief ships. 3 waves, 3 relay forms: wave263 shipped 16 invalid of 22, wave266 2 impossible of 18, wave266b 1 valid + 16 omissions (F1 of git27 study). Omission safer than invalid but leaves 16 of 17 bracket-only and cohort READY median unquotable (n=1). Git21's line proves full chain relayable even through 404-mirror (BURST-404 -> mirror -> READY, all validating). Check is one decode compare per relay line plus completeness count (relayed + n/p = allocated), falsifiable next wave against 16/17 baseline, red fixtures for both failure forms. S07: fault corrected twice (wave263 ranked gate first at 24/25; wave266b measures still ungated) becomes a check, not fourth note. | 5 | 5 | 5 | 5 | 4 | 24 |
| 3 | Grade every READY latency point-or-bracket at relay, never pool absent with invalid or fill22c with fill1l: absent gives bracket [commit->done, filed->done], validating relay gives point, subgroup median carries n/N denominator split by fill. Wave266b: git14 bracket 247-1893 s (F3); sole point cohort git21 1091 s READY->done (n=1 of 17); fill22c filed->commit median 1645 s (n=16) must not pool git21 mirror-waited 2715 s (F4 git27 study). One validity/completeness flag per allocation line makes grading mechanical. | 4 | 5 | 5 | 5 | 3 | 22 |
| 4 | Measure pass-start wait and within-pass position per row; retire any fixed READY->LANDED split. Splits on cohort's only point (git21) read 82/18, 82/18, 82/18, 53/47, 77/23 across five cycles while totals swing 329-2147 s. This cycle git14 filed->squash 1646 s is 86.9% of filed->done and is queue wait for 17-squash sweep running 41 s, subject 8th in both orders; squash->hub is ordered 203-252 s recording sweep (E8, E10, F3). Report pass-start wait + sweep position per row; proportion without them is not evidence. | 4 | 5 | 5 | 4 | 3 | 21 |
| 5 | Track probe->refill-filing as zero-open queue metric, both legs, separately. Five cycles: flip->probe1 83 -> 135 -> 674 -> 452 -> 80 s; probe2->filing 189 -> 180 -> 193 -> 137 -> 170 s; flip->filing 433 -> 488 -> 998 -> 719 -> 409 s. Filing leg consistently tight (~3 min) while detection swings 10x; pooling hides which half moved (E12, F7 git27 study). | 3 | 5 | 4 | 4 | 2 | 18 |

Winner: lesson 2 first — relay the SEEN+READY second for every seat. Leads outright (24/25) and is the leg missing three consecutive waves in three distinct forms (16 invalid, then 2 impossible, now 16 omissions), at cost of one decode compare per allocation line. Lesson 1 (retain READY-tip object, 23/25) closes companion evidence hole (sha named, object not retained) and is second do-first; lesson 2 ranked above because relay fault appeared in three distinct forms while retention fault in one.

## Sources (dated; reference date 2026-12-13)

Age classes: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git14 subject `t_261213054406c4f778` done 06:15:39Z; probes 06:16:59Z + 06:19:38Z OPEN=0; scoped landed >=1306 (cycle266) | 2026-12-13 | data (0d) | E7, E10, E12 |
| S2 | Landing squash `70fb0492f7f2dd2ac81ef19af1a28f96645a5a99` (author/committer stamps, parent `4b95a73e`, diff, blob id, merge-base --is-ancestor vs HEAD/origin/main/main, cat-file/rev-parse negatives for `e377ebed...` and freeze HEAD, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E9 |
| S3 | Landed payload `studies/git14-wave263-landing-1212.md` (freeze/READY lines `:40-41,408-412`, CHECK tail `:399-416`, predecessor splits `:120-125,170`) | 2026-12-13 | tool (0d) | E5, E9, E11 |
| S4 | First-parent neighbours in same sweep: previous `4b95a73e` (git35, 06:11:29Z), next `965106e` (git16, 06:11:34Z), sweep first `ab27b9c` (git42, 06:11:14Z), sweep last `18ed46c` (git22, 06:11:55Z); other fifteen fill17 squash times from same first-parent run | 2026-12-13 | tool/git (0d) | E10 |
| S5 | `superleader/land_gate.py:110-115,134-143` (last commit 2026-12-09) — SEEN before newest READY and no FIX after required; FIX after READY holds landing | 2026-12-09 | tool (4d) | E9 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps by/note, drops at; hub note seconds not carried into clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E12 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — 60-day / 2-year age classes | 2026-12-10 | tool (3d) | CHECK, source classing |
| S9 | `studies/git27-wave266b-landing-1212.md` (landed squash `f97f4b4...`, committer 2026-12-13T06:11:51Z) — same-cycle peer cohort table, bracket-vs-point grading, relay-fault progression across three waves | 2026-12-13 | tool (0d) | method template, F1, F3, F4, F5, F7 |
| S10 | `studies/git21-wave266b-landing-1212.md` (landed squash `b7ca6f4...`, committer 2026-12-13T06:11:45Z) — same-cycle peer with cohort's sole validated READY->done point (1091 s) and freeze-HEAD defect record | 2026-12-13 | tool (0d) | E10 |
| S11 | `datetime` stdlib — leg decomposition, sweep-position and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | derived intervals |

Dated tally: S1-S10 = 10 dated sources inside 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S11 proven math, named and excluded per brief.

## FILES

studies/git14-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave266b-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054406c4f778 --oneline` (1 line: squash); `git rev-parse 70fb049...:studies/git14-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git14-wave263-landing-1212.md`; `git merge-base --is-ancestor 70fb049... HEAD/origin/main/main` exit 0; `git cat-file -t e377ebed...` -> fatal; `git rev-parse 068963b1...:studies/git14-wave263-landing-1212.md` -> fatal

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:48Z)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave266b-landing-1212.md
27
# >= 5 dated sources verified

$ python3 tools/study_freshness_check.py studies/git14-wave266b-landing-1212.md
studies/git14-wave266b-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213054406c4f778 --oneline
70fb049 SL-GOAL study git14-wave263-landing-1212 [fill22c] (burst agent git14, row t_261213054406c4f778)
# exactly one commit in clone -> builder tip NIC this cycle (E5, E9)

$ git rev-parse 70fb0492f7f2dd2ac81ef19af1a28f96645a5a99:studies/git14-wave263-landing-1212.md ; git rev-parse HEAD:studies/git14-wave263-landing-1212.md
4ab10e9a971bb66474c7a4d91d0880815646b79a
4ab10e9a971bb66474c7a4d91d0880815646b79a
# PASS-EQUIV squash==HEAD; merge-base --is-ancestor HEAD, origin/main and main all exit 0

$ git cat-file -t e377ebed0533d7a42c1918b1a053e348c1bf07e8
fatal: Not a valid object name e377ebed0533d7a42c1918b1a053e348c1bf07e8
# exit 128: payload READY sha object absent in clone (E5)

$ git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git14-wave263-landing-1212.md
fatal: path 'studies/git14-wave263-landing-1212.md' exists on disk, but not in '068963b12fe7532eb4bdc3562a96d94d7c5e1f6a'
# exit 128: payload READY sha is the freeze HEAD, not a commit containing the study (E5)
```

Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` in 105.78s (exit 0).

## READY

READY: branch `burst/t_2612130622185f65de` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`. Subject landed squash `70fb0492f7f2dd2ac81ef19af1a28f96645a5a99`. Pre-existing `opencode.json` modification is harness config outside this row's brief; not staged — commit by explicit `studies/` path only.
