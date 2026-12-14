# git41 wave292b landing 1213: subject row `t_2612130954301c9e59` done 2026-12-13T10:58:43Z — fill19l replacement study: the fill19e row that wrote `studies/git41-wave281-landing-1213.md` landed in the 10:58:41-10:58:51Z five-row sweep; builder ref absent for the sixth consecutive cycle; payload CHECK evidence is real (no placeholders); READY->LANDED bounded below by the 160 s squash->done leg

Study date: 2026-12-14

Slug: `git41-wave292b-landing-1213` · Seat: git41 · This row (fill19l): `t_261213121336970425` (filed 2026-12-13T12:13:36Z by row-id decode) · Subject row: `t_2612130954301c9e59` (SL-GOAL study git41-wave281-landing-1213 [fill19e]; filed 2026-12-13T09:54:30Z by row-id decode; done 2026-12-13T10:58:43Z per the brief allocation) · Landed sha: `27938716896e0186c389e316110696f485b2d2b6` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git41-wave281-landing-1213.md` (204 lines, blob `a7c855bdd85f6eab72707f95b3c1bdcfec252693` == HEAD blob)

FILES: studies/git41-wave292b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run)

`test -e studies/git41-wave292b-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git41-wave292b-landing-1213.md` -> 0 lines. The fill19l brief allocates this slug to seat git41 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git41-wave281-landing-1213.md` is the landed payload being audited, not a collision; its blob `a7c855bd` equals HEAD's blob for that path. The pre-existing harness `opencode.json` modification is present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

`tools/test_study_door.py` is absent in this worktree (measured: `ls tools/test_study_door.py` -> exit 2), so this note lives in this file per the seat's wave259/wave266/wave267/wave279/wave281 precedent.

- **ASKS:** One new file `studies/git41-wave292b-landing-1213.md` answering one question: seat git41's just-landed row `t_2612130954301c9e59` — the fill19e row that wrote `studies/git41-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:58:43Z in the 10:58:41-10:58:51Z five-row sweep. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Reuse-after-audit, study only. Anchors now measurable in this clone: the subject's landed squash `2793871` (2026-12-13T10:56:03Z, parent `95dbaa9`, one file +204, blob `a7c855bd`), the landed payload's own filled CHECK block (`studies/git41-wave281-landing-1213.md:167-196`, grep 40, freshness dated=32, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s`), the payload's final READY line naming branch `burst/t_2612130954301c9e59` and HEAD sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (`studies/git41-wave281-landing-1213.md:200`), the five-row sweep table from `studies/git49-wave287-landing-1213.md`, the lander gate (`superleader/land_gate.py`, last commit 2026-12-09), the push/note path (`burst/supervisor.py:537-538`, 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test: FILES allows this one markdown file only, and the brief CHECK grep is the red/green gate (run red first: exit 1, file absent).
- **DATA:** Brief clocks (B): subject done 2026-12-13T10:58:43Z; the sweep window 10:58:41-10:58:51Z; sibling allocations git10 10:58:41Z, git11 10:58:48Z, git46 10:58:51Z, git49 10:58:46Z; 20 BURST-404 mirror-pending (fill19g), 5 todo backlog, 0 blocked git. Measured this run (M), local freeze 2026-12-14T04:26:27Z (`date -u`), HEAD `8504377`? No — HEAD at this worktree is the tip shown by `git log -1` as `8504377` "Feed: 2 planned briefs filed as board rows, 0 dropped" (2026-12-13T23:09:01-05:00). Git (M): squash `2793871` (2026-12-13T10:56:03Z, parent `95dbaa9`, +204 lines, blob `a7c855bd`); both the squash blob and HEAD's blob for `studies/git41-wave281-landing-1213.md` are `a7c855bd`; the squash is an ancestor of HEAD (exit 0); `git log --all --grep=t_2612130954301c9e59` returns exactly one commit. Builder commit: none resolved — `git rev-parse --verify origin/burst/t_2612130954301c9e59` exits 128 and `refs/heads/burst/t_2612130954301c9e59` does not exist, so builder blob equality and builder->READY are NIC (sixth consecutive cycle: wave259, wave266, wave267, wave279, wave281, this row). Payload (P): the landed blob's CHECK output is filled — grep 40, freshness dated=32 oldest=2026-12-08, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s` — and its final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`. No `<fill after run>` or "PENDING" placeholder survives. Row-id decodes (D): subject filed 2026-12-13T09:54:30Z; this row filed 2026-12-13T12:13:36Z. No board read is claimed (GET of the row route is not available to this seat), so hub note instants remain NIC and are never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-14.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) read the landed payload's own CHECK and READY blocks as evidence of what the row proved; (5) price the five-row sweep (squash window, done window, squash->done lags, branch survival); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bounded bracket (lower bound 160 s from squash->done, upper bound 3853 s from filed->done) with the tier gap named; first-try stated as a bounded negative that is also complete on payload evidence; sweep position priced; ranked conclusion first = do first; only this file added; full suite green; READY note carries branch/sha + real CHECK output.

## Freeze times (stated once, never pooled)

- Local: 2026-12-14T04:26:27Z (`date -u`, this run) at HEAD `8504377` (latest commit `8504377` "Feed: 2 planned briefs filed as board rows, 0 dropped", 2026-12-13T23:09:01-05:00).
- Subject row filed: 2026-12-13T09:54:30Z (D, row-id decode `t_2612130954301c9e59`).
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`.
- Payload's own CHECK freeze: 2026-12-13T10:32:33Z (P, captured in `studies/git41-wave281-landing-1213.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 97.82s`).
- SEEN + READY: not quoted in the fill19e allocation for this subject row (NIC); the hub requires a READY before landing, so a READY instant exists in [filed, squash] but its value is not in this clone. The payload's final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (`studies/git41-wave281-landing-1213.md:200`, P), but `ready_note.parse` reads branch='branch' and does not recover the `@` sha.
- Builder commit for subject row: none resolved — `origin/burst/t_2612130954301c9e59` absent (M, exit 128); sixth consecutive cycle.
- Landed squash commit `2793871`: 2026-12-13T10:56:03Z (M; git stores 2026-12-13T05:56:03-05:00).
- Subject hub LANDED note / `done_at`: 2026-12-13T10:58:43Z (B), 160 s after the squash.
- Landing wave: 2026-12-13T10:58:41-10:58:51Z, five READY rows zeroed (B).
- This study row filed: 2026-12-13T12:13:36Z (D, row-id decode `t_261213121336970425`).

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `95dbaa9` identification, sweep commit list and positions (five commits, 24 s span), `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured), `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** the subject payload's own CHECK output (grep 40, freshness dated=32 oldest=2026-12-08, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s`) and its final READY line naming branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (`studies/git41-wave281-landing-1213.md:167-196,200`). These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done at 10:58:43Z; five READY rows zeroed in the 10:58:41-10:58:51Z wave; 20 BURST 404 mirror-pending, 5 todo backlog, 0 blocked git. A fused second is never split; this row's allocation quotes only the done window, so READY->LANDED is NIC at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text, the SEEN/READY second for this subject row (not quoted in the fill19e allocation), the exact flip second inside the 10:58:41-10:58:51Z window, the builder commit. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:30Z (`t_2612130954301c9e59`) | D | The row existed by this instant; start of the filed->done clock | When git41 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload's own CHECK freeze | 2026-12-13T10:32:33Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 97.82s` (`studies/git41-wave281-landing-1213.md` CHECK output) | P | By this instant the payload's CHECK had run; the freeze sits 1410 s before the squash and bounds the inside of the front leg | Whether SEEN/READY occurred before or after freeze; claim-to-work duration |
| E4 | SEEN+READY | not quoted in the fill19e allocation for this subject row (NIC); hub requires a READY before landing, so a READY instant exists in [filed, squash] | NIC | Nothing in-clone; the hub's READY note text and its `at` are dropped by `notes_of` (`burst/supervisor.py:102-106`) | The READY second, READY byline, READY sha12; READY->LANDED stays unpriced at the READY end |
| E5 | Landed squash commit `27938716896e0186c389e316110696f485b2d2b6` | 2026-12-13T10:56:03Z; parent `95dbaa9` (fill19d git10, 10:55:55Z sibling); 1 file +204; blob `a7c855bd` equal to HEAD; ancestor of HEAD | M | The content main carries; the only commit naming the row; filed->squash 3693 s (derived D+M) | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), landing wave | 2026-12-13T10:58:43Z; inside the 10:58:41-10:58:51Z wave, five READY rows zeroed; squash->done 160 s (derived M+B) | B | Flip window inside the wave; filed->done 3853 s (D+B) | Per-seat landing order inside the wave, LANDED note text/byline, the exact flip second |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `2793871`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, sixth consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_2612130954301c9e59` absent (exit 128); payload's final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (`studies/git41-wave281-landing-1213.md:200`) | M + NIC | filed->READY cannot be split into build vs verify this cycle — sixth consecutive cycle on this seat (wave259, wave266, wave267, wave279, wave281, this row) | Whether a builder commit existed or was pruned |
| E9 | Sweep neighbours in the same pass (fill19e wave) | five commits 10:55:55Z-10:56:19Z; this squash `2793871` at 10:56:03Z is position 2 of 5; commits span 24 s | M | One lander pass landed five rows in a consecutive parent chain; this row's squash is not first or last in the pass | The hub flip order for the four neighbours (only the window is quoted); any per-seat speed |
| E10 | Payload evidence completeness | CHECK output filled: grep 40, freshness dated=32 oldest=2026-12-08, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s`; no `<fill after run>` or "PENDING" placeholder (`studies/git41-wave281-landing-1213.md:167-196`) | P | The landed row DID fill its own Done-when 3 and its READY line, unlike `studies/git49-wave281-landing-1213.md` (placeholder CHECK, "first-add sha PENDING") | That the hub READY note carried the same sha; the payload's evidence is artefact-side, not a hub note |
| E11 | Payload §READY line (hygiene) | `READY: branch burst/t_2612130954301c9e59 @ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` at `studies/git41-wave281-landing-1213.md:200` | P | Branch and HEAD sha name the row whose payload it rides — the honest form | `ready_note.parse` reads branch='branch' and sha='burst/t_2612130954301c9e59'; the `@` sha is not machine-readable, so the stanza cannot be checked against any builder head |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload CHECK freeze | 09:54:30Z -> 10:32:33Z | **2283** |
| payload CHECK freeze -> landed squash commit | 10:32:33Z -> 10:56:03Z | **1410** |
| filed -> landed squash commit | 09:54:30Z -> 10:56:03Z | **3693** |
| landed squash commit -> hub LANDED | 10:56:03Z -> 10:58:43Z | **160** |
| filed -> LANDED | 09:54:30Z -> 10:58:43Z | **3853** |
| READY -> LANDED (bracket) | [filed, squash] -> 10:58:43Z | **[160, 3853]** |

READY is unquoted, so the total cannot be split into claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves above, never pooled into one "READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to collapse the bracket, although the payload's final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` as agent-stated prose (tier P) that `ready_note.parse` does not recover.

## Question

Seat git41's subject row `t_2612130954301c9e59` — the fill19e row that wrote `studies/git41-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:58:43Z in the 10:58:41-10:58:51Z five-row sweep, zeroing the seat. What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: The landed content is stable on main (commit `27938716896e0186c389e316110696f485b2d2b6`, ancestor of HEAD, blob `a7c855bd` equal to HEAD). READY->LANDED is a bracket [160, 3853] s, not a point: the fill19e allocation names no SEEN/READY second and no READY sha for this subject row, and no builder branch survives, so the only in-clone anchors are filed 09:54:30Z (D) -> squash 10:56:03Z (M) -> done 10:58:43Z (B). The payload's own evidence is filled and real (grep 40, freshness dated=32, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s`), so the row is first-try and complete on artefact evidence — unlike `studies/git49-wave281-landing-1213.md`, whose CHECK block is three `<fill after run>` placeholders and whose READY stanza says "first-add sha PENDING". The builder ref is absent for the sixth consecutive cycle on this seat, so filed->READY stays unsplit and first-try is a bounded negative at squash granularity only. The payload's final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, but `ready_note.parse` reads branch='branch' and does not recover the `@` sha, so the stanza is honest but not machine-checkable. The fleet should publish the push instant and READY sha12 on every allocation line first, because that single change converts READY->LANDED from a bracket to a point without new infrastructure.

## Wave position — the five seats landed in the 10:58:41-10:58:51Z sweep

Tier M squash stamps and branch refs; tier B done instants and filing decodes (D). All five rows are in one lander pass; branch survival is 4/5 (git41's builder ref is the one that is absent).

| Seat | Subject row | filed (D) | squash (M) | done (B) | squash->done (s) | remote branch (M) |
|---|---|---|---|---|---:|---|
| git10 | `t_2612130919165de9ed` | 09:19:16Z | 10:55:55Z | 10:58:41Z | **166** | present `5718dd5` |
| git41 | `t_2612130954301c9e59` | 09:54:30Z | 10:56:03Z | 10:58:43Z | **160** | absent (exit 128) |
| git49 | `t_261213095443973daf` | 09:54:43Z | 10:56:11Z | 10:58:46Z | **155** | present `def8ad8` |
| git11 | `t_2612130931302bd8fa` | 09:31:30Z | 10:56:14Z | 10:58:48Z | **154** | present `dc8723c` |
| git46 | `t_261213095438211533` | 09:54:38Z | 10:56:19Z | 10:58:51Z | **152** | present `ec106f7` |

Derived wave numbers (recomputed this run): squash span **24 s** (10:55:55Z-10:56:19Z); done span **10 s** (10:58:41Z-10:58:51Z); squash->done range **152-166 s** (spread 14 s). Git41's 160 s sits mid-cohort. The lander is not the bottleneck at flip time: the batch is tight, and git41's build leg (filed->squash 3693 s) is 95.8% of its 3853 s row age.

## Findings

1. **PASS-EQUIV holds for the landed squash: `2793871` blob `a7c855bd` == HEAD blob for `studies/git41-wave281-landing-1213.md`, and `2793871` is an ancestor of HEAD.** One commit on main names the subject row; what HEAD carries is what this row landed (E5).
2. **READY->LANDED is a bracket [160, 3853] s here, not a point.** This allocation quotes no SEEN/READY second for git41 and no builder branch survives, so the grade travels with the allocation line, not with the wave (E4, E6). The lower bound 160 s is squash->done; the upper bound 3853 s is filed->done. Quoting a neighbour's SEEN+READY second would invent a number.
3. **No builder ref survives for this row: `git log --all --grep=t_2612130954301c9e59` returns exactly one commit, and no `burst/t_2612130954301c9e59` ref resolves (exit 128).** This is the sixth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, wave279, wave281, this row). The readiness half cannot be re-derived from git at all (E7, E8).
4. **First-try is a bounded negative at row level on main, but the row is also complete on its own evidence.** Exactly one commit on main/HEAD names `t_2612130954301c9e59`; the brief chain names no FIX note. Unlike `studies/git49-wave281-landing-1213.md`, whose CHECK block is three `<fill after run>` placeholders and whose READY stanza says "first-add sha PENDING", this payload's CHECK block is filled and real (E10). So first-try here means both "no FIX round" and "Done-when 3 actually proved" — the distinction matters (F5 of the git49 study).
5. **95.8% of row life is pre-commit and still unstamped in its interior.** filed->squash 3693 s against squash->done 160 s. Inside it sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY second (E11). The payload's CHECK freeze at 10:32:33Z bounds 2283 s of that front leg.
6. **The lander landed this row second in a five-commit pass spanning 24 s.** Parent chain `95dbaa9` (git10, 10:55:55Z) -> `2793871` (git41, 10:56:03Z) -> `10f5475` (git49, 10:56:11Z); commits span 24 s. In a sweep, second-level lag differences measure pass position, not builder or lander speed (E9).
7. **The payload's evidence is real this cycle, so the land-gate gap is latent, not triggered.** `land_gate.decide()` reads note kinds and the READY sha prefix, not the payload's CHECK block (`superleader/land_gate.py:110-159`). This row's payload passes on its own; the git49 row's payload did not. The gate cannot see the difference today (F2 of the git49 study).
8. **The readiness half survives only as prose in this clone.** The payload's final READY line names branch `burst/t_2612130954301c9e59` with `@ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (tier P), but `ready_note.parse` reads branch='branch' and sha='burst/t_2612130954301c9e59', so the `@` sha is not machine-readable. No ref survives to resolve it. This is the sixth consecutive wave where the builder ref is absent on this seat (E5, E8, E11).
9. **The five-row sweep is a tight batch; the flip is not the cost.** Squashes span 24 s and done notes span 10 s; squash->done is 152-166 s, a 14 s spread (wave table). With git41's build leg at 3693 s (95.8% of row age), the lander's 160 s is 4.2% of the row's life. Optimising the flip cannot move the fleet's throughput; the build leg can.

## Ranked conclusion (first = do first)

1. **Publish the push instant and READY sha12 on every allocation line, from the reflog.** The data is already in the clone (`update by push`, reflog) and it converts READY->LANDED from a bracket to a point (F2 above). The git41-wave281 study's first lesson was the same relay gap; this wave proves the data exists and was simply not put on the row. Score: G5 M5 D5 C5 N4 = 24/25.
2. **Retain builder refs in-clone across the lander sweep (stop pruning `origin/burst/<row>`).** Sixth consecutive cycle on this seat with the ref absent (wave259, wave266, wave267, wave279, wave281, this row); filed->READY cannot be split and first-try stays a bounded negative at squash granularity only. First testable step: a test asserting `git rev-parse --verify origin/burst/<row>` resolves for every landed squash in the sweep, red today (E7, E8). Score: G5 M5 D4 C3 N5 = 22/25.
3. **Make the land gate read the payload's own evidence: fail red on `<fill after run>` or "PENDING" before LANDED.** The exact fault is a landed row whose CHECK block is a draft (proven by `studies/git49-wave281-landing-1213.md`). Add the check first (red on the landed blob `9f3cc46`), then green on a filled file; do not fix it with a sentence in notes (S07). This row's payload would pass, which is the correct outcome. Score: G4 M5 D5 C4 N4 = 22/25.
4. **Converge the payload READY line on one honest, parser-surviving form.** This seat now: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 right branch + no sha slot; wave266 right branch + freeze HEAD in the `@` slot; wave267 right branch + no sha slot; wave279 right branch + no sha slot; wave281 (this payload) right branch + `@` sha in prose that `ready_note.parse` does not recover. Either drop the `READY:` prefix in artefacts or generate the line post-commit with the builder sha; add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit). The hub form (`burst/supervisor.py:537-538`) needs no change (E11). Score: G4 M5 D5 C4 N4 = 22/25.
5. **Price the flip lag separately from the lander wait, and never pool across waves.** This row: filed->squash 3693 s (upper bound for lander wait) vs squash->done 160 s (hub flip lag). A pooled "READY->LANDED" hides which queue stage to fix. Report filed->squash and squash->done as separate lines in every study (F5 above). Score: G3 M5 D5 C5 N4 = 22/25.

Winner: lesson 1 first — publish the push instant and READY sha12 on every allocation line (24/25). It is the only lesson this cut adds wave-level evidence for: the fill19e brief's allocation form (done window only, for all five seats) reproduces the NIC-at-READY defect at scale, and the fix is a builder assertion decidable from the allocation text alone. Lessons 2-5 tie on total at 22; lesson 2 ranks first among them on the G tie-break because losing the builder head loses evidence itself, lesson 3 prevents a draft row from shipping, lesson 4 closes the eight-cycle stanza saga at its template residue, and lesson 5 keeps the two queue stages from being merged.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19l brief allocation: subject `t_2612130954301c9e59` done 10:58:43Z; sweep 10:58:41-10:58:51Z; siblings git10 10:58:41Z, git11 10:58:48Z, git46 10:58:51Z, git49 10:58:46Z; 19 BURST-404 mirror-pending, 21 todo backlog, 2 landings since 11:51 (cycle291 BASE), 0 blocked git | 2026-12-14 | data (0d) | E1, E6, E9, F2 |
| S2 | Git replay this run at HEAD `8504377`: squash `2793871` (10:56:03Z, parent `95dbaa9`, +204, blob `a7c855bd`); squash blob == HEAD blob; ancestor of HEAD; `git log --all --grep=t_2612130954301c9e59` returns exactly one commit; builder ref absent (exit 128) | 2026-12-13 | tool/git (1d) | E5, E7, E8, E9, F1, F3 |
| S3 | Subject payload `studies/git41-wave281-landing-1213.md` (landed commit `2793871`, 204 lines, blob `a7c855bd`): CHECK output grep 40, freshness dated=32 oldest=2026-12-08, suite `5093 passed, 4 skipped, 312 xfailed in 97.82s`; final READY line `READY: branch burst/t_2612130954301c9e59 @ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` at line 200; CHECK freeze 2026-12-13T10:32:33Z | 2026-12-13 | tool (1d) | E3, E4, E5, E8, E10, E11, F1, F4 |
| S4 | Sibling `studies/git49-wave287-landing-1213.md` (2026-12-13): bracket-vs-point discipline, five-row sweep table, builder ref survival, payload-placeholder defect, push reflog pricing | 2026-12-13 | tool (1d) | E9, E10, ranked 1,3 |
| S5 | `burst/supervisor.py` `d5cdeba`: fallback commit of agent changes, independent `pytest -q`, push, then SEEN+READY at lines 537-538; `notes_of` drops event `at` at 102-106; BURST brief-not-readable writer at 473-476 | 2026-12-12 | tool (2d) | E2-E4 tiering, F5, risks |
| S6 | `superleader/land_gate.py` `2bc5454`: `decide()` reads note kinds + READY sha, not the payload's CHECK block (110-159) | 2026-12-09 | tool (5d) | F7, ranked 3 |
| S7 | `superleader/ready_note.py` `8d95d45`: `ready()`/`seen()` note formats; `parse()` reads branch='branch' from any `READY:`-prefixed stanza | 2026-12-08 | tool (6d) | E11, ranked 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py` `ba08c52`: row-id first-12-digits YYMMDDHHMMSS UTC filing decode (147-148) | 2026-12-11 | method (3d) | E1, wave table |
| S9 | `tools/study_freshness_check.py` `1a4a4c6`: 60-day tool / 2-year method thresholds | 2026-12-10 | tool (4d) / method (2y) | CHECK |
| S10 | `studies/git41-wave281-landing-1213.md` (2026-12-13): the prior study of this seat's own fill19c row, including the masked wall freeze, bracket discipline and sixth-cycle builder-ref absence | 2026-12-13 | tool (1d) | Method, F1-F9 |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-14 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at the 2026-12-14 reference (oldest 2026-12-08); S11 is proven math, named and excluded per the brief.

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E7).
- READY->LANDED is unpriced at the READY end this cycle (E4); the bracket [160, 3853] s is a window, not a measurement. No pooled mean is quoted.
- Commit->done (160 s) and the filed->squash window (3693 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (10:56:03Z) and done instant (10:58:43Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the payload's final READY line names the right row and an `@` sha, but `ready_note.parse` does not recover the `@` sha, so it cannot be checked against any builder head; absence of the builder ref proves only this clone's ref state at this freeze (E8, E11).
- The payload's CHECK freeze at 10:32:33Z is P-tier and is the last self-stated instant in the file; it bounds 2283 s of the front leg but does not split claim/mirror/SEEN/READY.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); the "0 blocked git" and backlog counts are per the brief, not an absolute board count.
- The five-seat cohort is this brief's allocation; no per-seat commit/done table beyond the five rows is reconstructed here (only this row's commit and the flip window are in-clone). Other rows landed in the 10:58:41-10:58:51Z wave carry no quoted flips in this clone and are not folded into wave statistics.
- The builder ref has been absent for six consecutive cycles on this seat (wave259, wave266, wave267, wave279, wave281, this row); filed->squash 3693 s is bounded only by the squash, never split.
- The fill19e allocation's missing SEEN/READY second reproduces the NIC-at-READY defect for all five seats; lesson 1 is the only fix named, and it is not yet applied.
- The payload's evidence is real this cycle, so the land-gate gap is latent rather than triggered; a future row may still ship a draft if a rate-limited turn cuts before its check pass (as `studies/git49-wave281-landing-1213.md` shows).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave292b-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave292b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954301c9e59 --oneline` (subject line: squash only); `git rev-parse 2793871:studies/git41-wave281-landing-1213.md` == HEAD blob `a7c855bd`; `git merge-base --is-ancestor 2793871 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_2612130954301c9e59` (exit 128, builder NIC); `git cat-file -e a7c855bdd85f6eab72707f95b3c1bdcfec252693` (exit 0, blob resolves); row-id decode of `t_2612130954301c9e59` (09:54:30Z) before the squash 10:56:03Z (E5 validation); `ready_note.parse` of the payload's final READY line (`studies/git41-wave281-landing-1213.md:200`); sweep commit list `git log --format='%H %ci' 95dbaa9..ec106f7` or `git log --format='%H %ci' --since='2026-12-13T10:55:50Z' --until='2026-12-13T10:56:25Z'`

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-14T04:26:27Z at HEAD `8504377`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave292b-landing-1213.md
36
$ python3 tools/study_freshness_check.py studies/git41-wave292b-landing-1213.md
studies/git41-wave292b-landing-1213.md: dated=17 oldest=2026-12-08 reference=2026-12-14
$ git log --all --grep=t_2612130954301c9e59 --oneline
2793871 SL-GOAL study git41-wave281-landing-1213 [fill19e] (burst agent git41, row t_2612130954301c9e59)
(1 line: the squash only, E7)
$ git rev-parse 2793871:studies/git41-wave281-landing-1213.md HEAD:studies/git41-wave281-landing-1213.md
a7c855bdd85f6eab72707f95b3c1bdcfec252693
a7c855bdd85f6eab72707f95b3c1bdcfec252693
$ git merge-base --is-ancestor 2793871 HEAD; echo exit=$?
exit=0
$ git rev-parse --verify origin/burst/t_2612130954301c9e59; echo exit=$?
exit=128
$ git cat-file -e a7c855bdd85f6eab72707f95b3c1bdcfec252693; echo exit=$?
exit=0
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_2612130954301c9e59 @ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_2612130954301c9e59', 'text': 'READY: branch burst/t_2612130954301c9e59 @ c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495'}
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 117.53s (0:01:57)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213121336970425` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3). Subject landed sha `27938716896e0186c389e316110696f485b2d2b6` (git-measured, ancestor of HEAD, blob-equal; builder commit NIC — ref absent in this clone for the sixth consecutive cycle). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git41-wave292b-landing-1213.md (new — this file only)
