# git43 lands in the 2026-12-12T04:26:47Z wave: commit->LANDED 152 s, READY leg only bounded, zero again at the 2026-12-12T04:30:34Z probe

Study date: 2026-12-12
Row (this study): t_26121204311184d765 (git43, SL-GOAL fill22, cycle138 replacements)
Slug: studies/git43-wave32-landing-1212.md
Subject row: t_261212034114dec1d1 (git43, SL-GOAL fill24b, cycle133 replacements;
filed 2026-12-12T03:41:14Z by row-id decode; done/LANDED 2026-12-12T04:27:03Z per
this row's brief allocation; landed commit cf96fd002011, measured here)
Hub freezes (this row's brief, tier B): burst wave 2026-12-12T04:26:47Z to
2026-12-12T04:27:41Z (25 flips in 54 s); leader probe 2026-12-12T04:30:34Z
(OPEN=0 for each of the 22 allocated seats); census state at brief freeze:
11 READY rows still await verdicts; the 7 HELP-blocked rows are still blocked;
fill16 rows reported as 16 claimed-stuck BURST brief-404 (mirror lag), of which
this row's brief was readable, so that wait does not apply here; the git15 row
is evidence only (WORKFLOW-PATCH proof landed per brief).
Repo freeze (this measurement): HEAD f4ea304727ec2e00dcf7b1b5fe41d7496c611a27,
committer 2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z.

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: audit my own just-landed row t_261212034114dec1d1 through the fill22
  wave32 landing: claim/SEEN -> READY (at/by/sha) -> LANDED (note sha/at), the
  READY->LANDED latency, first-try vs FIX rounds, brief-404/mirror lag if any,
  and squash equivalence of the LANDED sha verified here rather than taken
  from the lander's note. Then >=5 dated sources and a ranked fleet lesson
  (first = do first).
- BEST: Winner: grade every leg M (git/code measured 2026-12-12), B
  (hub/brief-stated, not re-measurable in this clone) or NIC (not in clone),
  borrowing the tier scheme of `studies/git43-wave29-landing-1212.md`
  (2026-12-12), the subject row's own landed study. The commit leg is
  measured; READY/SEEN/FIX seconds are bounded or named missing, never
  invented; squash equivalence is tested against git, not asserted. Options
  rejected: quoting commit->LANDED (152 s) as READY->LANDED (invents the
  READY second), and calling the landing certified first-try (a hub FIX +
  same-sha re-READY leaves no git trace).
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

Stand-down: `studies/git43-wave32-landing-1212.md` did not exist before this
round (brief CHECK grep exit 2, 2026-12-12; `studies/` held 302 entries and no
wave32 file), so Done-when 0 is not triggered.

## Scope note

This study audits the fill24b row t_261212034114dec1d1 itself — the row that
carried `studies/git43-wave29-landing-1212.md` — landing in the
2026-12-12T04:26:47Z wave. It does not redo that study's subject (row
t_261212022442d5ee6c, LANDED 2026-12-12T03:29:26Z); that chain is cited where
a comparison leg needs it. Context rows named in this brief are evidence only
and are not touched: the 11 READY rows still awaiting verdicts at freeze; the
fill16 rows reported as 16 claimed-stuck BURST brief-404 (mirror lag) — this
row's brief was readable, so that wait does not apply here; the git15 row
(WORKFLOW-PATCH proof landed, evidence only); and the 7 HELP-blocked rows,
still blocked at freeze. Note the seat/row split the brief names: git13, git28
and git29 each have a separate blocked row while a different row of theirs
landed in this wave (git13 2026-12-12T04:27:01Z, git28 2026-12-12T04:26:49Z,
git29 2026-12-12T04:27:37Z, tier B) — no such separate blocked row is named
for git43 in this brief.

## Question

Subject row t_261212034114dec1d1 was filed 2026-12-12T03:41:14Z (decode) and
LANDED 2026-12-12T04:27:03Z (brief) inside a 25-flip wave. By the probe at
2026-12-12T04:30:34Z the git43 seat again holds zero open goals. Which note
legs can this repo prove, what is the READY->LANDED latency really bounded
by, was there a FIX round, is the landed commit squash-equivalent to the
burst work, and what should happen automatically at the next zero probe?

## Evidence table

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-12T03:41:14Z (row-id decode `t_261212034114...`, derived; corroborated at `studies/git43-wave29-landing-1212.md:4,101`) | M (derived) | Filing instant; 47 s after the previous probe 2026-12-12T03:40:27Z (B) | Claim by whom — no claim note is in clone |
| E2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:50,145-147`) | Nothing alone | That a checker saw the work before READY |
| E3 | READY note (`READY <branch> <sha>`) | second not in clone; form at `superleader/land_gate.py:43-47,62-67` | NIC (form: M) | A required input shape only | Its occurrence or second; READY->LANDED is bounded at E6, not measured |
| E4 | FIX round for this row | no FIX note stated for t_261212034114dec1d1 in brief or git; exactly one landed commit touches the allocated file in `git log --all` | B (negative) / M (one commit) | No evidenced FIX round; contrast the git15 row named in the predecessor brief, where a FIX leg is named explicitly | Certified first-try: a same-sha re-READY after a hub-side FIX would still leave one commit |
| E5 | Landed commit | cf96fd0020117da6113cff2e8f4d44556fe2abea, committer 2026-12-11T23:24:31-05:00 = 2026-12-12T04:24:31Z, parent dbef623261f5; subject names git43 + t_261212034114dec1d1 + slug; diff vs parent adds only `studies/git43-wave29-landing-1212.md` (257 insertions) | M | The subject work landed as exactly its allocated file; PASS-ID by row id in subject | Any hub note second — git carries no notes |
| E6 | Hub LANDED flip | 2026-12-12T04:27:03Z (this brief's git43 allocation); commit->LANDED 152 s (M+B derived); READY->LANDED therefore in [0, 152] s if READY named this sha after the commit (derived bound, gate rule `superleader/land_gate.py:110-159`) | B (second) | Wave position (E8); the commit leg | An exact READY->LANDED latency — quoting 152 s as that latency would invent the READY second |
| E7 | Squash equivalence, verified here | landed commit is ancestor of HEAD f4ea304727ec; blob of the file at cf96fd002011 = blob at HEAD = 18858ab44e5a80a6d4868cfba942b6ad8f812e5f; the burst ref `origin/burst/t_261212034114dec1d1` does not resolve (lookup fails, 2026-12-12) and this allocation states no LANDED sha text to check against | M (git) | PASS-ID plus content survival: nothing amended the file after landing, and the landed diff is the single allocated file | Strict squash equivalence vs the burst head tree — the burst head is gone from this clone, so that diff cannot be replayed here |
| E8 | Hub wave position | wave 2026-12-12T04:26:47Z-04:27:41Z (54 s, 25 flips, brief); git43 at 16 s into the window (29.6%), 38 s before its end; 8th of the 22 enumerated allocation seconds (gaps 2-6 s, median 2 s over 21 gaps, derived); the brief names git32's 04:26:47Z as FIRST flip and git23's 04:27:41Z as LAST flip of the wave | B (seconds) / derived | Early batch position; the 3 unenumerated flips' seconds are not in this allocation | A "8th of 25" claim on the hub clock — 3 flip seconds are missing |
| E9 | Git commit-wave position | 25 mainline commits 2026-12-12T04:24:18Z-04:25:00Z (42 s, M); git43's commit is 8th of those 25, 13 s into the span; the 3 commits beyond the 22 allocations are git8 SL-PLAN round 30 (areas I), git9 SL-PLAN round 30 (areas A B) and git2 wave30 study, all after git43 in commit order; relative seat order of the 22 enumerated seats is identical in hub and git order, seat for seat (derived, M+B) | M | A second, git-side order, agreeing with hub relative order on all 22 enumerated seats this wave; the 3 extra commits explain 25 commits vs 22 allocations | Which hub flips the 3 extra commits corresponded to — their flip seconds are not enumerated (E8) |
| E10 | Leader probe after landing | 2026-12-12T04:30:34Z: OPEN=0 (brief); 211 s after E6 (derived) | B | The seat is zero again; a landing drains its one open goal | That the landing failed or was reversed — E5/E7 refute that |
| E11 | Refill filed | this row t_26121204311184d765 filed 2026-12-12T04:31:11Z (decode, derived), 37 s after E10; previous generations: 47 s (`studies/git43-wave29-landing-1212.md:101`), 38 s (`studies/git43-wave25-landing-1212.md:88`), 36 s (`studies/git43-refix-landing-1212.md:91`) | M (derived) / B (probe) | The refill trigger fired again within a minute of the zero reading, four generations running | A refill service-level: four samples (36 s, 38 s, 47 s, 37 s) are observations, not a rate |
| E12 | Census context at brief freeze | 11 READY awaiting verdicts; 7 HELP-blocked still blocked; fill16 16 claimed-stuck brief-404 rows untouched (evidence only; this brief readable, tier B); git15 row untouched (evidence only) | B | State at freeze only; git43's subject row is in none of these sets | Current state at any later reading — the snapshot decays as verdicts land |
| E13 | Previous-generation comparison | predecessor commit legs: 228 s (`studies/git43-wave29-landing-1212.md:103`), 198 s and 158 s (`studies/git43-wave29-landing-1212.md:103`, citing the two generations before it); this row's commit leg is 152 s, 76 s shorter than the predecessor (-33.3%, derived) | M+B | Commit legs compare across generations; four git43 legs (158 s, 198 s, 228 s, 152 s) are a sample, and the rise breaks | A trend in either direction — n=4 with no cause in clone proves neither (F6) |

Derived chain arithmetic (recomputed this round, 2026-12-12):

- Filed->commit (E1->E5) 2597 s; commit->LANDED (E5->E6) 152 s;
  filed->LANDED (E1->E6) 2749 s; LANDED->probe (E6->E10) 211 s;
  probe->refill filed (E10->E11) 37 s.
- Hub wave: span 54 s; git43 offset 16 s (29.6%), 38 s before the end;
  enumerated gaps median 2 s (min 2, max 6) over 21 gaps.
- Git commit wave: span 42 s (2026-12-12T04:24:18Z-04:25:00Z), git43 commit
  13 s after its start and 8th of 25 by committer stamp (M).
- The landed diff is 257 insertions; the file it added is 257 lines. The two
  numbers are equal because the diff is the whole new file, and neither is
  evidence for the commit->LANDED leg of 152 s.

## Findings

**F1 - The chain closes at the commit leg; READY->LANDED is a bound, not a
number.** Filed->commit 2597 s and commit->LANDED 152 s are derivable
(E5, E6). The READY second, the SEEN second and any claim second are NIC
(E2, E3, E11 probe leg is B). Under the gate the lander mirrors (`decide()`,
`superleader/land_gate.py:110-159`, 2026-12-06), a READY naming this sha
must postdate the commit and precede the flip, so READY->LANDED lies in
[0, 152] s. Any tighter figure would invent a hub timestamp.

**F2 - No evidenced FIX round, which is weaker than certified first-try.**
This allocation names no FIX for t_261212034114dec1d1, git shows one landed
commit for the file, and the lander gate holds on any FIX after the newest
READY (`superleader/land_gate.py:134-137`; K05,
`burst/KIT_PREAMBLE.txt:23`). That supports "landed with no FIX round in
evidence". It does not certify first-try, because a hub-side FIX plus
same-sha re-READY leaves no extra commit for git to show (E4).

**F3 - Squash equivalence is only partially verifiable, and the missing leg
is named.** Verified here (M, 2026-12-12): the landed commit resolves, is an
ancestor of HEAD, its diff vs its parent is exactly the allocated file, and
the file blob at the landed commit equals the blob at HEAD — identity PASS
and content survival. Not verifiable here: equality with the burst head's
tree, because the burst ref no longer resolves in this clone and the
allocation states no LANDED sha text (E7). Pairing the commit to the row
rests on the row id in the commit subject, never on the 152 s clock gap.

**F4 - Two orders, two clocks, one landing — and this wave they agree seat
for seat on the enumerated subset.** Hub flip order puts git43 8th of 22
enumerated seconds, 16 s into a 54 s wave (E8, tier B). Git committer order
puts its commit 8th of 25 commits in a 42 s mainline chain whose 3 extra
commits (git8, git9, git2) all sit after git43 (E9, tier M). Seat-by-seat
the 22 enumerated seats appear in the same relative order in both queues
this wave (derived). That agreement is a property of this wave's two
queues, observed here; it does not license substituting one ordinal for the
other in the next wave. Note git43 is 8th in both counts this time only
because every extra commit landed after it in git order.

**F5 - Zero-at-probe recurs and refill follows within a minute, four
generations running.** Probe->refill filed: 36 s, 38 s, 47 s, then 37 s
(E11). This generation: LANDED 2026-12-12T04:27:03Z -> probe OPEN=0 at
2026-12-12T04:30:34Z (211 s) -> this row filed 37 s after the probe. A wave
landing predictably drains the seat; the zero reading is the refill trigger,
not an anomaly. Four samples are observations, not a rate (E11).

**F6 - The git43 commit leg reverses; say sample, not trend.** Commit->LANDED
for this seat's last four landed rows: 158 s, 198 s, 228 s, then 152 s
(E13, M+B). The predecessor study's three-leg rise (158 s, 198 s, 228 s)
does not continue — it breaks. The steps are arithmetically real and
causally unexplained by anything in clone: the READY second that would
localise the wait is NIC in all four generations (E3). Any "the lander is
speeding up" (or slowing) claim from n=4 would invent a cause.

Honest negatives: no hub recompute was possible offline (no board DB in
this clone), so E6, E8, E10 and E12 are quoted with timestamps, never
recomputed. Committer stamps carry -05:00 offsets and are converted to UTC
above, never grouped by local date part. The 25-commit git chain (E9) is a
mainline fact; which hub flips the git8/git9/git2 commits corresponded to
are not stated anywhere read here and are not asserted.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — READY
   (branch, sha, second), SEEN second, FIX-check result, burst head sha and
   landed sha — before the burst branch dies. This row shows the cost: the
   verified legs end at the commit, READY->LANDED stays a [0, 152] s bound
   forever from clone evidence, and squash equivalence vs the burst tree
   became unverifiable the moment the burst ref stopped resolving (E3, E7).
2. **Quote READY->LANDED only as a bound when the READY second is NIC**
   ([0, 152] s here, E6); quote commit->LANDED (152 s here; 228 s, 198 s and
   158 s for the three predecessor generations, E13) only as a commit leg.
   Never merge the two.
3. **Report first-try as "no FIX round in evidence", never as certified,
   unless the hub chain is attached** (E4, F2). Where a FIX round did
   happen, the form that proves it is already in use: the FIX leg named
   explicitly (the predecessor brief named git15's FIX sha, tier B).
4. **Verify squash equivalence while the burst head lives**: diff burst
   head tree vs landed tree for the allocated file at flip time and record
   both blob ids on the row. Retrospectively, PASS-ID + blob survival
   (E7) is the strongest available verdict — say so, do not upgrade it.
5. **Refill on the zero probe reading, automatically** (211 s LANDED->probe
   here; probe->filed 37 s, previous generations 36 s, 38 s and 47 s; E10,
   E11, F5). Do not wait for a seat to be noticed idle.
6. **Enumerate all 25 flip seconds before ranking mainland positions**
   (E8, E9): write "8th of 22 enumerated", keep git commit order (8th of
   25, M) in its own column, and state every freeze on the line that uses
   it (hub probe 2026-12-12T04:30:34Z; repo HEAD 2026-12-12T04:53:05Z).
   Seat-for-seat agreement of the two orders this wave (F4) is reported as
   an observation, never assumed for the next wave.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief t_26121204311184d765 (fill22 allocation git43, wave/probe/census intent) | 2026-12-12 | method (2y) | E6, E8, E10, E12; the question itself |
| S2 | tool: landed predecessor `studies/git43-wave29-landing-1212.md` (subject row t_261212034114dec1d1; landed commit cf96fd002011) | 2026-12-12 | tool (60d) | E1 corroboration; E5 file; E11/E13 previous-generation legs |
| S3 | tool: git replay this round (commit cf96fd002011, HEAD f4ea304727ec, blob equality, ancestor and burst-ref lookups, `git log --all` commit wave) | 2026-12-12 | tool (60d) | E5, E7, E9; all interval arithmetic |
| S4 | tool: `superleader/land_gate.py` `decide()` proof set, lines 110-159 (READY/SEEN/FIX/sha-prefix legs) | 2026-12-06 | tool (60d) | E2, E3, E6 bound; F1, F2 gate legs |
| S5 | tool: `studies/git43-refix-landing-1212.md` (commit->LANDED 158 s leg, probe->refill 36 s leg) | 2026-12-12 | tool (60d) | E11, E13 oldest generation legs |
| S6 | method: row-id filing decode stated in `studies/drain20-order-1210.md:133` | 2026-12-12 | method (2y) | E1, E11 filing instants (derived) |
| S7 | method: `burst/KIT_PREAMBLE.txt:23` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (2y) | E4, F2 FIX-round reading |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (60d) | Freshness verdict on this file |
| S9 | tool: `studies/git2-wave30-landing-1212.md` (2026-12-12 wave, landed in this same git chain; enumerated-subset labelling) | 2026-12-12 | tool (60d) | Tier scheme; E8 subset labelling |

In-threshold dated sources: S1-S9 = 9 (>=5 required).

## Proven math (any age, not counted above)

- Little's law (Little, 1961): a seat at zero open goals is an empty queue
  slot; the refill question is arrival timing (probe->filed), not service
  blame — F5 is stated as observation, not a rate.

## Risks / open questions

- E6, E8, E10 and E12 rest on this brief alone (tier B). A second seat's
  fill22 study or the lead's census note corroborating the wave window or
  the 2026-12-12T04:30:34Z probe would cross-check them; this study does
  not claim that corroboration.
- If the READY/SEEN note seconds surface, READY->LANDED tightens from the
  [0, 152] s bound and F2's first-try wording can be re-graded; until then
  only the commit leg may be quoted as a measurement.
- The census snapshot (11 READY awaiting verdicts, E12) is frozen at brief
  time (probe 2026-12-12T04:30:34Z) and decays immediately; cite it only
  with its freeze, never as current state.
- E9's 3 extra git commits are git-side facts (M); identifying them as 3 of
  the hub wave's 25 flips would need their flip seconds, which no source
  read here states. The mainland ordinal therefore stays open (F4).

## FILES

- studies/git43-wave32-landing-1212.md (new; only file in the committed diff)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave32-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 before commit: grep count 48 (>= 5); freshness summary
dated=10, oldest=2026-12-06 in threshold, exit 0 (full suite last line on
the row READY note).
