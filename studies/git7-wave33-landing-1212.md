# SL-GOAL study: git7 in the wave33 landing window 2026-12-12T04:41:14Z-04:41:45Z — 8th of 11 allocated on both clocks, commit->LANDED proxy 127 s

Slug: `git7-wave33-landing-1212` · Study date: 2026-12-12 · Seat: git7 · Row: t_2612120448044dcba6 · Subject row: t_26121203531115f31b

FILES: studies/git7-wave33-landing-1212.md (new, this study only)

Stand-down first (Done-when 0): the allocated file was absent at HEAD
`f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer 2026-12-12T04:53:05Z) and
`git log --all -- studies/git7-wave33-landing-1212.md` is empty (2026-12-12) — no
other row landed this slug first, so this row proceeds. The brief CHECK was run
before the file existed and failed as expected (grep exit 2, 2026-12-12): red
first, green after. `git status` at start showed one pre-existing harness file
modified (`opencode.json`, not touched by this row); it is excluded here and must
not be committed with this study.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git7-wave33-landing-1212.md` auditing this seat's
  just-landed row `t_26121203531115f31b` (brief-stated done 2026-12-12T04:41:37Z):
  its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any,
  then >=5 dated sources and a ranked fleet lesson (first = do first).
  Done-when: evidence table with timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion, brief CHECK >= 5, `git status` shows only this one studies
  file added, READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, git-first. This seat's prior wave audit
  `studies/git7-wave25-landing-1212.md` (2026-12-12) already fixes the tiered-clock
  discipline this audit reuses (commit / LANDED / READY / id clocks never pooled),
  and the landed subject file itself carries a complete FIRST-GO STUDY note
  (`skills/superleader/references/self-improvement-retro.md:2-7`, 2026-12-12).
  What no prior file holds: git7's own position inside the 2026-12-12T04:39:18Z-
  04:39:35Z commit segment / 2026-12-12T04:41:23Z-04:41:45Z allocated flip window,
  the squash check on `d67e42526ae6`, and the cohort lag range. Gap = this seat's
  chain audit, measured from git committer clocks (Tier A, this clone) separated
  from brief-supplied LANDED clocks (Tier B).
- DATA: measured 2026-12-12 in this worktree at HEAD `f4ea304727ec` (committer
  2026-12-12T04:53:05Z). Stand-down above; brief CHECK red first (grep exit 2,
  2026-12-12). All 11 brief LANDED seconds joined to the 11 segment commits by
  row id in the commit subject; lags are stdlib `datetime` subtractions run this
  session. No board DB in clone: SEEN/BURST/mirror notes and the READY instant
  are not in evidence and stay unknown, never estimated. Freeze: leader probe
  2026-12-12T04:47:46Z (OPEN=0 per seat, fill11 brief). `tools/test_study_door.py`
  named in FIRST-GO does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, 2026-12-12), so per in-tree precedent
  (`studies/git7-wave25-landing-1212.md:34-36`, 2026-12-12) the STUDY note ships
  here in the file, and no door pass is claimed.
- PLAN: (1) verify stand-down + slug free; (2) replay the segment window from git
  (committer clock, parent chain, files); (3) join brief LANDED seconds by row
  id, compute lags/ranks/gaps with tiers labelled; (4) audit git7's chain leg by
  leg, squash-verify `d67e42526ae6` against parent diff + HEAD blob; (5) state
  READY->LANDED and first-try honestly (unknown where the clone is silent);
  (6) ranked conclusion; (7) checker re-runs brief CHECK, freshness tool and the
  full suite.
- DONE-10/10: file exists; evidence table carries row id + timestamps + LANDED
  sha with clock quality per row; >=5 dated sources inside thresholds (freshness
  tool exits 0 at --today 2026-12-12); `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5; ranked conclusion first item = do first; `git status` shows only
  `studies/git7-wave33-landing-1212.md` added by this row; READY line carries
  branch + sha resolving to a commit listing this file; full suite green.

## Question

Where exactly does git7's landed row `t_26121203531115f31b` sit in the
2026-12-12T04:41:14Z-04:41:45Z wave, what does its note chain prove and not
prove (READY instant/sha, first-try, brief-404), is the landed commit
`d67e42526ae6` the content the subject file describes, and which audit lesson
should the next seat act on first?

Definitions (four clocks, never pooled):

- **Commit clock** = committer time of the landing commit on main, UTC from git
  (`%cI` converted from -05:00). Tier A: re-runnable here.
- **LANDED clock** = board LANDED-note instant ("done_at") quoted in the fill11
  brief allocations. Tier B: brief-supplied; no board DB in this clone.
- **READY clock** = instant of the row's READY note. Not in this clone for this
  row — unknown, never derived.
- **Id clock** = filing instant decoded from the row id prefix
  (`t_` + YYMMDDHHMMSS). Tier D: derived, labelled wherever used; not a note.
- **Proxy lag** = LANDED minus commit, a labelled cross-tier difference
  (Tier A->B), not READY->LANDED latency and not work time.

Freeze times: segment commit window 2026-12-12T04:39:18Z-2026-12-12T04:39:35Z,
17 s (Tier A); allocated LANDED window 2026-12-12T04:41:23Z-2026-12-12T04:41:45Z,
22 s (Tier B, see window-bound discrepancy in Finding 5); leader probe
2026-12-12T04:47:46Z with OPEN=0 per seat (Tier B, fill11 brief); this replay at
HEAD `f4ea304727ec` (committer 2026-12-12T04:53:05Z, Tier A). Counts are true
only at these freezes; nothing after that HEAD is evidence here.

## Evidence table — git7 chain audit, tiers kept separate

| Link | Evidence | Instant / value | Tier · quality |
|---|---|---|---|
| Row filed | id `t_26121203531115f31b` decodes to 2026-12-12T03:53:11Z; subject commit subject names seat git7 + this row id | 2026-12-12T03:53:11Z | Tier D (id decode), corroborated by Tier A subject |
| SEEN / BURST / mirror notes | repo grep `t_26121203531115f31b`: only `skills/superleader/references/self-improvement-retro.md:2` (2026-12-12). The board's own reader `notes_of()` drops the event `at` (`burst/supervisor.py:102-106`, 2026-12-12), so even a board read through that path carries no note instant | not in evidence | honest negative — board notes not in clone |
| Brief-404 / mirror lag | fill11 allocation for git7 carries no fill3/fill15 chain parenthetical (contrast git3/git4/git6 "fill3 chain" and git9 "fill15 chain", brief 2026-12-12); no 404 text for this row in clone. Mechanism exists (`burst/supervisor.py:429`, 2026-12-12: brief-not-readable BURST) but no occurrence is evidenced for git7 | none stated | Tier B negative; lag, if any, unstated and unmeasurable here |
| READY note text + instant | absent from clone. Required proof set is reconstructable: newest READY, SEEN in window, no later FIX, READY sha prefix-matches branch head (`superleader/land_gate.py:110-159`, commit 2026-12-09). Supervisor posts SEEN then READY only after push + green pytest on the branch (`burst/supervisor.py:490-491`, 2026-12-12) — occurrence for this row not observable here | instant unknown | Tier A mechanism; occurrence NIC (not in clone) |
| FIX rounds | no FIX text for this row in clone or in fill11 brief allocations (2026-12-12); exactly one landed commit names this row (`git log --all --grep=t_26121203531115f31b` = 1 hit, 2026-12-12) | none stated | Tier B negative; board first-try stays unknown |
| Commit (squash landing) | `d67e42526ae61eacb147feb12a6916f8ff3c8440`, subject `SL-X I-s07-repeated-fault-check (burst agent git7, row t_26121203531115f31b)`, parent `3eef25905486` (git3), child `adeaeb087078` (git6), 1 file, 3 insertions / 3 deletions | committer 2026-12-12T04:39:30Z | Tier A |
| Landed content | diff vs parent touches only the STUDY-note header block (`skills/superleader/references/self-improvement-retro.md:1-9`, 2026-12-12): predecessor row id -> this row id, DATA/PLAN lines reworded. Rule 3 text, its S07 marker and its checklist line are untouched (`:26-28`, 2026-12-12) | +3/-3, header only | Tier A |
| LANDED note | fill11 brief allocation: git7 `t_26121203531115f31b` done 2026-12-12T04:41:37Z | 2026-12-12T04:41:37Z | Tier B (brief) |
| Proxy lag | stdlib subtraction this run: 04:41:37Z - 04:39:30Z = 127 s; cohort range 124-130 s, median 126 s (n=11 allocated, 2026-12-12) | **127 s** (cross-tier labelled) | Tier A->B proxy, not READY latency |
| Squash contents | `git merge-base --is-ancestor d67e42526ae6 HEAD` = yes; blob `a86226112f3f` byte-identical in `d67e42526ae6` and at HEAD `f4ea304727ec`; `git log --all --grep` = exactly 1 commit for this row (2026-12-12) | landed file = subject file, unchanged since | Tier A |
| Predecessor on same file | row `t_26121202532583d7e3`, commit `3fbb10af4a49` at 2026-12-12T03:39:20Z (Tier A), same subject/file; its STUDY note is what this row's header replaced (`self-improvement-retro.md:5`, 2026-12-12) | filed (D) 2026-12-12T02:53:25Z -> commit 2755 s | Tier A/D labelled |

## Cohort replay — 11 segment commits, 11 allocated LANDED seconds

All 11 segment commits resolved this run (2026-12-12). Commit order and LANDED
order are identical for the 11 allocated rows (11/11 same rank pairs): git7 is
**8th of 11 allocated on both clocks**, sandwiched between git3 and git6 on both.

| Rank | Seat · row | Landed sha (12) | Commit (A) 2026-12-12 | LANDED (B) 2026-12-12 | Proxy lag |
|---|---|---|---|---|---|
| 1 | git1 · t_26121203525107b859 | `6600cf99adaf` | 04:39:18Z | 04:41:23Z | 125 s |
| 2 | git22 · t_2612120340457d664d | `673ad4ebe17e` | 04:39:21Z | 04:41:25Z | 124 s |
| 3 | git10 · t_2612120316210b91a2 | `86c8e7c730bf` | 04:39:22Z | 04:41:27Z | 125 s |
| 4 | git4 · t_2612120253143f6a08 | `2a068a14c507` | 04:39:24Z | 04:41:29Z | 125 s |
| 5 | git5 · t_26121203530770928e | `640c05b202d1` | 04:39:26Z | 04:41:31Z | 125 s |
| 6 | git2 · t_26121203525768deba | `ca098873a0d5` | 04:39:27Z | 04:41:33Z | 126 s |
| 7 | git3 · t_261212025312a64773 | `3eef25905486` | 04:39:29Z | 04:41:35Z | 126 s |
| **8** | **git7 · t_26121203531115f31b** | **`d67e42526ae6`** | **04:39:30Z** | **04:41:37Z** | **127 s** |
| 9 | git6 · t_261212025315ffa5d5 | `adeaeb087078` | 04:39:32Z | 04:41:40Z | 128 s |
| 10 | git8 · t_26121203515377e28a | `5e37979b86a7` | 04:39:34Z | 04:41:42Z | 128 s |
| 11 | git9 · t_2612120316197bf26f | `04e1ca78de24` | 04:39:35Z | 04:41:45Z | 130 s |

Commit gaps in order (s): 3,1,2,2,1,2,1,2,2,1 (span 17 s, 2026-12-12T04:39:18Z-
04:39:35Z). Allocated LANDED gaps (s): 2,2,2,2,2,2,2,3,2,3 (span 22 s). Proxy
lags run 124-130 s (median 126 s, n=11), drifting +6 s across the segment — a
sequential queue signature, not per-seat speed. Segment context (Tier A): the
preceding main commit `8cf267b4dfc5` sits at 2026-12-12T04:25:00Z, an 858 s quiet
before segment commit 1; the next main commit after segment commit 11 is HEAD
`f4ea304727ec` at 2026-12-12T04:53:05Z (810 s later, a feed commit deleting 7
`docs/next_rows/*.md` files — outside the allocated 11, excluded from every
denominator here).

READY->LANDED latency: **not computable from this clone** — the READY instant is
not quoted anywhere in-repo for this row. Computable neighbours (labelled, never
substituted): commit->LANDED proxy 127 s (Tier A->B); id-clock filed
2026-12-12T03:53:11Z -> commit 2026-12-12T04:39:30Z = 2779 s (Tier D->A);
id-clock filed -> LANDED 2026-12-12T04:41:37Z = 2906 s (Tier D->B); LANDED ->
probe 2026-12-12T04:47:46Z = 369 s (Tier B->B). Quoting the 127 s proxy as
READY->LANDED latency would be inventing the READY time; it is left unknown.

First-try: **unknown from board evidence, no retry in git evidence.** One landed
commit carries this row (`d67e42526ae6`), the fill11 brief gives git7 no FIX
chain (2026-12-12), and the landed diff is a header rollover of the predecessor's
STUDY note — consistent with a clean single landing, but it proves "no second
landing and no stated FIX", not "first board try".

Squash equivalence, verified not assumed: `d67e42526ae6` is a single-parent
commit on the segment's first-parent chain (parent git3 `3eef25905486` at
2026-12-12T04:39:29Z, child git6 `adeaeb087078` at 2026-12-12T04:39:32Z), its diff
vs parent is exactly the 9-line STUDY-note header of the subject file (3
insertions / 3 deletions, no other file), its blob `a86226112f3f` is
byte-identical at HEAD `f4ea304727ec`, and it is an ancestor of HEAD. The branch
object behind the (unseen) READY note cannot be re-diffed from this clone:
equivalence of the *landed content* to the file on main is proven; equivalence
to the deleted branch is unverifiable here.

## Findings

1. **git7 is 8th of 11 allocated on both clocks; order is preserved exactly.**
   Commit 2026-12-12T04:39:30Z (Tier A, `d67e42526ae6`) and LANDED
   2026-12-12T04:41:37Z (Tier B) rank identically, and the full cohort agrees
   11/11. Rank here measures lander queue position in a 17 s segment, never
   agent speed.
2. **The proxy lag is tight and drifting, not a seat trait.** Cohort lags run
   124-130 s (median 126 s, n=11, 2026-12-12); git7's 127 s sits 1 s above the
   median, inside a monotonic +6 s drift across the segment. A single-seat
   "127 s latency" quoted without the cohort would misstate both the centre
   and the spread.
3. **The landed change is a STUDY-note rollover, not a rule change.** The
   +3/-3 diff (2026-12-12) only re-points the header block at this row and
   rewords DATA/PLAN; rule 3, its S07 marker and its checklist line stand
   exactly as the predecessor row `t_26121202532583d7e3` left them
   (`self-improvement-retro.md:26-28`, 2026-12-12). The predecessor pair is
   near-parallel: filed->commit 2755 s (Tier D->A, 2026-12-12) vs this row's
   2779 s — same file, same subject, same one-commit shape, one hour apart.
4. **READY/SEEN/FIX legs are structurally invisible from a clone.** The board
   reader drops the note `at` (`burst/supervisor.py:102-106`, 2026-12-12), the
   local board is gitignored/hosted-only (precedent:
   `studies/git7-wave25-landing-1212.md:141-146`, 2026-12-12), and no
   SEEN/BURST/mirror/READY/FIX instant for this row exists in-repo. READY->
   LANDED latency and board first-try therefore stay honestly unknown — the
   127 s proxy must never be relabelled as either.
5. **The brief window bound disagrees with its own allocations by 9 s.**
   Fill11 states the eleven flips at 2026-12-12T04:41:14Z-04:41:45Z (31 s,
   Tier B), but the earliest allocated flip is git1 at 2026-12-12T04:41:23Z
   (allocated span 22 s). Either the window start includes an unallocated
   flip or the bound is a board-window start — unresolved from the clone
   (2026-12-12). It does not affect git7's 8-of-11 allocated rank, but any
   "window span" quote must name which bound it uses.

## Ranked conclusion (first = do first)

1. **Carry note instants out of the board reader before quoting any latency.**
   `notes_of()` discards `at` (`burst/supervisor.py:102-106`, 2026-12-12), which
   makes READY->LANDED uncomputable for every row audited from a clone. Fix at
   the source: keep `at` in the note dict (or land the READY line with its
   timestamp + real branch sha in the commit) so the next audit measures the
   latency instead of labelling a proxy. This is the one change that would have
   turned git7's "unknown" legs into numbers.
2. **Quote lag as cohort range + median with its denominator, never a seat
   proxy.** Write "124-130 s, median 126 s, n=11 allocated (2026-12-12); git7
   proxy 127 s" — a bare 127 s latency claim would be wrong in kind (proxy,
   not READY->LANDED) and silent on spread.
3. **Reconcile the window bound before quoting spans.** Allocated flips span
   2026-12-12T04:41:23Z-04:41:45Z (22 s) while the brief window starts
   2026-12-12T04:41:14Z (31 s): name the bound used, or the 9 s discrepancy
   (Finding 5) propagates into every downstream span/cadence claim.
4. **State the denominator before any rank.** "8 of 11 allocated" (both clocks,
   2026-12-12) is the claim; the following feed commit `f4ea304727ec`
   (2026-12-12T04:53:05Z) is outside the allocated set and must never enter
   the denominator.
5. **Squash-verify the landed sha before interpreting position.** Resolve it,
   check parent diff (1 file, header only here) + blob identity at HEAD +
   ancestry; only then read rank/lag as queue evidence. (`d67e42526ae6`
   passes all three, 2026-12-12.) Keep clocks tiered and pair by the row id
   in the commit subject, not by clock proximity.

## Sources

Reference date: 2026-12-12 (study date above). Thresholds: tool/model/api
60 days, method 2 years (`tools/study_freshness_check.py:4-8`, commit
`1a4a4c6cc213`, 2026-12-10).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill11 brief for row t_2612120448044dcba6 (allocations: 11 LANDED seconds incl. git7 2026-12-12T04:41:37Z; window 04:41:14Z-04:41:45Z; probe OPEN=0) | 2026-12-12 | git7 allocation `t_26121203531115f31b`; probe 2026-12-12T04:47:46Z | tool (60d) | Tier B LANDED clocks, wave membership, freeze, window bound |
| 2 | Segment git replay, this clone at HEAD `f4ea304727ec` (committer clocks, parents, stats) | 2026-12-12 | commits `6600cf99adaf`..`04e1ca78de24`, span 2026-12-12T04:39:18Z-04:39:35Z | tool (60d) | Tier A commit clocks, gaps, order, lag arithmetic |
| 3 | Subject landed commit + file (this seat's deliverable) | 2026-12-12 | commit `d67e42526ae6` at 2026-12-12T04:39:30Z, `skills/superleader/references/self-improvement-retro.md:1-9,26-28` | tool (60d) | LANDED sha, header-only diff, rule 3 untouched, blob check |
| 4 | Predecessor row on the same file (git2) | 2026-12-12 | commit `3fbb10af4a49` at 2026-12-12T03:39:20Z, row `t_26121202532583d7e3` | tool (60d) | Rollover baseline, filed->commit parallel (2755 s) |
| 5 | Same-seat prior wave audit (wave25, fill24) | 2026-12-12 | commit `7741dbfbd63f`, `studies/git7-wave25-landing-1212.md:141-152` | tool (60d) | Tier discipline, READY-latency unknown precedent |
| 6 | Landing gate (`decide()`: newest READY, sha prefix-match, SEEN in window, no later FIX) | 2026-12-09 | commit `2bc54545dafc`, `superleader/land_gate.py:110-159` | tool (60d) | Required proof set the lander mirrors; legs graded NIC above |
| 7 | Dating spec | 2026-12-10 | commit `1a4a4c6cc213`, `tools/study_freshness_check.py:4-8,30` | tool (60d) | Freshness thresholds in CHECK below |
| 8 | Kit preamble (FIRST-GO STUDY-note rule; K05 FIX-after-READY hold) | 2026-12-10 | commit `fa806a7c952b`, `burst/KIT_PREAMBLE.txt:12` | method (2y) | STUDY-note placement; first-try/FIX reading |

Foundational (not counted above): interval arithmetic over named instants
(stdlib `datetime`); a rank preserved on two clocks proves queue order, not
causation — definitions, any age.

## Risks and limits

- Tier B dependence: all LANDED instants, the 2026-12-12T04:47:46Z probe, the
  window bound and the cohort membership come from the fill11 brief; the board
  itself is not in this clone. If a board export contradicts a brief second,
  the Tier A replay above stands and only the proxy-lag column and
  ranks-by-LANDED change.
- The 2026-12-12T04:41:14Z window start has no allocated flip (earliest is
  2026-12-12T04:41:23Z): unresolved here (Finding 5); it affects only span
  quotes, never the 8-of-11 allocated rank.
- READY/SEEN/FIX/404 unknowns are structural here (no board fetch; `notes_of`
  drops `at`), not evidence of absence on the board. "No FIX stated" is a
  brief/clone negative, and board first-try stays unknown.
- Scope: timing/attribution audit only; it does not judge the subject row's
  content (rule 3 wording was already landed by the predecessor row).
- Freeze: everything above is measured at HEAD `f4ea304727ec`
  (2026-12-12T04:53:05Z). Later board notes or commits are not evidence here.

## Row handoff note

- Prior work reused: subject commit `d67e42526ae6` (2026-12-12), predecessor
  commit `3fbb10af4a49` (2026-12-12), prior wave audit
  `studies/git7-wave25-landing-1212.md` (2026-12-12), gate
  `superleader/land_gate.py` (2026-12-09).
- Gap researched: git7's chain + rank in the 2026-12-12T04:39:18Z-04:41:45Z
  segment/wave — 8/11 allocated on both clocks, proxy lag 127 s (cohort
  124-130 s), squash-verified header-only rollover, READY/FIX legs unknown.
- First executable step (follow-up): ranked item 1 — carry `at` (and the real
  READY sha) out of the board reader so the next wave audit can compute
  READY->LANDED instead of a labelled proxy.
- Only file changed: `studies/git7-wave33-landing-1212.md` (new). The
  pre-existing `opencode.json` harness modification is not this row's and is
  excluded from the commit.

## FILES

studies/git7-wave33-landing-1212.md (new, this file only)

## CHECK

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave33-landing-1212.md` (must print >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/git7-wave33-landing-1212.md --today 2026-12-12` (must exit 0)
CHECK (replay): `git show -s --format='%H %s' d67e42526ae6` + segment span 2026-12-12T04:39:18Z-04:39:35Z (11 commits)
CHECK (suite): `python3 -m pytest -q`

## READY line

READY burst/t_2612120448044dcba6 <sha-of-commit-containing-this-file>
