# git2 wave30 landing 2026-12-12: middle flip (3 of 5 allocated), note-only landed patch - what the slice proves and cannot

Study date: 2026-12-12
Row: t_2612120351486f3969 (SL-GOAL fill5 audit, seat git2, slug
`git2-wave30-landing-1212`); subject row `t_26121202532583d7e3`
Freeze times: landed-commit slice 2026-12-12T03:39:14Z to 2026-12-12T03:39:26Z
(git-measured on main); LANDED-note flips 2026-12-12T03:41:14Z to 2026-12-12T03:41:29Z
(brief-relayed, fill5 allocation list); leader zero-open probe 2026-12-12T03:51:38Z
(brief-relayed). Base HEAD `a6574fd0790296ab6ce0027754260338c5213d8e`, committer
2026-12-11T22:53:11-05:00 (= 2026-12-12T03:53:11Z), measured this run; audit freeze
2026-12-12T03:56:20Z (shell `date -u`, this run).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave30-landing-1212.md` answering one question:
  seat git2's just-landed row `t_26121202532583d7e3` flipped done at
  2026-12-12T03:41:21Z with the other four fill5 rows - what is its full note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED
  latency and first-try status, and the ranked fleet lesson? Done-when: evidence
  table (row id + timestamps + LANDED sha, verified myself, not brief-trusted);
  >=5 dated sources inside thresholds; ranked conclusion (first = do first);
  `git status` shows only this file; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit. The method is this seat's predecessor
  `studies/git2-wave27-lastflip-1212.md` (2026-12-12: commit-order fit, offset
  break at the tail, stamp-first recipe R1 still unbuilt). This row adds only
  what that study lacked: a third timed slice where git2 lands in the MIDDLE
  (3 of 5 allocated, 4 of 7 in the commit slice) instead of last, the offset
  band collapses to 3 s, and the landed patch changes no rule text at all -
  it adds only the subject row's own STUDY note because the rule already
  stood at the parent. No new ordering rule is proposed for code here.
- DATA: measured on this clone 2026-12-12. Board notes (SEEN/BURST/mirror/READY
  note times) are absent from this checkout (no board in clone; hosted board is
  a live REST service, `superleader/board.py:349,411-415`, and the local SQLite
  board is gitignored, `.gitignore:7-8`), so note-chain cells below are labelled
  brief-relayed or unresolved, never filled from a sibling row. Git facts are
  from `git log`/`git show` this run: the 7-commit slice, parents, author=committer
  clocks, and the one-file 9-insertion diff of the landed sha. Row-id clock
  decoding (`t_261212025325...` -> 2026-12-12T02:53:25Z) is labelled a decoding,
  used only as an issue-time bound. All latency arithmetic was run with
  `python3 -c` this run.
- PLAN: (1) verify the landed sha, parent, diff and blob equality myself;
  (2) tabulate the 7-commit slice against the 5 brief LANDED times and compute
  every commit->LANDED offset; (3) bound READY->LANDED both ways the clocks
  allow and refuse the proxy as a latency; (4) test position claims (last?
  middle? seat rule?) against the table; (5) score >=3 options, name the winner
  and first executable step; (6) checker sub-agent re-runs brief CHECK,
  freshness and full suite; (7) commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full
  LANDED sha and every timestamp source labelled; brief CHECK >= 5; freshness
  exit 0; ranked recipe with named winner + first step; `git status` shows only
  this studies file (harness `opencode.json` dirt restored and temp `GATES.md`
  removed before commit, as predecessors recorded); full suite green quoted on
  the READY note.

## Question

Between 2026-12-12T03:39:14Z and 03:41:29Z the lander flushed a slice of rows
(brief: five fill5 subjects flipped done 2026-12-12T03:41:14Z-03:41:29Z, zeroing
git2/git5/git7/git8/git29; leader probe 2026-12-12T03:51:38Z OPEN=0 each). Seat
git2's row `t_26121202532583d7e3` flipped at 2026-12-12T03:41:21Z, third of the
five allocated. **What does a middle flip's chain prove about land order,
READY->LANDED latency and first-try landing - and does the predecessor wave's
offset break (198-217 s, 19 s band) repeat here?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** every LANDED-note clock (03:41:14Z-03:41:29Z and each
  allocation time), the five-row flip shape, the 03:51:38Z probe, and the
  git5/git7 FIX/mirror timings quoted in "Other open rows". The board itself is
  not in this clone, so no SEEN/BURST/mirror/READY note time for this row can
  be read or recomputed here.
- **Git-measured (this run):** the 7-commit slice (subjects, row ids,
  author=committer clocks, parents), the landed sha's one-file diff, blob
  equality between the landed file and the worktree file, and the pin test
  re-run (7 passed).
- **Consequence:** the note chain below is complete where in-repo artefacts
  carry it (the landed file embeds its own STUDY note) and explicitly
  unresolved where they do not. No note time is invented.

## Evidence: git2's chain (the middle flip)

| Step | `t_26121202532583d7e3` (SL-X S07 retro rule pin, seat git2) |
|---|---|
| Issued | 2026-12-12T02:53:25Z (row-id decoding, labelled) |
| Brief origin | fill5 allocation for git2, slug `git2-wave30-landing-1212` (this row's brief, 2026-12-12) |
| SEEN / BURST / mirror notes | not in clone - unresolved |
| STUDY note (FIRST-GO) | embedded in committed file `skills/superleader/references/self-improvement-retro.md:1-8`, written before its first content edit per its own header |
| Builder CHECK evidence | embedded in landed file: pin test `tests/audit/test_self_improvement_retro_s07.py` passes at baseline (7 passed, file `:5`); re-measured this run 2026-12-12: 7 passed in 0.05 s |
| Landed commit (git-measured) | `3fbb10af4a492a9af5c95cf57fb854d8df964b61` at 2026-12-11T22:39:20-05:00 = 2026-12-12T03:39:20Z, author clock = committer clock; subject `SL-X I-s07-repeated-fault-check (burst agent git2, row t_26121202532583d7e3)` |
| Parent (git-measured) | `b450b8dae7717f702f025c4168f7c4a7f632c959` (git3, SL-E row `t_261212025302f6c853`, 2026-12-12T03:39:18Z) |
| Diff vs parent | 1 file, 9 insertions, 0 deletions: `skills/superleader/references/self-improvement-retro.md` - the STUDY-note comment block only; rule 3 text (`:27`), its S07 marker (`:26`) and Why line (`:28`) are unchanged from the parent |
| READY note at/by | not in clone - unresolved (branch-tip sha quoted in any READY note likewise absent - see equivalence check) |
| LANDED note (brief) | 2026-12-12T03:41:21Z; third of the five allocated flips on both clocks (see slice table) |
| Wave position | 3 of 5 allocated; 4 of 7 in the 03:39:14Z-03:39:26Z commit slice |

### Equivalence check (verified, not assumed)

`git log --all --grep=t_26121202532583d7e3` returns exactly one commit,
`3fbb10af4a492a9af5c95cf57fb854d8df964b61`, and that sha is on HEAD's ancestry
(`git merge-base --is-ancestor` = yes, this run). It is single-parent; its diff
against parent `b450b8dae771...` is exactly the 9-line STUDY-note comment (no
rule wording touched, `git show` this run), and
`git show 3fbb10af...:skills/superleader/references/self-improvement-retro.md`
is byte-identical to the worktree file (`cmp` clean, this run). So the landed
patch needs no trust in any brief abbreviation - this row's allocation line
quotes no sha at all. Original branch-tip identity is unverified: git proves
patch equivalence (parent diff = intended change plus parent state), which is
the property landing correctness rests on. Author clock = committer clock on
this commit, as on all 7 slice commits (measured this run); what that equality
means is Finding 5, not an assumption smuggled into the latency below.

### The slice (git clocks x brief LANDED clocks, computed this run)

Positions 3 (git3) and 5 (git4) are landed rows outside this fill5 allocation
of five; the brief gives LANDED times only for the five allocated, so their
cells are `-`.

| Slice pos | Seat | Landed subject | Commit clock (git, UTC) | LANDED note (brief) | Offset |
|---|---|---|---|---|---|
| 1 | git29 | `git29-wave27-landing-1212` | 03:39:14Z | 03:41:14Z | 120 s |
| 2 | git8 | `git8-wave27-landing-1212` | 03:39:16Z | 03:41:17Z | 121 s |
| 3 | git3 | SL-E finish-line endpoint | 03:39:18Z | - | - |
| 4 | git2 | SL-X S07 repeated-fault check | 03:39:20Z | 03:41:21Z | 121 s |
| 5 | git4 | SL-F one-goal-one-source | 03:39:21Z | - | - |
| 6 | git7 | `git7-wave25-landing-1212` | 03:39:24Z | 03:41:26Z | 122 s |
| 7 | git5 | `own-help-blocked-update-1210` | 03:39:26Z | 03:41:29Z | 123 s |

All dates in this table are 2026-12-12. Computed this run (`python3 -c`):
allocated offsets n=5, min 120 s, max 123 s, band 3 s; commit span 12 s
(03:39:14Z-03:39:26Z); brief LANDED span 15 s (03:41:14Z-03:41:29Z); allocated
LANDED order is exactly commit order, 5 of 5 monotone, zero inversions.
Commit gaps in the slice: 2, 2, 2, 1, 3, 2 s. Allocated LANDED gaps: 3, 4, 5, 3 s -
the LANDED gaps do not mirror the commit gaps (e.g. git2->git7: commit gap 4 s
across git4, LANDED gap 5 s; git8->git2: commit gap 4 s across git3, LANDED
gap 4 s by coincidence of the two non-allocated clocks being unquoted).

### Latency (derived 2026-12-12, `python3 -c`)

| Measure | git2 value | Reading |
|---|---|---|
| landed-commit -> LANDED note | 121 s | proxy only (see bound below) |
| issued (id-decode 02:53:25Z) -> LANDED note | 2876 s (47.93 min) | issue-to-land, includes builder work |
| issued -> landed-commit clock | 2755 s (45.92 min) | includes READY wait + landing pass, split unknown |

The true READY->LANDED latency is **bounded two ways, measured neither**:
READY must precede landing, so under the predecessor's reading (landed author
clock = original branch commit clock, preserved) READY >= 03:39:20Z and
READY->LANDED <= 121 s; under the reading this slice's cadence suggests
(sequential 1-3 s author=committer clocks are the lander's own chain clocks)
READY precedes the cherry-pick that created `3fbb10af`, so READY->LANDED
>= 121 s. The two readings give opposite bounds and git alone cannot split
them - exactly the predecessor wave's Finding 3, unchanged by the tighter
band. Any study quoting "READY->LANDED = 121 s" for this row would be
inventing the READY time.

### First-try status

The fill5 brief reports this row flipped done at 03:41:21Z with no FIX named
for git2 (its named FIX/mirror recoveries are git5's two FIX rounds and git7's
BURST brief-404, brief 2026-12-12). The landed artefact embeds its builder's
own STUDY note recording the parent-state check and the pin test green at
baseline (`skills/superleader/references/self-improvement-retro.md:4-6`), and
its diff is a single 9-line comment with no rebase residue. So: **first-try
landing at artefact + brief-cohort level**, with the per-row note chain (any
SEEN/FIX notes before READY) unresolved in-clone. Kit rule K05 (new READY
required after a FIX) has no evidenced FIX to answer for this row.

## Findings

1. **Middle means middle, on both clocks.** git2's landed commit is slice
   position 4 of 7 by ancestry and its brief LANDED time 03:41:21Z is third of
   the five allocated; allocated LANDED order equals commit order 5/5 with
   zero inversions. The predecessor wave had git2 last twice running and
   correctly refused a seat rule; this slice refutes it from the other side -
   last here is git5, first is git29. Seat assignment, not lander order, moves.
2. **The offset band collapses here - and that proves less than it looks.**
   Predecessor wave27: band 19 s (198-217 s, n=20 allocated) with a break at
   the tail. This slice: band 3 s (120-123 s, n=5 allocated). A 3 s band on
   five rows tempts reading the proxy as a latency; but n=5, two of seven
   LANDED times absent, allocated LANDED gaps (3, 4, 5, 3 s) do not mirror
   commit gaps (2, 2, 2, 1, 3, 2 s), and all seven commits sit inside one
   12 s window. The two loops are still paced independently; the band width
   is a property of slice size and window, not evidence the proxy measures
   READY wait (H08: no metric + baseline, no tuning).
3. **READY->LANDED true latency is unknowable from git alone, bound sign
   included** (latency section above). The stamp the predecessor ranked first
   (R1) is still absent from this tree: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep this run, 2026-12-12), so the durable form
   of the stamp remains unbuilt.
4. **The landed patch changes no rule text.** The 9-insertion diff adds only
   the subject row's STUDY-note comment; rule 3, its marker and its Why line
   already stood at the parent (`b450b8da...`), verified by `git show` this
   run, and the pin test passes at baseline and at HEAD (7 passed, re-run this
   run). The builder's embedded BEST (`.../self-improvement-retro.md:4`) names
   the reason: re-applying the patch would have duplicated the marker and the
   rule. A note-only landing is correct here because the check-first evidence
   is in the artefact, not because notes generally suffice (S07: a sentence is
   not a change - the change this row proves is the pin test already landed).
5. **Author = committer on all 7 slice commits at 1-3 s cadence, each commit's
   parent being the previous slice commit.** Seven agents on seven seats do
   not commit in strict lockstep; these clocks are one sequential process's
   stamps (preserved-original, lander-set, or a driver-built chain are
   indistinguishable from the clone). Quoting them as agent READY/commit
   times without that caveat repeats the predecessor waves' artefact error.
6. **First-try is the cohort norm in the evidence available:** the brief names
   FIX rounds only for git5 (01:40:06Z, 02:39:38Z) and a mirror recovery for
   git7, none for git2; this row's artefact carries its own parent-state check
   and pin-test result and no FIX residue. Per-row FIX notes remain
   unobservable from git; the claim is cohort + artefact level only.
7. **Honest negatives:** (a) no SEEN/BURST/mirror/READY note time for this row
   is claimed - absent from clone; (b) branch-tip (pre-land) sha identity is
   unverified - patch equivalence is what is proved; (c) the 121 s proxy admits
   batch-delay, clock-skew and lander-stamped-clock explanations that available
   clocks cannot split; (d) the two non-allocated LANDED times (git3, git4)
   are brief-absent, so positions 3 and 5 cannot be offset-tested.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (next wave settles order/latency
from records alone) · **C2** cost (5 = smallest diff, reuse) · **C3** verdict
risk (5 = cannot change any land/hold outcome) · **C4** no invented numbers ·
**C5** wave fit (explains this slice, including the 3 s band).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clock: lander logs per row (READY note time, branch sha, landed sha + clocks, LANDED note time, slice position); next wave scores order + latency from the log** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | E. Carry `enqueued_at` on queue records (predecessors' winner, still unbuilt per grep 2026-12-12) + READY time at enqueue | 5 | 3 | 4 | 5 | 4 | 21 |
| 3 | B. Quote commit->LANDED proxy as READY latency and tune batching on it | 2 | 5 | 3 | 1 | 3 | 14 |
| 4 | D. Assume constant skew (~121 s here) and correct all clocks by it | 2 | 4 | 3 | 1 | 2 | 12 |
| 5 | C. Seat-group or last-position special-case in the lander | 1 | 3 | 2 | 2 | 1 | 9 |

**Winner: Option A.** Finding 2 is the new reason to refuse the proxy even
when it looks clean: a 3 s band on n=5 inside one 12 s window is exactly the
shape that would mislead (B/D), while wave27's 19 s band already refuted a
constant correction across waves. Only a per-row stamp with both clocks on one
line makes the next wave decidable (C1+C5). E is the durable form of the same
stamp and ranks second, as in both predecessors. C is refuted by Finding 1
(git2 last in wave27, middle here; last seat differs per wave).

### Ranked rules (first = do first)

- R1. **Stamp READY time, branch sha, landed sha + clocks, LANDED time and
  slice position per row at landing.** One log line per landed row in the
  landing pass (`superleader/landing_process.py:983-987` snapshot loop, grep
  this run); log-only, no verdict change. This splits batch-delay from skew
  from lander-stamped clocks (Findings 2+5) and turns READY->LANDED from a
  bound into a measurement.
- R2. **Score the next wave before touching order.** FIFO vs READY-age vs
  commit-order inversions on one wave where the predictors disagree;
  zero-inversion predictor wins; until then change nothing (allocated commit
  order is now monotone 48/48 across three slices: 23 predecessor + 20 wave27
  allocated + 5 here, brief+git clocks).
- R3. **Quote latencies as bounded, with the bound's condition named.**
  Issue-to-land 2876 s here is turn time, not lander wait; commit->LANDED
  121 s is a proxy whose bound direction depends on what the landed clocks
  are (Findings 2-3, 5). A tight band (3 s here) does not promote it.
- R4. **Verify landed shas by diff, not by brief.** `git log --all --grep`
  (one commit), parent diff = intended file, blob equality - as done here for
  `3fbb10af...`; a brief that quotes no sha (this row's allocation) is a claim
  to verify, and a brief that quotes one is likewise checked, never trusted
  (no "done" without the check's own output).
- R5. **Check parent state before re-applying a rule patch.** If the rule,
  marker and pin test already stand at the parent (verified by diff + test,
  as this row's embedded DATA records, `.../self-improvement-retro.md:4-5`),
  land the note-only proof - never a duplicate marker/rule. The proof is the
  test output in the artefact, not the note itself.

First executable step (this cycle, no behaviour change): add the R1 log line
in the landing pass (`superleader/landing_process.py`, snapshot loop at
`:983-987`) with a test asserting the five fields are emitted per landed row -
red first, then green. Cost: one log line + one test; it makes R2-R3
measurable on the next wave and settles Finding 5.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method
within 2 years (`tools/study_freshness_check.py:4-8,30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill5 brief for this row: git2 allocation, LANDED time 03:41:21Z (3 of 5), five flips 03:41:14Z-03:41:29Z, 03:51:38Z probe OPEN=0 | 2026-12-12 | tool, within 60d |
| 2 | Git slice measured this run: 7 commits 03:39:14Z-03:39:26Z, `3fbb10af...` parent/diff/clocks, 5 offsets (120-123 s) | 2026-12-12 | tool, within 60d |
| 3 | Subject artefact `skills/superleader/references/self-improvement-retro.md` (STUDY note `:1-8`, rule 3 `:26-28`, pin test claim `:5`) | 2026-12-12 | tool, within 60d |
| 4 | Pin test `tests/audit/test_self_improvement_retro_s07.py` re-run this run: 7 passed in 0.05 s; baseline claim in artefact `:5` | 2026-12-12 | tool, within 60d |
| 5 | Predecessor study `studies/git2-wave27-lastflip-1212.md` (wave27 offsets 198-217 s, 19 s band, tail break, stamp recipe re-tested here) | 2026-12-12 | tool, within 60d |
| 6 | Landing code read this run: `superleader/landing_process.py:983-987` (snapshot loop); `enqueued_at` grep empty in `superleader/`+`tools/` | 2026-12-12 | tool, within 60d |
| 7 | Study freshness thresholds (`tools/study_freshness_check.py` tool 60d / method 2y) | 2026-12-12 | tool, within 60d |
| 8 | method: Little's law (proven math named any-age, kept out of the dated count - wait on one work-conserving worker is order-invariant; order here is a measurability question, not a throughput one) | no date (proven math) | method, any age named |

In-threshold dated sources: 7 (rows 1-7; >= 5 required). Row 8 is kept out
of the tool tally by its method class; the >=5 floor is met by rows 1-7 alone.

## Limits

- Note-chain times (SEEN/BURST/mirror/READY) for this row are absent from
  this clone; READY-age prediction and exact READY->LANDED latency are
  therefore bounded conditionally, not tested (Findings 2-3).
- The landed-clock meaning (preserved agent times vs lander-set stamps) is
  unresolved by design of the available clocks; R1 exists to split it.
- Scores in the ranked table are judgement under stated criteria, not
  measurements; R2 replaces them with inversion counts on the next wave.
- Stand-down (done-when 0): `studies/git2-wave30-landing-1212.md` was absent
  at write time (253 entries in `studies/`, measured this run; brief CHECK
  red: file not found, gates G1-G3 FAIL), so no stand-down applies.

## FILES

studies/git2-wave30-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave30-landing-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave30-landing-1212.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker sub-agent this cycle (each exit 0), 2026-12-12:

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 34 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/git2-wave30-landing-1212.md`: exit 0, dated=8, oldest=2026-12-12, reference=2026-12-12, no STALE lines
- suite `python3 -m pytest -q`: `5069 passed, 4 skipped, 309 xfailed in 130.92s`
- scope `git status --porcelain` at check time: `?? studies/git2-wave30-landing-1212.md` plus temp `GATES.md`, removed before commit (commit contains only this file; harness `opencode.json` dirt restored this run)
- landed sha `3fbb10af...` re-verified independently: parent `b450b8da...`, author=committer 2026-12-12T03:39:20Z, one-file 9-insertion diff; git2 offset 121 s recomputed and matched
