# Third flip of the 25-wave: git32's row `t_261212043102c6fab2` — 2026-12-12

Slug: `git32-wave35-landing-1212` · Date: 2026-12-12 · Seat: git32 · This row: `t_261212054939b740ef`
Subject row: `t_261212043102c6fab2` (`SL-GOAL study git32-wave32-firstflip-1212 [fill22]`,
brief-stated done 2026-12-12T05:43:34Z — the 3rd flip of the 25-row wave)

FILES: studies/git32-wave35-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git32-wave35-landing-1212.md`
  is absent in this worktree and no `wave35` file exists under `studies/`, so no other
  row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git32-wave35-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T05:48:55Z (OPEN=0 for each allocated
  seat, brief tier B, 321 s after the subject LANDED second); clone HEAD freeze =
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` at 2026-12-12T05:52:54Z (git, tier G).
  Every count below is true only at its stated freeze; brief context at the probe
  (~10 READY rows still awaiting verdicts; git15 row todo re-offered, FIX closed at
  main `3adb381`, orchestrator resume pending engine, evidence only; 7 HELP-blocked
  rows still blocked, with separate blocked rows for the git13/git21/git28/git29
  seats — no separate blocked row is named for the git32 subject) is tier B at
  2026-12-12T05:48:55Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill23 git32 allocation: audit the just-landed row
  `t_261212043102c6fab2` (brief-stated done 2026-12-12T05:43:34Z, 3rd flip of the
  25-row wave brief-stated 2026-12-12T05:43:28Z-05:44:26Z): reconstruct its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, and check
  brief-404/mirror lag. Deliverable: this one file — evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor study
  `studies/git32-wave32-firstflip-1212.md` (the very file the subject row landed,
  commit `75bc166a8a3b`, 2026-12-12T05:39:36Z) already fixed the blob-proof,
  distinction-table and stage-duration forms, and re-tested first-flip at
  n=22 allocated / 25 commits; `studies/git42-firstflip-1212.md` (2026-12-12) owns
  the first-flip method; `superleader/land_gate.py` (2026-12-09) is the rule a
  lander mirrors. This study replays only the subject row's git identity and wave
  position, and re-tests order at n=23 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (2026-12-12T05:52:54Z). Subject
  landed commit `75bc166a8a3b11efbcb7fadfb481b7fc3aee5a1a`: resolves, ancestor of
  HEAD, subject names git32 + `t_261212043102c6fab2`, 1 file
  (`studies/git32-wave32-firstflip-1212.md`, 372 insertions), parent
  `d090a739ef41` (git18, same block, pos 2); git stamp
  `2026-12-12T00:39:36-05:00` converts to 2026-12-12T05:39:36Z (G);
  `git log --all --grep=t_261212043102c6fab2` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `afdc1a507323b932977553a638899d376ad67d4d` (G). Hub LANDED second
  2026-12-12T05:43:34Z, wave window, probe and the other 22 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself
  (`studies/git32-wave32-firstflip-1212.md:28-79`) and in
  `studies/git42-firstflip-1212.md` (2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 25 wave commits the same way and join the 23 allocated brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=23, plus the 2 unallocated git commits); (6) FIX/first-try and
  brief-404/mirror reading against the brief (no FIX named for this row; no
  separate blocked row named for git32; the git13/git21/git28/git29 blocked
  rows are distinct rows that share seats with landed rows); (7) ranked
  conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave35-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `75bc166a8a3b`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git32's row the 3rd flip of the 25-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T05:43:34Z?
Three sub-questions decide it: (a) does a git commit naming git32 +
`t_261212043102c6fab2` exist, land exactly the allocated file, and sit third in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave35 (cycle146), while the subject commit and its file say wave32/fill22, and
the other landed files in the same block say wave31/wave32/wave33, SL-E, SL-X
or SL-PLAN. Identity below is therefore paired by row id in the commit subject,
never by wave label and never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git32-wave32-firstflip-1212.md` (this seat, commit `75bc166a8a3b`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 28-79), blob-equality proof, rising-lag reading (149 s -> 161 s), distinction table for successive git32 rows | It audits its own subject row (the wave29-study row, hub 2026-12-12T04:26:47Z), not its own landing at 2026-12-12T05:43:34Z |
| `studies/git42-firstflip-1212.md` (git42, commit `624ce39a8e57`, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, READY bounds discipline | Different wave and n=24 allocated; this wave's 3rd-flip row and n=23 re-test are new |
| `studies/git32-wave29-landing-1212.md` (git32, commit `eef03fdcb580`, 2026-12-12) | Subject-of-subject history; falling-lag wave reading (232 s -> 200 s) the predecessor cited | Cited only for the lag-direction contrast below; not re-audited |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git32 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_26121201331887afee (subject-of-subject-of-subject) | 2026-12-12T01:33:18Z | `studies/git32-drain18-landing-1212.md` | `02e686ebcb7e` 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z (last flip of its wave, per predecessor study) |
| t_261212022427e95c06 (subject of the wave29 study) | 2026-12-12T02:24:27Z | `studies/git32-wave25-landing-1212.md` | `6533d20d71a4` 2026-12-12T03:25:35Z | 2026-12-12T03:29:23Z (per predecessor study) |
| t_261212034058a4668c (subject of the wave32-firstflip study) | 2026-12-12T03:40:58Z | `studies/git32-wave29-landing-1212.md` | `eef03fdcb580` 2026-12-12T04:24:18Z | 2026-12-12T04:26:47Z (FIRST flip of its wave, brief tier B) |
| **t_261212043102c6fab2 (subject of this study)** | **2026-12-12T04:31:02Z** | **`studies/git32-wave32-firstflip-1212.md`** | **`75bc166a8a3b` 2026-12-12T05:39:36Z** | **2026-12-12T05:43:34Z (3rd flip, tier B)** |
| t_261212054939b740ef (this fill23 row) | 2026-12-12T05:49:39Z | `studies/git32-wave35-landing-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 43 minutes or more; the
subject row's own file is the audit of the previous git32 row, not of itself.
The last row's filing decode (2026-12-12T05:49:39Z, tier G-derived) is 44 s
after the brief probe second (tier B) — the refill row follows the zeroing
probe, it does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212043102c6fab2` (row-id decode `261212043102`) | 2026-12-12T04:31:02Z | G (decode; house decode in `studies/git32-wave25-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 28-79 of `studies/git32-wave32-firstflip-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*043102c6fab2*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `75bc166a8a3b11efbcb7fadfb481b7fc3aee5a1a`, subject names git32 + row, 1 file (`studies/git32-wave32-firstflip-1212.md`, 372 insertions), parent `d090a739ef419ebf8f2fde2a2b0d23b074de79e1` | committer 2026-12-12T05:39:36Z (`2026-12-12T00:39:36-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `7b37e40f2c6d`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `afdc1a507323b932977553a638899d376ad67d4d` at `75bc166a8a3b` == blob at HEAD `7b37e40f2c6d` | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T05:43:34Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 238 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 238 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (the git13/git21/git28/git29 blocked rows are separate rows sharing those seats, tier B) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T05:52:54Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill23 brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git32 | 2026-12-12T05:48:55Z, 321 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill23 study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:31:02Z -> 05:39:36Z | 4114 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 05:39:36Z -> 05:43:34Z | 238 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 04:31:02Z -> 05:43:34Z | 4352 s | 238 s is ~5% of the total |
| READY -> hub LANDED | READY at n/p -> 05:43:34Z | >238 s and <=4352 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 05:43:34Z -> 05:48:55Z | 321 s | B clocks |

## Wave-order test — does third flip track commit order? (D, n=23 allocated)

Replayed 2026-12-12 at HEAD `7b37e40f2c6d`: the block after pre-wave parent
`2ca394da9218` (KIT-REACH-BURST, 2026-12-12T05:28:00Z) is 25 commits
(2026-12-12T05:39:23Z-05:41:18Z, span 115 s, tier G, converted from -05:00
stamps); every allocated row below resolves to exactly one commit on HEAD,
an ancestor of HEAD (verified for all 23, tier G), naming its seat + row and
landing exactly one file, except the two unallocated commits noted. Hub
LANDED seconds are brief tier B; lags are derived (D). Commit shas shown
truncated to 12; full subject sha in row 6 above. Pos is block (git) order;
hub order over the 23 allocated rows is the same sequence with the two
unallocated commits removed.

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git34 | 627154fdc740 | 2026-12-12T05:39:23Z | 2026-12-12T05:43:28Z | 245 |
| 2 | git18 | d090a739ef41 | 2026-12-12T05:39:27Z | 2026-12-12T05:43:32Z | 245 |
| 3 | **git32** | **75bc166a8a3b** | **2026-12-12T05:39:36Z** | **2026-12-12T05:43:34Z** | **238** |
| 4 | git13 | c4052dd5252f | 2026-12-12T05:39:39Z | 2026-12-12T05:43:36Z | 237 |
| 5 | git20 | de7b06468641 | 2026-12-12T05:39:42Z | 2026-12-12T05:43:39Z | 237 |
| 6 | git4 (unallocated) | 1ef064a27f6a | 2026-12-12T05:39:45Z | n/p in allocation | — |
| 7 | git35 | 61db0babaceb | 2026-12-12T05:39:49Z | 2026-12-12T05:43:43Z | 234 |
| 8 | git39 | 126f406253da | 2026-12-12T05:39:51Z | 2026-12-12T05:43:46Z | 235 |
| 9 | git26 | f2f0a796eb54 | 2026-12-12T05:39:54Z | 2026-12-12T05:43:48Z | 234 |
| 10 | git24 | 4f2a28dd10ea | 2026-12-12T05:39:58Z | 2026-12-12T05:43:51Z | 233 |
| 11 | git9 (PLAN, unallocated) | 5cdc6a264657 | 2026-12-12T05:40:02Z | n/p in allocation | — |
| 12 | git19 | 7f60ab7a9311 | 2026-12-12T05:40:06Z | 2026-12-12T05:43:56Z | 230 |
| 13 | git31 | 572c534e0e3d | 2026-12-12T05:40:09Z | 2026-12-12T05:43:58Z | 229 |
| 14 | git12 | 164373f1a9aa | 2026-12-12T05:40:13Z | 2026-12-12T05:44:00Z | 227 |
| 15 | git40 | dd679f0957ef | 2026-12-12T05:40:18Z | 2026-12-12T05:44:03Z | 225 |
| 16 | git3 | 8d7799b25314 | 2026-12-12T05:40:22Z | 2026-12-12T05:44:06Z | 224 |
| 17 | git17 | e84fd845ea5f | 2026-12-12T05:40:26Z | 2026-12-12T05:44:08Z | 222 |
| 18 | git27 | 55a39e84d167 | 2026-12-12T05:40:34Z | 2026-12-12T05:44:10Z | 216 |
| 19 | git6 | 4f75c7b01818 | 2026-12-12T05:40:41Z | 2026-12-12T05:44:12Z | 211 |
| 20 | git29 | 7c4146401d92 | 2026-12-12T05:40:49Z | 2026-12-12T05:44:15Z | 206 |
| 21 | git30 | 616c8241301d | 2026-12-12T05:40:54Z | 2026-12-12T05:44:17Z | 203 |
| 22 | git21 | 4bc3a2fbf7d4 | 2026-12-12T05:41:01Z | 2026-12-12T05:44:19Z | 198 |
| 23 | git22 | 0dc8334c3318 | 2026-12-12T05:41:06Z | 2026-12-12T05:44:21Z | 195 |
| 24 | git23 | 3f18963fcc3e | 2026-12-12T05:41:12Z | 2026-12-12T05:44:24Z | 192 |
| 25 | git28 | e52887505a18 | 2026-12-12T05:41:18Z | 2026-12-12T05:44:26Z | 188 |

Readings (D, G order vs B order):

1. **Third on both clocks.** Git topological order over
   `2ca394da9218..e52887505a18` is 25 commits (2026-12-12T05:39:23Z-05:41:18Z,
   span 115 s); git32 `75bc166a8a3b` is the 3rd commit, and its hub second
   05:43:34Z is the 3rd of the 23 allocated (after git34 05:43:28Z and git18
   05:43:32Z, before git13 05:43:36Z). Git order and hub order agree
   seat-for-seat for all 23 allocated rows (253/253 concordant pairs, D).
2. **The 2 unallocated commits are named, their hub seconds are not.**
   git4-wave33 `1ef064a27f6a` (pos 6, 1 studies file) and git9-PLAN
   `5cdc6a264657` (pos 11, 1 file under `docs/next_rows/`) sit inside the
   block (all tier G) but the fill23 allocation gives no hub second for
   either. So the honest claim is "3rd of 23 allocated (hub, B) and 3rd of
   25 commits (git, G)" — the two positions coincide here only because both
   unallocated commits sit after the subject. Hub gaps widen exactly where
   they sit (4 s across git4, pos 5->7; 5 s across git9-PLAN, pos 10->12,
   against a 2 s median), consistent with hub flips for them at n/p seconds,
   but consistency is not a timestamp: no lag is assigned to those two rows.
3. **The lag falls, with one 1 s uptick.** Allocated lags run 245 s (pos
   1-2) to 188 s (pos 25), mean 221.9 s, median 227 s (n=23, D); the only
   rise is git35->git39 (234 s -> 235 s). The subject's 238 s is the 3rd
   largest lag in the block. The fall is the opposite sign to the wave the
   subject file itself audited (149 s -> 161 s rising,
   `studies/git32-wave32-firstflip-1212.md`, 2026-12-12) and the same sign as
   the wave before that (232 s -> 200 s falling,
   `studies/git32-wave29-landing-1212.md`, 2026-12-12). Two waves establish
   no alternation law; direction must be re-measured per wave.
4. **Hub span vs git span.** Allocated hub span 58 s
   (05:43:28Z-05:44:26Z, gaps 2-5 s, median 2 s, D) vs git span 115 s over
   25 commits (gaps 2-9 s, median 4 s, D). The hub flips arrive faster than
   the git commits were stamped, which is arithmetically why the lag
   tapers; position is evidence (253/253 concordance), spacing is not
   identity, and the taper describes the sweep, not the work.
5. **Boundaries are clean.** Pre-wave quiet: parent `2ca394da9218` at
   2026-12-12T05:28:00Z, 683 s before the block's first commit (tier G).
   Next commit on main is the Feed HEAD `7b37e40f2c6d` at
   2026-12-12T05:52:54Z, 696 s after this block's last commit (tier G) — no
   post-wave landing block is on main at the clone freeze, see Finding 6.

## Findings

1. **The subject landing is identity-proven and third: PASS-ID, PARTIAL-NOTE.**
   Commit `75bc166a8a3b` is the only commit in all refs naming
   `t_261212043102c6fab2`, is an ancestor of HEAD `7b37e40f2c6d`, lands exactly
   the allocated file (372 insertions), its blob equals HEAD's blob
   `afdc1a507323`, and it is the 3rd commit after pre-wave parent
   `2ca394da9218` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T05:43:34Z is tier B and is paired by row id, never by the 238 s
   clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave35/cycle146; the subject commit says wave32/fill22; block-mates say
   wave31/wave32/wave33, SL-E, SL-X or SL-PLAN (all tier G subjects,
   2026-12-12). Any join on wave name pairs the wrong commits into this
   census. The row id in each commit subject is the only key that survives
   (subject pair: brief hub second 05:43:34Z <-> commit `75bc166a8a3b` via
   `t_261212043102c6fab2`, tier B+G). This is the second successive git32
   wave in which the brief's wave name matches no landed file in the block.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (238 s, 4352 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 238 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused. For the
   fourth successive git32 row the note legs are NIC forever from clone
   evidence.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's blocked rows for
   the git13/git21/git28/git29 seats are separate rows (tier B) sharing seats
   with landed rows git13/git21/git28/git29 in this same wave; no separate
   blocked row is named for git32. Seat is never row identity. The honest
   verdict is "no FIX round evidenced at the 2026-12-12T05:52:54Z freeze",
   with filed->commit (4114 s, D) as context, not proof. Brief-404/mirror
   lag for the subject row is likewise NIC (evidence row 10); this fill23
   brief was readable at claim, which proves nothing about the subject row's
   mirror state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T00:39:36-05:00 local but converts to 2026-12-12T05:39:36Z UTC —
   before conversion its naive clock time predates its own filing
   (04:31:02Z) by hours. Convert before any date join, or the 3rd commit
   lands in the wrong hour and the wave's git order inverts against its
   parent.
6. **The ~10 READY rows at the probe are not on main at the clone freeze.**
   The brief states ~10 READY rows still awaited verdicts at its freeze
   (tier B, probe 2026-12-12T05:48:55Z). On main at HEAD `7b37e40f2c6d`
   (2026-12-12T05:52:54Z, tier G) the only commit after this wave's last
   commit (`e52887505a18`, 05:41:18Z) is the Feed HEAD, 696 s later; those
   rows had not landed on main by the freeze. Counting main commits
   `2ca394da9218..7b37e40f2c6d` reconciles exactly: 25 (this wave) + 1
   (Feed HEAD) = 26. When those READY rows do land they are a separate
   cohort; merging them into this wave's census would corrupt every lag and
   concordance computed from it.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost a fourth successive time for
   git32: on 2026-12-12 every note leg is NIC forever from clone evidence,
   READY->LANDED is only bounded (238 s, 4352 s], and first-try cannot be
   separated from a retry.
2. **Join waves by row id, never by wave label.** Brief wave35, subject-file
   wave32 and block-mate wave31/wave33 names (2026-12-12) disagree inside one
   landing block; the commit-subject row id is the only stable key. Print
   both labels beside any wave claim, or the census silently mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `afdc1a507323`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 238 s, inside a 245 s -> 188 s falling sweep) as
   READY->LANDED time.
5. **Report wave lags as range + direction, not one median.** Here
   245 s -> 188 s falling with one +1 s uptick (n=23, mean 221.9 s, median
   227 s, 2026-12-12) while the immediately preceding git32-audited wave
   rose 149 s -> 161 s. A single median across either drift describes no
   actual end row; segment the block (here pos 1-2: 245 s; pos 25: 188 s)
   before quoting speed.
6. **Keep post-wave READY landings in their own census.** At the
   2026-12-12T05:52:54Z clone freeze the ~10 brief-tier-B READY rows were
   not on main at all, and the next main commit is a Feed 696 s after the
   wave (tier G); when they land they are a different cohort from this wave.
   Counting them together inflates wave size and corrupts every lag and
   concordance computed from it.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced again: without row-id joins, even a perfect export would
be filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill23 brief `t_261212054939b740ef` (git32 allocation: subject `t_261212043102c6fab2` done 2026-12-12T05:43:34Z; 25-flip window 05:43:28Z-05:44:26Z; 23 allocated done seconds, git34 first / git28 last; probe 05:48:55Z OPEN=0; ~10 READY rows awaiting verdicts; git15 evidence note; separate blocked rows git13/git21/git28/git29) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (25-commit wave `2ca394da9218..e52887505a18`; 23 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic; boundaries) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `75bc166a8a3b11efbcb7fadfb481b7fc3aee5a1a` (`studies/git32-wave32-firstflip-1212.md`, 372 insertions, embedded STUDY note lines 28-79) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git32-wave32-firstflip-1212.md` (predecessor study: rising-lag wave 149 s -> 161 s, distinction table, READY bounds discipline) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git42-firstflip-1212.md` (git42 first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git32-wave29-landing-1212.md` (falling-lag predecessor wave 232 s -> 200 s, cited for lag-direction contrast only) | 2026-12-12 | tool (within 60d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60d) |
| S8 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule, line 28; FIRST-GO STUDY-note requirement, line 16) | 2026-12-12 | method (within 2y) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S7 and S9 are within 60 days of 2026-12-12,
method source S8 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC/n/p) wherever graded above; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, ~10 READY count, blocked-row
  notes) are brief-supplied; only filing/commit/parent clocks were
  re-measured in this clone. If a hub export contradicts a brief instant,
  the wave table and every D lag using it must be re-issued, not patched
  silently.
- The filed->commit leg (4114 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=23 allocated order tests but n=1 subject row: the order/lag
  readings rest on n=23 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled. Lag
  direction has now been seen rising (149 s -> 161 s) and falling
  (245 s -> 188 s) in successive git32-audited waves — no directional law is
  claimed from n=2 changes of sign.
- The 2 unallocated flips' hub seconds (git4 `1ef064a27f6a`, git9-PLAN
  `5cdc6a264657`) are n/p in the allocation; if either was in fact flipped
  before git32 on the hub clock, reading 2's disclaimer is the only
  protection — the git-clock third position (G) would still stand. The
  widened hub gaps where they sit are consistency, not proof.
- Wave-name drift (brief wave35 vs file wave32, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.

## FILES

studies/git32-wave35-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave35-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave35-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212054939b740ef`; tip sha on the row note (supervisor pushes).
One new file: `studies/git32-wave35-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
