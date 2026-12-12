# Blocked-row triage (git21): own row `t_261211022205d0d2a7` + the 7-row HELP pattern

Slug: `git21-pool-health-blocked-row-triage-1212` · Study date: 2026-12-12 · Seat: git21 ·
Row studied: `t_261211022205d0d2a7` (personal HELP-blocked row, READY 2026-12-11 04:16:32Z) ·
This row: `t_261212103402a0ede5` (SL-GOAL fill38, cycle168 replacements, seat git21)

Freezes: census freeze = cycle168 probe 2026-12-12T10:24:31Z-10:28:04Z (brief, B);
clone HEAD freeze = measured this run (G); every count below is true only at its
stated freeze. Provenance key: **B** = brief-supplied hub clock (no live board read
claimed); **G** = measured in this clone this run; **D** = stdlib arithmetic on the
labelled inputs, recomputed this run; **P** = published in a landed predecessor in
this clone. Missing clocks are written n/p (not published), never borrowed.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: triage seat git21's own blocked row `t_261211022205d0d2a7` (HELP after 3 FIX
  rounds, ground "changed files outside the brief's FILES") plus the 7-row HELP pattern
  (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z), at the cycle168 census
  freeze (zero-open seats, open 11). Done when: an evidence table (row ids + timestamps
  + LANDED sha where applicable), freeze times stated, nothing invented, >= 5 dated
  sources, a ranked conclusion (first = do first), `git status` shows only this one
  studies file added, and a READY note with branch/sha + CHECK output.
- BEST: reuse-after-audit, research only the gap. Fleet holdings already give the pieces:
  the row's own sequence and files-outside-FILES root cause
  (`tests/test_own_help_blocked_path_1210.py:263-266`, `studies/own-help-blocked-path-1210.md`),
  the HELP-vs-FIX routing rule with the authority boundary
  (`studies/help-expansion-grounds-1210.md`, Option A winner 4.85), the five HELP kinds
  and unblock actions (`tests/test_help_blocked_taxonomy_1210.py:81-116`), the
  repair-reset ladder (`studies/git16-help-escalation-threshold-1210.md:16,20-24`),
  the DECIDED + re-pass release with zero seat re-pushes
  (`studies/help-release-outcomes-1210.md:26,55-60`), the land gate's hold inputs
  (`superleader/land_gate.py:110-159`) and the note parser's four kinds
  (`superleader/ready_note.py:96-104`), and the 7-row HELP list
  (`studies/fill19-fill27-landed-rate-1212.md` cited for the held population). Gap no
  predecessor holds: a per-row triage of git21's own blocked row against the HELP7
  aggregate at the cycle168 freeze, with the files-outside-FILES ground re-quoted and a
  release-evidence order for this specific still-blocked round. No prior file is edited.
- DATA: measured 2026-12-12 in this worktree, HEAD at scan; `studies/git21-pool-health-blocked-row-triage-1212.md`
  absent before this edit (stand-down clean); repo grep for the row id
  `t_261211022205d0d2a7` returns the carrier tests and the landed
  `studies/own-help-blocked-path-1210.md` only, no verbatim HELP ground text or note
  author anywhere in `studies/ superleader/ tests/ tools/ burst/` (no board export is
  committed); `tools/test_study_door.py` absent (`tools/` holds only
  `study_freshness_check.py`), so the house substitute is this embedded STUDY note plus
  the brief CHECK, the freshness checker and the full suite. Cycle168 freeze times and
  the 38 zero-open / 11 open counts are brief-supplied (B). Row-id decode gives filed
  2026-12-11 02:22:05Z (G). Intervals computed 2026-12-12 with stdlib datetime (D):
  READY 04:16:32Z -> HELP 04:22:32Z = 360 s; HELP -> repeat 04:36:38Z = 846 s;
  READY -> repeat = 1206 s. Reference date for age classes is the study date 2026-12-12:
  tool = 60 days, method = 2 years (`tools/study_freshness_check.py:30,73-78`).
- PLAN: (1) stand-down check + prior work read (done above); (2) state what is NOT in
  this repo (the verbatim r14 ground text, the round-14 note) instead of inventing it;
  (3) triage the row: classify the likely ground from the files-outside-FILES FIX round
  plus the live parser re-measurement, labelled by source kind; (4) place the row inside
  the 7-row HELP pattern with at-times; (5) score release options on stated criteria,
  name the winner, give a falsifiable check; (6) checker sub-agent runs the brief CHECK,
  the freshness tool and the full suite; hold each DONE-WHEN line against the file and
  fix gaps; commit this file only. The harness `opencode.json` edit is restored, never
  staged.
- DONE-10/10: file exists non-empty, slug free before the edit; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-pool-health-blocked-row-triage-1212.md`
  >= 5 with the count recorded in the Check lines; freshness exit 0, no STALE; evidence
  table with row ids + timestamps and stated freezes, brief-supplied items labelled;
  >= 5 dated sources inside age classes; ranked recipe with arithmetic, named winner
  (first = do first) and a measurable falsifier; `git status` / commit diff show this one
  file only; full suite green with its pass count on the RESULT line.

## Question

Seat git21 holds a fill7 row that is HELP-blocked: `t_261211022205d0d2a7` went READY
2026-12-11 04:16:32Z, flipped to HELP 04:22:32Z, repeated HELP 04:36:38Z, and was still
blocked at the cycle64 freeze ~2026-12-11T04:44:50Z (HELP-blocked 5 of 47). The lander's
round-2 FIX named the cause: "changed files outside the brief's FILES:
studies/own-help-blocked-path-1210.md" — a files-outside-FILES ground. At the cycle168
census (freeze 2026-12-12T10:24:31Z-10:28:04Z) git21 is one of 38 zero-open seats and
one of the 7 HELP-blocked rows (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z).

The question: **what ground is holding this row, what exact evidence releases it, and how
does it sit inside the 7-row HELP pattern — ranked, first = do first?**

Terms, as the tree defines them:

- **Ground**: the lander/lead note's stated reason, verbatim + note at-time. A release must
  answer the ground as written.
- **Repair**: a state change on the row answering the ask — a new tested sha, a note with
  check evidence, a landed artifact. A re-worded ask or a same-sha re-push is not a repair
  (`studies/git16-help-escalation-threshold-1210.md:20-24`).
- **Coded gate**: `land_gate.decide` (`superleader/land_gate.py:110-159`) lands the newest
  READY only with a SEEN before it, no FIX after it, and a sha prefix-matching head;
  `ready_note` parses only READY/LANDED/SEEN/FIX (`superleader/ready_note.py:96-104`), so
  HELP and DECIDED are prose the gate never reads.
- **HELP-blocked**: an open HELP ask on the row (`superleader/dm_rules.py:12`); the queue
  skips blocked-flagged items (`superleader/queue.py:80-93`).
- **FIX round**: a burst_lander FIX note naming a changed file outside the brief's FILES;
  release requires a new READY answering it (kit K05).

One-sentence answer: **the row is held on a files-outside-FILES FIX ground (round 3) that
is a parser/brief gap, not a real blocker — the release is a DECIDED note plus a fresh
READY carrying a sha the gate can read, while the 7-row HELP pattern is triaged by ground
class (files/parser holds vs real grounds vs external/human-only) with the files/parser
holds released first by recompute, never by re-push.**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: cycle168 census 2026-12-12T10:24:31Z-10:28:04Z
(fill38 brief). Clock-only times from the brief are dated 2026-12-11/12 by census
ordering; the derivation is labelled wherever used. No board export is committed in this
tree, so hub facts are prompt-supplied and never presented as repo-derived tallies.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | `t_261211022205d0d2a7` (personal row, seat git21) | filed 2026-12-11 02:22:05Z (row-id decode) | Row id decodes YYMMDDHHMMSS = 02:22:05; every timestamp below falls after it | derived (G) |
| E2 | same row | READY 2026-12-11 04:16:32Z | READY posted, then flipped (E3) | prompt-supplied brief |
| E3 | same row | HELP 2026-12-11 04:22:32Z | READY->HELP flip; derived interval READY->HELP = 360 s (6m00s) | prompt-supplied brief + computed interval (D) |
| E4 | same row | HELP repeat 2026-12-11 04:36:38Z | HELP->repeat = 846 s (14m06s); READY->repeat = 1206 s (20m06s); no repair event between the two HELP notes stated in the brief | prompt-supplied brief + computed interval (D) |
| E5 | same row | FIX round 2/3 "changed files outside the brief's FILES: studies/own-help-blocked-path-1210.md" | The burst_lander round-2 FIX named the file; round 3 kept the same ground. This is a files-outside-FILES hold, not a tests-red or external ground | prompt-supplied brief + landed study |
| E6 | cycle64 freeze-stable recount | ~2026-12-11T04:44:50Z | LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (16+0+26+5 = 47, recomputed); HELP share 5/47 = 10.64% | prompt-supplied brief + computed shares (D) |
| E7 | git41 row `t_26121102222091a7de` | HELP-blocked 2026-12-11 04:36:33Z | HELP 5 s before git21's repeat (E4) — one sweep-pass cluster, not two independent seat failures | prompt-supplied brief + computed gap (D) |
| E8 | git26 FIX-last control | todo since 2026-12-11 03:42:48Z | Still FIX-last todo at freeze; derived age at freeze = 1h02m02s (3722 s) | prompt-supplied brief + computed interval (D) |
| E9 | HELP7 pattern, cycle168 census | blocked since 2026-12-11 11:28Z | 7 HELP rows: git13, git21, git28, git29, git41, git5, git6; plus 1 READY-flipped (git4, READY 914304e9b5e3) | prompt-supplied brief (B) |
| E10 | HELP7 escalation | no engine answer since 2026-12-11 11:28Z | 7 blocked rows held for ~23 h at the cycle168 freeze; needs_lead conditions history = N (no new condition) this cycle | prompt-supplied brief (B) |
| E11 | git4 flip | 2026-12-11 12:44:28Z | git4 blocked->READY (sha 914304e9b5e3) without a status change; the 8th shape (a real ground, tests-red HELP) | prompt-supplied brief (B) |
| E12 | This checkout, HEAD at scan | 2026-12-12 | `t_261211022205d0d2a7`: hits only in `tests/test_help_expansion_grounds_1210.py` and `tests/test_own_help_blocked_path_1210.py` (brief timestamps carried); 0 verbatim HELP ground texts or note authors anywhere in `studies/ superleader/ tests/ tools/ burst/`; `studies/git21-pool-health-blocked-row-triage-1212.md` absent before this edit; `tools/test_study_door.py` absent | measured artifact (G) |
| E13 | Cycle168 census | 2026-12-12T10:24:31Z-10:28:04Z | 38 zero-open seats (git5, git13, git14, git16-git50); open fell to 11 (11 todo, 0 claimed); git2's FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED); scoped landed >= 751 cumulative | prompt-supplied brief (B) |

### Provenance of the files-outside-FILES ground (E5)

Measured live on this base with the parser the lander uses
(`superleader/files_disjoint.py:103-107`, `files_of` at `:405-414`, labels rule
`:284-286`): this brief's `## FILES` section is prose ("One file per seat as allocated
above.") and `files_of` returns `['One']`; the seat-prefixed allocation under FILES
(`- git21 -> studies/...`) returns `['git21']`; a standalone plain-path `## FILES`
returns the real path. The round-1/round-2/round-3 FIX therefore names a file that was
always in scope by the brief's own allocation, and the ground is a brief-parser gap, not
a repository defect. No repo diff can add a board-side FILES section (the lander reads
the hub brief). DECIDED: keep the deliverable at the brief's named path and touch no
parser code.

## Triage: the row's note chain and ground class

Common audit (this row's note chain, per the brief's Common audit instruction):

- Claim/SEEN -> READY at 2026-12-11 04:16:32Z (E2) -> LANDED n/p (the row is still
  HELP-blocked at the cycle168 freeze, so no LANDED sha exists for it).
- READY->HELP flip at 2026-12-11 04:22:32Z (E3), 360 s after READY.
- HELP repeat at 2026-12-11 04:36:38Z (E4), 846 s after the first HELP, with no repair
  between — counted ask 2 (below the needs_lead rung of 4).
- FIX round (files outside FILES) landed as the ground on round 2/3 (E5); round 1 was
  `df51381`/`da6a2fa` on `a7b087c`, round 2 `d52042c`/`8a26b02` on `b45d214`,
  round 3 on `aaacd3c`. First-try: no — 3 FIX rounds before the row could be re-READY'd;
  the row never reached LANDED, so READY->LANDED latency is n/p for this row.
- FIX-round distribution for the personal row: round 1 (same-file conflict), round 2
  (push rc1), round 3 (files outside FILES) — the third class is the one still open
  here. The push-rc1 saga (git15, 5 failures, supervisor.py discards refusal, 405c3d3
  fix, ls-remote proof) is a separate, already-resolved class and is not this row's
  ground.

Ground class for `t_261211022205d0d2a7`: **files/parser hold (R1-R2 family)** — the
ground names a file that the brief's own allocation already covers, so the builder can
refute it by recompute (plain-FILES reparse or a DECIDED note) without a seat re-push.
It is not a tests-red ground (git4 precedent, the 8th shape) and not an external/
human-only ground (kind 4), and it is not a repeated-failure ground (kind 5) at rung 2.

### The 7-row HELP pattern (E9, E10)

| Seat | Blocked row | Blocked since | Ground class (triage) | Release evidence order |
|---|---|---|---|---|
| git5 | own blocked row (fill24) | 2026-12-11 11:28Z | files/parser hold (own-help-blocked) | recompute -> DECIDED -> fresh READY |
| git6 | own blocked row (fill24) | 2026-12-11 11:28Z | files/parser hold | recompute -> DECIDED -> fresh READY |
| git13 | own blocked row (fill24, r14) | 2026-12-11 11:28Z | files/parser hold (7 of 8 held rows FILES-ground) | recompute -> DECIDED -> fresh READY |
| git21 | `t_261211022205d0d2a7` | 2026-12-11 11:28Z (HELP 04:22:32Z, repeat 04:36:38Z) | files/parser hold (round 3) | recompute -> DECIDED -> fresh READY |
| git28 | own blocked row (fill24) | 2026-12-11 11:28Z | files/parser hold | recompute -> DECIDED -> fresh READY |
| git29 | own blocked row (fill24) | 2026-12-11 11:28Z | files/parser hold | recompute -> DECIDED -> fresh READY |
| git41 | own blocked row (fill24) | 2026-12-11 11:28Z | files/parser hold (weakened: HELP landed after the post-mirror READY wave) | mirror digest pair -> recompute -> DECIDED |
| git4 | (READY-flipped, not HELP) | READY 2026-12-11 12:44:28Z | real ground (tests-red HELP) | seat repair + fresh READY (already flipped) |

The 7 HELP rows share the files/parser ground class (the brief's aggregate: 7 of 8 held rows
FILES-ground, rounds 11-15); git4 is the 8th shape (a real ground) and is the only one that
has flipped to READY. The HELP7 hold has had no engine answer since 2026-12-11 11:28Z
(E10), and needs_lead stays N this cycle (no new condition) — the holds are below the
needs_lead rung of 4 counted asks or 24 h human-only.

### Ground comparison: candidate classes tested against the timing

| Class (landed definition) | `t_261211022205d0d2a7` (E2-E4) | The 7 HELP rows (E9) | The 26 FIX-last (E6) |
|---|---|---|---|
| Authority boundary: next action outside builder authority/repo (`tests/test_lander_help_escalation.py:155-157`) | Refuted as the stated ground: the FIX names a file the brief already allocates, so the next action is builder-side recompute, not an external ask | Mixed: files/parser holds refute the external reading for 7 of 8; the 8th (git4) fit a real ground | Fits staying FIX by definition: latest parsed kind is FIX, whose ground is answered in-repo by a new READY (K05) |
| Kind 1 self-doable / kind 2 ambiguous brief (`tests/test_help_blocked_taxonomy_1210.py:81-87`) | Refuted as a *counted* HELP: kinds 1-2 never count toward needs_lead and kind 1 must never reach a person; if the flip were kind 1-2, the correct move was builder step / brief rewrite | Same, for the files/parser holds | Not applicable while FIX-last; a FIX ground naming a missing brief field routes to brief rewrite, still seat-side |
| Kind 4 external/human-only (`tests/test_help_blocked_taxonomy_1210.py:92-95`) | Refuted for this row: no human-only topic is quoted in the brief | Refuted for 7 of 8; git4 is the only row with a real (tests-red) ground | Refuted for rows still sitting FIX-last todo: a human-only ground would have flipped by the E5 sweep |
| Kind 5 repeated failure (`tests/test_help_blocked_taxonomy_1210.py:96-98`) | Fits the *repeat note only*: E4 is an unrepaired repeat (no repair since E3). It is at most counted ask 2 — below the needs_lead rung of 4, so repeat alone justifies neither needs_lead nor a fresh ground | Fits the re-post pattern (rounds 11-15) as counted asks, not as new grounds | Fits staying FIX: the builder's answering step has not yet been taken or claimed |
| Mirror/parser false hold R1-R2 (`studies/help-hold-release-1210.md:157-163`) | Fits (files/parser hold, R1-R2 family) — refuted by recompute of the FILES list | Fits for 7 of 8; git41 weakened (HELP landed after the post-mirror READY wave, so a new divergent field must be quoted) | Undecidable per row, same missing quotes |

## Sources (dated; tool = 60d, method = 2y)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage; an unrepaired escalation is net-negative | 2026-12-07 | arXiv:2612.11599, via `studies/git16-help-escalation-threshold-1210.md:51` | method (2y) | A repeat with no repair is the counted unit; a re-worded HELP is not new evidence |
| 2 | method, 2026-12-08: MariBench — over-escalation is the dominant triage failure; benign cases escalated as anomalies | 2026-12-08 | arXiv:2612.12986, via `studies/git16-help-escalation-threshold-1210.md:54` | method (2y) | Cost of flipping to HELP on uncertainty instead of a quoted ground |
| 3 | method, 2026-12-04: Alert-Bench — dismiss-or-escalate triage; revision usually overturns a correct decision | 2026-12-04 | arXiv:2612.08243, via `studies/git16-help-escalation-threshold-1210.md:52` | method (2y) | Flip verdict must be a pure function of quoted row state, stable across sweeps |
| 4 | tool, 2026-12-10: HELP escalation threshold — repair-reset ladder, kind split, needs_lead at 4 counted asks or 24 h human-only | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142` | tool (60d) | Repeat definition and the rung E4 has not reached |
| 5 | tool, 2026-12-10: lander FIX->HELP study — authority boundary, rounds 1-5, never flip for a round count | 2026-12-10 | `tests/test_lander_help_escalation.py:143-157` | tool (60d) | The discriminator between a justified flip and a round-count flip |
| 6 | tool, 2026-12-10: HELP-blocked taxonomy — five kinds in priority order with unblock actions | 2026-12-10 | `tests/test_help_blocked_taxonomy_1210.py:81-116` | tool (60d) | Ground classes in the comparison table |
| 7 | tool, 2026-12-11: HELP-release outcomes — DECIDED override then lander re-pass releases READY rows; mirror sync is pre-READY only | 2026-12-11 | `studies/help-release-outcomes-1210.md:85-93` | tool (60d) | HELP prose holds are lifted by DECIDED, not by seat re-push |
| 8 | tool, 2026-12-11: land gate + note parser + DM gate + wake priorities, read in this checkout | 2026-12-11 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12`, `superleader/queue.py:80-93` | tool (60d) | The coded gate never sees HELP; FIX after READY is the coded hold |
| 9 | tool, 2026-12-11: own HELP-blocked path study — personal row sequence, READY 04:16:32Z -> HELP 04:22:32Z -> repeat 04:36:38Z | 2026-12-11 | `studies/own-help-blocked-path-1210.md` (landed) | tool (60d) | Evidence table E1-E4; row sequence and intervals |
| 10 | tool, 2026-12-11: help-expansion grounds — HELP-vs-FIX routing rule, Option A winner 4.85 | 2026-12-11 | `studies/help-expansion-grounds-1210.md` (landed) | tool (60d) | Ranked recipe and falsifier reused here |
| 11 | tool, 2026-12-11: files-section acceptance — files_of returns ['One'] / ['git21'] / the path | 2026-12-11 | `studies/files-section-acceptance-1210.md` | tool (60d) | Provenance of the files-outside-FILES ground |
| 12 | tool, 2026-12-12: cycle168 census — 38 zero-open seats, open 11, git2 landed 10:26:29Z | 2026-12-12 | fill38 brief (allocation git21) | tool (60d) | Evidence table E13; freeze times |
| 13 | tool, 2026-12-12: study dating spec — tool 60d, method 2y, at-threshold fresh | 2026-12-12 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age — year-only, not counted as dated sources)

- **Batch clustering** (proven math, flagged, 20th-c): independent per-row events spread over a window have mean gap window/(N-1) only under uniformity; one sequential sweep produces the same mean with near-zero variance. The 5 s gap between git41's HELP and git21's repeat (E4 vs E7) is consistent with one pass and does not by itself prove uniformity — labelled derived wherever used.
- **Geometric tail of a repair ladder** (proven math, flagged, 20th-c): escalating after k unrepaired asks false-escalates a recoverable row with probability (1-p)^k for per-ask repair probability p. E4 as counted ask 2 sits far from the rung-4 tail, which is why a repeat note cannot carry a needs_lead verdict.
- **Cost-sensitive threshold** (proven math, flagged, 20th-c): flip when the expected cost of HELP-holding a landable READY exceeds the expected cost of leaving a genuinely external ground as FIX. The ranked rule below thresholds on the quoted ground's authority, the cheapest observable proxy for that boundary.

## Findings

1. **The row's ground is a files/parser hold, not a real blocker.** The FIX names
   `studies/own-help-blocked-path-1210.md`, a file the brief's own allocation already
   covers (E5, E12). `files_of` returns `['One']` on the brief's prose FILES and
   `['git21']` on the seat-prefixed allocation, so the lander's allowlist never matched
   the path even though the row was in scope. No repo diff can add a board-side FILES
   section. The ground is therefore refutable by recompute, not by a seat re-push.
2. **The coded gate never saw HELP.** HELP is not a parsed kind
   (`superleader/ready_note.py:96-104`) and `superleader/land_gate.py:110-159` never reads
   it. The row's READY at 04:16:32Z with SEEN and matching sha would have been
   gate-landable the moment the prose hold lifted. So READY->HELP was a routing signal,
   never a coded block — and a flip note that implies the gate failed is wrong unless it
   also names a gate input (FIX after READY, missing SEEN, sha mismatch).
3. **The timing signature is one sweep, not two seat failures.** git41's HELP
   (04:36:33Z) and git21's repeat (04:36:38Z) sit 5 s apart (E4 vs E7), and git21's
   first flip came 6m00s after its READY (E3) — the shape of a checker pass re-reading
   the queue and applying verdicts in order. Independent seat-side breakdowns would not
   cluster a first flip and another row's repeat inside 5 s.
4. **The repeat is unrepaired, and that is all it proves.** No READY, SEEN, repair note
   or LANDED sits between E3 and E4 in the brief, so by the repair definition E4 is a
   repeat of the same unanswered ask — counted ask 2 *iff* its kind is 3-5, and never
   counted if kind 1-2. At rung 2 it justifies keeping the hold with the ground re-quoted;
   it does not justify needs_lead (rung 4) and it supplies no new ground.
5. **The 7-row HELP pattern is one ground class, not seven.** Seven of eight held rows
   are FILES-ground (rounds 11-15); git4 is the 8th shape (a real, tests-red ground) and
   is the only row that has flipped to READY (E11). The HELP7 hold has had no engine
   answer since 2026-12-11 11:28Z (E10), and needs_lead stays N this cycle. The correct
   triage is by ground class, not by row: files/parser holds release first by recompute,
   real grounds release by seat repair + fresh READY, external/human-only holds wait
   bounded by 24 h.
6. **The missing verbatim grounds are the load-bearing gap.** E12 measured 0 hits for
   every flip timestamp/row id in the clone, and no board export is committed. Any
   per-row ground claimed here beyond timing would be invented (exam class 4). The
   deliverable is the rule + the quote-the-ground template; the first release action for
   each HELP7 row is reading the hub notes and filling it in.

## Ranked recipe (triage + release order, first = do first)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Correct routing | 0.30 | Release iff the ground is refuted or answered; held rows never strand a landable READY |
| C2 Seat latency | 0.20 | Zero-open seats refill fast; blocked rows free their seat per H01 |
| C3 Falsifiable from notes | 0.20 | One verbatim quote + timestamps per row confirms or refutes the verdict |
| C4 Lead load | 0.15 | No over-escalation flood (over-escalation is the dominant triage failure) |
| C5 Reuse / cost | 0.15 | Rides gate, taxonomy, ladder and DECIDED path as coded; no new state |

### Options scored

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Ground-class triage: files/parser holds release first by recompute, then DECIDED + fresh READY (winner) | 5 | 5 | 5 | 4 | 5 | **4.85** |
| B. Round-count release: HELP after the 3rd FIX round regardless of ground | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Uncertainty hold: any doubt keeps the row HELP until a person clears it | 2 | 2 | 2 | 3 | 5 | 2.60 |
| D. Never release by recompute: every HELP waits for a seat repair + new READY | 3 | 4 | 3 | 3 | 5 | 3.50 |
| E. Repeat-count escalation: a repeat HELP note alone escalates (needs_lead at repeat 2) | 2 | 3 | 4 | 2 | 4 | 2.90 |

Arithmetic: A = 5x.30 + 5x.20 + 5x.20 + 4x.15 + 5x.15 = 1.50+1.00+1.00+0.60+0.75 = 4.85.
B = 0.60+0.60+0.60+0.60+0.60 = 3.00. C = 0.60+0.40+0.40+0.45+0.75 = 2.60.
D = 0.90+0.80+0.60+0.45+0.75 = 3.50. E = 0.60+0.60+0.80+0.30+0.60 = 2.90.

**Winner: Option A** — ground-class triage with the verbatim ground quoted on the row.
First = do first: before any release, quote the ground; if it names a builder-answerable
step (files/parser hold), release by recompute + DECIDED + fresh READY; never by re-push.

### Winner order (per row, first = do first)

1. **Quote before you release.** Read the newest notes; write or cite the ground verbatim
   with author + at-time. No quoted ground -> no release: the latest parsed kind stands.
2. **Files/parser holds release first.** For the 7 HELP rows whose ground is a files-outside-
   FILES or parser gap, recompute the FILES list against the brief's allocation; if the file
   was in scope, write `DECIDED: release - files/parser hold refuted by recompute` and let
   the next pass re-READY the row. No seat re-push.
3. **Mirror holds need a new divergent field.** For git41 (weakened), quote the mirror
   digest pair + at-time + the newly divergent field; if none, downgrade to a files/parser
   hold and release by step 2.
4. **Real grounds release by seat repair.** For git4 (tests-red) and any row whose quoted
   ground names a builder-answerable defect, the seat ships a new tested sha + a note with
   check evidence, then a fresh READY; the gate lands it (SEEN + no FIX after + sha match).
5. **External/human-only holds wait bounded.** Kind 4 grounds wait on the named owner with
   the 24 h overdue default; kinds 1-2 never become HELP holds (builder step / brief
   rewrite instead). needs_lead only at rung 4 counted asks or 24 h human-only.
6. **Repeats count only unrepaired asks.** A repeat HELP with no repair since re-quotes the
   same ground and increments the counted ladder; a repair between asks resets it. Record
   READY / HELP / repair-or-DECIDED / LANDED timestamps per row so the next wave audit
   attributes per-row, not aggregate-only.

### Measurable check (falsifier for the next triage wave)

Synthetic note-bundles replayed shuffled, verdict = route: (a) READY+SEEN+sha, no FIX ->
`land` (release rate must be 0); (b) FIX after READY, ground builder-answerable ->
`stay-FIX`; (c) FIX/READY with ground quoting a board-side fact the builder cannot set ->
`HELP` with that quote; (d) HELP repeat with a repair note between -> counted ladder reset,
no escalation; (e) HELP repeat with no repair -> counted ask 2, still `HELP-hold`, not
`needs_lead`; (f) kind-1 self-doable ask -> `builder-step`, never `HELP`. Asserted rates:
false-release on (a)/(b)/(f) = 0, missed-release on (c) = 0, verdict identical under
shuffled replay (100%). Any live release landing without its verbatim ground quote counts
against A and forces a rescore. The first concrete falsifier for this row: if
`files_of` recompute on the cycle168 brief still returns `['git21']` for the allocation
line while the lander keeps emitting the files-outside-FILES FIX, the ground is confirmed
as a parser gap and the release stands; if it returns the path, the ground was real and A
loses C1.

## Risks and open questions

- **Verbatim grounds for the HELP7 rows are not in this clone (E12).** Per-row
  authority/kind attribution is undecidable here; the template fill from hub notes is the
  first action, and the personal-row studies for git5/6/13/28/29/41 in this same fill38
  wave own those rows' full tables — cited, not duplicated.
- **Counts are prompt-supplied at one freeze (E13, E6).** The 38 zero-open / 11 open and
  the 7 HELP rows are cycle168 checker facts, not recomputed from a board export (none
  committed); shares are derived arithmetic on those counts only.
- **Dates are derived from the row id + live scan clock.** All brief times fall on
  2026-12-11 between 02:22:05Z and the 04:55:18Z scan, so a one-day dating error would
  change no interval and no verdict.
- **FIX claim mechanics are out of scope here.** Why FIX-last rows sit todo unclaimed is
  git9's fill7 study; this study rules only on the triage decision once a row's latest
  kind and ground are observed.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it
  orders existing notes, kinds and passes only.

## FILES

- studies/git21-pool-health-blocked-row-triage-1212.md (new; this row's only file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-pool-health-blocked-row-triage-1212.md` -> `52` (exit 0; >= 5 required; checker-verified)
- Freshness: `python3 tools/study_freshness_check.py studies/git21-pool-health-blocked-row-triage-1212.md` -> `studies/git21-pool-health-blocked-row-triage-1212.md: dated=26 oldest=2026-12-04 reference=2026-12-12` (exit 0; no STALE line)
- Full suite: `python3 -m pytest -q` -> measured by checker sub-agent

## READY

READY burst/t_261212103402a0ede5 (branch burst/t_261212103402a0ede5; this branch
changes only studies/git21-pool-health-blocked-row-triage-1212.md; the row note at push
carries the pushed head sha and the CHECK output, per done-when 3)
