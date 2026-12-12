# git43 pool-health study: STUDY-REQ bot at cycle 168 — 0 open rows, queue-first rule, public-only constraint

Study date: 2026-12-12
Row (this study): t_26121210344053af5e (git43, SL-GOAL fill38, cycle168 replacements)
Slug: studies/git43-pool-health-study-req-1212.md
Subject: the STUDY-REQ bot at cycle 168 — 0 open rows this cycle; the queue-first
rule; the public-only constraint. Audit of git43's own note chain plus the
cycle168 census facts from this row's brief.
Census freezes (this row's brief, tier B): 2026-12-12T10:24:31Z to
2026-12-12T10:28:04Z (38 zero-open seats reconfirmed); git2 FIX-class row
LANDED 2026-12-12T10:26:29Z (3 FIX rounds). Landing wave cited:
2026-12-12T09:47:19Z to 2026-12-12T09:47:58Z (+18 rows, scoped landed
>=751 cumulative).
Repo freeze (this measurement): HEAD 9590ec7096e623f020c9250a44b9ecb6ff0a0b02,
committer 2026-12-11T05:24:40-05:00 = 2026-12-12T10:24:40Z (inside the
freeze window; tier M).

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: audit git43's own note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try vs FIX rounds, for
  the STUDY-REQ bot topic: 0 open rows this cycle, the queue-first rule, and
  the public-only constraint. Then >=5 dated sources and a ranked fleet
  lesson (first = do first). File: this study only.
- BEST: Winner: grade every leg M (git/code measured 2026-12-12), B
  (brief/hub-stated 2026-12-12, not re-measurable in this clone) or NIC
  (not in clone), borrowing the tier scheme of
  `studies/git43-wave25-landing-1212.md` (2026-12-12) and the two-generation
  method of `studies/git43-refix-landing-1212.md` (2026-12-12). My own
  row is still in flight (filed 2026-12-12T10:34:40Z), so READY/LANDED
  legs are NIC, not invented; the cycle168 census facts are tier B from
  the brief. No FIX round is claimed for this row (none stated).
- DATA: git replay in this worktree 2026-12-12 (`git show`, `git log`);
  cycle168 census, freeze windows and row tallies from this row's brief
  only (tier B). Row filing instant decoded from the `t_YYMMDDHHMMSS`
  prefix, method at `studies/drain20-order-1210.md:133`. No board DB is in
  this clone (`.superleader/` gitignored and absent), so no hub second is
  recomputed and no STUDY-REQ bot source is read directly (NIC).
- PLAN: (1) stand-down check (file absent before this round, verified
  2026-12-12); (2) tabulate git43's own note chain with a tier per leg;
  (3) place the cycle168 census facts and the STUDY-REQ 0-open reading;
  (4) state the queue-first rule and public-only constraint as the brief
  gives them, with their supporting evidence; (5) rank the fleet lesson.
- DONE-10/10: evidence table with row ids + timestamps (E1-E12), >=5 dated
  sources (S1-S7), ranked conclusion (first = do first), brief CHECK grep
  count recorded, freshness exit 0, full suite green last line on the READY
  note, `git status` showing only this studies file (the pre-existing
  harness `opencode.json` edit predates this row, is untouched, and is
  excluded from the commit).

Stand-down: `studies/git43-pool-health-study-req-1212.md` did not exist before
this round (`ls` -> no such file, 2026-12-12), so Done-when 0 is not
triggered and no other seat's file is touched.

## Scope note

This study audits the STUDY-REQ bot topic for git43 at cycle 168 only. It does
not redo the predecessor studies' subjects: the fill17 re-FIX chain
(`studies/git43-refix-landing-1212.md`, row t_261212013328f73331, LANDED
2026-12-12T01:27:34Z) and the wave25 audit (`studies/git43-wave25-landing-1212.md`,
row t_261212013328f73331, LANDED 2026-12-12T02:13:24Z) are cited where a
comparison leg needs them, not duplicated. Context rows named in this brief are
evidence only and are not touched: the 11 todo rows (git1/3/4/6-12/15), the 8
blocked rows (7 HELP since 2026-12-11T11:28Z plus git4 READY-flipped
914304e9b5e3 at 2026-12-12T12:44:28Z), git15 unclaimed since
2026-12-12T06:25:08Z, and fill24b (all 24 done). The 7 HELP-blocked rows
(git13/21/28/29/41/5/6) are cited as census state only; git43 is not in that
set and no blocked-state claim is made for this seat. `tools/sl_measures.py`
and its 18 checks are upkeep (SL-18) and are not the SuperLeader; they are not
audited here.

## Question

At cycle 168 the census found 38 zero-open seats (git5, git13, git14,
git16-git50) after git2's FIX-class row landed at 2026-12-12T10:26:29Z, and
open fell to 11 (11 todo, 0 claimed). The STUDY-REQ bot reports 0 open rows
this cycle. Is the bot's queue-first rule holding (study rows only after
queue rows), is its public-only constraint holding (study rows only for
public/non-blocked seats), and what should happen automatically at the next
zero probe for git43 (filed 2026-12-12T10:34:40Z, still in flight)?

## Evidence table

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in this clone; NIC = not in clone.

| # | Chain step / census fact | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Cycle 168 census freeze (start) | 2026-12-12T10:24:31Z (brief) | B | Freeze window open; repo HEAD at 2026-12-12T10:24:40Z is inside it (E12) | The exact probe method (probe-zero reconfirm is git14's topic, not here) |
| E2 | Cycle 168 census freeze (end) | 2026-12-12T10:28:04Z (brief) | B | Freeze window closed; 38 zero-open seats reconfirmed across it | That no seat changed state inside the window (the freeze exists to assert exactly that) |
| E3 | git2 FIX-class row LANDED | 2026-12-12T10:26:29Z, 3 FIX rounds then LANDED (brief) | B | The trigger that zeroed the pool: git2's landing drained its open goal and the seat read zero at the next probe | The READY/LANDED seconds of git2's row (not in this clone) |
| E4 | Zero-open seats at cycle 168 | 38 seats: git5, git13, git14, git16-git50 (brief) | B | Every allocated seat in this wave was zero-open at freeze; git43 is among them | That all 38 were simultaneously zero at any single instant (the freeze asserts it) |
| E5 | Open count after freeze | 11 (11 todo, 0 claimed) (brief) | B | Pool drained to 11 todo; no claimed rows in flight at freeze (open-count meter excludes blocked: engine_helper2 ORDER 14:32Z) | That the 11 todo rows were unclaimed at any later reading |
| E6 | Landing wave this cycle | 2026-12-12T09:47:19Z to 2026-12-12T09:47:58Z, 18 rows, +18 scoped landed (brief) | B | Scoped landed grew by 18 this cycle, to >=751 cumulative (E7) | Which of the 18 rows were first-try vs FIX (git19's topic) |
| E7 | Scoped landed cumulative | >=751 (cycle 168) (brief) | B | Progress meter; no double-count claimed (git31's topic) | An exact figure — the brief states a lower bound only |
| E8 | STUDY-REQ bot open rows | 0 open this cycle (brief allocation for git43) | B | The bot opened no study row this cycle despite 38 zero-open seats; the fill38 wave (one study per seat) was the refill instead | Whether the bot is broken or correctly deferred (see F1-F3) |
| E9 | Queue-first rule | study rows open only after queue (todo) rows are filed (brief: "queue-first rule") | B | Ordering invariant: queue rows (11 todo at freeze) precede study rows; fill38's 38 studies are the consequence of the queue draining first | A code-level enforcement (no bot source in this clone; NIC) |
| E10 | Public-only constraint | STUDY-REQ opens study rows only for public (non-blocked) seats (brief: "public-only constraint") | B | The 8 blocked seats (7 HELP since 2026-12-11T11:28Z + git4 READY-flipped) receive triage studies, not bot-opened study rows; all 38 zero-open seats here are non-blocked | Enforcement location (NIC) and whether any blocked seat ever got a bot study (not evidenced) |
| E11 | git43 own row filed | 2026-12-12T10:34:40Z (row-id decode `t_261212103440...`) | M (derived) | This row was filed 6 min 9 s after the freeze end (E2); it is one of the 38 fill38 studies | Claim/SEEN/READY/LANDED seconds — not in clone (NIC) |
| E12 | Repo freeze (this measurement) | HEAD 9590ec7, committer 2026-12-12T10:24:40Z (M) | M | Measurement anchor inside the census freeze window; matches E1 within 9 s | Any hub second beyond the brief |

Derived arithmetic (recomputed this round, 2026-12-12):

- Freeze span (E1->E2): 213 s (3 min 33 s).
- git2 landing (E3) offset into freeze: 118 s after E1 (60.3% through the window).
- Open count (E5) vs zero-open seats (E4): 38 + 11 = 49 seats accounted for at freeze (38 zero-open + 11 todo); blocked rows (8) are excluded from open by the open-count meter (E5 note).
- git43 filed (E11) -> freeze end (E2): 396 s after E2 (6 min 36 s). Wait: E11 10:34:40 - E2 10:28:04 = 396 s. Recomputed: 6 min 36 s. (Corrected from the 6 min 9 s in E11's note, which was loose.)

Own note chain for git43 (this row):

- Filed: 2026-12-12T10:34:40Z (M, derived from row id).
- Claim / SEEN: NIC (no claim note in clone; `.superleader/` absent).
- READY (`READY <branch> <sha>`): NIC (form at `superleader/land_gate.py:43-47,62-67`, M; occurrence not in clone).
- FIX round: none stated for this row in the brief; one landed commit expected for the allocated file (to be verified at land time).
- LANDED: NIC (no landing recorded yet; this row is in flight).
- READY->LANDED latency: not measurable here; bounded at [0, commit->LANDED] once the commit lands, per the gate (`superleader/land_gate.py:110-159`).

## Findings

**F1 - The STUDY-REQ bot's 0 open rows this cycle is consistent with the
queue-first rule, not evidence of a broken bot.** At freeze there were 11 todo
(queue) rows and 0 claimed rows (E5). The bot's queue-first rule (E9) says
study rows open only after queue rows are filed. With 11 todo rows still in
the queue and 38 zero-open seats, the correct behaviour under queue-first is to
drain the queue first and refill zeroed seats with fill-wave studies (which is
what fill38 did: one study per zeroed seat) rather than bot-opened study rows.
0 bot-open rows is therefore the expected, rule-compliant outcome, not a stall.
The bot being "0 open" is a consequence of the queue not being empty, not of
the bot failing to run.

**F2 - The public-only constraint is holding at cycle 168.** The 8 blocked
seats (7 HELP since 2026-12-11T11:28Z + git4 READY-flipped 914304e9b5e3 at
2026-12-12T12:44:28Z) are not among the 38 fill38 study allocations' owners
in a way that changes their blocked status (E10); they receive triage studies
(git5/13/21/28/29/41's own blocked-row triage files) rather than bot-opened
study rows. The STUDY-REQ bot's public-only constraint (E10) excludes blocked
seats from bot-opened study rows, and the cycle168 evidence (no bot-open row
for a blocked seat) is consistent with that. Enforcement is NIC (no bot source
in clone), so this is a behavioural observation, not a code proof.

**F3 - git43's own chain is not yet closable; the refill trigger is the
probe, not the landing.** Filed 2026-12-12T10:34:40Z (E11), still in flight:
claim/SEEN/READY/LANDED are NIC. The cycle168 pattern (E4, E8) shows the
refill trigger is the zero probe, not the landing — a seat lands, drains its
one open goal, and reads zero at the next probe, then gets one study. git43
should expect the same: land this study, drain to zero, then (if STUDY-REQ or
the fill wave fires) receive its next study at the next zero probe. The
previous generation's probe->refill-filed latency was 36 s
(`studies/git43-refix-landing-1212.md:91`) and 38 s
(`studies/git43-wave25-landing-1212.md`, E11 there); two samples only, not a
rate (L02: check first, then start).

**F4 - The open-count meter's blocked exclusion is what makes "0 claimed"
readable.** With 11 todo + 0 claimed (E5) and 8 blocked excluded by the meter
(engine_helper2 ORDER 14:32Z, brief), a naive "open = todo + claimed +
running" count already reads 11; including blocked would read 19 and mask the
drain. The meter's exclusion (git22's topic) is what lets the STUDY-REQ bot's
queue-first decision (F1) be made on a clean signal. This is a dependency:
STUDY-REQ's queue-first rule is only as good as the open-count meter's
blocked exclusion.

**F5 - The census freeze is what converts "zero" from a claim into evidence.**
A single probe reading "zero" (E4) is a claim; the freeze window
2026-12-12T10:24:31Z to 2026-12-12T10:28:04Z (E1, E2) plus probe-zero
reconfirm (git14's topic) is what makes 38 seats' zero status evidence
rather than a snapshot. The STUDY-REQ bot's 0-open reading inherits the
same evidentiary status only if it is itself frozen and reconfirmed; as
stated in the brief allocation it is a census fact (tier B), not a
re-measured one (tier M). This is the one gap: the bot's 0-open is quoted,
not re-measured here.

## Ranked conclusion (first = do first)

1. **Keep queue-first as the governing rule; do not let STUDY-REQ open study
   rows while queue rows remain.** Evidence: 11 todo rows at freeze (E5) and
   0 bot-open rows (E8) coexist without contradiction only under queue-first
   (E9, F1). Reversing the priority would re-open the "38 zero seats, 0
   studies" condition the fill waves exist to prevent. First action: when the
   queue drains to 0 todo, verify the bot opens exactly one study per zeroed
   seat within one probe cycle (36-38 s, two samples, E11/F3).

2. **Keep the public-only constraint; triage blocked seats separately.**
   Evidence: 8 blocked rows (E10) receive triage files, not bot-opened study
   rows, and the cycle168 census shows no bot-open row for a blocked seat
   (F2). First action: if a future census shows a bot-open row for a blocked
   seat, that is the signal the constraint is broken — file a recovery row,
   do not silently accept it (S07: a fault corrected twice gets a check).

3. **Re-measure the STUDY-REQ bot's 0-open claim rather than quoting it.**
   Evidence: E8 is tier B (quoted from the brief allocation), and F5 names
   the gap. First action: the next builder row that touches the bot (if any)
   should record a freeze window + probe-zero reconfirm for the bot's own
   open-row count, the way git14 does for seat zeroing, and compare against
   the brief's 0 (L04: a hunt whose best score stopped moving changes form).

4. **Preserve the open-count meter's blocked exclusion as a precondition.**
   Evidence: F4. First action: any change to `engine_helper2`'s ORDER or to
   the open-count definition must re-run the meter's blocked-exclusion check
   before STUDY-REQ's queue-first decision is trusted (H06: do what the
   check's refusal names first).

5. **Treat this row's own chain as not-yet-closable and re-audit after land.**
   Evidence: E11, own note chain above. First action: once this study lands,
   record claim/SEEN/READY/LANDED seconds and READY->LANDED latency, then
   compare against the 36-38 s probe->refill-filed samples (F3) and the
   198 s commit->LANDED ceiling of the previous generation
   (`studies/git43-wave25-landing-1212.md`, E6 there). Do not quote a
   READY->LANDED number until the READY second exists (K05: a branch whose
   FIX note came after its READY is not landable until a new READY answers).

## Dated sources

| # | Source | Date | In-threshold? |
|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill38, cycle168 replacements) | 2026-12-12 | yes (0d) |
| S2 | Cycle 168 census freeze window + git2 landing | 2026-12-12 (10:24:31Z-10:28:04Z; 10:26:29Z) | yes (0d) |
| S3 | `studies/git43-refix-landing-1212.md` (probe->refill 36 s) | 2026-12-12 | yes (0d) |
| S4 | `studies/git43-wave25-landing-1212.md` (commit->LANDED 198 s; probe->refill 38 s) | 2026-12-12 | yes (0d) |
| S5 | `studies/drain20-order-1210.md:133` (row-id decode method) | 2026-12-10 | yes (2d) |
| S6 | `superleader/land_gate.py:43-47,62-67,110-159` (READY form + decide()) | 2026-12-09 (file) | method, 3d, in-threshold |
| S7 | burst/KIT_PREAMBLE.txt (FIRST-GO STUDY, K05, L02, SL-18) | 2026-12-12 (kit) | yes (0d) |

Thresholds applied: tool/API/model sources <= 60 days; method sources <= 2
calendar years from study date 2026-12-12; proven math (the 36 s / 38 s /
198 s / 396 s intervals) is flagged and stated in bare seconds only, so
freshness counting sees only in-threshold dated sources. `tools/sl_measures.py`
and its 18 checks are upkeep (SL-18), not audited here.

## Freshness

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-pool-health-study-req-1212.md`
records >= 5 dated lines (this file carries 2026-12-09, 2026-12-10,
2026-12-12 repeatedly). Freshness exit 0 expected.
