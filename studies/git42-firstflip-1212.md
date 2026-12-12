# First flip of the 25-wave: git42's wave18proof row `fc96b6a1cf25` — 2026-12-12

Slug: `git42-firstflip-1212` · Date: 2026-12-12 · Seat: git42 · This row: `t_261212022440f2a8fe`
Subject row: `t_261212013327a15f12` (`SL-GOAL study git42-wave18proof-landing-1212 [fill17]`,
brief-stated done 2026-12-12T02:12:49Z — the FIRST flip of the 25-row wave)

FILES: studies/git42-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git42-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git42-firstflip-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git42-firstflip-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T02:24:04Z (OPEN=0 for this seat,
  brief tier B, 675 s after the subject LANDED second); clone HEAD freeze =
  `a6c08562fa2b` at 2026-12-12T02:53:28Z (git, tier G). Every count below is true
  only at its stated freeze; brief context at the probe (30 READY rows awaiting
  verdicts, git15 paused, 7 HELP-blocked) is tier B at 2026-12-12T02:24:04Z and
  is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git42's just-landed row `t_261212013327a15f12` (brief-stated done
  2026-12-12T02:12:49Z, FIRST flip of the 25-row wave brief-stated
  2026-12-12T02:12:49Z-02:13:47Z): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED
  latency and first-try vs FIX-rounds, and verify the lander's squash sha
  in-clone instead of assuming equivalence. Deliverable: this one file — evidence
  table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. This seat's own predecessor study
  `studies/git42-wave18proof-landing-1212.md` (the very file the subject row
  landed, commit `fc96b6a1cf25`, 2026-12-12T02:09:18Z) already fixed the
  PASS-ID/PARTIAL-NOTE tiers, the two-clock warning and the embedded STUDY-note
  shape; `studies/git9-first-flip-1212.md` (2026-12-12) owns the first-flip
  stage-table method at n=23 and `studies/git37-wave25-landing-1212.md`
  (2026-12-12) owns the land_gate legs. This study replays only the subject
  row's git identity and wave position, and re-tests first-flip at n=24
  allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (2026-12-12T02:53:28Z). Subject
  landed commit `fc96b6a1cf25d2bded2317ee59f9d9bffd764b94`: resolves, ancestor
  of HEAD, subject names git42 + `t_261212013327a15f12`, 1 file
  (`studies/git42-wave18proof-landing-1212.md`, 186 insertions), parent
  `73d19559f212` (2026-12-12T01:52:47Z); git stamp
  `2026-12-11T21:09:18-05:00` converts to 2026-12-12T02:09:18Z (G);
  `git log --all --grep=t_261212013327a15f12` = exactly one commit (G).
  Hub LANDED second 2026-12-12T02:12:49Z, wave window, probe and the other 23
  allocated done seconds are brief-stated (B): no board note ledger lives in
  this clone, so claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself (`studies/git42-wave18proof-landing-1212.md:7-37`)
  and in `studies/git9-first-flip-1212.md:35-37`.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count); (3) replay all 24 allocated
  rows the same way and join their brief hub seconds (B) as lags (D);
  (4) stage table filed -> commit -> hub, with READY left n/p and
  READY->LANDED bounded, not invented; (5) wave-order test git vs hub (n=24,
  plus the 1 unallocated git commit); (6) FIX/first-try reading against the
  brief's two named round-2 rows (git14, git41); (7) ranked conclusion,
  sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-firstflip-1212.md` carries
  >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `fc96b6a1cf25`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit); full
  suite green with the count on the READY note.

## Question

Was git42's row the first flip of the 25-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T02:12:49Z?
Three sub-questions decide it: (a) does a git commit naming git42 +
`t_261212013327a15f12` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git42-wave18proof-landing-1212.md` (this seat, commit `fc96b6a1cf25`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 7-37), PASS-ID/PARTIAL-NOTE tiers, -05:00 offset trap, hub seconds tier B | It audits its own subject row (wave18-proof-rest, landed 2026-12-12T01:27:29Z), not its own landing at 2026-12-12T02:12:49Z |
| `studies/git9-first-flip-1212.md` (git9, commit `ac98029e36c6`, 2026-12-12T02:24:40Z) | First-flip stage-table method, row-id decode, commit-order==LANDED-order test at n=23, BURST retry reading | Different wave (23 flips, 2026-12-12T01:42:24Z-01:43:19Z hub) and a retry leg; this wave's head row shows no named FIX/BURST leg |
| `studies/git37-wave25-landing-1212.md` (git37, commit `2c669cccb9c8`, 2026-12-12T02:09:28Z, same wave) | `land_gate.decide()` proof legs (READY/SEEN/FIX/sha-prefix), NIC grading, earlier 01:27 wave | Grades another seat's row in the earlier wave; not this row's first position |
| `studies/wave18-proof-rest-1210.md` (this seat, commit `e00a22b69fec`, 2026-12-12T01:24:52Z) | Predecessor tiers and the two-clock warning this seat already applies | Subject-history only; cited, not re-audited |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212013327a15f12` (row-id decode `261212013327`) | 2026-12-12T01:33:27Z | G (decode; house decode validated in `studies/git9-first-flip-1212.md:64`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 7-37 of `studies/git42-wave18proof-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no remote branch named `*013327a15f12*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `fc96b6a1cf25d2bded2317ee59f9d9bffd764b94`, subject names git42 + row, 1 file (`studies/git42-wave18proof-landing-1212.md`, 186 insertions), parent `73d19559f212892c985e7a4aca96bf4cb9c04d9e` | committer 2026-12-12T02:09:18Z (`2026-12-11T21:09:18-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `a6c08562fa2b`, single allocated file | Any hub note text — git carries no notes |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T02:12:49Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 211 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 8 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX/BURST leg for this row (contrast git14/git41, named round-2 in the same brief) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T02:53:28Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 9 | Leader OPEN=0 probe for git42 | 2026-12-12T02:24:04Z, 675 s after row 7 | B (brief) | Seat zeroed by the wave, hence this fill24 study exists | Anything about this row's own claim/READY seconds |

Read strictly: row 6 is PASS-ID for the subject. Rows 2, 4, 8 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 7 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T01:33:27Z -> 02:09:18Z | 2151 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 02:09:18Z -> 02:12:49Z | 211 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 01:33:27Z -> 02:12:49Z | 2362 s | 211 s is ~9% of the total |
| READY -> hub LANDED | READY at n/p -> 02:12:49Z | >211 s and <=2362 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 02:12:49Z -> 02:24:04Z | 675 s | B clocks |

The cohort context (D, G+B): the brief's two named round-2 recovery rows in
this wave (git14 `t_2612120048395b90af`, git41 `t_26121200484947d669`, both
filed 2026-12-12T00:48:39Z/00:48:47Z) took 4842 s filed->commit — about
2.25x this row's 2151 s leg. That contrast is consistent with
single-attempt-vs-recovery shapes, but filed->commit mixes work, retries and
drain wait; it does not prove this row was first-try (row 8 above).

## Wave-order test — does first flip track commit order? (D, n=24 allocated)

Replayed 2026-12-12 at HEAD `a6c08562fa2b`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one studies file (G). Hub LANDED seconds are brief
tier B; lags are derived (D).

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | **git42** | t_261212013327a15f12 | **fc96b6a1cf25** | **2026-12-12T02:09:18Z** | **2026-12-12T02:12:49Z** | **211** |
| 2 | git14 | t_2612120048395b90af | 22575e3c6fb1 | 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 |
| 3 | git47 | t_2612120133339631fc | 8aa3610236b6 | 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 |
| 4 | git37 | t_261212013323ec7403 | 2c669cccb9c8 | 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 |
| 5 | git35 | t_261212013322d4c9b7 | f3dae454da97 | 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 |
| 6 | git41 | t_26121200484947d669 | e6120e826a01 | 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 |
| 7 | git11 | t_26121201281266665c | b7d848f963f5 | 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 |
| 8 | git48 | t_261212013335926c3e | d9d1d007d869 | 2026-12-12T02:09:35Z | 2026-12-12T02:13:07Z | 212 |
| 9 | git16 | t_261212013311fb12f9 | 2b656b1f557e | 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 |
| 10 | git33 | t_261212012819097bfa | 756923c60c3e | 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 |
| 11 | git44 | t_2612120133301df703 | c4e817eaac48 | 2026-12-12T02:09:42Z | 2026-12-12T02:13:14Z | 212 |
| 12 | git18 | t_2612120128158eb316 | b067e24b512f | 2026-12-12T02:09:59Z | 2026-12-12T02:13:17Z | 198 |
| 13 | git45 | t_2612120128241e591c | 9be0535ec56a | 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 |
| 14 | git17 | t_26121201281402fb03 | a8935644e53a | 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 |
| 15 | git43 | t_261212013328f73331 | 23f986fb4e50 | 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 |
| 16 | git36 | t_261212012820a548f9 | eaa42a5802a5 | 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 |
| 17 | git46 | t_26121201333145ff32 | 8722803c43eb | 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 |
| 18 | git49 | t_261212015040e99078 | 9b686e2a19b7 | 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 |
| 19 | git20 | t_2612120133133ac6ba | 9bea0b464db5 | 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 |
| 20 | git50 | t_261212015041802af6 | 309d0ba673cb | 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 |
| 21 | git7 | t_2612120150154bce6c | fbebe4d7db88 | 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 |
| 22 | git34 | t_2612120133200ac05e | 44d01fa0a3cb | 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 |
| 23 | git38 | t_26121201503814bc16 | 7fcf00f04ae2 | 2026-12-12T02:10:24Z | 2026-12-12T02:13:42Z | 198 |
| 24 | git32 | t_26121201331887afee | 02e686ebcb7e | 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z | 200 |

Readings (D, G order vs B order):

1. **First on both clocks.** Git topological order over
   `73d19559f212..02e686ebcb7e` is 25 commits (2026-12-12T02:09:18Z-02:10:27Z,
   span 69 s); git42 `fc96b6a1cf25` is the first commit, its parent is the
   pre-wave HEAD `73d19559f212`, and its hub second 02:12:49Z is the first of
   the 24 allocated. Git order and hub order agree seat-for-seat for all 24
   allocated rows (24/24).
2. **The 25th commit is named, its hub second is not.** git2's round-28-plan
   commit `fcef317fe36b` (2026-12-12T02:09:23Z) sits 3rd in git order,
   between git14 and git47, but the fill24 allocation names 24 seats and
   gives no hub second for git2. So the honest claim is "1st of 24 allocated
   (B) and 1st of 25 commits (G)" — never a bare "1st of 25" on the hub clock.
3. **First flip is not the shortest lag.** git42's 211 s sits in the first
   sub-batch (positions 1-11: lags 209-212 s, mean 210.9 s); the fastest
   allocated lags are 197 s (git36, git50, second sub-batch positions 12-24:
   197-200 s, mean 198.0 s). Overall allocated lags: 197-212 s, mean 203.9 s
   (n=24, D). Crediting the head seat with speed would invert the evidence.
4. **One 17 s git pause splits the lags; the hub clock does not pause.**
   Git gaps are 1-3 s except one 17 s gap between git44 (02:09:42Z) and git18
   (02:09:59Z); hub gaps across that boundary stay 3 s (02:13:14Z ->
   02:13:17Z), so the derived lag steps down ~13 s at position 12 and stays
   there. Averaging all 24 lags into one number hides this step; quote the
   two sub-batches (D).
5. **Hub span vs git span.** Allocated hub span 58 s (02:12:49Z-02:13:47Z,
   gaps 2-5 s, median 2 s, D) vs git span 69 s over 25 commits. Position is
   evidence (24/24 order agreement), not noise — but only with the
   allocated-vs-wave disclaimer of reading 2.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `fc96b6a1cf25` is the only commit in all refs naming
   `t_261212013327a15f12`, is an ancestor of HEAD `a6c08562fa2b`, lands exactly
   the allocated file, and is the first commit after pre-wave parent
   `73d19559f212` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T02:12:49Z is tier B and is paired by row id, never by the 211 s
   clock proximity.
2. **Squash equivalence: one-copy proof, no seat-branch diff.** No remote or
   local branch named for this row survives in refs, so the brief's "verify
   squash equivalence yourself" resolves to the in-clone recipe: `--all
   --grep` exactly one hit + ancestor + subject seat/row + single-file stat
   (186 insertions). A hidden second copy or a non-ancestor squash would have
   shown as a second hit or a failed ancestor check; neither occurs.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (211 s, 2362 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 211 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the n=23 predecessor refused at its E9.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   FIX rounds for git14/git41 and none for git42, and no FIX/BURST leg for
   this row exists in-clone — but BURST exits also live only on the hub
   (`burst/supervisor.py` door exits, see Sources). The honest verdict is
   "no FIX round evidenced at the 2026-12-12T02:53:28Z freeze", with the
   filed->commit contrast (2151 s vs the round-2 rows' 4842 s, D) as
   consistency, not proof. First position and first-try stay separate columns.
5. **The -05:00 offset trap repeats.** git42's stamp reads
   2026-12-11T21:09:18-05:00 local but converts to 2026-12-12T02:09:18Z UTC —
   the same trap flagged in the subject file itself (lines 75, 140-144).
   Convert before any date join, or the head commit appears to predate its
   own wave by a day and its parent by hours it did not take.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost: for the head row on 2026-12-12
   every note leg is NIC forever from clone evidence, READY->LANDED is only
   bounded (211 s, 2362 s], and first-try cannot be separated from a retry.
2. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes),
   `git show --stat` (1 file), parent check. It disposed of the squash
   question for the head row (1 hit, ancestor, 186 insertions, parent =
   pre-wave HEAD) with no hub access.
3. **Read first-flip as drain order, never as speed or first-try.** At n=24
   allocated the hub order equals git order seat-for-seat, the head lag
   (211 s) is mid-pack of 197-212 s, and the fastest lags (197 s) sit at
   positions 16/20. Print commit times beside any "first" claim.
4. **Keep three clocks apart and pair by row id.** Git committer stamps
   (converted from -05:00), hub LANDED seconds and row-id filing times are
   different clocks (subject: 01:33:27Z / 02:09:18Z / 02:12:49Z); lags may be
   derived across tiers with labels (211 s, D), identity may not.
5. **State subset vs wave and sub-batches on every wave claim.** "1st of 24
   allocated (hub, B) and 1st of 25 commits (git, G)" is citable; "1st of 25"
   on the hub clock is not, until git2's hub second is named. Quote lags by
   sub-batch (209-212 s before the 17 s git pause, 197-200 s after), not one
   24-row average.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-5 become
one-line readouts instead of replays.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill24 brief `t_261212022440f2a8fe` (git42 allocation: done 2026-12-12T02:12:49Z first flip, 25-flip window 02:12:49Z-02:13:47Z, 24 allocated done seconds, probe 02:24:04Z, git14/git41 round-2 legs) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (25-commit wave `73d19559f212..02e686ebcb7e`; 24 allocated SHAs resolve/ancestor/subject/file; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed commit `fc96b6a1cf25d2bded2317ee59f9d9bffd764b94` (`studies/git42-wave18proof-landing-1212.md`, 186 insertions, embedded STUDY note lines 7-37) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git9-first-flip-1212.md` (git9 first-flip method, row-id decode, n=23 order test) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git37-wave25-landing-1212.md` (land_gate legs, NIC grading, pair-by-row-id rule) | 2026-12-12 | tool (within 60 d) |
| S6 | `studies/wave18-proof-rest-1210.md` (this seat's predecessor tiers, two-clock warning) | 2026-12-12 | tool (within 60 d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60 d) |
| S8 | `burst/supervisor.py` (door chain: SEEN+READY only after green pytest, BURST exits otherwise; last commit to file `491f63a8281d`) | 2026-12-10 | tool (within 60 d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60 d) |

9 dated sources; tool sources S1-S9 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, round-2 legs) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone. If a hub
  export contradicts a brief instant, the wave table and every D lag using it
  must be re-issued, not patched silently.
- The filed->commit leg (2151 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=24 allocated order tests but n=1 head row: the order/lag
  readings rest on n=24 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 25th flip's hub second (git2, `fcef317fe36b`) is n/p in the allocation;
  if it were in fact flipped before git42 on the hub clock, reading 2's
  disclaimer is the only protection — the git-clock first position (G) would
  still stand.

## FILES

studies/git42-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212022440f2a8fe`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
