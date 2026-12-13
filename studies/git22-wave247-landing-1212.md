# git22 wave247 landing 1212: audited row t_2612122146370a83b4 done 01:44:18Z — fill21 replacement study for seat zeroed by the 01:44–01:45Z sweep wave

Study date: 2026-12-13

Slug: `git22-wave247-landing-1212` · Seat: git22 · Allocation row: `t_26121301520399a330` (SL-GOAL fill21, cycle247 replacement; row-id decode filed 2026-12-13T01:52:03Z) · Subject row: `t_2612122146370a83b4` (SL-GOAL fill10, cycle228 replacement; the row that wrote `studies/git22-wave228-landing-1212.md`; hub done 2026-12-13T01:44:18Z per this row's brief) · Landed sha: `2b88b83cef950eb6351b6c23590d5620d9490912` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git22-wave247-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave228-landing-1212.md:17-22`, 2026-12-12): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit. It is not this row's work and is never staged by it; `git status` at freeze shows only that harness line plus this study file once written.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git22-wave247-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git22-wave247-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (No `*wave247*` file exists in this worktree; the newest landing studies in-tree are wave244.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git44-wave244-landing-1212.md:17` (2026-12-13) and `studies/git22-wave228-landing-1212.md:32-36` (2026-12-12). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave247-landing-1212.md` answering one question: seat git22's just-landed row `t_2612122146370a83b4` — the fill10 subject that wrote `studies/git22-wave228-landing-1212.md` — flipped done at 2026-12-13T01:44:18Z, earliest of the twenty-one-row 01:44:18Z–01:45:19Z sweep (leader probes 01:46:06Z + 01:48:55Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's `studies/git22-wave228-landing-1212.md` (2026-12-12) and the newest sibling `studies/git44-wave244-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's legs were never audited — its payload quotes its own suite tail and READY line but no pickup second, so its 13137 s filed->READY leg (92.12% of filed->done) stays unattributed; (2) the READY->LANDED wait (1124 s) decomposes against a git-measured squash at 893 s, a split the wave228 cut priced for its own subject but not for this row; (3) this is an audit of an audit: the subject wrote the wave228 study, which audited the wave216 row.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df5331888150e7be391e2b932b7100c932c67` (committer 2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z), wall freeze 2026-12-13T02:03:59Z. Git: landing squash `2b88b83cef950eb6351b6c23590d5620d9490912` (committer 2026-12-12T20:40:27-05:00 = 2026-12-13T01:40:27Z; parent `6429788751680ae4e1cd9b8beedadba08cf243eb`; 1 file `studies/git22-wave228-landing-1212.md` +341; blob `ae954398d76afb5dfc83a58b012bb8c16a54e829` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id). `git cat-file -t f442c8c` -> "Not a valid object name" in this clone. Payload-quoted (tier P): subject suite tail `5093 passed, 4 skipped, 312 xfailed in 129.73s` at `studies/git22-wave228-landing-1212.md:329` and its READY line `READY burst/t_2612122146370a83b4 f442c8c` at `:341`. Brief relays (tier B): fused SEEN+READY 01:25:34Z, LANDED/done 01:44:18Z; sweep window 01:44:18Z–01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0; scoped landed >=1074 (cycle247). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, diff stat, blob equality, single-commit negative for FIX, READY-sha resolvability); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the fused-relay bound honest; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file. No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced with its bound, only this file added, full suite green with its last line carried into the result.

## Question

Seat git22's subject row `t_2612122146370a83b4` — the fill10 row that wrote `studies/git22-wave228-landing-1212.md` — was flipped done on the hub at 2026-12-13T01:44:18Z, the earliest flip of the twenty-one-row sweep window 01:44:18Z–01:45:19Z that zeroed the wave247 seats (leader probes 01:46:06Z and 01:48:55Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (01:25:34Z) and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `2b88b83cef950eb6351b6c23590d5620d9490912`, ancestor of HEAD, blob-equal). READY->LANDED is at most 1124 s at brief tier (the fused relay second bounds it: `0 s < READY->LANDED <= 1124 s`), decomposing at the relay point into relay->squash 893 s (79.4%, git-anchored) + squash->flip 231 s (20.6%). First-try is a bounded negative for FIX: exactly one commit names the row and the brief chain names no FIX note. The dominant leg is the unattributed one: filed->READY is 13137 s (92.12% of the 14261 s filed->done total) with no claim, mirror, pulse or pickup second quoted anywhere, so it cannot be read as builder work time.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T21:46:37Z (D, row-id decode `t_2612122146370a83b4`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Fused SEEN+READY, sha `f442c8c`: 2026-12-13T01:25:34Z (B relay second; content P at `studies/git22-wave228-landing-1212.md:329,341`, 2026-12-12)
- Landed squash commit `2b88b83`: 2026-12-13T01:40:27Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:44:18Z (B)
- Wave247 sweep window: 2026-12-13T01:44:18Z–01:45:19Z, twenty-one flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T01:52:03Z (D, row-id decode `t_26121301520399a330`)
- This worktree HEAD: `325df5331888150e7be391e2b932b7100c932c67` (committer 2026-12-13T02:01:05Z); wall freeze 2026-12-13T02:03:59Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity, ancestor-of-HEAD, the one-commit `--all --grep` count for the subject row id, READY-sha unresolvability, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110-115` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail and READY line as captured in its landed file (`studies/git22-wave228-landing-1212.md:329,341`, 2026-12-12). These survive because the payload froze them; the builder branch/sha themselves are gone from this clone.
- **B (brief-relayed hub tier):** fused SEEN+READY second 01:25:34Z, hub done 01:44:18Z, sweep window, probes, scoped landed >=1074 (cycle247). A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, separate SEEN and READY seconds, READY byline, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T21:46:37Z | D | The row existed by this instant; start of the filed->done clock | When git22 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->READY (see E3) |
| E3 | SEEN+READY (fused), sha `f442c8c` | 2026-12-13T01:25:34Z (B); content: suite tail at `studies/git22-wave228-landing-1212.md:329`, READY line at `:341` (P) | B + P | A checked READY existed by the fused second; the payload froze its green tail (`5093 passed, 4 skipped, 312 xfailed in 129.73s`) and its branch+sha declaration | The separate SEEN/READY seconds or byline; the sha's tree/blob (E7) |
| E4 | Landed squash commit `2b88b83cef95` | 2026-12-13T01:40:27Z; parent `64297887`; 1 file, +341; blob `ae954398...` == HEAD blob; ancestor of HEAD | M | The content main carries; relay->squash = 893 s (B->M derived) | The hub READY/LANDED note texts |
| E5 | Hub LANDED flip (`done_at`) | 2026-12-13T01:44:18Z; earliest flip of the 01:44:18Z–01:45:19Z window | B | Flip instant; squash->flip 231 s (M->B derived); READY->LANDED <= 1124 s (B bound) | The LANDED note's text/byline |
| E6 | First-try / FIX rounds | 1 commit in `--all` names the row; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY (the gate at `superleader/land_gate.py:110-115` holds on a post-READY FIX) | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E7 | READY sha resolvability | `git cat-file -t f442c8c` fails in this clone | M | READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier with its bound | Whether the sha exists on the hub / a pruned branch |
| E8 | Zero-open probes | 01:46:06Z + 01:48:55Z, OPEN=0 each, identical zero-set | B | The seat stayed zeroed across both probes (108 s / 277 s after the flip) | Leader intent or other seats' rows (out of scope) |
| E9 | Refill row filed | 2026-12-13T01:52:03Z (`t_26121301520399a330` digits) | D | This fill21 row existed 465 s after the flip, 188 s after probe 2; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E10 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, unstaged | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> fused SEEN+READY relay | 2026-12-12T21:46:37Z -> 2026-12-13T01:25:34Z | **13137** | 92.12% of filed->done |
| relay -> landed squash | 01:25:34Z -> 01:40:27Z | **893** | 79.4% of READY->done point |
| landed squash -> hub LANDED | 01:40:27Z -> 01:44:18Z | **231** | 20.6% of READY->done point |
| READY->LANDED (brief clock, fused bound) | 01:25:34Z -> 01:44:18Z | **<= 1124** | — |
| filed -> LANDED (total) | 21:46:37Z -> 01:44:18Z | **14261** | 100% |
| LANDED -> probe 1 / probe 2 | 01:44:18Z -> 01:46:06Z / 01:48:55Z | **108 / 277** | — |
| probe 2 -> this row filed | 01:48:55Z -> 01:52:03Z | **188** | — |
| LANDED -> this row filed | 01:44:18Z -> 01:52:03Z | **465** | — |

READY->LANDED latency, honestly graded: the relay second is fused SEEN+READY, so the point value **1124 s (18 m 44 s)** holds only if the relay names the READY second; if it names the SEEN second the true wait is strictly smaller. Bound: **0 s < READY->LANDED <= 1124 s**. The git-anchored split at the relay point is relay->squash 893 s + squash->flip 231 s = 1124 s; quoting the 231 s flip lag alone as "READY->LANDED" would understate the bound 4.9x. The sweep window itself spans 61 s (01:44:18Z–01:45:19Z, twenty-one flips, tier B from the allocation list), so the subject's flip is the window's first instant, not a lone outlier.

## Findings

1. **PASS-EQUIV holds for the landed squash: `2b88b83` blob == HEAD blob for `studies/git22-wave228-landing-1212.md`** (`ae954398d76afb5dfc83a58b012bb8c16a54e829` both sides, ancestor of HEAD). The subject row wrote the wave228 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E4).

2. **The READY->LANDED wait sits mostly before the squash, not after it.** At the relay point: 893 s to the squash (79.4%) vs 231 s from squash to flip (20.6%). The lander's queue/commit leg, not the flip leg, dominates this row's landing latency; a metric that reads only squash->flip would report this landing as ~5x faster than the READY wait the builder actually sat through (E3-E5).

3. **The dominant leg of the whole cycle is the least attributed.** filed->READY = 13137 s (92.12% of filed->done), yet claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE and pickup seconds are all NIC here (E2). The payload froze the suite tail and READY line (`studies/git22-wave228-landing-1212.md:329,341`) but no pickup second — unlike its own subject, whose pickup was reflog-captured as tier P/R in the wave228 cut. Pooling this 13137 s into "builder time" would misprice the seat; it is queue + work + unattributed legs, in unknown proportions.

4. **First-try is a bounded negative, with the opacity caveat kept attached.** Exactly one commit in `--all` names `t_2612122146370a83b4` and the brief chain names no FIX note, so there is no FIX round after READY (consistent with `superleader/land_gate.py:110-115` holding on a post-READY FIX). But the verdict is bounded to git + brief + payload carriers over a chain whose early legs are NIC (E2, E6); "first-try" must not be pooled with clean-run rows whose legs are fully stamped.

5. **READY->LANDED stays brief-tier because the READY sha is not in this clone.** `f442c8c` fails `git cat-file -t`; relay->squash 893 s and squash->flip 231 s are derivable, but blob equivalence of the READY sha cannot be re-proven from this worktree. The honest form is "READY->LANDED <= 1124 s (B bound); relay->squash 893 s + squash->flip 231 s (B+M)" (E3, E5, E7).

6. **Zero->refill is fast and measurable.** Flip 01:44:18Z (first of the 61 s sweep window) -> identical OPEN=0 probes at +108 s and +277 s -> this fill21 row filed at +465 s (188 s after probe 2). The probe->filing leg (188 s) measures seat-recovery speed independently of lander speed and is two orders below the unattributed filed->READY leg (E8, E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — decompose READY->LANDED at the squash and quote the fused bound.** Report relay->squash and squash->flip as separate legs and, for a fused SEEN+READY relay, `0 s < READY->LANDED <= 1124 s` as the bound. This cycle: 893 s (79.4%) sat in the lander queue before the squash; the 231 s flip lag alone understates the builder's wait 4.9x (F2, F5). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Capture a pickup second in every payload.** The subject payload froze its suite tail and READY line but no branch-creation/pickup instant, leaving 13137 s (92.12% of filed->done) unattributed. One reflog/pickup line at READY time (as the wave228 subject did, tier P/R) makes the next cycle's largest leg decidable (F3). | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Keep first-try verdicts bounded and bucketed.** "One commit names the row, no FIX named" proves no FIX round on git+brief+payload carriers; it does not prove a clean run over NIC early legs. Keep three buckets — clean first-try, FIX-round, leg-opaque — and never pool the third into first-try rates (F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep READY->LANDED at its measured tier when the READY sha is unresolvable.** `f442c8c` is absent in this clone, so the READY leg stays B-tier-bounded while relay->squash (893 s) and squash->flip (231 s) carry their mixed tiers on the line; never relabel one as the other (F5). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Identical OPEN=0 probes at +108 s/+277 s and the refill row filed at +465 s (188 s after probe 2) measure seat-recovery speed independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — decompose READY->LANDED at the squash and quote the fused bound.** It costs nothing (the three timestamps already exist on the row), it is decidable today from E3-E5, and it reverses the obvious wrong conclusion from the 231 s flip lag alone.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill21 brief allocation: git22 subject `t_2612122146370a83b4` done 01:44:18Z, SEEN+READY 01:25:34Z [fill10]; sweep window 01:44:18Z–01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0 identical; scoped landed >=1074 cycle247 | 2026-12-13 | data (0d) | E3, E5, E8, F6 |
| S2 | Landing squash `2b88b83cef950eb6351b6c23590d5620d9490912` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E4, E6, E7, F1 |
| S3 | Subject artefact `studies/git22-wave228-landing-1212.md` (the file the subject row wrote; Study date line `:3`, suite tail `:329`, READY line `:341`) | 2026-12-12 | tool (1d) | Subject identity, E3, F1, F3 |
| S4 | `studies/git44-wave244-landing-1212.md` — newest sibling wave244 freeze/provenance method in this tree | 2026-12-13 | tool (0d) | Method template |
| S5 | `studies/git9-wave241-landing-1212.md` — wave241 fill20 sibling method (freeze times, provenance key) | 2026-12-13 | tool (0d) | Method template |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, validated 2026-12-10 | 2026-12-10 | method (3d) | E1, E9 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E3 |
| S8 | `superleader/land_gate.py:110-115` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E6, F4 |
| S9 | `tools/study_freshness_check.py:4-6,30` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and share arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2, F3 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S10 is proven math, named and excluded per the brief.

## FILES

studies/git22-wave247-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave247-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612122146370a83b4 --oneline` (1 line); `git rev-parse 2b88b83cef95:studies/git22-wave228-landing-1212.md` == `git rev-parse HEAD:studies/git22-wave228-landing-1212.md`; `git merge-base --is-ancestor 2b88b83cef95 HEAD` (exit 0); `git cat-file -t f442c8c` (fails in this clone, E7)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:07:42Z at HEAD `325df53`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave247-landing-1212.md
39
# >= 5 dated sources verified (checker measured pre-append file at 37; final file re-counted at 39 after this block)

$ python3 tools/study_freshness_check.py studies/git22-wave247-landing-1212.md
studies/git22-wave247-landing-1212.md: dated=18 oldest=2026-12-10 reference=2026-12-13
# exit 0; final file re-run after this block (checker measured dated=16 pre-append; this block adds dated lines)

$ git log --all --grep=t_2612122146370a83b4 --oneline
2b88b83 SL-GOAL study git22-wave228-landing-1212 [fill10] (burst agent git22, row t_2612122146370a83b4)
# exactly one commit names the subject row -> no FIX round (E6)

$ git rev-parse 2b88b83cef95:studies/git22-wave228-landing-1212.md ; git rev-parse HEAD:studies/git22-wave228-landing-1212.md
ae954398d76afb5dfc83a58b012bb8c16a54e829
ae954398d76afb5dfc83a58b012bb8c16a54e829
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t f442c8c -> fatal: Not a valid object name (E7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 159.71s (0:02:39)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121301520399a330` @ `325df53` (HEAD at this row's freeze; this worktree's only staged file is `studies/git22-wave247-landing-1212.md`). Subject landed sha `2b88b83cef950eb6351b6c23590d5620d9490912` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git22-wave247-landing-1212.md (new — this file only)
