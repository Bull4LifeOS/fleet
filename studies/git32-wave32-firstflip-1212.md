# First flip of the 25-wave: git32's row `t_261212034058a4668c` — 2026-12-12

Slug: `git32-wave32-firstflip-1212` · Date: 2026-12-12 · Seat: git32 · This row: `t_261212043102c6fab2`
Subject row: `t_261212034058a4668c` (`SL-GOAL study git32-wave29-landing-1212 [fill24b]`,
brief-stated done 2026-12-12T04:26:47Z — the FIRST flip of the 25-row wave)

FILES: studies/git32-wave32-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git32-wave32-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git32-wave32-firstflip-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git32-wave32-firstflip-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T04:30:34Z (OPEN=0 for each allocated
  seat, brief tier B, 227 s after the subject LANDED second); clone HEAD freeze =
  `f4ea304727ec` at 2026-12-12T04:53:05Z (git, tier G). Every count below is true
  only at its stated freeze; brief context at the probe (11 READY rows awaiting
  verdicts; git15 WORKFLOW-PATCH proof landed with orchestrator resume pending,
  evidence only; 7 HELP-blocked rows still blocked, with separate blocked rows for
  the git13/git21/git28/git29 seats) is tier B at 2026-12-12T04:30:34Z and is not
  re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill22 git32 allocation: audit the just-landed row
  `t_261212034058a4668c` (brief-stated done 2026-12-12T04:26:47Z, FIRST flip of
  the 25-row wave brief-stated 2026-12-12T04:26:47Z-04:27:41Z): reconstruct its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, and check brief-404/mirror
  lag. Deliverable: this one file — evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git32-wave29-landing-1212.md` (the very file the subject row landed,
  commit `eef03fdcb580`, 2026-12-12T04:24:18Z) already fixed the blob-proof,
  distinction-table and stage-duration forms;
  `studies/git42-firstflip-1212.md` (2026-12-12) owns the first-flip wave-order
  test; `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors.
  This study replays only the subject row's git identity and wave position, and
  re-tests first-flip at n=22 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (2026-12-12T04:53:05Z). Subject
  landed commit `eef03fdcb5804476e064b82ec24074829a95aee4`: resolves, ancestor
  of HEAD, subject names git32 + `t_261212034058a4668c`, 1 file
  (`studies/git32-wave29-landing-1212.md`, 291 insertions), parent
  `3adb38101f92` (2026-12-12T04:14:26Z, pre-wave HEAD); git stamp
  `2026-12-11T23:24:18-05:00` converts to 2026-12-12T04:24:18Z (G);
  `git log --all --grep=t_261212034058a4668c` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `7e0da1e1ed1a23dbab4f6355aa2c2107c1caf7ff` (G). Hub LANDED second
  2026-12-12T04:26:47Z, wave window, probe and the other 21 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself
  (`studies/git32-wave29-landing-1212.md:7-63`) and in
  `studies/git42-firstflip-1212.md:26-76`.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 25 wave commits the same way and join the 22 allocated brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=22, plus the 3 unallocated git commits); (6) FIX/first-try reading against
  the brief (no FIX named for this row; separate blocked rows for git13/git28/
  git29 seats are distinct rows); (7) ranked conclusion, sources, CHECK +
  freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave32-firstflip-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `eef03fdcb580`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git32's row the first flip of the 25-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T04:26:47Z?
Three sub-questions decide it: (a) does a git commit naming git32 +
`t_261212034058a4668c` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave32 (cycle138), while the subject commit and its file say wave29, and the
other landed files in the same block say wave28/wave30 or SL-PLAN. Identity
below is therefore paired by row id in the commit subject, never by wave label
and never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git32-wave29-landing-1212.md` (this seat, commit `eef03fdcb580`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 7-63), blob-equality proof, tapered-lag split, distinction table for successive git32 rows | It audits its own subject row (wave25-study row, landed 2026-12-12T03:29:23Z hub), not its own landing at 2026-12-12T04:26:47Z |
| `studies/git42-firstflip-1212.md` (git42, commit `fc96b6a1cf25`, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, sub-batch lag reading, READY bounds discipline | Different wave (02:12:49Z-02:13:47Z hub, 2026-12-12) and n=24 allocated; this wave's head row and n=22 re-test are new |
| `studies/git32-wave25-landing-1212.md` (git32, 2026-12-12) | Row-id creation decode (`t_YYMMDDHHMMSS...`), two-clocks rule, READY n=0 there | Subject-of-subject history only; cited for the decode rule, not re-audited |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git32 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_26121201331887afee (subject-of-subject) | 2026-12-12T01:33:18Z | `studies/git32-drain18-landing-1212.md` | `02e686ebcb7e` 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z (last flip of its wave) |
| t_261212022427e95c06 (subject of the wave29 study) | 2026-12-12T02:24:27Z | `studies/git32-wave25-landing-1212.md` | `6533d20d71a4` 2026-12-12T03:25:35Z | 2026-12-12T03:29:23Z (pos 14, tier B) |
| **t_261212034058a4668c (subject of this study)** | **2026-12-12T03:40:58Z** | **`studies/git32-wave29-landing-1212.md`** | **`eef03fdcb580` 2026-12-12T04:24:18Z** | **2026-12-12T04:26:47Z (FIRST flip, tier B)** |
| t_261212043102c6fab2 (this fill22 row) | 2026-12-12T04:31:02Z | `studies/git32-wave32-firstflip-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 43-77 minutes; the subject
row's own file is the audit of the previous git32 row, not of itself. The last
row's filing decode (2026-12-12T04:31:02Z, tier G-derived) is 28 s after the
brief probe second (tier B) — the refill row follows the zeroing probe, it
does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212034058a4668c` (row-id decode `261212034058`) | 2026-12-12T03:40:58Z | G (decode; house decode in `studies/git32-wave25-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 7-63 of `studies/git32-wave29-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*034058a4668c*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `eef03fdcb5804476e064b82ec24074829a95aee4`, subject names git32 + row, 1 file (`studies/git32-wave29-landing-1212.md`, 291 insertions), parent `3adb38101f925b8d5d70d241877b344a4ad45d96` | committer 2026-12-12T04:24:18Z (`2026-12-11T23:24:18-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `f4ea304727ec`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `7e0da1e1ed1a23dbab4f6355aa2c2107c1caf7ff` at `eef03fdcb580` == blob at HEAD `f4ea304727ec` | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T04:26:47Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 149 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (its git13/git28/git29 blocked rows are separate rows, tier B) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T04:53:05Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill22 brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git32 | 2026-12-12T04:30:34Z, 227 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill22 study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T03:40:58Z -> 04:24:18Z | 2600 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 04:24:18Z -> 04:26:47Z | 149 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 03:40:58Z -> 04:26:47Z | 2749 s | 149 s is ~5% of the total |
| READY -> hub LANDED | READY at n/p -> 04:26:47Z | >149 s and <=2749 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 04:26:47Z -> 04:30:34Z | 227 s | B clocks |

## Wave-order test — does first flip track commit order? (D, n=22 allocated)

Replayed 2026-12-12 at HEAD `f4ea304727ec`: the block after pre-wave parent
`3adb38101f92` is 25 commits (2026-12-12T04:24:18Z-04:25:00Z, span 42 s, tier G,
converted from -05:00 stamps); every allocated row below resolves to exactly
one `--all --grep` commit, an ancestor of HEAD (verified for all 22, tier G),
naming its seat + row and landing exactly one studies file, except the three
unallocated commits noted. Hub LANDED seconds are brief tier B; lags are
derived (D). Commit shas shown truncated to 12; full subject sha in row 6
above.

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | **git32** | **eef03fdcb580** | **2026-12-12T04:24:18Z** | **2026-12-12T04:26:47Z** | **149** |
| 2 | git28 | 8e9677b4184f | 2026-12-12T04:24:20Z | 2026-12-12T04:26:49Z | 149 |
| 3 | git45 | 54610a3ac622 | 2026-12-12T04:24:23Z | 2026-12-12T04:26:52Z | 149 |
| 4 | git38 | 43a710ae7098 | 2026-12-12T04:24:25Z | 2026-12-12T04:26:54Z | 149 |
| 5 | git31 | 10432f788464 | 2026-12-12T04:24:27Z | 2026-12-12T04:26:57Z | 150 |
| 6 | git39 | 95fc788ee170 | 2026-12-12T04:24:28Z | 2026-12-12T04:26:59Z | 151 |
| 7 | git13 | dbef623261f5 | 2026-12-12T04:24:30Z | 2026-12-12T04:27:01Z | 151 |
| 8 | git43 | cf96fd002011 | 2026-12-12T04:24:31Z | 2026-12-12T04:27:03Z | 152 |
| 9 | git49 | ff3039e403dc | 2026-12-12T04:24:33Z | 2026-12-12T04:27:07Z | 154 |
| 10 | git50 | 4890b430ebe5 | 2026-12-12T04:24:35Z | 2026-12-12T04:27:09Z | 154 |
| 11 | git8 (PLAN, unallocated) | f3920975ff9d | 2026-12-12T04:24:37Z | n/p in allocation | — |
| 12 | git44 | fad9ff4e5aef | 2026-12-12T04:24:38Z | 2026-12-12T04:27:14Z | 156 |
| 13 | git2 (unallocated) | cf2d564018d6 | 2026-12-12T04:24:40Z | n/p in allocation | — |
| 14 | git9 (PLAN, unallocated) | ab61862c2769 | 2026-12-12T04:24:41Z | n/p in allocation | — |
| 15 | git26 | cad1420e865e | 2026-12-12T04:24:43Z | 2026-12-12T04:27:20Z | 157 |
| 16 | git11 | 9b8a6fe7bcc3 | 2026-12-12T04:24:45Z | 2026-12-12T04:27:22Z | 157 |
| 17 | git40 | 90e104939f7c | 2026-12-12T04:24:46Z | 2026-12-12T04:27:25Z | 159 |
| 18 | git30 | b08d92ba955b | 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z | 159 |
| 19 | git27 | b9cc0787b66a | 2026-12-12T04:24:50Z | 2026-12-12T04:27:29Z | 159 |
| 20 | git46 | e762be171e6b | 2026-12-12T04:24:52Z | 2026-12-12T04:27:31Z | 159 |
| 21 | git25 | f1afd6ccb7ca | 2026-12-12T04:24:53Z | 2026-12-12T04:27:33Z | 160 |
| 22 | git35 | 3a34c2609f4d | 2026-12-12T04:24:55Z | 2026-12-12T04:27:35Z | 160 |
| 23 | git29 | 3035305c6ebf | 2026-12-12T04:24:56Z | 2026-12-12T04:27:37Z | 161 |
| 24 | git12 | e3556857f259 | 2026-12-12T04:24:58Z | 2026-12-12T04:27:39Z | 161 |
| 25 | git23 | 8cf267b4dfc5 | 2026-12-12T04:25:00Z | 2026-12-12T04:27:41Z | 161 |

Readings (D, G order vs B order):

1. **First on both clocks.** Git topological order over
   `3adb38101f92..8cf267b4dfc5` is 25 commits (2026-12-12T04:24:18Z-04:25:00Z,
   span 42 s); git32 `eef03fdcb580` is the first commit, its parent is the
   pre-wave HEAD `3adb38101f92`, and its hub second 04:26:47Z is the first of
   the 22 allocated. Git order and hub order agree seat-for-seat for all 22
   allocated rows (231/231 concordant pairs, D).
2. **The 3 unallocated commits are named, their hub seconds are not.**
   git8-PLAN `f3920975ff9d` (pos 11, 2 files under `docs/next_rows/`),
   git2-wave30 `cf2d564018d6` (pos 13) and git9-PLAN `ab61862c2769` (pos 14,
   1 file under `docs/next_rows/`) sit inside the block (all tier G) but the
   fill22 allocation gives no hub second for any of them. So the honest claim
   is "1st of 22 allocated (hub, B) and 1st of 25 commits (git, G)" — never a
   bare "1st of 25" on the hub clock. The allocated hub gaps widen exactly
   where the unallocated commits sit (5 s between pos 10-12; 6 s between
   pos 12-15, across two unallocated commits), consistent with hub flips for
   them at n/p seconds, but consistency is not a timestamp: no lag is
   assigned to those three rows.
3. **The lag drifts up, monotonically.** Allocated lags run 149 s (pos 1-4)
   to 161 s (pos 23-25), mean 155.3 s, median 156.5 s (n=22, D). The head
   seat's 149 s is the joint-shortest lag in the wave, and the drift (+12 s
   across the block) is the opposite sign to the predecessor wave's taper
   (232 s -> 200 s falling, `studies/git32-wave29-landing-1212.md`, 2026-12-12).
   One median (156.5 s) describes no actual row at the block ends; quote the
   range and direction, or split by segment.
4. **Hub span vs git span.** Allocated hub span 54 s
   (04:26:47Z-04:27:41Z, gaps 2-6 s, median 2 s, D) vs git span 42 s over
   25 commits (gaps uniformly 1-3 s, D). The hub clock is the slower, wider
   clock here; the git clock is dense and regular (max gap 3 s). Position is
   evidence (231/231 concordance), spacing is not identity.
5. **Boundaries are clean.** Pre-wave quiet: parent `3adb38101f92` at
   2026-12-12T04:14:26Z, 592 s before the block's first commit (tier G). Next
   block starts 2026-12-12T04:39:18Z, 858 s after this block's last commit
   (tier G) — a separate cohort, see Finding 6.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `eef03fdcb580` is the only commit in all refs naming
   `t_261212034058a4668c`, is an ancestor of HEAD `f4ea304727ec`, lands exactly
   the allocated file (291 insertions), its blob equals HEAD's blob
   `7e0da1e1ed1a`, and it is the first commit after pre-wave parent
   `3adb38101f92` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T04:26:47Z is tier B and is paired by row id, never by the 149 s
   clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave32/cycle138; the subject commit says wave29; block-mates say
   wave28/wave30/SL-PLAN (all tier G subjects, 2026-12-12). Any join on wave
   name pairs the wrong commits into this census. The row id in each commit
   subject is the only key that survives (subject pair: brief hub second
   04:26:47Z <-> commit `eef03fdcb580` via `t_261212034058a4668c`, tier B+G).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (149 s, 2749 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 149 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's blocked rows for the
   git13/git28/git29 seats are separate rows (tier B) and say nothing about
   these landed rows. The honest verdict is "no FIX round evidenced at the
   2026-12-12T04:53:05Z freeze", with filed->commit (2600 s, D) as context,
   not proof. Brief-404/mirror lag for the subject row is likewise NIC
   (evidence row 10); this fill22 brief was readable at claim, which proves
   nothing about the subject row's mirror state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-11T23:24:18-05:00 local but converts to 2026-12-12T04:24:18Z UTC —
   before conversion it appears to predate its own filing (03:40:58Z) by
   hours. Convert before any date join, or the head commit lands in the
   wrong day and the wave's git order inverts against its parent.
6. **The 11 READY rows at the probe are a separate, next block — corroborated
   in git, distinct from this wave.** The brief states 11 READY rows still
   awaited verdicts at its freeze (tier B, probe 2026-12-12T04:30:34Z). In
   git they land as an 11-commit block 2026-12-12T04:39:18Z-04:39:35Z
   (positions 26-36 after `3adb38101f92`, tier G), starting 858 s after this
   wave's last commit. Counting main commits `3adb38101f92..f4ea304727ec`
   reconciles exactly: 25 (this wave) + 11 (READY block) + 1 (Feed HEAD
   `f4ea304727ec`) = 37. None of those eleven rows is the subject row;
   merging the blocks would corrupt both censuses, exactly as the
   predecessor wave's 7-row block warned (2026-12-12).

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again: for the head row on
   2026-12-12 every note leg is NIC forever from clone evidence,
   READY->LANDED is only bounded (149 s, 2749 s], and first-try cannot be
   separated from a retry.
2. **Join waves by row id, never by wave label.** Brief wave32, subject-file
   wave29 and block-mate wave28/wave30 names (2026-12-12) disagree inside one
   landing block; the commit-subject row id is the only stable key. Print
   both labels beside any wave claim, or the census silently mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `7e0da1e1ed1a`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 149-161 s, rising) as READY->LANDED time.
5. **Report wave lags as range + direction, not one median.** Here 149->161 s
   monotonically rising (n=22, mean 155.3 s, median 156.5 s, 2026-12-12)
   while the predecessor wave fell 232->200 s. A single median across either
   drift describes no actual end row; segment the block (here pos 1-4:
   149 s; pos 23-25: 161 s) before quoting speed.
6. **Keep READY-block landings in their own census.** A block that lands 858 s
   after the wave (here 2026-12-12T04:39:18Z, tier G) is a different cohort
   from the wave before it; counting them together inflates wave size and
   corrupts every lag and concordance computed from it.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill22 brief `t_261212043102c6fab2` (git32 allocation: done 2026-12-12T04:26:47Z first flip; 25-flip window 04:26:47Z-04:27:41Z; 22 allocated done seconds; probe 04:30:34Z; 11 READY rows awaiting verdicts; git15 evidence note; separate blocked rows git13/git28/git29) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (25-commit wave `3adb38101f92..8cf267b4dfc5`; 22 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic; 11-commit next block) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `eef03fdcb5804476e064b82ec24074829a95aee4` (`studies/git32-wave29-landing-1212.md`, 291 insertions, embedded STUDY note lines 7-63) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git42-firstflip-1212.md` (git42 first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer, READY bounds discipline) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git32-wave25-landing-1212.md` (row-id decode rule, two-clocks rule, evidence-table form) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule, line 23; FIRST-GO STUDY-note requirement, line 12) | 2026-12-10 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC/n/p) wherever graded above; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, blocked-row notes) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and
  every D lag using it must be re-issued, not patched silently.
- The filed->commit leg (2600 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=22 allocated order tests but n=1 head row: the order/lag
  readings rest on n=22 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 3 unallocated flips' hub seconds (git8-PLAN `f3920975ff9d`, git2
  `cf2d564018d6`, git9-PLAN `ab61862c2769`) are n/p in the allocation; if any
  were in fact flipped before git32 on the hub clock, reading 2's disclaimer
  is the only protection — the git-clock first position (G) would still
  stand. The widened hub gaps where they sit are consistency, not proof.
- Wave-name drift (brief wave32 vs file wave29, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.

## FILES

studies/git32-wave32-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave32-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave32-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212043102c6fab2`; tip sha on the row note (supervisor pushes).
One new file: `studies/git32-wave32-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
