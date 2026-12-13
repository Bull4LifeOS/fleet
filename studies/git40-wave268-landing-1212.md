# git40 wave268 landing 1212: audited row t_261213061416e24769 done 06:44:49Z — fill15b replacement study for seat zeroed by the 06:44:11Z-06:45:47Z sweep wave; its SEEN+READY relay 06:12:30Z is refuted (predates filing 06:14:16Z by 106 s), so READY->LANDED is a bound (<=1833 s / <=1433 s), not a point

Study date: 2026-12-13

Slug: `git40-wave268-landing-1212` · Seat: git40 · Allocation row: `t_2612130654531fe175` (SL-GOAL fill15b, cycle268 replacements; row-id decode filed 2026-12-13T06:54:53Z) · Subject row: `t_261213061416e24769` (SL-GOAL fill20c, cycle266 replacement; the row that landed `studies/git40-wave266-landing-1212.md` at squash `866024b` 2026-12-13T06:41:09Z; hub done 2026-12-13T06:44:49Z per this row's brief) · Landed sha: `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git40-wave268-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git40-wave266-landing-1212.md:9,179-183`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git40-wave268-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git40-wave268-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave268*` file exists in this worktree at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git40-wave266-landing-1212.md:20` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git40-wave268-landing-1212.md` answering one question: seat git40's just-landed row `t_261213061416e24769` — the fill20c row that landed `studies/git40-wave266-landing-1212.md` at squash `866024b` — flipped done at 2026-12-13T06:44:49Z, inside the fifteen-row sweep window 06:44:11Z–06:45:47Z that zeroed the wave268 seats (leader probes 06:49:31Z + 06:52:02Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from the wave266 cut of this same seat (`studies/git40-wave266-landing-1212.md`, 2026-12-13) and the refuted-relay precedent on git22 (`studies/git22-wave263-landing-1212.md`, 2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave266 audited wave259's row, so this is the next seat-generation audit, and unlike wave266 (validating relay) this cycle's fused SEEN+READY relay (06:12:30Z) is the refuted case: it predates the filing decode (06:14:16Z) by 106 s, so READY->LANDED cannot be quoted as a point, only as a named bound — the opposite outcome from wave266's validating +1736 s; (2) the payload wall freeze (06:20:56Z, from the wave266 study's own freeze) gives a tighter conditional bound (<=1433 s) alongside the unconditional one (<=1833 s); (3) the READY-named sha is NIC for this row — the wave266 study's READY note names only a branch, no sha — so there is no pruned-object check to run and no git corroboration at the relay start at all, a stricter absence than wave266's pruned-but-named sha.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z, converted from offset -05:00), wall freeze recorded below. Git: landed squash `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (committer 2026-12-13T06:41:09Z, converted from offset -05:00; parent `21a108d4a7b32d88a34d30465c3afc74ad6b7398`; 1 file `studies/git40-wave266-landing-1212.md` +183; blob `2bbb7d6f0fa03fed96a3a6532a60a1558dc53fbc` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213061416e24769`). Payload-quoted (tier P): the subject row's own landed file `studies/git40-wave266-landing-1212.md` (the file the subject row wrote; its suite tail `5093 passed, 4 skipped, 312 xfailed in 101.01s` at `:173`, its READY note at `:179` naming branch `burst/t_261213061416e24769` with no sha, its wall freeze at `:26,48` 2026-12-13T06:20:56Z), and its CHECK output block at `:152-175`. Brief relays (tier B): hub done 06:44:49Z; sweep window 06:44:11Z–06:45:47Z, fifteen flips; probes 06:49:31Z + 06:52:02Z OPEN=0 identical; scoped landed >=1343 (cycle268). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids, cross-check the brief relay second against the filing decode and the git squash clock (refuted: relay predates filing by 106 s), and compute every leg with stdlib `datetime`; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced as a named bound (refuted relay) with both unconditional and conditional bounds stated, only this file added, full suite green with its last line carried into the result.

## Question

Seat git40's subject row `t_261213061416e24769` — the fill20c row that landed `studies/git40-wave266-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:44:49Z, inside the fifteen-row sweep window 06:44:11Z–06:45:47Z that zeroed the wave268 seats (leader probes 06:49:31Z and 06:52:02Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (06:12:30Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). The brief's fused relay second is **refuted this cycle**: filed 06:14:16Z (D) > relay 06:12:30Z (B) by 106 s, so READY->LANDED cannot be quoted as a tier-B point; instead the unconditional bound is **0 s < READY->LANDED <= 1833 s** (READY cannot precede filing) and the tighter conditional bound is **0 s < READY->LANDED <= 1433 s** (assuming READY follows the payload wall freeze 06:20:56Z, supported but not proven by tier P, which froze the SEEN suite tail at `studies/git40-wave266-landing-1212.md:173`). The git-anchored split is filed->squash 1613 s + squash->flip 220 s = 1833 s; quoting the 220 s flip lag alone as "READY->LANDED" would understate the unconditional bound 8.3x. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note — bounded because the READY-named branch sha is absent (NIC) for this row, so no git corroboration exists at the relay start at all. Against the predecessor cycle on this seat (filed->done 4739 s, READY->LANDED 3003 s as a validating point), filed->done fell to 1833 s (0.39x) and the pre-squash leg fell to 1613 s, while probe2->refill-filing held near 171 s (190 s last cycle).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:14:16Z (D, row-id decode `t_261213061416e24769`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Brief-relayed fused SEEN+READY: 2026-12-13T06:12:30Z (B, **refuted**: predates filing by 106 s; never split, never quoted as a point)
- Payload wall freeze (last self-stated instant in the subject's landed file): 2026-12-13T06:20:56Z (P, `studies/git40-wave266-landing-1212.md:26,48`)
- Landed squash commit `866024b`: 2026-12-13T06:41:09Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:44:49Z (B)
- Wave268 sweep window: 2026-12-13T06:44:11Z–06:45:47Z, fifteen flips (B, this row's brief allocation list); subject flip +38 s into the 96 s window
- Leader zero-open probes: 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:54:53Z (D, row-id decode `t_2612130654531fe175`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T08:52:25Z by `date -u` this run
- Scoped landed: >=1343 (cycle268, B)

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own landed file `studies/git40-wave266-landing-1212.md` (the file the subject row wrote; suite tail at `:173`, READY note at `:179`, wall freeze at `:26,48`, CHECK block at `:152-175`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:44:49Z, fused SEEN+READY 06:12:30Z (refuted), sweep window, probes, scoped landed >=1343 (cycle268). A fused second is never split. This cycle the relay second fails the tier-D decode cross-check (relay < filing) and is therefore a named-refuted bound, never a point and never silently averaged.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, any READY sha (the wave266 study's READY note names only a branch, no sha), hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:16Z | D | The row existed by this instant; start of the filed->done clock; anchor that refutes the relay (E4) | When git40 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E4) |
| E3 | Payload CHECK freeze (last self-stated instant in the landed file) | Suite tail `5093 passed, 4 skipped, 312 xfailed in 101.01s` at `studies/git40-wave266-landing-1212.md:173`; wall freeze 06:20:56Z at `:26,48` | P | By the squash (E5) the payload's CHECK had run green; the SEEN content existed; the freeze is the conditional-bound anchor (E4) | A pickup second; claim-to-work duration; the READY second |
| E4 | SEEN+READY (fused relay) | Brief relay 2026-12-13T06:12:30Z **REFUTED** (B; predates filing E1 by 106 s; relay < filing); content: READY note at `studies/git40-wave266-landing-1212.md:179` naming branch `burst/t_261213061416e24769` (P), no sha | B + P | A relayed claim that a checked READY existed at 06:12:30Z on the hub clock — but the relay fails the tier-D decode cross-check, so it is treated as a named-refuted bound, never a point | The subject's own SEEN/READY seconds split, byline, or any READY sha — all NIC; no git corroboration at all |
| E5 | Landed squash commit `866024b` | 2026-12-13T06:41:09Z; parent `21a108d4`; 1 file, +183; blob `2bbb7d6f...` == HEAD blob; ancestor of HEAD | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | READY-named sha | none named — the wave266 study's READY note (`studies/git40-wave266-landing-1212.md:179`) names only branch `burst/t_261213061416e24769`, no sha | NIC | The absence is itself the finding: there is no READY object to resolve or prune, stricter than wave266's pruned-but-named sha | Any git corroboration of the relay start |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:44:49Z; +38 s into the 96 s window 06:44:11Z–06:45:47Z; squash->flip 220 s | B | Flip instant; READY->LANDED is a bound (unconditional <=1833 s, conditional <=1433 s), never a point | The LANDED note's text/byline |
| E8 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `866024b`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX) | A clean first-run verdict over the NIC legs (E2) or the absent READY sha (E6) |
| E9 | Zero-open probes | 06:49:31Z + 06:52:02Z, OPEN=0 each, identical zero-set; +282 s / +433 s after the flip | B | The seat stayed zeroed across both probes | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T06:54:53Z (`t_2612130654531fe175` digits); 171 s after probe 2, 604 s after the flip | D | This fill15b row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> landed squash | 2026-12-13T06:14:16Z -> 2026-12-13T06:41:09Z | **1613** | 87.99% of filed->done |
| landed squash -> hub LANDED | 06:41:09Z -> 06:44:49Z | **220** | 12.01% of filed->done |
| filed -> LANDED (total) | 06:14:16Z -> 06:44:49Z | **1833** | 100% |
| payload freeze -> landed squash | 06:20:56Z -> 06:41:09Z | **1213** | — |
| payload freeze -> LANDED (conditional bound basis) | 06:20:56Z -> 06:44:49Z | **1433** | — |
| READY->LANDED (unconditional bound, from filing) | READY in (filed, LANDED] | **0 s < READY->LANDED <= 1833** | relay refuted |
| READY->LANDED (conditional bound, READY after freeze) | READY in (freeze, LANDED] | **0 s < READY->LANDED <= 1433** | supported, not proven, by P |
| brief relay -> LANDED (naive, REFUTED) | 06:12:30Z -> 06:44:49Z | **1939 — invalid** | 105.8% of filed->done; relay predates filing by 106 s |
| squash -> sweep window start | 06:41:09Z -> 06:44:11Z | **182** | — |
| LANDED -> probe 1 / probe 2 | 06:44:49Z -> 06:49:31Z / 06:52:02Z | **282 / 433** | — |
| probe 2 -> this row filed | 06:52:02Z -> 06:54:53Z | **171** | — |
| LANDED -> this row filed | 06:44:49Z -> 06:54:53Z | **604** | — |
| sweep window span | 06:44:11Z -> 06:45:47Z | **96** | — |
| flip into window | 06:44:11Z -> 06:44:49Z | **38** | — |
| probe 1 / probe 2 after window end | 06:45:47Z -> 06:49:31Z / 06:52:02Z | **224 / 375** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC, and the allocation's fused relay second is **refuted** (E4), so no point value is quoted — the opposite outcome from wave266 on this seat, where the same-shaped relay validated and licensed a 3003 s point. The unconditional bound is **0 s < READY->LANDED <= 1833 s** (READY cannot precede filing, E1). The tighter **<= 1433 s** bound holds under the stated assumption that READY follows the payload wall freeze — supported, not proven, by tier P: the payload frozen by the squash already carries the SEEN suite tail (`studies/git40-wave266-landing-1212.md:173`) and the READY declaration (`:179`). The git-anchored split at the squash is freeze->squash 1213 s + squash->flip 220 s = 1433 s; quoting the 220 s flip lag alone as "READY->LANDED" would understate the unconditional bound 8.3x and the conditional bound 6.5x. The sweep window itself spans 96 s (06:44:11Z–06:45:47Z, fifteen flips, tier B from the allocation list), and the subject's flip sits +38 s into it — mid-window, not an outlier beyond it; its squash preceded the window by 182 s.

Contrast with the subject's own cycle (tier B+P+M at `studies/git40-wave266-landing-1212.md:91-93`, 2026-12-13): that row's filed->done was 4739 s with filed->READY 1736 s (36.63%), READY->LANDED 3003 s as a validating tier-B point split 2603 s + 400 s, one naming commit, and probe2->filing 190 s. This cycle on the same seat: filed->done 1833 s (0.39x), filed->squash 1613 s, squash->flip 220 s (0.55x; 12.01% of total vs 8.44% prior), one naming commit, probe2->filing 171 s (0.90x). The flip leg's share rose while its absolute seconds fell; the pre-squash leg collapsed from 4339 s (filed->squash) to 1613 s. Pooling the two cycles' "pre-squash waits" (4339 s vs 1613 s) equates different legs and different relay outcomes — one validated point, one refuted bound.

## Findings

1. **PASS-EQUIV holds for the landed squash: `866024b` blob == HEAD blob for `studies/git40-wave266-landing-1212.md`** (`2bbb7d6f0fa03fed96a3a6532a60a1558dc53fbc` both sides; squash ancestor of HEAD). The subject row wrote the wave266 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The brief's fused SEEN+READY relay is refuted this cycle, and the refutation is arithmetic, not trust.** filed 06:14:16Z (D) > relay 06:12:30Z (B) by 106 s, so READY->LANDED cannot be quoted as a tier-B point; the unconditional bound is 0 < READY->LANDED <= 1833 s and the conditional bound is <= 1433 s. This is the opposite outcome from wave266 on this seat, where the same-shaped relay validated (04:47:43Z <= 05:16:39Z <= 06:00:02Z) and licensed a 3003 s point (`studies/git40-wave266-landing-1212.md:99`, 2026-12-13), and from wave263 on git22, where the relay predated filing by 2199 s (`studies/git22-wave263-landing-1212.md:100`, 2026-12-13). One subtraction against the row-id decode decides which treatment a cycle gets — and the outcome flips between cycles on the same seat, so it must be run every cycle, never assumed from last cycle's result (E1, E4, E5).

3. **The wait collapsed on every leg; the flip leg's share rose while its seconds fell.** filed->done 4739 s -> 1833 s (0.39x), filed->squash 4339 s -> 1613 s, squash->flip 400 s -> 220 s (0.55x). The flip leg's share rose 8.44% -> 12.01% even as its absolute seconds fell, because the pre-squash leg fell faster. A headline "flip leg grew" or "flip leg shrank" read alone misattributes the dominant movement; per-leg seconds and shares together are the reportable unit (E1, E5, E7, contrast above).

4. **First-try is a bounded negative, and the naming-commit count held at 1 — with an absent-sha caveat.** Exactly one commit names `t_261213061416e24769` — the squash `866024b` — with blob == HEAD, so no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137`). But the READY-named branch sha is absent entirely for this row (E6): the wave266 study's READY note names only `burst/t_261213061416e24769`, no sha, so there is no object to resolve or prune and no git corroboration at the relay start at all — stricter than wave266's pruned-but-named `93825581...` (E6, E8).

5. **Zero->refill: probes held, filing lag repeated near-identically.** Flip 06:44:49Z (+38 s into the 96 s sweep window) -> identical OPEN=0 probes at +282 s and +433 s -> this fill15b row filed at +604 s, with probe2->filing at 171 s — against 190 s last cycle on this seat and 194 s on git22's wave263 cut (`studies/git22-wave263-landing-1212.md:89`, 2026-12-13). The probe->filing leg measures seat-recovery speed independently of lander speed and, at ~170-195 s across two seats and three cycles, is the most stable leg measured here (E7, E9, E10).

6. **The sweep window tightened and the probes tightened with it.** Wave266's window spanned 87 s (06:05:43Z–06:07:10Z, twenty flips) with probe1 at +59 s after the cohort's last flip; wave268's spans 96 s (06:44:11Z–06:45:47Z, fifteen flips) with probe1 at +224 s after the window end. The probes are now provably outside the flip band on both cycles, but the window is wider and holds fewer flips — the margin improved while the cohort shrank (E7, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg, and grade the relay by the result, every cycle.** This cycle the check refutes the relay (06:12:30Z < 06:14:16Z by 106 s), so READY->LANDED is quoted as a named bound (<=1833 s / <=1433 s); one cycle earlier on this same seat the identical check validated the relay and licensed a 3003 s point. A check skipped because it passed last cycle prices a wait that may never have existed — and on this seat the outcome flipped between two adjacent cycles (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Price the hold and the flip as separate legs, never READY->LANDED alone — and never pool across relay outcomes.** The pre-squash leg fell 4339 s -> 1613 s (0.37x) while the flip leg fell 400 s -> 220 s (0.55x) and its share rose 8.44% -> 12.01%; one cycle's "pre-squash wait" was a validating tier-B point, the next's is a refuted bound. The pooled number hides both the movement and the grading (F3). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Record which ref carries the READY object at READY time, or stamp the committer time into the READY note.** This row names no READY sha at all (NIC) — stricter than wave266's pruned-but-named `93825581...` — so there is no object to resolve and no git corroboration at the relay start. Retention is per-ref-fetch luck, not a property of the landed chain (F4, E6). | 4 | 4 | 5 | 4 | 5 | **22** |
| 4 | **Test first-try by blob equality across the naming commits, not by commit count.** One commit names this row (`866024b`, blob == HEAD, ancestor); one named the prior cycle's row; two named the wave256 row on git22 — blob+ancestry reads all as bounded no-FIX where a count detector reads behaviour change. The absent READY sha (lesson 3) bounds the verdict, and the bound is stated (F1, F4). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, per cycle and per seat.** Flip->filing fell to 604 s here with probe2->filing at 171 s, against 190 s last cycle on this seat and 194 s on git22 — near-identical across seats while every lander leg moved 0.37-0.55x. A growing probe->filing leg is a queue alarm even when landings look fast (F5). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg.** It costs one comparison against numbers the allocation and git already carry, it is decidable today from E1/E4/E5, and on this seat the outcome flipped between two adjacent cycles (validating point 3003 s -> refuted bound <=1833 s), so assuming last cycle's result would have priced a 3003 s wait that this cycle's relay cannot support. Lesson 2 is the pricing rule that remains once the relay is graded; it ranks below lesson 1 because lesson 1 decides whether a point or a bound is even available.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill15b brief allocation: git40 subject `t_261213061416e24769` done 06:44:49Z, SEEN+READY relay 06:12:30Z [fill20c]; sweep window 06:44:11Z–06:45:47Z; probes 06:49:31Z + 06:52:02Z OPEN=0 identical; scoped landed >=1343 cycle268 | 2026-12-13 | data (0d) | E4, E7, E9, F2, F5 |
| S2 | Landed squash `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry, this clone) | 2026-12-13 | tool/git (0d) | E5, E8, F1 |
| S3 | Subject artefact `studies/git40-wave266-landing-1212.md` (the file the subject row wrote; suite tail `:173`, READY note `:179`, wall freeze `:26,48`, CHECK block `:152-175`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, E6, F3, F4 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E8, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4 (refutation), E10 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git40-wave266-landing-1212.md:91-93,99,115` (prior cycle: validating relay, 3003 s point, ranked lessons) and `studies/git22-wave263-landing-1212.md:89,100` (refuted relay, 194 s probe->filing) | 2026-12-13 | tool (0d) | Contrast, F2, F3, F5 |
| S9 | `datetime` stdlib — leg decomposition, share and refutation arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F3 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git40-wave268-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave268-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave268-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213061416e24769 --oneline` (1 line: the squash); `git rev-parse 866024b:studies/git40-wave266-landing-1212.md` == `git rev-parse HEAD:studies/git40-wave266-landing-1212.md`; `git merge-base --is-ancestor 866024b HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave268-landing-1212.md
41
# >= 5 dated sources verified (checker measured pre-append file at 41; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git40-wave268-landing-1212.md
studies/git40-wave268-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_261213061416e24769 --oneline
866024b SL-GOAL study git40-wave266-landing-1212 [fill20c] (burst agent git40, row t_261213061416e24769)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E8)

$ git rev-parse 866024b:studies/git40-wave266-landing-1212.md ; git rev-parse HEAD:studies/git40-wave266-landing-1212.md
2bbb7d6f0fa03fed96a3a6532a60a1558dc53fbc
2bbb7d6f0fa03fed96a3a6532a60a1558dc53fbc
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor 866024b HEAD exit 0 (E5, E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 229.79s (0:03:49)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130654531fe175` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git40-wave268-landing-1212.md`). Subject landed sha `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git40-wave268-landing-1212.md (new — this file only)
