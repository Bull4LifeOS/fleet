# git28 wave39 landing 2026-12-12: fill17b refill, wave39 commits absent from clone (mirror lag), audited row t_2612120653391813c6

Slug: `git28-wave39-landing-1212` · Date: 2026-12-12 · Seat: git28 ·
This row: t_2612120720535b89b6 · Audited row: t_2612120653391813c6
(done 2026-12-12T07:14:28Z per brief allocation)

FILES: studies/git28-wave39-landing-1212.md (new, this study only)

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git28,
  zeroed by the 2026-12-12 landing wave (burst_lander landed 25 git rows,
  done_at 2026-12-12T07:13:43Z-2026-12-12T07:15:04Z; leader probe
  2026-12-12T07:20:09Z OPEN=0 on 17 seats): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404 / mirror lag if
  any, note this seat's separate blocked row, then >=5 dated sources + a
  ranked fleet lesson (first = do first). Stand-down if this file landed
  first from another row. Cite row ids + note timestamps; state freeze times;
  never invent numbers (read the LANDED sha from git lineage, the notes being
  hub-resident). One new file.
- **BEST:** Extend, do not rebuild. The predecessor method for this seat on
  the same audit shape lives in `studies/git28-wave37-landing-1212.md`
  (landed 2026-12-12, commit 09c6b57 lineage) at lines 13-80 and 129-189:
  squash-equivalence test, bounded READY->LANDED, own-row vs subject-row
  guard, tier grading (M/B/D/NIC). The coded gate is
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before + no FIX
  after + sha prefix) plus `superleader/ready_note.py:107-130` (branch/sha
  filled only for READY/LANDED). This study adds only this wave's own
  measurement: the audited row's filed second (row-id decode), the wave's
  done window and probe (brief-supplied), the refill row's filed second,
  and the honest finding that wave39's landed commits are absent from this
  clone's main (mirror lag), so every git-measured leg is NIC and no
  READY->LANDED number is claimed. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `09c6b5746f73` (committer 2026-12-12T02:54:52-05:00 =
  2026-12-12T07:54:52Z), live reads 2026-12-12T07:56Z-07:57Z. Target
  file absent before this write (no stand-down; `studies/` holds 390+
  tracked files, none with this slug, no `wave39` study file exists).
  Audited row filed 2026-12-12T06:53:39Z (row-id decode, tier D); landed
  commit/sha for t_2612120653391813c6 is NOT in this clone (verified this
  run: `git log --all --grep` for the row id, "wave39" and "fill17b" all
  return 0; no remote ref `burst/t_2612120653391813c6`), so every
  git-measured leg (commit clock, parent, blob, ancestry, sole-commit-for-
  file) is NIC and is not invented. Brief-supplied (tier B): cohort done
  window 2026-12-12T07:13:43Z-2026-12-12T07:15:04Z (25 git rows), audited
  row done 2026-12-12T07:14:28Z, probe 2026-12-12T07:20:09Z OPEN=0 on
  17 seats, ~20 READY rows still awaiting verdicts, HELP-blocked 7 still
  blocked incl. git28 (blocked rows separate). This refill row filed
  2026-12-12T07:20:53Z (row-id decode, tier D), 44 s after the probe.
  No board DB in clone (`.gitignore` excludes `.superleader/`), so
  claim, SEEN, READY-note and FIX-author seconds for the audited row are
  absent (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent before first edit);
  (2) state the mirror-lag finding with the live grep that proves it;
  (3) tabulate the audited row's own chain with a tier per step, keeping
  the subject/previous-wave chain in its own column; (4) bound
  READY->LANDED as not measurable (NIC) and state why; (5) first-try and
  brief-404/mirror-lag verdict from clone + brief evidence; (6) note the
  blocked sibling per rule 4; (7) ranked conclusion, first = do first;
  (8) checker sub-agent re-runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave39-landing-1212.md`
  >= 5) passes with the measured count carried on the row READY note;
  evidence table carries audited row id + timestamps + LANDED instant with
  tiers and freeze times (LANDED sha NIC, stated); >=5 dated in-threshold
  sources; ranked conclusion, first = do first; freshness exit 0; `git
  status` shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit predates this row, is left unstaged and
  excluded from the commit); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git28-wave39-landing-1212.md` did not exist before this
round (verified before the first edit, no such file), so Done-when 0 is not
triggered.

## Question

On 2026-12-12 the burst lander flipped an allocated 25-row cohort inside
the window 2026-12-12T07:13:43Z-2026-12-12T07:15:04Z; the leader probe
at 2026-12-12T07:20:09Z found OPEN=0 on each of the seventeen allocated
seats. This seat's landed row is `t_2612120653391813c6` at
2026-12-12T07:14:28Z - neither first nor last this wave by brief done-time
alone - and, separately, this seat still holds a HELP-blocked row (a
different row; brief fill17b freeze: HELP-blocked 7 still blocked incl.
git28 where applicable, blocked rows separate). Did the landed sha really
carry this row's tested work onto main (verified, not assumed), what
latency and ordering does the flip show, first-try or FIX-rounds, any
brief-404/mirror lag, and what does this wave's position prove - without
borrowing the chain of any subject row?

Answer in one sentence: **not verifiable in this clone - mirror lag**:
wave39's landed commits (including `t_2612120653391813c6`) are absent from
every ref in this worktree (live grep 2026-12-12 returns 0 for "wave39",
"fill17b" and the audited row id), so no squash-equivalence verdict, no
commit clock, no segment position and no READY->LANDED number can be
derived here; what is established is the audited row's filed second
(2026-12-12T06:53:39Z, row-id decode), its brief-supplied LANDED instant
(2026-12-12T07:14:28Z, issue-to-land 1249 s derived), the cohort window
and probe (brief), and the refill filed 44 s after the probe
(2026-12-12T07:20:53Z). The honest claim is tier-graded: B for the
landing facts, D for the filed seconds, NIC for everything git-measured;
a hub FIX-then-reREADY cycle or a brief-404 on this row's own brief would
be invisible here and is neither claimed nor excluded.

## Evidence boundary (freeze times, stated once)

- **Brief-supplied (tier B):** the LANDED-note cohort window
  2026-12-12T07:13:43Z-2026-12-12T07:15:04Z (25 git rows), this row's
  LANDED second 2026-12-12T07:14:28Z, the 07:20:09Z probe (OPEN=0 on 17
  seats), ~20 READY-no-verdict rows still awaiting verdicts and 7
  HELP-blocked rows still blocked incl. git28 (blocked rows separate). The
  board is not in this clone, so no claim/SEEN/READY note time for the
  audited row can be read or recomputed here.
- **Git-measured (tier M):** NONE for this wave. Verified 2026-12-12 in
  this worktree: `git log --all --format='%s' | grep` for "wave39",
  "fill17b" and "t_261212065339" all return 0; no remote ref
  `burst/t_2612120653391813c6` (fetch attempted, ref not found). So commit
  clock, parent, diff, blob identity, ancestry, sole-commit-for-file and
  segment position are all NIC for wave39 - not measured, not assumed.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (house decode, cf. `studies/git28-wave37-landing-1212.md:170-178`,
  2026-12-12): audited row filed 2026-12-12T06:53:39Z; this refill row
  filed 2026-12-12T07:20:53Z.
- **NIC (named, not interpolated):** claim note, SEEN/mirror notes, STUDY
  note write second, READY note (second, author, branch-tip sha), LANDED
  sha, landed commit, branch ref, segment position, commit->done lag,
  READY->LANDED latency, FIX history, blocked sibling's row id/round/gate
  class. None of these are guessed; each is listed as absent.
- **Trap named once:** the previous wave on this seat
  (`studies/git28-wave37-landing-1212.md`, 2026-12-12) audited a row whose
  landed artefact itself audited a *different* row (last flip of the prior
  wave, `t_261212043055e00a7c`, done 2026-12-12T05:44:26Z). That
  subject's chain belongs to the subject, never to the audited row. The same
  trap recurs here: any chain that hands this audited row a commit clock,
  a segment position, or a 05:44:26Z/06:19:08Z landing is borrowing another
  row's landing. This wave, no commit clock is available at all, so the
  only safe statements are the filed second (D) and the brief-supplied
  LANDED instant (B).

Freeze times, stated once: audited row filed 2026-12-12T06:53:39Z (tier D);
cohort done window 2026-12-12T07:13:43Z-2026-12-12T07:15:04Z (tier B,
81 s derived); audited row LANDED 2026-12-12T07:14:28Z (tier B); leader
probe 2026-12-12T07:20:09Z (tier B); this refill row filed
2026-12-12T07:20:53Z (tier D, 44 s after the probe); this replay at HEAD
`09c6b5746f73` on 2026-12-12 (tier M-negative for wave39, tier M for the
absence grep). Other-rows context at the brief freeze (tier B, decays
immediately): ~20 READY-no-verdict rows and 7 HELP-blocked rows (incl.
git28's separate blocked row). HEAD also carries commits stamped after the
probe from earlier waves; they are outside this study's scope and are not
counted.

## Evidence table

Tiers: M = measured in git in this worktree 2026-12-12; B = brief/hub-stated
2026-12-12, not re-measurable in clone; D = row-id decode (derived);
NIC = not in clone. For this wave, M is empty by construction (mirror lag).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_2612120653391813c6`) | 2026-12-12T06:53:39Z | D | Issue-time bound for every later leg | Claim instant - filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second; brief-404 status for this row's own brief (not claimed, not excluded) |
| E4 | STUDY note (FIRST-GO) | embedded in the landed artefact, written before its first edit | NIC (artefact not in clone) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row, once the landed commit reaches main | Its write second (only the landed commit's clock would carry it, E6) |
| E5 | READY note at/by, branch-tip sha | absent; no branch ref in clone | NIC (M-negative, this run: no `burst/t_2612120653391813c6` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit / LANDED sha | absent from all refs | NIC (M-negative, this run: row id occurs in 0 commits; "wave39"/"fill17b" occur in 0 commits) | Nothing git-measurable; the landed sha is not invented | Squash equivalence, parent, diff, blob, ancestry, sole-commit-for-file, segment position |
| E7 | Hub LANDED flip for the audited row | 2026-12-12T07:14:28Z; issue-to-land 1249 s (derived D+B) | B | Seat drained at this second, mid-cohort by done-time order (07:13:43Z-07:15:04Z) | READY->LANDED latency (see bound below); commit order / segment position |
| E8 | Leader probe OPEN=0 for the 17 seats | 2026-12-12T07:20:09Z; 341 s after E7 (derived B) | B | Landing drained the seats; not a reversal | State after 2026-12-12T07:20:09Z |
| E9 | This fill17b row filed (`t_2612120720535b89b6`) | 2026-12-12T07:20:53Z, 44 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |
| E10 | git28 blocked sibling (HELP-blocked 7 at fill17b freeze; a DIFFERENT row) | held since at least the prior freeze; still blocked at the 2026-12-12T07:20:09Z probe | carrier B / NIC | Two-row shape persists for a sixth measured wave: landed row flips, blocked sibling stays blocked, seat refills in parallel (E9) | Its row id, HELP round, ground text, gate class or release path - rule 4 below, read from its own newest notes, never inherited |

Missing by name (NIC, never interpolated): claim note, SEEN note, READY note (second, author, branch-tip sha), any FIX note, LANDED sha, landed commit, branch ref, segment position, and any commit->done or READY->LANDED number for the audited row. Without the READY second, filed->LANDED (E1->E7, derived 1249 s) cannot be split into build, check and land-wait sub-legs. `ready_note.parse` (`superleader/ready_note.py:107-130`, 2026-12-12 read) fills branch/sha only for READY/LANDED notes; `land_gate.decide` (`superleader/land_gate.py:110-159`, 2026-12-12 read) requires newest READY + SEEN-before + no FIX after + sha prefix - the gate the landed precondition would satisfy, with the notes themselves hub-resident.

## The flip: what can and cannot be said (clone evidence)

Walking parents back from a last allocated commit is not possible here: wave39's commits are not in this clone (E6, M-negative). Therefore no segment chain, no commit->done lags, no position-in-cohort, and no "all N allocated lags recomputed" table can be produced for this wave, and none is asserted. The only ordering fact available is done-time order within the brief's window (07:13:43Z-07:15:04Z, 81 s), and the audited row's instant (07:14:28Z) sits inside it; its rank among the 25 is not stated because the brief gives instants for the cohort bounds only, not a per-row sorted list for this wave.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T06:53:39Z) -> LANDED note (B, 07:14:28Z) | 1249 s (20.8 min) | issue-to-land, includes builder work + READY wait + landing pass; not splittable here |
| cohort window (B, 07:13:43Z-07:15:04Z) | 81 s | brief-derived span for 25 git rows; per-row commit instants are NIC |
| LANDED note (B, 07:14:28Z) -> probe (B, 07:20:09Z) | 341 s | drain confirmation; not a per-row wait |
| probe (B, 07:20:09Z) -> refill filed (D, 07:20:53Z) | 44 s | seat refill latency after the zero reading |

The true READY->LANDED latency is **not measurable from this clone** and is not faked with the 1249 s figure. SEEN and READY timestamps live on the hub (E2/E3/E5, NIC); the clone holds no commit clock and no READY instant. 1249 s is issue-to-land, a different quantity. Any study quoting "READY->LANDED = X s" for this row would be inventing the READY time. The recurring stamp that would split them - per-row `enqueued_at` - has no hit in `superleader/` or `tools/` (grep, 2026-12-12), so the durable per-row clock record remains unbuilt (sixth measured wave without it: wave27, wave28, wave32, wave35, wave37, this wave).

### First-try status and mirror lag

For the **audited row itself**: the brief allocation names no FIX for
`t_2612120653391813c6`; the row id occurs in 0 commits in this clone
(E6, M-negative), so there is no in-tree FIX residue to find and none to
rule out. So: **first-try on brief evidence only**, with the per-note chain
(any SEEN/FIX notes before READY) unresolved in clone - a hub FIX-then-
reREADY cycle would be invisible here and is not claimed either way. Kit
rule K05 (a FIX after READY voids landability until a new READY answers
it) has no evidenced FIX to answer for this row, and no evidenced FIX to
exclude. The honest claim is "no FIX named by the brief; clone evidence
absent", bounded exactly as the blocked-state claim is bounded.

On mirror lag: this fill17b brief was readable at claim (it is the task
brief), so no BRIEF-MIRROR wait applied here and the brief's
fill16b/fill23b claimed-stuck BURST brief-404 population (mirror lag,
tier B) is a different cohort. But the *git* side of the mirror lags: the
wave39 landing commits are absent from main, so the landed sha, the
commit clock and the segment position are all NIC. That is the mirror-lag
condition the brief warned about, on the verification side rather than the
brief side. No mirror-lag evidence for the audited row's own brief is in
this clone either way (the fill16b rows that did land landed at their own
positions in earlier waves, not here). Brief-404 for this row: not claimed,
not excluded beyond clone evidence.

## Findings

1. **Mirror lag on the git side, not the brief side.** The brief is
   readable and supplies the landing facts (B), but wave39's landed commits
   are absent from every ref in this clone (live grep 2026-12-12 returns
   0 for "wave39", "fill17b" and the audited row id; no remote ref). So
   the landed sha cannot be verified by content, the commit clock cannot be
   read, and the segment position cannot be computed. The study states
   this as NIC instead of fabricating it. The recurring lesson from the
   previous waves - verify any LANDED sha by content (subject row key +
   single parent + ancestry + blob/diff equality + sole commit for the
   file) - cannot be executed here, which is itself the finding.
2. **The LANDED claim is unverified, not false.** Absence of the commit
   from the clone proves nothing about whether the work landed; it proves
   only that this clone cannot check it. The brief's done instant
   (07:14:28Z) is a claim about the hub, not evidence on main. Treating
   "not verifiable here" as "did not land" would be the same error as
   treating a missing sender as a wrong answer (cf.
   `studies/git28-exam-runner-operations-1210b.md`, 2026-12-10, F2).
3. **READY->LANDED is unbuilt on a sixth wave.** 1249 s is issue-to-land,
   not READY->LANDED; the per-row `enqueued_at` stamp is absent from
   `superleader/` and `tools/` (grep, 2026-12-12). Six waves now show the
   same undecidable bound (wave27, wave28, wave32, wave35, wave37, this
   wave). Without it, no per-row wait can be separated from batch cadence.
4. **Issue-to-land 1249 s is turn time, not lander wait.** It spans
   builder work, READY wait and the landing pass; the cohort window is 81 s
   (B) and the probe confirms drain 341 s later. Quoting 1249 s as a
   latency would be the same conflation the previous waves warned against.
5. **Two rows, two verdicts, one seat - sixth confirmation.** The landed
   row (E7, brief) and the blocked sibling (E10) diverged before this wave
   and are still divergent at the 07:20:09Z probe, while the seat took this
   fill17b row 44 s after the probe (E9). Per-row routing, not seat-level
   verdicts, is the only reading that fits (H01: a READY or blocked row
   frees its seat, not its assignee).
6. **Own-row vs subject-row is the live trap on this seat, and this wave
   makes it worse.** With no commit clock available, the temptation is to
   borrow a position or a landing instant from a neighbouring row or from
   the previous wave's last flip. The audited row's own chain is E1-E10
   above; none of E1-E10 asserts a commit time, a segment position or a
   sha. Any chain that does is borrowing.
7. **Honest negatives:** (a) no claim/SEEN/READY note time for the audited
   row is claimed - absent from clone; (b) LANDED sha, landed commit,
   branch ref, segment position and commit->done lag are unverified -
   wave39 not in main (E6); (c) the audited row's rank among the 25 is not
   asserted - the brief gives cohort bounds only; (d) the two non-allocated
   segment rows (if any) have no done-times in the brief and are not
   asserted; (e) commits stamped after the probe in HEAD belong to no
   allocated row here and prove nothing about this cohort beyond the brief's
   own "wave may have continued" (tier B).

## Ranked conclusion (first = do first)

1. **Land wave39's commits into main before builders run, or give builders
   a verification path.** Six waves now show the same pattern: the brief is
   ahead of main, so the landed sha, commit clock and segment position are
   NIC and the squash-equivalence test (subject row key + single parent +
   ancestry + blob/diff + sole commit) cannot run. The first executable
   step is to make the landed commit reachable from the builder's clone
   (push the sha into main or into a readable ref) before the refill wave
   starts, and to add a check that fails when a study's audited row id
   occurs in 0 commits. This settles Finding 1 and unblocks Findings 2-4.
2. **Stamp one clock line per landed row at landing** - READY note time,
   branch sha, landed sha + clocks, LANDED note time, chain position - in
   the landing pass, with a test asserting the fields are emitted per row
   (red first, then green). Six measured waves now show the same
   undecidable bound; only a per-row stamp with both clocks on one line
   splits batch delay from skew from lander-stamped clocks. This is the
   Finding-3 fix and is independent of Finding 1.
3. **Verify any LANDED sha by content before citing it** (when it is
   reachable): subject row key + single parent + ancestry + blob/diff
   equality + sole commit for the file (cf.
   `studies/git28-wave37-landing-1212.md:137-169`, 2026-12-12). READY SHA
   != LANDED SHA always on this lineage
   (`studies/evidence-sha-discipline-1210.md:107-117`, 2026-12-11); a
   LANDED sha proves content on main, not the sha that was tested. Where
   the sha is unreachable, state NIC and do not cite it (Finding 1).
4. **Quote issue-to-land and cohort windows as what they are** (1249 s
   turn time, 81 s cohort span, 341 s drain) and never as READY->LANDED or
   per-row waits; where READY->LANDED is unbuilt, say so (Finding 3-4).
   Issue-to-land 1249 s is turn time, not lander wait.
5. **Classify the blocked sibling by its own newest notes first**
   (`superleader/land_gate.py:110-159`: newest READY + SEEN-before + no
   FIX after + sha prefix), then choose its mechanism; never inherit
   evidence from the landed sibling's flip (E10). Refill the seat in
   parallel regardless - blocked never counts as OPEN (E9: refill filed
   44 s after the probe).
6. **Pair audited-row chains by row id, and keep subject chains in their
   own column** (Finding 6); grade each leg M/B/D/NIC as in E1-E10. Treat
   segment position as batching evidence only, and only when the commit is
   reachable (Finding 1).

First executable step (this cycle, no behaviour change): add the
Finding-1 reachability check (audited row id must occur in at least one
commit, or the study marks every git leg NIC) and the Finding-2 per-row
clock line in the landing snapshot loop with its red-first test; both make
the next wave's order, latency and equivalence decidable from records
alone.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12, record:
HELP round + ground quote, gate class, any DECIDED/repair timestamp,
release timestamp. Rules 4/5 predict a row-local event (DECIDED on a
landable READY, a new READY answering a FIX, or a `brief_rel` change)
strictly before release, with no evidence inherited from the fill17 row's
2026-12-12T07:14:28Z landing. A release with none of those events, or a
seat refill delayed until the blocked row releases, refutes it. (Same
prediction as the wave32, wave35 and wave37 predecessors; still open at
the fill17b freeze, E10 - and the refill happened in parallel again, E9.)

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | method: this row's fill17b brief (cycle155) - audited row `t_2612120653391813c6` done 2026-12-12T07:14:28Z, cohort window 07:13:43Z-07:15:04Z, probe 07:20:09Z OPEN=0 on 17 seats, ~20 READY-no-verdict / 7 HELP-blocked incl. git28 separate blocked row | 2026-12-12 | brief for row `t_2612120720535b89b6` | Method, within 2y |
| 2 | tool: wave39 absence verified live (0 commits for "wave39"/"fill17b"/audited row id; no remote ref `burst/t_2612120653391813c6`; HEAD `09c6b5746f73`, reads 2026-12-12T07:56Z-07:57Z) | 2026-12-12 | this worktree, `git log --all` / `git ls-remote` / `git fetch` | Tool, within 60d |
| 3 | tool: same-seat predecessor wave37 landing study - squash-equivalence test, bounded READY->LANDED, own-vs-subject guard, tier grading | 2026-12-12 | `studies/git28-wave37-landing-1212.md:13-80,129-189,199-267` (in main at HEAD) | Tool, within 60d |
| 4 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 5 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 6 | tool: blocked-sibling carrier - git28 blocked at prior freezes while peers landed; per-row release path | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 7 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-10 (code read 2026-12-12) | `tools/study_freshness_check.py:5-8,30` | Tool, within 60d |
| 8 | method: HELP rows released by DECIDED + lander re-pass, zero seat re-pushes | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33,55-60` | Method, within 2y |
| 9 | tool: exam runner operations - a dead door is not a verdict (analogy for "unverifiable != false") | 2026-12-10 | `studies/git28-exam-runner-operations-1210b.md` F2 (landed) | Tool, within 60d |

In-threshold dated sources: 9 (rows 1-9), all dated 2026-12-09 or later. Row 1 is brief-supplied hub evidence (method class), labelled wherever used; rows 2-9 are in-tree and were read 2026-12-11/2026-12-12.

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_2612120653391813c6` are hub data, absent from this clone
  (2026-12-12: row id occurs in 0 commits). E2/E3/E5 state exactly what
  that absence does and does not allow; no READY->LANDED number is claimed.
- All LANDED-note instants (07:13:43Z-07:15:04Z, 07:14:28Z, probe
  07:20:09Z) are brief-supplied. If they shifted, the derived spans
  (81 s, 1249 s, 341 s, 44 s) shift with them; the absence finding (E6)
  and the tier grading stand on in-tree git data.
- The LANDED sha, landed commit, branch ref, segment position and
  commit->done lag for this row are not in this clone and are not invented
  (mirror lag, Finding 1). Equivalence is not claimed; it is stated as
  NIC.
- The blocked sibling's row id, HELP ground text, round and gate class
  are not in this clone; gate class is left to rule 5, not guessed.
- Cohort context (~20 READY-no-verdict, 7 HELP-blocked) is brief-supplied
  cycle155 state; no in-tree corroboration was found 2026-12-12 and none
  is claimed.
- Commits stamped after the probe in HEAD belong to no allocated row here
  and prove nothing about this cohort beyond the brief's own "wave may have
  continued" (tier B).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave39-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave39-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave39-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_2612120720535b89b6)

READY burst/t_2612120720535b89b6 - `studies/git28-wave39-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.