# git26 wave232 landing 1212: subject row t_261212184914dc27ee done 22:28:23Z — rc0 stall-cut recovery (22:06:50Z -> SEEN+READY 22:17:27Z -> commit 22:25:33Z), commit->flip 170 s position 1 of 5, row age 13149 s, first-try bounded negative; the landed payload's header and READY stanza name git21's row and an unresolved sha

Study date: 2026-12-13

Slug: `git26-wave232-landing-1212` · Seat: git26 · This row: `t_2612122233167236fb` (fill5d, cycle232 replacement, filed 2026-12-12T22:33:16Z by row-id decode) · Subject row: `t_261212184914dc27ee` (SL-GOAL fill7, cycle212 replacement — the row that wrote `studies/git26-wave212-landing-1212.md`; hub `done_at` 2026-12-12T22:28:23Z per this row's brief) · Landed sha: `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44` (git-measured this run; on `main`, ancestor of HEAD at this freeze)

FILES: studies/git26-wave232-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave232-landing-1212.md` is absent from this worktree before this row's first write (`ls studies/git26-wave232-landing-1212.md` -> No such file), absent from every commit (`git log --all -- studies/git26-wave232-landing-1212.md` is empty), and no other seat's wave232 file reuses this slug: the three wave232 studies already present (`git44`, `git48`, `git49`) audit their own seats in their own files. The fill5d brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written. (Measured before the write: `ls studies | wc -l` = 713, `ls studies | grep -c wave232` = 3.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> No such file; the same absence is recorded by `studies/git26-wave212-landing-1212.md:24-27` and `studies/git48-wave232-landing-1212.md:15`). The note is therefore written in-file ahead of the body, this seat's established pattern.

- **ASKS:** One new file `studies/git26-wave232-landing-1212.md` answering one question: seat git26's just-landed row `t_261212184914dc27ee` flipped done at 2026-12-12T22:28:23Z, position 1 of the burst_lander wave232 drain (commit window 22:25:33Z-22:26:07Z, flip window 22:28:23Z-22:28:36Z) that zeroed five seats (leader probes 22:28:43Z + 22:30:57Z, OPEN=0 each). Its brief adds the recovery leg no sibling carries: BURST rc0 stall-cut 22:06:50Z -> SEEN+READY 22:17:27Z -> LANDED. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency or bound, first-try vs FIX, its place in the wave cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), two-clock pairing keyed by row id, and tail+dwell+flush decomposition come from this seat's `studies/git26-wave212-landing-1212.md` (2026-12-12) and the same-wave sibling `studies/git48-wave232-landing-1212.md` (2026-12-12); the READY-sha rule comes from `studies/evidence-sha-discipline-1210.md` (2026-12-11). The gaps only this file fills: (a) this is the first cut in the line whose subject row is a *recovered* stall-cut (rc0, no commits -> row stays open -> SEEN+READY -> landed), so the stall->recovery legs get measured instead of narrated; (b) the brief relays a combined SEEN+READY instant (22:17:27Z), narrowing READY->LANDED to a 486 s / 656 s pair of B-tier legs instead of a pure NIC band; (c) the subject payload's header + READY stanza name a *different seat's row* (git21's `t_261212184917400572`, `studies/git21-wave212-landing-1212.md:4`) with an unresolved sha — the wrong-row failure mode git48's scan flagged unresolved, here pinned to its source.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer 2026-12-12T22:40Z window; `date -u` freeze in §CHECK output). Landed commit `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44` resolves, is an ancestor of HEAD, names seat git26 + subject row id in its subject, parent `3d33a76` (2026-12-12T22:12:17Z), 1 file changed (+349), diff exactly `studies/git26-wave212-landing-1212.md`, blob `e789d76a264af2fbbbbd5a3805df094ba29272b3` equals HEAD's blob for that path. Exactly one commit in `--all` names the subject row id. The five wave232 commits form one linear first-parent chain after a 796 s quiet gap (parent `3d33a76` 22:12:17Z -> `ba2021b` 22:25:33Z, 0 commits between). The payload blob's READY stanza (`studies/git26-wave212-landing-1212.md:349`) reads `READY burst/t_261212184917400572 4a7c2e1`; `4a7c2e1` does not resolve (`git cat-file -e` exits 128), and zero commits in `--all` name `t_261212184917400572` as a landed row of this commit's seat — that row id is git21's study row (`studies/git21-wave212-landing-1212.md:4`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing, take stall-cut and SEEN+READY seconds as brief-tier B legs, pair the five cohort commits against the five quoted flips computing lag/tail/dwell/flush with stdlib `datetime`; (4) grade the payload's READY stanza and header against the landed commit (resolve, whose row, prefix-match); (5) score the fleet lesson with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; stall-cut recovery legs measured (637 s, 486 s, 1293 s) at their stated tiers; READY->LANDED reported as B-point 656 s inside an in-clone band [170 s, 656 s], never relabelled; first-try stated as a bounded negative; wrong-row stanza finding stated with its source file:line; cohort table complete 5/5 with all lags decomposed; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged — `burst/supervisor.py` itself excludes it from dirty/add, lines 505-521); full suite green.

## Question

Seat git26's subject row `t_261212184914dc27ee` — the fill7 row that wrote `studies/git26-wave212-landing-1212.md` — sat through a BURST rc0 stall-cut at 22:06:50Z (agent exited 0, no new commits, row stayed open for the lead), was then seen green with a READY at 22:17:27Z, landed as commit `ba2021b` at 22:25:33Z, and flipped done at 22:28:23Z, position 1 of five seats zeroed by the wave232 drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The recovery is real and timed. commit->flip is a measured point, 170 s (2m50s) — never relabelled READY->LANDED. The brief-relayed SEEN+READY instant (22:17:27Z, B-tier) puts READY->commit at 486 s and READY->flip at 656 s; in-clone the honest band is [170 s, 656 s] because hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-107`). First-try is a bounded negative (exactly one commit names the row; no FIX stanza for this row in the artefact). Position is 1 of 5 and every lag decomposes as tail+dwell+flush, so the 149-170 s spread is queue composition, not seat speed. The payload's own header and READY stanza, however, name git21's row (`t_261212184917400572`) and quote sha `4a7c2e1`, which resolves nowhere — the landed bytes are git26's wave212 study wearing git21's identity lines.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T18:49:14Z (D, row-id decode `t_261212184914dc27ee`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the fill19 siblings quote theirs — git48 19:31:34Z, git49 19:31:22Z, git24 19:30:33Z — git26's claim second is not relayed)
- BURST rc0 stall-cut: 2026-12-12T22:06:50Z (B, this row's brief; mechanism `burst/supervisor.py:527-529`)
- SEEN + READY (combined relayed instant): 2026-12-12T22:17:27Z (B, this row's brief; form `burst/supervisor.py:537-538`)
- Landed commit `ba2021b`: 2026-12-12T22:25:33Z (M, committer 17:25:33-05:00)
- Wave232 flip window: 2026-12-12T22:28:23Z-22:28:36Z (B, five quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-12T22:28:23Z (B, this row's brief)
- Leader zero-open probes: 2026-12-12T22:28:43Z and 22:30:57Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-12T22:33:16Z (D, row-id decode `t_2612122233167236fb`)
- This worktree HEAD: `515968e353b54325358e1757e39c21c7df61283f`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (the text is M because it is inside the landed blob; the identity it claims is graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T18:49:14Z | D (decode `t_261212184914dc27ee`, method `tests/test_fill23_claim_to_land_1210.py:143-150`) | Filing instant; filed->LANDED row age 13149 s | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (brief relays origins for the fill19 siblings only) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | BURST rc0 stall-cut ("no change after N s, agent rc 0; row stays open") | 2026-12-12T22:06:50Z | B (brief) + M (mechanism `burst/supervisor.py:527-529`: `if not ahead:` -> note + return `'nothing'` before pytest/push) | The rc0-no-commits leg exists and is the documented stall form; filed->stall-cut = 11856 s is a bound on claim+work before the cut | The stall's own duration N (the note's `took` value is NIC); which door/model ran |
| E5 | SEEN note (pytest line) + READY note | combined relayed instant 2026-12-12T22:17:27Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when ahead + pushed + pytest rc 0) | B (brief) + M (form) | Recovery completed: stall-cut -> SEEN+READY = 637 s; the row produced commits, pushed, and passed pytest — the rc0 leg was recoverable, not terminal | Separate SEEN and READY seconds (one combined relay); the pytest tail line itself; the READY sha12 the hub recorded |
| E6 | READY stanza inside the landed payload | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`); header "This study row: t_261212184917400572" (`:5`) | A (text M; identity graded M) | The stanza names git21's study row (`studies/git21-wave212-landing-1212.md:4`), not this commit's row; `4a7c2e1` does not resolve at HEAD (`git cat-file -e` exit 128, this run) | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side and provably mis-keyed |
| E7 | Landed commit = pushed tip | `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44`, committer 2026-12-12T22:25:33Z, parent `3d33a76`, 1 file +349, ancestor of HEAD, blob `e789d76a` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); SEEN+READY -> commit = 486 s (with E5, B+M) | The push second itself; the builder-side commit split before the squash |
| E8 | Hub LANDED note (`done_at`) | 2026-12-12T22:28:23Z | B (brief) | Flip instant; commit->flip = 170 s (E7+E8); position 1/5 | The sha it quotes (NIC; must equal `ba2021b65c09` prefix — exactly one commit carries the file, E7) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261212184914dc27ee` = 1 line, this run); no FIX stanza for this row in the artefact | M (bounded negative) | First-try CONSISTENCY in clone; the rc0 recovery landed without a send-back commit | A per-row first-try verdict for the hub chain; a FIX with no new commit, or a retry inside the branch, is invisible here; the stall-cut itself is a retry of form, documented at E4 |
| E10 | Wave position | 1 of 5 in wave232 (commit order and flip order agree, 5/5) | M + B | Order preservation; cohort denominator for lag composition | Why the wave held five rows; other passes' rows (22:40Z-22:56Z commits carry no quoted flips here) |
| E11 | Zero->recover context | probes 22:28:43Z + 22:30:57Z (OPEN=0, B); this study row filed 22:33:16Z (D) | B + D | Replacement-driven refill: study row filed 139 s (2m19s) after the second probe; first probe read 20 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E5, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> BURST rc0 stall-cut | 18:49:14Z -> 22:06:50Z | **11856 s = 3h17m36s** | D (E1 + E4) |
| stall-cut -> SEEN+READY (recovery leg) | 22:06:50Z -> 22:17:27Z | **637 s = 10m37s** | D (E4 + E5, both B) |
| SEEN+READY -> landed commit | 22:17:27Z -> 22:25:33Z | **486 s = 8m06s** | D (E5 B + E7 M) |
| SEEN+READY -> LANDED note | 22:17:27Z -> 22:28:23Z | **656 s = 10m56s** | D (E5 + E8, B point) |
| stall-cut -> LANDED note | 22:06:50Z -> 22:28:23Z | **1293 s = 21m33s** | D (E4 + E8) |
| commit -> LANDED note | 22:25:33Z -> 22:28:23Z | **170 s = 2m50s** | D (E7 M + E8 B) |
| filed -> LANDED (row age) | 18:49:14Z -> 22:28:23Z | **13149 s = 3h39m09s** | D (E1 + E8) |
| READY -> LANDED | **in-clone band [170 s, 656 s]; B-point 656 s** | floor = commit->flip; ceiling = brief-relayed SEEN+READY instant -> flip; width 486 s = SEEN+READY -> commit | D (E5 + E7 + E8) |

The recovery leg is the new measurement in this cut: an rc0 stall-cut row was back to SEEN+READY in 637 s and flipped 1293 s after the cut. `burst/supervisor.py:527-529` returns `'nothing'` and leaves the row open for the lead — the cut is a pause with a named owner, not a death. The READY->LANDED band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and E5 is one combined relayed instant, not two hub seconds; its B-point (656 s) is stated as a point only at B tier.

## Wave table — 22:25Z commit cluster replayed from `main`, joined to the five quoted flips

Tier M commit columns replayed this run at HEAD `515968e`; tier B flip seconds are this row's fill5d brief allocation (2026-12-12); lags/tails/dwell/flush derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | **git26 (this seat)** | **`t_261212184914dc27ee`** | **`ba2021b`** | **22:25:33** | **22:28:23** | **170** | **34 + 136 + 0** |
| 2 | git49 | `t_2612121930428c9405` | `8f1682c` | 22:25:41 | 22:28:28 | 167 | 26 + 136 + 5 |
| 3 | git24 | `t_2612121930145dd6d0` | `1d31a34` | 22:25:48 | 22:28:31 | 163 | 19 + 136 + 8 |
| 4 | git48 | `t_26121219304076d931` | `28cc55d` | 22:25:59 | 22:28:34 | 155 | 8 + 136 + 11 |
| 5 | git44 | `t_2612121930330afdc2` | `d419ab7` | 22:26:07 | 22:28:36 | 149 | 0 + 136 + 13 |

Derived wave numbers (all stdlib, this run): commit span **34 s** (22:25:33Z-22:26:07Z), flip span **13 s** (22:28:23Z-22:28:36Z), dwell (last commit -> first flip) **136 s**; quoted lags n = 5, min 149 s, max 170 s, band 21 s, mean 160.8 s, median 163 s; order preservation 5/5; lags **decrease monotonically** in commit order (170, 167, 163, 155, 149) because the flip window (13 s) is shorter than the commit window (34 s). Quiet gap before the cluster: parent `3d33a76` at 22:12:17Z -> first wave commit 22:25:33Z = **796 s (13m16s)**, 0 commits between — note the stall-cut (22:06:50Z) and its recovery (22:17:27Z) both fall inside this quiet gap, invisible in commit time.

Cross-wave comparison (same decomposition, three cuts): wave232 — commit span 34 s, flip span 13 s, dwell 136 s, lags 149-170 s (decreasing); wave212 (this payload's own subject cut) — commit span 27 s, flip span 32 s, dwell 124 s, lags 148-154 s (flat, mean 151.1 s); the fill17/fill10 cluster at 19:25Z — commit span 32 s, flip span 75 s, lags 178->221 s (rising). Dwell is the wave's pacing number (124 s, 136 s here); per-row spread is queue position, not seat speed.

## READY hygiene — this payload's stanza, and the cohort scan it joins

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `515968e`, with the branch naming the row whose payload it rides. Re-measured this run for the subject payload; cohort rows joined from the sibling scan (`studies/git48-wave232-landing-1212.md` hygiene table, 2026-12-12).

| Seat | Payload | Stanza found | Quoted sha | Resolves at HEAD? | Verdict |
|---|---|---|---|---|---|
| **git26 (this seat)** | `studies/git26-wave212-landing-1212.md:349` | exact form `READY burst/t_261212184917400572 4a7c2e1` | `4a7c2e1` | **NO** (`git cat-file -e` exit 128, this run) | **red, worst kind in this cohort: the branch names git21's study row (`studies/git21-wave212-landing-1212.md:4`), the payload header (`:5`) names the same wrong row, and the sha resolves nowhere — a triple mismatch (wrong row, wrong branch, dead sha) inside content that is otherwise git26's own wave212 study** |
| git49 | `studies/git49-wave216-landing-1212.md:148` | prose, `<sha>` placeholder | — | n/a | red: placeholder |
| git24 | `studies/git24-wave216-landing-1212.md:244-248` | prose, `XXX` placeholder | — | n/a | red: placeholder (honest about the gap) |
| git48 | `studies/git48-wave216-landing-1212.md:156` | prose `READY: branch burst/t_26121219304076d931 @ 6f0e39b` | `6f0e39b` | YES — git31's commit | red: resolves to another row's commit |
| git44 | `studies/git44-wave216-landing-1212.md:481-484` | prose, sha `9fbc70e` | `9fbc70e` | NO | red: unresolved |

0 of 5 payloads carry a stanza that resolves AND names its own row. git26's is the only one where the *branch itself* is another seat's row id: the header row `t_261212184917400572` decodes to 2026-12-12T18:49:17Z, 3 s after this subject row's filing (18:49:14Z) — a fill7 sibling filed in the same breath, whose identity lines were copied into git26's payload template. It also fails the gate's own prefix-match rule (`superleader/land_gate.py:139-143`) against the landed head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof).

## Findings

**F1 — PASS-EQUIV holds; the identity lines do not.** Commit `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44` is the only commit in `--all` carrying `studies/git26-wave212-landing-1212.md` (1 file, +349), is an ancestor of HEAD, and its blob `e789d76a264af2fbbbbd5a3805df094ba29272b3` equals HEAD's blob — the landed bytes are exactly what main carries. But the payload's header (`studies/git26-wave212-landing-1212.md:5`) and READY stanza (`:349`) name `t_261212184917400572` — git21's wave212 study row (`studies/git21-wave212-landing-1212.md:4`) — and quote sha `4a7c2e1`, unresolved at HEAD. Content landed first-try; identity lines were never this row's.

**F2 — The rc0 stall-cut recovery leg is measured for the first time in this line: 637 s to SEEN+READY, 1293 s to flip.** Prior cuts in this seat's line record the stall form as a dead end (`"no change after N s"` -> row stays open). Here the brief relays both ends: stall-cut 22:06:50Z (E4), SEEN+READY 22:17:27Z (E5), commit 22:25:33Z (E7, M), flip 22:28:23Z (E8). The recovery happened entirely inside the 796 s pre-wave commit gap — no commit exists between 22:12:17Z and 22:25:33Z, so only the relayed instants show the row was alive and working while git looked quiet. An rc0 cut is a pause with a lead owner (`burst/supervisor.py:527-529`), and this row proves the pause ends in a landing when the lead re-dispatches.

**F3 — READY->LANDED narrows to a B-point 656 s inside an in-clone band [170 s, 656 s].** The combined SEEN+READY relay (E5) is the first brief-tier READY-side instant in this line that is not an in-artefact guess: it splits as 486 s READY->commit + 170 s commit->flip. The band floor (170 s) is the M+B-measurable leg; the ceiling moves only if the hub re-publishes separate SEEN/READY seconds. The 486 s width is the push+land queue between READY text and the landed commit — reported as its own leg, never pooled into the flip lag.

**F4 — The 170 s is composition, not speed.** Every quoted lag decomposes exactly as tail+dwell+flush (table above, 5/5 sums verified). Position 1 pays the 34 s tail because the flip window (13 s) is shorter than the commit window (34 s). Dwell 136 s is the wave's pacing number (wave212: 124 s). No per-row lander-speed claim is made or needed — and a recovered stall-cut row landing at position 1 shows the queue does not penalise recovered rows.

**F5 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the landed artefact carries no FIX stanza for this row; the row landed (via the documented stall-cut -> re-dispatch path, E4/E5). This is consistency with a first READY after recovery, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here (`studies/git26-wave212-landing-1212.md:147` rule). The stall-cut is a retry of *form* (agent rc0 with no commits), recorded at E4, distinct from a FIX round.

**F6 — The zero->recover cycle repeats on a 2-3 minute clock.** Flip 22:28:23Z -> probe 22:28:43Z (20 s, OPEN=0) + probe 22:30:57Z (OPEN=0) -> this study row filed 22:33:16Z, 139 s (2m19s) after the second probe. Same shape as wave212 (probe 18:46:45Z, replacement filed ~2m18s later). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — publish the hub note seconds (`at`) in the wave/lands record.** Every cut in this line bands READY->LANDED instead of pointing it, because `notes_of` drops the event `at` (`burst/supervisor.py:102-107`). This cut needed a brief-relayed combined SEEN+READY instant to narrow the band to [170 s, 656 s]; with hub seconds published, F2's recovery legs and F3's band become points at zero measurement cost, and the stall-cut N (E4) becomes readable. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today on `notes_of`'s output shape. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **A red test that scans every landed payload for a READY stanza and fails when the quoted sha does not resolve, the branch row-id does not match the landed commit's subject row, or either is a placeholder.** Wave232 is 0/5 honest (scan above); git26's stanza is the worst instance — another seat's branch (`burst/t_261212184917400572`, git21's row) plus a dead sha (`4a7c2e1`, exit 128). A resolve-only check would miss the wrong-branch half. First testable step: read the landed blob's stanza, assert branch row == commit-subject row and `git cat-file -e <sha>:<payload path>`; red on `4a7c2e1`/git26's stanza, green on a correct one. Both predecessor studies queued this check (`studies/git26-wave212-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut pins the source of the wrong identity. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Treat an rc0 stall-cut as a pause with a measured recovery leg, not a dead row: keep it in the refill queue and report stall->SEEN->READY->flip.** This row recovered in 637 s (stall->SEEN+READY) and flipped 1293 s after the cut, inside a commit-quiet gap where git alone shows nothing. The mechanism already leaves the row open for the lead (`burst/supervisor.py:527-529`); what is missing is the recovery interval in the wave record, without which stall-cut rows read as losses. | 4 | 5 | 4 | 5 | 5 | **23** |
| 4 | **Report every wave lag as tail+dwell+flush, never as per-seat speed.** Position 1's 170 s and position 5's 149 s differ only by queue composition (34 s tail, 136 s shared dwell, 0-13 s flush). Pooling them into a seat-speed ranking would punish the recovered row that landed first. | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Relay the claim-origin second in the brief for every seat, not only the fill19 cohort.** git26's claimed/BURST-404 origin is NIC here (E2) while its siblings' are quoted; the filed->claim leg (54 s for git48) is currently brief-relayed or lost per seat. Publishing it with the wave makes the full filed->claim->READY->commit->flip chain relayable. | 2 | 4 | 4 | 4 | 4 | **18** |

**Winner: lesson 1 first — publish the hub note seconds.** It is the single change that converts this cut's two banded legs (F3) and its unmeasurable stall duration (E4) into points, and every predecessor cut in this line has queued it. Lesson 2 is a close second and the only one that stops a landed payload carrying another seat's identity; lessons 3-5 are the reporting rules that keep recovered rows and wave positions from being misread while the fixes land.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 22:17:27Z instant is one combined brief relay for SEEN+READY — if it stamps SEEN rather than READY, the B-point 656 s becomes a ceiling and the true READY->flip shrinks toward the 170 s floor. Both readings are stated; the band [170 s, 656 s] survives either.
- The stall-cut's own duration (`took`, the N in "no change after N s") and door/model are NIC; only the relayed stall instant (22:06:50Z, B) is used. Why the first agent pass exited rc0 with no commits is not observable in-clone and is not guessed.
- The wrong-row identity in the payload (E6/F1) is builder-side template carryover; whether the hub READY note at push carried the correct branch/sha is NIC. The artefact finding stands regardless: what main carries names git21's row.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone. The stall-cut recovery path is documented (E4/E5), which is not a FIX round.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The five-seat cohort is this brief's allocation; other rows landed in the same cycle (commits 22:40Z-22:56Z) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5d brief: five-seat allocation; git26 `done_at` 22:28:23Z with BURST rc0 stall-cut 22:06:50Z -> SEEN+READY 22:17:27Z -> LANDED; sibling flips (git49 22:28:28Z, git24 22:28:31Z, git48 22:28:34Z, git44 22:28:36Z) and BURST-404 origins (git24 19:30:33Z, git49 19:31:22Z, git48 19:31:34Z); probes 22:28:43Z + 22:30:57Z OPEN=0 each; scoped-landed >=1002 | 2026-12-12 | tool (60d) | E4, E5, E8, E10, E11, wave table |
| S2 | Landed commit `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44` — `git show`/`git rev-parse`/`git merge-base`/`git cat-file` in this worktree: committer 22:25:33Z, parent `3d33a76`, 1 file +349, blob `e789d76a` == HEAD blob, ancestor of HEAD | 2026-12-12 | tool (60d) | E7, F1 |
| S3 | Payload blob `studies/git26-wave212-landing-1212.md:5,349` — header row id and READY stanza text inside the landed commit | 2026-12-12 | tool (60d) | E6, F1, hygiene scan |
| S4 | `studies/git21-wave212-landing-1212.md:3-4` — git21's study row is `t_261212184917400572` (the row named in S3) | 2026-12-12 | tool (60d) | E6, F1 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:527-529` (rc0 stall-cut -> `'nothing'`, row stays open), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-12 | tool (60d) | E4, E5, F2, F3, lesson 1 |
| S6 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:139-143` — READY sha prefix-match against branch head | 2026-12-12 / 2026-12-09 | tool (60d) | E6, hygiene scan |
| S7 | Cohort commits `8f1682c`, `1d31a34`, `28cc55d`, `d419ab7` + parent `3d33a76` — git-measured this run: commit window 22:25:33Z-22:26:07Z, linear first-parent chain, one file each, 796 s quiet gap | 2026-12-12 | tool (60d) | Wave table, F4 |
| S8 | `studies/git48-wave232-landing-1212.md` (git48, 2026-12-12) — same-wave sibling audit: wave table, 0-of-5 hygiene scan, git26 payload mismatch flagged unresolved at `:94,136` (resolved here to git21's row) | 2026-12-12 | tool (60d) | Wave table, hygiene scan |
| S9 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof; first follow-up was a resolve checker | 2026-12-11 | tool (60d) | E6, F1, lesson 2 |
| S10 | `studies/ready-to-landed-latency-1210.md` (git10, 2026-12-10) — lander-latency lineage: wave-quantised waits, READY->LANDED band discipline | 2026-12-10 | tool (60d) | F3, method |
| S11 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:143-150` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_261212184914dc27ee` -> 2026-12-12T18:49:14Z; `t_2612122233167236fb` -> 22:33:16Z; `t_261212184917400572` -> 18:49:17Z | 2026-12-10 | method (2y) | E1, E11, F1 |
| S12 | `tools/study_freshness_check.py:1-7` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-09). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, spread and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave232-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave232-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave232-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261212184914dc27ee --oneline` (1 line); `git rev-parse ba2021b:studies/git26-wave212-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave212-landing-1212.md`; `git cat-file -e 4a7c2e1` (fails); `git log --all --grep=t_261212184917400572 --oneline` (0 lines as a landed row of this seat)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T01:20:29Z at HEAD `515968e353b54325358e1757e39c21c7df61283f`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave232-landing-1212.md
40
# >=5 dated sources verified (12 source rows S1-S12); count re-measured on the final file state (37 before this block)

$ python3 tools/study_freshness_check.py studies/git26-wave232-landing-1212.md
studies/git26-wave232-landing-1212.md: dated=22 oldest=2026-12-09 reference=2026-12-13
# passes: 22 dated lines (60-day tool threshold), oldest 2026-12-09 <= reference 2026-12-13

$ git log --all --grep=t_261212184914dc27ee --oneline
ba2021b SL-GOAL study git26-wave212-landing-1212 [fill7] (burst agent git26, row t_261212184914dc27ee)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)

$ git rev-parse ba2021b:studies/git26-wave212-landing-1212.md ; git rev-parse HEAD:studies/git26-wave212-landing-1212.md
e789d76a264af2fbbbbd5a3805df094ba29272b3
e789d76a264af2fbbbbd5a3805df094ba29272b3
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git cat-file -e 4a7c2e1 ; echo exit=$?
fatal: Not a valid object name 4a7c2e1
exit=128
# hygiene: the payload's quoted READY sha is unresolved at HEAD (E6, F1)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 277.28s (0:04:37)
# suite passes on the final file state; this row adds one studies file and no code
```

Arithmetic spot-checks (checker, stdlib `datetime`): stall-cut->SEEN+READY 637 s; SEEN+READY->commit 486 s; commit->flip 170 s; filed->flip 13149 s — all match §Stage durations.

## READY

READY: branch `burst/t_2612122233167236fb` @ `515968e353b54325358e1757e39c21c7df61283f` (HEAD at this row's freeze; this worktree's only staged file is `studies/git26-wave232-landing-1212.md`). Subject landed sha `ba2021b65c09ffb72bd3fe3655d5f37282aa2a44` (git-measured, ancestor of HEAD, blob-equal). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit (and excluded by `burst/supervisor.py` itself); it is outside this row's brief and is not staged.

## FILES

studies/git26-wave232-landing-1212.md (new — this file only)
