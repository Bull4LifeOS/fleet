# git26 wave259b landing 1212: subject row t_261213035711445552 done 04:47:32Z — READY->done 1903 s as a brief point (READY->commit 1703 s + commit->done 200 s), 9th of 10 in READY, commit and done orders (0 inversions, 9 timed), payload READY stanza names the right branch and git17's freeze-HEAD sha (fifth cycle of the half-fixed stanza); squash blob == HEAD blob, no builder commit in clone

Study date: 2026-12-13

Slug: `git26-wave259b-landing-1212` · Seat: git26 · This row: `t_2612130454595bf942` (SL-GOAL fill10b, cycle259 replacement, filed 2026-12-13T04:54:59Z by row-id decode) · Subject row: `t_261213035711445552` (SL-GOAL fill22b, cycle256 replacement — the row that wrote `studies/git26-wave256-landing-1212.md`; hub `done_at` 2026-12-13T04:47:32Z per this row's brief) · Landed sha: `85455dd9e824f91550d9049047f415602ef67268` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git26-wave259b-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave259b-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), and absent from every commit (`git log --all --oneline -- studies/git26-wave259b-landing-1212.md` -> no lines, measured pre-write; only `studies/git26-wave256-landing-1212.md` exists for this seat's recent waves). The fill10b brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cut (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git26-wave256-landing-1212.md:15` and `studies/git26-wave251-landing-1212.md:15`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave259b-landing-1212.md` answering one question: seat git26's just-landed row `t_261213035711445552` — the fill22b row that wrote `studies/git26-wave256-landing-1212.md` — flipped done at 2026-12-13T04:47:32Z, position 9 of the 10 seats zeroed by the tranche-2 sweep (done window 04:46:41Z-04:47:36Z; leader probes 04:50:16Z + 04:52:22Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency split at measured tiers, first-try vs FIX-rounds, its place in the 10-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), freeze-times block, tail+dwell+flush decomposition and scored ranked lessons come from this seat's `studies/git26-wave256-landing-1212.md` (2026-12-13), whose payload is this row's subject, and `studies/git37-wave256-landing-1212.md` (2026-12-13) for the SEEN-without-READY-second form (git37 repeats it this wave). The gaps only this file fills: (1) the subject payload is the wave256 cut itself, so its READY stanza (`studies/git26-wave256-landing-1212.md:226`) can now be graded against its landed squash `85455dd` — right branch, but the quoted sha is freeze HEAD `1d13db1` (git17's wave255 landing), the fifth cycle of the half-fixed defect, and this cycle no builder commit for any cohort row is in-clone (`--all` grep per row returns the squash only), so the stanza's sha half has neither a correct value nor a builder to audit against; (2) git26 is 9th in READY, commit and done order at once, with 0 inversions across the 9 timed seats, and its READY->done 1903 s is the cohort minimum (timed) — the mirror image of wave256, where position 1 made it the maximum; (3) READY->commit (1703 s) is 89.5% of READY->done (1903 s), and the timed cohort's READY->commit legs compress into a 53 s band (1681-1734 s) while filed->done lands within 66 s for all 10 seats (2955-3021 s).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (freeze `date -u` in §CHECK output). Subject squash `85455dd9e824f91550d9049047f415602ef67268` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `13179f8be3897335d1c5068ffac932046a11fefb` (git24's wave256 squash), committer 2026-12-13T04:44:12Z, 1 file exactly `studies/git26-wave256-landing-1212.md`, blob `63f59c952894080a490a43735d303cdbc8cfe483` equals HEAD's blob; no builder commit names the row in `--all` and no branch ref for the row survives in-clone. All 10 allocated rows resolve the same way (1 landed squash each, commit window 04:40:41Z-04:44:37Z). Brief relays (tier B): SEEN+READY 04:15:49Z for git26 (git37: SEEN 04:29:14Z, READY per notes, no second), hub LANDED/done 04:47:32Z; probes 04:50:16Z + 04:52:22Z OPEN=0; scoped landed >=1239 (cycle259). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and all 10 cohort squashes (resolve, ancestor, subject, parent, single file, blob vs HEAD, builder-commit negative per row); (3) decode all 11 row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush; (4) grade the payload's READY stanza against squash and quoted sha; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->done split 1703 s + 200 s = 1903 s at stated tiers, never relabelled; first-try stated as a bounded negative with the builder-absence caveat; cohort table complete 10/10 with order preservation measured; payload-stanza finding stated with its source file:line; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_261213035711445552` — the fill22b row that wrote `studies/git26-wave256-landing-1212.md` — was seen green with a READY at 2026-12-13T04:15:49Z (brief relay), landed as commit `85455dd` at 04:44:12Z, and flipped done at 04:47:32Z, position 9 of 10 seats zeroed by the wave259b sweep. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The landed content is stable on main (commit `85455dd9e824f91550d9049047f415602ef67268`, ancestor of HEAD, blob-equal to HEAD). READY->done is 1903 s at brief tier, decomposing into READY->commit 1703 s (89.5%, brief->git) + commit->done 200 s (git->brief); in-clone the honest band is [200 s, 1903 s] because hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. First-try is a bounded negative of a weaker kind than wave256: exactly one landed squash names each cohort row in `--all` and no builder commit survives in-clone for any of the 10, so builder-bytes identity cannot be replayed here. The payload's READY stanza names the correct branch (`burst/t_261213035711445552`, `studies/git26-wave256-landing-1212.md:226`) — but quotes `1d13db1`, its freeze HEAD (git17's wave255 landing), honestly labelled as such in its parenthetical; a machine parser would read another seat's landing as this row's READY sha. This is the fifth cycle in which the branch is right and the sha is not this row's head. Cohort: git26 is 9th in READY, commit and done order; commit order == done order 10/10 and READY order == done order 9/9 timed (git37's READY second is NIC, its SEEN second also lands in order but is never substituted); its 200 s commit->done lag = tail 25 + dwell 124 + flush 51.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:11Z (D, row-id decode `t_261213035711445552`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for any seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- Builder commit for the subject row: none in-clone (`--all` grep returns the squash only; no branch ref survives) (M negative)
- SEEN + READY (combined relayed instant): 2026-12-13T04:15:49Z (B, this row's brief; form `burst/supervisor.py:537-538`)
- Landed commit `85455dd`: 2026-12-13T04:44:12Z (M, committer 2026-12-12T23:44:12-05:00)
- Wave259b flip window: 2026-12-13T04:46:41Z-04:47:36Z (B, 10 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T04:47:32Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T04:50:16Z and 2026-12-13T04:52:22Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T04:54:59Z (D, row-id decode `t_2612130454595bf942`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:11Z | D (decode `t_261213035711445552`) | Filing instant; filed->done row age 3021 s; filed in a 24 s cohort cluster (03:57:06Z-03:57:30Z) | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill10b brief relays no claim second) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | combined relayed instant 2026-12-13T04:15:49Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when ahead + pushed + pytest rc 0; sha from `git rev-parse HEAD` at `:532`) | B (brief) + M (form) | The row produced a commit, pushed, and passed pytest; filed->SEEN+READY = 1118 s | Separate SEEN and READY seconds (one combined relay); the pytest tail line itself; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8) |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_261213035711445552 @ 1d13db1cf8d2... (HEAD at this row's freeze; ...)` (`studies/git26-wave256-landing-1212.md:226`) | A (text M; identity graded M) | Branch names this row (correct); sha `1d13db1` resolves but is git17's wave255 landing (committer 2026-12-13T03:59:20Z, row `t_261213034221b26213`), an ancestor of the squash — not this row's builder (absent, E8) nor its landed `85455dd`; the parenthetical honestly labels it freeze HEAD | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side |
| E6 | Landed commit = pushed tip | `85455dd9e824f91550d9049047f415602ef67268`, committer 2026-12-13T04:44:12Z, parent `13179f8` (git24's wave256 squash), 1 file, ancestor of HEAD, blob `63f59c95` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); SEEN+READY -> commit = 1703 s (with E4, B+M) | The push second itself; builder-side identity (no builder commit in-clone); any split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T04:47:32Z | B (brief) | Flip instant; commit->done = 200 s (E6+E7); position 9/10 | The sha it quotes (NIC; must equal `85455dd9e824` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`85455dd`) names the row in `--all`; 0 builder commits name the row; no branch ref for the row in-clone; no FIX in the brief chain; same shape for all 10 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity (wave256's strong form is unprovable here); a FIX with no new commit is invisible |
| E9 | Wave position | 9 of 10 in wave259b (READY, commit and done orders all agree; 0 inversions on 9 timed seats) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 200 s = tail 25 + dwell 124 + flush 51 | Why the wave held 10 rows; rows outside this allocation (fill25's 25 rows are explicitly not this wave) |
| E10 | Zero->refill context | probes 04:50:16Z + 04:52:22Z (OPEN=0, B); this study row filed 04:54:59Z (D) | B + D | Replacement-driven refill: study row filed 157 s after probe 2 (283 s after probe 1); first probe read 164 s after the last flip, 284 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-13T03:57:11Z -> 2026-12-13T04:15:49Z | **1118 s = 18m38s** | D (E1 + E4) |
| SEEN+READY -> landed commit | 04:15:49Z -> 04:44:12Z | **1703 s = 28m23s** | D (E4 B + E6 M) |
| SEEN+READY -> LANDED note | 04:15:49Z -> 04:47:32Z | **1903 s = 31m43s** | D (E4 + E7, B point) |
| commit -> LANDED note | 04:44:12Z -> 04:47:32Z | **200 s = 3m20s** | D (E6 M + E7 B) |
| filed -> landed commit | 2026-12-13T03:57:11Z -> 2026-12-13T04:44:12Z | **2821 s = 47m01s** | D (E1 + E6 M) |
| filed -> LANDED (row age) | 2026-12-13T03:57:11Z -> 2026-12-13T04:47:32Z | **3021 s = 50m21s** | D (E1 + E7) |
| READY -> LANDED | **in-clone band [200 s, 1903 s]; B-point 1903 s** | floor = commit->done; ceiling = brief-relayed SEEN+READY instant -> flip; width 1703 s = SEEN+READY -> commit | D (E4 + E6 + E7) |

READY->commit is 89.5% of READY->done (1703/1903). That leg is the push+land queue between READY text and the landed squash — reported as its own leg, never pooled into the flip lag. The band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and E4 is one combined relayed instant, not two hub seconds. Pre-READY is 37.0% of filed->done (1118/3021) — down from 50.4% for this seat's wave256 subject, because the landing leg's share grew (READY->done 2153 s -> 1903 s while filed->READY fell 2184 s -> 1118 s by the same legs; the share without both legs would misread the wave).

## Wave table — 04:40Z commit cluster replayed from `main`, joined to the 10 quoted flips

Tier M commit columns replayed this run at HEAD `aa0879d`; tier B flip/READY seconds are this row's fill10b brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. `n/p` = the brief quotes no READY second for that seat (git37: SEEN 04:29:14Z relayed, READY per notes only — its legs are SEEN legs, never pooled as READY). Tail = last commit - this commit; dwell = first flip - last commit (124 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush | READY (B) | R->c s | R->done s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git43 | `t_261213035726d1f810` | `ead2a1a` | 04:40:41 | 04:46:41 | 360 | 236 + 124 + 0 | 04:11:51 | 1730 | 2090 |
| 2 | git30 | `t_261213035714572102` | `543a9bb` | 04:40:45 | 04:46:59 | 374 | 232 + 124 + 18 | 04:12:25 | 1700 | 2074 |
| 3 | git23 | `t_261213035706fb10b3` | `3616340` | 04:40:50 | 04:47:08 | 378 | 227 + 124 + 27 | 04:12:47 | 1683 | 2061 |
| 4 | git28 | `t_261213035713991420` | `09e984b` | 04:40:54 | 04:47:12 | 378 | 223 + 124 + 31 | 04:12:50 | 1684 | 2062 |
| 5 | git48 | `t_261213035730f63463` | `281a96d` | 04:41:05 | 04:47:15 | 370 | 212 + 124 + 34 | 04:13:04 | 1681 | 2051 |
| 6 | git34 | `t_261213035718eff021` | `eb9bf0c` | 04:41:26 | 04:47:18 | 352 | 191 + 124 + 37 | 04:13:05 | 1701 | 2053 |
| 7 | git25 | `t_2612130357106f483c` | `42174df` | 04:42:22 | 04:47:21 | 299 | 135 + 124 + 40 | 04:13:28 | 1734 | 2033 |
| 8 | git24 | `t_261213035708740a4f` | `13179f8` | 04:43:37 | 04:47:25 | 228 | 60 + 124 + 44 | 04:14:44 | 1733 | 1961 |
| 9 | **git26 (this seat)** | **`t_261213035711445552`** | **`85455dd`** | **04:44:12** | **04:47:32** | **200** | **25 + 124 + 51** | **04:15:49** | **1703** | **1903** |
| 10 | git37 (SEEN only) | `t_261213035721e7ad6a` | `aa0879d` | 04:44:37 | 04:47:36 | 179 | 0 + 124 + 55 | SEEN 04:29:14; READY n/p | (SEEN->c 923) | (SEEN->done 1102) |

Derived wave numbers (all stdlib, this run): commit span **236 s** (04:40:41Z-04:44:37Z), flip span **55 s** (04:46:41Z-04:47:36Z), dwell (last commit -> first flip) **124 s**; commit->done lags n=10, min 179 s, max 378 s, mean 311.8 s, median 356.0 s; commit order == done order **10/10**. Timed READY span (n=9; git37 quotes a SEEN second only) **238 s** (04:11:51Z git43 -> 04:15:49Z git26) -> timed done span **51 s** = span difference **-187 s**; READY order == done order **9/9** (0 inversions — every timed seat flips in READY order; git37's SEEN order also matches its done position, stated as SEEN only, never counted in the READY leg). READY->commit lags (B+M, n=9): min 1681 s, max 1734 s, mean 1705.4 s, median 1701 s — a 53 s band, against wave256's 498 s band (1443-1941 s, n=21): this sweep batched READYs that arrived across 238 s into a 211 s timed commit window (04:40:41Z-04:44:12Z), so the leg is near-constant by construction, and git26's 1703 s sits on the median. READY->done (B, n=9): min 1903 s, max 2090 s, mean 2032.0 s, median 2053 s — git26's 1903 s is the minimum, by position: latest timed READY into an exact-order drain flips last-but-one but waits shortest. Filed->done (D+B, n=10): min 2955 s, max 3021 s — all ten rows lived ~50 minutes from a 24 s filing cluster (03:57:06Z-03:57:30Z), the tightest row-age band on this seat's chain.

Cross-wave comparison (same decomposition): wave259b — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s; wave256 (`studies/git26-wave256-landing-1212.md`, 2026-12-13) — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s; wave251 (`studies/git26-wave251-landing-1212.md`, 2026-12-13) — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s; wave247 (`studies/git26-wave247-landing-1212.md`, 2026-12-13) — commit span 89 s, flip span 61 s, dwell 142 s, lags 203-231 s. Dwell stays in a 116-142 s band across waves (124 s here); the commit span is what moves position 1's lag (now git43's 360 s = 236 + 124 + 0). The per-row spread inside a wave is queue composition (tail+flush), not seat speed — and this wave adds filed->done 2955-3021 s (n=10) as a second, near-constant clock beside it.

## READY hygiene — this payload's stanza, against its subject's stanza one cycle earlier

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `aa0879d`, with the branch naming the row whose payload it rides (`superleader/land_gate.py:142-143` prefix-match against branch head). The subject payload is `studies/git26-wave256-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Resolves? | Verdict |
|---|---|---|---|---|---|
| **git26 wave256 (subject payload)** | `READY: branch burst/t_261213035711445552 @ 1d13db1cf8d2... (HEAD at this row's freeze; ...)` (`studies/git26-wave256-landing-1212.md:226`) | **own row — correct** | `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` | YES — but it is git17's wave255 landing (2026-12-13T03:59:20Z, row `t_261213034221b26213`), an ancestor of this squash, not this row's builder (absent in-clone, E8) nor landed `85455dd` | **half-fixed, fifth cycle: right branch, wrong-commit sha. The parenthetical honestly labels it freeze HEAD, so no false claim is made in prose — but a machine parser taking the sha at face reads another seat's landing as this row's READY head. Unlike wave256's subject, no builder commit for this row survives in `--all` to audit the sha against after the fact** |
| git26 wave251 (subject's subject) | `READY: branch burst/t_26121302363561f1b6 @ fead2d08ae95... (HEAD at this row's freeze; ...)` (`studies/git26-wave251-landing-1212.md:217`) | own row — correct | `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` | YES — but the builder commit's parent, git34's wave249 landing, not this row's builder `513f869` nor landed `6d0fb38` | half-fixed: right branch, wrong-commit sha (`studies/git26-wave256-landing-1212.md:113`) |
| git26 wave247 (subject's subject's subject) | `READY: branch burst/t_261213015208be0670 @ 325df5331888... (HEAD at this row's freeze; ...)` (`studies/git26-wave247-landing-1212.md:215`) | own row — correct | `325df5331888150e7be391e2b932b7100c932c67` | YES — but a Feed commit (2026-12-13T02:01:05Z), not this row's landed `aabe60d` | half-fixed: right branch, wrong-commit sha |
| git26 wave232 | `READY: branch burst/t_2612122233167236fb @ 515968e... (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | own row — correct | `515968e353b54325358e1757e39c21c7df61283f` | YES — but git44's landing commit, not this row's landed `d2cbc61` | half-fixed: right branch, wrong-commit sha |
| git26 wave212 (for contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`, via `studies/git26-wave232-landing-1212.md:97`) | git21's row — wrong | `4a7c2e1` | NO (exit 128) | red, worst kind: wrong row + dead sha |

The progression stalled after the first step: branch identity was fixed by template discipline in wave232 and carried through wave247, wave251 and wave256, while sha identity still quotes whatever HEAD happened to be at freeze time instead of the branch head the READY note actually recorded. Under `superleader/land_gate.py:142-143` that sha would fail a prefix-match against this row's branch head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied to artefact text; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof). This cycle adds a second decay: wave256's subject could still be audited against its builder `513f869` in `--all`; wave256's own payload cannot — every cohort builder commit is absent in-clone, so the hub READY sha12 (NIC, E4) is the only surviving copy of the builder head and the brief does not relay it. This file's own READY stanza (§READY) follows the same freeze-HEAD pattern and labels it as such; the ranked lesson below is the fix queued since wave232, now proven on five consecutive payloads of this seat and extended with builder-ref retention.

## Findings

**F1 — PASS-EQUIV holds only in its weak form this wave; the stanza sha does not name this row's head.** Commit `85455dd9e824f91550d9049047f415602ef67268` is the only landed squash carrying `studies/git26-wave256-landing-1212.md` (1 file), is an ancestor of HEAD, and its blob `63f59c952894080a490a43735d303cdbc8cfe483` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all` (for any cohort row), so builder-bytes identity — proven for wave256's subject — is unreplayable here; and the payload's READY stanza (`studies/git26-wave256-landing-1212.md:226`) quotes `1d13db1`, git17's landing, as its `@` sha. Content landed with squash==HEAD identity; neither builder identity nor stanza-sha identity is this row's (E5, E6, E8).

**F2 — READY->done is 89.5% queue, 10.5% flip.** READY->commit 1703 s vs commit->done 200 s (B-point 1903 s). The timed cohort agrees on shape and tightens it: READY->commit n=9 spans only 1681-1734 s (median 1701 s) while commit->done median is 356.0 s (n=10). The near-constant READY->commit band is the sweep batching READYs that arrived across 238 s into a 211 s timed commit window; git26's leg sits on the cohort median despite the latest timed READY (E4, E6, E7, wave table).

**F3 — The 200 s is composition, not speed; git26 is minimum by position, the mirror of wave256.** Every quoted lag decomposes exactly as tail+dwell+flush (10/10 sums verified in the table). Position 9 pays tail 25 + flush 51 around the shared dwell 124 s; position 1 (git43) pays 236 + 124 + 0 = 360 s. Dwell is the wave's pacing number and is stable across waves (124 s here; 116 s wave256; 127 s wave251; 142 s wave247). No per-row lander-speed claim is made or needed.

**F4 — Order is exact in both clocks this wave, and row age is near-constant.** Commit order == done order 10/10, and READY order == done order 9/9 timed (0 inversions; git37 untimed for READY, its SEEN order matching its done position as SEEN only). Timed READY span 238 s -> timed done span 51 s = -187 s: at an exact READY-order flip, RANKING seats by READY->done ranks them by READY time reversed — git26 (latest timed READY, shortest lag 1903 s) to git43 (earliest READY, longest lag 2090 s). Filed->done tightens independently: 2955-3021 s for all 10 rows from a 24 s filing cluster. Both span differences must be quoted beside any lag comparison or the ranking reads as speed evidence it is not (wave256 form, `studies/git26-wave256-landing-1212.md:128`).

**F5 — First-try is a bounded negative, weaker than wave256's.** Exactly one landed squash names each cohort row in `--all`; the brief chain names no FIX note. Unlike wave256's subject — auditable to a single blob-equal builder commit `513f869` — no builder commit for any of the 10 rows survives in-clone and no subject branch ref remains, so restate rounds inside the branch and builder==squash identity are both invisible here. This is consistency with a first READY at squash granularity, never a per-row verdict (E8).

**F6 — The wrong-sha stanza defect has now repeated for five cycles, and builder auditability decayed underneath it.** Wave212 payload: wrong branch + dead sha. Wave232 payload: right branch + git44's sha. Wave247 payload: right branch + a Feed commit's sha. Wave251 payload: right branch + its own parent `fead2d08`. Wave256 payload (this subject): right branch + freeze HEAD `1d13db1` (git17's landing) — and this cycle the builder commits that wave256's audit relied on are gone from the clone, so the defect can no longer even be graded against a builder head after landing. Prose honesty (the freeze-HEAD parenthetical) does not save a parser, and template discipline alone has not fixed the sha half in four further cycles. The queued fix — generate the stanza from the builder head after the builder commit exists, and retain the builder ref (or relay its sha in the brief) so the landed payload stays auditable — would still be red on this payload, which is exactly why it must exist (E5, E8).

**F7 — Zero->refill repeats on a shrinking clock.** This flip 04:47:32Z -> probes 04:50:16Z (164 s after the last flip) + 04:52:22Z (OPEN=0 each) -> this study row filed 04:54:59Z, 157 s after probe 2 (126 s between probes; 447 s flip->filing). Same shape as wave256 (probe2 +189 s to filing) and wave251 (+195 s), now faster. A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — generate the payload READY stanza from the builder head after the builder commit exists, and enforce it with a red test scanning every landed payload (branch row-id == landed commit's subject row, quoted sha == that row's builder/branch head).** This payload passes a resolve check (`1d13db1` exists, an ancestor) and still fails: it is git17's landing. Its four predecessors failed the same test in four different ways (builder's parent; Feed sha; git44's sha; wrong branch + dead sha), and this cycle no builder commit survives in-clone for any cohort row, so the stanza cannot even be graded post-hoc. First testable step: read the landed blob's stanza, assert branch row == commit-subject row and sha prefix-matches the landed commit's parent chain builder head where retained (lesson 3), red on `1d13db1` here, green on a correct stanza. Queued since wave232 (`studies/git26-wave232-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut proves template discipline fixed the branch half and left the sha half untouched for four more cycles while auditability decayed. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Quote the span difference and order beside every wave lag comparison: timed READY span 238 s -> done span 51 s = -187 s on 9 timed seats (git37 SEEN-only), flips in exact READY order (0 inversions) and exact commit order (10/10) — so git26's 1903 s (latest timed READY, shortest lag, 9th done) is position arithmetic, not speed, the mirror of wave256's position-1 maximum.** Price READY->commit (1703 s, 89.5%) separately from commit->done (200 s) in the same breath (F2, F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Retain builder refs in-clone and relay the READY sha12 with its second on every fill brief.** PASS-EQUIV's strong form (builder blob == landed blob) was provable for wave256's subject (`513f869` in `--all`) and is unprovable for all 10 rows this wave: `--all` grep per row returns the squash only, no branch ref survives. Hub note seconds are still dropped by `notes_of` (`burst/supervisor.py:102-107`), so READY->done stays a band [200 s, 1903 s] and the builder head exists only in the NIC hub READY note. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED and the brief relay carries the READY sha12, red today on both shapes. | 5 | 5 | 4 | 4 | 4 | **22** |
| 4 | **Report every wave lag as tail+dwell+flush, never as per-seat speed.** Position 9's 200 s and position 1's 360 s differ only by queue composition (25 s tail, 124 s shared dwell, 51 s flush vs 236 s tail, 0 s flush); git26's 200 s is 25+124+51. Pooling them into a seat ranking punishes queue position (F3). | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at 04:50:16Z + 04:52:22Z (OPEN=0), refill row filed 04:54:59Z = +157 s after probe 2 (wave256: +189 s; wave251: +195 s). A growing probe->filing leg is a queue alarm even when landings look fast (F7). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — the post-commit stanza generation + own-row/own-head checker (24, ties lesson 2 on total and wins on recurrence evidence).** It is the only lesson this cut adds new evidence for: the defect has now survived five cycles on one seat, mutating from wrong-branch+dead-sha to right-branch+wrong-commit-sha four times, and this cycle with the builder refs gone from the clone, so neither a resolve-only check nor prose honesty catches it and post-hoc grading itself decays. Lesson 2 (24) prices the span/order arithmetic that makes git26's minimum lag a position effect and the READY->commit leg that dominates READY->done; lesson 3 (22) restores strong-form auditability and unbands every future cut; lessons 4-5 are the reporting rules that keep wave positions and refill latency from being misread while those fixes land.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 04:15:49Z instant is one combined brief relay for SEEN+READY — if it stamps SEEN rather than READY, the B-point 1903 s becomes a ceiling and the true READY->flip shrinks toward the 200 s floor. Both readings are stated; the band [200 s, 1903 s] survives either.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->READY leg (1118 s) therefore bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The wrong-commit sha in the payload stanza (E5/F1, F6) is builder-side template carryover (freeze HEAD quoted as `@` sha, honestly labelled; this file's own §READY does the same and says so); whether the hub READY note at push carried the correct builder head is NIC, and no builder commit survives in-clone to check (E8). The artefact finding stands regardless: what main carries names git17's landing.
- First-try is a bounded negative at squash granularity only; builder-side restates and hub-side FIX rounds without a new squash commit would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 10-seat cohort is this brief's allocation; one seat (git37) quotes a SEEN second but no READY second, so READY-leg cohort statistics are n=9, never n=10. Other rows landed in the same cycle (fill25's 25 rows) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10b brief: 10-seat allocation; git26 `done_at` 04:47:32Z with SEEN+READY 04:15:49Z -> LANDED; git37 SEEN 04:29:14Z, READY per notes; sibling flips 04:46:41Z-04:47:36Z; probes 04:50:16Z + 04:52:22Z OPEN=0 each; scoped-landed >=1239 (cycle259) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed squash `85455dd9e824f91550d9049047f415602ef67268` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 04:44:12Z, parent `13179f8`, 1 file, blob `63f59c95` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Payload blob `studies/git26-wave256-landing-1212.md:226` — READY stanza text inside the landed commit (branch `burst/t_261213035711445552` @ `1d13db1`, freeze-HEAD parenthetical) | 2026-12-13 | tool (60d) | E5, F1, F6, hygiene |
| S4 | `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` — git17 wave255 landing commit (subject "SL-GOAL study git17-wave255-landing-1212 [fill23]", row `t_261213034221b26213`), committer 2026-12-13T03:59:20Z; ancestor of squash `85455dd` | 2026-12-13 | tool (60d) | E5, F6 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 3 |
| S6 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:142-143` — READY sha prefix-match against branch head | 2026-12-13 | tool (60d) | E5, hygiene, lesson 1 |
| S7 | Cohort squashes (git43 `ead2a1a` ... git37 `aa0879d`, 10 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 04:40:41Z-04:44:37Z, one file each, one squash per row, zero builder commits in `--all`, zero surviving branch refs | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F3, F4, F5 |
| S8 | `studies/git26-wave256-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut and this row's subject payload: half-fixed stanza at freeze HEAD, strong-form PASS-EQUIV via builder `513f869`, wave256 tail+dwell+flush table | 2026-12-13 | tool (60d) | Hygiene contrast, F3, F5, F6 |
| S9 | `studies/git37-wave256-landing-1212.md` (git37, 2026-12-13) — SEEN-without-READY-second form: SEEN stated separately, READY existence only, branch ref surviving that cycle (contrast E8 here) | 2026-12-13 | tool (60d) | E4 (git37 leg), F4, F5 |
| S10 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof | 2026-12-11 | tool (60d) | E5, lesson 1 |
| S11 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_261213035711445552` -> 2026-12-13T03:57:11Z; `t_2612130454595bf942` -> 2026-12-13T04:54:59Z | 2026-12-10 | method (2y) | E1, E10 |
| S12 | `tools/study_freshness_check.py:1-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10, S12 = 11 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10); S11 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave259b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave259b-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave259b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213035711445552 --oneline` (exactly the squash, no builder/FIX commit — E8); `git rev-parse 85455dd:studies/git26-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave256-landing-1212.md`; `git merge-base --is-ancestor 85455dd HEAD` (exit 0); `git show -s --format=%s 1d13db1cf8d2` names git17's landing, not this row (hygiene)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:05:37Z at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave259b-landing-1212.md
42
# >=5 dated sources verified (11 dated tool sources S1-S10,S12 + 1 method S11, 12 Sources rows); checker measured 42 pre-paste, forty-five re-measured on the final file state

$ python3 tools/study_freshness_check.py studies/git26-wave259b-landing-1212.md
studies/git26-wave259b-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
# passes: dated lines inside the 60-day tool threshold at the 2026-12-13 reference

$ git log --all --grep=t_261213035711445552 --oneline
85455dd SL-GOAL study git26-wave256-landing-1212 [fill22b] (burst agent git26, row t_261213035711445552)
# exactly one landed squash names the subject row; no builder or FIX commit in-clone -> first-try bounded negative at squash granularity (E8, F5)

$ git rev-parse 85455dd9e824f91550d9049047f415602ef67268:studies/git26-wave256-landing-1212.md ; git rev-parse HEAD:studies/git26-wave256-landing-1212.md
63f59c952894080a490a43735d303cdbc8cfe483
63f59c952894080a490a43735d303cdbc8cfe483
# PASS-EQUIV weak form: landed blob == HEAD blob (F1); merge-base --is-ancestor 85455dd HEAD exit 0

$ git show -s --format=%s 1d13db1cf8d2bb3e50d01ff4877ab7eac604b889
SL-GOAL study git17-wave255-landing-1212 [fill23] (burst agent git17, row t_261213034221b26213)
# hygiene: the payload stanza's quoted sha is git17's landing (freeze HEAD), not this row's (E5, F1, F6)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 185.41s (0:03:05)
# suite result on this file state; this row adds one studies file and no code
```

Arithmetic spot-checks (stdlib `datetime`, checker sub-agent this run): filed->SEEN+READY 1118 s PASS; SEEN+READY->commit 1703 s PASS; commit->done 200 s PASS; READY->done 1903 s PASS; filed->done 3021 s PASS; dwell 124 s PASS; git26 lag = tail 25 + dwell 124 + flush 51 = 200 s PASS — all match §Stage durations and the wave table.

## READY

READY: branch `burst/t_2612130454595bf942` @ `aa0879d1fec5106a736b54768d82127ce755d83f` (HEAD at this row's freeze; this worktree's only staged file is `studies/git26-wave259b-landing-1212.md`). Subject landed sha `85455dd9e824f91550d9049047f415602ef67268` (git-measured, ancestor of HEAD, blob-equal to HEAD; no builder commit in-clone). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave259b-landing-1212.md (new — this file only)
