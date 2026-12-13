# git48 wave232 landing 1212: subject row t_26121219304076d931 done 22:28:34Z — commit->flip 155 s, row age 10674 s, READY->LANDED band [155, 6467] s with a 6312 s push-wait leg, position 4 of 5, first-try in clone; the in-artefact READY stanza quotes another row's sha (6f0e39b = git31's commit)

Study date: 2026-12-12

Slug: `git48-wave232-landing-1212` · Seat: git48 · This row: `t_2612122233194bb95f` (fill5d, cycle232 replacement, filed 2026-12-12T22:33:19Z) · Subject row: `t_26121219304076d931` (SL-GOAL fill19, cycle216/232 replacement — the row that wrote `studies/git48-wave216-landing-1212.md`; hub LANDED note 2026-12-12T22:28:34Z per this row's brief) · Landed sha: `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3` (git-measured; on `main`, ancestor of HEAD at this freeze)

FILES: studies/git48-wave232-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git48-wave232-landing-1212.md` is absent from this worktree (measured before this row's first write: `ls studies/ | grep -c wave232` = 0 — no wave-232 study of any seat was present; after the write it is 1, this file), absent from every commit (`git log --all -- studies/git48-wave232-landing-1212.md` is empty) and from every ref this clone holds. `ls studies/ | wc -l` = 672 before this row's file (673 after); no `wave232` slug of any seat existed, so no slug reuse. The fill5d brief allocates this slug to seat git48 alone; the four sibling studies (git24/git26/git44/git49) are separate slugs and separate files. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-12: `ls tools/` holds `study_freshness_check.py` only among study tools; the same absence is recorded in-tree by `studies/git26-wave212-landing-1212.md:28-31`). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave216-landing-1212.md:16-24`).

- **ASKS:** One new file `studies/git48-wave232-landing-1212.md` answering one question: seat git48's just-landed row `t_26121219304076d931` flipped done at 2026-12-12T22:28:34Z inside the burst_lander's wave232 drain (commit window 22:25:33Z-22:26:07Z, flip window 22:28:23Z-22:28:36Z) that zeroed five seats (leader probes 22:28:43Z + 22:30:57Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency or bound, first-try vs FIX, its place in the wave cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), the two-clock pairing keyed by row id, and the tail+dwell+flush lag decomposition come from this seat's `studies/git26-wave212-landing-1212.md` (2026-12-12) and `studies/git48-wave216-landing-1212.md` (2026-12-12); the READY-vs-LANDED sha rule comes from `studies/evidence-sha-discipline-1210.md` (2026-12-11). The gaps only this file fills: (a) the subject row is the row that WROTE the wave216 study, so this is the first cut in this line whose subject payload is itself a landing study — an audit of an auditor; (b) the READY leg is in-artefact for the first time (the landed blob carries the stanza's branch/sha/freeze), so READY->LANDED gets a bounded band with a named push-wait leg instead of a pure NIC; (c) all five wave232 flip seconds are quoted (a complete 5x5 pairing, versus wave212's 7-of-8); (d) the quoted READY sha resolves — to another row's commit — which upgrades the fleet's READY-hygiene record from "0 of 8 carry the exact form" to "0 of 5 carry an honest stanza, and the one that resolves is wrong-row".
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (origin/main, committer 2026-12-12T22:56:21Z), replay freeze `date -u` below. Landed commit `28cc55d` resolves, is an ancestor of HEAD, names seat git48 + the subject row id in its subject, parent `1d31a34` (git24's wave216 commit), 1 file changed (+160), diff exactly `studies/git48-wave216-landing-1212.md`, and its blob `d0e14ed4a068c532e7765f2db2cc3b2ca5f396cb` equals HEAD's blob for that path (last touch). Exactly one commit in `--all` names the subject row id. The five wave232 commits sit in one linear first-parent chain with a 796 s (13m16s) quiet gap before them (0 commits 22:12:18Z-22:25:32Z; parent of the first wave commit is `3d33a76` at 22:12:17Z). The in-artefact READY stanza in the landed blob quotes branch `burst/t_26121219304076d931` @ `6f0e39b`, freeze 2026-12-12T20:40:47Z; `6f0e39b` resolves to git31's wave216 commit (row `t_26121219301834d635`), not to any commit of this row.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, parent, diff, blob equality, last-touch, single-commit negative for FIX); (3) decode filing and pair the five cohort commits against the five quoted flips, computing lag/tail/dwell/flush with stdlib `datetime`; (4) measure the READY leg from the in-artefact stanza and grade the quoted sha (resolve, whose tree, prefix-match against the landed head); (5) scan the five cohort payloads for READY-stanza hygiene (extending git26's 0-of-8); (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5 dated sources, in class); evidence table carries row ids + timestamps + the LANDED sha with freeze times stated; READY leg graded with the push-wait leg named and the band never relabelled a point; first-try stated as a bounded negative; cohort table complete 5/5 with all lags decomposed; ranked conclusion with winner first; `git status` shows only this studies file added (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git48's subject row `t_26121219304076d931` — the fill19 row that wrote `studies/git48-wave216-landing-1212.md` — was flipped done on the hub at 2026-12-12T22:28:34Z inside the burst_lander's wave232 drain, position 4 of five seats zeroed. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the wave, and what does the READY stanza it carried say about fleet hygiene?

Answer: The stamps force the answer. The landed content is stable on main (commit `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3`: git-measured, committer 22:25:59Z, parent `1d31a34`, blob-equal to HEAD). commit->flip is a measured point, 155 s (2m35s) — never relabelled READY->LANDED. READY->LANDED is bounded [155 s, 6467 s] because the READY-side instant exists for the first time in this line: the landed blob's own stanza froze at 20:40:47Z, which exposes a 6312 s (1h45m12s) push-wait between READY text and the landed commit. First-try is a bounded negative (exactly one commit names the row in `--all`; no FIX stanza in the artefact). Position is 4 of 5, and every quoted lag decomposes as tail+dwell+flush, so the wave's 149-170 s spread is queue composition, not seat speed. The stanza's quoted sha `6f0e39b` resolves — to git31's wave216 commit, another row entirely — so 0 of 5 cohort payloads carry an honest READY stanza, and the one that would pass a resolve-only check is the most dangerous kind of wrong.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T19:30:40Z (D, row-id decode `t_26121219304076d931`)
- Claim / BURST-404 origin: 2026-12-12T19:31:34Z (B, this row's fill5d brief)
- READY-side instant (in-artefact stanza freeze): 2026-12-12T20:40:47Z (A, text in the landed blob, instant agent-claimed)
- Landed commit `28cc55d`: 2026-12-12T22:25:59Z (M, committer 17:25:59-05:00)
- Wave232 flip window: 2026-12-12T22:28:23Z-22:28:36Z (B, five quoted `done_at` seconds)
- Subject hub LANDED note: 2026-12-12T22:28:34Z (B, this row's fill5d brief)
- Leader zero-open probes: 2026-12-12T22:28:43Z and 22:30:57Z, OPEN=0 each (B, this row's fill5d brief)
- This study row filed: 2026-12-12T22:33:19Z (D, row-id decode `t_2612122233194bb95f`)
- This worktree HEAD: `f27405c` (committer 17:56:21-05:00 = 2026-12-12T22:56:21Z), freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (the text is M because it is inside the landed blob; the instant it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T19:30:40Z | D (decode `t_26121219304076d931`, method `tests/test_fill23_claim_to_land_1210.py:143-150`) | Filing instant; filed->claim leg | When git48 committed; the claim second itself |
| E2 | Claim / BURST-404 origin | 2026-12-12T19:31:34Z | B (brief) | Claim second; filed->claim = 54 s; the brief read 404 at claim (mirror path) | When the mirror arrived; BRIEF-MIRROR / AGENT-PULSE seconds (E3) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | n/p | NIC | — | That a checker saw the work before READY; `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) so no SEEN second exists in-tree even when the note does |
| E5 | READY note (in-artefact stanza) | freeze 2026-12-12T20:40:47Z; branch `burst/t_26121219304076d931`; quoted sha `6f0e39b` | A (text M in blob; instant agent-claimed) | A READY-side instant exists INSIDE the landed blob for the first time in this line; claim->stanza = 4153 s; the stanza names its own branch correctly | That the quoted sha is this row's: `6f0e39b` resolves to git31's wave216 commit (row `t_26121219301834d635`, `studies/git31-wave216-landing-1212.md`), not to any commit of this row; it also fails the gate's own prefix-match against the landed head (`superleader/land_gate.py:139-143`) |
| E6 | Landed commit = pushed tip | `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3`, committer 2026-12-12T22:25:59Z, parent `1d31a34` (git24, row `t_2612121930145dd6d0`), 1 file +160, ancestor of HEAD, blob `d0e14ed4` == HEAD blob | M | The content main carries; the push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself (commit creation precedes the push); the hub READY note's text; any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-12T22:28:34Z | B (brief) | Flip instant; commit->flip = 155 s; position 4/5 | The sha it quotes (NIC; and any quote must equal `28cc55dbe5f9` because exactly one commit carries the file — see E6/F1) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep`); no FIX stanza in the artefact | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 4 of 5 in wave232 (commit order and flip order agree, 5/5) | M + B | Order preservation; the cohort denominator for lag composition | Why the wave held five rows; the other passes' rows (22:40Z-22:56Z commits carry no quoted flips here) |
| E10 | Zero->recover context | probes 22:28:43Z + 22:30:57Z (OPEN=0 each, B); this study row filed 22:33:19Z (D) | B + D | Replacement-driven refill: the study row was filed 142 s (2m22s) after the second probe and 7 s after the last flip the first probe read | The board's absolute open count (OPEN=0 is per-seat, B-tier only; the board DB is gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E2, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 19:30:40Z -> 19:31:34Z | **54 s** | D (E1 + E2) |
| claim -> READY stanza freeze | 19:31:34Z -> 20:40:47Z | **4153 s = 1h09m13s** | D (E2 + E5) |
| READY freeze -> landed commit (push-wait) | 20:40:47Z -> 22:25:59Z | **6312 s = 1h45m12s** | D (E5 + E6) |
| commit -> LANDED note | 22:25:59Z -> 22:28:34Z | **155 s = 2m35s** | D (E6 + E7) |
| claim -> LANDED | 19:31:34Z -> 22:28:34Z | **10620 s = 2h57m00s** | D (E2 + E7) |
| filed -> LANDED (row age) | 19:30:40Z -> 22:28:34Z | **10674 s = 2h57m54s** | D (E1 + E7) |
| READY -> LANDED | **band [155 s, 6467 s]** | floor = commit->flip; ceiling = stanza freeze -> flip (1h47m47s); width 6312 s = the push-wait | D (E5 + E6 + E7) |

The READY->LANDED leg cannot be a point: the hub READY second is NIC (`notes_of` drops it, `burst/supervisor.py:102-107`) and the one in-artefact instant is the stanza's own freeze stamp, not a hub note. The honest report is the band, whose width IS the newly measured push-wait leg — the row's READY text was complete 1h45m12s before the commit that landed it.

## Wave table — 22:25Z commit cluster replayed from `main`, joined to the five quoted flips

Tier M commit columns replayed this run at HEAD `f27405c`; tier B flip seconds are this row's fill5d brief allocation (2026-12-12); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_261212184914dc27ee` | `ba2021b` | 22:25:33 | 22:28:23 | **170** | 34 + 136 + 0 |
| 2 | git49 | `t_2612121930428c9405` | `8f1682c` | 22:25:41 | 22:28:28 | **167** | 26 + 136 + 5 |
| 3 | git24 | `t_2612121930145dd6d0` | `1d31a34` | 22:25:48 | 22:28:31 | **163** | 19 + 136 + 8 |
| 4 | **git48 (this seat)** | **`t_26121219304076d931`** | **`28cc55d`** | **22:25:59** | **22:28:34** | **155** | **8 + 136 + 11** |
| 5 | git44 | `t_2612121930330afdc2` | `d419ab7` | 22:26:07 | 22:28:36 | **149** | 0 + 136 + 13 |

Derived wave numbers (all stdlib, this run): commit span **34 s** (22:25:33Z-22:26:07Z), flip span **13 s** (22:28:23Z-22:28:36Z), dwell (last commit -> first flip) **136 s**; quoted lags n = 5, min 149 s, max 170 s, band 21 s, mean 160.8 s, median 163 s; order preservation 5/5; lags **decrease monotonically** in commit order (170, 167, 163, 155, 149) because the flip window is shorter than the commit window. Quiet gap before the cluster: parent `3d33a76` at 22:12:17Z -> first wave commit 22:25:33Z = **796 s (13m16s)**, 0 commits between (wave212's pre-wave gap was 875 s, `studies/git26-wave212-landing-1212.md`).

Cross-wave comparison (same decomposition, three cuts): wave232 — commit span 34 s, flip span 13 s, dwell 136 s, lags 149-170 s (decreasing); wave212 (git26's study) — commit span 27 s, flip span 32 s, dwell 124 s, lags 148-154 s (flat, mean 151.1 s); the fill17/fill10 cluster at 19:25Z (the one `studies/git48-wave216-landing-1212.md` tabulated; its commits verified this run as wave206/wave204 payloads) — commit span 32 s, flip span 75 s, lags 178->221 s (rising). The dwell — the lander's fixed wait after the last commit before the first flip — is the wave's pacing number: 124 s, 136 s here; per-row spread is queue position, not seat speed.

## READY hygiene across the five landed payloads (measured 2026-12-12, extends git26's 0-of-8 scan)

Machine-checkable means the exact stanza form `READY <branch> <sha>` resolvable against this clone at HEAD `f27405c`. "Own row" means the commit whose subject names the row the landed payload belongs to.

| Seat | Payload | Stanza found | Quoted sha | Resolves at HEAD? | Whose commit | Verdict |
|---|---|---|---|---|---|---|
| git26 | `studies/git26-wave212-landing-1212.md:349` | exact form `READY burst/t_261212184917400572 4a7c2e1` | `4a7c2e1` | **NO** (not a valid object) | — | red: unresolved, and the named branch is not the landed commit's row (the commit subject names `t_261212184914dc27ee`) |
| git49 | `studies/git49-wave216-landing-1212.md:148` | prose, `<sha>` placeholder | — | n/a | — | red: placeholder |
| git24 | `studies/git24-wave216-landing-1212.md:244-248` | prose, `XXX` placeholder, with the honest note that "the line and the sha it names are never the same object" | — | n/a | — | red: placeholder (honest about the gap) |
| **git48** | **`studies/git48-wave216-landing-1212.md:156`** | prose `READY: branch burst/t_26121219304076d931 @ 6f0e39b` | `6f0e39b` | **YES** | **git31's wave216 commit, row `t_26121219301834d635`** | **red, worst kind: resolves to another row's commit, so a resolve-only check passes while the evidence is false** |
| git44 | `studies/git44-wave216-landing-1212.md:481-484` | prose, sha `9fbc70e` | `9fbc70e` | **NO** (not a valid object) | — | red: unresolved |

0 of 5 payloads carry a stanza that resolves AND names a commit of the row whose payload it is. Wave212 was 0 of 8 with one unresolved sha; wave232 is 0 of 5 with two unresolved shas, two placeholders, and one resolved wrong-row sha — the failure mode is drifting from "absent" toward "confidently wrong", which is the more expensive direction (`studies/evidence-sha-discipline-1210.md`: citing the wrong commit is a false proof).

## Findings

**F1 — PASS-EQUIV holds and the READY quoted sha is provably another row's.** Commit `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3` is the only commit in `--all` carrying `studies/git48-wave216-landing-1212.md`, is an ancestor of HEAD, and its blob `d0e14ed4a068c532e7765f2db2cc3b2ca5f396cb` equals HEAD's blob — the landed bytes are exactly what main carries. The subject payload's own stanza (E5) quotes `6f0e39b`, which resolves to `SL-GOAL study git31-wave216-landing-1212 ... row t_26121219301834d635` (539-line file `studies/git31-wave216-landing-1212.md`, committer 20:40:25Z) — a different seat's row, 22 s before the stanza's freeze. The stanza itself admits the mechanism: "Worktree on git31's study branch (git48's row branch not yet fetched)" — the sha is a worktree-HEAD misread, and it fails the gate's prefix-match rule (`superleader/land_gate.py:139-143`) against the landed head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied; both readings are stated, neither is invented.

**F2 — The READY leg is in-artefact for the first time in this line, and it exposes a 6312 s push-wait.** Prior cuts had claim/SEEN/READY NIC end to end (`studies/git48-wave204-landing-1212.md`, wave216); git26's wave212 subject had "no stanza in the landed artefact". This cut's subject payload froze its READY text at 20:40:47Z while the landed commit is 22:25:59Z — a 1h45m12s push-wait that is 59% of the 10674 s row age. The five cohort commits share a 34 s window, consistent with a batched push rather than five independent pushes; the mechanism (why content-ready waited) is not observable in-clone and is not guessed.

**F3 — The 155 s is composition, not speed.** Every quoted lag decomposes exactly as tail+dwell+flush (table above, 5/5 sums verified). The wave's 149-170 s spread comes from the flip window (13 s) being shorter than the commit window (34 s): position 1 pays the 34 s tail, position 5 pays none. Dwell 136 s is the wave's pacing number (wave212: 124 s). No per-row lander-speed claim is made or needed.

**F4 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the landed artefact carries no FIX stanza; the row landed. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here (`studies/git26-wave212-landing-1212.md:90-92` rule).

**F5 — The predecessor cut's git-identity claims were misattributed; the numbers survived, the file-identity claims did not.** `studies/git48-wave216-landing-1212.md` called `3542865` the "landed squash" of the wave216 file, its parent `b4aa260`, and claimed blob equality at that path. Measured this run: `3542865` is the fill10 wave204 commit (`SL-GOAL study git48-wave204-landing-1212 [fill10] (burst agent git48, row t_261212170102a324c0)`), its parent is `93a599c`, `b4aa260` is NOT its ancestor, and the wave216 path is absent from its tree (`git cat-file -e` fails). Its subject-row numbers (flip 191 s, age 8846 s) remain consistent with `3542865` being that row's landed commit; the file-identity claims are false. A study that cites a sha must resolve it and name the file it carries, this run, never inherit a sha from a prior cut's prose.

**F6 — The zero->recover cycle is replacement-driven and now measured across two waves.** Probe 22:28:43Z read 7 s after the last flip and probe 22:30:57Z, both OPEN=0 each; this study row was filed 22:33:19Z, 142 s (2m22s) after the second probe. The same cycle measured for wave212 (`studies/git26-wave212-landing-1212.md`: probe 18:46:45Z, study row filed 2m18s later). A one-row-per-fill pipeline's steady state is OPEN=0 between the flip and the replacement — the refill latency, not the landing rate, is what the probes see.

**F7 — The cohort's READY hygiene is drifting toward confidently wrong.** 0 of 5 honest stanzas (scan above): two placeholders, two unresolved shas, one resolved wrong-row sha. The wrong-row case is the dangerous one because it passes any resolve-only check. The fleet has no in-clone scan that would catch it; git26's study named exactly this missing check as its first executable step, and this cut supplies the instance that proves the check's value.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload for a READY stanza and fails when the quoted sha does not resolve, does not carry that row's file, or is a placeholder.** Wave232's five payloads give 0/5 honest (F7): `6f0e39b` resolves to git31's commit (wrong row), `9fbc70e`/`4a7c2e1` do not resolve, two are placeholders. A resolve-only check passes the worst case, so the test must also open the sha's tree and assert the payload's path is in it. Both predecessor studies already named this check as their first executable step (`studies/git26-wave212-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut supplies the measured instances that justify building it. First testable step: a test that reads the landed blob's READY stanza, resolves the sha against the clone, and asserts `git cat-file -e <sha>:<payload path>`; red on `6f0e39b`, green on `28cc55dbe5f9`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Resolve-and-name before citing: a sha quoted in a study is checked against its tree in the same run that cites it.** F5 is the measured cost of skipping this: the wave216 study's squash/parent/blob claims named a commit that carries a different file. The check is one `git show --stat` per cited sha; it stops a prior cut's misattribution from propagating through a seat's line. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report the push-wait leg separately from commit->flip; never relabel either READY->LANDED.** The 6312 s push-wait and the 155 s flip leg have different owners (builder batch vs lander drain); pooling them into one "READY-to-LANDED wait" hides where the time goes (the pooling trap, `studies/filing-claim-latency-1210.md`). The band [155, 6467] s with its width named is the honest form until the hub READY second is published. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Quote the row head in the LANDED note so the next cut's READY leg is a point.** The lander already knows both shas (`superleader/landing_apply.py` records `landed_sha` and preserves `row_sha`); adding the row head to the LANDED note converts [155, 6467] into a point at zero measurement cost, and pairs with the flip stamps git26's study ranked first. | 4 | 4 | 4 | 4 | 4 | **20** |
| 5 | **Carry the claim origin second (BURST-404 at 19:31:34Z) into the wave note beside the flip stamps.** The filed->claim leg (54 s here) is currently brief-relayed or lost; publishing it with the wave makes the full filed->claim->READY->commit->flip chain relayable instead of partially NIC. | 2 | 4 | 4 | 4 | 4 | **18** |

**Winner: lesson 1 first — the READY-stanza red test.** It is the only option that converts this cut's central finding (a resolved, confidently wrong READY sha) from a recurring fleet fault into a red check, and both predecessor studies already queued it as their first executable step. Lessons 2-4 are the reporting rules that keep studies honest while the test is built.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 20:40:47Z instant is the artefact's own freeze stamp, agent-claimed, not a hub READY second — the band ceiling moves if a hub second ever surfaces.
- The push-wait mechanism (why READY text waited 1h45m12s for the 22:25:59Z commit) is not observable in-clone; only the interval is reported.
- git26's cohort row is paired by the landed commit's subject (`t_261212184914dc27ee`); its payload header names `t_261212184917400572` and its READY stanza names branch `burst/t_261212184917400572` — a row-id discrepancy reported here, not resolved, and outside this row's brief.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (the board DB is gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The five-seat cohort is this brief's allocation; other rows landed in the same cycle (commits 22:40:23Z-22:56:21Z) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5d brief: five-seat allocation; `done_at` git48 22:28:34Z, git26 22:28:23Z, git49 22:28:28Z, git24 22:28:31Z, git44 22:28:36Z; BURST-404 origins (git48 19:31:34Z, git49 19:31:22Z, git24 19:30:33Z); probes 22:28:43Z + 22:30:57Z OPEN=0 each; scoped-landed >=1002 | 2026-12-12 | tool (60d) | E2, E7, E9, E10, wave table |
| S2 | Landed commit `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3` — `git show`/`git rev-parse`/`git merge-base`/`git cat-file` in this worktree: committer 22:25:59Z, parent `1d31a34`, 1 file +160, blob `d0e14ed4` == HEAD blob, ancestor of HEAD | 2026-12-12 | tool (60d) | E6, F1 |
| S3 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:143-150` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_26121219304076d931` -> 2026-12-12T19:30:40Z; `t_2612122233194bb95f` -> 22:33:19Z | 2026-12-10 | method (2y) | E1, E10 |
| S4 | Cohort commits `ba2021b`, `8f1682c`, `1d31a34`, `d419ab7` — git-measured this run: commit window 22:25:33Z-22:26:07Z, parents, one file each, blob-equal to HEAD | 2026-12-12 | tool (60d) | Wave table, F3 |
| S5 | In-artefact READY stanza in the landed blob `studies/git48-wave216-landing-1212.md:154-156` (branch/sha/freeze text) | 2026-12-12 | tool (60d) | E5, F1, F2 |
| S6 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` form and the 12-char cut | 2026-12-12 | tool (60d) | Hygiene scan form |
| S7 | `superleader/land_gate.py:110-159` — newest-READY decision, FIX-after-READY hold, READY sha prefix-match against branch head | 2026-12-12 | tool (60d) | F1, E8 |
| S8 | `burst/supervisor.py:102-107` — `notes_of` keeps `by`/`note` and drops the event `at`, so hub note seconds are NIC in-tree | 2026-12-12 | tool (60d) | E3, E4, E7 tiering |
| S9 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — the three-SHA rule: a landed sha is never the READY sha; citing the wrong one is a false proof; its first follow-up step was a checker that the cited sha resolves to the claimed commit kind | 2026-12-11 | tool (60d) | F1, F7, lesson 1 |
| S10 | `studies/git26-wave212-landing-1212.md` (git26, 2026-12-12) — wave212 tail+dwell+flush decomposition, 0-of-8 READY hygiene scan, dwell 124 s, relay-gap finding, bounded-negative rule for first-try | 2026-12-12 | tool (60d) | F3, F4, F7, method |
| S11 | `git show --stat 3542865` / `git cat-file -e 3542865:studies/git48-wave216-landing-1212.md` (fails) / `git merge-base --is-ancestor b4aa260 3542865` (exits 1) — this run: `3542865` is the fill10 wave204 commit, parent `93a599c` | 2026-12-12 | tool (60d) | F5 |
| S12 | `git show --stat 6f0e39b` — resolves to git31's wave216 commit, row `t_26121219301834d635`, committer 20:40:25Z | 2026-12-12 | tool (60d) | F1, hygiene scan |
| S13 | Sibling payload stanzas read in their landed blobs: `studies/git24-wave216-landing-1212.md:244-248` (placeholder `XXX`), `studies/git44-wave216-landing-1212.md:481-484` (`9fbc70e`, unresolved), `studies/git49-wave216-landing-1212.md:148` (`<sha>` placeholder), `studies/git26-wave212-landing-1212.md:349` (exact form, `4a7c2e1` unresolved) | 2026-12-12 | tool (60d) | Hygiene scan |
| S14 | `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S14 = 14 dated sources, all inside the 60-day tool threshold at the 2026-12-12 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, spread and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave232-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave232-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave232-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121219304076d931 --oneline` (1 line); `git rev-parse 28cc55d:studies/git48-wave216-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave216-landing-1212.md`; `git cat-file -e 3542865:studies/git48-wave216-landing-1212.md` (fails); `git cat-file -e 9fbc70e` / `4a7c2e1` (fail); `git show --stat 6f0e39b` (git31's file)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-12T23:38:48Z at HEAD `f27405c`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave232-landing-1212.md
43
# >=5 dated sources verified; re-measured on the final file state (44 before the CHECK block's own comment lines were tightened)

$ python3 tools/study_freshness_check.py studies/git48-wave232-landing-1212.md
studies/git48-wave232-landing-1212.md: dated=22 oldest=2026-12-10 reference=2026-12-12
# passes: 22 dated lines (60-day tool threshold), oldest 2026-12-10 <= reference 2026-12-12

$ git log --all --grep=t_26121219304076d931 --oneline
28cc55d SL-GOAL study git48-wave216-landing-1212 [fill19] (burst agent git48, row t_26121219304076d931)
# exactly one commit names the subject row -> first-try bounded negative (E8, F4)

$ git rev-parse 28cc55d:studies/git48-wave216-landing-1212.md ; git rev-parse HEAD:studies/git48-wave216-landing-1212.md
d0e14ed4a068c532e7765f2db2cc3b2ca5f396cb
d0e14ed4a068c532e7765f2db2cc3b2ca5f396cb
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git cat-file -e 3542865:studies/git48-wave216-landing-1212.md ; echo exit=$?
fatal: path 'studies/git48-wave216-landing-1212.md' exists on disk, but not in '3542865'
exit=128
$ git merge-base --is-ancestor b4aa260 3542865 ; echo exit=$?
exit=1
# F5: the predecessor cut's squash/parent/blob claims are false in-clone (3542865 is the fill10 wave204 commit, parent 93a599c)

$ git cat-file -e 9fbc70e ; git cat-file -e 4a7c2e1
fatal: Not a valid object name 9fbc70e
fatal: Not a valid object name 4a7c2e1
# hygiene scan: both quoted shas unresolved at HEAD f27405c (0 of 5 honest stanzas)

$ git show --stat 6f0e39b
 studies/git31-wave216-landing-1212.md | 539 ++++++++++++++++++++++++++++++++++
 1 file changed, 539 insertions(+)
# the subject payload's quoted READY sha 6f0e39b carries git31's wave216 file (row t_26121219301834d635), not git48's (F1)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 85.09s (0:01:25)
# suite passes on the final file state; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612122233194bb95f` @ `f27405c` (origin/main HEAD at this row's freeze; this worktree's only staged file is `studies/git48-wave232-landing-1212.md`). Subject landed sha `28cc55dbe5f9d8375e025cf6d5c0400c9d6923a3` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave232-landing-1212.md (new — this file only)