# First flip of the 10-wave: git25's row `t_261212043050b713fa` — 2026-12-12

Study date: 2026-12-12
Seat: git25 · This row: `t_261212060208ce531a` (SL-GOAL fill5b, cycle147 replacements)
Subject row: `t_261212043050b713fa` (`SL-GOAL study git25-wave32-landing-1212 [fill22]`,
brief-stated LANDED 2026-12-12T05:56:39Z, sha `1894a2f85a0e` — the FIRST flip of
the 10-wave brief-stated 2026-12-12T05:56:39Z-05:57:00Z)

FILES: studies/git25-wave36-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git25-wave36-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git25-wave36-firstflip-1212.md`
  is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave36-firstflip-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = full-pool leader probe 2026-12-12T06:01:51Z (OPEN=0 each for
  git8/git9/git10/git11/git25, pool OPEN=47; brief tier B, 312 s after the subject
  LANDED second); clone HEAD freeze = `406e28280acd` at 2026-12-12T06:53:20Z
  (`2026-12-12T01:53:20-05:00` converted, tier G). Every count below is true only
  at its stated freeze; brief context at the probe (~35 READY rows still awaiting
  verdicts at cycle147 census; git15 row todo re-offered, FIX closed at main
  `3adb381`, orchestrator resume pending engine, evidence only; fill16b rows
  claimed-stuck on a mirror-lag brief-404, wait-for-BRIEF-MIRROR) is tier B at
  2026-12-12T06:01:51Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill5b git25 allocation: audit the just-landed row
  `t_261212043050b713fa` (brief-stated LANDED 2026-12-12T05:56:39Z as
  `1894a2f85a0e`, FIRST flip of the 10-wave 2026-12-12T05:56:39Z-05:57:00Z):
  reconstruct its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note
  sha/at), measure READY->LANDED latency and first-try vs FIX-rounds, and check
  brief-404/mirror lag. Deliverable: this one file — evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first).
  Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git25-wave32-landing-1212.md` (the very file the subject row landed,
  commit `1894a2f85a0e`, 2026-12-12T05:54:17Z; 415 insertions) already fixed this
  seat's G/B/D clock definitions, refused-SEEN leg and offset-structure reading;
  `studies/git34-wave35-firstflip-1212.md` (2026-12-12) owns the first-flip
  wave-order test at n=23 allocated / 25 commits; `superleader/land_gate.py`
  (2026-12-09) is the rule a lander mirrors. This study replays only the subject
  row's git identity and wave position, and re-tests first-flip at n=5 allocated
  / 10 commits — the smallest wave yet, which is what makes its near-constant
  142-144 s lag range worth stating exactly. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (2026-12-12T06:53:20Z). Subject
  landed commit `1894a2f85a0e804db8672230df4e7714bab7c439`: resolves, ancestor
  of HEAD, subject names git25 + `t_261212043050b713fa`, 1 file
  (`studies/git25-wave32-landing-1212.md`, 415 insertions), parent
  `7b37e40f2c6d` (2026-12-12T05:52:54Z, pre-wave HEAD, the Feed commit);
  git stamp `2026-12-12T00:54:17-05:00` converts to 2026-12-12T05:54:17Z (G);
  `git log --all --grep=t_261212043050b713fa` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `e90a91ee45477b0d467248bd95480ffa091d50e3` (G). Hub LANDED second
  2026-12-12T05:56:39Z, the wave window, the four sibling allocated done seconds
  (git11 05:56:42Z, git10 05:56:46Z, git8 05:56:58Z, git9 05:57:00Z), the probe
  and the ~35 READY-awaiting census are brief-stated (B): no board note ledger
  lives in this clone, so claim/SEEN/READY/FIX seconds stay NIC/n/p — never
  upgraded. `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the subject file itself
  (`studies/git25-wave32-landing-1212.md:19-73`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 10 wave commits the same way and join the 5 allocated brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=5, plus the 5 unallocated git commits); (6) FIX/first-try reading against
  the brief (no FIX named for this row; the fill16b brief-404 rows are other
  rows); (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave36-firstflip-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `1894a2f85a0e`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git25's row the first flip of the 10-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T05:56:39Z?
Three sub-questions decide it: (a) does a git commit naming git25 +
`t_261212043050b713fa` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave36 (cycle147 replacements, fill5b), while the subject commit and its file
say wave32/[fill22], and its block-mates say wave32/wave33/[fill22]/[fill11]
plus SL-A/SL-C/SL-F/SL-G rows (all tier G subjects, 2026-12-12). Identity below
is therefore paired by row id in the commit subject, never by wave label and
never by clock proximity — the same hazard the wave35 first-flip study names
(`studies/git34-wave35-firstflip-1212.md:93-98`, 2026-12-12).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git25-wave32-landing-1212.md` (this seat, commit `1894a2f85a0e`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 19-73), G/B/D clock definitions, refused SEEN/READY legs, 25-commit wave join with a monotone-creep offset 149-161 s | It audits its own subject row (wave29-study row, landed 2026-12-12T04:27:33Z hub), not its own landing at 2026-12-12T05:56:39Z |
| `studies/git34-wave35-firstflip-1212.md` (git34, 2026-12-12) | First-flip method at n=23/25: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, tapering-lag reading, READY bounds discipline | Different wave (05:43:28Z-05:44:26Z hub) and a tapering lag; this wave's head row, n=5/10 and near-constant lag are new |
| `studies/git43-wave34-firstflip-1212.md` (git43, 2026-12-12) | First-flip at n=16/25 with an isolated head commit (47 s git gap) inflating its lag | This head commit is not isolated (2 s to the next commit); the isolation artefact is excluded here by measurement, not assumed away |
| `studies/git32-wave32-firstflip-1212.md` (git32, 2026-12-12) | First-flip tiers and the allocated-vs-wave disclaimer this study reuses | Different wave (04:26:47Z-04:27:41Z hub, 2026-12-12); cited for form only |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git25 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212034050ff8ec3 (subject-of-subject) | 2026-12-12T03:40:50Z | `studies/git25-wave29-landing-1212.md` | `f1afd6ccb7ca` 2026-12-12T04:24:53Z | 2026-12-12T04:27:33Z |
| **t_261212043050b713fa (subject of this study)** | **2026-12-12T04:30:50Z** | **`studies/git25-wave32-landing-1212.md`** | **`1894a2f85a0e` 2026-12-12T05:54:17Z** | **2026-12-12T05:56:39Z (FIRST flip, tier B)** |
| t_261212060208ce531a (this fill5b row) | 2026-12-12T06:02:08Z | `studies/git25-wave36-firstflip-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 83-91 minutes; the subject
row's own file is the audit of the previous git25 row, not of itself. The last
row's filing decode (2026-12-12T06:02:08Z, tier G-derived) is 17 s after the
brief probe second (tier B) — the refill row follows the zeroing probe, it
does not precede it. The subject-of-subject's filing was likewise 16 s after
its probe (`studies/git25-wave32-landing-1212.md:140-141`, 2026-12-12): two
generations, 16 s and 17 s — observations, not a rate.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212043050b713fa` (row-id decode `261212043050`) | 2026-12-12T04:30:50Z | G (decode; house decode in `studies/git25-wave32-landing-1212.md:129`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 19-73 of `studies/git25-wave32-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*043050b713fa*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `1894a2f85a0e804db8672230df4e7714bab7c439`, subject names git25 + row, 1 file (`studies/git25-wave32-landing-1212.md`, 415 insertions), parent `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` | committer 2026-12-12T05:54:17Z (`2026-12-12T00:54:17-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `406e28280acd`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `e90a91ee45477b0d467248bd95480ffa091d50e3` at `1894a2f85a0e` == blob at HEAD `406e28280acd` (empty diff) | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T05:56:39Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 142 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 142 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T06:53:20Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill5b brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 (the brief's brief-404 rows are the fill16b cohort, other rows) |
| 11 | Leader OPEN=0 probe for git25 | 2026-12-12T06:01:51Z, 312 s after row 8; pool OPEN=47 | B (brief) | Seat zeroed by the wave, hence this fill5b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:30:50Z -> 05:54:17Z | 5007 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 05:54:17Z -> 05:56:39Z | 142 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 04:30:50Z -> 05:56:39Z | 5149 s | 142 s is ~2.8% of the total |
| READY -> hub LANDED | READY at n/p -> 05:56:39Z | >142 s and <=5149 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 05:56:39Z -> 06:01:51Z | 312 s | B clocks |
| Probe -> this refill row filed | 06:01:51Z -> 06:02:08Z | 17 s | B+G derived (row-id decode); predecessor generation 16 s |

## Wave-order test — does first flip track commit order? (D, n=5 allocated)

Replayed 2026-12-12 at HEAD `406e28280acd`: the block after pre-wave parent
`7b37e40f2c6d` is 10 commits (2026-12-12T05:54:17Z-05:54:36Z, span 19 s, tier G,
converted from -05:00 stamps); every allocated row below resolves to exactly
one `--all --grep` commit, an ancestor of HEAD (verified for all 5, tier G),
naming its seat + row and landing exactly one studies (or reference) file,
except the five unallocated commits noted. Hub LANDED seconds are brief tier B;
lags are derived (D). Commit shas shown truncated to 12; full subject sha in
row 6 above.

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | **git25** | **1894a2f85a0e** | **2026-12-12T05:54:17Z** | **2026-12-12T05:56:39Z** | **142** |
| 2 | git11 | cc3b447d150c | 2026-12-12T05:54:19Z | 2026-12-12T05:56:42Z | 143 |
| 3 | git1 (unallocated) | 39e65b185fe0 | 2026-12-12T05:54:21Z | n/p in allocation | — |
| 4 | git10 | f82917c6575a | 2026-12-12T05:54:23Z | 2026-12-12T05:56:46Z | 143 |
| 5 | git4 (unallocated) | b95822d19cd2 | 2026-12-12T05:54:25Z | n/p in allocation | — |
| 6 | git5 (unallocated) | 78d7254f08ea | 2026-12-12T05:54:27Z | n/p in allocation | — |
| 7 | git2 (unallocated) | 0a545ec690d6 | 2026-12-12T05:54:29Z | n/p in allocation | — |
| 8 | git7 (unallocated) | cd7eb1257f79 | 2026-12-12T05:54:32Z | n/p in allocation | — |
| 9 | git8 | 247dec465037 | 2026-12-12T05:54:34Z | 2026-12-12T05:56:58Z | 144 |
| 10 | git9 | 2a2d6991d561 | 2026-12-12T05:54:36Z | 2026-12-12T05:57:00Z | 144 |

Readings (D, G order vs B order):

1. **First on both clocks.** Git topological order over
   `7b37e40f2c6d..2a2d6991d561` is 10 commits (2026-12-12T05:54:17Z-05:54:36Z,
   span 19 s); git25 `1894a2f85a0e` is the first commit, its parent is the
   pre-wave HEAD `7b37e40f2c6d`, and its hub second 05:56:39Z is the first of
   the 5 allocated. Git order and hub order agree seat-for-seat for all 5
   allocated rows (10/10 concordant pairs, D). The head commit's only following
   neighbour is 2 s later (git11) — unlike the wave34 head, there is no 47 s
   isolation inflating this head lag (`studies/git43-wave34-firstflip-1212.md`
   E12, 2026-12-12).
2. **The 5 unallocated commits are named, their hub seconds are not.**
   git1 `39e65b185fe0` (pos 3, SL-A cost-routing), git4 `b95822d19cd2` (pos 5,
   SL-F one-goal-one-source), git5 `78d7254f08ea` (pos 6, SL-G
   held-breakthrough), git2 `0a545ec690d6` (pos 7, SL-C RESTART-MIDTURN) and
   git7 `cd7eb1257f79` (pos 8, wave33 study) sit inside the block (all tier G)
   but this fill5b allocation gives no hub second for any of them — half the
   block. So the honest claim is "1st of 5 allocated (hub, B) and 1st of 10
   commits (git, G)" — never a bare "1st of 10" on the hub clock. All five sit
   after pos 1, so none threatens the first-flip claim itself; only mid-block
   hub ranks are stated out of 5, never out of 10.
3. **The lag is near-constant, creeping +2 s.** Allocated lags run 142 s
   (pos 1) to 144 s (pos 9-10), mean 143.2 s, median 143 s (n=5, D), never
   falling: 142, 143, 143, 144, 144. The +2 s is exactly the allocated hub span
   (21 s, 05:56:39Z-05:57:00Z) minus the allocated commit span (19 s,
   05:54:17Z-05:54:36Z) — two accumulated +1 s B-minus-G gap excesses
   (git25->git11: hub 3 s vs git 2 s; git10->git8 across the unallocated
   positions 5-8: hub 12 s vs git 11 s), the other two allocated gaps exact.
   This is the same monotone-creep shape, at one-sixth the range, that this
   seat's own previous wave measured over 22 rows (149-161 s,
   `studies/git25-wave32-landing-1212.md` F2, 2026-12-12) — and the opposite
   shape to wave35's tapering 245->188 s
   (`studies/git34-wave35-firstflip-1212.md`, 2026-12-12). A single median
   (143 s) happens to describe every row here within 1 s; that is a property
   of this 19 s block, not a transferable constant.
4. **Hub span vs git span.** Allocated hub span 21 s (gaps 3-12 s, median 3 s
   over the 4 allocated gaps, D — the 12 s gap spans the four unallocated
   commits at positions 5-8) vs git span 19 s over 10 commits (gaps 2-3 s,
   median 2 s, D). Both clocks are dense here; position is evidence
   (10/10 concordance), spacing is not identity.
5. **Boundaries are clean.** Pre-wave quiet: parent `7b37e40f2c6d` at
   2026-12-12T05:52:54Z, 83 s before the block's first commit (tier G). Next
   commit is `efb463ecee18` at 2026-12-12T06:09:55Z, 919 s after this block's
   last commit (tier G), parent-linked after `2a2d6991d561` — a separate
   cohort, not part of this wave. The ~35 READY rows cited at the probe
   (tier B, 2026-12-12T06:01:51Z) had not landed by HEAD in this block;
   merging their future block into this census would corrupt both, exactly
   as predecessor waves warned (2026-12-12).

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `1894a2f85a0e` is the only commit in all refs naming
   `t_261212043050b713fa`, is an ancestor of HEAD `406e28280acd`, lands exactly
   the allocated file (415 insertions), its blob equals HEAD's blob
   `e90a91ee4547`, and it is the first commit after pre-wave parent
   `7b37e40f2c6d` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T05:56:39Z is tier B and is paired by row id, never by the 142 s
   clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave36/cycle147/fill5b; the subject commit says wave32/[fill22]; block-mates
   say wave32/wave33/[fill22]/[fill11] and SL-A/SL-C/SL-F/SL-G (all tier G
   subjects, 2026-12-12). Any join on wave name pairs the wrong commits into
   this census. The row id in each commit subject is the only key that
   survives (subject pair: brief hub second 05:56:39Z <->
   commit `1894a2f85a0e` via `t_261212043050b713fa`, tier B+G).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (142 s, 5149 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 142 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused
   (`studies/git25-wave32-landing-1212.md` F4, 2026-12-12). `burst/supervisor.py:490-491`
   posts SEEN then READY only after green pytest and a successful push, so the
   missing legs are hub notes, not clone facts.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's ~35 READY-awaiting
   rows are unnamed; the fill16b brief-404 cohort is other rows. The honest
   verdict is "no FIX round evidenced at the 2026-12-12T06:53:20Z freeze",
   with filed->commit (5007 s, D) as context, not proof. Brief-404/mirror lag
   for the subject row is likewise NIC (evidence row 10); this fill5b brief was
   readable at claim, which proves nothing about the subject row's mirror
   state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T00:54:17-05:00 local but converts to 2026-12-12T05:54:17Z UTC —
   before conversion it appears to predate its own filing (04:30:50Z) by hours
   and land in the wrong position against its parent
   (2026-12-12T05:52:54Z). Convert before any date join, or the head commit
   inverts against the pre-wave HEAD.
6. **Boundaries reconcile exactly; the block is the whole censusable wave.**
   Counting `7b37e40f2c6d..2a2d6991d561` gives exactly 10 commits: the wave,
   with 83 s quiet before it and 919 s before the next commit `efb463ecee18`
   (tier G, 2026-12-12). The five allocated hub seconds are the only hub
   seconds this brief publishes; the other five flips' seconds stay n/p and
   are never interpolated from the near-constant lag (reading 2) — a
   constant-lag interpolation would be exactly the invention the tier system
   exists to refuse, however tempting a 2 s range makes it look.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again, at the smallest scale yet:
   for the head row on 2026-12-12 every note leg is NIC forever from clone
   evidence, READY->LANDED is only bounded (142 s, 5149 s], and first-try
   cannot be separated from a retry. Half this block's hub seconds (5 of 10)
   are not even enumerated in the allocation.
2. **Join waves by row id, never by wave label.** Brief wave36, subject-file
   wave32 and block-mate wave33/SL-* names (2026-12-12) disagree inside one
   landing block; the commit-subject row id is the only stable key. Print
   both labels beside any wave claim, or the census silently mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `e90a91ee4547`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 142-144 s) as READY->LANDED time.
5. **Report wave lags as range + direction, not one median — and never
   interpolate the missing seconds from a tight range.** Here 142->144 s
   creeping (n=5, mean 143.2 s, median 143 s, 2026-12-12) while wave35 tapered
   245->188 s and this seat's wave32 crept 149->161 s
   (`studies/git34-wave35-firstflip-1212.md`,
   `studies/git25-wave32-landing-1212.md`, both 2026-12-12). The tight range
   here licenses a segment statement, not five invented hub seconds for the
   unallocated commits.
6. **Keep hub ranks honest about unallocated commits.** Five of the 10 git
   commits (git1 `39e65b185fe0` pos 3, git4 `b95822d19cd2` pos 5, git5
   `78d7254f08ea` pos 6, git2 `0a545ec690d6` pos 7, git7 `cd7eb1257f79` pos 8,
   2026-12-12) have no hub second in this brief: write "1st of 5 allocated
   (hub)" and "1st of 10 commits (git)", never a bare "1st of 10".

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced again: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill5b brief `t_261212060208ce531a` (git25 allocation: done 2026-12-12T05:56:39Z first flip, sha `1894a2f85a0e`; sibling done seconds git11/git10/git8/git9; probe 2026-12-12T06:01:51Z OPEN=0/pool 47; ~35 READY rows awaiting verdicts; git15 evidence note; fill16b brief-404 note) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (10-commit wave `7b37e40f2c6d..2a2d6991d561`; 5 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `1894a2f85a0e804db8672230df4e7714bab7c439` (`studies/git25-wave32-landing-1212.md`, 415 insertions, embedded STUDY note lines 19-73) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git25-wave32-landing-1212.md` (subject file: G/B/D tiers, refused READY leg, monotone-creep offset 149-161 s over 22, probe->filed 16 s at lines 140-141) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git34-wave35-firstflip-1212.md` (git34 first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer, READY bounds discipline, tapering lag 245->188 s) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git43-wave34-firstflip-1212.md` (git43 first-flip method; head-commit 47 s isolation artefact E12 this study excludes by measurement) | 2026-12-12 | tool (within 60d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN/FIX forms lines 45-67) and `burst/supervisor.py:490-491` (SEEN then READY after green pytest + push) | 2026-12-09 | tool (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S8 are within 60 days of 2026-12-12.
Interval, ordering and median arithmetic over the dated G+B clocks above is
proven math, flagged here and excluded from that count. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded above; nothing
hub-side was re-measured in this clone, and no number above rests on an
invented timestamp.

## Risks / what would refute this study

- Hub clocks (LANDED seconds, probe freeze, READY-awaiting census) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and
  every D lag using it must be re-issued, not patched silently.
- The filed->commit leg (5007 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=5 allocated order tests but n=1 head row: the order/lag
  readings rest on n=5 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled. The
  near-constant lag (range 2 s) is the wave most at risk of being over-read
  as a constant — reading 3 states it as this block's measured shape only.
- The 5 unallocated flips' hub seconds (git1/git4/git5/git2/git7) are n/p in
  the allocation and sit at git pos 3 and 5-8, after the subject; if any were
  in fact flipped before git25 on the hub clock, reading 2's disclaimer is the
  only protection — the git-clock first position (G) would still stand.
- Wave-name drift (brief wave36 vs file wave32, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.
- Second-row flips between 05:58Z and the 06:01:51Z probe are not allocated
  to this seat in this brief (git25's allocation names only its first row);
  nothing here asserts their seconds, and no second-row done_at is assumed.

## FILES

studies/git25-wave36-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave36-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave36-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (the harness `opencode.json` edit present at start is not committed).

## READY

READY: branch `burst/t_261212060208ce531a`; tip sha on the row note (supervisor pushes).
One new file: `studies/git25-wave36-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
