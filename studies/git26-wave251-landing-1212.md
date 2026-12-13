# git26 wave251 landing 1212: subject row t_261213015208be0670 done 02:29:27Z — READY->commit 800 s of READY->LANDED 978 s, position 10 of 22, first-try bounded negative; payload READY stanza names the right branch and a Feed commit sha (third cycle of the half-fixed stanza)

Study date: 2026-12-13

Slug: `git26-wave251-landing-1212` · Seat: git26 · This row: `t_26121302363561f1b6` (SL-GOAL fill22, cycle251 replacement, filed 2026-12-13T02:36:35Z by row-id decode) · Subject row: `t_261213015208be0670` (SL-GOAL fill21, cycle247 replacement — the row that wrote `studies/git26-wave247-landing-1212.md`; hub `done_at` 2026-12-13T02:29:27Z per this row's brief) · Landed sha: `aabe60d65153ffbe56a6996382dde5bff3d4ffa0` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git26-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave251-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), absent from every commit (`git log --all --oneline -- studies/git26-wave251-landing-1212.md` -> 0 lines), and no other seat's wave251 file exists in this tree (`ls studies | grep -c wave251` -> 0 before the write). The fill22 brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git26-wave247-landing-1212.md:15` and `studies/git44-wave244-landing-1212.md:17`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave251-landing-1212.md` answering one question: seat git26's just-landed row `t_261213015208be0670` — the fill21 row that wrote `studies/git26-wave247-landing-1212.md` — flipped done at 2026-12-13T02:29:27Z, position 10 of the 22 seats zeroed by the burst_lander sweep (done window 02:29:07Z-02:29:52Z; leader probes 02:30:39Z + 02:33:20Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency split at measured tiers, first-try vs FIX-rounds, its place in the 22-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git26-wave247-landing-1212.md` (2026-12-13), whose payload is this row's subject, and `studies/git26-wave232-landing-1212.md` (2026-12-13) before it. The gaps only this file fills: (1) the subject payload is the wave247 cut itself, so its READY stanza (`studies/git26-wave247-landing-1212.md:215`) can be graded against its landed commit `aabe60d` — right branch again, but the quoted sha is a Feed commit, not this row's head, the third cycle of the half-fixed defect; (2) the 22-seat cohort is replayable in git (three seats are non-study rows), and commit order == flip order at every position; (3) READY->commit (800 s) still dominates READY->LANDED (978 s) at 81.8%, but the cohort READY->commit band is now wide (116-918 s) because READYs span 888 s while commits compress into 86 s.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (freeze `date -u` in §CHECK output). Subject commit `aabe60d65153ffbe56a6996382dde5bff3d4ffa0` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `2c1ba68aace1395100b95df1462e47fb98cef79b`, committer 2026-12-13T02:26:29Z, 1 file changed (+219) exactly `studies/git26-wave247-landing-1212.md`, blob `c9e95cafcec7ac1e4692fdb8a73fed4c24b99163` equals HEAD's blob for that path; exactly one commit in `--all` names the subject row id. All 22 allocated rows resolve the same way (1 commit each, commit window 02:25:34Z-02:27:00Z, 1 file each). Brief relays (tier B): SEEN+READY 02:13:09Z, hub LANDED/done 02:29:27Z; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125 (cycle251). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and all 22 cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode both row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->flip as tail+dwell+flush; (4) grade the payload's READY stanza and header against the landed commit; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED split 800 s + 178 s = 978 s at stated tiers, never relabelled; first-try stated as a bounded negative; cohort table complete 22/22 with order preservation measured; payload-stanza finding stated with its source file:line; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_261213015208be0670` — the fill21 row that wrote `studies/git26-wave247-landing-1212.md` — was seen green with a READY at 2026-12-13T02:13:09Z (brief relay), landed as commit `aabe60d` at 02:26:29Z, and flipped done at 02:29:27Z, position 10 of 22 seats zeroed by the wave251 sweep. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The landed content is stable on main (commit `aabe60d65153ffbe56a6996382dde5bff3d4ffa0`, ancestor of HEAD, blob-equal, the only commit naming the row). READY->LANDED is 978 s at brief tier, decomposing into READY->commit 800 s (81.8%, brief->git) + commit->flip 178 s (git->brief); in-clone the honest band is [178 s, 978 s] because hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. First-try is a bounded negative (one commit names the row; no FIX in the brief chain). The payload's READY stanza names the correct branch (`burst/t_261213015208be0670`, `studies/git26-wave247-landing-1212.md:215`) — but quotes `325df533`, a Feed commit, honestly labelled as freeze HEAD in its parenthetical; a machine parser would read an unrelated commit as this row's READY sha. This is the third cycle in which the branch is right and the sha is not this row's head. Cohort: order preserved 22/22, git26 at position 10 in both commit and flip order, its 178 s lag = tail 31 + dwell 127 + flush 20.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:52:08Z (D, row-id decode `t_261213015208be0670`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for any seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- SEEN + READY (combined relayed instant): 2026-12-13T02:13:09Z (B, this row's brief; form `burst/supervisor.py:537-538`)
- Landed commit `aabe60d`: 2026-12-13T02:26:29Z (M, committer 2026-12-12T21:26:29-05:00)
- Wave251 flip window: 2026-12-13T02:29:07Z-02:29:52Z (B, 22 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T02:29:27Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T02:36:35Z (D, row-id decode `t_26121302363561f1b6`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:52:08Z | D (decode `t_261213015208be0670`) | Filing instant; filed->LANDED row age 2239 s | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill22 brief relays no claim second) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | combined relayed instant 2026-12-13T02:13:09Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when ahead + pushed + pytest rc 0) | B (brief) + M (form) | The row produced commits, pushed, and passed pytest; filed->SEEN+READY = 1261 s | Separate SEEN and READY seconds (one combined relay); the pytest tail line itself; the READY sha12 the hub recorded |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_261213015208be0670 @ 325df5331888150e7be391e2b932b7100c932c67 (HEAD at this row's freeze; ...)` (`studies/git26-wave247-landing-1212.md:215`) | A (text M; identity graded M) | Branch names this row (correct — half-fixed since wave212); sha `325df533` resolves but is a Feed commit (2026-12-13T02:01:05Z, subject "Feed: 4 planned briefs filed as board rows, 0 dropped"), not this row's landed `aabe60d`; the parenthetical honestly labels it freeze HEAD | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side |
| E6 | Landed commit = pushed tip | `aabe60d65153ffbe56a6996382dde5bff3d4ffa0`, committer 2026-12-13T02:26:29Z, parent `2c1ba68`, 1 file +219, ancestor of HEAD, blob `c9e95caf` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); SEEN+READY -> commit = 800 s (with E4, B+M) | The push second itself; the builder-side commit split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T02:29:27Z | B (brief) | Flip instant; commit->flip = 178 s (E6+E7); position 10/22 | The sha it quotes (NIC; must equal `aabe60d65153` prefix — exactly one commit carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213015208be0670` = 1 line, this run); no FIX in the brief chain | M (bounded negative) | First-try CONSISTENCY in clone; landed with no send-back commit | A per-row first-try verdict for the hub chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 10 of 22 in wave251 (commit order and flip order agree 22/22) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 178 s = tail 31 + dwell 127 + flush 20 | Why the wave held 22 rows; rows outside this allocation |
| E10 | Zero->refill context | probes 02:30:39Z + 02:33:20Z (OPEN=0, B); this study row filed 02:36:35Z (D) | B + D | Replacement-driven refill: study row filed 195 s after probe 2; first probe read 72 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-13T01:52:08Z -> 2026-12-13T02:13:09Z | **1261 s = 21m01s** | D (E1 + E4) |
| SEEN+READY -> landed commit | 02:13:09Z -> 02:26:29Z | **800 s = 13m20s** | D (E4 B + E6 M) |
| SEEN+READY -> LANDED note | 02:13:09Z -> 02:29:27Z | **978 s = 16m18s** | D (E4 + E7, B point) |
| commit -> LANDED note | 02:26:29Z -> 02:29:27Z | **178 s = 2m58s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 2026-12-13T01:52:08Z -> 2026-12-13T02:29:27Z | **2239 s = 37m19s** | D (E1 + E7) |
| READY -> LANDED | **in-clone band [178 s, 978 s]; B-point 978 s** | floor = commit->flip; ceiling = brief-relayed SEEN+READY instant -> flip; width 800 s = SEEN+READY -> commit | D (E4 + E6 + E7) |

READY->commit is 81.8% of READY->LANDED (800/978). That leg is the push+land queue between READY text and the landed squash — reported as its own leg, never pooled into the flip lag. The band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and E4 is one combined relayed instant, not two hub seconds.

## Wave table — 02:25Z commit cluster replayed from `main`, joined to the 22 quoted flips

Tier M commit columns replayed this run at HEAD `fead2d08`; tier B flip/READY seconds are this row's fill22 brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. `n/p` = the brief quotes no SEEN+READY second for that seat.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git42 | `t_2612130152146991d6` | `13540f5` | 02:25:34 | 02:29:07 | 213 | 86 + 127 + 0 |
| 2 | git49 | `t_2612130152164b9cb9` | `fce19d0` | 02:25:42 | 02:29:09 | 207 | 78 + 127 + 2 |
| 3 | git23 | `t_261213015205048f74` | `41a098b` | 02:25:53 | 02:29:11 | 198 | 67 + 127 + 4 |
| 4 | git24 | `t_2612130152060a681e` | `f31ebdc` | 02:26:01 | 02:29:14 | 193 | 59 + 127 + 7 |
| 5 | git21 | `t_261213013645f3ea8f` | `391268f` | 02:26:07 | 02:29:16 | 189 | 53 + 127 + 9 |
| 6 | git22 | `t_26121301520399a330` | `f50927d` | 02:26:19 | 02:29:18 | 179 | 41 + 127 + 11 |
| 7 | git30 | `t_261213015210923074` | `c3e952e` | 02:26:22 | 02:29:20 | 178 | 38 + 127 + 13 |
| 8 | git18 | `t_26121302010015c850` | `a8822c4` | 02:26:24 | 02:29:22 | 178 | 36 + 127 + 15 |
| 9 | git28 | `t_261213020106435711` | `2c1ba68` | 02:26:26 | 02:29:24 | 178 | 34 + 127 + 17 |
| 10 | **git26 (this seat)** | **`t_261213015208be0670`** | **`aabe60d`** | **02:26:29** | **02:29:27** | **178** | **31 + 127 + 20** |
| 11 | git16 | `t_26121301515606cbfc` | `4b4c063` | 02:26:31 | 02:29:29 | 178 | 29 + 127 + 22 |
| 12 | git12 | `t_2612130151503aa8ea` | `8e5d3f8` | 02:26:34 | 02:29:31 | 177 | 26 + 127 + 24 |
| 13 | git15 | `t_26121301515569d7c1` | `593f961` | 02:26:36 | 02:29:33 | 177 | 24 + 127 + 26 |
| 14 | git20 | `t_26121301520178c0f5` | `f547624` | 02:26:40 | 02:29:35 | 175 | 20 + 127 + 28 |
| 15 | git14 | `t_2612130151534ebb4f` | `73a16af` | 02:26:43 | 02:29:37 | 174 | 17 + 127 + 30 |
| 16 | git17 | `t_26121301515821bb65` | `2c82c76` | 02:26:45 | 02:29:39 | 174 | 15 + 127 + 32 |
| 17 | git19 | `t_26121301520055bc3e` | `8f35816` | 02:26:48 | 02:29:42 | 174 | 12 + 127 + 35 |
| 18 | git11 | `t_261213015148afed05` | `9b32b85` | 02:26:50 | 02:29:44 | 174 | 10 + 127 + 37 |
| 19 | git13 | `t_261213015152640e84` | `20f07ba` | 02:26:52 | 02:29:46 | 174 | 8 + 127 + 39 |
| 20 | git5 | `t_261213021606e5c389` | `4b5d5ae` | 02:26:54 | 02:29:48 | 174 | 6 + 127 + 41 |
| 21 | git29 | `t_261213021028b2a450` | `55b3ee0` | 02:26:57 | 02:29:50 | 173 | 3 + 127 + 43 |
| 22 | git50 | `t_2612130210553c04f3` | `50e7c3a` | 02:27:00 | 02:29:52 | 172 | 0 + 127 + 45 |

Derived wave numbers (all stdlib, this run): commit span **86 s** (02:25:34Z-02:27:00Z), flip span **45 s** (02:29:07Z-02:29:52Z), dwell (last commit -> first flip) **127 s**; commit->flip lags n=22, min 172 s, max 213 s, mean 181.2 s, median 177.5 s; order preservation **22/22** (commit order == flip order at every position); lags decrease in commit order because the flip window (45 s) is shorter than the commit window (86 s). READY->commit lags (B+M, n=19 seats with a quoted SEEN+READY second; git5/git18/git28 quote none): min 116 s, max 918 s, mean 700.4 s, median 751 s — git26's 800 s sits above the median. READY->LANDED (B, n=19): min 288 s, max 1131 s, mean 882.4 s, median 928 s. The wide READY->commit band is a spread effect, not a speed effect: the 19 quoted READYs span 02:10:16Z-02:25:04Z (888 s) while their commits compress into 86 s, so late READYs (git29 223 s, git50 116 s) necessarily show short legs.

Cross-wave comparison (same decomposition): wave251 — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s; wave247 (`studies/git26-wave247-landing-1212.md`, 2026-12-13) — commit span 89 s, flip span 61 s, dwell 142 s, lags 203-231 s; wave232 (`studies/git26-wave232-landing-1212.md`, 2026-12-13) — commit span 34 s, flip span 13 s, dwell 136 s, lags 149-170 s. Dwell is stable across waves (127-142 s); the per-row spread inside a wave is queue composition (tail+flush), not seat speed.

## READY hygiene — this payload's stanza, against its own subject's stanza one cycle earlier

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `fead2d08`, with the branch naming the row whose payload it rides (`superleader/land_gate.py:139-143` prefix-match against branch head). The subject payload is `studies/git26-wave247-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Resolves? | Verdict |
|---|---|---|---|---|---|
| **git26 wave247 (subject payload)** | `READY: branch burst/t_261213015208be0670 @ 325df5331888... (HEAD at this row's freeze; ...)` (`studies/git26-wave247-landing-1212.md:215`) | **own row — correct** | `325df5331888150e7be391e2b932b7100c932c67` | YES — but a Feed commit (2026-12-13T02:01:05Z), not this row's landed `aabe60d` | **half-fixed, third cycle: right branch, wrong-commit sha. The parenthetical honestly labels it freeze HEAD, so no false claim is made in prose — but a machine parser taking the sha at face reads an unrelated commit as this row's READY head** |
| git26 wave232 (subject's subject) | `READY: branch burst/t_2612122233167236fb @ 515968e... (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | own row — correct | `515968e353b54325358e1757e39c21c7df61283f` | YES — but git44's landing commit, not this row's landed `d2cbc61` | half-fixed: right branch, wrong-commit sha (`studies/git26-wave247-landing-1212.md:110`) |
| git26 wave212 (subject's subject's subject, for contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`, via `studies/git26-wave232-landing-1212.md:97`) | git21's row — wrong | `4a7c2e1` | NO (exit 128) | red, worst kind: wrong row + dead sha |

The progression stalled after the first step: branch identity was fixed by template discipline in wave232 and carried into wave247, while sha identity still quotes whatever HEAD happened to be at freeze time instead of the branch head the READY note actually recorded. Under `superleader/land_gate.py:139-143` that sha would fail a prefix-match against this row's branch head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied to artefact text; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof).

## Findings

**F1 — PASS-EQUIV holds; the stanza sha does not name this row's head.** Commit `aabe60d65153ffbe56a6996382dde5bff3d4ffa0` is the only commit in `--all` carrying `studies/git26-wave247-landing-1212.md` (1 file, +219), is an ancestor of HEAD, and its blob `c9e95cafcec7ac1e4692fdb8a73fed4c24b99163` equals HEAD's blob — the landed bytes are exactly what main carries. But the payload's READY stanza (`studies/git26-wave247-landing-1212.md:215`) quotes `325df533`, a Feed commit, as its `@` sha. Content landed first-try; the stanza's sha identity was never this row's (E5, E6).

**F2 — READY->LANDED is 82% queue, 18% flip.** READY->commit 800 s vs commit->flip 178 s. The cohort agrees on shape if not width: READY->commit median 751 s across 19 quoted seats, commit->flip median 177.5 s across 22. The wide READY->commit band (116-918 s) is the sweep batching READYs that arrived across 888 s into an 86 s commit window; git29/git50, READY seconds before the sweep, show 223 s/116 s legs for the same queue (E4, E6, E7, wave table).

**F3 — The 178 s is composition, not speed.** Every quoted lag decomposes exactly as tail+dwell+flush (22/22 sums verified in the table). Position 10 pays tail 31 + flush 20 around the shared dwell 127 s; position 1 pays 86 + 127 + 0 = 213 s. Dwell is the wave's pacing number and is stable across waves (136 s wave232, 142 s wave247, 127 s here). No per-row lander-speed claim is made or needed.

**F4 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the brief chain names no FIX note; the row landed. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here (`studies/git26-wave247-landing-1212.md:123` rule).

**F5 — The wrong-sha stanza defect has now repeated for three cycles, and it is machine-visible.** Wave212 payload: wrong branch + dead sha. Wave232 payload: right branch + git44's sha. Wave247 payload (this subject): right branch + a Feed commit's sha. Prose honesty (the freeze-HEAD parenthetical) does not save a parser, and template discipline alone has not fixed the sha half in two further cycles. The fix queued since wave232 — a checker that parses the stanza and asserts branch-row == commit-subject-row and sha == landed/branch head — would still be red on this payload, which is exactly why it must exist (E5).

**F6 — Zero->refill repeats on a ~3 minute clock.** Flip 02:29:27Z -> probe 02:30:39Z (72 s, OPEN=0) + probe 02:33:20Z (233 s, OPEN=0) -> this study row filed 02:36:35Z, 195 s after probe 2 (161 s between probes). Same shape as wave247 (probe2 +193 s to filing) and wave232 (probe +139 s to filing). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload for a READY stanza and fails when the branch row-id does not match the landed commit's subject row, or the quoted sha is not that row's branch head / landed commit (resolve-only is not enough).** This payload passes a resolve check (`325df533` exists) and still fails: it is a Feed commit. Its two predecessors failed the same test in two different ways (git44's sha; wrong branch + dead sha), so the defect is proven recurrent across three cycles on this seat alone. First testable step: read the landed blob's stanza, assert branch row == commit-subject row and sha prefix-matches the landed commit; red on `325df533` here, green on a correct stanza. Queued since wave232 (`studies/git26-wave232-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut proves template discipline fixed the branch half and left the sha half untouched for two more cycles. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Price READY->commit separately from commit->flip in every wave record, and report the READY spread beside it.** READY->commit is 81.8% of READY->LANDED here (800/978 s; cohort median 751 s, band 116-918 s over 19 quoted seats) and is sweep cadence, not seat work. The band width is explained by the 888 s READY spread compressed into an 86 s commit window — pooling READY->LANDED hides both the queue leg that gates refill and the spread that explains the band (F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Publish the hub note seconds (`at`) in the wave/lands record.** READY->LANDED is still a band [178 s, 978 s] here because `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. With hub seconds published, F2's split becomes two hub-read points instead of a B+M derivation, and the claim/BURST-404 legs (NIC here, E2/E3) become relayable for every seat. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today on `notes_of`'s output shape. | 5 | 5 | 5 | 4 | 3 | **22** |
| 4 | **Report every wave lag as tail+dwell+flush, never as per-seat speed.** Position 1's 213 s and position 22's 172 s differ only by queue composition (86 s tail, 127 s shared dwell, 0-45 s flush); git26's 178 s at position 10 is 31+127+20. Pooling them into a seat ranking punishes queue position (F3). | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +72 s/+233 s after this flip, refill row filed +195 s after probe 2 (wave247: +193 s; wave232: +139 s). A growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — the READY-stanza own-row/own-head checker (23, ties lesson 2 on total and wins the G tiebreak 5 vs 4).** It is the only lesson this cut adds new evidence for: the defect has now survived three cycles on one seat, mutating from wrong-branch+dead-sha to right-branch+wrong-commit-sha twice, so neither a resolve-only check nor prose honesty catches it. Lesson 2 (23) prices the sweep leg that dominates READY->LANDED and explains its band by the READY spread; lesson 3 (22) unbands every future cut; lessons 4-5 are the reporting rules that keep wave positions and refill latency from being misread while those fixes land.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 02:13:09Z instant is one combined brief relay for SEEN+READY — if it stamps SEEN rather than READY, the B-point 978 s becomes a ceiling and the true READY->flip shrinks toward the 178 s floor. Both readings are stated; the band [178 s, 978 s] survives either.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->READY leg (1261 s) therefore bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The wrong-commit sha in the payload stanza (E5/F1) is builder-side template carryover (freeze HEAD quoted as `@` sha, honestly labelled); whether the hub READY note at push carried the correct branch head is NIC. The artefact finding stands regardless: what main carries names a Feed commit.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 22-seat cohort is this brief's allocation; other rows landed in the same cycle carry no quoted flips here and are not folded into the wave statistics. Three seats quote no SEEN+READY second, so READY-leg cohort statistics are n=19, never n=22.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief: 22-seat allocation; git26 `done_at` 02:29:27Z with SEEN+READY 02:13:09Z -> LANDED; sibling flips 02:29:07Z-02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0 each; scoped-landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed commit `aabe60d65153ffbe56a6996382dde5bff3d4ffa0` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 02:26:29Z, parent `2c1ba68`, 1 file +219, blob `c9e95caf` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Payload blob `studies/git26-wave247-landing-1212.md:215` — READY stanza text inside the landed commit (branch `burst/t_261213015208be0670` @ `325df533`, freeze-HEAD parenthetical) | 2026-12-13 | tool (60d) | E5, F1, F5, hygiene |
| S4 | `325df5331888150e7be391e2b932b7100c932c67` — Feed landing commit (subject "Feed: 4 planned briefs filed as board rows, 0 dropped"), committer 2026-12-13T02:01:05Z | 2026-12-13 | tool (60d) | E5, F1 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 3 |
| S6 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:139-143` — READY sha prefix-match against branch head | 2026-12-13 | tool (60d) | E5, hygiene, lesson 1 |
| S7 | Cohort commits (git42 `13540f5` ... git50 `50e7c3a`, 22 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 02:25:34Z-02:27:00Z, one file each, one commit per row | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F3 |
| S8 | `studies/git26-wave247-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut and this row's subject payload: half-fixed stanza at git44's sha, wave247 tail+dwell+flush table | 2026-12-13 | tool (60d) | Hygiene contrast, F3, F5 |
| S9 | `studies/git26-wave232-landing-1212.md` (git26, 2026-12-13) — the cut before that: right branch + git44's sha, wave212 wrong-row stanza pinned | 2026-12-13 | tool (60d) | Hygiene contrast, F5 |
| S10 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof | 2026-12-11 | tool (60d) | E5, lesson 1 |
| S11 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_261213015208be0670` -> 2026-12-13T01:52:08Z; `t_26121302363561f1b6` -> 2026-12-13T02:36:35Z | 2026-12-10 | method (2y) | E1, E10 |
| S12 | `tools/study_freshness_check.py:1-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10, S12 = 11 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10); S11 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave251-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave251-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213015208be0670 --oneline` (1 line); `git rev-parse aabe60d:studies/git26-wave247-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave247-landing-1212.md`; `git merge-base --is-ancestor aabe60d HEAD` (exit 0); `git show -s --format=%s 325df533` names a Feed commit, not this row (hygiene)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:04:07Z at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave251-landing-1212.md
43
# >=5 dated sources verified (11 dated tool sources S1-S10,S12 + 1 method S11); count re-measured on the final file state

$ python3 tools/study_freshness_check.py studies/git26-wave251-landing-1212.md
studies/git26-wave251-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
# passes: dated lines inside the 60-day tool threshold at the 2026-12-13 reference

$ git log --all --grep=t_261213015208be0670 --oneline
aabe60d SL-GOAL study git26-wave247-landing-1212 [fill21] (burst agent git26, row t_261213015208be0670)
# exactly one commit names the subject row -> first-try bounded negative (E8, F4)

$ git rev-parse aabe60d:studies/git26-wave247-landing-1212.md ; git rev-parse HEAD:studies/git26-wave247-landing-1212.md
c9e95cafcec7ac1e4692fdb8a73fed4c24b99163
c9e95cafcec7ac1e4692fdb8a73fed4c24b99163
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ git show -s --format=%s 325df5331888
Feed: 4 planned briefs filed as board rows, 0 dropped
# hygiene: the payload stanza's quoted sha is a Feed commit, not this row's (E5, F1)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 153.43s (0:02:33)
# suite result on the final file state; this row adds one studies file and no code
```

Arithmetic spot-checks (stdlib `datetime`, this run): filed->SEEN+READY 1261 s; SEEN+READY->commit 800 s; commit->flip 178 s; READY->LANDED 978 s; filed->flip 2239 s; git26 lag = tail 31 + dwell 127 + flush 20 = 178 s — all match §Stage durations and the wave table.

## READY

READY: branch `burst/t_26121302363561f1b6` @ `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (HEAD at this row's freeze; this worktree's only staged file is `studies/git26-wave251-landing-1212.md`). Subject landed sha `aabe60d65153ffbe56a6996382dde5bff3d4ffa0` (git-measured, ancestor of HEAD, blob-equal). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave251-landing-1212.md (new — this file only)
