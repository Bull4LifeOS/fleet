# git35 wave263 landing 1212: auditing my own fill25 row t_261213044737377d65 (the wave259 study) — filed 04:47:37Z (D), relayed SEEN+READY 03:57:05Z REJECTED (3032 s before filing; it is predecessor t_261213034232478df8's second), landed commit `ba6181b` 05:27:18Z (M), done 05:36:14Z (B); READY->LANDED is a bracket [0, 2381] s not a point, position 11 of 22 in commit and flip order, and the wave263 relay census regressed from wave259's 25/25 to 6/22 passing decode

Study date: 2026-12-13
Seat: git35 · Audited row: t_261213044737377d65 (SL-GOAL fill25 study row, cycle259
replacement; its payload is `studies/git35-wave259-landing-1212.md`; this cycle263
brief labels the git35 line `[fill23]` — see E4/E10) · This (fill22c) row:
t_261213054437cb080d
Slug: `git35-wave263-landing-1212.md` · File: `studies/git35-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave259-landing-1212.md` (landed
commit `ba6181b50801a56436da0a0996ae5fdcd9daaf5a`, 1 file +315 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git35-wave263-landing-1212.md` -> No such file or directory (exit 2)
before this row's first write; `git log --all --oneline --
studies/git35-wave263-landing-1212.md` -> 0 lines. No row landed this slug first,
so nothing is stood down and this file is written. The pre-existing harness
`opencode.json` modification in this worktree is left unstaged and uncommitted
(only this studies file is added; see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements); the
  burst_lander landed git rows with `done_at` 05:34:45Z-05:37:33Z (2026-12-13 UTC),
  zeroing twenty-two seats (git11, git12, git13, git14, git15, git16, git17, git19,
  git20, git22, git23, git24, git25, git26, git27, git28, git29, git30, git32,
  git33, git35, git42); leader probes 05:38:20Z and 05:41:04Z identical zero-set
  (OPEN=0 each); scoped landed >=1264 (cycle263). This worktree HEAD is
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, committer 2026-12-13T05:46:54Z (tier M).
- Repo freeze (tier M): HEAD `068963b` (above); the audited landed commit `ba6181b`
  is an ancestor of HEAD (blob equality E8, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:50:24Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC,
`tests/test_fill23_claim_to_land_1210.py` definitions).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `ls` exit 2;
`tools/study_freshness_check.py` is the only file in `tools/`), so this 5-part note
ships inside the row's only file, as in `studies/git35-wave259-landing-1212.md:41-45`.

- ASKS: audit my own just-landed fill25 row t_261213044737377d65 (brief: done
  05:36:14Z, SEEN+READY 03:57:05Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place among the
  allocated wave263 seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers — test every relayed READY second against its row's filing, because
  wave259 showed the relay can carry a predecessor's second.
- BEST: extend this seat's own audit chain (wave255 payload -> wave259 payload ->
  this file) and the tier/span method, instead of rebuilding them. What is new
  here: (a) the relayed READY second FAILS decode this time (-3032 s) — the fault
  wave259 measured fixed at 25/25 is back at 6/22 fleet-wide on this allocation;
  (b) the failing seconds are provably seat-keyed stale copies (10 exact matches
  to wave259's own table, 2 stale builder shas), not random clock noise;
  (c) git35's READY->LANDED is therefore a bracket, and the six passing rows show
  what a point looks like (874-932 s).
- DATA: (a) brief clocks (B): audited row done 05:36:14Z, SEEN+READY 03:57:05Z
  (labelled `[fill23]`, no sha on the git35 line; git11/git12/git16/git20/git23
  lines relay a sha); sweep window 05:34:45Z-05:37:33Z; probes 05:38:20Z/
  05:41:04Z OPEN=0; scoped landed >=1264 cycle263; (b) measured in this clone
  (M): landed commit `ba6181b50801` (parent `1913b88bf8ce`, author == committer,
  both 2026-12-13T00:27:18-05:00 = 05:27:18Z, 1 file +315), blob `622519252e1a`
  at `ba6181b` == blob at HEAD, exactly 1 `--all --grep` hit per allocated row
  (22/22), five relayed builder shas absent as objects (`git cat-file -t`
  exit 128 x5); (c) code form: `burst/supervisor.py:102-106` `notes_of` drops
  `at`, `:36` `STALL_S`; `superleader/land_gate.py:110` `decide()`, `:137`
  FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) replay the audited commit and the
  21 sibling allocated commits (resolve, parent chain, diff, blob equality,
  single-commit negative for FIX); (3) decode filing for this row and test its
  relayed READY second against it; (4) census all 22 wave263 allocation lines
  against their filings; (5) evidence table tiered cell by cell; (6) cohort
  table with segments, spans and lags; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite via the checker sub-agent; (10) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with the relay
  tested and REJECTED on this row (-3032 s vs filing; census 6/22 pass),
  cohort table (22 seats, three parent-chain segments 10+3+9, order preserved
  22/22), legs as bracket+points (filed->landed 2381 s, landed->done 536 s,
  READY->LANDED in [0, 2381] s), FIX verdict bounded, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill25 row t_261213044737377d65 (the wave259 study payload) flipped done at
05:36:14Z in the cycle263 sweep that zeroed twenty-two seats. The brief also
relays a fused SEEN+READY second of 03:57:05Z for it, labelled `[fill23]`. What
does its note chain prove, what is READY->LANDED, was it first-try or FIX rounds,
where did it sit among the allocated seats, and what should the fleet do first?

Answer in its own terms: the relayed READY second does NOT belong to this row —
03:57:05Z is 3032 s BEFORE its decoded filing (04:47:37Z) and is exactly its
predecessor t_261213034232478df8's fused second (wave259 payload, position-10
line) — so READY->LANDED is a bracket [0, 2381] s, not a point, and the naive
relayed points (READY->landed 5413 s, READY->done 5949 s) are rejected. The
measured legs are filed->landed 2381 s and landed->done 536 s (filed->done
2917 s). Position is 11 of 22 in both commit and flip order. The census regressed
to 6/22 passing decode: wave259's 25/25 voluntary habit did not survive without
the generator gate wave259 ranked first. There is no FIX round in evidence — one
landed commit names this row, as it does all 22.

## Evidence table — audited row t_261213044737377d65

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:37Z (row-id digits `261213044737`) | D | the row existed from that instant; the validity test every relayed second must pass | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->landed |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git35 on this allocation line; the brief's 404-mirror wait-note names fill7e seats (git16 BURST404 04:10:47Z, git17 04:10:34Z, git29 04:10:27Z, git42 04:10:26Z, each -> mirror) and fill22c mirrors generally, not a git35 second | B (absence) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall instant (`burst/supervisor.py:36` `STALL_S = 7*60` s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays SEEN+READY 03:57:05Z labelled `[fill23]` — **REJECTED**: 3032 s before E1 (D), and byte-identical to the predecessor row t_261213034232478df8's accepted second (`studies/git35-wave259-landing-1212.md:151`: filed 03:42:32Z, SEEN+READY 03:57:05Z, +873 s there); no READY sha relayed on the git35 line (contrast git11/git12/git16/git20/git23 lines, which relay one); the payload's READY stanza defers the sha to the row note (wave259 payload, READY section `:304-311`) | B (at, rejected) + D + P + M (code form) | the relay on this line is keyed by seat, not by row id: it carried the previous wave's git35 second onto this wave's git35 row; a fused second is still the SEEN/READY pair's normal shape on green | the true READY second (only bounded: E11); the READY sha; the SEEN pytest tail text (hub note seconds/text are not in this clone) |
| E5 | Builder commits | the wave259 payload's READY stanza defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_261213044737377d65` resolves here | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `ba6181b50801a56436da0a0996ae5fdcd9daaf5a`, parent `1913b88bf8ce` (SL-PLAN round 41 areas I, git2 row t_261213041730fd402e, 05:27:14Z), author == committer "B4L Fleet", both 2026-12-13T00:27:18-05:00 = 2026-12-13T05:27:18Z, 1 file +315 -0 (`studies/git35-wave259-landing-1212.md`); subject labels the row `[fill25]` while the cycle263 brief labels this line `[fill23]` | M | the row's payload, identity and single file; exactly one landed commit names this row id; the `[fill25]`/`[fill23]` mismatch is the same seat-keyed relay fault as E4, in the label | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `ba6181b`, done 05:36:14Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 536 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none on the git35 line; the only in-clone candidate carrying the file is `ba6181b`, E6) |
| E8 | Landed equivalence | blob `622519252e1a187c073b1c5b4848cf645c501a9f` at `ba6181b` == blob at HEAD for the wave259 file | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213044737377d65` = 1 line, `ba6181b`); this brief relays no FIX for git35; fleet-wide the same count is 1 for all 22 allocated rows (measured this run) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave259 payload header (`studies/git35-wave259-landing-1212.md:5-6`) spells this row `t_261213044737377d65`, matching the landed subject and this brief's row id; only the wave label differs (`[fill25]` landed subject vs `[fill23]` brief label, E6) | M + B + P | no header/branch mismatch on this row; the fault is confined to the brief's relayed second and label | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->landed 2381 s (M+D); landed->done 536 s (B+M); filed->done 2917 s; true filed->READY and READY->landed each in **[0, 2381] s**, summing to 2381 s — a bracket, because E4 fails; the naive relayed points READY->landed 5413 s and READY->done 5949 s are impossible (they exceed filed->landed by exactly the 3032 s pre-filing offset) | D + M + B | the landed leg is measured; the pre-READY/READY-leg split is honestly bounded, not pointed | the split of filed->landed into claim/work/READY-wait |
| E12 | Refill leg (this fill22c row) | done 05:36:14Z -> probe 05:38:20Z (126 s, OPEN=0) -> probe 05:41:04Z (290 s after done, 164 s after probe 1) -> this row filed 2026-12-13T05:44:37Z (D, row-id digits `261213054437`) = 503 s after done, 213 s after probe 2 | B + D | the fill22c wave (22 allocated seats) was filed 213 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the 22 seats in wave263 (brief flips, git-measured commits)

Tier B `done_at` and SEEN+READY seconds from this brief's allocation lines; tier M
commit seconds and parent links measured this run; tier D filings decoded this run.
Commit order below is also flip order (22/22 preserved). Parent chain: three
consecutive segments — positions 1-10 (git11 parent `97ef3ba4`, a Feed commit
2026-12-13T05:16:09Z), positions 11-13 (git35 parent `1913b88b`, SL-PLAN git2
areas-I 05:27:14Z), positions 14-22 (git13 parent `31797ca9`, SL-PLAN git9 areas
G H 05:28:13Z) — measured this run; the two segment breaks are the only
non-allocated immediate parents inside positions 1-22.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | Filed (D) | SEEN+READY (B) | READY-filed s | Verdict |
|---|---|---|---|---|---|---:|---|---|---:|---|
| 1 | git11 | `t_261213044712759cb2` | `b25942e` | 05:26:03 | 05:34:45 | 522 | 04:47:12 | 05:10:31 | +1399 | PASS |
| 2 | git29 | `t_2612130410229683fc` | `5a0a422` | 05:26:14 | 05:34:56 | 522 | 04:10:22 | 05:10:47 | +3625 | PASS |
| 3 | git16 | `t_261213041018441ccf` | `1adf4f9` | 05:26:21 | 05:35:02 | 521 | 04:10:18 | 05:10:58 | +3640 | PASS |
| 4 | git15 | `t_261213044720171f78` | `c255ac3` | 05:26:26 | 05:35:09 | 523 | 04:47:20 | 03:59:46 | -2854 | FAIL |
| 5 | git12 | `t_26121304471483fad5` | `82e44d6` | 05:26:38 | 05:35:14 | 516 | 04:47:14 | 03:56:04 | -3070 | FAIL |
| 6 | git20 | `t_261213044725155f66` | `6176dfe` | 05:26:45 | 05:35:19 | 514 | 04:47:25 | 03:56:19 | -3066 | FAIL |
| 7 | git23 | `t_26121304545490f3ed` | `34b338c` | 05:26:48 | 05:35:24 | 516 | 04:54:54 | 05:11:51 | +1017 | PASS |
| 8 | git17 | `t_261213041020ae708b` | `73d5dae` | 05:26:54 | 05:35:32 | 518 | 04:10:20 | 05:11:56 | +3696 | PASS |
| 9 | git22 | `t_26121304472832f0a0` | `9034843` | 05:27:03 | 05:35:38 | 515 | 04:47:28 | 04:10:49 | -2199 | FAIL |
| 10 | git32 | `t_26121304473328c672` | `7cad736` | 05:27:05 | 05:35:44 | 519 | 04:47:33 | 03:55:51 | -3102 | FAIL |
| 11 | **git35 (this seat)** | `t_261213044737377d65` | `ba6181b` | 05:27:18 | 05:36:14 | 536 | 04:47:37 | 03:57:05 | -3032 | FAIL |
| 12 | git42 | `t_261213041023703e1b` | `2ebede2` | 05:27:23 | 05:36:19 | 536 | 04:10:23 | 05:12:49 | +3746 | PASS |
| 13 | git14 | `t_2612130447179f6f88` | `aaf15d8` | 05:27:28 | 05:36:24 | 536 | 04:47:17 | 04:01:54 | -2723 | FAIL |
| 14 | git13 | `t_2612130447168204c7` | `bbc1443` | 05:28:54 | 05:36:36 | 462 | 04:47:16 | 04:01:01 | -2775 | FAIL |
| 15 | git26 | `t_2612130454595bf942` | `d504b47` | 05:29:30 | 05:36:43 | 433 | 04:54:59 | 04:15:49 | -2350 | FAIL |
| 16 | git28 | `t_261213045501ebcfd6` | `da576c3` | 05:29:54 | 05:36:52 | 418 | 04:55:01 | 04:12:50 | -2531 | FAIL |
| 17 | git25 | `t_261213045457c532d1` | `56bdbbc` | 05:30:15 | 05:37:00 | 405 | 04:54:57 | 04:13:28 | -2489 | FAIL |
| 18 | git19 | `t_2612130447248789dc` | `50e6bff` | 05:31:01 | 05:37:11 | 370 | 04:47:24 | 03:55:34 | -3110 | FAIL |
| 19 | git27 | `t_261213044730684f3d` | `d933058` | 05:31:25 | 05:37:17 | 352 | 04:47:30 | 03:55:16 | -3134 | FAIL |
| 20 | git30 | `t_261213045502efdf77` | `c1b461f` | 05:31:41 | 05:37:22 | 341 | 04:55:02 | 04:12:25 | -2557 | FAIL |
| 21 | git33 | `t_261213044735117407` | `10c1512` | 05:32:06 | 05:37:29 | 323 | 04:47:35 | 03:56:32 | -3063 | FAIL |
| 22 | git24 | `t_261213045456e8f5b1` | `16f4ea0` | 05:32:19 | 05:37:33 | 314 | 04:54:56 | 04:14:44 | -2412 | FAIL |

Derived cohort numbers (all stdlib `datetime`, computed this run): commit span
**376 s** (05:26:03Z-05:32:19Z), flip span **168 s** (05:34:45Z-05:37:33Z), span
difference **-208 s**; lags 314-536 s (first 522 s, last 314 s, git35 536 s =
301 s tail to last commit + 146 s dwell last-commit->first-flip + 89 s flush
first-flip->git35 flip, verified); order preservation 22/22. Filed->landed legs
run 1914-2671 s across the 22 (git35 2381 s). All 22 landed commits: author ==
committer (git35 measured E6; subjects measured all 22, one `--all --grep` hit
each).

### Wave263 relay census — all 22 allocation lines tested against filing (D)

Each allocation line's relayed SEEN+READY second (B) was compared with its row's
decoded filing (D), stdlib `datetime`, this run: **22 of 22 lines relay a second;
6 pass (second >= filing); 16 predate filing** by 2199-3134 s. Passing legs:
git11 +1399 s, git23 +1017 s, git16 +3640 s, git17 +3696 s, git29 +3625 s,
git42 +3746 s — their READY->landed points are 932 s, 897 s, 923 s, 898 s,
927 s, 874 s respectively (874-932 s cluster). The 16 failures are not noise:
ten of them (git12 03:56:04Z, git13 04:01:01Z, git14 04:01:54Z, git15 03:59:46Z,
git19 03:55:34Z, git20 03:56:19Z, git27 03:55:16Z, git32 03:55:51Z, git33
03:56:32Z, git35 03:57:05Z) are byte-identical to those seats' wave259 relayed
seconds in `studies/git35-wave259-landing-1212.md:142-156`, and the git12
(`1fc2c0d5987f`) and git20 (`bebf41659158`) relayed READY shas are likewise
identical to their wave259 relays (`:179-181`) — the relay is keyed by seat and
reused the previous wave's values. Five lines relay a sha (git11 `0cbf4469448c`,
git12 `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebf41659158`, git23
`a90de686449d`); none resolves as an object in this clone (`git cat-file -t`
exit 128 x5, measured this run) and none equals its landed squash commit — they
are builder-tip shas superseded by landing, a different tier from the LANDED
sha (E6). Contrast wave259's 25/25 (`studies/git35-wave259-landing-1212.md:170-184`):
the voluntary habit reached perfection once, then regressed to 6/22 — exactly
the un-gated state S07 warns about. No brief-generator gate for "READY before
filed" was found in this clone (searched `tools/` and `tests/` this run).

## Findings

**F1 — This row's relayed READY second is its predecessor's; READY->LANDED is a
bracket, not a point.** 03:57:05Z precedes filing (04:47:37Z) by 3032 s and
equals t_261213034232478df8's accepted second in the wave259 payload. The honest
legs are filed->landed 2381 s and landed->done 536 s; filed->READY and
READY->landed each lie in [0, 2381] s. Any audit quoting the relayed 5413 s /
5949 s points for this row is wrong by the 3032 s offset.

**F2 — The relay census regressed 25/25 -> 6/22: seat-keyed stale reuse, proven.**
Wave259 measured 25/25 passing decode with the git32 predecessor-copy fault
absent; wave263 measures 16 of 22 lines predating filing, ten of them exact
copies of the same seat's wave259 second and two carrying its exact wave259
sha. The `[fill23]` label on a `[fill25]` landed subject (E6/E10) is the same
keying fault in miniature. A habit measured good for one wave and bad the next
is not a property of the generator — it is luck, and the next wave's luck is
unmeasured until someone re-runs this census by hand.

**F3 — One flip order, three commit segments, perfect order preservation.**
The 22 commits land 05:26:03Z-05:32:19Z (376 s) and flip 05:34:45Z-05:37:33Z
(168 s), commit order == flip order 22/22, but the parent chain is three
segments (10+3+9) broken by two SL-PLAN commits, unlike wave259's single
consecutive 25-commit train. git35's lag 536 s decomposes exactly as
301 s tail + 146 s dwell + 89 s flush; quoting cohort "speed" without the
segment/span arithmetic misattributes the -208 s span compression.

**F4 — Passing rows cluster; failing rows only bound.** The six passing rows'
READY->landed points sit in a tight 874-932 s band — sweep timing, not seat
speed, since their READY seconds span 05:10:31Z-05:12:49Z yet commits land
05:26:03Z-05:27:23Z. The sixteen failing rows admit only brackets [0,
filed->landed] with filed->landed 2071-2671 s. Pooling the two populations
into one READY->LANDED statistic mixes points with brackets and is invalid.

**F5 — First-try in the bounded sense, fleet-wide: zero FIX rounds in evidence,
and builder shas are not landed shas.** Exactly one landed commit names each
of the 22 rows (E9), and this brief names no FIX for any of them. The five
relayed READY shas resolve to no object in this clone (exit 128 x5) and match
no landed commit — two of them (`1fc2c0d5987f`, `bebf41659158`) are the previous
wave's shas for the same seats. Any audit checking a relayed sha against the
landed squash sha false-fails; the tiers must stay distinct.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain,
C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from
records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Lock the decode test into the brief generator as a gate: a relayed SEEN+READY second must be >= its row's decoded filing and keyed by exact row id (never by seat), else the line relays `n/p` and the leg is reported as a bracket.** Wave259 proved the habit can reach 25/25 by hand; wave263 proves it regresses to 6/22 without the gate, with ten exact predecessor copies. One decode compare per line (`tests/test_fill23_claim_to_land_1210.py` definitions); red on git35's -3032 s line, green on the six passing wave263 lines. The S07-shaped fix, now re-measured as necessary a second wave running. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Report READY->landed as a bracket whenever the relayed second fails decode: [0, filed->landed].** git35: [0, 2381] s, never the naive 5413 s. The six passing rows keep points (874-932 s); the sixteen failing rows keep brackets (filed->landed 2071-2671 s). Never pool points and brackets into one fleet statistic. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote segment structure, spans and order preservation before any cohort latency comparison: wave263 commit span 376 s, flip span 168 s, difference -208 s, lags 314-536 s, three parent segments 10+3+9 broken by SL-PLAN commits; state the train's segments when it is not one.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Relay by row id, and stale-check the sha with the second: git12 `1fc2c0d5987f` and git20 `bebf41659158` are last wave's builder shas for the same seats; a relayed sha that matches the seat's previous-wave relay (or resolves to no object, exit 128 x5 fleet-wide here) must relay as `n/p`, distinct from the landed squash sha (`ba6181b` here).** | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row (1 each, 22/22 here) + "FIX rounds: none in evidence" — never bare "first-try"; keep relayed builder READY shas distinct from landed squash shas.** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead because rule 1 is the
check that makes every other leg in every future wave trustworthy) — DO THIS
FIRST: decode-validate and row-id-key every relayed READY second (and sha) in
the generator.** Rule 2 is the honest arithmetic once a second fails (git35
[0, 2381] s). Rule 1 wins the tie because wave263 is the refutation of "the
habit is fixed": 25/25 became 6/22 in one wave with no code change anyone can
point to in this clone, and the ten exact predecessor copies show the mechanism
(seat-keyed reuse), which only the gate removes. Rules 3-5 keep the segment
arithmetic, the bracket discipline and the bounded FIX verdict visible.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_261213054437cb080d, cycle263): 22 allocations with done seconds (git35 2026-12-13T05:36:14Z) and SEEN+READY seconds (git35 03:57:05Z labelled `[fill23]`; git11 sha `0cbf4469448c`, git12 sha `1fc2c0d5987f`, git16 sha `10e01287ecf8`, git20 sha `bebf41659158`, git23 sha `a90de686449d`), sweep window 05:34:45Z-05:37:33Z, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E3/E4/E7/E9/E12; cohort flips; census; F1, F2, F4 |
| S2 | git replay this session at HEAD `068963b`: landed commit `ba6181b50801` (git35, parent `1913b88b`, committer 2026-12-13T05:27:18Z, 1 file +315), blob `622519252e1a` == HEAD blob; 22 allocated commits 05:26:03Z-05:32:19Z, one `--all --grep` hit each, three parent segments 10+3+9; relayed builder shas `0cbf4469448c`/`1fc2c0d5987f`/`10e01287ecf8`/`bebf41659158`/`a90de686449d` absent as objects (exit 128 x5) | 2026-12-13 | tool (60d) | E6/E8/E9; cohort commits; F3, F5 |
| S3 | the audited row's own landed payload — `studies/git35-wave259-landing-1212.md` (landed commit `ba6181b`, 2026-12-13T05:27:18Z; its Study date line 3 is 2026-12-13): predecessor SEEN+READY 03:57:05Z accepted at lines 1/151, cohort seconds lines 142-156, census 25/25 lines 170-184, header line 6 and READY stanza row spelling and sha deferral lines 304-311 | 2026-12-13 | method (2y) | E4/E10; census stale-copy proof; F1, F2 |
| S4 | predecessor audit chain referenced by S3 — `studies/git35-wave255-landing-1212.md` (Study date 2026-12-13): the 03:11:37Z second and 21/22 relay census with git32's -1515 s predecessor copy that this seat's chain distinguishes from | 2026-12-13 | method (2y) | E4; F2 |
| S5 | sibling-seat predecessor audit — `studies/git11-wave256-landing-1212.md` (Study date 2026-12-13): wave256/fill22b half of the wave259 train and the READY->done split form reused here | 2026-12-13 | method (2y) | cohort form; F3 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S = 7*60` `:36`, `notes_of` drops `at` `:102-106`, SEEN/READY `hub.note` pair on green | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after newest READY holds (`:137`) | 2026-12-09 | tool (60d) | E9; F5 |
| S8 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py` definitions (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10; file last touch `ba08c52`, 2026-12-11); this row's, the cohort's and all 22 census filings decoded with it | 2026-12-11 | method (2y) | E1/E11/E12; census; F1, F2 |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources (proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp. Proven math: every duration, share, span,
lag, bracket bound and the 6/22 census (stdlib `datetime` subtraction and decode
compares, computed this run).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave263-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave263-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_261213044737377d65 --oneline` (1 line); `git rev-parse ba6181b:studies/git35-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git35-wave259-landing-1212.md`; parent segments 1-10 / 11-13 / 14-22 as tabled above.

## CHECK output (measured this run, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave263-landing-1212.md
24
# >=5 dated sources verified (9 sources S1-S9 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git35-wave263-landing-1212.md
studies/git35-wave263-landing-1212.md: dated=23 oldest=2026-12-09 reference=2026-12-13
# exit 0; passes: 23 dated occurrences (60-day tool threshold), oldest 2026-12-09
$ git log --all --grep=t_261213044737377d65 --oneline
ba6181b SL-GOAL study git35-wave259-landing-1212 [fill25] (burst agent git35, row t_261213044737377d65)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse ba6181b:studies/git35-wave259-landing-1212.md ; git rev-parse HEAD:studies/git35-wave259-landing-1212.md
622519252e1a187c073b1c5b4848cf645c501a9f
622519252e1a187c073b1c5b4848cf645c501a9f
# PASS-EQUIV: landed blob == HEAD blob (E8)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 70.36s (0:01:10)
# suite green (checker sub-agent run on the final file, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213054437cb080d`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left unstaged and uncommitted). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3. Subject landed commit
`ba6181b50801a56436da0a0996ae5fdcd9daaf5a` (git-measured, blob-equal `622519252e1a`).

## FILES

- studies/git35-wave263-landing-1212.md (new; the only file this row adds).
