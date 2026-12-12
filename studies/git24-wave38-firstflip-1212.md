# First flip of the 21-wave: git24's row `t_26121205492559b054` — 2026-12-12

Slug: `git24-wave38-firstflip-1212` · Date: 2026-12-12 · Seat: git24 · This row: `t_2612120647598649b5`
Subject row: `t_26121205492559b054` (`SL-GOAL study git24-wave35-landing-1212 [fill23]`,
brief-stated done 2026-12-12T06:29:22Z — the FIRST flip of the 21-row wave)

FILES: studies/git24-wave38-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git24-wave38-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git24-wave38-firstflip-1212.md`
  is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git24-wave38-firstflip-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T06:47:42Z (OPEN=0 for each of the 21
  allocated seats, brief tier B, 1100 s after the subject LANDED second); clone HEAD freeze =
  `406e28280acd` at 2026-12-12T06:53:20Z (git, tier G); audit freeze 2026-12-12T06:57:13Z
  (`date -u`, tier G). Every count below is true only at its stated freeze; brief context at
  the probe (21 rows landed 2026-12-12T06:29:22Z-06:30:23Z; git15 row todo as evidence only;
  7 HELP-blocked rows still blocked, with separate blocked rows for the git21/git29/git41
  seats where applicable) is tier B at 2026-12-12T06:47:42Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill21c git24 allocation: audit the just-landed row
  `t_26121205492559b054` (brief-stated done 2026-12-12T06:29:22Z, FIRST flip of
  the 21-row wave brief-stated 2026-12-12T06:29:22Z-06:30:23Z): reconstruct its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, and check brief-404/mirror
  lag. Deliverable: this one file — evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git24-wave35-landing-1212.md` (the very file the subject row landed,
  commit `8a57cfb35e2f`, 2026-12-12T06:24:38Z) already fixed the blob-proof,
  distinction-table and stage-duration forms for this seat;
  `studies/git34-wave35-firstflip-1212.md` (2026-12-12) owns the first-flip
  wave-order test; `superleader/land_gate.py` (2026-12-09) is the rule a lander
  mirrors. This study replays only the subject row's git identity and wave
  position, and re-tests first-flip at n=21 allocated / 21 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (2026-12-12T06:53:20Z). Subject
  landed commit `8a57cfb35e2f886017bc644d554c257b99bdbf12`: resolves, ancestor
  of HEAD, subject names git24 + `t_26121205492559b054`, 1 file
  (`studies/git24-wave35-landing-1212.md`, 217 insertions), parent
  `1bea9e646745` (2026-12-12T06:15:43Z, pre-wave HEAD); git stamp
  `2026-12-12T01:24:38-05:00` converts to 2026-12-12T06:24:38Z (G);
  `git log --all --grep=t_26121205492559b054` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `192b451b7914e24793ca133bfae301e219ef0969` (G). Hub LANDED second
  2026-12-12T06:29:22Z, wave window, probe and the other 20 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself
  (`studies/git24-wave35-landing-1212.md:32-52`) and in
  `studies/git34-wave35-firstflip-1212.md:28-79`.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 21 wave commits the same way and join the 21 allocated brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=21, no unallocated block-mates); (6) FIX/first-try reading against
  the brief (no FIX named for this row; separate blocked rows for git21/git29/
  git41 seats are distinct rows); (7) ranked conclusion, sources,
  CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave38-firstflip-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `8a57cfb35e2f`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git24's row the first flip of the 21-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T06:29:22Z?
Three sub-questions decide it: (a) does a git commit naming git24 +
`t_26121205492559b054` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave38 (cycle151 replacements, fill21c), while the subject commit and its file
say wave35/[fill23], and the other landed files in the same block say
wave34/[fill16b] or wave35/[fill23] (all tier G subjects, 2026-12-12).
Identity below is therefore paired by row id in the commit subject, never by
wave label and never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git24-wave35-landing-1212.md` (this seat, commit `8a57cfb35e2f`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 32-52), blob-equality proof, distinction table for successive git24 rows, wave35 lag band 188-245 s, READY instant n/p (its E4, line 77) | It audits its own subject row (wave31-study row, landed 2026-12-12T05:43:51Z hub), not its own landing at 2026-12-12T06:29:22Z |
| `studies/git34-wave35-firstflip-1212.md` (git34, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, lag-taper reading, READY bounds discipline | Different wave (05:43:28Z-05:44:26Z hub, 2026-12-12) and n=23 allocated of 25 commits; this wave's head row, n=21/21 and zero unallocated commits are new |
| `studies/git24-wave31-landing-1212.md` (this seat, commit `4f2a28dd10ea`, 2026-12-12) | Earlier git24 audit in the chain; 176-185 s lag band and READY n/p count via S5 | Subject-of-subject history only; cited for chain continuity, not re-audited |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git24 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212041845df29ee (subject-of-subject) | 2026-12-12T04:18:45Z | `studies/git24-wave31-landing-1212.md` | `4f2a28dd10ea` 2026-12-12T05:39:58Z | 2026-12-12T05:43:51Z |
| **t_26121205492559b054 (subject of this study)** | **2026-12-12T05:49:25Z** | **`studies/git24-wave35-landing-1212.md`** | **`8a57cfb35e2f` 2026-12-12T06:24:38Z** | **2026-12-12T06:29:22Z (FIRST flip, tier B)** |
| t_2612120647598649b5 (this fill21c row) | 2026-12-12T06:47:59Z | `studies/git24-wave38-firstflip-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 58-85 minutes; the subject
row's own file is the audit of the previous git24 row, not of itself. The last
row's filing decode (2026-12-12T06:47:59Z, tier G-derived) is 17 s after the
brief probe second (tier B) — the refill row follows the zeroing probe, it
does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121205492559b054` (row-id decode `261212054925`) | 2026-12-12T05:49:25Z | G (decode; house decode in `studies/git24-wave35-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 32-52 of `studies/git24-wave35-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note for the subject row | READY section present (`studies/git24-wave35-landing-1212.md:213-217`: branch `burst/t_26121205492559b054`, tip sha "on the row note"); second and author n/p | G (existence in landed file) / NIC (second, author) | A READY was written by the builder before landing | READY second, by whom, or its sha — so READY->LANDED stays a bound (stage table) |
| 5 | Pre-land seat branch sha | no branch named `*05492559b054*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `8a57cfb35e2f886017bc644d554c257b99bdbf12`, subject names git24 + row, 1 file (`studies/git24-wave35-landing-1212.md`, 217 insertions), parent `1bea9e646745e200dff10484fc78b0c739180140` | committer 2026-12-12T06:24:38Z (`2026-12-12T01:24:38-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `406e28280acd`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `192b451b7914e24793ca133bfae301e219ef0969` at `8a57cfb35e2f` == blob at HEAD `406e28280acd`; `git diff 8a57cfb35e2f HEAD -- <file>` = 0 lines | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T06:29:22Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 284 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 284 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T06:57:13Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill21c brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git24 | 2026-12-12T06:47:42Z, 1100 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill21c study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4 (second),
9 are the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T05:49:25Z -> 06:24:38Z | 2113 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 06:24:38Z -> 06:29:22Z | 284 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:49:25Z -> 06:29:22Z | 2397 s | 284 s is ~12% of the total |
| READY -> hub LANDED | READY at n/p -> 06:29:22Z | >284 s and <=2397 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 06:29:22Z -> 06:47:42Z | 1100 s | B clocks |

## Wave-order test — does first flip track commit order? (D, n=21 allocated)

Replayed 2026-12-12 at HEAD `406e28280acd`: the block after pre-wave parent
`1bea9e646745` is 21 commits (2026-12-12T06:24:38Z-06:27:21Z, span 163 s, tier G,
converted from -05:00 stamps); every allocated row below resolves to exactly
one `--all --grep` commit, an ancestor of HEAD (verified for all 21, tier G),
naming its seat + row and landing exactly one studies file. There are no
unallocated commits inside the block: `1bea9e646745..3ac874c776f5` counts 21
and `1bea9e646745..406e28280acd` counts 22 (the 21 wave commits plus the Feed
HEAD as direct child of the last wave commit). Hub LANDED seconds are brief
tier B; lags are derived (D). Commit shas shown truncated to 12; full subject
sha in row 6 above.

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| **1** | **git24** | **8a57cfb35e2f** | **2026-12-12T06:24:38Z** | **2026-12-12T06:29:22Z** | **284** |
| 2 | git18 | 3d096327cf9c | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 |
| 3 | git38 | dd541743f9ef | 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 |
| 4 | git21 | b0d29177a0f1 | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 |
| 5 | git27 | d76f22abc885 | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 |
| 6 | git35 | 399f508bb125 | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 |
| 7 | git31 | 144e7b7de584 | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 |
| 8 | git29 | 6655a05dd287 | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 |
| 9 | git30 | 8c88275df1c5 | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 |
| 10 | git47 | b89baef37e0f | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 |
| 11 | git41 | 7a3ba4908724 | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 |
| 12 | git48 | 924e5ad63056 | 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 |
| 13 | git49 | 45865badda6e | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 |
| 14 | git43 | 29be340429c3 | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 |
| 15 | git45 | 97d7b8354881 | 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 |
| 16 | git44 | e2dd1ff6125b | 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 |
| 17 | git46 | 085d5c1ba786 | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 |
| 18 | git50 | bcaef9f85af5 | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 |
| 19 | git42 | c3fe99be71cc | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 |
| 20 | git3 | e6349b8397b4 | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 |
| 21 | git6 | 3ac874c776f5 | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 |

Readings (D, G order vs B order):

1. **First on both clocks, with no unallocated caveat.** Git topological order
   over `1bea9e646745..3ac874c776f5` is exactly 21 commits
   (2026-12-12T06:24:38Z-06:27:21Z, span 163 s); git24 `8a57cfb35e2f` is the
   first commit, its parent is the pre-wave HEAD `1bea9e646745`, and its hub
   second 06:29:22Z is the first of the 21 allocated (brief: LAST flip is git6
   at 06:30:23Z, which is also last here). Git order and hub order agree
   seat-for-seat for all 21 allocated rows (210/210 concordant pairs, D).
   Unlike the predecessor wave (25 commits, 23 allocated), no commit sits
   inside this block without a hub second, so "1st of 21" is clean on both
   clocks — hub tier B, git tier G.
2. **The lag tapers monotonically.** Allocated lags run 284 s (pos 1) to
   182 s (pos 21), mean 237.2 s, median 235 s (n=21, D), non-increasing at
   every step with one tie (228 s at pos 13-14) and no upticks. The head
   seat's 284 s therefore does not mean the head row waited longest by design
   — it means the sweep mark landed at a roughly constant hub cadence while
   git commits spread over 163 s, so later commits necessarily show shorter
   commit->hub spans. One median (235 s) describes no end row; quote range
   and direction.
3. **Hub span vs git span.** Allocated hub span 61 s
   (06:29:22Z-06:30:23Z, gaps 2-5 s, median 3 s, D) vs git span 163 s over
   21 commits (gaps 4-15 s, median 8 s, D). The git clock is the wider clock
   and the hub clock the dense one — same shape as the predecessor wave
   (`studies/git34-wave35-firstflip-1212.md`, 2026-12-12). Position is
   evidence (210/210 concordance), spacing is not identity.
4. **The band moved again.** This wave lags 182-284 s (102 s spread, D)
   against the predecessor wave's allocated 188-245 s
   (`studies/git24-wave35-landing-1212.md:82,103-112`, 2026-12-12): the first
   eight rows here sit above that wave's whole maximum (246-284 s) and the
   last row sits below its minimum (182 s, D) — the taper crosses the old
   band. Checking a new wave against the old band would report phantom
   drift that is really just a new drain.
5. **Boundaries are clean.** Pre-wave quiet: parent `1bea9e646745` at
   2026-12-12T06:15:43Z, 535 s before the block's first commit (tier G).
   Next commit is the Feed HEAD `406e28280acd` at 2026-12-12T06:53:20Z,
   1559 s after this block's last commit (tier G), parent-linked directly to
   `3ac874c776f5` — so `1bea9e646745..406e28280acd` reconciles exactly:
   21 (this wave) + 1 (Feed HEAD) = 22 commits, no interleaved cohort.
6. **Filing clusters confound filed->hub.** The 21 allocated rows were filed
   in two bursts (G decode): eleven fill16b seats at 2026-12-12T05:21:13Z-
   05:21:30Z (git38/41/42/43/44/45/46/47/48/49/50) and ten fill23 seats at
   05:49:05Z-05:49:42Z (git3/6/18/21/24/27/29/30/31/35). Filed->hub LANDED
   therefore runs 4094-4141s for the early eleven and 2393-2476s for the
   late ten (git24 = 2397s, D) — a ~1700 s filing offset, not a measure of
   agent work speed. Landing order interleaves the clusters (the fill16b
   git38 is pos 3; git47/git41/git48 follow at pos 10-12).

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `8a57cfb35e2f` is the only commit in all refs naming
   `t_26121205492559b054`, is an ancestor of HEAD `406e28280acd`, lands exactly
   the allocated file (217 insertions), its blob equals HEAD's blob
   `192b451b7914`, and it is the first commit after pre-wave parent
   `1bea9e646745` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T06:29:22Z is tier B and is paired by row id, never by the 284 s
   clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave38/cycle151/fill21c; the subject commit says wave35/[fill23]; block-mates
   say wave34/[fill16b] or wave35/[fill23] (all tier G subjects, 2026-12-12).
   Any join on wave name pairs the wrong commits into this census. The row id
   in each commit subject is the only key that survives (subject pair: brief
   hub second 06:29:22Z <-> commit `8a57cfb35e2f` via `t_26121205492559b054`,
   tier B+G).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (284 s, 2397 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 284 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's blocked rows for the
   git21/git29/git41 seats are separate rows (tier B) and say nothing about
   these landed rows. The honest verdict is "no FIX round evidenced at
   the 2026-12-12T06:57:13Z freeze", with filed->commit (2113 s, D) as
   context, not proof. Brief-404/mirror lag for the subject row is likewise
   NIC (evidence row 10); this fill21c brief was readable at claim, which
   proves nothing about the subject row's mirror state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T01:24:38-05:00 local but converts to 2026-12-12T06:24:38Z UTC —
   before conversion it appears to predate its own filing (05:49:25Z) by
   hours and land in the wrong position against its parent
   (2026-12-12T06:15:43Z). Convert before any date join, or the head commit
   inverts against the pre-wave HEAD.
6. **This block has no unallocated-flip disclaimer.** Counting
   `1bea9e646745..406e28280acd` gives 22 commits: the 21-commit wave plus the
   single Feed HEAD 1559 s after the last wave commit (tier G). Every wave
   commit is one of the 21 allocated rows, each landing one studies file
   (verified for all 21, tier G). The 7 HELP-blocked rows cited at the probe
   (tier B, 2026-12-12T06:47:42Z) had not landed by HEAD; merging their
   future block into this census would corrupt both, exactly as predecessor
   waves warned (2026-12-12).

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again: for the head row on
   2026-12-12 every note-leg second is NIC forever from clone evidence,
   READY->LANDED is only bounded (284 s, 2397 s], and first-try cannot be
   separated from a retry. This is the sixth consecutive git24 audit with
   the READY instant n/p (predecessor counted five,
   `studies/git24-wave35-landing-1212.md:77`).
2. **Join waves by row id, never by wave label.** Brief wave38, subject-file
   wave35 and block-mate wave34/wave35 names (2026-12-12) disagree inside one
   landing block; the commit-subject row id is the only stable key. Print
   both labels beside any wave claim, or the census silently mixes cohorts.
3. **Recompute the lag band per wave; never carry the previous wave's band
   forward.** Wave38-corrected lag is 182-284 s with a 102 s monotonic taper
   (E-table, D) against the predecessor's 188-245 s: the taper crosses the
   old band at both ends. Checking a new wave against the old band would
   report phantom drift that is really just a new drain. Measure the cohort
   in front of you, then place the row in it.
4. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `192b451b7914`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
5. **Report wave lags as range + direction, not one median, and never rank
   rows by lag inside one drain.** Here 284->182 s tapering (n=21, mean
   237.2 s, median 235 s, 2026-12-12) is forced by the window shapes (git
   span 163 s vs hub span 61 s): the head row's lag is a position artifact,
   not a per-row wait. Rank the drain's own window shapes instead.
6. **Discount filed->hub spans that mix filing bursts.** The allocated seats
   were filed in two bursts 05:21:13Z-05:21:30Z and 05:49:05Z-05:49:42Z
   (G decode), so filed->LANDED splits into 4094-4141s / 2393-2476s clusters
   (D) that measure filing time, not work. Rank rows by filed->LANDED only
   inside one filing burst, or not at all.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill21c brief `t_2612120647598649b5` (git24 allocation: done 2026-12-12T06:29:22Z first flip; 21-flip window 06:29:22Z-06:30:23Z; 21 allocated done seconds; probe 06:47:42Z; git15 evidence note; separate blocked rows git21/git29/git41) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (21-commit wave `1bea9e646745..3ac874c776f5`; 21 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `8a57cfb35e2f886017bc644d554c257b99bdbf12` (`studies/git24-wave35-landing-1212.md`, 217 insertions, embedded STUDY note lines 32-52, READY section lines 213-217) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git24-wave35-landing-1212.md` (subject file: wave35 audit of the previous git24 row, 188-245 s lag band, READY n/p fifth consecutive, two-clocks method) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git34-wave35-firstflip-1212.md` (git34 first-flip method, PASS-ID tiers, lag-taper reading, READY bounds discipline, wave-label hazard) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement; last touched by parent commit `2ca394da9218`, 2026-12-12T05:28:00Z) | 2026-12-12 | method (within 2y) |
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
- The filed->commit leg (2113 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=21 allocated order tests but n=1 head row: the order/lag
  readings rest on n=21 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- Wave-name drift (brief wave38 vs file wave35, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.

## FILES

studies/git24-wave38-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave38-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave38-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (a pre-existing harness edit to `opencode.json` is not this row's).

## READY

READY: branch `burst/t_2612120647598649b5`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-wave38-firstflip-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
