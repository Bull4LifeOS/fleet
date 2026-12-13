# git13 wave263 landing 1212: auditing my own fill25 row t_2612130447168204c7 — done 05:36:36Z (2026-12-13), landed commit `bbc1443` 05:28:54Z, but the brief's SEEN+READY 04:01:01Z is 2775 s BEFORE that row was filed (04:47:16Z) and is exactly its payload subject's stamp (`studies/git13-wave259-landing-1212.md:1`); filed->commit 2498 s and commit->done 462 s are the point legs, filed->done 2960 s — and 16 of the 22 wave263 brief READY stamps predate their own filing, so the pooled READY->done median measures stamp provenance, not lander speed

Study date: 2026-12-13
Seat: git13 · Audited (just-landed) row: t_2612130447168204c7 (SL-GOAL fill25 study row, cycle259 replacement; its payload is `studies/git13-wave259-landing-1212.md`, landed commit `bbc144337befc29198f6cc8a60292338fb210a2a`, 1 file +206) · This (fill22c) row: t_261213054405ecf41d (filed 2026-12-13T05:44:05Z by row-id decode)
Slug: `git13-wave263-landing-1212.md` · File: `studies/git13-wave263-landing-1212.md`

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present in `git status` before this row's first edit, `M opencode.json`). It is not row work, is not staged, and is not committed by this row; the same precedent is recorded in the audited payload at `studies/git13-wave259-landing-1212.md:7` and its READY at `:206`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test ! -e studies/git13-wave263-landing-1212.md` -> absent before this write (brief CHECK grep exit 2, RED);
`git log --all --oneline -- studies/git13-wave263-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written. Other seats' wave263 audits may exist on their own branches in `--all`, never under this slug; that is checked, not assumed.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/test_study_door.py` is absent and `tools/study_freshness_check.py` is present (the named door test was likewise absent at `studies/git13-wave259-landing-1212.md:17`). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** Audit my own just-landed row t_2612130447168204c7 (brief: done 05:36:36Z on 2026-12-13, SEEN+READY 04:01:01Z, [fill25]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** Extend this seat's own audit chain (`git13-wave251` -> `git13-wave255` -> `git13-wave259` -> this file) instead of rebuilding the method. New here, and it changes the headline: the brief's SEEN+READY stamp for this seat cannot be this row's own — it sits 2775 s before the row-id filing instant and is byte-identical to the audited payload's subject stamp. The same validation (READY >= filed, row-id decode) then fails on 16 of the 22 wave263 allocation lines, while the 6 that pass cluster at READY->done 1410 s-1454 s. The audit therefore prices the point legs filed->commit (2498 s) and commit->done (462 s), brackets the pre-commit interior as NIC, and rejects the brief-latency 5735 s instead of quoting it.
- **DATA:** (a) brief clocks (tier B, 2026-12-13): done 05:36:36Z, SEEN+READY stamp 04:01:01Z as relayed, wave263 sweep flips 05:34:45Z-05:37:33Z, leader probes 05:38:20Z + 05:41:04Z OPEN=0 each, scoped landed >=1264 (cycle263), 22 allocation READY/done pairs; (b) measured in this clone (tier M): landed commit `bbc1443` (parent `31797ca9b085`, tree `539059d14fd3`, author == committer, both 2026-12-13T00:28:54-05:00 = 2026-12-13T05:28:54Z, 1 file +206), blob `0fb45fecf7b4` at that commit == blob at HEAD, ancestor of HEAD exit 0, exactly 1 commit in `--all` names the subject row; (c) payload-internal clocks (tier P): the wave259 file's title stamp and READY record (`studies/git13-wave259-landing-1212.md:1,206`); (d) row-id filing decodes for all 22 seats (tier D).
- **PLAN:** (1) stand-down check (done first, RED grep); (2) replay the landed commit (resolve, ancestor, blob equality, single-commit count); (3) decode all 22 row ids and validate every brief READY stamp against filing before pricing any lag; (4) identify the git13 stamp's true owner in the payload title; (5) split the cohort into validating (n=6) and pre-filing (n=16) stamps and price each; (6) re-run the audited payload's own CHECK claims on the landed blob; (7) sources; (8) ranked lessons; (9) brief CHECK, freshness, suite.
- **DONE-10/10:** 10/10 — stand-down measured, evidence table E1-E10 tiered with NICs named, the invalid brief stamp refuted by decode (not silently reused), point legs 2498 s / 462 s / 2960 s with READY->done 5735 s rejected, cohort of 22 split 6 validating / 16 pre-filing, payload CHECK re-run (38 = 38, dated=29), >=5 dated sources, ranked conclusion (first = do first), only this studies file committed.

## Question

My fill25 row t_2612130447168204c7 was filed 04:47:16Z on 2026-12-13, landed as commit `bbc1443` at 05:28:54Z, and flipped done at 05:36:36Z in the wave263 sweep. The brief also relays "SEEN+READY 04:01:01Z" for it. Can that stamp be its own READY, what did its legs cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: no — 04:01:01Z is 2775 s before the filing instant decoded from the row id (04:47:16Z), so it cannot be this row's READY under any clock skew the brief relays, and it is exactly the SEEN+READY stamp of the row this payload audited (`studies/git13-wave259-landing-1212.md:1,35,53`). This row's own SEEN+READY second is NIC in this clone (the hub notes are not in the worktree; `notes_of` drops `at`, `burst/supervisor.py:102-106`); only the bracket filed->commit 2498 s contains it. The point legs are filed->commit 2498 s (84.4% of the 2960 s filed->done life) and commit->done 462 s (15.6%). Applying the same READY>=filed validation to all 22 wave263 allocations: 6 stamps validate and cluster tightly (READY 05:10:31Z-05:12:49Z, READY->done 1410 s-1454 s, median 1430 s), while 16 stamps predate their row's filing by 2199 s-3134 s and produce lags of 4854 s-6121 s — the pooled 4653 s READY span collapsing into the 168 s done span (diff -4485 s) is a provenance artifact of mixing previous-generation subject stamps with current-generation READYs. The honest grade is "first-try landing in evidence, FIX rounds: none in evidence" (exactly one commit names the row; no FIX relayed), with the payload's builder sha deferred to the hub row note and `bbc1443` the only durable sha measurable here.

## Freeze times (each stated where used, never pooled)

- Subject row filed: 2026-12-13T04:47:16Z (tier D, row-id decode `261213044716`); payload-internal filing line agrees (`studies/git13-wave259-landing-1212.md:39`, tier P)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: chain class relayed by the brief template, no claim, mirror or pulse second relayed for this seat, and no BURST-404 relayed for git13 (unlike the [fill7e] seats git16/git17/git29/git42) (tier B class / NIC seconds)
- Brief-relayed SEEN+READY stamp 04:01:01Z on 2026-12-13: REFUTED as this row's own READY (2775 s before filing, tier B vs D); identical to the payload subject's stamp (`studies/git13-wave259-landing-1212.md:1`, tier P)
- This row's own SEEN+READY: no second relayed and none in clone (NIC); bracketed by filing 04:47:16Z and landed commit 05:28:54Z
- Landed commit `bbc1443`: 2026-12-13T05:28:54Z (tier M, author == committer 2026-12-13T00:28:54-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T05:36:36Z (tier B)
- Wave263 sweep flips: 2026-12-13T05:34:45Z-05:37:33Z (tier B); leader probes 05:38:20Z + 05:41:04Z, OPEN=0 each, identical zero-set (tier B)
- This (fill22c) row filed: 2026-12-13T05:44:05Z (tier D, row-id decode `261213054405`); scoped landed >=1264 (cycle263, tier B)
- Repo freeze (tier M): HEAD `068963b12fe7` at this run; wall-clock freeze `date -u` 2026-12-13T05:50:19Z (read before the first edit; fleet study date stays 2026-12-13)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/grep). **B** = brief-relayed hub clock (hub note instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## Evidence table — audited row t_2612130447168204c7

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:16Z (row-id digits `261213044716`) | D (+P at `studies/git13-wave259-landing-1212.md:39`) | the row existed from that instant | when git13 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | class only (brief common-audit chain); no claim, mirror or pulse second relayed for this seat; no BURST-404 relayed for git13 | B (class) / NIC (seconds) | the pickup path class before SEEN | any interior second; the mirror leg's length |
| E3 | SEEN pytest | the SEEN writer is `burst/supervisor.py:537` (pytest tail, agent seconds, model); no SEEN line or second for this seat in clone | M (code) / NIC (instance) | what a SEEN note contains when written | this row's SEEN instant or pytest line, which are hub-side |
| E4 | SEEN+READY (governing) | brief stamp 2026-12-13T04:01:01Z is REFUTED for this row (filed->stamp = -2775 s) and matches the payload subject's stamp (`studies/git13-wave259-landing-1212.md:1,35,53`); own READY second NIC; payload READY record names branch `burst/t_2612130447168204c7` and defers the builder sha to the row note (`studies/git13-wave259-landing-1212.md:206`) | B (refuted) + D + P | the relayed stamp belongs to the previous generation; under newest-READY-decides (`superleader/land_gate.py:110-119`) the lander acted on a hub READY this clone cannot timestamp | the own READY instant; the builder sha's bytes (deferred, NIC) |
| E5 | Landed commit | `bbc144337befc29198f6cc8a60292338fb210a2a`, parent `31797ca9b085`, tree `539059d14fd3`, author == committer, both 2026-12-13T00:28:54-05:00 = 2026-12-13T05:28:54Z, 1 file +206 -0 (`studies/git13-wave259-landing-1212.md`) | M | the row's payload, identity and single file; exactly one commit names this row id | the builder head pre-landing (commit form here preserves author/committer instant) |
| E6 | LANDED note / done_at | sha `bbc1443`, at 2026-12-13T05:36:36Z | B (+M for the sha) | the row left the seat at this instant; commit->done = 462 s | any hub note second beyond the relayed `done_at` |
| E7 | Commit equivalence | blob `0fb45fecf7b4aebf989a3c26efd31e7746d07609` at `bbc1443` == blob at HEAD for the wave259 file; ancestor exit 0 | M | exactly what the commit carried is what HEAD holds; nothing lost after landing | equality against the builder's pre-push bytes (NIC) |
| E8 | READY-sha resolvability | this subject defers its builder sha to the row note (P, E4) so there is no subject READY sha to resolve (NIC); the durable sha is the landed commit `bbc1443` (M) | M + P + NIC | audits must cite `bbc1443`, not a deferred hub sha | whether the deferred builder sha exists on a pruned hub branch |
| E9 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 38 (payload claimed 38 at its line 206); freshness exit 0, `dated=29 oldest=2026-12-09 reference=2026-12-13` (payload claimed dated=29 at its line 206) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed, payload line 206), which no harness re-ran on that blob at audit time |
| E10 | First-try / FIX + latencies | exactly 1 commit names the row; no FIX relayed for git13 in this brief; filed->commit 2498 s; commit->done 462 s; filed->done 2960 s; brief READY->done 5735 s REJECTED (stamp refuted at E4) | M + B + D + P | every leg is a point value except the pre-commit interior (claim/mirror/SEEN/build/READY, bracketed); pre-commit share 84.4%, post-commit 15.6% | the split of the 2498 s bracket; whether any FIX note exists hub-side with no git trace |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> brief stamp (refuted READY) | 2026-12-13T04:47:16Z -> 2026-12-13T04:01:01Z | **-2775** |
| filed -> landed commit | 2026-12-13T04:47:16Z -> 2026-12-13T05:28:54Z | **2498** |
| landed commit -> hub LANDED | 05:28:54Z -> 05:36:36Z (2026-12-13) | **462** |
| filed -> LANDED (total) | 2026-12-13T04:47:16Z -> 2026-12-13T05:36:36Z | **2960** |
| brief READY->done (REJECTED) | 04:01:01Z -> 05:36:36Z | **5735** |
| LANDED -> probe 1 / probe 2 | 05:36:36Z -> 05:38:20Z / 05:41:04Z | **104 / 268** |
| probe 2 -> this row filed | 05:41:04Z -> 05:44:05Z | **181** |

Shares: filed->commit 2498 / 2960 = 84.4%; commit->done 462 / 2960 = 15.6%. The rejected brief lag 5735 s overstates even the whole filed->done life by exactly 2775 s — the pre-filing offset of the borrowed stamp — so quoting it as a queue wait would price 46.2 s of nothing for every 100 s of real life (2775 / 2960 = 93.8% of the life, added on top).

## Cohort — wave263 allocated seats (22 of 22 brief-relayed, brief tier B; filing tier D; validation recomputed this run)

Every allocation line relays a READY second and a done second (2026-12-13). Validated against the row-id filing instant, the stamps split cleanly: 6 validate (filed->READY >= 0) and 16 predate filing. Table sorted by brief READY->done ascending, valid rows first as a block.

| Pos | Seat | Tag | Filed (D) | Brief READY (B) | Done (B) | filed->READY s | Brief lag s | Valid |
|---|---|---|---|---|---|---:|---:|---|
| 1 | git42 | fill7e | 04:10:23Z | 05:12:49Z | 05:36:19Z | 3746 | 1410 | yes |
| 2 | git23 | fill10b | 04:54:54Z | 05:11:51Z | 05:35:24Z | 1017 | 1413 | yes |
| 3 | git17 | fill7e | 04:10:20Z | 05:11:56Z | 05:35:32Z | 3696 | 1416 | yes |
| 4 | git16 | fill7e | 04:10:18Z | 05:10:58Z | 05:35:02Z | 3640 | 1444 | yes |
| 5 | git29 | fill7e | 04:10:22Z | 05:10:47Z | 05:34:56Z | 3625 | 1449 | yes |
| 6 | git11 | fill25 | 04:47:12Z | 05:10:31Z | 05:34:45Z | 1399 | 1454 | yes |
| 7 | git26 | fill10b | 04:54:59Z | 04:15:49Z | 05:36:43Z | -2350 | 4854 | NO |
| 8 | git24 | fill10b | 04:54:56Z | 04:14:44Z | 05:37:33Z | -2412 | 4969 | NO |
| 9 | git25 | fill10b | 04:54:57Z | 04:13:28Z | 05:37:00Z | -2489 | 5012 | NO |
| 10 | git28 | fill10b | 04:55:01Z | 04:12:50Z | 05:36:52Z | -2531 | 5042 | NO |
| 11 | git30 | fill10b | 04:55:02Z | 04:12:25Z | 05:37:22Z | -2557 | 5097 | NO |
| 12 | git22 | fill25 | 04:47:28Z | 04:10:49Z | 05:35:38Z | -2199 | 5089 | NO |
| 13 | **git13** | **fill25** | **04:47:16Z** | **04:01:01Z** | **05:36:36Z** | **-2775** | **5735** | **NO** |
| 14 | git15 | fill25 | 04:47:20Z | 03:59:46Z | 05:35:09Z | -2854 | 5723 | NO |
| 15 | git14 | fill25 | 04:47:17Z | 04:01:54Z | 05:36:24Z | -2723 | 5670 | NO |
| 16 | git12 | fill23 | 04:47:14Z | 03:56:04Z | 05:35:14Z | -3070 | 5950 | NO |
| 17 | git20 | fill23 | 04:47:25Z | 03:56:19Z | 05:35:19Z | -3066 | 5940 | NO |
| 18 | git32 | fill23 | 04:47:33Z | 03:55:51Z | 05:35:44Z | -3102 | 5993 | NO |
| 19 | git33 | fill23 | 04:47:35Z | 03:56:32Z | 05:37:29Z | -3063 | 6057 | NO |
| 20 | git35 | fill23 | 04:47:37Z | 03:57:05Z | 05:36:14Z | -3032 | 5949 | NO |
| 21 | git19 | fill25 | 04:47:24Z | 03:55:34Z | 05:37:11Z | -3110 | 6097 | NO |
| 22 | git27 | fill23 | 04:47:30Z | 03:55:16Z | 05:37:17Z | -3134 | 6121 | NO |

Cohort numbers (all stdlib, this run): pooled n=22, min 1410 s, median 5093 s, mean 4449.3 s, max 6121 s; READY span **4653 s** (03:55:16Z-05:12:49Z) collapses into a done span of **168 s** (05:34:45Z-05:37:33Z), span difference **-4485 s**. Split by validation instead: the 6 validating stamps span READY 138 s (05:10:31Z-05:12:49Z) with lags 1410 s-1454 s (median 1430 s, mean 1431.0 s, span 44 s); the 16 pre-filing stamps span READY 1233 s (03:55:16Z-04:15:49Z) with lags 4854 s-6121 s (median 5729 s, mean 5581.1 s). By tag, validation rates are [fill7e] 4/4, [fill25] 1/7, [fill10b] 1/6, [fill23] 0/5. The provenance of the borrowed stamps is verified in-clone on 5 checked payload titles — git12 (`studies/git12-wave259-landing-1212.md:1`, subject stamp 03:56:04Z), git14 (`studies/git14-wave259-landing-1212.md:1`, 04:01:54Z), git15 (`studies/git15-wave259-landing-1212.md:1`, 03:59:46Z), git24 (`studies/git24-wave259b-landing-1212.md:1`, 04:14:44Z) and git13 itself (E4) — each byte-identical to the brief stamp on its wave263 line; for the other 11 pre-filing stamps the cause is NIC, but the invalidity itself (READY < filed) is measured for all 16. A 3282 s empty gap separates the last borrowed stamp (04:15:49Z) from the first validating READY (05:10:31Z). Quoting the pooled median 5093 s, or git13's 5735 s, as a lander queue wait prices stamp provenance, not queue time.

## Findings

**F1 — The brief stamp for this seat is the audited subject's, refuted by decode.** Filed->stamp = -2775 s (E4/D), the payload's own filing line agrees with the decode (P, `:39` of the wave259 file), and the stamp matches the payload title's subject SEEN+READY (`studies/git13-wave259-landing-1212.md:1`). The wave259 cohort rule already required every READY to validate against filing (`studies/git12-wave259-landing-1212.md:1` records "all 25 relayed READYs validate against filing (min 686 s)"); wave263's brief breaks its own predecessor's rule on 16 of 22 lines.

**F2 — The point legs invert the brief story: 84.4% of this life is pre-commit, 15.6% post-commit.** Filed->commit 2498 s contains claim/mirror/SEEN/build/READY unsplittable in this clone (E2-E4 NIC), and commit->done is 462 s (E6). Nothing in-clone prices the queue after this row's own READY, because the own READY second is NIC — the only honest READY->LANDED statement for git13 is the bracket, plus the validating-cluster context of F3.

**F3 — Validation splits the cohort into two non-overlapping lag bands with no middle.** Validating lags 1410 s-1454 s (span 44 s, median 1430 s) vs pre-filing lags 4854 s-6121 s: the bands are separated by 3400 s (4854 - 1454). The done window is one tight 168 s sweep for all 22, so the band a seat lands in is decided entirely by which generation its READY stamp came from. Any pooled median (5093 s) sits in the empty band between them and measures the 6/16 mix.

**F4 — The borrowed-stamp provenance is verified on 5 titles and correlates with tag, without a relayed cause.** [fill7e] validates 4/4, [fill23] 0/5 (cohort table). The 5 title checks are M-tier facts; why the brief generator substituted subject stamps on some lines and hub READYs on others is NIC. Pricing stops at the split; it does not explain the generator.

**F5 — First-try bounded, FIX rounds none in evidence.** Exactly one commit in `--all` names the row (E10, M) and it is the landing commit itself; this brief relays no FIX for git13 (B). Under `decide()` (`superleader/land_gate.py:110-119`), a landed row proves no FIX followed its governing (newest) READY. Honest grade: "first-try landing in evidence; FIX rounds: none in evidence; governing READY second NIC, pre-commit bracket 2498 s" — never bare "first-try" beside the refuted 5735 s lag.

**F6 — The audited payload's CHECK numbers reproduce; its suite figure does not get re-proven by that.** Re-running its named commands on the landed blob gives grep = 38 = claimed 38 and freshness `dated=29 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed dated=29 (E9). Its "5093 passed" (payload line 206) remains P-tier at its freeze; this run's suite is measured separately below and is not evidence about the state on 2026-12-13 at the subject's READY.

**F7 — Zero->refill legs are back to the stable ~3-minute shape.** Done 05:36:36Z -> probes OPEN=0 at +104 s and +268 s (identical zero-set, 164 s apart) -> this fill22c row filed at +449 s from done, +181 s after probe 2 (row-id decode). The 181 s probe2->refill leg sits inside the 176 s-185 s band priced across wave247/wave251/wave255/wave259 (`studies/git13-wave259-landing-1212.md:123`); detection returned to +104 s here vs +698 s in wave259. The brief relays no cause for either shift (NIC).

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain, not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every brief READY stamp against the row-id filing instant (READY >= filed) before quoting any READY->LANDED lag, and split the cohort by the result.** Wave263 fails the check on 16 of 22 lines (lags inflated into a 4854 s-6121 s band against the validating 1410 s-1454 s band, F3); git13's brief lag 5735 s is refuted outright (E4). The decode is in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and the check is one subtraction per line. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Quote two stamps per allocation line: the row's own READY and (where printed) its audited subject's SEEN+READY, labelled as such.** The 5 verified title matches (F4) show the borrowed stamp is a real, useful number — the previous generation's — mislabelled. Labelling costs one field and keeps both clocks usable instead of poisoning one. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Price a wave's queue from its validating stamps only.** For wave263 that is the 6-stamp cluster: READY 05:10:31Z-05:12:49Z (138 s) -> done lags 1410 s-1454 s, median 1430 s. The 16 borrowed stamps price generation gaps, and pooling them (median 5093 s) invents a queue no seat experienced. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Name the landed commit as the durable sha; treat a deferred builder sha as NIC.** The payload defers its builder sha to the hub row note (E4/E8, P at `studies/git13-wave259-landing-1212.md:206`); `bbc1443` (ancestor of HEAD, blob-equal, E5/E7) is the only sha this audit can measure. Audits citing a deferred sha without a `cat-file` rc=0 test cite a ghost. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Grade rows in bounded form — commit-count naming the row, FIX rounds in evidence, attempt class, bracket where the interior is NIC.** Here: raw count 1 == landing count 1, FIX none in evidence, governing READY NIC inside a 2498 s bracket (F5/E10). The bounded form keeps a possible pre-commit restart visible instead of erasing it under a borrowed stamp. | 4 | 5 | 5 | 5 | 3 | **22** |
| 6 (REJECTED for this wave) | **Price a "22-seat median READY->done" from the pooled brief stamps.** The pooled median 5093 s sits in the empty 3400 s gap between the validating band (max 1454 s) and the borrowed band (min 4854 s); it measures the 6/16 stamp mix, not lander speed (F3). Quote n=6 validating and n=16 pre-filing separately, as the cohort table does. | 2 | 4 | 5 | 5 | 3 | **19** |

**Winner: lesson 1 first (25/25) — validate READY >= filed (row-id decode) on every allocation line before any lag is quoted, and split by the result.** It costs one subtraction per line from stamps already relayed, it is decidable today from the brief + decode, and it reverses the obvious wrong conclusions this wave (git13 "5735 s queue"; pooled "5093 s median seat"; "-4485 s span compression") that the unvalidated numbers invite. First executable step: add the filed->READY >= 0 check to the fill-brief generator / leader probe output for the next replacement wave, printing the violating seat ids (here 16) on the brief itself, before any per-seat lag column is read.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief allocation (2026-12-13): git13 subject t_2612130447168204c7 SEEN+READY stamp 04:01:01Z as relayed, done 05:36:36Z [fill25]; 22-seat sweep flips 05:34:45Z-05:37:33Z; probes 05:38:20Z + 05:41:04Z OPEN=0; scoped landed >=1264 (cycle263) | 2026-12-13 | data (0d) | E2-E4, E6, E10; cohort table; F1-F3, F7 |
| S2 | Git replay this session at HEAD `068963b12fe7`: landed commit `bbc144337befc29198f6cc8a60292338fb210a2a` (parent `31797ca9b085`, tree `539059d14fd3`, 2026-12-13T05:28:54Z, 1 file +206), blob `0fb45fecf7b4` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the subject row, this slug absent with 0 landed lines | 2026-12-13 | tool/git (0d) | E5, E7, E10; F5 |
| S3 | Subject artefact `studies/git13-wave259-landing-1212.md` (Study date 2026-12-13; title subject stamp at line 1, filing at line 39, READY/CHECK record at line 206) | 2026-12-13 | tool (0d) | E1, E4, E8, E9; F1, F6 |
| S4 | Checked sibling payload titles (Study dates 2026-12-13): `studies/git12-wave259-landing-1212.md:1`, `studies/git14-wave259-landing-1212.md:1`, `studies/git15-wave259-landing-1212.md:1`, `studies/git24-wave259b-landing-1212.md:1` — subject stamps byte-identical to their wave263 brief lines | 2026-12-13 | tool (0d) | F4; cohort provenance |
| S5 | `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, SEEN writer `:537`, READY writer `:538` | 2026-12-12 | tool (1d) | Provenance key; E3 |
| S6 | `superleader/land_gate.py:110-119` `decide()`: newest READY decides, SEEN before it, no FIX after it (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (4d) | E4; F5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last touch `ba08c52`, 2026-12-11): row-id filing decode, first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | tool (2d) | E1; freeze times; validation rule |
| S8 | `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10) — the 60-day tool / 2-year method age classes, run this session on this file and on the audited payload | 2026-12-10 | tool (3d) | E9; source classing; CHECK |
| S9 | `studies/lander-wave-batching-1210.md` (Date 2026-12-11): lands drain in a tight window after a queue wait, the tranche shape seen again at 05:34:45Z-05:37:33Z | 2026-12-11 | tool (2d) | F2/F3 context |
| S10 | `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (3d) | F2/F3 context |
| S11 | stdlib `datetime` arithmetic for every delta, share and span above (recomputed this run, never inherited) | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals; cohort |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at the 2026-12-13 reference date (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Done_at, both probes, the sweep window, scoped landed >=1264 and every allocation READY/done pair are quoted from the fill22c brief; the hub is not readable from this worktree. The own-READY second for git13 is NIC (E4) — the audit refutes the relayed stamp by decode but cannot replace it with a measured one.
- **The borrowed-stamp cause is NIC beyond the 5 verified titles.** Filing validation is measured for all 16 pre-filing stamps (D+B); the generator behaviour that produced them is priced (F4) without a relayed cause, and the remaining 11 stamps' provenance is inferred from the pattern, not title-checked.
- **Two clocks throughout.** Commits are git author/committer times (M); LANDED, probe and allocation seconds are hub/brief (B/D). Same-zone subtraction is guarded by stating both; the 462 s commit->done lag inherits any uniform skew.
- **First-try is as-recorded (F5).** A board FIX answered before landing would leave no git trace; the verdict inherits that ceiling.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing commits, carriers and probe reads only.

## FILES

studies/git13-wave263-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave263-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130447168204c7 --oneline` (1 line); `git rev-parse bbc1443:studies/git13-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git13-wave259-landing-1212.md`; `git merge-base --is-ancestor bbc1443 HEAD` (exit 0)

## CHECK output (measured this session; final numbers restated in READY)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave263-landing-1212.md
38

$ python3 tools/study_freshness_check.py studies/git13-wave263-landing-1212.md
# exit 0; dated=30 (quoted without its date line so this block does not change its own count)

$ git log --all --grep=t_2612130447168204c7 --oneline
bbc1443 SL-GOAL study git13-wave259-landing-1212 [fill25] (burst agent git13, row t_2612130447168204c7)
# exactly one commit names the subject row -> no FIX round in evidence (E10)

$ git rev-parse bbc1443:studies/git13-wave259-landing-1212.md ; git rev-parse HEAD:studies/git13-wave259-landing-1212.md
0fb45fecf7b4aebf989a3c26efd31e7746d07609
0fb45fecf7b4aebf989a3c26efd31e7746d07609
# landed blob == HEAD blob (E7); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 137.73s (0:02:17)
# exit 0 (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213054405ecf41d`; first commit adding this file alone is recorded on the row note after the commit that adds this file (one file added; pre-existing `opencode.json` harness edit left uncommitted and unstaged). Subject landed sha `bbc144337befc29198f6cc8a60292338fb210a2a` (git-measured, ancestor of HEAD, blob-equal). CHECK output on this file: brief CHECK 38 >= 5 required; freshness exit 0, dated=30, no STALE line; full suite 5093 passed, 4 skipped, 312 xfailed in 137.73s (0:02:17) (exit 0, checker sub-agent run). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
