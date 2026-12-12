# git17 wave216b landing (2026-12-12): row `t_261212172205fd7e2b` (fill17) -> squash `5abdd49` 19:25:30Z -> LANDED 19:28:58Z — #11/15 of pass 2, #4/6 of the brief's 19:28:43Z-19:29:07Z slice, lag 208 s, READY->LANDED still a bracket [208, 7613] s; the branch objects a sibling study pointed at are gone, and 4 of this wave's 6 payloads landed without a reproducible CHECK number

Study date: 2026-12-12
Seat: git17 · Audited row: `t_261212172205fd7e2b` · This (fill6) row: `t_2612121933013cfb9f`
Slug: `git17-wave216b-landing-1212` · File: `studies/git17-wave216b-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave206-landing-1212.md` (commit
`5abdd493005c4d8846993a8a2a362d59b2d6438d`, 1 file +322 -0, lander squash)

Provenance tiers: **M** measured in git/code this run (2026-12-12) · **B** brief-supplied /
hub-stated 2026-12-12, not re-measurable in this clone · **D** derived by stdlib `datetime` from
quoted clocks · **C** computed from M values · **NIC** not in clone. No number below rests on an
invented timestamp; every derived value names its two inputs.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_261212172205fd7e2b` (fill17 study
  `git17-wave206-landing-1212`, squash `5abdd49`): its note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try vs FIX rounds, then >= 5 dated sources and
  a ranked fleet lesson. The wave this brief names (done stamps 19:28:43Z-19:29:07Z, six seats) is
  one drain, so the slice must be placed inside the whole pass: enumerate every commit of the
  drain and give both denominators. Deliverable: evidence table with row ids, timestamps and the
  LANDED sha; one new file only; CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; READY with
  branch/sha and the CHECK output.
- **BEST**: Every identity leg is measurable in git (one commit names the row, is an ancestor of
  HEAD, adds one file whose blob is byte-identical at the landed commit and at HEAD, absent at its
  parent), every timing leg is bracketable without invention, and the drain replay gives the
  squash clocks for all fifteen rows of the second pass, so apply order, spans and per-row flip
  lags can be recomputed rather than relayed. The hub instants (claim/SEEN/READY/FIX) stay
  board-only, so READY->LANDED stays a labelled bracket; the 208 s squash->flip leg must never be
  relabelled as that wait. Two new measurements this cut: whether a sibling's branch-level READY
  point values survive into this clone, and whether each landed payload's own recorded CHECK
  number re-reads on its landed bytes.
- **DATA**: Brief clocks (B): audited row done 2026-12-12T19:28:58Z; the six rows this brief
  allocates stamp 19:28:43Z-19:29:07Z; probe restated only as "19:24Z-class ... OPEN=0 each", with
  no second, so the census leg cannot be split and is not used; scoped landed >= 948 (cycle216).
  Git clocks (M, this run): squash `5abdd49` at 2026-12-12T19:25:30Z (committer
  `2026-12-12T14:25:30-05:00`), parent `01e6b5f`, child `b36cf91`, author == committer = the
  landing bot, 1 file +322/-0; blob `53f4d238cba5f1514493d0a55a18daced63a2f0f` identical at the
  squash and at HEAD `6f0e39b` (committed 2026-12-12T20:40:25Z); the second pass is 15 first-parent
  commits 2026-12-12T19:25:07Z-19:25:39Z behind HEAD; the six squashes this brief allocates are
  positions 8-13 of those 15 and are followed by `5a2354c` (19:25:37Z) and `3a45066` (19:25:39Z),
  so the brief's window is not the wave's tail. Code (M): `notes_of` keeps `by`+`note` and drops the
  event `at` (`burst/supervisor.py:102-106`); the board DB is gitignored and absent.
- **PLAN**: (1) stand-down check for this slug; (2) pin filing from the row-id digits, done from
  the brief; (3) verify ancestry, blob identity landed-vs-HEAD, absence at the parent,
  single-commit path log, and every branch ref for the row; (4) replay the whole second pass and
  join its squash clocks to the brief's flip stamps, with both denominators (15 and 6); (5) compute
  every leg with stdlib `datetime` and bracket READY->LANDED; (6) first-try by `git log --all
  --grep` and by the path log; (7) test whether the wave206 winner was carried into this brief;
  (8) re-read each of the six landed payloads' own CHECK claims against its landed bytes; (9) rank
  the fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); the six-row slice
  placed inside the fifteen-row pass with both denominators stated, never "6 of the wave" alone;
  READY->LANDED an explicit bracket with both bounds named, never a point value; first-try verdict
  with its search stated and scoped; the branch-object check executed against the shared object
  store with a reachable control named; each payload's recorded CHECK number recomputed and every
  mismatch named; >= 5 dated sources; ranked conclusion; CHECK grep measured on the final bytes;
  one file only in git status (the pre-existing harness-owned `opencode.json` edit is not mine,
  untouched and unstaged).

`tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this checkout (`tools/`
holds `study_freshness_check.py` only, measured 2026-12-12), so per house precedent on this seat
(`studies/git17-wave206-landing-1212.md:12`, 2026-12-12) the STUDY note lives in this, the row's
only file, before the edit it governs — the door is not claimed to pass.
## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git17-wave216b-landing-1212.md` -> absent before this row's first edit;
`git log --all -- studies/git17-wave216b-landing-1212.md` -> 0 commits; `ls studies/ | grep -c
'git17-wave216b'` -> 0; `git log --all --oneline --grep='t_261212172205fd7e2b'` -> 1 commit (the
squash below), none of them naming this slug. No other row has landed this file, so this row
writes it rather than standing down.

## Question

The burst_lander ran two squash passes on 2026-12-12: a 10-commit pass at 19:10:08Z-19:10:38Z and a
15-commit pass at 19:25:07Z-19:25:39Z (both M, this run). This row's fill6 brief names the second
pass's six late-flipped seats as its "landing wave" (done stamps 19:28:43Z-19:29:07Z, B) and
allocates one study to each. The common audit for this seat: reconstruct row
`t_261212172205fd7e2b`'s chain from filing to LANDED, measure READY->LANDED as far as evidence
reaches, say whether it landed first-try, and place the six-row slice inside the fifteen-row pass
it came from. Recursion: the audited row is itself the study that audited this seat's wave206
landing (`studies/git17-wave206-landing-1212.md`, 2026-12-12), which audited the wave186 landing,
which audited wave174, which audited the wave29 row — five rows, four links, no code shipped on any
of them.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed; row-id digits `261212172205` parsed YYMMDDHHMMSS (house encoding) | `t_261212172205fd7e2b` | 2026-12-12T17:22:05Z | D | filing instant; left bracket for claim, READY, queue |
| E2 | Landed squash `5abdd493005c4d8846993a8a2a362d59b2d6438d`: subject `SL-GOAL study git17-wave206-landing-1212 [fill17] (burst agent git17, row t_261212172205fd7e2b)`, committer `2026-12-12T14:25:30-05:00`, single parent `01e6b5f`, child `b36cf91`, author == committer = the landing bot, 1 file +322/-0 (`studies/git17-wave206-landing-1212.md`) | audited row | 2026-12-12T19:25:30Z | M (`git show -s --stat`, this run) | commit instant; squash shape keeps seat + row id in the subject |
| E3 | Blob identity: `git rev-parse 5abdd49:studies/git17-wave206-landing-1212.md` == HEAD's blob == `53f4d238cba5f1514493d0a55a18daced63a2f0f` (322 lines); path absent at parent `01e6b5f`; `git log --all -- <path>` = 1 commit; `git log --all --diff-filter=D -- <path>` = 0 | main chain | measured 2026-12-12 | M (this run) | landed-vs-HEAD equivalence holds; nothing removed it |
| E4 | Ancestry: `git merge-base --is-ancestor 5abdd49 HEAD` exits 0 | main chain | measured 2026-12-12 | M (this run) | the landed sha is on main, an ancestor of HEAD `6f0e39b` |
| E5 | Git-visible attempt count: `git log --all --oneline --grep=t_261212172205fd7e2b` = 1 commit (E2); `git log --all --oneline -- <payload path>` = 1 commit; no FIX-shaped or rebase-shaped subject for this row id | all refs | measured 2026-12-12 | M (this run) | first-try at the git-visible level: no re-land, no second landed commit |
| E6 | Branch refs for the audited row: `git for-each-ref` matching `261212172205fd7e2b` = 0 (149 burst refs exist); no object other than the squash ever touched the payload path | all refs | measured 2026-12-12 | M (this run) | the READY sha and the builder's original tip are NIC; landed-vs-original-tip is not claimed |
| E7 | A sibling's branch evidence, re-tested here: `git cat-file -t 78726b0` / `24076de` / `0f845f6` (the commits `studies/git31-wave216-landing-1212.md` cites as its audited row's READY and FIX commits) -> **Not a valid object name** in the shared object store `/home/runner/work/fleet/fleet/.git`; the cited three-way base `030eacfa` **is** present and is an ancestor of HEAD; that row's worktree metadata is pruned (`$GIT/worktrees/t_26121219301834d635` absent) | `t_261212172213833f54` | measured 2026-12-12 | M (this run) | branch-level READY point values are not re-verifiable one wave later; the object store keeps the reachable control and has lost the branch tips |
| E8 | Claim / SEEN / READY / FIX instants: absent — the board DB is gitignored and absent, and `notes_of` keeps `by`+`note` while dropping each event's `at` epoch (`burst/supervisor.py:102-106`, re-read at HEAD this run) | `t_261212172205fd7e2b` | code read 2026-12-12 | M/C | hub legs cannot be point values here; bracket only (below) |
| E9 | LANDED note | `t_261212172205fd7e2b` | 2026-12-12T19:28:58Z | B (fill6 brief, git17 allocation line) | commit -> done = 208 s (D, E2/E9); 11th of 15 squashes, 4th of the 6 allocated flips |
| E10 | Second-pass squash window: 15 first-parent commits 2026-12-12T19:25:07Z-19:25:39Z behind HEAD `6f0e39b`, one file each, 15 studies + 0 code/rule; the first pass was 10 commits 19:10:08Z-19:10:38Z | drain, 25 rows | 2026-12-12 | M (`git rev-list` + `git log` stamps, this run) | 32 s apply span for pass 2; apply order is the sequencing clock |
| E11 | Second-pass flip window (all 15): hub done stamps 2026-12-12T19:28:05Z (git24, first) .. 19:29:20Z (git49, last) — nine rows from the fill19 briefs, six from this brief | 15 rows | 2026-12-12 | B (fill6 + fill19 briefs) | 75 s flip span; the brief's own window (E12) is a slice of it, not its tail |
| E12 | The brief's named wave window | 6 rows | 2026-12-12T19:28:43Z-19:29:07Z | B (fill6 brief) | 24 s span over six rows; ends 13 s before the pass ends, because `5a2354c`/`3a45066` flip after it |
| E13 | Allocation cross-check: the six seat -> row-id pairs in this brief match six subject commits exactly, squashes 2026-12-12T19:25:24Z-19:25:35Z; the nine other pass-2 rows are outside this brief's allocation | 6 rows | 2026-12-12 | M (commits) + B (brief) | no transcription drift; denominator is 15 commits = 6 allocated + 9 other |
| E14 | Refill leg: LANDED 2026-12-12T19:28:58Z (E9) -> this row filed 2026-12-12T19:33:01Z (D, decode of `t_2612121933013cfb9f`) = 243 s | git17 seat / this row | 2026-12-12T19:28:58Z / 19:33:01Z | B + D | the census (probe) second is not stated by the brief, so the split probe/filed is n/p and only the total is used |
| E15 | HEAD at replay: `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committed 2026-12-12T20:40:25Z; replay freeze 2026-12-12T21:24:50Z (`date -u`, this run); the working tree carries one pre-existing harness `opencode.json` edit, not this row's | this checkout | 2026-12-12T21:24:50Z | M (this run) | every M cell above is read at this HEAD, before this file existed |
| E16 | The six payloads' landed bytes vs their own recorded CHECK counts, all recomputed this run: git15 grep **51** recorded 51 (match); git16 recorded **"see below"** with no number anywhere in the file; git17 (this seat) recorded **78**, landed bytes read **79**; git18 recorded **33**, reads **33** (match); git19 recorded **"PENDING"**; git20 recorded **60**, landed bytes read **61** | 6 landings | measured 2026-12-12 | M/C (grep on the landed blobs) | 4 of the 6 payloads of this wave landed without a CHECK number that re-reads on their own landed bytes |
| E17 | The six payloads' blob identity: `git rev-parse <squash>:<path>` == `git rev-parse HEAD:<path>` for all six (git15 `e3e8f9f`, git16 `d90e916`, git17 `5abdd49`, git18 `b36cf91`, git19 `889e9b1`, git20 `01e6b5f`) | 6 landings | measured 2026-12-12 | M (this run) | no payload changed after its CHECK block was written, so E16 is drift inside one row's lifetime, not a lander edit |
| E18 | Freshness re-run on all six payloads, `--today 2026-12-12`: git15 `dated=11 oldest=2026-12-09`; git16 `dated=11 oldest=2026-12-10`; git17 `dated=12 oldest=2026-12-09`; git18 `dated=11 oldest=2026-12-09`; git19 `dated=12 oldest=2026-12-08`; git20 `dated=19 oldest=2026-12-06`; every one exit 0, no STALE | 6 landings | measured 2026-12-12 | M (this run) | the freshness discipline holds on all six; the CHECK-count discipline does not (E16) |
| E19 | Brief carry test (the wave206 winner's four fields): this brief carries the six **row ids** and the six **done_at** stamps; it carries **no** READY `at`/sha per seat and **no** git apply window (no squash sha, no commit-clock span) — 2 of 4 fields | this brief | 2026-12-12 | M (brief text) | the wave206 ranked #1 is still not carried; the archaeology it was meant to remove was paid again this row |
| E20 | Brief text restated, not re-derived: "Scoped landed >=948 (cycle216)", "leader recount 19:24Z-class probe during filing: OPEN=0 each", "BURST rows: mirror-404 claimed-stuck", "HELP7-released rows: git13 claimed-no-SEEN, others landed" | hub counters | 2026-12-12 | B (fill6 brief) | counters and other-open-rows are evidence only; the probe's "19:24Z-class" phrasing has no second, so no census rate is computed from it |

## Allocation cross-check (the six seat -> row-id pairs this brief allocates, each joined to its squash)

The brief allocates six seats; each pair below is this brief's own allocation line joined to the one
commit that carries that row id (tier M for sha and squash clock, this run; tier B for the stamped
done). No pair is transcribed from a sibling's table.

| Seat | Row id (brief) | Squash (M) | Squash UTC | Done (B) | Lag s | Age s | Filed (D) |
|---|---|---|---|---|---:|---:|---|
| git16 | `t_26121217034661d562` | `d90e916` | 19:25:24Z | 19:28:43Z | 199 | 8697 | 17:03:46Z |
| git15 | `t_261212170344b2bd53` | `e3e8f9f` | 19:25:26Z | 19:28:48Z | 202 | 8704 | 17:03:44Z |
| git20 | `t_26121217034934ff8b` | `01e6b5f` | 19:25:28Z | 19:28:54Z | 206 | 8705 | 17:03:49Z |
| git17 | `t_261212172205fd7e2b` | `5abdd49` | 19:25:30Z | 19:28:58Z | 208 | 7613 | 17:22:05Z |
| git18 | `t_2612121722071f9350` | `b36cf91` | 19:25:33Z | 19:29:02Z | 209 | 7615 | 17:22:07Z |
| git19 | `t_2612121703477c67a5` | `889e9b1` | 19:25:35Z | 19:29:07Z | 212 | 8720 | 17:03:47Z |

Six pairs, six commits, no transcription drift: every row id in this brief's allocation resolves to
exactly one commit in the pass, and the pass's other nine commits name row ids this brief does not
allocate (git24 `8794594`, git39 `830315a`, git38 `46256f9`, git31 `93a599c`, git48 `3542865`,
git23 `b4aa260`, git45 `b440e44`, git44 `5a2354c`, git49 `3a45066`). The audited row is 4th of these
six flips and 11th of the pass's fifteen squashes.

## Wave position — 15 squashes in a 32-second pass, 15 flips in a 75-second window, the brief's six a slice in the middle

All squash stamps tier M (committer UTC, executed this run); all flip stamps tier B (fill6 +
fill19 briefs); lags, spans and ages tier D (executed arithmetic, stdlib `datetime`, 2026-12-12).
Positions marked n/15 (whole pass) and n/6 (this brief's slice). The last column is the row's age:
filed (row-id decode) -> LANDED note.

| Pos /15 | Pos /6 | Fill | Seat | Squash (M, UTC) | LANDED (B, UTC) | Lag s | Age s | Filed (D) |
|---:|---:|---|---|---|---|---:|---:|---|
| 1 | — | fill17 | git24 | `8794594` 19:25:07Z | 19:28:05Z | 178 | 7555 (2h05m55s) | 17:22:10Z |
| 2 | — | fill17 | git39 | `830315a` 19:25:09Z | 19:28:12Z | 183 | 7550 (2h05m50s) | 17:22:22Z |
| 3 | — | fill17 | git38 | `46256f9` 19:25:11Z | 19:28:18Z | 187 | 7558 (2h05m58s) | 17:22:20Z |
| 4 | — | fill17 | git31 | `93a599c` 19:25:15Z | 19:28:23Z | 188 | 7570 (2h06m10s) | 17:22:13Z |
| 5 | — | fill10 | git48 | `3542865` 19:25:17Z | 19:28:28Z | 191 | 8846 (2h27m26s) | 17:01:02Z |
| 6 | — | fill17 | git23 | `b4aa260` 19:25:20Z | 19:28:34Z | 194 | 7586 (2h06m26s) | 17:22:08Z |
| 7 | — | fill10 | git45 | `b440e44` 19:25:22Z | 19:28:38Z | 196 | 8859 (2h27m39s) | 17:00:59Z |
| 8 | 1 | fill5 | git16 | `d90e916` 19:25:24Z | 19:28:43Z | 199 | 8697 (2h24m57s) | 17:03:46Z |
| 9 | 2 | fill5 | git15 | `e3e8f9f` 19:25:26Z | 19:28:48Z | 202 | 8704 (2h25m04s) | 17:03:44Z |
| 10 | 3 | fill5 | git20 | `01e6b5f` 19:25:28Z | 19:28:54Z | 206 | 8705 (2h25m05s) | 17:03:49Z |
| **11** | **4** | **fill17** | **git17 (audited)** | **`5abdd49` 19:25:30Z** | **19:28:58Z** | **208** | **7613 (2h06m53s)** | **17:22:05Z** |
| 12 | 5 | fill17 | git18 | `b36cf91` 19:25:33Z | 19:29:02Z | 209 | 7615 (2h06m55s) | 17:22:07Z |
| 13 | 6 | fill5 | git19 | `889e9b1` 19:25:35Z | 19:29:07Z | 212 | 8720 (2h25m20s) | 17:03:47Z |
| 14 | — | fill17 | git44 | `5a2354c` 19:25:37Z | 19:29:13Z | 216 | 7608 (2h06m48s) | 17:22:25Z |
| 15 | — | fill10 | git49 | `3a45066` 19:25:39Z | 19:29:20Z | 221 | 8896 (2h28m16s) | 17:01:04Z |

Executed this run — whole pass: squash span **32 s**, flip span **75 s**, lag min **178**, max
**221**, median **199**, mean **199.33 s**, spread **43 s** = |32 − 75|; squash cadence **2.29
s/row** against flip cadence **5.36 s/row**, a **2.34x** divergence, so the lag rises strictly
monotonically across all fifteen rows. This brief's six: squash span **11 s**, flip span **24 s**,
lag min **199**, max **212**, median **207**, mean **206 s**, spread **13 s** = |11 − 24|; cadence
2.20 s/row against 4.80 s/row, a **2.18x** divergence. The audited row is 11/15 of the pass
and 4/6 of the slice, with neighbours git20 (206 s) and git18 (209 s).

## Stage durations (audited row; stdlib `datetime` from E1/E2/E9/E14)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T17:22:05Z -> unknown, inside [filed, squash] | bracket inside 7405 s | D (E1/E8) |
| claim -> READY | unknown -> unknown, inside [filed, squash] | bracket, shares the 7405 s above | D (E1/E8) |
| READY -> squash | unknown (>= filed, <= squash, gate order `superleader/land_gate.py:108-159`) | inside [0, 7405] s | D (E1/E2/E8) |
| **READY -> LANDED W** | unknown (>= filed, <= squash) -> 19:28:58Z | **bracket 208-7613 s** (208 s iff READY sat at squash time; 7613 s iff READY at filing) | D (E1/E2/E9/E8) |
| filed -> squash (queue) | 2026-12-12T17:22:05Z -> 19:25:30Z | **7405 s = 2h03m25s** | D (E1/E2) |
| squash -> LANDED (flush) | 2026-12-12T19:25:30Z -> 19:28:58Z | **208 s = 3m28s** | D (E2/E9) |
| filed -> LANDED (service) | 2026-12-12T17:22:05Z -> 19:28:58Z | **7613 s = 2h06m53s** | D (E1/E9) |
| LANDED -> this row filed | 2026-12-12T19:28:58Z -> 19:33:01Z | **243 s = 4m03s** | D (E9/E14) |

Note chain as far as this checkout proves it: filed 2026-12-12T17:22:05Z (E1, decoded) ->
[claim / SEEN / READY / FIX instants not in checkout, E8; all inside the 7405 s filed->squash
bracket] -> lander squash applied 2026-12-12T19:25:30Z as `5abdd49` (E2) -> done / LANDED
2026-12-12T19:28:58Z (E9). Squash -> LANDED is 208 s = **2.73%** of the row's service life, so
**97.27%** of this row's life is pre-squash queue — the same shape as this seat's wave186 (2.75%)
and wave206 (1.735%) audits, one wave closer to the drain.

## Findings

**F1 — 97.27% of this row's life is pre-squash queue; the lander's own leg is short and inside the
pass band.** Filed -> squash is 7405 s of the 7613 s service life; squash -> LANDED is 208 s (D).
Across all fifteen pass-2 rows the same leg runs 178-221 s (median 199 s, mean 199.33 s), so this
row sits 9 s above the pass median and 1 s above its slice median of 207 s. The queue, not seat
pace and not lander speed, dominates — and it is a property of the filing cohort (F7), not of this
row.

**F2 — The lag-spread identity holds exactly, a fifth measured wave, now with the opposite sign.**
With order preserved, lag spread = |apply span − flip span|. Pass 2: |32 − 75| = 43 s and the
measured spread is 221 − 178 = **43 s**. This brief's six: |11 − 24| = 13 s and the measured spread
is 212 − 199 = **13 s**. The sign flipped against wave206 (apply span 110 s > flip span 50 s, so the
lag fell monotonically 244 -> 184 s): here the flip cadence is 2.34x slower than the squash cadence
(5.36 s/flip against 2.29 s/squash), so the lag rises monotonically 178 -> 221 s. The identity has
now held on five measured cuts on this seat (wave37 348/129 s, wave174 43/40 s, wave186 91/57 s,
wave206 110/50 s, this pass 32/75 s), so a wave where it breaks is an ordering inversion and is the
signal worth alerting on — not per-row lander speed.

**F3 — The brief's "landing wave" is a slice in the middle of the pass, not the wave, and one
earlier wave statistic was partial.** The brief names 19:28:43Z-19:29:07Z, but `5a2354c`
(19:25:37Z -> 19:29:13Z, 216 s) and `3a45066` (19:25:39Z -> 19:29:20Z, 221 s) flip *after* it, so
the pass's flip window is 19:28:05Z-19:29:20Z and the brief's six are positions 8-13 of 15. Two
consequences measured this run: the fill19 briefs reported pass 2 with six rows "n/p" (not yet
flipped), and `studies/git31-wave216-landing-1212.md` scored its nine *paired* seats as lag
"median 191, mean 194.9"; with all fifteen paired the band is **median 199, mean 199.33** — a
relayed statistic that moves when the wave completes. Any wave number quoted from one brief before
the pass finishes is a partial-cohort number and must say so.

**F4 — Branch-level READY point values do not survive a wave; the branch route has measurably
failed for the auditor.** `studies/git31-wave216-landing-1212.md` reports its audited row's READY
commit `24076de` (19:09:22Z) and FIX commit `78726b0` (19:09:50Z) as live objects in "the row's own
branch", and prints READY->LANDED as the point value 1141 s. In this clone, at freeze
2026-12-12T21:24:50Z, `git cat-file -t` on all three of those shas returns **Not a valid object
name**, that row's worktree metadata is pruned, and **0 of the 15** pass-2 rows has any branch ref
(`git for-each-ref` finds none of their row ids among 149 burst refs). The reachable control
`030eacfa` (git12's wave208 squash, 18:11:18Z) *is* present, so this is not a broken clone: the
branch tips are gone, the reachable squash is not. Two readings are stated rather than chosen
between: the objects were pruned after their rows landed (then git31's numbers were true when read
and are still not verifiable now), or they were never pushed (then they were never re-verifiable at
all). Either way the conclusion for the fleet is the same: **a point value read off a builder
branch one wave earlier cannot be reproduced one wave later**, so this row's READY leg ships as the
bracket [208, 7613] s, and the only carriers that can outlive the branch are the LANDED note and
the hub's own event log.

**F5 — First-try at the evidence-available level; board-only FIX rounds are not claimed absent.**
Exactly one commit ever introduced the payload and exactly one commit names the row id at measure
time (E5); no second landing, no FIX-shaped or rebase-shaped subject in the clone. "First-try" is
scoped to git-visible history — a hub FIX that left no commit would be invisible here. Kit K05 has
no evidenced FIX to answer for this row.

**F6 — The landed content survived, and no payload changed after its CHECK block was written.** The
blob is byte-identical at the squash and at HEAD, absent at the parent, with no deletion commit
(E3); all six payloads of this wave are likewise identical at squash and HEAD (E17). So the
wave175 git8 removal failure mode is still not repeating, and every CHECK-count difference in F8 is
drift *inside one row's lifetime*, not a lander or Feed edit — the payload grew after its own CHECK
section was written.

**F7 — Ages cluster by filing minute, not by seat or by fill.** The pass's ages form three clean
cohort bands: the 17:00-17:01 cohort (git45 8859, git49 8896, git48 8846 s), the 17:03 cohort
(git19 8720, git16 8697, git15 8704, git20 8705 s) and the 17:22 cohort (git39 7550 .. git18
7615 s). This row's 7613 s is **1107 s** below the 17:03 band and **1247 s** below the 17:01 band
from filing time alone, inside one 32-second apply window. A pooled "wave age" median would charge
this row's cohort boundary to seat pace. This is `studies/git18-wave206-landing-1212.md`'s ranked
lesson 5 re-confirmed on a third cohort.

**F8 — 4 of the 6 payloads of this very wave landed without a CHECK number that re-reads on their
own landed bytes.** Recomputed this run on the landed blobs (E16/E17): git16 records "see below"
for all five checks with **no number anywhere in its file**; git19 records **PENDING** for the brief
CHECK and the freshness run, even though its own prose states the red-first-then-green discipline
("Brief CHECK red first, same run ... The green count is measured after the write and quoted in the
Check section") and then never quotes it; git17 — this seat — records **78** where its landed bytes
read **79**; git20 records **60** where its landed bytes read **61**. git15 (51) and git18 (33)
re-verify exactly. The mechanism is structural, not carelessness: the CHECK section is written
before the READY and hand-off sections, and those sections carry dated lines, so the recorded number
describes an earlier revision of the same file. This is the class-4/12 fault the kit exists to
stop — "done" with no output — and `studies/git18-wave206-landing-1212.md`'s ranked lesson 1 ("make
the land gate reject a CHECK block that carries no literal output") has now missed the wave
immediately after it was written, 4 for 6. Per S02 this row re-forms it rather than repeating it:
the gate must refuse both a *missing* number and a *stale* number, which means the reading has to
be taken on the landed bytes or refused at flip time, not trusted from the payload.

**F9 — The wave206 winner is still not carried into the brief, so the archaeology was paid again.**
This brief carries 2 of the 4 fields that `studies/git17-wave206-landing-1212.md`'s ranked #1 asked
for: per-seat row id and done_at yes; per-seat READY `at`/sha no; the wave's git apply window
(first/last squash sha + UTC) no (E19). The consequence is priced in this file: the squash window
(19:25:07Z-19:25:39Z, 15 commits), the parent chain and the six squashes' identity all had to be
re-derived from git by this row, exactly the work the winner was meant to remove. Prose in a landed
study has no force on the next brief; a generated field or a gate has.

**F10 — The audit chain is five rows deep and still ships no code.** This row audits
`t_261212172205fd7e2b` (payload wave206, `5abdd49`) -> wave206 audits `t_261212134753e60e5b`
(payload wave186, `42a2d59`) -> wave186 audits `t_261212113758523fe6` (payload wave174) -> wave174
audits `t_261212103356cbd682` (done 11:27:34Z). Each link is evidence work; none shipped a line of
code. The fleet's highest-value fixes named in these studies (F4's LANDED-note carrier, F8's CHECK
gate, F9's brief field) are all one-line or one-function changes in code this repo already has, and
all are still open after four links.

## Ranked fleet lessons (first = do first)

Criteria, stated before scoring: (1) prevented wrong claim or recovered seconds on the next similar
wave, weight 0.30; (2) measurability of the claim, 0.25; (3) no added landing latency, 0.15; (4)
false-block safety, 0.15; (5) cost, 0.10; (6) coverage of the measured gaps (E16/E17, E19, F3, F4,
F8, F9, F7), 0.05. A lesson this evidence cannot support scores last. Every prior winner is
re-checked for adoption; a rule that missed its next wave is re-formed rather than repeated (S02).

| Rank | Lesson | Rec. | Meas. | Lat. | Safe | Cost | Cov. | Weighted |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Make the landing gate refuse a CHECK block that carries no literal output, and refuse a number that does not re-read on the landed bytes.** Two gates, one mechanism, both in code this repo already has: in `superleader/land_gate.py` `decide()`, when a row's note or its FILES payload names a check command, require a line carrying that command and a literal number/exit (red-first test with this wave's four real shapes — "see below", "PENDING", the recorded 78 against bytes that read 79, the recorded 60 against 61); then have the lander re-run the brief CHECK on the squash's blob and refuse when the payload's own number is absent or mismatched. Evidence: F8 — 4 of 6 payloads in the wave just audited, including this seat's own. This is `studies/git18-wave206-landing-1212.md`'s #1 re-formed as "gate on the landed bytes", because the prose version missed the very next wave | 5 | 5 | 5 | 5 | 4 | 5 | **4.95** |
| 2 | **Write `ready_at` + `ready_sha` into the LANDED note at flip time (lander change, no new tool).** The lander holds the row and its note events when it flips; appending the READY event's `at` and the pushed builder sha turns every future W from a bracket into a point value and is the only carrier that survives, now measured: the branch tips a sibling study pointed at are absent from the object store one wave later (F4). This is the wave206 #2 ask re-formed as "lander note, not branch", because the branch route is measurably not durable | 5 | 5 | 5 | 5 | 4 | 4 | **4.85** |
| 3 | **Carry the drain's git apply window into the brief allocation: first and last squash sha + UTC for the pass, plus READY `at`/sha per seat when the hub has one; a test goes red when an allocated line lacks the window while a commit window exists.** This brief still carries 2 of the 4 fields (E19/F9), and its "wave" is a 6-row slice whose window ends 13 s before the pass ends (F3), so the next audit re-derives all of it from git again | 4 | 5 | 5 | 4 | 4 | 5 | **4.40** |
| 4 | **Label a wave statistic with its cohort pairing, and re-derive it when the pass completes.** The same fifteen rows score median 191 on nine paired seats and 199 on fifteen (F3). Action: any wave number quotes how many rows were paired at quoting time, and a brief that slices a pass states the pass window too | 4 | 5 | 5 | 5 | 5 | 3 | **4.35** |
| 5 | **Age a row against its filing cohort, never the pooled wave median.** Three clean cohort bands in one 32-second apply window, 8846-8896 s / 8697-8720 s / 7550-7615 s, a 1247 s spread from filing time alone (F7). Action: report age per filing minute; zero new tool | 4 | 4 | 5 | 5 | 5 | 3 | **4.20** |
| 6 | **Meter the refill leg from the LANDED event with the probe second named.** LANDED -> replacement filed is 243 s here, the second-shortest in this seat's series (226 / 274 / 461 / 624 s on the earlier cuts), but this brief restates the probe only as "19:24Z-class" with no second, so the census leg cannot be split from the filed leg (E14/E20). Action: name the probe second on the brief, or compute the leg from the LANDED event only | 3 | 4 | 4 | 5 | 5 | 2 | **3.75** |
| 7 | **Report study-class and code/rule-class landings as two classes, parsed from the subject prefix.** Pass 2 is 15 studies and 0 code/rule rows, while pass 1 carried rule rows, so the split that wave206 ranked #3 now has nothing to separate in the pass this row audits; keep it as a meter for the passes that mix, not as this pass's lesson | 2 | 4 | 5 | 5 | 5 | 2 | **3.55** |
| 8 | **Never invent the LANDED, READY or probe second.** The only evidence class that has failed on prior waves on this seat: assuming a second a brief did not state (F4, E20). It is the practice every lesson above replaces | 1 | 2 | 2 | 2 | 5 | 1 | **1.70** |

**Winner: lesson 1 first — the landing gate refuses a CHECK block with no literal output, and
refuses a number that does not re-read on the landed bytes.** First executable step: add to
`superleader/land_gate.py` a check that, for every check command named on a row, requires a line
carrying the command and a literal number/exit; write the red test first against the four real
shapes measured in F8 (see-below, PENDING, stale 78, stale 60), then green; then have the lander
re-run the brief CHECK on the squash blob so a stale number is also refused. Baseline this wave
(4 of 6 payloads without a reproducible CHECK number, measured 2026-12-12) and compare the next
wave's payloads against it. Lesson 2 is the fallback that needs no seat discipline at all, and it
is now the only durable carrier for the READY leg. Lessons 3-6 keep the numbers honest and the
cohorts separated.

## Risks

- Hub instants (the six `done_at` stamps, the probe, scoped landed, other-open-rows) are
  brief-relayed board facts, not in this clone; if the hub clock moves, the 208 s flush and the 243
  s refill move together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (E1); every age, cohort and queue leg inherits that
  proxy, and the ages in the wave table are D-tier for the filed end and B-tier for the LANDED end.
- Claim/SEEN/READY-at are NIC; READY->LANDED is the bound [208, 7613] s and any point value would be
  invented. The audited row's READY sha is not in the clone and is not claimed (E6).
- F4's two readings (objects pruned after landing vs never pushed) are both stated; neither is
  chosen. What is measured either way is that the objects and the refs are absent from the shared
  object store at freeze while the reachable control `030eacfa` is present, and that no pass-2 row
  has a branch ref in this clone. No sibling's honesty is impugned by either reading.
- The wave216b slice statistics (n=6) are a subset of pass 2 (n=15); both denominators are printed
  wherever a band, median or mean is quoted, and the two are never pooled.
- E16 compares each payload's recorded number with a fresh reading of its landed bytes; the blobs
  are byte-identical at squash and HEAD (E17), so a difference is drift inside the row's lifetime or
  a mis-recorded reading, never a post-landing edit.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present at
  freeze) is not this row's work and is excluded from the commit.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill6 brief (`t_2612121933013cfb9f`): git17 allocation `t_261212172205fd7e2b` done 19:28:58Z; the six done stamps 19:28:43Z-19:29:07Z; probe restated without a second; scoped landed >= 948 (cycle216); BURST mirror-404 claimed-stuck; HELP7-released git13 claimed-no-SEEN; "each takes ONE study (15-60 min)" | 2026-12-12 | data (0d) | E9, E12-E14, E20; other-open-rows |
| S2 | Squash `5abdd493005c4d8846993a8a2a362d59b2d6438d` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `01e6b5f`, child `b36cf91`, 1 file +322, blob `53f4d238` == HEAD | 2026-12-12T19:25:30Z | tool/git (0d) | E2-E6; F1, F5, F6 |
| S3 | Drain replay (`git log --first-parent`, this clone): pass 2 = 15 commits 19:25:07Z-19:25:39Z, one file each, 15 studies + 0 code/rule; pass 1 = 10 commits 19:10:08Z-19:10:38Z | 2026-12-12 | tool/git (0d) | wave table; F2, F3, F7 |
| S4 | Branch-object test (this clone): `cat-file -t` on `78726b0`/`24076de`/`0f845f6` absent, `030eacfa` present and an ancestor of HEAD; 149 burst refs, 0 for any pass-2 row id; git31's worktree metadata pruned | 2026-12-12 | tool/git (0d) | E7; F4; ranked lesson 2 |
| S5 | Landed payload `studies/git17-wave206-landing-1212.md` (this row's own audited study): its F4 READY bracket, its F8 "the brief generator must carry the prior winner", its ranked #1 line 121, its recorded CHECK claims (grep 78, dated 12) | 2026-12-12 | tool (0d) | E16, E19; F4, F8, F9, F10 |
| S6 | The five sibling payloads of this wave: `studies/git15/git16-wave204b-landing-1212.md`, `studies/git18-wave206-landing-1212.md`, `studies/git19/git20-wave204b-landing-1212.md` — their CHECK claims ("see below", 33, "PENDING", 60, 51) and their ranked #1 lines | 2026-12-12 | tool (0d) | E16, E18; F8; ranked lesson 1 |
| S7 | Cross-seat precedent, same pass: `studies/git31-wave216-landing-1212.md` (branch point values `24076de`/`78726b0`, READY->LANDED 1141 s as a point, pass 2 scored on 9 paired seats, probe 19:27:43Z) | 2026-12-12 | tool (0d) | E7, E11; F3, F4; ranked lesson 4 |
| S8 | Cross-seat precedent, same pass: `studies/git23-wave216-landing-1212.md` (pass 2 window 19:28:05Z-19:29:20Z with six rows n/p; the 19:27:43Z probe; the queue-leg method kept tip -> squash) | 2026-12-12 | tool (0d) | E11; F3; ranked lesson 4 |
| S9 | Code read: `notes_of` drops the note `at` (`burst/supervisor.py:102-106`); land-gate READY/SEEN/FIX rules and hold reasons (`superleader/land_gate.py:108-159`); `brief_lint`'s four parts and refusals (`superleader/brief_lint.py:152-254`); briefs are hub-side artifacts (`burst/supervisor.py:470`), so no in-repo brief generator exists | 2026-12-09 (last touch) | tool (0d) | E8; F4, F8, F9; ranked lessons 1-3 |
| S10 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F7 |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; E18; CHECK |
| S12 | Same-seat refill series, prior cuts: wave174 624 s, wave175 (git8) 274 s, wave186 226 s, wave206 461 s from LANDED to the replacement row's filing | 2026-12-12 | tool (0d) | E14; F6; ranked lesson 6 |
| S13 | Same-seat lag-band series, prior cuts: wave37 (348 vs 129 s), wave174 (43 vs 40 s), wave186 (91 vs 57 s), wave206 (110 vs 50 s), now pass 2 (32 vs 75 s) | 2026-12-12 | tool (0d) | F2 |
| S14 | Prior asks this evidence adopts: `studies/git18-wave206-landing-1212.md` ranked lesson 1 (the CHECK-block gate) and lesson 5 (age by filing cohort) | 2026-12-12 | tool (0d) | F7, F8; ranked lessons 1, 5 |

Dated tally: S1-S14 = 14 dated sources, all inside their 60-day tool/data or 2-year method class at
the 2026-12-12 reference. Proven math (not counted as a source): duration arithmetic, spans, ratios,
medians, means, percentages.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill6 brief, cited at its 2026-12-12T19:33:01Z-class filing and never re-measured:
BURST rows are mirror-404 claimed-stuck — if a claimed row shows the same, wait for BRIEF-MIRROR or
a leader slice rather than rebuilding the brief, which this row did not need to do (its brief was
readable at freeze, so no brief-404 leg is priced); HELP7-released rows have git13 claimed-no-SEEN
with the others landed — evidence only; scoped landed >= 948 (cycle216). None of these is this row's
work and none is re-counted here.

## FILES

`studies/git17-wave216b-landing-1212.md` (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave216b-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave216b-landing-1212.md
  --today 2026-12-12`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed; the readings below are taken on the bytes this commit lands)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave216b-landing-1212.md`
  -> `65`, exit 0 (>= 5 satisfied; 14 dated sources in the Sources table, S1-S14).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave216b-landing-1212.md
  --today 2026-12-12` -> `studies/git17-wave216b-landing-1212.md: dated=16
  oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 89.05s (0:01:29)`
  (exit 0; the last line quoted verbatim, re-run with this file present in the tree, and re-run
  independently once more in the same session with the identical last line).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) and
  `?? studies/git17-wave216b-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_2612121933013cfb9f`; sha `9bdfe6c` — the first commit that added this file
alone (1 file +398/-0; a later commit on this row names that sha here, so that one is not its tip,
per the `studies/git23-wave216-landing-1212.md:446-449` precedent). The brief CHECK, the freshness
run and the full-suite outputs above go on the row note with this READY, per Done-when 3. This file's
own recorded numbers are readings of these final bytes, taken after the last edit and before the
commit — the discipline F8's winner asks for, applied to this row.
