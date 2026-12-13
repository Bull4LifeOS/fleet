# git44 wave266 landing 1212: audited row t_261213044746d4a66b done 06:05:55Z — fill20c replacement study for seat zeroed by the 06:05-06:07Z sweep

Study date: 2026-12-13

Slug: `git44-wave266-landing-1212` · Seat: git44 · Allocation row (this study): `t_261213061421cb2303` (SL-GOAL fill20c, cycle266 replacement; filed 2026-12-13T06:14:21Z by row-id decode) · Subject row: `t_261213044746d4a66b` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git44-wave259-landing-1212.md`; hub done 2026-12-13T06:05:55Z per this row's brief) · Landed sha: `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git44-wave266-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave263-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave266-landing-1212.md` -> absent before this write (exit 2);
no `*wave266-landing-1212.md` file in this worktree matched the allocated slug.
No row landed this slug first, so this file is written. (The other nineteen fill20c seats write their own `git*-wave266-landing-1212.md` slugs; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this run (2026-12-13): `ls tools/test_study_door.py` -> absent, as recorded at `studies/git44-wave259-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git44-wave259-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (grep exit 2, `No such file or directory`).

- **ASKS:** One new file `studies/git44-wave266-landing-1212.md` answering one question: seat git44's just-landed row `t_261213044746d4a66b` — the fill25 subject that wrote `studies/git44-wave259-landing-1212.md` — flipped done at 2026-12-13T06:05:55Z in the burst sweep (done_at 06:05:43Z-06:07:10Z) that zeroed twenty seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency priced by leg, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave259-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — refreshed by the refuted-relay form at `studies/git22-wave263-landing-1212.md:50-56` (2026-12-13). The gaps only this file fills: (1) this cycle the brief relay passes both cross-checks the wave263 seat failed — SEEN+READY 05:15:17Z sits 1651 s after the subject filing decode and 564 s after the payload wall freeze, so READY->LANDED is a quotable point (3038 s), not a bound; (2) every landing leg stretched 2.13x-2.41x versus the subject's own cycle while zero->probe recovery shortened sharply (690 s -> 134 s), so landing speed and refill speed decoupled this cycle; (3) the builder commit is again unresolvable in this clone (ref absent, exit 128), the second consecutive cycle, so the 1651 s filed->READY span still cannot be split into claim/build/verify.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z), wall freeze 2026-12-13T06:19:53Z by `date -u`. Git: landed squash `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a` (author == committer, 2026-12-13T00:58:04-05:00 = 2026-12-13T05:58:04Z; parent `dfc4921cab118071cefe930a5e3a4fa250d9225f`; 1 file `studies/git44-wave259-landing-1212.md` +172; blob `ea5f228d69bd9c68e39c6498ce6687f5cfa868f2` equals HEAD's blob for that path; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_261213044746d4a66b` returns only the squash (1 line), and `origin/burst/t_261213044746d4a66b` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC. Payload-quoted (tier P): subject wall freeze 2026-12-13T05:05:53Z at `studies/git44-wave259-landing-1212.md:140`, suite tail `5093 passed, 4 skipped, 312 xfailed in 270.58s` at `:162`, READY line at `:168` naming freeze HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`. Brief relays (tier B): SEEN+READY 05:15:17Z (no sha quoted), hub done 06:05:55Z; sweep window done_at 06:05:43Z-06:07:10Z zeroing twenty seats; leader zero-open probes 06:08:09Z + 06:11:06Z identical zero-set, OPEN=0 each; scoped landed >=1289 (cycle266); READY remainder pending lander at last scan: 30 claimed READY. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and will not be staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, cross-check the brief relay second against filing and payload freeze, and compute every leg with stdlib `datetime`, keeping READY->squash (lander wait) and squash->flip legs separate; (4) mark READY-sha text, claim-leg seconds and builder legs NIC where the clone cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file. No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced by leg with the relay cross-check named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git44's subject row `t_261213044746d4a66b` — the fill25 row that wrote `studies/git44-wave259-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:05:55Z, inside the sweep window (done_at 06:05:43Z-06:07:10Z) that zeroed twenty seats (leader probes 06:08:09Z and 06:11:06Z, identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at 05:15:17Z but no claim, mirror or pulse seconds and no READY sha. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a`, ancestor of HEAD, blob-equal to HEAD). The relay passes this cycle: 05:15:17Z is after both the filing decode (04:47:46Z, +1651 s) and the payload wall freeze (05:05:53Z, +564 s), so READY->LANDED is a quotable 3038 s, decomposing into READY->squash-commit 2567 s (brief->git) + squash-commit->hub-flip 471 s (git->brief): 84.5% lander wait, 15.5% flip lag — the same wait-dominated shape as the subject's own cycle (83.0% / 17.0% at `studies/git44-wave259-landing-1212.md:33`), but 2.34x longer. Exactly one commit naming the row resolves in this clone (the squash), with no FIX in the brief chain; first-try remains a bounded negative for FIX, and the builder leg is NIC for the second consecutive cycle because the builder branch ref is absent from the clone. The READY sha text is not quoted in the allocation and hub note seconds are not carried into this clone, so READY->LANDED stays brief-tier while READY->squash and squash->flip are the git-anchored legs.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:46Z (D, row-id decode `t_261213044746d4a66b`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC)
- Subject payload wall freeze: 2026-12-13T05:05:53Z (P, `studies/git44-wave259-landing-1212.md:140`)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T05:15:17Z (B; cross-checks pass: +1651 s after filing, +564 s after payload freeze)
- Builder commit for subject row: none resolved in this clone — `origin/burst/t_261213044746d4a66b` absent (M, exit 128)
- Landed squash commit `d7ce4ad`: 2026-12-13T05:58:04Z (M; git stores 2026-12-13T00:58:04-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:05:55Z (B)
- Sweep window: 2026-12-13T06:05:43Z-06:07:10Z, twenty seats zeroed (B)
- Leader zero-open probes: 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:14:21Z (D, row-id decode `t_261213061421cb2303`)
- This worktree HEAD: `0a7a21ba` (committer 2026-12-13T06:16:26Z), wall freeze 2026-12-13T06:19:53Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own wall freeze, suite tail and READY line as captured in its landed file (`studies/git44-wave259-landing-1212.md:140,162,168`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** SEEN+READY 05:15:17Z, hub done 06:05:55Z, sweep window, probes, scoped landed >=1289 (cycle266), 30 claimed READY pending at last scan. A fused second is never split; this cycle's fused relay passes the filing+freeze cross-check, so it is graded B (usable), not refuted.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:46Z (`t_261213044746d4a66b`) | D | The row existed by this instant; start of the filed->done clock; also the relay cross-check anchor | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:05:53Z at `studies/git44-wave259-landing-1212.md:140`; suite tail at `:162` | P | By this instant the payload's CHECK had run; filed->freeze = 1087 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY, no sha quoted | 2026-12-13T05:15:17Z; +1651 s after E1, +564 s after E3 — both cross-checks pass; content: suite tail at `studies/git44-wave259-landing-1212.md:162`, READY line at `:168` naming freeze HEAD `aa0879d1` | B + P | A checked READY existed at a quotable instant (unlike the refuted relay at `studies/git22-wave263-landing-1212.md:42`); READY->LANDED 3038 s (B) is computable | The READY sha the hub note named — none quoted in this allocation (the note form names branch+sha12 at `burst/supervisor.py:538`, but the note text is NIC) |
| E5 | Landed squash commit `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a` | 2026-12-13T05:58:04Z; parent `dfc4921c`; 1 file +172; blob `ea5f228d` equal to HEAD; ancestor of HEAD; READY->squash 2567 s (derived B+M) | M | The content main carries; the only commit naming the row | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T06:05:55Z; +12 s into the 87 s window 06:05:43Z-06:07:10Z; squash->flip 471 s (derived M+B) | B | Flip instant inside the sweep; READY->LANDED 3038 s (B) | Per-seat landing order inside the window, LANDED note text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `d7ce4ad`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (E3 in wave259 form; builder ref absent here), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_261213044746d4a66b` absent (exit 128); subject READY line names freeze HEAD `aa0879d1` (`studies/git44-wave259-landing-1212.md:168`) | M + NIC | filed->READY (1651 s) cannot be split into build vs verify this cycle — the second consecutive cycle on this seat (wave259 E3) | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:08:09Z + 06:11:06Z OPEN=0 identical; this row filed 06:14:21Z | B + D | Seat zeroed at +134 s; refill row filed 506 s after the flip, 195 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 06:05:55Z in 06:05:43Z-06:07:10Z window (87 s wide, 20 seats); 25 first-parent commits 2026-12-13T05:56:58Z-06:03:25Z in git (387 s chain, this run); scoped landed >=1289 cycle266; 30 claimed READY pending at last scan | B + M | This flip was one of twenty seat-zeroing landings in the same sweep; the git chain precedes the hub flips | Per-seat landing order inside the window, or that all git commits flipped in chain order |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T04:47:46Z -> 2026-12-13T05:05:53Z | **1087** | 23.18% of filed->done |
| payload wall freeze -> SEEN+READY relay | 05:05:53Z -> 05:15:17Z | **564** | 12.03% of filed->done |
| SEEN+READY -> landed squash commit | 05:15:17Z -> 05:58:04Z | **2567** | 54.74% of filed->done |
| landed squash commit -> hub LANDED | 05:58:04Z -> 06:05:55Z | **471** | 10.05% of filed->done |
| filed -> SEEN+READY | 04:47:46Z -> 05:15:17Z | **1651** | — |
| READY->LANDED (brief clock) | 05:15:17Z -> 06:05:55Z | **3038** | READY->squash 84.5% / squash->flip 15.5% |
| filed -> LANDED (total) | 04:47:46Z -> 06:05:55Z | **4689** | 100% |
| LANDED -> probe 1 / probe 2 | 06:05:55Z -> 06:08:09Z / 06:11:06Z | **134 / 311** | — |
| probe 1 -> probe 2 | 06:08:09Z -> 06:11:06Z | **177** | — |
| probe 2 -> this row filed | 06:11:06Z -> 06:14:21Z | **195** | — |
| LANDED -> this row filed | 06:05:55Z -> 06:14:21Z | **506** | — |

READY->LANDED split: READY->squash 2567 / 3038 = 84.5% (lander wait), squash->flip 471 / 3038 = 15.5% (hub flip lag). The claim legs inside the 1651 s filed->READY span are not decomposable from this allocation (E2), and no builder commit in this clone splits that span into build vs verify (E8) — but the payload freeze (E3) bounds it: 1087 s filed->freeze + 564 s freeze->READY-relay. Versus the subject's own cycle (`studies/git44-wave259-landing-1212.md:67-79`, 2026-12-13): filed->READY 686 s -> 1651 s (2.41x, +965 s), READY->squash 1078 s -> 2567 s (2.38x, +1489 s), squash->flip 221 s -> 471 s (2.13x, +250 s), READY->LANDED 1299 s -> 3038 s (2.34x, +1739 s), filed->done 1985 s -> 4689 s (2.36x, +2704 s = 965+1489+250). Every landing leg stretched by roughly the same factor; no single leg explains the cycle. Zero->refill moved the other way: LANDED->probe-1 690 s -> 134 s (-556 s), probe-2->filing 212 s -> 195 s (-17 s), total refill 1033 s -> 506 s (-527 s).

## Findings

1. **PASS-EQUIV holds for the landed squash: `d7ce4ad` blob == HEAD blob for `studies/git44-wave259-landing-1212.md`** (`ea5f228d69bd9c68e39c6498ce6687f5cfa868f2` both sides; squash ancestor of HEAD). The subject row wrote the wave259 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The brief relay passes both cross-checks this cycle — the relay check is validated, not just proposed.** SEEN+READY 05:15:17Z sits +1651 s after the filing decode and +564 s after the payload wall freeze, so READY->LANDED 3038 s is a quotable brief-tier point. Contrast the same-cycle refuted relay at `studies/git22-wave263-landing-1212.md:42,87-88` (2026-12-13), where the relay predated filing by 2199 s and had to be discarded. One subtraction against the row id plus one against the payload freeze decides pass/refuted from records today (E1, E3, E4).

3. **READY->LANDED is again lander wait, now uniformly ~2.3x.** READY->LANDED = 3038 s: READY->squash 2567 s (84.5%), squash->flip 471 s (15.5%). Versus the subject's own cycle, all three landing legs grew 2.13x-2.41x (filed->READY +965 s, READY->squash +1489 s, squash->flip +250 s). A uniform stretch across builder, lander and hub legs points at queue/load (30 claimed READY pending at last scan, E10), not at any one leg's code — attributing it to the lander alone would misprice the other +1215 s (E4-E6).

4. **The builder leg is missing for the second consecutive cycle on this seat.** `git log --all --grep` names only the squash and the builder ref is absent (exit 128), exactly as at `studies/git44-wave259-landing-1212.md:56` (E8). The payload freeze bounds filed->freeze at 1087 s, but the 564 s freeze->READY-relay leg and any build/verify split inside 1651 s remain unpriced. Wave259's winner lesson (keep the builder commit resolvable / quote sha+blob) was not acted on in the allocation form this cycle.

5. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one commit names `t_261213044746d4a66b` — the squash `d7ce4ad` — with blob == HEAD and the brief chain naming no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:113,134-137`). With the builder ref absent (F4), a pre-squash revision would leave exactly this trace; count alone does not decide it (E7).

6. **Zero->refill improved while landing worsened — the two clocks are independent.** LANDED 06:05:55Z (+12 s into the 87 s sweep window) -> identical OPEN=0 probes at +134 s and +311 s (subject's own cycle: +690 s / +821 s) -> this fill20c row filed at +506 s, with probe2->filing at 195 s (prior cycle 212 s). Landing legs stretched 2.3x while refill halved; pooling them into one "cycle speed" would cancel two opposite moves (E6, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode and the payload wall freeze before computing any leg.** This cycle the relay passes both (+1651 s after filing, +564 s after freeze at `studies/git44-wave259-landing-1212.md:140`) and READY->LANDED 3038 s is quotable; the same-cycle git22 relay failed the filing check by 2199 s and had to be discarded (`studies/git22-wave263-landing-1212.md:42`). Two subtractions against numbers the allocation/payload already carry decide pass vs refuted; a failed relay is named and discarded, never averaged in (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Keep the builder commit resolvable — or quote the builder sha+blob in the READY allocation — so filed->READY keeps its split.** Absent for the second consecutive cycle on this seat: 1651 s filed->READY bounds only to payload freeze (1087 s + 564 s), with build/verify and the freeze->READY hub leg unpriced (F3, F4). The supervisor already writes branch+sha12 into the READY note (`burst/supervisor.py:538`); quoting that sha in the allocation costs one string and survives ref pruning. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Price READY->LANDED as two legs and record the READY backlog as a covariate.** This cycle: 2567 s / 471 s (84.5% / 15.5%), both ~2.3x the subject's own cycle alongside filed->READY 2.41x, with 30 claimed READY pending at last scan. Without the backlog number at READY time, a uniform queue stretch reads as three separate leg regressions (F3). | 5 | 5 | 4 | 5 | 4 | **23** |
| 4 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +134 s then +195 s (total refill +506 s, halved) while every landing leg doubled — only the split shows recovery decoupled from lander speed (F6). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Do not read "one commit names the row" as first-try proof when the builder ref is absent.** This cycle's single squash commit is equally consistent with a clean build and a lost builder history; report first-try as a bounded negative with blob+ancestry evidence and name the missing ref (F5). | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — cross-check every brief-relayed second against filing decode + payload freeze before pricing any leg.** It costs two subtractions against numbers already carried, it is decidable today from E1/E3/E4, and this cycle it is the check that earns the 3038 s READY->LANDED point its status: pass here, refuted on the git22 seat the same day. Lesson 2 ranks below only because its fix (quote the builder sha) must be applied by the READY writer for future cycles, whereas lesson 1 can be applied retroactively to every allocation on record.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill20c brief allocation: git44 subject `t_261213044746d4a66b` done 06:05:55Z, SEEN+READY 05:15:17Z; sweep window 06:05:43Z-06:07:10Z; probes 06:08:09Z + 06:11:06Z identical OPEN=0; scoped landed >=1289 cycle266; 30 claimed READY pending | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10 |
| S2 | Landed squash `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor`, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F1 |
| S3 | Builder-absence proof: `git log --all --grep=t_261213044746d4a66b` (1 line, squash only) and `git rev-parse --verify origin/burst/t_261213044746d4a66b` (exit 128), this clone | 2026-12-13 | tool/git (0d) | E7, E8, F4, F5 |
| S4 | Subject artefact `studies/git44-wave259-landing-1212.md` (the file the subject row wrote; wall freeze `:140`, suite tail `:162`, READY line `:168`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, F2-F6 |
| S5 | Refuted-relay contrast `studies/git22-wave263-landing-1212.md:42,87-100` (last commit 2026-12-13) — relay predating filing by 2199 s, same sweep family | 2026-12-13 | tool (0d) | F2 cross-check contrast |
| S6 | Sweep git chain: 25 first-parent commits 2026-12-13T05:56:58Z-06:03:25Z (`git log --first-parent`, this clone, measured this run) | 2026-12-13 | tool/git (0d) | E10 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E4 cross-check, E9 |
| S8 | `burst/supervisor.py:102-106` (last commit 2026-12-12) — `notes_of` drops `at`; hub note seconds are not carried into this clone; `:473-476,537-538` BURST/SEEN/READY writers | 2026-12-12 | method (1d) | E2, E4 tiering |
| S9 | `superleader/land_gate.py:110-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F5 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `studies/git44-wave256-landing-1212.md` (last commit 2026-12-12) — the artefact the subject's predecessor audited; wave252-wave259 chain origin for this seat | 2026-12-12 | tool (1d) | Chain form |
| S12 | `datetime` stdlib — leg decomposition and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F3, F6 |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave266-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave266-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044746d4a66b --oneline` (1 line: squash only; builder ref absent); `git rev-parse d7ce4ad:studies/git44-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave259-landing-1212.md`; `git merge-base --is-ancestor d7ce4ad HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213044746d4a66b` (exit 128)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T06:19:53Z at HEAD `0a7a21ba`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave266-landing-1212.md
46
# >= 5 dated sources verified (checker measured 44 pre-fill; final file re-measures 46 after this block; S1-S11 = 11 dated sources, oldest 2026-12-09)
$ python3 tools/study_freshness_check.py studies/git44-wave266-landing-1212.md
studies/git44-wave266-landing-1212.md: dated=26 oldest=2026-12-09 reference=2026-12-13
# exit 0 (checker measured dated=24 pre-fill; final file re-runs dated=26, same threshold and oldest date)
$ git log --all --grep=t_261213044746d4a66b --oneline
d7ce4ad SL-GOAL study git44-wave259-landing-1212 [fill25] (burst agent git44, row t_261213044746d4a66b)
# exactly one commit names the subject row: the landed squash; builder ref absent (exit 128) -> first-try bounded negative only (E7)
$ git rev-parse <d7ce4ad|HEAD>:studies/git44-wave259-landing-1212.md (two rev-parses)
ea5f228d69bd9c68e39c6498ce6687f5cfa868f2
ea5f228d69bd9c68e39c6498ce6687f5cfa868f2
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor d7ce4ad HEAD exit 0; builder ref exit 128
# independent datetime recomputation: 1087 / 564 / 2567 / 471 / 1651 / 3038 / 4689 / 134 / 311 / 177 / 195 / 506 s, all match Derived intervals
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 73.48s (0:01:13)
# suite passes (checker sub-agent run on this file state); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213061421cb2303` @ `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git44-wave266-landing-1212.md`). Subject landed sha `d7ce4ad62ea0cbb4739bcadf589badd6ec97f18a` (git-measured, ancestor of HEAD, blob-equal to HEAD; builder commit NIC — ref absent in this clone). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git44-wave266-landing-1212.md (new — this file only)
