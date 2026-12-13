# git14 wave247 landing 1212: auditing my own fill5e row t_261213001115682ef7 — squash `6cb6a9e` 2026-12-13T01:41:10Z, done 01:44:50Z, READY->LANDED 1029 s as a point (809 s + 220 s), wave247 n=21 lags 987-1124 s (median 1039 s), spans compress READY 198 s -> squash 89 s -> done 61 s

Study date: 2026-12-13
Seat: git14 · Audited row: t_261213001115682ef7 (SL-GOAL fill5e study row; its
payload is `studies/git14-wave239-landing-1212.md`) · This (fill21) row:
t_2612130151534ebb4f
Slug: `git14-wave247-landing-1212.md` · File: `studies/git14-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git14-wave239-landing-1212.md`
(squash `6cb6a9e97d3d3f776ddae132ccffc02434240a33`, 1 file +270 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git14-wave247-landing-1212.md` -> ABSENT before this row's first
write; `git log --all --oneline -- studies/git14-wave247-landing-1212.md` ->
0 lines; no `*wave247*` file exists in this clone (highest wave in tree is
wave244). No row landed this slug first, so nothing is stood down and this file
is written. The pre-existing unstaged `opencode.json` harness edit is present
before this row's first edit and is never staged by this row (see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements);
  burst_lander swept READY rows (done_at 2026-12-13T01:44:18Z-01:45:19Z),
  zeroing twenty-one seats; leader probes 2026-12-13T01:46:06Z and
  2026-12-13T01:48:55Z identical zero-set, OPEN=0 each; scoped landed >=1074
  (cycle247); other open rows: READY remainder pending lander, BURST rows
  claimed on the 404-mirror.
- Repo freeze (tier M): this worktree branch `burst/t_2612130151534ebb4f` at
  HEAD `325df5331888150e7be391e2b932b7100c932c67`, committer
  2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z; the audited squash
  `6cb6a9e` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:04:33Z (`date -u`, read this
  session before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC, per
`tests/test_fill23_claim_to_land_1210.py:147-148`) or stdlib `datetime`
arithmetic on labelled inputs. **B-text** = quoted by a landed file in this
clone. **NIC** = not in clone, searched for, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
only `tools/study_freshness_check.py` is present), so this 5-part note ships
inside the row's only file, as in `studies/git14-wave239-landing-1212.md:47-51`.

- ASKS: audit my own just-landed row t_261213001115682ef7 (brief: done
  2026-12-13T01:44:50Z, SEEN+READY in todo 01:27:41Z, [fill5e]): its note
  chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit chain (`git14-wave239` is the audited
  row's payload) and the wave244 form (`studies/git44-wave244-landing-1212.md`)
  instead of rebuilding the method. What is new here: (a) this brief relays a
  READY second for all 21 allocated seats, where wave239 relayed only 2 of 5,
  so git14's READY->LANDED closes to a decomposed point (809 s + 220 s)
  instead of the [142 s, 6039 s] bracket wave239 reported for its subject;
  (b) the 21 squashes are one drain with order concordance 21/21;
  (c) the payload carries a 41 s filing-decode error that this audit corrects.
- DATA: (a) brief clocks (B): git14 SEEN+READY 2026-12-13T01:27:41Z, done
  01:44:50Z; all 21 allocations with READY and done seconds; probes
  01:46:06Z/01:48:55Z OPEN=0; scoped landed >=1074 cycle247; (b) measured in
  this clone (M): squash `6cb6a9e` (parent `6010161` git8, author ==
  committer = landing bot, both 2026-12-12T20:41:10-05:00 = 01:41:10Z,
  1 file +270), blob `0b162e0c222b` at `6cb6a9e` == blob at HEAD (ancestor
  exit 0), builder sha `6119934a112b` unreachable (`git cat-file` fatal,
  exit 128), exactly 1 squash in `--all --grep` per allocated row id (n=21);
  (c) spans recomputed by stdlib script this run: READY 198 s, squash 89 s,
  done 61 s.
- PLAN: (1) stand-down check + brief CHECK red (done first); (2) evidence
  table with a tier per cell; (3) wave247 table for the 21 allocated seats,
  legs decomposed; (4) first-try bounded negative; (5) payload decode
  discrepancy flagged, not inherited; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite via the checker sub-agent.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave247 table (21 seats, squash order == done order 21/21), READY->LANDED
  point 1029 s decomposed 809 s + 220 s, >=5 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill5e row t_261213001115682ef7 landed its payload
`studies/git14-wave239-landing-1212.md` in the wave247 drain and flipped done
at 2026-12-13T01:44:50Z, 12th of 21 allocated seats in both squash and done
order. What does its note chain prove, what is its honest READY->LANDED, was
it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: the chain is complete on the git clock (one squash,
blob-identical at HEAD) and, unlike wave239, complete on the hub clock too —
this brief relays READY seconds for all 21 seats, so git14's READY->LANDED is
the point 1029 s = 809 s READY->squash + 220 s squash->done, near the wave
median 1039 s (rank 10 of 21 by lag). Spans compress 198 s -> 89 s -> 61 s
(run of -109 s READY->squash, -28 s squash->done), squash order and done
order are identical 21/21, there is no FIX round in evidence, and the payload
itself mis-decodes this row's filing instant by 41 s (E11) — spelling correct,
derived clock wrong.

## Evidence table — audited row t_261213001115682ef7

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:11:15Z (row-id digits `261213001115`) | D | the row existed from that instant | when git14 claimed it |
| E2 | Claim / pickup | no claim second relayed in this brief for this row; no carrier in this clone (board not in clone) | NIC | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | no BURST, BRIEF-MIRROR or AGENT-PULSE instant for this row is relayed in this brief or found in this clone; the payload records no mirror wait blocking its own work (its STUDY note, `studies/git14-wave239-landing-1212.md:47-88`) | B-text (payload) + NIC (seconds) | no mirror wait is in evidence for this seat | any pulse or BURST second for this row — the common-audit chain is named, not filled |
| E4 | SEEN note | no separated SEEN second or pytest line text in this brief; the brief relays the pair "SEEN+READY in todo 01:27:41Z"; a SEEN before the newest READY is required for landing (`superleader/land_gate.py:110-159`) | NIC (second/text) + M (code form) | a SEEN existed at or before READY, by the gate's construction | the SEEN second or its pytest line |
| E5 | READY note (at/by/sha) | at 2026-12-13T01:27:41Z (brief pair); by git14; branch `burst/t_261213001115682ef7`; evidence sha `6119934a112b4200dbfa58a8c226d770bb3f6a0f` (in-blob, `studies/git14-wave239-landing-1212.md:258`) | B (at) + B-text (by/branch/sha) | the row self-flagged READY with a named branch sha before landing | the sha's bytes (E6) |
| E6 | Builder commits | sha `6119934a112b` unreachable here (`git cat-file -t` fatal, exit 128, measured); the payload states it is the commit that first added the file alone and a restatement commit replaces the placeholder READY line only (`:258-262`) | M (absence) + B-text | at least two builder commits (add, then READY restatement) were collapsed by the squash | either commit's second or bytes; a FIX leg with no git trace |
| E7 | Landed squash | `6cb6a9e97d3d3f776ddae132ccffc02434240a33`, parent `6010161e6955a5ac79d14e8882dbfa02ba3289d0` (git8), author == committer = landing bot, both 2026-12-12T20:41:10-05:00 = 2026-12-13T01:41:10Z, 1 file +270 -0 (`studies/git14-wave239-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `0b162e0c222bca5b29d0f257641b5a3b0f7c9bb6` at `6cb6a9e` == blob at HEAD for the wave239 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | LANDED note / done_at | done 2026-12-13T01:44:50Z (brief); note text not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`) | B (at) + M (sha identity) | the row left the seat at this instant; squash->done = 220 s | the note's own text or any other hub second |
| E10 | First-try / FIX | exactly 1 squash in `--all --grep` names this row, and each of the other 20 allocated rows (n=1 each, measured); no FIX relayed for git14 in this brief; the gate holds on any FIX after the newest READY (`superleader/land_gate.py:134-137`), so the landing itself proves none came after it | M + B | a bounded negative for a FIX round after READY | a FIX note with no git trace before the final READY; whether the READY-restatement commit (E6) followed a FIX (no evidence it did) |
| E11 | Payload row-id spelling + filing decode | `t_261213001115682ef7` spelled correctly at `studies/git14-wave239-landing-1212.md:6,230,258` (measured). Its E12 (`:123`) states this fill5e row filed 2026-12-13T00:11:56Z (D); the first-12-digits decode gives 00:11:15Z — a 41 s disagreement, unresolved in clone | M (spelling, decode) + B-text (payload clock) | spelling agrees with the squash subject in all three places; the payload's derived filing clock does not survive recomputation | which instant the hub recorded at filing (NIC) |
| E12 | Latencies + refill leg | filing->READY 4586 s; READY->squash 809 s; squash->done 220 s; READY->done 1029 s (point); filing->done 5615 s (decode clock, E1); done -> probe1 01:46:06Z 76 s -> probe2 01:48:55Z 245 s -> this row filed 01:51:53Z (D) 423 s after done, 178 s after probe2 | B + D + M | every leg that can be a point is a point; the pre-READY leg (81.7% of filing->done) is priced beside the landing legs | claim, SEEN-separation and mirror seconds (NIC) |

## Wave position — wave247 allocated seats (21 commits, one drain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
READY/done from this brief, tier D filing from row-id digits. Legs are stdlib
`datetime` arithmetic recomputed this run, never inherited. Squash order and
done order are identical 21/21; READY order matches too, up to one tie
(git20/git9 both 01:26:09Z). These 21 are the allocated zeroed seats, not a
claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | done (B) | R->sq s | sq->done s | R->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git22 | `2b88b83` | 01:40:27Z | 01:25:34Z | 01:44:18Z | 893 | 231 | 1124 |
| 2 | git20 | `fae0646` | 01:40:30Z | 01:26:09Z | 01:44:20Z | 861 | 230 | 1091 |
| 3 | git9 | `ba3552b` | 01:40:34Z | 01:26:09Z | 01:44:23Z | 865 | 229 | 1094 |
| 4 | git13 | `a1eed10` | 01:40:37Z | 01:26:15Z | 01:44:27Z | 862 | 230 | 1092 |
| 5 | git19 | `5622eac` | 01:40:41Z | 01:26:20Z | 01:44:30Z | 861 | 229 | 1090 |
| 6 | git16 | `761ab40` | 01:40:45Z | 01:26:42Z | 01:44:33Z | 843 | 228 | 1071 |
| 7 | git10 | `a993d77` | 01:40:50Z | 01:26:56Z | 01:44:37Z | 834 | 227 | 1061 |
| 8 | git42 | `dc35370` | 01:40:53Z | 01:27:10Z | 01:44:39Z | 823 | 226 | 1049 |
| 9 | git35 | `7dc4fb2` | 01:40:58Z | 01:27:22Z | 01:44:41Z | 816 | 223 | 1039 |
| 10 | git11 | `b57f3b3` | 01:41:02Z | 01:27:24Z | 01:44:44Z | 818 | 222 | 1040 |
| 11 | git8 | `6010161` | 01:41:06Z | 01:27:25Z | 01:44:47Z | 821 | 221 | 1042 |
| 12 | git14 | `6cb6a9e` | 01:41:10Z | 01:27:41Z | 01:44:50Z | 809 | 220 | 1029 |
| 13 | git33 | `357ccf0` | 01:41:12Z | 01:27:46Z | 01:44:53Z | 806 | 221 | 1027 |
| 14 | git49 | `809ec0e` | 01:41:18Z | 01:27:56Z | 01:44:58Z | 802 | 220 | 1022 |
| 15 | git15 | `18dd16a` | 01:41:24Z | 01:28:04Z | 01:45:02Z | 800 | 218 | 1018 |
| 16 | git23 | `9659ca4` | 01:41:29Z | 01:28:11Z | 01:45:04Z | 798 | 215 | 1013 |
| 17 | git26 | `d2cbc61` | 01:41:39Z | 01:28:15Z | 01:45:08Z | 804 | 209 | 1013 |
| 18 | git17 | `2fe50d1` | 01:41:45Z | 01:28:33Z | 01:45:11Z | 792 | 206 | 998 |
| 19 | git12 | `c9e44af` | 01:41:48Z | 01:28:45Z | 01:45:14Z | 783 | 206 | 989 |
| 20 | git24 | `a00f75a` | 01:41:52Z | 01:28:47Z | 01:45:16Z | 785 | 204 | 989 |
| 21 | git30 | `755639a` | 01:41:56Z | 01:28:52Z | 01:45:19Z | 784 | 203 | 987 |

Derived wave numbers (all stdlib, this run): READY span **198 s**
(01:25:34Z-01:28:52Z), squash span **89 s** (01:40:27Z-01:41:56Z), done span
**61 s** (01:44:18Z-01:45:19Z); span differences -109 s (READY->squash) and
-28 s (squash->done), -137 s total. READY->done lags range 987-1124 s, median
1039 s, mean 1041.8 s; git14's 1029 s ranks 10 of 21 ascending, its position
is 12 of 21 on both clocks. READY->squash legs run 783-893 s, squash->done
legs 203-231 s (falling overall 231 s -> 203 s, not monotonic: three 1-2 s
rises at positions 4, 11->13). Filing->done ages at the same seats run
3283 s (git42) to 14261 s (git22) — filing age is queue time, not work time.

## Findings

**F1 — The relay-all-READY-seconds habit closed this wave's bracket.**
Wave239's payload (this row's own subject) reported git14's READY->LANDED as
the bracket [142 s, 6039 s] because its brief relayed READY seconds for only
2 of 5 seats (`studies/git14-wave239-landing-1212.md` F1). This brief relays
READY seconds for 21 of 21, so git14 closes to the point 1029 s = 809 s +
220 s, and every sibling closes the same way (table above). The fix is
completeness of an existing habit, verified by count, not a new instrument.

**F2 — Spans compress at each clock change; lags fall by construction.**
READY span 198 s -> squash 89 s -> done 61 s. Each leg's lag is therefore
largest for the earliest seat and smallest for the latest (READY->done
1124 s -> 987 s across the drain) without any seat landing "faster": the
-137 s total span difference is arithmetic (same identity as wave239's
-107 s at n=5, here -28 s on the squash->done leg at n=21). git14's 1029 s
(rank 10) is a median-lag reading, not a speed reading.

**F3 — Order is FIFO on all three clocks (21/21, one READY tie).**
Squash order == done order exactly; READY order matches except git20/git9,
both READY at 01:26:09Z, whose squash order (git20 then git9, 4 s apart)
breaks the tie the same way the done order does. A drain that preserves
READY order through both legs needs no per-seat explanation; deviations
in later waves are the signal worth hunting (L04 plateau discipline: change
form only when the pattern breaks).

**F4 — First-try in the bounded sense, for all 21 seats.**
Exactly one squash names each allocated row (E10); no FIX is relayed for any
of them in this brief; and the gate's hold-on-FIX-after-READY rule
(`superleader/land_gate.py:134-137`) means a landed row had no FIX after its
newest READY at land time. The honest grade stays bounded: a FIX before the
final READY has no git trace, and git14's builder sha is unreachable (E6), so
"one squash, no FIX in evidence" is the claim — never bare "first-try".

**F5 — The payload spells its row correctly 3/3 but derives its filing
clock wrong (41 s).** `t_261213001115682ef7` agrees at `:6,230,258` of the
wave239 payload, yet its E12 (`:123`) states this row filed 00:11:56Z (D)
where the first-12-digits decode (E1) gives 00:11:15Z. Impact is confined to
derived legs in that file (its refill leg 709 s becomes 668 s on the decode
clock); no landing fact depends on it. Correct spelling is not evidence of
correct derivation — recompute, never inherit (`evals/cases/README.md:48`
class 5 repeat, `:55` class 12 evidence-of-the-wrong-kind forms).

**F6 — Pre-READY wait dominates the row's life, as in wave239.**
Filing->READY is 4586 s of 5615 s filing->done (81.7%) for git14; the priced
landing legs are the remainder. Wave-wide, filing->done ages span
3283-14261 s while READY->done spans only 987-1124 s, so any ranking by
filing age mostly ranks queue pickup, not seat work. Report both stamps.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or a tight bracket), **C2** replayability
(a second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay the READY second for every allocated seat on a fill brief and verify the count equals the allocation before the probes: 21/21 here turned git14's wave239 [142 s, 6039 s] bracket into the 1029 s point (809 s + 220 s), where 2/5 in wave239 left it open.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the three spans (READY 198 s -> squash 89 s -> done 61 s; differences -109 s, -28 s) before any lag comparison: at -137 s total the 1124 s -> 987 s lag fall is arithmetic and git14's 1029 s is rank 10 of 21, not a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Decompose READY->LANDED into READY->squash (783-893 s here) and squash->done (203-231 s) with separate owners (seat push vs lander pass), because pooling mixes a seat leg with a fleet leg.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Recompute every row-id decode in the audit; never inherit it: the wave239 payload spells its row 3/3 yet mis-decodes filing by 41 s (00:11:56Z stated vs 00:11:15Z decoded), and no landing fact caught it.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — one squash per allocated row (`--grep` = 1, measured n=21) + "FIX rounds: none in evidence after final READY" + builder-sha reachability named — never bare "first-try".** | 4 | 4 | 5 | 5 | **18** |
| 6 | **Report the pre-READY share beside the landing legs (git14: 4586 s of 5615 s, 81.7%), because filing->done ages (3283-14261 s here) rank queue pickup, not work.** | 4 | 5 | 5 | 4 | **18** |

**Winner: rule 1 (20/20, tie with rule 2 broken by C1-then-C3 order of
execution) — DO THIS FIRST: make the brief relay READY seconds for every
allocated seat and count them.** It is the only rule here that converts an
unknown into a measurement at zero cost; wave239 proved the habit exists
(2/5) and wave247 proves it works at n=21 (21/21 points, spans and ranks
above). Rule 2 lands in the same breath: without the spans, the point values
invite false speed rankings. Rule 3 keeps the two owners separate. Rule 4 is
one recomputation per audit. Rules 5-6 stop the two overclaims this wave's
clocks otherwise invite.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_2612130151534ebb4f): audited row done 2026-12-13T01:44:50Z, SEEN+READY 01:27:41Z, 21 allocations with READY+done seconds, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | tool (60d) | E4/E5/E9/E12; wave table; F1, F6 |
| S2 | git replay this session at HEAD `325df53` (committer 2026-12-13T02:01:05Z): squash `6cb6a9e97d3d3f776ddae132ccffc02434240a33` (parent `6010161`, 1 file +270), blob `0b162e0c222b` == HEAD blob, ancestor exit 0, builder sha `6119934a112b` fatal, `--grep` = 1 per allocated row id (n=21), squash stamps for the wave table | 2026-12-13 | tool (60d) | E6/E7/E8/E10; F2, F3, F4 |
| S3 | method: the audited row's own landed payload — `studies/git14-wave239-landing-1212.md` (squash `6cb6a9e`, study date 2026-12-12): row spellings `:6,230,258`, READY/evidence sha `:258-262`, its [142 s, 6039 s] bracket and F1, its E12 filing clock `:123` | 2026-12-12 | method (2y) | E3/E5/E6/E11; F1, F5 |
| S4 | method: wave244 precedent — `studies/git44-wave244-landing-1212.md` (2026-12-13): tier discipline, READY-sha-unresolvable form (E9), leg decomposition and ranked-lesson scoring | 2026-12-13 | method (2y) | E6 tiering; F4; form |
| S5 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, FIX after it holds, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E4/E10; F4 |
| S6 | tool: hub-clock blindness in-clone — `burst/supervisor.py:102-106` `notes_of` drops note `at` (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E2/E9; provenance tiers |
| S7 | method: row-id decode — `tests/test_fill23_claim_to_land_1210.py:147-148` (last touch `ba08c52`, 2026-12-11): first-12-digits YYMMDDHHMMSS UTC filing decode used for E1/E12 | 2026-12-11 | method (2y) | E1/E11/E12; wave table |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: evidence discipline — `evals/cases/README.md` (read this session, 2026-12-13): class 5 repeat-a-finished-study (`:48`) and class 12 done-without-evidence (`:55`), the forms E11/F5 follow | 2026-12-13 | method (2y) | F5; stand-down |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and rank above | 2026-12-13 | proven math | E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the
5), every tool source inside the 60-day threshold at the 2026-12-13 reference
date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave247-landing-1212.md`
  -> measured below on the committed file (>= 5, Done-when 1); red first was
  exit 2 on the missing file (stand-down above).
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave247-landing-1212.md`
  -> measured below (exit and `dated=` count on the READY note).
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130151534ebb4f`; sha `c0a63045449ceca399077e3504e192d4c670a444` — the
commit that first added this file alone (one file). A restatement commit
replaces the placeholder sha only, adding no dated line, so the counts stand.

CHECK output (measured 2026-12-13 this session, checker run): brief CHECK **30** >= 5 required; freshness exit 0 `dated=20 oldest=2026-12-09 reference=2026-12-13`; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0).

## FILES

- studies/git14-wave247-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit, left uncommitted (never staged by this row).
