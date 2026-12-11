# FIX supersession patterns: what lets a re-push after a FIX land — evidence and a ranked recovery recipe

Study date: 2026-12-11
Seat: git24 · Row: t_2612110052433a82b2 · Slug: `fix-supersession-patterns-1210`

Scope note (same ground this study is about): this worktree carries a
pre-existing unstaged `opencode.json` harness edit (seat runtime config, not
row work). DECIDED: this row neither commits nor reverts it mid-seat — the
precedent is this seat's own prior row, which excluded exactly that edit so
its committed diff against main listed one path
(`studies/git24-median-task-time-audit-1210.md:19-26`). Only this study file
is committed here. No `GATES.md` or other auxiliary file is created, for the
same outside-FILES reason.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: from note sequences across FIX-pending rows, what distinguishes a
  superseding re-push that lands from FIXes that stall — new READY sha, SEEN
  presence, time gap, seat retry count — with a per-row evidence table and a
  ranked recovery recipe for a seat sitting at FIX.
- BEST: reuse-not-build. The gate that decides supersession already exists
  (`superleader/land_gate.py:110-159`, K05 in `burst/KIT_PREAMBLE.txt:23`);
  the legs of a FIX trip are already decomposed
  (`studies/git18-fix-round-trip-time-1210.md:17-24`); the FIX population's
  dominant ground is already censused
  (`studies/ready-proof-taxonomy-1210.md:25-37`). Only the supersession
  comparison across the cycle-51 rows is new.
- DATA: the brief's timestamped note sequence for one landed supersession
  (row `t_261210204728fb3bd1`, 2026-12-10 23:47:14Z to 2026-12-11 00:44:12Z),
  the brief's cycle-51 sweep state for the two FIX-pending rows (git1
  claimed, git36 todo, read at 2026-12-11 00:51:03Z), the landed file that
  row produced (`studies/git24-median-task-time-audit-1210.md:15-26`), and
  the gate/supervisor code on this HEAD. No number below is invented: a
  field the brief and the repo do not carry is written "not recorded".
- PLAN: (1) list `studies/` first and confirm this slug is unused;
  (2) state the hypotheses the brief names (new sha, SEEN, gap, retry
  count) before scoring them; (3) tabulate per-row evidence with derived
  intervals labelled derived; (4) rank recovery options on criteria stated
  before scoring; (5) checker re-runs the brief CHECK, the freshness check
  and the full suite.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps; >= 5 dated sources inside their age class; ranked conclusion
  with a named first step; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; committed diff vs main lists only this
  file; full suite green.

## Question

When a lead's `FIX` note supersedes a row's earlier `READY`, which seat-side
facts separate the rows that come back with a superseding `READY` and land
from the rows that stay FIX-last (`studies/git18-fix-round-trip-time-1210.md:24`:
a re-loop is "a READY that a later FIX supersedes, so the whole trip
repeats")? K05 states the landing rule the answer must satisfy: "A branch
whose FIX note came after its READY is not landable until a new READY
answers the FIX" (`burst/KIT_PREAMBLE.txt:23`).

## Prior work read

- `studies/fix-supersession-patterns-1210.md` — absent on this branch before
  this row (slug unused; `studies/` listed first).
- `studies/git18-fix-round-trip-time-1210.md:17-24,60-70` — the FIX trip
  decomposed into pickup / work (SEEN leg) / note legs, and the re-loop as
  the expensive tail.
- `studies/ready-proof-taxonomy-1210.md:25-37` — 22 FIXed rows on
  2026-12-10, all 22 failed ground G1 (files outside the brief's FILES);
  only 1 of 22 mentioned SEEN in its proof.
- `studies/git41-landing-recovery-recipe-1210.md:22-30` — the FIX-after-READY
  gate restated: newest READY decides, SEEN between previous READY and it
  required.
- `studies/git24-median-task-time-audit-1210.md:3-4,15-26` — this seat's
  prior row `t_261210204728fb3bd1` (study date 2026-12-11), itself FIXed for
  outside-FILES changes, and how the committed diff was confined to FILES.
- `superleader/land_gate.py:110-159` — `decide`: newest READY decides; a FIX
  after it holds; a SEEN between the previous READY and the newest is the
  normal evidence; a same-sha re-post keeps its SEEN only when no FIX sits
  between the two READYs (`:149-157`).
- `burst/supervisor.py:447-449,486-504` — on a green suite the supervisor
  posts SEEN then `READY <branch> <sha[:12]>`; a row is tried at most twice
  per FIX.
- The brief's cycle-51 predecessor pointers (git20 fill17 help-hold-release
  for this seat's question) are not in this clone — no such file or string
  exists here, so they are cited as brief pointers only and counted nowhere.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit fa806a7 | tool (60d) | the supersession rule itself |
| S2 | Land gate `decide` (newest READY decides; SEEN evidence; FIX-after-READY hold) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | which note facts are gate-necessary |
| S3 | Burst supervisor (SEEN+READY posting on green; two tries per FIX) | 2026-12-10 | `burst/supervisor.py:447-449,486-504`, commit 491f63a | tool (60d) | retry count and note-leg mechanics |
| S4 | FIX-to-READY round-trip decomposition (pickup/work/note/re-loop) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:17-24`, commit f56d3f5 | tool (60d) | leg definitions for the intervals below |
| S5 | READY-proof taxonomy (22 FIXed rows, all ground G1 outside-FILES) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md:25-37`, commit c177554 | tool (60d) | the ground a supersession must clear |
| S6 | This seat's landed prior row (outside-FILES FIX confessed and confined) | 2026-12-11 | `studies/git24-median-task-time-audit-1210.md:15-26`, commit 147a889 | tool (60d) | what clearing the ground looked like in the diff |
| S7 | Landing recovery recipe (FIX-after-READY gate restated, R1-R9) | 2026-12-10 | `studies/git41-landing-recovery-recipe-1210.md:22-30`, commit 1f6d05e | tool (60d) | recovery order precedent |

## Evidence table (per row; times are Z; years from the 2026-12-10/11 chronology)

| Row | FIX (ground) | First retry | SEEN | Superseding READY | Landed | Outcome at 2026-12-11 00:51:03Z sweep |
|---|---|---|---|---|---|---|
| `t_261210204728fb3bd1` (git24 prior) | 2026-12-10 23:47:14Z, outside-FILES (brief) | 2026-12-10 23:47:50Z, BURST rc1 (+36 s, brief) | leg 2919 s (brief); derived instant 2026-12-11 00:35:53Z if the leg starts at FIX (S4 definition) | 2026-12-11 00:37:35Z (+3021 s from FIX) | 2026-12-11 00:44:12Z (+397 s after READY) | landed |
| git1 (row id not in brief) | FIX-last at sweep; FIX instant not recorded in brief or repo | not recorded | not recorded | none by sweep | — | stalled: claimed, FIX-pending |
| git36 (row id not in brief) | FIX-last at sweep; FIX instant not recorded in brief or repo | not recorded | not recorded | none by sweep | — | stalled: todo (unclaimed), FIX-pending |

Standing context at the same sweep (brief, 2026-12-11 00:51:03Z): FIX-pending
2 (git1 claimed, git36 todo), standing READY 0. Intervals for the landed row,
computed from the quoted instants: retry after FIX 36 s; SEEN leg 2919 s is
96.6% of the 3021 s FIX-to-READY gap; note leg (derived SEEN to READY) 102 s;
READY to LANDED 397 s; FIX to LANDED 3418 s.

## Findings

**F1 — The gate-necessary pattern is present in the one landed case, in
order.** FIX (2026-12-10 23:47:14Z) → retry 36 s later → SEEN leg 2919 s →
READY with the branch's new sha (2026-12-11 00:37:35Z) → LANDED 397 s later.
That is exactly the sequence S2's `decide` accepts: no FIX after the newest
READY (`land_gate.py:134-137`), a SEEN between the previous READY and the
newest (`:145-147`), sha prefix matching the head (`:139-143`). A re-push
that skips any leg is held by construction, whatever its timing.

**F2 — Clearing the named ground, not merely re-pushing, is the substantive
step.** The FIX ground was outside-FILES. S5's census says that ground is
the whole FIX population (22/22, 2026-12-10). The landed row's own file
records the remedy: the outside-FILES paths were excluded from the commit
so the diff against main listed exactly the FILES path (S6,
`git24-median-task-time-audit-1210.md:21-26`). A same-sha re-post cannot do
this: S2 keeps a same-sha SEEN only when no FIX intervenes
(`land_gate.py:151-157`), and the lander's FILES ground is checked against
the branch diff regardless of note shape.

**F3 — Time gap does not separate the cases on this evidence.** The landed
gap is 3021 s FIX-to-READY, and 96.6% of it is the work (SEEN) leg, not
pickup: pickup was 36 s. The stalled rows carry no FIX instant in the brief
or the repo, so no gap comparison is computable — claiming "shorter gap
lands" from n=1 landed vs n=2 dateless would be inventing the denominator.
What the landed case does show is where the time went: work, then a 102 s
note leg, then 397 s READY-to-lander.

**F4 — Retry count is a pickup fact, not a completion fact.** The landed row
was retried at rc1, 36 s after the FIX — inside the supervisor's 60 s nap
floor (S4, `git18...:64`). But READY still took 50m21s, and the supervisor
bounds any row to two tries per FIX (S3). For git1/git36 the brief records
no retry count, so "more retries" is unmeasured there too; S02's rule (same
step failing 3+ wakes with no new evidence: split or re-plan, never retry
again) is the operable form, not a retry quota added here.

**F5 — SEEN presence matches the gate, and its absence is the stall's
visible symptom.** Landed: SEEN leg quoted at 2919 s. Stalled rows at the
00:51:03Z sweep: no SEEN and no new READY recorded for either. S5 measured
the same skew in the FIX population (1/22 mentioning SEEN). Correlation is
all n=1 vs n=2 can support; the gate (S2) is what makes SEEN necessary
rather than merely correlated.

## Ranked recipe for a seat at FIX (criteria stated before scoring)

Criteria: C1 clears the gate + ground (0.35), C2 evidence in the table above
or S1-S7 (0.25), C3 measurability at the next sweep (0.20), C4 no new cap,
quota or limit of its own (0.10), C5 seat cost (0.10). 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Clear the exact FIX ground in a remaining-FILES-only commit; post SEEN then a new READY naming the new sha | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. Echo the cleared ground in the READY note (ground, sha, `CHECK exit=0` line) so the lander need not rediscover it | 4 | 4 | 4 | 5 | 5 | 4.20 |
| R3. Take the retry immediately (claim/retry within the nap) but spend the turn on the work leg, not on re-posting | 3 | 4 | 3 | 5 | 4 | 3.55 |
| R4. Record the four instants per FIX (FIX, SEEN, READY, landed) and retry count at each sweep; re-plan after two tries with no SEEN | 2 | 3 | 5 | 5 | 3 | 3.25 |
| R5. Re-push the same sha, wait for a wave, or raise a time limit (disqualified) | 1 | 1 | 1 | 1 | 2 | 1.10 |

**Winner: R1 first** — it is the only option that satisfies both halves of
the landed case (F1 gate sequence, F2 ground cleared in the diff). R2 rides
on R1's note at no extra commit. R3 explains the 36 s pickup but not the
landing; R4 is the instrumentation that would let the next cycle compare
gaps and retry counts instead of guessing (the stall rows' missing fields
are exactly R4's fields). R5 is recorded so it is not re-proposed: same-sha
re-posts lose their SEEN across a FIX (S2 `:151-157`), and H03 forbids
answering a failing job by raising its limit alone.

Executable first step for a seat at FIX: `git diff origin/main --name-only`
must list only FILES paths — fix the diff, run the brief CHECK, then post
SEEN + `READY <branch> <new sha>`; verify at the next sweep that t(SEEN) and
t(READY) landed after t(FIX).

## Risks and open questions

- n=1 landed vs n=2 stalled, and the stalled rows lack FIX instants, SEEN
  facts and retry counts in the brief and the repo. F3/F4 are therefore
  "not computable here", not refutations; R4 exists to make them computable.
- The derived SEEN instant (2026-12-11 00:35:53Z) assumes the brief's 2919 s
  is the FIX-to-SEEN leg in S4's sense; if it starts at the retry instead,
  the instant shifts by 36 s and no finding changes (the 102 s note leg
  becomes 66 s).
- git36 stalled as todo (unclaimed) while git1 stalled as claimed: pickup
  and work stalls are different legs (S4) and the brief evidence cannot
  split them further.
- The cycle-51 predecessor pointers for this seat are absent from this
  clone; if they land later, R1-R4 should be re-scored against them.

## Row handoff note

- Per K02, DONE/READY live on the row; the READY note for this row names
  branch `burst/t_2612110052433a82b2` and the pushed tip sha with the CHECK
  output below.

## FILES

- studies/fix-supersession-patterns-1210.md

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-supersession-patterns-1210.md` -> `21`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/fix-supersession-patterns-1210.md` -> `dated=7 oldest=2026-12-09 reference=2026-12-11`, exit 0, no STALE lines.
- Suite: `python3 -m pytest -q` -> `4204 passed, 4 skipped, 206 xfailed in 147.01s`, exit 0.
- Scope: `git status --short` shows the new study file plus the pre-existing `opencode.json` harness edit (not this row's change, excluded from the commit per the scope note above); the committed diff lists only this study file.
