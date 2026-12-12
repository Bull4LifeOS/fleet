# git43 lands in the 2026-12-12T02:13:24Z wave: commit->LANDED 198 s, READY leg only bounded, zero again at the 2026-12-12T02:24:04Z probe

Study date: 2026-12-12
Row (this study): t_261212022442d5ee6c (git43, SL-GOAL fill24, cycle124 replacements)
Slug: studies/git43-wave25-landing-1212.md
Subject row: t_261212013328f73331 (git43, SL-GOAL fill17, cycle119 replacements;
filed 2026-12-12T01:33:28Z by row-id decode; LANDED 2026-12-12T02:13:24Z per
this row's brief allocation; landed commit 23f986fb4e50, measured here)
Hub freezes (this row's brief, tier B): burst wave 2026-12-12T02:12:49Z to
2026-12-12T02:13:47Z (25 flips in 58 s); leader probe 2026-12-12T02:24:04Z
(OPEN=0 for each of the 24 allocated seats); census state at brief freeze:
30 READY rows (READYs 2026-12-12T02:04Z to 2026-12-12T02:14Z) await verdicts.
Repo freeze (this measurement): HEAD a6c08562fa2b758de345c1724e3ec9a5197e8ae5,
committer 2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z.

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: audit my own just-landed row t_261212013328f73331 through the fill24
  wave: claim/SEEN -> READY (at/by/sha) -> LANDED (note sha/at), the
  READY->LANDED latency, first-try vs FIX rounds, and squash equivalence of
  the LANDED sha verified here rather than taken from the lander's note.
  Then >=5 dated sources and a ranked fleet lesson (first = do first).
- BEST: Winner: grade every leg M (git/code measured 2026-12-12), B
  (hub/brief-stated, not re-measurable in this clone) or NIC (not in clone),
  borrowing the tier scheme of `studies/git37-wave25-landing-1212.md`
  (2026-12-12) and the two-generation method of the predecessor
  `studies/git43-refix-landing-1212.md` (2026-12-12). The commit leg is
  measured; READY/SEEN/FIX seconds are bounded or named missing, never
  invented; squash equivalence is tested against git, not asserted.
- DATA: git replay in this worktree 2026-12-12 (`git show`, `git log --all`,
  blob ids, ancestor check, branch-ref lookup for the burst head); hub
  seconds from this row's brief only (tier B). Row filing instants decode
  from the `t_YYMMDDHHMMSS` prefix, method at
  `studies/drain20-order-1210.md:133`. No board DB is in this clone
  (`.superleader/` is gitignored and absent), so no hub second is recomputed.
- PLAN: (1) stand-down check (red first: brief CHECK grep exit 2 on the
  absent file, measured 2026-12-12); (2) replay the subject commit and test
  squash/identity equivalence; (3) tabulate the note chain with a tier per
  leg and bound READY->LANDED; (4) place the landing in both hub-flip order
  and git-commit order without merging the clocks; (5) rank the rules.
- DONE-10/10: evidence table with row ids + timestamps, >=5 dated sources,
  ranked conclusion, brief CHECK grep count recorded, freshness exit 0,
  full suite green last line on the READY note, `git status` showing only
  this studies file (the pre-existing harness `opencode.json` edit predates
  this row, is untouched, and is excluded from the commit).

Stand-down: `studies/git43-wave25-landing-1212.md` did not exist before this
round (brief CHECK grep exit 2, 2026-12-12), so Done-when 0 is not triggered.

## Scope note

This study audits the fill17 row t_261212013328f73331 itself, landing in the
2026-12-12T02:13:24Z wave. It does not redo the predecessor study's subject
(row t_261212004851832a99, LANDED 2026-12-12T01:27:34Z); that chain is cited
where a comparison leg needs it. Context rows named in this brief are
evidence only and are not touched: git15 row t_261210102432740d25 (PAUSED,
FIX row t_261212021054a428f4 with another seat) and the 7 HELP-blocked rows
(git13/21/28/29/41/5/6, with git41's blocked row separate from the different
git41 row that landed 2026-12-12T02:13:02Z). The git5 round-2 READY
2026-12-12T02:14:30Z (e61e76fe4fd2) is cited only as census state at freeze.

## Question

Subject row t_261212013328f73331 was filed 2026-12-12T01:33:28Z (decode) and
LANDED 2026-12-12T02:13:24Z (brief) inside a 25-flip wave. By the probe at
2026-12-12T02:24:04Z the git43 seat again holds zero open goals. Which note
legs can this repo prove, what is the READY->LANDED latency really bounded
by, was there a FIX round, is the landed commit squash-equivalent to the
burst work, and what should happen automatically at the next zero probe?

## Evidence table

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-12T01:33:28Z (row-id decode `t_261212013328...`, derived; corroborated at `studies/git43-refix-landing-1212.md:91`) | M (derived) | Filing instant; 36 s after the previous probe 2026-12-12T01:32:52Z (B) | Claim by whom — no claim note is in clone |
| E2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:51,145-147`) | Nothing alone | That a checker saw the work before READY |
| E3 | READY note (`READY <branch> <sha>`) | second not in clone; form at `superleader/land_gate.py:43-47,62-67` | NIC (form: M) | A required input shape only | Its occurrence or second; READY->LANDED is bounded at E6, not measured |
| E4 | FIX round for this row | no FIX note stated for t_261212013328f73331 in brief or git; exactly one landed commit touches the allocated file in `git log --all` | B (negative) / M (one commit) | No evidenced FIX round; contrast git14/git41 in this same brief, whose allocations name FIX->re-READY legs explicitly | Certified first-try: a same-sha re-READY after a hub-side FIX would still leave one commit |
| E5 | Landed commit | 23f986fb4e5002fdb75f98fdbae14b3a5dd63f34, committer 2026-12-11T21:10:06-05:00 = 2026-12-12T02:10:06Z, parent a8935644e53a; subject names git43 + t_261212013328f73331 + slug; diff vs parent adds only `studies/git43-refix-landing-1212.md` (229 insertions) | M | The subject work landed as exactly its allocated file; PASS-ID by row id in subject | Any hub note second — git carries no notes |
| E6 | Hub LANDED flip | 2026-12-12T02:13:24Z (this brief's git43 allocation); commit->LANDED 198 s (M+B derived); READY->LANDED therefore in [0, 198] s if READY named this sha after the commit (derived bound, gate rule `superleader/land_gate.py:110-159`) | B (second) | Wave position (E8); the commit leg | An exact READY->LANDED latency — quoting 198 s as that latency would invent the READY second |
| E7 | Squash equivalence, verified here | landed commit is ancestor of HEAD a6c08562fa2b; blob of the file at 23f986f = blob at HEAD = 3c67e985376f3747476af1b5fcbb1c7095658351; the burst ref `origin/burst/t_261212013328f73331` does not resolve (lookup fails, 2026-12-12) and this allocation states no LANDED sha text to check against | M (git) | PASS-ID plus content survival: nothing amended the file after landing, and the landed diff is the single allocated file | Strict squash equivalence vs the burst head tree — the burst head is gone from this clone, so that diff cannot be replayed here |
| E8 | Hub wave position | wave 2026-12-12T02:12:49Z-02:13:47Z (58 s, 25 flips, brief); git43 at 35 s into the window (60.3%), 23 s before its end; 15th of the 24 enumerated allocation seconds (gaps 2 s except 3 s/4 s/5 s gaps, median 2 s; derived) | B (seconds) / derived | Late-middle batch position; the 25th flip's second is not enumerated in this allocation, so no "15th of 25" claim | Mainland ordinal in 25 |
| E9 | Git commit-wave position | 25 mainline commits 2026-12-12T02:09:18Z-02:10:27Z (69 s, M); git43's commit is 16th of those 25; the commit chain includes git2 commit fcef317, the one commit-seat absent from the 24 allocations | M | A second, git-side order; the extra commit-seat explains 25 commits vs 24 allocations | Hub flip order — commit order and flip order are different queues and are not merged |
| E10 | Leader probe after landing | 2026-12-12T02:24:04Z: OPEN=0 (brief); 640 s after E6 (derived) | B | The seat is zero again; a landing drains its one open goal | That the landing failed or was reversed — E5/E7 refute that |
| E11 | Refill filed | this row t_261212022442d5ee6c filed 2026-12-12T02:24:42Z (decode, derived), 38 s after E10; previous generation probe->filed was 36 s (`studies/git43-refix-landing-1212.md:91`) | M (derived) / B (probe) | The refill trigger fired again within a minute of the zero reading | A refill service-level: two samples (36 s, 38 s) are observations, not a rate |
| E12 | Census context at brief freeze | 30 READY awaiting verdicts (READYs 2026-12-12T02:04Z-02:14Z, incl. git5 round-2 READY 2026-12-12T02:14:30Z e61e76fe4fd2); 7 HELP-blocked still blocked; git15 PAUSED/FIX rows untouched (evidence only) | B | State at freeze only; git43's subject row is in none of these sets | Current state at any later reading — the snapshot decays as verdicts land |
| E13 | Previous-generation comparison | predecessor subject commit 2026-12-12T01:24:56Z -> LANDED 2026-12-12T01:27:34Z = 158 s (`studies/git43-refix-landing-1212.md:87-88`); this row's commit leg is 198 s, 40 s longer (+25.3%, derived) | M+B | Commit legs compare across generations | FIX-recovery speed — neither generation's READY second is in clone (E3) |

Derived chain arithmetic (recomputed this round, 2026-12-12):

- Filed->commit (E1->E5) 2198 s; commit->LANDED (E5->E6) 198 s;
  filed->LANDED (E1->E6) 2396 s; LANDED->probe (E6->E10) 640 s;
  probe->refill filed (E10->E11) 38 s.
- Wave: span 58 s; git43 offset 35 s (60.3%), 23 s before the end; enumerated
  gaps median 2 s (min 2, max 5) over 23 gaps.
- Git commit wave: span 69 s (2026-12-12T02:09:18Z-02:10:27Z), git43 commit
  108 s after its start and 16th of 25 by committer stamp (M).

## Findings

**F1 - The chain closes at the commit leg; READY->LANDED is a bound, not a
number.** Filed->commit 2198 s and commit->LANDED 198 s are derivable
(E5, E6). The READY second, the SEEN second and any claim second are NIC
(E2, E3). Under the gate the lander mirrors (`decide()`,
`superleader/land_gate.py:110-159`, 2026-12-09), a READY naming this sha
must postdate the commit and precede the flip, so READY->LANDED lies in
[0, 198] s. Any tighter figure would invent a hub timestamp.

**F2 - No evidenced FIX round, which is weaker than certified first-try.**
This allocation names no FIX for t_261212013328f73331, git shows one landed
commit for the file, and the lander gate holds on any FIX after the newest
READY (`superleader/land_gate.py:134-137`; K05,
`burst/KIT_PREAMBLE.txt:23`). That supports "landed with no FIX round in
evidence" — the same brief proves the contrast exists where a round did
happen (git14 FIX 2026-12-12T01:39:21Z -> re-READY 2026-12-12T02:00:02Z;
git41 FIX 2026-12-12T01:39:44Z -> re-READY 2026-12-12T02:01:27Z, allocation
text, tier B). It does not certify first-try, because a hub-side FIX plus
same-sha re-READY leaves no extra commit for git to show (E4).

**F3 - Squash equivalence is only partially verifiable, and the missing leg
is named.** Verified here (M, 2026-12-12): the landed commit resolves, is an
ancestor of HEAD, its diff vs its parent is exactly the allocated file, and
the file blob at the landed commit equals the blob at HEAD — identity PASS
and content survival. Not verifiable here: equality with the burst head's
tree, because the burst ref no longer resolves in this clone and the
allocation states no LANDED sha text (E7). Pairing the commit to the row
rests on the row id in the commit subject, never on the 198 s clock gap.

**F4 - Two orders, two clocks, one landing.** Hub flip order puts git43
15th of 24 enumerated seconds, 35 s into a 58 s wave (E8, tier B). Git
committer order puts its commit 16th of 25 commits in a 69 s mainline chain
that includes the extra git2 commit (E9, tier M). The orders agree that the
landing sits late-middle, but neither ordinal may be substituted for the
other, and the hub ordinal in the full 25 stays unknown until the 25th
flip's second is enumerated.

**F5 - Zero-at-probe recurs and refill follows within a minute, twice.**
Previous generation: probe 2026-12-12T01:32:52Z -> refill filed 36 s later
(`studies/git43-refix-landing-1212.md:90-91`). This generation: LANDED
2026-12-12T02:13:24Z -> probe OPEN=0 at 2026-12-12T02:24:04Z (640 s) ->
this row filed 38 s after the probe (E10, E11). A wave landing predictably
drains the seat; the zero reading is the refill trigger, not an anomaly.

Honest negatives: no hub recompute was possible offline (no board DB in
this clone), so E6, E8, E10 and E12 are quoted with timestamps, never
recomputed. Committer stamps carry -05:00 offsets and are converted to UTC
above, never grouped by local date part. The 25-commit git chain (E9) is a
mainline fact; which hub flip the git2 commit corresponded to is not stated
anywhere read here and is not asserted.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — READY
   (branch, sha, second), SEEN second, FIX-check result, burst head sha and
   landed sha — before the burst branch dies. This row shows the cost: the
   verified legs end at the commit, READY->LANDED stays a [0, 198] s bound
   forever from clone evidence, and squash equivalence vs the burst tree
   became unverifiable the moment the burst ref stopped resolving (E3, E7).
2. **Quote READY->LANDED only as a bound when the READY second is NIC**
   ([0, 198] s here, E6); quote commit->LANDED (198 s, and 158 s for the
   predecessor generation, E13) only as a commit leg. Never merge the two.
3. **Report first-try as "no FIX round in evidence", never as certified,
   unless the hub chain is attached** (E4, F2). Where a FIX round did
   happen, the brief already proves the form works: FIX second, re-READY
   second and sha all named (git14/git41 allocations, 2026-12-12, tier B).
4. **Verify squash equivalence while the burst head lives**: diff burst
   head tree vs landed tree for the allocated file at flip time and record
   both blob ids on the row. Retrospectively, PASS-ID + blob survival
   (E7) is the strongest available verdict — say so, do not upgrade it.
5. **Refill on the zero probe reading, automatically** (640 s LANDED->probe
   here; probe->filed 38 s, previous generation 36 s; E10, E11, F5). Do not
   wait for a seat to be noticed idle.
6. **Enumerate all 25 flip seconds before ranking mainland positions**
   (E8, E9): write "15th of 24 enumerated", keep git commit order (16th of
   25, M) in its own column, and state every freeze on the line that uses
   it (hub probe 2026-12-12T02:24:04Z; repo HEAD 2026-12-12T02:53:28Z).

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief t_261212022442d5ee6c (fill24 allocation git43, wave/probe/census intent) | 2026-12-12 | method (2y) | E6, E8, E10, E12; the question itself |
| S2 | tool: landed predecessor `studies/git43-refix-landing-1212.md` (subject row t_261212013328f73331) | 2026-12-12 | tool (60d) | E1 corroboration; E13 previous-generation legs |
| S3 | tool: git replay this round (commit 23f986fb4e50, HEAD a6c08562fa2b, blob equality, ancestor and burst-ref lookups, `git log --all` commit wave) | 2026-12-12 | tool (60d) | E5, E7, E9; all interval arithmetic |
| S4 | tool: `superleader/land_gate.py` `decide()` proof set, lines 110-159 (READY/SEEN/FIX/sha-prefix legs) | 2026-12-09 | tool (60d) | E2, E3, E6 bound; F1, F2 gate legs |
| S5 | tool: `studies/git37-wave25-landing-1212.md` (01:27Z wave tiers, position-in-enumerated-subset rule) | 2026-12-12 | tool (60d) | Tier scheme; E8 subset labelling |
| S6 | method: row-id filing decode stated in `studies/drain20-order-1210.md:133` | 2026-12-12 | method (2y) | E1, E11 filing instants (derived) |
| S7 | method: `burst/KIT_PREAMBLE.txt:23` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (2y) | E4, F2 FIX-round reading |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (60d) | Freshness verdict on this file |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law (Little, 1961): a seat at zero open goals is an empty queue
  slot; the refill question is arrival timing (probe->filed), not service
  blame — F5 is stated as observation, not a rate.

## Risks / open questions

- E6, E8, E10 and E12 rest on this brief alone (tier B). A second seat's
  fill24 study or the lead's census note corroborating the wave window or
  the 2026-12-12T02:24:04Z probe would cross-check them; this study does
  not claim that corroboration.
- If the READY/SEEN note seconds surface, READY->LANDED tightens from the
  [0, 198] s bound and F2's first-try wording can be re-graded; until then
  only the commit leg may be quoted as a measurement.
- The census snapshot (30 READY awaiting verdicts, E12) is frozen at brief
  time (probe 2026-12-12T02:24:04Z) and decays immediately; cite it only
  with its freeze, never as current state.
- E9's extra git2 commit is a git-side fact (M); identifying it as the hub
  wave's 25th flip would need that flip's second, which no source read here
  states. The mainland ordinal therefore stays open (F4).

## FILES

- studies/git43-wave25-landing-1212.md (new; only file in the committed diff)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave25-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 before commit: grep count 53 (>= 5); freshness summary
dated=8, oldest source in threshold, exit 0 (full suite last line on the
row READY note).
