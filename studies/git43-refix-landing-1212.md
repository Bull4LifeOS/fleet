# Own re-FIXed wave-18 update lands in the 01:27Z wave: LANDED 2026-12-12T01:27:34Z -> seat zero at the 2026-12-12T01:32:52Z probe

Study date: 2026-12-12
Row: t_261212013328f73331 (git43, SL-GOAL fill17, cycle119 replacements)
Slug: studies/git43-refix-landing-1212.md
Subject row: t_261212004851832a99 (git43, own-refixed-wave18-update, landed
2026-12-12T01:27:34Z per this row's brief allocation; commit 5489719)
Census freezes (hub claims, from this row's brief): wave window
2026-12-12T01:26:49Z to 2026-12-12T01:27:42Z (25 flips in 53 s); leader probe
2026-12-12T01:32:52Z (OPEN=0 for git43); cycle119 census state: 26 READY rows
from 2026-12-12T01:03Z to 2026-12-12T01:11Z still awaiting lander verdicts,
7 HELP-blocked rows still blocked (evidence only, see Scope note).
Repo freeze (this measurement): HEAD 73d19559f212892c985e7a4aca96bf4cb9c04d9e,
committer 2026-12-11T20:52:47-05:00 = 2026-12-12T01:52:47Z.

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: trace my own re-FIX recovery chain to landing. Generation 1:
  subject row t_261211022222e57a69 FIX 2026-12-11T05:09:19Z -> re-READY
  2026-12-11T05:19:00Z -> LANDED 2026-12-11T05:28:13Z. Generation 2: my
  update row t_261212004851832a99 landed 2026-12-12T01:27:34Z inside a
  25-flip wave. Which legs are repo-measured, which are brief-relayed, and
  what refill rule follows when the seat reads zero again at
  2026-12-12T01:32:52Z.
- BEST: Winner: Option A — publish the two-generation chain as labelled
  legs (repo commits measured here, hub wave/probe instants labelled
  brief-relayed), carrying the generation-1 leg triple by citation and
  measuring only generation 2's new legs. The commit-to-LANDED legs
  (193 s generation 1, 158 s generation 2) compare; a FIX-to-LANDED leg
  for generation 2 does not exist in evidence and is not invented.
- DATA: repo-measured here (`git show` / `git log --all` re-measured
  2026-12-12) plus hub timestamps quoted from briefs and labelled as such.
  Row-id filing instants are decoded from the `t_YYMMDDHHMMSS` prefix, the
  method stated at `studies/drain20-order-1210.md:133`. No board listing
  is reachable offline in this clone, so wave and probe readings are
  brief evidence only, never recomputed.
- PLAN: (1) stand-down check; (2) recompute every interval in both
  generations; (3) place the generation-2 landing inside the brief's wave
  and inside the 17 allocated flip times; (4) score reporting options;
  (5) rank refill rules.
- DONE-10/10: evidence table with row ids + timestamps (E1-E14), >=5 dated
  sources (S1-S8), ranked conclusion (first = do first), brief CHECK grep
  count recorded, freshness exit 0, full suite green last line on the
  READY note, `git status` / committed diff showing only this file.

Stand-down: `studies/git43-refix-landing-1212.md` did not exist before this
round (`ls` -> no such file; glob for `*landing*1212*` empty), so Done-when 0
is not triggered and no other seat's file is touched.

## Scope note

This study updates the tail only. The generation-1 recovery legs were the
fill17 predecessor's subject (`tests/test_own_refixed_recovery_1210.py`,
row t_261211053238224c2f, 2026-12-11), and the post-landing tail to the
2026-12-12T00:47:00Z census was the fill19 predecessor's subject
(`studies/own-refixed-wave18-update-1210.md`, row t_261212004851832a99).
Both are cited below, not duplicated. The pre-FIX first-READY instant that
both predecessors left missing is still missing — say so, do not fill it.

Context rows named in this brief at the cycle119 census are evidence only:
26 READY rows (2026-12-12T01:03Z to 2026-12-12T01:11Z) await lander
verdicts, and 7 HELP-blocked rows stay blocked. The brief warns that the
git13/git21 allocations below are different rows than their blocked namesakes;
git43 is in neither set, so no blocked-state claim is made for this seat.

## Question

Subject row t_261211022222e57a69 LANDED 2026-12-11T05:28:13Z after a FIX, and
its update row t_261212004851832a99 LANDED 2026-12-12T01:27:34Z inside the
2026-12-12T01:26:49Z to 2026-12-12T01:27:42Z wave. By the probe at
2026-12-12T01:32:52Z the git43 seat again holds zero open goals. How does the
chain close, which legs can this repo prove, and what should trigger refill?

## Evidence table

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Generation-1 FIX note | 2026-12-11T05:09:19Z, row t_261211022222e57a69 | Fill17 brief allocation (git43), 2026-12-11; `tests/test_own_refixed_recovery_1210.py:49` |
| E2 | Generation-1 re-READY note | 2026-12-11T05:19:00Z, row t_261211022222e57a69 | Fill17 brief allocation (git43), 2026-12-11; `tests/test_own_refixed_recovery_1210.py:50` |
| E3 | Generation-1 commit | 2d5da756a51033e441b210ecb531bd50b4a67360, committer 2026-12-11T00:25:00-05:00 = 2026-12-11T05:25:00Z | `git show -s` in this worktree, re-measured 2026-12-12; predecessor `studies/own-refixed-wave18-update-1210.md:64` (2026-12-12) |
| E4 | Generation-1 LANDED | 2026-12-11T05:28:13Z, row t_261211022222e57a69, evidence 2d5da756a510 | Fill17 brief allocation (git43), 2026-12-11; `tests/test_own_refixed_recovery_1210.py:51` |
| E5 | Generation-1 legs (predecessor, arithmetic re-verified) | FIX->re-READY 581 s; re-READY->LANDED 553 s; FIX->LANDED 1134 s (581 s = 51.2% of 1134 s); re-READY->commit 360 s; commit->LANDED 193 s (all derived) | `tests/test_own_refixed_recovery_1210.py:141-147` (2026-12-11) |
| E6 | Generation-1 wave position | Wave window 2026-12-11T05:27:27Z to 2026-12-11T05:28:19Z (18 lands in 52 s, brief); git43 lands 46 s into the window (88.5%), 6 s before its end (derived) | Fill17 wave statement, 2026-12-11 |
| E7 | Fill17 carrier commit (first refill proof) | 4316ad0a51b8ea4fe04d61a01d89b28ccc52fb65, committer 2026-12-11T07:30:58-05:00 = 2026-12-11T12:30:58Z, adds only `tests/test_own_refixed_recovery_1210.py`; 25365 s after the generation-1 landing (derived) | `git show --stat` in this worktree, re-measured 2026-12-12 |
| E8 | Generation-2 census freeze | 2026-12-12T00:47:00Z: 19 seats at zero open goals, git43 included (brief/hub only; board DB absent from this clone) | `studies/own-refixed-wave18-update-1210.md:71` (2026-12-12), quoting row t_261212004851832a99's brief |
| E9 | Generation-2 row filed | 2026-12-12T00:48:51Z (row-id decode `t_261212004851...`, derived; 111 s after E8) | Row-id prefix method, `studies/drain20-order-1210.md:133` (2026-12-12) |
| E10 | Generation-2 commit | 54897199bf1f1a5899f83d20426ccf159aa7b1a7, committer 2026-12-11T20:24:56-05:00 = 2026-12-12T01:24:56Z, "SL-GOAL study own-refixed-wave18-update-1210 [fill19] (burst agent git43, row t_261212004851832a99)", adds only `studies/own-refixed-wave18-update-1210.md` (186 insertions) | `git show --stat` in this worktree, re-measured 2026-12-12 |
| E11 | Generation-2 LANDED (brief) | 2026-12-12T01:27:34Z, row t_261212004851832a99; commit->LANDED 158 s (derived from E10) | This row's brief allocation (git43), 2026-12-12 (hub/brief evidence, not recomputed) |
| E12 | Wave-25 position (brief) | Wave window 2026-12-12T01:26:49Z to 2026-12-12T01:27:42Z (25 flips in 53 s, brief); git43 lands 45 s into the window (84.9%), 8 s before its end (derived). Among the 17 allocated flip times listed in this brief (2026-12-12T01:27:06Z to 2026-12-12T01:27:42Z), 01:27:34Z sorts 14th of 17 (derived); the other 8 wave flips are unlisted, so this is not a mainland position in 25 | This row's brief intent + allocation list, 2026-12-12 (hub/brief evidence) |
| E13 | Leader probe after landing (brief) | 2026-12-12T01:32:52Z: OPEN=0 for git43; 318 s after E11 (derived) | This row's brief intent, 2026-12-12 (hub/brief evidence) |
| E14 | This row filed (refill) | 2026-12-12T01:33:28Z (row-id decode `t_261212013328...`, derived; 36 s after E13) | Row-id prefix method, `studies/drain20-order-1210.md:133` (2026-12-12) |

Derived chain arithmetic (recomputed this round, 2026-12-12):

- Generation 1: E1->E2 581 s; E2->E4 553 s; E1->E4 1134 s; E3->E4 193 s.
- Generation 2: census->filed (E8->E9) 111 s; filed->commit (E9->E10) 2165 s
  = 0:36:05; commit->LANDED (E10->E11) 158 s = 0:02:38; census->LANDED
  (E8->E11) 2434 s = 0:40:34; filed->LANDED (E9->E11) 2323 s = 0:38:43.
- Cross-generation: generation-1 LANDED -> generation-2 commit (E4->E10)
  71803 s; E4->E11 71961 s; fill17 carrier commit -> E11 (E7->E11) 46596 s.
- Commit legs compared: generation 2 is 35 s shorter than generation 1
  (158 s vs 193 s, 18.1% shorter, derived). LANDED->probe (E11->E13) 318 s;
  probe->this row filed (E13->E14) 36 s.

## Findings

**F1 - The chain closes at the commit leg, and only there.** Generation 1
has the full FIX triple (581 s / 553 s / 1134 s, E5). Generation 2 has no
FIX or re-READY instant in any evidence available here: its repo-provable
legs are filed->commit 2165 s and commit->LANDED 158 s (E9-E11). The 158 s
leg is comparable across generations (35 s shorter than 193 s), but it is
not a recovery-speed measurement — generation 2 inherited generation 1's
recovery as its subject; it did not itself undergo a stated FIX. Reporting
"re-FIX recovery got 18.1% faster" would invent a generation-2 FIX leg.

**F2 - Late-tail wave position recurs, but position alone proves batching,
not re-enqueue.** Generation 1 landed 46 s into a 52 s wave, 6 s before the
end (88.5%, E6), consistent with the predecessor's re-enqueue-to-back reading
because that row had a FIX note before it (E1). Generation 2 landed 45 s
into a 53 s wave, 8 s before the end (84.9%, E12), and 14th of the 17 listed
allocation flips — late-tail in both readings. But with no generation-2 FIX
note in evidence, the same position is equally consistent with ordinary
batch order in a 25-flip wave. The inference differs by generation; the
position does not carry it alone.

**F3 - Zero-at-probe is the expected end-state, now observed three times.**
21 lands on 2026-12-10T23:49:23Z left git43 at zero (E8's predecessor
lineage, `studies/own-refixed-wave18-update-1210.md:70`), the
2026-12-12T00:47:00Z census read 19 seats at zero including git43 (E8), and
the 2026-12-12T01:32:52Z probe reads OPEN=0 again, 318 s after the landing
(E13). A landing drains the seat's one open goal; the refill response is
visible in-repo: this row's id-decoded filing follows the probe by 36 s
(E14). Zero after a wave is a refill trigger, never evidence the landing
failed or was reversed.

**F4 - Two instants remain missing, by name, plus one ordinal.** (a) The
generation-1 pre-FIX first READY instant (predecessor E8, still absent).
(b) Generation 2's READY note instant — without it, no READY->LANDED leg
can be stated for the update row, only the commit->LANDED bound of 158 s.
(c) Git43's mainland ordinal inside the 25-flip wave: E12's 14th-of-17 is a
position inside this brief's allocation subset only. Each missing item
bounds a specific claim; none is filled by interpolation.

**F5 - Freeze discipline separates three clocks that must not merge.**
Predecessor freeze: census 2026-12-12T00:47:00Z with repo HEAD stated at
2026-12-12T00:52:59Z (`studies/own-refixed-wave18-update-1210.md:7-9`).
Brief freeze: wave and probe instants on 2026-12-12 (E11-E13), plus the
cycle119 snapshot (26 READY awaiting verdicts at census time — a state
that decays as verdicts land, cited here only at its freeze). Repo freeze
here: HEAD committer 2026-12-12T01:52:47Z. Hub instants are brief-relayed;
commits are measured. Mixing the columns is how a brief timestamp gets
redated as a repo fact.

Honest negatives: no hub recompute was possible offline (no board DB in
this clone; `.superleader/` is gitignored and absent), so E11-E13 are
quoted with timestamps, never recomputed. Committer-date grouping can move
a commit across midnight by timezone, so E3/E7/E10 are stated in UTC from
their -05:00 offsets, not by date part. Row-id filing instants (E9, E14)
are decodings labelled derived, subordinate to note timestamps if those
surface.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212013328f73331, git43 allocation + wave/probe/census intent) | 2026-12-12 | method (2y) | E11, E12, E13; the question itself |
| S2 | tool: landed predecessor `studies/own-refixed-wave18-update-1210.md` (row t_261212004851832a99) | 2026-12-12 | tool (60d) | E8 census; E3/E7 commit instants as carried |
| S3 | tool: commit 54897199bf1 `git show --stat` re-measured in this worktree | 2026-12-12 | tool (60d) | E10 generation-2 commit instant 2026-12-12T01:24:56Z |
| S4 | tool: carrier `tests/test_own_refixed_recovery_1210.py` (row t_261211053238224c2f) | 2026-12-11 | tool (60d) | E1, E2, E4, E5 generation-1 legs |
| S5 | tool: commit 4316ad0a51b8 `git show --stat` re-measured in this worktree | 2026-12-11 | tool (60d) | E7 fill17 carrier commit instant 2026-12-11T12:30:58Z |
| S6 | tool: commit 2d5da756a510 `git show -s` re-measured in this worktree | 2026-12-11 | tool (60d) | E3 generation-1 commit instant 2026-12-11T05:25:00Z |
| S7 | method: row-id filing decode stated in `studies/drain20-order-1210.md:133` | 2026-12-12 | method (2y) | E9, E14 filing instants (derived) |
| S8 | method: landed predecessor `studies/yield-by-source-1210.md` (zero-seat precedent, git43) | 2026-12-11 | method (2y) | F3 first zero observation, hub-quoted |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law (Little, 1961): a seat at zero open goals is an empty queue
  slot; the refill question is arrival timing, not service blame.
- Rule of three (Hanley & Lippman-Hand, 1983): three zero readings bound a
  recurrence rate only loosely; F3 is stated as observation, not rate.

## Ranked options for reporting this chain

Criteria: correctness 0.4, comparability 0.2, cost 0.2, falsifiability 0.2.

| Option | Correctness | Comparability | Cost | Falsifiability | Weighted |
|---|---|---|---|---|---|
| A. Labelled two-generation legs (repo commits measured, hub instants brief-relayed, missing instants named) | 5 | 5 | 4 | 5 | 5*.4+5*.2+4*.2+5*.2 = 4.80 |
| B. Report commit->LANDED 158 s vs 193 s as faster re-FIX recovery | 2 | 2 | 5 | 2 | 2*.4+2*.2+5*.2+2*.2 = 2.60 |
| C. Report only the landing instants, no legs | 3 | 2 | 5 | 2 | 3*.4+2*.2+5*.2+2*.2 = 3.00 |

**Winner: Option A** (4.80). Option B is refuted by F1 (no generation-2 FIX
leg exists in evidence); Option C is true but cannot answer the brief's
own chain question.

## Ranked refill rules (first = do first)

1. **R1 - Keep hub/brief instants and repo commits in separate labelled columns; never let a brief timestamp pose as a recomputed fact (E11-E13, F5).**
2. **R2 - Compare commit->LANDED legs across generations (193 s, then 158 s) only as commit legs; never as FIX-recovery speed unless that row has its own FIX and re-READY instants (E5, E10, F1).**
3. **R3 - Use late-tail wave position (46/52 s generation 1; 45/53 s generation 2) as batching evidence; infer re-enqueue only when a same-row FIX note precedes it (E1, E6, E12, F2).**
4. **R4 - Trigger refill on the zero reading (probe 2026-12-12T01:32:52Z, this row filed 36 s later by id decode), not on a landing anniversary; a landing predictably drains its seat (E13, E14, F3).**
5. **R5 - Name missing instants and bound them (generation-1 pre-FIX READY; generation-2 READY; mainland ordinal in 25) instead of inventing them (F4).**
6. **R6 - State every freeze on the line that uses it: predecessor census 2026-12-12T00:47:00Z, brief wave/probe 2026-12-12, repo HEAD 2026-12-12T01:52:47Z (E8, E12, F5).**

## Risks / open questions

- E11-E13 rest on a single source (this row's brief). A second seat's
  fill17 study or the lead's census note corroborating the wave window or
  the 01:32:52Z probe would move them from brief evidence to cross-checked
  evidence; this study does not claim that corroboration.
- If generation 2's READY note instant surfaces, a READY->LANDED leg joins
  the chain and F1's bound tightens; until then only commit->LANDED 158 s
  may be quoted for the update row.
- The 14th-of-17 subset position (E12) will be misread as a mainland
  position in 25 if quoted without its subset label; keep the label.
- The cycle119 snapshot (26 READY awaiting verdicts) is frozen at census
  time and decays immediately; cite it only with its freeze, never as
  current state.

## FILES

- studies/git43-refix-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-refix-landing-1212.md` -> `51`
- Freshness: `python3 tools/study_freshness_check.py studies/git43-refix-landing-1212.md` -> exit 0 recorded here; numeric summary carried on the row READY note with the suite last line (the summary's own reference date would inflate the brief grep count above if pasted in).
