# git2 wave257 landing 1212: subject row t_261213032134ce8798 done 2026-12-13T04:01:47Z — READY->done 1389 s as a point (1149 s READY->squash + 240 s squash->done), first of seven squashes in a 93 s burst, but its relayed READY sha c29195a does not resolve in this clone and four cohort READY relays predate their own filing decode

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git2-wave257-landing-1212` · Seat: git2 · This row: `t_26121304101526152b` (fill7e, cycle257 replacement, filed 2026-12-13T04:10:15Z by row-id decode) · Subject row: `t_261213032134ce8798` (fill2, cycle254 replacement — the row that wrote the predecessor study `studies/git2-wave254-landing-1212.md`; hub done 2026-12-13T04:01:47Z per this row's fill7e brief) · Landed commit in clone: `01ca17567f256e297540148d2dccc8be63f69627` (git-measured, ancestor of `origin/main` and of HEAD at this freeze) · Relayed READY sha: `c29195a63bf2…` (brief-tier; does not resolve in this clone, E5)

FILES: studies/git2-wave257-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git2-wave257-landing-1212.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git2-wave257-landing-1212.md` -> 0 lines, measured this run); no `studies/*wave257*` slug of this seat existed. The fill7e brief allocates this slug to seat git2 alone. (A sibling seat's wave257 file for git42 landed from another row during this run; different slug, different file, no conflict.) No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git2-wave254-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git2-wave257-landing-1212.md` answering one question: seat git2's just-landed row `t_261213032134ce8798` flipped done at 2026-12-13T04:01:47Z in the burst_lander sweep (done_at 2026-12-13T04:01:16Z-04:02:04Z), zeroing git2; leader probes 2026-12-13T04:04:57Z + 04:07:30Z showed OPEN=0 each (identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing and the READY-sha hygiene scan come from `studies/git2-wave254-landing-1212.md` (2026-12-13, the subject row's own payload) and `studies/git48-wave249-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) git2's READY second is relayed this time, so READY->done is a point (1389 s), not wave254's bracket — but the relayed sha `c29195a63bf2…` does not resolve in this clone, so wave249's hygiene test fails here where wave254's subject passed it; (b) the seven-seat sweep ordering is git-measurable (squashes 93 s apart), while four fill23 allocation READY relays predate their rows' filing decode by 1811-1917 s and cannot be pooled.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`, wall freeze `date -u` 2026-12-13T05:14:20Z. Subject landed squash `01ca175` (committer 2026-12-12T22:57:47-05:00 = 2026-12-13T03:57:47Z, parent `6526c772`, 1 file +191, blob `c32839590a3df218c302ff27bc7db9b275954d67` == HEAD's blob for the same path), ancestor of `origin/main`. Relayed builder tip `c29195a63bf21ede4e34869f5a3b2a25d757abf0` and first builder commit `21a45680fbd05cd4fb02a42d518fff161227abef` do not resolve in this clone (`git cat-file -t` -> could not get object info, measured this run); their 2026-12-13T03:37:11Z/03:37:15Z seconds are reader-relayed GitHub API readings, tier P, never pooled. Cohort squashes replayed this run: git8 `d308184` 03:58:18Z, git29 `a9fd428` 03:58:41Z, git16 `3eaa10b` 03:58:52Z, git50 `4957b95` 03:59:00Z, git42 `a8ec925` 03:59:15Z, git17 `1d13db1` 03:59:20Z.
- **PLAN:** (1) stand-down check (above); (2) replay landed squash (resolve, ancestor, parent, stat, blob equality) and test both relayed builder shas for resolvability; (3) grade every chain leg M/B/D/P/NIC with freeze times; (4) compute READY->done decomposition and the seven-seat cohort with stdlib `datetime`; (5) sanity-check every allocation READY relay against its row-id filing decode; (6) run wave249's hygiene test against the relayed sha; (7) score the fleet lesson with criteria stated first; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED decomposed (never pooled with pre-filing relays); first-try stated as a bounded negative; cohort table complete (7 sweep seats); ranked conclusion with winner first; `git status` shows only this studies file added by this row (pre-existing harness `opencode.json` not staged); full suite green.

## Question

Seat git2's subject row `t_261213032134ce8798` — the fill2, cycle254 row that landed `studies/git2-wave254-landing-1212.md` — was flipped done on the hub at 2026-12-13T04:01:47Z, first of the seven seats zeroed by the 04:01:16Z-04:02:04Z burst_lander sweep this brief replaces. This brief, unlike wave254's, relays git2's SEEN+READY second (2026-12-13T03:38:38Z) and sha (`c29195a63bf2…`). What chain legs are repo-provable, what is READY->LANDED, was it first-try, and does the relayed sha survive the hygiene test wave254's subject passed?

Answer: READY->done is a point, 1389 s = 1149 s READY->squash (82.7%) + 240 s squash->done; filed->done is 2413 s. The relayed READY sha does not resolve in this clone (builder branch objects absent; only the landed squash names the row in `--all`), so hygiene fails on resolvability while the landed sha passes all three criteria. First-try is a bounded negative, weaker than wave254's reflog-backed one. Four of the seven cohort allocation lines relay a SEEN+READY second that predates their row's filing decode by 1811-1917 s (it is the audited predecessor row's second, per the wave255 payload titles) — those legs are not pooled.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:21:34Z (D, row-id decode `t_261213032134ce8798`)
- Builder commits (reader-relayed GitHub API, absent in clone): `21a45680` 2026-12-13T03:37:11Z, tip `c29195a6` 2026-12-13T03:37:15Z (P)
- Subject SEEN+READY relayed: 2026-12-13T03:38:38Z, sha `c29195a63bf2…` (B, this row's fill7e brief)
- Landed squash `01ca175`: 2026-12-13T03:57:47Z (M, committer 2026-12-12T22:57:47-05:00)
- Subject hub done (`done_at`): 2026-12-13T04:01:47Z (B, this row's fill7e brief)
- Cohort hub dones (B, same brief): git8 04:01:50Z, git29 04:01:52Z, git16 04:01:55Z, git50 04:01:59Z, git42 04:02:01Z, git17 04:02:04Z (all 2026-12-13)
- Leader zero-open probes (seven seats): 2026-12-13T04:04:57Z + 04:07:30Z, OPEN=0 each (B, this row's fill7e brief)
- This study row filed: 2026-12-13T04:10:15Z (D, row-id decode `t_26121304101526152b`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f`, freeze by `date -u` 2026-12-13T05:14:20Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **P** = reader-relayed GitHub API reading (object absent in this clone); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:21:34Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git2 claimed it (E2) |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git2 (`.superleader/` board data is gitignored, never in clone) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; hub event seconds are dropped in-tree (`burst/supervisor.py:102-106`: `notes_of` keeps only `by`/`note`) |
| E4 | SEEN note (pytest line) | relayed jointly with READY at 2026-12-13T03:38:38Z | B (brief) | A SEEN+READY pair was posted at that second; code order is pytest -> push -> SEEN -> READY (`burst/supervisor.py:537-538`), so SEEN precedes READY within the same relay | A separate SEEN second or the pytest tail text (no SEEN-only second is relayed) |
| E5 | READY note (hub) + builder tip | 2026-12-13T03:38:38Z, sha `c29195a63bf2…` relayed; tip does not resolve in clone (`git cat-file -t c29195a63bf21ede…` -> could not get object info); first builder commit `21a45680…` likewise absent; the landed payload's own READY line names `21a45680…` (`studies/git2-wave254-landing-1212.md:187`), not the relayed tip | B (second+sha relayed) + M (unresolvable here) + P (API seconds 03:37:11Z/03:37:15Z) | The 12-char sha form matches the supervisor writer (`READY %s %s` % sha[:12], `burst/supervisor.py:538`; `superleader/ready_note.py:49-65`) and the land gate's prefix-match (`superleader/land_gate.py:84,110,142`) | That the tip's tree names the row in this clone — the object is absent, so hygiene criteria 2-3 are untestable here (§READY hygiene) |
| E6 | Landed commit = squashed tip | `01ca17567f256e297540148d2dccc8be63f69627`, committer 2026-12-13T03:57:47Z, parent `6526c7721fc8d35e8f1a652f3cb46d854de3f7e0`, 1 file +191, blob `c32839590a3df218c302ff27bc7db9b275954d67`, ancestor of `origin/main` and HEAD; blob == HEAD blob for the same path | M | The content main carries; landed bytes == current bytes (PASS-EQUIV against HEAD) | PASS-EQUIV against the builder tip (tip object absent, E5); any builder-side commit split beyond the two API-read commits (E8) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T04:01:47Z | B (brief) | Flip instant; squash->done = 240 s; first hub done of the seven | The sha the LANDED note quotes (brief quotes none; the only in-clone carrier is `01ca175`, E6) |
| E8 | First-try / FIX rounds | `--all` grep for the subject row id -> exactly 1 object (landed `01ca175`); brief relays no FIX for git2; API reads show 2 builder commits (add + "restate READY sha", P-tier) | M (landed side) + P (builder side), bounded negative | No FIX-round commit landed as a separate object; no second squash names the row | A per-row first-try verdict for the hub chain: builder objects are absent in clone and a hub FIX with no git trace is NIC |
| E9 | Cohort position | 1st of 7 squashes (03:57:47Z; span to git17 03:59:20Z = 93 s) and 1st of 7 hub dones (04:01:47Z; span 17 s); squash->done 240 s is the cohort max (164-240 s) | M + B | The sweep is a lander burst: seven squashes in 93 s, dones compressed into 17 s after a 164-240 s drain | Per-seat READY->done for the four fill23 seats (E10 relay anomaly) |
| E10 | Cohort READY relays + zero->recover | git8 SEEN+READY 03:39:18Z consistent (filed 03:21:35Z decode -> READY 1063 s). git17/git29/git42/git50 relays (03:10:24Z/03:12:17Z/03:11:57Z/03:10:49Z) predate their filing decodes (03:42:21Z/03:42:28Z/03:42:37Z/03:42:44Z) by 1917/1811/1840/1915 s; the identical seconds are the audited predecessor rows' READY seconds in the wave255 payload titles (`studies/git17-wave255-landing-1212.md:1`, `studies/git29-wave255-landing-1212.md:1`, `studies/git50-wave255-landing-1212.md:1`). Probes 04:04:57Z + 04:07:30Z OPEN=0 each (153 s apart); this row filed 165 s after probe 2 | B + D + M (titles) | The four fill23 relays are predecessor seconds, not their own rows' — READY->done pooling across the seven would mix two different rows' clocks. Refill latency probe2->filed = 165 s | The fill23 seats' own READY seconds (not relayed; git16's line relays none at all) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7; P-legs marked)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> first builder commit | 03:21:34Z -> 03:37:11Z | **937 s** | D (E1 + P) |
| first commit -> relayed tip | 03:37:11Z -> 03:37:15Z | **4 s** (the "restate READY sha" commit, per its API subject) | P |
| tip -> SEEN+READY relay | 03:37:15Z -> 03:38:38Z | **83 s** | D (P + B) |
| filed -> READY | 03:21:34Z -> 03:38:38Z | **1024 s** (937+4+83; 91.5% before the first builder commit) | D (E1 + E5-B) |
| READY -> landed squash | 03:38:38Z -> 03:57:47Z | **1149 s** (82.7% of READY->done) | D (E5-B + E6-M) |
| landed squash -> hub done | 03:57:47Z -> 04:01:47Z | **240 s** | D (E6 + E7-B) |
| READY -> done (LANDED) | 03:38:38Z -> 04:01:47Z | **1389 s = 23m09s** (a point, not a bracket) | D (E5-B + E7-B) |
| filed -> done (row age) | 03:21:34Z -> 04:01:47Z | **2413 s = 40m13s** | D (E1 + E7) |

READY->done is a point here because this brief relays git2's READY second — the exact relay wave254's lesson 2 asked for. Its two legs have different owners (READY->squash is lander queue; squash->done is flip drain) and are reported separately, never pooled.

## Cohort — seven seats swept 04:01:16Z-04:02:04Z; squashes 93 s, dones 17 s

Tier M squash columns replayed this run (`git log --all --grep=<row id>` + `git show -s`); tier B done seconds are this row's fill7e brief. Pairs matched by row id inside each squash subject, never by time proximity. READY relays graded per E10: only the two fill2 seats carry an internally consistent own-row READY second.

| Seat | Row id | Landed squash | Squash UTC (M) | Hub done (B) | Squash->done s | READY relay status |
|---|---|---|---|---|---:|---|
| **git2 (subject)** | `t_261213032134ce8798` | `01ca175` | 03:57:47 | 04:01:47 | **240** | own-row point 03:38:38Z, sha relayed (E5) |
| git8 | `t_26121303213526c981` | `d308184` | 03:58:18 | 04:01:50 | 212 | own-row point 03:39:18Z (filed->READY 1063 s) |
| git29 | `t_261213034228eba195` | `a9fd428` | 03:58:41 | 04:01:52 | 191 | relay predates filing by 1811 s (E10) — not pooled |
| git16 | `t_261213034219afc1fc` | `3eaa10b` | 03:58:52 | 04:01:55 | 183 | none relayed |
| git50 | `t_26121303424403ede4` | `4957b95` | 03:59:00 | 04:01:59 | 179 | relay predates filing by 1915 s — not pooled |
| git42 | `t_2612130342378236ee` | `a8ec925` | 03:59:15 | 04:02:01 | 166 | relay predates filing by 1840 s — not pooled |
| git17 | `t_261213034221b26213` | `1d13db1` | 03:59:20 | 04:02:04 | 164 | relay predates filing by 1917 s — not pooled |

Derived cohort numbers (all stdlib, this run): squash span 03:57:47Z-03:59:20Z = 93 s for seven commits; hub-done span 04:01:47Z-04:02:04Z = 17 s (the brief's wider 04:01:16Z-04:02:04Z sweep window includes seats outside this allocation); squash->done 164-240 s, git2 the max despite landing first — the drain reorders nothing (squash order == done order for all seven). Filed->done: the two fill2 seats 2413/2415 s (filed together 03:21:34Z/03:21:35Z), the five fill23 seats 1155-1183 s (filed 03:42:19Z-03:42:44Z) — two filing batches, and within-batch filed->done spreads of 2 s and 28 s. The lander burst, not seat speed, sets the done order.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed; wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| `c29195a63bf2…` (relayed READY tip, E5) | NO (`cat-file -t` -> could not get object info) | untestable (object absent) | untestable (object absent) | **fail — resolvability** |
| `21a45680…` (payload's own READY line, `:187` of the landed wave254 file) | NO (same test) | untestable | untestable | **fail — resolvability** (and it names the predecessor commit, not the relayed tip: the structural self-reference) |
| `01ca17567f25…` (landed squash, E6) | YES | YES (`studies/git2-wave254-landing-1212.md`) | YES (subject names `t_261213032134ce8798`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone (builder branch refs/objects pruned or never fetched here), while the landed squash resolves and carries byte-identical content (blob `c3283959…` == HEAD). Wave254's subject passed only because its branch refs survived in that clone; this row's do not. A reader can verify what landed, never what was READY — from git alone in this clone.

## Findings

**F1 — READY->done is now a point (1389 s), and 82.7% of it is lander queue.** READY->squash 1149 s vs squash->done 240 s. Wave254's lesson 2 (relay the READY second) worked for git2/git8 this cycle: their filed->READY legs (1024/1063 s) and READY->done points (1389/1352 s) are computable. The remaining wait is still the queue leg, and it is the larger leg — reporting READY->done unsplit still hides which owner held the row.

**F2 — The sweep compresses order, not legs.** Seven squashes in 93 s, seven dones in 17 s, order preserved, but squash->done still spans 164-240 s per seat. A done-span of 17 s looks like a 17 s landing; each seat actually waited ~1149-1193 s READY->squash (git2 measured; fill23 READY seconds NIC per E10) before the burst. Burst width measures lander batching, never seat latency.

**F3 — Hygiene regressed on resolvability: neither quoted builder sha resolves in this clone.** Both the brief-relayed tip `c29195a63bf2…` and the payload's self-named `21a45680…` fail `cat-file -t` here, while landed `01ca175` passes all three criteria (§READY hygiene). Wave254's subject passed because its branch refs survived; survival is clone-luck, not a property the relay guarantees. The land gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked against an absent object.

**F4 — First-try is a bounded negative, weaker than wave254's.** In-clone, exactly one object names the subject row (the landed squash); the two builder commits exist only as P-tier API readings (add + restate, 4 s apart — a restate, not a FIX repair). No FIX is relayed and no FIX commit landed. But with builder objects absent, a FIX round that left no landed trace would be invisible here — strictly weaker evidence than wave254's single-commit reflog.

**F5 — Four cohort READY relays are predecessor seconds (1811-1917 s before filing).** For git17/git29/git42/git50 the allocation's SEEN+READY second predates the row-id filing decode and matches the audited row's READY second in their wave255 payload titles (git17/git29/git50 verified verbatim, E10). Any READY->done pooled over the seven would silently mix two rows' clocks for 4 of 7 seats. The sanity check is one subtraction (relay >= filed decode) and it fails loudly.

**F6 — Zero->recover measured again: probes 153 s apart, refill 165 s after probe 2.** Done 04:01:47Z-04:02:04Z (seven seats); probes 04:04:57Z + 04:07:30Z OPEN=0 each, identical zero-set; this row filed 2026-12-13T04:10:15Z (D), 165 s after the second probe. Same stable shape as wave254 (probes 134/128 s apart, filed 138 s after the third; `studies/git2-wave254-landing-1212.md:111`) — refill latency from last probe 138-206 s across three waves.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — allocation lines must pass a filing-decode sanity check before any READY relay is pooled: relayed READY >= row-id filed decode, else label it the predecessor's second.** 4 of 7 lines this cycle relay a second 1811-1917 s before their rows were filed (F5) — every pooled READY->done over this cohort is wrong for the majority of seats. One stdlib subtraction per line (`tests/test_fill23_claim_to_land_1210.py:147-149` decode) at brief-writing time; zero code. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Quote the squash-burst width and per-seat squash->done beside any READY->done: 93 s / 17 s / 164-240 s here.** Done-span alone (17 s) reads as instant landing while the queue leg is 1149 s (F1, F2). One parenthetical per allocation kills the misreading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Split READY->done into READY->squash + squash->done on every relay (1149 + 240 here).** The two legs have different owners (lander queue vs flip drain); the unsplit number attributes the queue's 82.7% to the seat. Wave249's tail+dwell+flush decomposition already names this; the relay format is the remaining gap. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Relay the READY sha in a form a fresh clone can resolve — full 40-char sha plus retained builder refs, or state plainly that only the landed sha will resolve.** Both quoted builder shas fail `cat-file -t` here (F3); wave254's PASS depended on branch-ref survival luck. The land gate re-check (`superleader/land_gate.py:142`) and every future hygiene audit need the object, not the prefix. | 5 | 5 | 4 | 3 | 4 | **21** |
| 5 | **Record probe spacing and probe2->filed refill (153 s, 165 s here) so zero->recover stays comparable across waves.** Three waves now: 138 s, 206 s, 165 s from last probe to refill row (F6). Spacings make "stable zero-set" a measurement, not an impression. | 3 | 4 | 4 | 5 | 4 | **20** |

**Winner: lesson 1 first — sanity-check READY relays against filing decode.** It is the only lesson whose failure already corrupts this cycle's majority data (4 of 7 seats), it costs one subtraction at brief time, and every downstream latency ranking (including lessons 3-4) is unusable until the relayed seconds are known to belong to the row they sit beside. Lesson 2 (23) should ship in the same brief format change; lesson 1 outranks it because a misattributed clock is worse than an unannotated burst.

## Risks

- Hub note seconds for claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, a SEEN-only second, and the LANDED note's quoted sha are NIC (`burst/supervisor.py:102-106` drops event `at`; board data is gitignored). The 03:38:38Z READY second and 04:01:47Z done second are brief-relayed (B-tier); if either is mis-relayed, the 1389 s point moves with it.
- Builder-commit seconds (03:37:11Z/03:37:15Z) and the "restate" subject are P-tier (GitHub API readings by the reader sub-agent); the objects are absent in this clone, so filed->first-commit (937 s) is not re-measurable here.
- First-try is a bounded negative (F4); hub-side FIX rounds would be invisible in-clone.
- The four fill23 READY relays are treated as predecessor seconds on decode arithmetic + three verbatim payload titles (E10); git42's title does not carry its relayed second verbatim, so for git42 the classification rests on the decode contradiction alone (1917 s-class impossibility: READY 1840 s before filing).
- Open counts are B-tier (per-seat OPEN=0 from two probes, identical seven-seat zero-set); no absolute board count is claimed. Scoped landed >=1204 (cycle257) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill7e brief: allocation git2 -> `studies/git2-wave257-landing-1212.md` (subject `t_261213032134ce8798` done 2026-12-13T04:01:47Z, SEEN+READY 2026-12-13T03:38:38Z sha `c29195a63bf2…`); cohort dones git8 04:01:50Z, git29 04:01:52Z, git16 04:01:55Z, git50 04:01:59Z, git42 04:02:01Z, git17 04:02:04Z with their relayed SEEN+READY seconds; probes 2026-12-13T04:04:57Z + 04:07:30Z OPEN=0 each; scoped landed >=1204 (cycle257) | 2026-12-13 | tool (60d) | E4, E5, E7, E9, E10, F6 |
| S2 | Landed squashes replayed this run: git2 `01ca175` 2026-12-13T03:57:47Z (parent `6526c772`, 1 file +191), git8 `d308184` 03:58:18Z, git29 `a9fd428` 03:58:41Z, git16 `3eaa10b` 03:58:52Z, git50 `4957b95` 03:59:00Z, git42 `a8ec925` 03:59:15Z, git17 `1d13db1` 03:59:20Z; `01ca175` ancestor of `origin/main`, blob `c3283959…` == HEAD blob | 2026-12-13 | tool (60d) | E6, E9, cohort, F2 |
| S3 | Builder-shas resolvability measured this run: `git cat-file -t c29195a63bf21ede4e34869f5a3b2a25d757abf0` and `git cat-file -t 21a45680fbd05cd4fb02a42d518fff161227abef` -> could not get object info; `git log --all --oneline --grep=t_261213032134ce8798` -> 1 line (landed only) | 2026-12-13 | tool (60d) | E5, E8, hygiene, F3, F4 |
| S4 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (pytest -> push -> SEEN note -> READY `<branch> <sha12>` note) | 2026-12-13 | tool (60d) | E3, E4, E5, Risks |
| S5 | tool `superleader/land_gate.py:84,110,142` (`decide()`: newest READY decides, sha prefix-match `_prefix_ok`); `superleader/ready_note.py:49-65` (`READY <branch> <sha12>` writer form) | 2026-12-13 | tool (60d) | E5, hygiene |
| S6 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first 12 digits YYMMDDHHMMSS UTC = filing) — subject -> 2026-12-13T03:21:34Z; this row -> 04:10:15Z; cohort fill23 -> 03:42:19Z-03:42:44Z | 2026-12-10 | method (2y) | E1, E10, F5 |
| S7 | `studies/git2-wave254-landing-1212.md` (git2, 2026-12-13) — subject row's own payload: tier table, hygiene PASS, READY payload line at `:187` naming `21a45680…`, bracket [112, 142] s, zero->recover 138 s | 2026-12-13 | method (2y) | E5, hygiene, F6, lessons |
| S8 | Wave255 payload titles replayed this run: `studies/git17-wave255-landing-1212.md:1` (SEEN+READY 03:10:24Z audited row), `studies/git29-wave255-landing-1212.md:1` (03:12:17Z), `studies/git50-wave255-landing-1212.md:1` (03:10:49Z) — identical seconds to this brief's fill23 relays | 2026-12-13 | tool (60d) | E10, F5 |
| S9 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut: 0-of-20 hygiene scan, tail+dwell+flush decomposition, READY-second relay ranking | 2026-12-13 | method (2y) | Hygiene, F1, lesson 4 |
| S10 | tool `tools/study_freshness_check.py:30` — 60-day tool threshold (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10 = 10 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, share, span and pre-filing gap (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git2-wave257-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave257-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave257-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213032134ce8798` (1 line: landed only, E8); `git cat-file -t c29195a63bf21ede4e34869f5a3b2a25d757abf0` (fails: object absent, E5/F3); `git rev-parse 01ca175:studies/git2-wave254-landing-1212.md` == `git rev-parse HEAD:studies/git2-wave254-landing-1212.md`; `git merge-base --is-ancestor 01ca175 origin/main` (rc 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `aa0879d`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave257-landing-1212.md
40
# >=5 dated sources verified (10 sources S1-S10 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git2-wave257-landing-1212.md
studies/git2-wave257-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 21 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --oneline --grep=t_261213032134ce8798
01ca175 SL-GOAL study git2-wave254-landing-1212 [fill2] (burst agent git2, row t_261213032134ce8798)
# exactly 1 object names the subject row in this clone: landed only (E8, F4)
$ git cat-file -t c29195a63bf21ede4e34869f5a3b2a25d757abf0
fatal: git cat-file: could not get object info
# relayed READY tip absent in this clone (E5, F3)
$ git rev-parse 01ca175:studies/git2-wave254-landing-1212.md ; git rev-parse HEAD:studies/git2-wave254-landing-1212.md
c32839590a3df218c302ff27bc7db9b275954d67
c32839590a3df218c302ff27bc7db9b275954d67
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 2 warnings in 140.66s (0:02:20)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121304101526152b` @ `d713f6fdd207fff034fafc76cf36e55d086634ef` — the first commit that carried this file alone (1 file, 194 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (the structural pattern stated in §READY hygiene). CHECK output for the row note is recorded in §CHECK output above. Subject landed commit `01ca17567f256e297540148d2dccc8be63f69627` (git-measured, ancestor of `origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git2-wave257-landing-1212.md (new — this file only)
