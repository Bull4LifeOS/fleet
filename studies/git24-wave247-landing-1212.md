# git24 wave247 landing 1212: subject row t_261212223314d00357 done 01:45:16Z — commit->flip 204 s (2nd smallest of 21), fused SEEN+READY->done relayed point 989 s, row age 11522 s, position 20 of 21 with commit order == flip order 21/21; first-try bounded negative; its READY stanza `@515968e` resolves but does not carry the subject file, so the wave232 lesson-1 red test is still unbuilt 15 cycles later

Study date: 2026-12-13

Slug: `git24-wave247-landing-1212` · Seat: git24 · This row: `t_2612130152060a681e` (fill21, cycle247 replacement) · Subject row: `t_261212223314d00357` (fill5d, cycle232 replacement — the row that wrote `studies/git24-wave232-landing-1212.md`; hub LANDED 2026-12-13T01:45:16Z per this row's brief; filed 2026-12-12T22:33:14Z by row-id decode) · Landed sha: `a00f75a8dc5a23734e358114d4a6ae210bd0b30e` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git24-wave247-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git24-wave247-landing-1212.md` is absent from this worktree (`ls` fails before the first write — the red state), absent from every commit (`git log --all -- studies/git24-wave247-landing-1212.md` is empty; repo-wide grep `wave247` before this write: 0 hits), and the fill21 brief allocates this slug to seat git24 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured this run: `tools/` holds only `study_freshness_check.py`). The note is therefore written in-file ahead of the body, the house substitute recorded at `studies/git24-wave232-landing-1212.md:13-21`.

- **ASKS:** One new file `studies/git24-wave247-landing-1212.md` answering one question: seat git24's just-landed row `t_261212223314d00357` (fill5d, the wave232 study row) flipped done at 2026-12-13T01:45:16Z inside the burst_lander's wave247 sweep (done window 01:44:18Z-01:45:19Z, 21 seats zeroed; leader probes 01:46:06Z + 01:48:55Z OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency or bound, first-try vs FIX, its place in the 21-row cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC) and the tail+dwell+flush decomposition come from the same-seat predecessor `studies/git24-wave232-landing-1212.md` (2026-12-12), which graded a subject whose payload carried an honest `XXX` placeholder READY stanza. The gaps only this file fills: (a) this subject is that predecessor row itself — the auditor audited, one cycle later — and its payload stanza is `@515968e` (the origin/main HEAD at its freeze), so the resolve-and-carry rule from wave232 lesson 1 can be re-measured against its own author; (b) the brief relays one fused SEEN+READY stamp (01:28:47Z) for every seat, so READY->LANDED is a relayed point on that fused stamp, never a hub READY second — graded as such, not relabelled; (c) the cohort is 21 rows, large enough that order preservation and lag order can be checked exactly, not sampled.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df5331888150e7be391e2b932b7100c932c67` (committer 2026-12-12T21:01:05-05:00), replay freeze `date -u` in §CHECK output. Landed commit `a00f75a8dc5a23734e358114d4a6ae210bd0b30e` resolves, is an ancestor of HEAD, names seat git24 + subject row id in its subject, parent `c9e44af` (git12's wave239 commit), child `755639a` (git30), 1 file changed (+191), diff exactly `studies/git24-wave232-landing-1212.md`, blob `fae13195ce44d797539660429b4dc54d49af9422` equals HEAD's blob for that path. Exactly one commit in `--all` names the subject row id. All 21 brief-quoted flips pair to exactly one commit each by row id in the subject; commit order and flip order agree 21/21. The subject payload's READY stanza quotes branch `burst/t_261212223314d00357` @ `515968e` (`studies/git24-wave232-landing-1212.md:185-187`) — a resolving sha that carries git44's wave232 file, not the subject's.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX, branch-retention negative); (3) decode filing and pair all 21 cohort commits against the 21 quoted flips, computing lag/tail/dwell/flush and order preservation with stdlib `datetime`; (4) grade READY from the brief's fused stamp + the payload's own freeze text, never relabel a fused stamp a READY point; (5) re-measure cohort READY-stanza hygiene on the stanza-bearing payloads (resolve-and-carry); (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5 dated sources, in class); evidence table carries row ids + timestamps + the LANDED sha with freeze times stated; READY leg graded on the fused stamp as relayed, never a hub point; first-try stated as a bounded negative; cohort table complete 21/21 with all lags decomposed; ranked conclusion with winner first; `git status` shows only this studies file added (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git24's subject row `t_261212223314d00357` — the fill5d row that wrote `studies/git24-wave232-landing-1212.md`, itself an audit of wave216→wave232 row `t_2612121930145dd6d0` — was flipped done on the hub at 2026-12-13T01:45:16Z inside the burst_lander's wave247 sweep, position 20 of 21 seats zeroed. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the wave, and what does its `@515968e` READY stanza say about fleet hygiene fifteen cycles after wave232 ranked the fix first?

Answer: The landing half is fully git-provable (commit `a00f75a8dc5a23734e358114d4a6ae210bd0b30e`, committer 2026-12-13T01:41:52Z, parent `c9e44af`, blob-equal to HEAD). commit->flip is a measured point, 204 s (3m24s) — the 2nd smallest of the wave's 21 lags (min 203 s git30, max 231 s git22, median 221 s) — never relabelled READY->LANDED. Fused SEEN+READY stamp -> done is a relayed point of 989 s on one hub clock (brief, tier B), tied 2nd smallest of 21. First-try is a bounded negative (exactly one commit names the row; no FIX stanza in the artefact). The stanza `@515968e` resolves — to git44's wave232 commit — but does not carry the subject file: the same resolve-and-carry failure wave232 lesson 1 ranked first, still present in this seat's own payload one cycle later, and in every stanza-bearing cohort payload sampled this run (0 of 7 pass).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T22:33:14Z (D, row-id decode `t_261212223314d00357`)
- Payload wall-clock freeze (in-artefact text): 2026-12-13T01:20:53Z (A: `studies/git24-wave232-landing-1212.md:158`, `date -u` at its CHECK run)
- Fused SEEN+READY stamp: 2026-12-13T01:28:47Z (B, this row's fill21 brief — one stamp for both events, "SEEN+READY 01:28:47Z")
- Landed commit `a00f75a`: 2026-12-13T01:41:52Z (M, committer 2026-12-12T20:41:52-05:00)
- Wave247 flip window: 2026-12-13T01:44:18Z-01:45:19Z (B, 21 quoted `done_at` seconds in this row's brief)
- Subject hub LANDED note: 2026-12-13T01:45:16Z (B, this row's fill21 brief)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 01:48:55Z, OPEN=0 each (B, this row's fill21 brief)
- This study row filed: 2026-12-13T01:52:06Z (D, row-id decode `t_2612130152060a681e`)
- This worktree HEAD: `325df53` (committer 2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z), freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (the text is M because it is inside the landed blob; the instant it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T22:33:14Z | D (decode `t_261212223314d00357`; first 12 digits YYMMDDHHMMSS UTC, method validated 2026-12-10) | Filing instant; filed->LANDED age 11522 s | When git24 claimed it; any commit instant |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; whether the brief read 404 at claim (the fill5d brief is not quoted in this row's brief, and hub notes are not in-clone) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | fused with READY at 2026-12-13T01:28:47Z | B (this row's fill21 brief, one fused stamp) | A checker saw the work no later than the fused stamp; payload text claims suite `5093 passed` (`studies/git24-wave232-landing-1212.md:164-165`, A) | A separate SEEN second; the fused stamp cannot be split into SEEN and READY instants |
| E5 | READY note (in-artefact stanza) | branch `burst/t_261212223314d00357` @ `515968e`; no instant in the stanza | A (text M in blob; `515968e` resolves, M this run) | The stanza names its own branch correctly; the quoted sha resolves to git44's wave232 commit (`515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-13T01:10:19Z) | That the sha carries this row's file — it does not (`git show --name-only 515968e` = `studies/git44-wave232-landing-1212.md` only, M this run); the hub READY second is NIC, and the fused stamp (E4) is its only relayed bound |
| E6 | Landed commit = pushed tip | `a00f75a8dc5a23734e358114d4a6ae210bd0b30e`, committer 2026-12-13T01:41:52Z, parent `c9e44af` (git12, row `t_26121300111375914d`), child `755639a` (git30), 1 file +191, ancestor of HEAD, blob `fae13195` == HEAD blob | M | The content main carries; the push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the hub READY note's text; any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T01:45:16Z | B (this row's fill21 brief) | Flip instant; commit->flip = 204 s; position 20/21 | The sha it quotes (NIC; any quote must equal `a00f75a8dc5a` because exactly one commit carries the file — see E6/F1) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep`); no FIX stanza in the artefact | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 20 of 21 in wave247 (commit order and flip order agree, 21/21) | M + B | Order preservation; the cohort denominator for lag composition; this row's 204 s is the 2nd smallest lag | Why the wave held 21 rows; rows outside this brief's allocation carry no quoted flips here |
| E10 | Row branch retention | `git branch -a --list '*t_261212223314d00357*'` empty at this freeze | M (negative this run) | The readiness half of this row's chain is gone in this clone, not merely NIC — the same negative the predecessor row measured for its own subject (E10 there) | When it was pruned, or whether it survives on another clone/remote |
| E11 | Zero->recover context | probes 01:46:06Z + 01:48:55Z (OPEN=0 each, B); this study row filed 01:52:06Z (D) | B + D | Replacement-driven refill: the study row was filed 191 s (3m11s) after the second probe and 410 s after this row's flip | The board's absolute open count (OPEN=0 is per-seat, B-tier only; the board DB is gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> fused SEEN+READY stamp | 2026-12-12T22:33:14Z -> 2026-12-13T01:28:47Z | **10533 s = 2h55m33s** | D (E1 + E4) |
| payload wall freeze -> fused stamp | 01:20:53Z -> 01:28:47Z | **474 s** | D (A text + E4) — content text frozen 474 s before the fused stamp, consistent with a checker run inside the payload (§CHECK output there claims suite green) |
| fused stamp -> landed commit (push-wait candidate) | 01:28:47Z -> 01:41:52Z | **785 s = 13m05s** | D (E4 + E6) |
| commit -> LANDED note | 01:41:52Z -> 01:45:16Z | **204 s = 3m24s** | D (E6 + E7) |
| filed -> LANDED (row age) | 22:33:14Z -> 01:45:16Z | **11522 s = 3h12m02s** | D (E1 + E7) |
| READY -> LANDED | **relayed point 989 s on the fused stamp** (E4 -> E7), composition 785 s push-wait candidate + 204 s commit->flip | the fused stamp is one hub-clock relay (B) covering both SEEN and READY, so the true READY->LANDED is <= 989 s with the equality holding only if READY sits exactly at the stamp; graded relayed-point, never a hub READY point | D (E4 + E6 + E7) |

The READY->LANDED leg cannot be a hub point: the brief relays one fused SEEN+READY stamp, the stanza carries no instant, and the subject row branch is absent at this freeze (E10). The honest report is the relayed 989 s with its composition named; the 785 s push-wait candidate is named as a candidate because its left endpoint is a fused stamp, not a READY second.

## Wave table — 01:40Z commit cluster replayed from `main`, joined to the 21 quoted flips

Tier M commit columns replayed this run at HEAD `325df53`; tier B flip seconds and fused stamps are this row's fill21 brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. tail = last commit − this commit; dwell = last commit → first flip (142 s, shared); flush = this flip − first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | fused ->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|
| 1 | git22 | `t_2612122146370a83b4` | `2b88b83` | 01:40:27 | 01:44:18 | **231** | 1124 | 89 + 142 + 0 |
| 2 | git20 | `t_261212235745d21a53` | `fae0646` | 01:40:30 | 01:44:20 | **230** | 1091 | 86 + 142 + 2 |
| 3 | git9 | `t_261213003930057640` | `ba3552b` | 01:40:34 | 01:44:23 | **229** | 1094 | 82 + 142 + 5 |
| 4 | git13 | `t_261212235743088fc9` | `a1eed10` | 01:40:37 | 01:44:27 | **230** | 1092 | 79 + 142 + 9 |
| 5 | git19 | `t_26121300111838e186` | `5622eac` | 01:40:41 | 01:44:30 | **229** | 1090 | 75 + 142 + 12 |
| 6 | git16 | `t_261213001116192723` | `761ab40` | 01:40:45 | 01:44:33 | **228** | 1071 | 71 + 142 + 15 |
| 7 | git10 | `t_26121300393228bbc6` | `a993d77` | 01:40:50 | 01:44:37 | **227** | 1061 | 66 + 142 + 19 |
| 8 | git42 | `t_261213004956b676e5` | `dc35370` | 01:40:53 | 01:44:39 | **226** | 1049 | 63 + 142 + 21 |
| 9 | git35 | `t_261213003943df16f5` | `7dc4fb2` | 01:40:58 | 01:44:41 | **223** | 1039 | 58 + 142 + 23 |
| 10 | git11 | `t_2612122357424be8e4` | `b57f3b3` | 01:41:02 | 01:44:44 | **222** | 1040 | 54 + 142 + 26 |
| 11 | git8 | `t_2612130039291396cb` | `6010161` | 01:41:06 | 01:44:47 | **221** | 1042 | 50 + 142 + 29 |
| 12 | git14 | `t_261213001115682ef7` | `6cb6a9e` | 01:41:10 | 01:44:50 | **220** | 1029 | 46 + 142 + 32 |
| 13 | git33 | `t_261213003940f65e71` | `357ccf0` | 01:41:12 | 01:44:53 | **221** | 1027 | 44 + 142 + 35 |
| 14 | git49 | `t_261213003955330de6` | `809ec0e` | 01:41:18 | 01:44:58 | **220** | 1022 | 38 + 142 + 40 |
| 15 | git15 | `t_261213004955492a39` | `18dd16a` | 01:41:24 | 01:45:02 | **218** | 1018 | 32 + 142 + 44 |
| 16 | git23 | `t_2612130039351fe81a` | `9659ca4` | 01:41:29 | 01:45:04 | **215** | 1013 | 27 + 142 + 46 |
| 17 | git26 | `t_2612122233167236fb` | `d2cbc61` | 01:41:39 | 01:45:08 | **209** | 1013 | 17 + 142 + 50 |
| 18 | git17 | `t_261213003934b476a8` | `2fe50d1` | 01:41:45 | 01:45:11 | **206** | 998 | 11 + 142 + 53 |
| 19 | git12 | `t_26121300111375914d` | `c9e44af` | 01:41:48 | 01:45:14 | **206** | 989 | 8 + 142 + 56 |
| 20 | **git24 (this seat)** | **`t_261212223314d00357`** | **`a00f75a`** | **01:41:52** | **01:45:16** | **204** | **989** | **4 + 142 + 58** |
| 21 | git30 | `t_2612122219358f9217` | `755639a` | 01:41:56 | 01:45:19 | **203** | 987 | 0 + 142 + 61 |

Derived wave numbers (all stdlib, this run): commit span **89 s** (01:40:27Z-01:41:56Z), flip span **61 s** (01:44:18Z-01:45:19Z), dwell (last commit -> first flip) **142 s**; quoted lags n = 21, min 203 s, max 231 s, band 28 s, mean 219.9 s, median **221 s**; fused->done n = 21, min 987 s, max 1124 s, mean 1041.8 s, median 1039 s; order preservation **21/21** (commit order == flip order, seat for seat); lags decrease monotonically-ish in commit order (231 → 203) because the flip window (61 s) is shorter than the commit window (89 s). Quiet gap before the cluster: parent of the first wave commit `2b88b83` is `6429788` (git6 wave241) at 01:40:22Z -> first wave commit 01:40:27Z = **5 s** — no quiet gap; the drain is continuous with the preceding fill20 commits. Parentage: 20 of 21 wave commits have a wave commit or `6429788` as parent; git49's parent `42b4661` is git7's fill20 wave241 commit (2026-12-13T01:41:15Z), i.e. the chain interleaves the prior cycle's tail rather than breaking.

## Findings

**F1 — PASS-EQUIV holds; the `@515968e` stanza is the only READY evidence the artefact carries, and it names the wrong file.** Commit `a00f75a8dc5a23734e358114d4a6ae210bd0b30e` is the only commit in `--all` carrying `studies/git24-wave232-landing-1212.md`, is an ancestor of HEAD, and its blob `fae13195ce44d797539660429b4dc54d49af9422` equals HEAD's blob — the landed bytes are exactly what main carries. Against that, the payload's READY stanza (`studies/git24-wave232-landing-1212.md:185-187`) names the correct branch and HEAD-at-freeze `515968e`. That sha resolves (git44's wave232 commit) but its tree carries `studies/git44-wave232-landing-1212.md`, not the subject file (M this run). The stanza is the wave232 lesson-1 failure in its mildest form — resolving, honest about being HEAD-at-freeze, and still uncheckable as "the sha that carries this row's file".

**F2 — The push-wait candidate dominates READY->LANDED; the flip leg is composition.** Relayed fused->done is 989 s = 785 s fused-stamp->commit + 204 s commit->flip. The flip leg decomposes exactly as tail+dwell+flush (4 + 142 + 58, table above, 21/21 sums verified); position 20 pays almost no tail and the second-largest flush. The 203-231 s spread comes from the flip window (61 s) being shorter than the commit window (89 s). 785 s is 79.4% of the relayed leg; why the commit waited ~13 minutes after the fused stamp is not observable in-clone and is not guessed. No per-row lander-speed claim is made or needed.

**F3 — Order preservation is exact at n = 21.** Commit order and flip order agree seat-for-seat across all 21 rows (table above). The lander drained the commit chain in chain order; the monotonic lag decrease (231 → 203 s) is an artefact of window compression, not per-row speed. This is the first git24 cut where the cohort is large enough to grade order preservation as a measured 21/21 rather than a 5/5 sample.

**F4 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the landed artefact carries no FIX stanza; the row landed. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F5 — Audit of an auditor, re-measured against its own ranked lesson.** The landed payload is this seat's wave232 audit, whose lesson 1 (ranked first, 24/25) demanded a red test failing any stanza whose quoted sha is a placeholder, unresolved, or does not carry that row's file (`studies/git24-wave232-landing-1212.md:111`). Fifteen cycles and ~210 landed rows later, this seat's own payload still carries a stanza that fails the carry half of that test (F1), and the cohort sample below shows the failure is fleet-wide, not seat-local. A ranked lesson that is re-measured as still-open at the next cut of the same seat is evidence the ranking never became a build row — the study pipeline produces verdicts faster than the fleet builds the checks they name.

**F6 — Cohort READY hygiene, re-measured this run on the stanza-bearing payloads: 0 of 7 pass resolve-and-carry.** git24 (this subject) and git26 quote `@515968e` — resolves, carries git44's wave232 file only. git13 quotes full sha `7d96bda6e786…` — `git show` this run: bad object (unresolved in this clone). git17 quotes full sha `edb704d8abd3…` — bad object. git16 quotes short sha `2c1ecad` — `git cat-file -e` exits 128. git19, git33 and git42 defer the sha to the row note ("the sha of the commit landing this file goes on the row note") — honest deferral, uncheckable in-artefact. The remaining cohort payloads carry no `READY <branch> <sha>` stanza line at all in their READY sections (graded not-scanned, never assumed). Two full-length shas, one short sha, two HEAD-at-freeze references, three deferrals: no resolve-only check distinguishes the worst case (`@515968e` passes resolution), which is exactly the wave232 lesson-1 argument, now re-measured at n = 7.

**F7 — The zero->recover cycle is replacement-driven and measured again.** Probe 01:46:06Z read 47 s after the last flip of the window (01:45:19Z) and probe 01:48:55Z also read OPEN=0; this study row was filed 01:52:06Z, 191 s after the second probe. A one-row-per-fill pipeline's steady state is OPEN=0 between the flip and the replacement — the refill latency, not the landing rate, is what the probes see.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the wave232 lesson-1 red test: scan every landed payload's READY stanza and fail when the quoted sha is a placeholder, does not resolve, or does not carry that row's file.** Wave247 re-measures 0 of 7 stanza-bearing payloads passing (F6), including this seat's own `@515968e`, which resolves to the wrong file — a resolve-only check passes it. The test was ranked first at wave232 (`studies/git24-wave232-landing-1212.md:111`) and never built; fifteen cycles later the same failure modes recur verbatim. First testable step: read the landed blob's READY stanza, require the exact `READY <branch> <sha>` form (`superleader/ready_note.py:48-65`), resolve the sha, assert `git cat-file -e <sha>:<payload path>`; red on `515968e` (wrong file), `7d96bda…`, `edb704d…`, `2c1ecad` (unresolved), green on `a00f75a8dc5a`. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Stop relaying fused SEEN+READY stamps; publish the two seconds separately, or grade every READY leg a bound.** All 21 wave247 rows arrive with one fused stamp, so READY->LANDED at n = 21 is a relayed point on a fused instant (F2) — the largest leg (785 s push-wait candidate) inherits the fusion error. The payloads' own freeze text (01:20:53Z here, 474 s before the stamp) shows the information exists builder-side; publishing SEEN and READY as separate hub seconds converts every future band into a point. | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **File the build row in the same act as the ranked lesson.** Wave232 ranked the stanza test first with a first testable step; no row built it in the 15 cycles to wave247 (F5). A study whose winner has no row is a verdict without a vehicle. The check is one line on the study row: winner lesson -> named follow-up row id, or an explicit `ABANDON` with reason. | 4 | 4 | 5 | 5 | 5 | **23** |
| 4 | **Report the push-wait leg separately from commit->flip; never relabel either READY->LANDED.** The 785 s candidate and the 204 s flip leg have different owners (builder batch vs lander drain); pooling them hides where the time goes. The relayed 989 s with its composition named is the honest form until the READY second is published separately (lesson 2). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Carry the claim origin second into the wave note beside the flip stamps.** The filed->claim leg is NIC for this subject (E2): not quoted in this row's brief and not in the payload. Publishing it with the wave makes the full filed->claim->READY->commit->flip chain relayable instead of partially NIC. | 2 | 4 | 4 | 4 | 4 | **18** |

**Winner: lesson 1 first — the READY-stanza red test, finally built.** This cut adds the evidence wave232 did not have: its own author's next payload fails the carry half of the test its predecessor ranked first, and the cohort sample shows 0 of 7 passing across all observed failure modes. Lesson 3 (file the row with the lesson) is the mechanism that was missing between wave232 and wave247; lesson 1 is the check that makes the next fifteen cycles measurable instead of anecdotal. Tie note: lessons 1 and 3 both score 23; lesson 1 wins on G (5 vs 4) per the stated tie-break.

## Risks

- Hub note seconds are NIC beyond the brief's fused relay (`burst/supervisor.py:102-107` drops the event `at`); the fused stamp's split into SEEN and READY instants is unobservable in-clone, so the 989 s relayed point is an upper bound on true READY->LANDED, with equality only if READY sits at the stamp.
- The push-wait candidate's mechanism (why the commit waited 785 s after the fused stamp) is not observable in-clone; only the interval is reported, and only as a candidate leg.
- Branch absence (E10) is measured in this clone at this freeze; it does not prove the branch was pruned on every remote, only that this clone cannot re-derive the readiness half from it.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (the board DB is gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 21-seat cohort is this brief's allocation; other rows landed in the same cycle carry no quoted flips here and are not folded into the wave statistics. Cohort hygiene (F6) is graded only on the 7 stanza-bearing payloads measured this run; the rest are named not-scanned, never assumed to pass.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief: 21-seat allocation; `done_at` window 01:44:18Z-01:45:19Z with git24 01:45:16Z; fused SEEN+READY stamps per seat (git24 01:28:47Z); probes 01:46:06Z + 01:48:55Z OPEN=0 each; scoped-landed >=1074 | 2026-12-13 | tool (60d) | E4, E7, E9, E11, wave table |
| S2 | Landed commit `a00f75a8dc5a23734e358114d4a6ae210bd0b30e` — `git show`/`git rev-parse`/`git merge-base`/`git cat-file` in this worktree: committer 01:41:52Z, parent `c9e44af`, child `755639a`, 1 file +191, blob `fae13195` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Row-id decode method: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 (`tests/test_fill23_claim_to_land_1210.py`, Definitions) — `t_261212223314d00357` -> 2026-12-12T22:33:14Z; `t_2612130152060a681e` -> 2026-12-13T01:52:06Z | 2026-12-10 | method (2y) | E1, E11 |
| S4 | Cohort commits (21, listed in wave table) — git-measured this run: commit window 01:40:27Z-01:41:56Z, one file each, blob-equal pattern, order preservation 21/21; pre-wave parent `6429788` at 01:40:22Z (git6 wave241) | 2026-12-13 | tool (60d) | Wave table, F2, F3 |
| S5 | Subject payload (landed blob) `studies/git24-wave232-landing-1212.md`: wall freeze 01:20:53Z (:158), claimed suite `5093 passed` (:164-165), READY stanza `@515968e` (:185-187), lesson-1 ranked test (:111) | 2026-12-13 | tool (60d) | E4, E5, F1, F5 |
| S6 | Same-seat predecessor `studies/git24-wave232-landing-1212.md` (2026-12-12) — tier discipline, tail+dwell+flush decomposition, resolve-and-carry rule, 0-of-5 hygiene scan, dwell method | 2026-12-12 | tool (60d) | Method, F6, lesson 1 |
| S7 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` form and the 12-char cut (present, re-verified this run by `ls`) | 2026-12-13 | tool (60d) | Hygiene scan form, lesson 1 |
| S8 | `superleader/land_gate.py:110` `decide()` — newest-READY decision, FIX-after-READY hold, READY sha prefix-match against branch head (present, re-verified this run) | 2026-12-13 | tool (60d) | E5, F4 |
| S9 | `burst/supervisor.py:102-107` — `notes_of` keeps `by`/`note` and drops the event `at`, so hub note seconds are NIC in-tree | 2026-12-12 | tool (60d) | E2, E3, E4 tiering, lesson 2 |
| S10 | This run's negative measurements: `git branch -a --list '*t_261212223314d00357*'` empty; `git cat-file -e 2c1ecad` exits 128; `git show 7d96bda6e786…` / `edb704d8abd3…` bad object; `git show --name-only 515968e` = git44's wave232 file only | 2026-12-13 | tool (60d) | E10, F1, F6 |
| S11 | `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (present, re-verified this run by `ls`) | 2026-12-13 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git24-wave247-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave247-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261212223314d00357 --oneline` (1 line); `git rev-parse a00f75a:studies/git24-wave232-landing-1212.md` == `git rev-parse HEAD:studies/git24-wave232-landing-1212.md`; `git cat-file -e 2c1ecad` (fails); `git show 7d96bda6e7863ee4904a75bf20f84c2481ac19c7` (bad object); `git show --name-only 515968e` (git44's file only); `git branch -a --list '*t_261212223314d00357*'` (empty)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:05:18Z at HEAD `325df53`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave247-landing-1212.md
40

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 177.03s (0:02:57)

$ python3 tools/study_freshness_check.py studies/git24-wave247-landing-1212.md
studies/git24-wave247-landing-1212.md: dated=17 oldest=2026-12-10 reference=2026-12-13

$ git log --all --grep=t_261212223314d00357 --oneline
a00f75a SL-GOAL study git24-wave232-landing-1212 [fill5d] (burst agent git24, row t_261212223314d00357)

$ git rev-parse a00f75a:studies/git24-wave232-landing-1212.md ; git rev-parse HEAD:studies/git24-wave232-landing-1212.md
fae13195ce44d797539660429b4dc54d49af9422
fae13195ce44d797539660429b4dc54d49af9422

$ git cat-file -e 2c1ecad ; git show --name-only --format= 515968e ; git branch -a --list '*t_261212223314d00357*'
fatal: Not a valid object name 2c1ecad (exit 128)
studies/git44-wave232-landing-1212.md
(empty)
```

## READY

READY: branch `burst/t_2612130152060a681e`; the sha of the commit landing this file goes on the row note (supervisor pushes). Subject landed sha `a00f75a8dc5a23734e358114d4a6ae210bd0b30e` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git24-wave247-landing-1212.md (new — this file only)
