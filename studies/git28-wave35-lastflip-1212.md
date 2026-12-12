# git28 wave35 last flip 2026-12-12: chain position 25 of 25, compressing lag tail, own-row chain vs subject-row trap

Slug: `git28-wave35-lastflip-1212` · Date: 2026-12-12 · Seat: git28 ·
This row: t_26121205493256da33 · Audited row: t_261212043055e00a7c
(`git28-wave32-landing-1212` [fill22], LANDED 2026-12-12T05:44:26Z per brief,
last flip of the brief's 25-row wave)

FILES: studies/git28-wave35-lastflip-1212.md (new, this study only)

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git28,
  zeroed by the 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z landing wave
  (25 rows landed by burst_lander, leader probe 2026-12-12T05:48:55Z
  OPEN=0 on each of the twenty-three allocated seats): the audited row's
  own note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404 /
  mirror lag if any, note this seat's separate blocked row, then >=5
  dated sources + a ranked fleet lesson (first = do first). Stand-down
  if this file landed first from another row. Cite row ids + note
  timestamps; state freeze times; never invent numbers. One new file.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git28-wave32-landing-1212.md`, commit `e52887505a18`,
  2026-12-12) is the audited row's deliverable; this seat's own
  predecessor method is in that file (squash-equivalence test, lag
  discipline, two-row prediction) and the coded gate
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before +
  no FIX after + sha prefix) plus `superleader/ready_note.py:107-130`
  (branch/sha filled only for READY/LANDED). The closest last-flip
  exemplar is `studies/git14-wave28-lastflip-1212.md` (2026-12-12).
  This study adds only this wave's own measurement: the full
  25-commit segment ending at `e52887505a18` replayed live, all 23
  allocated commit->done lags recomputed, and an explicit guard
  against importing the audited row's *subject* chain. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6d` (committer 2026-12-12T00:52:54-05:00 =
  2026-12-12T05:52:54Z), live reads at 2026-12-12T05:55:51Z. Target
  file absent before this write (no stand-down; `studies/` holds 345
  files, none with this slug, no `wave35` file exists). Landed commit
  `e52887505a185b5baf9404f30f06a8d075160935` (committer =
  author 2026-12-12T00:41:18-05:00 = 2026-12-12T05:41:18Z), single
  parent `3f18963fcc3e`, adds only
  `studies/git28-wave32-landing-1212.md` (+327/-0), ancestor of HEAD
  (1 commit ahead), blob `09335d65920a` identical at the sha and at
  HEAD (diff empty), sole commit in all refs touching that file.
  The 25 commits ending at that sha form one single-parent chain
  2026-12-12T05:39:23Z-2026-12-12T05:41:18Z (measured this run).
  Brief-stated (tier B): wave LANDED notes
  2026-12-12T05:43:28Z-2026-12-12T05:44:26Z, this row LANDED last at
  2026-12-12T05:44:26Z, leader probe 2026-12-12T05:48:55Z OPEN=0.
  No board DB in clone (`.gitignore` excludes `.superleader/`), so
  claim, SEEN, READY-note and FIX-author seconds for the audited row
  are absent (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent before first edit);
  (2) replay the landed commit (parent, stat, blob equality,
  ancestry, sole-commit-for-file) and walk the 25-commit chain ending
  at it; (3) recompute all 23 allocated commit->done lags from the
  brief LANDED seconds and test order preservation; (4) tabulate the
  audited row's own chain with a tier per step, keeping the subject
  row's FIX/READY seconds in their own column; (5) bound
  READY->LANDED both ways the clocks allow; (6) ranked conclusion,
  first = do first; (7) checker sub-agent re-runs brief CHECK,
  freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave35-lastflip-1212.md`
  >= 5) passes with the measured count carried on the row READY note;
  evidence table carries audited row id + timestamps + LANDED sha
  with tiers and freeze times; >=5 dated in-threshold sources; ranked
  conclusion, first = do first; freshness exit 0; `git status` shows
  only this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is left unstaged and
  excluded from the commit); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git28-wave35-lastflip-1212.md` did not exist
before this round (verified before the first edit, `ls` no such
file), so Done-when 0 is not triggered.

## Question

On 2026-12-12 the burst lander flipped a 25-row cohort: brief
done-times 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z (58 s derived);
leader probe at 2026-12-12T05:48:55Z found OPEN=0 on each of the
twenty-three allocated seats. This seat's landed row is
`t_261212043055e00a7c` at 2026-12-12T05:44:26Z - the LAST flip of
the wave - and, separately, this seat still holds a HELP-blocked row
(a different row; brief fill23 freeze: HELP-blocked 7 still blocked
incl. git28 where applicable, blocked rows separate). Did the landed
sha really carry this row's tested work onto main (verified, not
assumed), what latency and ordering does the flip show, first-try or
FIX-rounds, any brief-404/mirror lag, and what does the tail position
prove - without borrowing the chain of the subject row that the
landed artefact itself audits?

Freeze times, stated once: audited row filed 2026-12-12T04:30:55Z
(row-id decode, tier D); landed-commit chain
2026-12-12T05:39:23Z-2026-12-12T05:41:18Z (tier M, this run);
LANDED-note wave 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z (tier B,
brief); leader probe 2026-12-12T05:48:55Z (tier B); this row filed
2026-12-12T05:49:32Z (row-id decode, tier D, 37 s after the probe);
this replay at HEAD `7b37e40f` on 2026-12-12, after the probe.
Other-rows context at the brief freeze (tier B, decays immediately):
~10 READY rows still awaited verdicts and 7 HELP-blocked rows stayed
blocked; cited as state at the freeze only, never as current state.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, this
  row's LANDED second (2026-12-12T05:44:26Z, "LAST flip of wave"),
  the 05:48:55Z probe, and the ~10 READY / 7 HELP-blocked other-rows
  counts. The board is not in this clone, so no claim/SEEN/READY
  note time for the audited row can be read or recomputed here.
- **Git-measured (tier M, this run):** the 25-commit single-parent
  chain and its clocks, the landed sha's parent/diff/blob, ancestry,
  and the sole-commit-for-file fact.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (house decode, cf. `studies/git28-wave32-landing-1212.md:160-166`,
  2026-12-12).
- **Trap named once:** the audited row's artefact audits a *different*
  row (`t_2612120340551d629f`, done 2026-12-12T04:26:49Z,
  `studies/git28-wave32-landing-1212.md:3,172`, 2026-12-12). That
  subject's chain belongs to the subject, never to the audited row.
  Any chain that starts the audited row at 2026-12-12T04:26:49Z is
  borrowing another row's landing.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction in the allocation line: the landed row is supplied
with its done instant (05:44:26Z), not a sha string; the sha below is
self-derived from the lineage by the row-id join key (row id in the
subject), which is the surviving key after a squash
(`studies/evidence-sha-discipline-1210.md:107-117`, 2026-12-11:
linear single-parent lineage, READY SHA != LANDED SHA always).
Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' e5288750` -> full sha
  `e52887505a185b5baf9404f30f06a8d075160935`, single parent
  `3f18963fcc3e5485603d6a33a7daf7ad6311f387`,
  author = committer 2026-12-12T00:41:18-05:00
  (= 2026-12-12T05:41:18Z), subject "SL-GOAL study
  git28-wave32-landing-1212 [fill22] (burst agent git28, row
  t_261212043055e00a7c)".
- `git show --stat e5288750` -> 1 file,
  `studies/git28-wave32-landing-1212.md` +327/-0, nothing else;
  sole commit in all refs touching that file (`git log --all --`
  that path -> only `e5288750`).
- `git merge-base --is-ancestor e5288750 HEAD` -> yes;
  `git rev-list --count e5288750..HEAD` -> 1.
- Blob identity: `git rev-parse
  e5288750:studies/git28-wave32-landing-1212.md` and
  `HEAD:studies/git28-wave32-landing-1212.md` both
  `09335d65920a236573077f160ac5cb42943f639c`.
- Limit, stated: the landed row's branch ref is absent in this clone
  (no `burst/t_261212043055e00a7c` local or remote ref, 2026-12-12
  read), so a branch-tip-vs-squash tree-diff cannot be run here;
  what is proven is subject + single-parent + ancestry + blob
  identity on main.

## Evidence table

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212043055e00a7c`) | 2026-12-12T04:30:55Z | D | Issue-time bound for every later leg | Claim instant - filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`studies/git28-wave32-landing-1212.md:11-60`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_261212043055e00a7c` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `e52887505a18`, parent `3f18963fcc3e`, 1 file `studies/git28-wave32-landing-1212.md` +327/-0, subject names git28 + t_261212043055e00a7c; blob `09335d65920a` equals worktree file; sole commit for that file in all refs; ancestor of HEAD (1 ahead) | committer = author 2026-12-12T05:41:18Z (from 2026-12-12T00:41:18-05:00) | M (`git show`/rev-parse this run) | The READY'd work landed as exactly its allocated file at chain position 25 of 25 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip, last of the 25-wave | 2026-12-12T05:44:26Z; commit->LANDED proxy 188 s (derived M+B) | B | Wave tail position; seat drained at this second | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git28 | 2026-12-12T05:48:55Z; 269 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T05:48:55Z |
| E9 | This fill23 row filed (`t_26121205493256da33`) | 2026-12-12T05:49:32Z, 37 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |
| E10 | git28 blocked sibling (HELP-blocked 7 at fill23 freeze; a DIFFERENT row) | held since at least the 2026-12-11T04:12:41Z freeze; still blocked at the 2026-12-12T05:48:55Z probe (92174 s = 25h36m14s derived) | carrier M / probe B | Two-row shape persists: landed row flips, blocked sibling stays blocked, seat refills in parallel (E9); its row id, HELP round and ground text are not in this clone and are not guessed | Its gate class or release path - that is rule 1 below, read from its own newest notes |

Missing by name (NIC, never interpolated): claim note, SEEN note,
READY note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED (E1->E7, derived
below) cannot be split into build, check and land-wait sub-legs.
`ready_note.parse` (`superleader/ready_note.py:107-130`) fills
branch/sha only for READY/LANDED notes; `land_gate.decide`
(`superleader/land_gate.py:110-159`) requires newest READY +
SEEN-before + no FIX after + sha prefix - the gate the landed
precondition satisfies, with the notes themselves hub-resident.

### The full wave chain (git-measured, this run)

Walking parents back from `e52887505a18` gives exactly 25 commits,
one single-parent chain, 2026-12-12T05:39:23Z-2026-12-12T05:41:18Z
(span 115 s derived), author clock = committer clock on all 25
(verified this run, 25/25), inter-commit gaps 2-9 s. The commit
before the segment is `2ca394da9218` at 2026-12-12T05:28:00Z
("KIT-REACH-BURST: kit preamble 47 lines") - a 683 s quiet gap
before the segment starts. `e52887505a18` is position 25 of 25 by
ancestry - the last commit of the chain - matching the brief's
"LAST flip" at tier B independently of any clock reading: last by
parentage is a graph fact, not a timestamp guess. Position 24 is
git23's `3f18963fcc3e` at 2026-12-12T05:41:12Z (subject row
t_261212043049106796), position 1 is git34's `627154fdc740` at
2026-12-12T05:39:23Z - the brief's FIRST flip (done
2026-12-12T05:43:28Z). Two segment commits are not allocated fill23
rows: position 6 git4 `1ef064a27f6a` (row t_261212044800e900ee) and
position 11 git9 `5cdc6a264657` (row t_261212045310f90bc4); their
individual done-times are not in the brief and are not asserted -
they sit inside the 58 s window by segment position.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T04:30:55Z) -> landed commit (M, 05:41:18Z) | 4223 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 05:44:26Z) | 4411 s (73.5 min) | issue-to-land, includes the landing pass |
| git34 commit (M, 05:39:23Z) -> its LANDED note (B, 05:43:28Z) | 245 s | first allocated proxy (position 1) |
| git28 commit (M, 05:41:18Z) -> LANDED note (B, 05:44:26Z) | 188 s | tail proxy (position 25) |

All 23 allocated lags, recomputed 2026-12-12 in commit order:
245, 245, 238, 237, 237, 234, 235, 234, 233, 230, 229, 227, 225, 224,
222, 216, 211, 206, 203, 198, 195, 192, 188 s. Done-time order ==
commit order for the 23 allocated rows (23/23, monotonic); allocated
done gaps 2-5 s against commit gaps 2-9 s. The lag compresses
245 s -> 188 s along the segment with one +1 s step (234->235,
git35->git39): the done flips run slightly faster than the commits
were stamped, the mirror image of the wave32 predecessor's expanding
149->161 s tail (`studies/git28-wave32-landing-1212.md:125-132`,
2026-12-12). Neither tail shape is a per-row signal.

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as both predecessor last-flip waves found
(`studies/git14-wave28-lastflip-1212.md:165-174`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 188 s; if the sequential
author=committer clocks are the lander's own chain stamps, READY
precedes the cherry-pick that created `e52887505a18`, so
READY->LANDED >= 188 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 188 s" for this row would be
inventing the READY time. The stamp that would split them -
per-row `enqueued_at` - has no hit in `superleader/` or `tools/`
(grep this run, 2026-12-12), so the durable per-row clock record
remains unbuilt on a fourth measured wave.

### First-try status and mirror lag

For the **audited row itself**: the brief allocation names no FIX
for `t_261212043055e00a7c`; the row id occurs in tree only in its own
landed file (6 hits, all in
`studies/git28-wave32-landing-1212.md`, grep this run 2026-12-12);
the landed commit subject is preserved unchanged (row-id key
intact, E6); the landed artefact carries its own STUDY note and
CHECK section with no own-FIX residue (its only FIX-shaped content
is about its subject row, the trap above). So: **first-try landing
on clone evidence**, with the per-note chain (any SEEN/FIX notes
before READY) unresolved in clone - a hub FIX-then-reREADY cycle
would be invisible here and is not claimed either way. Kit rule K05
(a FIX after READY voids landability until a new READY answers it)
has no evidenced FIX to answer for this row.

On mirror lag: this fill23 brief was readable at claim, so no
BRIEF-MIRROR wait applied here; the brief's fill16b claimed-stuck
BURST brief-404 population (mirror lag, tier B) is a different
cohort, and no mirror-lag evidence for the audited row's own brief
is in this clone either way. Brief-404 for this row: not claimed,
not excluded beyond clone evidence.

## Findings

1. **Last means last, on the graph and on the brief clock.**
   Position 25 of 25 by parentage (M) and brief LANDED second
   2026-12-12T05:44:26Z is the wave's last (B). Graph position needs
   no clock interpretation, so the tail claim survives either
   reading of the landed clocks. In the preceding measured segment
   (wave32, commits 2026-12-12T04:24:18Z-04:25:00Z) this seat's landed
   commit sat 2nd of 25 and git23 held the tail
   (`studies/git28-wave32-landing-1212.md:79-89,168-178`,
   2026-12-12); in this segment the tail order inverts - git23 is
   position 24 and git28 position 25. Tail slot is batch order, not
   a seat property.
2. **The LANDED claim verifies without trusting the note.**
   Single parent, row id in subject, ancestor of HEAD, blob-identical
   to HEAD (`09335d65920a`, diff empty), sole commit for the file.
   That is the squash-equivalence test, and it passes by content.
3. **The flip is one batch pass; its lag compresses 245->188 s.**
   Segment commits span 115 s, allocated done-notes 58 s, order
   preserved 23/23, done gaps 2-5 s against commit gaps 2-9 s.
   A "landing latency" measured from these done-times measures the
   lander's sequential flip cadence plus that compression, not
   per-row readiness. The compression direction flips wave to wave
   (wave32 expanded 149->161 s; wave28 fell 216->203 s at its tail;
   here 245->188 s), so neither tail shape is a per-row signal and
   no constant-skew correction survives (H08: no metric + baseline,
   no tuning).
4. **READY->LANDED is a bound with an undecidable sign, again.**
   188 s is an upper bound under preserved clocks and a lower bound
   under lander-stamped clocks. The stamp both predecessor waves
   ranked first is still absent: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep this run, 2026-12-12), so the
   durable per-row clock record remains unbuilt on a fourth
   measured wave (wave27, wave28, wave32, this wave).
5. **Author = committer on all 25 chain commits at 2-9 s gaps.**
   Twenty-five seats do not commit in that cadence; these clocks are
   one sequential process's stamps (preserved-original, lander-set,
   or driver-built indistinguishable from the clone). Quoting them
   as agent READY times repeats the artefact error.
6. **Own-row vs subject-row is the live trap on this seat, again.**
   The artefact's headline chain is its subject row's
   (`t_2612120340551d629f`, done 2026-12-12T04:26:49Z); the audited
   row's own chain is E1-E9 above, first-try at artefact + brief
   level. A reader who merges the two chains invents a FIX round
   and a 04:26:49Z landing this row never had.
7. **Two rows, two verdicts, one seat - fifth confirmation.**
   The landed row (E6/E7) and the blocked sibling (E10) diverged at
   the 2026-12-11T04:12:41Z freeze and are still divergent at the
   2026-12-12T05:48:55Z probe (92174 s derived), while the seat took
   this fill23 row 37 s after the probe (E9). Per-row routing, not
   seat-level verdicts, is the only reading that fits.
8. **Honest negatives:** (a) no claim/SEEN/READY note time for the
   audited row is claimed - absent from clone; (b) branch-tip
   (pre-land) sha identity is unverified - patch equivalence (sole
   commit, single-file diff, blob equality) is what is proved;
   (c) the two non-allocated segment rows (git4 pos 6, git9 pos 11)
   have no done-times in the brief; their flips inside the 58 s
   window are inferred from segment position, not asserted as
   individual instants.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** - READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position - in the landing pass, with a test asserting the fields
   are emitted per row (red first, then green). Four measured waves
   now show the same undecidable bound; only a per-row stamp with
   both clocks on one line splits batch delay from skew from
   lander-stamped clocks (Findings 3-5).
2. **Verify any LANDED sha by content before citing it:** subject
   row key + single parent + ancestry + blob/diff equality + sole
   commit for the file (E6). READY SHA != LANDED SHA always on this
   lineage (`studies/evidence-sha-discipline-1210.md:107-117`,
   2026-12-11); a LANDED sha proves content on main, not the sha
   that was tested.
3. **Quote READY->LANDED as a bound with its condition named**
   (<= 188 s preserved-clock reading, >= 188 s lander-stamped
   reading), never as the proxy; and quote commit->done lag
   compression (245->188 s) as batch cadence, never as per-row
   readiness. Issue-to-land 4411 s is turn time, not lander wait.
4. **Classify the blocked sibling by its own newest notes first**
   (`superleader/land_gate.py:110-159`: newest READY + SEEN-before +
   no FIX after + sha prefix), then choose its mechanism; never
   inherit evidence from the landed sibling's flip (E10). Refill
   the seat in parallel regardless - blocked never counts as OPEN
   (E9: refill filed 37 s after the probe).
5. **Pair audited-row chains by row id, and keep subject chains in
   their own column** (Finding 6); grade each leg M/B/D/NIC as in
   E1-E10. Treat tail position as batching evidence only: position
   25/25 proves nothing about queue fairness while ~10 READYs
   awaited verdicts at the same freeze (brief, 2026-12-12).

First executable step (this cycle, no behaviour change): add the
Finding-1 clock line in the landing snapshot loop with its red-first
test; it makes the next wave's order and latency decidable from
records alone and settles Finding 5.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12, record:
HELP round + ground quote, gate class, any DECIDED/repair timestamp,
release timestamp. Rule 1/4 predict a row-local event (DECIDED on a
landable READY, a new READY answering a FIX, or a `brief_rel` change)
strictly before release, with no evidence inherited from the fill22
row's 2026-12-12T05:44:26Z landing. A release with none of those
events, or a seat refill delayed until the blocked row releases,
refutes it. (Same prediction as the wave32 predecessor, lines
271-282; still open at the fill23 freeze, E10 - and the refill
happened in parallel again, E9.)

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | method: this row's fill23 brief (cycle146) - audited row `t_261212043055e00a7c` done 2026-12-12T05:44:26Z LAST flip, 25-row window 05:43:28Z-05:44:26Z, probe 05:48:55Z OPEN=0 on 23 seats, ~10 READY / 7 HELP-blocked incl. git28 separate blocked row | 2026-12-12 | brief for row `t_26121205493256da33` | Method, within 2y |
| 2 | tool: cohort segment + blob identity measured live (25 commits 05:39:23Z-05:41:18Z, blob `09335d65920a`, 23 lags/order recomputed, author=committer 25/25) | 2026-12-12 | this worktree HEAD `7b37e40f2c6d`, `git log/show/rev-parse` read 2026-12-12T05:55:51Z | Tool, within 60d |
| 3 | tool: audited row's landed artefact - its own STUDY note, CHECK section, and subject-row chain (the trap boundary) | 2026-12-12 | `studies/git28-wave32-landing-1212.md:11-60,172,312-327` (landed by E6 commit `e52887505a18`) | Tool, within 60d |
| 4 | tool: same-seat predecessor last-flip method - bounded READY->LANDED, offset-break finding, own-vs-subject guard | 2026-12-12 | `studies/git14-wave28-lastflip-1212.md:115-202` | Tool, within 60d |
| 5 | tool: git23 wave32 last-flip study (preceding segment) - tail-slot shape, freeze discipline | 2026-12-12 | `studies/git23-wave32-lastflip-1212.md:1-20` | Tool, within 60d |
| 6 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 7 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 8 | tool: blocked-sibling carrier - git28 blocked at the 2026-12-11T04:12:41Z freeze while peers landed; per-row release path | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 9 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-10 (code read 2026-12-12) | `tools/study_freshness_check.py:5-8,30` | Tool, within 60d |

In-threshold dated sources: 9 (rows 1-9), all dated 2026-12-09 or
later. Row 1 is brief-supplied hub evidence (method class), labelled
wherever used; rows 2-9 are in-tree and were read 2026-12-11/2026-12-12.

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_261212043055e00a7c` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file, 6 hits).
  E2/E3/E5 state exactly what that absence does and does not allow;
  no READY->LANDED number is claimed.
- All done-note instants (05:43:28Z-05:44:26Z, probe 05:48:55Z) are
  brief-supplied. If they shifted, the derived lags (188 s, 245 s,
  269 s, 92174 s) shift with them; the commit-order finding (E6,
  wave chain) and the equivalence verdict stand on in-tree git data.
- The branch ref for the landed row is absent locally (2026-12-12),
  so branch-tip tree-diff equivalence is not claimed; equivalence
  is content-on-main only (subject + ancestry + blob), stated in E6.
- The blocked sibling's row id, HELP ground text, and round are not
  in this clone; gate class is left to rule 4, not guessed.
- The two non-allocated segment rows (git4 pos 6, git9 pos 11) have
  no done-times in the brief; their flips inside the 58 s window
  are inferred from segment position and the 25-row window count,
  and are not asserted as individual instants.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave35-lastflip-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave35-lastflip-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave35-lastflip-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_26121205493256da33)

READY burst/t_26121205493256da33 - `studies/git28-wave35-lastflip-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
