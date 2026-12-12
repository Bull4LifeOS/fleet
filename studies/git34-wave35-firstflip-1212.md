# First flip of the 25-wave: git34's row `t_2612120418497750a6` — 2026-12-12

Slug: `git34-wave35-firstflip-1212` · Date: 2026-12-12 · Seat: git34 · This row: `t_261212054940772b9b`
Subject row: `t_2612120418497750a6` (`SL-GOAL study git34-wave31-landing-1212 [fill16]`,
brief-stated done 2026-12-12T05:43:28Z — the FIRST flip of the 25-row wave)

FILES: studies/git34-wave35-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git34-wave35-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git34-wave35-firstflip-1212.md`
  is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git34-wave35-firstflip-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T05:48:55Z (OPEN=0 for each allocated
  seat, brief tier B, 327 s after the subject LANDED second); clone HEAD freeze =
  `7b37e40f2c6d` at 2026-12-12T05:52:54Z (git, tier G). Every count below is true
  only at its stated freeze; brief context at the probe (~10 READY rows still
  awaiting verdicts; git15 row todo re-offered, FIX closed at main `3adb381`,
  orchestrator resume pending engine, evidence only; 7 HELP-blocked rows still
  blocked, with separate blocked rows for the git13/git21/git28/git29 seats) is
  tier B at 2026-12-12T05:48:55Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill23 git34 allocation: audit the just-landed row
  `t_2612120418497750a6` (brief-stated done 2026-12-12T05:43:28Z, FIRST flip of
  the 25-row wave brief-stated 2026-12-12T05:43:28Z-05:44:26Z): reconstruct its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, and check brief-404/mirror
  lag. Deliverable: this one file — evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git34-wave31-landing-1212.md` (the very file the subject row landed,
  commit `627154fdc740`, 2026-12-12T05:39:23Z) already fixed the blob-proof,
  distinction-table and stage-duration forms for this seat;
  `studies/git32-wave32-firstflip-1212.md` (2026-12-12) owns the first-flip
  wave-order test; `superleader/land_gate.py` (2026-12-09) is the rule a lander
  mirrors. This study replays only the subject row's git identity and wave
  position, and re-tests first-flip at n=23 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (2026-12-12T05:52:54Z). Subject
  landed commit `627154fdc740c3963683a0b68d63c65c25c64a1e`: resolves, ancestor
  of HEAD, subject names git34 + `t_2612120418497750a6`, 1 file
  (`studies/git34-wave31-landing-1212.md`, 284 insertions), parent
  `2ca394da9218` (2026-12-12T05:28:00Z, pre-wave HEAD); git stamp
  `2026-12-12T00:39:23-05:00` converts to 2026-12-12T05:39:23Z (G);
  `git log --all --grep=t_2612120418497750a6` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `4c9dbbf9a02aa2d51807380daa67f05dffe4b8a4` (G). Hub LANDED second
  2026-12-12T05:43:28Z, wave window, probe and the other 22 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself
  (`studies/git34-wave31-landing-1212.md:9-59`) and in
  `studies/git32-wave32-firstflip-1212.md:28-79`.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 25 wave commits the same way and join the 23 allocated brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=23, plus the 2 unallocated git commits); (6) FIX/first-try reading against
  the brief (no FIX named for this row; separate blocked rows for git13/git21/
  git28/git29 seats are distinct rows); (7) ranked conclusion, sources,
  CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave35-firstflip-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `627154fdc740`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git34's row the first flip of the 25-wave on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T05:43:28Z?
Three sub-questions decide it: (a) does a git commit naming git34 +
`t_2612120418497750a6` exist, land exactly the allocated file, and sit first in
the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED
latency, or a FIX/first-try verdict be read from this clone at all — and if
not, what bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave35 (cycle146 replacements, fill23), while the subject commit and its file
say wave31/[fill16], and the other landed files in the same block say
wave31/wave32/wave33, SL-PLAN, SL-E or SL-X, from fill16/fill22/fill11 cohorts
(all tier G subjects, 2026-12-12). Identity below is therefore paired by row
id in the commit subject, never by wave label and never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-wave31-landing-1212.md` (this seat, commit `627154fdc740`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 9-59), blob-equality proof, distinction table for successive git34 rows, wave31 census 120/120 on 16 enumerated | It audits its own subject row (wave29-study row, landed 2026-12-12T04:12:33Z hub), not its own landing at 2026-12-12T05:43:28Z |
| `studies/git32-wave32-firstflip-1212.md` (git32, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, lag-drift reading, READY bounds discipline | Different wave (04:26:47Z-04:27:41Z hub, 2026-12-12) and n=22 allocated; this wave's head row and n=23 re-test are new |
| `studies/git34-wave29-landing-1212.md` (git34, 2026-12-12) | Row-id creation decode (`t_YYMMDDHHMMSS...`), two-clocks rule, READY n=0 there | Subject-of-subject history only; cited for the decode rule, not re-audited |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git34 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212034102fb292a (subject-of-subject) | 2026-12-12T03:41:02Z | `studies/git34-wave29-landing-1212.md` | `15d78e21bc66` 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z |
| **t_2612120418497750a6 (subject of this study)** | **2026-12-12T04:18:49Z** | **`studies/git34-wave31-landing-1212.md`** | **`627154fdc740` 2026-12-12T05:39:23Z** | **2026-12-12T05:43:28Z (FIRST flip, tier B)** |
| t_261212054940772b9b (this fill23 row) | 2026-12-12T05:49:40Z | `studies/git34-wave35-firstflip-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 80-91 minutes; the subject
row's own file is the audit of the previous git34 row, not of itself. The last
row's filing decode (2026-12-12T05:49:40Z, tier G-derived) is 45 s after the
brief probe second (tier B) — the refill row follows the zeroing probe, it
does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612120418497750a6` (row-id decode `261212041849`) | 2026-12-12T04:18:49Z | G (decode; house decode in `studies/git34-wave31-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 9-59 of `studies/git34-wave31-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*0418497750a6*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `627154fdc740c3963683a0b68d63c65c25c64a1e`, subject names git34 + row, 1 file (`studies/git34-wave31-landing-1212.md`, 284 insertions), parent `2ca394da9218bd1890518bd5d74f194689c8fd85` | committer 2026-12-12T05:39:23Z (`2026-12-12T00:39:23-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `7b37e40f2c6d`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `4c9dbbf9a02aa2d51807380daa67f05dffe4b8a4` at `627154fdc740` == blob at HEAD `7b37e40f2c6d` | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T05:43:28Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 245 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 245 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T05:52:54Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill23 brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git34 | 2026-12-12T05:48:55Z, 327 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill23 study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:18:49Z -> 05:39:23Z | 4834 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 05:39:23Z -> 05:43:28Z | 245 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 04:18:49Z -> 05:43:28Z | 5079 s | 245 s is ~5% of the total |
| READY -> hub LANDED | READY at n/p -> 05:43:28Z | >245 s and <=5079 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 05:43:28Z -> 05:48:55Z | 327 s | B clocks |

## Wave-order test — does first flip track commit order? (D, n=23 allocated)

Replayed 2026-12-12 at HEAD `7b37e40f2c6d`: the block after pre-wave parent
`2ca394da9218` is 25 commits (2026-12-12T05:39:23Z-05:41:18Z, span 115 s, tier G,
converted from -05:00 stamps); every allocated row below resolves to exactly
one `--all --grep` commit, an ancestor of HEAD (verified for all 23, tier G),
naming its seat + row and landing exactly one studies (or study-doc) file,
except the two unallocated commits noted. Hub LANDED seconds are brief tier B;
lags are derived (D). Commit shas shown truncated to 12; full subject sha in
row 6 above.

| Pos (git) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | **git34** | **627154fdc740** | **2026-12-12T05:39:23Z** | **2026-12-12T05:43:28Z** | **245** |
| 2 | git18 | d090a739ef41 | 2026-12-12T05:39:27Z | 2026-12-12T05:43:32Z | 245 |
| 3 | git32 | 75bc166a8a3b | 2026-12-12T05:39:36Z | 2026-12-12T05:43:34Z | 238 |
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

1. **First on both clocks.** Git topological order over
   `2ca394da9218..e52887505a18` is 25 commits (2026-12-12T05:39:23Z-05:41:18Z,
   span 115 s); git34 `627154fdc740` is the first commit, its parent is the
   pre-wave HEAD `2ca394da9218`, and its hub second 05:43:28Z is the first of
   the 23 allocated. Git order and hub order agree seat-for-seat for all 23
   allocated rows (253/253 concordant pairs, D).
2. **The 2 unallocated commits are named, their hub seconds are not.**
   git4-wave33 `1ef064a27f6a` (pos 6, 1 file `studies/git4-wave33-landing-1212.md`)
   and git9-PLAN `5cdc6a264657` (pos 11, 1 file under `docs/next_rows/`) sit
   inside the block (all tier G) but the fill23 allocation gives no hub second
   for either. So the honest claim is "1st of 23 allocated (hub, B) and 1st of
   25 commits (git, G)" — never a bare "1st of 25" on the hub clock. Both sit
   after pos 1, so neither threatens the first-flip claim itself; only
   mid-block hub ranks are stated out of 23, never out of 25.
3. **The lag tapers down.** Allocated lags run 245 s (pos 1-2, joint max) to
   188 s (pos 25), mean 221.9 s, median 227 s (n=23, D), with one 1 s uptick
   (git39, 234->235 s) against an otherwise falling sequence. The head seat's
   245 s therefore does not mean the head row waited longest by design — it
   means the sweep mark landed at a roughly constant hub cadence while git
   commits spread over 115 s, so later commits necessarily show shorter
   commit->hub spans. One median (227 s) describes no end row; quote range
   and direction.
4. **Hub span vs git span.** Allocated hub span 58 s
   (05:43:28Z-05:44:26Z, gaps 2-5 s, median 2 s, D) vs git span 115 s over
   25 commits (gaps 2-9 s, median 4 s, D). Here the git clock is the wider
   clock and the hub clock the dense one — the reverse of the predecessor
   wave (`studies/git32-wave32-firstflip-1212.md`, 2026-12-12). Position is
   evidence (253/253 concordance), spacing is not identity.
5. **Boundaries are clean.** Pre-wave quiet: parent `2ca394da9218` at
   2026-12-12T05:28:00Z, 683 s before the block's first commit (tier G). Next
   commit is the Feed HEAD `7b37e40f2c6d` at 2026-12-12T05:52:54Z, 696 s
   after this block's last commit (tier G), parent-linked directly to
   `e52887505a18` — so `2ca394da9218..7b37e40f2c6d` reconciles exactly:
   25 (this wave) + 1 (Feed HEAD) = 26 commits, no interleaved cohort.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `627154fdc740` is the only commit in all refs naming
   `t_2612120418497750a6`, is an ancestor of HEAD `7b37e40f2c6d`, lands exactly
   the allocated file (284 insertions), its blob equals HEAD's blob
   `4c9dbbf9a02a`, and it is the first commit after pre-wave parent
   `2ca394da9218` (all measured 2026-12-12). Its brief hub flip
   2026-12-12T05:43:28Z is tier B and is paired by row id, never by the 245 s
   clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave35/cycle146/fill23; the subject commit says wave31/[fill16]; block-mates
   say wave31/wave32/wave33/SL-PLAN/SL-E/SL-X from fill16/fill22/fill11
   cohorts (all tier G subjects, 2026-12-12). Any join on wave name pairs the
   wrong commits into this census. The row id in each commit subject is the
   only key that survives (subject pair: brief hub second 05:43:28Z <->
   commit `627154fdc740` via `t_2612120418497750a6`, tier B+G).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (245 s, 5079 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 245 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's blocked rows for the
   git13/git21/git28/git29 seats are separate rows (tier B) and say nothing
   about these landed rows. The honest verdict is "no FIX round evidenced at
   the 2026-12-12T05:52:54Z freeze", with filed->commit (4834 s, D) as
   context, not proof. Brief-404/mirror lag for the subject row is likewise
   NIC (evidence row 10); this fill23 brief was readable at claim, which
   proves nothing about the subject row's mirror state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T00:39:23-05:00 local but converts to 2026-12-12T05:39:23Z UTC —
   before conversion it appears to predate its own filing (04:18:49Z) by
   hours and land in the wrong position against its parent
   (2026-12-12T05:28:00Z). Convert before any date join, or the head commit
   inverts against the pre-wave HEAD.
6. **Boundaries reconcile exactly; no next READY block is in this clone
   range.** Counting `2ca394da9218..7b37e40f2c6d` gives 26 commits: the
   25-commit wave plus the single Feed HEAD 696 s after the last wave commit
   (tier G). The ~10 READY rows cited at the probe (tier B,
   2026-12-12T05:48:55Z) had not landed by HEAD; merging their future block
   into this census would corrupt both, exactly as predecessor waves warned
   (2026-12-12).

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again: for the head row on
   2026-12-12 every note leg is NIC forever from clone evidence,
   READY->LANDED is only bounded (245 s, 5079 s], and first-try cannot be
   separated from a retry.
2. **Join waves by row id, never by wave label.** Brief wave35, subject-file
   wave31 and block-mate wave32/wave33/PLAN names (2026-12-12) disagree
   inside one landing block; the commit-subject row id is the only stable
   key. Print both labels beside any wave claim, or the census silently
   mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `4c9dbbf9a02a`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 188-245 s, tapering) as READY->LANDED time.
5. **Report wave lags as range + direction, not one median.** Here
   245->188 s tapering (n=23, mean 221.9 s, median 227 s, 2026-12-12) while
   the predecessor wave rose 149->161 s (`studies/git32-wave32-firstflip-1212.md`,
   2026-12-12). A single median across either drift describes no actual end
   row; segment the block (here pos 1-2: 245 s; pos 24-25: 188-192 s) before
   quoting speed.
6. **Keep hub ranks honest about unallocated commits.** Two of the 25 git
   commits (git4 `1ef064a27f6a` pos 6, git9-PLAN `5cdc6a264657` pos 11,
   2026-12-12) have no hub second in this brief: write "1st of 23 allocated
   (hub)" and "1st of 25 commits (git)", never a bare "1st of 25".

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill23 brief `t_261212054940772b9b` (git34 allocation: done 2026-12-12T05:43:28Z first flip; 25-flip window 05:43:28Z-05:44:26Z; 23 allocated done seconds; probe 05:48:55Z; ~10 READY rows awaiting verdicts; git15 evidence note; separate blocked rows git13/git21/git28/git29) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (25-commit wave `2ca394da9218..e52887505a18`; 23 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `627154fdc740c3963683a0b68d63c65c25c64a1e` (`studies/git34-wave31-landing-1212.md`, 284 insertions, embedded STUDY note lines 9-59) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git34-wave31-landing-1212.md` (subject file: two-clocks method, wave31 120/120 on 16 enumerated, lag band 176-185 s, NIC hub legs) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git32-wave32-firstflip-1212.md` (git32 first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer, READY bounds discipline) | 2026-12-12 | tool (within 60d) |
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
- The filed->commit leg (4834 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=23 allocated order tests but n=1 head row: the order/lag
  readings rest on n=23 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 2 unallocated flips' hub seconds (git4 `1ef064a27f6a`, git9-PLAN
  `5cdc6a264657`) are n/p in the allocation and sit at git pos 6 and 11, after
  the subject; if either were in fact flipped before git34 on the hub clock,
  reading 2's disclaimer is the only protection — the git-clock first
  position (G) would still stand.
- Wave-name drift (brief wave35 vs file wave31, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.

## FILES

studies/git34-wave35-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave35-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave35-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212054940772b9b`; tip sha on the row note (supervisor pushes).
One new file: `studies/git34-wave35-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
