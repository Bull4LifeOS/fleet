# git5 wave266 landing 1212: SL-F row t_261213040150d53dc1 done 2026-12-13T06:07:07Z — READY->LANDED is a band [229, 7517] s (no relayed READY second for either SL seat), position 19 of 20 in both orders, lag 229 s, third consecutive byte-identical SL-F landing

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git5-wave266-landing-1212` · Seat: git5 · This row: `t_261213061402d0fac8` (fill20c, cycle266 replacement, filed 2026-12-13T06:14:02Z by row-id decode) · Subject row: `t_261213040150d53dc1` (SL-F, the C13 one-goal-one-source row in `skills/superleader/references/memory-playbook.md`; hub done 2026-12-13T06:07:07Z per this row's fill20c brief, no SEEN+READY second or sha relayed for git5 in that brief) · Landed commit in clone: `313392d92bcca5712e86117374d639a6c33ca0cf` (git-measured, ancestor of HEAD at this freeze, parent `4eae1c1191499954c08936b26b9fb938e4e7822e` = git1 SL-A) · In-artefact READY sha: none — `grep READY` on the subject payload returns 0 lines (measured this run), and this brief relays no sha for git5.

FILES: studies/git5-wave266-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git5-wave266-landing-1212.md` is absent from this worktree before this row's first write, absent from every commit (`git log --all --oneline -- studies/git5-wave266-landing-1212.md` -> 0 lines, measured), and no `wave266` slug of any seat was present in `studies/` (highest wave in tree is wave263). The fill20c brief allocates this slug to seat git5 alone; the other nineteen studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief, is restored before staging, and is never committed (the same handling this seat recorded at `studies/git5-wave251-landing-1212.md:10,196`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `tools/` carries only `study_freshness_check.py`), the same absence this seat recorded at `studies/git5-wave251-landing-1212.md:14`. The note is therefore written in-file ahead of the body, followed by the brief CHECK, the freshness tool, and the full suite.

- **ASKS:** One new file `studies/git5-wave266-landing-1212.md` answering one question: seat git5's just-landed SL-F row `t_261213040150d53dc1` flipped done at 2026-12-13T06:07:07Z inside the burst_lander sweep (allocated flips 06:05:43Z-06:07:10Z, this row's fill20c brief) that zeroed twenty seats (leader probes 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tier/band/cohort form comes from this seat's `studies/git5-wave251-landing-1212.md` (2026-12-12) and the validation-first discipline from `studies/git10-wave255-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) the subject is the third consecutive SL-F landing whose four pinned lines are byte-identical to the first of the three (`a7946bc`, `8bd6226`, `313392d` — measured this run), so the subject diff is STUDY-note-only again; (b) this brief relays a SET of seconds for 18 of 20 seats, but two fail validation against in-clone clocks (git10's READY precedes its own filing by 1887 s; git18's READY sits 90 s after its landed commit), which no prior seat file has had to exclude twice in one wave; (c) both SL seats (git5 SL-F, git4 SL-E) again carry no relayed second, so the wave's lesson-1 gap from wave251 persists in smaller count.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z). Subject landed commit `313392d` resolves, is an ancestor of HEAD, author == committer, parent `4eae1c1` (git1), 1 file +2/-2 confined to the STUDY-note comment in `skills/superleader/references/memory-playbook.md`, blob `e9e4e881…` equal to HEAD's blob for that path. Exactly one commit in `--all` names the subject row. The twenty allocated commits sit in one 25-commit parent segment (first parent `068963b`..last `4ffc79b`) with 5 interleaved non-allocated commits (git3 SL-PLAN `dfc4921`, git6 SL-G `9b0cc3c`, git8 SL-PLAN `fd90348`, git7 wave256 study `d26c842`, git1 SL-A `4eae1c1` — all measured). Relayed SEEN+READY seconds exist for 18 of 20 seats; the 2 unrelayed are the 2 SL seats (git5, git4). Pin test `tests/audit/test_memory_playbook_c13.py` run this run: 5 passed.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the nineteen cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filings from row ids and validate every relayed READY against filing and landed commit before any READY statistic; (4) grade every chain leg, READY->LANDED as a band for this row; (5) compare the three newest SL-F landing blobs line by line; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness, the pin test and the full suite to the checker sub-agent; (8) commit only this file (first commit carrying it alone, then a READY-record commit naming that sha).
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a band with named bounds, never pooled; invalid relayed READYs excluded by name with the smaller denominator carried; first-try stated as a bounded negative; cohort table complete 20/20 with segment interleaves named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (harness `opencode.json` restored, not staged); full suite green with its last line recorded.

## Question

Seat git5's subject row `t_261213040150d53dc1` — the SL-F row that re-verified rule 14 (one goal, one source) in `skills/superleader/references/memory-playbook.md` — was flipped done on the hub at 2026-12-13T06:07:07Z, 19th of the twenty seats zeroed in this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and which of the brief's relayed READY seconds can a reader trust?

Answer: READY->LANDED is a band, **229 s <= x <= 7517 s**, not a point: the commit->flip leg is measured (229 s: landed commit `313392d` at 2026-12-13T06:03:18Z -> hub done 06:07:07Z) and filing->done is 7517 s (filed 04:01:50Z by row-id decode), and no SEEN+READY second is relayed for git5 in this brief. Position is 19 of 20 in both commit and flip order (20/20 agreement). The lag fall 525 s -> 225 s is the -300 s span difference (flip span 87 s minus commit span 387 s), not seat speed. Of the 18 relayed READY seconds, exactly 16 validate (filed <= READY <= landed commit); git10's precedes its filing by 1887 s (it is that seat's prior row's second, re-used) and git18's follows its commit by 90 s. This is the third consecutive SL-F landing whose marker, rule 14, Why line and checklist line are byte-identical (`a7946bc`, `8bd6226`, `313392d`); the subject commit's only change is its STUDY-note comment (+2/-2 in one file). First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:01:50Z (D, row-id decode `t_261213040150d53dc1`)
- Landed commit `313392d`: 2026-12-13T06:03:18Z (M, committer 2026-12-13T01:03:18-05:00)
- Cohort allocated commit window: 2026-12-13T05:56:58Z-06:03:25Z (M, twenty allocated commits)
- Cohort segment: first parent `068963b` .. last allocated `4ffc79b`, 25 commits = 20 allocated + 5 interleaved (M)
- Cohort flip window: 2026-12-13T06:05:43Z-06:07:10Z (B, twenty quoted `done_at` seconds)
- Subject hub done: 2026-12-13T06:07:07Z (B, this row's fill20c brief)
- Leader zero-open probes: 2026-12-13T06:08:09Z and 06:11:06Z, OPEN=0 each, identical zero-set (B, this row's fill20c brief)
- This study row filed: 2026-12-13T06:14:02Z (D, row-id decode `t_261213061402d0fac8`)
- This worktree HEAD: `0a7a21b` (committer 2026-12-13T06:16:26Z), freeze by `date -u` 2026-12-13T06:20:14Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **V** = validation of a B second against D/M clocks (filed <= READY <= landed commit); **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:01:50Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the 7517 s upper bound of E6; filed->commit leg below | When git5 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git5; the subject branch `burst/t_261213040150d53dc1` has no local ref in this clone (`git rev-parse --verify` rc128, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent read its brief. No leg of this kind is relayed for any of the twenty seats in this brief; the sibling git50 allocation (`BURST404 04:11:10Z -> mirror -> SEEN+READY`, B) shows the form exists for other seats |
| E4 | SEEN note (pytest line) | n/p second; in-blob STUDY note quotes the pin test as passing (`5 tests, run before this edit`, `skills/superleader/references/memory-playbook.md:5`, read 2026-12-13) | A (blob text M) + M (code form) | A green pin preceded the push in evidence; SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), with the pytest tail as its text | The hub SEEN second (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the pytest tail text itself |
| E5 | READY note (hub) + in-artefact stanza | hub second n/p, sha n/p (brief allocation for git5 relays `done_at` only); artefact stanza: none — `grep READY skills/superleader/references/memory-playbook.md` -> 0 lines (measured) | NIC + M (negative) | The absence is total on both legs: this code payload embedded no READY line, and the brief relayed neither second nor sha for git5 (nor for git4, the other SL seat) | That any READY sha existed in clone; the gate's prefix-match (`superleader/land_gate.py:84-85,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | READY->LANDED latency | **band 229 s <= x <= 7517 s**: lower bound = commit->flip (E7), upper bound = filed->done (E1 + E8); READY->commit band [0, 7288] s | D (E1 + E7 + E8) | The honest interval; its width (7288 s) is exactly the filed->commit leg, i.e. the whole uncertainty is the unrelayed READY second | A point value. Any single number inside the band would be invented; the cohort's valid median (3018.5 s, §Cohort) is a neighbour statistic, not this row's latency |
| E7 | Landed commit = pushed tip (rebased) | `313392d92bcca5712e86117374d639a6c33ca0cf`, committer 2026-12-13T06:03:18Z, parent `4eae1c1` (git1 SL-A), author == committer, 1 file `skills/superleader/references/memory-playbook.md` +2/-2 confined to the STUDY-note comment, ancestor of HEAD, blob `e9e4e881…` == HEAD blob | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position 19/20 input; the rule lines themselves unchanged (E10) | The push second or the builder's pre-rebase tip (absent, E5/E2); any builder-side commit split |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T06:07:07Z | B (brief) | Flip instant; commit->flip = 229 s; position 19/20; filed->done = 7517 s | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the change is `313392d`, E7) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213040150d53dc1` -> 1 line, measured); brief relays no FIX for git5 | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed; the K05 hold (FIX-after-READY, `superleader/land_gate.py:134-137`) never visibly armed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | SL-F chain (payload identity) | last 3 landings name the same rule: `a7946bc` (row `t_26121222460092533a`, 2026-12-13T00:27:42Z), `8bd6226` (`t_2612130201046558f1`, 2026-12-13T02:10:36Z), `313392d` (subject); the four pinned lines (marker `memory-playbook.md:49`, rule 14 `:50`, Why `:51`, checklist `:99`) are tuple-equal across all three (measured this run) | M | The subject landing changed zero rule bytes; each landing renewed only the STUDY-note comment — the artefact's own DATA line says the same (`memory-playbook.md:5-6`) | That the re-verification was worthless: each row re-ran the pin test at its freeze (A-tier, `:5` for the subject) and the pin passes live this run (5 passed, measured) |
| E11 | Cohort position + relay validity | 19 of 20 in this drain (commit order and flip order agree, 20/20); relayed READY seconds 18/20, of which 16 pass V, 2 fail by name (git10 -1887 s vs filing, git18 +90 s vs commit) | M + B + V | Order preservation; the honest denominators (READY stats n=16, never 18 or 20) | Why the sweep held twenty rows; the READY remainder the brief names (30 claimed READY at last scan, B-tier) sits outside this allocation |
| E12 | Zero->recover context | probes 06:08:09Z (+62 s after the subject flip) + 06:11:06Z (B-tier, OPEN=0 each, identical zero-set); this study row filed 06:14:02Z (D) = +176 s after probe 2, +415 s after the subject flip | B + D | Replacement-driven refill: the study row was filed 176 s after the second probe while git5's seat sat zeroed 415 s after its own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 04:01:50Z -> 06:03:18Z | **7288 s = 121m28s** (97.0% of row life) | D (E1 + E7) |
| landed commit -> hub done | 06:03:18Z -> 06:07:07Z | **229 s = 3m49s** (3.0% of row life) | D (E7 + E8) |
| filed -> LANDED (row age) | 04:01:50Z -> 06:07:07Z | **7517 s = 125m17s** | D (E1 + E8) |
| READY -> LANDED | **band [229, 7517] s, width 7288 s** | lower = commit->flip leg; upper = filed->done; bounds assume READY >= filed (the row must exist) and READY <= landed commit on the normal push-then-land path (`burst/supervisor.py:537-538` posts READY from the pushed head; `superleader/land_gate.py:110-145` lands only on a READY) | D (E1 + E7 + E8) |
| filed -> READY | band [0, 7288] s | the unrelayed leg; inside it sit claim (NIC, E2), mirror recovery (NIC, E3), build, the green pin run the STUDY note quotes (A, E4), push and lander queue | D |

The band is wide because the subject row was filed early (04:01:50Z, among the cohort's earliest SL filings) and landed late in the segment; unlike wave251's git5 (filed last, band [174, 822] s), here the upper bound excludes nothing useful and the cohort's valid READY->done median (3018.5 s) must not be substituted for this row. The two measured legs have different owners (7288 s of claim/build/push/queue before the commit exists on main; 229 s of flip drain after it) and are reported separately, never pooled. Validity note (E11): the READY <= commit bound is the normal path, not a law — git18 in this very cohort violates it by 90 s on brief clocks, so the band's lower edge carries that caveat (see Risks).

## Cohort table — twenty allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `0a7a21b`; tier B READY seconds (18 of 20) and flip seconds (20 of 20) are this row's fill20c brief allocation (2026-12-13); lags and READY legs derived (M+B, stdlib) and V-filtered. Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty commits sit in one 25-commit parent segment `068963b..4ffc79b` with 5 interleaved non-allocated commits (git3 SL-PLAN `dfc4921`, git6 SL-G `9b0cc3c`, git8 SL-PLAN `fd90348`, git7 wave256 study `d26c842`, git1 SL-A `4eae1c1` — measured this run), so the segment is burst-dense, not allocation-pure. Mix: 18 study payloads (fill25 x12, fill10b x4, fill23 x1, fill7e x1) + 2 SL code payloads (git5 SL-F subject, git4 SL-E).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---:|
| 1 | git18 | `t_261213044722e96795` | `e9d15123febd` | 05:56:58 | 05:58:28 † | 06:05:43 | 525 | 435 / -90 † invalid |
| 2 | git34 | `t_261213045504a2b092` | `15ca4a8856f1` | 05:57:19 | 05:15:02 | 06:05:47 | 508 | 3045 / 2537 (sha `36a103796c1d`, B) |
| 3 | git44 | `t_261213044746d4a66b` | `d7ce4ad62ea0` | 05:58:04 | 05:15:17 | 06:05:55 | 471 | 3038 / 2567 |
| 4 | git43 | `t_26121304550732f88e` | `cfbb4166fa89` | 05:58:24 | 05:15:27 | 06:05:58 | 454 | 3031 / 2577 |
| 5 | git10 | `t_261213034211033220` | `7820c6b3b8f6` | 05:58:56 | 03:10:44 ‡ | 06:06:11 | 435 | 10527 / 10092 ‡ invalid (sha `b099be323ab1`, B, prior row) |
| 6 | git31 | `t_261213044732c52273` | `d2daec81fbe6` | 05:59:07 | 05:15:51 | 06:06:14 | 427 | 3023 / 2596 |
| 7 | git50 | `t_261213041025c39d81` | `1ac8efcc1689` | 05:59:17 | 05:15:58 | 06:06:17 | 420 | 3019 / 2599 |
| 8 | git46 | `t_26121304474943a32c` | `e9704287e32d` | 05:59:25 | 05:15:58 | 06:06:22 | 417 | 3024 / 2607 |
| 9 | git36 | `t_2612130447381f9719` | `1960b86e89e1` | 05:59:30 | 05:15:59 | 06:06:25 | 415 | 3026 / 2611 |
| 10 | git41 | `t_261213044744182976` | `2d888a60a93f` | 05:59:35 | 05:16:05 | 06:06:29 | 414 | 3024 / 2610 |
| 11 | git38 | `t_26121304474077e869` | `7e40e497c578` | 05:59:41 | 05:16:14 | 06:06:31 | 410 | 3017 / 2607 |
| 12 | git39 | `t_2612130447412b6257` | `09332da86321` | 05:59:46 | 05:16:16 | 06:06:34 | 408 | 3018 / 2610 |
| 13 | git47 | `t_261213044751b2887c` | `f2b07326994f` | 05:59:52 | 05:16:19 | 06:06:37 | 405 | 3018 / 2613 |
| 14 | git40 | `t_261213044743054431` | `953d2ca5c8ab` | 06:00:02 | 05:16:39 | 06:06:42 | 400 | 3003 / 2603 |
| 15 | git37 | `t_261213045506e43f37` | `2d3061b11876` | 06:00:26 | 05:16:43 | 06:06:46 | 380 | 3003 / 2623 (sha `2bdcc9adc5e1`, B) |
| 16 | git45 | `t_261213044748d86004` | `d55f286cd3e6` | 06:01:49 | 05:17:04 | 06:06:50 | 301 | 2986 / 2685 |
| 17 | git48 | `t_261213045509a750e5` | `ff141980b6d3` | 06:02:31 | 05:17:10 | 06:06:53 | 262 | 2983 / 2721 (sha `beb3066d4307`, B) |
| 18 | git49 | `t_26121304475351c890` | `75a2a2edc4b7` | 06:02:54 | 05:17:30 | 06:06:59 | 245 | 2969 / 2724 |
| 19 | **git5 (this seat)** | **`t_261213040150d53dc1`** | **`313392d92bcc`** | **06:03:18** | **n/p in brief** | **06:07:07** | **229** | **band [229, 7517]** |
| 20 | git4 | `t_261213040148bf358d` | `4ffc79b25431` | 06:03:25 | n/p in brief | 06:07:10 | 225 | band [225, 7522] |

† git18: relayed READY 05:58:28Z sits 90 s **after** its landed commit 05:56:58Z (M) — READY->commit = -90 s, impossible on the push-then-land path; excluded from every READY->commit statistic, and its 435 s READY->done (the cohort's sole sub-2900 s value) is printed here only so the exclusion is auditable. ‡ git10: relayed READY 03:10:44Z + sha `b099be323ab1` precede this row's filing decode 03:42:11Z by 1887 s — impossible; that second+sha are this seat's **prior** row's (`t_2612130151474f1cc0`, wave255: `studies/git10-wave255-landing-1212.md` title + E5, READY->done 1264 s on its own clocks), re-relayed against the new row id. Excluded from every READY statistic. (V, this run, stdlib decode.)

Derived cohort numbers (all stdlib, this run): allocated commit span **387 s**, flip span **87 s**, span difference **-300 s**, dwell (last allocated commit 06:03:25Z -> first allocated flip 06:05:43Z) **138 s**; lags n=20, min 225 s, max 525 s, band 300 s (= the span difference exactly), mean 387.6 s, median 412 s; order preservation 20/20 (commit order == flip order at every position); segment 25 commits with 5 interleaved (above), all 20 allocated commits ancestors of HEAD. Valid READY->done (n=16, V-passed): 2969-3045 s, mean 3014.2 s, median 3018.5 s — a 76 s band; valid READY->commit (n=16): 2537-2724 s, mean 2618.1 s, median 2608.5 s. The relayed READY seconds of the valid set span 148 s (05:15:02Z-05:17:30Z) while their commits span 215 s (05:57:19Z-06:02:54Z): the lander's queue expands ready-time spread into commit-time spread here (sign opposite to wave251's compression — the expansion is the 06:00:26Z->06:01:49Z commit gap at positions 15-16, where lag falls 380 s -> 301 s). The two SL seats land last (positions 19-20) with the two shortest lags (229 s, 225 s) — tail arithmetic, not speed: lag = dwell + tail offset, and their offsets are the largest.

Cross-wave comparison (same decomposition): wave266 — commit span 387 s, flip span 87 s, dwell 138 s, lags 225-525 s on span difference -300 s, segment 25 with 5 interleaved; wave251 (`studies/git5-wave251-landing-1212.md:99-101`) — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s on -41 s, segment consecutive 22/22; wave263 (in-tree at this freeze, 17 seats landed 06:11Z commits, flips after them) is a different drain and is not pooled. Dwell stays in a 127-138 s band across wave251/wave266 while the lag band tracks the span difference, not any seat's speed; wave266's much wider lag band (300 s vs 41 s) is the wider commit span (387 s of lander burst, including the 83 s position-15->16 gap) compressed into an 87 s flip sweep.

## Findings

**F1 — The relay gap is still payload-type-shaped, and narrower: 2 of 20 unrelayed, both SL.** This brief relays a SEEN+READY second for 18 of 20 seats; the 2 without are exactly the 2 SL code seats (git5 SL-F subject, git4 SL-E). Wave251 measured 19/22 relayed with all 3 missing being SL seats and ranked "relay the second for SL rows" first (24/25, `studies/git5-wave251-landing-1212.md:123`). Wave266 shows the study side fully adopted (18/18 studies relayed) and the SL side still bare (0/2) — so both subject and git4 report bands ([229, 7517] s here, [225, 7522] s for git4) where every study neighbour reports a ~3018 s point. The subject payload compounds it: `memory-playbook.md` embeds no READY stanza (E5), so neither leg carries the second or a sha.

**F2 — Two of the eighteen relayed seconds are impossible on in-clone clocks; unvalidated, they corrupt every READY statistic.** git10's relayed second predates its filing by 1887 s and is demonstrably its prior row's second+sha re-used (`b099be323ab1`, §Cohort ‡, and `studies/git10-wave255-landing-1212.md` E5/title); git18's relayed second follows its landed commit by 90 s (§Cohort †; its payload `studies/git18-wave259-landing-1212.md` READY stanza names a first commit `a1b1e9bc…`, not this second's sha). Averaged in, git18 alone would drag READY->done's minimum from 2969 s to 435 s and git10 would stretch its maximum to 10527 s — a 10092 s fake band over a real 76 s one. This is wave255's winner (validate before any statistic, `studies/git10-wave255-landing-1212.md` rank 1) recurring with two offenders in one wave, so the validation still has to be done by each study author by hand; no brief-side check caught either.

**F3 — The sixteen valid READYs describe one tight queue, and READY->commit is that queue.** Valid READY->done spans only 2969-3045 s (median 3018.5 s) and 86.8% of it (median READY->commit 2608.5 s) elapses before the landed commit exists; only ~412 s (median lag) is commit->flip tail. The valid READYs cluster in 148 s (05:15:02Z-05:17:30Z) — one push wave — and the sweep lands them in order 20/20. Any pooled "READY->LANDED" number for this cohort is therefore a queue-wait measurement, not a seat-speed measurement, and the subject's 7288 s filed->commit leg (E6) contains an unobservable queue share of exactly this kind plus its own claim/build share, which the clump at ~2600 s READY->commit among neighbours bounds but does not split for git5.

**F4 — The falling lag band is span arithmetic on a burst-dense segment.** Span difference -300 s (87 - 387) equals the 300 s lag band (525 - 225) exactly; dwell is 138 s; commit order == flip order 20/20; the 25-commit segment holds 5 interleaved commits from other drains (SL-PLAN x2, SL-G, SL-A, a wave256 study), so unlike wave251's pure segment the interleave bumps had to be named before lags could be read (the 83 s gap between positions 15 and 16 is the lander pausing between bursts, visible as the 380 s -> 301 s lag step). Git5's 229 s is position 19 paying the tail of a 387 s commit span compressed into an 87 s flip span, not seat speed.

**F5 — The third SL-F landing changed no rule byte, again.** Across `a7946bc` -> `8bd6226` -> `313392d` the marker, rule 14, its Why line and its checklist line are byte-identical (measured tuple equality, E10; the earlier `8b52837` wording differs, so the identical run is three, not four); the subject diff (+2/-2) is confined to the STUDY-note comment (row id at `:2`, the DATA phrase at `:5`). The pin test passes on the landed text this run (5 passed in 0.05 s, measured) and the subject's own note records the green pin before its edit (A-tier, `:5`). Whatever value these rows carry is re-verification evidence at a dated freeze, not new rule content — and each such landing consumes one of the twenty drain slots (position 19 here) that a content row could have taken. Wave251 ranked closing such rows as already-landed second (23/25); wave266 is the third consecutive counter-example for SL-F specifically.

**F6 — First-try is a bounded negative, and the brief's pending traffic is other seats'.** Exactly one commit in `--all` names the subject row (and, measured this run, exactly one each for the other nineteen allocated rows); the brief relays no FIX for git5 and its "READY remainder pending lander: 30 claimed READY at last scan" names the next drain, not this segment. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F7 — The zero->recover cycle, measured again.** Probe 06:08:09Z read 59 s after the last flip (06:07:10Z) and probe 06:11:06Z 236 s after it, both OPEN=0 with the identical zero-set; this study row was filed 176 s after probe 2 and 415 s after the subject's own flip. Same shape as wave251 (row filed +171 s after probe 2, seat idle 383 s) and wave249 before it: the refill still keys on the probe tail, not on the LANDED event the supervisor already posts; the probe-relative leg is stable (171 s -> 176 s) while the seat-idle leg varies with where the seat sat in the drain (383 s -> 415 s).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every relayed READY second against the row-id filing decode (D) and the landed commit (M) in the brief itself, before the allocation line ships: print `READY INVALID (precedes filing by 1887 s)` / `(follows commit by 90 s)` and relay a corrected second or an explicit NIC.** Wave266 measures 2 impossible seconds among 18 relayed (F2: git10 re-uses its prior row's second+sha; git18's second postdates its squash), corrupting READY->done from a real 76 s band (2969-3045 s, n=16) to a fake 435-10527 s range if taken raw. The check is three subtractions the brief author already has the inputs for (row id, relayed second, squash stamp known at allocation time for landed rows); it is wave255's rank-1 winner re-issued because it is still not adopted brief-side — scored N=3 for that reason. Measurable next wave: invalid-relayed count printed in the allocation = 0 unstated. | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Relay the SEEN+READY second (and sha) for the SL code rows in the allocation line, as this brief now does for all 18 study seats.** Wave266 measures 18/18 studies relayed and 0/2 SL (F1); the subject's READY->LANDED degrades from a point to a 7288 s-wide band [229, 7517] s for want of one line per SL row (E6). This was wave251's winner (24/25); it is re-scored here with low N because the study side adopted it and the SL side did not — the remaining gap is exactly 2 lines per wave. First testable step: next fill brief's allocation lines carry a second for every seat including SL-E/SL-F; measurable as relayed-n/20. | 5 | 5 | 5 | 5 | 2 | **22** |
| 3 | **Stop spending drain slots on byte-identical re-verification landings: before filing another SL-F-class row, diff the four pinned lines against main; if identical and the pin test is green, close the row as already-landed with the dated evidence instead of landing a note-only commit.** Wave266 measures three consecutive SL-F landings with zero pinned-line change (E10, F5), the subject occupying position 19 of 20 in the drain; wave251's identical finding for SL-C ranked this second. Measurable: count of landings per exam case with zero pinned-line diff (SL-F: 3 and counting). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Quote the span difference, dwell and segment interleaves before any lag comparison.** Wave266: -300 s (87 - 387), dwell 138 s, segment 25 with 5 interleaved (F4); the 525 s -> 225 s lag fall and git5's 229 s are construction, and the 83 s mid-segment gap is a lander pause, not a seat event. One subtraction plus one segment count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **File the refill from the LANDED event, not the probe tail — re-checked, still unadopted.** Wave251 F6 measured the same shape (filed +171 s after probe 2, seat idle 383 s); wave266 is the next counter-example (filed +176 s after probe 2, seat idle 415 s, F7). The probe-relative leg is stable (171-176 s) and the event-relative leg is the waste. Scored low on N only because it is a re-issue with a fresh measurement, per S02's reform rule — the adoption check is whether the next fill brief's filing decode precedes its second probe. | 3 | 4 | 4 | 4 | 2 | **17** |

**Winner: lesson 1 first — validate the relayed READY second brief-side.** It is the only lesson that is both zero-code and load-bearing this wave: without it, this cohort's headline READY statistic is wrong by an order of magnitude (F2), and every downstream latency claim built on the brief inherits the error. Lesson 2 is the structural companion (the two SL bands exist only for want of a relayed second), and lesson 3 would have removed the subject band entirely by not landing a byte-identical re-verification at position 19. Lesson 5 is recorded as a re-issue, not a fresh claim.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); every READY second in the cohort table is brief-relayed (B-tier) and V-checked only against filing/commit clocks, not against the hub note itself. If a relay names the SEEN second rather than READY, READY->done overstates by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so seconds-scale, not minutes) — that cannot explain git10's -1887 s or git18's +90 s, which are relay errors, not labelling gaps.
- The [229, 7517] s band assumes READY >= filing (definitional) and READY <= landed-commit instant (the push-then-land path, `burst/supervisor.py:532-538` + `superleader/land_gate.py:110-145`). Git18 violates the second bound by 90 s on brief clocks in this same cohort (F2), so if the subject's unrelayed READY were likewise posted after its squash, the lower bound would fall to 0 — the band width, not its existence, is what the missing relay costs.
- git18's +90 s could alternatively mean its relayed second is correct and its squash committer clock is skewed, or that the relay captured a later re-posted READY for the same builder tip; in-clone records cannot distinguish these. Either reading excludes the second from READY->commit statistics, which is all this study claims.
- The 7288 s filed->commit leg bundles claim, mirror recovery, build, green-pin run, push and lander queue; the split among those is not observable in-clone and is not guessed. The valid neighbours' ~2608 s median READY->commit bounds the queue share for the cohort, not for git5.
- The in-blob STUDY note's pin line (`5 tests, run before this edit`, 2026-12-13) is A-tier agent-stated text inside the landed blob (E4); it is not re-run evidence for the subject's freeze, and no stanza instant is taken from it. The pin re-run this run (5 passed, §Sources S4) proves the landed text satisfies the pin today, not that it did at the subject's push.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F6).
- Open counts are B-tier (per-seat OPEN=0 from two probes, identical zero-set); no absolute board count is claimed. Scoped landed >=1289 (cycle266) is brief-tier and is cited, not measured.
- The twenty-seat cohort is this brief's allocation; the READY remainder it names (30 claimed READY at last scan, B-tier) carries no flips here and is not folded into the wave statistics. The 5 interleaved segment commits (git1/git3/git6/git7/git8) landed in the same parent chain but belong to other drains/seats and are named, not analysed.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20c brief: twenty-seat allocation with `done_at` seconds (git18 2026-12-13T06:05:43Z … git4 06:07:10Z; git5 06:07:07Z, no READY second or sha relayed for git5/git4); SEEN+READY relays for the 18 study seats (incl. git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`); probes 06:08:09Z + 06:11:06Z OPEN=0 each, identical zero-set; READY remainder 30 claimed at last scan; scoped landed >=1289 (cycle266) | 2026-12-13 | tool (60d) | E3-E12, cohort table, F1, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `0a7a21b` (committer 2026-12-13T06:16:26Z): subject `313392d92bcc` (parent `4eae1c1`, commit 2026-12-13T06:03:18Z, 1 file +2/-2 in the STUDY-note comment) and the nineteen cohort commits in one 25-commit segment with 5 interleaved, author == committer, all ancestors of HEAD; subject path blob `e9e4e881…` == HEAD blob | 2026-12-13 | tool (60d) | E7, E11, cohort table, F3, F4 |
| S3 | SL-F chain replayed this run: `a7946bc` (2026-12-13T00:27:42Z), `8bd6226` (2026-12-13T02:10:36Z), `313392d` (subject, 2026-12-13T06:03:18Z); the four pinned lines (`skills/superleader/references/memory-playbook.md:49-51,99`) tuple-equal across all three landings (marker count 1, checklist count 1 at every landing); earlier `8b52837` wording differs | 2026-12-13 | tool (60d) | E10, F5, lesson 3 |
| S4 | Subject payload as landed: `skills/superleader/references/memory-playbook.md:2-7` STUDY note (pin `5 tests, run before this edit`, 2026-12-13), rule 14 `:49-51`, checklist `:99`; `grep READY` on the file -> 0 lines (measured); pin test `tests/audit/test_memory_playbook_c13.py` run this run: `5 passed in 0.05s` | 2026-12-13 | tool (60d) | E4, E5, E10, F5 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`, keeps `by` + note), `:537-538` (SEEN then READY machine writers from the pushed head, sha cut to 12; last touch `d5cdeba` 2026-12-12) | 2026-12-12 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84-85` (READY sha prefix-match), `:110-145` (`decide()`: newest READY decides, FIX-after-READY holds `:134-137`, sha prefix check against head `:142`; last touch `2bc5454` 2026-12-09); `superleader/ready_note.py:49-65` (`READY <branch> <sha12>` writer form) | 2026-12-09 | tool (60d) | E5, E6, E9 |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC; last touch `ba08c52` 2026-12-11) — subject -> 2026-12-13T04:01:50Z; git10 -> 03:42:11Z (validates F2 ‡); this row `t_261213061402d0fac8` -> 2026-12-13T06:14:02Z | 2026-12-11 | method (2y) | E1, E11, E12, F2, F7 |
| S8 | `studies/git10-wave255-landing-1212.md` (git10, 2026-12-13) — the prior row whose READY second `03:10:44Z` + sha `b099be323ab1` git10's wave266 allocation re-relays (its title/E5: that second belongs to row `t_2612130151474f1cc0`, READY->done 1264 s on its own clocks); also the origin of the validate-before-statistics discipline (its rank 1) | 2026-12-13 | method (2y) | E11, F2, lesson 1 |
| S9 | `studies/git18-wave259-landing-1212.md` (git18, 2026-12-13) — git18's own payload in this cohort (squash `e9d1512` 2026-12-13T05:56:58Z): READY stanza names first commit `a1b1e9bc…` (a different object from the relayed second's implied tip), the +90 s anomaly's payload-side evidence | 2026-12-13 | method (2y) | F2, Risks |
| S10 | `studies/git5-wave251-landing-1212.md` (git5, 2026-12-12) — this seat's predecessor cut: band method for a missing READY instant, span-difference decomposition, ranked lesson 1 (relay SL seconds) adopted here as lesson 2, refill legs (probe-relative +171 s, seat idle 383 s) re-measured here as lesson 5 | 2026-12-12 | method (2y) | F1, F4, F7, lessons 2, 5, structure |
| S11 | tool `tools/study_freshness_check.py:30` (`TOOL_LIMIT_DAYS = 60`; last touch `1a4a4c6` 2026-12-10) — 60-day tool / 2-year method thresholds for the dated-source CHECK | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-09). Proven math: every duration, span, lag, band, mean, median, share and position (stdlib `datetime` subtraction + row-id decode, computed this run).

## FILES

studies/git5-wave266-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is restored before staging and never committed)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave266-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git5-wave266-landing-1212.md`
- Pin: `python3 -m pytest tests/audit/test_memory_playbook_c13.py -q`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213040150d53dc1 --oneline` (1 line); `git rev-parse 313392d:skills/superleader/references/memory-playbook.md` == `git rev-parse HEAD:skills/superleader/references/memory-playbook.md`; `git log --oneline 068963b..4ffc79b` (25 lines, 20 allocated + 5 interleaved named in §Cohort); `git rev-parse --verify refs/heads/burst/t_261213040150d53dc1` (fails, rc128 — subject branch absent in clone)

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave266-landing-1212.md
41
# >=5 dated sources verified (11 sources S1-S11 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git5-wave266-landing-1212.md
studies/git5-wave266-landing-1212.md: dated=32 oldest=2026-12-09 reference=2026-12-13
# exit 0; 32 dated lines inside the 60-day tool / 2-year method thresholds, oldest 2026-12-09
$ python3 -m pytest tests/audit/test_memory_playbook_c13.py -q
5 passed in 0.10s
# exit 0; pin green on the landed payload text this run (checker sub-agent)
$ git log --all --grep=t_261213040150d53dc1 --oneline
313392d SL-F F-c13-one-goal-one-source (burst agent git5, row t_261213040150d53dc1)
# exactly one commit names the subject row -> first-try bounded negative (E9, F6)
$ git rev-parse 313392d:skills/superleader/references/memory-playbook.md ; git rev-parse HEAD:skills/superleader/references/memory-playbook.md
e9e4e88153cd98d64b88d367da26694fcfd70432
e9e4e88153cd98d64b88d367da26694fcfd70432
# PASS-EQUIV: landed blob == HEAD blob (E7)
$ git log --oneline '068963b12fe7..4ffc79b25431' | wc -l
25
# segment: 20 allocated + 5 interleaved named in the cohort table (E11, F4)
$ git rev-parse --verify refs/heads/burst/t_261213040150d53dc1
fatal: Needed a single revision (rc128)
# subject builder branch absent in clone (E2)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 210.07s (0:03:30)
# exit 0 (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213061402d0fac8` @ first commit `80dd46d2770c2b00b202cf8d4fc79ff35e9ee3d8` — the first commit that carried this file alone (1 file, 207 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (stated rather than hidden). CHECK output for the row note: brief CHECK grep count **41** >= 5 on the first commit (this READY line carries one more dated line, so the final count is 42); freshness exit 0 `dated=32 oldest=2026-12-09 reference=2026-12-13`; pin `5 passed`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `313392d92bcca5712e86117374d639a6c33ca0cf` (git-measured, ancestor of HEAD, blob-equal, READY->LANDED band [229, 7517] s per E6). The pre-existing harness `opencode.json` modification was restored before staging and is not committed.

## FILES

studies/git5-wave266-landing-1212.md (new — this file only)
