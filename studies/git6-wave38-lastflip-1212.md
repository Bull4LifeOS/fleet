# git6 wave38 last flip 2026-12-12: chain position 21 of 21, lag compresses 284->182 s, READY line present but READY instant still absent

Slug: `git6-wave38-lastflip-1212` · Date: 2026-12-12 · Seat: git6 ·
This row: t_26121206475449e6b4 · Audited row: t_2612120549078f2d47
(`git6-wave35-landing-1212` [fill23], LANDED 2026-12-12T06:30:23Z per
brief, last flip of the brief's 21-row wave)

FILES: studies/git6-wave38-lastflip-1212.md (new, this study only)

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit
in this worktree. It is not row work and is not committed by this row.
Only this file is staged.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat
  git6, zeroed by the 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z landing
  wave (21 rows landed by burst_lander, leader probe
  2026-12-12T06:47:42Z OPEN=0 on each of the twenty-one allocated
  seats): the audited row's own note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404 / mirror lag if any, then >=5
  dated sources + a ranked fleet lesson (first = do first). Stand-down
  if this file landed first from another row. Cite row ids + note
  timestamps; state freeze times; never invent numbers. One new file.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git6-wave35-landing-1212.md`, commit `3ac874c776f5`,
  2026-12-12) is the audited row's deliverable; it already carries
  this seat's two-clock method, a STUDY note, a CHECK record and an
  embedded READY line. The closest last-flip exemplar is
  `studies/git28-wave35-lastflip-1212.md` (2026-12-12): bounded
  READY->LANDED, own-row vs subject-row guard, per-row stamp ranked
  first. The coded gate is `superleader/land_gate.py:110-159`
  (newest READY + SEEN-before + no FIX after + sha prefix) plus
  `superleader/ready_note.py:107-130` (branch/sha filled only for
  READY/LANDED). This study adds only this wave's own measurement:
  the full 21-commit segment ending at `3ac874c776f5` replayed live,
  all 21 allocated commit->done lags recomputed, and the predecessor
  refill prediction re-tested. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acd` (committer 2026-12-12T01:53:20-05:00 =
  2026-12-12T06:53:20Z), segment replay read 2026-12-12T06:57:24Z.
  Target file absent before this write (no stand-down; slug absent
  from `studies/` and from `git log --all` for that path). Landed
  commit `3ac874c776f5dd772d270d7bbbe64cb970210e36` (committer =
  author 2026-12-12T01:27:21-05:00 = 2026-12-12T06:27:21Z), single
  parent `e6349b8397b4`, adds only
  `studies/git6-wave35-landing-1212.md` (+266/-0), ancestor of HEAD
  (1 commit ahead; it is HEAD's parent), blob `130f437862ec`
  identical at the sha and at HEAD, sole commit in all refs touching
  that file. The 21 commits ending at that sha form one single-parent
  chain 2026-12-12T06:24:38Z-2026-12-12T06:27:21Z (measured this run).
  Brief-stated (tier B): wave LANDED notes
  2026-12-12T06:29:22Z-2026-12-12T06:30:23Z, this row LANDED last at
  2026-12-12T06:30:23Z, leader probe 2026-12-12T06:47:42Z OPEN=0.
  No board DB in clone (`.gitignore` excludes `.superleader/`), so
  claim, SEEN, READY-note and FIX-author seconds for the audited row
  are absent (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent before first edit);
  (2) replay the landed commit (parent, stat, blob equality,
  ancestry, sole-commit-for-file) and walk the 21-commit chain ending
  at it; (3) recompute all 21 allocated commit->done lags from the
  brief LANDED seconds and test order preservation; (4) tabulate the
  audited row's own chain with a tier per step, keeping the subject
  row's chain (the row the artefact audits) in its own column;
  (5) bound READY->LANDED both ways the clocks allow, now that a
  READY line exists in the artefact; (6) ranked conclusion,
  first = do first; (7) checker sub-agent re-runs brief CHECK,
  freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave38-lastflip-1212.md`
  >= 5, red exit 2 before this file existed, measured
  2026-12-12T06:58:02Z) passes with the measured count carried on the
  row READY note; evidence table carries audited row id + timestamps
  + LANDED sha with tiers and freeze times; >=5 dated in-threshold
  sources; ranked conclusion, first = do first; freshness exit 0;
  `git status` shows only this studies file added by this row (the
  pre-existing harness `opencode.json` edit predates this row, is
  left unstaged and excluded from the commit); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git6-wave38-lastflip-1212.md` did not exist
before this round (verified before the first edit, `ls` no such
file and `git log --all` for the path empty), so Done-when 0 is not
triggered.

## Question

On 2026-12-12 the burst lander flipped a 21-row cohort: brief
done-times 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z (61 s derived);
leader probe at 2026-12-12T06:47:42Z found OPEN=0 on each of the
twenty-one allocated seats. This seat's landed row is
`t_2612120549078f2d47` at 2026-12-12T06:30:23Z - the LAST flip of the
wave. This fill21c brief names HELP-blocked companions for the git21,
git29 and git41 seats only; it names no git6 blocked row. Did the
landed sha really carry this row's tested work onto main (verified,
not assumed), what latency and ordering does the flip show, first-try
or FIX-rounds, any brief-404/mirror lag, and what does the tail
position prove - without borrowing the chain of the subject row that
the landed artefact itself audits?

Freeze times, stated once: audited row filed 2026-12-12T05:49:07Z
(row-id decode, tier D); builder's own measurement freeze inside the
artefact 2026-12-12T06:05:39Z at HEAD `2a2d6991` (tier G-text,
`studies/git6-wave35-landing-1212.md:5`); landed-commit chain
2026-12-12T06:24:38Z-2026-12-12T06:27:21Z (tier G, this run);
LANDED-note wave 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z (tier B,
brief); leader probe 2026-12-12T06:47:42Z (tier B); this row filed
2026-12-12T06:47:54Z (row-id decode, tier D, 12 s after the probe);
this replay at HEAD `406e28280acd` on 2026-12-12T06:57:24Z.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, this
  row's LANDED second (2026-12-12T06:30:23Z, "LAST flip counted"),
  the 06:47:42Z probe, and the HELP-blocked companion naming. The
  board is not in this clone, so no claim/SEEN/READY note time for
  the audited row can be read or recomputed here.
- **Git-measured (tier G, this run):** the 21-commit single-parent
  chain and its clocks, the landed sha's parent/diff/blob, ancestry,
  author=committer stamps, and the sole-commit-for-file fact.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (house decode, cf. `studies/git6-wave35-landing-1212.md:87-90`,
  2026-12-12). No finding rests on a D clock alone.
- **Trap named once:** the audited row's artefact audits a *different*
  row (`t_261212045305afbb35`, SL-X CHECK on
  `skills/superleader/references/delegation-briefs.md`, done
  2026-12-12T05:44:12Z, squash `4f75c7b0` at 2026-12-12T05:40:41Z,
  `studies/git6-wave35-landing-1212.md:4,73-75,106`, 2026-12-12).
  That subject's chain belongs to the subject, never to the audited
  row. Any chain that starts the audited row at
  2026-12-12T05:40:41Z or 2026-12-12T05:44:12Z is borrowing another
  row's landing.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction in the allocation line: the landed row is supplied
with its done instant (06:30:23Z), not a sha string; the sha below is
self-derived from the lineage by the row-id join key (row id in the
subject), which is the surviving key after a squash
(`studies/evidence-sha-discipline-1210.md:107-117`, 2026-12-11:
linear single-parent lineage, READY SHA != LANDED SHA always).
Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' 3ac874c7` -> full sha
  `3ac874c776f5dd772d270d7bbbe64cb970210e36`, single parent
  `e6349b8397b415003548adf977c7836c15a8af7e` (git3),
  author = committer 2026-12-12T01:27:21-05:00
  (= 2026-12-12T06:27:21Z), subject "SL-GOAL study
  git6-wave35-landing-1212 [fill23] (burst agent git6, row
  t_2612120549078f2d47)".
- `git show --stat 3ac874c7` -> 1 file,
  `studies/git6-wave35-landing-1212.md` +266/-0, nothing else;
  sole commit in all refs touching that file (`git log --all --`
  that path -> only `3ac874c7`).
- `git merge-base --is-ancestor 3ac874c7 HEAD` -> yes;
  `git rev-list --count 3ac874c7..HEAD` -> 1 (it is HEAD's parent).
- Blob identity: `git rev-parse
  3ac874c7:studies/git6-wave35-landing-1212.md` and
  `HEAD:studies/git6-wave35-landing-1212.md` both
  `130f437862ec4beb22e38bef7563b58f61e136d0`.
- Limit, stated: the landed row's branch ref is absent in this clone
  (no `burst/t_2612120549078f2d47` ref, `git show-ref --verify`
  exit 1 this run), and the READY-named sha `4b86ddf6...` in the
  artefact (E5) is not an object in this clone (`git cat-file -t`
  fails this run), so a branch-tip-vs-squash tree-diff cannot be run
  here; what is proven is subject + single parent + ancestry + blob
  identity on main.

## Evidence table

Tiers: G = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_2612120549078f2d47`) | 2026-12-12T05:49:07Z | D | Issue-time bound for every later leg | Claim instant - filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second |
| E4 | STUDY note (FIRST-GO) + builder measurement freeze | embedded in landed artefact, measured 2026-12-12T06:05:39Z at HEAD `2a2d6991` (committer 2026-12-12T05:54:36Z) | G-text (`studies/git6-wave35-landing-1212.md:5,14-59`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record; the seat could read its brief and measure at 06:05:39Z | Its write second, or any mirror-release second |
| E5 | READY line in artefact: `READY burst/t_2612120549078f2d47 4b86ddf6f8876907f8a5acab0eedd8953864a66d`, no at/by | branch + first-commit sha readable in landed text (`studies/git6-wave35-landing-1212.md:262-266`, 2026-12-12); branch ref and sha object absent in clone (this run) | G-text / NIC | A READY existed in the landed tree naming branch + a sha; one notch more recoverable than predecessor waves | READY second, author, or branch-tip identity at landing |
| E6 | Landed commit `3ac874c776f5`, parent `e6349b8397b4` (git3), 1 file `studies/git6-wave35-landing-1212.md` +266/-0, subject names git6 + t_2612120549078f2d47; blob `130f437862ec` equals HEAD; sole commit for that file in all refs; ancestor of HEAD (1 ahead) | committer = author 2026-12-12T06:27:21Z (from 2026-12-12T01:27:21-05:00) | G (`git show`/rev-parse this run) | The READY'd work landed as exactly its allocated file at chain position 21 of 21 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip, last of the 21-wave | 2026-12-12T06:30:23Z; commit->LANDED proxy 182 s (derived G+B) | B | Wave tail position; seat drained at this second | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git6 | 2026-12-12T06:47:42Z; 1039 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T06:47:42Z |
| E9 | This fill21c row filed (`t_26121206475449e6b4`) | 2026-12-12T06:47:54Z, 12 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |
| E10 | git6 blocked companion | none named for git6 in this brief (HELP-blocked 7 named with git21/git29/git41 seats where applicable) | B (absence in brief) | No git6 blocked row is asserted here; the audited row landed (E6/E7) | That no git6 blocked row exists board-wide - unnamed is not non-existent |

Missing by name (NIC, never interpolated): claim note, SEEN note,
READY note instant (second, author), and any FIX note for the audited
row. Without the READY second, filed->LANDED (E1->E7, derived below)
cannot be split into build, check and land-wait sub-legs.
`ready_note.parse` (`superleader/ready_note.py:107-130`) fills
branch/sha only for READY/LANDED notes; `land_gate.decide`
(`superleader/land_gate.py:110-159`) requires newest READY +
SEEN-before + no FIX after + sha prefix - the gate the landed
precondition satisfies, with the notes themselves hub-resident.

## The git6 rows that must not be merged

One seat, one day, at least four distinct rows kept apart by id:

| Row id | What it is | Clock evidence |
|---|---|---|
| `t_261212045305afbb35` | **Subject** of the artefact: SL-X CHECK on `delegation-briefs.md`; squash `4f75c7b0` 2026-12-12T05:40:41Z (G), done 05:44:12Z (B) - audited by the artefact, not by this study | G + B |
| `t_2612120549078f2d47` | **Audited row here**: fill23 wave35 study (the artefact); squash `3ac874c7` 2026-12-12T06:27:21Z (G), done 06:30:23Z (B) | G + B |
| `t_26121206475449e6b4` | **This row**: fill21c wave38 study (this file); id reads 2026-12-12T06:47:54Z (D) | D |
| (id not in this clone) | HELP-blocked companions named in this brief for git21/git29/git41 are other seats' rows; no git6 blocked row is named (E10) | B |

## The full wave chain (git-measured, this run)

Walking parents back from `3ac874c776f5` gives exactly the 21
allocated commits, one single-parent chain,
2026-12-12T06:24:38Z-2026-12-12T06:27:21Z (span 163 s derived),
author clock = committer clock on all 21 (verified this run, 21/21),
inter-commit gaps 4-15 s. The commit before the segment is
`1bea9e646745` at 2026-12-12T06:15:43Z ("SL-GOAL study
git40-wave35-landing-1212 [fill23]", row `t_261212054945386477`) - a
535 s quiet gap before the segment starts; git40 has no allocation
line in this brief, so its done instant is not asserted here.
`3ac874c776f5` is position 21 of 21 by ancestry - the last commit of
the chain - matching the brief's "LAST flip counted" at tier B
independently of any clock reading: last by parentage is a graph
fact, not a timestamp guess. Position 20 is git3's `e6349b8397b4` at
2026-12-12T06:27:09Z (subject row `t_261212054905446b27`), position 1
is git24's `8a57cfb35e2f` at 2026-12-12T06:24:38Z - the brief's FIRST
flip (done 2026-12-12T06:29:22Z). Composition: 10 fill23 wave35 rows
(git24, git18, git21, git27, git35, git31, git29, git30, git3, git6)
and 11 fill16b wave34 rows (git38, git47, git41, git48, git49, git43,
git45, git44, git46, git50, git42) by subject prefix (tier G).
Unlike the wave35 segment (25 commits, 23 allocated), every segment
commit here is allocated in this brief - no unallocated flips need
inferring inside the window.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T05:49:07Z) -> landed commit (G, 06:27:21Z) | 2294 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 06:30:23Z) | 2476 s (41.3 min) | issue-to-land, includes the landing pass |
| git24 commit (G, 06:24:38Z) -> its LANDED note (B, 06:29:22Z) | 284 s | first allocated proxy (position 1) |
| git6 commit (G, 06:27:21Z) -> LANDED note (B, 06:30:23Z) | 182 s | tail proxy (position 21) |

All 21 allocated lags, recomputed 2026-12-12 in commit order:
284, 282, 277, 270, 262, 260, 250, 246, 239, 236, 235, 231, 228, 228,
223, 220, 218, 216, 204, 191, 182 s (min 182 git6, median 235, mean
237.2, max 284 git24). Done-time order == commit order for the 21
allocated rows (21/21, monotonic); allocated done gaps 2-5 s against
commit gaps 4-15 s. The lag compresses 284 s -> 182 s along the
segment, non-increasing throughout with one tie (228 s, git49 ->
git43): the done flips run slightly faster than the commits were
stamped. The compression direction matches the wave35 predecessor
(245 s -> 188 s, `studies/git28-wave35-lastflip-1212.md:221-230`,
2026-12-12) at larger magnitude (102 s here vs 57 s there, derived).
Neither tail shape is a per-row signal.

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as both predecessor last-flip waves found
(`studies/git28-wave35-lastflip-1212.md:232-244`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 182 s; if the sequential
author = committer clocks are the lander's own chain stamps, READY
precedes the cherry-pick that created `3ac874c776f5`, so
READY->LANDED >= 182 s. The embedded READY line (E5) narrows neither
reading: it carries branch + sha but no instant. Git alone cannot
split the readings. Any study quoting "READY->LANDED = 182 s" for
this row would be inventing the READY time. The stamp that would
split them - per-row `enqueued_at` - has no hit in `superleader/` or
`tools/` (grep this run, 2026-12-12), so the durable per-row clock
record remains unbuilt on a fifth measured wave.

### First-try status and mirror lag

For the **audited row itself**: the brief allocation names no FIX
for `t_2612120549078f2d47`; `git log --all --grep` for the row id
returns exactly one commit (`3ac874c776f5`); the row id occurs in
tree only in its own landed artefact (5 hits, all in
`studies/git6-wave35-landing-1212.md`, grep this run 2026-12-12);
the artefact's FIX mentions concern its subject row or generic
method (lines 19, 55, 110, 148, 150, 238 of the artefact), with no
own-FIX residue; the landed commit subject is preserved unchanged
(row-id key intact, E6). So: **first-try landing on clone evidence**,
with the per-note chain (any SEEN/FIX notes before READY) unresolved
in clone - a hub FIX-then-reREADY cycle would be invisible here and
is not claimed either way. Kit rule K05 (a FIX after READY voids
landability until a new READY answers it) has no evidenced FIX to
answer for this row.

On mirror lag: this fill21c brief was readable at claim, so no
BRIEF-MIRROR wait applied here; the brief's claimed-pool note
(mirror-lag BURST rows, fill16b/fill5b brief-404s) describes the
current pool, and 11 of the 21 segment commits are fill16b subjects
(tier G above) - but no mirror-lag evidence attaches to the audited
git6 row's own brief, whose builder measured at 2026-12-12T06:05:39Z
(E4). Brief-404 for this row: not claimed, not excluded beyond clone
evidence; any mirror wait would hide unseparated inside the 2294 s
filed->commit span, which is named, not filled.

## Findings

1. **Last means last, on the graph and on the brief clock.**
   Position 21 of 21 by parentage (G) and brief LANDED second
   2026-12-12T06:30:23Z is the wave's last (B). Graph position needs
   no clock interpretation, so the tail claim survives either
   reading of the landed clocks. In the preceding measured segment
   (wave35 commits 2026-12-12T05:39:23Z-05:41:18Z) this seat's landed
   commit sat 19th of 25 in git order (`studies/git6-wave35-landing-1212.md:108`,
   2026-12-12); here it holds the tail. Tail slot is batch order,
   not a seat property.
2. **The LANDED claim verifies without trusting the note.**
   Single parent, row id in subject, ancestor of HEAD (its direct
   parent), blob-identical to HEAD (`130f437862ec`, diff empty),
   sole commit for the file. That is the squash-equivalence test,
   and it passes by content.
3. **The flip is one batch pass; its lag compresses 284->182 s.**
   Segment commits span 163 s, allocated done-notes 61 s, order
   preserved 21/21, done gaps 2-5 s against commit gaps 4-15 s.
   A "landing latency" measured from these done-times measures the
   lander's sequential flip cadence plus that compression, not
   per-row readiness. Git6's cohort-minimum 182 s is a tail artifact
   of the compression, not evidence this seat landed fastest; the
   wave35 tail showed the same shape smaller (245->188 s).
4. **READY->LANDED is a bound with an undecidable sign, again - but
   recoverability moved one notch.** This is the first git6 wave
   whose artefact carries a READY line in the landed tree (E5):
   branch + sha are now readable without the hub. The READY instant
   is still absent (no at/by in the line; sha object and branch ref
   gone from the clone), so the 182 s proxy remains a bound, not a
   point: <= 182 s under preserved clocks, >= 182 s under
   lander-stamped clocks. The per-row stamp both predecessor waves
   ranked first is still absent: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep this run, 2026-12-12).
5. **Author = committer on all 21 chain commits at 4-15 s gaps.**
   Twenty-one seats do not commit in that cadence; these clocks are
   one sequential process's stamps (preserved-original, lander-set,
   or driver-built indistinguishable from the clone). Quoting them
   as agent READY times repeats the artefact error.
6. **Own-row vs subject-row is the live trap on this seat, again.**
   The artefact's headline chain is its subject row's
   (`t_261212045305afbb35`, done 2026-12-12T05:44:12Z, squash
   2026-12-12T05:40:41Z); the audited row's own chain is E1-E9 above,
   first-try at artefact + brief level. A reader who merges the two
   chains invents a 05:40:41Z squash and a 211 s-class lag this row
   never had.
7. **The refill leg is again the largest measured loss - and it
   grew.** Commit->done cost git6 182 s; done->probe cost a further
   1039 s (84.3% of the 1233 s squash->refill-row span E6->E9);
   filing itself took 12 s after the probe stamp (D-vs-B delta,
   labelled) - the same 12 s as the wave35 predecessor. The
   artefact's own falsifiable check (`studies/git6-wave35-landing-1212.md:216-220`,
   2026-12-12: squash->refill still >= 400 s means the trigger did
   not land) **fails again**: 1233 s >= 400 s. Against wave35's
   506 s squash->refill and wave33's 511 s, the probe leg is the
   whole regression (283 s -> 1039 s, derived B/B clocks).
8. **Honest negatives:** (a) no claim/SEEN stamp and no READY instant
   for the audited row is claimed - absent from clone; (b) branch-tip
   (pre-land) sha identity is unverified - the READY-named sha object
   is absent, patch equivalence (sole commit, single-file diff, blob
   equality) is what is proved; (c) no git6 blocked companion is
   named in this brief (E10) - unnamed, not proven non-existent;
   (d) the pre-segment git40 commit's done instant is not in this
   brief and is not asserted.

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted; this seat's standing criteria from
`studies/git6-wave35-landing-1212.md:199-202`, 2026-12-12): latency
removed 0.30 · stage-chain recoverability 0.25 · false-block safety
0.20 · coverage of the measured gaps (E2/E3/E5, lag compression,
refill leg) 0.15 · cost 0.10.

| Rank | Lesson | Lat. | Rec. | Safe | Cov. | Cost | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Trigger refill filing on the squash commit, in the lander pass itself** - the squash is in-clone verifiable at 06:27:21Z (E6) and precedes the board flip by 182 s (E7); filing then removes both remaining legs measured here: the 182 s flip lag and the 1039 s done->probe leg (E8) - 1221 s of the 1233 s squash->refill span. The wave35 prediction of this trigger is falsified again at 1233 s (Finding 7) | 5 | 4 | 4 | 5 | 3 | **4.35** |
| 2 | B. Stamp one clock line per landed row at landing - READY instant, branch sha, landed sha + clocks, LANDED instant, chain position - in the landing pass, with a red-first test asserting the fields. The READY line now survives in the tree (E5) but its instant does not; only a per-row stamp splits batch delay from skew from lander-stamped clocks (Findings 3-5) | 2 | 5 | 5 | 5 | 4 | **4.00** |
| 3 | C. Quote the LANDED sha in the allocation/lander note (this allocation quoted only a done time, E7) - with it quoted, squash verification is one command instead of a subject grep over 21 commits (E6) | 2 | 4 | 5 | 3 | 5 | **3.55** |
| 4 | D. Key every seat audit, probe and refill by row id, never by seat+date - the artefact's own subject row (`t_261212045305afbb35`) shares this seat and day (table above), and its chain is the live merging trap (Finding 6) | 1 | 4 | 5 | 4 | 5 | **3.40** |
| 5 | E. Quote commit->done lag compression (284->182 s) as batch cadence and READY->LANDED as a bound with its clock condition named, never as per-row readiness - git6's cohort-minimum lag is a tail artifact (Finding 3) | 1 | 3 | 5 | 4 | 5 | **3.15** |
| 6 | F. Stamp mirror-release per row when a BURST brief-404 clears - no mirror leg is evidenced for this row (E3/Finding on mirror), but 11 of 21 segment subjects are the fill16b cohort this brief's pool note describes; one stamp per row closes the gap | 1 | 4 | 5 | 2 | 4 | **3.00** |

Winner: A. First executable step: the lander emits the refill filing
at squash time for the flipped seat (same pass that writes the
squash), so the next wave's squash->refill-row-filed drops from the
measured 1233 s toward one filing pass. Measurable check: for the
next burst wave, report squash->refill per seat on the G clock; if
it is still >= 400 s, or a seat probes OPEN=0 after its flip, the
trigger did not land (H08: baseline first - baseline here is 1233 s,
flip lag 182 s, probe leg 1039 s; cohort flip band 182-284 s).

## Risks and open questions

- Board stamps are brief-supplied (B); git corroborates commit
  times, order and ancestry, not the landed minutes. If the board
  record differs, B cells move and C latencies with them - G cells
  do not.
- Finding 4: READY->LANDED for `t_2612120549078f2d47` is bounded only
  by filed(D)->done(B) = 2476 s above and by the two readings around
  the 182 s proxy. The 182 s figure is commit->done and must not be
  quoted as READY->LANDED without its label and condition.
- E5's READY sha `4b86ddf6...` names, by the artefact's own note
  (lines 265-266), the study's first branch commit; the follow-up
  commit carrying the READY line is not identified in-clone, so
  branch-tip identity at landing is unverified (Finding 8b).
- Mirror leg: whether this specific row waited on mirror, on claim,
  or on build inside its 2294 s filed->commit span is not separable
  in this clone.
- First-try is scoped to git-visible commits; board-only FIX/SEEN
  notes for this row are not in the repo and are named as a gap
  (E2/E3/NIC), not reconstructed.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is
  absent in this clone; the runnable dating check used here is
  `tools/study_freshness_check.py` (source 9).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill21c brief - window, git6 allocation (last flip), probe, blocked-companion naming | 2026-12-12 | row `t_26121206475449e6b4` brief (hub): 21 flips 06:29:22Z..06:30:23Z, git6 done 06:30:23Z, probe 06:47:42Z OPEN=0 | method (2y) | E7/E8/E10, wave composition (B) |
| 2 | Cohort segment + landed commit measured live (21 commits 06:24:38Z..06:27:21Z, blob `130f437862ec`, 21 lags/order recomputed, author=committer 21/21) | 2026-12-12 | this worktree HEAD `406e28280acd`, `git log/show/rev-parse` read 2026-12-12T06:57:24Z | tool (60d) | E6, wave-chain and latency sections (G) |
| 3 | Audited row's landed artefact - STUDY note, measurement freeze, CHECK record, embedded READY line, subject-row chain (the trap boundary) | 2026-12-12 | `studies/git6-wave35-landing-1212.md:5,14-59,255-266` (landed by E6 commit `3ac874c7`) | tool (60d) | E4/E5, trap column, Finding 7 prediction |
| 4 | Same-seat predecessor last-flip method - bounded READY->LANDED, own-vs-subject guard, enqueued_at absence | 2026-12-12 | `studies/git28-wave35-lastflip-1212.md:98-107,221-244` | tool (60d) | Findings 3-6: bound form, compression precedent |
| 5 | Same-seat predecessor landing study, wave33 (lag + refill baseline) | 2026-12-12 | `studies/git6-wave33-landing-1212.md:1,112,116` (128 s; 366 s probe leg; 511 s squash->refill) | tool (60d) | Finding 7: refill-leg recurrence across waves |
| 6 | Land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` (read 2026-12-12) | tool (60d) | E5/chain precondition reading |
| 7 | SHA discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | tool (60d) | Squash-equivalence verdict framing |
| 8 | Lander wave batching study - one sequential lander, hub-window vs git-window clocks kept apart | 2026-12-11 | `studies/lander-wave-batching-1210.md:21,32-33` | tool (60d) | Findings 3/5: sequential-lander reading |
| 9 | Study freshness checker (dating thresholds) | 2026-12-10 | `tools/study_freshness_check.py:5,30` (read 2026-12-12) | tool (60d) | Age classes this file passes; no `tools/test_study_door.py` in clone |

In-threshold dated sources: 9 (rows 1-9). Row 1 is brief-supplied hub
evidence (method class), labelled wherever used; rows 2-9 are
in-tree.

Foundational (not counted): subtracting two UTC instants is proven
math, any age (E7/E8/E9 and latency-table deltas, computed by stdlib
`datetime` this run) - a definition of the measurement, not a dated
claim.

## FILES

studies/git6-wave38-lastflip-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave38-lastflip-1212.md` (must be >=5; exit 2 red before this file existed, slug absent verified 2026-12-12T06:58:02Z)
- Dating: `python3 tools/study_freshness_check.py studies/git6-wave38-lastflip-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show 3ac874c776f5dd772d270d7bbbe64cb970210e36` + blob of `3ac874c7:studies/git6-wave35-landing-1212.md` vs tree (identical, E6)
- Full gate: `python3 -m pytest -q`

CHECK outputs (checker sub-agent run, on the pre-READY text of this
file): brief CHECK -> 80, exit 0; freshness -> dated=12,
oldest=2026-12-09, reference=2026-12-12, exit 0; squash spot-checks
(parent, stat +266/-0, blob equality, ancestry count 1, single-commit
grep) all match E6; `python3 -m pytest -q` -> 5069 passed, 4 skipped,
309 xfailed in 107.74s, exit 0.

## READY

READY burst/t_26121206475449e6b4 d1d098b7d928240f4d0dd243c49f80039c8c204a
(The sha above is this study's first commit on the branch; this READY
line lands in the follow-up commit, the wave35 precedent. Branch
pushed by the supervisor.)
