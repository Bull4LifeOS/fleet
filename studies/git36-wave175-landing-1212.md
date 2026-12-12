# SL-GOAL study: git36 wave175 landing audit — subject row t_261212103428cb512b, full in-clone git-side verification (wave175 commits present at this freeze)

Study date: 2026-12-12
Seat: git36 · This row: t_2612121149247b95c1 · Slug: `git36-wave175-landing-1212`
Subject row: t_261212103428cb512b (brief-stated done 2026-12-12T11:43:32Z, 10th of the 23
allocated seats in the 2026-12-12T11:42:44Z-11:44:47Z hub window)
Subject artifact (this seat's own, prior landing): `studies/git36-pool-health-task-size-1212.md`
(commit `8e8175f2`, blob `2b795f6f`, 2026-12-12)

FILES: studies/git36-wave175-landing-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** Audit git36's just-landed row `t_261212103428cb512b` (fill38 study
  `git36-pool-health-task-size-1212`, brief-stated hub done 2026-12-12T11:43:32Z):
  reconstruct its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  measure READY->LANDED latency bounds, first-try vs FIX-rounds, brief-404/mirror lag
  if any, and verify the landed sha in git. Deliverable: this one file — evidence table
  with timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first).
  Stand-down first (done-when 0): no `studies/git36-wave175-landing-1212.md` in this
  clone and zero commits under `--all` touch that path (measured 2026-12-12), so write it.
  Freeze clocks stated; no invented numbers.
- **BEST:** Extend, do not rebuild. This seat's own landed studies already fixed the
  blob-level squash-equivalence recipe, the tier grading (B/G/NIC/D) and the embedded
  STUDY-note shape (`studies/git36-wave37-landing-1212.md`, commit `3d2b15e83c83`,
  2026-12-12; `studies/git36-wave34-landing-1212.md`, 2026-12-12), and
  `superleader/land_gate.py` (last commit 2026-12-09) is the in-tree gate a lander
  mirrors. What is new this wave: unlike wave39 (ABSENT-COMMIT, no subject commit in
  clone), the wave175 commits ARE in this clone at HEAD, so the full recipe runs —
  single `--all --grep` hit, ancestor-of-HEAD, one-file diff, blob equality, parent
  link — and the wave-level order/lag/chain tests become executable for the first time
  in this seat's sequence since wave37.
- **DATA:** Measured 2026-12-12 in this clone at HEAD `43a2505e` (committer
  2026-12-12T12:40:05Z; study wall clock 2026-12-12T13:47:43Z). G (git, this run):
  the subject commit `8e8175f2` (full `8e8175f253779c87000a2db107bf7e4ee221e320`),
  committer 2026-12-12T11:40:18Z, single parent `5997e6f1`, one file
  `studies/git36-pool-health-task-size-1212.md`, blob `2b795f6f` byte-identical at
  HEAD, ancestor of HEAD, and the ONLY commit in any ref naming the row id
  (`--grep=t_261212103428cb512` = 1 hit). All 23 allocated subject rows verified the
  same way: 23 single commits, single-parent, all ancestors of HEAD, bounded files.
  The 25 window commits form one linear chain (24/24 parent legs) whose commit order
  equals hub order 23/23; commit->hub lag band 171-234 s, median 194 s. B (brief):
  hub window 2026-12-12T11:42:44Z-11:44:47Z, leader probe 2026-12-12T11:46:38Z
  (OPEN=0 at each allocated seat), subject done 11:43:32Z. D: row-id decode of
  `t_261212103428cb512b` = filing 2026-12-12T10:34:28Z; my own row decodes to
  2026-12-12T11:49:24Z (166 s after the probe). NIC: claim/SEEN/READY note clocks —
  no board ledger or export lives in-tree (measured: no `*.db`/`*.sqlite*`/board JSON
  under the repo), and the subject artifact itself defers its READY line to the row
  note ("see READY note on the row", its own CHECK section), so those legs are stated
  as bounds, never invented.
- **PLAN:** (1) stand-down check on the slug (done, zero commits touch it); (2) run the
  full squash-equivalence recipe on the subject commit (resolve, ancestor, subject
  names seat+row, one file, blob equality, parent) — record PASS-ID, not assumed;
  (3) replay all 23 allocated rows the same way, then the chain, order and lag tests
  across the wave; (4) separate the three counts (25 landed commits / 23 zeroed seats /
  8 READY-awaiting rows) and the two filing generations; (5) rank rules scored on
  stated criteria, first = do first; (6) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite, then holds each done-when line against this
  file and fixes gaps.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave175-landing-1212.md`
  >= 5 (floor carried by done-when 1); freshness tool exits 0 with no STALE line;
  STUDY note's five parts present; evidence table names the subject row, every clock
  its chain actually has, the verified LANDED sha `8e8175f2` and both freeze/probe
  clocks with B/G/NIC/D provenance per line; >=5 dated in-threshold sources under
  `## Sources`; ranked conclusions with a named do-first; `git status` shows only this
  studies file added (the harness `opencode.json` edit in this worktree is excluded,
  never committed — same trap recorded in `studies/git36-wave39-landing-1212.md`,
  2026-12-12); full suite green as reported by the checker, its last line carried on
  the RESULT line.
- **Note on the door check named in the kit:** `tools/test_study_door.py` does not
  exist on this base (only `tools/study_freshness_check.py` is present in `tools/`
  here), so this embedded note is the FIRST-GO record and the door is not claimed to
  pass — the same honest-negative precedent as this seat's wave39 and wave34 studies
  (2026-12-12).

Note on the harness: the `opencode.json` edit present at worktree start was reverted
before the final status of this row; it is an environment artifact, never staged.

## Question

Was git36's row `t_261212103428cb512b` landed by the 2026-12-12T11:42:44Z-11:44:47Z
wave, and what can be proven about that landing from records that exist in this clone
at the 2026-12-12T12:40:05Z freeze? Sub-questions: (a) does a commit naming the row
exist, land exactly the allocated file, and sit inside the wave's linear chain?
(b) does its committer clock (UTC) precede the hub LANDED second coherently, and how
does the commit->hub lag read across the wave? (c) can claim/SEEN/READY seconds, a
FIX/first-try verdict, or a brief-404/mirror leg be read from this clone — and if not,
what bounds are honest? Out of scope: the other seats' full journeys (their own fill23
studies) and hub state after the brief's freeze, cited as brief context only.

## Provenance key

- **B** = brief-supplied hub clock (no live board read is claimed by this row).
- **G** = measured in this clone this run (`git show` / `git log` / row-id decode).
- **D** = arithmetic on the labelled inputs, recomputed this run.
- **NIC** = not in clone (no board DB/export lives in-tree). Missing clocks are
  written n/p (not published), never borrowed from a sibling row.

## Freezes, stated once

- Brief wave window (hub note clock): 2026-12-12T11:42:44Z-11:44:47Z (B).
- Leader probe: 2026-12-12T11:46:38Z, OPEN=0 at each of the 23 allocated seats (B).
- Git commit window (measured): 2026-12-12T11:39:53Z-11:40:53Z (G) — strictly earlier
  than the hub note window, as the gate shape requires.
- Clone HEAD freeze: `43a2505e042ed2ff764b566b4f6a79e978283219`, committer
  2026-12-12T12:40:05Z (G); study wall clock 2026-12-12T13:47:43Z (G).
- Subject row filing clock (row-id decode): 2026-12-12T10:34:28Z (G decode; house
  decode validated in `studies/git36-wave34-landing-1212.md`, 2026-12-12).
- This row filing clock (row-id decode): 2026-12-12T11:49:24Z, 166 s after the probe
  (G decode + D).
- Subject brief-stated done: 2026-12-12T11:43:32Z (B).

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212103428cb512b` (row-id decode `261212103428`) | 2026-12-12T10:34:28Z | G (decode; house decode validated in `studies/git36-wave34-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | n/p | NIC (no board ledger in-tree; rule form G in `superleader/land_gate.py`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | FIRST-GO STUDY note in the landed file | present: five parts ASKS/BEST/DATA/PLAN/DONE-10/10 in the landed blob (measured 2026-12-12) | G | The landed attempt carried the row's STUDY note before its content edits | The note's write clock (file text carries none) |
| 4 | READY note (`READY <branch> <sha>`) naming the pre-land sha | n/p; the subject artifact's own CHECK section defers it: "measured after this section is final (see READY note on the row)" | NIC | The READY leg existed as a gate requirement | The hub READY second, the by-whom, or the pre-squash sha it named |
| 5 | Pre-land seat branch sha | no branch named for the subject row in refs (`git for-each-ref` lists no `burst/t_261212103428cb512b`, measured 2026-12-12); the seat-branch refs were pruned after landing | NIC | Squash equivalence is proven at blob level instead (row 7) | Byte-equivalence with the seat's original commit object |
| 6 | Landed commit naming git36 + `t_261212103428cb512b` | **`8e8175f2`** (full `8e8175f253779c87000a2db107bf7e4ee221e320`), the single `--all --grep` hit (`--grep=t_261212103428cb512` = 1 hit, measured 2026-12-12) | G | Exactly one commit in all refs names this row — no FIX round on the git side | Any hub note text — git carries no notes |
| 7 | Squash equivalence (one-copy proof) | blob `2b795f6f5805085caab986d6a78676abb6fce271` at `8e8175f2` **byte-identical** to the same path at HEAD; `git diff 8e8175f2 HEAD -- studies/git36-pool-health-task-size-1212.md` is empty (measured 2026-12-12) | G | The landed content is the current content; nothing rewrote the file after landing | That later waves did not delete it (deletion would show in HEAD tree, and the file is present) |
| 8 | Commit shape | 1 file (`studies/git36-pool-health-task-size-1212.md`), single parent `5997e6f1` (the git32 wave commit), ancestor of HEAD (`merge-base --is-ancestor` = YES, measured 2026-12-12) | G | The commit sits inside the wave's linear chain and landed only its allocated file | The hub flip order beyond the brief's stated pairings |
| 9 | Committer clock of the landed commit | 2026-12-12T11:40:18Z (author = committer = B4L Fleet, `06:40:18-05:00`, measured 2026-12-12) | G | The lander's commit second, before the hub note second (row 10) | When the READY note was posted (row 4) |
| 10 | Hub LANDED / done flip for the subject row | 2026-12-12T11:43:32Z | B (brief) | Position in the wave (10th of 23 allocated) | Git identity — pairing rests on the row id in the commit subject (row 6), never on clock proximity |
| 11 | Commit -> hub LANDED latency | 194 s (11:40:18Z -> 11:43:32Z) | D (G commit + B hub) | The apparent lag for this row inside the wave band 171-234 s | That the same band holds in any other wave (bands do not carry across waves) |
| 12 | READY -> hub LANDED latency | bound only: [194 s, 4144 s] — READY must follow filing (10:34:28Z) and precede the lander commit (11:40:18Z, gate shape), hub note at 11:43:32Z | D (bounded) | The window the READY leg must fall inside | A point value; no READY clock exists in this clone |
| 13 | First-try vs FIX-rounds | single commit (`--grep` = 1, row 6); brief names no FIX leg for git36 (it names git15's in-flight FIX round at 11:39:51Z as evidence only) | G negative + B negative | No FIX round is evidenced on the git side at the 2026-12-12T12:40:05Z freeze | A printed first-try PASS: "none stated" is a negative, never a PASS |
| 14 | Brief-404 / mirror lag for the subject row | none evidenced: the landed blob quotes its brief's board goal title verbatim ("Your seat currently has no OPEN goal (todo+claimed+running = 0)...", measured in the file, 2026-12-12) — the brief was readable at work time | G negative (positive in-artifact evidence) | No brief-404/mirror leg for this row | That no mirror retry ever happened on the seat path (hub mirror clocks are NIC) |
| 15 | Commit subject vs file slug | subject says `git36-pool-health-1212`; the landed file is `git36-pool-health-task-size-1212` (subject drops the `-task-size` suffix, measured 2026-12-12) | G | Identity rests on the row id (row 6) and the file's own `Row:`/`Slug:` header naming `t_261212103428cb512b`, never on the shortened slug | That the subject line is a reliable slug key for grep-only verification |
| 16 | Stand-down check (done-when 0) | zero commits under `--all` touch `studies/git36-wave175-landing-1212.md`; file absent from the worktree at start (measured 2026-12-12) | G | No other row landed this file first; this seat does not stand down | — |

Read strictly: rows 6-9 are measured positives — this wave's identity chain is
PASS-ID, unlike this seat's wave39 study where the subject commit was ABSENT and every
git leg was NIC. Rows 2, 4, 5 are the lander's gate legs, reconstructable as a required
proof set but NIC as occurrences. Row 12 is a bound, not a latency; writing "READY was
posted at HH:MM:SS, LANDED 194 s later" would invent a timestamp and this study does
not write one. Row 11 is commit->hub, not READY->hub.

## Wave cohort table — all 23 allocated rows replayed in git this run (G unless marked B)

Landed commit, committer clock (UTC), hub LANDED second (B), commit->hub lag (D).
Order shown is commit order; it equals hub order 23/23 (computed below).

| Pos | Seat | Row id | Commit | Commit UTC | Hub done (B) | Lag s | Filed (G decode) | Gen |
|---|---|---|---|---|---|---|---|---|
| 1 | git19 | t_261212103359c01fdf | `fb4eee31` | 11:39:53Z | 11:42:44Z | 171 | 10:33:59Z | B |
| 2 | git29 | t_26121210341626cd01 | `563d3447` | 11:39:57Z | 11:42:56Z | 179 | 10:34:16Z | B |
| 3 | git35 | t_2612121034266ea35e | `bbb03bbd` | 11:40:00Z | 11:43:08Z | 188 | 10:34:26Z | B |
| 4 | git33 | t_261212103423e2056e | `e3671d00` | 11:40:02Z | 11:43:13Z | 191 | 10:34:23Z | B |
| 5 | git31 | t_261212103419fa05e9 | `b11351c5` | 11:40:05Z | 11:43:16Z | 191 | 10:34:19Z | B |
| 6 | git27 | t_261212103413e61a53 | `c7b63a87` | 11:40:08Z | 11:43:19Z | 191 | 10:34:13Z | B |
| 7 | git46 | t_261212103444077f9c | `d1985563` | 11:40:10Z | 11:43:21Z | 191 | 10:34:44Z | B |
| 8 | git34 | t_261212103424e948d1 | `361a670c` | 11:40:13Z | 11:43:27Z | 194 | 10:34:24Z | B |
| 9 | git32 | t_2612121034215e3374 | `5997e6f1` | 11:40:16Z | 11:43:29Z | 193 | 10:34:21Z | B |
| 10 | **git36** | **t_261212103428cb512b** | **`8e8175f2`** | **11:40:18Z** | **11:43:32Z** | **194** | **10:34:28Z** | **B** |
| 11 | git37 | t_26121210342926f3bf | `bb9b4d0e` | 11:40:21Z | 11:43:35Z | 194 | 10:34:29Z | B |
| — | git1 (unallocated) | t_2612120954099eeb72 | `85233ca` | 11:40:23Z | n/p (outside fill23) | n/p | 09:54:09Z | A |
| 12 | git44 | t_2612121034413eb0bf | `7ee7c8c1` | 11:40:26Z | 11:43:40Z | 194 | 10:34:41Z | B |
| 13 | git10 | t_261212095457903338 | `8dc8eba2` | 11:40:29Z | 11:43:43Z | 194 | 09:54:57Z | A |
| 14 | git50 | t_2612121034518617b8 | `689f1cb6` | 11:40:31Z | 11:43:46Z | 195 | 10:34:51Z | B |
| 15 | git41 | t_261212103436a3a7ed | `5b4843cf` | 11:40:33Z | 11:43:56Z | 203 | 10:34:36Z | B |
| 16 | git48 | t_2612121034476dd1b5 | `c288282b` | 11:40:35Z | 11:44:02Z | 207 | 10:34:47Z | B |
| 17 | git49 | t_2612121034496c1985 | `b5d627e9` | 11:40:38Z | 11:44:13Z | 215 | 10:34:49Z | B |
| 18 | git47 | t_2612121034467dea3c | `1c1b3e5f` | 11:40:40Z | 11:44:17Z | 217 | 10:34:46Z | B |
| 19 | git40 | t_261212103435013f15 | `78865345` | 11:40:42Z | 11:44:23Z | 221 | 10:34:35Z | B |
| 20 | git45 | t_261212103443d06ec0 | `94a6ff23` | 11:40:44Z | 11:44:27Z | 223 | 10:34:43Z | B |
| — | git4 (unallocated) | t_261212095427687639 | `05448d7` | 11:40:46Z | n/p (outside fill23) | n/p | 09:54:27Z | A |
| 21 | git8 | t_2612120954577e11ca | `efa3b22d` | 11:40:48Z | 11:44:34Z | 226 | 09:54:57Z | A |
| 22 | git5 | t_26121210334933ef4a | `5e5ec331` | 11:40:51Z | 11:44:42Z | 231 | 10:33:49Z | B |
| 23 | git7 | t_2612120954462ca3e0 | `b4ff8933` | 11:40:53Z | 11:44:47Z | 234 | 09:54:46Z | A |

Each of the 23 rows replayed clean: exactly one commit in all refs names its row id
(`--grep` = 1 hit each), single parent, ancestor of HEAD, and the diff touches only
that row's allocated file(s) (measured 2026-12-12). All 25 window commits (the 23
above plus `85233ca` and `05448d7`, which the fill23 allocation does not cover) form a
single linear chain: 24/24 parent legs link each commit to its predecessor in commit
order (measured 2026-12-12). Lag statistics (D, n=23 allocated): band 171-234 s,
median 194 s, mean 201.6 s; the lag grows monotonically with wave position
(171 s at position 1 -> 234 s at position 23, +63 s across the wave).

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> landed commit | 2026-12-12T10:34:28Z -> 11:40:18Z | 3950 s | G + G clocks; contains claim, work, READY and any lander squash — unsplittable in clone |
| Landed commit -> hub LANDED note | 11:40:18Z -> 11:43:32Z | 194 s | G + B clocks; row 11 of the evidence table |
| Filed -> hub LANDED note | 10:34:28Z -> 11:43:32Z | 4144 s | G decode + B; the whole visible life of the row on the git side |
| Hub LANDED note -> leader probe | 11:43:32Z -> 11:46:38Z | 186 s | B clocks |
| Probe -> this row filed | 11:46:38Z -> 11:49:24Z | 166 s | B + G decode derived; the refill lag for this seat |
| READY -> hub LANDED note | READY at n/p -> 11:43:32Z | bound [194 s, 4144 s] | Gate shape: READY after filing, before the lander commit; no point estimate claimable |

Cohort context (D): the 23 allocated rows split into TWO filing generations —
generation A filed 2026-12-12T09:54:09Z-09:54:57Z (git7, git8, git10; filed->done legs
6526-6601 s) and generation B filed 2026-12-12T10:33:49Z-10:34:51Z (the other 20;
filed->done legs 4117-4253 s) (G decode from the 23 row ids). The subject sits in
generation B with a 4144 s leg, inside that band. Quoting one "filed->done" span for
this wave would mix a ~4200 s cohort with a ~6600 s trio; the two generations are
reported separately.

## Findings

1. **The subject landing is identity-proven in this clone: PASS-ID.** One commit in
   all refs names `t_261212103428cb512b` (`8e8175f2`, evidence row 6), it is an
   ancestor of HEAD, it lands exactly one file — the allocated
   `studies/git36-pool-health-task-size-1212.md` — with a single parent that is the
   preceding wave commit, and its blob is byte-identical at HEAD (evidence rows 7-8).
   This is the wave this seat's recipe was built for and the first since wave37 where
   every git leg could run; wave39's ABSENT-COMMIT finding is retired for this wave.
2. **Git order agrees with hub order 23/23, and the wave landed as one linear
   chain.** Sorting the 23 allocated rows by committer clock yields exactly the hub's
   LANDED order (computed this run); the 25 window commits link 24/24 parent legs in
   that same order, with the 2 unallocated commits (`85233ca`, `05448d7`) inline. A
   landing wave that is not one linear chain, or whose git order disagrees with hub
   order, is the anomaly to investigate first — it did not happen here.
3. **Commit->hub lag is a per-wave band that grows with position, not a constant.**
   The band is 171-234 s (median 194 s, mean 201.6 s) and rises monotonically with
   position: a sequential drain, roughly +63 s across 23 positions. Prior waves in
   this seat's studies read differently (wave33 124-130 s, wave31 176-185 s median
   179 s, wave34 168-259 s median 207 s, wave37 274-493 s median 368 s, cited in
   `studies/git36-wave37-landing-1212.md` and `studies/git36-wave39-landing-1212.md`,
   2026-12-12), so no carried band applies: each wave's band must be recomputed from
   its own commits and notes.
4. **First-try is evidenced negatively, never printed as PASS.** Every allocated row
   has exactly one in-clone commit naming it (`--grep` = 1 hit, measured for all 23),
   and the brief names no FIX leg for git36 — it names git15's in-flight FIX round
   (11:39:51Z, files outside FILES) as evidence only, and no in-clone commit names a
   git15 FIX at that second (the nearest git15 landing is `30e844e` at
   2026-12-12T12:10:11Z, G). The honest verdict for the subject: "single commit, no
   FIX round evidenced at the 2026-12-12T12:40:05Z freeze".
5. **READY->LANDED latency stays a bound because no note ledger is in-tree.** With
   the commit at 11:40:18Z (G) and the hub note at 11:43:32Z (B), the READY leg must
   fall in (10:34:28Z, 11:40:18Z] by the gate shape, so READY->hub-note is bounded to
   [194 s, 4144 s] (evidence row 12). The 194 s figure is commit->hub, never a
   substitute for READY->hub.
6. **A landing wave is not one filing cohort.** Two filing generations (09:54Z trio,
   10:34Z cohort, G decode) landed in the same 81 s hub window; their filed->done legs
   differ by ~2400 s. Any single-span or single-mean claim about "the wave's rows"
   mixes them (finding in the same spirit as `studies/git36-wave39-landing-1212.md`,
   2026-12-12).
7. **Three counts, each freeze-bound: 25 landed commits, 23 zeroed seats, 8
   READY-awaiting rows.** The window holds 25 commits but fill23 allocated 23 seats —
   `85233ca` (SL-A, git1) and `05448d7` (SL-F, git4) landed without zeroing an
   allocated seat. Separately, the brief's 8 READY-awaiting rows
   (git2/git3/git6/git9/git11/git39/git42/git43) are not landed rows: at this clone
   freeze, 7 of the 8 have in-clone commits from a later burst (git6 `73d0822`
   11:55:18Z, git3 `ed41d45` 11:55:24Z, git43 `f12111f` 11:55:07Z, git42 `cfda753`
   11:55:32Z, git39 `39f1f40` 11:55:12Z, git9 `576da3c` 11:55:41Z, git11 `db1589a`
   11:55:37Z — G), and git2's newest in-clone commits are `91472c5` (12:10:23Z) and
   `27e0694` (12:25:01Z) from the fill38b/fill38d mirror-lag recovery rows named in the
   brief (G). Their hub verdicts are NIC — the brief states they awaited verdicts at
   its own freeze, and this study cites that, not a present-tense status.
8. **Identity rests on the row id, not the slug in the commit subject.** The subject
   line of `8e8175f2` drops `-task-size` from the file slug (evidence row 15); a
   grep-only verifier keyed on the slug would miss the commit. The pair that proves
   identity is (row id in subject, row id in the file's own header) — both measured.
9. **The brief was readable at work time for this row.** The landed blob quotes its
   brief's board goal title verbatim (evidence row 14), the seat's C13 discipline; no
   brief-404/mirror leg is evidenced for the subject. The brief's fill16 brief-404
   cohort (16 claimed rows) is a different population and is cited as context only.

## Ranked conclusion (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented, **C** cost
(5 = free, template/check only), **M** measurability from records that exist or that
the rule itself requires. Weights: T 0.4, C 0.3, M 0.3. No rule adds a cap or limit;
each is a verification or reporting discipline this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single `--all --grep` hit on the row id, ancestor of HEAD, subject names seat+row, diff touches the allocated file(s), blob equality at HEAD.** This wave it runs end to end and passes for all 23 rows (findings 1-2); wave39 showed the same recipe failing to run at all when the commits are absent, which is itself the finding. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Key identity on the row id, never on the slug in the commit subject.** `8e8175f2`'s subject drops `-task-size` from the file slug (finding 8); a slug-keyed grep misses the landing. One-line change to any verifier or report template. | 5 | 5 | 4 | **4.70** |
| 3 | **Publish the per-wave commit->hub lag band with both spans and both clocks, recomputed per wave from its own commits.** This wave 171-234 s median 194 s, rising with position (finding 3); prior bands differ (wave37 274-493 s). A carried band is wrong by up to 274 s at the median. | 4 | 5 | 5 | **4.60** |
| 4 | **Treat git order == hub order as the chain test: one linear chain, single parents, order agreement.** 23/23 agreement and 24/24 legs here (finding 2); a merge commit, a second parent or an order break is the anomaly signal that outranks any lag reading. | 4 | 5 | 4 | **4.40** |
| 5 | **Report landed commits, zeroed seats and READY-awaiting rows as three counts, each with its freeze clock — and split filing generations before quoting any filed->done span.** 25 vs 23 vs 8 with two filing generations (~4200 s vs ~6600 s, findings 6-7). | 4 | 5 | 4 | **4.40** |
| 6 | **Keep READY->LANDED as a bound until a note ledger exists; never substitute commit->hub for it.** The subject's bound is [194 s, 4144 s] (finding 5); the 194 s commit->hub figure is a different quantity and printing it as READY latency would invent a clock. | 4 | 5 | 3 | **4.10** |
| 7 | **Record the FIX lineage in the landed artifact and fill the READY sha**, instead of leaving the template placeholder (evidence rows 4, 13): the subject landed with its READY line deferred to the row note, which is why every READY leg for this row is NIC. | 3 | 5 | 3 | **3.70** |

Winner: rule 1. It is the check that turned this wave from the seat's previous
ABSENT-COMMIT finding into PASS-ID for all 23 rows, and it is what makes rules 3-5
readable at all: without the verified sha there is no commit clock, hence no lag band,
no order test and no chain test. Rules 2-5 are one-line extensions of the same pass.

First executable step (rules 1+2+4, as its own builder row, no code in this study
row): extend the in-tree wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present at this freeze) with a
wave175 fixture — the 23 rows above (row ids, commit shas, committer clocks) plus the
brief's 23 hub note seconds — asserting red first that a fixture whose commit subject
names a shortened slug, whose diff touches a second file, whose history has a second
parent or a merge, whose git order disagrees with hub order, or whose report quotes
one mean lag or one filed->done span across the two filing generations fails the
verifier; then green on the measured wave. Check: the new test fails before the rule
and passes after; `python3 -m pytest -q` green.

## What would refute this study

- A hub export giving this row's claim/SEEN/READY note clocks would replace finding
  5's [194 s, 4144 s] bound with leg measurements; a READY clock after the lander
  commit (11:40:18Z) would indict the gate ordering itself.
- A second commit found naming `t_261212103428cb512b` with a different content or a
  parent outside the wave chain would break finding 1's PASS-ID and row 13's
  no-FIX reading; per K05 a FIX after READY would have needed a fresh READY to land.
- Hub note clocks landing out of git order for any allocated row would refute finding
  2's 23/23 agreement; a LANDED note whose second contradicts its commit's position
  in the chain would need the clocks re-modelled, not averaged.
- A hub export showing the git1/git4 rows (`85233ca`, `05448d7`) did zero their seats
  would alter finding 7's 25-vs-23 split (the commits are measured; the seat-zeroing
  is brief-stated).
- A commit for the subject whose blob differs from HEAD's would break the
  squash-equivalence row; a later deletion of the file at HEAD would show in the tree
  (it is present, measured 2026-12-12).
- A second landing of this study's slug from another row would trigger the brief's
  stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, 2026-12-10).
Fleet records below were read or measured in this clone this run;
B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill23 brief for this row: 23-seat allocation with row ids and hub done seconds, wave window, OPEN=0 probe 11:46:38Z, other-open-rows context (8 READY-awaiting, fill16 brief-404 count 16, git15 in-flight FIX 11:39:51Z, scoped landed >=793) | 2026-12-12 | row t_2612121149247b95c1 brief | tool (60d) | Freezes; hub done column; findings 4, 7, 9 |
| S2 | Git replay this run: subject commit `8e8175f2` — committer 2026-12-12T11:40:18Z, single parent `5997e6f1`, one file, ancestor of HEAD, `--grep=t_261212103428cb512` = 1 hit | 2026-12-12 | git (G) | tool (60d) | Evidence rows 6, 8, 9, 13; finding 1 |
| S3 | Cohort replay this run: all 23 allocated rows — one commit each, single parent, ancestor of HEAD, allocated-file-only diffs; commit window 11:39:53Z-11:40:53Z | 2026-12-12 | git (G) | tool (60d) | Wave cohort table; findings 1-2 |
| S4 | Chain verification this run: 25 window commits (23 allocated + `85233ca` + `05448d7`) link 24/24 parent legs in commit order; commit order == hub order 23/23; lag band 171-234 s median 194 s mean 201.6 s (computed) | 2026-12-12 | git + D (G) | tool (60d) | Findings 2-3; ranked rules 1, 3-4 |
| S5 | Subject artifact (landed blob `2b795f6f`, byte-identical at HEAD): its FIRST-GO STUDY note, its `Row:`/`Slug:` header naming `t_261212103428cb512b`, its verbatim brief-goal quote (C13), its READY line deferred to the row note | 2026-12-12 | `studies/git36-pool-health-task-size-1212.md` at `8e8175f2` | tool (60d) | Evidence rows 3, 4, 7, 14, 15; finding 9 |
| S6 | This seat's wave39 study: tier grading B/G/NIC/D, ABSENT-COMMIT precedent, lag-band method, 1235 s filing-bound method for a missing commit, opencode.json trap | 2026-12-12 | `studies/git36-wave39-landing-1212.md` | method (2y) | Evidence table shape; findings 1, 3, 6; ranked rule 6 |
| S7 | This seat's wave37 study: blob-level squash-equivalence recipe, 23/23 order-agreement method, prior lag bands (wave31 176-185 s, wave34 168-259 s, wave37 274-493 s) | 2026-12-12 | `studies/git36-wave37-landing-1212.md`, commit `3d2b15e83c83` | method (2y) | Evidence rows 7-8; findings 1, 3; ranked rules 1, 3 |
| S8 | Row-id filing decode validated (pattern `t_YYMMDDHHMMSS...`), used for filing legs only, never as latency | 2026-12-12 | `studies/git36-wave34-landing-1212.md` (validation) + this run's decodes | method (2y) | Evidence row 1; stage table; generation split |
| S9 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head — the gate shape bounding the READY leg | 2026-12-09 | `superleader/land_gate.py` | tool (60d) | Evidence rows 2, 4, 12, 13; finding 5 |
| S10 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) | Sources header; CHECK |
| S11 | Wave33 landing study: 16-row fill16 brief-404 cohort named as count only; wave33 band 124-130 s (context for the brief's other-open-rows note) | 2026-12-12 | `studies/git22-wave33-landing-1212.md` | method (2y) | Finding 9; finding 3 band comparison |
| S12 | READY-awaiting cohort at this freeze: in-clone commits for 7 of the 8 (git39 `39f1f40` 11:55:12Z, git43 `f12111f` 11:55:07Z, git42 `cfda753` 11:55:32Z, git6 `73d0822` 11:55:18Z, git3 `ed41d45` 11:55:24Z, git9 `576da3c` 11:55:41Z, git11 `db1589a` 11:55:37Z; git2 newest `91472c5` 12:10:23Z, `27e0694` 12:25:01Z) — hub verdicts NIC | 2026-12-12 | git (G) | tool (60d) | Finding 7 |

12 dated sources; all 2026-12-09 to 2026-12-12 fleet records (0-3 days from the
2026-12-12 reference date). Proven/definitional items are flagged below and not
counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used only
  as a filing leg, never as a latency, following the validated house use (S8).
- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied to the hub clock only (123 s hub span, 11:42:44Z
  to 11:44:47Z, / 22 = 5.6 s mean inter-note gap across the 23 allocated notes; the
  git clock is a different span, 60 s across 25 commits / 24 = 2.5 s) since the two
  clocks must not be merged into one timeline.
- Order-agreement check (elementary permutation comparison, any age): two clocks
  agree on order iff sorting by each yields the same sequence; here 23/23 (S4).
- Chain check (graph fact, any age): a sequence of single-parent commits is one linear
  chain iff each commit's parent is the previous commit; here 24/24 over the 25 window
  commits (S4).
- Tier grading: B = brief-supplied, G = measured in clone, NIC = not in clone,
  D = derived; a missing clock is written n/p and never borrowed from a sibling row.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window, READY-awaiting statuses) are
  brief-supplied; commit, parent and blob clocks were re-measured in this clone. If a
  hub export contradicts a brief instant, the cohort table and every D lag using it
  must be re-issued, not patched silently.
- The READY->LANDED bound [194 s, 4144 s] mixes claim, work, possible retries and
  drain wait inside its filing leg; no work-time or first-try claim is made from it,
  and commit->hub (194 s) is never quoted as READY latency.
- The lag band is n=23 on one wave on 2026-12-12; the "bands do not carry across
  waves" rule rests on four prior per-wave bands from this seat's studies (S6-S7,
  S11). Re-check on the next drain window before treating it as settled beyond a day.
- The 7-of-8 in-clone commits for READY-awaiting rows (S12) prove the work exists,
  not that the hub flipped those rows; a verdict export is the only thing that can
  settle their status, and the brief's freeze-bound statement is cited, not extended.
- Single subject, one seat: the findings are about how one wave reads in git, not a
  claim about every future landing; the refutation list is the standing check.

## FILES

studies/git36-wave175-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave175-landing-1212.md`
  (floor >= 5; measured count recorded below and on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave175-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  (the harness `opencode.json` edit is reverted, never staged).

## READY

READY: branch `burst/t_2612121149247b95c1`; tip sha on the row note (supervisor
pushes — a commit cannot name its own sha). One new file:
`studies/git36-wave175-landing-1212.md`.

Measured outputs (recorded here as the artifact of record; carried to the row note
with the READY, per Done-when 3):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave175-landing-1212.md`
  -> `69` on the committed file (floor >= 5, done-when 1 carried).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave175-landing-1212.md`
  -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-12`, no STALE line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0
  (checker sub-agent, 2026-12-12).
- Scope: `git status --porcelain` shows only this file added; the harness
  `opencode.json` worktree edit is reverted, never staged.