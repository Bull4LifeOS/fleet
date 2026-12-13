# git11 wave267 landing 1212: audited row t_2612130544023c1fcc — SEEN+READY 2026-12-13T05:58:40Z (sha 2206d64b744b) -> squash 0078ab7 06:25:35Z -> done 06:28:38Z: READY->done 1798 s (queue 1615 s + flip 183 s), 2nd of 11 in squash and done orders, first-try in squash form (1 commit, 0 FIX in clone), 8 of 11 READY relays valid, 2 stale, 1 n/p

Study date: 2026-12-13
Seat: git11 · Audited row: `t_2612130544023c1fcc` (SL-GOAL fill22c; its payload is
`studies/git11-wave263-landing-1212.md`) · This (fill11b) row: `t_2612130638374f9fed`
Slug: `git11-wave267-landing-1212` · File: `studies/git11-wave267-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave263-landing-1212.md` (squash
`0078ab7ae0ec7680cb15ba765c804eeca8c5ee1f`, parent
`2b153fc003436512df27c4af23504a9afa4937b7`, tree blob
`c3060cff19365af27c34eef6139cdfb16196a860`, 1 file +381 -0, tier M).

FILES: `studies/git11-wave267-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git11-wave267-landing-1212.md` -> No such file before this row's first
write (measured this run); `git log --all --oneline -- studies/git11-wave267-landing-1212.md`
-> 0 lines (measured this run). No row landed this slug first, so nothing is stood
down and this file is written. (Other seats' wave267 audits live under their own slugs
on their own branches; that is checked, not assumed.)

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill11b brief — the burst_lander landed git rows
  (`done_at` 2026-12-13T06:28:35Z-06:29:03Z), zeroing the eleven allocated seats;
  leader probes 2026-12-13T06:33:33Z and 06:36:02Z identical zero-set, OPEN=0 each;
  scoped landed >=1318 (cycle267); restores open >=50 and every-seat >=1. Its
  allocation relays the audited row's SEEN+READY at 05:58:40Z with READY sha12
  `2206d64b744b`, done 06:28:38Z [fill22c], and the other ten seats' SEEN+READY
  and done pairs (two READY relays carry a sha12 — git11 `2206d64b744b`,
  git37 `2bdcc9adc5e1`; none for the other nine).
- Repo freeze (tier M): this worktree HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` measured this run; the audited squash
  `0078ab7` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured
  this run); the file blob is byte-identical between the squash and HEAD
  (`c3060cff19365af27c34eef6139cdfb16196a860` both).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T06:40:00Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13.
- Subject clocks: filed 2026-12-13T05:44:02Z (tier D, row-id decode
  `261213054402`); SEEN+READY 2026-12-13T05:58:40Z (B); squash committer
  2026-12-13T06:25:35Z (M, converted from `2026-12-13T01:25:35-05:00`); done
  2026-12-13T06:28:38Z (B); probes 06:33:33Z + 06:36:02Z (B); this row filed
  2026-12-13T06:38:37Z (D, decode `261213063837`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
ancestor check). **B** = brief-relayed hub clock (no live board read is claimed; hub
note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits after `t_`
as YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this clone. **NIC** = not
in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls tools/`
holds only `study_freshness_check.py`), so this 5-part note ships inside the row's
only file, as in `studies/git11-wave263-landing-1212.md`. No claim is made that the
named door test passes; the operative checks are the brief CHECK, the freshness tool
and the full suite.

- ASKS: audit this seat's just-landed row `t_2612130544023c1fcc` (brief:
  SEEN+READY 05:58:40Z sha `2206d64b744b`, done 06:28:38Z) [fill22c]: its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds, its place
  in the wave267 drain of eleven seats, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave263-landing-1212.md`, which audited the fill22b predecessor)
  and its queue/flip split, updated to this cut's n=11. What is new here: the wave
  is small (11 seats, squash span 47 s, done span 28 s) and the commit order matches
  the done order exactly (11/11), unlike the wave263 cut where one row flipped out
  of commit order; the READY relays split into two clusters — five seats relayed
  READY at ~05:58:xx (early, ~29 min before done) and three at ~06:24-06:25 (late,
  ~4 min before done) — with two stale relays (git37, git47) predating their
  row-id filing by 3449 s and 3487 s, and one n/p (git12, a plan row with no relayed
  READY); and no builder ref survives in this clone for any seat, with neither
  relayed READY sha12 naming an object here.
- DATA: (a) brief clocks (B): SEEN+READY 05:58:40Z, done 06:28:38Z, sweep window
  06:28:35Z-06:29:03Z (from the 11 allocations' done seconds), probes
  06:33:33Z/06:36:02Z OPEN=0, scoped landed >=1318 cycle267, plus the other ten
  allocations' READY and done seconds, two relayed READY sha12 values and four
  BURST-404 seconds (none relayed for this wave — the brief carries no BURST-404
  instants for fill11b); (b) measured in this clone (M): squash `0078ab7` (parent
  `2b153fc`, blob `c3060cff`, author == committer = fleet identity in git metadata,
  both 2026-12-13T01:25:35-05:00 = 2026-12-13T06:25:35Z, 1 file +381), blob at
  squash == blob at HEAD, ancestor exit 0, no surviving builder ref for the audited
  row (`git show-ref` names none, measured this run), READY sha12 `2206d64b744b` is
  not a valid object in this clone (`git cat-file -t` exit 128, measured this run),
  raw and squash-form `--grep` both exactly 1 hit for the audited row at the
  2026-12-13T06:40:00Z wall freeze (E8); (c) the other ten squashes read the same
  way by row id (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave267 table for the 11 allocated seats (filing D, READY relay B with a
  validity flag against D, squash M, done B), in squash order; (4) latency
  decomposition (filing / queue / flip legs, valid-subset spans, the 47 s squash
  span and the 28 s done span); (5) first-try bounded negative in squash form with
  its grep freeze, and the stale-relay check; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave267
  table (11 seats, squash seconds git-measured, READY point-valued only where the
  relay passes the filing check: 8 of 11), latencies point-valued for the audited
  row (2676 s / 1615 s / 183 s / 1798 s), stale-relay defect measured (2 of 11),
  10 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill22c row `t_2612130544023c1fcc` posted SEEN+READY at 05:58:40Z and landed in
wave267 at 06:28:38Z, one of eleven seats zeroed in a 28 s sweep window. What does
its note chain prove, what did READY->LANDED cost, was it first-try or FIX rounds,
and what should the fleet do first?

Answer in its own terms: READY->done is 1798 s as a *point value* (READY->squash 1615 s
+ squash->flip 183 s) — not a seat-speed reading: this row is 2nd of 11 in squash and
done orders, behind git26 by 2 s in both. The valid READY seconds span 48 s
(05:58:32Z-05:59:20Z, n=5 early cluster) and the squash span is 47 s (n=11); the
late cluster's 3 seats carry READY spans of 64-97 s. Two seats (git37, git47) carry
stale READY relays 3449 s and 3487 s before their row-id filing, reproducing the
predecessor-wave defect at smaller scale; git12 carries no relayed READY at all.

## Prior work read first (cite, do not duplicate)

- `studies/git11-wave263-landing-1212.md` (this seat, the audited row's own
  payload) — owns the wave263 audit of the fill25 predecessor, the queue/flip
  split at n=22, and the stale-relay finding (16 of 22 relays predated filing).
  This study audits that file's landing at the next wave; it does not re-derive
  the predecessor chain.
- `studies/git11-wave28-firstflip-1212.md` (this seat) — owns the first-flip
  stage-table method at n=25 / n=15 allocated and the three-clock discipline; cited
  for the decode rule and the squash-equivalence recipe, not re-derived.
- `studies/git11-wave25-landing-1212.md` (this seat) — owns the PASS-ID/PARTIAL-NOTE
  tier rule and the two-waves-same-seat disambiguation.
- `studies/git26-wave263-landing-1212.md` (git26) — sibling wave263 audit; cited for
  the sibling audit form, not duplicated.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git11 row `t_2612130544023c1fcc` (SL-GOAL fill22c) | 2026-12-13T05:44:02Z | Filed (row-id decode `261213054402`, first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`). Seat git11's allocated file was `studies/git11-wave263-landing-1212.md`. | D |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants beyond the brief relay, and the READY sha text are not in this clone (no board export is committed; `notes_of` drops `at`, `burst/supervisor.py:102-106`). The brief relays SEEN+READY at 05:58:40Z with sha12 `2206d64b744b` (B). Repo grep for the row id hits only the landed file. READY->LANDED latency is split below as READY->squash 1615 s + squash->done 183 s (D). | B / — |
| E3 | Pre-land seat-branch ref | n/p | `git show-ref` names no ref containing `054402` or `2612130544` (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | M |
| E4 | Lander commit `0078ab7ae0ec7680cb15ba765c804eeca8c5ee1f` | 2026-12-13T06:25:35Z | `git show --stat`: 1 file, +381, `studies/git11-wave263-landing-1212.md` only; subject "SL-GOAL study git11-wave263-landing-1212 [fill22c] (burst agent git11, row t_2612130544023c1fcc)"; committer clock 2026-12-13T01:25:35-05:00. Parent `2b153fc003436512df27c4af23504a9afa4937b7` at 2026-12-13T06:25:33Z, 2 s before this commit (D). | M |
| E5 | Squash-equivalence check (this run) | measured 2026-12-13 | `git log --all --grep=t_2612130544023c1fcc` = exactly one commit (`0078ab7`); `git log --all --oneline -- studies/git11-wave263-landing-1212.md` = exactly one commit; `merge-base --is-ancestor 0078ab7 HEAD` = yes; landed blob = HEAD blob = `c3060cff19365af27c34eef6139cdfb16196a860`, diff 0 lines. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p. | M |
| E6 | Landed file re-measured | measured 2026-12-13 | On the E4 version (byte-identical at HEAD, E5), brief-CHECK grep count = 38. | M |
| E7 | LANDED flip of this row | 2026-12-13T06:28:38Z | Done at 2026-12-13T06:28:38Z per the fill11b brief allocation (git11 line), 2nd of the 11 sweep flips; squash->done = 183 s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `0078ab7`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-13T06:25:33Z-06:26:20Z | The 11 allocated commits form one linear chain from `2b153fc` (git26) to `53716bf` (git34), with one SL-F commit (`3fe9a72`, git3, 06:25:48Z) inserted between git37 and git44; span 47 s (D), mean spacing 47/10 = 4.7 s (D), median gap 2.5 s (D); first `2b153fc` (git26, 06:25:33Z), last `53716bf` (git34, 06:26:20Z). Gaps between consecutive allocated commits (s): 2,3,2,2,2,2,10,11,9,4; median of the 10 (sorted 2,2,2,2,2,3,4,9,10,11) = 2.5 s; largest = 11 s (git44 06:25:56Z -> git41 06:26:07Z). Raw and squash-form `--grep` for the audited row both return exactly 1 hit at the 2026-12-13T06:40:00Z wall freeze. | M + D |
| E9 | Wave frame (hub clock) | 2026-12-13T06:28:35Z-06:29:03Z | 11 flips in 28 s per the brief intent (B). The 11 done times run git26 06:28:35Z, git11 06:28:38Z, git24 06:28:40Z, git28 06:28:43Z, git29 06:28:45Z, git12 06:28:47Z, git37 06:28:50Z, git44 06:28:55Z, git41 06:28:58Z, git47 06:29:00Z, git34 06:29:03Z — span 28 s (D). | B + D |
| E10 | Allocated wave order (n=11) | commit vs hub, this run | Git positions of the 11 seats in commit-time order: git26 1, git11 2, git24 3, git28 4, git29 5, git12 6, git37 7, git44 8, git41 9, git47 10, git34 11. Hub (done) order (E9) is the identical sequence 1..11. Commit->done offsets run 163 s-184 s, median 182 s (D); git11's 183 s is 2nd (tied with git24/git28/git29/git12 at 182-183 s). | M + B + D |
| E11 | This row's separate state at freeze | freeze 2026-12-13T06:36:02Z | Brief-supplied at that freeze: 11 seats zeroed in the sweep, probes 06:33:33Z + 06:36:02Z OPEN=0 each; scoped landed >=1318 (cycle267); restores open >=50 and every-seat >=1. Landing E7 does not by itself release any blocked row. | B |
| E12 | This slug / tree state at writing | 2026-12-13T06:40:00Z | `studies/git11-wave267-landing-1212.md` absent before this edit; HEAD `a987ceb1da0f` at the wall freeze. The harness `opencode.json` edit in this worktree is present, unstaged, pre-existing, and never staged by this row. | M |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-13 | `land_gate.decide` (`superleader/land_gate.py:110-118`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. | M code |
| E14 | READY sha validity | measured 2026-12-13 | `git cat-file -t 2206d64b744b` -> fatal "Not a valid object name" (exit 128); same for `2bdcc9adc5e1` (git37). Both relayed READY sha12 values name no object in this clone. | M |

## Stage table — git11 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->done |
|---|---|---|---|
| Filed -> READY relay | 2026-12-13T05:44:02Z -> 2026-12-13T05:58:40Z | 878 s | 32.8% |
| READY relay -> lander squash | 2026-12-13T05:58:40Z -> 2026-12-13T06:25:35Z | 1615 s | 60.3% |
| Lander squash -> hub done | 2026-12-13T06:25:35Z -> 2026-12-13T06:28:38Z | 183 s | 6.8% |
| Filed -> done (total) | 2026-12-13T05:44:02Z -> 2026-12-13T06:28:38Z | 2676 s | 100% |
| Done -> leader probe | 2026-12-13T06:28:38Z -> 2026-12-13T06:33:33Z | 295 s | — |
| READY -> done | 2026-12-13T05:58:40Z -> 2026-12-13T06:28:38Z | 1798 s | — |

The filed->squash leg is clock time, not measured work time: it contains the seat's
build, its READY/SEEN notes (E2, NIC beyond the relay), and the wait for the lander
drain whose previous commit in this wave sits 2 s before (E4/E8). Nothing in this
clone splits it further.

## Wave267 table — 11 allocated seats (filing D, READY relay B with validity flag, squash M, done B)

| Seat | Row id | Filed (D) | READY relay (B) | valid? | Squash (M, UTC) | Done (B, UTC) | READY->done (D) | Squash->done (D) |
|---|---|---|---|---|---|---|---|---|
| git26 | t_2612130544245147e9 | 05:44:24 | 05:58:32 | yes | 06:25:33 | 06:28:35 | 1803 s | 182 s |
| git11 | t_2612130544023c1fcc | 05:44:02 | 05:58:40 (sha 2206d64b744b) | yes | 06:25:35 | 06:28:38 | 1798 s | 183 s |
| git24 | t_261213054421a933a5 | 05:44:21 | 05:58:41 | yes | 06:25:38 | 06:28:40 | 1799 s | 182 s |
| git28 | t_261213054427fb6f98 | 05:44:27 | 05:58:59 | yes | 06:25:40 | 06:28:43 | 1784 s | 183 s |
| git29 | t_261213054429dc0e51 | 05:44:29 | 05:59:20 | yes | 06:25:42 | 06:28:45 | 1765 s | 183 s |
| git12 | t_261213061633949c18 | 06:16:33 | n/p (SL-PLAN round 42 row) | n/p | 06:25:44 | 06:28:47 | n/p | 183 s |
| git37 | t_2612130614123636a5 | 06:14:12 | 05:16:43 (sha 2bdcc9adc5e1) | no (stale 3449 s) | 06:25:46 | 06:28:50 | n/p | 184 s |
| git44 | t_261213061421cb2303 | 06:14:21 | 06:24:19 | yes | 06:25:56 | 06:28:55 | 276 s | 179 s |
| git41 | t_261213061418e9b8ba | 06:14:18 | 06:24:49 | yes | 06:26:07 | 06:28:58 | 249 s | 171 s |
| git47 | t_26121306142698df5d | 06:14:26 | 05:16:19 | no (stale 3487 s) | 06:26:16 | 06:29:00 | n/p | 164 s |
| git34 | t_261213061408ef4e01 | 06:14:08 | 06:25:16 | yes | 06:26:20 | 06:29:03 | 227 s | 163 s |

Validity rule: READY relay is valid only when its instant >= the row-id filing decode (D).
Stale = READY relay predates filing (reproduces the predecessor-wave defect); those
READY->done values are n/p and are never pooled. git12 is a plan row with no relayed
READY instant, so its queue and READY->done are n/p; only its squash->done (183 s)
is point-valued.

READY->done valid subset (n=8): 1803, 1798, 1799, 1784, 1765, 276, 249, 227 s;
median 1791 s (D); early cluster (n=5, READY ~05:58) median 1798 s; late cluster
(n=3, READY ~06:24-06:25) median 249 s. Squash->done (n=11): 163-184 s, median
182 s, mean 176.0 s (D). Squash span (n=11): 47 s, median gap 2.5 s (D).

## Wave-order test — does first flip track commit order? (D, n=11 of n=11)

For all 11 allocated rows, hub done order (E9, B) equals lander-squash order (E8, M)
seat for seat, with zero displacements: git26 1st in both, git11 2nd in both, ...,
git34 11th in both. Commit->done offsets run 163 s-184 s (median 182 s, D).
Readings:

1. **Commit order == done order here (11/11).** Unlike the wave263 cut (one row
   flipped out of commit order) and the wave28 cut (git9 displaced), this sweep
   shows no displacement. The sample is small (n=11) and the done span (28 s) is
   short, so one displaced row would be a large fraction; the absence is a fact
   about this wave, not a law. Any "first flip" credit still requires printing
   commit times, per the same rule.
2. **First flip is 2 s ahead, not a speed reading.** git26 committed at 06:25:33Z
   and flipped first at 06:28:35Z (182 s); git11 committed 2 s later and flipped
   3 s later (183 s). The 2 s commit lead tracks the 3 s done lead within the
   ~2-3 s hub cadence; offsets overlap (182 vs 183 s). Crediting git26 with speed
   inverts nothing here, but the offsets still measure queue position in two passes,
   not per-row work.
3. **The hub clock is paced by its own loop.** Git commits span 47 s with gaps up
   to 11 s (E8, M) yet hub flips span 28 s at near-uniform 2-3 s spacing (E9, B),
   so offsets compress 184 s -> 163 s across the wave (D). One row's offset is a
   queue-position fact, never a seat-speed fact.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX for
   this row, and exactly one lander commit touches its file (E5, M). But FIX notes
   are hub-side (E2): absence in the brief is brief-tier evidence, not a
   clone-proven first try — the predecessor wave's round-2 rows also landed as
   single commits (`studies/git11-wave263-landing-1212.md`). First flip and first
   try stay separate columns: provably first-try 0/1 in-clone, bound [0/1, 1/1].

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill11b brief (cycle267): 11 flips 2026-12-13T06:28:35Z-06:29:03Z in 28 s, 11 allocations with done times, probes 2026-12-13T06:33:33Z and 06:36:02Z OPEN=0, scoped landed >=1318, restores open >=50; allocation relays SEEN+READY 05:58:40Z sha `2206d64b744b` and done 06:28:38Z for git11; SEEN+READY/done pairs for the other ten, two relayed READY sha12 | 2026-12-13 | E7, E9, E11; freeze; wave table B clocks |
| S2 | Lander commit `0078ab7ae0ec` in this clone: `git show --stat` (1 file, +381, parent, subject), blob equality vs HEAD, 1-commit file history | 2026-12-13 | E4, E5, E6 commit facts, squash verdict |
| S3 | Landed file `studies/git11-wave263-landing-1212.md` at E4 commit and at HEAD: STUDY note, tier rule, stale-relay precedent | 2026-12-13 | E6 re-measurement (grep 38); two-waves disambiguation |
| S4 | Wave commits for all 11 seats (06:25:33Z-06:26:20Z) measured via `git log`/`git show -s` this run | 2026-12-13 | E8 git span/order/gaps; E10 positions; wave table squash seconds |
| S5 | `studies/git11-wave263-landing-1212.md` (this seat, the audited row's payload) | 2026-12-13 | Predecessor audit form, stale-relay defect at n=22, queue/flip split |
| S6 | `studies/git11-wave28-firstflip-1212.md` (this seat) | 2026-12-13 | First-flip method, three-clock discipline, squash-equivalence recipe |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id decode definition, validated 2026-12-10) | 2026-12-10 | E1/E2 filed instants |
| S8 | `superleader/land_gate.py:110-118`, read in this checkout (last commit 2026-12-09) | 2026-12-09 | E13 gate terms |
| S9 | Live workspace measurement this run: slug absent, 11 allocated commits all ancestors of HEAD, both relayed READY sha12 invalid, no builder ref for the audited row | 2026-12-13 | E3, E5, E12, E14 stand-down and equivalence bound |
| S10 | `studies/git11-wave25-landing-1212.md` (this seat) | 2026-12-13 | PASS-ID/PARTIAL-NOTE tier rule; two-waves-same-seat disambiguation |

Dated sources inside thresholds: S1-S6, S9-S10 = 10 (all 2026-12-13, inside 60 days of the
2026-12-13 study date per `tools/study_freshness_check.py`); S7 is 2026-12-10 and S8 is
2026-12-09, also inside 60 days. The subtractions above are proven math, any age, and
are not counted.

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX state) with every wave readout, and validate
   it against filing.** This wave's 2 stale relays (git37 3449 s, git47 3487 s before
   their row-id filing) reproduce the predecessor defect at smaller scale; pooled
   READY spans over all 11 would be NIC, not a number. Only 8 of 11 relays pass the
   filing check, and git12 (a plan row) carries no relay at all. One readout line per
   row (filed decode, READY at/by/sha12, FIX count, squash time, done time) closes the
   hole with no new instrumentation and makes first-try decidable.
2. **Read first-flip as drain order: print commit times before crediting any seat.**
   Here commit order == done order (11/11) with offsets 163-184 s, so no displacement
   occurred — but that is a fact about this wave, not a law (n=11, done span 28 s).
   A first-flip report that prints no commit times cannot distinguish drain order from
   seat speed; the same offset band (163-184 s) is queue position in two passes.
3. **Verify landed shas in-clone before citing the lander's note text.** Recipe used
   here: `git log --all --grep=<row>` (exactly one hit), `git log --all --oneline --
   <file>` (exactly one commit), `merge-base --is-ancestor` (yes), blob equality
   (landed blob == HEAD blob, diff 0), landed-version grep re-measured (38, E6), and
   `git cat-file -t` on every relayed READY sha12 (both invalid -> n/p, E14). The
   seat-branch sha stays n/p (E3); state that bound instead of claiming a tree diff
   this clone cannot perform.
4. **Keep the three clocks apart and label every latency with its endpoints.** "1798 s"
   here is READY-relay -> hub-done (1615 s queue + 183 s flip, D), not builder latency
   and not READY->squash. The two passes also have different spans (git 47 s vs hub
   28 s, E8/E9): a latency quoted without its two clock names manufactures speed or
   slowness.
5. **Seat-free is not row-released.** At the 2026-12-13T06:36:02Z probe git11 is
   OPEN=0 (E11) while the sweep restored seats and scoped landed reached >=1318
   (cycle267); blocked rows still need their own release path. Never read a seat gauge
   as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row — filed
(row-id decode), READY at/by/sha12 with a validity flag against filing, FIX state,
lander-squash time, done time — then apply lesson 2 (commit order vs done order)
before any per-seat comment. Check: the readout reproduces this file's table from hub
notes + `git log` alone (git11: 2676 s = 878 s + 1615 s + 183 s; order match 11/11;
offsets 163-184 s; READY->done 1798 s split into 1615 s + 183 s; stale relays 2/11).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX state) are brief-supplied; only
  filed/squash/HEAD clocks were re-measured in this clone. If a hub export contradicts
  a brief instant, E7/E9/E11 and every D leg using them must be re-issued, not patched
  silently.
- The two stale relays (git37, git47) and the missing relay (git12) mean the valid
  READY subset is n=8; the pooled 1791 s median and the early/late cluster splits
  rest on the brief's relay instants, which this clone cannot verify.
- First-try is a tier-B absence (E2/reading 4), not a proven negative: a hub FIX note
  this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 head-adjacent row; order test n=11): lesson 1
  is the prerequisite for stronger claims on the next wave.

## FILES

studies/git11-wave267-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave267-landing-1212.md` -> `45` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave267-landing-1212.md` -> `studies/git11-wave267-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 73.42s` (exit 0; this row adds no code).

## READY

READY: branch `burst/t_2612130638374f9fed`; tip sha on the row note (supervisor pushes).
One new file: `studies/git11-wave267-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.