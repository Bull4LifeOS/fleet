# git2 wave27 last flip 2026-12-12: chain position 25 of 25, offset breaks at the tail - what the last landing proves and cannot

Study date: 2026-12-12
Row: t_2612120150105edabc (SL-GOAL fill21 subject; this audit is fill20, seat git2,
slug `git2-wave27-lastflip-1212`)
Freeze times: landed-commit chain 2026-12-12T02:24:12Z to 2026-12-12T02:25:20Z
(git-measured on main); LANDED-note wave 2026-12-12T02:27:41Z to 2026-12-12T02:28:38Z
(brief-relayed, fill20 allocation list); leader zero-open probe 2026-12-12T02:34:33Z
(brief-relayed). Base HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`, committer
2026-12-11T21:53:28-05:00 (= 2026-12-12T02:53:28Z), measured this run; audit freeze
2026-12-12T02:57:41Z.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave27-lastflip-1212.md` answering one question:
  seat git2's just-landed row `t_2612120150105edabc` was the LAST flip of the
  02:27Z-02:28Z landing wave - what is its full note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), its READY->LANDED latency and first-try
  status, and the ranked fleet lesson? Done-when: evidence table (row id +
  timestamps + LANDED sha, squash equivalence verified myself, not brief-trusted);
  >=5 dated sources inside thresholds; ranked conclusion (first = do first);
  `git status` shows only this file; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit. The method is owned by this seat's own predecessor
  `studies/git2-double-landing-1212.md` (2026-12-12, the very artefact this row
  landed: commit-order fit 23/23, READY clocks absent, stamp-first recipe R1).
  This row adds only what that study lacked: a second full wave timed end to
  end where the predecessor's uniform-offset finding breaks at the tail, and
  the last position (25/25 chain, 20/20 allocated) measured instead of the
  middle. No new ordering rule is proposed for code here.
- DATA: measured on this clone 2026-12-12. Board notes (SEEN/BURST/mirror/READY
  note times) are absent from this checkout (no board in clone; the same
  boundary the predecessor recorded for its own rows), so note-chain cells
  below are labelled brief-relayed or unresolved, never filled from a sibling
  row. Git facts are from `git log`/`git show` this run: the 25-commit chain,
  parents, author=committer clocks, and the one-file diff of the landed sha.
  Row-id clock decoding (`t_261212015010...` -> 2026-12-12T01:50:10Z) is
  labelled a decoding, used only as an issue-time bound. All latency
  arithmetic was run with `python3 -c` this run.
- PLAN: (1) verify the landed sha, parent, diff and file equality myself;
  (2) tabulate the full 25-commit chain against the 20 brief LANDED times and
  compute every commit->LANDED offset; (3) bound READY->LANDED both ways the
  clocks allow and refuse the proxy as a latency; (4) test last-position
  claims (chain-last? allocated-last? offset anomaly?) against the table;
  (5) score >=3 options, name the winner and first executable step;
  (6) checker sub-agent re-runs brief CHECK, freshness and full suite;
  (7) commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full
  LANDED sha and every timestamp source labelled; brief CHECK >= 5; freshness
  exit 0; ranked recipe with named winner + first step; `git status` shows
  only this studies file (harness `opencode.json` dirt restored, as the
  predecessor recorded for its own run); full suite green quoted on the
  READY note.

## Question

Between 2026-12-12T02:24:12Z and 02:28:38Z the lander flushed a 25-row wave
(brief: 25 LANDED in 57 s of board flips, 2026-12-12T02:27:41Z-02:28:38Z,
zeroing twenty seats; leader probe 2026-12-12T02:34:33Z OPEN=0 each). Seat
git2's row `t_2612120150105edabc` flipped last, at 2026-12-12T02:28:38Z.
**What does the last flip's chain prove about land order, READY->LANDED
latency and first-try landing - and does the predecessor wave's uniform
commit->LANDED offset survive a second full wave?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** every LANDED-note clock (02:27:41Z-02:28:38Z and all
  20 allocation times), the 25-row/57 s wave shape, the 02:34:33Z probe, and
  the lander wording. The board itself is not in this clone, so no
  SEEN/BURST/mirror/READY note time for this row can be read or recomputed
  here.
- **Git-measured (this run):** the 25-commit main chain (subjects, row ids,
  author=committer clocks, parents), the landed sha's one-file diff, and
  blob equality between the landed file and the worktree file.
- **Consequence:** the note chain below is complete where in-repo artefacts
  carry it (the landed study embeds its own STUDY note and CHECK output) and
  explicitly unresolved where they do not. No note time is invented.

## Evidence: git2's chain (the last flip)

| Step | `t_2612120150105edabc` (fill21 study, seat git2) |
|---|---|
| Issued | 2026-12-12T01:50:10Z (row-id decoding, labelled) |
| Brief origin | fill21 allocation for git2, slug `git2-double-landing-1212` (in committed file header, `studies/git2-double-landing-1212.md:4`) |
| SEEN / BURST / mirror notes | not in clone - unresolved |
| STUDY note (FIRST-GO) | embedded in committed file, written before its first edit (its base HEAD committer 2026-12-12T01:52:47Z, predecessor file `:5-9`) |
| Builder CHECK evidence | in landed artefact: dated=20, suite `5069 passed, 4 skipped, 309 xfailed` (predecessor file `:267-269`, its own checker output 2026-12-12) |
| Landed commit (git-measured) | `e89b71a9dc28a1833899af236d352b5fc78615dd` at 2026-12-11T21:25:20-05:00 = 2026-12-12T02:25:20Z, author clock = committer clock; subject `SL-GOAL study git2-double-landing-1212 [fill21] (burst agent git2, row t_2612120150105edabc)` |
| Parent (git-measured) | `9f942557cc4fd395bc6718fa36269a131457ba82` (git30, chain position 24) |
| Diff vs parent | 1 file, 271 insertions: `studies/git2-double-landing-1212.md` (new) |
| READY note at/by | not in clone - unresolved (this run's clone carries no board; branch-tip sha the READY note quoted is likewise absent - see squash check) |
| LANDED note (brief) | 2026-12-12T02:28:38Z, by burst_lander; last of the 20 allocated flips and chain position 25 of 25 |
| Wave position | 25 of 25 (last), both by commit ancestry and by brief LANDED time |

### Squash-equivalence check (verified, not assumed)

`git log --all` for the landed file returns exactly one commit,
`e89b71a9dc28a1833899af236d352b5fc78615dd`, and that sha is on main's ancestry
(`git merge-base --is-ancestor` = yes, this run). It is single-parent; its
diff against parent `9f942557cc4f...` is exactly the row's one intended file
(271 insertions, new file), and `git show e89b71a:...` is byte-identical to
the worktree file (`cmp` clean, this run). So the landed patch needs no
trust in any brief abbrev - this row's allocation line quotes no sha at all.
Original branch-tip identity is unverified: no second commit with this
subject exists in any local ref (searched this run), so what git proves is
patch equivalence (parent diff = intended change), which is the property
landing correctness rests on. Author clock = committer clock on this commit,
as on all 25 chain commits (measured this run); what that equality means is
Finding 4, not an assumption smuggled into the latency below.

### The full wave (git clocks x brief LANDED clocks, computed this run)

Chain positions 5, 8, 12, 22 (four SL-PLAN rows) and 23 (git1's study) are
the five landed rows outside this fill20 allocation of twenty; the brief
gives LANDED times only for the twenty allocated, so their cells are `-`.

| Chain pos | Seat | Landed | Commit clock (git, UTC) | LANDED note (brief) | Offset |
|---|---|---|---|---|---|
| 1 | git13 | `git13-h19-landing-1212` | 02:24:12Z | 02:27:41Z | 209 s |
| 2 | git21 | `git21-helpr-landing-1212` | 02:24:14Z | 02:27:44Z | 210 s |
| 3 | git19 | `fill19-fill27-landed-rate-1212` | 02:24:17Z | 02:27:46Z | 209 s |
| 4 | git28 | `git28-tworow-landing-1212` | 02:24:19Z | 02:27:49Z | 210 s |
| 5 | git4 | SL-PLAN round 28 (C D) | 02:24:21Z | - | - |
| 6 | git12 | `git12-zero-recovery-landing-1212` | 02:24:23Z | 02:27:53Z | 210 s |
| 7 | git39 | `git39-40minwait-landing-1212` | 02:24:25Z | 02:27:55Z | 210 s |
| 8 | git3 | SL-PLAN round 28 (A B) | 02:24:27Z | - | - |
| 9 | git40 | `pulse-chain-landed-1212` | 02:24:29Z | 02:28:01Z | 212 s |
| 10 | git31 | `git31-seen-wave18-landing-1212` | 02:24:31Z | 02:28:03Z | 212 s |
| 11 | git10 | `git10-planr27-landing-1212` | 02:24:33Z | 02:28:06Z | 213 s |
| 12 | git6 | SL-PLAN round 28 (G H) | 02:24:35Z | - | - |
| 13 | git24 | `git24-fill12first-landing-1212` | 02:24:37Z | 02:28:10Z | 213 s |
| 14 | git26 | `git26-r3journey-landing-1212` | 02:24:38Z | 02:28:12Z | 214 s |
| 15 | git9 | `git9-first-flip-1212` | 02:24:40Z | 02:28:15Z | 215 s |
| 16 | git22 | `git22-wave18other-landing-1212` | 02:24:42Z | 02:28:17Z | 215 s |
| 17 | git29 | `git29-mirrorcohort-landing-1212` | 02:24:44Z | 02:28:19Z | 215 s |
| 18 | git25 | `git25-fill12mid-landing-1212` | 02:24:46Z | 02:28:23Z | 217 s |
| 19 | git27 | `git27-fill12tail-landing-1212` | 02:24:49Z | 02:28:26Z | 217 s |
| 20 | git23 | `git23-r3wave18-landing-1212` | 02:24:52Z | 02:28:28Z | 216 s |
| 21 | git8 | `git8-r27-landing-1212` | 02:25:11Z | 02:28:30Z | 199 s |
| 22 | git5 | SL-PLAN round 28 (E F) | 02:25:14Z | - | - |
| 23 | git1 | `git1-double-landing-1212` | 02:25:16Z | - | - |
| 24 | git30 | `git30-wave18nonfill-landing-1212` | 02:25:18Z | 02:28:36Z | 198 s |
| 25 | git2 | `git2-double-landing-1212` | 02:25:20Z | 02:28:38Z | 198 s |

All dates in this table are 2026-12-12. Computed this run (`python3 -c`):
allocated offsets n=20, min 198 s, max 217 s, band 19 s; first segment
(chain positions 1-20, 17 allocated) 209-217 s; tail segment (git8, git30,
git2) 198-199 s. Commit span 68 s (02:24:12Z-02:25:20Z); brief LANDED span
57 s (02:27:41Z-02:28:38Z); allocated LANDED order is exactly commit order,
20 of 20 monotone, zero inversions.

### Latency (derived 2026-12-12, `python3 -c`)

| Measure | git2 value | Reading |
|---|---|---|
| landed-commit -> LANDED note | 198 s | proxy only (see bound below) |
| issued (id-decode 01:50:10Z) -> LANDED note | 2308 s (38.47 min) | issue-to-land, includes builder work |
| issued -> landed-commit clock | 2110 s (35.17 min) | includes READY wait + landing pass, split unknown |

The true READY->LANDED latency is **bounded two ways, measured neither**:
READY must precede landing, so under the predecessor's reading (landed
author clock = original branch commit clock, preserved) READY >= 02:25:20Z
and READY->LANDED <= 198 s; under the reading this wave's cadence suggests
(sequential 2 s author=committer clocks are the lander's own chain clocks)
READY precedes the cherry-pick that created `e89b71a`, so READY->LANDED
>= 198 s. The two readings give opposite bounds and git alone cannot split
them - exactly the predecessor's Finding 4, now with the sign of the bound
itself undecidable. Any study quoting "READY->LANDED = 198 s" for this row
would be inventing the READY time.

### First-try status

The brief's wave text reports 25 rows landed in the 57 s flip burst with no
FIX->todo split named for these twenty (its FIX recovery item, git5 round-2,
is a separate later READY in "other open rows", brief 2026-12-12). The
landed artefact embeds its builder's own green checker output and no FIX
note (predecessor file `:263-271`), and its diff is a single new file with
no rebase residue. So: **first-try landing at artefact + brief-cohort
level**, with the per-row note chain (any SEEN/FIX notes before READY)
unresolved in-clone. Kit rule K05 (new READY required after a FIX) has no
evidenced FIX to answer for this row.

## Findings

1. **Last means last, on both clocks.** git2's landed commit is chain
   position 25 of 25 by ancestry and its brief LANDED time 02:28:38Z is the
   last allocated time; allocated LANDED order equals commit order 20/20
   with zero inversions (table above, computed this run). The predecessor
   wave fit commit order 23/23; this wave repeats it at the tail position
   the predecessor only sampled (its git2 row B was last of 23 there too -
   the seat is last twice running, once per wave, which is a sampling fact
   about seat assignment, not a lander rule: first position here is git13,
   not git2).
2. **The uniform offset does not survive a second wave.** Predecessor wave:
   commit->LANDED offsets in a 5 s band (177-182 s over 23 rows). This wave:
   19 s band (198-217 s over 20 allocated), with a discontinuity exactly at
   the one long commit gap - chain 20->21 gap is 19 s (02:24:52Z->02:25:11Z,
   vs the normal 1-3 s) while the matching LANDED gap is 2 s
   (02:28:28Z->02:28:30Z), dropping git8/git30/git2 offsets by ~17 s. A pure
   constant clock skew predicts no drop; a pure fixed batch delay predicts
   the LANDED gaps mirror the commit gaps. Neither survives; the two loops
   are paced independently and the proxy is not a latency (H08: no metric +
   baseline, no tuning).
3. **READY->LANDED true latency is unknowable from git alone - and this wave
   makes even its bound sign ambiguous** (latency section above). The stamp
   the predecessor ranked first (R1) is still absent from this tree:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep this run,
   2026-12-12), so the durable form of the stamp remains unbuilt.
4. **Author = committer on all 25 chain commits, at 1-3 s cadence, each
   commit's parent being the previous wave commit.** Twenty-five agents on
   twenty-five seats do not commit in strict 2 s lockstep; these clocks are
   one sequential process's stamps (preserved-original, lander-set, or a
   driver-built chain are indistinguishable from the clone). Quoting them
   as agent READY/commit times without that caveat repeats the predecessor
   wave's artefact error in stronger form.
5. **First-try is again the cohort norm in the evidence available:** 25 of
   25 landed in this burst per the brief, this row's artefact carries its
   own green check and no FIX residue, and the wave's one named FIX recovery
   (git5 round-2) sits in a separate later row. Per-row FIX notes remain
   unobservable from git; the claim is cohort + artefact level only.
6. **Honest negatives:** (a) no SEEN/BURST/mirror/READY note time for this
   row is claimed - absent from clone; (b) branch-tip (pre-land) sha
   identity is unverified - patch equivalence is what is proved;
   (c) the 198 s proxy admits batch-delay, clock-skew and lander-stamped-
   clock explanations that available clocks cannot split; (d) the five
   non-allocated LANDED times are brief-absent, so positions 5/8/12/22/23
   cannot be offset-tested.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (next wave settles order/latency
from records alone) · **C2** cost (5 = smallest diff, reuse) · **C3** verdict
risk (5 = cannot change any land/hold outcome) · **C4** no invented numbers ·
**C5** wave fit (explains this 25-row wave, including the tail break).
Equal weights.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clock: lander logs per row (READY note time, branch sha, landed sha + clocks, LANDED note time, chain position); next wave scores order + latency from the log** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | E. Carry `enqueued_at` on queue records (predecessor winner, still unbuilt per grep 2026-12-12) + READY time at enqueue | 5 | 3 | 4 | 5 | 4 | 21 |
| 3 | B. Quote commit->LANDED proxy as READY latency and tune batching on it | 2 | 5 | 3 | 1 | 2 | 13 |
| 4 | C. Seat-group or last-position special-case in the lander | 1 | 3 | 2 | 2 | 1 | 9 |
| 5 | D. Assume constant skew (~200 s) and correct all clocks by it | 2 | 4 | 3 | 1 | 1 | 11 |

**Winner: Option A.** Finding 2 is the new reason: the offset break at the
tail proves at least two independently paced loops, so no constant correction
(D) and no proxy-tuning (B) can be right; only a per-row stamp with both
clocks on one line makes the next wave decidable (C1+C5). E is the durable
form of the same stamp and ranks second, as in the predecessor. C is refuted
by Finding 1 (order is commit order across seats, last seat differs per
wave) and by the predecessor's same-wave pairs.

### Ranked rules (first = do first)

- R1. **Stamp READY time, branch sha, landed sha + clocks, LANDED time and
  chain position per row at landing.** One log line per landed row in the
  landing pass (`superleader/landing_process.py:983-987` snapshot loop);
  log-only, no verdict change. This splits batch-delay from skew from
  lander-stamped clocks (Findings 2+4) and turns READY->LANDED from a bound
  into a measurement.
- R2. **Score the next wave before touching order.** FIFO vs READY-age vs
  commit-order inversions on one wave where the predictors disagree;
  zero-inversion predictor wins; until then change nothing (commit order is
  now 43/43 across two waves: 23/23 predecessor + 20/20 allocated here).
- R3. **Quote latencies as bounded, with the bound's condition named.**
  Issue-to-land 2308 s here is turn time, not lander wait; commit->LANDED
  198 s is a proxy whose bound direction depends on what the landed clocks
  are (Findings 3-4). Never state either as READY->LANDED.
- R4. **Verify landed shas by diff, not by brief.** `git log --all` (one
  commit), parent diff = intended file, blob equality - as done here for
  `e89b71a...`; a brief that quotes no sha (this row's allocation) is a
  claim to verify, and a brief that quotes one is likewise checked, never
  trusted (no "done" without the check's own output).
- R5. **First-try is measured per cohort, evidenced per row.** Cohort split
  from the brief (25 landed, no FIX->todo named here) plus in-artefact FIX
  absence; a FIX-after-READY row needs a new READY before landing (K05)
  regardless of cohort norms.

First executable step (this cycle, no behaviour change): add the R1 log line
in the landing pass (`superleader/landing_process.py`, snapshot loop at
`:983-987`) with a test asserting the five fields are emitted per landed
row - red first, then green. Cost: one log line + one test; it makes R2-R3
measurable on the next wave and settles Finding 4.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method
within 2 years (`tools/study_freshness_check.py:4-8,30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill20 brief for this row: git2 allocation, LANDED time 02:28:38Z (last flip), 25-row/57 s wave, 02:34:33Z probe | 2026-12-12 | tool, within 60d |
| 2 | Git chain measured this run: 25 commits 02:24:12Z-02:25:20Z, `e89b71a9dc28...` parent/diff/clocks, 20 offsets | 2026-12-12 | tool, within 60d |
| 3 | Subject artefact `studies/git2-double-landing-1212.md` (STUDY note, base 2026-12-12T01:52:47Z, own CHECK output `5069 passed`) | 2026-12-12 | tool, within 60d |
| 4 | Method-lineage study `studies/same-seat-double-landing-1210.md` (landed commit `455562b...` 2026-12-11; FIFO-vs-READY-age confound, stamp-first recipe this row re-tests) | 2026-12-11 | tool, within 60d |
| 5 | Landing code read this run: `superleader/land_gate.py:43-110` (READY/FIX/SEEN parsing, `decide`), `superleader/landing_process.py:983-987` (snapshot loop); `enqueued_at` grep empty in `superleader/`+`tools/` | 2026-12-12 | tool, within 60d |
| 6 | Study freshness thresholds (`tools/study_freshness_check.py` tool 60d / method 2y) | 2026-12-12 | tool, within 60d |
| 7 | method: Little's law (proven math named any-age, kept out of the dated count - wait on one work-conserving worker is order-invariant; order here is a measurability question, not a throughput one) | no date (proven math) | method, any age named |

In-threshold dated sources: 6 (rows 1-6; >= 5 required). Row 7 is kept out
of the tool tally by its method class; the >=5 floor is met by rows 1-6
alone.

## Limits

- Note-chain times (SEEN/BURST/mirror/READY) for this row are absent from
  this clone; READY-age prediction and exact READY->LANDED latency are
  therefore bounded conditionally, not tested (Findings 2-3).
- The landed-clock meaning (preserved agent times vs lander-set stamps) is
  unresolved by design of the available clocks; R1 exists to split it.
- Scores in the ranked table are judgement under stated criteria, not
  measurements; R2 replaces them with inversion counts on the next wave.
- Stand-down (done-when 0): `studies/git2-wave27-lastflip-1212.md` was
  absent at write time (210 entries in `studies/`, measured this run;
  brief CHECK red: grep exit 2, file not found), so no stand-down applies.

## FILES

studies/git2-wave27-lastflip-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave27-lastflip-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave27-lastflip-1212.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker sub-agent this cycle (each exit 0), 2026-12-12:

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 31 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/git2-wave27-lastflip-1212.md`: exit 0, dated=9, oldest=2026-12-11, reference=2026-12-12, no STALE lines
- suite `python3 -m pytest -q`: `5069 passed, 4 skipped, 309 xfailed in 148.72s`
- scope `git status --porcelain` at check time: `?? studies/git2-wave27-lastflip-1212.md` plus harness `opencode.json` dirt and temp `GATES.md`, both restored/removed before commit (commit contains only this file)
- landed sha `e89b71a9dc28...` re-verified independently: parent, author=committer 2026-12-12T02:25:20Z, one-file 271-insertion diff, sole commit for the landed file in all refs; git8 tail offset spot-check 199 s recomputed and matched
