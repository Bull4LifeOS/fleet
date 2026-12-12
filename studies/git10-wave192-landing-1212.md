# git10 wave192 landing: row t_261212114909d31bc6 done 2026-12-12T14:42:15Z (B) — a 5-row squash window whose READY sha is not the landed sha

Study date: 2026-12-12
Seat: git10
Slug: studies/git10-wave192-landing-1212.md
Subject row: t_261212114909d31bc6 (git10, `SL-GOAL study git10-wave175-landing-1212 [fill23]`,
cycle175 replacements; board done 2026-12-12T14:42:15Z per this row's brief)
This row: t_261212145058f672bb (git10, SL-GOAL fill4 / cycle192 replacements)

Freeze times, each labelled and never mixed:
subject row filed 2026-12-12T11:49:09Z (D, row-id decode); the subject product's own
measurement freeze 2026-12-12T14:07:06Z (G, stamped inside the landed file, base HEAD
a963a122f71fda5170671d0d5bd1a6746c87bc08 whose committer is 2026-12-12T13:41:37Z, measured
this run); landed squash 2026-12-12T14:40:08Z (G, git this run); board done / LANDED note
2026-12-12T14:42:15Z (B, this row's brief); leader probe 2026-12-12T14:48:40Z with OPEN=0
(B, this row's brief); this row filed 2026-12-12T14:50:58Z (D, row-id decode); this study's
measurement freeze 2026-12-12T16:54:46Z (`date -u`, this run) with repo HEAD
a578f34023ba421cca43e5c79c38cc1c837dca77 (committer 2026-12-12T15:40:04Z, G this run).
The board is not in this clone, so no board clock is recomputed; every hub instant is
either quoted from this row's brief with the label B, decoded from the row id with the
label D, or named absent.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit and not part of this row's work.
The commit for this row stages exactly one path, this file, so the committed diff
lists one file (done-when 2). In-tree precedent
`studies/git10-wave175-landing-1212.md:19-23` (same harness edit, same one-path
commit).

Stand-down (done-when 0), measured 2026-12-12T16:54:46Z before any edit: the slug
`studies/git10-wave192-landing-1212.md` was absent (`ls` no such file), no commit
in any ref names that path (`git log --all -- <path>` = 0), and no file in the
worktree mentions `wave192` (`grep -rl wave192 .` = no hit). No sibling row landed
this slug first, so nothing is stood down and this file owns the subject row.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git10's just-landed row t_261212114909d31bc6 end to end on labelled
  clocks - filing (D) -> the seat's branch commit and claim/SEEN -> READY at/by/sha
  -> the landed squash -> the board LANDED note - give the LANDED sha, bracket
  READY->LANDED instead of inventing a READY second, decide first-try vs FIX-rounds,
  decide whether any brief-404 / mirror leg touched this row, test which landing
  shape the row has (lander squash vs seat push) because it decides whether the
  READY sha and the LANDED sha are the same object, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources in threshold; ranked conclusion; only
  this file in git status; brief CHECK >= 5; READY carrying branch/sha + CHECK.
- BEST: reuse-after-audit of what already fixes the method. The sibling studies of
  the same window (`studies/git46-wave175-landing-1212.md`,
  `studies/git19-wave175-landing-1212.md`, `studies/git30-wave174-landing-1212.md`)
  bracket READY->LANDED and read the wave's commit->done band from git, never from
  note text; `studies/git7-wave196-landing-1212.md` adds the sha-pairing discipline
  for a row whose READY sha and landed sha differ. What no prior file holds: (a) the
  author-identity test that separates a lander squash from a pushed branch tip,
  measured here on 153 burst refs plus a same-day seat-push landing; (b) the use of
  the product file's own measurement freeze as the READY upper bound, which tightens
  this row's bracket 5x over filing; (c) the `--date=format:'...Z'` clock trap that
  mis-stamps this repo's committer times by 5 h.
- DATA: measured 2026-12-12 in this clone unless labelled. Landed squash
  6179e25c9430df270444739f13cc6a32da4dea49, author and committer `B4L Fleet
  <fleet@b4l.invalid>`, committer 2026-12-12T14:40:08Z, 1 file +490
  (`studies/git10-wave175-landing-1212.md`), tree
  cf87e4166ec8f96a132cb0e5eeba780f47e65359, parent 8c062606f8f629f5e0f9dd1657ee26c496a32832
  (git46's row squash, 14:40:03Z), blob
  d09ae23d564ea7bedb15154914e8a7a6063382eb byte-identical at the squash and at HEAD,
  exactly 1 commit in all refs touches that path, `git merge-base --is-ancestor
  6179e25 HEAD` exit 0. Window chain `git log --first-parent` 14:39:58Z-14:40:18Z,
  5 commits. Claim/SEEN/READY instants, the READY `by` and the READY sha12 are
  absent from this clone (239 refs, none names the subject row) and are named
  absent, never filled. Brief (B): done 14:42:15Z, probe 14:48:40Z OPEN=0, wave
  done window 14:42:10Z-14:42:20Z over 5 rows, scoped landed >=853 (cycle192).
- PLAN: (1) stand-down check (done); (2) evidence table with a label per cell and
  every leg recomputed with stdlib `datetime`; (3) squash verification (subject,
  stat, blob identity, ancestry, single path commit); (4) landing-shape test by
  author identity against the seat-authored burst tip population and one same-day
  seat-push landing; (5) wave window band and order concordance; (6) freeze state:
  the 3 READY rows, the BURST pools, the git15 requeue, each as B plus whatever is
  live-measurable in git; (7) >=5 dated sources; (8) ranked lessons, first first;
  (9) checker sub-agent re-runs the brief CHECK, freshness and the full suite.
- DONE-10/10: evidence table with timestamps and the LANDED sha verified from git;
  READY->LANDED shipped as the bracket (127 s, 2109 s] with both bounds and the
  reason for each; first-try verdict stated at the git-visible level with the
  invisible-FIX limit named; landing shape decided by author identity, not assumed;
  the mirror/404 leg decided as "none for this row, pool not checkable"; band quoted
  as n=4 with the un-allocated 5th flip excluded; freeze state cited with B labels
  and live seat activity kept separate from row verdicts; >=5 dated sources; ranked
  conclusion with the first item a code fix; brief CHECK, freshness exit 0 and the
  full-suite last line recorded; committed diff shows only this file.

## Question

Subject row t_261212114909d31bc6 is git10's own fill23 (cycle175 replacements) row and
one of five rows the burst_lander applied in the 2026-12-12T14:39:58Z-14:40:18Z squash
window, flipping the board at 14:42:10Z-14:42:20Z and zeroing the four seats this
brief names (leader probe 14:48:40Z: OPEN=0 each). What is repo-provable about its
note chain, what is READY->LANDED (exact or only bounded), was it first-try, did any
brief-404 / mirror leg touch it, and which landing shape did it take - a lander squash
whose READY sha is a different object, or a pushed branch tip whose shas match?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** the landed squash 6179e25 and its stat, tree, parent,
  blob and ancestry, measured this run; the 5-commit first-parent window; the author
  email populations of the main chain (1375 `B4L Fleet`, 9 `bull4lifeb4l-wq`, 2
  `engine`, 1 `deneb`) and of the 199 measured burst branch tips (all seat-authored,
  `gitN@b4l.invalid`); the same-day seat-push landing 0d1fa05 and its retained ref;
  post-probe seat activity for git34/git22/git27/git15; repo HEAD at this study's
  freeze.
- **Brief-relayed (label B):** board done 2026-12-12T14:42:15Z for the subject row,
  the done window 2026-12-12T14:42:10Z-14:42:20Z (5 rows), the leader probe
  2026-12-12T14:48:40Z with OPEN=0, the 3 READY rows (git34, git22, git27), the 23
  mirror-404 and 11 rc125/rc1/rc0 claimed-stuck BURST rows, the 7 HELP7-released todo
  rows, the git15 fill2 requeue to todo 2026-12-12T14:46:23Z, and scoped landed
  >=853 (cycle192). No board file in this clone carries them, so they are quoted,
  never recomputed.
- **Gate-coded (label G-code):** a landable state needs a SEEN note before the newest
  READY, no FIX after it, and the READY naming the branch head
  (`superleader/land_gate.py:126-147`), and the lander lands READY rows, so the
  READY instant is strictly before the squash instant. That ordering is provable;
  the READY second itself is not in this clone.
- **Decoded from the row id (label D):** t_261212114909d31bc6 reads
  2026-12-12T11:49:09Z and t_261212145058f672bb reads 2026-12-12T14:50:58Z. Minting
  is hub-side, so D clocks are inferences and no finding rests on one alone.
- **Absent (named, not filled):** the claim instant, the SEEN and READY instants,
  the READY `by`, the READY sha12, any FIX note text, the subject branch object, and
  git13's done second (its row is not allocated by this brief). Absence bounds
  claims; it is never read as a measured zero.

## Evidence table - subject-row chain (all UTC, labels as above)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row t_261212114909d31bc6 filed (id-stamped) | 2026-12-12T11:49:09Z | 0 (origin) | D: row id |
| E2 | Seat's branch commit carrying the READY (authored git10@b4l.invalid, the seat shape) | absent: no ref names the row (239 refs measured) | — | absent, measured this run |
| E3 | Claim / SEEN / READY instants, READY `by`, READY sha12 | n/p | — | Absent in clone; READY < E5 is G-code (`land_gate.py:126-147`), instants unknown |
| E4 | Subject product's own measurement freeze, stamped inside the landed file, at base HEAD a963a122 (committer 2026-12-12T13:41:37Z) | 2026-12-12T14:07:06Z | 6720 s after E1; 3511 s after a963a122's committer | G: in-file text, HEAD measured this run |
| E5 | Landed squash 6179e25 `SL-GOAL study git10-wave175-landing-1212 [fill23] (burst agent git10, row t_261212114909d31bc6)`, author/committer B4L Fleet, 1 file / +490, parent 8c06260 (git46's row squash, 14:40:03Z), blob d09ae23d, tree cf87e41 | 2026-12-12T14:40:08Z | 6382 s after E1; 1982 s after E4 | G: `git show`/`rev-parse`/`ls-tree` this run |
| E6 | Board LANDED / done flip for the subject row | 2026-12-12T14:42:15Z | 127 s after E5; 10,386 s after E1 | B: this row's brief allocation |
| E7 | Leader probe: OPEN=0 for git10 | 2026-12-12T14:48:40Z | 385 s after E6; 482 s after E5 | B: this row's brief intent |
| E8 | This row t_261212145058f672bb filed (the cycle192 refill, id-stamped) | 2026-12-12T14:50:58Z | 138 s after E7; 498 s after E6 | D: this row id; deltas vs B clocks |
| E9 | This study's measurement freeze: repo HEAD a578f34023ba421cca43e5c79c38cc1c837dca77, committer 2026-12-12T15:40:04Z, `date -u` | 2026-12-12T16:54:46Z | 4006 s after E8; 8271 s after E6 | G: `git show -s HEAD` + `date -u` this run |

Derived legs (recomputed this round with stdlib `datetime`):

- Squash -> board 127 s = 2 min 7 s; filed -> squash 6382 s = 1 h 46 min 22 s;
  filed -> board 10,386 s = 2 h 53 min 6 s. The pre-squash leg is 61.45% of
  filed -> board and is what filled the seat; the squash -> board leg is 1.22%.
- Board -> probe 385 s = 6 min 25 s; probe -> this row filed 138 s = 2 min 18 s
  (D vs B). The comparable cycle175 refill on this same seat was 151 s
  (probe 11:46:38Z -> row filed 11:49:09Z), so the refill cadence is unchanged.
- READY -> LANDED: **bracketed, not a point value.** Lower bound: the lander lands
  READY rows and the READY note names the branch head it lands
  (`land_gate.py:126-147`), so READY precedes the squash and READY -> done >
  127 s. Upper bound: the product's own in-file freeze (E4) is the seat's last
  measured work before the READY note was posted, so READY -> done <= 2109 s =
  35 min 9 s. Bracket: **127 s < READY -> LANDED <= 2109 s**; the remaining
  uncertainty is the whole READY -> squash leg, up to 1982 s. Quoting 127 s as the
  "READY wait" would invent a READY second at the squash instant.
- First-try verdict: **first-try at the git-visible level, not first-try proven.**
  `git log --all --grep=t_261212114909d31bc6` returns exactly one commit (E5) and
  no FIX-shaped or rebase commit for this row exists in this clone. A hub-side FIX
  that left no commit would be invisible here, so "no FIX" is an evidence
  statement, not a hub fact.
- Brief-404 / mirror verdict: **none named for this row; the pool's lag is
  unmeasurable, not zero.** This row's brief was readable this run; the same brief
  reports 23 mirror-404 and 11 rc125/rc1/rc0 claimed-stuck rows without row ids, so
  nothing about their lag is claimed here either way.

## Squash verification (done here, not taken from the brief)

- Subject names the seat and the row id; the stat is exactly one file,
  `studies/git10-wave175-landing-1212.md`, 490 insertions, 0 deletions.
- Blob identity: the squash tree carries the file as blob
  d09ae23d564ea7bedb15154914e8a7a6063382eb and `git rev-parse HEAD:<path>` returns
  the same blob, with `git diff 6179e25 HEAD -- <path>` empty. The landed bytes
  survive on main; exactly 1 commit in all refs touches that path, so no later edit
  or Feed deletion touched this product.
- Ancestry: `git merge-base --is-ancestor 6179e25 HEAD` exit 0, and
  `git merge-base --is-ancestor a963a122 1f52054` exit 0, so the window applies
  from the base HEAD the subject row itself measured (E4) - the window is one
  contiguous first-parent run above that base, not a rebase of it.
- Parent chain: E5's parent is git46's row squash (8c06260, 14:40:03Z), so this
  row is the 3rd of the 5-commit contiguous run 14:39:58Z-14:40:18Z. The run's
  commits are interleaved with no non-cohort commit: all 5 are allocated study
  rows.
- The subject branch object is absent (239 refs, no hit for the row id), so no
  READY-tree -> squash-tree diff is possible here and none is claimed. The landing
  proof is the squash's own subject + stat + blob identity.

## Landing shape: squash or push (measured, not assumed)

This wave's rows do not all land the same way, so the audit tests the shape instead
of assuming one. Measured 2026-12-12 in this clone:

- Main chain authors: 1375 `B4L Fleet <fleet@b4l.invalid>`, 9 `bull4lifeb4l-wq`,
  2 `engine`, 1 `deneb`. Burst branch tips are seat-authored: 199 measured tips over
  153 `origin/burst/*` refs are all `gitN@b4l.invalid` (git10, git11, git12, git13,
  git14, git15, git16, git17, ...).
- All 5 window commits (1f52054, 8c06260, 6179e25, b92c994, 19b9c24) are authored
  `B4L Fleet <fleet@b4l.invalid>` = the lander identity, and none of the four subject
  rows keeps a ref. So for this wave the landed commit is a lander squash: a
  **re-commit whose sha is not the READY branch commit's sha**, and that branch
  object is pruned from this clone. The READY sha12 for row t_261212114909d31bc6 is
  therefore unknown and unquotable here, and the LANDED sha is
  6179e25c9430df270444739f13cc6a32da4dea49.
- The same day carries the other shape: git15's fill2 row t_261212122248f710d1
  landed as 0d1fa05d2167cd70348ccddd42a61f8e523fea8d, authored
  `git15 <git15@b4l.invalid>` - the seat's own identity - on the main chain, and
  `origin/burst/t_261212122248f710d1` still names that same sha
  (`git rev-list --left-right --count ref...0d1fa05` = `0 0`, content diff empty).
  There the READY sha **is** the LANDED sha and the branch object survives.
- Fleet lesson inside this section: an audit that reads the main-chain sha as "the
  READY sha" is right for the push shape and wrong for the squash shape. Both
  shapes occurred on 2026-12-12, so the shape must be tested per row by author
  identity and ref retention before any sha is quoted.

## Wave192 window - the 5-row apply run (G clocks, B done seconds)

Squash window 2026-12-12T14:39:58Z-14:40:18Z = 20 s (5 commits, first-parent,
contiguous, parent of the first is 5dba3bed2219976da84ec16090c7c0008f21eaaf at
14:25:49Z, so the window stands alone above the 14:25 batch). Done window
2026-12-12T14:42:10Z-14:42:20Z = 10 s (B).

| Pos | Seat | Row id | Squash (G) | Board done (B) | commit->done | Full landed sha |
|---|---|---|---|---|---|---|
| 1 | git30 | t_261212113814205b6e | 2026-12-12T14:39:58Z | 2026-12-12T14:42:10Z | 132 s | 1f52054046b2006931eaa7aee98115c40bdf7810 |
| 2 | git46 | t_2612121149348a7b31 | 2026-12-12T14:40:03Z | 2026-12-12T14:42:13Z | 130 s | 8c062606f8f629f5e0f9dd1657ee26c496a32832 |
| 3 | **git10** | **t_261212114909d31bc6** | **2026-12-12T14:40:08Z** | **2026-12-12T14:42:15Z** | **127 s** | **6179e25c9430df270444739f13cc6a32da4dea49** |
| 4 | git13 | t_261212113753b89cd0 | 2026-12-12T14:40:14Z | n/p (not allocated by this brief) | n/p | b92c994dd50a28158b789811c522b7da7430c2fd |
| 5 | git19 | t_26121211491168e104 | 2026-12-12T14:40:18Z | 2026-12-12T14:42:20Z | 122 s | 19b9c241b7f475482f863da7204eec2ac6171ffe |

Band over the 4 allocated rows (n=4): min 122 s, max 132 s, median 128.5 s, mean
127.75 s. Commit gaps 5 s, 5 s, 6 s, 4 s (span 20 s); done gaps 3 s, 2 s, then the
un-allocated git13 gap, then 5 s (span 10 s). Commit order and done order are
concordant for all 4 allocated rows (derived), and commit -> done descends
monotonically with commit position (132 s -> 122 s): it tracks the queue depth in
front of each row, never the seat's own speed.

Comparator from the subject product's own study (B inside that file, G clocks): the
wave175 apply run had 25 allocated flips, a 60 s commit span, a 123 s done span and a
commit -> done band of 171-234 s, median 194 s, mean 201.61 s. So this 5-row window's
mean is 0.63x wave175's, and its done span is 10 s vs 123 s - the landing leg is a
property of wave size and queue depth, not of any seat.

## Freeze state at 2026-12-12T16:54:46Z (this study's freeze)

- **3 READY rows (B at the brief's freeze): git34, git22, git27.** Live-measured at
  this freeze (G, `git log --all --grep="burst agent <seat>" --since 14:48:40Z`):
  each of those three seats has a landing commit after the 14:48:40Z probe, in one
  contiguous first-parent run 2026-12-12T15:10:12Z-15:11:19Z (67 s, 6 commits):
  git34 c8bdb50 15:10:12Z (row t_261212114921d74c7d), git22 6f6ed79 15:10:19Z (row
  t_261212113804d0a7ae), git27 8c049de 15:10:22Z (row t_261212114913925f9b), with
  git16 3aab4fe 15:10:32Z, git6 0e2d52c 15:10:51Z and git7 23d5c15 15:11:19Z. That
  is 1292 s, 1299 s and 1302 s after the probe. It is seat activity for those seats,
  not a verdict on the rows the brief names; the two are not conflated.
- **BURST pools (B): 23 mirror-404 rows and 11 rc125/rc1/rc0 claimed-stuck rows.**
  The brief names no row ids for them, so no clone-side check is attempted and no
  lag or claim is asserted here.
- **HELP7-released (B): 7 todo rows unclaimed, pickup pending.** Evidence only.
- **git15 fill2 row (B): requeued to todo 2026-12-12T14:46:23Z, lease expired,
  AGENT-PULSE re-offered.** Live (G): git15's seat has a landing commit
  0d1fa05d2167cd70348ccddd42a61f8e523fea8d at 2026-12-12T16:44:52Z, whose subject
  names row t_261212122248f710d1 `[fill2]` - 7109 s = 1 h 58 min 29 s after the
  requeue instant, and 15,724 s after that row's own id decode (12:22:48Z). Its
  branch ref survives and equals the landed sha. The identification of that row with
  the brief's "git15 fill2 row" rests on the seat, the fill number and the timing;
  the brief names no row id, so it is labelled an inference, not a measurement.
- **Scoped landed >=853 (cycle192) (B):** quoted, not recomputed. No board export
  exists in this clone, and a commit count is not a scoped-landed count.
- **Seats zeroed by this wave (B, probe 14:48:40Z OPEN=0): git10, git19, git30,
  git46.** Live (G): no ref in this clone names any of those four row ids (239 refs
  measured), consistent with the lander having applied and pruned their branches; the
  inference is labelled and no row verdict is read from it.
- **Main-chain commits after the probe to this freeze (G):** 10 commits, first
  e7b1c4a at 2026-12-12T14:55:38Z (a `burst supervisor: LIVE-COOL` row), last
  a578f34 at 2026-12-12T15:40:04Z (git7's wave196 study). Seats with post-probe
  commits: git7 x3, git6, git34, git27, git22, git16.
- **Repo HEAD at this study's freeze (G):** a578f34023ba421cca43e5c79c38cc1c837dca77,
  committer 2026-12-12T15:40:04Z.

## Findings

**F1 - READY -> LANDED is still a bracket in this wave, and the reason is one named
instrument defect.** For row t_261212114909d31bc6 the value is
127 s < x <= 2109 s, and the whole uncertainty is the READY -> squash leg (up to
1982 s). The defect: `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note`
and drops the board event's own `at`, and `superleader/fleet_aging.py:215`
`_note_time` keeps the newest note time only - so no clone-side reader can produce
a per-note instant for any row. Sibling studies of earlier waves ship the same
bracket; the gap is now four waves old, not new information.

**F2 - The upper bound got 5x tighter for free, because the product file stamps its
own freeze.** The subject product records "this study's freeze 2026-12-12T14:07:06Z
(`date -u`, this run)" inside its own text (E4), which bounds READY above (the READY
note carries that work's CHECK output, so it came later). Filing would have bounded
READY -> done at 10,386 s; the in-file freeze bounds it at 2109 s. The same stamp
also fixes the base the window applied from (a963a122, 13:41:37Z), which the window
chain is verified to sit above.

**F3 - In this landing shape the READY sha and the LANDED sha are different objects,
and that is measurable, not assumed.** All 5 window commits are authored
`B4L Fleet <fleet@b4l.invalid>` while every burst branch tip in this clone is
seat-authored `gitN@b4l.invalid` (199 tips measured over 153 refs), and no ref names
any of the four subject rows. So the landed sha 6179e25 is a lander squash of a
branch commit whose sha is absent from this clone. The same day proves the other
shape exists: git15's fill2 row 0d1fa05 is seat-authored on the main chain and its
branch ref still names that same sha (`0 0` ahead/behind, empty content diff).

**F4 - The landing leg is now faster and it was never a seat property.**
commit -> done mean 127.75 s (n=4, this window) vs 201.61 s (n=23, wave175) =
0.63x; done span 10 s vs 123 s; commit gaps 4-6 s vs 2-5 s. Within this window the
lag falls monotonically with commit position (132 s -> 122 s), and in wave175 it
rose with commit position (171 s -> 234 s, one 1 s inversion). Both readings are the
queue in front of the row; neither is the seat.

**F5 - The refill leg is unchanged in speed, so the zeroed seats were not the
bottleneck.** Probe 2026-12-12T14:48:40Z -> this row filed 14:50:58Z = 138 s,
against 151 s for the comparable cycle175 refill on this same seat (probe
11:46:38Z -> 11:49:09Z). The landing window itself spans 10 s of board flips.

**F6 - First-try-visible; mirror lag absent-not-zero.** Exactly one commit across
all refs names the subject row and none is FIX-shaped, so the verdict is first-try
at the git-visible level. No brief-404 or mirror leg is named for this row and the
brief was readable this run; the 23 mirror-404 and 11 rc125/rc1/rc0 pools are
reported in the same brief without row ids, so their lag is unmeasurable here in
both directions.

**F7 - A clock-labelling trap in this repo's git log, measured in both directions.**
With the literal-Z date spelling, `git log --date=format:'%Y-%m-%dT%H:%M:%SZ'`
prints the committer's *original* offset (-05:00) with a Z label: 6179e25 reads
`2026-12-12T09:40:08Z`, five hours early. The correct UTC is
`2026-12-12T14:40:08Z`, read with `TZ=UTC git log --date=format-local:'%Y-%m-%dT%H:%M:%SZ'`
or with `--date=iso-strict` and an explicit offset conversion. The brief's done
window corroborates the converted reading: a 14:42:10Z-14:42:20Z done window against
commits at 14:39:58Z-14:40:18Z gives a 122-132 s band, while the mislabelled
09:39:58Z-09:40:18Z would put the commits 2-5 h before their own board flips. Any
dated study or audit using the literal-Z spelling mis-stamps every committer clock
in this repo by 5 h.

**F8 - Honest negatives.** (a) Claim/SEEN/READY instants, the READY `by` and the
READY sha12 are absent from this clone (239 refs, no hit for the row id) and are
named absent; every leg touching them is bounded. (b) git13's row landed inside the
same 20 s window but is not allocated by this brief, so its done second is absent
and no n=5 band is claimed - the band is n=4. (c) The three READY rows' post-probe
commits are seat activity, not verdicts on the rows the brief names. (d) The git15
row-identification in the freeze section is an inference from seat + fill number +
timing, since the brief names no row id. (e) No test pins this study file (measured),
so no test was weakened or skipped for this row, and no test was added - this row
changes one markdown file.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill4 brief (t_261212145058f672bb, git10 allocation with row id + done second 14:42:15Z + wave done window 14:42:10Z-14:42:20Z + probe 14:48:40Z OPEN=0 + other-open-row snapshot + scoped landed >=853) | 2026-12-12 | method (2y) | E6/E7; freeze state; F5/F6 |
| S2 | tool: landed squash 6179e25 and window chain 1f52054/8c06260/6179e25/b92c994/19b9c24, measured with `git show`, `git rev-parse`, `git ls-tree`, `git log --first-parent`, `git merge-base --is-ancestor`, `git branch -a`/`for-each-ref`, `git rev-list --left-right --count` in this worktree | 2026-12-12 | tool (60d) | E5; squash verification; window band; F3/F4 |
| S3 | tool: the landed artifact itself, `studies/git10-wave175-landing-1212.md` as committed at E5 (its in-file freeze 2026-12-12T14:07:06Z and base HEAD a963a122; its own wave175 band 171-234 s, median 194 s, mean 201.61 s) | 2026-12-12 | tool (60d) | E4; READY upper bound; comparator band; F1/F2 |
| S4 | tool: author-identity populations - main chain (1375 `B4L Fleet`, 9 `bull4lifeb4l-wq`, 2 `engine`, 1 `deneb`) vs 199 burst branch tips (all seat-authored), plus the same-day seat-push landing 0d1fa05 with its retained ref | 2026-12-12 | tool (60d) | Landing-shape section; F3 |
| S5 | tool: post-probe seat activity for git34, git22, git27, git15 measured with `git log --all --grep="burst agent <seat>" --since 2026-12-12T14:48:40Z` and `TZ=UTC --date=format-local` | 2026-12-12 | tool (60d) | Freeze state; F5-adjacent evidence |
| S6 | tool: `superleader/land_gate.py` decide gate (SEEN before the newest READY, no FIX after, READY names the branch head it lands) | 2026-12-12 | tool (60d) | E3 ordering bound; READY lower bound |
| S7 | tool: `burst/supervisor.py` `notes_of` (drops the event `at`) and `superleader/fleet_aging.py` `_note_time` (newest note time only) | 2026-12-12 | tool (60d) | F1 instrument defect |
| S8 | tool: sibling studies of the same and adjacent windows - `studies/git46-wave175-landing-1212.md`, `studies/git19-wave175-landing-1212.md`, `studies/git30-wave174-landing-1212.md` (bracketed READY->LANDED, wave band on git clocks), `studies/git7-wave196-landing-1212.md` (README sha vs landed sha pairing), `studies/git10-wave175-landing-1212.md` (the subject product, same seat and wave method) | 2026-12-12 | tool (60d) | Boundary labels; method; E4 comparator |
| S9 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference-date rule) | 2026-12-12 (in tree) | tool (60d) | Source classification; CHECK section |

In-threshold dated sources: S1-S9 = 9 (>= 5 required), all dated 2026-12-12 and
inside the 60-day tool threshold at the 2026-12-12 reference date.

## Proven math (any age, not counted above)

- Arithmetic on labelled clocks: squash -> board 127 s = 2 min 7 s; filed -> squash
  6382 s = 1 h 46 min 22 s; filed -> board 10,386 s = 2 h 53 min 6 s; in-file
  freeze -> board 2109 s = 35 min 9 s; board -> probe 385 s = 6 min 25 s; probe ->
  this row 138 s = 2 min 18 s; pre-squash share of filed -> board 6382/10,386 =
  61.45%; squash -> board share 127/10,386 = 1.22%; READY bracket 127 s < x <= 2109 s
  with the 1982 s READY -> squash leg as the whole uncertainty.
- Band statistics on n=4 sorted lags {122, 127, 130, 132}: min 122, max 132, median
  (127+130)/2 = 128.5, mean 462/4 = 127.75. Comparator n=23: min 171, max 234,
  median 194, mean 201.61 (quoted from the subject product's own study, not
  recomputed here - its raw 23 lags are not all in this clone).
- Little's law: one lander pass serving the READY queue makes each row's
  commit -> done grow with the depth in front of it; the measured monotone fall
  132 s -> 122 s across commit positions 1-5 is that queue, and the mean 127.75 s is
  a property of the pass, not of git10.
- Wave-size effect: 5 commits / 20 s apply span vs 25 commits / 60 s apply span
  (wave175), and 10 s vs 123 s done spans; the done span is roughly proportional to
  the number of flips in the pass (2 s per flip here, ~5 s per flip in wave175).
- Rule of three: with one wave192 apply pass (n=4 allocated flips) no rate and no
  distribution is stated; the band is one observation on one pass.

## Ranked conclusion (first = do first)

1. **R1 - Fix the note reader so READY -> LANDED becomes a point value, not a
   bracket.** Keep the board event's `at` in `notes_of` (`burst/supervisor.py:102-106`)
   and add a first-note-per-family reducer beside `_note_time`
   (`superleader/fleet_aging.py:215`), or have the audited row's brief relay the
   READY second and sha12 the way the wave196 brief did for git7. Until one of
   those lands, every wave audit ships a bracket (this row: 127 s < x <= 2109 s) and
   up to 1982 s of real READY wait per row stays invisible to the fleet.
2. **R2 - Make the seat's last measurement freeze stamp inside the product file a
   required field of any study row, and use it as the READY upper bound.** It
   tightened this row's bracket from 10,386 s to 2109 s (5x) at zero extra cost and
   simultaneously fixed the base commit the wave applied from.
3. **R3 - Grade a landing wave on both legs, on wave size, never on a seat.**
   Landing leg: commit -> done mean 127.75 s (n=4) vs 201.61 s (n=23) and a 10 s vs
   123 s done span. Refill leg: probe -> row filed 138 s vs 151 s. Report the wave's
   n and apply span beside any latency, and keep the un-allocated 5th flip out of
   the band (this window's band is n=4, not n=5).
4. **R4 - Test the landing shape per row before quoting any sha.** Lander squash:
   main-chain author is the fleet identity, READY sha != LANDED sha, branch pruned
   (all 4 subject rows here). Seat push: main-chain author is the seat identity,
   READY sha == LANDED sha, branch ref retained (git15's fill2 row, 0d1fa05, same
   day). An audit that assumes either shape mis-pairs a sha on the other.
5. **R5 - Use a UTC-safe git date spelling in every dated study, and never the
   literal-Z one.** `TZ=UTC git log --date=format-local:'%Y-%m-%dT%H:%M:%SZ'` or
   `--date=iso-strict` with an explicit offset conversion. The literal-Z spelling
   mis-stamps this repo's committer times by 5 h (F7) and would silently corrupt
   every UTC clock in a dated study or an audit.
6. **R6 - Keep first-try and mirror verdicts at the level the evidence reaches.**
   "First-try at the git-visible level" with the invisible-FIX limit named; "no
   mirror lag for this row" with the brief's readable state recorded, and the two
   un-named pools (23 mirror-404, 11 rc125/rc1/rc0) left unmeasured rather than
   called zero.

## FILES

- studies/git10-wave192-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

Check: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave192-landing-1212.md`
-> `61`, exit 0 (>= 5 required by done-when 1).
Check: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git10-wave192-landing-1212.md`
-> exit 0, `dated=13 oldest=2026-12-12 reference=2026-12-12`; same exit 0 without `--today`.
Check: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 82.94s (0:01:22)`,
exit 0 (checker sub-agent run, 2026-12-12, in this worktree).
Check: `git status --porcelain` after this commit -> only the pre-existing
` M opencode.json` harness line; the committed diff lists exactly one path, this file
(done-when 2).
READY burst/t_261212145058f672bb studies/git10-wave192-landing-1212.md; LANDED sha of
the audited row 6179e25c9430df270444739f13cc6a32da4dea49; branch sha and CHECK output
in the row note for this commit; branch pushed by the supervisor.