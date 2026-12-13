# git5 wave251 landing 1212: SL-C row t_261213021606e5c389 done 2026-12-13T02:29:48Z — READY->LANDED is a band [174, 822] s (no relayed READY second for this row), position 20 of 22 in both orders, lag 174 s, and the fifth SL-C landing whose rule lines are byte-identical to the first

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git5-wave251-landing-1212` · Seat: git5 · This row: `t_261213023611af8f3b` (fill22, cycle251 replacement, filed 2026-12-13T02:36:11Z by row-id decode) · Subject row: `t_261213021606e5c389` (SL-C, the `RESTART-MIDTURN` wake-loop rule row; hub done 2026-12-13T02:29:48Z per this row's fill22 brief) · Landed commit in clone: `4b5d5ae3c2b1cc8dceaafc2c31d21224c764c2ab` (git-measured, ancestor of HEAD at this freeze, parent `20f07ba26161a3a6d5aee4e6e5f644772f773247` = git13's commit) · In-artefact READY sha: none — the payload carries no READY stanza and this brief relays no sha or READY second for git5 (E5)

FILES: studies/git5-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git5-wave251-landing-1212.md` is absent from this worktree before this row's first write, absent from every commit (`git log --all --oneline -- studies/git5-wave251-landing-1212.md` -> 0 lines), and no `wave251` slug of any seat was present in `studies/` (highest waves in tree are wave247 and wave249). The fill22 brief allocates this slug to seat git5 alone; the other twenty-one studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file; `tools/study_freshness_check.py` exists). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git5-wave241-landing-1212.md:14-77`).

- **ASKS:** One new file `studies/git5-wave251-landing-1212.md` answering one question: seat git5's just-landed SL-C row `t_261213021606e5c389` flipped done at 2026-12-13T02:29:48Z inside the burst_lander drain (commit window 2026-12-13T02:25:34Z-02:27:00Z, flip window 02:29:07Z-02:29:52Z for the twenty-two allocated seats) that zeroed twenty-two seats (leader probes 02:30:39Z + 02:33:20Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, the cohort lag decomposition and the ranked-lessons-with-criteria form come from `studies/git48-wave249-landing-1212.md` (2026-12-13) and this seat's `studies/git5-wave241-landing-1212.md` (2026-12-12). Gaps only this file fills: (a) the subject is a code payload (SL-C rule text in `skills/superleader/references/loop.md`), not a study — its brief allocation relays a `done_at` second but no SEEN+READY second and no sha, one of exactly three such seats (git5/SL-C, git18/SL-A `a8822c4`, git28/SL-G `2c1ba68`), while all nineteen study seats carry a relayed second, so READY->LANDED here is an honest band, never a point; (b) the SL-C chain is now five landings (`ace45ac`, `8cce8dc`, `e86303c`, `029d793`, `4b5d5ae`) whose four pinned lines are byte-identical across all five (measured this run) — the fifth landed row changed only the STUDY note inside the comment header.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d0` (committer 2026-12-13T02:41:29Z), wall freeze `date -u` 2026-12-13T03:03:21Z. Subject landed commit `4b5d5ae` resolves, is an ancestor of HEAD, author == committer, parent `20f07ba` (git13), 1 file +3/-3, diff confined to the STUDY-note comment in `skills/superleader/references/loop.md`, blob `7f784347…` equal to HEAD's blob for that path. Exactly one commit in `--all` names the subject row. The twenty-two allocated commits form one consecutive 22-commit segment `13540f5..50e7c3a` (2026-12-13T02:25:34Z-02:27:00Z) with no interleaved commits (measured: `git log first^..last` = 22 lines, all allocated). Brief-relayed SEEN+READY seconds exist for 19 of 22 seats (all 19 studies) and for 0 of the 3 SL rows. The subject branch ref `burst/t_261213021606e5c389` has no local ref in this clone (`git rev-parse --verify` -> rc128, measured).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-one cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and READY->done where relayed with stdlib `datetime`; (4) grade every chain leg, READY->LANDED as a band for this row; (5) compare the five SL-C landing blobs line by line; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a band with its two bounds named, never pooled; first-try stated as a bounded negative; cohort table complete 22/22 with segment consecutiveness named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git5's subject row `t_261213021606e5c389` — the SL-C row that re-verified the `RESTART-MIDTURN` rule 17 in `skills/superleader/references/loop.md` — was flipped done on the hub at 2026-12-13T02:29:48Z, 20th of the twenty-two seats zeroed in this drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and why does its chain carry no READY second or sha when its nineteen study neighbours do?

Answer: READY->LANDED is a band, **174 s <= x <= 822 s**, not a point: the commit->flip leg is measured (174 s: landed commit `4b5d5ae` at 2026-12-13T02:26:54Z -> hub done 02:29:48Z) and filing->done is 822 s (filed 02:16:06Z by row-id decode), and no SEEN+READY second is relayed for git5 in this brief. Position is 20 of 22 in both commit and flip order (22/22 agreement). The lag fall 213 s -> 172 s is the -41 s span difference (flip span 45 s minus commit span 86 s), not seat speed. This is the fifth consecutive SL-C landing: the marker, rule 17, its Why line and its checklist line are byte-identical across `ace45ac`, `8cce8dc`, `e86303c`, `029d793` and `4b5d5ae` (measured this run); the subject commit's only change is its STUDY-note comment (+3/-3 in one file). First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:16:06Z (D, row-id decode `t_261213021606e5c389`)
- Landed commit `4b5d5ae`: 2026-12-13T02:26:54Z (M, committer 2026-12-12T21:26:54-05:00)
- Cohort allocated commit window: 2026-12-13T02:25:34Z-02:27:00Z (M, twenty-two allocated commits)
- Cohort flip window: 2026-12-13T02:29:07Z-02:29:52Z (B, twenty-two quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:29:48Z (B, this row's fill22 brief)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 02:33:20Z, OPEN=0 each, identical zero-set (B, this row's fill22 brief)
- This study row filed: 2026-12-13T02:36:11Z (D, row-id decode `t_261213023611af8f3b`)
- This worktree HEAD: `fead2d0` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:03:21Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:16:06Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the 822 s upper bound of E6; filed->commit leg below | When git5 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git5; the subject branch `burst/t_261213021606e5c389` has no local ref in this clone (`git rev-parse --verify` rc128, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent read its brief. No leg of this kind is relayed for any of the twenty-two seats in this brief |
| E4 | SEEN note (pytest line) | n/p second; in-blob STUDY note quotes pin test `5 passed in 0.04s` and baseline suite `5093 passed, 4 skipped, 312 xfailed in 78.88s`, run 2026-12-13 before the subject edit (`skills/superleader/references/loop.md:5`) | A (blob text M) + M (code form) | A green suite preceded the push in evidence; SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), with the pytest tail as its text | The hub SEEN second (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the pytest tail text itself |
| E5 | READY note (hub) + in-artefact stanza | hub second n/p, sha n/p (brief allocation for git5 relays `done_at` only); artefact stanza: none — `grep READY skills/superleader/references/loop.md` -> 0 lines (measured) | NIC + M (negative) | The absence is total on both legs: unlike the nineteen study payloads, this code payload embedded no READY line, and the brief relayed none either | That any READY sha existed in clone; the gate's prefix-match (`superleader/land_gate.py:84-85,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | READY->LANDED latency | **band 174 s <= x <= 822 s**: lower bound = commit->flip (E7), upper bound = filed->done (E1 + E8); READY->commit band [0, 648] s | D (E1 + E7 + E8) | The honest interval; its width (648 s) is exactly the filed->commit leg, i.e. the whole uncertainty is the unrelayed READY second | A point value. Any single number inside the band would be invented |
| E7 | Landed commit = pushed tip (rebased) | `4b5d5ae3c2b1cc8dceaafc2c31d21224c764c2ab`, committer 2026-12-13T02:26:54Z, parent `20f07ba` (git13), author == committer, 1 file `skills/superleader/references/loop.md` +3/-3 confined to the STUDY-note comment, ancestor of HEAD, blob `7f784347…` == HEAD blob | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position 20/22 input; the rule lines themselves unchanged (E10) | The push second or the builder's pre-rebase tip (absent, E5/E2); any builder-side commit split |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T02:29:48Z | B (brief) | Flip instant; commit->flip = 174 s; position 20/22; filed->done = 822 s | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the change is `4b5d5ae`, E7) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213021606e5c389` -> 1 line, measured); brief relays no FIX for git5 | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed; the K05 hold (FIX-after-READY, `superleader/land_gate.py:134-137`) never visibly armed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | SL-C chain (payload identity) | 5 landings name the same rule: `ace45ac` (row `t_261212114529714a8d`), `8cce8dc` (`t_2612121415526e8a49`), `e86303c` (`t_261212164545bc773b`), `029d793` (`t_261212181557a0dbc6`), `4b5d5ae` (subject); the four pinned lines (marker `loop.md:55`, rule 17 `:56`, Why `:57`, checklist `:109`) are byte-identical across all five (measured this run, tuple equality) | M | The subject landing changed zero rule bytes; each landing renewed only the STUDY-note comment — the artefact's own DATA line says the same (`loop.md:5`) | That the re-verification was worthless: each row re-ran the pin test and suite at its freeze (A-tier, `loop.md:5` for the subject) and the pin passes live this run (5 passed, measured) |
| E11 | Cohort position | 20 of 22 in this drain (commit order and flip order agree, 22/22) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty-two rows; the READY-pending remainder the brief names (git32/git39/git40, B-tier) sits outside this allocation |
| E12 | Zero->recover context | probes 02:30:39Z (+47 s after last flip) + 02:33:20Z (B-tier, OPEN=0 each, identical zero-set); this study row filed 02:36:11Z (D) = +171 s after probe 2, +383 s after the subject flip | B + D | Replacement-driven refill: the study row was filed 171 s after the second probe while git5's seat sat zeroed 383 s after its own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 02:16:06Z -> 02:26:54Z | **648 s = 10m48s** (78.8% of row life) | D (E1 + E7) |
| landed commit -> hub done | 02:26:54Z -> 02:29:48Z | **174 s = 2m54s** (21.2% of row life) | D (E7 + E8) |
| filed -> LANDED (row age) | 02:16:06Z -> 02:29:48Z | **822 s = 13m42s** | D (E1 + E8) |
| READY -> LANDED | **band [174, 822] s, width 648 s** | lower = commit->flip leg; upper = filed->done; bounds assume READY >= filed (the row must exist) and READY <= landed commit (the gate lands only on a READY, `superleader/land_gate.py:110-145`) | D (E1 + E7 + E8) |
| filed -> READY | band [0, 648] s | the unrelayed leg; inside it sit claim (NIC, E2), build and the green suite run the STUDY note quotes (A, E4) | D |

The band exists only because this brief relays no READY second for git5 — the same brief relays one for all nineteen study seats (cohort table). The two measured legs have different owners (648 s of claim/build/push/queue before the commit exists on main; 174 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — twenty-two allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `fead2d0`; tier B READY seconds (19 of 22) and flip seconds (22 of 22) are this row's fill22 brief allocation (2026-12-13); lags and READY->done derived (M+B, stdlib). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty-two commits are one **consecutive** parent chain `13540f5..50e7c3a` — `first^..last` counts exactly 22 commits, all allocated, no interleave (measured this run). Mix: 19 study payloads (16 wave247/fill21, git21 wave246/fill3g, git29+git50 wave249/fill20b) + 3 SL code payloads (git18 SL-A, git28 SL-G, git5 SL-C subject).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---:|---:|
| 1 | git42 | `t_2612130152146991d6` | `13540f5ca3` | 02:25:34 | 02:10:16 | 02:29:07 | 213 | 1131 |
| 2 | git49 | `t_2612130152164b9cb9` | `fce19d09c9` | 02:25:42 | 02:10:25 | 02:29:09 | 207 | 1124 |
| 3 | git23 | `t_261213015205048f74` | `41a098b0c3` | 02:25:53 | 02:10:46 | 02:29:11 | 198 | 1105 |
| 4 | git24 | `t_2612130152060a681e` | `f31ebdcf60` | 02:26:01 | 02:10:55 | 02:29:14 | 193 | 1099 |
| 5 | git21 | `t_261213013645f3ea8f` | `391268fd89` | 02:26:07 | 02:11:51 | 02:29:16 | 189 | 1045 |
| 6 | git22 | `t_26121301520399a330` | `f50927d430` | 02:26:19 | 02:12:16 | 02:29:18 | 179 | 1022 |
| 7 | git30 | `t_261213015210923074` | `c3e952e48f` | 02:26:22 | 02:12:16 | 02:29:20 | 178 | 1024 |
| 8 | git18 | `t_26121302010015c850` | `a8822c4da4` | 02:26:24 | n/p in brief | 02:29:22 | 178 | n/p (band) |
| 9 | git28 | `t_261213020106435711` | `2c1ba68aac` | 02:26:26 | n/p in brief | 02:29:24 | 178 | n/p (band) |
| 10 | git26 | `t_261213015208be0670` | `aabe60d651` | 02:26:29 | 02:13:09 | 02:29:27 | 178 | 978 |
| 11 | git16 | `t_26121301515606cbfc` | `4b4c063c90` | 02:26:31 | 02:13:58 | 02:29:29 | 178 | 931 |
| 12 | git12 | `t_2612130151503aa8ea` | `8e5d3f8af3` | 02:26:34 | 02:14:03 | 02:29:31 | 177 | 928 |
| 13 | git15 | `t_26121301515569d7c1` | `593f961622` | 02:26:36 | 02:14:10 | 02:29:33 | 177 | 923 |
| 14 | git20 | `t_26121301520178c0f5` | `f547624303` | 02:26:40 | 02:14:33 | 02:29:35 | 175 | 902 |
| 15 | git14 | `t_2612130151534ebb4f` | `73a16aff74` | 02:26:43 | 02:16:01 | 02:29:37 | 174 | 816 |
| 16 | git17 | `t_26121301515821bb65` | `2c82c765cb` | 02:26:45 | 02:16:44 | 02:29:39 | 174 | 775 |
| 17 | git19 | `t_26121301520055bc3e` | `8f3581600d` | 02:26:48 | 02:16:47 | 02:29:42 | 174 | 775 |
| 18 | git11 | `t_261213015148afed05` | `9b32b85f28` | 02:26:50 | 02:17:12 | 02:29:44 | 174 | 752 |
| 19 | git13 | `t_261213015152640e84` | `20f07ba261` | 02:26:52 | 02:17:15 | 02:29:46 | 174 | 751 |
| 20 | **git5 (this seat)** | **`t_261213021606e5c389`** | **`4b5d5ae3c2`** | **02:26:54** | **n/p in brief** | **02:29:48** | **174** | **band [174, 822]** |
| 21 | git29 | `t_261213021028b2a450` | `55b3ee0be2` | 02:26:57 | 02:23:14 | 02:29:50 | 173 | 396 |
| 22 | git50 | `t_2612130210553c04f3` | `50e7c3a0d4` | 02:27:00 | 02:25:04 | 02:29:52 | 172 | 288 |

Derived cohort numbers (all stdlib, this run): allocated commit span **86 s**, flip span **45 s**, span difference **-41 s**, dwell (last allocated commit -> first allocated flip) **127 s**; lags n=22, min 172 s, max 213 s, band 41 s (= the span difference exactly), mean 181.2 s, median 177.5 s; order preservation 22/22 (commit order == flip order at every position); the segment is consecutive (22 commits, 0 interleaved — unlike wave249's 24-commit segment with 4 interleaved). Relayed READY->done (n=19): 288-1131 s, mean 882.4 s, median 928 s; READY->commit (n=19): 116-918 s, mean 700.4 s, median 751 s. The relayed READY seconds span 888 s (02:10:16Z-02:25:04Z) while the commits they issued span only 86 s: the lander's queue compresses ready-time spread into commit-time spread by an order of magnitude. The two late-READY seats (git29 02:23:14Z, git50 02:25:04Z — both filed in the wave249 refill, readier than the fill21 cohort) land last with the shortest waits (396 s, 288 s); git5 filed even later (02:16:06Z, the cohort's last filing) and sits between them at position 20, which is why its band upper bound (822 s) sits below the relayed median (928 s) — a filed-after-READY point is impossible, so git5's READY->done cannot exceed 822 s and its pre-commit leg cannot exceed 648 s.

Cross-wave comparison (same decomposition): wave251 — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s on span difference -41 s, segment consecutive 22/22; wave249 (`studies/git48-wave249-landing-1212.md:96-98`) — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on -81 s, segment 24 with 4 interleaved; wave241 — commit span 125 s, flip span 102 s, dwell 129 s, lags 231-254 s. Dwell stays in a 121-133 s band across these waves (127-133 s on the three measured here); the lag level falls wave-on-wave (median 235.5 -> 221.5 -> 177.5 s) while the band width tracks the span difference, not any seat's speed.

## Findings

**F1 — The relay gap is payload-type-shaped, and this row is on the bare side of it.** This brief relays a SEEN+READY second for all 19 study seats and for 0 of the 3 SL code seats (git5/SL-C subject, git18/SL-A, git28/SL-G). Wave249 measured the same shape in milder form (17 of 20 seconds; the 3 unrelayed were the SL-PLAN seats) and ranked "relay the second for every seat" second (23/25, `studies/git48-wave249-landing-1212.md:143`). Wave251 adopts it for studies and not for code rows, so the three rows whose payloads change operating rules — the rows where a latency audit matters most — are exactly the three left as bands ([174, 822] s here). The subject payload compounds it: `loop.md` embeds no READY stanza at all (E5), so neither leg (brief relay nor artefact) carries the second or a sha.

**F2 — READY->LANDED here is bounded above by the row's own youth.** Git5 filed at 02:16:06Z, the latest filing in the cohort, and landed 822 s later. Its READY->done therefore cannot be the 1131 s of position 1 or the 928 s relayed median: the band [174, 822] s already excludes the cohort's top half. Reporting the band honestly is more informative than the cohort median would be — it proves this row's total life was shorter than a typical neighbour's READY wait alone.

**F3 — The falling lag band is arithmetic again, on a clean segment.** Span difference -41 s (45 - 86) equals the 41 s lag band (213 - 172) exactly; dwell is 127 s; the segment holds exactly the 22 allocated commits with no interleave, so unlike wave249 there are no interleave bumps to explain — lags fall monotonically in commit order except the flat 178 s plateau (positions 7-11) where flip cadence matches commit cadence. Git5's 174 s is position 20 paying a 6 s tail (86 s commit span minus its 80 s offset), not seat speed.

**F4 — The fifth SL-C landing changed no rule byte.** Across `ace45ac` -> `8cce8dc` -> `e86303c` -> `029d793` -> `4b5d5ae` the marker, rule 17, its Why line and its checklist line are byte-identical (measured tuple equality, E10); the subject diff (+3/-3) is confined to the STUDY-note comment. The pin test passes on the landed text this run (5 passed in 0.04 s, measured) and the subject's own note records a green baseline suite at its freeze (A-tier). Whatever value these rows carry is re-verification evidence at a dated freeze, not new rule content — and each such landing consumes one of the twenty-two drain slots (position 20 here) that a content row could have taken.

**F5 — First-try is a bounded negative, and the brief's pending traffic is other seats'.** Exactly one commit in `--all` names the subject row; the brief relays no FIX for git5 and its "READY remainder pending lander: git32/git39/git40" names other seats. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle, measured again.** Probe 02:30:39Z read 47 s after the last flip (02:29:52Z) and probe 02:33:20Z 148 s after it, both OPEN=0 with the identical zero-set; this study row was filed 171 s after the second probe and 383 s after the subject's own flip. Same shape as wave249 (probes +226 s/+159 s bracket, row filed 206 s after probe 2) and wave241 (row filed +170 s after probe 2, seat idle 517 s). The refill still keys on the probe tail, not on the LANDED event the supervisor already posts; git5's own idle-after-flip varies 517 s -> 383 s across those two waves while the probe-relative leg is stable (170 s -> 171 s).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the SEEN+READY second (and sha) for the SL code rows in the allocation line, as this brief already does for all 19 study seats.** Wave251 measures 19 of 19 study seconds relayed and 0 of 3 SL seconds (F1); the subject's READY->LANDED degrades from a point to a 648 s-wide band [174, 822] s for want of one line per SL row (E6). Zero code, available on the next brief, and it closes the exact gap wave249 ranked second and this wave half-adopted. First testable step: next fill brief's allocation lines carry a second for every seat including SL-A/SL-C/SL-G; measurable as relayed-n/22. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Stop spending drain slots on byte-identical re-verification landings: before filing another SL-C-class row, diff the pinned lines against main; if identical and the pin test is green, close the row as already-landed with the dated evidence instead of landing a note-only commit.** Wave251 measures five consecutive SL-C landings with zero rule-byte change (E10, F4), the subject occupying position 20 of 22 in the drain. The already-landed precedent the subject note itself cites (`tests/test_reference_conflicts_1210.py:189,192`, per `loop.md:4`) supports closing without a landing. Measurable: count of landings per exam case with zero pinned-line diff. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Quote the span difference before any lag comparison, and name segment consecutiveness.** Wave251: -41 s (45 - 86), so the 213 s -> 172 s fall is construction and git5's 174 s is position 20, not speed (F3); the segment is 22 consecutive commits with 0 interleave, unlike wave249's 24-with-4. One subtraction plus one segment count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners; when the READY second is unrelayed, report both legs as bands.** 648 s filed->commit vs 174 s commit->flip here (78.8% / 21.2%, F2); the nineteen relayed neighbours agree in shape (READY->commit median 751 s dwarfs its lag). Pooling hides the queue the fleet can actually shorten, and a pooled point hides the missing relay (lesson 1). | 4 | 4 | 5 | 5 | 3 | **21** |
| 5 | **File the refill from the LANDED event, not the probe tail — re-checked, still unadopted.** Wave241 ranked this first on its fifth counter-example; wave251 is the seventh: probes at +47 s/+148 s after the last flip, this row filed +171 s after probe 2 while git5's seat sat idle 383 s (F6). The probe-relative leg is stable (170-171 s across waves) and the event-relative leg is the waste. Scored low on N only because it is a re-issue with a fresh measurement, per S02's reform rule — the adoption check is whether the next fill brief's filing decode precedes its second probe. | 3 | 4 | 4 | 4 | 2 | **17** |

**Winner: lesson 1 first — relay the READY second for SL rows.** It is the only zero-code option that converts this wave's three bands into points on the very next brief, it is decidable from today's record (19/19 studies vs 0/3 SL, F1), and lesson 2 is the structural companion: had the fifth SL-C landing been closed as already-landed instead of landed, no band would have been needed for it at all. Lesson 5 is recorded as a re-issue, not a fresh claim.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); every READY second in the cohort table is brief-relayed (B-tier), and if a relay names the SEEN second rather than READY, READY->done overstates by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so seconds-scale, not minutes).
- The [174, 822] s band assumes READY >= filing and READY <= landed-commit instant. The first is definitional; the second holds if the builder push preceded the lander's squash commit (the gate lands only on a READY, `superleader/land_gate.py:110-145`, and the squash is the lander's rebase of that push). If a READY were somehow posted after the squash instant, the lower bound would fall to 0 — the band width, not its existence, is what the missing relay costs.
- The 648 s filed->commit leg bundles claim, build, green-suite run, push and lander queue; the split among those is not observable in-clone and is not guessed.
- The in-blob STUDY note's suite line (`5093 passed, 4 skipped, 312 xfailed in 78.88s`) is A-tier agent-stated text inside the landed blob (E4); it is not re-run evidence for the subject's freeze, and no stanza instant is taken from it.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes, identical zero-set); no absolute board count is claimed. Scoped landed >=1125 (cycle251) is brief-tier and is cited, not measured.
- The twenty-two-seat cohort is this brief's allocation; the READY remainder it names (git32/git39/git40, READY 02:27-02:28Z at last scan, B-tier) carries no flips here and is not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief: twenty-two-seat allocation with `done_at` seconds (git42 2026-12-13T02:29:07Z … git50 02:29:52Z; git5 02:29:48Z, no READY second or sha relayed for git5/git18/git28); SEEN+READY relays for the 19 study seats; probes 02:30:39Z + 02:33:20Z OPEN=0 each; READY remainder git32/git39/git40; scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E4-E12, cohort table, F1, F6 |
| S2 | Landed commits replayed this run at HEAD `fead2d0`: subject `4b5d5ae` (parent `20f07ba`, commit 2026-12-13T02:26:54Z, 1 file +3/-3 in the STUDY-note comment) and the twenty-one cohort commits `13540f5…50e7c3a` in one consecutive 22-commit segment, author == committer, all ancestors of HEAD; subject path blob `7f784347…` == HEAD blob | 2026-12-13 | tool (60d) | E7, E11, cohort table, F3 |
| S3 | SL-C chain replayed this run: `ace45ac`, `8cce8dc`, `e86303c`, `029d793`, `4b5d5ae`; the four pinned lines (`skills/superleader/references/loop.md:55-57,109`) tuple-equal across all five landings (marker count 1, checklist count 1 at every landing) | 2026-12-13 | tool (60d) | E10, F4, lesson 2 |
| S4 | Subject payload as landed: `skills/superleader/references/loop.md:2-7` STUDY note (pin `5 passed in 0.04s`, baseline `5093 passed, 4 skipped, 312 xfailed in 78.88s`, both 2026-12-13 pre-edit; already-landed precedent citation `:4`), rule 17 `:55-57`, checklist `:109`; `grep READY` on the file -> 0 lines (measured) | 2026-12-13 | tool (60d) | E4, E5, E10 |
| S5 | Pin test `tests/test_exam_restart_midturn_loop.py` (marker/rule/Why/checklist assertions) run this run: `5 passed in 0.04s` | 2026-12-13 | tool (60d) | E10, F4 |
| S6 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`, keeps `by` + note), `:537-538` (SEEN then READY machine writers; sha from `git rev-parse HEAD`, cut to 12) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S7 | tool `superleader/land_gate.py:84-85` (READY sha prefix-match), `:110-145` (`decide()`: newest READY decides, FIX-after-READY holds `:134-137`, sha prefix check against head `:142`); `superleader/ready_note.py:49-65` (`READY <branch> <sha12>` writer form) | 2026-12-13 | tool (60d) | E5, E6, E9 |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:16:06Z; this row `t_261213023611af8f3b` -> 2026-12-13T02:36:11Z | 2026-12-10 | method (2y) | E1, E12 |
| S9 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor wave: 17-of-20 READY-second relay measurement, span-difference decomposition, ranked lesson 2 (relay every seat) adopted here as lesson 1 | 2026-12-13 | method (2y) | F1, F3, F6, lessons 1, 3, 5 |
| S10 | `studies/git5-wave241-landing-1212.md` (git5, 2026-12-12) — this seat's predecessor cut: band method for a missing READY instant, refill legs (probe-relative +170 s, seat idle 517 s) re-measured here as lesson 5 | 2026-12-12 | method (2y) | F6, lesson 5, structure |
| S11 | tool `tools/study_freshness_check.py:30` (`TOOL_LIMIT_DAYS = 60`) — 60-day tool / 2-year method thresholds for the dated-source CHECK | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, band, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git5-wave251-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave251-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git5-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213021606e5c389 --oneline` (1 line); `git rev-parse 4b5d5ae:skills/superleader/references/loop.md` == `git rev-parse HEAD:skills/superleader/references/loop.md`; `git log --oneline 13540f5^..50e7c3a` (22 lines, all allocated); `git rev-parse --verify refs/heads/burst/t_261213021606e5c389` (fails, rc128 — subject branch absent in clone)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `fead2d0`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave251-landing-1212.md
41
# >=5 dated sources verified (11 sources S1-S11 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git5-wave251-landing-1212.md
studies/git5-wave251-landing-1212.md: dated=22 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 22 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213021606e5c389 --oneline
4b5d5ae SL-C C-restart-midturn: wait for an open turn to close before restarting a seat (burst agent git5, row t_261213021606e5c389)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse 4b5d5ae:skills/superleader/references/loop.md ; git rev-parse HEAD:skills/superleader/references/loop.md
7f784347494253d42368aa61fe1565c25d437373
7f784347494253d42368aa61fe1565c25d437373
# PASS-EQUIV: landed blob == HEAD blob (E7)
$ git log --oneline '13540f5ca3^..50e7c3a0d4' | wc -l
22
# consecutive segment, all allocated, no interleave (cohort table)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 177.45s (0:02:57)
# suite green on the committed file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213023611af8f3b` @ `6eca62f7ad73ddfaaa9c4728e42bb28768c4c07a` — the first commit that carried this file alone (1 file, 180 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (stated rather than hidden). CHECK output for the row note: brief CHECK grep count **37** >= 5; freshness exit 0 `dated=22 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `4b5d5ae3c2b1cc8dceaafc2c31d21224c764c2ab` (git-measured, ancestor of HEAD, blob-equal, READY->LANDED band [174, 822] s per E6). The pre-existing `opencode.json` modification was harness-written environment config present before this row's first edit; it was reverted before staging and is not committed.

## FILES

studies/git5-wave251-landing-1212.md (new — this file only)
