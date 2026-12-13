# git35 wave255 landing 1212: auditing my own fill4e row t_261213022413839ccb (the wave250 study) — filed 02:24:13Z (D), SEEN+READY 03:11:37Z (B, passes the filing-decode check its predecessor failed), landed commit `6d68496` 03:27:33Z (M), done 03:32:12Z (B); READY->LANDED 956 s as a point (filed->READY 2844 s + READY->landed 956 s + landed->done 279 s = filed->done 4079 s), position 2 of 3 allocated fill4e seats in both commit and flip order on a -48 s span difference, and the wave255 relay census is 21 of 22 relayed READY seconds passing decode with git32's still predating its filing by 1515 s

Study date: 2026-12-13
Seat: git35 · Audited row: t_261213022413839ccb (SL-GOAL fill4e study row, cycle250
replacement; its payload is `studies/git35-wave250-landing-1212.md`) · This (fill23)
row: t_261213034232478df8
Slug: `git35-wave255-landing-1212.md` · File: `studies/git35-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave250-landing-1212.md` (landed
commit `6d68496e24c3fdf3ebe31e2c97c958ee234b8b7b`, 1 file +306 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git35-wave255-landing-1212.md` -> ABSENT before this row's first write
(`ls` exit 2, "No such file or directory"); `git log --all --oneline --
studies/git35-wave255-landing-1212.md` -> 0 lines; `ls studies/*wave255*` -> no such
file. No row landed this slug first, so nothing is stood down and this file is written.
The pre-existing harness `opencode.json` modification in this worktree is left
unstaged and uncommitted (restored before commit; see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); the
  burst_lander swept READY rows with `done_at` 03:31:45Z-03:33:11Z (2026-12-13 UTC),
  zeroing the twenty-three allocated seats; leader probes 2026-12-13T03:36:21Z and
  2026-12-13T03:39:10Z each OPEN=0; scoped landed >=1167 (cycle255). This worktree
  branch is `burst/t_261213034232478df8` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`, committer 2026-12-13T03:29:21Z (tier M).
- Repo freeze (tier M): HEAD `d55de4e` (above); the audited landed commit `6d68496` is
  an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:49:52Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls-tree`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-149`).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git35-wave250-landing-1212.md:46-50`.

- ASKS: audit my own just-landed fill4e row t_261213022413839ccb (brief: done
  03:32:12Z, SEEN+READY 03:11:37Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place among the
  allocated wave255 seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers — in particular, test every relayed READY second against its row's filing.
- BEST: extend this seat's own audit chain (wave247 payload -> wave250 payload ->
  this file) and the tier/span method, instead of rebuilding them. What is new here:
  (a) the relayed READY second for this row *passes* the filing-decode check that
  wave250's allocation line failed by 1491 s, so READY->LANDED is a point (956 s),
  not a bracket; (b) a census of all 23 wave255 allocation lines: 22 relay a
  SEEN+READY second, 21 pass decode, 1 (git32) still predates its filing by 1515 s
  and is exactly its predecessor row's second; (c) the three allocated fill4e seats
  are interleaved in the landing train (not consecutive), with commit span 100 s,
  flip span 52 s, span difference -48 s, dwell 200 s.
- DATA: (a) brief clocks (B): audited row done 03:32:12Z, SEEN+READY 03:11:37Z
  (no sha relayed on the git35 line); sibling fill4e lines git33 (SEEN+READY
  03:11:22Z, done 03:31:59Z) and git27 (03:12:36Z, done 03:32:51Z); sweep window
  03:31:45Z-03:33:11Z; probes 03:36:21Z/03:39:10Z OPEN=0; scoped landed >=1167
  cycle255; (b) measured in this clone (M): landed commit `6d68496e24c3` (parent
  `9d92690d139e`, author == committer "B4L Fleet", both
  2026-12-12T22:27:33-05:00 = 2026-12-13T03:27:33Z, 1 file +306), blob
  `2074b640c80e` at `6d68496` == blob at HEAD for the wave250 file (ancestor exit
  0), sibling landed commits `96ff4f9` (git33, 03:26:59Z, blob-equal) and
  `121bf44` (git27, 03:28:39Z, blob-equal), exactly 1 `--all --grep` hit for the
  row; (c) code form: `burst/supervisor.py:102-106` `notes_of` drops `at`,
  SEEN-then-READY `hub.note` writers on green; `superleader/land_gate.py:110`
  `decide()`, `:134-137` FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) replay the audited commit and the
  two sibling allocated fill4e commits (resolve, ancestor, parent, diff, blob
  equality, single-commit negative for FIX); (3) decode filing for this row and
  test its relayed READY second against it; (4) census all 23 wave255 allocation
  lines against their filings; (5) evidence table tiered cell by cell; (6) cohort
  table with tail+dwell+flush and span difference; (7) sources; (8) ranked
  lessons; (9) CHECK, freshness, suite via the checker sub-agent; (10) commit only
  this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with the relay
  tested (own second passes, +2844 s after filing; census 21/22 pass, git32
  -1515 s), cohort table (3 allocated fill4e seats, span difference -48 s), legs
  as points (filed->READY 2844 s, READY->landed 956 s, landed->done 279 s), FIX
  verdict bounded, dated sources >=5 inside thresholds, ranked conclusion
  (first = do first), only this studies file added, CHECK/freshness/suite
  measured below.

## Question

My fill4e row t_261213022413839ccb (the wave250 study payload) flipped done at
03:32:12Z in the cycle255 sweep that zeroed twenty-three seats. The brief also
relays a fused SEEN+READY second of 03:11:37Z for it. What does its note chain
prove, what is READY->LANDED, was it first-try or FIX rounds, where did it sit
among the allocated seats, and what should the fleet do first?

Answer in its own terms: this time the relayed READY second *can* be this row's —
03:11:37Z is 2844 s after its decoded filing (02:24:13Z) and is not its
predecessor's fused second (01:27:22Z, wave247) — so READY->LANDED is a point,
956 s, and the legs split filed->READY 2844 s (69.7%) / READY->landed 956 s
(23.4%) / landed->done 279 s (6.8%) of the 4079 s filed->done. Position is 2 of
3 allocated fill4e seats in both commit and flip order; the 252-300 s lag band
is the -48 s span difference (flip span 52 s minus commit span 100 s) plus a
200 s dwell, not seat speed; and there is no FIX round in evidence — one landed
commit names the row. The wave255 census shows the wave250 validation lesson
half-landed as habit: 21 of 22 relayed seconds pass decode, git32's still
predates its filing by 1515 s.

## Evidence table — audited row t_261213022413839ccb

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:24:13Z (row-id digits `261213022413`) | D | the row existed from that instant; the validity test every relayed second must pass | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->READY |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git35 on this allocation line; the brief's 404-mirror wait-note names fill2/fill20b/fill15 seats generally, not a git35 second | B (absence) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays SEEN+READY 03:11:37Z — **accepted**: 2844 s after E1 (D), and not the predecessor row's fused second 01:27:22Z (`studies/git35-wave250-landing-1212.md:27-31`, `:120`); no READY sha relayed on the git35 line (contrast git10/git32 lines, which relay one); the payload's READY stanza defers the sha to the row note (wave250 payload, READY section) | B (at) + D + M (code form) | SEEN then READY are machine-written in that order on green (the `hub.note` pair in `burst/supervisor.py`), so a fused second is that code's normal shape; this row's own second passes the decode test its predecessor line failed | the READY sha; the SEEN pytest tail text (hub note seconds/text are not in this clone) |
| E5 | Builder commits | the wave250 payload's READY stanza defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_261213022413839ccb` resolves here | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `6d68496e24c3fdf3ebe31e2c97c958ee234b8b7b`, parent `9d92690d139e` (git45 wave252 [fill15], non-fill4e), author == committer "B4L Fleet", both 2026-12-12T22:27:33-05:00 = 2026-12-13T03:27:33Z, 1 file +306 -0 (`studies/git35-wave250-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `6d68496`, at 03:32:12Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 279 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none; the only in-clone candidate carrying the file is `6d68496`, E6) |
| E8 | Landed equivalence | blob `2074b640c80e` at `6d68496` == blob at HEAD for the wave250 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213022413839ccb` = 1 line); this brief relays no FIX for git35 (its pending lines name git39/git1/git7 and 404-mirror seats, other seats) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave250 payload header (line 6) and READY stanza both spell this row `t_261213022413839ccb`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 2844 s (69.7% of filed->done); READY->landed 956 s (23.4%); landed->done 279 s (6.8%); filed->landed 3800 s; READY->done 1235 s; filed->done 4079 s — all points, because E4 passes | D + M + B | every leg is a point; the pre-READY leg, not the lander wait, carries the row's life | the split of filed->READY into claim/work |
| E12 | Refill leg (this fill23 row) | done 03:32:12Z -> probe 03:36:21Z (249 s, OPEN=0) -> probe 03:39:10Z (418 s after done, 169 s after probe 1) -> this row filed 2026-12-13T03:42:32Z (D) = 620 s after done, 202 s after probe 2 | B + D | the fill23 wave (23 allocated seats) was filed 202 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the three allocated fill4e seats in wave255 (brief flips, git-measured commits)

Tier B `done_at` and SEEN+READY seconds from this brief's allocation lines; tier M
commit seconds, parent chain and blob equality measured this run; tier D filings
decoded this run. The three allocated fill4e landed commits are **interleaved** in
the landing train, not consecutive: `96ff4f9` (git33) -> `34ddc68` (git1 wave246,
non-allocated) -> `9d92690` (git45 wave252, non-allocated) -> `6d68496` (git35) ->
`33bf11e` (git11 wave251, non-allocated) -> `121bf44` (git27). The fourth fill4e
seat, git25 (`t_261213022409251381`), is not allocated in wave255: neither of its
wave250 commits (`a634aea` branch copy 03:13:35Z, `72991bd`) is an ancestor of this
worktree HEAD `d55de4e`; `72991bd` landed later on the train tip (ancestor of
`c4dedcc`, 03:46:56Z, measured), outside this sweep's 03:31:45Z-03:33:11Z window.
These three are the allocated fill4e seats this brief names, not a complete drain
census (the brief names git39 + 29 claimed READY incl. git1's second row and
todo-READY git7 still pending the lander at last scan).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | tail + dwell + flush | Filed (D) | SEEN+READY (B) | Filed->READY s |
|---|---|---|---|---|---|---:|---|---|---|---:|
| 1 | git33 | `t_2612130224126ac4c5` | `96ff4f9` | 03:26:59 | 03:31:59 | 300 | 100 + 200 + 0 | 02:24:12 | 03:11:22 | 2830 |
| 2 | **git35 (this seat)** | `t_261213022413839ccb` | `6d68496` | 03:27:33 | 03:32:12 | 279 | 66 + 200 + 13 | 02:24:13 | 03:11:37 | 2844 |
| 3 | git27 | `t_2612130224106a01d5` | `121bf44` | 03:28:39 | 03:32:51 | 252 | 0 + 200 + 52 | 02:24:10 | 03:12:36 | 2906 |

Derived cohort numbers (all stdlib `datetime`, computed this run): allocated
commit span **100 s** (03:26:59Z-03:28:39Z), flip span **52 s**
(03:31:59Z-03:32:51Z), span difference **-48 s**, dwell (last allocated commit ->
first allocated flip) **200 s**; lags 252-300 s, band 48 s; order preservation
3/3 in both orders; tail+dwell+flush sums verified 3/3. Filed->READY legs run
2830-2906 s (band 76 s) and READY->landed legs 937-963 s (git33 937, git35 956,
git27 963) — the pre-READY work leg is ~3x the lander-wait leg for every seat.
All three landed commits: author == committer, ancestors of HEAD, blob-equal to
HEAD for their one file each (measured this run).

### Wave255 relay census — all 23 allocation lines tested against filing (D)

Each allocation line's relayed SEEN+READY second (B) was compared with its row's
decoded filing (D), stdlib `datetime`, this run: **22 of 23 lines relay a second;
21 pass (second >= filing); 1 predates filing (git32); 1 relays none (git6).**
Passing filed->READY legs span 1095-4847 s. The single failure, git32's line
(row `t_2612130252325b7b8f`, filed 02:52:32Z), relays 02:27:17Z — 1515 s before
filing, and second-for-second git32's *predecessor* fill20b row's SEEN+READY
(`studies/git32-wave252-landing-1212.md:119`, `:130`: READY 02:27:17Z, filed
02:10:32Z). Any READY->landed point computed from git32's relayed second
overstates its pre-landing life by at least 1515 s and must be bracketed, exactly
as wave250 required for git35/git33. Contrast wave250, where 0 of 4 own-row
seconds were relayed and 2 of 4 carried a predecessor's (`studies/git35-wave250-landing-1212.md:158-166`):
the habit improved to 21/22, but no check enforces it — one false point ships.

## Findings

**F1 — This row's relayed READY second passes decode; READY->LANDED is a genuine point.**
03:11:37Z follows filing (02:24:13Z) by 2844 s and differs from the predecessor's
fused second (01:27:22Z) that wave250 rejected. The three legs are therefore
points: filed->READY 2844 s, READY->landed 956 s, landed->done 279 s (sums to
filed->done 4079 s, verified). The wave250-ranked validation, applied by hand
this run, is what licenses the point; without the test the same relay form
produced a false 2589 s point last wave.

**F2 — The pre-READY leg dominates: 69.7% of this row's life precedes READY.**
filed->READY 2844 s vs READY->landed 956 s vs landed->done 279 s. Across the
three allocated fill4e seats the pattern holds (filed->READY 2830-2906 s,
READY->landed 937-963 s): the lander wait that headlines a sweep audit is the
smaller leg, and it is mostly batch dwell (200 s of the 252-300 s lags, F3),
not per-seat queue position.

**F3 — The cohort lag band is span arithmetic plus dwell, again.**
Commit span 100 s collapses to a 52 s flip span (span difference -48 s); with
the 200 s dwell, lags run 252-300 s (tail+dwell+flush verified 3/3) and order
is preserved 3/3. git35's position 2 (lag 279 s = 66 + 200 + 13) is a position
in that arithmetic. Separately, the three commits are interleaved with
non-allocated seats (git1, git45, git11) — a sweep train, not a 4-commit
consecutive chain as in wave250 — so span figures here cover only the allocated
subset and say so.

**F4 — The relay habit improved (21/22 pass) but remains unenforced: git32's line
still carries its predecessor's second.** Wave250 measured 0/4 own-row relays
with 2 predecessor copies and ranked decode-validation first; wave255's brief
relays 22 seconds, 21 keyed to their own rows. Yet git32's 02:27:17Z predates
its row's filing by 1515 s and matches its predecessor's READY second exactly
(`studies/git32-wave252-landing-1212.md:119`, `:130`). Completeness without a
gate is a habit, not a property: the next brief generator run can regress
silently, and every downstream READY->landed point for git32 built on that
second is false by >=1515 s.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6), and this brief names no FIX
for git35. "First-try" is honest only in the bounded form: "1 landed commit,
FIX rounds: none in evidence." The payload's own spelling and sha-deferral form
are clean (E5/E10); the gate still cannot see relay truth — the decode test is
the only step that caught git32's line, and it ran by hand in this audit.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain,
C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from
records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Enforce the decode test in the brief generator, not by hand: a relayed SEEN+READY second must be >= its row's decoded filing (02:52:32Z for git32's row) and keyed by exact row id, else the line relays `n/p` and the leg is a bracket.** Wave255 proves the habit is 21/22 and the gate is absent: git32's 02:27:17Z is off by -1515 s. One decode compare per line (`tests/test_fill23_claim_to_land_1210.py:147-149`); red on git32's line, green on 21. This is the S07-shaped fix for a fault now measured in two consecutive waves. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Where a relayed second fails decode, quote the bracket, never the point: git32's READY->landed is [0, filed->landed], and any point from 02:27:17Z overstates by >=1515 s.** This row needed no bracket (956 s point, E11) — the bracket is the honest output for the 1 failed line. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote span difference and dwell before any cohort latency comparison: wave255 span difference -48 s (52 s flip span - 100 s commit span), dwell 200 s, lags 252-300 s; state when allocated commits are interleaved with non-allocated seats.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report the three legs separately with their shares: filed->READY 2844 s (69.7%) / READY->landed 956 s (23.4%) / landed->done 279 s (6.8%) here; never pool into one "sweep wait".** | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try"; keep LANDED sha (`6d68496`) distinct from the unrelayed READY sha.** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead on the tie-break that
rule 1 is the check and rule 2 is the fallback) — DO THIS FIRST: decode-validate
every relayed READY second in the generator.** Rule 2 is its honest output when
the check fails (git32's bracket, this wave). Rule 1 wins the tie because
wave255 shows the voluntary habit reaching 21/22 and still shipping one false
point: a red check on "READY before filed" is the only form that survives a
generator change. Rules 3-4 keep the arithmetic and the leg split visible;
rule 5 stops "first-try" overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034232478df8, cycle255): 23 allocations with done seconds (git35 2026-12-13T03:32:12Z) and SEEN+READY seconds (git35 03:11:37Z, git32 02:27:17Z, git33 03:11:22Z, git27 03:12:36Z), sweep window 03:31:45Z-03:33:11Z, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E3/E4/E7/E9/E12; cohort flips; census; F1, F4 |
| S2 | git replay this session at HEAD `d55de4e`: landed commits `6d68496e24c3` (git35, parent `9d92690d139e`, committer 2026-12-13T03:27:33Z, 1 file +306), `96ff4f9` (git33, 03:26:59Z), `121bf44` (git27, 03:28:39Z), blobs `2074b640c80e`/`f74360b65ca4`/`32da5534a5d1` == HEAD blobs, ancestors of HEAD, exactly 1 `--all --grep` hit for the row; git25's `72991bd` ancestor of `c4dedcc` (03:46:56Z) but not of HEAD | 2026-12-13 | tool (60d) | E6/E8/E9; cohort commits; F3, F5 |
| S3 | the audited row's own landed payload — `studies/git35-wave250-landing-1212.md` (landed commit `6d68496`, 2026-12-13T03:27:33Z; its Study date line 3 is 2026-12-13): predecessor SEEN+READY 01:27:22Z rejected at lines 27-31/120, relay census 0/4 at lines 158-166, header line 6 and READY stanza row spelling and sha deferral | 2026-12-13 | method (2y) | E4/E5/E10; F1, F4, F5 |
| S4 | predecessor audit chain referenced by S3 — `studies/git35-wave247-landing-1212.md` (Study date 2026-12-12): the fused 01:27:22Z second this row's relay is distinguished from | 2026-12-12 | method (2y) | E4; F1 |
| S5 | sibling-seat predecessor audit — `studies/git32-wave252-landing-1212.md` (Study date 2026-12-13, line 1): git32's own fill20b row READY 02:27:17Z at lines 119/130 — the exact second wave255's git32 line relays for a row filed 02:52:32Z | 2026-12-13 | method (2y) | census; F4 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36`, SEEN/READY `hub.note` pair on green | 2026-12-12 | tool (60d) | E2/E3/E4; F2 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after newest READY holds (`:134-137`) | 2026-12-09 | tool (60d) | E9; F5 |
| S8 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10); this row's, the cohort's and all 23 census filings decoded with it | 2026-12-10 | method (2y) | E1/E11/E12; census; F1, F4 |
| S9 | method: nearest-wave form and relay census — `studies/git48-wave249-landing-1212.md` (Study date 2026-12-13): 17-of-20 READY-second relay measurement, tail+dwell+flush and ranked-lesson form reused here | 2026-12-13 | method (2y) | F3, F4; ranking |
| S10 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S10 = 10 dated sources (proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp. Proven math: every duration, share, span,
lag, tail+dwell+flush sum and the 21/22 census (stdlib `datetime` subtraction and
decode compares, computed this run).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave255-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave255-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_261213022413839ccb --oneline` (1 line); `git rev-parse 6d68496:studies/git35-wave250-landing-1212.md` == `git rev-parse HEAD:studies/git35-wave250-landing-1212.md`; parent chain `96ff4f9` -> `34ddc68` -> `9d92690` -> `6d68496` -> `33bf11e` -> `121bf44`.

## CHECK output (measured this run by the checker sub-agent, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave255-landing-1212.md
26
# >=5 dated sources verified (10 sources S1-S10 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git35-wave255-landing-1212.md
studies/git35-wave255-landing-1212.md: dated=24 oldest=2026-12-09 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-09
$ git log --all --grep=t_261213022413839ccb --oneline
6d68496 SL-GOAL study git35-wave250-landing-1212 [fill4e] (burst agent git35, row t_261213022413839ccb)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse 6d68496:studies/git35-wave250-landing-1212.md ; git rev-parse HEAD:studies/git35-wave250-landing-1212.md
2074b640c80ed4d12652cee4135ce8d827efb5fa
2074b640c80ed4d12652cee4135ce8d827efb5fa
# PASS-EQUIV: landed blob == HEAD blob (E8)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 112.68s (0:01:52)
# suite green (checker sub-agent run and re-run on the final file, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213034232478df8`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit restored uncommitted). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3. Subject landed commit
`6d68496e24c3fdf3ebe31e2c97c958ee234b8b7b` (git-measured, ancestor of HEAD,
blob-equal `2074b640c80e`).

## FILES

- studies/git35-wave255-landing-1212.md (new; the only file this row adds).
