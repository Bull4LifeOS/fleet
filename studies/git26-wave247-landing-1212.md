# git26 wave247 landing 1212: subject row t_2612122233167236fb done 01:45:08Z — READY->commit 804 s of READY->LANDED 1013 s, position 17 of 21, first-try bounded negative; payload READY stanza names the right branch head-freeze sha (git44's commit)

Study date: 2026-12-13

Slug: `git26-wave247-landing-1212` · Seat: git26 · This row: `t_261213015208be0670` (SL-GOAL fill21, cycle247 replacement, filed 2026-12-13T01:52:08Z by row-id decode) · Subject row: `t_2612122233167236fb` (SL-GOAL fill5d, cycle232 replacement — the row that wrote `studies/git26-wave232-landing-1212.md`; hub `done_at` 2026-12-13T01:45:08Z per this row's brief) · Landed sha: `d2cbc61d23d204de2696c5e953af185bb55250dc` (git-measured this run; on `main`, ancestor of HEAD at this freeze)

FILES: studies/git26-wave247-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave247-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), absent from every commit (`git log --all --oneline -- studies/git26-wave247-landing-1212.md` -> 0 lines), and no other seat's wave247 file exists in this tree (`ls studies | grep -c wave247` -> 0 before the write; 761 study files total). The fill21 brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git44-wave244-landing-1212.md:17` and `studies/git26-wave232-landing-1212.md:15`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave247-landing-1212.md` answering one question: seat git26's just-landed row `t_2612122233167236fb` — the fill5d row that wrote `studies/git26-wave232-landing-1212.md` — flipped done at 2026-12-13T01:45:08Z, position 17 of the 21 seats zeroed by the burst_lander sweep (done window 01:44:18Z-01:45:19Z; leader probes 01:46:06Z + 01:48:55Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency split at measured tiers, first-try vs FIX-rounds, its place in the 21-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git26-wave232-landing-1212.md` (2026-12-13) and the fill5d sibling `studies/git44-wave244-landing-1212.md` (2026-12-13), the latter auditing the same fill5d cohort one cycle earlier. The gaps only this file fills: (1) the subject is this seat's own wave232 payload landing in the much larger 21-seat wave247 sweep, so a full-cohort cohort table (not 5 seats) is measurable; (2) the payload's READY stanza (`studies/git26-wave232-landing-1212.md:206`) names the *correct* branch this time but quotes git44's freeze-HEAD sha `515968e` — the wrong-row defect of its own subject (`:349` there, another seat's branch + dead sha) is half-fixed and half-carried; (3) READY->commit (804 s) dominates READY->LANDED (1013 s) at 79%, a leg prior cuts could only band.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df5331888150e7be391e2b932b7100c932c67` (freeze `date -u` in §CHECK output). Subject commit `d2cbc61d23d204de2696c5e953af185bb55250dc` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `d382ce4`, committer 2026-12-13T01:41:39Z, 1 file changed (+210) exactly `studies/git26-wave232-landing-1212.md`, blob `95a87c1dd2a93faf271a4211033aa3f8704bcbf8` equals HEAD's blob for that path; exactly one commit in `--all` names the subject row id. All 21 allocated rows resolve the same way (1 commit each, commit window 01:40:27Z-01:41:56Z, 1 file each). Brief relays (tier B): SEEN+READY 01:28:15Z, hub LANDED/done 01:45:08Z; probes 01:46:06Z + 01:48:55Z OPEN=0; scoped landed >=1074 (cycle247). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and all 21 cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode both row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->flip as tail+dwell+flush; (4) grade the payload's READY stanza and header against the landed commit; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED split 804 s + 209 s = 1013 s at stated tiers, never relabelled; first-try stated as a bounded negative; cohort table complete 21/21 with order preservation measured; payload-stanza finding stated with its source file:line; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_2612122233167236fb` — the fill5d row that wrote `studies/git26-wave232-landing-1212.md` — was seen green with a READY at 2026-12-13T01:28:15Z (brief relay), landed as commit `d2cbc61` at 01:41:39Z, and flipped done at 01:45:08Z, position 17 of 21 seats zeroed by the wave247 sweep. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The landed content is stable on main (commit `d2cbc61d23d204de2696c5e953af185bb55250dc`, ancestor of HEAD, blob-equal, the only commit naming the row). READY->LANDED is 1013 s at brief tier, decomposing into READY->commit 804 s (79.4%, brief->git) + commit->flip 209 s (git->brief); in-clone the honest band is [209 s, 1013 s] because hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. First-try is a bounded negative (one commit names the row; no FIX in the brief chain). The payload's READY stanza names the correct branch (`burst/t_2612122233167236fb`, `:206`) — unlike its own subject's wrong-seat branch — but quotes `515968e`, git44's landing commit, honestly labelled as freeze HEAD in its parenthetical; a machine parser would read another seat's commit as this row's READY sha. Cohort: order preserved 21/21, git26 at position 17 in both commit and flip order, its 209 s lag = tail 17 + dwell 142 + flush 50.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T22:33:16Z (D, row-id decode `t_2612122233167236fb`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for any seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- SEEN + READY (combined relayed instant): 2026-12-13T01:28:15Z (B, this row's brief; form `burst/supervisor.py:537-538`)
- Landed commit `d2cbc61`: 2026-12-13T01:41:39Z (M, committer 2026-12-12T20:41:39-05:00)
- Wave247 flip window: 2026-12-13T01:44:18Z-01:45:19Z (B, 21 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T01:45:08Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 01:48:55Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T01:52:08Z (D, row-id decode `t_261213015208be0670`)
- This worktree HEAD: `325df5331888150e7be391e2b932b7100c932c67`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T22:33:16Z | D (decode `t_2612122233167236fb`) | Filing instant; filed->LANDED row age 11512 s | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill21 brief relays no claim second) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | combined relayed instant 2026-12-13T01:28:15Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when ahead + pushed + pytest rc 0) | B (brief) + M (form) | The row produced commits, pushed, and passed pytest; filed->SEEN+READY = 10499 s | Separate SEEN and READY seconds (one combined relay); the pytest tail line itself; the READY sha12 the hub recorded |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_2612122233167236fb @ 515968e353b54325358e1757e39c21c7df61283f (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | A (text M; identity graded M) | Branch names this row (correct — half-fixed vs its subject's wrong-seat branch); sha `515968e` resolves but is git44's landing commit (2026-12-13T01:10:19Z, subject names row `t_2612122233171f54a6`), not this row's landed `d2cbc61`; the parenthetical honestly labels it freeze HEAD | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side |
| E6 | Landed commit = pushed tip | `d2cbc61d23d204de2696c5e953af185bb55250dc`, committer 2026-12-13T01:41:39Z, parent `d382ce4`, 1 file +210, ancestor of HEAD, blob `95a87c1d` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); SEEN+READY -> commit = 804 s (with E4, B+M) | The push second itself; the builder-side commit split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T01:45:08Z | B (brief) | Flip instant; commit->flip = 209 s (E6+E7); position 17/21 | The sha it quotes (NIC; must equal `d2cbc61d23d2` prefix — exactly one commit carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612122233167236fb` = 1 line, this run); no FIX in the brief chain | M (bounded negative) | First-try CONSISTENCY in clone; landed with no send-back commit | A per-row first-try verdict for the hub chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 17 of 21 in wave247 (commit order and flip order agree 21/21) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 209 s = tail 17 + dwell 142 + flush 50 | Why the wave held 21 rows; rows outside this allocation |
| E10 | Zero->refill context | probes 01:46:06Z + 01:48:55Z (OPEN=0, B); this study row filed 01:52:08Z (D) | B + D | Replacement-driven refill: study row filed 193 s after probe 2; first probe read 58 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-12T22:33:16Z -> 2026-12-13T01:28:15Z | **10499 s = 2h54m59s** | D (E1 + E4) |
| SEEN+READY -> landed commit | 01:28:15Z -> 01:41:39Z | **804 s = 13m24s** | D (E4 B + E6 M) |
| SEEN+READY -> LANDED note | 01:28:15Z -> 01:45:08Z | **1013 s = 16m53s** | D (E4 + E7, B point) |
| commit -> LANDED note | 01:41:39Z -> 01:45:08Z | **209 s = 3m29s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 2026-12-12T22:33:16Z -> 2026-12-13T01:45:08Z | **11512 s = 3h11m52s** | D (E1 + E7) |
| READY -> LANDED | **in-clone band [209 s, 1013 s]; B-point 1013 s** | floor = commit->flip; ceiling = brief-relayed SEEN+READY instant -> flip; width 804 s = SEEN+READY -> commit | D (E4 + E6 + E7) |

READY->commit is 79.4% of READY->LANDED (804/1013). That leg is the push+land queue between READY text and the landed squash — reported as its own leg, never pooled into the flip lag. The band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and E4 is one combined relayed instant, not two hub seconds.

## Wave table — 01:40Z commit cluster replayed from `main`, joined to the 21 quoted flips

Tier M commit columns replayed this run at HEAD `325df533`; tier B flip/READY seconds are this row's fill21 brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git22 | `t_2612122146370a83b4` | `2b88b83` | 01:40:27 | 01:44:18 | 231 | 89 + 142 + 0 |
| 2 | git20 | `t_261212235745d21a53` | `fae0646` | 01:40:30 | 01:44:20 | 230 | 86 + 142 + 2 |
| 3 | git9 | `t_261213003930057640` | `ba3552b` | 01:40:34 | 01:44:23 | 229 | 82 + 142 + 5 |
| 4 | git13 | `t_261212235743088fc9` | `a1eed10` | 01:40:37 | 01:44:27 | 230 | 79 + 142 + 9 |
| 5 | git19 | `t_26121300111838e186` | `5622eac` | 01:40:41 | 01:44:30 | 229 | 75 + 142 + 12 |
| 6 | git16 | `t_261213001116192723` | `761ab40` | 01:40:45 | 01:44:33 | 228 | 71 + 142 + 15 |
| 7 | git10 | `t_26121300393228bbc6` | `a993d77` | 01:40:50 | 01:44:37 | 227 | 66 + 142 + 19 |
| 8 | git42 | `t_261213004956b676e5` | `dc35370` | 01:40:53 | 01:44:39 | 226 | 63 + 142 + 21 |
| 9 | git35 | `t_261213003943df16f5` | `7dc4fb2` | 01:40:58 | 01:44:41 | 223 | 58 + 142 + 23 |
| 10 | git11 | `t_2612122357424be8e4` | `b57f3b3` | 01:41:02 | 01:44:44 | 222 | 54 + 142 + 26 |
| 11 | git8 | `t_2612130039291396cb` | `6010161` | 01:41:06 | 01:44:47 | 221 | 50 + 142 + 29 |
| 12 | git14 | `t_261213001115682ef7` | `6cb6a9e` | 01:41:10 | 01:44:50 | 220 | 46 + 142 + 32 |
| 13 | git33 | `t_261213003940f65e71` | `357ccf0` | 01:41:12 | 01:44:53 | 221 | 44 + 142 + 35 |
| 14 | git49 | `t_261213003955330de6` | `809ec0e` | 01:41:18 | 01:44:58 | 220 | 38 + 142 + 40 |
| 15 | git15 | `t_261213004955492a39` | `18dd16a` | 01:41:24 | 01:45:02 | 218 | 32 + 142 + 44 |
| 16 | git23 | `t_2612130039351fe81a` | `9659ca4` | 01:41:29 | 01:45:04 | 215 | 27 + 142 + 46 |
| 17 | **git26 (this seat)** | **`t_2612122233167236fb`** | **`d2cbc61`** | **01:41:39** | **01:45:08** | **209** | **17 + 142 + 50** |
| 18 | git17 | `t_261213003934b476a8` | `2fe50d1` | 01:41:45 | 01:45:11 | 206 | 11 + 142 + 53 |
| 19 | git12 | `t_26121300111375914d` | `c9e44af` | 01:41:48 | 01:45:14 | 206 | 8 + 142 + 56 |
| 20 | git24 | `t_261212223314d00357` | `a00f75a` | 01:41:52 | 01:45:16 | 204 | 4 + 142 + 58 |
| 21 | git30 | `t_2612122219358f9217` | `755639a` | 01:41:56 | 01:45:19 | 203 | 0 + 142 + 61 |

Derived wave numbers (all stdlib, this run): commit span **89 s** (01:40:27Z-01:41:56Z), flip span **61 s** (01:44:18Z-01:45:19Z), dwell (last commit -> first flip) **142 s**; commit->flip lags n=21, min 203 s, max 231 s, mean 219.9 s, median 221 s; order preservation **21/21** (commit order == flip order at every position); lags decrease monotonically in commit order because the flip window (61 s) is shorter than the commit window (89 s). READY->commit lags (B+M): min 783 s, max 893 s, mean 821.9 s, median 816 s — git26's 804 s sits mid-cohort. READY->LANDED (B): min 987 s, max 1124 s, mean 1041.8 s, median 1039 s.

Cross-wave comparison (same decomposition): wave247 — commit span 89 s, flip span 61 s, dwell 142 s, lags 203-231 s; wave232 (`studies/git26-wave232-landing-1212.md`, 2026-12-13) — commit span 34 s, flip span 13 s, dwell 136 s, lags 149-170 s; the git44 fill5d cut (`studies/git44-wave244-landing-1212.md`, 2026-12-13) — READY->LANDED 484 s with commit->flip 126 s. Dwell is stable across waves (124-142 s); the per-row spread inside a wave is queue composition (tail+flush), not seat speed.

## READY hygiene — this payload's stanza, against its own subject's stanza one cycle earlier

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `325df533`, with the branch naming the row whose payload it rides (`superleader/land_gate.py:139-143` prefix-match against branch head). The subject payload is `studies/git26-wave232-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Resolves? | Verdict |
|---|---|---|---|---|---|
| **git26 wave232 (subject payload)** | `READY: branch burst/t_2612122233167236fb @ 515968e353b5... (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | **own row — correct** | `515968e353b54325358e1757e39c21c7df61283f` | YES — but git44's landing commit (2026-12-13T01:10:19Z), not this row's landed `d2cbc61` | **half-fixed: right branch, wrong-commit sha. The parenthetical honestly labels it freeze HEAD, so no false claim is made in prose — but a machine parser taking the sha at face reads another seat's commit as this row's READY head** |
| git26 wave212 (subject's subject, for contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`, via `studies/git26-wave232-landing-1212.md:97`) | git21's row — wrong | `4a7c2e1` | NO (exit 128) | red, worst kind: wrong row + dead sha |

The progression is real but incomplete: branch identity was fixed by template discipline, sha identity was not — the stanza still quotes whatever HEAD happened to be at freeze time instead of the branch head the READY note actually recorded. Under `superleader/land_gate.py:139-143` that sha would fail a prefix-match against this row's branch head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied to artefact text; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof).

## Findings

**F1 — PASS-EQUIV holds; the stanza sha does not name this row's head.** Commit `d2cbc61d23d204de2696c5e953af185bb55250dc` is the only commit in `--all` carrying `studies/git26-wave232-landing-1212.md` (1 file, +210), is an ancestor of HEAD, and its blob `95a87c1dd2a93faf271a4211033aa3f8704bcbf8` equals HEAD's blob — the landed bytes are exactly what main carries. But the payload's READY stanza (`studies/git26-wave232-landing-1212.md:206`) quotes `515968e`, git44's commit, as its `@` sha. Content landed first-try; the stanza's sha identity was never this row's (E5, E6).

**F2 — READY->LANDED is 79% queue, 21% flip.** READY->commit 804 s vs commit->flip 209 s. The cohort agrees: READY->commit mean 821.9 s (tight band 783-893 s over 21 seats whose READYs spread 198 s), commit->flip mean 219.9 s. The wide leg is the sweep cadence between READY and squash, not per-seat work — READYs compressed into an 89 s commit window. Any lander-speed metric pooled over READY->LANDED mostly measures sweep timing (E4, E6, E7, wave table).

**F3 — The 209 s is composition, not speed.** Every quoted lag decomposes exactly as tail+dwell+flush (21/21 sums verified in the table). Position 17 pays tail 17 + flush 50 around the shared dwell 142 s; position 1 pays 89 + 142 + 0 = 231 s. Dwell is the wave's pacing number and is stable across waves (136 s wave232, 142 s here). No per-row lander-speed claim is made or needed.

**F4 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the brief chain names no FIX note; the row landed. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here (`studies/git26-wave232-landing-1212.md:115` rule).

**F5 — The wrong-row stanza defect is half-fixed, and the remaining half is machine-visible.** One cycle earlier the same seat's payload named another seat's branch with a dead sha (hygiene table, row 2). Here the branch is correct and the sha resolves — to the wrong seat's commit. Prose honesty (the freeze-HEAD parenthetical) does not save a parser. The fix queued since wave232 — a checker that parses the stanza and asserts branch-row == commit-subject-row and sha == landed/branch head — would still be red on this payload, which is exactly why it must exist (E5).

**F6 — Zero->refill repeats on a ~3 minute clock.** Flip 01:45:08Z -> probe 01:46:06Z (58 s, OPEN=0) + probe 01:48:55Z (227 s, OPEN=0) -> this study row filed 01:52:08Z, 193 s after probe 2 (169 s between probes). Same shape as wave232 (probe +139 s to filing) and wave244 (probe2 +138 s). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload for a READY stanza and fails when the branch row-id does not match the landed commit's subject row, or the quoted sha is not that row's branch head / landed commit (resolve-only is not enough).** This payload passes a resolve check (`515968e` exists) and still fails: it is git44's commit. Its predecessor failed resolve outright with another seat's branch. First testable step: read the landed blob's stanza, assert branch row == commit-subject row and sha prefix-matches the landed commit; red on `515968e` here, green on a correct stanza. Queued since wave232 (`studies/git26-wave232-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut proves the half-fixed form still needs it. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Price READY->commit separately from commit->flip in every wave record.** READY->commit is 79.4% of READY->LANDED here (804/1013 s; cohort mean 821.9 s, tight band 783-893 s across 21 seats) and is sweep cadence, not seat work. Pooling hides the queue leg that gates refill (F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Publish the hub note seconds (`at`) in the wave/lands record.** READY->LANDED is still a band [209 s, 1013 s] here because `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. With hub seconds published, F2's split becomes two hub-read points instead of a B+M derivation, and the claim/BURST-404 legs (NIC here, E2/E3) become relayable for every seat. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today on `notes_of`'s output shape. | 5 | 5 | 5 | 4 | 3 | **22** |
| 4 | **Report every wave lag as tail+dwell+flush, never as per-seat speed.** Position 1's 231 s and position 21's 203 s differ only by queue composition (89 s tail, 142 s shared dwell, 0-61 s flush); git26's 209 s at position 17 is 17+142+50. Pooling them into a seat ranking punishes queue position (F3). | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +58 s/+227 s after this flip, refill row filed +193 s after probe 2 (wave232: +139 s; wave244: +138 s). A growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — the READY-stanza own-row/own-head checker.** It is the only lesson this cut adds new evidence for: the defect mutated from wrong-branch+dead-sha (wave212 payload) to right-branch+wrong-seat-sha (wave232 payload), so neither a resolve-only check nor prose honesty catches it. Lesson 2 (23) prices the sweep leg that dominates READY->LANDED; lesson 3 (22) unbands every future cut; lessons 4-5 are the reporting rules that keep wave positions and refill latency from being misread while those fixes land.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 01:28:15Z instant is one combined brief relay for SEEN+READY — if it stamps SEEN rather than READY, the B-point 1013 s becomes a ceiling and the true READY->flip shrinks toward the 209 s floor. Both readings are stated; the band [209 s, 1013 s] survives either.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->READY leg (10499 s) therefore bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The wrong-commit sha in the payload stanza (E5/F1) is builder-side template carryover (freeze HEAD quoted as `@` sha, honestly labelled); whether the hub READY note at push carried the correct branch head is NIC. The artefact finding stands regardless: what main carries names git44's commit.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 21-seat cohort is this brief's allocation; other rows landed in the same cycle carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief: 21-seat allocation; git26 `done_at` 01:45:08Z with SEEN+READY 01:28:15Z -> LANDED; sibling flips 01:44:18Z-01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0 each; scoped-landed >=1074 (cycle247) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed commit `d2cbc61d23d204de2696c5e953af185bb55250dc` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 01:41:39Z, parent `d382ce4`, 1 file +210, blob `95a87c1d` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Payload blob `studies/git26-wave232-landing-1212.md:206` — READY stanza text inside the landed commit (branch `burst/t_2612122233167236fb` @ `515968e`, freeze-HEAD parenthetical) | 2026-12-13 | tool (60d) | E5, F1, F5, hygiene |
| S4 | `515968e353b54325358e1757e39c21c7df61283f` — git44's fill5d landing commit (subject names row `t_2612122233171f54a6`), committer 2026-12-13T01:10:19Z | 2026-12-13 | tool (60d) | E5, F1 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:527-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 3 |
| S6 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:139-143` — READY sha prefix-match against branch head | 2026-12-13 | tool (60d) | E5, hygiene, lesson 1 |
| S7 | Cohort commits (git22 `2b88b83` ... git30 `755639a`, 21 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 01:40:27Z-01:41:56Z, one file each, one commit per row | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F3 |
| S8 | `studies/git44-wave244-landing-1212.md` (git44, 2026-12-13) — same fill5d cohort audited one cycle earlier: stall-leg pricing, READY-sha tiering, probe->refill legs | 2026-12-13 | tool (60d) | Method, F6 comparison |
| S9 | `studies/git26-wave232-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut: wrong-row stanza pinned to git21's row, wave232 tail+dwell+flush table | 2026-12-13 | tool (60d) | Hygiene contrast, F3 |
| S10 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof | 2026-12-11 | tool (60d) | E5, lesson 1 |
| S11 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:143-150` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_2612122233167236fb` -> 2026-12-12T22:33:16Z; `t_261213015208be0670` -> 2026-12-13T01:52:08Z | 2026-12-10 | method (2y) | E1, E10 |
| S12 | `tools/study_freshness_check.py:1-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10, S12 = 11 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10); S11 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave247-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave247-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612122233167236fb --oneline` (1 line); `git rev-parse d2cbc61:studies/git26-wave232-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave232-landing-1212.md`; `git merge-base --is-ancestor d2cbc61 HEAD` (exit 0); `git show -s --format=%s 515968e` names git44's row, not this one (hygiene)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:06:02Z at HEAD `325df5331888150e7be391e2b932b7100c932c67`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave247-landing-1212.md
43
# >=5 dated sources verified (11 dated tool sources S1-S10,S12 + 1 method S11); count re-measured on the final file state

$ python3 tools/study_freshness_check.py studies/git26-wave247-landing-1212.md
studies/git26-wave247-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
# passes: 23 dated lines (60-day tool threshold), oldest 2026-12-10 <= reference 2026-12-13

$ git log --all --grep=t_2612122233167236fb --oneline
d2cbc61 SL-GOAL study git26-wave232-landing-1212 [fill5d] (burst agent git26, row t_2612122233167236fb)
# exactly one commit names the subject row -> first-try bounded negative (E8, F4)

$ git rev-parse d2cbc61:studies/git26-wave232-landing-1212.md ; git rev-parse HEAD:studies/git26-wave232-landing-1212.md
95a87c1dd2a93faf271a4211033aa3f8704bcbf8
95a87c1dd2a93faf271a4211033aa3f8704bcbf8
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ git show -s --format=%s 515968e353b5
SL-GOAL study git44-wave232-landing-1212 [fill5d] (burst agent git44, row t_2612122233171f54a6)
# hygiene: the payload stanza's quoted sha is git44's commit, not this row's (E5, F1)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 117.87s (0:01:57)
# suite passes on the final file state; this row adds one studies file and no code
```

Arithmetic spot-checks (checker, stdlib `datetime`): filed->SEEN+READY 10499 s; SEEN+READY->commit 804 s; commit->flip 209 s; READY->LANDED 1013 s; filed->flip 11512 s; git26 lag = tail 17 + dwell 142 + flush 50 = 209 s — all match §Stage durations and the wave table.

## READY

READY: branch `burst/t_261213015208be0670` @ `325df5331888150e7be391e2b932b7100c932c67` (HEAD at this row's freeze; this worktree's only staged file is `studies/git26-wave247-landing-1212.md`). Subject landed sha `d2cbc61d23d204de2696c5e953af185bb55250dc` (git-measured, ancestor of HEAD, blob-equal). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave247-landing-1212.md (new — this file only)
