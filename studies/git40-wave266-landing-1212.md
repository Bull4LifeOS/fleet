# git40 wave266 landing 1212: audited row t_261213044743054431 done 06:06:42Z — fill25 replacement study for seat zeroed by the 06:05-06:07Z sweep wave; its SEEN+READY relay 05:16:39Z validates (unlike wave263 refutations), READY->LANDED 3003 s of which READY->squash 2603 s dominates

Study date: 2026-12-13

Slug: `git40-wave266-landing-1212` · Seat: git40 · Allocation row: `t_261213061416e24769` (SL-GOAL fill20c, cycle266 replacements; row-id decode filed 2026-12-13T06:14:16Z) · Subject row: `t_261213044743054431` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git40-wave259-landing-1212.md`; hub done 2026-12-13T06:06:42Z per this row's brief) · Landed sha: `953d2ca5c8ab3654069cd05c312bfd91bef535d0` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git40-wave266-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git40-wave259-landing-1212.md:420-422,458-461`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git40-wave266-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git40-wave266-landing-1212.md` -> 0 lines;
no `*wave266*` file exists in this worktree at this freeze.
No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git22-wave263-landing-1212.md:19` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git40-wave266-landing-1212.md` answering one question: seat git40's just-landed row `t_261213044743054431` — the fill25 row that wrote `studies/git40-wave259-landing-1212.md` — flipped done at 2026-12-13T06:06:42Z, inside the twenty-row 06:05:43Z–06:07:10Z sweep (leader probes 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from the wave263 cuts of this same fleet shape (`studies/git22-wave263-landing-1212.md`, 2026-12-13) and this seat's subject file (`studies/git40-wave259-landing-1212.md`, 2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave259 audited wave255's row, so this is the next seat-generation audit; (2) this cycle's fused SEEN+READY relay (05:16:39Z) is the rare validating case: it sits after the filing decode (04:47:43Z) and before the squash (06:00:02Z), so READY->LANDED is a tier-B point (3003 s), not the bound wave263 was forced to price from refuted relays; (3) its READY-named branch sha is pruned in this clone, so that point rests on the brief relay, never on git — the same weakness the subject file recorded for its own predecessor (E6).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z, converted from offset -05:00), wall freeze 2026-12-13T06:20:56Z. Git: landed squash `953d2ca5c8ab3654069cd05c312bfd91bef535d0` (committer 2026-12-13T06:00:02Z, converted from offset -05:00; parent `d26c842543d35a1f331e4c44ada62b700b7b3e8b`; 1 file `studies/git40-wave259-landing-1212.md` +465; blob `b855a9d220564f31e71375fdf05f66c96f34167c` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213044743054431`). Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 191.63s` at `studies/git40-wave259-landing-1212.md:417-419,432`, its READY line at `:424-427` naming branch `burst/t_261213044743054431` @ `938255813f97613c4f3336e0a92b05c78f75b8d8`, and that sha is a pruned object (`git cat-file -t` fatal this run). Brief relays (tier B): hub done 06:06:42Z; sweep window 06:05:43Z–06:07:10Z, twenty flips; probes 06:08:09Z + 06:11:06Z OPEN=0 identical; scoped landed >=1289 (cycle266). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids, cross-check the brief relay second against the filing decode and the git squash clock, and compute every leg with stdlib `datetime`; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its tier and the validating relay named, only this file added, full suite green with its last line carried into the result.

## Question

Seat git40's subject row `t_261213044743054431` — the fill25 row that wrote `studies/git40-wave259-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:06:42Z, inside the twenty-row sweep window 06:05:43Z–06:07:10Z that zeroed the wave266 seats (leader probes 06:08:09Z and 06:11:06Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (05:16:39Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `953d2ca5c8ab3654069cd05c312bfd91bef535d0`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). The brief's fused relay second validates this cycle: filed 04:47:43Z (D) <= relay 05:16:39Z (B) <= squash 06:00:02Z (M) <= done 06:06:42Z (B) — monotonicity passes, so READY->LANDED is a tier-B point of **3003 s** (READY->squash 2603 s + squash->flip 400 s), the first git40-seat cycle where the relay can be quoted as a point rather than a bound. 86.68% of that wait is the pre-squash hold, not the flip tail. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note — bounded because the READY-named branch sha (`93825581...`) is pruned in this clone, so the point's start rests on the brief relay alone. Against the predecessor cycle on this seat (filed->done 2865 s, READY->LANDED 1952 s), filed->done grew 1.65x and the hold 1.52x, while probe2->refill-filing repeated near-identically at 190 s (194 s last cycle on git22).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:43Z (D, row-id decode `t_261213044743054431`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Brief-relayed fused SEEN+READY: 2026-12-13T05:16:39Z (B, validates: after filing, before squash); content P at `studies/git40-wave259-landing-1212.md:417-419,426-427`, 2026-12-13
- Landed squash commit `953d2ca`: 2026-12-13T06:00:02Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:06:42Z (B)
- Wave266 sweep window: 2026-12-13T06:05:43Z–06:07:10Z, twenty flips (B, this row's brief allocation list); subject flip +59 s into the 87 s window, position 14 of 20 by brief done order
- Leader zero-open probes: 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:14:16Z (D, row-id decode `t_261213061416e24769`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T06:20:56Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, pruned-object fatal for the READY-named sha `93825581...`, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail and READY line as captured in its landed file (`studies/git40-wave259-landing-1212.md:417-419,424-432`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:06:42Z, fused SEEN+READY 05:16:39Z, sweep window, probes, scoped landed >=1289 (cycle266). A fused second is never split. This cycle the relay second passes the tier-D decode cross-check (filed <= relay <= squash) and is quoted as a labelled tier-B point, never as git-measured.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note (the payload-named sha is pruned, E6), hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:43Z | D | The row existed by this instant; start of the filed->done clock; anchor for the relay cross-check (E4) | When git40 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E4) |
| E3 | Payload CHECK freeze (last self-stated CHECK in the landed file) | Suite tail `5093 passed, 4 skipped, 312 xfailed in 191.63s` at `studies/git40-wave259-landing-1212.md:417-419`, checker-run 2026-12-13 | P | By the squash (E5) the payload's CHECK had run green; the SEEN content existed | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused relay) | Brief relay 2026-12-13T05:16:39Z VALIDATES (B; filed->relay 1736 s, relay->squash 2603 s); content: READY line at `studies/git40-wave259-landing-1212.md:424-427` naming branch `burst/t_261213044743054431` (P) | B + P | A checked READY existed at 05:16:39Z on the hub clock; monotonicity filed<=READY<=squash<=done passes | The subject's own SEEN/READY seconds split, byline, or the sha the hub note named — all NIC |
| E5 | Landed squash commit `953d2ca` | 2026-12-13T06:00:02Z; parent `d26c8425`; 1 file, +465; blob `b855a9d2...` == HEAD blob; ancestor of HEAD | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | READY-named branch sha (payload) | `938255813f97613c4f3336e0a92b05c78f75b8d8` — **pruned object** (`git cat-file -t` fatal this run) | P (named) + M (absence) | The payload froze a READY sha; that object is not verifiable in this clone, so E4's point rests on tier B | That the READY sha equalled the squash parent chain |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:06:42Z; +59 s into the 87 s window 06:05:43Z–06:07:10Z; squash->flip 400 s | B | Flip instant and position 14 of 20; READY->LANDED 3003 s as a B-anchored point | The LANDED note's text/byline |
| E8 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `953d2ca`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX) | A clean first-run verdict over the NIC legs (E2) or the pruned READY object (E6) |
| E9 | Zero-open probes | 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set; +87 s / +264 s after the flip | B | The seat stayed zeroed across both probes | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T06:14:16Z (`t_261213061416e24769` digits); 190 s after probe 2, 454 s after the flip | D | This fill20c row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> fused SEEN+READY (brief relay, validating) | 2026-12-13T04:47:43Z -> 2026-12-13T05:16:39Z | **1736** | 36.63% of filed->done |
| READY -> landed squash | 05:16:39Z -> 06:00:02Z | **2603** | 54.93% of filed->done; 86.68% of READY->LANDED |
| landed squash -> hub LANDED | 06:00:02Z -> 06:06:42Z | **400** | 8.44% of filed->done |
| READY -> LANDED (tier-B point, relay validates) | 05:16:39Z -> 06:06:42Z | **3003** | 63.37% of filed->done |
| filed -> landed squash | 04:47:43Z -> 06:00:02Z | **4339** | 91.56% of filed->done |
| filed -> LANDED (total) | 04:47:43Z -> 06:06:42Z | **4739** | 100% |
| squash -> sweep window start | 06:00:02Z -> 06:05:43Z | **341** | — |
| LANDED -> probe 1 / probe 2 | 06:06:42Z -> 06:08:09Z / 06:11:06Z | **87 / 264** | — |
| probe 2 -> this row filed | 06:11:06Z -> 06:14:16Z | **190** | — |
| LANDED -> this row filed | 06:06:42Z -> 06:14:16Z | **454** | — |

READY->LANDED latency, honestly graded: the subject's own READY second is NIC as a split leg, and the fused relay second is tier B — but this cycle the relay passes the decode cross-check (E1 <= E4 <= E5 <= E7), so **3003 s is quoted as a tier-B point** (2603 s to the git-measured squash + 400 s flip tail), the same grading the subject file applied to its own predecessor (`studies/git40-wave259-landing-1212.md:124-130`, 2026-12-13). The point is weaker than a git-anchored one for one named reason: the READY-named branch object is pruned (E6), so no git clock corroborates the relay start. Identities: 1736 + 2603 = 4339 (filed->squash); 2603 + 400 = 3003 (READY->LANDED); 4339 + 400 = 4739 (filed->LANDED). The sweep window itself spans 87 s (06:05:43Z–06:07:10Z, twenty flips, tier B from the allocation list), and the subject's flip sits +59 s into it — position 14 of 20, late-middle, not an outlier beyond the window; its squash preceded the window by 341 s.

Contrast with the subject's own cycle (tier B+G at `studies/git40-wave259-landing-1212.md:113-134`, 2026-12-13): that row's filed->done was 2865 s with filed->READY 913 s (31.9%), READY->LANDED 1952 s split 1715 s + 237 s, one naming commit. This cycle on the same seat: filed->done 4739 s (1.65x), filed->READY 1736 s (1.90x; 36.63%), READY->squash 2603 s (1.52x; 54.93% of total vs 59.9% prior), squash->flip 400 s (1.69x; 8.44% vs 8.3% prior), one naming commit, probe2->filing 190 s (vs 194 s on git22's wave263 cut, `studies/git22-wave263-landing-1212.md:89`, 2026-12-13). Every leg grew in absolute seconds while the flip leg's share held — growth is in the front and hold legs, not the tail.

## Findings

1. **PASS-EQUIV holds for the landed squash: `953d2ca` blob == HEAD blob for `studies/git40-wave259-landing-1212.md`** (`b855a9d220564f31e71375fdf05f66c96f34167c` both sides; squash ancestor of HEAD). The subject row wrote the wave259 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The brief's fused SEEN+READY relay validates this cycle, and the validation is arithmetic, not trust.** filed 04:47:43Z (D) <= relay 05:16:39Z (B) <= squash 06:00:02Z (M) <= done 06:06:42Z (B): monotonicity passes, so READY->LANDED is a tier-B point (3003 s), not a bound. This is the opposite outcome from wave263 on git22, where the same-shaped relay predated filing by 2199 s and had to be discarded (`studies/git22-wave263-landing-1212.md:100`, 2026-12-13). One subtraction against the row-id decode decides which treatment a cycle gets (E1, E4, E5, E7).

3. **The wait is the pre-squash hold, not the flip.** READY->squash is 2603 s — 86.68% of READY->LANDED and 54.93% of the whole filed->done clock — while squash->flip is 400 s (8.44%). Any single-number "lander latency" quoted as the flip tail understates READY->LANDED 7.5x; quoted as READY->LANDED alone it hides that the queue, not the flush, is the leg to move (E4-E7).

4. **All legs grew against the predecessor cycle; shares moved less.** filed->done 2865 s -> 4739 s (1.65x), front leg 913 s -> 1736 s (1.90x), hold 1715 s -> 2603 s (1.52x), flip 237 s -> 400 s (1.69x). The stall share rose (31.9% -> 36.63%) while the hold share fell (59.9% -> 54.93%) — absolute growth everywhere, dominance still in the hold (E1-E7, contrast above).

5. **First-try is a bounded negative, and the naming-commit count held at 1 — with a pruned-object caveat.** Exactly one commit names `t_261213044743054431` — the squash `953d2ca` — with blob == HEAD and the brief chain naming no FIX note, so no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137`). But the payload's READY-named sha `93825581...` is pruned in this clone (E6), repeating the predecessor's pruned `d32f15a0...` (`studies/git40-wave259-landing-1212.md:96`, 2026-12-13): the READY point cannot be git-corroborated, only blob-corroborated at the squash (E6, E8).

6. **Zero->refill: probes close, filing lag repeats near-identically.** Flip 06:06:42Z (+59 s into the 87 s sweep window, position 14 of 20) -> identical OPEN=0 probes at +87 s and +264 s -> this fill20c row filed at +454 s, with probe2->filing at 190 s — against 194 s on git22's wave263 cut and 194 s in its predecessor cycle (`studies/git22-wave263-landing-1212.md:89,108`, 2026-12-13). The probe->filing leg measures seat-recovery speed independently of lander speed and, at ~190 s across two seats and two cycles, is the most stable leg measured here (E7, E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode and the git squash clock before computing any leg, and grade the relay by the result.** One check (filed <= relay <= squash) passes this cycle (04:47:43Z <= 05:16:39Z <= 06:00:02Z), so READY->LANDED 3003 s is quoted as a labelled tier-B point; the same check refuted wave263's relays and forced bounds there. Pass = point with tier label, fail = named-refuted bound, never a silent average (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Price the hold and the flip as separate legs, never READY->LANDED alone.** READY->squash 2603 s is 86.68% of READY->LANDED while squash->flip is 400 s; the flip tail understates the wait 7.5x and the pooled number hides that the lander queue, not the hub flush, is the leg that grew 1.52x against the predecessor (F3, F4). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Keep the READY-named branch object reachable until landing (or stamp its committer time into the READY note).** The payload-named sha `93825581...` is pruned in this clone — the second consecutive git40 cycle with a pruned READY object — leaving the validating relay with no git corroboration at its start leg (F5, E6). | 4 | 4 | 5 | 4 | 5 | **22** |
| 4 | **Test first-try by blob equality across the naming commits, not by commit count.** One commit names this row (`953d2ca`, blob == HEAD, ancestor); one named the predecessor row; two named the wave256 row on git22 — blob+ancestry reads all as bounded no-FIX where a count detector reads behaviour change. Pruned READY objects (lesson 3) bound the verdict, and the bound is stated (F1, F5). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, per cycle and per seat.** Flip->filing fell to 454 s here with probe2->filing at 190 s, against 194 s on git22 last cycle — near-identical across seats while every lander leg grew 1.5x+. A growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — cross-check every brief-relayed hub second against the row-id filing decode and the git squash clock before computing any leg.** It costs one comparison against numbers the allocation and git already carry, it is decidable today from E1/E4/E5, and this cycle it is what licenses quoting READY->LANDED as a point at all — while last cycle the identical check is what prevented a fabricated 5089 s wait on git22. Lesson 2 is the pricing rule that remains once the relay is graded; it ranks below lesson 1 because lesson 1 decides whether a point or a bound is even available.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill20c brief allocation: git40 subject `t_261213044743054431` done 06:06:42Z, SEEN+READY relay 05:16:39Z [fill25]; sweep window 06:05:43Z–06:07:10Z; probes 06:08:09Z + 06:11:06Z OPEN=0 identical; scoped landed >=1289 cycle266 | 2026-12-13 | data (0d) | E4, E7, E9, F2, F6 |
| S2 | Landed squash `953d2ca5c8ab3654069cd05c312bfd91bef535d0` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry, pruned-object check this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1, F5 |
| S3 | Subject artefact `studies/git40-wave259-landing-1212.md` (the file the subject row wrote; suite tail `:417-419`, READY line `:424-427`, pruned predecessor sha `:96`, stage durations `:113-134`) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, E6, F4, F5 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E8, F5 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4(validation), E10 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave263-landing-1212.md:19,89,100,108` (prior wave's refuted-relay outcome and its 194 s probe->filing legs) | 2026-12-13 | tool (0d) | Contrast, F2, F6 |
| S9 | `datetime` stdlib — leg decomposition, share and monotonicity arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F4 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## FILES

studies/git40-wave266-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave266-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044743054431 --oneline` (1 line: the squash); `git rev-parse 953d2ca:studies/git40-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git40-wave259-landing-1212.md`; `git merge-base --is-ancestor 953d2ca HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave266-landing-1212.md
43
# >= 5 dated sources verified (checker measured pre-append file at 43; final file re-counted after this block)

$ python3 tools/study_freshness_check.py studies/git40-wave266-landing-1212.md
studies/git40-wave266-landing-1212.md: dated=18 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block

$ git log --all --grep=t_261213044743054431 --oneline
953d2ca SL-GOAL study git40-wave259-landing-1212 [fill25] (burst agent git40, row t_261213044743054431)
# exactly one commit names the subject row (the squash); blob == HEAD -> no FIX round (E8)

$ git rev-parse 953d2ca:studies/git40-wave259-landing-1212.md ; git rev-parse HEAD:studies/git40-wave259-landing-1212.md
b855a9d220564f31e71375fdf05f66c96f34167c
b855a9d220564f31e71375fdf05f66c96f34167c
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor 953d2ca HEAD exit 0 (E5, E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 101.01s (0:01:41)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213061416e24769` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git40-wave266-landing-1212.md`). Subject landed sha `953d2ca5c8ab3654069cd05c312bfd91bef535d0` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git40-wave266-landing-1212.md (new — this file only)
