# Mirror-cohort landing audit (git29): one squash-verified commit, two clocks 177 s apart, READY second absent from the clone

Slug: `git29-mirrorcohort-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Row (subject): t_261212004536987739 (SL-GOAL study, fill27 cycle113 replacements) ·
This row: t_261212015035c975ec (fill21 cycle121 replacements).

Freeze times (stated, never smoothed over): cohort commits 2026-12-12T01:39:23Z-
01:40:17Z and LANDED notes 01:42:24Z-01:43:19Z (brief, this row's allocation);
leader probe 01:49:57Z with OPEN=0 for this seat (brief); this clone's HEAD is
`73d19559f212892c985e7a4aca96bf4cb9c04d9e` at 2026-12-12T01:52:47Z, the first
main commit after the 23-wave (measured 2026-12-12). Nothing after that HEAD
is evidence here.

Stand-down (Done-when 0): `studies/git29-mirrorcohort-landing-1212.md` was
absent at build start (measured 2026-12-12: direct path check and
`git log --all --oneline -- studies/git29-mirrorcohort-landing-1212.md` both
empty), and no `*1212*` study existed under `studies/` then, so no sibling row
landed this slug first and nothing is stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it
does not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py`, no study-door test, and no local board data), so
per in-tree precedent (`studies/mirror-absence-cohort-1210.md:49-51`) the note
ships inside the deliverable.

- ASKS: audit seat git29's own landed row `t_261212004536987739` from the
  01:42Z cohort landing - its full note chain as far as this clone carries it
  (SEEN/BURST/mirror -> READY -> LANDED note), READY->LANDED latency or an
  honest bound, first-try or not, squash equivalence of the brief's LANDED
  sha `adfdcc628796` verified rather than assumed, >=5 dated sources, and a
  ranked fleet lesson (first = do first). One new file only, this slug.
- BEST: reuse-after-audit. The landed subject study itself is the primary
  artefact (`studies/mirror-absence-cohort-1210.md`, added by
  `adfdcc628796`); the two-clocks split (commit clock vs hub-note clock) is
  established for a sibling seat (`studies/own-mirror-chain-wave18-1210.md:38-41`)
  and still open for this row. The gap this file owns is the cohort cut for
  git29: measured position 17 of 23 in the wave chain, the 177 s commit->note
  lag against a 177-182 s cohort band, and a blob-identity squash check - all
  recomputed from git this session, no number invented where the hub second
  is absent.
- DATA: read 2026-12-12. (1) This row's brief (fill21 cycle121): subject
  LANDED `adfdcc628796` 01:43:04Z; cohort 23 LANDED 01:42:24Z-01:43:19Z plus
  3 FIX->todo (git5/git14/git41); probe 01:49:57Z OPEN=0 per seat. (2) Git,
  measured this session: `adfdcc62879614d36c885a5efcf928faac5b718d` committer
  2026-12-11T20:40:07-05:00 (= 01:40:07Z), parent `5cb2a0a11068`, one file
  added `studies/mirror-absence-cohort-1210.md` +283/-0; the same blob
  `6d9774b56c85` at that commit and at HEAD; wave of 23 commits spanning
  01:39:23Z-01:40:17Z (54 s), subject at #17. (3) Row-id filing decode
  (encoding at `tests/test_fill23_claim_to_land_1210.py:147-149`): subject
  filed 2026-12-12T00:45:36Z (derived). (4) Negative result, verified
  2026-12-12: grep for the subject row id outside the landed study returns
  0 hits, and the landed study's READY line (`:260-261`) carries no timestamp;
  the hub board and its SEEN/BURST/mirror/READY seconds are not in this
  clone. All intervals are stdlib `datetime` arithmetic computed 2026-12-12.
- PLAN: (1) tabulate the subject chain with a provenance tier per cell
  (brief-relayed / git-measured / derived / absent); (2) verify squash
  equivalence by ancestor + blob identity, not by trust in the note text;
  (3) compute both clocks' legs and the cohort lag band for all 23 rows;
  (4) bound READY->LANDED instead of inventing it; (5) rank fleet lessons;
  (6) checker sub-agent runs the brief CHECK, the freshness tool and the
  full pytest, and its output goes in the Check section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze
  times stated; >=5 dated sources inside thresholds (freshness tool exits
  0); ranked conclusion winner first; `git status` shows only this one
  studies file added (`opencode.json` is harness seat config, left
  uncommitted per landed precedent, `studies/mirror-absence-cohort-1210.md:46-48`);
  full `python3 -m pytest -q` green with pass count on the RESULT line.

## Question

Seat git29's subject row `t_261212004536987739` landed in the burst wave that
flushed 23 READY rows between 01:39:23Z and 01:40:17Z on the commit clock
(01:42:24Z-01:43:19Z on the hub-note clock), leaving the seat at OPEN=0 by
the 01:49:57Z probe. Which clock was this row actually on, was the brief's
LANDED sha `adfdcc628796` ever a separate branch tip needing squash proof,
and how long was READY->LANDED when the READY second itself is nowhere in
this clone? Answer the stamps force: the sha is the mainline commit itself
(blob-identical at HEAD, squash equivalence trivially verified, F1); the
commit->note lag is 177 s inside a tight 177-182 s cohort band (F2), so any
note-clock latency overstates git landing time by ~3 min for every row in
the wave; and READY->LANDED is only boundable (<=3448 s from filing), not
point-measurable, because the clone carries no READY second for this row (F3).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill27), added by `adfdcc628796`:
   `studies/mirror-absence-cohort-1210.md` - fill24 cohort per-row mirror
   gaps 1859-1890 s, wave flips 02:53:17-24Z (2026-12-11), its own Check
   section reporting `5060 passed, 4 skipped` (`:258-261`) and a generic
   READY line with no timestamp (`:260-261`). This file audits that landing;
   it does not re-measure the fill24 legs.
2. Own-mirror-chain wave18 update (git50, same wave, `36fcd0ae` at
   01:39:56Z), `studies/own-mirror-chain-wave18-1210.md:38-41` - the
   two-clocks split (flip->commit + commit->LANDED) with SEEN/READY legs
   honestly unmeasured. Reused here for the commit->note leg.
3. Fill23 claim-to-land carrier (git27), `tests/test_fill23_claim_to_land_1210.py:147-160`
   - row-id filing encoding and the leg definitions (READY->commit,
   commit->LANDED note kept apart). This file follows its clock discipline.
4. Mirror-note-cadence study (this seat, fill17, `e2fc3ab` 2026-12-11T02:12:37Z),
   `studies/mirror-note-cadence-1210.md` - batched-pass shape (fill8
   625-627 s, 2 s spread). Cited for the batched-flip signature only.
5. Wave-landing-order study (git5, fill4), `studies/wave-landing-order-1210.md`
   (commit `267a088`, 2026-12-11T02:13:15Z) - landing order inside batches.
   Cited for order-preservation context in F2.
6. Same-seat double-landing study (git47, fill3),
   `studies/same-seat-double-landing-1210.md` (commit `455562b`,
   2026-12-11T02:33:22Z) - the git1/git2 double-landed seats in this cohort
   are their context; git29 landed exactly one row (table rows 1-9), so that
   study is cited, not duplicated, here.
7. Code re-read this session: `notes_of` builds `{by, note}` and drops the
   `at` field (`burst/supervisor.py:101-105`) - the in-repo reason a READY
   second cannot be recovered from board consumers that use it.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill21 brief; the hub
board is not in this clone, measured 2026-12-12), **git-measured** (commit
objects read this session), **derived** (row-id first 12 digits as
YYMMDDHHMMSS UTC per `tests/test_fill23_claim_to_land_1210.py:147-149`, or
stdlib `datetime` subtraction), or **absent** (searched for, not found; never
interpolated). Two clocks are kept apart throughout: `commit_at` (committer
UTC) and `note_at` (hub LANDED note). Squash equivalence is tested three
ways: `git show` (parent, stat), `git merge-base --is-ancestor`, and blob
hash at the sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze: clone
HEAD `73d1955` at 2026-12-12T01:52:47Z; the brief's cycle121 freeze and the
01:49:57Z probe are the cohort-side freezes.

## Evidence table (subject row chain + cohort band; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212004536987739` | 00:45:36Z | derived (row-id) | encoding `tests/test_fill23_claim_to_land_1210.py:147-149`; id digits `261212004536` |
| 2 | SEEN | absent in clone | absent | grep 2026-12-12: subject row id occurs only at `studies/mirror-absence-cohort-1210.md:4,228,260,263` |
| 3 | BURST / mirror (BRIEF-MIRROR flip) | absent in clone | absent | same grep; landed study carries no mirror stamp for its own row |
| 4 | READY | no second in clone (position only: branch `burst/t_261212004536987739`) | absent (second) | `studies/mirror-absence-cohort-1210.md:260-261` |
| 5 | Landed commit `adfdcc62879614d36c885a5efcf928faac5b718d` | 01:40:07Z (2026-12-11T20:40:07-05:00) | committer / git-measured | `git show adfdcc628796`: parent `5cb2a0a110685f7aa5f52b01b8a735e1b10df3dd`, `studies/mirror-absence-cohort-1210.md` +283/-0 |
| 6 | LANDED (hub note, brief text `LANDED adfdcc628796`) | 01:43:04Z | hub note / brief-relayed | this row's brief, git29 allocation |
| 7 | Seat state after landing | OPEN=0 at probe 01:49:57Z | hub / brief-relayed | this row's brief, Intent |
| 8 | Wave position | #17 of 23 commits, 01:39:23Z-01:40:17Z (54 s span) | git-measured | `git log` 2026-12-12 over the wave range; predecessor `5cb2a0a11068` 01:40:00Z, successor `ea076dbd4182` 01:40:09Z |
| 9 | First-try? | one mainline commit; no FIX note for git29 in brief or clone | brief-relayed + git-measured | brief names FIX->todo only for git5/git14/git41; landed study Check `5060 passed` at `studies/mirror-absence-cohort-1210.md:258-259` |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 5) | 3271 s (54m31s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 5 -> 6) | 177 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 6) | 3448 s (57m28s) | derived -> hub note | measured totals, mixed clocks labelled |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=3271 s / <=3448 s from filing | hub note absent | bounded only (F3) |
| cohort commit->note lag, n=23 | 177-182 s, median 180 s, mean 180.0 s, span 5 s | committer -> hub note | measured (all 23 brief note times vs git committer times) |
| cohort note span vs commit span | notes 01:42:24Z-01:43:19Z = 55 s; commits 54 s; order identical on both clocks | both | measured |

## Findings

F1. **The brief's sha is the landing, not a branch tip: squash equivalence
verified, three ways.** `adfdcc628796` sits on main's linear wave chain
(parent `5cb2a0a11068`, child `ea076dbd4182`), adds exactly one file
(`studies/mirror-absence-cohort-1210.md`, +283/-0), is an ancestor of HEAD
(`merge-base --is-ancestor` exit 0, measured 2026-12-12), and its blob
`6d9774b56c85` is identical at HEAD (`git diff adfdcc..HEAD` on that path is
empty). There is no second, branch-side commit to diff against - the
committer identity is the lander (`B4L Fleet`, measured on the commit), as on
all 23 wave commits. Any future audit quoting a brief-relayed LANDED sha
should run this same ancestor+blob test before treating the sha as landed
content; here it passes exactly, so the subject study at HEAD is byte-for-
byte the study that landed.

F2. **Two clocks, one constant offset: the hub note trails the commit by
177-182 s for every row.** Subject lag 177 s (01:40:07Z commit -> 01:43:04Z
note) is the minimum of the cohort band 177-182 s (n=23, median 180 s,
computed 2026-12-12 from the brief's 23 note times against git committer
times). Both clocks preserve wave order and span (54 s commits, 55 s notes).
So READY->LANDED quoted on the note clock overstates git landing time by
~180 s uniformly - small against the 3271 s filed->commit leg, but it is a
systematic offset, not noise: at wave scale it shifts every row by the same
~3 min and must be split out before per-row latencies are compared across
waves (the pooling trap named at
`tests/test_fill23_claim_to_land_1210.py:140-144`).

F3. **READY->LANDED has no point value in this clone - only bounds.**
Rows 2-4 of the evidence table are absent: the subject row id occurs in-tree
only inside its own landed study, whose READY line (`:260-261`) names the
branch but no second, and `notes_of` drops `at`
(`burst/supervisor.py:101-105`) so board consumers cannot recover it either.
What is measurable: filed->commit 3271 s and filed->note 3448 s, which bound
READY->LANDED above (READY at the earliest precedes the commit). Reporting a
point READY latency for this row would invent a hub second; the honest
statement is the bound plus the 177 s commit->note split (F2).

F4. **First-try landing, with the caveat labelled.** One mainline commit,
no FIX->todo for git29 in the brief (only git5/git14/git41, cohort context),
and the landed study's own Check reporting a green full suite at landing
(`studies/mirror-absence-cohort-1210.md:258-259`). That is first-try by every
artefact in the clone. The caveat: a FIX round trip that never reached git
or this brief would be invisible here for the same reason F3's READY second
is - hub notes are not in the clone. "First-try" for this row means
first-try-in-evidence, stated as such.

F5. **The lander's longest intra-wave pause sits immediately before this
row.** Inter-commit gaps across the 23-wave are 1-4 s except one 7 s gap
after commit #16 (`5cb2a0a1`, git30) at 01:40:00Z - the gap before git29's
#17 at 01:40:07Z (computed 2026-12-12). The successor gap is 2 s. A 7 s pause
mid-wave, against a 1-4 s cadence elsewhere, is consistent with a chunk
boundary in the lander's flush, but the lander log is not in the clone, so
this stays a labelled hypothesis (rank 4 below), not a finding of cause.

F6. **The seat zeroed 398 s after the last note of the wave.** Last cohort
note 01:43:19Z (git2, `b2ce2e3a`), probe 01:49:57Z OPEN=0 for git29 - the
brief's premise for this fill21 row. On the commit clock the wave ended at
01:40:17Z, 580 s before the probe. Either way the seat was empty before the
probe, and this fill21 study is the replacement work, not a continuation of
the landed row.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F6.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Stamp both clocks and keep `at`**: LANDED notes carry `commit_at` beside `note_at`, and `notes_of` (`burst/supervisor.py:101-105`) keeps the event `at` it currently drops. Makes READY->commit and commit->note separable for every row, ending F3's bound-only READY legs. | 5 | 5 | 4 | **4.70** | Do first; one-field changes at the two named sites |
| 2 | **Never pool the ~180 s note lag into latency**: report filed->commit (git) and commit->note separately; a pooled READY->LANDED number carries a uniform ~3 min board offset (F2). | 5 | 4 | 5 | **4.70** | Tie-broken to rank 2: needs rank 1's stamps to be cheap everywhere |
| 3 | **Verify brief-relayed shas before quoting them as content**: ancestor + blob-identity test (F1) on every LANDED sha an audit relies on; a sha that fails either check is a branch tip, not landed content. | 4 | 5 | 5 | **4.60** | Cheap check, do on every landing audit |
| 4 | **Log lander chunk boundaries**: stamp flush-chunk id per commit so a 7 s pause like F5's is labelled in the log, not guessed from gaps. | 3 | 4 | 4 | **3.70** | Do after ranks 1-3; F5 is one observation |
| 5 (REJECTED) | **Quote a point READY->LANDED latency from note times alone**: refuted by F3 - the READY second is absent in-clone and the note clock carries the F2 offset. | 1 | 2 | 5 | **2.50** | Do not publish; bounds or both-clocks split only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py:101-105` (`notes_of` keeps `at` per event) and
  the lander note writer where the LANDED note is composed (external
  `burst_lander`; in-repo dispatch surface is the burst workflow) to add
  `commit_at`.
- Red first, then green: a test with a fake board row carrying events at
  filed 2026-12-12T00:45:36Z, commit 01:40:07Z, note 01:43:04Z (labelled
  git-measured / brief-relayed in the docstring) asserting (a) `notes_of`
  preserves `at`, (b) filed->commit computes 3271 s and commit->note 177 s
  as separate legs, (c) a missing READY second reports the bound, never 0.
  Today `notes_of` drops `at`: red. Land the stamps: green.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the brief:
tool/data sources within 60 days (after 2026-10-13), method sources within
2 years; proven date arithmetic flagged in prose and excluded from the count.

- tool: this row's brief - cohort LANDED shas/times, FIX->todo git5/git14/git41, probe 01:49:57Z OPEN=0 - 2026-12-12 - row t_261212015035c975ec brief (relayed)
- tool: landed subject study `adfdcc628796` (mirror-absence cohort, READY line, Check output) - 2026-12-12 - `studies/mirror-absence-cohort-1210.md:4,49-51,258-261` (this repo)
- tool: git wave measurement - 23 commits 01:39:23Z-01:40:17Z, `adfdcc628796` parent/stat/blob/ancestor - 2026-12-12 - git object read this session (this repo)
- tool: own-mirror-chain wave18 update (two-clocks split, git50 same wave) - 2026-12-12 - `studies/own-mirror-chain-wave18-1210.md:38-41` (this repo)
- tool: fill23 claim-to-land carrier (row-id encoding, leg definitions, pooling trap) - 2026-12-11 - `tests/test_fill23_claim_to_land_1210.py:140-149` (this repo)
- tool: mirror-note-cadence study (fill17, batched-pass shape) - 2026-12-11 - `studies/mirror-note-cadence-1210.md` (this repo)
- tool: wave-landing-order study (fill4, batch order) - 2026-12-11 - `studies/wave-landing-order-1210.md` (this repo)
- tool: same-seat double-landing study (fill3, git1/git2 context) - 2026-12-11 - `studies/same-seat-double-landing-1210.md` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 01:43:04Z - 01:40:07Z = 177 s) is proven arithmetic,
any age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-mirrorcohort-landing-1212.md` -> 45 (>= 5 required;
  checker run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git29-mirrorcohort-landing-1212.md` -> exit 0, no STALE line
  (`dated=11 oldest=2026-10-13 reference=2026-12-12`; checker run 2026-12-12).
- Stand-down (Done-when 0): path absent and `git log --all` empty for this
  slug at build start (measured 2026-12-12, STUDY note above).
- Squash spot-check (measured 2026-12-12): `adfdcc628796` is an ancestor of
  HEAD; blob `6d9774b56c859c41274f2640451fc9ca65f54c03` identical at
  `adfdcc628796` and HEAD; `git diff adfdcc..HEAD` on the subject file empty.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  00:45:36Z -> 01:40:07Z = 3271 s; 01:40:07Z -> 01:43:04Z = 177 s;
  00:45:36Z -> 01:43:04Z = 3448 s; wave commit span 54 s, note span 55 s;
  cohort lags 177-182 s (n=23, median 180 s, mean 180.0 s).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309
  xfailed in 249.45s` (checker run 2026-12-12).
- READY: branch `burst/t_261212015035c975ec`, sha = tip commit adding this
  file (verify with `git log -1 --oneline` after committing).

## Row handoff note (for row t_261212015035c975ec)

- STUDY (FIRST-GO): ASKS git29 landed-row audit (chain, READY->LANDED,
  squash, ranked lesson) -> BEST reuse-after-audit of the landed subject
  study + git measurement; DATA brief-relayed LANDED 01:43:04Z vs
  git-measured commit 01:40:07Z, cohort lag band 177-182 s (n=23), READY
  second absent (bounds only); PLAN checker runs brief CHECK + freshness +
  full pytest.
- First executable builder step: keep `at` in `burst/supervisor.py:101-105`
  and stamp `commit_at` on LANDED notes, red-then-green (lesson rank 1).
- Only file changed: `studies/git29-mirrorcohort-landing-1212.md` (new).
  The `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/git29-mirrorcohort-landing-1212.md (new)
