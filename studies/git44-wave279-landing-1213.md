# git44 wave279 landing 1213: subject row t_26121306385203f543 done 08:58:34Z — fill19c replacement study: fill11b row (the row that wrote `studies/git44-wave267-landing-1212.md`) landed in the 08:58-08:59Z 25-seat sweep; builder ref absent for the fourth consecutive cycle, READY unquoted (NIC), payload freeze 08:43:52Z -> squash 08:55:44Z -> flip 08:58:34Z, probe 09:12Z zero-set, open total 34

Study date: 2026-12-13

Slug: `git44-wave279-landing-1213` · Seat: git44 · This row (fill19c): `t_26121309144044ff64` (filed 2026-12-13T09:14:40Z by row-id decode) · Subject row: `t_26121306385203f543` (SL-GOAL fill11b, cycle267 replacement — the row that wrote `studies/git44-wave267-landing-1212.md`; hub `done_at` 2026-12-13T08:58:34Z per this row's brief) · Landed sha: `775d657ced82a621bd8f059d810de1f8837bb725` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git44-wave267-landing-1212.md` (+247 lines, blob `3327380c` == HEAD blob)

FILES: studies/git44-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave279-landing-1213.md` -> absent before this write (exit 2); no `*wave279-landing-1213.md` file in this worktree matches the allocated slug; `git log --all --oneline -- studies/git44-wave279-landing-1213.md` -> no lines (measured pre-write). The fill19c brief allocates this slug to seat git44 alone. No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this run (2026-12-13): `ls tools/test_study_door.py` -> absent, as recorded at `studies/git44-wave267-landing-1212.md:15`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git44-wave267-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (grep exit 2, `No such file or directory`).

- **ASKS:** One new file `studies/git44-wave279-landing-1213.md` answering one question: seat git44's just-landed row `t_26121306385203f543` — the fill11b row that wrote `studies/git44-wave267-landing-1212.md` — flipped done at 2026-12-13T08:58:34Z, one of 25 seats zeroed by the 08:58-08:59Z landing wave (leader probe 09:12Z, OPEN=0 each, open total 34). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency priced by leg, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, payload-freeze bound and scored ranked lessons come from this seat's own `studies/git44-wave267-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — and from `studies/git44-wave256-landing-1212.md` (2026-12-13) for the builder+squash pair distinction. The gaps only this file fills: (1) the subject row is the fill11b row itself, so its vehicle is `studies/git44-wave267-landing-1212.md` (the audit of the fill20c row), and the payload freeze it self-stated (08:43:52Z) is the last in-clone bound before the squash (08:55:44Z) and the flip (08:58:34Z); (2) the builder ref is absent for the fourth consecutive cycle on this seat (wave259, wave266, wave267, this row), so filed->READY stays unsplit and first-try stays a bounded negative; (3) this fill19c brief quotes no SEEN/READY second and no READY sha for the subject row, so READY->LANDED is NIC at the READY end and can only be bounded by filed <= freeze <= commit <= done; (4) the subject payload's §READY stanza uses the branch-only form (no `@` sha) — the first honest form on this seat since wave263 dropped the false sha slot — so the parser trap (`ready_note.parse` reads branch='branch') is avoided at the cost of carrying no sha at all.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (wall freeze by `date -u` in §CHECK output). Git: landed squash `775d657ced82a621bd8f059d810de1f8837bb725` (committer 2026-12-13T03:55:44-05:00 = 2026-12-13T08:55:44Z; parent `b8fc58b95f6c3358adec5fdd952973342b508dcd`; 1 file `studies/git44-wave267-landing-1212.md` +247; blob `3327380c545c9e7bc44c4e6d40f9afcca9ef9e75` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_26121306385203f543` returns only the squash (1 line), and `origin/burst/t_26121306385203f543` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC (fourth consecutive cycle). Payload-quoted (tier P): subject wall freeze 2026-12-13T08:43:52Z in `studies/git44-wave267-landing-1212.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` at `studies/git44-wave267-landing-1212.md` CHECK output; §READY stanza at `studies/git44-wave267-landing-1212.md:243` naming branch `burst/t_26121306385203f543` with no `@` sha (branch-only form). Brief relays (tier B): subject done 08:58:34Z; lander swept 25 READY rows at 08:58-08:59Z (incl. git8 SL-PLAN landed 08:58:52Z, sha `623e0cfd6b36`); leader probe 09:12Z, OPEN=0 each, open total 34; 10 BURST 404 remain claimed; git8 LANDED 08:58:52Z. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). SEEN+READY is not quoted for this subject row in the fill19c allocation. The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, price every leg available (filed->freeze P, freeze->commit M, commit->done M+B, filed->done D+B, done->probe B, done->this-row-filed D) and mark READY->LANDED NIC at the READY end; (4) grade the payload's §READY stanza (branch-only form) against `ready_note.parse`; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as bounded (NIC at READY end, M at commit/done ends) with the tier gap named; first-try stated as a bounded negative; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git44's subject row `t_26121306385203f543` — the fill11b row that wrote `studies/git44-wave267-landing-1212.md` — flipped done at 2026-12-13T08:58:34Z, one of 25 seats zeroed by the 08:58-08:59Z landing wave (leader probe 09:12Z, OPEN=0 each, open total 34; 10 BURST 404 remain claimed). Its allocation quotes only the done instant (no SEEN/READY second, no READY sha). What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what does the payload's branch-only §READY stanza say about the seven-cycle stanza progression, and what should the fleet do first?

Answer: The landed content is stable on main (commit `775d657ced82a621bd8f059d810de1f8837bb725`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED cannot be quoted as a point this cycle because the fill19c allocation names no SEEN/READY second and no READY sha for this subject row; the only in-clone anchors are filed 06:38:52Z (D) -> payload freeze 08:43:52Z (P) -> squash 08:55:44Z (M) -> flip 08:58:34Z (B), so READY (if it existed between freeze and squash, which the hub requires) sits inside a 712 s freeze->squash window and the flip lag is 170 s. The builder ref is absent for the fourth consecutive cycle on this seat, so first-try is a bounded negative at squash granularity only. The subject payload's §READY stanza (`studies/git44-wave267-landing-1212.md:243`) uses the branch-only form — the first honest form on this seat since wave263 dropped the false sha slot — which avoids quoting a wrong sha but carries no sha at all, and `ready_note.parse` still reads branch='branch' from any `READY:`-prefixed stanza. The fleet should treat the fill19c allocation's missing SEEN/READY second as the defect to fix first, because without it every one of the 19 fill19c studies (this one included) inherits a NIC READY leg.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:38:52Z (D, row-id decode `t_26121306385203f543`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: 2026-12-13T08:43:52Z (P, `studies/git44-wave267-landing-1212.md` CHECK output, freeze `date -u` at HEAD `9a5f6427`)
- Subject payload suite tail: `5093 passed, 4 skipped, 312 xfailed in 78.04s` (P, same file)
- SEEN+READY: not quoted in the fill19c allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [freeze, squash] but its value is not in this clone
- Builder commit for subject row: none resolved — `origin/burst/t_26121306385203f543` absent (M, exit 128); fourth consecutive cycle
- Landed squash commit `775d657`: 2026-12-13T08:55:44Z (M; git stores 2026-12-13T03:55:44-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:58:34Z (B)
- Landing wave: 2026-12-13T08:58-08:59Z, 25 READY rows zeroed (B; incl. git8 SL-PLAN landed 08:58:52Z, sha `623e0cfd6b36`)
- Leader zero-open probe: 2026-12-13T09:12Z, OPEN=0 each, open total 34 (B)
- 10 BURST 404 remain claimed (B)
- This study row filed: 2026-12-13T09:14:40Z (D, row-id decode `t_26121309144044ff64`)
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `b8fc58b` identification, `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject row's own wall freeze 08:43:52Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` as captured in its landed file's CHECK output, plus the §READY stanza text at `studies/git44-wave267-landing-1212.md:243` naming branch `burst/t_26121306385203f543` with no `@` sha (branch-only form). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done 08:58:34Z; landing wave 08:58-08:59Z, 25 READY rows zeroed; leader probe 09:12Z, OPEN=0 each, open total 34; 10 BURST 404 remain claimed; git8 LANDED 08:58:52Z, sha `623e0cfd6b36`. A fused second is never split; this row's allocation quotes only the done instant, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the SEEN/READY second for this subject row (not quoted in the fill19c allocation). The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:38:52Z (`t_26121306385203f543`) | D | The row existed by this instant; start of the filed->done clock | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T08:43:52Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` | P | By this instant the payload's CHECK had run; filed->freeze = 7500 s bounds the inside of the front leg | A pickup second; claim-to-work duration; whether SEEN/READY occurred before or after freeze |
| E4 | SEEN+READY | not quoted in the fill19c allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [freeze, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `775d657ced82a621bd8f059d810de1f8837bb725` | 2026-12-13T08:55:44Z; parent `b8fc58b` (SL-PLAN round 43, git8, 08:56:01Z sibling); 1 file +247; blob `3327380c` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; freeze->commit 712 s (derived P+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T08:58:34Z; inside the 08:58-08:59Z wave, 25 READY rows zeroed; commit->done 170 s (derived M+B) | B | Flip instant inside the wave; filed->done 8382 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `775d657`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, fourth consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_26121306385203f543` absent (exit 128); subject §READY stanza names branch `burst/t_26121306385203f543` with no `@` sha (`studies/git44-wave267-landing-1212.md:243`) | M + NIC | filed->READY cannot be split into build vs verify this cycle — fourth consecutive cycle on this seat (wave259, wave266, wave267, this row) | Whether a builder commit existed or was pruned |
| E9 | Zero-open probe + refill | 09:12Z probe, OPEN=0 each, open total 34; this row filed 09:14:40Z | B + D | Seat zeroed at +806 s (probe at 09:12Z); refill row filed 966 s after the flip, 160 s after the probe | Leader intent or other seats' rows (out of scope) |
| E10 | Landing-wave context | done_at 08:58:34Z in the 08:58-08:59Z wave (25 seats zeroed); git8 SL-PLAN landed 08:58:52Z, sha `623e0cfd6b36`; 10 BURST 404 remain claimed; open total 34 at 09:12Z | B | This flip was one of twenty-five seat-zeroing landings in the same wave | Per-seat landing order inside the wave, or that all commits flipped in chain order |
| E11 | Payload §READY stanza (hygiene) | `READY: branch burst/t_26121306385203f543` (no `@` sha) at `studies/git44-wave267-landing-1212.md:243` | P | Branch names the row whose payload it rides — the first honest form on this seat since wave263 dropped the false sha slot | No sha is carried, so the stanza cannot be checked against any builder head; `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza (measured) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload wall freeze | 06:38:52Z -> 08:43:52Z | **7500** |
| payload wall freeze -> landed squash commit | 08:43:52Z -> 08:55:44Z | **712** |
| landed squash commit -> hub LANDED | 08:55:44Z -> 08:58:34Z | **170** |
| filed -> LANDED (total) | 06:38:52Z -> 08:58:34Z | **8382** |
| LANDED -> probe (09:12Z) | 08:58:34Z -> 09:12:00Z | **806** |
| probe -> this row filed | 09:12:00Z -> 09:14:40Z | **160** |
| LANDED -> this row filed | 08:58:34Z -> 09:14:40Z | **966** |

READY->LANDED cannot be quoted as a point this cycle: the READY instant is NIC (not quoted in the fill19c allocation), and the hub requires a READY before landing, so READY sits somewhere in [freeze 08:43:52Z, squash 08:55:44Z] (a 712 s window) and the flip lag is 170 s. The honest form is "READY->squash <= 712 s (NIC upper bound), squash->flip 170 s (M+B), READY->LANDED <= 882 s (NIC upper bound)" — never a point, never a pooled mean. The claim legs inside the 7500 s filed->freeze span are not decomposable from this allocation (E2), and no builder commit in this clone splits that span (E8); the payload freeze (E3) is the only in-clone bound, and it bounds the front leg at 7500 s, not its internal claim/build/verify split.

## Findings

1. **PASS-EQUIV holds for the landed squash.** Commit `775d657ced82a621bd8f059d810de1f8837bb725` is the only landed squash carrying `studies/git44-wave267-landing-1212.md` (1 file, +247 insertions), is an ancestor of HEAD, and its blob `3327380c545c9e7bc44c4e6d40f9afcca9ef9e75` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all`, so builder-bytes identity is unreplayable here (E5, E8).

2. **READY->LANDED is unpriced at the READY end this cycle, and the allocation is the cause.** The fill19c brief quotes only the done instant (08:58:34Z) for this subject row; it names no SEEN/READY second and no READY sha. The hub requires a READY before landing, so a READY instant exists in [freeze 08:43:52Z, squash 08:55:44Z], but its value is not in this clone. Reporting a point (as the fill20c tranche did at 276 s) would overclaim; reporting a pooled mean would invent a wait. The honest form is the bounded interval above (E3, E4, E5). This is the same NIC-at-READY defect the wave263 lesson 1 named, now reproduced in the fill19c allocation form (E4).

3. **The builder ref is absent for the fourth consecutive cycle on this seat.** `git log --all --grep=t_26121306385203f543` returns only the squash (1 line) and `origin/burst/t_26121306385203f543` does not exist (exit 128). filed->READY cannot be split into claim/build/verify, and first-try is a bounded negative at squash granularity only (E7, E8). The wave266 lesson (retain builder refs in-clone) was not acted on in the allocation form for the fourth cycle running.

4. **The subject payload's §READY stanza uses the branch-only form — the first honest form on this seat since wave263.** `studies/git44-wave267-landing-1212.md:243` names branch `burst/t_26121306385203f543` with no `@` sha, dropping the freeze-HEAD-in-the-slot form that waves 256-266 used (and that `ready_note.parse` misread as branch='branch'). This avoids quoting a wrong sha, but it carries no sha at all, so the stanza cannot be checked against any builder head. The progression on this seat is now: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 right branch + no sha slot (first honest form); wave266 right branch + freeze HEAD in the `@` slot; wave267 (this payload) right branch + no sha slot again. The template has not converged (E11, hygiene).

5. **Zero->refill repeats at the same tempo with a short probe->filing leg.** Last flip 08:58:34Z -> probe 09:12Z (+806 s) OPEN=0, open total 34 -> this study row filed 09:14:40Z, 160 s after the probe (wave267 crop: +170 s after probe 2). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN/READY second and READY sha12 in every fill allocation, including the fill19c form.** This wave: the fill19c brief quotes only the done instant for all 19 seats, so every fill19c study (this one included) inherits a NIC READY leg and an unpriced READY->LANDED. The fix is a builder assertion that every allocation carries a SEEN+READY second and a READY sha12 per seat, red on the fill19c form, green when both are present. It costs nothing (the hub already posts them at `burst/supervisor.py:537-538`) and it is decidable today from the allocation text alone (E4, F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Retain builder refs in-clone across the lander sweep (stop pruning `origin/burst/<row>`).** Fourth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, this row); filed->READY cannot be split and first-try stays a bounded negative at squash granularity only. The wave266 lesson 4 (21) was not acted on; this cycle the cost is 19 studies with an unsplit front leg. First testable step: a test asserting `git rev-parse --verify origin/burst/<row>` resolves for every landed squash in the sweep, red today (E7, E8, F3). | 5 | 5 | 4 | 3 | 5 | **22** |
| 3 | **Converge the payload §READY stanza on one honest, parser-surviving form.** Seven cycles on this seat without convergence: wrong branch + dead sha; right branch + another commit's sha; right branch + no sha; right branch + freeze HEAD in `@` slot; right branch + no sha again (this payload). `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza. Either drop the `READY:` prefix in artefacts or generate the stanza post-commit with the builder sha; add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit). The hub form (`burst/supervisor.py:537-538`) needs no change (E11, F4). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Price the flip lag separately from the lander wait, and never pool across waves.** This row: freeze->squash 712 s (upper bound for lander wait) vs squash->flip 170 s (hub flip lag); the wave267 fill20c cluster paid 97 s / 179 s and the fill22c cluster 1658 s / 191 s. A pooled "READY->LANDED" hides which queue stage to fix. Report freeze->squash and squash->flip as separate lines in every study (F2, F5). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probe 09:12Z (OPEN=0, open total 34) -> this row filed 09:14:40Z = +160 s (wave267 crop: +170 s after probe 2). A growing probe->filing leg is a queue alarm even when landings look fast (E9, F5). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — quote SEEN/READY second and READY sha12 in every fill allocation (25).** It is the only lesson this cut adds wave-level evidence for: the fill19c brief's allocation form (done instant only, for all 19 seats) reproduces the NIC-at-READY defect at scale, and the fix is a builder assertion decidable from the allocation text alone. Lesson 2 (22) stops the fourth consecutive builder-ref loss; lesson 3 (22) closes the seven-cycle stanza saga at its template residue; lesson 4 (22) keeps the two queue stages from being merged; lesson 5 (21) keeps refill latency visible. Lessons 2, 3 and 4 tie on total; lesson 2 ranks first on the G tie-break as scored (losing the builder head loses evidence itself, a reporting choice only misreads it, and a template defect only corrupts artefacts).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git44 subject `t_26121306385203f543` done 08:58:34Z (landing study fill11b); 25 seats zeroed at 08:58-08:59Z; leader probe 09:12Z, OPEN=0 each, open total 34; 10 BURST 404 remain claimed; git8 LANDED 08:58:52Z, sha `623e0cfd6b36` | 2026-12-13 | tool (0d) | E1, E6, E9, E10, F2 |
| S2 | Landed squash `775d657ced82a621bd8f059d810de1f8837bb725` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 08:55:44Z, parent `b8fc58b`, 1 file +247, blob `3327380c` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool/git (0d) | E5, F1 |
| S3 | Builder-absence proof: `git log --all --grep=t_26121306385203f543` (1 line, squash only) and `git rev-parse --verify origin/burst/t_26121306385203f543` (exit 128), this clone | 2026-12-13 | tool (0d) | E7, E8, F3 |
| S4 | Subject payload (landed blob) `studies/git44-wave267-landing-1212.md`: wall freeze 08:43:52Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` (CHECK output); §READY stanza at `:243` naming branch `burst/t_26121306385203f543` with no `@` sha | 2026-12-13 | tool (0d) | E3, E4, E8, E11, hygiene, F1, F4 |
| S5 | Same-seat predecessor chain: `studies/git44-wave267-landing-1212.md` (2026-12-13, this payload's own audit) and `studies/git44-wave256-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, payload-freeze bound, builder+squash pair distinction, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (0d) | Method, F1-F5 |
| S6 | `studies/git24-wave267-landing-1212.md` (2026-12-13): 11-seat sweep decomposition, commit/done order, dwell 135 s, rider `3fe9a72`, refuted-stamp provenance, bimodal clusters — method reused for the 25-seat wave framing | 2026-12-13 | tool (0d) | E10, F5 |
| S7 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Landing wave, F5 |
| S8 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E4, ranked rule 1 |
| S9 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E7, F3 |
| S10 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated; artefact text is not a hub note | 2026-12-11 | method (2y) | E5, hygiene, F1, F4 |
| S11 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E6, E10 |
| S12 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration; plus code re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-12 | method (2y) / tool (60d) | E4, E9, tiers, CHECK |
| S13 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 | 2026-12-11 | method (2y) | E1, E9, lesson 1 |
| S14 | `datetime` stdlib — leg decomposition, percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2 |

Dated tally: S1-S13 = 13 dated sources inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10); S14 is proven math, named and excluded per the brief.

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E7).
- READY->LANDED is unpriced at the READY end this cycle (E4); the upper bound (freeze->squash 712 s) is not a measurement, only a window. No pooled mean is quoted.
- Commit->done (170 s) and the freeze->squash window (712 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (08:55:44Z) and flip clock (08:58:34Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the subject payload's branch-only stanza names the right row but carries no sha, so it cannot be checked against any builder head; absence of the builder ref proves only this clone's ref state at this freeze (E8, E11).
- The payload freeze (08:43:52Z) is a self-stated instant captured in the landed file's CHECK output; it is P-tier, not git-measured (E3).
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 25-seat cohort is this brief's allocation; no per-seat commit/done table is reconstructed here (only the subject row's commit and flip are git-measured). Other rows landed in the 08:58-08:59Z wave carry no quoted flips in this clone and are not folded into wave statistics.
- The builder ref has been absent for four consecutive cycles on this seat (wave259, wave266, wave267, this row); filed->freeze 7500 s is bounded only by the payload freeze, never split.
- The fill19c allocation's missing SEEN/READY second reproduces the NIC-at-READY defect for all 19 seats; lesson 1 is the only fix named, and it is not yet applied.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave279-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121306385203f543 --oneline` (subject line: squash only); `git rev-parse 775d657:studies/git44-wave267-landing-1212.md` == HEAD blob; `git merge-base --is-ancestor 775d657 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_26121306385203f543` (exit 128, builder NIC); `git cat-file -e 3327380c545c9e7bc44c4e6d40f9afcca9ef9e75` (exit 0, blob resolves); row-id decode of `t_26121306385203f543` (06:38:52Z) before the payload freeze 08:43:52Z (E3 validation); `ready_note.parse` of the payload stanza line (`studies/git44-wave267-landing-1212.md:243`)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T09:35:25Z at HEAD `3ab064fe872e41e08d0103517c9f25ce1c3247c9`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave279-landing-1213.md
36
$ python3 tools/study_freshness_check.py studies/git44-wave279-landing-1213.md
studies/git44-wave279-landing-1213.md: dated=27 oldest=2026-12-10 reference=2026-12-13
(exit 0)
$ git log --all --grep=t_26121306385203f543 --oneline
775d657 SL-GOAL study git44-wave267-landing-1212 [fill11b] (burst agent git44, row t_26121306385203f543)
(1 line: the squash only, E7)
$ git rev-parse 775d657:studies/git44-wave267-landing-1212.md HEAD:studies/git44-wave267-landing-1212.md
3327380c545c9e7bc44c4e6d40f9afcca9ef9e75
3327380c545c9e7bc44c4e6d40f9afcca9ef9e75
$ git merge-base --is-ancestor 775d657 HEAD; echo exit=$?
exit=0
$ git rev-parse --verify origin/burst/t_26121306385203f543; echo exit=$?
exit=128
$ git cat-file -e 3327380c545c9e7bc44c4e6d40f9afcca9ef9e75; echo exit=$?
exit=0
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_26121306385203f543'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_26121306385203f543', 'text': 'READY: branch burst/t_26121306385203f543'}
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 88.06s (0:01:28)
```

Independent recompute by the checker (stdlib `datetime`): filed 06:38:52Z -> freeze 08:43:52Z = 7500 s; freeze -> squash 08:55:44Z = 712 s; squash -> done 08:58:34Z = 170 s; filed -> done = 8382 s; done -> probe 09:12Z = 806 s; probe -> this row filed 09:14:40Z = 160 s; done -> this row filed = 966 s — all as stated in the Derived intervals. Subject payload freeze spot-checked (`studies/git44-wave267-landing-1212.md` CHECK output: wall freeze 08:43:52Z, suite `5093 passed, 4 skipped, 312 xfailed in 78.04s`). Builder ref absence confirmed (exit 128). Blob equality confirmed (`3327380c` all three).`

## READY

READY: branch `burst/t_26121309144044ff64` (no `@` sha in this stanza — a payload cannot contain its own commit sha; the hub READY note carries the builder head's sha12, and this worktree's freeze HEAD is the base this file was written on, not this row's head; only staged file is `studies/git44-wave279-landing-1213.md`). Subject landed sha `775d657ced82a621bd8f059d810de1f8837bb725` (git-measured, ancestor of HEAD, blob-equal to HEAD; builder commit NIC — ref absent in this clone for the fourth consecutive cycle). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git44-wave279-landing-1213.md (new — this file only)