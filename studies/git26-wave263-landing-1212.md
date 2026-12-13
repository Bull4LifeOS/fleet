# git26 wave263 landing 1212: subject row t_2612130454595bf942 done 05:36:43Z — brief-quoted SEEN+READY 04:15:49Z is 2350 s before the row was filed and is rejected; READY->LANDED in-clone band [433 s, 2504 s], 15th of 22 in both commit and done order (22/22 exact), payload READY stanza names the right branch and git37's sha (sixth cycle); squash blob == HEAD blob, no builder commit in clone

Study date: 2026-12-13

Slug: `git26-wave263-landing-1212` · Seat: git26 · This row: `t_2612130544245147e9` (SL-GOAL fill22c, cycle263 replacement, filed 2026-12-13T05:44:24Z by row-id decode) · Subject row: `t_2612130454595bf942` (SL-GOAL fill10b, cycle259 replacement — the row that wrote `studies/git26-wave259b-landing-1212.md`; hub `done_at` 2026-12-13T05:36:43Z per this row's brief) · Landed sha: `d504b47e7cb94b42306a6e4625f34e883ee95245` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git26-wave263-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave263-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), and absent from every commit (`git log --all --oneline -- studies/git26-wave263-landing-1212.md` -> no lines, measured pre-write; `grep wave263` in the repo -> no matches). The fill22c brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git26-wave259b-landing-1212.md:15` and `studies/git26-wave256-landing-1212.md:15`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave263-landing-1212.md` answering one question: seat git26's just-landed row `t_2612130454595bf942` — the fill10b row that wrote `studies/git26-wave259b-landing-1212.md` — flipped done at 2026-12-13T05:36:43Z, one of 22 seats zeroed by the sweep (done window 05:34:45Z-05:37:33Z; leader probes 05:38:20Z + 05:41:04Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency split at measured tiers, first-try vs FIX-rounds, its place in the 22-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), freeze-times block, tail+dwell+flush decomposition and scored ranked lessons come from this seat's `studies/git26-wave259b-landing-1212.md` (2026-12-13), whose payload is this row's subject. The gaps only this file fills: (1) the subject payload is the wave259b cut itself, so its READY stanza (`studies/git26-wave259b-landing-1212.md:211`) can now be graded against its landed squash `d504b47` — right branch, but the quoted sha is freeze HEAD `aa0879d` (git37's wave256 landing), the sixth cycle of the half-fixed defect, and again no builder commit for any cohort row is in-clone; (2) git26 is 15th in commit and done order at once, with commit order == done order 22/22 and 0 inversions; (3) the brief's quoted SEEN+READY instant for this row, 04:15:49Z, precedes the row's filing (04:54:59Z) by 2350 s and matches the *previous* subject's SEEN+READY (`studies/git26-wave259b-landing-1212.md:35`) — the same pre-filed defect affects 16 of the 22 quoted instants, so it is graded as a rejected relay, never as this row's READY.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (freeze `date -u` in §CHECK output). Subject squash `d504b47e7cb94b42306a6e4625f34e883ee95245` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `bbc144337befc29198f6cc8a60292338fb210a2a` (git13's wave259 squash), committer 2026-12-13T05:29:30Z, 1 file exactly `studies/git26-wave259b-landing-1212.md`, blob `20234fc419a55c83b7d233ce31b2c187d1ef5db0` equals HEAD's blob; no builder commit names the row in `--all`. All 22 allocated rows resolve the same way (1 landed squash each, commit window 05:26:03Z-05:32:19Z). Brief relays (tier B): done 05:36:43Z for git26; quoted SEEN+READY 04:15:49Z rejected as pre-filed (E4); probes 05:38:20Z + 05:41:04Z OPEN=0; scoped landed >=1264 (cycle263). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and all 22 cohort squashes (resolve, ancestor, subject, parent, single file, blob vs HEAD for the subject, builder-commit negative per row); (3) decode all 23 row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush, and test every quoted READY instant against its row's filing instant; (4) grade the payload's READY stanza against squash and quoted sha; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED stated as the in-clone band [433 s, 2504 s] with the rejected 4854 s naive point shown and disproved, never relabelled; first-try stated as a bounded negative with the builder-absence caveat; cohort table complete 22/22 with order preservation measured; payload-stanza finding stated with its source file:line; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_2612130454595bf942` — the fill10b row that wrote `studies/git26-wave259b-landing-1212.md` — was filed at 2026-12-13T04:54:59Z, landed as commit `d504b47` at 05:29:30Z, and flipped done at 05:36:43Z, 15th of 22 seats zeroed by the wave263 sweep. This row's brief quotes its SEEN+READY at 04:15:49Z. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The landed content is stable on main (commit `d504b47e7cb94b42306a6e4625f34e883ee95245`, ancestor of HEAD, blob-equal to HEAD). The brief-quoted 04:15:49Z instant cannot be this row's READY: it precedes the row's filing by 2350 s, exceeds the row's whole filed->done age if used (naive READY->done 4854 s > 2504 s), and is exactly the previous subject row's SEEN+READY instant (`studies/git26-wave259b-landing-1212.md:35`). The true READY second is not in this clone (NIC; `notes_of` drops `at`, `burst/supervisor.py:102-107`), so READY->LANDED is honestly a band [433 s, 2504 s]: floor = commit->done (git->brief), ceiling = filed->done. First-try is a bounded negative: exactly one landed squash names each cohort row in `--all` and no builder commit survives in-clone for any of the 22. The payload's READY stanza names the correct branch (`burst/t_2612130454595bf942`, `studies/git26-wave259b-landing-1212.md:211`) — but quotes `aa0879d`, its freeze HEAD (git37's wave256 landing), honestly labelled as such; a machine parser would read another seat's landing as this row's READY sha. Sixth cycle of right-branch/wrong-sha. Cohort: git26 is 15th in commit and done order; commit order == done order 22/22; its 433 s commit->done lag = tail 169 + dwell 146 + flush 118.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:54:59Z (D, row-id decode `t_2612130454595bf942`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- Builder commit for the subject row: none in-clone (`--all` grep returns the squash only) (M negative)
- Brief-quoted SEEN + READY instant: 2026-12-13T04:15:49Z (B, this row's brief) — **rejected for this row: 2350 s before filing; it is the previous subject's instant (`studies/git26-wave259b-landing-1212.md:35`)**
- True SEEN / READY seconds for the subject row: not in this clone (NIC)
- Landed commit `d504b47`: 2026-12-13T05:29:30Z (M, committer 2026-12-13T00:29:30-05:00)
- Wave263 flip window: 2026-12-13T05:34:45Z-05:37:33Z (B, 22 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T05:36:43Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T05:44:24Z (D, row-id decode `t_2612130544245147e9`)
- This worktree HEAD: `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:54:59Z | D (decode `t_2612130454595bf942`) | Filing instant; filed->done row age 2504 s; filed in the 04:54:54Z-04:55:02Z fill10b cluster | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill22c brief relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | brief-quoted combined instant 2026-12-13T04:15:49Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when pushed + pytest rc 0; sha from `git rev-parse HEAD` at `:532`) | B (brief) — **rejected as this row's instant** (pre-filed by 2350 s) + M (form) | The quoted instant is the *previous* subject row's SEEN+READY (`studies/git26-wave259b-landing-1212.md:35`); the row did produce a commit, push, and pass pytest (landed squash exists, E6) | The true SEEN and READY seconds (NIC); the pytest tail line; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8) |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_2612130454595bf942 @ aa0879d1fec5... (HEAD at this row's freeze; ...)` (`studies/git26-wave259b-landing-1212.md:211`) | A (text M; identity graded M) | Branch names this row (correct); sha `aa0879d` resolves but is git37's wave256 landing (committer 2026-12-13T04:44:37Z, row `t_261213035721e7ad6a`), an ancestor of the squash — not this row's builder (absent, E8) nor landed `d504b47`; the parenthetical honestly labels it freeze HEAD | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side |
| E6 | Landed commit = pushed tip | `d504b47e7cb94b42306a6e4625f34e883ee95245`, committer 2026-12-13T05:29:30Z, parent `bbc1443` (git13's wave259 squash), 1 file, ancestor of HEAD, blob `20234fc4` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 2071 s (with E1) | The push second itself; builder-side identity (no builder commit in-clone); any split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T05:36:43Z | B (brief) | Flip instant; commit->done = 433 s (E6+E7); position 15/22 | The sha it quotes (NIC; must equal `d504b47e7cb9` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`d504b47`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 22 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 15 of 22 in wave263 (commit and done orders identical, 22/22; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 433 s = tail 169 + dwell 146 + flush 118 | Why the wave held 22 rows; rows outside this allocation (the brief's ~28 claimed READY remainder is explicitly not this wave) |
| E10 | Zero->refill context | probes 05:38:20Z + 05:41:04Z (OPEN=0, B); this study row filed 05:44:24Z (D) | B + D | Replacement-driven refill: study row filed 200 s after probe 2 (367 s after probe 1); 461 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4-check, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| brief-quoted instant -> filing | 2026-12-13T04:15:49Z -> 2026-12-13T04:54:59Z | **-2350 s (quoted instant precedes filing: rejected)** | D (E4 B + E1 D) |
| naive brief-quoted -> LANDED | 04:15:49Z -> 05:36:43Z | 4854 s — exceeds the whole row age; **disproved, never used** | D (E4 B + E7 B) |
| filed -> landed commit | 2026-12-13T04:54:59Z -> 2026-12-13T05:29:30Z | **2071 s = 34m31s** | D (E1 + E6 M) |
| commit -> LANDED note | 05:29:30Z -> 05:36:43Z | **433 s = 7m13s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 2026-12-13T04:54:59Z -> 2026-12-13T05:36:43Z | **2504 s = 41m44s** | D (E1 + E7) |
| READY -> LANDED | **in-clone band [433 s, 2504 s]** | floor = commit->done; ceiling = filed->done (READY cannot precede filing); width 2071 s = filed->commit | D (E1 + E6 + E7) |

The band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and the one relayed instant is disproved for this row. For the 6 cohort seats whose quoted instant is valid (READY >= filed: git11, git16, git17, git23, git29, git42), READY->commit is 874-932 s and READY->done is 1410-1454 s — quoted as a valid-only subset (n=6), never imputed to git26 or pooled with the 16 rejected quotes. Pre-READY work is bounded by filed->commit 2071 s (82.7% of row age); the flip lag is 17.3%.

## Wave table — 05:26Z commit cluster replayed from `main`, joined to the 22 quoted flips

Tier M commit columns replayed this run at HEAD `068963b`; tier B flip/quoted-READY seconds are this row's fill22c brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. `n/p` = the brief-quoted READY instant precedes that row's filing (rejected; its true READY is NIC — never pooled). Tail = last commit - this commit; dwell = first flip - last commit (146 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush | Quoted READY (B) | R->c s | R->done s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git11 | `t_261213044712759cb2` | `b25942e` | 05:26:03Z | 05:34:45Z | 522 | 376 + 146 + 0 | 05:10:31Z (valid) | 932 | 1454 |
| 2 | git29 | `t_2612130410229683fc` | `5a0a422` | 05:26:14Z | 05:34:56Z | 522 | 365 + 146 + 11 | 05:10:47Z (valid) | 927 | 1449 |
| 3 | git16 | `t_261213041018441ccf` | `1adf4f9` | 05:26:21Z | 05:35:02Z | 521 | 358 + 146 + 17 | 05:10:58Z (valid) | 923 | 1444 |
| 4 | git15 | `t_261213044720171f78` | `c255ac3` | 05:26:26Z | 05:35:09Z | 523 | 353 + 146 + 24 | 03:59:46Z (pre-filed) | n/p | n/p |
| 5 | git12 | `t_26121304471483fad5` | `82e44d6` | 05:26:38Z | 05:35:14Z | 516 | 341 + 146 + 29 | 03:56:04Z (pre-filed) | n/p | n/p |
| 6 | git20 | `t_261213044725155f66` | `6176dfe` | 05:26:45Z | 05:35:19Z | 514 | 334 + 146 + 34 | 03:56:19Z (pre-filed) | n/p | n/p |
| 7 | git23 | `t_26121304545490f3ed` | `34b338c` | 05:26:48Z | 05:35:24Z | 516 | 331 + 146 + 39 | 05:11:51Z (valid) | 897 | 1413 |
| 8 | git17 | `t_261213041020ae708b` | `73d5dae` | 05:26:54Z | 05:35:32Z | 518 | 325 + 146 + 47 | 05:11:56Z (valid) | 898 | 1416 |
| 9 | git22 | `t_26121304472832f0a0` | `9034843` | 05:27:03Z | 05:35:38Z | 515 | 316 + 146 + 53 | 04:10:49Z (pre-filed) | n/p | n/p |
| 10 | git32 | `t_26121304473328c672` | `7cad736` | 05:27:05Z | 05:35:44Z | 519 | 314 + 146 + 59 | 03:55:51Z (pre-filed) | n/p | n/p |
| 11 | git35 | `t_261213044737377d65` | `ba6181b` | 05:27:18Z | 05:36:14Z | 536 | 301 + 146 + 89 | 03:57:05Z (pre-filed) | n/p | n/p |
| 12 | git42 | `t_261213041023703e1b` | `2ebede2` | 05:27:23Z | 05:36:19Z | 536 | 296 + 146 + 94 | 05:12:49Z (valid) | 874 | 1410 |
| 13 | git14 | `t_2612130447179f6f88` | `aaf15d8` | 05:27:28Z | 05:36:24Z | 536 | 291 + 146 + 99 | 04:01:54Z (pre-filed) | n/p | n/p |
| 14 | git13 | `t_2612130447168204c7` | `bbc1443` | 05:28:54Z | 05:36:36Z | 462 | 205 + 146 + 111 | 04:01:01Z (pre-filed) | n/p | n/p |
| 15 | **git26 (this seat)** | **`t_2612130454595bf942`** | **`d504b47`** | **05:29:30Z** | **05:36:43Z** | **433** | **169 + 146 + 118** | **04:15:49Z (pre-filed)** | **n/p** | **n/p** |
| 16 | git28 | `t_261213045501ebcfd6` | `da576c3` | 05:29:54Z | 05:36:52Z | 418 | 145 + 146 + 127 | 04:12:50Z (pre-filed) | n/p | n/p |
| 17 | git25 | `t_261213045457c532d1` | `56bdbbc` | 05:30:15Z | 05:37:00Z | 405 | 124 + 146 + 135 | 04:13:28Z (pre-filed) | n/p | n/p |
| 18 | git19 | `t_2612130447248789dc` | `50e6bff` | 05:31:01Z | 05:37:11Z | 370 | 78 + 146 + 146 | 03:55:34Z (pre-filed) | n/p | n/p |
| 19 | git27 | `t_261213044730684f3d` | `d933058` | 05:31:25Z | 05:37:17Z | 352 | 54 + 146 + 152 | 03:55:16Z (pre-filed) | n/p | n/p |
| 20 | git30 | `t_261213045502efdf77` | `c1b461f` | 05:31:41Z | 05:37:22Z | 341 | 38 + 146 + 157 | 04:12:25Z (pre-filed) | n/p | n/p |
| 21 | git33 | `t_261213044735117407` | `10c1512` | 05:32:06Z | 05:37:29Z | 323 | 13 + 146 + 164 | 03:56:32Z (pre-filed) | n/p | n/p |
| 22 | git24 | `t_261213045456e8f5b1` | `16f4ea0` | 05:32:19Z | 05:37:33Z | 314 | 0 + 146 + 168 | 04:14:44Z (pre-filed) | n/p | n/p |

Derived wave numbers (all stdlib, this run): commit span **376 s** (05:26:03Z-05:32:19Z), flip span **168 s** (05:34:45Z-05:37:33Z), dwell (last commit -> first flip) **146 s**; commit->done lags n=22, min 314 s, max 536 s, mean 464.2 s, median 515.5 s; commit order == done order **22/22**. Quoted-READY audit: 6 of 22 instants are valid for their row (git11, git16, git17, git23, git29, git42), 16 precede their row's filing by 2199-3746 s of row-id decode (git26: 2350 s) and are rejected, never pooled. For the valid 6: READY order == done order **6/6** (0 inversions; READY span 138 s 05:10:31Z-05:12:49Z -> done-of-6 span 93 s 05:34:45Z-05:36:19Z = -45 s); READY->commit 874-932 s, READY->done 1410-1454 s. Filed->done for git26 is 2504 s; the rejected naive READY->done would be 4854 s, longer than the row lived — the arithmetic itself disproves the relay.

Cross-wave comparison (same decomposition): wave263 — commit span 376 s, flip span 168 s, dwell 146 s, lags 314-536 s; wave259b (`studies/git26-wave259b-landing-1212.md`, 2026-12-13) — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s; wave256 — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s. Dwell stays in a 116-146 s band across waves (146 s here, growing); the commit span is what moves position 1's lag (now git11's 522 s = 376 + 146 + 0) and compresses late positions (git24's 314 s = 0 + 146 + 168). The per-row spread inside a wave is queue composition (tail+flush), not seat speed.

## READY hygiene — this payload's stanza, against its subject's stanza one cycle earlier

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `068963b`, with the branch naming the row whose payload it rides (`superleader/land_gate.py:139-143` prefix-match against branch head). The subject payload is `studies/git26-wave259b-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Resolves? | Verdict |
|---|---|---|---|---|---|
| **git26 wave259b (subject payload)** | `READY: branch burst/t_2612130454595bf942 @ aa0879d1fec5... (HEAD at this row's freeze; ...)` (`studies/git26-wave259b-landing-1212.md:211`) | **own row — correct** | `aa0879d1fec5106a736b54768d82127ce755d83f` | YES — but it is git37's wave256 landing (2026-12-13T04:44:37Z, row `t_261213035721e7ad6a`), an ancestor of this squash, not this row's builder (absent in-clone, E8) nor landed `d504b47` | **half-fixed, sixth cycle: right branch, wrong-commit sha. The parenthetical honestly labels it freeze HEAD, so no false claim is made in prose — but a machine parser taking the sha at face reads another seat's landing as this row's READY head. No builder commit for this row survives in `--all` to audit the sha against after the fact** |
| git26 wave256 (subject's subject) | `READY: branch burst/t_261213035711445552 @ 1d13db1cf8d2... (HEAD at this row's freeze; ...)` (`studies/git26-wave256-landing-1212.md:226`) | own row — correct | `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` | YES — but git17's wave255 landing (2026-12-13T03:59:20Z, row `t_261213034221b26213`), not this row's builder nor landed `85455dd` | half-fixed: right branch, wrong-commit sha (`studies/git26-wave259b-landing-1212.md:53`) |
| git26 wave251 (subject's subject's subject) | `READY: branch burst/t_26121302363561f1b6 @ fead2d08ae95... (HEAD at this row's freeze; ...)` (`studies/git26-wave251-landing-1212.md:217`) | own row — correct | `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` | YES — but the builder commit's parent, git34's wave249 landing, not this row's landed `6d0fb38` | half-fixed: right branch, wrong-commit sha |
| git26 wave247 | `READY: branch burst/t_261213015208be0670 @ 325df5331888... (HEAD at this row's freeze; ...)` (`studies/git26-wave247-landing-1212.md:215`) | own row — correct | `325df5331888150e7be391e2b932b7100c932c67` | YES — but a Feed commit (2026-12-13T02:01:05Z), not this row's landed `aabe60d` | half-fixed: right branch, wrong-commit sha |
| git26 wave232 | `READY: branch burst/t_2612122233167236fb @ 515968e... (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | own row — correct | `515968e353b54325358e1757e39c21c7df61283f` | YES — but git44's landing commit, not this row's landed `d2cbc61` | half-fixed: right branch, wrong-commit sha |
| git26 wave212 (for contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`, via `studies/git26-wave232-landing-1212.md:97`) | git21's row — wrong | `4a7c2e1` | NO (exit 128) | red, worst kind: wrong row + dead sha |

The progression is still stalled after the first step: branch identity has been right since wave232, while sha identity still quotes whatever HEAD happened to be at freeze time instead of the branch head the hub READY note actually recorded. Under `superleader/land_gate.py:139-143` that sha would fail a prefix-match against this row's branch head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied to artefact text; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof). This cycle, every cohort builder commit is again absent in-clone, so the hub READY sha12 (NIC, E4) is the only surviving copy of the builder head and the brief does not relay it — it relays, for 16 of 22 seats, a READY instant that belongs to an earlier row of the same seat. This file's own §READY therefore puts no sha in the stanza's `@` slot at all (a payload cannot contain its own commit sha); it names the branch and labels the freeze HEAD as base, which is the break this cycle's lesson 2 asks the template to make permanent.

## Findings

**F1 — PASS-EQUIV holds only in its weak form; the stanza sha does not name this row's head.** Commit `d504b47e7cb94b42306a6e4625f34e883ee95245` is the only landed squash carrying `studies/git26-wave259b-landing-1212.md` (1 file), is an ancestor of HEAD, and its blob `20234fc419a55c83b7d233ce31b2c187d1ef5db0` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all` (for any cohort row), so builder-bytes identity is unreplayable here; and the payload's READY stanza (`studies/git26-wave259b-landing-1212.md:211`) quotes `aa0879d`, git37's landing, as its `@` sha. Content landed with squash==HEAD identity; neither builder identity nor stanza-sha identity is this row's (E5, E6, E8).

**F2 — New this wave: the brief's relayed READY instants are mostly another cycle's.** 16 of 22 quoted SEEN+READY instants precede their row's filing instant (row-id decode, validated 2026-12-10) by 2199-3746 s; git26's is 2350 s pre-filed and exactly equals its previous subject's SEEN+READY (`studies/git26-wave259b-landing-1212.md:35`). The naive git26 READY->done (4854 s) exceeds the row's entire filed->done age (2504 s), which disproves it arithmetically without any hub access. Any study that copied the quoted instant as READY would report a 4854 s wait for a row that lived 2504 s. The 6 valid quotes (n=6) cluster tightly (READY->commit 874-932 s) and are the only ones usable as READY legs (E4, wave table).

**F3 — READY->LANDED for git26 is a band, not a point: [433 s, 2504 s].** Floor = commit->done 433 s (git->brief); ceiling = filed->done 2504 s (READY cannot precede filing). Width 2071 s is exactly filed->commit. Reporting the rejected 4854 s point, or imputing the valid-6 median (~1446 s) to git26, would both invent a hub second the clone does not carry (E4, E6, E7).

**F4 — Order is exact, and the lag is composition.** Commit order == done order 22/22 (0 inversions); for the valid-6 subset READY order == done order 6/6. Git26's 433 s decomposes exactly as tail 169 + dwell 146 + flush 118; position 1 (git11) pays 376 + 146 + 0 = 522 s, position 22 (git24) pays 0 + 146 + 168 = 314 s. Dwell grew to 146 s (124 s wave259b; 116 s wave256). No per-row lander-speed claim is made or needed (E9, wave table).

**F5 — First-try is a bounded negative at squash granularity.** Exactly one landed squash names each cohort row in `--all`; the brief chain names no FIX note. No builder commit for any of the 22 rows survives in-clone and no subject branch ref remains, so restate rounds inside the branch and builder==squash identity are both invisible here. Consistency with a first READY, never a per-row verdict (E8).

**F6 — The wrong-sha stanza defect has now repeated for six cycles, and the relay defect joined it.** Wave212: wrong branch + dead sha. Waves 232/247/251/256/259b: right branch + another commit's sha (git44's, a Feed commit, the builder's parent, git17's landing, git37's landing). This wave adds the allocation-relay form: the quoted READY *instant* is the previous cycle's for 16 of 22 seats. Prose honesty (the freeze-HEAD parenthetical) does not save a parser, and template discipline alone has not fixed either half (E5, F2).

**F7 — Zero->refill repeats.** Git26's flip 05:36:43Z -> probes 05:38:20Z (37 s after this flip; 47 s after the last flip at 05:37:33Z) + 05:41:04Z (OPEN=0 each) -> this study row filed 05:44:24Z, 200 s after probe 2 (461 s flip->filing). Same shape as wave259b (probe2 +157 s to filing) and wave256 (+189 s), now slower at the probe leg. A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every relayed READY instant against its row's filing instant before it is quoted, and relay the actual row's READY second + sha12.** 16 of 22 fill22c quotes precede their row's filing (git26 by 2350 s; naive READY->done 4854 s > row age 2504 s) and at least git26's is verbatim its previous subject's instant (`studies/git26-wave259b-landing-1212.md:35`). First testable step: in the brief/allocation builder, assert `ready_at >= decode(row_id)` for every allocated row and carry the hub note's own `at` (today dropped by `notes_of`, `burst/supervisor.py:102-107`), red on 16/22 quotes here, green when the relay names the row it claims. This is new evidence, not a repeat: previous waves' quotes were valid, so the defect was introduced by the relay joining on seat instead of row id. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Stop putting freeze HEAD in the payload stanza's `@` slot; generate the stanza from the builder head after the builder commit exists, and enforce it with a red test scanning landed payloads (branch row-id == landed commit's subject row, quoted sha == that row's builder/branch head or absent).** This payload passes a resolve check (`aa0879d` exists, an ancestor) and still fails: it is git37's landing. Five predecessors failed the same test five ways; a payload also cannot contain its own commit sha, so the honest artefact form is branch-only with the sha left to the hub READY note. Queued since wave232 (`studies/git26-wave232-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut is the sixth consecutive payload — and this file's §READY breaks the pattern (no `@` sha) as the template's first step. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Retain builder refs in-clone and relay the READY sha12 with its second on every fill brief.** PASS-EQUIV's strong form was provable when builder commits survived in `--all`; for all 22 rows this wave `--all` grep returns the squash only. With hub seconds still dropped by `notes_of` (`burst/supervisor.py:102-107`), READY->done stays a band ([433 s, 2504 s] here) and the builder head exists only in the NIC hub READY note. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED and the brief relay carries the READY sha12, red today on both shapes. | 5 | 5 | 4 | 4 | 4 | **22** |
| 4 | **Quote the span/order arithmetic beside every wave lag: commit span 376 s -> done span 168 s (-208 s), flips in exact commit order (22/22) and, on the valid-6 subset, exact READY order (6/6) — so git26's 433 s (15th, tail 169 + dwell 146 + flush 118) is position, not speed.** Price commit->done separately from any READY leg, and never pool the 16 rejected READY quotes into a cohort READY statistic (F2, F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at 05:38:20Z + 05:41:04Z (OPEN=0), refill row filed 05:44:24Z = +200 s after probe 2 (wave259b: +157 s; wave256: +189 s). A growing probe->filing leg is a queue alarm even when landings look fast (F7). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — relay validation (READY >= filing, by row id) (24).** It is the only lesson this cut adds new evidence for at cohort scale: 16 of 22 quoted instants are impossible for the rows they name, the failure is decidable today from row-id decode alone, and every downstream latency number in every sibling study this wave inherits the defect if it is copied uncritically. Lesson 2 (23) is the six-cycle stanza fix, now broken in this file's own §READY; lesson 3 (22) restores strong-form auditability and unbands future cuts; lessons 4-5 keep positions and refill latency from being misread while those fixes land. Lesson 4 ties lesson 2 on total (23) but loses the G tie-break (5 vs 4 on its first criterion as scored here — reporting arithmetic moves no goal by itself).

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the true READY second for git26 is unknown in-clone, so READY->LANDED is the band [433 s, 2504 s]. If the hub relay (not the brief quote) is recovered, the point lands inside the band by construction — filing <= READY <= commit is the only ordering the git record supports.
- The 16 rejected quotes might be a brief-generation join error (seat-keyed, previous cycle) rather than hub error; the artefact finding stands either way: what this row's brief quotes cannot be used as this row's READY. The 6 valid quotes are used only as a labelled subset.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->commit leg (2071 s) bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The wrong-commit sha in the payload stanza (E5/F1, F6) is builder-side template carryover (freeze HEAD quoted as `@` sha, honestly labelled); whether the hub READY note at push carried the correct builder head is NIC, and no builder commit survives in-clone to check (E8).
- First-try is a bounded negative at squash granularity only; builder-side restates and hub-side FIX rounds without a new squash commit would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 22-seat cohort is this brief's allocation; READY-leg statistics are n=6 (valid quotes only), never n=22. Other rows landed in the same cycle (the brief's ~28 claimed READY remainder) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief: 22-seat allocation; git26 `done_at` 05:36:43Z with quoted SEEN+READY 04:15:49Z; sibling flips 05:34:45Z-05:37:33Z; probes 05:38:20Z + 05:41:04Z OPEN=0 each; scoped-landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed squash `d504b47e7cb94b42306a6e4625f34e883ee95245` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 05:29:30Z, parent `bbc1443`, 1 file, blob `20234fc4` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Payload blob `studies/git26-wave259b-landing-1212.md:211` — READY stanza text inside the landed commit (branch `burst/t_2612130454595bf942` @ `aa0879d`, freeze-HEAD parenthetical) | 2026-12-13 | tool (60d) | E5, F1, F6, hygiene |
| S4 | `aa0879d1fec5106a736b54768d82127ce755d83f` — git37 wave256 landing commit (subject "SL-GOAL study git37-wave256-landing-1212 [fill22b]", row `t_261213035721e7ad6a`), committer 2026-12-13T04:44:37Z; ancestor of squash `d504b47` | 2026-12-13 | tool (60d) | E5, F6 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 1, lesson 3 |
| S6 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:139-143` — READY sha prefix-match against branch head | 2026-12-13 | tool (60d) | E5, hygiene, lesson 2 |
| S7 | Cohort squashes (git11 `b25942e` ... git24 `16f4ea0`, 22 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 05:26:03Z-05:32:19Z, one file each, one squash per row, zero builder commits in `--all` | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F4, F5 |
| S8 | `studies/git26-wave259b-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut and this row's subject payload: its subject's SEEN+READY 04:15:49Z at `:35` (the provenance of the rejected quote), half-fixed stanza at freeze HEAD `aa0879d`, wave259b tail+dwell+flush table | 2026-12-13 | tool (60d) | E4, E5, hygiene contrast, F2, F6 |
| S9 | `studies/git26-wave256-landing-1212.md` (git26, 2026-12-13) — the cut before that: strong-form PASS-EQUIV via builder `513f869`, wave256 tail+dwell+flush table, stanza at freeze HEAD `1d13db1` | 2026-12-13 | tool (60d) | Hygiene contrast, F4, F6 |
| S10 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof | 2026-12-11 | tool (60d) | E5, lesson 2 |
| S11 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147-148` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_2612130454595bf942` -> 2026-12-13T04:54:59Z; `t_2612130544245147e9` -> 2026-12-13T05:44:24Z | 2026-12-10 | method (2y) | E1, E4 check, E10 |
| S12 | `tools/study_freshness_check.py:1-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10, S12 = 11 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10); S11 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave263-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave263-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130454595bf942 --oneline` (exactly the squash, no builder/FIX commit — E8); `git rev-parse d504b47:studies/git26-wave259b-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave259b-landing-1212.md`; `git merge-base --is-ancestor d504b47 HEAD` (exit 0); `git show -s --format=%s aa0879d1fec5` names git37's landing, not this row (hygiene); row-id decode of `t_2612130454595bf942` (04:54:59Z) after the brief-quoted 04:15:49Z (E4 rejection)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:50:57Z at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave263-landing-1212.md
44
# >=5 dated sources verified (11 dated tool sources S1-S10,S12 + 1 method S11, 12 Sources rows); checker measured 44 pre-paste, 47 re-measured on the final file state

$ python3 tools/study_freshness_check.py studies/git26-wave263-landing-1212.md
studies/git26-wave263-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
# passes: dated lines inside the 60-day tool threshold at the 2026-12-13 reference

$ git log --all --grep=t_2612130454595bf942 --oneline
d504b47 SL-GOAL study git26-wave259b-landing-1212 [fill10b] (burst agent git26, row t_2612130454595bf942)
# exactly one landed squash names the subject row; no builder or FIX commit in-clone -> first-try bounded negative at squash granularity (E8, F5)

$ git rev-parse d504b47e7cb94b42306a6e4625f34e883ee95245:studies/git26-wave259b-landing-1212.md ; git rev-parse HEAD:studies/git26-wave259b-landing-1212.md
20234fc419a55c83b7d233ce31b2c187d1ef5db0
20234fc419a55c83b7d233ce31b2c187d1ef5db0
# PASS-EQUIV weak form: landed blob == HEAD blob (F1); merge-base --is-ancestor d504b47 HEAD exit 0

$ git show -s --format=%s aa0879d1fec5106a736b54768d82127ce755d83f
SL-GOAL study git37-wave256-landing-1212 [fill22b] (burst agent git37, row t_261213035721e7ad6a)
# hygiene: the payload stanza's quoted sha is git37's landing (freeze HEAD), not this row's (E5, F1, F6)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 118.38s (0:01:58)
# suite result on this file state; this row adds one studies file and no code
```

Arithmetic spot-checks (stdlib `datetime`, this run): brief-quoted->filed -2350 s (rejection) PASS; filed->commit 2071 s PASS; commit->done 433 s PASS; filed->done 2504 s PASS; dwell 146 s PASS; git26 lag = tail 169 + dwell 146 + flush 118 = 433 s PASS — all match §Stage durations and the wave table.

## READY

READY: branch `burst/t_2612130544245147e9` (no `@` sha in this stanza — a payload cannot contain its own commit sha; the hub READY note carries the builder head's sha12, and this worktree's freeze HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` is the base this file was written on, not this row's head; only staged file is `studies/git26-wave263-landing-1212.md`). Subject landed sha `d504b47e7cb94b42306a6e4625f34e883ee95245` (git-measured, ancestor of HEAD, blob-equal to HEAD; no builder commit in-clone). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave263-landing-1212.md (new — this file only)
