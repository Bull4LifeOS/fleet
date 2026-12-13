# git26 wave267 landing 1212: subject row t_2612130544245147e9 done 06:28:35Z — brief-quoted SEEN+READY 05:58:32Z now validates (+848 s after filing, where wave263's quote was 2350 s before it), READY->LANDED 1803 s as a brief-tier point (1621 s to squash 2b153fc), 1st of 11 in both commit and done order (11/11); payload stanza is the first branch-only pass in seven cycles, but ready_note.parse reads it as branch='branch'

Study date: 2026-12-13

Slug: `git26-wave267-landing-1212` · Seat: git26 · This row: `t_261213063842f10a3b` (SL-GOAL fill11b, cycle267 replacement, filed 2026-12-13T06:38:42Z by row-id decode) · Subject row: `t_2612130544245147e9` (SL-GOAL fill22c, cycle263 replacement — the row that wrote `studies/git26-wave263-landing-1212.md`; hub `done_at` 2026-12-13T06:28:35Z per this row's brief) · Landed sha: `2b153fc003436512df27c4af23504a9afa4937b7` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git26-wave267-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave267-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file) and absent from every commit (`git log --all --oneline -- studies/git26-wave267-landing-1212.md` -> no lines, measured pre-write). The fill11b brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git26-wave263-landing-1212.md:15` and `studies/git26-wave259b-landing-1212.md:15`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave267-landing-1212.md` answering one question: seat git26's just-landed row `t_2612130544245147e9` — the fill22c row that wrote `studies/git26-wave263-landing-1212.md` — flipped done at 2026-12-13T06:28:35Z, one of 11 seats zeroed by the sweep (done window 06:28:35Z-06:29:03Z; leader probes 06:33:33Z + 06:36:02Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the 11-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), freeze-times block, tail+dwell+flush decomposition and scored ranked lessons come from this seat's `studies/git26-wave263-landing-1212.md` (2026-12-13), whose payload is this row's subject. The gaps only this file fills: (1) that payload's READY stanza (`studies/git26-wave263-landing-1212.md:225`) can now be graded against its landed squash `2b153fc` — for the first time in seven git26 cycles it puts no wrong sha in the `@` slot (branch-only, freeze HEAD labelled as base), but `superleader/ready_note.py:122-128` parse() reads its tokens as branch='branch', sha=<branch name>, so it is human-honest and machine-wrong; (2) the brief's quoted SEEN+READY for this row, 05:58:32Z, is *after* filing (05:44:24Z) where the wave263 quote was 2350 s before it — so READY->LANDED is a point this cycle, not a band; (3) the cohort census flips the wave263 lesson by tranche: fill22c quotes are now 5/5 valid, git37/git47 quotes are exactly their previous-cycle stamps and are pre-filed by 3449/3487 s.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993` (freeze `date -u` in §CHECK output). Subject squash `2b153fc003436512df27c4af23504a9afa4937b7` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (a Feed commit), committer 2026-12-13T06:25:33Z, 1 file exactly `studies/git26-wave263-landing-1212.md` (229 insertions), blob `bd073982d90f9dd1c22b8c3ccae17c471341d831` equals HEAD's blob; no builder commit names the row in `--all`. All 11 allocated rows resolve the same way (1 landed squash each, commit window 06:25:33Z-06:26:20Z). Brief relays (tier B): done 06:28:35Z for git26; quoted SEEN+READY 05:58:32Z (valid, E4); probes 06:33:33Z + 06:36:02Z OPEN=0; scoped landed >=1318 (cycle267). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and all 11 cohort squashes (resolve, ancestor, subject, parent, single file, blob vs HEAD for the subject, builder-commit negative for the subject); (3) decode all 12 row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush, and test every quoted READY instant against its row's filing instant, with provenance for the rejected ones; (4) grade the payload's READY stanza against squash and against `ready_note.parse`; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED stated as the 1803 s brief-tier point with its M bounds (filed <= READY <= commit <= done) shown, never upgraded to measured; first-try stated as a bounded negative with the builder-absence caveat; cohort table complete 11/11 with relay census (8 valid, 2 pre-filed with provenance, 1 unquoted) and order preservation measured; payload-stanza finding stated with source file:line and parse output; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_2612130544245147e9` — the fill22c row that wrote `studies/git26-wave263-landing-1212.md` — was filed at 2026-12-13T05:44:24Z, landed as commit `2b153fc` at 06:25:33Z, and flipped done at 06:28:35Z, 1st of 11 seats zeroed by the wave267 sweep. This row's brief quotes its SEEN+READY at 05:58:32Z. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and does the payload stanza now pass?

Answer: The landed content is stable on main (commit `2b153fc003436512df27c4af23504a9afa4937b7`, ancestor of HEAD, blob-equal to HEAD). The quoted 05:58:32Z instant validates for this row: it is 848 s after filing, 1621 s before the squash, and 1803 s before the flip — the ordering filed <= READY <= commit <= done holds, so READY->LANDED (done) is the point 1803 s at brief tier (the hub second itself stays NIC: `notes_of` drops `at`, `burst/supervisor.py:102-107`). This is the flip from wave263, where the same seat's quote preceded filing by 2350 s and forced a band. Cohort census: 8 of 10 quoted instants validate; git37's (05:16:43Z) and git47's (05:16:19Z) are exactly their own wave266 stamps (`studies/git37-wave266-landing-1212.md:33`, `studies/git47-wave266-landing-1212.md:23`), pre-filed by 3449 s and 3487 s, and are rejected; git12's is unquoted. First-try is a bounded negative: exactly one landed squash names each cohort row in `--all` and no builder commit survives in-clone for the subject. The payload's READY stanza (`studies/git26-wave263-landing-1212.md:225`) is the first of seven git26 cycles to name the right branch with no wrong sha — and `parse()` still misreads it (branch='branch', sha=<branch name>, measured this run), because an artefact stanza is not a hub note. Cohort: git26 is 1st in commit and done order; commit order == done order 11/11; its 182 s commit->done lag = tail 47 + dwell 135 + flush 0.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:24Z (D, row-id decode `t_2612130544245147e9`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- Builder commit for the subject row: none in-clone (`--all` grep returns the squash only) (M negative)
- Brief-quoted SEEN + READY instant: 2026-12-13T05:58:32Z (B, this row's brief) — **valid for this row: +848 s after filing, +1621 s before the squash**
- True separate SEEN / READY seconds for the subject row: not in this clone; the brief relays one fused second (NIC)
- Landed commit `2b153fc`: 2026-12-13T06:25:33Z (M, committer 2026-12-13T01:25:33-05:00)
- Wave267 flip window: 2026-12-13T06:28:35Z-06:29:03Z (B, 11 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T06:28:35Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T06:33:33Z and 2026-12-13T06:36:02Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T06:38:42Z (D, row-id decode `t_261213063842f10a3b`)
- This worktree HEAD: `9a5f64274a4fed10faae40a355afdd5c2bf8d993`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git and the parser, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:24Z | D (decode `t_2612130544245147e9`) | Filing instant; filed->done row age 2651 s; filed in the 05:44:02Z-05:44:29Z fill22c cluster (git11/git24/git28/git29 same minute) | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill11b brief relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | brief-quoted combined instant 2026-12-13T05:58:32Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when pushed + pytest rc 0; sha from `git rev-parse HEAD` at `:532`) | B (brief instant, validates) + M (form) | The instant is arithmetically this row's: filed 05:44:24Z <= READY 05:58:32Z <= commit 06:25:33Z <= done 06:28:35Z; the row did produce a commit, push, and pass pytest (landed squash exists, E6) | The separate SEEN and READY seconds (fused in the relay); the pytest tail line; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8) |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_2612130544245147e9 (no @ sha in this stanza — ...)` (`studies/git26-wave263-landing-1212.md:225`) | A (text M; identity + parse graded M) | Branch names this row (correct); no `@` sha at all — the first git26 payload in seven cycles with no wrong-commit sha (wave212 wrong branch + dead sha; waves 232/247/251/256/259b right branch + another commit's sha, hygiene table in `studies/git26-wave263-landing-1212.md:111-118`); freeze HEAD `068963b` honestly labelled "the base this file was written on, not this row's head" | That any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`); fed to `superleader/ready_note.py:107-130` parse(), this stanza yields branch='branch', sha='burst/t_2612130544245147e9' (measured this run) — a machine scan of artefact text as if it were a hub note misreads it |
| E6 | Landed commit = pushed tip | `2b153fc003436512df27c4af23504a9afa4937b7`, committer 2026-12-13T06:25:33Z, parent `0a7a21b` (a Feed commit), 1 file / 229 insertions, ancestor of HEAD, blob `bd073982` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 2469 s and READY->commit = 1621 s (with E1, E4) | The push second itself; builder-side identity (no builder commit in-clone); any split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T06:28:35Z | B (brief) | Flip instant; commit->done = 182 s (E6+E7); position 1/11 in done order; READY->done = 1803 s (E4+E7) | The sha it quotes (NIC; must equal `2b153fc00343` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`2b153fc`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 11 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 1 of 11 in wave267 (commit and done orders identical, 11/11; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 182 s = tail 47 + dwell 135 + flush 0 | Why the sweep held 11 rows; rows outside this allocation (other cycle267 landings are not in this brief) |
| E10 | Zero->refill context | probes 06:33:33Z + 06:36:02Z (OPEN=0, B); this study row filed 06:38:42Z (D) | B + D | Replacement-driven refill: study row filed 160 s after probe 2 (309 s after probe 1); 547 s after the last flip (06:29:03Z) | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> brief-quoted SEEN+READY | 2026-12-13T05:44:24Z -> 2026-12-13T05:58:32Z | **+848 s (validates: READY after filing)** | D (E1 + E4 B) |
| READY -> landed commit | 05:58:32Z -> 06:25:33Z | **1621 s = 27m01s** | D (E4 B + E6 M) |
| commit -> LANDED note | 06:25:33Z -> 06:28:35Z | **182 s = 3m02s** | D (E6 M + E7 B) |
| READY -> LANDED (done) | 05:58:32Z -> 06:28:35Z | **1803 s = 30m03s (brief-tier point)** | D (E4 B + E7 B), bounded by E6 |
| filed -> landed commit | 2026-12-13T05:44:24Z -> 2026-12-13T06:25:33Z | **2469 s = 41m09s** | D (E1 + E6 M) |
| filed -> LANDED (row age) | 2026-12-13T05:44:24Z -> 2026-12-13T06:28:35Z | **2651 s = 44m11s** | D (E1 + E7) |

The point stays brief-tier, made honest by its bounds: the ordering filed <= READY <= commit <= done is checkable in-clone (848 + 1621 = 2469; 1621 + 182 = 1803) and the rejected alternative would have to break it. Contrast wave263 for this same seat: quote 2350 s *before* filing, naive READY->done 4854 s > row age 2504 s, READY->LANDED honestly a band [433 s, 2504 s] (`studies/git26-wave263-landing-1212.md:65-72`). This cycle the quote passes the only in-clone test available and the band collapses to the relayed point — with the relay still B-tier, because the hub `at` is dropped by `notes_of` (`burst/supervisor.py:102-107`). Pre-READY work is bounded by filed->READY 848 s (32.0% of row age on the relay); READY->commit is 61.1%; the flip lag is 6.9%.

## Wave table — 06:25Z commit cluster replayed from `main`, joined to the 11 quoted flips

Tier M commit columns replayed this run at HEAD `9a5f642`; tier B flip/quoted-READY seconds are this row's fill11b brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. `n/p` = the brief-quoted READY instant precedes that row's filing (rejected; provenance given, never pooled) or is unquoted. Tail = last commit - this commit; dwell = first flip - last commit (135 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush | Quoted READY (B) | R->c s | R->done s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **git26 (this seat)** | **`t_2612130544245147e9`** | **`2b153fc`** | **06:25:33Z** | **06:28:35Z** | **182** | **47 + 135 + 0** | **05:58:32Z (valid, +848)** | **1621** | **1803** |
| 2 | git11 | `t_2612130544023c1fcc` | `0078ab7` | 06:25:35Z | 06:28:38Z | 183 | 45 + 135 + 3 | 05:58:40Z (valid, +878) | 1615 | 1798 |
| 3 | git24 | `t_261213054421a933a5` | `20ba090` | 06:25:38Z | 06:28:40Z | 182 | 42 + 135 + 5 | 05:58:41Z (valid, +860) | 1617 | 1799 |
| 4 | git28 | `t_261213054427fb6f98` | `5ed311c` | 06:25:40Z | 06:28:43Z | 183 | 40 + 135 + 8 | 05:58:59Z (valid, +872) | 1601 | 1784 |
| 5 | git29 | `t_261213054429dc0e51` | `b807b49` | 06:25:42Z | 06:28:45Z | 183 | 38 + 135 + 10 | 05:59:20Z (valid, +891) | 1582 | 1765 |
| 6 | git12 | `t_261213061633949c18` | `a8d3089` | 06:25:44Z | 06:28:47Z | 183 | 36 + 135 + 12 | unquoted (n/p) | n/p | n/p |
| 7 | git37 | `t_2612130614123636a5` | `f98937d` | 06:25:46Z | 06:28:50Z | 184 | 34 + 135 + 15 | 05:16:43Z (pre-filed -3449) | n/p | n/p |
| 8 | git44 | `t_261213061421cb2303` | `cab48c5` | 06:25:56Z | 06:28:55Z | 179 | 24 + 135 + 20 | 06:24:19Z (valid, +598) | 97 | 276 |
| 9 | git41 | `t_261213061418e9b8ba` | `4bc3d9f` | 06:26:07Z | 06:28:58Z | 171 | 13 + 135 + 23 | 06:24:49Z (valid, +631) | 78 | 249 |
| 10 | git47 | `t_26121306142698df5d` | `34cc1fc` | 06:26:16Z | 06:29:00Z | 164 | 4 + 135 + 25 | 05:16:19Z (pre-filed -3487) | n/p | n/p |
| 11 | git34 | `t_261213061408ef4e01` | `53716bf` | 06:26:20Z | 06:29:03Z | 163 | 0 + 135 + 28 | 06:25:16Z (valid, +668) | 64 | 227 |

Derived wave numbers (all stdlib, this run): commit span **47 s** (06:25:33Z-06:26:20Z), flip span **28 s** (06:28:35Z-06:29:03Z), dwell (last commit -> first flip) **135 s**; commit->done lags n=11, min 163 s, max 184 s, mean 177.9 s, median 182 s; commit order == done order **11/11**. Quoted-READY audit: 8 of 10 quoted instants are valid for their row (fill22c tranche 5/5: git11, git24, git26, git28, git29; fill20c tranche 3/5: git34, git41, git44), 2 precede their row's filing and are rejected with provenance — git37's 05:16:43Z is exactly its wave266 row's SEEN+READY (`studies/git37-wave266-landing-1212.md:33`; its naive READY->done would be 4327 s against a filed->done age of 878 s), git47's 05:16:19Z is exactly its wave266 row's SEEN+READY (`studies/git47-wave266-landing-1212.md:23`; naive 4361 s vs age 874 s); git12's instant is unquoted in the brief. For the valid 8: READY order == done order **8/8** (0 inversions). But the valid legs form two clusters that must never be pooled: fill22c READY->commit 1582-1621 s (n=5, tight 39 s range) vs fill20c READY->commit 64-97 s (n=3, tight 33 s range) — a pooled mean near 970 s is a wait no row in this wave had. Filed->done for git26 is 2651 s; pre-filed rows git37/git47 lived 878/874 s, so any copy of their quoted instant as READY reports a wait ~5x the row's whole life.

Cross-wave comparison (same decomposition): wave267 — commit span 47 s, flip span 28 s, dwell 135 s, lags 163-184 s; wave263 (`studies/git26-wave263-landing-1212.md`, 2026-12-13) — commit span 376 s, flip span 168 s, dwell 146 s, lags 314-536 s; wave259b — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s. Dwell stays in a 124-146 s band across waves (135 s here); the commit span collapsed 376 s -> 47 s, which is why position 1's lag fell from 522 s (wave263 git11 = 376 + 146 + 0) to 182 s (wave267 git26 = 47 + 135 + 0). The per-row spread inside a wave is queue composition (tail+flush, now a 21 s band), not seat speed.

## READY hygiene — the subject payload's stanza, against its six predecessors

Machine-checkable means the exact stanza form `READY <branch> <sha12>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone, with the branch naming the row whose payload it rides and the sha prefix-matching that row's branch head (`superleader/land_gate.py:142-143`). The subject payload is `studies/git26-wave263-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Verdict |
|---|---|---|---|---|
| **git26 wave263 (subject payload)** | `READY: branch burst/t_2612130544245147e9 (no @ sha in this stanza — ...)` (`studies/git26-wave263-landing-1212.md:225`) | **own row — correct** | **none in the `@` slot**; freeze HEAD `068963b` labelled "the base this file was written on, not this row's head" | **first pass in seven cycles on honesty: no other commit's sha is cited as this row's head. Not machine-parseable as a hub note: `parse()` (`superleader/ready_note.py:122-128`) reads branch='branch', sha='burst/t_2612130544245147e9' (measured this run) — correct only because artefact text is never fed to the lander as a note** |
| git26 wave259b (subject's subject) | `READY: branch burst/t_2612130454595bf942 @ aa0879d1fec5...` (`studies/git26-wave259b-landing-1212.md:211`) | own row — correct | `aa0879d` = git37's wave256 landing | half-fixed: right branch, wrong-commit sha (`studies/git26-wave263-landing-1212.md:113`) |
| git26 waves 256 / 251 / 247 / 232 | same form, freeze HEAD quoted as `@` sha (`studies/git26-wave263-landing-1212.md:114-117`) | own row — correct | git17's landing / builder's parent / a Feed commit / git44's landing | half-fixed, four cycles running |
| git26 wave212 (contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave263-landing-1212.md:118`) | git21's row — wrong | dead (exit 128) | red, worst kind |

The progression finally moves: six cycles quoted whatever HEAD happened to be at freeze time as the row's `@` sha (a false proof under `studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit); the subject payload puts nothing in that slot and labels freeze HEAD as base. That is the honest artefact form — a payload cannot contain its own commit sha. But it does not satisfy the parser grammar: `READY:` is recognised as kind READY (`superleader/ready_note.py:96-97`) and then tokens are taken positionally, so a scanner that treated artefact stanzas as hub notes would extract branch='branch'. The hub note posted at push is unaffected — `burst/supervisor.py:537-538` posts the exact `SEEN:` / `READY <branch> <sha12>` form from the branch head (`:532`). The remaining defect is therefore narrower than wave263's lesson 2: the artefact template's `READY:` prefix invites a parse it cannot survive. Either drop the prefix in artefacts or generate the stanza post-commit with the builder sha; never leave fix-by-convention. This file's own §READY keeps the branch-only form for the same self-reference reason and labels its freeze HEAD as base, not head.

## Findings

**F1 — PASS-EQUIV holds only in its weak form; the stanza now cites no wrong sha.** Commit `2b153fc003436512df27c4af23504a9afa4937b7` is the only landed squash carrying `studies/git26-wave263-landing-1212.md` (1 file, 229 insertions), is an ancestor of HEAD, and its blob `bd073982d90f9dd1c22b8c3ccae17c471341d831` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all`, so builder-bytes identity is unreplayable here; and the payload's READY stanza (`studies/git26-wave263-landing-1212.md:225`) names the right branch with no sha in the `@` slot — honest, where its six predecessors cited another commit (E5, E6, E8).

**F2 — The relay healed for this row and its tranche, not for the cohort.** Git26's quoted 05:58:32Z is +848 s after filing (wave263: -2350 s, rejected). Fill22c tranche: 5/5 quoted instants valid, filed->READY 848-891 s, READY->commit 1582-1621 s. Fill20c tranche: git34/git41/git44 valid (READY->commit 64-97 s — a different cluster, filed later into the same squash batch) but git37 and git47 carry exactly their wave266 stamps (05:16:43Z at `studies/git37-wave266-landing-1212.md:33`; 05:16:19Z at `studies/git47-wave266-landing-1212.md:23`), pre-filed by 3449/3487 s with naive waits ~5x their row ages. Git12's instant is unquoted. Census: 8 valid, 2 rejected with provenance, 1 missing (E4, wave table).

**F3 — READY->LANDED for git26 is a point this cycle: 1803 s (1621 s to squash + 182 s squash->done).** It is brief-tier at both ends (fused relay second, NIC hub `at`), bounded in-clone by the measured squash, and the ordering filed <= READY <= commit <= done holds exactly. Reporting the wave263 band method here would discard a relay that passes the only test available; reporting the point as measured would overclaim its tier. Both errors are named so neither is made (E4, E6, E7).

**F4 — Order is exact, and the lag is composition, now compressed.** Commit order == done order 11/11; for the valid-8 subset READY order == done order 8/8. Git26's 182 s decomposes exactly as tail 47 + dwell 135 + flush 0; position 11 (git34) pays 0 + 135 + 28 = 163 s. Dwell 135 s (146 s wave263; 124 s wave259b, same band); commit span collapsed to 47 s (376 s wave263), so the whole wave's lags sit in a 21 s band (163-184 s). No per-row lander-speed claim is made or needed (E9, wave table).

**F5 — First-try is a bounded negative at squash granularity.** Exactly one landed squash names each of the 11 cohort rows in `--all`; the brief chain names no FIX note. No builder commit for the subject row survives in-clone and no subject branch ref remains, so restate rounds inside the branch and builder==squash identity are both invisible here. Consistency with a first READY, never a per-row verdict (E8).

**F6 — The stanza defect is half-fixed by form, and the parser trap is the residue.** Seven-cycle progression: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 subject (this payload) right branch + no sha slot (first honest form) — but `ready_note.parse` reads branch='branch', sha=<branch name> from its `READY:` line (measured). Artefact stanzas are builder-side text, never hub notes (`studies/evidence-sha-discipline-1210.md`, 2026-12-11); the hub form itself is exact (`burst/supervisor.py:537-538`). The template fix that remains is mechanical: no `READY:` prefix in artefacts, or a post-commit-generated stanza (E5, hygiene).

**F7 — Zero->refill repeats at the same tempo.** Last flip 06:29:03Z -> probes 06:33:33Z (270 s after the last flip) + 06:36:02Z (OPEN=0 each) -> this study row filed 06:38:42Z, 160 s after probe 2 (309 s after probe 1; wave263: +200 s after probe 2). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — assert `ready_at >= decode(row_id)` in the brief/allocation builder for every tranche, and quote the stamp of the row named, never the seat's previous row.** New evidence this wave: the assertion would now pass fill22c 5/5 (git26 flipped from -2350 s pre-filed in wave263 to +848 s valid here) yet still catch git37 (-3449 s) and git47 (-3487 s), whose quoted 05:16:43Z/05:16:19Z are verbatim their wave266 stamps (`studies/git37-wave266-landing-1212.md:33`, `studies/git47-wave266-landing-1212.md:23`) — the seat-keyed join defect survives in the fill20c tranche. First testable step: builder-side assert red on those 2 of 10 quotes, green when each relayed second belongs to its row; also relay git12-class missing instants as missing, never silently. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Fix the artefact stanza template so honesty survives the parser: drop the `READY:` prefix from payload stanzas (or generate them post-commit with the builder sha), and add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit).** Seven cycles: six quoted wrong shas, the seventh (this payload, `studies/git26-wave263-landing-1212.md:225`) quotes none — the first honest form — yet `parse()` reads branch='branch' from it (measured, `superleader/ready_note.py:122-128`). A test that parses artefact stanzas as notes would have caught both shapes; the hub form (`burst/supervisor.py:537-538`) needs no change. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Report READY legs by cluster, never pooled, beside the span arithmetic (commit span 47 s -> flip span 28 s, dwell 135 s, exact order 11/11 and 8/8).** Valid READY->commit here is 1582-1621 s (fill22c, n=5) or 64-97 s (fill20c, n=3); any pooled mean invents a wait no row had, and any pooled statistic including the 2 rejected quotes is worse. Price commit->done (163-184 s, tail+dwell+flush) separately from every READY leg (F2, F4). | 3 | 5 | 5 | 5 | 5 | **23** |
| 4 | **Relay the hub `at` and READY sha12 with every fill brief (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-107`); retain builder refs in-clone.** Git26's point is valid but still B-tier at both ends, git12's instant is unquoted, and with no builder commit in `--all` the hub READY sha12 is the only surviving copy of the builder head. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today. | 5 | 5 | 4 | 3 | 4 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at 06:33:33Z + 06:36:02Z (OPEN=0), refill row filed 06:38:42Z = +160 s after probe 2 (wave263: +200 s; wave259b crop: +157 s). A growing probe->filing leg is a queue alarm even when landings look fast (F7). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — per-row relay validation in the builder (24).** It is the only lesson this cut adds tranche-level evidence for: the defect wave263 found at 16/22 is healed in fill22c (5/5 valid, this row included) and alive in fill20c (2 exact previous-cycle stamps), so the fix is a builder assertion by row id, decidable today with row-id decode alone, and every sibling study this wave inherits the defect if it copies git37's or git47's quote. Lesson 2 (23) closes the seven-cycle stanza saga at its parser residue; lesson 3 (23) stops pooled READY statistics from inventing waits; lesson 4 (21) upgrades future points from B-tier to measured; lesson 5 (21) keeps refill latency visible. Lessons 2 and 3 tie on total; lesson 2 ranks first on the G tie-break as scored (a false-proof sha form corrupts evidence itself, a reporting choice only misreads it).

## Risks

- The SEEN+READY second is a fused brief relay (B-tier); the separate SEEN text, its own second, and the hub READY sha12 are NIC (`burst/supervisor.py:102-107` drops the event `at`). The 1803 s point inherits that tier at both ends; its in-clone bounds (filed <= READY <= commit <= done) are M/D, its value is B.
- The 2 rejected quotes (git37, git47) are proven previous-cycle stamps by exact-match provenance, but whether the join error is in the brief builder or upstream hub relay is NIC here; the artefact finding stands either way: what this brief quotes for those rows cannot be used as their READY.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->READY leg (848 s) bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The payload stanza (E5/F6) is builder-side template text; whether the hub READY note at push carried the correct builder head is NIC, and no builder commit survives in-clone to check (E8). The exact hub form (`burst/supervisor.py:537-538`) is code-proven, its posting on this row is not in-clone provable beyond the landed squash's existence.
- First-try is a bounded negative at squash granularity only; builder-side restates and hub-side FIX rounds without a new squash commit would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 11-seat cohort is this brief's allocation; READY-leg statistics are n=8 valid (in two clusters, never pooled), never n=11. Other rows landed in cycle267 (scoped landed >=1318, B) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill11b brief: 11-seat allocation; git26 `done_at` 06:28:35Z with quoted SEEN+READY 05:58:32Z; sibling flips 06:28:38Z-06:29:03Z; probes 06:33:33Z + 06:36:02Z OPEN=0 each; scoped-landed >=1318 (cycle267) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed squash `2b153fc003436512df27c4af23504a9afa4937b7` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 06:25:33Z, parent `0a7a21b`, 1 file / 229 insertions, blob `bd073982` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Payload blob `studies/git26-wave263-landing-1212.md:225` — READY stanza text inside the landed commit (branch `burst/t_2612130544245147e9`, no `@` sha, freeze HEAD labelled as base) | 2026-12-13 | tool (60d) | E5, F1, F6, hygiene |
| S4 | `studies/git26-wave263-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut and this row's subject payload: rejected pre-filed quote (-2350 s) and band method at `:65-72`, six-cycle hygiene table at `:111-118`, wave263 tail+dwell+flush table | 2026-12-13 | tool (60d) | E4 contrast, hygiene, F2-F4 contrast |
| S5 | Cohort squashes (git26 `2b153fc` ... git34 `53716bf`, 11 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 06:25:33Z-06:26:20Z, one file each, one squash per row | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F4, F5 |
| S6 | Provenance of the rejected quotes: `studies/git37-wave266-landing-1212.md:33` (git37 SEEN+READY 05:16:43Z, sha `2bdcc9adc5e1`) and `studies/git47-wave266-landing-1212.md:23` (git47 SEEN+READY 05:16:19Z) — exact matches to this brief's git37/git47 quotes | 2026-12-13 | tool (60d) | F2, wave table, lesson 1 |
| S7 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 4 |
| S8 | `superleader/ready_note.py:48-65` (`READY <branch> <sha12>` writer), `:96-97` (`READY:` recognised), `:107-130` (positional `parse()`); `superleader/land_gate.py:142-143` (READY sha prefix-match against branch head) | 2026-12-13 | tool (60d) | E5, F6, hygiene, lesson 2 |
| S9 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof; artefact text is not a hub note | 2026-12-11 | tool (60d) | E5, F6, lesson 2 |
| S10 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147-148` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_2612130544245147e9` -> 2026-12-13T05:44:24Z; `t_261213063842f10a3b` -> 2026-12-13T06:38:42Z | 2026-12-10 | method (2y) | E1, E4 check, E10, lesson 1 |
| S11 | `tools/study_freshness_check.py:4-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line; `ls tools/test_study_door.py` -> No such file (measured this run) | 2026-12-10 | tool (60d) | §STUDY note, §CHECK, source classing |

Dated tally: S1-S9, S11 = 10 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10 in S10/S11 lines); S10 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave267-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave267-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave267-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130544245147e9 --oneline` (exactly the squash, no builder/FIX commit — E8); `git rev-parse 2b153fc003436512df27c4af23504a9afa4937b7:studies/git26-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave263-landing-1212.md`; `git merge-base --is-ancestor 2b153fc003436512df27c4af23504a9afa4937b7 HEAD` (exit 0); row-id decode of `t_2612130544245147e9` (05:44:24Z) before the quoted 05:58:32Z (E4 validation); `ready_note.parse` of the payload stanza line (E5 parser trap)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T06:50:57Z at HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave267-landing-1212.md
39
# >=5 dated sources verified (10 dated tool sources S1-S9,S11 + 1 method S10, 11 Sources rows); checker measured 39 pre-paste

$ python3 tools/study_freshness_check.py studies/git26-wave267-landing-1212.md
studies/git26-wave267-landing-1212.md: dated=18 oldest=2026-12-10 reference=2026-12-13
# passes: dated lines inside the 60-day tool threshold at the 2026-12-13 reference

$ git log --all --grep=t_2612130544245147e9 --oneline
2b153fc SL-GOAL study git26-wave263-landing-1212 [fill22c] (burst agent git26, row t_2612130544245147e9)
# exactly one landed squash names the subject row; no builder or FIX commit in-clone -> first-try bounded negative at squash granularity (E8, F5)

$ git rev-parse 2b153fc003436512df27c4af23504a9afa4937b7:studies/git26-wave263-landing-1212.md ; git rev-parse HEAD:studies/git26-wave263-landing-1212.md
bd073982d90f9dd1c22b8c3ccae17c471341d831
bd073982d90f9dd1c22b8c3ccae17c471341d831
# PASS-EQUIV weak form: landed blob == HEAD blob (F1); merge-base --is-ancestor 2b153fc HEAD exit 0

$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_2612130544245147e9 (no @ sha in this stanza'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_2612130544245147e9', 'text': 'READY: branch burst/t_2612130544245147e9 (no @ sha in this stanza'}
# hygiene: the payload stanza parses as branch='branch', sha=<branch name> (E5, F6)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 100.10s (0:01:40)
# suite result on this file state; this row adds one studies file and no code
```

Arithmetic spot-checks (stdlib `datetime`, checker this run): filed->READY 848 s PASS; READY->commit 1621 s PASS; commit->done 182 s PASS; READY->done 1803 s PASS; filed->done 2651 s PASS; git37 quote-decode -3449 s and git47 -3487 s PASS; dwell 135 s PASS; git26 lag = tail 47 + dwell 135 + flush 0 = 182 s PASS — all match §Stage durations and the wave table. Cohort squashes replayed by the checker: 11/11 rows have exactly 1 squash in `--all`, commit span 47 s, commit order == done order 11/11.

## READY

READY: branch `burst/t_261213063842f10a3b` (no `@` sha in this stanza — a payload cannot contain its own commit sha; the hub READY note carries the builder head's sha12, and this worktree's freeze HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993` is the base this file was written on, not this row's head; only staged file is `studies/git26-wave267-landing-1212.md`). Subject landed sha `2b153fc003436512df27c4af23504a9afa4937b7` (git-measured, ancestor of HEAD, blob-equal to HEAD; no builder commit in-clone). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave267-landing-1212.md (new — this file only)
