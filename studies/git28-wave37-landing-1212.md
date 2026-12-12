# git28 wave37 landing 2026-12-12: position 11 of 25, lag tie at 383 s, own-row chain vs subject-row trap

Slug: `git28-wave37-landing-1212` · Date: 2026-12-12 · Seat: git28 ·
This row: t_2612120623391403c7 · Audited row: t_26121205493256da33
(`git28-wave35-lastflip-1212` [fill23], LANDED 2026-12-12T06:19:08Z per brief)

FILES: studies/git28-wave37-landing-1212.md (new, this study only)

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git28,
  zeroed by the 2026-12-12 landing wave (burst_lander landed 25+ git rows,
  done_at 2026-12-12T06:18:08Z-2026-12-12T06:20:17Z checker-counted, wave may
  have continued; leader probe 2026-12-12T06:23:03Z OPEN=0 on each of the
  twenty-three allocated seats): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404 / mirror lag if
  any, note this seat's separate blocked row, then >=5 dated sources + a
  ranked fleet lesson (first = do first). Stand-down if this file landed
  first from another row. Cite row ids + note timestamps; state freeze times;
  never invent numbers (read the LANDED sha from git lineage, the notes being
  hub-resident). One new file.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git28-wave35-lastflip-1212.md`, commit `b0fa3ec22148`,
  2026-12-12) is the audited row's deliverable, and that same seat's
  predecessor method (squash-equivalence test, bounded READY->LANDED,
  own-row vs subject-row guard) is in it at lines 13-80 and 129-189. The
  coded gate is `superleader/land_gate.py:110-159` (newest READY +
  SEEN-before + no FIX after + sha prefix) plus
  `superleader/ready_note.py:107-130` (branch/sha filled only for
  READY/LANDED). This study adds only this wave's own measurement: the full
  25-commit segment ending at this wave's last allocated commit replayed
  live, all 23 allocated commit->done lags recomputed, and git28's
  mid-segment position (11 of 25, not a tail slot this wave) with its exact
  383 s lag tie against the preceding commit. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acd` (committer 2026-12-12T01:53:20-05:00 =
  2026-12-12T06:53:20Z), live reads 2026-12-12T06:56:16Z-06:56:49Z. Target
  file absent before this write (no stand-down; `studies/` holds 390 tracked
  files, none with this slug, no `wave37` file exists). Landed commit
  `b0fa3ec22148eeeb268ba9a1f69d2744ab8f1a49` (author = committer
  2026-12-12T01:12:45-05:00 = 2026-12-12T06:12:45Z), single parent
  `ef4e6254a438`, adds only `studies/git28-wave35-lastflip-1212.md`
  (+433/-0), ancestor of HEAD (36 commits ahead), blob `b5741af31798`
  identical at the sha and at HEAD (diff empty), sole commit in all refs
  touching that file. The 25 commits from the first allocated commit
  (`efb463ecee18`, git2) to the last allocated commit (`1bea9e646745`,
  git40) form one single-parent chain 2026-12-12T06:09:55Z-06:15:43Z
  (measured this run). Brief-stated (tier B): allocated LANDED notes
  2026-12-12T06:18:08Z-2026-12-12T06:20:17Z, audited row LANDED at
  2026-12-12T06:19:08Z, leader probe 2026-12-12T06:23:03Z OPEN=0.
  No board DB in clone (`.gitignore` excludes `.superleader/`), so
  claim, SEEN, READY-note and FIX-author seconds for the audited row
  are absent (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent before first edit);
  (2) replay the landed commit (parent, stat, blob equality,
  ancestry, sole-commit-for-file) and walk the 25-commit segment ending
  at the last allocated commit; (3) recompute all 23 allocated
  commit->done lags from the brief LANDED seconds and test order
  preservation; (4) tabulate the audited row's own chain with a tier per
  step, keeping the subject row's chain (the previous wave's last flip)
  in its own column; (5) bound READY->LANDED both ways the clocks allow;
  (6) ranked conclusion, first = do first; (7) checker sub-agent re-runs
  brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave37-landing-1212.md`
  >= 5) passes with the measured count carried on the row READY note;
  evidence table carries audited row id + timestamps + LANDED sha
  with tiers and freeze times; >=5 dated in-threshold sources; ranked
  conclusion, first = do first; freshness exit 0; `git status` shows
  only this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is left unstaged and
  excluded from the commit); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git28-wave37-landing-1212.md` did not exist
before this round (verified before the first edit, `ls` no such
file), so Done-when 0 is not triggered.

## Question

On 2026-12-12 the burst lander flipped an allocated 23-row cohort
inside a 25-commit segment: brief done-times
2026-12-12T06:18:08Z-2026-12-12T06:20:17Z (129 s derived); leader probe
at 2026-12-12T06:23:03Z found OPEN=0 on each of the twenty-three
allocated seats. This seat's landed row is `t_26121205493256da33` at
2026-12-12T06:19:08Z - neither first nor last this wave - and,
separately, this seat still holds a HELP-blocked row (a different row;
brief fill23b freeze: HELP-blocked 7 still blocked incl. git28 where
applicable, blocked rows separate). Did the landed sha really carry
this row's tested work onto main (verified, not assumed), what latency
and ordering does the flip show, first-try or FIX-rounds, any
brief-404/mirror lag, and what does the mid-segment position prove -
without borrowing the chain of the subject row that the landed
artefact itself audits (that subject was last flip of the *previous*
wave, at 2026-12-12T05:44:26Z)?

Freeze times, stated once: audited row filed 2026-12-12T05:49:32Z
(row-id decode, tier D); landed-commit segment
2026-12-12T06:09:55Z-06:15:43Z (tier M, this run); LANDED-note cohort
2026-12-12T06:18:08Z-2026-12-12T06:20:17Z (tier B, brief); leader probe
2026-12-12T06:23:03Z (tier B); this row filed 2026-12-12T06:23:39Z
(row-id decode, tier D, 36 s after the probe); this replay at HEAD
`406e28280acd` on 2026-12-12, after the probe. Other-rows context at
the brief freeze (tier B, decays immediately): ~26 claimed git rows
remained post-wave (READY-no-verdict pre-wave snapshot) and 7
HELP-blocked rows stayed blocked; cited as state at the freeze only,
never as current state. HEAD also carries commits stamped after the
probe (from 2026-12-12T06:24:38Z); they are outside the allocated
segment below and are not counted in it.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note cohort window, this
  row's LANDED second (2026-12-12T06:19:08Z), the 06:23:03Z probe, and
  the ~26 READY-no-verdict / 7 HELP-blocked other-rows counts. The
  board is not in this clone, so no claim/SEEN/READY note time for the
  audited row can be read or recomputed here.
- **Git-measured (tier M, this run):** the 25-commit single-parent
  segment and its clocks, the landed sha's parent/diff/blob, ancestry,
  and the sole-commit-for-file fact.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (house decode, cf. `studies/git28-wave35-lastflip-1212.md:170-178`,
  2026-12-12).
- **Trap named once:** the audited row's artefact audits a *different*
  row (`t_261212043055e00a7c`, done 2026-12-12T05:44:26Z, last flip of
  the previous wave, `studies/git28-wave35-lastflip-1212.md:3-6`,
  2026-12-12). That subject's chain belongs to the subject, never to
  the audited row. Any chain that lands the audited row at
  2026-12-12T05:44:26Z, or at position 25 of anything, is borrowing
  another row's landing: this wave the audited row is position 11 of
  25 by parentage (E6).

## Squash-equivalence verdict (verified, not assumed)

Brief instruction in the allocation line: the landed row is supplied
with its done instant (06:19:08Z), not a sha string; the sha below is
self-derived from the lineage by the row-id join key (row id in the
subject), which is the surviving key after a squash
(`studies/evidence-sha-discipline-1210.md:107-117`, 2026-12-11:
linear single-parent lineage, READY SHA != LANDED SHA always).
Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' b0fa3ec2` -> full sha
  `b0fa3ec22148eeeb268ba9a1f69d2744ab8f1a49`, single parent
  `ef4e6254a438a81c29ca4649615968297bae33e7`,
  author = committer 2026-12-12T01:12:45-05:00
  (= 2026-12-12T06:12:45Z), subject "SL-GOAL study
  git28-wave35-lastflip-1212 [fill23] (burst agent git28, row
  t_26121205493256da33)".
- `git show --stat b0fa3ec2` -> 1 file,
  `studies/git28-wave35-lastflip-1212.md` +433/-0, nothing else;
  sole commit in all refs touching that file (`git log --all --`
  that path -> only `b0fa3ec2`).
- `git merge-base --is-ancestor b0fa3ec2 HEAD` -> yes (rc 0);
  `git rev-list --count b0fa3ec2..HEAD` -> 36.
- Blob identity: `git rev-parse
  b0fa3ec2:studies/git28-wave35-lastflip-1212.md` and
  `HEAD:studies/git28-wave35-lastflip-1212.md` both
  `b5741af31798fdaa7905b3f4cdb618d547d6f925`.
- Limit, stated: the landed row's branch ref is absent in this clone
  (no `burst/t_26121205493256da33` local or remote ref, 2026-12-12
  read), so a branch-tip-vs-squash tree-diff cannot be run here;
  what is proven is subject + single-parent + ancestry + blob
  identity on main.

## Evidence table

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_26121205493256da33`) | 2026-12-12T05:49:32Z | D | Issue-time bound for every later leg | Claim instant - filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`studies/git28-wave35-lastflip-1212.md:13-80`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_26121205493256da33` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `b0fa3ec22148`, parent `ef4e6254a438`, 1 file `studies/git28-wave35-lastflip-1212.md` +433/-0, subject names git28 + t_26121205493256da33; blob `b5741af31798` equals worktree file; sole commit for that file in all refs; ancestor of HEAD (36 ahead); segment position 11 of 25, 10th allocated | committer = author 2026-12-12T06:12:45Z (from 2026-12-12T01:12:45-05:00) | M (`git show`/rev-parse this run) | The READY'd work landed as exactly its allocated file, mid-segment | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip, 10th of 23 allocated in commit order | 2026-12-12T06:19:08Z; commit->LANDED proxy 383 s (derived M+B) | B | Seat drained at this second, mid-cohort | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git28 | 2026-12-12T06:23:03Z; 235 s after E7, 166 s after the cohort's last allocated flip (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T06:23:03Z |
| E9 | This fill23b row filed (`t_2612120623391403c7`) | 2026-12-12T06:23:39Z, 36 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |
| E10 | git28 blocked sibling (HELP-blocked 7 at fill23b freeze; a DIFFERENT row) | held since at least the 2026-12-11T04:12:41Z freeze; still blocked at the 2026-12-12T06:23:03Z probe (94222 s = 26h10m22s derived) | carrier M / probe B | Two-row shape persists for a fifth measured wave: landed row flips, blocked sibling stays blocked, seat refills in parallel (E9); its row id, HELP round and ground text are not in this clone and are not guessed | Its gate class or release path - that is rule 4 below, read from its own newest notes |

Missing by name (NIC, never interpolated): claim note, SEEN note,
READY note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED (E1->E7, derived
below) cannot be split into build, check and land-wait sub-legs.
`ready_note.parse` (`superleader/ready_note.py:107-130`, 2026-12-12
read) fills branch/sha only for READY/LANDED notes; `land_gate.decide`
(`superleader/land_gate.py:110-159`, 2026-12-12 read) requires newest
READY + SEEN-before + no FIX after + sha prefix - the gate the landed
precondition satisfies, with the notes themselves hub-resident.

### The full segment chain (git-measured, this run)

Walking parents back from the last allocated commit `1bea9e646745`
(git40) gives exactly 25 commits, one single-parent chain,
2026-12-12T06:09:55Z-2026-12-12T06:15:43Z (span 348 s derived),
author clock = committer clock on all 25 (verified this run, 25/25),
inter-commit gaps 5-37 s. The commit before the segment is
`2a2d6991d561` at 2026-12-12T05:54:36Z (git9 wave33 study) - a 919 s
quiet gap before the segment starts. Position 1 is git2's
`efb463ecee18` at 2026-12-12T06:09:55Z - the brief's FIRST flip (done
2026-12-12T06:18:08Z); position 25 is git40's `1bea9e646745` at
2026-12-12T06:15:43Z - the brief's last allocated flip (done
2026-12-12T06:20:17Z). The audited row sits at position 11 of 25 by
parentage (10th allocated; position 5 is git3 and position 23 is git6,
the two segment commits not allocated to fill23b rows - their
individual done-times are not in the brief, not asserted, and they
sit inside the 129 s window by segment position). Mid-segment is a
graph fact, not a timestamp guess: in the previous wave this seat's
landed commit was position 25 of 25
(`studies/git28-wave35-lastflip-1212.md:199-210`, 2026-12-12); this
wave the tail slot goes to git40 and git28 sits between git26
(position 10) and git13 (position 12).

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T05:49:32Z) -> landed commit (M, 06:12:45Z) | 1393 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 06:19:08Z) | 1776 s (29.6 min) | issue-to-land, includes the landing pass |
| git2 commit (M, 06:09:55Z) -> its LANDED note (B, 06:18:08Z) | 493 s | first allocated proxy (segment position 1) |
| git28 commit (M, 06:12:45Z) -> LANDED note (B, 06:19:08Z) | 383 s | mid-segment proxy (position 11, tied with git26) |
| git40 commit (M, 06:15:43Z) -> its LANDED note (B, 06:20:17Z) | 274 s | last allocated proxy (segment position 25) |

All 23 allocated lags, recomputed 2026-12-12 in commit order:
493, 478, 461, 439, 398, 395, 394, 392, 383, 383, 378, 368, 363, 360,
358, 357, 353, 348, 329, 296, 294, 280, 274 s. Done-time order ==
commit order for the 23 allocated rows (23/23, monotonic, non-increasing
lags); allocated done gaps 2-17 s against allocated commit gaps 5-58
s (the 58 s is git5->git7 across the non-allocated git3 commit at
position 5). The lag compresses 493 s -> 274 s along the segment with
exactly one tie: git26 (06:12:39Z -> 06:19:02Z) and git28
(06:12:45Z -> 06:19:08Z) both read 383 s, because their commit gap
(6 s) equals their done gap (6 s) exactly - the proxy preserves the
gap, it does not measure a per-row wait. Segment commits span 348 s,
allocated done-notes 129 s; the 219 s difference is the total lag
compression (493-274, derived identity, not a second measurement).
The compression direction matches the previous wave's tail
(245->188 s, `studies/git28-wave35-lastflip-1212.md:221-230`,
2026-12-12) and opposes the wave32 predecessor's expanding tail
(149->161 s, same lines). Neither shape is a per-row signal.

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as both predecessor waves on this seat found
(`studies/git28-wave35-lastflip-1212.md:232-244`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 383 s; if the sequential
author=committer clocks are the lander's own chain stamps, READY
precedes the cherry-pick that created `b0fa3ec22148`, so
READY->LANDED >= 383 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 383 s" for this row would be inventing
the READY time. The stamp that would split them - per-row
`enqueued_at` - has no hit in `superleader/` or `tools/` (grep this
run, 2026-12-12), so the durable per-row clock record remains unbuilt
on a fifth measured wave.

### First-try status and mirror lag

For the **audited row itself**: the brief allocation names no FIX
for `t_26121205493256da33`; the row id occurs in tree (before this
write) only in its own landed file (5 hits, all in
`studies/git28-wave35-lastflip-1212.md`, grep this run 2026-12-12);
the landed commit subject is preserved unchanged (row-id key
intact, E6); the landed artefact carries its own STUDY note and
CHECK section with no own-FIX residue (its only FIX-shaped content
is about its subject row, the trap above). So: **first-try landing
on clone evidence**, with the per-note chain (any SEEN/FIX notes
before READY) unresolved in clone - a hub FIX-then-reREADY cycle
would be invisible here and is not claimed either way. Kit rule K05
(a FIX after READY voids landability until a new READY answers it)
has no evidenced FIX to answer for this row.

On mirror lag: this fill23b brief was readable at claim, so no
BRIEF-MIRROR wait applied here; the brief's fill16b/fill5b
claimed-stuck BURST brief-404 population (mirror lag, tier B) is a
different cohort, and no mirror-lag evidence for the audited row's
own brief is in this clone either way (five fill16b rows in this very
segment - git14, git16, git33, git36, git37 - did land, at positions
7, 15, 16, 17, 19, which bounds that cohort note to its own rows, not
to this seat). Brief-404 for this row: not claimed, not excluded
beyond clone evidence.

## Findings

1. **Mid-segment means mid-segment, on the graph.** Position 11 of
   25 by parentage (M), 10th allocated flip at brief LANDED second
   2026-12-12T06:19:08Z (B). Graph position needs no clock
   interpretation, and it inverts this seat's previous wave, where
   the same seat's landed commit was the tail (position 25 of 25,
   `studies/git28-wave35-lastflip-1212.md:199-210`, 2026-12-12).
   Segment position is lander batch order, not a seat property.
2. **The LANDED claim verifies without trusting the note.**
   Single parent, row id in subject, ancestor of HEAD, blob-identical
   to HEAD (`b5741af31798`, diff empty), sole commit for the file.
   That is the squash-equivalence test, and it passes by content.
3. **The flip is one batch pass; its lag compresses 493->274 s
   with one exact tie.** Segment commits span 348 s, allocated
   done-notes 129 s, order preserved 23/23, done gaps 2-17 s against
   commit gaps 5-37 s (segment) / 5-58 s (allocated). A "landing
   latency" measured from these done-times measures the lander's
   sequential flip cadence plus that compression, not per-row
   readiness. The git28 tie is the cleanest proof available: a 6 s
   commit gap reproduced as a 6 s done gap leaves the proxy
   unchanged at 383 s for two different rows - per-row waits would
   not conspire to the second. No constant-skew correction survives
   (H08: no metric + baseline, no tuning).
4. **READY->LANDED is a bound with an undecidable sign, again.**
   383 s is an upper bound under preserved clocks and a lower bound
   under lander-stamped clocks. The stamp both predecessor waves
   ranked first is still absent: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep this run, 2026-12-12), so the
   durable per-row clock record remains unbuilt on a fifth measured
   wave (wave27, wave28, wave32, wave35, this wave).
5. **Author = committer on all 25 segment commits at 5-37 s gaps.**
   Twenty-five seats do not commit in that cadence; these clocks are
   one sequential process's stamps (preserved-original, lander-set,
   or driver-built indistinguishable from the clone). Quoting them
   as agent READY times repeats the artefact error.
6. **Own-row vs subject-row is the live trap on this seat, again -
   and this wave it inverts.** The artefact's headline is a last
   flip (`studies/git28-wave35-lastflip-1212.md:1`, subject row
   `t_261212043055e00a7c`, done 2026-12-12T05:44:26Z); the audited
   row's own chain is E1-E9 above, first-try at artefact + brief
   level, landing mid-segment at 2026-12-12T06:19:08Z. A reader who
   merges the two chains invents a tail landing this row never had
   and a 05:44:26Z landing this wave never contained.
7. **Two rows, two verdicts, one seat - fifth confirmation.**
   The landed row (E6/E7) and the blocked sibling (E10) diverged at
   the 2026-12-11T04:12:41Z freeze and are still divergent at the
   2026-12-12T06:23:03Z probe (94222 s derived, 2048 s after the
   previous wave's probe reading of 92174 s), while the seat took
   this fill23b row 36 s after the probe (E9). Per-row routing, not
   seat-level verdicts, is the only reading that fits.
8. **Honest negatives:** (a) no claim/SEEN/READY note time for the
   audited row is claimed - absent from clone; (b) branch-tip
   (pre-land) sha identity is unverified - patch equivalence (sole
   commit, single-file diff, blob equality) is what is proved;
   (c) the two non-allocated segment rows (git3 pos 5, git6 pos 23)
   have no done-times in the brief; their flips inside the 129 s
   window are inferred from segment position, not asserted as
   individual instants; (d) commits stamped after the probe in HEAD
   (from 2026-12-12T06:24:38Z) belong to no allocated row here and
   prove nothing about this cohort beyond the brief's own "wave may
   have continued" (tier B).

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** - READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position - in the landing pass, with a test asserting the fields
   are emitted per row (red first, then green). Five measured waves
   now show the same undecidable bound, and this wave adds the exact
   383 s tie (Finding 3) proving the proxy is gap arithmetic, not a
   wait; only a per-row stamp with both clocks on one line splits
   batch delay from skew from lander-stamped clocks (Findings 3-5).
2. **Verify any LANDED sha by content before citing it:** subject
   row key + single parent + ancestry + blob/diff equality + sole
   commit for the file (E6). READY SHA != LANDED SHA always on this
   lineage (`studies/evidence-sha-discipline-1210.md:107-117`,
   2026-12-11); a LANDED sha proves content on main, not the sha
   that was tested.
3. **Quote READY->LANDED as a bound with its condition named**
   (<= 383 s preserved-clock reading, >= 383 s lander-stamped
   reading), never as the proxy; and quote commit->done lag
   compression (493->274 s) as batch cadence, never as per-row
   readiness. Issue-to-land 1776 s is turn time, not lander wait.
4. **Classify the blocked sibling by its own newest notes first**
   (`superleader/land_gate.py:110-159`: newest READY + SEEN-before +
   no FIX after + sha prefix), then choose its mechanism; never
   inherit evidence from the landed sibling's flip (E10). Refill
   the seat in parallel regardless - blocked never counts as OPEN
   (E9: refill filed 36 s after the probe).
5. **Pair audited-row chains by row id, and keep subject chains in
   their own column** (Finding 6); grade each leg M/B/D/NIC as in
   E1-E10. Treat segment position as batching evidence only:
   position 11/25 proves nothing about queue fairness while ~26
   READYs awaited verdicts at the same freeze (brief, tier B,
   2026-12-12).

First executable step (this cycle, no behaviour change): add the
Finding-1 clock line in the landing snapshot loop with its red-first
test; it makes the next wave's order and latency decidable from
records alone and settles Finding 5.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12, record:
HELP round + ground quote, gate class, any DECIDED/repair timestamp,
release timestamp. Rules 4/7 predict a row-local event (DECIDED on a
landable READY, a new READY answering a FIX, or a `brief_rel` change)
strictly before release, with no evidence inherited from the fill23
row's 2026-12-12T06:19:08Z landing. A release with none of those
events, or a seat refill delayed until the blocked row releases,
refutes it. (Same prediction as the wave32 and wave35 predecessors;
still open at the fill23b freeze, E10 - and the refill happened in
parallel again, E9.)

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | method: this row's fill23b brief (cycle149) - audited row `t_26121205493256da33` done 2026-12-12T06:19:08Z, cohort window 06:18:08Z-06:20:17Z, probe 06:23:03Z OPEN=0 on 23 seats, ~26 READY-no-verdict / 7 HELP-blocked incl. git28 separate blocked row | 2026-12-12 | brief for row `t_2612120623391403c7` | Method, within 2y |
| 2 | tool: cohort segment + blob identity measured live (25 commits 06:09:55Z-06:15:43Z, blob `b5741af31798`, 23 lags/order recomputed, author=committer 25/25) | 2026-12-12 | this worktree HEAD `406e28280acd`, `git log/show/rev-parse` read 2026-12-12T06:56:16Z-06:56:49Z | Tool, within 60d |
| 3 | tool: audited row's landed artefact - its own STUDY note, CHECK section, and subject-row chain (the trap boundary, previous wave's last flip) | 2026-12-12 | `studies/git28-wave35-lastflip-1212.md:1-6,13-80,199-210,431-433` (landed by E6 commit `b0fa3ec22148`) | Tool, within 60d |
| 4 | tool: same-seat predecessor last-flip method - bounded READY->LANDED, compression tail, own-vs-subject guard | 2026-12-12 | `studies/git28-wave35-lastflip-1212.md:221-267` | Tool, within 60d |
| 5 | tool: wave32 predecessor segment (lag expansion 149->161 s, tail-slot shape) | 2026-12-12 | `studies/git28-wave35-lastflip-1212.md:228-230` citing `studies/git28-wave32-landing-1212.md:125-132` | Tool, within 60d |
| 6 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 7 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 8 | tool: blocked-sibling carrier - git28 blocked at the 2026-12-11T04:12:41Z freeze while peers landed; per-row release path | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 9 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-10 (code read 2026-12-12) | `tools/study_freshness_check.py:5-8,30` | Tool, within 60d |

In-threshold dated sources: 9 (rows 1-9), all dated 2026-12-09 or
later. Row 1 is brief-supplied hub evidence (method class), labelled
wherever used; rows 2-9 are in-tree and were read 2026-12-11/2026-12-12.

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_26121205493256da33` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file, 5 hits,
  before this write). E2/E3/E5 state exactly what that absence does
  and does not allow; no READY->LANDED number is claimed.
- All done-note instants (06:18:08Z-06:20:17Z, probe 06:23:03Z) are
  brief-supplied. If they shifted, the derived lags (383 s, 493 s,
  274 s, 235 s, 94222 s) shift with them; the commit-order finding
  (E6, segment chain) and the equivalence verdict stand on in-tree
  git data.
- The branch ref for the landed row is absent locally (2026-12-12),
  so branch-tip tree-diff equivalence is not claimed; equivalence
  is content-on-main only (subject + ancestry + blob), stated in E6.
- The blocked sibling's row id, HELP ground text, and round are not
  in this clone; gate class is left to rule 4, not guessed.
- The two non-allocated segment rows (git3 pos 5, git6 pos 23) have
  no done-times in the brief; their flips inside the 129 s window
  are inferred from segment position and the 25-commit segment, and
  are not asserted as individual instants.
- Commits stamped after the probe (from 2026-12-12T06:24:38Z) are in
  HEAD but outside every allocated row of this study; the brief's
  "wave may have continued" (tier B) is recorded, not measured here.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave37-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave37-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave37-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_2612120623391403c7)

READY burst/t_2612120623391403c7 - `studies/git28-wave37-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
