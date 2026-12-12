# First flip of wave29: git36's wave25-landing row `6fcf5e0cd363` — 2026-12-12

Slug: `git36-wave29-landing-1212` · Date: 2026-12-12 · Seat: git36 · This row: `t_2612120341050eb580`
Subject row: `t_26121202243396932d` (`SL-GOAL study git36-wave25-landing-1212 [fill24]`,
brief-stated done 2026-12-12T03:28:45Z — the FIRST flip of the wave29 window)

FILES: studies/git36-wave29-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git36-wave29-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git36-wave29-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave29-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T03:40:27Z (OPEN=0 for this seat,
  brief tier B, 702 s after the subject LANDED second); clone HEAD freeze =
  `a6574fd0790296ab6ce0027754260338c5213d8e` replayed 2026-12-12T03:56:36Z
  (git, tier G). Every count below is true only at its stated freeze; brief context
  at the probe (7 READY rows awaiting verdicts, git15 pause with a landed FIX,
  7 HELP-blocked seats) is tier B at 2026-12-12 and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git36's just-landed row `t_26121202243396932d` (brief-stated done
  2026-12-12T03:28:45Z, FIRST flip of the wave29 window brief-stated
  2026-12-12T03:28:45Z-03:29:55Z, 25 rows): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED
  latency and first-try vs FIX-rounds, and verify the lander's squash sha
  in-clone instead of assuming equivalence. Deliverable: this one file — evidence
  table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. This seat's own landed study
  `studies/git36-wave25-landing-1212.md` (the very file the subject row landed,
  commit `6fcf5e0cd363`, committer 2026-12-12T03:24:53Z) already fixed the
  blob-level squash-equivalence recipe, the tier grading and the embedded
  STUDY-note shape; `studies/git42-firstflip-1212.md` (2026-12-12) owns the
  first-flip stage-table and wave-order method; `superleader/land_gate.py`
  (last commit 2026-12-09) is the in-tree gate a lander mirrors. This study
  replays only the subject row's own landing chain and its first position, and
  re-tests first-flip at n=24 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (freeze 2026-12-12T03:56:36Z).
  Subject landed commit `6fcf5e0cd3638bc74d367e71bce6d547d1a772e0`: resolves,
  ancestor of HEAD and of `main`, subject names git36 + `t_26121202243396932d`,
  1 file (`studies/git36-wave25-landing-1212.md`, 241 insertions, 0 deletions),
  parent `355727ad1f542773eccd439b8d67f41088b55b39`; git stamp
  `2026-12-11T22:24:53-05:00` converts to 2026-12-12T03:24:53Z (G);
  `git log --all --grep=t_26121202243396932d` = exactly one commit (G); blob of
  the landed file at the commit equals the blob at HEAD
  (`e202179a1babb760a9c123632852c5ad4a49a3a2`, G). Hub LANDED second
  2026-12-12T03:28:45Z, wave window, probe and the other 23 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded. The pre-existing
  harness `opencode.json` edit was reverted before the first edit of this row.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12), so this note ships inside
  the deliverable, per the precedent in the subject file itself
  (`studies/git36-wave25-landing-1212.md:7-58`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob at commit vs HEAD);
  (3) replay all 24 allocated rows the same way and join their brief hub
  seconds (B) as lags (D); (4) stage table filed -> commit -> hub, with READY
  left n/p and READY->LANDED bounded, not invented; (5) wave-order test git
  vs hub (n=24, plus the 25th git commit and its absent hub second);
  (6) FIX/first-try reading against the brief (no FIX leg named for git36);
  (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave29-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note
  chain tabulated with a tier per timestamp and LANDED sha `6fcf5e0cd363`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row; full suite green with the count on the READY note.

## Question

Was git36's row the first flip of wave29 on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T03:28:45Z?
Three sub-questions decide it: (a) does a git commit naming git36 +
`t_26121202243396932d` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git36-wave25-landing-1212.md` (this seat, commit `6fcf5e0cd363`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 7-58), blob-level squash-equivalence recipe, tier grades, commit->done lag method | It audits its own subject row (wave25, landed 2026-12-12T02:13:26Z), not its own landing at 2026-12-12T03:28:45Z |
| `studies/git42-firstflip-1212.md` (git42, 2026-12-12) | First-flip stage-table method, row-id decode, commit-order==hub-order test at n=24, "-05:00 offset trap" | Different wave (02:12Z window, 2026-12-12) and a different head seat; this wave's head row shows no named FIX leg |
| `studies/second-journey-landed-1212.md` (git36 subject study, commit `eaa42a5`, 2026-12-12) | Row-id filing encoding (first 12 digits YYMMDDHHMMSS UTC) and the R1 instant test this study reuses | Frozen before either landing existed; cited for the encoding, not re-audited |
| `superleader/land_gate.py` (last commit 2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN between previous READY and it (or earlier same-sha READY with one, no intervening FIX), lines 110-159 | It is the mirror, not the lander: no `burst_lander` code in clone, so its application here is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121202243396932d` (row-id decode `261212022433`) | 2026-12-12T02:24:33Z | G (decode; house decode validated in `studies/second-journey-landed-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 7-58 of `studies/git36-wave25-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*02243396932d*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead) |
| 6 | Landed commit `6fcf5e0cd3638bc74d367e71bce6d547d1a772e0`, subject names git36 + row, 1 file (`studies/git36-wave25-landing-1212.md`, 241 insertions), parent `355727ad1f542773eccd439b8d67f41088b55b39` | committer 2026-12-12T03:24:53Z (`2026-12-11T22:24:53-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `a6574fd07902`, single allocated file | Any hub note text — git carries no notes |
| 7 | Squash equivalence (one-copy proof): blob of `studies/git36-wave25-landing-1212.md` at the landed commit equals the blob at HEAD, both `e202179a1babb760a9c123632852c5ad4a49a3a2`; commit is ancestor of HEAD and of `main` | replayed 2026-12-12 | G | Whatever sha the lander's LANDED note names, the content on main is byte-identical to the subject row's landed diff (single-file addition, no intervening edit) | The pre-squash branch sha or its READY second — a rewritten committer stamp erases both |
| 8 | Hub LANDED / done flip for the subject row | 2026-12-12T03:28:45Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 232 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git15, whose pause + FIX commit `405c3d3` the brief names as evidence only) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T03:56:36Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Leader OPEN=0 probe for git36 | 2026-12-12T03:40:27Z, 702 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill24b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject, including squash
equivalence at blob level. Rows 2, 4 and the FIX leg of row 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS, LANDED 232 s later" for this row would
invent a timestamp; this study does not write one. The 232 s is
commit->done, not READY->done.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T02:24:33Z -> 03:24:53Z | 3620 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 03:24:53Z -> 03:28:45Z | 232 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 02:24:33Z -> 03:28:45Z | 3852 s | The 232 s is ~6% of the total |
| READY -> hub LANDED | READY at n/p -> 03:28:45Z | >232 s and <=3852 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 03:28:45Z -> 03:40:27Z | 702 s | B clocks |

The cohort context (D, G+B): the 24 allocated rows' filed->commit legs span
1939 s (git1, filed 2026-12-12T02:52:50Z) to 3678 s (git50), with the
2026-12-12T02:24:27Z-02:24:53Z filing batch (git32-git50 seats) at
3609-3678 s and the 02:34:53Z-02:35:17Z batch at 2989-3090 s. The subject's
3620 s leg sits inside its own filing batch; filed->commit mixes claim, work,
retries and drain wait, so it does not prove first-try (row 9 above).

## Wave-order test — does first flip track commit order? (D, n=24 allocated)

Replayed 2026-12-12 at HEAD `a6574fd07902`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one file (G). Hub LANDED seconds are brief tier B;
lags are derived (D). Order below is hub-done order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | **git36** | t_26121202243396932d | **6fcf5e0cd363** | **2026-12-12T03:24:53Z** | **2026-12-12T03:28:45Z** | **232** |
| 2 | git13 | t_26121202345391d303 | 5ce4a3824090 | 2026-12-12T03:24:56Z | 2026-12-12T03:28:48Z | 232 |
| 3 | git26 | t_261212023505da64ee | 08cce03e60e8 | 2026-12-12T03:24:58Z | 2026-12-12T03:28:51Z | 233 |
| 4 | git49 | t_2612120224528a2980 | dbba457a8ec4 | 2026-12-12T03:25:01Z | 2026-12-12T03:28:54Z | 233 |
| 5 | git39 | t_261212023515dea0e6 | a7e3029178fb | 2026-12-12T03:25:04Z | 2026-12-12T03:28:57Z | 233 |
| 6 | git23 | t_2612120235004cfb7e | 4f03f7afc487 | 2026-12-12T03:25:07Z | 2026-12-12T03:28:59Z | 232 |
| 7 | git1 | t_261212025250aec6b3 | 07ef445c81d1 | 2026-12-12T03:25:09Z | 2026-12-12T03:29:02Z | 233 |
| 8 | git37 | t_2612120224357b292c | 278dd3beee3b | 2026-12-12T03:25:12Z | 2026-12-12T03:29:05Z | 233 |
| 9 | git35 | t_261212022432a6c568 | c262a9678553 | 2026-12-12T03:25:15Z | 2026-12-12T03:29:08Z | 233 |
| 10 | git38 | t_261212022436e33d99 | 246c51c1e438 | 2026-12-12T03:25:18Z | 2026-12-12T03:29:11Z | 233 |
| 11 | git34 | t_26121202243029339f | 38ed789cd8de | 2026-12-12T03:25:21Z | 2026-12-12T03:29:14Z | 233 |
| 12 | git46 | t_261212022447bfbe05 | d05d9b962aa2 | 2026-12-12T03:25:25Z | 2026-12-12T03:29:17Z | 232 |
| 13 | git33 | t_261212022428e33de6 | 6bbca5e290f1 | 2026-12-12T03:25:31Z | 2026-12-12T03:29:20Z | 229 |
| 14 | git32 | t_261212022427e95c06 | 6533d20d71a4 | 2026-12-12T03:25:35Z | 2026-12-12T03:29:23Z | 228 |
| 15 | git43 | t_261212022442d5ee6c | a60d7a449f85 | 2026-12-12T03:25:38Z | 2026-12-12T03:29:26Z | 228 |
| 16 | git27 | t_26121202350699852f | e746074c75f1 | 2026-12-12T03:25:41Z | 2026-12-12T03:29:29Z | 228 |
| 17 | git28 | t_26121202350842c215 | 8658839faede | 2026-12-12T03:25:45Z | 2026-12-12T03:29:32Z | 227 |
| 18 | git21 | t_261212023456ccd978 | eb0cfe72c4d3 | 2026-12-12T03:25:48Z | 2026-12-12T03:29:35Z | 227 |
| 19 | git30 | t_261212023511392934 | 59dfaf829be3 | 2026-12-12T03:25:54Z | 2026-12-12T03:29:38Z | 224 |
| 20 | git40 | t_261212023517ba9efe | 59c38b0edfe7 | 2026-12-12T03:26:00Z | 2026-12-12T03:29:41Z | 221 |
| 21 | git50 | t_2612120224533e7ef4 | 3f1d0c0777b8 | 2026-12-12T03:26:11Z | 2026-12-12T03:29:44Z | 213 |
| 22 | git25 | t_261212023503701dfa | 5cb792f6e077 | 2026-12-12T03:26:15Z | 2026-12-12T03:29:46Z | 211 |
| 23 | git22 | t_261212023458fda117 | 55e7985bc014 | 2026-12-12T03:26:27Z | 2026-12-12T03:29:49Z | 202 |
| 24 | git24 | t_2612120235010e0c94 | 1a1c07f407ac | 2026-12-12T03:26:31Z | 2026-12-12T03:29:51Z | 200 |

Readings (D, G order vs B order):

1. **First on both clocks.** Git topological order over
   `355727ad1f54..8818f13` (25 commits, 2026-12-12T03:24:53Z-03:26:33Z) starts
   with git36 `6fcf5e0cd363`, whose parent is the pre-wave commit
   `355727ad1f54` (2026-12-12T03:11:07Z), and its hub second 03:28:45Z is the
   first of the 24 allocated. Git order and hub order agree seat-for-seat for
   all 24 allocated rows (24/24).
2. **The 25th commit is named, its hub second is not.** git6's commit
   `8818f13` (2026-12-12T03:26:33Z) sits 25th in git order, immediately after
   git24, but the fill24b allocation names 24 seats and gives no hub second
   for git6. So the honest claim is "1st of 24 allocated (B) and 1st of 25
   commits (G)" — never a bare "1st of 25" on the hub clock.
3. **First flip is not the shortest lag.** git36's 232 s sits at the top of
   the 200-233 s range (mean 226.2 s, median 230.5 s, n=24, D); the fastest
   lags are the last two positions (git24 200 s, git22 202 s). The first
   twelve positions all lag 232-233 s, then the lag decays as git gaps widen
   (up to 12 s, git25 -> git22) while hub gaps stay at 2-3 s. Crediting the
   head seat with speed would invert the evidence.
4. **Hub span vs git span.** Allocated hub span 66 s (03:28:45Z-03:29:51Z,
   gaps 2-3 s, median 3 s, D) vs allocated git span 98 s
   (03:24:53Z-03:26:31Z). Position is evidence (24/24 order agreement), not
   noise — but only with the allocated-vs-wave disclaimer of reading 2.
5. **The -05:00 offset trap repeats.** git36's stamp reads
   2026-12-11T22:24:53-05:00 local but converts to 2026-12-12T03:24:53Z UTC.
   Convert before any date join, or the head commit appears to predate its
   own wave by a day.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `6fcf5e0cd363` is the only commit in all refs naming
   `t_26121202243396932d`, is an ancestor of HEAD `a6574fd07902`, lands exactly
   the allocated file, and is the first commit after pre-wave parent
   `355727ad1f54` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T03:28:45Z is tier B and is paired by row id, never by the 232 s
   clock proximity.
2. **Squash equivalence is verified at blob level, not assumed.** Landed
   commit `6fcf5e0cd363` (2026-12-12T03:24:53Z, tier G) is a single-file
   addition, and that file's blob at the landed commit
   (`e202179a1babb760a9c123632852c5ad4a49a3a2`) is identical at HEAD.
   No wrong-content or wrong-sha land hides in this row, whatever sha the
   lander's note text carries.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (232 s, 3852 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 232 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for git36 (it names git15's pause/FIX commit `405c3d3` as
   evidence only, and the 7 HELP-blocked seats are separate rows), and no
   FIX leg for this row exists in-clone — but hub notes live only on the hub.
   The honest verdict is "no FIX round evidenced at the
   2026-12-12T03:56:36Z freeze", never a printed PASS on the K05 leg.
   First position and first-try stay separate columns.
5. **First flip is drain order, not speed.** At n=24 allocated the head lag
   (232 s) is joint-second-highest of the 200-233 s range; the tail seats
   (git22/git24 at 202/200 s) are fastest because the hub clock held a steady
   2-3 s cadence while the git committer clock stretched. Any "head seat =
   fastest seat" reading is refuted by this wave's own table.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX exit kind,
   lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again: for the head row on
   2026-12-12 every note leg is NIC forever from clone evidence,
   READY->LANDED is only bounded (232 s, 3852 s], and first-try cannot be
   separated from a retry.
2. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes),
   `git show --stat` (1 file, 241 insertions), parent check, blob at commit
   vs HEAD. It disposed of the squash question for the head row with no hub
   access.
3. **Read first-flip as drain order, never as speed or first-try.** At n=24
   allocated the hub order equals git order seat-for-seat, the head lag
   (232 s) is near the top of 200-233 s, and the fastest lags (200/202 s) sit
   at the last two positions. Print commit times beside any "first" claim.
4. **Keep three clocks apart and pair by row id.** Git committer stamps
   (converted from -05:00), hub LANDED seconds and row-id filing times are
   different clocks (subject: 02:24:33Z / 03:24:53Z / 03:28:45Z); lags may be
   derived across tiers with labels (232 s, D), identity may not.
5. **State subset vs wave on every wave claim.** "1st of 24 allocated (hub,
   B) and 1st of 25 commits (git, G)" is citable; "1st of 25" on the hub
   clock is not, until the 25th flip's hub second (git6, `8818f13`) is named.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-5 become
one-line readouts instead of replays.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill24b brief `t_2612120341050eb580` (git36 allocation: done 2026-12-12T03:28:45Z first flip, 25-row window 03:28:45Z-03:29:55Z, 24 allocated done seconds, probe 03:40:27Z, git15 pause/FIX `405c3d3` evidence-only leg) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (25-commit wave `355727ad1f54..8818f13`; 24 allocated SHAs resolve/ancestor/subject/file; blob equality; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed commit `6fcf5e0cd3638bc74d367e71bce6d547d1a772e0` (`studies/git36-wave25-landing-1212.md`, 241 insertions, embedded STUDY note lines 7-58) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git36-wave25-landing-1212.md` (subject file itself: squash-equivalence recipe, tier grades, lag method) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git42-firstflip-1212.md` (git42 first-flip method, row-id decode, -05:00 trap, n=24 order test) | 2026-12-12 | tool (within 60 d) |
| S6 | `studies/second-journey-landed-1212.md` (row-id filing encoding, R1 instant test; subject commit `eaa42a5`) | 2026-12-12 | tool (within 60 d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51; last commit `2bc5454`) | 2026-12-09 | tool (within 60 d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit `1a4a4c6`) | 2026-12-10 | tool (within 60 d) |

8 dated sources; tool sources S1-S8 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone. If a hub
  export contradicts a brief instant, the wave table and every D lag using it
  must be re-issued, not patched silently.
- The filed->commit leg (3620 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=24 allocated order tests but n=1 head row: the order/lag
  readings rest on n=24 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 25th flip's hub second (git6, `8818f13`) is n/p in the allocation;
  if it were in fact flipped before git36 on the hub clock, reading 2's
  disclaimer is the only protection — the git-clock first position (G) would
  still stand.

## FILES

studies/git36-wave29-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave29-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave29-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120341050eb580`; tip sha on the row note (supervisor pushes).
One new file: `studies/git36-wave29-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
