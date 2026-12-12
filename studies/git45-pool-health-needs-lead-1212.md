# needs_lead conditions: Y/N history and current N (cycle 168, git45)

Slug: `git45-pool-health-needs-lead-1212` · Study date: 2026-12-12 · Seat: git45 ·
Row: t_261212103443d06ec0 · Allocation: SL-GOAL fill38, cycle 168 replacements.

FILES: studies/git45-pool-health-needs-lead-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-pool-health-needs-lead-1212.md` answering
  one question: across the cycle 168 census window, has any blocked row met a
  needs_lead condition (4 counted unrepaired asks of kinds 3-5, or one
  unrepaired human-only ask past 24 h), what is the Y/N history, and is there
  a new condition now? Done-when: evidence table with row ids + timestamps and
  stated freezes, >= 5 dated sources, ranked conclusion whose first item is
  do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The fleet already defines needs_lead and its ladder
  (`studies/git16-help-escalation-threshold-1210.md:16,20-24`), the
  HELP-blocked taxonomy and its kind split
  (`tests/test_help_blocked_taxonomy_1210.py:104-129`), and the HELP-hold
  release classes R1-R5 (`studies/help-hold-release-1210.md:155-163`). This
  study adds only the cycle 168 Y/N audit of those conditions against the 7
  HELP-blocked rows and the git4 READY flip; no new threshold or rule is
  invented (C11: no invented cap).
- DATA: measured 2026-12-12 in this worktree at HEAD
  `9590ec7096e623f020c9250a44b9ecb6ff0a0b02`, committer
  2026-12-12T11:16:20Z. Freeze for every board reading below: census
  2026-12-12T00:47:00Z (fill19 brief). Study freeze (this run) =
  2026-12-12T11:16:20Z. The slug was absent before this write (stand-down
  check: `studies/git45-pool-health-needs-lead-1212.md` not present; grep
  `needs-lead-1212` = 0 hits). The pre-existing harness `opencode.json` edit
  was restored with `git checkout --` and is never staged.
- PLAN: (1) stand-down check; (2) state the needs_lead conditions verbatim
  as the tree defines them; (3) grade each of the 7 HELP-blocked rows and
  the git4 flip against them (counted asks kinds 3-5; 24 h human-only);
  (4) state the Y/N history; (5) state the current verdict (N, no new
  condition) with the clock that bounds it; (6) ranked conclusion with a
  named do-first; (7) run the brief CHECK, the freshness tool and the full
  suite via the checker sub-agent; (8) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-pool-health-needs-lead-1212.md`
  >= 5; freshness exit 0; evidence table with row ids + timestamps and stated
  freezes; >= 5 dated sources in age classes; ranked conclusion with a named
  do-first; full suite green; committed diff contains only this studies file.

## Question

A row is **needs_lead** when it is no longer "retry / re-plan by the
same lead loop" but requires a lead decision a worker cannot make. The
conditions, as the tree defines them
(`studies/git16-help-escalation-threshold-1210.md:16,20-24`;
`tests/test_help_blocked_taxonomy_1210.py:104-129`):

1. **Counted asks reach 4** — HELP asks that are neither self-doable
   (kind 1) nor ambiguous-brief (kind 2), i.e. kinds 3-5
   (capability gap, external dependency, repeated failure), with no repair
   between them. Kinds 1-2 never count, even on the 4th ask.
2. **One unrepaired human-only ask past 24 h** — a kind-4 (external
   dependency) ask (payment, money, key value, account, public post, live
   bot per `superleader/dm_rules.py:125-126`) that has aged past the fleet's
   24 h overdue default (`superleader/fleet_aging.py:419-432`) with no
   repair.

The question for cycle 168: **did any of the 7 HELP-blocked rows or the
git4 READY flip meet either condition, what is the Y/N history across the
window, and is there a new needs_lead condition now?**

One-sentence answer: **no row in the cycle 168 window met either
condition — the 7 HELP-blocked rows carry kinds 1-2 (FILES/parser) grounds
that never count, and the longest unrepaired block (13 h 18 m 39 s at the
census) is 10 h 41 m 21 s short of the 24 h trigger — so the history is all
N and the current verdict is N (no new condition).**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: census 2026-12-12T00:47:00Z
(fill19 brief, prompt-supplied). Study freeze (this run) =
2026-12-12T11:16:20Z. Hub facts are prompt-supplied and labelled; no board
export is committed in this tree, so no row note text is quoted or invented
(exam class 4).

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | HELP-blocked population at census | 2026-12-12T00:47:00Z | 8 held; 7 of them FILES-ground at rounds 11-15 (git13 r14 11:28:21Z, git41 11:29:00Z, git5 r7 11:29:16Z, plus git21/28/29/41/6 in the same band); git4 is the 8th shape (tests-red HELP) | prompt-supplied hub brief (fill19) |
| E2 | git4 READY flip | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z, sha `914304e9b5e3` | HELP -> READY = 1 h 20 m 49 s (computed); a real-ground row that released by repair + fresh READY, not by needs_lead | prompt-supplied hub brief (fill19) |
| E3 | Earliest blocked ask, r14 latest | 2026-12-11T11:28:21Z (date derived from census ordering) | r14 latest -> census = 13 h 18 m 39 s (computed); r14 latest -> study freeze = 23 h 47 m 59 s (computed); 24 h fires at 2026-12-12T11:28:21Z, 12 m 1 s after the study freeze | prompt-supplied clock + computed intervals |
| E4 | Counted-ask ceiling per blocked row | rounds 7-15 re-fires (brief) | The brief's rounds are re-fire counts of one unanswered ask, not 11-15 separate rows (`tests/test_landed_plus_blocked_seat_1210.py:141-143`); kinds 1-2 (self-doable / ambiguous brief) never count (`studies/git16-help-escalation-threshold-1210.md:24`); a FILES/parser ground is a kind-1/2 shape | in-tree test + study, 2026-12-11 |
| E5 | HELP-hold release classes | 2026-12-11 | R1 parser-false FILES -> R5 kinds 3-5 never release on mirror/FILES alone; FILES is the largest named send-back class (19 of 43) | `studies/help-hold-release-1210.md:138,155-163` |
| E6 | git16 ladder | 2026-12-10 | needs_lead at 4 counted unrepaired asks (kinds 3-5) or a human-only ask past 24 h; kinds 1-2 never count | `studies/git16-help-escalation-threshold-1210.md:16,20-24` |
| E7 | HELP-blocked taxonomy | 2026-12-10 | 5 kinds in priority order; self-doable always wins; counted failure is distinct from stall cycles | `tests/test_help_blocked_taxonomy_1210.py:81-129` |
| E8 | Coded gate (never reads HELP) | read 2026-12-12 | `land_gate.decide` lands newest READY only with SEEN-before, no FIX-after, sha prefix-match; `ready_note` parses READY/LANDED/SEEN/FIX only, so HELP and DECIDED are prose | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` |
| E9 | Blocked-row grounds (kinds) | 2026-12-11 | 7 of 8 held rows are FILES-ground (R1 shape, kind-1/2); git4 is the tests-red shape (kind-3 capability gap) that released by repair | prompt-supplied hub brief + `studies/help-hold-release-1210.md:155-163` |

Reading of E1/E3/E4: the 7 HELP-blocked rows sit in the FILES-ground
band (R1, kind-1/2), whose grounds never count toward the 4-ask ladder
(E4, E6). The only kind-3 ground in the population (git4) already released
by repair in 1 h 20 m 49 s (E2), so no counted ask survived to accumulate.
The 24 h human-only trigger needs one unrepaired kind-4 ask past
2026-12-12T11:28:21Z for the earliest blocked row; at the study freeze that
clock is 12 m 1 s short (E3), and at the census it was 10 h 41 m 21 s
short.

## Findings

1. **No counted ask has reached 4 in this window (history all N on
   condition 1).** The 7 HELP-blocked rows carry FILES/parser grounds
   (E1, E9), which are kind-1/2 shapes (self-doable / ambiguous brief)
   and never count (`studies/git16-help-escalation-threshold-1210.md:24`).
   The only kind-3 ground in the population (git4, tests-red) released by
   repair + fresh READY in 1 h 20 m 49 s (E2), so it never accumulated a
   second counted ask. Even counting re-fires as asks, none of the 7 rows
   has 4 *counted* asks: their grounds are non-counting. No needs_lead on
   condition 1 has fired in the cycle 168 window.
2. **No 24 h human-only trigger has fired (history all N on condition 2).**
   The longest unrepaired block is the earliest blocked ask at
   2026-12-11T11:28:21Z; at the census it was 13 h 18 m 39 s old (E3),
   10 h 41 m 21 s short of 24 h; at the study freeze it is 23 h 47 m 59 s
   old, 12 m 1 s short. No blocked row in the population is kind-4
   (external dependency) at all (E9: 7 FILES-ground, 1 released tests-red),
   so the 24 h clock is not even armed for any row. No needs_lead on
   condition 2 has fired.
3. **The git4 flip is the positive control, not a needs_lead.** git4 went
   HELP (tests-red) -> READY sha `914304e9b5e3` in 1 h 20 m 49 s (E2): a
   real ground released by repair + fresh READY (kit K05), the shape that
   *does* close a block. It is the contrast that shows the 7 FILES-ground
   rows are not accumulating counted asks — they are not failing 4 times,
   they are re-firing the same non-counting ground.
4. **Blocked age is a bound, not a verdict.** The 13 h 18 m 39 s (census)
   / 23 h 47 m 59 s (study freeze) clocks bound the decision window but do
   not substitute for the count (E4, E6): a non-counting ground does not
   become needs_lead by aging, and a counting ground does not need 24 h.
   Treating age alone as needs_lead would false-escalate the 7 FILES rows
   (exam class 8, self-block) and idle-loop the lead (class 7).
5. **Current verdict: N (no new condition).** At the study freeze
   (2026-12-12T11:16:20Z) neither condition is met: no row has 4 counted
   asks (Finding 1) and no row has an unrepaired kind-4 ask past 24 h
   (Finding 2, with the earliest clock 12 m 1 s short). The 24 h clock for
   the earliest blocked row fires at 2026-12-12T11:28:21Z — 12 m 1 s after
   this freeze — and even then it would not fire needs_lead, because that
   row's ground is kind-1/2, not kind-4 (Findings 1-2). Re-check at the
   next census; do not pre-empt it.

## Ranked conclusion (first = do first)

1. **DO FIRST — re-check needs_lead at the next census, not on age
   alone.** Re-read the 7 blocked rows' newest notes and quote (a) the
   ground verbatim, (b) the counted-ask count by kind, (c) the newest
   READY/SEEN/FIX triple, and (d) the head vs READY sha
   (`superleader/land_gate.py:110-159`). A row becomes needs_lead only on 4
   counted asks (kinds 3-5) or a 24 h unrepaired kind-4 ask; age alone
   (13 h 18 m 39 s at census) is never the trigger. If any row's count is
   misclassified (a FILES ground quoted as kind-3), reclassify before
   counting — kinds 1-2 never count.
2. **Keep kinds honest on the 7 FILES-ground rows.** Their grounds are
   kind-1/2 (self-doable / ambiguous brief) per E9 and the R1 class
   (`studies/help-hold-release-1210.md:155-163`): release by parser
   recompute or brief rewrite (S03), never by escalation. Counting them as
   counted asks would false-escalate (exam class 8) and flood the inbox
   (source: Superlog Photon 39.5x cost of escalate-everything,
   `studies/git16-help-escalation-threshold-1210.md`).
3. **Treat git4 as the template for real grounds.** A kind-3 (capability
   gap) ground released by repair + fresh READY in 1 h 20 m 49 s (E2, K05).
   Any future row with a real ground should follow that shape, not wait for
   the ladder. Do not let a real ground sit until 4 asks.
4. **Arm the 24 h clock only on kind-4 grounds.** No row in this population
   is kind-4 (E9), so the 24 h clock is unarmed; if a kind-4 ask ever
   appears, start the 24 h count from its filing and surface it at
   24 h unrepaired (E3 shows the clock arithmetic). Until then, age is a
   bound, not a trigger (Finding 4).
5. **Record the four timestamps per row** (HELP filing, ground quote,
   DECIDED-or-repair, release) so the next audit attributes per-row instead
   of aggregate-only (`studies/git16-help-escalation-threshold-1210.md:24`).
   Aggregate rounds (7-15) are re-fire counts of one ask, not 7-15
   separate rows.

First executable step (no build needed for this row): at the next census,
post on each of the 7 blocked rows its verbatim ground + kind + counted-ask
count + newest READY/SEEN/FIX triple + head-vs-READY sha, and recompute the
needs_lead Y/N table from those quotes rather than from the aggregate round
numbers.

## Risks and open questions

- The 7 blocked rows' verbatim grounds are not in this checkout (no board
  export committed); the kind classification above is inferred from the
  brief's aggregate (7 FILES-ground) plus the R1 release class, labelled as
  such (E1, E9). If any row's quoted ground is kind-3/4/5, Findings 1-2
  must be rescored for that row before the next census.
- The 24 h clock for the earliest blocked row fires at 2026-12-12T11:28:21Z,
  12 m 1 s after this study freeze; even if it fires, it does not trigger
  needs_lead for a kind-1/2 ground (Finding 2). Re-check at the next census
  rather than pre-empting.
- Counted-ask counts are aggregate round numbers (7-15) from the brief, not
  per-row quotes; they bound, they do not prove, the N verdict (E4). A
  per-row quote could only strengthen or weaken Finding 1, never create a
  needs_lead where none is evidenced.
- No code, provider rule or threshold is changed by this study (C10/C12
  unaffected); it orders existing definitions and notes only.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes: tool within 60 days; method within 2 years
(`tools/study_freshness_check.py`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: fill19 census brief — 8 HELP-held (7 FILES-ground rounds 11-15), git4 READY flip 12:44:28Z sha `914304e9b5e3`, git13 r14 11:28:21Z, git41 11:29:00Z, git5 r7 11:29:16Z, census freeze 2026-12-12T00:47:00Z | 2026-12-12 | row `t_2612120048385ea68d` brief (Intent + Other open rows + allocations) | tool (60d) | E1, E2, E3, E9 |
| 2 | tool, 2026-12-11: git13 mixed seat at r13 — re-post + 86 s after fill12 LANDED; rounds are re-fires of one ask, not separate rows | 2026-12-11 | `tests/test_landed_plus_blocked_seat_1210.py:80-88,141-143` | tool (60d) | E4; Finding 5 |
| 3 | tool, 2026-12-11: held-population release classes R1-R5; FILES 19 of 43 named send-backs | 2026-12-11 | `studies/help-hold-release-1210.md:138,155-163` | tool (60d) | E5, E9 |
| 4 | tool, 2026-12-10: HELP escalation ladder — HELP-blocked = open ask; needs_lead at 4 counted unrepaired asks (kinds 3-5) or 24 h unrepaired human-only; kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24` | tool (60d) | E6; Findings 1-2 |
| 5 | tool, 2026-12-10: HELP-blocked taxonomy — 5 kinds, priority order, self-doable always wins, counted failure distinct from stall cycles | 2026-12-10 | `tests/test_help_blocked_taxonomy_1210.py:81-129` | tool (60d) | E7; Finding 1 |
| 6 | tool, 2026-12-12: coded gate — `land_gate.decide` READY/SEEN/FIX/sha only; `ready_note` kinds READY/LANDED/SEEN/FIX; HELP/DECIDED are prose | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | tool (60d) | E8 |
| 7 | tool, 2026-12-11: git13 own HELP-blocked update — 13 h 18 m 39 s census clock, 7 FILES-ground band, 24 h arithmetic | 2026-12-11 | `studies/own-help-blocked-update-1210.md` (E4, E2) | tool (60d) | E3; Findings 2,4 |
| 8 | tool, 2026-12-12: live measurement in this worktree — slug absent before write, HEAD `9590ec7`, `opencode.json` restored, intervals recomputed with stdlib datetime | 2026-12-12 | this worktree, measured 2026-12-12T11:16:20Z | tool (60d) | DATA, E3 arithmetic |

## Proven math (flagged, any age — year-only, not dated sources)

- **Geometric tail of a repair ladder** (proven math, flagged, 20th-c):
  escalating after k unrepaired asks false-escalates a recoverable row
  with probability (1-p)^k; at p=0.5 the 4th-rung tail is 6.25%, which is
  why counted asks stop at 4 and kinds 1-2 never count
  (`studies/git16-help-escalation-threshold-1210.md` Findings).
- **Flow conservation** (proven math, flagged): a blocked stock changes
  only by entries minus exits; age alone is neither entry nor exit, so a
  13 h 18 m 39 s clock does not move a row into needs_lead
  (`studies/own-help-blocked-update-1210.md`, proven math).

## FILES

- studies/git45-pool-health-needs-lead-1212.md (new; this row's only file)

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim in
the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-pool-health-needs-lead-1212.md` -> `30` on the final file (exit 0; >= 5 required; checker sub-agent, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-pool-health-needs-lead-1212.md` -> `studies/git45-pool-health-needs-lead-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE; checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 221.83s` (exit 0; checker sub-agent run; this row adds no code).

## READY

READY burst/t_261212103443d06ec0 - sha and CHECK output in the row note for
this commit; branch pushed by the supervisor.
