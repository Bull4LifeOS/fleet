# git43 lands in the 2026-12-12T03:28:45Z wave: commit->LANDED 228 s, READY leg only bounded, zero again at the 2026-12-12T03:40:27Z probe

Study date: 2026-12-12
Row (this study): t_261212034114dec1d1 (git43, SL-GOAL fill24b, cycle133 replacements)
Slug: studies/git43-wave29-landing-1212.md
Subject row: t_261212022442d5ee6c (git43, SL-GOAL fill24, cycle124 replacements;
filed 2026-12-12T02:24:42Z by row-id decode; LANDED 2026-12-12T03:29:26Z per
this row's brief allocation; landed commit a60d7a449f85, measured here)
Hub freezes (this row's brief, tier B): burst wave 2026-12-12T03:28:45Z to
2026-12-12T03:29:55Z (25 flips in 70 s); leader probe 2026-12-12T03:40:27Z
(OPEN=0 for each of the 24 allocated seats); census state at brief freeze:
7 READY rows (git2/git3/git4/git5/git7/git8/git29) await verdicts; the
7 HELP-blocked rows are still blocked (brief).
Repo freeze (this measurement): HEAD a6574fd0790296ab6ce0027754260338c5213d8e,
committer 2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z.

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: audit my own just-landed row t_261212022442d5ee6c through the fill24b
  wave29 landing: claim/SEEN -> READY (at/by/sha) -> LANDED (note sha/at), the
  READY->LANDED latency, first-try vs FIX rounds, and squash equivalence of
  the LANDED sha verified here rather than taken from the lander's note.
  Then >=5 dated sources and a ranked fleet lesson (first = do first).
- BEST: Winner: grade every leg M (git/code measured 2026-12-12), B
  (hub/brief-stated, not re-measurable in this clone) or NIC (not in clone),
  borrowing the tier scheme of `studies/git43-wave25-landing-1212.md`
  (2026-12-12), the predecessor study this subject row itself carried.
  The commit leg is measured; READY/SEEN/FIX seconds are bounded or named
  missing, never invented; squash equivalence is tested against git, not
  asserted. Options rejected: quoting commit->LANDED (228 s) as
  READY->LANDED (invents the READY second), and calling the landing
  certified first-try (a hub FIX + same-sha re-READY leaves no git trace).
- DATA: git replay in this worktree 2026-12-12 (`git show`, `git log --all`,
  blob ids, ancestor check, burst-ref lookup, commit-wave ordering); hub
  seconds from this row's brief only (tier B). Row filing instants decode
  from the `t_YYMMDDHHMMSS` prefix, method at
  `studies/drain20-order-1210.md:133`. No board DB is in this clone
  (`.superleader/` is gitignored and absent), so no hub second is recomputed.
  `tools/test_study_door.py` (FIRST-GO check, `burst/KIT_PREAMBLE.txt:12`)
  does not exist in this checkout, so per in-tree precedent this note ships
  inside the deliverable; the landed checker that does exist is
  `tools/study_freshness_check.py`.
- PLAN: (1) stand-down check (red first: brief CHECK grep exit 2 on the
  absent file, measured 2026-12-12); (2) replay the subject commit and test
  squash/identity equivalence; (3) tabulate the note chain with a tier per
  leg and bound READY->LANDED; (4) place the landing in both hub-flip order
  and git-commit order without merging the clocks; (5) rank the rules.
- DONE-10/10: evidence table with row ids + timestamps, >=5 dated sources,
  ranked conclusion, brief CHECK grep count recorded, freshness exit 0,
  full suite green last line on the READY note, `git status` showing only
  this studies file added (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit).

Stand-down: `studies/git43-wave29-landing-1212.md` did not exist before this
round (brief CHECK grep exit 2, 2026-12-12), so Done-when 0 is not triggered.

## Scope note

This study audits the fill24 row t_261212022442d5ee6c itself — the row that
carried `studies/git43-wave25-landing-1212.md` — landing in the
2026-12-12T03:28:45Z wave. It does not redo that study's subject (row
t_261212013328f73331, LANDED 2026-12-12T02:13:24Z); that chain is cited where
a comparison leg needs it. Context rows named in this brief are evidence
only and are not touched: the 7 READY rows awaiting verdicts at freeze
(git2/git3/git4/git5/git7/git8/git29); the fill15/fill3/fill2 rows reported
as 20 claimed-stuck BURST brief-404 (mirror lag) — this row's brief was
readable, so that wait does not apply here; the git15 row (pause applied;
FIX landed on fleet main 405c3d3 per brief, proof pending next burst run);
and the 7 HELP-blocked rows, still blocked at freeze. Note the seat/row
split the brief names: git13, git21 and git28 each have a separate blocked
row while a different row of theirs landed in this wave (git13
03:28:48Z, git21 03:29:35Z, git28 03:29:32Z, tier B) — no such separate
blocked row is named for git43 in this brief.

## Question

Subject row t_261212022442d5ee6c was filed 2026-12-12T02:24:42Z (decode) and
LANDED 2026-12-12T03:29:26Z (brief) inside a 25-flip wave. By the probe at
2026-12-12T03:40:27Z the git43 seat again holds zero open goals. Which note
legs can this repo prove, what is the READY->LANDED latency really bounded
by, was there a FIX round, is the landed commit squash-equivalent to the
burst work, and what should happen automatically at the next zero probe?

## Evidence table

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-12T02:24:42Z (row-id decode `t_261212022442...`, derived; corroborated at `studies/git43-wave25-landing-1212.md:88`) | M (derived) | Filing instant; 38 s after the previous probe 2026-12-12T02:24:04Z (B) | Claim by whom — no claim note is in clone |
| E2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:51,145-147`) | Nothing alone | That a checker saw the work before READY |
| E3 | READY note (`READY <branch> <sha>`) | second not in clone; form at `superleader/land_gate.py:43-47,62-67` | NIC (form: M) | A required input shape only | Its occurrence or second; READY->LANDED is bounded at E6, not measured |
| E4 | FIX round for this row | no FIX note stated for t_261212022442d5ee6c in brief or git; exactly one landed commit touches the allocated file in `git log --all` | B (negative) / M (one commit) | No evidenced FIX round; contrast the git15 row in this same brief, whose FIX leg (fleet main 405c3d3) is named explicitly | Certified first-try: a same-sha re-READY after a hub-side FIX would still leave one commit |
| E5 | Landed commit | a60d7a449f85bed720c11258dab7fe90e714b17b, committer 2026-12-11T22:25:38-05:00 = 2026-12-12T03:25:38Z, parent 6533d20d71a4; subject names git43 + t_261212022442d5ee6c + slug; diff vs parent adds only `studies/git43-wave25-landing-1212.md` (228 insertions) | M | The subject work landed as exactly its allocated file; PASS-ID by row id in subject | Any hub note second — git carries no notes |
| E6 | Hub LANDED flip | 2026-12-12T03:29:26Z (this brief's git43 allocation); commit->LANDED 228 s (M+B derived); READY->LANDED therefore in [0, 228] s if READY named this sha after the commit (derived bound, gate rule `superleader/land_gate.py:110-159`) | B (second) | Wave position (E8); the commit leg | An exact READY->LANDED latency — quoting 228 s as that latency would invent the READY second |
| E7 | Squash equivalence, verified here | landed commit is ancestor of HEAD a6574fd07902; blob of the file at a60d7a44 = blob at HEAD = 7b7ac4b05178bcc30e934c74556d0ad115561fdb; the burst ref `origin/burst/t_261212022442d5ee6c` does not resolve (lookup fails, 2026-12-12) and this allocation states no LANDED sha text to check against | M (git) | PASS-ID plus content survival: nothing amended the file after landing, and the landed diff is the single allocated file | Strict squash equivalence vs the burst head tree — the burst head is gone from this clone, so that diff cannot be replayed here |
| E8 | Hub wave position | wave 2026-12-12T03:28:45Z-03:29:55Z (70 s, 25 flips, brief); git43 at 41 s into the window (58.6%), 29 s before its end; 15th of the 24 enumerated allocation seconds (gaps 2-3 s, median 3 s over 23 gaps, derived); the last enumerated second is 03:29:51Z, so the 25th flip's second (window end 03:29:55Z) is not enumerated in this allocation | B (seconds) / derived | Late-middle batch position; no "15th of 25" claim is available | Mainland ordinal in 25 |
| E9 | Git commit-wave position | 25 mainline commits 2026-12-12T03:24:53Z-03:26:33Z (100 s, M); git43's commit is 15th of those 25, 45 s into the span; the commit chain includes git6 commit 8818f13a4127, the one commit-seat absent from the 24 allocations, at its end; seat order in git (minus git6) is identical to the enumerated hub order, seat for seat (derived, M+B) | M | A second, git-side order, agreeing with hub order on all 24 enumerated seats this wave; the extra git6 commit explains 25 commits vs 24 allocations | Which hub flip the git6 commit corresponded to — its flip second is not enumerated (E8) |
| E10 | Leader probe after landing | 2026-12-12T03:40:27Z: OPEN=0 (brief); 661 s after E6 (derived) | B | The seat is zero again; a landing drains its one open goal | That the landing failed or was reversed — E5/E7 refute that |
| E11 | Refill filed | this row t_261212034114dec1d1 filed 2026-12-12T03:41:14Z (decode, derived), 47 s after E10; previous generations: 38 s (`studies/git43-wave25-landing-1212.md:88`), 36 s (`studies/git43-refix-landing-1212.md:91`) | M (derived) / B (probe) | The refill trigger fired again within a minute of the zero reading, three generations running | A refill service-level: three samples (36 s, 38 s, 47 s) are observations, not a rate |
| E12 | Census context at brief freeze | 7 READY awaiting verdicts (git2/git3/git4/git5/git7/git8/git29); 7 HELP-blocked still blocked; git15 PAUSED/FIX rows untouched (evidence only); fill15/fill3/fill2 brief-404 rows untouched (evidence only) | B | State at freeze only; git43's subject row is in none of these sets | Current state at any later reading — the snapshot decays as verdicts land |
| E13 | Previous-generation comparison | predecessor subjects: commit->LANDED 198 s (`studies/git43-wave25-landing-1212.md:83,90`) and 158 s (`studies/git43-refix-landing-1212.md:87-88`); this row's commit leg is 228 s, 30 s longer than the predecessor (+15.2%, derived) | M+B | Commit legs compare across generations; three git43 legs (158 s, 198 s, 228 s) are a sample, not a trend proof | FIX-recovery speed — no generation's READY second is in clone (E3) |

Derived chain arithmetic (recomputed this round, 2026-12-12):

- Filed->commit (E1->E5) 3656 s; commit->LANDED (E5->E6) 228 s;
  filed->LANDED (E1->E6) 3884 s; LANDED->probe (E6->E10) 661 s;
  probe->refill filed (E10->E11) 47 s.
- Hub wave: span 70 s; git43 offset 41 s (58.6%), 29 s before the end;
  enumerated gaps median 3 s (min 2, max 3) over 23 gaps.
- Git commit wave: span 100 s (2026-12-12T03:24:53Z-03:26:33Z), git43 commit
  45 s after its start and 15th of 25 by committer stamp (M).
- The landed diff is 228 insertions and the commit leg is 228 s; the two
  numbers are equal by coincidence and neither is evidence for the other.

## Findings

**F1 - The chain closes at the commit leg; READY->LANDED is a bound, not a
number.** Filed->commit 3656 s and commit->LANDED 228 s are derivable
(E5, E6). The READY second, the SEEN second and any claim second are NIC
(E2, E3). Under the gate the lander mirrors (`decide()`,
`superleader/land_gate.py:110-159`, 2026-12-09), a READY naming this sha
must postdate the commit and precede the flip, so READY->LANDED lies in
[0, 228] s. Any tighter figure would invent a hub timestamp.

**F2 - No evidenced FIX round, which is weaker than certified first-try.**
This allocation names no FIX for t_261212022442d5ee6c, git shows one landed
commit for the file, and the lander gate holds on any FIX after the newest
READY (`superleader/land_gate.py:134-137`; K05,
`burst/KIT_PREAMBLE.txt:23`). That supports "landed with no FIX round in
evidence" — the same brief proves the contrast exists where a round did
happen (git15 FIX landed on fleet main 405c3d3, brief, tier B). It does
not certify first-try, because a hub-side FIX plus same-sha re-READY
leaves no extra commit for git to show (E4).

**F3 - Squash equivalence is only partially verifiable, and the missing leg
is named.** Verified here (M, 2026-12-12): the landed commit resolves, is an
ancestor of HEAD, its diff vs its parent is exactly the allocated file, and
the file blob at the landed commit equals the blob at HEAD — identity PASS
and content survival. Not verifiable here: equality with the burst head's
tree, because the burst ref no longer resolves in this clone and the
allocation states no LANDED sha text (E7). Pairing the commit to the row
rests on the row id in the commit subject, never on the 228 s clock gap.

**F4 - Two orders, two clocks, one landing — and this wave they agree seat
for seat.** Hub flip order puts git43 15th of 24 enumerated seconds, 41 s
into a 70 s wave (E8, tier B). Git committer order puts its commit 15th of
25 commits in a 100 s mainline chain whose extra commit is git6's, at the
end (E9, tier M). Seat-by-seat the 24 enumerated seats appear in the same
order in both queues this wave (derived). That agreement is a property of
this wave's two queues, observed here; it does not license substituting
one ordinal for the other in a wave where the extra commit-seat lands
elsewhere (the predecessor wave's extra git2 commit sat before git43,
making it 16th in git but 15th on the hub,
`studies/git43-wave25-landing-1212.md:86`).

**F5 - Zero-at-probe recurs and refill follows within a minute, three
generations running.** Probe->refill filed: 36 s, then 38 s, then 47 s
(E11). This generation: LANDED 2026-12-12T03:29:26Z -> probe OPEN=0 at
2026-12-12T03:40:27Z (661 s) -> this row filed 47 s after the probe. A
wave landing predictably drains the seat; the zero reading is the refill
trigger, not an anomaly. Three samples are observations, not a rate (E11).

**F6 - The git43 commit leg lengthens across three generations; say
sample, not trend.** Commit->LANDED for this seat's last three landed
rows: 158 s, 198 s, 228 s (E13, M+B). The steps (+40 s, +30 s) are
arithmetically real and causally unexplained by anything in clone — the
READY second that would localise the wait is NIC in all three (E3). Any
"the lander is slowing" claim from n=3 would invent a cause.

Honest negatives: no hub recompute was possible offline (no board DB in
this clone), so E6, E8, E10 and E12 are quoted with timestamps, never
recomputed. Committer stamps carry -05:00 offsets and are converted to UTC
above, never grouped by local date part. The 25-commit git chain (E9) is a
mainline fact; which hub flip the git6 commit corresponded to is not stated
anywhere read here and is not asserted.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — READY
   (branch, sha, second), SEEN second, FIX-check result, burst head sha and
   landed sha — before the burst branch dies. This row shows the cost: the
   verified legs end at the commit, READY->LANDED stays a [0, 228] s bound
   forever from clone evidence, and squash equivalence vs the burst tree
   became unverifiable the moment the burst ref stopped resolving (E3, E7).
2. **Quote READY->LANDED only as a bound when the READY second is NIC**
   ([0, 228] s here, E6); quote commit->LANDED (228 s here; 198 s and
   158 s for the two predecessor generations, E13) only as a commit leg.
   Never merge the two.
3. **Report first-try as "no FIX round in evidence", never as certified,
   unless the hub chain is attached** (E4, F2). Where a FIX round did
   happen, the form that proves it is already in use: FIX sha named
   (git15 FIX 405c3d3 in this brief, tier B).
4. **Verify squash equivalence while the burst head lives**: diff burst
   head tree vs landed tree for the allocated file at flip time and record
   both blob ids on the row. Retrospectively, PASS-ID + blob survival
   (E7) is the strongest available verdict — say so, do not upgrade it.
5. **Refill on the zero probe reading, automatically** (661 s LANDED->probe
   here; probe->filed 47 s, previous generations 38 s and 36 s; E10, E11,
   F5). Do not wait for a seat to be noticed idle.
6. **Enumerate all 25 flip seconds before ranking mainland positions**
   (E8, E9): write "15th of 24 enumerated", keep git commit order (15th of
   25, M) in its own column, and state every freeze on the line that uses
   it (hub probe 2026-12-12T03:40:27Z; repo HEAD 2026-12-12T03:53:11Z).
   Seat-for-seat agreement of the two orders this wave (F4) is reported
   as an observation, never assumed for the next wave.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief t_261212034114dec1d1 (fill24b allocation git43, wave/probe/census intent) | 2026-12-12 | method (2y) | E6, E8, E10, E12; the question itself |
| S2 | tool: landed predecessor `studies/git43-wave25-landing-1212.md` (subject row t_261212013328f73331; landed commit a60d7a449f85) | 2026-12-12 | tool (60d) | E1 corroboration; E5 file; E11/E13 previous-generation legs |
| S3 | tool: git replay this round (commit a60d7a449f85, HEAD a6574fd07902, blob equality, ancestor and burst-ref lookups, `git log --all` commit wave) | 2026-12-12 | tool (60d) | E5, E7, E9; all interval arithmetic |
| S4 | tool: `superleader/land_gate.py` `decide()` proof set, lines 110-159 (READY/SEEN/FIX/sha-prefix legs) | 2026-12-09 | tool (60d) | E2, E3, E6 bound; F1, F2 gate legs |
| S5 | tool: `studies/git43-refix-landing-1212.md` (commit->LANDED 158 s leg, probe->refill 36 s leg) | 2026-12-12 | tool (60d) | E11, E13 oldest generation legs |
| S6 | method: row-id filing decode stated in `studies/drain20-order-1210.md:133` | 2026-12-12 | method (2y) | E1, E11 filing instants (derived) |
| S7 | method: `burst/KIT_PREAMBLE.txt:23` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (2y) | E4, F2 FIX-round reading |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (60d) | Freshness verdict on this file |
| S9 | tool: `studies/git37-wave25-landing-1212.md` (01:27Z wave tiers, position-in-enumerated-subset rule) | 2026-12-12 | tool (60d) | Tier scheme; E8 subset labelling |

In-threshold dated sources: S1-S9 = 9 (>=5 required).

## Proven math (any age, not counted above)

- Little's law (Little, 1961): a seat at zero open goals is an empty queue
  slot; the refill question is arrival timing (probe->filed), not service
  blame — F5 is stated as observation, not a rate.

## Risks / open questions

- E6, E8, E10 and E12 rest on this brief alone (tier B). A second seat's
  fill24b study or the lead's census note corroborating the wave window or
  the 2026-12-12T03:40:27Z probe would cross-check them; this study does
  not claim that corroboration.
- If the READY/SEEN note seconds surface, READY->LANDED tightens from the
  [0, 228] s bound and F2's first-try wording can be re-graded; until then
  only the commit leg may be quoted as a measurement.
- The census snapshot (7 READY awaiting verdicts, E12) is frozen at brief
  time (probe 2026-12-12T03:40:27Z) and decays immediately; cite it only
  with its freeze, never as current state.
- E9's extra git6 commit is a git-side fact (M); identifying it as the hub
  wave's 25th flip would need that flip's second, which no source read here
  states. The mainland ordinal therefore stays open (F4).

## FILES

- studies/git43-wave29-landing-1212.md (new; only file in the committed diff)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave29-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 before commit: grep count 45 (>= 5); freshness summary
dated=9, oldest source in threshold, exit 0 (full suite last line on the
row READY note).
