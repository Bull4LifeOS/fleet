# git30 wave39 landing audit: position 9 of 17 (hub 07:14:20Z) — mirror lag, identity NIC, READY->LANDED bounded

Slug: `git30-wave39-landing-1212` · Date: 2026-12-12 · Seat: git30 · This row: `t_26121207205583374a`
Subject row: `t_261212065340b70543` (SL-GOAL study git30-wave39-landing-1212 [fill17b],
brief-stated done 2026-12-12T07:14:20Z — ninth of the 17 allocated, 2 s after git16 at 07:14:18Z)

FILES: studies/git30-wave39-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git30-wave39-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git30-wave39-landing-1212.md`
  is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git30-wave39-landing-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T07:20:09Z (OPEN=0 for each of the 17
  allocated seats, brief tier B, 349 s after the subject LANDED second); clone HEAD freeze =
  `09c6b5746f73` at 2026-12-12T07:54:52Z (git, tier G); audit freeze 2026-12-12T09:23:33Z
  (`date -u`, tier G). Every count below is true only at its stated freeze; brief context at
  the probe (25 rows landed 2026-12-12T07:13:43Z-07:15:04Z; git15 row todo as evidence only;
  7 HELP-blocked rows still blocked, with separate blocked rows for the git13/git28/git29
  seats where applicable) is tier B at 2026-12-12T07:20:09Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board note ledger / no landed commit lives in-tree).
  Missing clocks are written n/p (not published), never borrowed from a sibling row.
- Mirror-lag observation (G, this run): `git rev-list --all --grep='t_261212065340'`
  returns 0 commits and `git log --all -- 'studies/git30-wave39-landing-1212.md'` is empty;
  no commit in any ref names the subject row id, and no commit in any ref carries a
  2026-12-12T07:13Z-07:15Z committer stamp. The 25 wave39 landing commits
  (brief, tier B, 2026-12-12T07:13:43Z-07:15:04Z) are therefore NOT in this clone at the
  07:54:52Z freeze, even though the wave38 landing commits (2026-12-12T06:29:22Z-06:30:23Z)
  were present by the 06:53:20Z freeze of the prior wave. This is direct clone evidence of
  mirror lag for the whole wave39 cohort, including this row: git identity for the subject
  is NIC, not PASS-ID. The wave38 firstflip study's PASS-ID method cannot be replayed here;
  the subject is graded PARTIAL-NOTE / NIC on every note leg, and READY->LANDED stays a
  bound, not a point.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill17b git30 allocation: audit the just-landed row
  `t_261212065340b70543` (brief-stated done 2026-12-12T07:14:20Z, ninth of
  the 17-seat wave brief-stated 2026-12-12T07:13:43Z-07:14:31Z for the 17 allocated,
  07:13:43Z-07:15:04Z for all 25 landed): reconstruct its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED latency
  and first-try vs FIX-rounds, and check brief-404/mirror lag. Deliverable: this one file
  — evidence table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own predecessor audits
  `studies/git30-wave38-landing-1212.md` (commit `f09ee32a7369`, 2026-12-12T07:10:55Z)
  and `studies/git30-wave35-landing-1212.md` (commit `8c88275df1c5`, 2026-12-12T06:25:44Z)
  already fixed the blob-proof, distinction-table, stage-duration and two-clocks forms for
  this seat; `studies/git34-wave35-firstflip-1212.md` (2026-12-12) owns the first-flip
  method; `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors. This study
  replays only the subject row's identity and wave position. The one new fact this wave
  forces is the mirror-lag observation above: the wave39 landing commits are absent from
  the clone at freeze, so PASS-ID cannot be replayed and every note leg is NIC.
  No new tool.
- **DATA:** Replay attempted 2026-12-12 in this worktree at HEAD
  `09c6b5746f7388368b95042cf9bb617c14c87364` (2026-12-12T07:54:52Z). Subject row
  `t_261212065340b70543` decodes to filed 2026-12-12T06:53:40Z (G); brief-stated done
  2026-12-12T07:14:20Z (B); `git rev-list --all --grep='t_261212065340'` = 0 (G);
  `git log --all -- 'studies/git30-wave39-landing-1212.md'` = 0 (G); no per-seat branch
  named `*065340*` in local refs (G). Hub LANDED ninth 2026-12-12T07:14:20Z is tier B
  and is paired by row id only, never by clock proximity. `tools/test_study_door.py` is
  absent in this checkout (`tools/` holds `study_freshness_check.py`), so this note ships
  inside the deliverable, per the precedent in the subject's own predecessor files
  (`studies/git30-wave38-landing-1212.md:10-55`,
  `studies/git30-wave35-landing-1212.md:10-44`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) decode the subject
  row id to its filing clock (G); (3) attempt git identity replay — resolve, ancestor,
  subject, files, committer UTC, `--all --grep` count, blob equality — and record the
  mirror-lag result honestly as 0 hits (G); (4) grade the note chain with a tier per
  leg, leaving claim/SEEN/READY/FIX seconds NIC (no point estimate); (5) stage table
  filed -> hub, with READY->LANDED bounded by filing/hub only; (6) wave-order test over
  the 17 allocated by hub done second (B), with git order NIC and the 8 unallocated
  block-mates flagged; (7) first-try reading against the brief (no FIX named for this
  row; blocked rows for git13/git28/git29 are distinct rows); (8) ranked conclusion,
  sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave39-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp; LANDED second 07:14:20Z (B) with the mirror-lag
  absence stated; >=5 dated sources; ranked conclusion; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git30's row the ninth flip of the 17-seat wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T07:14:20Z?
Three sub-questions decide it: (a) does a git commit naming git30 +
`t_261212065340b70543` exist, land exactly the allocated file, and sit ninth in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

Answer, stated up front: (a) **no commit exists in this clone** — mirror lag
(G, 0 hits on `--all --grep`); identity is NIC, not PASS-ID. (b) cannot be
answered in git; hub order is the only order available (B). (c) no note-leg
second is readable; READY->LANDED is bounded by filing, not measured; first-try
is a tier-B negative only. The one new, verifiable fact this wave adds is the
mirror-lag observation in the Freezes block: wave39 landing commits are absent
from origin/main at 07:54:52Z while wave38's were present by 06:53:20Z.

A naming hazard decides how (a) would have to be answered once the commits
arrive: the brief calls this wave wave39 (cycle155 replacements, fill17b), while
the subject's predecessor files say wave38/[fill21c] and wave35/[fill23] (all
tier G subjects, 2026-12-12). Identity below is therefore paired by row id in
the commit subject, never by wave label and never by clock proximity — the same
rule as the predecessor waves.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git30-wave38-landing-1212.md` (this seat, commit `f09ee32a7369`, 2026-12-12T07:10:55Z) | The previous git30 landing audit: 21 direct deliveries with stable blobs, order concordant 21/21, READY->LANDED still uncomputable (n=0 publishable), 239 s committer->hub lag at position 9 | It audits the wave38 subject (filed 05:49:35Z, landed 06:29:43Z), not this row (filed 06:53:40Z, landed 07:14:20Z) |
| `studies/git30-wave35-landing-1212.md` (this seat, commit `8c88275df1c5`, 2026-12-12T06:25:44Z) | Wave35 audit of the earlier git30 row: direct and blob-stable at the allocated path, READY->LANDED still uncomputable, 159 s committer->hub lag at position 15 | Subject-of-subject history only; cited for chain continuity and form, not re-audited |
| `studies/git30-wave32-landing-1212.md` (this seat, commit `616c8241301d`, 2026-12-12T05:40:54Z) | Wave32 audit: direct delivery at allocated path, READY->LANDED uncomputable, 159 s lag, first-try unproven | Subject-of-subject history only; cited for form |
| `studies/git24-wave39-landing-1212.md` (git24, commit `48ecff57441c`, 2026-12-12T09:21:37Z) | The hub-only audit form for this wave: mirror-lag observation (0 hits on `--all --grep`), PARTIAL-NOTE/NIC grading, 17-row hub table, filed->hub bounds, 8 unallocated block-mates | Method and cohort table reused; git30's position 9 and 1240 s filed->hub are this row's own numbers |
| `studies/git34-wave35-firstflip-1212.md` (git34, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, lag-taper reading, READY bounds discipline | Different wave (05:43:28Z-05:44:26Z hub, 2026-12-12) and n=23 allocated of 25 commits; this wave's 17 allocated / 25 landed and the mirror-lag absence are new |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |
| `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement) | Rule text | Cited as method source; last touched by parent commit `2ca394da9218`, 2026-12-12T05:28:00Z |
| `tools/study_freshness_check.py` | 60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA | Cited as method source |

## Distinction table (successive git30 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212023511392934 (wave27) | 2026-12-12T02:35:11Z | `studies/git30-wave27-landing-1212.md` | `59dfaf829be3` 2026-12-12T03:25:54Z | (not stated in clone) |
| t_26121203405700a6ce (wave29) | 2026-12-12T03:40:57Z | `studies/git30-wave29-landing-1212.md` | `b08d92ba955b` 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z |
| t_2612120430593333dc (wave32) | 2026-12-12T04:30:59Z | `studies/git30-wave32-landing-1212.md` | `616c8241301d` 2026-12-12T05:40:54Z | 2026-12-12T04:27:27Z (audited) |
| t_2612120549352223b6 (wave35) | 2026-12-12T05:49:35Z | `studies/git30-wave35-landing-1212.md` | `8c88275df1c5` 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z |
| t_26121206480418ba81 (wave38) | 2026-12-12T06:48:04Z | `studies/git30-wave38-landing-1212.md` | `f09ee32a7369` 2026-12-12T07:10:55Z | 2026-12-12T06:29:43Z (audited) |
| **t_261212065340b70543 (subject of this study)** | **2026-12-12T06:53:40Z** | **`studies/git30-wave39-landing-1212.md` (this file)** | **NIC (mirror lag, 0 hits)** | **2026-12-12T07:14:20Z (ninth flip, wave39)** |
| t_26121207205583374a (this fill17b row) | 2026-12-12T07:20:55Z | `studies/git30-wave39-landing-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 20-85 minutes; the subject row's own
file is the audit of the previous git30 row, not of itself. The last row's filing
decode (2026-12-12T07:20:55Z, tier G-derived) is 46 s after the leader probe second
(tier B) — the refill row follows the zeroing probe, it does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212065340b70543` (row-id decode `261212065340`) | 2026-12-12T06:53:40Z | G (decode; house decode in `studies/git30-wave38-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present/absent n/p (file not in clone) | NIC (content would be G if the commit arrived) | Whether the landed attempt carried a 5-part FIRST-GO note | Nothing: the landed file is not in this clone |
| 4 | READY note for the subject row | READY section n/p (file not in clone) | NIC (existence would be G if the commit arrived) | Whether a READY was written by the builder before landing | READY second, by whom, or its sha — so READY->LANDED stays a bound (stage table) |
| 5 | Pre-land seat branch sha | no branch named `*065340*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the (absent) proof) |
| 6 | Landed commit naming git30 + `t_261212065340b70543` | **0 hits** (`git rev-list --all --grep='t_261212065340'` = 0, 2026-12-12T07:54:52Z) | G (absence measured this run) | The wave39 landing commits are not in this clone at freeze — mirror lag for the whole cohort | Any identity statement: sha, parent, files, committer UTC, blob equality |
| 7 | Squash equivalence of the landed sha | cannot be tested (no landed commit in clone) | NIC | Nothing | Equivalence with HEAD or with the seat branch |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T07:14:20Z | B (brief) | Position in the wave (table below); filed->hub total 1240 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 1240 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T09:23:33Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | **mirror lag confirmed for the whole cohort** (row 6, G); this fill17b brief was readable at claim this run | G (cohort) / NIC (this row's own mirror state) | The wave39 landing commits are absent from origin/main at 07:54:52Z while wave38's were present by 06:53:20Z | That this row individually hit brief-404 on 2026-12-12; its own brief was readable at claim |
| 11 | Leader OPEN=0 probe for git30 | 2026-12-12T07:20:09Z, 349 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill17b study exists | Anything about this row's own claim/READY seconds |

Read strictly: row 6 is the mirror-lag measurement (G) — the strongest fact this clone can state.
Rows 2, 4 (second), 9 are the lander's gate legs (`land_gate.decide`,
`superleader/land_gate.py:110-159`), reconstructable as a required proof set but NIC
as occurrences in this clone. Row 8 is the only landing-second evidence and it is
tier B. Any sentence of the form "READY was posted at HH:MM:SS" for this row would
invent a timestamp; this study does not write one. The 1240 s filed->hub figure is a
total, not a work time, and READY->hub stays a bound.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> hub LANDED (total) | 2026-12-12T06:53:40Z -> 07:14:20Z | 1240 s | G-B derived; contains claim, work, READY, lander squash and sweep — unsplittable in clone |
| Lander commit -> hub LANDED | n/p (no landed commit in clone) | n/p | Would be a sweep-mark lag if the commit arrived; NIC here |
| READY -> hub LANDED | READY at n/p -> 07:14:20Z | >0 s and <=1240 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable; with no commit in clone the lower bound is 0, not a sweep lag |
| Hub LANDED -> leader probe | 07:14:20Z -> 07:20:09Z | 349 s | B clocks |
| Wave window (17 allocated) | 07:13:43Z -> 07:14:31Z | 48 s | B clocks; hub span for the 17 allocated |
| Wave window (all 25 landed) | 07:13:43Z -> 07:15:04Z | 81 s | B clocks; includes 8 unallocated block-mates |

## Wave-order test — does first flip track commit order? (D, n=17 allocated; git order NIC)

Replayed 2026-12-12 at HEAD `09c6b5746f73`: `git rev-list --all --grep='t_2612120653'`
returns the SL-PLAN round 33 rows and the SL-A..SL-X engine rows filed at 06:53Z, but
**none** of the 17 allocated study rows (`t_261212065327cbe52f`, `t_261212065326348346`,
... , `t_2612120653568481a4`) resolve to a commit. The wave39 landing commits are
therefore absent from every ref at freeze; git topological order, committer UTC, parent,
file stat, blob equality and `--all --grep` counts are all NIC for this wave. Hub LANDED
seconds are brief tier B; the table below orders the 17 allocated by hub done second only,
with gaps derived (D). No unallocated commit can be counted or excluded in git.

| Pos (hub) | Seat | Row id (B) | Hub LANDED (B) | Gap to prev (s, D) |
|---|---|---|---|---|
| 1 | git19 | t_261212065326628163 | 2026-12-12T07:13:43Z | — |
| 2 | git22 | t_261212065334473e46 | 2026-12-12T07:13:51Z | 8 |
| 3 | git24 | t_261212065335e3fa1c | 2026-12-12T07:13:53Z | 2 |
| 4 | git13 | t_261212065327cbe52f | 2026-12-12T07:13:58Z | 5 |
| 5 | git27 | t_2612120653389a8369 | 2026-12-12T07:14:11Z | 13 |
| 6 | git37 | t_261212065350d93793 | 2026-12-12T07:14:14Z | 3 |
| 7 | git31 | t_261212065342060078 | 2026-12-12T07:14:17Z | 3 |
| 8 | git16 | t_261212065326348346 | 2026-12-12T07:14:18Z | 1 |
| **9** | **git30** | **t_261212065340b70543** | **2026-12-12T07:14:20Z** | **2** |
| 10 | git39 | t_261212065352ff7bb4 | 2026-12-12T07:14:20Z | 0 |
| 11 | git26 | t_2612120653379e7009 | 2026-12-12T07:14:23Z | 3 |
| 12 | git36 | t_261212065348a79821 | 2026-12-12T07:14:23Z | 0 |
| 13 | git40 | t_26121206535439503a | 2026-12-12T07:14:23Z | 0 |
| 14 | git33 | t_2612120653447764c6 | 2026-12-12T07:14:26Z | 3 |
| 15 | git28 | t_2612120653391813c6 | 2026-12-12T07:14:28Z | 2 |
| 16 | git34 | t_26121206534693a55c | 2026-12-12T07:14:30Z | 2 |
| 17 | git46 | t_2612120653568481a4 | 2026-12-12T07:14:31Z | 1 |

Readings (D, B order only — git order NIC for this wave):

1. **First on the hub clock is git19, not git30.** git30 `t_261212065340b70543` is ninth of
   the 17 allocated by hub done second (07:14:20Z), 37 s after git19 (07:13:43Z) and 2 s
   after git16 (07:14:18Z). Whether it was also ninth on the git clock cannot be checked
   in this clone: the wave39 landing commits are absent (row 6, G). The predecessor wave's
   first flip (git24, wave38) was first on both clocks only because its commits were
   present; here no commit order exists to compare.
2. **The hub window is very dense.** 17 allocated rows land in 48 s (07:13:43Z-07:14:31Z,
   gaps 0-13 s, median 2 s, D), tighter than the predecessor wave's 61 s over 21 rows
   (median 3 s). Position is evidence only if the clock is trustworthy (tier B); spacing
   is not identity either way.
3. **Git order is NIC, so concordance cannot be measured.** The predecessor wave reported
   21/21 concordant (n=21, D). Here the denominator is 0 measurable pairs. Any
   claim that git order tracks hub order for this wave would be invented; the honest
   statement is "not verifiable in this clone".
4. **8 unallocated block-mates sit inside the same drain.** The brief states 25 git rows
   landed 07:13:43Z-07:15:04Z (81 s) while only 17 are allocated above. The 8 rows between
   07:14:31Z and 07:15:04Z are not in this census and must not be merged into it: the
   predecessor waves' unallocated-commit caveat applies (2026-12-12), and here the
   absence is total rather than partial.
5. **Filing clusters confound filed->hub, again.** The 17 allocated rows were filed in a
   single burst 06:53:26Z-06:53:56Z (row-id decode, G) — a 30 s filing spread against
   a 48 s landing spread, so filed->hub runs 1187-1265 s (D) and measures filing time,
   not work. git30's 1240 s sits inside that band. Rank rows by filed->hub only inside
   one filing burst, or not at all.
6. **The mirror lag is the dominant new fact.** Wave38's 21 landing commits were present
   in origin/main by the 06:53:20Z freeze (G, predecessor study); wave39's 25 are absent at
   the 07:54:52Z freeze (G, this study). The lag is therefore longer than 61 min for
   the whole cohort, and no per-row commit identity can be stated until the commits
   arrive. This is the first wave in the git30 audit chain where PASS-ID was impossible.

## Findings

1. **The subject landing is identity-unverifiable in this clone: NIC, not PASS-ID.**
   `git rev-list --all --grep='t_261212065340'` returns 0 commits at the 07:54:52Z
   freeze (G), and `git log --all -- 'studies/git30-wave39-landing-1212.md'` is empty (G).
   No sha, parent, file stat, committer UTC or blob equality can be stated for
   `t_261212065340b70543`. Its brief hub flip 2026-12-12T07:14:20Z is tier B and is
   paired by row id only, never by the 1240 s clock proximity. The predecessor wave's
   PASS-ID method (`studies/git30-wave38-landing-1212.md`, 2026-12-12) is not
   replayable here; the absence is the result.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave39/cycle155/fill17b; the subject's predecessor files say wave38/[fill21c] and
   wave35/[fill23] (all tier G subjects, 2026-12-12). Any join on wave name pairs the
   wrong commits into this census. The row id in each commit subject is the only key that
   survives (subject pair: brief hub second 07:14:20Z <-> row id `t_261212065340b70543`,
   tier B+G).
3. **READY->LANDED latency is bounded, not measured — and more loosely than before.**
   READY/SEEN/claim seconds are NIC (no board ledger in clone); with no landed commit in
   clone there is no sweep lag to anchor a lower bound. The defensible statement is
   READY->hub in (0 s, 1240 s] by the gate shape (READY precedes landing, follows filing).
   The filed->hub total (1240 s) is not a latency; quoting it as READY->LANDED would
   manufacture a number this clone cannot support, exactly the error the predecessor
   studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names no FIX leg
   for this row, and no FIX leg for this row exists in-clone — but FIX/BURST exits also
   live only on the hub. The brief's blocked rows for the git13/git28/git29 seats are
   separate rows (tier B) and say nothing about these landed rows. The honest verdict is
   "no FIX round evidenced at the 2026-12-12T09:23:33Z freeze", with filed->commit
   unavailable (no commit) and filed->hub (1240 s, D) as context, not proof.
   Brief-404/mirror lag for the subject row is confirmed at cohort level (finding 1) and
   NIC at row level; this fill17b brief was readable at claim, which proves nothing about
   the subject row's mirror state on 2026-12-12.
5. **The mirror lag is the headline.** Wave38's 21 landing commits present by 06:53:20Z (G);
   wave39's 25 absent at 07:54:52Z (G) — a lag of at least 61 min for the whole cohort.
   Every other finding in this study is a consequence of that absence: no PASS-ID,
   no READY->LANDED point, no first-try verdict, no unallocated-commit count.
6. **The filing burst is single and tight.** The 17 allocated rows were filed in one
   30 s burst (06:53:26Z-06:53:56Z, G decode) against a 48 s landing burst
   (07:13:43Z-07:14:31Z, B), so filed->hub (1187-1265 s, D) is a filing-time offset,
   not a work-speed measure. git30's 1240 s sits inside that band; do not rank rows by
   it inside the burst.

## Ranked conclusion (first = do first)

1. **Publish the wave39 landing commits (or a mirror) before the next census.**
   Every finding in this study is downstream of the absence: no PASS-ID, no
   READY->LANDED point, no first-try verdict, no unallocated-commit count. The
   predecessor wave's commits arrived within ~24 min of landing; wave39's have not
   arrived after ~61 min. Until they arrive, the 17 allocated rows (and the 8
   unallocated block-mates) cannot be identity-verified, and any audit of them is a
   PARTIAL-NOTE. This is rule 1 of the predecessor study
   (`studies/git30-wave38-landing-1212.md:196-206`) executed first again: export
   the gate legs with the wave readout — and here, first, export the commits.
2. **Export the gate legs with the wave readout, at flip time, row-id keyed.**
   One line per row — filed (row id), claim/SEEN second, READY second + branch/sha,
   any FIX/BURST exit kind, lander-commit sha/time, hub LANDED second. This wave
   proves the cost again: for the ninth-flip row on 2026-12-12 every note-leg second
   is NIC, READY->LANDED is only bounded (0 s, 1240 s], and first-try cannot be
   separated from a retry. This is the fourth consecutive git30 audit with the READY
   instant n/p (wave32, wave35, wave38, wave39;
   `studies/git30-wave38-landing-1212.md:159-165`).
3. **Join waves by row id, never by wave label.** Brief wave39, subject-file wave38
   and wave35 names (2026-12-12) disagree inside one landing block; the commit-subject
   row id is the only stable key. Print both labels beside any wave claim, or the
   census silently mixes cohorts. (Rule 2 of the predecessor study, unchanged.)
4. **Recompute the lag band per wave; never carry the previous wave's band forward.**
   Wave39 has no measurable lag band at all (commits absent); the predecessor wave's
   allocated 182-284 s (`studies/git30-wave38-landing-1212.md:106-112`) cannot be
   applied to a wave whose commits are NIC. Measure the cohort in front of you, then
   place the row in it — and here, first, make the cohort measurable.
5. **Verify squash equivalence by blob at HEAD, not by subject text — once commits
   arrive.** `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` plus
   one-`--grep`-hit + ancestor + single-file stat is the strongest identity a clone can
   state; make it the standard landed-sha check. (Rule 4 of the predecessor study,
   unchanged; inapplicable until the commits arrive.)
6. **Report wave lags as range + direction, not one median, and never rank rows by
   lag inside one drain — once a drain is measurable.** Here the hub window is 48 s over
   17 rows (gaps 0-13 s, median 2 s, D) and the filed burst is 30 s: the head row's
   lag, if any commit arrives, will be a position artifact, not a per-row wait. Rank the
   drain's own window shapes instead.

**Winner: rule 1, executed first** — every other rule in this study is a workaround
for the missing commits and the missing note-leg export; with them, rules 2-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition this block
forced: without row-id joins, even a perfect export would be filed under the wrong
wave name. The new addition this wave forces is rule 1's mirror-publish step: without
the commits, no rule below it can be checked at all.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill17b brief `t_26121207205583374a` (git30 allocation: subject row `t_261212065340b70543` done 2026-12-12T07:14:20Z, ninth flip; 17-seat window 07:13:43Z-07:14:31Z; 25 landed 07:13:43Z-07:15:04Z; probe 07:20:09Z; git15 evidence note; separate blocked rows git13/git28/git29) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (0 hits on `--all --grep='t_261212065340'`; empty `-- 'studies/git30-wave39-landing-1212.md'`; no `*065340*` branch in refs; row-id decodes for the 17 allocated; UTC arithmetic; mirror-lag comparison with wave38) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `studies/git30-wave38-landing-1212.md` (this seat, commit `f09ee32a7369`, 2026-12-12T07:10:55Z): predecessor audit, 21 direct deliveries with stable blobs, order concordant 21/21, READY->LANDED n=0 publishable, 239 s committer->hub at position 9 | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git30-wave35-landing-1212.md` (this seat, commit `8c88275df1c5`, 2026-12-12T06:25:44Z): wave35 audit, direct and blob-stable at allocated path, READY->LANDED uncomputable, 159 s committer->hub at position 15 | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git24-wave39-landing-1212.md` (git24, commit `48ecff57441c`, 2026-12-12T09:21:37Z): hub-only audit form for this wave, mirror-lag observation, PARTIAL-NOTE/NIC grading, 17-row hub table, filed->hub bounds | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git34-wave35-firstflip-1212.md` (git34, 2026-12-12): first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer, lag-taper reading, READY bounds discipline | 2026-12-12 | tool (within 60d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60d) |
| S8 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement; last touched by parent commit `2ca394da9218`, 2026-12-12T05:28:00Z) | 2026-12-12 | method (within 2y) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S7 and S9 are within 60 days of 2026-12-12,
method source S8 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC/n/p) wherever graded above; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp. The 17 allocated
hub done seconds and the 25-landed window are brief-stated (tier B) and are
quoted, not re-measured.

## Risks

- Hub clocks (LANDED seconds, probe freeze, blocked-row notes) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone, and here the
  commit clocks are absent entirely. If a hub export contradicts a brief instant,
  the wave table and every D lag using it must be re-issued, not patched silently.
- The wave39 landing commits are absent from origin/main at the 07:54:52Z freeze (G).
  If they arrive after this study lands, the subject must be re-audited with the
  PASS-ID method before any identity claim is made; this study's NIC grades are
  the honest floor, not a substitute.
- The filed->hub leg (1240 s) mixes claim, work, possible retries and drain wait;
  no work-time or first-try claim is made from it. READY->LANDED stays a bound
  until a note export supplies the READY second (lesson 1).
- Single wave, n=17 allocated order tests but n=1 head row and 0 measurable commit
  pairs: the order/lag readings rest on tier-B hub seconds (D), the chain grading
  on this row alone (n=1) and on the absence measurement (n=1). Re-check on the
  next drain window before treating either as settled.
- Wave-name drift (brief wave39 vs predecessor wave38/wave35, 2026-12-12) is
  unresolved as a naming convention: this study asserts only that the row-id pair
  is one landing, and flags the label mismatch for the lead to settle fleet-wide.
- Mirror lag itself is measured only as "absent at freeze"; its duration, cause and
  per-row scope are not measured here. Do not quote 61 min as the lag until the
  commits actually arrive and the arrival second is recorded.

## FILES

studies/git30-wave39-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave39-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave39-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (a pre-existing harness edit to `opencode.json` is not this row's).

## READY

READY: branch `burst/t_26121207205583374a`; tip sha on the row note (supervisor pushes).
One new file: `studies/git30-wave39-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.