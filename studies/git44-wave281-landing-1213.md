# git44 wave281 landing 1213: subject row t_26121309144044ff64 done 09:43-09:44Z — fill19e replacement study: the fill19c row that wrote `studies/git44-wave279-landing-1213.md` landed in the 09:43-09:44Z 16-seat sweep; builder ref absent for the fifth consecutive cycle, READY unquoted (NIC, branch-only stanza at payload line 189), payload freeze 09:35:25Z -> squash 09:41:00Z -> flip 09:43-09:44Z, probe 09:48Z zero-set, open total 26, probe->refill 394 s

Study date: 2026-12-13

Slug: `git44-wave281-landing-1213` · Seat: git44 · This row (fill19e): `t_2612130954345ddb68` (filed 2026-12-13T09:54:34Z by row-id decode) · Subject row: `t_26121309144044ff64` (SL-GOAL fill19c study row, cycle279 replacement — the row that wrote `studies/git44-wave279-landing-1213.md`; hub `done_at` 2026-12-13T09:43-09:44Z per this row's brief) · Landed sha: `216b7886dbacc43a1f598f17f5738a8c0daf106f` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git44-wave279-landing-1213.md` (+193 lines, blob `1fde472172fc753c9fa60f15b52526a883664468` == HEAD blob)

FILES: studies/git44-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git44-wave281-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git44-wave281-landing-1213.md` -> 0 lines. The fill19e brief allocates this slug to seat git44 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git44-wave279-landing-1213.md` is the landed payload being audited, not a collision; its blob `1fde4721` equals HEAD's blob for that path. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git44-wave279-landing-1213.md:15` and `studies/git25-wave279b-landing-1213.md:22`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave281-landing-1213.md` answering one question: seat git44's just-landed row `t_26121309144044ff64` — the fill19c row that wrote `studies/git44-wave279-landing-1213.md` — was flipped done on the hub at 2026-12-13T09:43-09:44Z, one of sixteen seats zeroed by the 09:43-09:44Z landing wave (leader probe 09:48Z, OPEN=0 each, open total 26). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, payload-freeze bound, sweep-position pricing and scored ranked lessons come from this seat's own `studies/git44-wave279-landing-1213.md` (2026-12-13) — the very artefact the subject row wrote — and from `studies/git25-wave279b-landing-1213.md` (2026-12-13) for the bracket-vs-point discipline. The gaps only this file fills: (1) the subject row is the fill19c row itself, so its vehicle is `studies/git44-wave279-landing-1213.md`, and the payload freeze it self-stated (09:35:25Z) is the last in-clone bound before the squash (09:41:00Z) and the flip (09:43-09:44Z); (2) the builder ref is absent for the fifth consecutive cycle on this seat (wave259, wave266, wave267, wave279, this row), so filed->READY stays unsplit and first-try stays a bounded negative; (3) this fill19e brief quotes no SEEN/READY second and no READY sha for the subject row, so READY->LANDED is NIC at the READY end and can only be bounded by filed <= freeze <= commit <= done; (4) the subject payload's §READY stanza (`studies/git44-wave279-landing-1213.md:189`) uses the branch-only form (no `@` sha) — the same honest form as wave279 — so `ready_note.parse` reads branch='branch' and carries no sha at all; (5) the probe->refill leg grew to 394 s this cycle (09:48Z -> 09:54:34Z) against 160 s in the wave279 cycle, a 2.5x queue growth that is this cut's new measurement.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (wall freeze by `date -u` in §CHECK output). Git (tier M): landed squash `216b7886dbacc43a1f598f17f5738a8c0daf106f` (committer 2026-12-13T04:41:00-05:00 = 2026-12-13T09:41:00Z; parent `444fb42876d80ffd2fb1efb47fc33a5e6340cd41`; 1 file `studies/git44-wave279-landing-1213.md` +193; blob `1fde472172fc753c9fa60f15b52526a883664468` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_26121309144044ff64` returns only the squash (1 line), and `origin/burst/t_26121309144044ff64` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC (fifth consecutive cycle). Payload-quoted (tier P): subject wall freeze 2026-12-13T09:35:25Z in `studies/git44-wave279-landing-1213.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` at `studies/git44-wave279-landing-1213.md` CHECK output; §READY stanza at `studies/git44-wave279-landing-1213.md:189` naming branch `burst/t_26121309144044ff64` with no `@` sha (branch-only form). Brief relays (tier B): subject done in the 09:43-09:44Z landing wave; sixteen seats zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 18 BURST 404 mirror-pending at 09:23 now 10+ converted. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). SEEN+READY is not quoted for this subject row in the fill19e allocation. The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, price every leg available (filed->freeze P, freeze->commit M, commit->done M+B bound, filed->done D+B, done->probe B, done->this-row-filed D) and mark READY->LANDED NIC at the READY end as a bounded bracket; (4) grade the payload's §READY stanza (branch-only form) against `ready_note.parse`; (5) price sweep position (16 commits, 43 s span, this row position 9); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bounded bracket (NIC at READY end, M at commit/done ends) with the tier gap named; first-try stated as a bounded negative; sweep position priced; probe->refill growth priced; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git44's subject row `t_26121309144044ff64` — the fill19c row that wrote `studies/git44-wave279-landing-1213.md` — was flipped done on the hub in the 2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z, OPEN=0 each, open total 26). Its allocation quotes only the done window (no SEEN/READY second, no READY sha). What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what does the payload's branch-only §READY stanza at line 189 say about the stanza saga, and what should the fleet do first?

Answer: The landed content is stable on main (commit `216b7886dbacc43a1f598f17f5738a8c0daf106f`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED cannot be quoted as a point this cycle because the fill19e allocation names no SEEN/READY second and no READY sha for this subject row; the only in-clone anchors are filed 09:14:40Z (D) -> payload freeze 09:35:25Z (P) -> squash 09:41:00Z (M) -> flip 09:43-09:44Z (B), so READY (if it existed between freeze and squash, which the hub requires) sits inside a 335 s freeze->squash window and the flip lag is 120-180 s. The builder ref is absent for the fifth consecutive cycle on this seat, so first-try is a bounded negative at squash granularity only. The subject payload's §READY stanza (`studies/git44-wave279-landing-1213.md:189`) uses the branch-only form — the same honest form as wave279 — which avoids quoting a wrong sha but carries no sha at all, and `ready_note.parse` still reads branch='branch' from any `READY:`-prefixed stanza. The probe->refill leg grew to 394 s this cycle (2.5x the wave279 cycle's 160 s), so the zero-open queue, not landing rate, is this cut's alarm. The fleet should treat the fill19e allocation's missing SEEN/READY second as the defect to fix first, because without it every one of the sixteen fill19e studies (this one included) inherits a NIC READY leg.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:40Z (D, row-id decode `t_26121309144044ff64`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: 2026-12-13T09:35:25Z (P, `studies/git44-wave279-landing-1213.md` CHECK output, freeze `date -u` at HEAD `3ab064fe`)
- Subject payload suite tail: `5093 passed, 4 skipped, 312 xfailed in 78.04s` (P, same file)
- SEEN+READY: not quoted in the fill19e allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [freeze, squash] but its value is not in this clone
- Payload §READY stanza: `READY: branch \`burst/t_26121309144044ff64\`` (no `@` sha) at `studies/git44-wave279-landing-1213.md:189` (P)
- Builder commit for subject row: none resolved — `origin/burst/t_26121309144044ff64` absent (M, exit 128); fifth consecutive cycle
- Landed squash commit `216b788`: 2026-12-13T09:41:00Z (M; git stores 2026-12-13T04:41:00-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, sixteen-seat wave)
- Landing wave: 2026-12-13T09:43-09:44Z, sixteen READY rows zeroed (B)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B)
- 10+ BURST 404 converted (B)
- This study row filed: 2026-12-13T09:54:34Z (D, row-id decode `t_2612130954345ddb68`)
- Sweep (same lander pass, fill19e wave): sixteen commits 09:40:36Z-09:41:19Z (M, 43 s span); this row's squash `216b788` at 09:41:00Z is position 9 of 16 in commit order
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `444fb42` identification, sweep commit list and positions (sixteen commits, 43 s span), `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject row's own wall freeze 09:35:25Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` as captured in its landed file's CHECK output, plus the §READY stanza text at `studies/git44-wave279-landing-1213.md:189` naming branch `burst/t_26121309144044ff64` with no `@` sha (branch-only form). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done in the 09:43-09:44Z wave; sixteen READY rows zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted. A fused second is never split; this row's allocation quotes only the done window, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the SEEN/READY second for this subject row (not quoted in the fill19e allocation), the exact flip second inside the 09:43-09:44Z window. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:40Z (`t_26121309144044ff64`) | D | The row existed by this instant; start of the filed->done clock | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T09:35:25Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s` | P | By this instant the payload's CHECK had run; filed->freeze = 1245 s bounds the inside of the front leg | A pickup second; claim-to-work duration; whether SEEN/READY occurred before or after freeze |
| E4 | SEEN+READY | not quoted in the fill19e allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [freeze, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `216b7886dbacc43a1f598f17f5738a8c0daf106f` | 2026-12-13T09:41:00Z; parent `444fb42` (fill19c git41, 09:40:57Z sibling); 1 file +193; blob `1fde4721` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; freeze->commit 335 s (derived P+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T09:43-09:44Z; inside the 09:43-09:44Z wave, sixteen READY rows zeroed; commit->done 120-180 s (derived M+B bound) | B | Flip window inside the wave; filed->done 1700-1760 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline, the exact flip second |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `216b788`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, fifth consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_26121309144044ff64` absent (exit 128); subject §READY stanza names branch `burst/t_26121309144044ff64` with no `@` sha (`studies/git44-wave279-landing-1213.md:189`) | M + NIC | filed->READY cannot be split into build vs verify this cycle — fifth consecutive cycle on this seat (wave259, wave266, wave267, wave279, this row) | Whether a builder commit existed or was pruned |
| E9 | Sweep neighbours in the same pass (fill19e wave) | sixteen commits 09:40:36Z-09:41:19Z; this squash `216b788` at 09:41:00Z is position 9 of 16; commits span 43 s | M | One lander pass landed sixteen rows in a consecutive parent chain; this row's squash is not first or last in the pass | The hub flip order for the fifteen neighbours (only the window is quoted); any per-seat speed |
| E10 | Zero-open probe + refill | 09:48Z probe, OPEN=0 each, open total 26; this study row filed 09:54:34Z | B + D | Seat zeroed; probe at +240-300 s after the flip; refill filed 394 s after the probe, 634-694 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Payload §READY stanza (hygiene) | `READY: branch burst/t_26121309144044ff64` (no `@` sha) at `studies/git44-wave279-landing-1213.md:189` | P | Branch names the row whose payload it rides — the same honest form as wave279 | No sha is carried, so the stanza cannot be checked against any builder head; `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza (measured) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload wall freeze | 09:14:40Z -> 09:35:25Z | **1245** |
| payload wall freeze -> landed squash commit | 09:35:25Z -> 09:41:00Z | **335** |
| landed squash commit -> hub LANDED (bound) | 09:41:00Z -> 09:43-09:44Z | **120-180** |
| filed -> LANDED (bound) | 09:14:40Z -> 09:43-09:44Z | **1700-1760** |
| READY -> LANDED (bracket) | (09:14:40Z, 09:41:00Z] -> 09:43-09:44Z | **[120, 515]** |
| READY -> landed squash (bracket) | (09:14:40Z, 09:41:00Z] -> 09:41:00Z | **[0, 335]** |
| sweep: first commit -> last commit (fill19e wave) | 09:40:36Z -> 09:41:19Z | **43** |
| LANDED -> probe (09:48Z) | 09:43-09:44Z -> 09:48:00Z | **240-300** |
| probe -> this row filed | 09:48:00Z -> 09:54:34Z | **394** |
| LANDED -> this row filed | 09:43-09:44Z -> 09:54:34Z | **634-694** |

READY->LANDED cannot be quoted as a point this cycle: the READY instant is NIC (not quoted in the fill19e allocation), and the hub requires a READY before landing, so READY sits somewhere in [freeze 09:35:25Z, squash 09:41:00Z] (a 335 s window) and the flip lag is 120-180 s. The honest form is "READY->squash <= 335 s (NIC upper bound), squash->flip 120-180 s (M+B bound), READY->LANDED in [120, 515] s (NIC bracket)" — never a point, never a pooled mean. The claim legs inside the 1245 s filed->freeze span are not decomposable from this allocation (E2), and no builder commit in this clone splits that span (E8); the payload freeze (E3) is the only in-clone bound, and it bounds the front leg at 1245 s, not its internal claim/build/verify split.

## Findings

1. **PASS-EQUIV holds for the landed squash.** Commit `216b7886dbacc43a1f598f17f5738a8c0daf106f` is the only landed squash carrying `studies/git44-wave279-landing-1213.md` (1 file, +193 insertions), is an ancestor of HEAD, and its blob `1fde472172fc753c9fa60f15b52526a883664468` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all`, so builder-bytes identity is unreplayable here (E5, E8).

2. **READY->LANDED is unpriced at the READY end this cycle, and the allocation is the cause.** The fill19e brief quotes only the done window (09:43-09:44Z) for this subject row; it names no SEEN/READY second and no READY sha. The hub requires a READY before landing, so a READY instant exists in [freeze 09:35:25Z, squash 09:41:00Z], but its value is not in this clone. Reporting a point (as the fill20c tranche did at 276 s) would overclaim; reporting a pooled mean would invent a wait. The honest form is the bounded bracket above (E3, E4, E5). This is the same NIC-at-READY defect the wave263 lesson 1 named, now reproduced in the fill19e allocation form at the sixteen-seat scale (E4).

3. **The builder ref is absent for the fifth consecutive cycle on this seat.** `git log --all --grep=t_26121309144044ff64` returns only the squash (1 line) and `origin/burst/t_26121309144044ff64` does not exist (exit 128). filed->READY cannot be split into claim/build/verify, and first-try is a bounded negative at squash granularity only (E7, E8). The wave266 lesson (retain builder refs in-clone) was not acted on in the allocation form for the fifth cycle running.

4. **The subject payload's §READY stanza uses the branch-only form — the same honest form as wave279.** `studies/git44-wave279-landing-1213.md:189` names branch `burst/t_26121309144044ff64` with no `@` sha, dropping any freeze-HEAD-in-the-slot form. This avoids quoting a wrong sha, but it carries no sha at all, so the stanza cannot be checked against any builder head. The progression on this seat is now: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 right branch + no sha slot (first honest form); wave266 right branch + freeze HEAD in the `@` slot; wave267 right branch + no sha slot; wave279 (this payload) right branch + no sha slot again. The template has not converged (E11, hygiene).

5. **The lander landed this row ninth in a sixteen-commit consecutive pass.** Commit chain git45 `1f8a07b` (09:40:36Z) -> ... -> git30 `fdf552f` (09:41:19Z); commits span 43 s. This row's squash at 09:41:00Z is position 9 of 16, so its seconds-level lag in the wave is its pass offset, not its speed (E9).

6. **Zero->refill: the probe->filing leg grew 2.5x this cycle.** Last flip 09:43-09:44Z -> probe 09:48Z (+240-300 s) OPEN=0, open total 26 -> this study row filed 09:54:34Z, 394 s after the probe (wave279 crop: 160 s after probe 2). A growing probe->filing leg is a queue alarm even when landings look fast; this cut's refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote the SEEN/READY second and READY sha12 in every fill allocation, including the fill19e form.** This wave: the fill19e brief quotes only the done window for all sixteen seats, so every fill19e study (this one included) inherits a NIC READY leg and an unpriced READY->LANDED. The fix is a builder assertion that every allocation carries a SEEN+READY second and a READY sha12 per seat, red on the fill19e form, green when both are present. It costs nothing (the hub already posts them at `burst/supervisor.py:537-538`) and it is decidable today from the allocation text alone (E4, F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Retain builder refs in-clone across the lander sweep (stop pruning `origin/burst/<row>`).** Fifth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, wave279, this row); filed->READY cannot be split and first-try stays a bounded negative at squash granularity only. The wave266 lesson was not acted on; this cycle the cost is sixteen studies with an unsplit front leg. First testable step: a test asserting `git rev-parse --verify origin/burst/<row>` resolves for every landed squash in the sweep, red today (E7, E8, F3). | 5 | 5 | 4 | 3 | 5 | **22** |
| 3 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe 09:48Z (OPEN=0, open total 26) -> this row filed 09:54:34Z = +394 s (wave279 crop: +160 s after probe 2). The leg grew 2.5x this cycle, a queue alarm even when landings look fast. Three probes 18 s and 17 s apart instead of two (wave279b crop) measures seat recovery independently of lander speed. A growing probe->filing leg is the alarm (E10, F6). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Converge the payload §READY stanza on one honest, parser-surviving form.** Eight cycles on this seat without convergence: wrong branch + dead sha; right branch + another commit's sha; right branch + no sha; right branch + freeze HEAD in `@` slot; right branch + no sha again (this payload, wave279). `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza. Either drop the `READY:` prefix in artefacts or generate the stanza post-commit with the builder sha; add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit). The hub form (`burst/supervisor.py:537-538`) needs no change (E11, F4). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Price the flip lag separately from the lander wait, and never pool across waves.** This row: freeze->squash 335 s (upper bound for lander wait) vs squash->flip 120-180 s (hub flip lag); the wave279 crop paid 712 s / 170 s and the wave279b crop 6817 s / 237 s. A pooled "READY->LANDED" hides which queue stage to fix. Report freeze->squash and squash->flip as separate lines in every study (F2, F5). | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — quote SEEN/READY second and READY sha12 in every fill allocation (25).** It is the only lesson this cut adds wave-level evidence for: the fill19e brief's allocation form (done window only, for all sixteen seats) reproduces the NIC-at-READY defect at scale, and the fix is a builder assertion decidable from the allocation text alone. Lesson 3 (23) is the new alarm: the probe->filing leg grew 2.5x, so refill latency, not landing rate, is what the probes now see, and it outranks lesson 2 on the tie-break. Lesson 2 (22) stops the fifth consecutive builder-ref loss; lesson 4 (22) closes the eight-cycle stanza saga at its template residue; lesson 5 (22) keeps the two queue stages from being merged. Lessons 2, 4 and 5 tie on total; lesson 2 ranks first on the G tie-break as scored (losing the builder head loses evidence itself, a reporting choice only misreads it, and a template defect only corrupts artefacts).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: git44 subject `t_26121309144044ff64` done in the 09:43-09:44Z wave (landing study fill19c); sixteen seats zeroed at 09:43-09:44Z; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted; other open rows (SL-PLAN, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E1, E6, E9, E10, F2 |
| S2 | Landed squash `216b7886dbacc43a1f598f17f5738a8c0daf106f` and sweep neighbours `1f8a07b` (git45), `abbf03c` (git50), `62c869f` (git49), `cea11fb` (git47), `7647cf1` (git46), `afafb83` (git48), `450efcd` (git43), `444fb42` (git41), `fd663db` (git26), `6bbf0f9` (git23), `e1eb1a5` (git25), `0f0ae44` (git42), `fd5af9b` (git28), `7dbb6aa` (git29), `fdf552f` (git30); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E7, E8, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git44-wave279-landing-1213.md` (landed commit `216b788`, 193 lines, blob `1fde4721`) — the fill19c audit of this seat's own fill11b row, incl. its wall freeze 09:35:25Z, suite tail `5093 passed, 4 skipped, 312 xfailed in 78.04s`, and its §READY stanza at `:189` naming branch `burst/t_26121309144044ff64` with no `@` sha | 2026-12-13 | tool (0d) | E3, E4, E5, E8, E11, hygiene, F1, F4 |
| S4 | Same-seat predecessor `studies/git44-wave279-landing-1213.md` — this seat's fill19c template: tier discipline, fused-stamp grading, payload-freeze bound, builder+squash pair distinction, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (0d) | Method, F1-F6 |
| S5 | Sibling `studies/git25-wave279b-landing-1213.md` (2026-12-13): bracket-vs-point discipline, READY-sha resolve+tree+row scan, sweep-position pricing | 2026-12-13 | tool (0d) | E4, E6, E9, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers), `:473-476` (BURST brief-not-readable writer); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E6, E7 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form and `parse()`; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E11 form, parse trap |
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
- READY->LANDED is unpriced at the READY end this cycle (E4); the bracket [120, 515] s is a window, not a measurement. No pooled mean is quoted.
- Commit->done (120-180 s) and the freeze->squash window (335 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (09:41:00Z) and flip window (09:43-09:44Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the subject payload's branch-only stanza names the right row but carries no sha, so it cannot be checked against any builder head; absence of the builder ref proves only this clone's ref state at this freeze (E8, E11).
- The payload freeze (09:35:25Z) is a self-stated instant captured in the landed file's CHECK output; it is P-tier, not git-measured (E3).
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The sixteen-seat cohort is this brief's allocation; no per-seat commit/done table is reconstructed here (only this row's commit and the flip window are in-clone). Other rows landed in the 09:43-09:44Z wave carry no quoted flips in this clone and are not folded into wave statistics.
- The builder ref has been absent for five consecutive cycles on this seat (wave259, wave266, wave267, wave279, this row); filed->freeze 1245 s is bounded only by the payload freeze, never split.
- The fill19e allocation's missing SEEN/READY second reproduces the NIC-at-READY defect for all sixteen seats; lesson 1 is the only fix named, and it is not yet applied.
- The probe->refill leg grew 2.5x (160 s -> 394 s); whether this is queue growth or a single slow refill is not separable from one data point, and no trend is claimed beyond these two measurements.
- The exact flip second inside the 09:43-09:44Z window is NIC; commit->done is therefore a bound, not a point.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave281-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121309144044ff64 --oneline` (subject line: squash only); `git rev-parse 216b788:studies/git44-wave279-landing-1213.md` == HEAD blob; `git merge-base --is-ancestor 216b788 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_26121309144044ff64` (exit 128, builder NIC); `git cat-file -e 1fde472172fc753c9fa60f15b52526a883664468` (exit 0, blob resolves); row-id decode of `t_26121309144044ff64` (09:14:40Z) before the payload freeze 09:35:25Z (E3 validation); `ready_note.parse` of the payload stanza line (`studies/git44-wave279-landing-1213.md:189`); sweep commit list `git log --format='%H %ci' --since='2026-12-13T09:40:30Z' --until='2026-12-13T09:41:25Z'`

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T10:26:08Z at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave281-landing-1213.md
42
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git44-wave281-landing-1213.md
studies/git44-wave281-landing-1213.md: dated=32 oldest=2026-12-08 reference=2026-12-13
# exit 0
$ git log --all --grep=t_26121309144044ff64 --oneline
216b788 SL-GOAL study git44-wave279-landing-1213 [fill19c] (burst agent git44, row t_26121309144044ff64)
(1 line: the squash only, E7)
$ git rev-parse 216b788:studies/git44-wave279-landing-1213.md HEAD:studies/git44-wave279-landing-1213.md
1fde472172fc753c9fa60f15b52526a883664468
1fde472172fc753c9fa60f15b52526a883664468
$ git merge-base --is-ancestor 216b788 HEAD; echo exit=$?
exit=0
$ git rev-parse --verify origin/burst/t_26121309144044ff64; echo exit=$?
exit=128
$ git cat-file -e 1fde472172fc753c9fa60f15b52526a883664468; echo exit=$?
exit=0
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_26121309144044ff64'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_26121309144044ff64', 'text': 'READY: branch burst/t_26121309144044ff64'}
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 94.46s (0:01:34)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954345ddb68` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3). Subject landed sha `216b7886dbacc43a1f598f17f5738a8c0daf106f` (git-measured, ancestor of HEAD, blob-equal; builder commit NIC — ref absent in this clone for the fifth consecutive cycle). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git44-wave281-landing-1213.md (new — this file only)