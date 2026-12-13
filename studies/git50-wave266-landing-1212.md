# git50 wave266 landing 1212: auditing my own fill7e row t_261213041025c39d81 — full bracket holds (filing 2026-12-13T04:10:25Z decode, BURST404 04:11:10Z, SEEN+READY 05:15:58Z brief-relayed, squash `1ac8efc` 2026-12-13T05:59:17Z measured, done 06:06:17Z), READY->squash 2599 s and squash->done 420 s are point values, position 7/20 in squash and done order, span difference -300 s; cohort READY relays bracket-valid 16/18 (git10 low-fails as a predecessor carry-over, git18 high-fails 90 s past its squash)

Study date: 2026-12-13
Seat: git50 · Audited (just-landed) row: t_261213041025c39d81 (SL-GOAL fill7e study
row, cycle257; its payload is `studies/git50-wave257-landing-1212.md`) · This (fill20c)
row: t_261213061432ceef4c
Slug: `git50-wave266-landing-1212.md` · File: `studies/git50-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave257-landing-1212.md` (landed
squash `1ac8efcc1689081e671ec5d423cace5e85edd25c`, 1 file +296 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave266-landing-1212.md` -> ABSENT before this row's first write
(measured this run); no `*wave266*` file exists in `studies/` in this clone and no landed
commit names this slug. No row landed this slug first, so nothing is stood down and this
file is written. This row's brief was readable in the task text, so no BRIEF-MIRROR wait
applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); the
  burst_lander landed git rows (done_at 2026-12-13T06:05:43Z-06:07:10Z) zeroing the
  twenty allocated seats, leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z
  each OPEN=0 with an identical zero-set, scoped landed >=1289 (cycle266), 30 claimed
  READY remainder pending lander at last scan. This worktree branch is
  `burst/t_261213061432ceef4c` at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`, committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z (tier M).
- Repo freeze (tier M): HEAD `0a7a21b` (above); the audited squash `1ac8efc` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:21:36Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing against filing decode (D)
  and squash stamp (M): every relayed clock for the audited row falls between its
  filing decode 2026-12-13T04:10:25Z (D) and its squash 2026-12-13T05:59:17Z (M) on
  the same UTC date — except done 06:06:17Z, which falls 420 s after the squash on
  the same date — so all are assigned 2026-12-13. The cohort relay check below
  (F1) applies the same bracket at both ends to all twenty seats.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-105`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` reports
no such file, and `tools/` holds `study_freshness_check.py` only), so this 5-part note
ships inside the row's only file, as in `studies/git50-wave257-landing-1212.md:50-54`.

- ASKS: audit my own just-landed fill7e row t_261213041025c39d81 (brief: done
  06:06:17Z, BURST404 04:11:10Z -> mirror -> SEEN+READY 05:15:58Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds, its
  place in the wave266 drain of twenty allocated seats, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain (wave249 -> wave251 -> wave255 -> wave257
  -> this file) and its bracket-check method instead of rebuilding them. What is new
  here: (a) this row is the first git50 subject whose *own* relayed READY second
  passes the full filing <= READY <= squash <= done bracket, so every leg is a point
  value except the mirror split inside BURST404->READY (F1, F3); (b) the cohort
  relay faults that hit four of five relays in wave257 now hit two of eighteen, and
  in opposite directions — git10's relay is its wave255 predecessor's second *and*
  sha carried over (1887 s before filing), git18's relay lands 90 s *after* its
  squash (F1); (c) 98.9% of filing->READY sits inside the post-BURST404 leg whose
  mirror second is not relayed, so the largest wait on the row is the one leg that
  cannot be attributed (F3); (d) the payload's deferred CHECK count (31) and
  freshness line re-run again and reproduce exactly (E10).
- DATA: (a) brief clocks (B): audited row BURST404 04:11:10Z, SEEN+READY 05:15:58Z,
  done 06:06:17Z; the other nineteen allocations' done seconds and READY seconds
  where relayed (git4/git5 none; git10/git34/git37/git48 carry short READY shas);
  sweep window 06:05:43Z-06:07:10Z; probes 06:08:09Z/06:11:06Z OPEN=0; scoped
  landed >=1289 cycle266; (b) measured in this clone (M): landed squash `1ac8efc`
  (parent `d2daec81`, author == committer, both 2026-12-13T00:59:17-05:00 =
  2026-12-13T05:59:17Z, 1 file +296), blob `8e58100c` at `1ac8efc` == blob at HEAD
  for the wave257 file (0-line diff, ancestor exit 0), exactly 1 `--all --grep` hit
  for the row and for each of the other nineteen rows, 0 refs naming the row id,
  the payload-stated builder sha `19f5d1acc0b5` fatal on `cat-file`, all twenty
  cohort squash stamps read the same way; (c) code form: `burst/supervisor.py:537-538`
  SEEN-then-READY writers, `superleader/land_gate.py:110-143` `decide()` (newest
  READY decides, FIX-after-READY hold at :137, READY sha prefix-match at :139-143).
- PLAN: (1) stand-down check (done first); (2) bracket-check every relayed READY
  clock at both ends against filing decode and squash stamp before any pooling;
  (3) evidence table with a tier per cell; (4) wave266 table for the 20 allocated
  seats in squash (= done) order; (5) latency decomposition naming the NIC mirror
  split; (6) builder-sha role graded NIC for bytes; (7) first-try bounded negative;
  (8) payload CHECK re-run; (9) sources; (10) ranked lessons; (11) CHECK, freshness,
  suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave266
  table (20 seats, squash span 387 s, done span 87 s, span difference -300 s, 16 of
  18 relayed READY seconds fully bracket-valid and 2 graded NIC), filing->READY
  3933 s + READY->squash 2599 s + squash->done 420 s = filing->done 6952 s with the
  mirror second NIC inside the 3888 s post-BURST404 leg, 10 dated sources (proven
  math not counted), ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill7e row t_261213041025c39d81 (the wave257 study payload) flipped done at
06:06:17Z in the wave266 sweep. What does its note chain prove, what is the
READY->LANDED latency, was it first-try or FIX rounds, where did it sit in the
20-seat allocated drain, and what should the fleet do first?

Answer in its own terms: the chain is filing 04:10:25Z (D) -> BURST404 04:11:10Z
(B, +45 s) -> mirror (second NIC) -> SEEN+READY 05:15:58Z (B) -> squash 05:59:17Z
(M) -> done 06:06:17Z (B): every relayed second brackets, so READY->squash is the
point value 2599 s (86.1% of READY->done 3019 s) and filing->squash splits as
filing->READY 3933 s + READY->squash 2599 s = 6532 s, then squash->done 420 s.
Its squash->done lag 420 s is position 7 of 20 in a falling 525 s -> 225 s band
(done span 87 s minus squash span 387 s = -300 s, so lags fall by construction).
There is no FIX round in evidence — one landed squash names the row, graded
bounded (F5) — but a pre-READY BURST-404/mirror round did happen (E2).

## Evidence table — audited row t_261213041025c39d81

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:10:25Z (row-id digits `261213041025`) | D | the row existed from that instant; the wave257 payload records the same decode (`studies/git50-wave257-landing-1212.md:25`) for its own branch | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | BURST404 at 2026-12-13T04:11:10Z (+45 s after E1); mirror step relayed with no second; claim second not relayed; board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-105`); 0 refs named the row id (measured) | B + NIC | a 404 shape happened and was detected within 45 s of filing; the seat then waited/worked until READY (E3) | the mirror second, the claim second, and therefore the wait/work split inside BURST404->READY (3888 s, E9) |
| E3 | SEEN + READY at | brief relays SEEN+READY 2026-12-13T05:15:58Z; it brackets cleanly (E1 <= E3 <= E5 squash <= E6 done); no READY sha relayed for git50 in this brief (E4) | B (+M for the squash bracket) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a READY existed before the squash and made every leg below a point value | the SEEN pytest tail text; the READY sha bytes on the hub note |
| E4 | Builder sha resolvability | `git cat-file -t 19f5d1acc0b54d3d7cb0a5489389114b64266393` fatal (measured this run); that sha is stated only by the payload's own READY stanza (`studies/git50-wave257-landing-1212.md:286-287`) | M + P | the payload-stated sha is a branch-side pre-squash identifier, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of the branch head's bytes vs squash bytes; which commit it names |
| E5 | Landed squash | `1ac8efcc1689081e671ec5d423cace5e85edd25c`, parent `d2daec81fbe61fabe353413a214fdb8b26ec2e80` (the git31 cohort squash), author == committer = landing identity, both 2026-12-13T00:59:17-05:00 = 2026-12-13T05:59:17Z, 1 file +296 -0 (`studies/git50-wave257-landing-1212.md`), subject names this row id | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder head (lander-rewritten; the branch copy is gone, E4) |
| E6 | LANDED note / done_at | squash `1ac8efc`, at 2026-12-13T06:06:17Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 420 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `8e58100ca50f212cf11d86515236f2770d217530` at `1ac8efc` == blob at HEAD for the wave257 file; `git diff 1ac8efc HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261213041025c39d81` = 1 line, measured); this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`); but E2 is a real pre-READY BURST-404/mirror round | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry beyond the relayed 404 round |
| E9 | Chain latencies | filing->BURST404 45 s; BURST404->READY 3888 s; filing->READY 3933 s (56.6% of filing->done); READY->squash 2599 s (86.1% of READY->done, 37.4% of filing->done); squash->done 420 s (6.0%); filing->squash 6532 s; READY->done 3019 s; filing->done 6952 s (1h55m52s); mirror second NIC inside the 3888 s leg (E2) | B + D + M | every leg is a point value because the full bracket holds (F1); the post-BURST404 leg is 98.9% of filing->READY | the split of the 3888 s into mirror-wait vs builder work (NIC, E2) |
| E10 | Payload CHECK re-run + refill leg | wave257 file on blob `8e58100c`: brief CHECK `grep -cE` = **31** dated lines, exactly its own claim (`studies/git50-wave257-landing-1212.md:273-274`); freshness exit 0, reproducing its CHECK block (`:275-278`); refill: done 06:06:17Z -> probe 06:08:09Z (112 s, OPEN=0) -> probe 06:11:06Z (289 s after done, OPEN=0) -> this row filed 2026-12-13T06:14:32Z (D, digits `261213061432`) = 495 s after done, 206 s after probe 2 | M + B + D | the deferred-count form survives a later wave on this seat (31 reproduced again); the fill20c wave was filed 206 s after the second identical OPEN=0 probe | that the payload's own suite number still holds on today's HEAD — re-measure is this file's suite leg, below in CHECK; the trigger instant inside the probe->file interval |
| E11 | Cohort READY-relay audit | 18 of 20 READY seconds relayed (git4/git5 none); 16 bracket-valid at both ends; git10 relayed 03:10:44Z + sha `b099be323ab1` is its predecessor t_2612130151474f1cc0's second and sha (`studies/git10-wave255-landing-1212.md:1`), 1887 s before git10's filing; git18 relayed 05:58:28Z is 90 s after its squash 05:56:58Z (M) — both graded NIC for their READY legs | B + D + M + P | the relay fault shrank from 4/5 in wave257 to 2/18 here, but now fails at both bracket ends; git50's relay is one of the 16 valid | why git18's relay sits past its squash (a later re-post is possible, unproven); git10's true READY second |

## Wave position — wave266 allocated seats (20 seats, squash order)

Tier B READY/done seconds and filing decode (D) from this brief's allocation lines
and row ids; tier M squash stamps read from this clone
(`git log --all --grep=<row>`, converted from `-05:00` to UTC); latencies are stdlib
`datetime` arithmetic recomputed this run, never inherited. These twenty are the
allocated zeroed seats, not a claimed complete wave census (the brief names 30
claimed READY rows still pending lander at last scan, and git4/git5 payloads are
SL-E/SL-F code rows, not studies).

| Pos | Seat | Filing (D) | Relayed READY (B) | Squash (M) | Done (B) | Flip s | Squash sha12 |
|---:|---|---|---|---|---|---:|---|
| 1 | git18 | 04:47:22 | 05:58:28‡ | 05:56:58Z | 06:05:43 | 525 | `e9d15123febd` |
| 2 | git34 | 04:55:04 | 05:15:02 | 05:57:19Z | 06:05:47 | 508 | `15ca4a8856f1` |
| 3 | git44 | 04:47:46 | 05:15:17 | 05:58:04Z | 06:05:55 | 471 | `d7ce4ad62ea0` |
| 4 | git43 | 04:55:07 | 05:15:27 | 05:58:24Z | 06:05:58 | 454 | `cfbb4166fa89` |
| 5 | git10 | 03:42:11 | 03:10:44† | 05:58:56Z | 06:06:11 | 435 | `7820c6b3b8f6` |
| 6 | git31 | 04:47:32 | 05:15:51 | 05:59:07Z | 06:06:14 | 427 | `d2daec81fbe6` |
| 7 | git50 | 04:10:25 | 05:15:58 | 05:59:17Z | 06:06:17 | 420 | `1ac8efcc1689` |
| 8 | git46 | 04:47:49 | 05:15:58 | 05:59:25Z | 06:06:22 | 417 | `e9704287e32d` |
| 9 | git36 | 04:47:38 | 05:15:59 | 05:59:30Z | 06:06:25 | 415 | `1960b86e89e1` |
| 10 | git41 | 04:47:44 | 05:16:05 | 05:59:35Z | 06:06:29 | 414 | `2d888a60a93f` |
| 11 | git38 | 04:47:40 | 05:16:14 | 05:59:41Z | 06:06:31 | 410 | `7e40e497c578` |
| 12 | git39 | 04:47:41 | 05:16:16 | 05:59:46Z | 06:06:34 | 408 | `09332da86321` |
| 13 | git47 | 04:47:51 | 05:16:19 | 05:59:52Z | 06:06:37 | 405 | `f2b07326994f` |
| 14 | git40 | 04:47:43 | 05:16:39 | 06:00:02Z | 06:06:42 | 400 | `953d2ca5c8ab` |
| 15 | git37 | 04:55:06 | 05:16:43 | 06:00:26Z | 06:06:46 | 380 | `2d3061b11876` |
| 16 | git45 | 04:47:48 | 05:17:04 | 06:01:49Z | 06:06:50 | 301 | `d55f286cd3e6` |
| 17 | git48 | 04:55:09 | 05:17:10 | 06:02:31Z | 06:06:53 | 262 | `ff141980b6d3` |
| 18 | git49 | 04:47:53 | 05:17:30 | 06:02:54Z | 06:06:59 | 245 | `75a2a2edc4b7` |
| 19 | git5 | 04:01:50 | not relayed | 06:03:18Z | 06:07:07 | 229 | `313392d92bcc` |
| 20 | git4 | 04:01:48 | not relayed | 06:03:25Z | 06:07:10 | 225 | `4ffc79b25431` |

† READY second (and relayed sha `b099be323ab1`) is the predecessor row
t_2612130151474f1cc0's, 1887 s before git10's filing decode
(`studies/git10-wave255-landing-1212.md:1`); excluded from every pooled READY
figure and graded NIC for the subject row.
‡ READY second falls 90 s *after* the measured squash, so it cannot be the READY
the lander acted on in that form; excluded from every pooled READY figure and
graded NIC for the subject row (cause not in clone).

Derived wave numbers (all stdlib, this run): squash span **387 s**
(05:56:58Z-06:03:25Z, all 20 measured, exactly 1 hit per row), done span **87 s**
(06:05:43Z-06:07:10Z), span difference **-300 s**; squash order equals done order
at all 20 positions; flip lags fall monotonically 525 s -> 225 s (span arithmetic,
F2). Of 18 relayed READY seconds, 16 satisfy filing <= READY <= squash; the two
exceptions are † and ‡ above, and git4/git5 relay none. The 16 valid READY seconds
cluster in 148 s (05:15:02Z-05:17:30Z) and their READY->squash legs span only
2537 s-2724 s (187 s range), with git50's 2599 s fifth of 16 in that order — a
lander batch queue, not seat work (F4). git50's 420 s flip and its position 7/20
are position readings in a 20-seat allocated cohort, not speed readings.

## Findings

**F1 — Both-end bracket check: 16/18 relays pass, and the two failures fail in opposite directions.**
For git50 the full bracket holds: filing 04:10:25Z (D) <= BURST404 04:11:10Z (B)
<= READY 05:15:58Z (B) <= squash 05:59:17Z (M) <= done 06:06:17Z (B), so no leg
needs a bracket instead of a point value on this row. The cohort shows the relay
fault has shrunk but changed shape: in wave257 four of five relayed READY seconds
were predecessor seconds 1811-1917 s before filing; here git10 alone repeats that
low-end fault, carrying both its predecessor t_2612130151474f1cc0's second
03:10:44Z *and* its sha `b099be323ab1` (`studies/git10-wave255-landing-1212.md:1`)
into a row filed 1887 s later, while git18 fails the *high* end — its relayed
05:58:28Z sits 90 s after its measured squash 05:56:58Z, so it cannot be the
landing READY in that form. git4/git5 relay no READY second at all. A one-sided
(filing-only) check would pass git18 and pool a negative READY->squash leg; the
both-ends check grades both NIC at zero cost and leaves 16 clean relays.

**F2 — The lag fall is span arithmetic again, now on 20 seats.**
Squash seconds spread over 387 s collapse into an 87 s done window (span difference
-300 s), so flip lags fall 525 s -> 225 s monotonically by construction, and squash
order equals done order at 20 of 20 positions. git50's 420 s flip (position 7) is
an early-burst position reading, not a fastest-seat reading — the same discipline
wave257 needed at 7 seats (-76 s) and wave255 at 23 seats (-137 s).

**F3 — The unattributable leg is the big one: 3888 s after BURST404, mirror second NIC.**
Filing->BURST404 is 45 s, so 404 detection was immediate; then 98.9% of
filing->READY (3888 s of 3933 s) sits in BURST404->READY, inside which the brief
relays only the shape "-> mirror ->" with no mirror second (E2). That single
missing second is the difference between "the board mirror took 64 minutes" and
"the builder worked 64 minutes" — opposite fleet lessons, same data. Every other
leg on this row is a point value (E9); this is the one leg a one-line relay
addition would have split.

**F4 — READY->squash is a batch queue: 2599 s on this row, 2537-2724 s across the valid cohort.**
git50's READY->squash leg (2599 s) is 86.1% of its READY->done (3019 s), and the
16 bracket-valid cohort legs fit in a 187 s band despite READY seconds spread over
148 s and squashes over 305 s within that subset — the lander drained a READY
cluster (05:15:02Z-05:17:30Z) in one batch starting ~42 minutes later. Quoting
READY->LANDED as seat latency would charge the seat for lander queue; the honest
split is READY->squash (queue, this leg) + squash->done (flip, F2), with the seat's
own work entirely before READY.

**F5 — First-try in the bounded sense, with a pre-READY round on record.**
Exactly one landed squash names this row (E8), the gate's newest-READY rule means
the landed READY is the subject's own with no FIX after it in any relayed evidence
(`superleader/land_gate.py:134-137`), and this brief names no FIX for git50. But
"E2 happened": a BURST-404/mirror round preceded READY, so bare "first-try" would
erase a real round-trip. Honest form: "1 landed squash, FIX rounds after READY:
none in evidence; one pre-READY BURST-404/mirror round relayed."

**F6 — One builder sha on record for git50, still unresolvable: label the role.**
The brief relays no sha for git50; the landed payload's own READY stanza states
`19f5d1acc0b54d3d7cb0a5489389114b64266393` and says a second commit restates it
(`studies/git50-wave257-landing-1212.md:286-287`). That sha is still fatal on
`cat-file` here (E4) — a branch-side pre-squash identifier, resolvable only before
landing. The honest grade is NIC for its bytes, with the landed squash `1ac8efc`
as the only resolvable identity.

**F7 — The payload's deferred CHECK reproduces again.**
The wave257 file's brief CHECK (31 dated lines) and freshness line were re-run this
session on blob `8e58100c` and reproduce exactly (E10) — the deferred-count form
has now reproduced on this seat wave after wave (wave249 -> wave251 -> wave255 ->
wave257 -> here). The form works; it only needs the re-run kept as routine.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or an honest bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Both-end bracket-check every relayed READY second (filing <= READY <= squash <= done) before pooling: 16 of this brief's 18 relays pass fully, git10 low-fails as a predecessor carry-over (1887 s before filing, second and sha) and git18 high-fails 90 s past its squash — grade both NIC, never pool them (F1).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the BRIEF-MIRROR second (and the claim second) on every BURST-404 allocation line: git50's BURST404->READY leg is 3888 s, 98.9% of filing->READY, and without the mirror second its wait/work split is NIC — the largest leg on the row is the only unattributable one (F3).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote the span difference (done span minus squash span) before any latency comparison: wave266 allocated cohort is -300 s (87 s - 387 s, all 20 measured), so flips fall 525 s -> 225 s by construction and git50's 420 s is position 7/20, not speed (F2).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Report READY->squash as lander queue, separated from the seat's pre-READY work: git50 2599 s is 86.1% of READY->done and the 16 valid cohort legs fit a 187 s band (2537-2724 s) after a 148 s READY cluster (F4).** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Re-run the landed payload's deferred CHECK count and freshness line on the next wave as a matter of form: 31 dated lines reproduced here for the wave257 payload, as on every prior wave of this seat's chain (F7).** | 4 | 5 | 5 | 4 | **18** |
| 6 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds after READY: none in evidence" + any pre-READY round named — never bare "first-try"; and label the payload's builder sha as a pre-squash role, NIC for bytes (F5, F6).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: bracket-check relayed READY seconds at
both ends against filing decode and squash stamp before any pooling, because
wave266's relay still carries one predecessor second-plus-sha low (git10, 1887 s
pre-filing) and one impossible second high (git18, 90 s post-squash), and a
filing-only check pools the second silently. Rule 2 lands next: it is the only
missing second on the audited row itself and it gates the largest leg (3888 s,
98.9% of filing->READY). Rule 3 is what makes git50's 420 s flip (position 7/20,
span difference -300 s, order equal at 20/20) a position reading instead of a
speed reading. Rule 4 keeps the 2599 s queue leg off the seat's account. Rules
5-6 are cheap hygiene this seat has now run wave after wave.**

### First executable step (follow-up builder row)

Red-first: add a both-end bracket assertion to the relay/audit path — a test that
feeds the git10 shape (READY + sha copied from a predecessor payload, pre-filing)
and the git18 shape (READY 90 s post-squash) and requires both to grade NIC while a
clean relay (git50's shape) pools as a point value; then relay the mirror second on
BURST-404 lines so rule 2's leg splits. No code in this row: this study is the
evidence for that row, and its numbers above are the test fixtures' expected legs.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_261213061432ceef4c, cycle266): 20 allocations with done seconds (git50 done 06:06:17Z, BURST404 04:11:10Z -> mirror -> SEEN+READY 05:15:58Z), sweep window 06:05:43Z-06:07:10Z, probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266); READY shas relayed for git10/git34/git37/git48 only | 2026-12-13 | tool (60d) | E1-E3/E6/E9/E10/E11; wave table; F1, F3 |
| S2 | git replay this session at HEAD `0a7a21b` (2026-12-13): git50 squash `1ac8efcc1689` (parent `d2daec81`, author == committer 2026-12-13T00:59:17-05:00, 1 file +296), blob `8e58100c` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row and each cohort row, 0 refs for the row id, payload builder sha fatal on `cat-file`, all 20 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E5/E7/E8/E11; F1, F2, F4, F5, F6; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave257-landing-1212.md` (squash `1ac8efc`, 2026-12-13): filing/branch decode context at :25, builder sha `19f5d1acc0b5...` at :286-287, deferred CHECK claim 31 at :273-274, freshness claim at :275-278, predecessor-fault form at :171-185 | 2026-12-13 | method (2y) | E1/E4/E7/E10; F1, F6, F7; form |
| S4 | method: git10 predecessor payload — `studies/git10-wave255-landing-1212.md` (squash `edb311b`, 2026-12-13): title line :1 records predecessor t_2612130151474f1cc0 SEEN+READY 03:10:44Z sha `b099be323ab1`, the exact second and sha this brief relays for git10 | 2026-12-13 | method (2y) | E11; F1; wave table † |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-105, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds (:137), READY sha prefix-matches branch head (:139-143) | 2026-12-09 | tool (60d) | E4/E8; F5, F6 |
| S7 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S8 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147` (file last touched `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10/E11; F1 bracket |
| S9 | method: this seat's earlier chain — `studies/git50-wave251-landing-1212.md` (squash `637148c`, 2026-12-13) and `studies/git50-wave249-landing-1212.md` (2026-12-13), the payloads the wave255/wave251 rows audited; deferred-CHECK reproduction lineage used in F7 | 2026-12-13 | method (2y) | chain form; F7 |
| S10 | method: nearest-wave form — `studies/git25-wave263-landing-1212.md` (squash `8ac2eb1`, 2026-12-13): both-ends relay grading and first-executable-step shape at its evidence-table form | 2026-12-13 | method (2y) | form; F1, F5 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E10/E11; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave266-landing-1212.md`
  -> **32** (>= 5, Done-when 1; measured this session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave266-landing-1212.md`
  -> exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, no STALE line
  (measured this session; the pinned `Study date:` line above makes the reference
  deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, measured this session by the checker sub-agent re-running the whole
  suite; this study adds one markdown file and changes no code, no test and no
  module).

## READY

READY: branch `burst/t_261213061432ceef4c`; sha `ca9c5bdf239e53f15c6186310676938995ee013c`
— the commit that first added this file alone (one file +330 lines), 2026-12-13.
CHECK output: brief CHECK **32** >= 5 required; freshness exit 0 `dated=23` no
STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with these
measured outputs, per Done-when 3. The pre-existing `opencode.json` harness edit
present before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git50-wave266-landing-1212.md (new; the only file this row adds).
