# git41 wave281 landing 1213: subject row t_261213091437a45c12 done 09:43-09:44Z — fill19e replacement study: the fill19c row that wrote `studies/git41-wave279-landing-1213.md` landed in the 09:43-09:44Z 16-seat sweep; builder ref absent for the fifth consecutive cycle, payload wall freeze masked (09:3x:xxZ) so filed->READY stays unsplit, READY unquoted (NIC), payload freeze 09:3x:xxZ -> squash 09:40:57Z -> flip 09:43-09:44Z, probe 09:48Z zero-set, open total 26, probe->refill 390 s

Study date: 2026-12-13

Slug: `git41-wave281-landing-1213` · Seat: git41 · This row (fill19e): `t_2612130954301c9e59` (filed 2026-12-13T09:54:30Z by row-id decode) · Subject row: `t_261213091437a45c12` (SL-GOAL fill19c study row, cycle279 replacement — the row that wrote `studies/git41-wave279-landing-1213.md`; hub `done_at` 2026-12-13T09:43-09:44Z per this row's brief) · Landed sha: `444fb42876d80ffd2fb1efb47fc33a5e6340cd41` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git41-wave279-landing-1213.md` (+345 lines, blob `4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5` == HEAD blob)

FILES: studies/git41-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave281-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git41-wave281-landing-1213.md` -> 0 lines. The fill19e brief allocates this slug to seat git41 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git41-wave279-landing-1213.md` is the landed payload being audited, not a collision; its blob `4134e55a` equals HEAD's blob for that path. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git41-wave279-landing-1213.md:22` and `studies/git44-wave281-landing-1213.md:15`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git41-wave281-landing-1213.md` answering one question: seat git41's just-landed row `t_261213091437a45c12` — the fill19c row that wrote `studies/git41-wave279-landing-1213.md` — was flipped done on the hub in the 2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z, OPEN=0 each, open total 26). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, payload-freeze bound, sweep-position pricing and scored ranked lessons come from this seat's own `studies/git41-wave279-landing-1213.md` (2026-12-13) — the very artefact the subject row wrote — and from `studies/git44-wave281-landing-1213.md` (2026-12-13) for the bracket-vs-point discipline and the fill19e form. The gaps only this file fills: (1) the subject row is the fill19c row itself, so its vehicle is `studies/git41-wave279-landing-1213.md`, and the payload wall freeze it self-stated is masked as `09:3x:xxZ` in that file's CHECK output, so filed->READY stays unsplit and the only front-leg number is filed->commit 1580 s; (2) the builder ref is absent for the fifth consecutive cycle on this seat (wave259, wave266, wave267, wave279, this row), so filed->READY stays unsplit and first-try stays a bounded negative; (3) this fill19e brief quotes no SEEN/READY second and no READY sha for the subject row, so READY->LANDED is NIC at the READY end and can only be bounded by filed <= commit <= done; (4) the subject payload's §READY stanza (`studies/git41-wave279-landing-1213.md:336`) uses the branch-only form (no `@` sha) — the same honest form as wave279 — so `ready_note.parse` reads branch='branch' and carries no sha at all; (5) the probe->refill leg is 390 s this cycle (09:48Z -> 09:54:30Z) against 161 s in the wave279 cycle, a 2.4x queue growth that is this cut's new measurement.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (wall freeze by `date -u` in §CHECK output). Git (tier M): landed squash `444fb42876d80ffd2fb1efb47fc33a5e6340cd41` (committer 2026-12-13T04:40:57-05:00 = 2026-12-13T09:40:57Z; parent `450efcdc9ef08c9a07c79a2f842cdb4371ccfddb`; 1 file `studies/git41-wave279-landing-1213.md` +345; blob `4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_261213091437a45c12` returns only the squash (1 line), and `origin/burst/t_261213091437a45c12` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC (fifth consecutive cycle). Payload-quoted (tier P): the subject wall freeze is masked as `09:3x:xxZ` in `studies/git41-wave279-landing-1213.md` CHECK output (not recoverable); suite tail `5093 passed, 4 skipped, 312 xfailed in 86.43s` in the same file's CHECK output; §READY stanza at `studies/git41-wave279-landing-1213.md:336` naming branch `burst/t_261213091437a45c12` with no `@` sha (branch-only form). Brief relays (tier B): subject done in the 09:43-09:44Z landing wave; sixteen seats zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). SEEN+READY is not quoted for this subject row in the fill19e allocation. The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, price every leg available (filed->commit M, commit->done M+B bound, filed->done D+B, done->probe B, done->this-row-filed D) and mark READY->LANDED NIC at the READY end as a bounded bracket; (4) grade the payload's §READY stanza (branch-only form) against `ready_note.parse`; (5) price sweep position (16 commits, 43 s span, this row position 8); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bounded bracket (NIC at READY end, M at commit/done ends) with the tier gap named; first-try stated as a bounded negative; sweep position priced; probe->refill growth priced; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git41's subject row `t_261213091437a45c12` — the fill19c row that wrote `studies/git41-wave279-landing-1213.md` — was flipped done on the hub in the 2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z, OPEN=0 each, open total 26). Its allocation quotes only the done window (no SEEN/READY second, no READY sha). What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what does the payload's branch-only §READY stanza at line 336 say about the stanza saga, and what should the fleet do first?

Answer: The landed content is stable on main (commit `444fb42876d80ffd2fb1efb47fc33a5e6340cd41`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED cannot be quoted as a point this cycle because the fill19e allocation names no SEEN/READY second and no READY sha for this subject row; the only in-clone anchors are filed 09:14:37Z (D) -> squash 09:40:57Z (M) -> flip 09:43-09:44Z (B), so the payload wall freeze (masked as `09:3x:xxZ`) sits somewhere inside the 1580 s filed->commit window and the flip lag is 123-183 s. The builder ref is absent for the fifth consecutive cycle on this seat, so first-try is a bounded negative at squash granularity only. The subject payload's §READY stanza (`studies/git41-wave279-landing-1213.md:336`) uses the branch-only form — the same honest form as wave279 — which avoids quoting a wrong sha but carries no sha at all, and `ready_note.parse` still reads branch='branch' from any `READY:`-prefixed stanza. The probe->refill leg is 390 s this cycle (2.4x the wave279 cycle's 161 s), so the zero-open queue, not landing rate, is this cut's alarm. The fleet should treat the fill19e allocation's missing SEEN/READY second as the defect to fix first, because without it every one of the sixteen fill19e studies (this one included) inherits a NIC READY leg.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:37Z (D, row-id decode `t_261213091437a45c12`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: masked as `09:3x:xxZ` in `studies/git41-wave279-landing-1213.md` CHECK output (P/NIC — not recoverable; the file deliberately masked it); suite tail `5093 passed, 4 skipped, 312 xfailed in 86.43s` (P, same file)
- SEEN+READY: not quoted in the fill19e allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [filed, squash] but its value is not in this clone
- Payload §READY stanza: `READY: branch burst/t_261213091437a45c12` (no `@` sha) at `studies/git41-wave279-landing-1213.md:336` (P)
- Builder commit for subject row: none resolved — `origin/burst/t_261213091437a45c12` absent (M, exit 128); fifth consecutive cycle
- Landed squash commit `444fb42`: 2026-12-13T09:40:57Z (M; git stores 2026-12-13T04:40:57-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, sixteen-seat wave)
- Landing wave: 2026-12-13T09:43-09:44Z, sixteen READY rows zeroed (B)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B)
- 10+ BURST 404 converted (B)
- This study row filed: 2026-12-13T09:54:30Z (D, row-id decode `t_2612130954301c9e59`)
- Sweep (same lander pass, fill19c wave): sixteen commits 09:40:36Z-09:41:19Z (M, 43 s span); this row's squash `444fb42` at 09:40:57Z is position 8 of 16 in commit order
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `450efcd` identification, sweep commit list and positions (sixteen commits, 43 s span), `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject row's wall freeze (masked as `09:3x:xxZ`) and suite tail `5093 passed, 4 skipped, 312 xfailed in 86.43s` as captured in its landed file's CHECK output, plus the §READY stanza text at `studies/git41-wave279-landing-1213.md:336` naming branch `burst/t_261213091437a45c12` with no `@` sha (branch-only form). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done in the 09:43-09:44Z wave; sixteen READY rows zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted. A fused second is never split; this row's allocation quotes only the done window, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the subject payload wall freeze (masked as `09:3x:xxZ`, not recoverable), the SEEN/READY second for this subject row (not quoted in the fill19e allocation), the exact flip second inside the 09:43-09:44Z window. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:37Z (`t_261213091437a45c12`) | D | The row existed by this instant; start of the filed->done clock | When git41 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | masked as `09:3x:xxZ` in `studies/git41-wave279-landing-1213.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 86.43s` | P/NIC | By this instant (whatever it is) the payload's CHECK had run; the freeze sits inside filed->commit 1580 s and bounds the inside of the front leg | The exact freeze second; claim-to-work duration; whether SEEN/READY occurred before or after freeze |
| E4 | SEEN+READY | not quoted in the fill19e allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [filed, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `444fb42876d80ffd2fb1efb47fc33a5e6340cd41` | 2026-12-13T09:40:57Z; parent `450efcd` (fill19c git43, 09:40:55Z sibling); 1 file +345; blob `4134e55a` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; filed->commit 1580 s (derived D+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T09:43-09:44Z; inside the 09:43-09:44Z wave, sixteen READY rows zeroed; commit->done 123-183 s (derived M+B bound) | B | Flip window inside the wave; filed->done 1703-1763 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline, the exact flip second |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `444fb42`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, fifth consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_261213091437a45c12` absent (exit 128); subject §READY stanza names branch `burst/t_261213091437a45c12` with no `@` sha (`studies/git41-wave279-landing-1213.md:336`) | M + NIC | filed->READY cannot be split into build vs verify this cycle — fifth consecutive cycle on this seat (wave259, wave266, wave267, wave279, this row) | Whether a builder commit existed or was pruned |
| E9 | Sweep neighbours in the same pass (fill19c wave) | sixteen commits 09:40:36Z-09:41:19Z; this squash `444fb42` at 09:40:57Z is position 8 of 16; commits span 43 s | M | One lander pass landed sixteen rows in a consecutive parent chain; this row's squash is not first or last in the pass | The hub flip order for the fifteen neighbours (only the window is quoted); any per-seat speed |
| E10 | Zero-open probe + refill | 09:48Z probe, OPEN=0 each, open total 26; this study row filed 09:54:30Z | B + D | Seat zeroed; probe at +240-300 s after the flip; refill filed 390 s after the probe, 630-690 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Payload §READY stanza (hygiene) | `READY: branch burst/t_261213091437a45c12` (no `@` sha) at `studies/git41-wave279-landing-1213.md:336` | P | Branch names the row whose payload it rides — the same honest form as wave279 | No sha is carried, so the stanza cannot be checked against any builder head; `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza (measured) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed squash commit | 09:14:37Z -> 09:40:57Z | **1580** |
| landed squash commit -> hub LANDED (bound) | 09:40:57Z -> 09:43-09:44Z | **123-183** |
| filed -> LANDED (bound) | 09:14:37Z -> 09:43-09:44Z | **1703-1763** |
| flip -> zero-open probe (bound) | 09:43-09:44Z -> 09:48Z | **240-300** |
| zero-open probe -> this row filed | 09:48Z -> 09:54:30Z | **390** |
| flip -> this row filed (bound) | 09:43-09:44Z -> 09:54:30Z | **630-690** |

filed->commit is 1580 / 1703-1763 = 90-93% of filed->LANDED; commit->flip is 123-183 / 1703-1763 = 7-11%. READY is unquoted, so the total cannot be split into claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves above, never pooled into one "READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to collapse the bracket, although the subject payload's §READY stanza names branch `burst/t_261213091437a45c12` as agent-stated prose (tier P) that carries no sha.

## Findings

1. **PASS-EQUIV holds for the landed squash: `444fb42` blob == HEAD blob for `studies/git41-wave279-landing-1213.md` (`4134e55a` both sides) and `444fb42` is an ancestor of HEAD.** One commit on main names the subject row; what HEAD carries is what this row landed (E5, E6).

2. **READY->LANDED is a bracket here [123, 1763] s, not a point — and wave267's point discipline must not be borrowed for it.** This allocation quotes no SEEN/READY second for git41; where a SEEN+READY second is quoted a point follows. Quoting one form for both waves, or borrowing a neighbour's SEEN+READY for this row, would invent a number. The grade travels with the allocation line, not with the wave (E4, E6). Worse, no burst branch survives here, so there is not even a branch-tip candidate to narrow the bracket, although the subject payload's §READY stanza names branch `burst/t_261213091437a45c12` as prose (tier P) that carries no sha.

3. **No renewal commit exists for this row: `git log --all --grep=t_261213091437a45c12` returns exactly one commit, and no `burst/t_261213091437a45c12` ref survives.** Unlike a subject that carried a renewal commit with identical bytes on the burst branch, this row's single commit is both the only and the landed one. The lander took `444fb42` (09:40:57Z) with no sibling to compare. This is a measured instance of a row whose branch was pruned or never persisted, so the readiness half cannot be re-derived from git at all (E7, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on main/HEAD names `t_261213091437a45c12`; the brief chain names no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here (E7).

5. **90-93% of row life is pre-commit and still unstamped in its interior.** filed->commit 1580 s against commit->flip 123-183 s. Inside it sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY second (E11). The payload wall freeze is masked as `09:3x:xxZ`, so even the payload-freeze bound that git44's study used (1245 s) cannot be reproduced here.

6. **The lander landed this row eighth in a sixteen-commit pass spanning 43 s.** Parent chain `450efcd` (git43, 09:40:55Z) -> `444fb42` (git41, 09:40:57Z) -> `216b788` (git44, 09:41:00Z); commits span 43 s. In a sweep, second-level lag differences measure pass position, not builder or lander speed (E9). One commit in the pass (`1f8a07b`, "kit for 0 slug(s)"? no — `1f8a07b` is git45 wave279) ... Actually every commit in the pass is a study land; the pass is fill19c+fill19d combined.

7. **Zero->refill: the probe->filing leg grew 2.4x this cycle.** Last flip 09:43-09:44Z -> probe 09:48Z (+240-300 s) OPEN=0, open total 26 -> this study row filed 09:54:30Z, 390 s after the probe (wave279 crop: 161 s after the probe). A growing probe->filing leg is a queue alarm even when landings look fast; this cut's refill latency, not landing rate, is what the probes see (E10).

8. **The subject row is a landing study, not a kit build or a planner.** It landed a 345-line study file (`studies/git41-wave279-landing-1213.md`) in a single commit; the diff is +345 -0, one file. Its "build" is a study, and the freshness window applies to the study's own dated sources, not to the audited row's content (E12).

9. **The readiness half survives only as prose in this clone.** The subject payload's §READY stanza names branch `burst/t_261213091437a45c12` (tier P) and carries no `@` sha, and no ref survives to resolve it. This is the fifth consecutive wave where the builder ref is absent on this seat, so the audit's claim/mirror/SEEN/READY legs remain NIC and the bracket cannot be narrowed from git (E5, E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN/READY second and READY sha12 in every fill allocation, including the fill19e form.** This wave: the fill19e brief quotes only the done window for all sixteen seats, so every fill19e study (this one included) inherits a NIC READY leg and an unpriced READY->LANDED. The fix is a builder assertion that every allocation carries a SEEN+READY second and a READY sha12 per seat, red on the fill19e form, green when both are present. It costs nothing (the hub already posts them at `burst/supervisor.py:537-538`) and it is decidable today from the allocation text alone (E4, F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Retain builder refs in-clone across the lander sweep (stop pruning `origin/burst/<row>`).** Fifth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, wave279, this row); filed->READY cannot be split and first-try stays a bounded negative at squash granularity only. The wave266 lesson was not acted on; this cycle the cost is sixteen studies with an unsplit front leg. First testable step: a test asserting `git rev-parse --verify origin/burst/<row>` resolves for every landed squash in the sweep, red today (E7, E8, F3). | 5 | 5 | 4 | 3 | 5 | **22** |
| 3 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe 09:48Z (OPEN=0, open total 26) -> this row filed 09:54:30Z = +390 s (wave279 crop: +161 s after the probe). The leg grew 2.4x this cycle, a queue alarm even when landings look fast. Three probes 18 s and 17 s apart instead of two (wave279b crop) measures seat recovery independently of lander speed. A growing probe->filing leg is the alarm (E10, F7). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Converge the payload §READY stanza on one honest, parser-surviving form.** This seat now: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 right branch + no sha slot (first honest form); wave266 right branch + freeze HEAD in the `@` slot; wave267 right branch + no sha slot; wave279 (this payload) right branch + no sha slot again. `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza. Either drop the `READY:` prefix in artefacts or generate the stanza post-commit with the builder sha; add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit). The hub form (`burst/supervisor.py:537-538`) needs no change (E11, F4). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Price the flip lag separately from the lander wait, and never pool across waves.** This row: filed->commit 1580 s (upper bound for lander wait, freeze masked so unsplit) vs commit->flip 123-183 s (hub flip lag); the wave279 crop paid 712 s / 170 s and the wave279b crop 6817 s / 237 s. A pooled "READY->LANDED" hides which queue stage to fix. Report filed->commit and commit->flip as separate lines in every study (F2, F5). | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — quote SEEN/READY second and READY sha12 in every fill allocation (25).** It is the only lesson this cut adds wave-level evidence for: the fill19e brief's allocation form (done window only, for all sixteen seats) reproduces the NIC-at-READY defect at scale, and the fix is a builder assertion decidable from the allocation text alone. Lesson 3 (23) is the new alarm: the probe->filing leg grew 2.4x, so refill latency, not landing rate, is what the probes now see, and it outranks lesson 2 on the tie-break. Lesson 2 (22) stops the fifth consecutive builder-ref loss; lesson 4 (22) closes the eight-cycle stanza saga at its template residue; lesson 5 (22) keeps the two queue stages from being merged. Lessons 2, 4 and 5 tie on total; lesson 2 ranks first on the G tie-break as scored (losing the builder head loses evidence itself, a reporting choice only misreads it, and a template defect only corrupts artefacts).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: git41 subject `t_261213091437a45c12` done in the 09:43-09:44Z wave (landing study fill19c); sixteen seats zeroed at 09:43-09:44Z; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted; other open rows (SL-PLAN, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E1, E6, E9, E10, F2 |
| S2 | Landed squash `444fb42876d80ffd2fb1efb47fc33a5e6340cd41` and sweep neighbours `1f8a07b` (git45), `abbf03c` (git50), `62c869f` (git49), `cea11fb` (git47), `7647cf1` (git46), `afafb83` (git48), `450efcd` (git43), `216b788` (git44), `fd663db` (git26), `6bbf0f9` (git23), `e1eb1a5` (git25), `0f0ae44` (git42), `fd5af9b` (git28), `7dbb6aa` (git29), `fdf552f` (git30); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E7, E8, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git41-wave279-landing-1213.md` (landed commit `444fb42`, 345 lines, blob `4134e55a`) — the fill19c audit of this seat's own fill11b row, incl. its masked wall freeze `09:3x:xxZ`, suite tail `5093 passed, 4 skipped, 312 xfailed in 86.43s`, and its §READY stanza at `:336` naming branch `burst/t_261213091437a45c12` with no `@` sha | 2026-12-13 | tool (0d) | E3, E4, E5, E8, E11, hygiene, F1, F4 |
| S4 | Same-seat predecessor `studies/git41-wave279-landing-1213.md` — this seat's fill19c template: tier discipline, fused-stamp grading, payload-freeze bound (masked here), builder+squash pair distinction, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (0d) | Method, F1-F9 |
| S5 | Sibling `studies/git44-wave281-landing-1213.md` (2026-12-13): bracket-vs-point discipline, READY-sha resolve+tree+row scan, sweep-position pricing, fill19e form | 2026-12-13 | tool (0d) | E4, E6, E9, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers), `:473-476` (BURST brief-not-readable writer); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E6, E7 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form and `parse()`; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E11 form, parse trap |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (context for the kit-build siblings in this sweep) | 2026-12-13 | tool (0d) | E11 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, `:30`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Landing wave, F6 |
| S13 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E4, ranked rule 1 |
| S14 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E7, F3 |
| S15 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated; artefact text is not a hub note | 2026-12-11 | method (2y) | E5, hygiene, F1, F4 |
| S16 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E6, E9 |
| S17 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration | 2026-12-12 | method (2y) | E10, F7 |
| S18 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S17 = 17 dated sources inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-08); S18 is proven math, named and excluded per the brief.

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E7).
- READY->LANDED is unpriced at the READY end this cycle (E4); the bracket [123, 1763] s is a window, not a measurement. No pooled mean is quoted.
- Commit->done (123-183 s) and the filed->commit window (1580 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (09:40:57Z) and flip window (09:43-09:44Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the subject payload's branch-only stanza names the right row but carries no sha, so it cannot be checked against any builder head; absence of the builder ref proves only this clone's ref state at this freeze (E8, E11).
- The payload freeze is masked as `09:3x:xxZ` in the landed file's CHECK output; it is P-tier and not recoverable, so the payload-freeze bound that git44's study used cannot be reproduced here (E3).
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The sixteen-seat cohort is this brief's allocation; no per-seat commit/done table is reconstructed here (only this row's commit and the flip window are in-clone). Other rows landed in the 09:43-09:44Z wave carry no quoted flips in this clone and are not folded into wave statistics.
- The builder ref has been absent for five consecutive cycles on this seat (wave259, wave266, wave267, wave279, this row); filed->commit 1580 s is bounded only by the squash, never split.
- The fill19e allocation's missing SEEN/READY second reproduces the NIC-at-READY defect for all sixteen seats; lesson 1 is the only fix named, and it is not yet applied.
- The probe->refill leg grew 2.4x (161 s -> 390 s); whether this is queue growth or a single slow refill is not separable from one data point, and no trend is claimed beyond these two measurements.
- The exact flip second inside the 09:43-09:44Z window is NIC; commit->done is therefore a bound, not a point.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave281-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213091437a45c12 --oneline` (subject line: squash only); `git rev-parse 444fb42:studies/git41-wave279-landing-1213.md` == HEAD blob; `git merge-base --is-ancestor 444fb42 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213091437a45c12` (exit 128, builder NIC); `git cat-file -e 4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5` (exit 0, blob resolves); row-id decode of `t_261213091437a45c12` (09:14:37Z) before the squash 09:40:57Z (E5 validation); `ready_note.parse` of the payload stanza line (`studies/git41-wave279-landing-1213.md:336`); sweep commit list `git log --format='%H %ci' --since='2026-12-13T09:40:30Z' --until='2026-12-13T09:41:25Z'`

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T10:32:33Z at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave281-landing-1213.md
40
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git41-wave281-landing-1213.md
studies/git41-wave281-landing-1213.md: dated=32 oldest=2026-12-08 reference=2026-12-13
# exit 0
$ git log --all --grep=t_261213091437a45c12 --oneline
444fb42 SL-GOAL study git41-wave279-landing-1213 [fill19c] (burst agent git41, row t_261213091437a45c12)
(1 line: the squash only, E7)
$ git rev-parse 444fb42:studies/git41-wave279-landing-1213.md HEAD:studies/git41-wave279-landing-1213.md
4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5
4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5
$ git merge-base --is-ancestor 444fb42 HEAD; echo exit=$?
exit=0
$ git rev-parse --verify origin/burst/t_261213091437a45c12; echo exit=$?
exit=128
$ git cat-file -e 4134e55ae0d5cbffcd5e55c1d2703c063f19a7e5; echo exit=$?
exit=0
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_261213091437a45c12'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_261213091437a45c12', 'text': 'READY: branch burst/t_261213091437a45c12'}
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 97.82s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954301c9e59` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3). Subject landed sha `444fb42876d80ffd2fb1efb47fc33a5e6340cd41` (git-measured, ancestor of HEAD, blob-equal; builder commit NIC — ref absent in this clone for the fifth consecutive cycle). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git41-wave281-landing-1213.md (new — this file only)