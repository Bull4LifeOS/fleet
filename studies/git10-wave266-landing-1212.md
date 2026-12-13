# git10 wave266 landing 1212: auditing my own fill23 row t_261213034211033220 — relayed SEEN+READY 03:10:44Z sha `b099be323ab1` REFUTED (predecessor carry, 1887 s before this row's filing), squash `7820c6b` 05:58:56Z, done 06:06:11Z, READY->done bracket 435-8640 s (naive 10527 s refuted), position 5/20 in squash==done drain, valid READY set 16/20 after both-bounds validation, refill 178 s after probe 2

Study date: 2026-12-13
Seat: git10 · Audited row: t_261213034211033220 (SL-GOAL study git10-wave255-landing-1212 [fill23]; its payload is `studies/git10-wave255-landing-1212.md`) · This (fill20c) row: t_261213061404c3d411
Slug: `git10-wave266-landing-1212.md` · File: `studies/git10-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git10-wave255-landing-1212.md` (squash `7820c6b3b8f68e44e15a2be23a4ea0b23bc18376`, 1 file +364 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git10-wave266-landing-1212.md` -> absent before the first edit to
this file (exit 1); the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent
file exits 2 — that is this row's red, before the file exists to turn it green. No row
landed this slug first (glob `studies/*wave266*` empty this run), so nothing is stood
down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); burst_lander
  landed git rows done 06:05:43Z-06:07:10Z on 2026-12-13, zeroing the 20 allocated
  seats; leader probes 06:08:09Z and 06:11:06Z each OPEN=0, identical zero-set;
  scoped landed >=1289 (cycle266); open >=50 and every-seat >=1 as the restore targets.
- Repo freeze (tier M): HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`
  (committer 2026-12-13T01:16:26-05:00 = 06:16:26Z); the audited squash is an
  ancestor of HEAD (measured this run, exit 0).
- Wall-clock freeze (tier M): 2026-12-13T06:20:36Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled. **V** = validation of a B
READY second against the same row's bounds: filing (D) below and squash (M) above —
outside either bound the relay is impossible for this row.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git10-wave255-landing-1212.md:37-83` and
`studies/git12-wave263-landing-1212.md:37-90`.

- ASKS: audit my own just-landed row t_261213034211033220 (brief: done 06:06:11Z,
  SEEN+READY 03:10:44Z sha `b099be323ab1`) [fill23]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own chain (`git10-wave247` -> `git10-wave255` -> this file),
  not rebuild it. What is new here: (a) the fill20c relay for git10 repeats the
  predecessor-carry fault measured for git12-wave263 — its 03:10:44Z + `b099be323ab1`
  are the *previous* fill21 row's READY (`studies/git10-wave255-landing-1212.md:1,111,135`),
  1887 s before this row's 03:42:11Z filing, so the subject latency is a bracket, not
  the pooled point its predecessor enjoyed; (b) a second, upper-bound fault appears in
  this wave: git18's relayed READY 05:58:28Z passes filing validation but lands 90 s
  *after* its own squash 05:56:58Z — validation needs the squash bound as well as the
  filing bound; (c) the 20-seat drain is still FIFO (squash order == done order 20/20)
  with a tight valid READY->done band 2969-3045 s over the 16 doubly-valid seats, which
  makes the subject's unrankable 435-8640 s bracket the honest outlier, not a speed.
- DATA: (a) brief clocks (B): subject done 06:06:11Z with the refuted relay above; 19
  sibling allocations (17 with SEEN+READY seconds, git4/git5 done only, git18 with an
  after-squash READY); probes 06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289
  cycle266; (b) measured in this clone (M): subject squash `7820c6b3b8f6` (parent
  `fd90348afb85` git8 SL-PLAN rider, committer 2026-12-13T00:58:56-05:00 = 05:58:56Z,
  1 file +364), blob `64f306496aa3` == HEAD blob, ancestor exit 0, artefact
  `b099be323ab1` absent (fatal exit 128), exactly 1 commit names the subject row across
  all refs, 1 names each sibling row, squash window 05:56:58Z-06:03:25Z holds 25
  commits (20 allocated + git3/git6/git8/git7/git1 riders); (c) payload clocks (P):
  READY stanza at `studies/git10-wave255-landing-1212.md:349-360` (branch + follow-up
  artefact sha `ab4b4f1e`, no timestamp, sha object also absent in this clone).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against both D filing and M squash before
  any cohort statistic; (4) wave266 table for the 20 allocated seats with squash stamps
  from git; (5) READY->squash / squash->done split and order comparisons on the
  doubly-valid set only, bracket for the subject; (6) first-try bounded negative
  wave-wide; (7) payload CHECK re-run; (8) sources; (9) ranked lessons;
  (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave266 table
  (20 seats, git squash stamps), subject READY->done bracket 435-8640 s (relayed point
  10527 s refuted by V), READY validation passing 16/20 doubly (17 by filing alone,
  git18 excluded by the squash bound, subject excluded by both relay bounds, git4/git5
  n/p), drain order squash==done 20/20 and valid READY order 16/16, 8 dated sources,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill23 row t_261213034211033220 landed carrying `studies/git10-wave255-landing-1212.md`,
squashed 05:58:56Z and done 06:06:11Z in the 06:05:43Z-06:07:10Z sweep. What note chain
can honestly be reconstructed for it, what is its READY->LANDED latency, was it
first-try, where does it sit in the wave266 drain, and what should the fleet do first?

Answer in its own terms: the relayed READY is refused by validation (E5, V) — it
precedes this row's filing by 1887 s and is its predecessor row's second+sha — so
READY->done is the bracket 435-8640 s between its M squash leg and its D filing leg
(E11); the chain is refused at the hub-note-text legs (E3/E4, NIC) and measured at the
artefact legs (E6-E8, P+M); first-try holds in the bounded sense wave-wide — exactly
one commit names each allocated row and no FIX is relayed for the subject (E9); and
the drain is FIFO by squash into a fixed sweep: squash order == done order 20/20, the
16 doubly-valid READYs non-decreasing along that order with READY->done a tight
2969-3045 s, while the subject — an older fill23 row landing inside a fill25 wave —
cannot be ranked on READY latency at all (F2-F4).

## Evidence table — audited row t_261213034211033220

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:11Z (row-id digits `261213034211`) | D | the row existed from that instant | when git10 claimed it |
| E2 | Brief allocation | the fill23 cycle255 replacement naming `studies/git10-wave255-landing-1212.md` as this seat's file (its header `studies/git10-wave255-landing-1212.md:4-6`); this fill20c cycle266 brief relays the predecessor's READY second+sha for git10 (E5) | P + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p for this row (the brief relays a BURST404 second only for git50) | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102-106`) | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_261213034211033220`; payload stanza (`studies/git10-wave255-landing-1212.md:349-351`) carries branch + follow-up artefact sha `ab4b4f1eb441` and **no timestamp**; the brief-relayed READY second 2026-12-13T03:10:44Z and sha `b099be323ab1` are **refuted for this row**: 1887 s before E1 filing (V-fail), and both values are the predecessor fill21 row t_2612130151474f1cc0's READY (`studies/git10-wave255-landing-1212.md:1,4,111,135`); `b099be323ab1` and `ab4b4f1eb441` are both absent as objects in this clone (`git cat-file` fatal exit 128) | P + B (refuted) + M (code form `burst/supervisor.py:538`) + V | a READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | any point READY second or artefact bytes — hence no READY->done point for the subject |
| E6 | Landed squash | `7820c6b3b8f68e44e15a2be23a4ea0b23bc18376`, parent `fd90348afb8579c16a4065eb754bbca862c8830f` (git8 SL-PLAN rider), committer 2026-12-13T00:58:56-05:00 = 05:58:56Z, 1 file +364 -0 (`studies/git10-wave255-landing-1212.md`); position 5/20 in squash order | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T06:06:11Z (sha `7820c6b` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 435 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `64f306496aa3ae4301c414d94f615ae6521e506c` at `7820c6b` == blob at HEAD for the wave255 file; ancestor of HEAD exit 0; `git log --all -- studies/git10-wave255-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 19 allocated rows (measured this run); this brief relays no FIX for git10; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace (the wave247 payload's own counterexample, `studies/git10-wave255-landing-1212.md:226-228`) |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 34 (payload claimed 34 at `studies/git10-wave255-landing-1212.md:355`); freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 19) | M (re-run this session) | the payload's own numbers survive landing unchanged | anything about the payload's content claims |
| E11 | Latencies | filing->squash 8205 s (D+M point); squash->done 435 s (M+B point); filing->done 8640 s (D+B point); **READY->done bracket 435-8640 s** and READY->squash bracket 0-8205 s (READY bounded by E1 filing below and E6 squash above, the lander landing only READY rows); the brief-relayed point 10527 s is refuted by V (E5) and is never quoted as a latency; the correctly-paired predecessor latency is 1264 s (`studies/git10-wave255-landing-1212.md:135`) | D + B + M + V | every leg is either a point from labelled clocks or an honestly tiered bracket | a payload-stamped READY second — the stanza writes none |

## Wave position — wave266 allocated seats (20 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief, tier D filing from row-id digits. Seats whose
relayed READY fails either V bound are marked INV and contribute no READY statistic;
git4/git5 relay no READY second (n/p). Rows are ordered by done instant, which is also
squash order (20/20, measured). The allocated squashes sit in one 25-commit window
05:56:58Z-06:03:25Z with five riders (git3 `dfc4921`, git6 `9b0cc3c`, git8 `fd90348` =
the subject's parent, git7 `d26c842`, git1 `4eae1c1`), so the parent chain is broken
wherever a rider landed inside the window.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git18 | `e9d15123febd` | 05:56:58Z | 05:58:28Z † | 06:05:43Z | 525 | 435 † |
| 2 | git34 | `15ca4a8856f1` | 05:57:19Z | 05:15:02Z | 06:05:47Z | 508 | 3045 |
| 3 | git44 | `d7ce4ad62ea0` | 05:58:04Z | 05:15:17Z | 06:05:55Z | 471 | 3038 |
| 4 | git43 | `cfbb4166fa89` | 05:58:24Z | 05:15:27Z | 06:05:58Z | 454 | 3031 |
| 5 | git10 | `7820c6b3b8f6` | 05:58:56Z | 03:10:44Z ‡ | 06:06:11Z | 435 | 10527 ‡ |
| 6 | git31 | `d2daec81fbe6` | 05:59:07Z | 05:15:51Z | 06:06:14Z | 427 | 3023 |
| 7 | git50 | `1ac8efcc1689` | 05:59:17Z | 05:15:58Z | 06:06:17Z | 420 | 3019 |
| 8 | git46 | `e9704287e32d` | 05:59:25Z | 05:15:58Z | 06:06:22Z | 417 | 3024 |
| 9 | git36 | `1960b86e89e1` | 05:59:30Z | 05:15:59Z | 06:06:25Z | 415 | 3026 |
| 10 | git41 | `2d888a60a93f` | 05:59:35Z | 05:16:05Z | 06:06:29Z | 414 | 3024 |
| 11 | git38 | `7e40e497c578` | 05:59:41Z | 05:16:14Z | 06:06:31Z | 410 | 3017 |
| 12 | git39 | `09332da86321` | 05:59:46Z | 05:16:16Z | 06:06:34Z | 408 | 3018 |
| 13 | git47 | `f2b07326994f` | 05:59:52Z | 05:16:19Z | 06:06:37Z | 405 | 3018 |
| 14 | git40 | `953d2ca5c8ab` | 06:00:02Z | 05:16:39Z | 06:06:42Z | 400 | 3003 |
| 15 | git37 | `2d3061b11876` | 06:00:26Z | 05:16:43Z | 06:06:46Z | 380 | 3003 |
| 16 | git45 | `d55f286cd3e6` | 06:01:49Z | 05:17:04Z | 06:06:50Z | 301 | 2986 |
| 17 | git48 | `ff141980b6d3` | 06:02:31Z | 05:17:10Z | 06:06:53Z | 262 | 2983 |
| 18 | git49 | `75a2a2edc4b7` | 06:02:54Z | 05:17:30Z | 06:06:59Z | 245 | 2969 |
| 19 | git5 | `313392d92bcc` | 06:03:18Z | n/p | 06:07:07Z | 229 | n/p |
| 20 | git4 | `4ffc79b25431` | 06:03:25Z | n/p | 06:07:10Z | 225 | n/p |

† git18's relayed READY **fails the squash bound and is excluded from every READY
statistic** (V-upper): 05:58:28Z is 90 s after its squash 05:56:58Z, and the lander
lands only READY rows (`superleader/land_gate.py:110-116`), so no READY note for this
row can bear that second. It passes the filing bound (filed 04:47:22Z), which is why
filing-only validation (the wave255/wave263 form) would have admitted it. Its honest
READY is bracketed 04:47:22Z-05:56:58Z; its 435 s is printed only so the exclusion is
auditable.

‡ git10's relayed READY **fails the filing bound and is excluded** (V-lower, E5): it is
the predecessor fill21 row's second (`studies/git10-wave255-landing-1212.md:135`), 1887 s
before this row's filing. The same failure mode in 16/22 seats is measured in
`studies/git12-wave263-landing-1212.md:55-109`. No corrected git10 READY second is
invented here; its bracket is E11.

Derived wave numbers (all stdlib, this run): allocated squash span **387 s**
(05:56:58Z-06:03:25Z), allocated done span **87 s** (06:05:43Z-06:07:10Z), span
difference **-300 s**; doubly-valid READY span **148 s** over 16 seats
(05:15:02Z-05:17:30Z) — a +239 s expansion into squash, then -300 s into done. Lags
fall 525 -> 225 s (endpoints, exactly the span difference), monotonically
non-increasing in done order. Squash order == done order 20/20 measured; doubly-valid
READY order preserved 16/16 (git10/git18 excluded by V, git4/git5 n/p). Doubly-valid
READY->done ranges **2969 s (git49) to 3045 s (git34)**; READY->squash ranges
2537-2724 s. Refill: last allocated done 06:07:10Z -> probe 1 06:08:09Z (59 s, OPEN=0)
-> probe 2 06:11:06Z (177 s gap, OPEN=0; 236 s after the last allocated done) -> this
row filed 2026-12-13T06:14:04Z (D) = 178 s after probe 2, 414 s after the last
allocated done.

## Findings

**F1 — The subject's relayed READY is its predecessor's, refuted by the filing bound.**
The fill20c brief relays SEEN+READY 03:10:44Z sha `b099be323ab1` for git10. That pair
is documented in the landed payload as the fill21 predecessor t_2612130151474f1cc0's
READY (`studies/git10-wave255-landing-1212.md:1,111,135`, where it correctly pairs to
1264 s). For t_261213034211033220, filed 03:42:11Z (E1), the second precedes existence
by 1887 s; the sha is absent in this clone (exit 128) and absent from the payload bytes
(E5). Averaged in, this one stale leg would stretch the wave's READY->done range from
a 76 s valid band (2969-3045 s) to a false 7558 s band (2969-10527 s) — the wave255
git32 trap (`studies/git10-wave255-landing-1212.md:192-198`) repeated on this seat,
now in the subject's own relay.

**F2 — Validation needs both bounds: git18 fails the squash bound its filing passes.**
git18's 05:58:28Z READY is after its 04:47:22Z filing, so filing-only validation
admits it — yet it sits 90 s after its 05:56:58Z squash, an instant at which the row
was already landed. The gate lands only on a READY (`superleader/land_gate.py:110-116`),
so the relay cannot be this row's READY second. With git18 excluded by the upper
bound, git10 by the lower, and git4/git5 relaying none, the honest denominator for
every READY series in wave266 is **16, not 20** — and that denominator must travel
with the number, as in wave255 (21, not 23) and wave263 (6, not 22).

**F3 — The drain is FIFO into a fixed sweep, with a +239 s expansion into squash.**
Squash order == done order 20/20 and the 16 doubly-valid READYs are non-decreasing
along it (16/16). Their 148 s READY span expands to a 387 s squash span (all 20), then
compresses to an 87 s done span; lags fall 525 -> 225 s endpoint-to-endpoint. As in
wave255 F4, the -300 s squash->done span difference is endpoint plumbing (done span
minus squash span), not a sweep constant — its READY->squash leg here is an expansion
(+239 s over the valid set), the opposite sign from wave247's -109 s. Quote the legs,
never the bare difference.

**F4 — The subject cannot be ranked: bracket 435-8640 s, and an older cohort.**
The 16 valid seats were filed 04:47-04:55Z and READY 05:15-05:17Z; the subject was
filed 03:42:11Z (fill23, cycle255) and landed two cycles later. Its filing->squash
8205 s therefore mixes a long, unobserved pre-READY build leg with the lander queue
the valid seats measure at 2537-2724 s. Its squash->done leg is a point (435 s,
inside the wave's 225-525 s lag range, position 5/20), but READY->done is only the
bracket 435-8640 s (E11). Any ranking of git10's "speed" in wave266 from the relayed
10527 s, or from the bracket's midpoint, would be invented.

**F5 — Payload CHECK reproduces, first-try bounded, refill 178 s (E9/E10).**
Re-running the landed wave255 artefact's named commands on its landed blob:
`grep -cE` = 34 = claimed 34 (`studies/git10-wave255-landing-1212.md:355`); freshness
`dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 19. First-try:
exactly one commit names each allocated row and no FIX is relayed for the subject —
bounded form only (E9). On refill: probe 2 (06:11:06Z, OPEN=0) -> this row filed
06:14:04Z (D) is 178 s, joining the 170-190 s band of wave247's fill21 row (172 s),
wave255's git10 fill23 row (181 s) and git12's wave255 row (182 s)
(`studies/git10-wave255-landing-1212.md:237-239`) — four rows now in band across three
cycles.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a stale/queue artefact being read as seat speed), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against both bounds of its own row — D filing below, M squash above — keyed by row id, never carried from the seat's prior row: outside either bound, exclude by name, print the reason, carry the smaller denominator (16, not 20, here). git10's relay precedes filing by 1887 s; git18's follows its squash by 90 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash and quote both legs before any pooled total or rank: the valid wave266 band is READY->squash 2537-2724 s + squash->done 245-508 s = 2969-3045 s pooled only inside that set — the subject's pooled form is a bracket (435-8640 s), never its refuted relay (10527 s).** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Quote drain order, sweep epoch and leg spans before any latency: squash==done order (20/20 here), doubly-valid READY order (16/16), READY->squash span (+239 s expansion here, -109 s in wave247) and squash->done difference (-300 s here, -137 s in wave247/wave255) — never a bare span difference as a law.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Write the READY second and builder sha in the payload READY stanza as well as relaying them on the brief, keyed by row id: this subject's stanza (`studies/git10-wave255-landing-1212.md:349-351`) stamps no time, and the brief relay filled the gap with the predecessor row's values.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (20/20) and no FIX relayed, with the hub-note qualifier stated; quote refill beside it (178 s here, fourth row in the 170-190 s band).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rules 1 and 2 tied (20/20) — DO THIS FIRST: validate the relayed READY
second against both of its own row's bounds, then split at the squash.** Rule 1 wins
on falsification cost: wave266 carries one fault of each kind — a predecessor carry
below filing (git10, -1887 s) and an impossible after-squash second (git18, +90 s) —
and each silently poisons every mean, range and rank it joins (valid READY->done
band 76 s wide; 7558 s with the subject's stale leg averaged in). The check costs two
subtractions the brief generator already has the inputs for (row-id digits, squash
committer second). Rule 2 ties it because the subject is the seat where pooling does
most damage: its queue leg is unobservable (bracket 0-8205 s) while its flip leg is a
clean point (435 s) — no pooled number is true of either owner. Rule 3 stops the
repeated span-difference being quoted as a sweep constant when its READY->squash leg
flips sign between waves. Rule 4 closes the payload-tier gap that let a stale relay
stand in for a missing stamp. Rule 5 keeps "first-try" honest at git tier.

First executable step (rules 1-2, as their own builder row — no code in this study row):
in the allocation/brief generator and the landing-study template, (a) compare each
relayed `SEEN+READY` second to the row-id filing decode and to the squash committer
second; on failure print the row with `READY INVALID (precedes filing by N s)` or
`READY INVALID (after squash by N s)` and a corrected relay or explicit NIC (the
git4/git5 shape), never the stale second; (b) require per-seat queue/flip/total
triples with the squash committer second, never a pooled READY->done alone. Check:
the brief CHECK, the freshness tool and `python3 -m pytest -q` green on that row,
plus fixture rows failing each bound. No new cap: a validation and a label, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_261213061404c3d411): sweep done 06:05:43Z-06:07:10Z, subject git10 SEEN+READY 03:10:44Z sha `b099be323ab1` done 06:06:11Z, 19 sibling allocations with SEEN+READY/done seconds (git4/git5 done only; git18 05:58:28Z; git50 BURST404 04:11:10Z), probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `0a7a21b`: 20 allocated squashes 05:56:58Z-06:03:25Z in a 25-commit window with git3/git6/git8/git7/git1 riders (subject `7820c6b`, parent `fd90348` git8, committer 05:58:56Z, 1 file +364), blob `64f30649` == HEAD blob, ancestors exit 0, artefacts `b099be323ab1`/`ab4b4f1eb441` fatal (exit 128), exactly 1 commit names the subject row and each sibling row | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F5 |
| S3 | method: the audited row's own landed payload — `studies/git10-wave255-landing-1212.md` (squash `7820c6b`, 2026-12-13): predecessor READY pairing 03:10:44Z -> done 03:31:48Z at lines 1,111,135, READY stanza lines 349-351 (branch + follow-up sha, no timestamp), git32 V-exclusion precedent lines 158-163,192-198, refill band lines 237-239; form reused here | 2026-12-13 | method (2y) | E1/E2/E5/E10/E11; F1, F5 |
| S4 | method: predecessor-carry precedent — `studies/git12-wave263-landing-1212.md` (2026-12-13, squash `0252f00`): 16/22 predecessor-carried READYs refuted by filing, subject bracket form lines 100-125 | 2026-12-13 | method (2y) | E5/E11; F1-F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at lines 102-106, SEEN line 537 / READY line 538 writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-116` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E5 (squash bound); E9; F2, F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; V lower bound; refill filing instants |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |

Dated tally: S1-S8 = 8 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN/READY note texts, E3-E5's n/p
  and bracket cells can be replaced by the true seconds; F1 would then need restating
  as a relay-generation fault rather than a missing-stamp fault — the bracket would
  collapse to the published point inside 435-8640 s.
- If git18's true READY second for its row is later relayed and satisfies both bounds
  (after 04:47:22Z filing, before 05:56:58Z squash), F2's exclusion of that one leg is
  replaced by the corrected value and the valid denominator becomes 17; the
  after-squash reading would stand as a relay fault in this brief only.
- If the builder commit `b099be323ab1` (or the payload's `ab4b4f1eb441`) is recovered
  from a runner reflog or origin, E5's absent leg can be re-measured for squash
  equivalence; the V-refutation of the relay for *this* row is unaffected, since it
  rests on the filing decode, not on object presence.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would
  be refuted and F5 would weaken (the payload's wave247 counterexample warns this
  presentation can hide a brief-proven FIX entirely).
- The 20 wave266 rows are the brief's allocated zeroed seats; the claim that the
  05:56:58Z-06:03:25Z HEAD window carries exactly five riders is a searched-window
  claim (2026-12-13, this session), not a whole-day census: commits outside that
  window could widen spans on a fuller recount, and F3's -300 s would be recomputed,
  not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes
  nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave266-landing-1212.md`
  -> measured below (>= 5 required, Done-when 1; red first was exit 2 on the absent file).
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave266-landing-1212.md`
  -> measured below (exit 0, no STALE line expected).
- Payload re-run (E10/F5): subject artefact CHECK reproduces — `grep -cE` = 34 = claimed 34;
  freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` = claimed 19 (measured this session).
- Derived-number audit (stdlib, this run): subject legs filing->squash 8205 s,
  squash->done 435 s, filing->done 8640 s, READY->done bracket 435-8640 s, relayed
  point 10527 s refuted (1887 s before filing); git18 READY 90 s after squash;
  allocated squash span 387 s; allocated done span 87 s; span difference -300 s;
  doubly-valid READY span 148 s over 16 seats (+239 s into squash); lags 525->225 s
  monotonic; doubly-valid READY->done 2969-3045 s, READY->squash 2537-2724 s;
  squash==done order 20/20, doubly-valid READY order 16/16; refill 59 s/177 s/178 s.
  All match the tables above.
- Identity probes (M): artefacts `b099be323ab1` and `ab4b4f1eb441` absent
  (`git cat-file` exit 128); exactly 1 commit names the subject row across all refs;
  audited squash ancestor of HEAD `0a7a21b` (exit 0); HEAD log window
  05:56:58Z-06:03:25Z on 2026-12-13 contains the 20 allocated squashes plus five
  riders (25 total).
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_261213061404c3d411`; artefact sha = `4e5e5b44b2bb21f7fa9cdfd9d96feac090d1d60b`
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git10-wave266-landing-1212.md` added by this row. CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave266-landing-1212.md` = 30
>= 5 required (checker-run this session); freshness
`python3 tools/study_freshness_check.py studies/git10-wave266-landing-1212.md` exit 0
(`dated=16 oldest=2026-12-09 reference=2026-12-13`; checker-run this session); full
suite `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 204.35s
(checker-run this session, exit 0; last line carried on the RESULT line).

## FILES

- studies/git10-wave266-landing-1212.md (new; the only file this row adds)
