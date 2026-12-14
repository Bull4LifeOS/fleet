# git44 wave286 landing 1213: subject row t_2612130954345ddb68 done 10:45:10Z — fill19g replacement study: the fill19e row that wrote `studies/git44-wave281-landing-1213.md` landed in the 10:45Z 25-row sweep; builder ref absent (squash only), READY unquoted at the hub (payload stanza names branch + freeze HEAD c1d3673, whose tree lacks the payload path), payload freeze 10:26:08Z -> squash 10:40:59Z -> done 10:45:10Z, open total 32

Study date: 2026-12-13

Slug: `git44-wave286-landing-1213` · Seat: git44 · This row (fill19g): `t_261213104818838c3e` (filed 2026-12-13T10:48:18Z by row-id decode) · Subject row: `t_2612130954345ddb68` (SL-GOAL fill19e study row, cycle281 replacement — the row that wrote `studies/git44-wave281-landing-1213.md`; hub `done_at` 2026-12-13T10:45:10Z per this row's brief) · Landed sha: `a613ea2d61d727c8a242017599ddb9e2d87f2416` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git44-wave281-landing-1213.md` (+203 lines, blob `88e65de6a6fbbcc5e567e6aa4686d0764586722a` == HEAD blob)

FILES: studies/git44-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git44-wave286-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git44-wave286-landing-1213.md` -> 0 lines. The fill19g brief allocates this slug to seat git44 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git44-wave281-landing-1213.md` is the landed payload being audited, not a collision; its blob `88e65de6` equals HEAD's blob for that path. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git44-wave281-landing-1213.md:15` and `studies/git29-wave281-landing-1213.md:20`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave286-landing-1213.md` answering one question: seat git44's just-landed row `t_2612130954345ddb68` — the fill19e row that wrote `studies/git44-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:45:10Z, one of twenty-five READY rows swept 10:45:04-10:45:57Z (leader stable zero-set, OPEN=0 each, open total 32). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, payload-freeze bound, sweep-position pricing and scored ranked lessons come from this seat's own `studies/git44-wave281-landing-1213.md` (2026-12-13) — the very artefact the subject row wrote — and from `studies/git29-wave281-landing-1213.md` (2026-12-13) for the unquoted-subject handling. The gaps only this file fills: (1) the subject row is the fill19e row itself, so its vehicle is `studies/git44-wave281-landing-1213.md`, and the payload freeze it self-stated (10:26:08Z) is the last in-clone bound before the squash (10:40:59Z) and the flip (10:45:10Z); (2) the builder ref is absent again (sixth consecutive cycle on this seat), so filed->READY stays unsplit and first-try stays a bounded negative; (3) this fill19g brief quotes only the done second (10:45:10Z) and no SEEN/READY second or READY sha for the subject row, so READY->LANDED is NIC at the READY end and can only be bounded by filed <= freeze <= commit <= done; (4) the subject payload's §READY stanza (`studies/git44-wave281-landing-1213.md:199`) names branch + freeze HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, but that commit's tree does NOT carry `studies/git44-wave281-landing-1213.md` (path absent), so the stanza names a sha that cannot be checked against the payload — the ready_note trap measured at `superleader/ready_note.py:96-97,107-130`; (5) the sweep this cycle landed twenty-five READY rows 10:45:04-10:45:57Z, and this row's squash at 10:40:59Z is the earliest of the six-commit sub-wave spanning 10:40:59-10:41:41Z.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` (wall freeze by `date -u` in §CHECK output). Git (tier M): landed squash `a613ea2d61d727c8a242017599ddb9e2d87f2416` (committer 2026-12-13T05:40:59-05:00 = 2026-12-13T10:40:59Z; parent `27b8bc030cba5ce11e25ac58511ff612e2ad9dea`; 1 file `studies/git44-wave281-landing-1213.md` +203; blob `88e65de6a6fbbcc5e567e6aa4686d0764586722a` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_2612130954345ddb68` returns only the squash (1 line), and `origin/burst/t_2612130954345ddb68` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC (sixth consecutive cycle). Payload-quoted (tier P): subject wall freeze 2026-12-13T10:26:08Z in `studies/git44-wave281-landing-1213.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 94.46s` at `studies/git44-wave281-landing-1213.md` CHECK output; §READY stanza at `studies/git44-wave281-landing-1213.md:199` naming branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (branch + sha form). Brief relays (tier B): subject done in the 10:45:04-10:45:57Z landing wave at 10:45:10Z; twenty-five READY rows swept in that wave; leader stable zero-set, OPEN=0 each, open total 32; 7 BURST-404 remain (mirror-pending). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). SEEN+READY is not quoted for this subject row in the fill19g allocation. The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check); (3) decode both row ids, price every leg available (filed->freeze P, freeze->commit M, commit->done M+B bound, filed->done D+B, READY bracket NIC at the READY end) and mark READY->LANDED NIC at the READY end as a bounded bracket; (4) grade the payload's §READY stanza (branch + sha form) against `ready_note.parse` and against the sha's tree; (5) price sweep position (six commits, 42 s span, this row earliest); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bounded bracket (NIC at READY end, M at commit/done ends) with the tier gap named; first-try stated as a bounded negative; sweep position priced; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git44's subject row `t_2612130954345ddb68` — the fill19e row that wrote `studies/git44-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:45:10Z, one of twenty-five READY rows swept 10:45:04-10:45:57Z (leader stable zero-set, OPEN=0 each, open total 32). Its allocation quotes only the done second (no SEEN/READY second, no READY sha). What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what does the payload's branch+sha §READY stanza at line 199 say about the stanza saga, and what should the fleet do first?

Answer: The landed content is stable on main (commit `a613ea2d61d727c8a242017599ddb9e2d87f2416`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED cannot be quoted as a point this cycle because the fill19g allocation names no SEEN/READY second and no READY sha for this subject row; the only in-clone anchors are filed 09:54:34Z (D) -> payload freeze 10:26:08Z (P) -> squash 10:40:59Z (M) -> flip 10:45:10Z (B), so READY (if it existed between freeze and squash, which the hub requires) sits inside an 891 s freeze->squash window and the flip lag is 251 s. The builder ref is absent for the sixth consecutive cycle on this seat, so first-try is a bounded negative at squash granularity only. The subject payload's §READY stanza (`studies/git44-wave281-landing-1213.md:199`) names branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (branch + sha form), but that commit's tree does NOT carry `studies/git44-wave281-landing-1213.md` (path absent), so the stanza quotes a sha that cannot be checked against the payload it rides — the ready_note trap measured at `superleader/ready_note.py:96-97,107-130` (parse reads branch='branch', sha='burst/...'). The fill19g sweep landed twenty-five READY rows 10:45:04-10:45:57Z; this row's squash at 10:40:59Z is the earliest of the six-commit sub-wave spanning 10:40:59-10:41:41Z. The fleet should treat the fill19g allocation's missing SEEN/READY second and READY sha as the defect to fix first, because without them every one of the twenty fill19g studies (this one included) inherits a NIC READY leg, and the ready_note trap means even the payload's own stanza cannot be validated against its tree.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:34Z (D, row-id decode `t_2612130954345ddb68`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: 2026-12-13T10:26:08Z (P, `studies/git44-wave281-landing-1213.md` CHECK output, freeze `date -u` at HEAD `c1d3673`)
- Subject payload suite tail: `5093 passed, 4 skipped, 312 xfailed in 94.46s` (P, same file)
- SEEN+READY: not quoted in the fill19g allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [freeze, squash] but its value is not in this clone
- Payload §READY stanza: `READY: branch burst/t_2612130954345ddb68 c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (branch + sha form) at `studies/git44-wave281-landing-1213.md:199` (P); the sha's tree lacks `studies/git44-wave281-landing-1213.md` (M)
- Builder commit for subject row: none resolved — `origin/burst/t_2612130954345ddb68` absent (M, exit 128); sixth consecutive cycle
- Landed squash commit `a613ea2`: 2026-12-13T10:40:59Z (M; git stores 2026-12-13T05:40:59-05:00)
- Subject hub LANDED flip / `done_at`: 2026-12-13T10:45:10Z (B, inside the 10:45:04-10:45:57Z wave)
- Landing wave: 2026-12-13T10:45:04-10:45:57Z, twenty-five READY rows swept (B)
- Leader stable zero-open probe: not quoted as a minute in this allocation (NIC); open total 32, OPEN=0 each (B)
- 7 BURST-404 remain (mirror-pending) (B)
- This study row filed: 2026-12-13T10:48:18Z (D, row-id decode `t_261213104818838c3e`)
- Sweep (same lander pass, fill19e sub-wave): six commits 10:40:59Z-10:41:41Z (M, 42 s span); this row's squash `a613ea2` at 10:40:59Z is the earliest of the six
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `27b8bc` identification, sweep commit list and positions (six commits, 42 s span), the READY sha `c1d3673`'s failure to carry `studies/git44-wave281-landing-1213.md` (path absent, exit 128), `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:49-65,96-97,107-130` (writer form and parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject row's own wall freeze 10:26:08Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 94.46s` as captured in its landed file's CHECK output, plus the §READY stanza text at `studies/git44-wave281-landing-1213.md:199` naming branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (branch + sha form). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done at 10:45:10Z inside the 10:45:04-10:45:57Z wave; twenty-five READY rows swept in that wave; leader stable zero-set, OPEN=0 each, open total 32; 7 BURST-404 mirror-pending. A fused second is never split; this row's allocation quotes only the done second, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the SEEN/READY second for this subject row (not quoted in the fill19g allocation), the exact flip second inside the 10:45:04-10:45:57Z window, the probe minute for this wave. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:34Z (`t_2612130954345ddb68`) | D | The row existed by this instant; start of the filed->done clock | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T10:26:08Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 94.46s` | P | By this instant the payload's CHECK had run; filed->freeze = 1894 s bounds the inside of the front leg | A pickup second; claim-to-work duration; whether SEEN/READY occurred before or after freeze |
| E4 | SEEN+READY | not quoted in the fill19g allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [freeze, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `a613ea2d61d727c8a242017599ddb9e2d87f2416` | 2026-12-13T10:40:59Z; parent `27b8bc0` (fill19d git38, 10:40:55Z sibling); 1 file +203; blob `88e65de6` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; freeze->commit 891 s (derived P+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T10:45:10Z; inside the 10:45:04-10:45:57Z wave, twenty-five READY rows swept; commit->done 251 s (derived M+B bound) | B | Flip second inside the wave; filed->done 3036 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline, the exact flip second |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `a613ea2`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, sixth consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_2612130954345ddb68` absent (exit 128); subject §READY stanza names branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (`studies/git44-wave281-landing-1213.md:199`) | M + NIC | filed->READY cannot be split into build vs verify this cycle — sixth consecutive cycle on this seat | Whether a builder commit existed or was pruned |
| E9 | Sweep neighbours in the same pass (fill19e sub-wave) | six commits 10:40:59Z-10:41:41Z; this squash `a613ea2` at 10:40:59Z is the earliest of the six; commits span 42 s | M | One lander pass landed six rows in a consecutive parent chain; this row's squash is first in the pass | The hub flip order for the five neighbours (only the window is quoted); any per-seat speed |
| E10 | Zero-open probe + refill | open total 32, OPEN=0 each (B); probe minute not quoted in this allocation (NIC); this study row filed 10:48:18Z | B + D | Seat zeroed in the 10:45Z wave; open total 32 relayed | Probe minute, per-seat recovery timing, other seats' rows (out of scope) |
| E11 | Payload §READY stanza (hygiene) | `READY: branch burst/t_2612130954345ddb68 c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` at `studies/git44-wave281-landing-1213.md:199` (P) | P + M | Branch names the row whose payload it rides — the right row (hygiene win vs wrong-row shas) | The sha `c1d3673`'s tree does NOT carry `studies/git44-wave281-landing-1213.md` (path absent, exit 128), so the stanza cannot be validated against the payload it names; `ready_note.parse` reads branch='branch', sha='burst/t_2612130954345ddb68' from any `READY:`-prefixed stanza (measured) |
| E12 | Payload freeze -> READY sha tree check | `git rev-parse c1d3673:studies/git44-wave281-landing-1213.md` -> fatal: path ... exists on disk, but not in 'c1d3673' (exit 128) | M | The READY sha quoted in the payload stanza does not resolve to a tree containing the payload path — a concrete instance of the ready_note trap | Whether a different sha (e.g. the builder head) would have carried the path; builder head is NIC |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload wall freeze | 09:54:34Z -> 10:26:08Z | **1894** |
| payload wall freeze -> landed squash commit | 10:26:08Z -> 10:40:59Z | **891** |
| landed squash commit -> hub LANDED (bound) | 10:40:59Z -> 10:45:10Z | **251** |
| filed -> LANDED (bound) | 09:54:34Z -> 10:45:10Z | **3036** |
| READY -> LANDED (bracket) | (09:54:34Z, 10:40:59Z] -> 10:45:10Z | **[251, 1142]** |
| READY -> landed squash (bracket) | (09:54:34Z, 10:40:59Z] -> 10:40:59Z | **[0, 891]** |
| sweep: first commit -> last commit (fill19e sub-wave) | 10:40:59Z -> 10:41:41Z | **42** |
| LANDED -> this row filed | 10:45:10Z -> 10:48:18Z | **188** |

READY->LANDED cannot be quoted as a point this cycle: the READY instant is NIC (not quoted in the fill19g allocation), and the hub requires a READY before landing, so READY sits somewhere in [freeze 10:26:08Z, squash 10:40:59Z] (an 891 s window) and the flip lag is 251 s. The honest form is "READY->squash <= 891 s (NIC upper bound), squash->flip 251 s (M+B bound), READY->LANDED in [251, 1142] s (NIC bracket)" — never a point, never a pooled mean. The claim legs inside the 1894 s filed->freeze span are not decomposable from this allocation (E2), and no builder commit in this clone splits that span (E8); the payload freeze (E3) is the only in-clone bound, and it bounds the front leg at 1894 s, not its internal claim/build/verify split. The 188 s LANDED->this-row-filed leg is this builder's own turnaround, not the subject row's.

## Findings

1. **PASS-EQUIV holds for the landed squash.** Commit `a613ea2d61d727c8a242017599ddb9e2d87f2416` is the only landed squash carrying `studies/git44-wave281-landing-1213.md` (1 file, +203 insertions), is an ancestor of HEAD, and its blob `88e65de6a6fbbcc5e567e6aa4686d0764586722a` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all`, so builder-bytes identity is unreplayable here (E5, E8).

2. **READY->LANDED is unpriced at the READY end this cycle, and the allocation is the cause.** The fill19g brief quotes only the done second (10:45:10Z) for this subject row; it names no SEEN/READY second and no READY sha. The hub requires a READY before landing, so a READY instant exists in [freeze 10:26:08Z, squash 10:40:59Z], but its value is not in this clone. Reporting a point (as the fill20c tranche did at 276 s) would overclaim; reporting a pooled mean would invent a wait. The honest form is the bounded bracket above (E3, E4, E5). This is the same NIC-at-READY defect the wave263 lesson 1 named, now reproduced in the fill19g allocation form at the twenty-five-row scale (E4).

3. **The builder ref is absent for the sixth consecutive cycle on this seat.** `git log --all --grep=t_2612130954345ddb68` returns only the squash (1 line) and `origin/burst/t_2612130954345ddb68` does not exist (exit 128). filed->READY cannot be split into claim/build/verify, and first-try is a bounded negative at squash granularity only (E7, E8). The wave266 lesson (retain builder refs in-clone) was not acted on in the allocation form for the sixth cycle running.

4. **The subject payload's §READY stanza names the right row but a sha whose tree lacks the payload path — a concrete ready_note trap.** `studies/git44-wave281-landing-1213.md:199` names branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, but `git rev-parse c1d3673:studies/git44-wave281-landing-1213.md` fails (path absent, exit 128), so the stanza cannot be validated against the payload it rides. `ready_note.parse` reads branch='branch', sha='burst/t_2612130954345ddb68' from any `READY:`-prefixed stanza (measured), dropping the freeze-HEAD-in-`@`-slot form entirely. The progression on this seat is now: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 right branch + no sha slot (first honest form); wave266 right branch + freeze HEAD in the `@` slot; wave267 right branch + no sha slot; wave279 (this payload's predecessor) right branch + no sha slot; wave281 (this payload) right branch + freeze HEAD in `@` slot again. The template has not converged (E11, E12, hygiene).

5. **The lander landed this row first in a six-commit consecutive sub-wave.** Commit chain `a613ea2` (10:40:59Z) -> `e7ae93f` (git26, 10:41:16Z) -> `faae8ba` (git50, 10:41:27Z) -> `af5a4ba` (git47, 10:41:35Z) -> `447e74c` (git23, 10:41:37Z) -> `a448e2b` (git29, 10:41:41Z); commits span 42 s. This row's squash at 10:40:59Z is the earliest of the six, so its seconds-level lag in the wave is its pass offset, not its speed (E9).

6. **Zero->refill: this study row was filed 188 s after the flip.** Flip 10:45:10Z -> this row filed 10:48:18Z = 188 s. The probe minute for this wave is not quoted in the allocation, so a probe->filing leg cannot be priced here; only the flip->filing leg is available, and it measures this builder's turnaround, not seat recovery (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN/READY second and READY sha12 in every fill allocation, including the fill19g form.** This wave: the fill19g brief quotes only the done second for all twenty seats, so every fill19g study (this one included) inherits a NIC READY leg and an unpriced READY->LANDED. The fix is a builder assertion that every allocation carries a SEEN+READY second and a READY sha12 per seat, red on the fill19g form, green when both are present. It costs nothing (the hub already posts them at `burst/supervisor.py:537-538`) and it is decidable today from the allocation text alone (E4, F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Add the ready_note tree check to the READY-sha red test: a READY sha must resolve AND its tree must carry the payload path.** This row: the payload stanza (`studies/git44-wave281-landing-1213.md:199`) names sha `c1d3673`, but that commit's tree lacks `studies/git44-wave281-landing-1213.md` (exit 128). The existing red test (ranked in wave281 lesson 2) only checks resolve+row; it must also check tree-contains-path, or a sha that resolves but points at the wrong tree passes. First testable step: assert `git cat-file -e <sha>:<payload-path>` (exit 0) for every landed payload's stanza sha; red on the missing path, green on a sha whose tree carries the path. Costs one test (E11, E12, F4). | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Retain builder refs in-clone across the lander sweep (stop pruning `origin/burst/<row>`).** Sixth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, wave279, wave281, this row); filed->READY cannot be split and first-try stays a bounded negative at squash granularity only. The wave266 lesson was not acted on; this cycle the cost is twenty studies with an unsplit front leg. First testable step: a test asserting `git rev-parse --verify origin/burst/<row>` resolves for every landed squash in the sweep, red today (E7, E8, F3). | 5 | 5 | 4 | 3 | 5 | **22** |
| 4 | **Converge the payload §READY stanza on one honest, parser-surviving form.** Nine cycles on this seat without convergence: wrong branch + dead sha; right branch + another commit's sha; right branch + no sha; right branch + freeze HEAD in `@` slot; right branch + no sha again; right branch + freeze HEAD in `@` slot again (this payload). `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza. Either drop the `READY:` prefix in artefacts or generate the stanza post-commit with the builder sha; add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit; and the sha's tree must carry the payload path). The hub form (`burst/supervisor.py:537-538`) needs no change (E11, E12, F4). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Price the flip lag separately from the lander wait, and never pool across waves.** This row: freeze->squash 891 s (upper bound for lander wait) vs squash->flip 251 s (hub flip lag); the wave281 crop paid 335 s / 120-180 s and the wave279 crop 712 s / 170 s. A pooled "READY->LANDED" hides which queue stage to fix. Report freeze->squash and squash->flip as separate lines in every study (F2, F5). | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — quote SEEN/READY second and READY sha12 in every fill allocation (25).** It is the only lesson this cut adds wave-level evidence for: the fill19g brief's allocation form (done second only, for all twenty seats) reproduces the NIC-at-READY defect at scale, and the fix is a builder assertion decidable from the allocation text alone. Lesson 2 (24) is the new alarm: the ready_note trap now has a concrete instance where the quoted sha's tree lacks the payload path, so the red test must check tree-contains-path, not just resolve+row. Lesson 3 (22) stops the sixth consecutive builder-ref loss; lesson 4 (22) closes the nine-cycle stanza saga at its template residue; lesson 5 (22) keeps the two queue stages from being merged. Lessons 3, 4 and 5 tie on total; lesson 3 ranks first on the G tie-break as scored (losing the builder head loses evidence itself, a reporting choice only misreads it, and a template defect only corrupts artefacts).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19g brief allocation: git44 subject `t_2612130954345ddb68` done at 10:45:10Z in the 10:45:04-10:45:57Z wave (landing study fill19e); twenty seats zeroed; twenty-five READY rows swept; leader stable zero-set, OPEN=0 each, open total 32; 7 BURST-404 mirror-pending; other open rows (SL-PLAN landed, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E1, E6, E9, E10, F2 |
| S2 | Landed squash `a613ea2d61d727c8a242017599ddb9e2d87f2416` and sub-wave neighbours `e7ae93f` (git26), `faae8ba` (git50), `af5a4ba` (git47), `447e74c` (git23), `a448e2b` (git29); `git show`/`cat-file`/blob replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E7, E8, E9, E10, E12, F1, F3, F6 |
| S3 | Subject payload `studies/git44-wave281-landing-1213.md` (landed commit `a613ea2`, 203 lines, blob `88e65de6`) — the fill19e audit of this seat's own fill19c row, incl. its wall freeze 10:26:08Z, suite tail `5093 passed, 4 skipped, 312 xfailed in 94.46s`, and its §READY stanza at `:199` naming branch `burst/t_2612130954345ddb68` with sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (branch + sha form) | 2026-12-13 | tool (0d) | E3, E4, E5, E8, E11, E12, hygiene, F1, F4 |
| S4 | Same-seat predecessor `studies/git44-wave281-landing-1213.md` — this seat's fill19e template: tier discipline, fused-stamp grading, payload-freeze bound, builder+squash pair distinction, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (0d) | Method, F1-F6 |
| S5 | Sibling `studies/git29-wave281-landing-1213.md` (2026-12-13): unquoted-subject handling, NIC-at-READY bracket, cohort table method | 2026-12-13 | tool (0d) | E4, E6, E9, lessons 2-4 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers), `:473-476` (BURST brief-not-readable writer); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E6, E7 |
| S8 | `superleader/ready_note.py:49-65,96-97,107-130` — the `READY <branch> <sha12>` writer form and `parse()`; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E11, E12 form, parse trap |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (context for the kit-build siblings in this sweep) | 2026-12-13 | tool (0d) | E11 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, `:30`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Landing wave, F5 |
| S13 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E4, ranked rule 1 |
| S14 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E7, F3 |
| S15 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated; artefact text is not a hub note | 2026-12-11 | method (2y) | E5, hygiene, F1, F4 |
| S16 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E6, E9 |
| S17 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration | 2026-12-12 | method (2y) | E10, F6 |
| S18 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S17 = 17 dated sources inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-08); S18 is proven math, named and excluded per the brief.

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E7).
- READY->LANDED is unpriced at the READY end this cycle (E4); the bracket [251, 1142] s is a window, not a measurement. No pooled mean is quoted.
- Commit->done (251 s) and the freeze->squash window (891 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (10:40:59Z) and flip second (10:45:10Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the subject payload's branch+sha stanza names the right row but the sha's tree lacks the payload path, so it cannot be checked against the payload it rides; absence of the builder ref proves only this clone's ref state at this freeze (E8, E11, E12).
- The payload freeze (10:26:08Z) is a self-stated instant captured in the landed file's CHECK output; it is P-tier, not git-measured (E3).
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The twenty-five-row cohort is this brief's allocation; no per-seat commit/done table is reconstructed here (only this row's commit and the flip window are in-clone). Other rows landed in the 10:45:04-10:45:57Z wave carry no quoted flips in this clone and are not folded into wave statistics.
- The builder ref has been absent for six consecutive cycles on this seat (wave259, wave266, wave267, wave279, wave281, this row); filed->freeze 1894 s is bounded only by the payload freeze, never split.
- The fill19g allocation's missing SEEN/READY second reproduces the NIC-at-READY defect for all twenty seats; lesson 1 is the only fix named, and it is not yet applied.
- The ready_note trap now has a concrete instance (E12): the quoted sha's tree lacks the payload path. Whether this is a one-off or a pattern is not separable from one data point.
- The exact flip second inside the 10:45:04-10:45:57Z window is NIC; commit->done is therefore a bound, not a point.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave286-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954345ddb68 --oneline` (subject line: squash only); `git rev-parse a613ea2:studies/git44-wave281-landing-1213.md HEAD:studies/git44-wave281-landing-1213.md` (blob equality); `git merge-base --is-ancestor a613ea2 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_2612130954345ddb68` (exit 128, builder NIC); `git cat-file -e 88e65de6a6fbbcc5e567e6aa4686d0764586722a` (exit 0, blob resolves); `git rev-parse c1d3673:studies/git44-wave281-landing-1213.md` (exit 128, path absent); row-id decode of `t_2612130954345ddb68` (09:54:34Z) before the payload freeze 10:26:08Z (E3 validation); `ready_note.parse` of the payload stanza line (`studies/git44-wave281-landing-1213.md:199`); sweep commit list `git log --format='%H %ci'` in the 10:40:55-10:41:45Z window

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-14T04:26:32Z at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave286-landing-1213.md
39
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git44-wave286-landing-1213.md
studies/git44-wave286-landing-1213.md: dated=32 oldest=2026-12-08 reference=2026-12-13

$ git log --all --grep=t_2612130954345ddb68 --oneline
a613ea2 SL-GOAL study git44-wave281-landing-1213 [fill19e] (burst agent git44, row t_2612130954345ddb68)
(1 line: the squash only, E7)

$ git rev-parse a613ea2:studies/git44-wave281-landing-1213.md HEAD:studies/git44-wave281-landing-1213.md
88e65de6a6fbbcc5e567e6aa4686d0764586722a
88e65de6a6fbbcc5e567e6aa4686d0764586722a

$ git merge-base --is-ancestor a613ea2 HEAD; echo exit=$?
exit=0

$ git rev-parse --verify origin/burst/t_2612130954345ddb68; echo exit=$?
exit=128

$ git cat-file -e 88e65de6a6fbbcc5e567e6aa4686d0764586722a; echo exit=$?
exit=0

$ git rev-parse c1d3673:studies/git44-wave281-landing-1213.md; echo exit=$?
exit=128

$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_2612130954345ddb68 c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_2612130954345ddb68', 'text': 'READY: branch burst/t_2612130954345ddb68 c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495'}

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 107.89s (0:01:47)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213104818838c3e` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3). Subject landed sha `a613ea2d61d727c8a242017599ddb9e2d87f2416` (git-measured, ancestor of HEAD, blob-equal; builder commit NIC — ref absent in this clone for the sixth consecutive cycle). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git44-wave286-landing-1213.md (new — this file only)
