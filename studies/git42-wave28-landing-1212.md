# Wave28 landing audit: git42's firstflip row `624ce39a8e57` — 2026-12-12

Slug: `git42-wave28-landing-1212` · Date: 2026-12-12 · Seat: git42 · This row: `t_261212031635f6e19f`
Subject row: `t_261212022440f2a8fe` (`SL-GOAL study git42-firstflip-1212 [fill24]`,
brief-stated done 2026-12-12T03:14:07Z, in the 25-flip wave brief-stated
2026-12-12T03:13:17Z-03:14:30Z)

FILES: studies/git42-wave28-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git42-wave28-landing-1212.md`
  is absent in this worktree, `ls studies/ | grep wave28` is empty, and no other
  row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git42-wave28-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T03:16:09Z (OPEN=0 for this seat,
  brief tier B, 122 s after the subject hub second); clone HEAD freeze =
  `a6574fd0790296ab6ce0027754260338c5213d8e` at 2026-12-12T03:53:11Z (git, tier G).
  Every count below is true only at its stated freeze; brief context at the probe
  (~35 READY rows awaiting verdicts with READYs 2026-12-12T03:01Z-03:11Z, git15
  paused, 7 HELP-blocked) is tier B at 2026-12-12T03:16:09Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git42's just-landed row `t_261212022440f2a8fe` (brief-stated done
  2026-12-12T03:14:07Z, one of the 25 flips brief-stated
  2026-12-12T03:13:17Z-03:14:30Z that zeroed this seat): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED
  latency and first-try vs FIX-rounds, and verify the lander squash sha in-clone
  instead of assuming equivalence. Deliverable: this one file — evidence table
  with timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject file itself,
  `studies/git42-firstflip-1212.md` (commit `624ce39a8e57`, 2026-12-12), already
  fixed this seat's PASS-ID/PARTIAL-NOTE tiers, two-clock warning and embedded
  STUDY-note shape while auditing the *previous* row's landing; this study
  replays only the subject row's git identity and its wave28 position, and
  re-tests order/lag at n=15 allocated of the 25-flip wave. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (2026-12-12T03:53:11Z). Subject
  landed commit `624ce39a8e572fe9cfc9c444a1210baa680aaad6`: resolves, ancestor
  of HEAD, subject names git42 + `t_261212022440f2a8fe`, 1 file
  (`studies/git42-firstflip-1212.md`, 319 insertions), parent
  `dabca67eb882` (2026-12-12T03:10:29Z, a non-allocated wave commit);
  git stamp `2026-12-11T22:10:32-05:00` converts to 2026-12-12T03:10:32Z (G);
  `git log --all --grep=t_261212022440f2a8fe` = exactly one commit (G).
  All 15 allocated rows resolve the same way (G); hub LANDED seconds, the wave
  window, the probe and the ~35 READY context are brief-stated (B): no board
  note ledger lives in this clone, so claim/SEEN/READY/FIX seconds stay NIC/n/p —
  never upgraded. `tools/test_study_door.py` is absent in this checkout
  (`tools/` holds only `study_freshness_check.py`), so this note ships inside
  the deliverable, per the precedent in the subject file itself
  (`studies/git42-firstflip-1212.md:26-76`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count); (3) replay all 15 allocated
  rows the same way and join their brief hub seconds (B) as lags (D);
  (4) stage table filed -> commit -> hub, with READY left n/p and
  READY->LANDED bounded, not invented; (5) wave-order test git vs hub (n=15,
  with the 25-flip subset disclaimer); (6) FIX/first-try reading against the
  brief (no FIX leg named for this row; git41's landed row is the round-2
  recovery audit named in the brief); (7) ranked conclusion, sources,
  CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave28-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `624ce39a8e57`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit); full
  suite green with the count on the READY note.

## Question

Where did git42's row sit in the 25-flip wave on both clocks, what did the
lander have to see before the brief-stated hub flip at 2026-12-12T03:14:07Z,
and what cannot be read from this clone at all? Three sub-questions decide it:
(a) does a git commit naming git42 + `t_261212022440f2a8fe` exist, land exactly
the subject file, and sit where in the allocated commit order? (b) does its
committer time, converted to UTC, sit coherently before the hub LANDED second,
and does git order track hub order for the allocated rows? (c) can
claim/SEEN/READY seconds, READY->LANDED latency, or a FIX/first-try verdict be
read from this clone — and if not, what bounds and cohort corrections are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git42-firstflip-1212.md` (this seat, commit `624ce39a8e57`, 2026-12-12) | The subject file itself: audits the previous row `t_261212013327a15f12` landing first in the 2026-12-12T02:12:49Z wave; embedded STUDY note lines 26-76, PASS-ID/PARTIAL-NOTE tiers, -05:00 trap at its lines 231-235 | It audits its own subject row's landing, not its own landing at 2026-12-12T03:14:07Z (tier B) |
| `studies/git42-wave18proof-landing-1212.md` (this seat, commit `fc96b6a1cf25`, 2026-12-12) | The row before that: PASS-ID/PARTIAL-NOTE tiers and two-clock warning this seat already applies | Subject-history only; cited, not re-audited |
| `studies/git11-wave25-landing-1212.md` (git11, commit `e056b193b345`, 2026-12-12) | The first flip of this wave (hub 2026-12-12T03:13:17Z, tier B) is the landing of this file; its subject is an earlier wave, so file name and landing wave differ | Its own landing position/lag (pos 1 here) is measured below against git11's commit clock, not its subject wave |
| `superleader/land_gate.py` (last commit 2026-12-09, lines 110-159) | The lander's proof set: newest READY, no FIX after it, SEEN before it, READY sha prefix | Grades the required proof shape; occurrences on the hub stay NIC in this clone |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212022440f2a8fe` (row-id decode `261212022440`) | 2026-12-12T02:24:40Z | G (decode; house decode validated in `studies/git42-firstflip-1212.md:106`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 26-76 of `studies/git42-firstflip-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no remote branch named `*022440f2a8fe*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `624ce39a8e572fe9cfc9c444a1210baa680aaad6`, subject names git42 + row, 1 file (`studies/git42-firstflip-1212.md`, 319 insertions), parent `dabca67eb88235a1130a5707b3af49c62e239b9c` (git31 commit, 2026-12-12T03:10:29Z) | committer 2026-12-12T03:10:32Z (`2026-12-11T22:10:32-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `a6574fd07902`, single allocated file | Any hub note text — git carries no notes |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T03:14:07Z | B (brief) | Position in the allocated wave (table below); commit->hub apparent lag 215 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 8 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git41, whose landed row in this wave is the round-2 recovery audit named in the brief) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T03:53:11Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 9 | Leader OPEN=0 probe for git42 | 2026-12-12T03:16:09Z, 122 s after row 7 | B (brief) | Seat zeroed by the wave, hence this fill15 study exists | Anything about this row's own claim/READY seconds |

Read strictly: row 6 is PASS-ID for the subject. Rows 2, 4, 8 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 7 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T02:24:40Z -> 03:10:32Z | 2752 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 03:10:32Z -> 03:14:07Z | 215 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 02:24:40Z -> 03:14:07Z | 2967 s | 215 s is ~7% of the total |
| READY -> hub LANDED | READY at n/p -> 03:14:07Z | >215 s and <=2967 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 03:14:07Z -> 03:16:09Z | 122 s | B clocks |

## Wave-order test — does position track on both clocks? (D, n=15 allocated)

Replayed 2026-12-12 at HEAD `a6574fd07902`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one studies file (G). Hub LANDED seconds are brief
tier B; lags are derived (D). Rows are listed in hub order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) | Filed->commit s (D) |
|---|---|---|---|---|---|---|---|
| 1 | git11 | t_2612120224160f85e2 | e056b193b345 | 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 | 2707 |
| 2 | git16 | t_2612120224217cc2f8 | 8a0e05872dd4 | 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 | 2727 |
| 3 | git18 | t_2612120224244b9b43 | e9545e9c2a6d | 2026-12-12T03:09:55Z | 2026-12-12T03:13:32Z | 217 | 2731 |
| 4 | git20 | t_261212022425b803cc | 9ff8ba54a736 | 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 | 2744 |
| 5 | git41 | t_261212022438ed1223 | d9e6e2137121 | 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 | 2734 |
| 6 | git9 | t_2612120234488a3edf | 527657cf3ae7 | 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 | 2127 |
| 7 | git12 | t_261212023451022c87 | 67fb637df6f9 | 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 | 2129 |
| 8 | git44 | t_261212022443c31075 | a6c9e79cc066 | 2026-12-12T03:10:24Z | 2026-12-12T03:14:00Z | 216 | 2741 |
| 9 | git10 | t_2612120234508c2765 | e9b40fcf2c61 | 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 | 2136 |
| 10 | **git42** | t_261212022440f2a8fe | **624ce39a8e57** | **2026-12-12T03:10:32Z** | **2026-12-12T03:14:07Z** | **215** | **2752** |
| 11 | git45 | t_261212022445aec881 | 14fafebe2435 | 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 | 2749 |
| 12 | git19 | t_261212023455e7c33a | 60e0769c597d | 2026-12-12T03:10:52Z | 2026-12-12T03:14:17Z | 205 | 2157 |
| 13 | git48 | t_2612120224504bbed9 | 88f474bdf2b2 | 2026-12-12T03:10:59Z | 2026-12-12T03:14:20Z | 201 | 2769 |
| 14 | git17 | t_261212022422cefcd8 | 0c9320ea41ca | 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 | 2799 |
| 15 | git47 | t_261212022448f0ee3d | 5f376c64c8fa | 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 | 2777 |

Readings (D, G order vs B order):

1. **Position 10 on both clocks, order agreement 15/15.** Git commit order,
   hub order and filtered topological order
   (`git rev-list --reverse --topo-order a6c08562fa2b..HEAD`, allocated rows
   only) all give the same seat sequence above. Git42 `624ce39a8e57` is 10th of
   15 allocated on both clocks — never a bare "10th of 25", because the brief
   names no hub seconds for the other 10 flips (see reading 4).
2. **Mid-pack lag, not a speed signal.** Allocated lags run 201-234 s, mean
   211.3 s, median 212 s (n=15, D). The subject lag 215 s sits mid-pack at
   position 10; the fastest lags (201 s, git48/git17) sit at positions 13-14.
   The first lag (234 s, git11) is an outlier 17-18 s above the next two — and
   git11 follows a 955 s commit gap after parent `a6c08562fa2b`
   (2026-12-12T02:53:28Z -> 03:09:23Z, G), the pre-wave freeze of the
   predecessor study. Crediting head or subject seats with speed would invert
   or invent the evidence.
3. **A filing-cohort split dominates filed->commit.** Eleven allocated rows
   were filed 2026-12-12T02:24:16Z-02:24:50Z (filed->commit 2707-2799 s, mean
   2748.2 s, D) and four at 2026-12-12T02:34:48Z-02:34:55Z — git9, git12, git10,
   git19 (2127-2157 s, mean 2137.2 s). The ~611 s mean gap matches the ~610 s
   filing gap: both cohorts landed inside the same 102 s git window
   (2026-12-12T03:09:23Z-03:11:05Z), so filed->commit mostly measures drain
   wait since filing, not work time. The subject (2752 s, early cohort) must
   never be ranked against the late cohort on this leg.
4. **Subset vs wave, and interleaving.** Allocated hub span is 71 s
   (03:13:17Z-03:14:28Z); the brief's 25-flip window ends 03:14:30Z, whose seat
   is n/p in this allocation. The subject's parent is git31's commit
   `dabca67eb882` at 2026-12-12T03:10:29Z (3 s before the subject commit, G) —
   a wave flip outside this allocation — so the allocated chain is interleaved
   with unallocated flips, not contiguous. Git span 102 s vs hub span 71 s
   (allocated) is the same two-clock shape as the predecessor wave, re-measured.
5. **Lag step across the 18 s git gap.** Git gaps are 2-14 s except 25 s
   (git11->git16, opening) and 18 s (git45->git19, before position 12); hub
   gaps are 2-12 s with no matching pause (position 11->12 hub gap 6 s).
   Positions 2-11 lags: 205-217 s, mean 212.6 s; positions 12-15: 201-205 s,
   mean 202.5 s (D). Averaging all 15 lags into one number hides the step;
   quote sub-batches or the range.

## Findings

1. **The subject landing is identity-proven: PASS-ID, PARTIAL-NOTE.**
   Commit `624ce39a8e57` is the only commit in all refs naming
   `t_261212022440f2a8fe`, is an ancestor of HEAD `a6574fd07902`, lands exactly
   the subject file (319 insertions), and its parent is a wave commit 3 s
   earlier (all measured 2026-12-12). Its brief hub flip
   2026-12-12T03:14:07Z is tier B and is paired by row id, never by the 215 s
   clock proximity.
2. **Position 10/15 on both clocks; order agreement is exact at n=15.**
   Git order, hub order and filtered topological order agree seat-for-seat
   (15/15, D). This re-confirms the predecessor wave's order result on a
   second, independent drain — but only as an allocated-subset claim
   (readings 1 and 4).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (215 s, 2967 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 215 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error both predecessor studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for git42 and names git41's landed row as a round-2 recovery
   audit; git41's filed->commit here (2734 s) sits inside the early cohort
   range, so even the cohort leg cannot separate recovery from single-attempt
   rows in a batch drain. The honest verdict is "no FIX round evidenced at
   the 2026-12-12T03:53:11Z freeze" — position and first-try stay separate.
5. **Filed->commit comparisons across filing cohorts are invalid in a drain.**
   The 11-row early cohort (mean 2748.2 s) and 4-row late cohort (mean
   2137.2 s) landed in the same 102 s git window; the difference is the filing
   gap, not effort. Any per-seat speed ranking from filed->commit in this
   wave would rank filing order, not work.
6. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-11T22:10:32-05:00 local but converts to 2026-12-12T03:10:32Z UTC —
   the same trap flagged in the subject file (`studies/git42-firstflip-1212.md:231-235`).
   Convert before any date join, or the commit appears to predate its own
   filing by hours and its own wave by a day.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX exit kind,
   lander-commit sha/time, hub LANDED second, plus allocation membership —
   captured at flip time, row-id keyed. This wave re-proves the cost at n=15:
   for the subject row on 2026-12-12 every note leg is NIC forever from clone
   evidence, READY->LANDED is only bounded (215 s, 2967 s], and subset-vs-wave
   position cannot be computed for the other 10 flips.
2. **Cohort-normalize filed->commit before any seat comparison.** In a batch
   drain, filed->commit = filing-gap + drain wait (here: cohorts at means
   2748.2 s vs 2137.2 s landing in one 102 s git window). Either normalize by
   filing cohort or drop the leg; raw filed->commit ranks filing order.
3. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes),
   `git show --stat` (1 file), parent check. It disposed of the squash
   question for the subject row (1 hit, ancestor, 319 insertions, parent =
   git31 wave commit 3 s earlier) with no hub access.
4. **Read position as drain order, never as speed or first-try.** At n=15 the
   hub order equals git order seat-for-seat, the subject lag (215 s) is
   mid-pack of 201-234 s, and the fastest lags (201 s) sit at positions 13-14.
   Print both clocks beside any position claim.
5. **Keep three clocks apart and pair by row id.** Git committer stamps
   (converted from -05:00), hub LANDED seconds and row-id filing times are
   different clocks (subject: 02:24:40Z / 03:10:32Z / 03:14:07Z); lags may be
   derived across tiers with labels (215 s, D), identity may not. Quote lags
   by sub-batch (positions 2-11: 205-217 s; 12-15: 201-205 s), not one average.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 2-5 become
one-line readouts instead of replays. Rule 2 is the new addition this wave
forces: without the export, cohort normalization is the only honest use of
the filed->commit leg.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill15 brief `t_261212031635f6e19f` (git42 allocation: subject done 2026-12-12T03:14:07Z, 25-flip window 03:13:17Z-03:14:30Z, 15 allocated done seconds, probe 03:16:09Z, ~35 READY context, git41 round-2 recovery leg) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (15 allocated SHAs resolve/ancestor/subject/file; UTC conversions; order/lag/gap/cohort arithmetic; subject parent `dabca67eb882`) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed subject commit `624ce39a8e572fe9cfc9c444a1210baa680aaad6` (`studies/git42-firstflip-1212.md`, 319 insertions, embedded STUDY note lines 26-76) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git42-wave18proof-landing-1212.md` (commit `fc96b6a1cf25`; predecessor tiers, two-clock warning) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git11-wave25-landing-1212.md` (commit `e056b193b345`; landed file of this wave's first flip, hub 2026-12-12T03:13:17Z tier B) | 2026-12-12 | tool (within 60 d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51; last commit to file `2bc5454`, 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit to file `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (within 60 d) |

7 dated sources; tool sources S1-S7 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window, READY context) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and every
  D lag using it must be re-issued, not patched silently.
- The filed->commit leg (2752 s for the subject) mixes claim, work, possible
  retries, filing-cohort wait and drain wait; no work-time or first-try claim
  is made from it. READY->LANDED stays a bound until a note export supplies
  the READY second (lesson 1).
- Single wave, n=15 allocated order tests but n=1 subject chain: the order/lag
  readings rest on n=15 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The other 10 flips of the 25-wave (including the subject's parent git31
  commit `dabca67eb882`, git-proven) have no hub seconds in this allocation;
  if any flipped before the subject on the hub clock beyond the allocated
  order, only the allocated-subset disclaimer (reading 1) protects the claim —
  the git-clock position among allocated rows (10/15, G order) still stands.

## FILES

studies/git42-wave28-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave28-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-wave28-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (pre-existing harness `opencode.json` edit excluded).

## READY

READY: branch `burst/t_261212031635f6e19f`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave28-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
