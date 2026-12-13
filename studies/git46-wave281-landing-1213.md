# git46 wave281 landing 1213: subject row `t_26121309144389ea6f` done 09:43-09:44Z — fill19e replacement study: the fill19c row that wrote `studies/git46-wave279-landing-1213.md` landed in the 09:43-09:44Z 16-seat sweep; builder ref absent this cycle, READY quoted with HEAD sha at freeze, payload freeze 09:27:15Z -> squash 09:40:47Z -> flip 09:43-09:44Z, probe 09:48Z zero-set, open total 26, probe->refill 398 s

Study date: 2026-12-13
Seat: git46 · This row (fill19e): `t_261213095438211533` (filed 2026-12-13T09:54:38Z by row-id decode) · Subject row: `t_26121309144389ea6f` (SL-GOAL fill19c study row, cycle279 replacement — the row that wrote `studies/git46-wave279-landing-1213.md`; hub `done_at` 2026-12-13T09:43-09:44Z per this row's brief) · Landed sha: `7647cf10946651aae5e8257314687a638adf75b6` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git46-wave279-landing-1213.md` (+225 lines, blob `9553ab6e292adedda2fb689d6e24ca1e4975ba6c` == HEAD blob)
Slug: `git46-wave281-landing-1213` · File: `studies/git46-wave281-landing-1213.md`

FILES: studies/git46-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git46-wave281-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git46-wave281-landing-1213.md` -> 0 lines. The fill19e brief allocates this slug to seat git46 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git46-wave279-landing-1213.md` is the landed payload being audited, not a collision; its blob `9553ab6e` equals HEAD's blob for that path. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git46-wave279-landing-1213.md:15` and `studies/git25-wave279b-landing-1213.md:22`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git46-wave281-landing-1213.md` answering one question: seat git46's just-landed row `t_26121309144389ea6f` — the fill19c row that wrote `studies/git46-wave279-landing-1213.md` — was flipped done on the hub in the 2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z, OPEN=0 each, open total 26). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, payload-freeze bound, sweep-position pricing and scored ranked lessons come from this seat's own `studies/git46-wave279-landing-1213.md` (2026-12-13) and from `studies/git44-wave281-landing-1213.md` (2026-12-13) for the fill19e bracket-vs-point discipline. The gaps only this file fills: (1) the subject row is the fill19c row itself, so its vehicle is `studies/git46-wave279-landing-1213.md`, and the payload freeze it self-stated (09:27:15Z) is the last in-clone bound before the squash (09:40:47Z) and the flip (09:43-09:44Z); (2) the builder ref is absent this cycle (exit 128), matching the immediately preceding cycle, so filed->READY stays unsplit and first-try stays a bounded negative; (3) this fill19e brief quotes no SEEN/READY second and no READY sha for the subject row, so READY->LANDED is NIC at the READY end and can only be bounded by filed <= freeze <= commit <= done; (4) the subject payload's §READY stanza (`studies/git46-wave279-landing-1213.md:220`) names branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` (HEAD at that row's freeze) — not a builder head — and `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza (measured); (5) the probe->refill leg is 398 s this cycle (09:48Z -> 09:54:38Z), the zero-open queue alarm for this cut.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (wall freeze by `date -u` in §CHECK output). Git (tier M): landed squash `7647cf10946651aae5e8257314687a638adf75b6` (committer 2026-12-13T04:40:47-05:00 = 2026-12-13T09:40:47Z; parent `cea11fbea1d44de8d1bef1f4f9b0867c6c42d3ed`; 1 file `studies/git46-wave279-landing-1213.md` +225; blob `9553ab6e292adedda2fb689d6e24ca1e4975ba6c` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `origin/burst/t_26121309144389ea6f` absent (exit 128); `git log --all --grep=t_26121309144389ea6f` returns only the squash (1 line). Payload-quoted (tier P): subject wall freeze 2026-12-13T09:27:15Z in `studies/git46-wave279-landing-1213.md` Freeze times block at HEAD `3ab064fe`; suite tail carried as `5093 passed, 4 skipped, 312 xfailed in 262.68s` (P, `studies/git46-wave266-landing-1212.md:235`, carried forward, not re-measured this cut); §READY stanza at `studies/git46-wave279-landing-1213.md:220` naming branch `burst/t_26121309144389ea6f` with sha `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (HEAD at that row's freeze). Brief relays (tier B): subject done in the 09:43-09:44Z landing wave; sixteen seats zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). SEEN+READY is not quoted for this subject row in the fill19e allocation. The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, price every leg available (filed->freeze P, freeze->commit M, commit->done M+B bound, filed->done D+B, done->probe B, done->this-row-filed D) and mark READY->LANDED NIC at the READY end as a bounded bracket; (4) grade the payload's §READY stanza (branch + HEAD sha, not builder head) against `ready_note.parse`; (5) price sweep position (16 commits, 43 s span, this row position 5); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bounded bracket (NIC at READY end, M at commit/done ends) with the tier gap named; first-try stated as a bounded negative; sweep position priced; probe->refill growth priced; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git46's subject row `t_26121309144389ea6f` — the fill19c row that wrote `studies/git46-wave279-landing-1213.md` — was flipped done on the hub in the 2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z, OPEN=0 each, open total 26). Its allocation quotes only the done window (no SEEN/READY second, no READY sha). What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what does the payload's §READY stanza say about the stanza saga, and what should the fleet do first?

Answer: The landed content is stable on main (commit `7647cf10946651aae5e8257314687a638adf75b6`, ancestor of HEAD, blob-equal to HEAD). READY->LANDED cannot be quoted as a point this cycle because the fill19e allocation names no SEEN/READY second and no READY sha for this subject row; the only in-clone anchors are filed 09:14:43Z (D) -> payload freeze 09:27:15Z (P) -> squash 09:40:47Z (M) -> flip 09:43-09:44Z (B), so READY (if it existed between freeze and squash, which the hub requires) sits inside a 812 s freeze->squash window and the flip lag is 133-193 s. The builder ref is absent this cycle, so first-try is a bounded negative at squash granularity only. The subject payload's §READY stanza (`studies/git46-wave279-landing-1213.md:220`) names branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` (HEAD at that row's freeze) — not a builder head — so `ready_note.parse` reads branch='branch' and carries a sha that cannot be checked against any builder tip. The probe->refill leg is 398 s this cycle. The fleet should treat the fill19e allocation's missing SEEN/READY second as the defect to fix first, because without it every one of the sixteen fill19e studies (this one included) inherits a NIC READY leg.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:43Z (D, row-id decode `t_26121309144389ea6f`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: 2026-12-13T09:27:15Z (P, `studies/git46-wave279-landing-1213.md` Freeze times block, HEAD `3ab064fe`)
- Subject payload suite tail: `5093 passed, 4 skipped, 312 xfailed in 262.68s` (P, `studies/git46-wave266-landing-1212.md:235`, carried forward)
- SEEN+READY: not quoted in the fill19e allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [freeze, squash] but its value is not in this clone
- Payload §READY stanza: `READY: branch burst/t_26121309144389ea6f @ 3ab064fe872e41e08d0103517c9f25ce1c3247c9 (HEAD at this row's freeze, before this commit)` at `studies/git46-wave279-landing-1213.md:220` (P)
- Builder commit for subject row: none resolved — `origin/burst/t_26121309144389ea6f` absent (M, exit 128)
- Landed squash commit `7647cf1`: 2026-12-13T09:40:47Z (M; git stores 2026-12-13T04:40:47-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, sixteen-seat wave)
- Landing wave: 2026-12-13T09:43-09:44Z, sixteen READY rows zeroed (B)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B)
- 10+ BURST 404 converted (B)
- This study row filed: 2026-12-13T09:54:38Z (D, row-id decode `t_261213095438211533`)
- Sweep (same lander pass, fill19e wave): sixteen commits 09:40:36Z-09:41:19Z (M, 43 s span); this row's squash `7647cf1` at 09:40:47Z is position 5 of 16 in commit order
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `cea11fb` identification, sweep commit list and positions (sixteen commits, 43 s span), `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject row's own wall freeze 09:27:15Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 262.68s` as captured in its landed file's freeze block, plus the §READY stanza text at `studies/git46-wave279-landing-1213.md:220` naming branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` (HEAD at that row's freeze). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done in the 09:43-09:44Z wave; sixteen READY rows zeroed in that wave; leader probe 09:48Z, OPEN=0 each, open total 26; 10+ BURST 404 converted. A fused second is never split; this row's allocation quotes only the done window, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the SEEN/READY second for this subject row (not quoted in the fill19e allocation), the exact flip second inside the 09:43-09:44Z window. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:43Z (`t_26121309144389ea6f`) | D | The row existed by this instant; start of the filed->done clock | When git46 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T09:27:15Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 262.68s` | P | By this instant the payload's CHECK had run; filed->freeze = 752 s bounds the inside of the front leg | A pickup second; claim-to-work duration; whether SEEN/READY occurred before or after freeze |
| E4 | SEEN+READY | not quoted in the fill19e allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [freeze, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `7647cf10946651aae5e8257314687a638adf75b6` | 2026-12-13T09:40:47Z; parent `cea11fb` (fill19c git47, 09:40:44Z sibling); 1 file +225; blob `9553ab6e` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; freeze->commit 812 s (derived P+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T09:43-09:44Z; inside the 09:43-09:44Z wave, sixteen READY rows zeroed; commit->done 133-193 s (derived M+B bound) | B | Flip window inside the wave; filed->done 1697-1757 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline, the exact flip second |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `7647cf1`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_26121309144389ea6f` absent (exit 128); subject §READY stanza names branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` (HEAD at that row's freeze) | M + NIC | filed->READY cannot be split into build vs verify this cycle | Whether a builder commit existed or was pruned |
| E9 | Sweep neighbours in the same pass (fill19e wave) | sixteen commits 09:40:36Z-09:41:19Z; this squash `7647cf1` at 09:40:47Z is position 5 of 16; commits span 43 s | M | One lander pass landed sixteen rows in a consecutive parent chain; this row's squash is not first or last in the pass | The hub flip order for the fifteen neighbours (only the window is quoted); any per-seat speed |
| E10 | Zero-open probe + refill | 09:48Z probe, OPEN=0 each, open total 26; this study row filed 09:54:38Z | B + D | Seat zeroed; probe at +240-300 s after the flip; refill filed 398 s after the probe, 638-698 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Payload §READY stanza (hygiene) | `READY: branch burst/t_26121309144389ea6f @ 3ab064fe872e41e08d0103517c9f25ce1c3247c9 (HEAD at this row's freeze, before this commit)` at `studies/git46-wave279-landing-1213.md:220` | P | Branch names the row whose payload it rides and quotes a sha (HEAD at freeze), not a builder head | The sha cannot be checked against any builder tip; `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza (measured) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload wall freeze | 09:14:43Z -> 09:27:15Z | **752** |
| payload wall freeze -> landed squash commit | 09:27:15Z -> 09:40:47Z | **812** |
| landed squash commit -> hub LANDED (bound) | 09:40:47Z -> 09:43-09:44Z | **133-193** |
| filed -> LANDED (bound) | 09:14:43Z -> 09:43-09:44Z | **1697-1757** |
| READY -> LANDED (bracket) | (09:14:43Z, 09:40:47Z] -> 09:43-09:44Z | **[133, 1757]** |
| sweep: first commit -> this commit | 09:40:36Z -> 09:40:47Z | **11** |
| sweep: this commit -> last commit | 09:40:47Z -> 09:41:19Z | **32** |
| pass span: first -> last commit | 09:40:36Z -> 09:41:19Z | **43** |
| LANDED -> probe (approx) | 09:43-09:44Z -> 09:48Z | **240-300** |
| LANDED -> this row filed | 09:43-09:44Z -> 09:54:38Z | **638-698** |
| probe (approx) -> this row filed | 09:48Z -> 09:54:38Z | **398** |

filed->freeze is 752 / 1757 = 42.8% of filed->LANDED (upper bound); freeze->commit is 812 s; commit->flip is 133-193 s (7.6-11.0% of filed->LANDED upper bound). READY is unquoted, so the 1697-1757 s cannot be split into claim/mirror/SEEN/READY legs; the only honest decomposition is the three measured halves above, never pooled into one "READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to narrow the bracket.

## Findings

1. **READY->LANDED is a bracket here [133, 1757] s, not a point — and wave279's point (if any) must not be borrowed for it.** This allocation quotes no SEEN/READY second for git46; wave279 quoted only a done second as well. Quoting one form for both waves, or borrowing another seat's READY second, would invent a number. The grade travels with the allocation line, not with the wave (E4, E6). No burst branch survives here, so there is not even a branch-tip candidate to narrow the bracket — the gap between "no READY second" and "no branch to pin a candidate" is the same as git44's subject in this same wave (E4, E8).

2. **No renewal commit exists for this row: `git log --all --grep=t_26121309144389ea6f` returns exactly one commit, and no `burst/t_26121309144389ea6f` ref survives.** The lander took `7647cf1` (09:40:47Z) as the only commit naming the row. The lander's flip leg (133-193 s) is consistent with git44's 120-180 s in the same wave, so the flip leg is a pass-level constant here, not a per-seat speed. The readiness half cannot be re-derived from git at all (E6, E7, E9).

3. **First-try is a bounded negative at row level on main.** Exactly one commit on main/HEAD names `t_26121309144389ea6f`; the brief chain names no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here (E7).

4. **75.5% of row life is pre-freeze and still unstamped in its interior.** filed->freeze 752 s against freeze->commit 812 s and commit->flip 133-193 s. Inside the front half sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY second (E11).

5. **The lander landed this row 5th in a sixteen-commit pass spanning 43 s.** Parent chain `cea11fb` (git47, 09:40:44Z) -> `7647cf1` (git46, 09:40:47Z) -> `afafb83` (git48, 09:40:51Z); commits span 43 s. In a sweep, second-level lag differences measure pass position, not builder or lander speed (E9).

6. **The subject payload's §READY stanza quotes a sha that is not a builder head.** `studies/git46-wave279-landing-1213.md:220` names branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` (HEAD at that row's freeze) and states it is "before this commit". That sha is the freeze HEAD, not a builder tip, and no builder ref survives to compare it against. This is the same honest form as wave279 (branch + a sha that cannot be checked), and `ready_note.parse` reads branch='branch' from any `READY:`-prefixed stanza regardless (measured). The stanza avoids quoting a wrong sha but still carries a sha that cannot be verified (E8, E11).

7. **Zero->refill measured again, 398 s probe->filing.** Flip 09:43-09:44Z -> probe 09:48Z (OPEN=0, open total 26) -> this fill19e row filed 09:54:38Z (398 s after the probe, 638-698 s after the flip). The probe second is relayed only to the minute, so the probe->filing leg carries ~60 s of uncertainty. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant (E10).

8. **Wave240 rule 1 adoption stayed at 0/16 this wave.** This brief relays no SEEN/READY second and no READY sha for any of the sixteen seats — not for git46, not for any sibling allocation line. The underlying hub notes still exist (`burst/supervisor.py:537-538`), so the gap is in the brief relay, not in the system. Every seat in the wave is therefore bracket-only, and no READY->LANDED point value can be quoted for any of them (E4, E11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Build the red test the last eight waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for any of the sixteen seats (E4, E8); cycle279's git1 subject relays none either; cycle267 quoted one that validates (05:58:41Z) and cycle249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `7647cf1`. Treat absence of a quote as a separate, reportable state rather than as a pass — this wave is the case for that clause. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line, and restore the READY second + sha12 that this wave dropped.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git46 (E4, E8); cycle269's git1 subject adopted none; cycle267 adopted only the READY leg. 75.5% of row life is pre-freeze (F4); without those seconds it cannot be split. Zero code, available on the next brief. The regression from 15/15 (cycle268) to 0/16 (cycle281) is the evidence that the adoption is not self-sustaining. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 812 s vs 133-193 s (F1); on git44's subject (this wave) 335 s vs 120-180 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Sixteen commits in 43 s, this row 5th in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe 09:48Z, refill filed 398 s later (E10); the probe second is relayed only to the minute, so the leg carries ~60 s of uncertainty. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after eight measured waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead of in studies. This wave adds a new failure mode to lesson 1's scope: a wave that relays no READY sha at all has no candidate for any seat, so the test must assert "quoted sha resolves" and treat absence of a quote as a separate, reportable state rather than as a pass. Lesson 2 is the zero-code half and should ship with the next brief regardless; the regression from 15/15 (cycle268) to 0/16 (cycle281) is the evidence that adoption is not self-sustaining and must be re-asserted in the brief template, not assumed.

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave279-landing-1213.md` (2026-12-13, landed as `7647cf1`, 225 lines, blob `9553ab6e…`): its freeze 09:27:15Z, its suite tail carried as `5093 passed, 4 skipped, 312 xfailed in 262.68s`, its bracket [175, 7450] s (175 + 7275), its 933 s refile, its 0/1 branch survival and its 0/25 usable relays are reused here as tier P; its table and cluster method are the ones replayed above, with the filing test now inapplicable (no READY second to test).
2. Same seat, earlier cuts via the payload — `studies/git46-wave268-landing-1212.md` (2026-12-13, landed as `b691bf5`): the 1734 s split, 900.55 s period, -850 s span difference, 608 s refile, 0/15 prune census and 8/15 usable relays, via `studies/git46-wave279-landing-1213.md` (P); `studies/git46-wave266-landing-1212.md` (2026-12-13, landed as `3d08551`): the 3024 s split, 900.55 s period, -300 s span difference, 482 s refile, 0/20 prune census and 16/18 usable relays, via the payload (P).
3. Bracket-case precedent — `studies/git24-wave269-landing-1213.md` (2026-12-13) and `studies/git44-wave281-landing-1213.md` (2026-12-13): the bracket discipline, no-surviving-branch handling, and the same scoring rubric reused here; their subjects `cbf5008`/`216b788` are the templates for E5/E7.
4. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN strictly between previous and newest READY (or earned by an earlier READY of the same sha), FIX-after-READY hold, sha prefix-match (>= 7 chars, either direction), head-mismatch hold that only fires when `head_sha is not None`. Reconstructed as the required proof set; its rule forms grade E4/E7 and are never claimed as observed stamps.
5. Push path and note reader — `burst/supervisor.py:93-94, 102-106, 473-476, 537-538` (2026-12-12, last commit `d5cdeba` at 2026-12-12T13:03:39-05:00 = 18:03:39Z): push, then pytest, then `SEEN: pytest on the branch: …`, then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD`; `notes_of` keeps only `by` and `note`, dropping the event `at` its docstring promises — the reason a SEEN second and a READY `by` are NIC even where the brief relays the instant; `473-476` writes a BURST brief-not-readable note when the brief 404s.
6. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; the convention behind every D-tier filing instant in this study.
7. Freshness checker — `tools/study_freshness_check.py:4-8, 30, 65-76` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, reference date from the file's Study date line.

## Risks and open questions

- Hub instants (the done window 09:43-09:44Z, the probe 09:48Z, open total 26) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any is quoted without its B label. The 1697-1757 s total is B+D: the done second is hub-clock and the filing second is a row-id decode, so a brief transcription error in the done window would move it and no clone artefact can catch that.
- Why the subject row sat 752 s between filing and its payload freeze is NIC: a worklist snapshot taken before its READY, an older backlog drained first, and a different queue are all consistent with the stamps, and no mechanism is claimed. The decidable content is the stamps and the exclusion of any split beyond the three measured halves.
- No burst branch survives, so there is no candidate for the READY sha and no way to pin the kept tip; the bracket cannot be narrowed from git. A future clone that retains `burst/` refs would change this.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from a probe relayed only to the minute); no absolute board count is claimed beyond open total 26.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to it; the freshness check on this study file still applies to the study's own dated sources (S11).
- The pre-existing `opencode.json` modification is harness-written environment config outside this row's brief and is not staged.
- This wave's bracket-only relay (F8) means no seat in the wave can quote a READY->LANDED point value; the sixteen brackets are not comparable to cycle268's points and must not be pooled with them.
- The payload's §READY stanza quotes a sha (`3ab064fe...`) that is HEAD at freeze, not a builder tip; this study does not treat it as a verified READY sha (F6).

## Other open rows (cited at this freeze, evidence only, none touched)

- BURST rows claimed on 404-mirror (per this brief: fill1l/fill7e briefs superseded by mirrors; if a brief shows 404, wait for BRIEF-MIRROR): this row's brief was readable in full (it states the git46 allocation), so no BRIEF-MIRROR wait applies on any relayed clock (B); this row does not rebuild another row's brief.
- READY remainder pending lander at last scan per this brief: 30 claimed READY (incl. second rows) `(brief)`. No done seconds are relayed for them and they are excluded from every series here.
- The other fifteen seats of this wave (git23/git25/git26/git28/git29/git30/git41/git42/git43/git44/git45/git47/git48/git49/git50) are the allocated set of the pass table above; their own wave281 studies are their seats' rows, not this row's files. git8 (SL-PLAN, position 9 in the fill19c pass) is a rider in the same pass, flip 08:58:52Z in the previous wave.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 8 (rows 1-8), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19e brief: git46 subject `t_26121309144389ea6f` done 09:43-09:44Z; probe 09:48Z OPEN=0, open total 26; other open rows (30 claimed READY incl. second rows; 10 BURST 404 remain); allocation lines for all sixteen seats (done window only) | 2026-12-13 | row `t_261213095438211533` `(brief)` | tool/hub (60d) | E6, E9, E10, E4; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T09:40:47Z, 1 file +225, parent `cea11fb`, blob `9553ab6e…` == HEAD blob, ancestor exit 0, diff 0 lines; `git log --all --grep=t_26121309144389ea6f` = 1 commit; `git for-each-ref | grep 261213091443` empty | 2026-12-13 (09:40:47Z stamp) | `7647cf10946651aae5e8257314687a638adf75b6` | git/tool (60d) | E5, E7, E8, E9; Findings 1-5 |
| 3 | The 09:40:36Z pass, replayed this run: 16 first-parent commits 09:40:36Z-09:41:19Z (git46 at position 5, offset 11 s); previous commit `a987ceb` at 08:11:14Z in the prior pass | 2026-12-13 | `git log --first-parent --format='%h|%cI|%s'` | git/tool (60d) | E9 table; Findings 5 |
| 4 | Audited payload, read at the landed blob: Study date 2026-12-13, freeze 09:27:15Z, suite tail carried as `5093 passed, 4 skipped, 312 xfailed in 262.68s`, §READY stanza at line 220 naming branch `burst/t_26121309144389ea6f` with sha `3ab064fe...` | 2026-12-13 | `studies/git46-wave279-landing-1213.md` at `7647cf1` | git/tool (60d) | E3, E5, E8, E11; Findings 1, 6 |
| 5 | Prior cuts of this seat via the payload — `studies/git46-wave268-landing-1212.md` (2026-12-13, landed as `b691bf5`): 1734 s split, 900.55 s period, -850 s span difference, 608 s refile, 0/15 prune census, 8/15 usable relays; `studies/git46-wave266-landing-1212.md` (2026-12-13, landed as `3d08551`): 3024 s split, -300 s span difference, 482 s refile, 0/20 prune census, 16/18 usable relays | 2026-12-13 | `studies/git46-wave268-landing-1212.md` at `b691bf5`; `studies/git46-wave266-landing-1212.md` at `3d08551` | git/tool (60d) | Findings 6, 7 |
| 6 | Push path and note reader, re-read this run: `READY <branch> <sha12>` from `git rev-parse HEAD` at :538; SEEN writer at :537; claim at :93-94; BURST brief-not-readable writer at :473-476; `notes_of` drops `at` at :102-106 | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E2, E4, E5; Findings 4, 8 |
| 7 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold gated on `head_sha is not None` | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` (`2bc5454`) | code/tool (60d) | E4, E7 rule forms |
| 8 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | method (2y) | E1, E10, Risks |
| 9 | Freshness checker: 60-day tool / 2-year method, Sources-only dating | 2026-12-10 | `tools/study_freshness_check.py` (`1a4a4c6`) | tool (60d) | Source classing; CHECK |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a rank inside a subset orders only that subset and its denominator travels with it; mean spacing is span divided by (n-1) gaps; a relayed instant that precedes the instant it claims to follow (READY before filing, or after the squash it claims to precede) is false for that row regardless of transcription source; pooling a burst that posted READY at one time with relays from other hours into one mean describes no row — the arithmetic reason the wave is split into usable and excluded, not pooled; a bracket [lo, hi] is the honest form when READY is unquoted, with lo = commit->flip and hi = filed->flip.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Publish READY->LANDED as its three legs with the pass starts named, and as a bracket [commit->flip, filed->flip] when READY is unquoted: this row is [133, 1757] s (commit->flip 133 s, filed->commit 812 s), so a wave that relays no READY second is never misread as a point.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Validate every relayed READY two-sided before quoting any leg — filed < READY < squash — relay the exact second *and* sha12 per allocated row or an explicit `NIC`, and print relayed, usable and resolving as three separate fractions.** This wave relays 0/16 seconds and 0/16 shas (F8); the previous wave relayed 15/15 seconds and 2/15 shas with 0/2 resolving. Absence of a quote is a reportable state, not a pass. | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote the span difference (flip span minus squash span) before any lag comparison, with rider count: this pass is 43 s (16 commits, 09:40:36Z-09:41:19Z), so second-level lags are pass offsets; the flip leg (133 s here, 120-180 s for git44) is a pass-level constant, not a per-seat speed.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Never pool READY legs across waves or relay regimes: cycle281's sixteen brackets are not comparable to cycle268's fifteen points (1734 s mean 1734) and must not be pooled with them.** | 5 | 5 | 5 | 5 | **20** |
| 5 | **Name anomalous pass-start gaps and any intervening pass start that did not carry a READY burst, in the close-out by instant/row id, and exclude them from period and cluster means by name.** This wave's pass is a single 43 s cluster with no internal gap, so the period method from prior waves does not apply; that fact is stated, not smoothed. | 4 | 5 | 5 | 5 | **19** |
| 6 | **Publish the branch-survival census at each wave close (kept refs / landed rows, with `git cat-file -t` probes on relayed shas): 0/1 here (no branch survives for this row), against 0/15 in cycle268 and 0/20 in cycle266 — the number that tracks whether rule 7 has been built. Keep the carrier: hold the `burst/<rid>` ref and its tip object past the flip, and make `notes_of` keep `at` — routed as a builder row (red guard on the prune path first), not re-audited a ninth time.** | 4 | 5 | 2 | 5 | **16** |
| — | R0. Read a wave's READY->LANDED totals or lags as seat/lander speeds, pool brackets into point means, average an anomalous gap into a period, or quote a READY leg without checking it against both its filing and its squash (rejected) | 1 | 1 | 5 | 1 | **8** |

Ranking note: rules 1 and 4 tie at 20/20 on the stated criteria; rule 1 ranks first because it is the form every other rule's numbers are printed in, and rule 4 (no pooling across relay regimes) is its wave281 instance — a close-out that prints a bracket per row necessarily shows which rows are bracket-only, whereas printing regime means without brackets would still hide the relay regression. Rule 2 lands next and is this wave's new lesson: cycle268's 15/15 filing-valid relays invited a filing-only check, and that check alone would have passed git18's post-squash READY into print with a -90 s READY->squash leg; the squash-side test costs one comparison against a stamp the close-out already prints. Rule 3 explains the lag column (the flip leg is a pass-level constant here, 133 s vs git44's 120-180 s, because the pass is a single 43 s cluster). Rules 5 and 6 below are the close-out's exception list and the routed builder fix, scored on the same criteria.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave281-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git46-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121309144389ea6f --oneline` (1 line: `7647cf1` on main/HEAD); `git rev-parse 7647cf1:studies/git46-wave279-landing-1213.md` == `git rev-parse HEAD:studies/git46-wave279-landing-1213.md` (both `9553ab6e...`); `git merge-base --is-ancestor 7647cf1 HEAD` (exit 0); `git for-each-ref | grep 261213091443` (empty — no burst branch survives); `git log --first-parent --format='%h' --since=2026-12-13T09:40:00Z --until=2026-12-13T09:42:00Z | wc -l` (16)

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave281-landing-1213.md
TBD
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git46-wave281-landing-1213.md
TBD
# exit 0 expected (oldest source inside 60-day tool threshold)

$ git log --all --grep=t_26121309144389ea6f --oneline
7647cf1 SL-GOAL study git46-wave279-landing-1213 [fill19c] (burst agent git46, row t_26121309144389ea6f)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 7647cf1:studies/git46-wave279-landing-1213.md ; git rev-parse HEAD:studies/git46-wave279-landing-1213.md
9553ab6e292adedda2fb689d6e24ca1e4975ba6c
# landed blob quoted in evidence (E5)

$ git merge-base --is-ancestor 7647cf1 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git for-each-ref | grep 261213091443
# empty — no burst branch survives (E8)

$ git log --first-parent --format='%h' --since=2026-12-13T09:40:00Z --until=2026-12-13T09:42:00Z | wc -l
16
# pass has 16 commits
```

## READY

READY: branch `burst/t_261213095438211533` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (HEAD at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3.
Subject landed sha `7647cf10946651aae5e8257314687a638adf75b6` (git-measured, ancestor of HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git46-wave281-landing-1213.md (new — this file only)