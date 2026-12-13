# git48 wave240 landing 1212: subject row t_2612122233194bb95f done 2026-12-13T00:14:38Z — READY->done 1178 s as a point (945 s READY->commit + 233 s commit->flip), position 1 of 7, lags fall 233 s -> 164 s on a -69 s span difference, and a three-sha split (in-artefact `f27405c` = git34's commit, hub-relayed `79da6d915dc0` absent in clone, landed commit `381a886` measured)

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave240-landing-1212` · Seat: git48 · This row: `t_26121300230012e9bc` (fill7d, cycle240 replacement, filed 2026-12-13T00:23:00Z by row-id decode) · Subject row: `t_2612122233194bb95f` (fill5d, cycle232 replacement — the row that wrote `studies/git48-wave232-landing-1212.md`; hub done 2026-12-13T00:14:38Z per this row's brief) · Landed commit in clone: `381a886d5a9799face8f53814ca846b0c3b1d30a` (git-measured, on `main`, ancestor of HEAD at this freeze) · Hub-relayed READY sha: `79da6d915dc0` (brief-tier, absent from this clone's object store — see E5/F1)

FILES: studies/git48-wave240-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave240-landing-1212.md` is absent from this worktree before this row's first write (`test -e` -> ABSENT), absent from every commit (`git log --all --oneline -- studies/git48-wave240-landing-1212.md` -> 0 lines), and no `wave240` slug of any seat was present in `studies/`. The fill7d brief allocates this slug to seat git48 alone; the six sibling studies (git1/git3/git4/git45/git46/git50) are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged (seat precedent, `studies/git48-wave232-landing-1212.md:217`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave232-landing-1212.md:13-21`, `studies/git38-wave238-landing-1212.md:39-43`).

- **ASKS:** One new file `studies/git48-wave240-landing-1212.md` answering one question: seat git48's just-landed row `t_2612122233194bb95f` flipped done at 2026-12-13T00:14:38Z inside the burst_lander's wave240 drain (commit window 00:10:45Z-00:12:37Z, flip window 00:14:38Z-00:15:21Z) that zeroed seven seats (leader probes 00:18:13Z + 00:20:30Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the wave cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition, bounded-negative first-try, and the READY-sha hygiene scan come from this seat's `studies/git48-wave232-landing-1212.md` (2026-12-12); the builder-sha-absent-after-rebase leg and brief-relayed READY point values come from `studies/git38-wave238-landing-1212.md` (2026-12-12). Gaps only this file fills: (a) this cut audits the wave232 auditor itself — the subject payload is the study that graded another row's wrong-row READY sha, and its own stanza repeats the fault (quotes `f27405c`, git34's commit); (b) the wave is 7 seats with a consecutive parent chain measured end to end, not a sampled subset; (c) this brief relays SEEN+READY seconds for only 4 of 7 seats, so the READY leg is a point for git48 and a window/bracket for the rest — the relay habit wave238 ranked first is still partial.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z), wall freeze `date -u` 2026-12-13T01:19:57Z. Subject landed commit `381a886` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `ba8c4b8`, 1 file +221, diff exactly `studies/git48-wave232-landing-1212.md`, blob equal to HEAD's blob for that path. Exactly one commit in `--all` names the subject row. The seven cohort commits form one consecutive parent chain `ba8c4b8` -> git48 -> git45 -> git50 -> git46 -> git1 -> git4 -> git3, committer window 00:10:45Z-00:12:37Z; all seven blobs equal HEAD; the four brief-relayed READY shas (`79da6d915dc0`, `f1182bb39939`, `07089d268f15`, `a9f66b6c5108`) are all absent from this clone. The subject payload's own READY stanza (`studies/git48-wave232-landing-1212.md:217`) quotes `f27405c`, freeze 2026-12-12T23:38:48Z — that sha resolves to git34's wave216 commit (row `t_2612121930246974ab`), not to any commit of this row.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the six cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade both READY instants (hub-relayed 23:55:00Z and in-artefact stanza freeze) and all three shas; (5) scan the seven payloads' READY forms; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha(s) with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; first-try stated as a bounded negative; cohort table complete 7/7 with all lags decomposed; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_2612122233194bb95f` — the fill5d row that wrote `studies/git48-wave232-landing-1212.md` — was flipped done on the hub at 2026-12-13T00:14:38Z, first of the seven seats zeroed in wave240. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the wave, and what does its three-way sha split say about fleet hygiene?

Answer: READY->done is a measured point, 1178 s (19m38s) = 945 s READY->landed-commit + 233 s commit->flip, because this brief relays the SEEN+READY second (2026-12-12T23:55:00Z). But the sha that second carries, `79da6d915dc0`, does not exist in this clone, the landed bytes sit under a different commit (`381a886`, lander-rebased onto `ba8c4b8`), and the artefact's own READY stanza quotes a third sha, `f27405c`, which resolves — to git34's row. Position is 1 of 7; the 233 s -> 164 s lag fall is the -69 s span difference (flip span 43 s minus commit span 112 s), not seat speed. First-try is a bounded negative. Filed->READY, 4901 s (80.6% of the 6079 s row life), is the leg nobody's headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T22:33:19Z (D, row-id decode `t_2612122233194bb95f`)
- In-artefact READY stanza freeze: 2026-12-12T23:38:48Z (A, text in the landed blob, instant agent-claimed; `studies/git48-wave232-landing-1212.md:173,217`)
- Hub SEEN+READY (brief relay, "in todo"): 2026-12-12T23:55:00Z, sha `79da6d915dc0` (B, this row's fill7d brief)
- Landed commit `381a886`: 2026-12-13T00:10:45Z (M, committer 2026-12-12T19:10:45-05:00)
- Wave240 flip window: 2026-12-13T00:14:38Z-00:15:21Z (B, seven quoted `done_at` seconds)
- Subject hub done: 2026-12-13T00:14:38Z (B, this row's fill7d brief)
- Leader zero-open probes: 2026-12-13T00:18:13Z and 00:20:30Z, OPEN=0 each (B, this row's fill7d brief)
- This study row filed: 2026-12-13T00:23:00Z (D, row-id decode `t_26121300230012e9bc`)
- This worktree HEAD: `515968e` (committer 2026-12-13T01:10:19Z), freeze by `date -u` 2026-12-13T01:19:57Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T22:33:19Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:143-150`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48 (its fill5d predecessor brief relayed one for the wave216 subject); the subject branch `burst/t_2612122233194bb95f` has no local or remote ref in this clone (0 matches, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-12T23:55:00Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-107`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-12T23:55:00Z sha `79da6d915dc0`; stanza: freeze 2026-12-12T23:38:48Z, branch `burst/t_2612122233194bb95f`, quoted sha `f27405c` | B (hub at/sha) + A (stanza text M in blob) | Two distinct READY-side instants 972 s apart; the stanza names its own branch correctly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:49-65`) | That either quoted sha is this row's landed head: `79da6d915dc0` is not a valid object in this clone; `f27405c` resolves to git34's wave216 commit (row `t_2612121930246974ab`); the gate's prefix-match (`superleader/land_gate.py:139-143`) can only have been applied to the hub note's walker-side head, not to either in-clone candidate as landed |
| E6 | Landed commit = pushed tip | `381a886d5a9799face8f53814ca846b0c3b1d30a`, committer 2026-12-13T00:10:45Z, parent `ba8c4b8`, author == committer = B4L Fleet, 1 file +221, ancestor of HEAD, blob == HEAD blob | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the builder's pre-rebase bytes or commits (the relayed branch tip is absent, E5); any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T00:14:38Z | B (brief) | Flip instant; commit->flip = 233 s; position 1/7 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file is `381a886`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row; brief relays no FIX for git48; no FIX stanza in the artefact | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 1 of 7 in wave240 (commit order and flip order agree, 7/7) | M + B | Order preservation; the cohort denominator for lag composition | Why the wave held seven rows; rows outside this brief's allocation |
| E10 | Zero->recover context | probes 00:18:13Z + 00:20:30Z (OPEN=0 each, B); this study row filed 00:23:00Z (D) | B + D | Replacement-driven refill: the study row was filed 150 s (2m30s) after the second probe, 502 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> hub READY | 22:33:19Z -> 23:55:00Z | **4901 s = 1h21m41s** (80.6% of row life) | D (E1 + E5-B) |
| in-artefact stanza freeze -> hub READY | 23:38:48Z -> 23:55:00Z | **972 s** | D (E5-A + E5-B) |
| hub READY -> landed commit | 23:55:00Z -> 00:10:45Z | **945 s = 15m45s** | D (E5-B + E6) |
| landed commit -> hub done | 00:10:45Z -> 00:14:38Z | **233 s = 3m53s** | D (E6 + E7) |
| READY -> LANDED (done) | **1178 s = 19m38s, a point** | 945 + 233, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 22:33:19Z -> 00:14:38Z | **6079 s = 1h41m19s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (945 s of rebase/push/lander queue before the commit exists on main; 233 s of flip drain after it) and are reported separately, never pooled. The in-artefact stanza's 23:38:48Z freeze is 972 s before the hub second — agent text completion is not the hub READY note, and its quoted sha is wrong-row (F1), so neither its instant nor its sha is used for the hub leg.

## Wave table — wave240 seven-seat cohort replayed from `main`, joined to the seven quoted flips

Tier M commit columns replayed this run at HEAD `515968e`; tier B flip seconds and the four relayed READY seconds/shas are this row's fill7d brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. Parent chain is consecutive: `ba8c4b8` -> git48 `381a886` -> git45 `3bfdcee` -> git50 `5865783` -> git46 `82bfac3` -> git1 `c3f356b` -> git4 `48c2e6f` -> git3 `de94799`. These seven are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---:|---|
| 1 | **git48 (this seat)** | **`t_2612122233194bb95f`** | **`381a886`** | **00:10:45** | **23:55:00Z sha `79da6d915dc0`** | **00:14:38** | **233** | **112 + 121 + 0** |
| 2 | git45 | `t_261212214644107a52` | `3bfdcee` | 00:11:03 | 23:57:09Z sha `f1182bb39939` | 00:14:50 | 227 | 94 + 121 + 12 |
| 3 | git50 | `t_26121221322591a0ae` | `5865783` | 00:11:17 | 23:59:43Z sha `a9f66b6c5108` | 00:14:55 | 218 | 80 + 121 + 17 |
| 4 | git46 | `t_26121222052398c7bf` | `82bfac3` | 00:11:33 | 00:04:21Z sha `07089d268f15` | 00:15:01 | 208 | 64 + 121 + 23 |
| 5 | git1 | `t_261212234025bfcd82` | `c3f356b` | 00:11:56 | n/p in brief | 00:15:09 | 193 | 41 + 121 + 31 |
| 6 | git4 | `t_261212214629cef61b` | `48c2e6f` | 00:12:24 | n/p in brief | 00:15:16 | 172 | 13 + 121 + 38 |
| 7 | git3 | `t_261212221924537fdf` | `de94799` | 00:12:37 | ~00:11-13Z window per notes | 00:15:21 | 164 | 0 + 121 + 43 |

Derived wave numbers (all stdlib, this run): commit span **112 s** (00:10:45Z-00:12:37Z), flip span **43 s** (00:14:38Z-00:15:21Z), span difference **-69 s**, dwell (last commit -> first flip) **121 s**; quoted lags n = 7, min 164 s, max 233 s, band 69 s, mean 202.1 s, median 208 s; order preservation 7/7; lags **decrease monotonically** in commit order (233, 227, 218, 208, 193, 172, 164) because the flip span is shorter than the commit span by exactly the band. READY->done where the brief relays a second: git46 640 s, git50 912 s, git45 1061 s, git48 1178 s — READY order and flip order agree for the four relayed seats, but the 561 s READY spread (23:55:00Z-00:04:21Z) collapses into the 112 s commit span, so READY->done varies by 538 s while commit->flip varies by only 25 s across the same four (233, 227, 218, 208 s). All seven landed commits: author == committer = B4L Fleet, 1 file each, blob-equal to HEAD, ancestors of HEAD (measured this run).

Cross-wave comparison (same decomposition): wave240 — commit span 112 s, flip span 43 s, dwell 121 s, lags 164-233 s (falling, span difference -69 s); wave238 (`studies/git38-wave238-landing-1212.md`) — commit span 41 s, flip span 8 s, dwell 147 s (last squash 23:41:11Z -> first flip 23:43:38Z, from its table), lags 155-188 s on span difference -33 s; wave232 (`studies/git48-wave232-landing-1212.md`:84) — commit span 34 s, flip span 13 s, dwell 136 s, lags 149-170 s on span difference -21 s. Dwell stays in a 121-147 s band across three waves while commit spans grow 34 s -> 41 s -> 112 s: the lander's post-commit wait is the stable pacing number; the falling lag band widens with the commit span, not with any seat's speed.

## READY hygiene across the seven landed payloads (measured 2026-12-13, extends the wave232 0-of-5 scan)

Machine-checkable means a stanza naming a sha that resolves in this clone AND whose tree carries that seat's payload file AND whose subject names that seat's row. Payload READY sections read at HEAD blobs this run.

| Seat | Payload (landed commit) | Stanza form found | Quoted sha | Resolves here? | Verdict |
|---|---|---|---|---|---|
| **git48** | `studies/git48-wave232-landing-1212.md:217` | prose `READY: branch burst/t_2612122233194bb95f @ f27405c` | `f27405c` | **YES — git34's wave216 commit, row `t_2612121930246974ab`** | **red, worst kind: resolves to another row's commit (wrong-row)** |
| git45 | `studies/git45-wave228-landing-1212.md:441` | prose, branch only; "sha and CHECK output carried on the row note" | — | n/a | red: no sha to check (honest about the deferral) |
| git50 | `studies/git50-wave227-landing-1212.md` READY-note section | branch named; shas quoted are the *subject* row's, with the seat's own absent-sha stated | — (own) | n/a | red: no own sha (explicitly stated, not hidden) |
| git46 | `studies/git46-wave230-landing-1212.md:228` | prose, full sha `9e48677f…` = first commit carrying the file, with the self-disclosed "line and sha never the same object" | `9e48677fe4ed…` | **NO** (not a valid object here) | red: unresolved (honest about the mechanism) |
| git1 | `studies/git1-wave237-landing-1212.md` §CHECK | no own-row READY stanza; CHECK commands only, outputs deferred to row note | — | n/a | red: absent |
| git4 | `studies/git4-wave228-landing-1212.md:263` | exact form `READY burst/t_261212214629cef61b a6eaf3d`, with parent-commit disclosure | `a6eaf3d` | **NO** | red: unresolved |
| git3 | `studies/git3-wave231-landing-1212.md:309` | exact form `READY burst/t_261212221924537fdf da8a3ae5cd6e`, "recorded from the live commit" | `da8a3ae5cd6e` | **NO** | red: unresolved (claims resolve-verified; false at this freeze — the object was pruned with the branch) |

0 of 7 payloads carry a stanza that resolves AND names a commit of its own row carrying its own file. The hub-relayed READY shas fare no better as in-clone evidence: all four relayed shas (`79da6d915dc0` git48, `f1182bb39939` git45, `07089d268f15` git46, `a9f66b6c5108` git50) are absent objects here — they are pre-rebase builder tips, and the lander's rebased commits (`381a886` etc., author B4L Fleet) are what main carries. Wave232 was 0 of 5; wave240 is 0 of 7, with the same wrong-row failure now committed by the seat that diagnosed it. This is the structural trap both predecessor studies named: a sha embedded in a file can never name the commit that lands the file, and builder tips are pruned on landing — so the only honest in-artefact sha is a follow-up commit's, recorded after the land, and even that (git3) does not survive branch pruning in a fresh clone.

## Findings

**F1 — Three shas, three different objects, one row.** The subject row's chain carries `f27405c` (in-artefact stanza, resolves to git34's commit for a different row filed 2026-12-12T19:30:24Z), `79da6d915dc0` (brief-relayed hub READY sha, absent here), and `381a886` (landed commit, the only one carrying the file). Any single-sha citation from this chain is wrong two ways out of three. The mechanism is the mirror of the wave232 fault: that cut's subject stanza quoted a worktree-HEAD misread (`6f0e39b`, git31's commit) and this cut's predecessor study — written by the same seat, diagnosing exactly that fault at `studies/git48-wave232-landing-1212.md:104,116` — then quoted its own worktree HEAD (`f27405c`, "origin/main HEAD at this row's freeze") as if it were its READY head. Diagnosis did not inoculate the diagnoser, because the stanza form itself invites the error: the line is written before the commit exists.

**F2 — READY->LANDED is a point (1178 s) whose dominant leg is pre-commit.** 945 s (80.2%) elapsed between the hub READY second and the landed commit existing on main; only 233 s (19.8%) is commit->flip. Pooling them into one "READY->LANDED wait" hides that the lander's drain (the 233 s leg, dwell-dominated) is a fifth of the number. The cohort agrees: every relayed READY->done (640-1178 s) is mostly READY->commit. The queue the fleet can actually shorten sits before the commit lands on main, not in the flip window.

**F3 — The falling lag band is arithmetic, widened by a wider commit span.** Span difference -69 s = flip span 43 s - commit span 112 s, and the lag band is exactly 69 s (233 - 164). Wave232's band was 21 s on a 34 s commit span; wave240's commit span tripled because seven rebases landed 18-28 s apart instead of five landing 7-11 s apart. No seat got slower or faster; position 1 pays the 112 s tail, position 7 pays none (wave table, tail+dwell+flush sums verified 7/7). Any per-seat speed ranking off raw lags in a falling band is a span-difference reading in disguise.

**F4 — Filed->READY is 80.6% of this row's life and the least instrumented leg.** 4901 s from filing (2026-12-12T22:33:19Z) to the hub READY second, against 1178 s READY->done. Inside that 4901 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) and this brief relays no claim second. The cohort's filed->done ages span 2084 s (git1) to 9750 s (git50) while their land legs compress into 43 s of flips: age variance is pre-READY variance.

**F5 — First-try is a bounded negative, and the brief's FIX traffic is other seats'.** Exactly one commit in `--all` names the subject row; the brief relays no FIX for git48 and its "Other open rows" watch names git23's FIX round-1, not this seat. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed.** Probe 00:18:13Z read 172 s after the last flip (00:15:21Z) and probe 00:20:30Z 137 s after the first, both OPEN=0; this study row was filed 150 s after the second probe. Same shape as wave232 (probes 22:28:43Z + 22:30:57Z, row filed 142 s later) and wave238 (145 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~150 s from second probe) is stable across three waves — it is not the bottleneck the probes make it look like.

**F7 — The READY-second relay habit is real but partial (4 of 7).** This brief relays a SEEN+READY second+sha for git48, git45, git50, git46; a window (~00:11-13Z) for git3; nothing for git1/git4. Wave238's ranked rule 1 (relay the second on every brief) has been adopted for a majority but not the whole cohort, and the two unrelayed seats are precisely the ones whose READY->LANDED stays a bracket. The habit costs one line per seat; the gap is allocation-line discipline, not tooling.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload's READY stanza and fails when the quoted sha does not resolve here, does not carry that payload's path in its tree, or names another row's commit.** Wave240 measures 0/7 honest (F1, hygiene table): `f27405c` resolves to git34's commit, `9e48677f`/`a6eaf3d`/`da8a3ae5` do not resolve, three payloads carry no own sha. A resolve-only check passes the worst case (`f27405c`), so the test must open the sha's tree and match the payload path + row id. This is wave232's lesson 1 with a second measured instance — including from the seat that wrote it — which is precisely why it graduates from study prose to a check (S07: a fault corrected twice in prose gets a test). First testable step: assert `git cat-file -e <quoted>:<payload path>` and subject-row match; red on `f27405c`, green on `381a886`. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Relay the SEEN+READY second+sha for every allocated seat on every fill brief, not 4 of 7.** The relay is what makes READY->done a point (1178 s here, F2) instead of a bracket; git1/git4 stay bracketed only for want of one line (F7). Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference before any lag comparison.** Wave240: -69 s (43 - 112), so the 233 s -> 164 s fall is construction and git48's 233 s is position, not speed (F3). One subtraction, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners.** 945 s vs 233 s here (F2); pooling hides that 80% of READY->LANDED elapsed before the commit existed on main. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while its predecessor brief relayed one; without it, 80.6% of row life (F4) cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — the READY-stanza red test.** Wave232 ranked it first on a wrong-row instance from git31's neighbour; wave240 supplies the second instance from the diagnosing seat itself (F1). A fault that recurs after being diagnosed in measured prose is the S07 trigger: build the check that fails red on `f27405c`. Lesson 2 ties on points (23) and breaks upward in practice order only on G-tie cost — it is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 23:55:00Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 1178 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The 945 s READY->commit leg bundles push, rebase-by-lander, and queue; the split among those is not observable in-clone and is not guessed.
- The in-artefact stanza freeze (23:38:48Z) is agent-claimed text; its 972 s gap to the hub second measures text-complete -> note-posted only if the freeze stamp was written when claimed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 137 s apart); no absolute board count is claimed.
- The seven-seat cohort is this brief's allocation; other cycle240 rows (READY19 pending, git23 FIX round-1 per the brief) carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill7d brief: seven-seat allocation with `done_at` seconds (git48 2026-12-13T00:14:38Z … git3 00:15:21Z); SEEN+READY relays (git48 2026-12-12T23:55:00Z sha `79da6d915dc0`, git45 23:57:09Z `f1182bb39939`, git50 23:59:43Z `a9f66b6c5108`, git46 2026-12-13T00:04:21Z `07089d268f15`; git3 ~00:11-13Z window); probes 00:18:13Z + 00:20:30Z OPEN=0 each; scoped landed >=1026 (cycle240) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, wave table, F7 |
| S2 | Landed commits replayed this run at HEAD `515968e`: `381a886` (git48, parent `ba8c4b8`, 2026-12-13T00:10:45Z, +221), `3bfdcee`, `5865783`, `82bfac3`, `c3f356b`, `48c2e6f`, `de94799` — consecutive parent chain, author == committer = B4L Fleet, 1 file each, all blobs == HEAD blobs, all ancestors of HEAD; four relayed READY shas all `fatal: Not a valid object name` | 2026-12-13 | tool (60d) | E6, E9, wave table, F1-F3 |
| S3 | In-artefact READY stanza + CHECK freeze in the subject payload: `studies/git48-wave232-landing-1212.md:173` (freeze 2026-12-12T23:38:48Z at HEAD `f27405c`) and `:217` (READY branch @ `f27405c`); `git show -s f27405c` = git34 wave216 commit, row `t_2612121930246974ab`, 2026-12-12T22:56:21Z | 2026-12-12 | tool (60d) | E5, F1, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git45 `studies/git45-wave228-landing-1212.md:441`, git50 READY-note section, git46 `studies/git46-wave230-landing-1212.md:228`, git1 `studies/git1-wave237-landing-1212.md` §CHECK, git4 `studies/git4-wave228-landing-1212.md:263`, git3 `studies/git3-wave231-landing-1212.md:306-309`; quoted shas `9e48677f`, `a6eaf3d`, `da8a3ae5` all unresolved here | 2026-12-12 | tool (60d) | Hygiene scan, F1 |
| S5 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha from `git rev-parse HEAD`) | 2026-12-12 | tool (60d) | E2-E5 tiering, Risks |
| S6 | `superleader/land_gate.py:110-143` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84-85) | 2026-12-12 | tool (60d) | E5, E8, F5 |
| S7 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-12 | tool (60d) | E5, hygiene scan form |
| S8 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:143-150` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-12T22:33:19Z; this row -> 2026-12-13T00:23:00Z | 2026-12-10 | method (2y) | E1, E10 |
| S9 | `studies/git48-wave232-landing-1212.md` (git48, 2026-12-12) — predecessor cut: wrong-row stanza `6f0e39b` diagnosis, 0-of-5 hygiene scan, tail+dwell+flush method, first READY-stanza-test ranking | 2026-12-12 | method (2y) | F1, F3, F6, lessons |
| S10 | `studies/git38-wave238-landing-1212.md` (git38, 2026-12-12) — builder sha absent after lander squash, brief-relayed READY point values, span-difference ranking, probe->filed 145 s refill | 2026-12-12 | method (2y) | E5, F2, F3, F6, F7 |
| S11 | `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F1, lesson 1 |
| S12 | `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave240-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave240-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave240-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612122233194bb95f --oneline` (1 line); `git rev-parse 381a886:studies/git48-wave232-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave232-landing-1212.md`; `git cat-file -t 79da6d915dc0` (fails); `git show -s f27405c` (git34's row)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `515968e`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave240-landing-1212.md
48
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git48-wave240-landing-1212.md
studies/git48-wave240-landing-1212.md: dated=27 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 27 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_2612122233194bb95f --oneline
381a886 SL-GOAL study git48-wave232-landing-1212 [fill5d] (burst agent git48, row t_2612122233194bb95f)
# exactly one commit names the subject row -> first-try bounded negative (E8, F5)
$ git rev-parse 381a886:studies/git48-wave232-landing-1212.md ; git rev-parse HEAD:studies/git48-wave232-landing-1212.md
1dbcb6ff439c40a834a7e0d7db23f12a37d19c29
1dbcb6ff439c40a834a7e0d7db23f12a37d19c29
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t 79da6d915dc0 ; echo exit=$?
fatal: Not a valid object name 79da6d915dc0
exit=128
# hub-relayed READY sha absent in clone (E5, F1)
$ git show -s f27405c
f27405ce0ffab12f67b03ad05c526db8d4cf03e4 2026-12-12T17:56:21-05:00 SL-GOAL study git34-wave216-landing-1212 [fill19] (burst agent git34, row t_2612121930246974ab)
# in-artefact stanza sha resolves to git34's row, not this row's (F1)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 227.75s (0:03:47)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121300230012e9bc` @ `2d1161b16f3c3c1ef708832270945389d83f227b` — the first commit that carried this file alone (1 file, 207 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F1's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **48** >= 5; freshness exit 0 `dated=27 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `381a886d5a9799face8f53814ca846b0c3b1d30a` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave240-landing-1212.md (new — this file only)
