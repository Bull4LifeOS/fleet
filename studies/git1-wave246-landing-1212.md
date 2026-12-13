# git1 wave246 landing 1212: subject row t_26121300225256b51c done 2026-12-13T01:27:28Z — READY->LANDED 275 s as a point (143 s READY->commit + 132 s commit->flip), position 1 of 3 in the sweep, brief-relayed READY sha 37e6340d9a5d absent in clone

Study date: 2026-12-13

Slug: `git1-wave246-landing-1212` · Seat: git1 · This row: `t_2612130136423d7a84` (SL-GOAL fill3g, cycle246 replacement; filed 2026-12-13T01:36:42Z by row-id decode) · Subject row: `t_26121300225256b51c` (fill7d, cycle240 replacement — the row that wrote `studies/git1-wave240-landing-1212.md`; hub done 2026-12-13T01:27:28Z per this row's brief allocation; SEEN+READY 2026-12-13T01:22:53Z sha `37e6340d9a5d` per the same allocation) · Landed commit in clone: `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git1-wave246-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git1-wave246-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git1-wave246-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git21-wave246-landing-1212.md` is a different seat's slug; the
subject payload `studies/git1-wave240-landing-1212.md` is the landed work
being audited, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this
row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent,
the same absence recorded in-tree at `studies/git21-wave246-landing-1212.md:17`.
Per that precedent the note ships inside the deliverable and the operative
checks are the brief CHECK, the freshness tool and the full suite; no claim
is made that the named door test passes.

- **ASKS:** One new file `studies/git1-wave246-landing-1212.md` auditing
  seat git1's just-landed row `t_26121300225256b51c` (done 2026-12-13T01:27:28Z,
  zeroing the seat; leader probes 01:31:58Z + 01:34:26Z OPEN=0 each): its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with
  row ids + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof and scored ranked lessons come from the sibling
  `studies/git21-wave246-landing-1212.md` (2026-12-13) and the latest cut
  `studies/git48-wave249-landing-1212.md` (2026-12-13); same-seat precedent
  is the subject payload itself, `studies/git1-wave240-landing-1212.md`.
  Gaps only this file fills: (1) unlike the git21 allocation beside it,
  this allocation quotes a SEEN+READY second and sha for git1, so
  READY->LANDED is a measured point here, not a bound — the two seats must
  not be pooled; (2) that quoted READY sha (`37e6340d9a5d`) does not
  resolve in this clone, the third measured wave of the same hygiene
  fault; (3) this row landed first of three in one lander pass, so its
  lags carry the opposite sweep offset to git21's.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer
  2026-12-13T02:41:29Z). Git (tier M): landing commit `f9caf16d` (author ==
  committer, 2026-12-13T01:25:16Z; parent `515968e3`; 1 file, 213
  insertions, `studies/git1-wave240-landing-1212.md`; blob `0747c345`
  equals HEAD's and `main`'s blob for that path; ancestor of HEAD and of
  `main`; exactly one commit in `--all` names the subject row id;
  `git cat-file -t 37e6340d9a5d` -> exit 128, no `burst/t_26121300225256b51c`
  ref in this clone). Brief relays (tier B): SEEN+READY 01:22:53Z sha
  `37e6340d9a5d`; hub done 01:27:28Z; leader zero-open probes 01:31:58Z +
  01:34:26Z, OPEN=0 each; scoped landed >=1053 (cycle246). No
  claim/BURST-404 or BRIEF-MIRROR/AGENT-PULSE second is quoted for this
  row, so those legs are NIC (ordering only). Intervals derived with
  stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  and sweep neighbours (resolve, parent chain, diff, blob equality,
  single-commit negative for FIX, READY-sha resolve test); (3) decode
  both row ids and compute every leg with stdlib `datetime`; (4) price
  sweep position (git1/git4/git21 in one pass) and the wave240 rule-1
  adoption on this allocation; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED
  sha with READY->LANDED as a labelled point split into its two legs;
  ranked conclusion first = do first; only this file added; full suite
  green.

## Question

Seat git1's subject row `t_26121300225256b51c` — the fill7d row that wrote
`studies/git1-wave240-landing-1212.md` — was flipped done on the hub at
2026-12-13T01:27:28Z, zeroing the seat (leader probes 01:31:58Z and
01:34:26Z, OPEN=0 each). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does
this land teach the fleet?

Answer: READY->LANDED is a measured point, 275 s = 143 s (READY->landed
commit) + 132 s (commit->hub flip), because this allocation quotes the
SEEN+READY second for git1 — unlike the neighbouring git21 allocation,
whose latency stays a bound. The landed commit (`f9caf16d`) carries the
bytes and is blob-equal to HEAD and `main`; the quoted READY sha
(`37e6340d9a5d`) does not resolve in this clone. The row landed first of
three commits in one lander pass (git1 01:25:16Z, git4 01:25:20Z, git21
01:25:22Z). First-try is a bounded negative for FIX at row level. 92.9%
of the row's filed->LANDED life sits before READY, in legs this
allocation still does not carry.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T00:22:52Z (D, row-id decode `t_26121300225256b51c`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row in the allocation (B ordering only, NIC seconds)
- Hub SEEN+READY (brief relay): 2026-12-13T01:22:53Z sha `37e6340d9a5d` (B; sha absent in clone, M-negative below)
- Landed commit `f9caf16d`: 2026-12-13T01:25:16Z (M, committer 2026-12-12T20:25:16-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:27:28Z (B)
- Leader zero-open probes: 2026-12-13T01:31:58Z and 2026-12-13T01:34:26Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T01:36:42Z (D, row-id decode `t_2612130136423d7a84`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or
row-id decode; **NIC** = not in this clone / not quoted, named and never
filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T00:22:52Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->READY leg below | When git1 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T01:22:53Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | hub: 2026-12-13T01:22:53Z sha `37e6340d9a5d` (allocation); subject payload carries no own sha stanza, defers to the row note (`studies/git1-wave240-landing-1212.md:209-213`) | B (hub at, sha) + A (payload text M in blob) | The hub second makes READY->LANDED a point (E7); the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:49-65`) | That `37e6340d9a5d` resolves here: `git cat-file -t` -> exit 128 this run; no `burst/t_26121300225256b51c` ref survives — the gate's prefix-match (`superleader/land_gate.py:139-145`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993`, committer 2026-12-13T01:25:16Z, parent `515968e3`, author == committer, 1 file +213, ancestor of HEAD and of `main`, blob `0747c345` == HEAD == `main` | M | The content `main` carries; PASS-EQUIV (landed bytes == HEAD bytes == `main` bytes); position input for E9 | The push second itself; the builder's pre-rebase bytes (the branch tip is absent, E5) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T01:27:28Z | B | Flip instant; READY->LANDED = 275 s as a point (143 + 132, §Derived intervals); position 1 of 3 | The sha the LANDED note quotes (the allocation quotes none for LANDED; the only in-clone candidate carrying the file is `f9caf16d`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121300225256b51c` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative: no FIX round after READY at row level (the land gate holds on a post-READY FIX, `superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here |
| E9 | Sweep neighbours in the same pass | git1 `f9caf16d` 01:25:16Z (parent `515968e3`), git4 `cfb1f5a9` 01:25:20Z (parent `f9caf16d`), git21 `d70e0c04` 01:25:22Z (parent `cfb1f5a9`); hub dones 01:27:28Z / 01:27:30Z / 01:27:32Z | M + B | One lander pass landed three rows in a consecutive parent chain: commits span 6 s, flips span 4 s, this row first in both orders; span difference -2 s | Any of the three rows' individual speed (only git1's READY second is quoted beside this row in its own allocation; git21's stays a bound, `studies/git21-wave246-landing-1212.md:87`) |
| E10 | Zero-open probes + refill | probes 01:31:58Z + 01:34:26Z OPEN=0; this row filed 01:36:42Z | B + D | Seat zeroed; probes at +270 s / +418 s after the flip; refill filed +554 s after the flip, 136 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | Wave240 rule-1 adoption check | Subject payload ranked lesson 1: carry claim/mirror/SEEN/READY-at-by-sha/LANDED-sha-at in every fill allocation (`studies/git1-wave240-landing-1212.md:160-167`); this allocation quotes SEEN+READY second+sha, no claim/mirror seconds, no LANDED sha | B + A | Partial adoption, measured per leg: the READY leg the wave240 subject lacked is now carried for git1; claim/mirror/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> SEEN+READY | 00:22:52Z -> 01:22:53Z (2026-12-13) | **3601** |
| READY -> landed commit | 01:22:53Z -> 01:25:16Z | **143** |
| landed commit -> hub LANDED | 01:25:16Z -> 01:27:28Z | **132** |
| READY -> LANDED (point) | 01:22:53Z -> 01:27:28Z | **275** (143 + 132, identity closes) |
| filed -> landed commit | 00:22:52Z -> 01:25:16Z | **3744** |
| filed -> LANDED (total) | 00:22:52Z -> 01:27:28Z | **3876** |
| sweep: this commit -> git21 commit | 01:25:16Z -> 01:25:22Z | **6** |
| sweep: this hub done -> git21 hub done | 01:27:28Z -> 01:27:32Z | **4** |
| LANDED -> probe 1 / probe 2 | 01:27:28Z -> 01:31:58Z / 01:34:26Z | **270 / 418** |
| probe 1 -> probe 2 | 01:31:58Z -> 01:34:26Z | **148** |
| probe 2 -> this row filed | 01:34:26Z -> 01:36:42Z | **136** |
| LANDED -> this row filed | 01:27:28Z -> 01:36:42Z | **554** |

filed->READY is 3601 / 3876 = 92.9% of filed->LANDED. READY->commit is
143 / 275 = 52.0% of READY->LANDED and commit->flip 132 / 275 = 48.0% —
near-equal legs with different owners (push/rebase/queue before the
commit exists on `main`; flip drain after it), reported separately,
never pooled. The 3601 s before READY bundles claim, mirror recovery,
build and pytest; its interior legs are NIC (E2, E3), so no split is
invented from neighbours.

## Findings

1. **PASS-EQUIV holds for the landed squash: `f9caf16d` blob == HEAD blob
   == `main` blob for `studies/git1-wave240-landing-1212.md`**
   (`0747c345c36f2ef075344b228cf44438f8cac6a8` all three sides) and
   `f9caf16d` is an ancestor of HEAD and of `main`. One commit in `--all`
   names the subject row; what `main` carries is what this row landed (E6).

2. **READY->LANDED is a point here (275 s) — and a bound for the
   neighbouring git21 seat in the same pass.** This allocation quotes
   SEEN+READY 01:22:53Z for git1; the git21 allocation quotes none, so
   git21's latency is honestly [130, 9694] s
   (`studies/git21-wave246-landing-1212.md:87`). Quoting one form for
   both seats, or borrowing git1's READY for git21 (279 s to its flip),
   would invent a number. The grade travels with the allocation line,
   not with the wave (E5, E7, E9).

3. **The quoted READY sha does not resolve in this clone.** `37e6340d9a5d`
   (brief-relayed) fails `git cat-file -t` (exit 128, measured this run)
   and no `burst/t_26121300225256b51c` ref survives; the subject payload
   itself carries no own sha stanza (E5). Wave249 measured the same
   fault cohort-wide (0 of 20 payloads honest,
   `studies/git48-wave249-landing-1212.md:118`); this seat's line adds a
   fourth measured instance, not a repeat of the same rows.

4. **First-try is a bounded negative at row level.** Exactly one commit
   names `t_26121300225256b51c` and the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). Hub-side FIX notes are NIC; a
   FIX with no new commit would be invisible here (E8).

5. **92.9% of row life is pre-READY and still unstamped in its interior.**
   filed->READY 3601 s against READY->LANDED 275 s. Inside it sit claim
   (NIC, E2), mirror recovery (NIC, E3), build and pytest — none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror second (E11).

6. **The lander landed this row first in a three-commit consecutive
   pass.** Parent chain `515968e3` -> `f9caf16d` (git1) -> `cfb1f5a9`
   (git4) -> `d70e0c04` (git21); commits span 6 s, hub flips span 4 s
   (span difference -2 s). In a sweep, second-level lag differences
   measure pass position, not builder or lander speed (E9).

7. **Zero->refill measured again.** LANDED 01:27:32Z is git21's flip;
   this seat's flip 01:27:28Z -> probes OPEN=0 at +270 s and +418 s ->
   this fill3g row filed at +554 s (136 s after probe 2). The
   probe->filing leg is the queue metric, independent of the subject
   row's life (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more
evidence; **M** = measurable for the next similar wave; **D** = decidable
from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave's relayed sha `37e6340d9a5d` fails `cat-file` (E5); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `f9caf16d`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted the READY leg for git1 (second+sha quoted, E11) but claim/mirror stay NIC and LANDED sha had to be git-measured. 92.9% of row life is pre-READY (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners.** Here 143 s vs 132 s (near-equal, F2); on the wave249 subject 1500 s vs 207 s. Pooling into one "READY->LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Three commits in 6 s, flips in 4 s, span difference -2 s, this row first in both orders (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +270 s/+418 s, refill filed 136 s after probe 2 (E10). That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after
three measured waves.** Relaying more shas (lesson 2) cannot fix a sha
that is pruned on landing; only the resolve+tree+row check makes the
chain falsifiable in CI instead of in studies. Lesson 2 is the zero-code
half and should ship with the next brief regardless.

## Risks

- The SEEN+READY second is brief-relayed (B-tier). If that relay names
  the SEEN second rather than READY, the 275 s point overstates
  READY->LANDED by the SEEN->READY gap — same-second by construction
  (`burst/supervisor.py:537-538`), so the bias is sub-second to seconds.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching
  them (3601 s, 3876 s) inherits that grade.
- `37e6340d9a5d` is absent in *this* clone at this freeze (exit 128);
  no universal claim is made about other clones.
- The 143 s READY->commit leg bundles push, rebase-by-lander and queue;
  the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be
  invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from two probes 148 s apart);
  no absolute board count is claimed. Scoped landed >=1053 (cycle246)
  is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within
2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill3g brief allocation: git1 subject `t_26121300225256b51c` done 01:27:28Z, SEEN+READY 01:22:53Z sha `37e6340d9a5d`; probes 01:31:58Z + 01:34:26Z OPEN=0; scoped landed >=1053 (cycle246) | 2026-12-13 | data (0d) | E4, E5, E7, E10 |
| S2 | Landed commit `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993` and sweep neighbours `cfb1f5a9` (git4, parent `f9caf16d`), `d70e0c04` (git21, parent `cfb1f5a9`); `git show`/`cat-file`/blob replay this run at HEAD `fead2d08` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F6 |
| S3 | Subject payload `studies/git1-wave240-landing-1212.md` — what landed; its ranked rule 1 (:160-167) and its sha-deferral (:209-213) | 2026-12-13 | tool (0d) | E5, E11, F5 |
| S4 | Sibling `studies/git21-wave246-landing-1212.md` — same pass, git21's READY bound and the git1 sha quote for git1 only (:21, :87, :115) | 2026-12-13 | tool (0d) | E9, F2, F6 |
| S5 | `studies/git48-wave249-landing-1212.md` — READY-sha hygiene scan (0 of 20, :118), tail/dwell/flush and span-difference method | 2026-12-13 | method (0d) | F3, lesson 1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S10 | `studies/ready-to-landed-latency-1210.md` — READY-to-LANDED bounds discipline; last commit 2026-12-10 | 2026-12-10 | tool (3d) | F2 reading discipline |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold
at 2026-12-13 (oldest 2026-12-08); S12 is proven math, named and
excluded per the brief.

## FILES

studies/git1-wave246-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave246-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave246-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121300225256b51c --oneline` (1 line); `git rev-parse f9caf16d:studies/git1-wave240-landing-1212.md` == `git rev-parse HEAD:studies/git1-wave240-landing-1212.md` == `git rev-parse main:studies/git1-wave240-landing-1212.md`; `git merge-base --is-ancestor f9caf16d HEAD` and `--is-ancestor f9caf16d main` (exit 0); `git cat-file -t 37e6340d9a5d` (fails, exit 128)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:03:57Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave246-landing-1212.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git1-wave246-landing-1212.md
studies/git1-wave246-landing-1212.md: dated=23 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121300225256b51c --oneline
f9caf16 SL-GOAL study git1-wave240-landing-1212 [fill7d] (burst agent git1, row t_26121300225256b51c)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse f9caf16d:studies/git1-wave240-landing-1212.md ; git rev-parse HEAD:studies/git1-wave240-landing-1212.md ; git rev-parse main:studies/git1-wave240-landing-1212.md
0747c345c36f2ef075344b228cf44438f8cac6a8
0747c345c36f2ef075344b228cf44438f8cac6a8
0747c345c36f2ef075344b228cf44438f8cac6a8
# PASS-EQUIV: landed blob == HEAD blob == main blob (F1); merge-base --is-ancestor HEAD and main both exit 0

$ git cat-file -t 37e6340d9a5d ; echo exit=$?
fatal: Not a valid object name 37e6340d9a5d
exit=128
# brief-relayed READY sha absent in clone (E5, F3) — the red proof for lesson 1

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 137.11s (0:02:17)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130136423d7a84` @ `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
(HEAD at this row's freeze; this READY line lands in the follow-up commit
that carries this file, so the line and the sha it names are never the
same object — F3's structural pattern, stated rather than hidden).
Subject landed sha `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993`
(git-measured, ancestor of HEAD and of `main`, blob-equal). The
pre-existing `opencode.json` modification (present before this row's
first edit) is harness-written environment config outside this row's
brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git1-wave246-landing-1212.md (new — this file only)
