# git38 wave266 landing 1212: auditing my own fill25 row t_26121304474077e869 — SEEN+READY 05:16:14Z (exact, no sha relayed for git38), squash `7e40e497` 05:59:41Z, done 06:06:31Z — READY->done 3017 s as a point (2607 s READY->squash + 410 s squash->done), filed->done 4731 s with 36.2% pre-READY, position 11 of 20 in squash = done order, READY order identical modulo quarantined git10/git18 and one tie, squash span 387 s vs done span 87 s

Study date: 2026-12-13
Seat: git38 · Audited row: t_26121304474077e869 (SL-GOAL fill25 study row, cycle259
replacement; its payload is `studies/git38-wave259-landing-1212.md`) · This (fill20c)
row: t_2612130614133f60bf
Slug: `git38-wave266-landing-1212.md` · File: `studies/git38-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave259-landing-1212.md` (squash
`7e40e497c5783d520def25b1efa0d568db8320e4`, 1 file +307 -0)

## Stand-down (Done-when 0, measured 2026-12-13)

`test -e studies/git38-wave266-landing-1212.md` -> ABSENT before this row's first write;
no `wave266` slug exists in `studies/` for any seat (measured this run); brief CHECK red
before the write (grep exit 2, file absent). No `git log --all` commit touches this slug.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements for the seats
  zeroed by the 06:05-06:07Z sweep wave); burst_lander done window
  06:05:43Z-06:07:10Z, leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z
  each OPEN=0 (identical zero-set), scoped landed >=1289 (cycle266). This worktree
  branch is `burst/t_2612130614133f60bf` at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`, committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z (tier M).
- Repo freeze (tier M): HEAD `0a7a21b` (above); the audited squash `7e40e497` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:22:43Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:7-8`, and `notes_of`
drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled. Tier **B~** here: an allocation line
relays some READY facts but not others (git38: the READY second exact, no sha), and
git4/git5 relay no READY second at all — those cells are bracketed, never point-valued.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: only
`tools/study_freshness_check.py` exists), so this 5-part note ships inside the row's
only file, as in `studies/git38-wave259-landing-1212.md:46-92`.

- ASKS: audit my own just-landed fill25 row t_26121304474077e869 (brief: SEEN+READY
  05:16:14Z, done 06:06:31Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave266 sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave255 payload -> wave259 payload -> this
  file) instead of rebuilding the method. What is new here: (a) the 20 allocated
  squashes sit in one 25-commit slice (20 allocated + 5 named interleaves), squash
  order == done order exactly, git38 11 of 20 in both; (b) unlike wave259's bimodal
  cohorts, the 16 ordering-valid READYs form one 148 s cluster (05:15:02Z-05:17:30Z)
  whose READY->done runs 2969-3045 s (median 3018.5 s) across fill25/fill10b/fill7e
  alike — cohort is unreadable there because READY, not the seat, sets the clock;
  (c) the decode check now fails twice in new ways: git10's relayed READY predates its
  filing by 1887 s and git18's relayed READY lands 90 s *after* its squash; (d) the
  payload sha still does not join (absent in-clone) but its claimed +307 lines now
  matches the squash exactly, unlike wave259's 2-line mismatch.
- DATA: (a) brief clocks (B/B~): audited row SEEN+READY 05:16:14Z with no READY sha on
  the git38 line (sha relayed for git10 `b099be323ab1`, git34 `36a103796c1d`, git37
  `2bdcc9adc5e1`, git48 `beb3066d4307` of the 20), done 06:06:31Z; the other 19
  allocations' done seconds and READY seconds tabled below; sweep done window
  06:05:43Z-06:07:10Z; probes 06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289
  cycle266; (b) measured in this clone (M): squash `7e40e497` (parent `2d888a60`
  git41, tree `6f73374d`, author == committer, both 2026-12-13T00:59:41-05:00 =
  2026-12-13T05:59:41Z, 1 file +307), blob `4ccf625a` at `7e40e497` == blob at HEAD
  (0-line diff, ancestor exit 0), slice `068963b1..4ffc79b2` (parent of first allocated
  squash `e9d15123` .. last allocated `4ffc79b2`) = exactly 25 commits, all 4 relayed
  shas and the payload sha `fd6f88e7...` fatal to `git cat-file` (rc 128), subject
  branch absent local; (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY
  writers, `superleader/land_gate.py:110` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave266 table for the 20 allocated seats in squash order with quarantine flags,
  span differences and order identity; (4) chain decomposition (filed / READY /
  squash / done, shares named); (5) first-try bounded negative graded as in wave259;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave266 table
  (20 seats, squash == done order, span difference -300 s), chain legs point-valued
  (1714 s / 2607 s / 410 s; READY->done 3017 s), FIX verdict bounded, decode failures
  (git10, git18) and the git46/git50 tie named with proof, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill25 row t_26121304474077e869 (the wave259 study payload) reached SEEN+READY at
05:16:14Z and flipped done at 06:06:31Z in the 06:05-06:07Z sweep. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 20-seat sweep, and what should the
fleet do first?

Answer in its own terms: READY->done is 3017 s as a *point value* for git38 (this brief
relays its READY second exact, and git38's ordering is valid), split 2607 s
READY->squash (86.4%, of which 2444 s is wait for the sweep's first allocated squash
at 05:56:58Z and 163 s is position) + 410 s squash->done; 36.2% of filed->done
(1714 s of 4731 s) is pre-READY whose claim/work split is NIC; squash order = done
order over all 20, and = READY order over the 16 ordering-valid seats except one exact
tie (git46/git50 both 05:15:58Z) — git38 is 11 of 20 in squash and done order; its
410 s lag sits inside a wave whose lags fall 525 s -> 225 s by span compression
(squash span 387 s, done span 87 s, difference -300 s); the 16 valid READYs
(05:15:02Z-05:17:30Z) all give READY->done 2969-3045 s (median 3018.5 s) regardless
of cohort, so git38's 3017 s is sweep arithmetic (its READY second is 10th of the
16 in a 148 s cluster), not a seat reading; and there is no FIX round in evidence —
one squash names the row (E8). Two relayed READYs (git10, git18) fail the decode/order
check and are quarantined before any pooled statistic (E9/F3).

## Evidence table — audited row t_26121304474077e869

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:40Z (row-id digits `261213044740`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR/AGENT-PULSE leg | no carrier in this clone: board gitignored (`.gitignore:7-8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no claim second and no BURST/MIRROR/PULSE note for git38 (git50's BURST404 leg on its own line is git50's, not git38's); subject branch `burst/t_26121304474077e869` absent local (measured, empty) | NIC + B (absence) | the seat claimed it between filing and SEEN+READY, by construction | any 404/mirror/pulse leg; the claim/work split of the 1714 s pre-READY leg |
| E3 | SEEN + READY at / sha | 05:16:14Z exact (no `~`), no sha relayed on the git38 allocation line (sha relayed for 4 of the 20: git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`; all 4 absent in-clone, `git cat-file -t` rc 128 each, measured) | B (at) + M (code form, sha absence) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha `[:12]` at `:538`); a fused second is that code's normal shape, so READY->done is a point value for git38 | the READY sha from the brief; the builder tip's bytes (E4) |
| E4 | Builder commits | payload READY stanza (`studies/git38-wave259-landing-1212.md:301`, tier P): first-add sha `fd6f88e7869ca8a5b77a4884cd1a19ac769b87c0`, "the commit that first added this file alone (one file +307 lines)" — and the landed squash carries exactly +307 lines (E5, M), so the wave259 count mismatch does not recur | P + M (absence) | at least one builder commit existed before READY and named itself in the payload, with a line count the squash confirms | that sha's bytes or parentage: `git cat-file -t fd6f88e7...` is fatal (rc 128) in this clone, and no hub sha is relayed on the git38 line to join it against (E3) |
| E5 | Landed squash | `7e40e497c5783d520def25b1efa0d568db8320e4`, parent `2d888a60a93f` (git41), tree `6f73374d`, author == committer, both 2026-12-13T00:59:41-05:00 = 2026-12-13T05:59:41Z, 1 file +307 -0 (`studies/git38-wave259-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in the stream names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | squash `7e40e497`, at 06:06:31Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 410 s | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `4ccf625a4662624c6a7e99348e9fd31cb3f1e843` at `7e40e497` == blob at HEAD for the wave259 file; `git diff 7e40e497..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against the builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly one landing squash names the row in the HEAD stream and exactly one `--all --grep` hit names the row id (measured); this brief relays no BURST and no FIX for git38; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Wave stream is a 25-commit slice; two READY relays fail order, one tie, two unrelayed | `git log 068963b1..4ffc79b2` (parent of first allocated squash `e9d15123` git18 = `068963b1`, Feed filing, 2026-12-13T00:46:54-05:00 = 05:46:54Z) yields exactly 25 commits: the 20 allocated squashes plus 5 interleaves (git3 `dfc4921c` 05:57:34Z, git6 `9b0cc3c2` 05:58:36Z, git8 `fd90348a` 05:58:45Z, git7 `d26c8425` 05:59:56Z, git1 `4eae1c11` 06:03:10Z). Of 18 relayed READY seconds, 16 pass READY >= filed AND READY <= squash; git10 fails the first (READY 03:10:44Z is 1887 s before its filing 03:42:11Z, D) and git18 fails the second (READY 05:58:28Z is 90 s after its squash 05:56:58Z, M); git46/git50 tie at 05:15:58Z; git4/git5 relay no READY second | M + D + B | the allocated twenty sit in one measured slice whose 5 extras are named, so positions are stream positions, not subset guesses; the two failing relays are quarantinable before any statistic; the 16 valid READYs form one 148 s cluster | git10's and git18's true READY seconds (NIC — bracket only: filed..squash for git10, [filed, squash] with the relayed second outside it for git18); git4/git5 READY->done legs (NIC, B~) |
| E10 | Payload internal clocks | wave259 payload freezes: HEAD committer 2026-12-13T04:44:37Z, wall freeze 2026-12-13T05:05:52Z (`studies/git38-wave259-landing-1212.md:24-32`, tier P) | P + B + M | READY 05:16:14Z is 622 s after the payload's wall freeze and squash 05:59:41Z is a further 2607 s on: the payload's own clocks and the hub clocks are monotonic with this row's READY second between writing and landing | the builder's bench seconds inside 05:16:14Z (the SEEN note text is NIC, E2/E3) |
| E11 | Chain latencies | filed->READY 1714 s (28m34s); READY->squash 2607 s (43m27s) = 2444 s wait-to-first-squash + 163 s position; squash->done 410 s; READY->done 3017 s (50m17s); filed->squash 4321 s; filed->done 4731 s (78m51s) | D + B + M | every leg is a point value (filed decoded, READY relayed exact, squash measured, done relayed); pre-READY share 36.2%, READY->squash share of READY->done 86.4% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill20c row) | done 06:06:31Z -> probe 2026-12-13T06:08:09Z (98 s, OPEN=0) -> probe 2026-12-13T06:11:06Z (275 s after done, 177 s after probe 1, OPEN=0) -> this row filed 2026-12-13T06:14:13Z (D, row-id digits `261213061413`) = 462 s after done, 187 s after probe 2 | B + D | the fill20c wave was filed 187 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave266 allocated seats (20 seats, one 25-commit stream slice)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY seconds
(18 relayed: 16 ordering-valid, 2 quarantined `*`, 1 tie; git4/git5 none relayed) and
`done_at` from this brief, tier D filing where used. Latencies are stdlib `datetime`
arithmetic recomputed this run, never inherited. Squash order and done order are
identical over all 20. The slice `068963b1..4ffc79b2` holds the 20 allocated squashes
plus 5 interleaves (E9): git3 `dfc4921c` between git34 and git44, git6 `9b0cc3c2` and
git8 `fd90348a` between git43 and git10, git7 `d26c8425` between git47 and git40,
git1 `4eae1c11` between git49 and git5. Git38 is allocated position 11 of 20 and
stream position 14 of 25.

| Pos | Seat | Cohort | Squash | Squash UTC (M) | READY (B) | done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git18 | fill25 | `e9d15123febd` | 05:56:58Z | 05:58:28Z *after squash* | 06:05:43Z | 525 | 435 * |
| 2 | git34 | fill10b | `15ca4a8856f1` | 05:57:19Z | 05:15:02Z sha `36a103796c1d` | 06:05:47Z | 508 | 3045 |
| 3 | git44 | fill25 | `d7ce4ad62ea0` | 05:58:04Z | 05:15:17Z | 06:05:55Z | 471 | 3038 |
| 4 | git43 | fill10b | `cfbb4166fa89` | 05:58:24Z | 05:15:27Z | 06:05:58Z | 454 | 3031 |
| 5 | git10 | fill23 | `7820c6b3b8f6` | 05:58:56Z | 03:10:44Z *pre-filing* sha `b099be323ab1` | 06:06:11Z | 435 | 10527 * |
| 6 | git31 | fill25 | `d2daec81fbe6` | 05:59:07Z | 05:15:51Z | 06:06:14Z | 427 | 3023 |
| 7 | git50 | fill7e | `1ac8efcc1689` | 05:59:17Z | 05:15:58Z (tie) | 06:06:17Z | 420 | 3019 |
| 8 | git46 | fill25 | `e9704287e32d` | 05:59:25Z | 05:15:58Z (tie) | 06:06:22Z | 417 | 3024 |
| 9 | git36 | fill25 | `1960b86e89e1` | 05:59:30Z | 05:15:59Z | 06:06:25Z | 415 | 3026 |
| 10 | git41 | fill25 | `2d888a60a93f` | 05:59:35Z | 05:16:05Z | 06:06:29Z | 414 | 3024 |
| 11 | git38 | fill25 | `7e40e497c578` | 05:59:41Z | 05:16:14Z | 06:06:31Z | 410 | 3017 |
| 12 | git39 | fill25 | `09332da86321` | 05:59:46Z | 05:16:16Z | 06:06:34Z | 408 | 3018 |
| 13 | git47 | fill25 | `f2b07326994f` | 05:59:52Z | 05:16:19Z | 06:06:37Z | 405 | 3018 |
| 14 | git40 | fill25 | `953d2ca5c8ab` | 06:00:02Z | 05:16:39Z | 06:06:42Z | 400 | 3003 |
| 15 | git37 | fill10b | `2d3061b11876` | 06:00:26Z | 05:16:43Z sha `2bdcc9adc5e1` | 06:06:46Z | 380 | 3003 |
| 16 | git45 | fill25 | `d55f286cd3e6` | 06:01:49Z | 05:17:04Z | 06:06:50Z | 301 | 2986 |
| 17 | git48 | fill10b | `ff141980b6d3` | 06:02:31Z | 05:17:10Z sha `beb3066d4307` | 06:06:53Z | 262 | 2983 |
| 18 | git49 | fill25 | `75a2a2edc4b7` | 06:02:54Z | 05:17:30Z | 06:06:59Z | 245 | 2969 |
| 19 | git5 | SL-F | `313392d92bcc` | 06:03:18Z | — none relayed | 06:07:07Z | 229 | NIC |
| 20 | git4 | SL-E | `4ffc79b25431` | 06:03:25Z | — none relayed | 06:07:10Z | 225 | NIC |

Derived wave numbers (all stdlib, this run): allocated squash span **387 s**
(05:56:58Z-06:03:25Z), allocated done span **87 s** (06:05:43Z-06:07:10Z, the brief's
sweep window), span difference (done minus squash) **-300 s**; lags fall 525 s -> 225 s
across allocated positions 1-20. The 16 ordering-valid READYs span **148 s**
(05:15:02Z-05:17:30Z: git34..git49 of the central cluster) and give READY->done
2969-3045 s, median 3018.5 s — fill25 (11 seats, median 3018 s), fill10b (4 seats,
median 3017 s) and fill7e (1 seat, 3019 s) are indistinguishable there. READY->squash
for the 16 runs 2577-2645 s in the same arithmetic. Git38's 3017 s is 2444 s wait for
the first squash + 163 s position + 410 s lag because its READY second (05:16:14Z)
is 10th of the 16 in a cluster that READY'd 2444 s before the sweep started: a
sweep-membership reading, not a seat-speed reading (F2). The two `*` rows are
quarantined from every pooled figure above (F3).

## Findings

**F1 — READY->done 3017 s is a point value, and 86.4% of it sits before the squash.**
READY second (05:16:14Z, B exact, ordering-valid for git38), done second (06:06:31Z,
B) and the squash stamp (05:59:41Z, M) are all pinned, so the split 2607 s + 410 s is
exact arithmetic, not a bracket. Quoting the 410 s squash->done leg as "the landing
wait" would understate the post-READY leg by 2607 s; quoting 3017 s without the split
would hide that the wait is 2444 s of sweep-start + 163 s of position (E11, wave table).

**F2 — No bimodality this wave: the 16 valid READYs are one 148 s cluster, so READY->done
2969-3045 s describes the sweep, not cohorts or seats.** Wave259 split into two READY
cohorts 420 s apart with medians 828 s apart; wave266's valid READYs all land in
05:15:02Z-05:17:30Z across three cohorts (fill25 11, fill10b 4, fill7e 1) with medians
3018 / 3017 / 3019 s. Git38's 3017 s is 1.5 s under its cluster median purely because
its READY second sits mid-cluster. Any cross-seat speed comparison inside the cluster
is wrong by construction even though every clock is exact; the informative numbers are
the span decomposition (squash 387 s, done 87 s, difference -300 s) and the lag fall.
Quoting a pooled median without first quarantining E9's two failures would instead
mix in 435 s and 10527 s phantoms (F3).

**F3 — The pre-READY leg is 36.2% of filed->done and still carrier-less; two sibling
READY relays fail order checks in opposite directions.** Filed->done is 4731 s; 1714 s
elapsed before the SEEN+READY second, with no claim second and no
BURST-404/BRIEF-MIRROR/AGENT-PULSE leg relayed or present for git38 (E2); the payload's
own wall freeze (05:05:52Z, E10) proves at least the last 622 s of that leg is bench
work after writing began. In the same table git10's relayed READY (03:10:44Z) predates
its filing (03:42:11Z) by 1887 s and git18's relayed READY (05:58:28Z) follows its
squash (05:56:58Z) by 90 s — a stale relay and an impossible order, neither fixable from
this clone. Both are bracket-only (E9); a headline READY->done range over all 18
relayed seconds (435-10527 s) would be two artefacts and no measurement.

**F4 — The sha join is still the weak leg: 4 of 20 relayed, 0 of 4 in-clone, git38's
payload sha absent — but the line-count join now agrees.** This brief relays a sha for
git10 (`b099be323ab1`), git34 (`36a103796c1d`), git37 (`2bdcc9adc5e1`) and git48
(`beb3066d4307`) and not for git38, while the payload's own READY sha `fd6f88e7...` is
fatal to `git cat-file` (E4). The one improvement over wave259: the payload's claimed
"+307 lines" now equals the squash's +307 (M), where wave259 claimed +304 against +306.
The only provable join remains row id -> squash `7e40e497` (M). A reader joining by sha
alone fails five times over here; joining by row id + squash succeeds.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in
evidence.** Exactly one squash names this row in the stream slice and one `--all
--grep` hit names the row id (E8), the gate's newest-READY rule means the landed
READY is the 05:16:14Z one with SEEN fused before it and no FIX after it in any
relayed evidence (`superleader/land_gate.py:110` `decide()`), and this brief narrates
no failure leg for git38. "First-try in evidence, claim leg NIC" is provable; bare
"first-try" is not (E2).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/ties/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quarantine order-failing READY relays before any pooled claim (READY >= filed and READY <= squash, per relayed second): wave266 fails 2 of 18 in opposite directions (git10 READY 1887 s pre-filing; git18 READY 90 s post-squash) — bracket both as filed..squash, name the tie (git46/git50 05:15:58Z) and the two unrelayed (git4/git5), and pool only the 16 that pass.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Decompose by sweep before any seat claim: the 16 valid READYs are one 148 s cluster giving READY->done 2969-3045 s (median 3018.5 s) across fill25/fill10b/fill7e alike; quote spans (squash 387 s, done 87 s, difference -300 s) and the lag fall (525 s -> 225 s). Git38's 3017 s = 2444 s wait-to-first-squash + 163 s position + 410 s lag.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Relay the READY sha beside the second on every allocation line: this brief relays a sha for only 4 of 20 seats (0 of 4 present in-clone) and none for git38, whose payload sha `fd6f88e7...` is absent in-clone — leaving row id + squash as the only join (the +307 line count now agrees).** | 5 | 5 | 3 | 5 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (36.2% here, filed->READY 1714 s of 4731 s), and name its claim/BURST/mirror split NIC until a claim second is relayed.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + squash/FIX counts in evidence — and state slice completeness from the parent..last count (here exactly 25: 20 allocated + 5 named interleaves git3/git6/git8/git7/git1), never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: run the two-sided order check
(READY >= filed, READY <= squash) at brief-writing time and quarantine the failures
as brackets before pooling, because wave266's two failures (git10 -1887 s, git18
+90 s) would otherwise poison every range and median computed from the table, while
the 16 passing relays are exactly what make rule 2's clean 148 s cluster readable.**
Rule 2 lands next: with span difference -300 s and all valid READYs inside 148 s,
git38's 3017 s and 410 s lag are sweep arithmetic, not seat readings. Rule 3 restores
the payload-to-hub sha join (0 of 4 relayed shas present in-clone here). Rule 4 keeps
the 36.2% pre-READY share visible. Rule 5 stops "first-try" overstating a chain whose
claim leg is not in the clone, and credits the verified 25-commit slice completeness
(20 allocated + 5 interleaves named seat-for-seat).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_2612130614133f60bf, cycle266): 20 allocations with done seconds (git38 SEEN+READY 05:16:14Z, done 06:06:31Z; sha relayed only for git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`), sweep done window 06:05:43Z-06:07:10Z, probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266), READY-remainder list (30 claimed READY incl. second rows) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E9/E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `0a7a21b`: 20 allocated squashes in the `068963b1..4ffc79b2` slice (git38 `7e40e497c5783d520def25b1efa0d568db8320e4`, parent `2d888a60a93f`, tree `6f73374d`, 1 file +307), slice = exactly 25 commits (5 interleaves named), blob `4ccf625a` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row, payload sha `fd6f88e7...` and all 4 relayed shas fatal/absent, subject branch absent local | 2026-12-13 | tool (60d) | E3/E4/E5/E7/E8/E9; wave table; F1, F3, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave259-landing-1212.md` (squash `7e40e497`, 2026-12-13 UTC): header clocks lines 24-32, READY stanza line 301 naming first-add sha `fd6f88e7...` (+307 claimed) | 2026-12-13 | method (2y) | E4/E10; F3, F4 |
| S4 | method: the seat chain before it — `studies/git38-wave255-landing-1212.md` and the wave259 bimodal-cohort reading quoted at `studies/git38-wave259-landing-1212.md:69-92,192-208` (fill23 median 2022 s vs fill22b 1194 s there; one 148 s cluster here) | 2026-12-13 | method (2y) | E9/F2 contrast |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` :102-106, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E2/E3; F3, F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` and `studies/ready-to-landed-wait-1210.md` (2026-12-10 committer clock) | 2026-12-10 | method (2y) | E3/E9/E11 classing; F1 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave266-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session, red exit 2 before the write).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave266-landing-1212.md` -> exit 0, `dated=15 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; studies are not collected by `pytest.ini` testpaths, and this study adds one markdown file and changes no code, no test and no module). Independently re-run by the checker sub-agent: same counts, exit 0.

## READY

READY: branch `burst/t_2612130614133f60bf`; sha `3229f871a606ce99c999fec7448af74df55828db` — the commit that first added this file alone (one file +286 lines); this follow-up commit restates that sha in this stanza. CHECK output: brief CHECK **25** >= 5 required; freshness exit 0 `dated=15 oldest=2026-12-09` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0), re-run independently by the checker with the same counts. The pre-existing `opencode.json` harness edit (model config, present before this row's first edit) is left uncommitted and unstaged.

## FILES

- studies/git38-wave266-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness edit present before this row's
  first edit, left uncommitted (never staged by this row).
