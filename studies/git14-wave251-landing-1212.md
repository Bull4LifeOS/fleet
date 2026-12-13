# git14 wave251 landing 1212: auditing my own fill21 row t_2612130151534ebb4f — squash `73a16af` 2026-12-13T02:26:43Z, done 02:29:37Z, READY->LANDED 816 s as a point (642 s + 174 s), wave251 n=22 squashes in 86 s, relayed READY->done lags 288-1131 s (median 928 s, n=19), spans compress READY(relayed) 888 s -> squash 86 s -> done 45 s

Study date: 2026-12-13
Seat: git14 · Audited row: t_2612130151534ebb4f (SL-GOAL fill21 study row; its
payload is `studies/git14-wave247-landing-1212.md`) · This (fill22) row:
t_261213023618b28966
Slug: `git14-wave251-landing-1212.md` · File: `studies/git14-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git14-wave247-landing-1212.md`
(squash `73a16aff746bf9fd21cd304b81ecd8829f637491`, 1 file +282 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git14-wave251-landing-1212.md` -> ABSENT before this row's first
write; `git log --all --oneline -- studies/git14-wave251-landing-1212.md` ->
0 lines; no `*wave251*` file exists in this clone (highest git14 wave in tree is
wave247). No row landed this slug first, so nothing is stood down and this file
is written. The pre-existing unstaged `opencode.json` harness edit is present
before this row's first edit and is never staged by this row (see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements);
  burst_lander swept READY rows (done_at 2026-12-13T02:29:07Z-02:29:52Z),
  zeroing twenty-two seats; leader probes 2026-12-13T02:30:39Z and
  2026-12-13T02:33:20Z identical zero-set, OPEN=0 each; scoped landed >=1125
  (cycle251); other open rows: READY remainder git32/git39/git40 (READY
  02:27-02:28Z at last scan), BURST404 claimed remainder (fill3g/fill20b/fill4e
  mirrors).
- Repo freeze (tier M): this worktree branch `burst/t_261213023618b28966` at
  HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z; the audited squash
  `73a16af` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:32Z (`date -u`, read this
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
inside the row's only file, as in `studies/git14-wave247-landing-1212.md:46-50`.

- ASKS: audit my own just-landed row t_2612130151534ebb4f (brief: done
  2026-12-13T02:29:37Z, SEEN+READY 02:16:01Z, [fill21]): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or
  FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (the audited row's payload is
  `git14-wave247`, audited in turn from `git14-wave239`) instead of rebuilding
  the method. What is new here: (a) this brief relays READY seconds for 19 of
  22 seats, not 21 of 21 as wave247 did — the three SL rows (git5/git18/git28)
  stay brackets, so the wave247 rule-1 habit regressed at the edges; (b) two
  late fill20b READYs (git29 02:23:14Z, git50 02:25:04Z) stretch the relayed
  READY span to 888 s against a 419 s main-cohort span; (c) the payload's
  filing decode of this row is recomputed and this time agrees (0 s), where
  the wave239 payload was 41 s wrong for its subject.
- DATA: (a) brief clocks (B): git14 SEEN+READY 2026-12-13T02:16:01Z, done
  02:29:37Z; 22 allocations with done seconds, READY seconds for the 19
  non-SL seats, probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125
  cycle251; (b) measured in this clone (M): squash `73a16af` (parent
  `f547624` git20, author == committer = landing bot, both
  2026-12-12T21:26:43-05:00 = 02:26:43Z, 1 file +282), blob `85d702ea` at
  `73a16af` == blob at HEAD (ancestor exit 0), builder sha `c0a63045`
  unreachable (`git cat-file` fatal, exit 128), exactly 1 squash in
  `--all --grep` per allocated row id (n=22), each squash touching 1 file;
  (c) spans recomputed by stdlib script this run: READY(relayed) 888 s,
  squash 86 s, done 45 s.
- PLAN: (1) stand-down check + brief CHECK red (done first); (2) evidence
  table with a tier per cell; (3) wave251 table for the 22 allocated seats,
  legs decomposed, SL seats bracketed; (4) first-try bounded negative;
  (5) payload decode recomputed, not inherited; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite via the checker sub-agent.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave251 table (22 seats, squash order == done order 22/22), READY->LANDED
  point 816 s decomposed 642 s + 174 s, >=5 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill21 row t_2612130151534ebb4f landed its payload
`studies/git14-wave247-landing-1212.md` in the wave251 drain and flipped done
at 2026-12-13T02:29:37Z, 15th of 22 allocated seats in both squash and done
order. What does its note chain prove, what is its honest READY->LANDED, was
it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: the chain is complete on the git clock (one squash,
blob-identical at HEAD) and complete on the hub clock for this seat — this
brief relays its READY second, so git14's READY->LANDED is the point
816 s = 642 s READY->squash + 174 s squash->done, near the main-cohort median
931 s (rank 5 of 17 asc; rank 7 of 19 on the full relayed set). Spans compress
888 s -> 86 s -> 45 s on the relayed set (-802 s, -41 s), but the READY span
carries two late fill20b READYs; the main-17 cohort spans 419 s -> 78 s ->
39 s. Squash order and done order are identical 22/22, there is no FIX round
in evidence, and the payload's filing decode of this row recomputes exact
(0 s disagreement) — the wave239 generation's 41 s error did not repeat.

## Evidence table — audited row t_2612130151534ebb4f

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:53Z (row-id digits `261213015153`) | D | the row existed from that instant | when git14 claimed it |
| E2 | Claim / pickup | no claim second relayed in this brief for this row; no carrier in this clone (board not in clone) | NIC | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | no BURST, BRIEF-MIRROR or AGENT-PULSE instant for this row is relayed in this brief or found in this clone; the payload names that chain only as audit scope in its STUDY note (`studies/git14-wave247-landing-1212.md:52-58`) | B-text (payload) + NIC (seconds) | no mirror wait is in evidence for this seat | any pulse or BURST second for this row — the common-audit chain is named, not filled |
| E4 | SEEN note | no separated SEEN second or pytest line text in this brief; the brief relays the pair "SEEN+READY 02:16:01Z"; a SEEN before the newest READY is required for landing (`superleader/land_gate.py:110-159`) | NIC (second/text) + M (code form) | a SEEN existed at or before READY, by the gate's construction | the SEEN second or its pytest line |
| E5 | READY note (at/by/sha) | at 2026-12-13T02:16:01Z (brief pair); by git14; branch `burst/t_2612130151534ebb4f`; evidence sha `c0a63045449ceca399077e3504e192d4c670a444` (in-blob, `studies/git14-wave247-landing-1212.md:272`) | B (at) + B-text (by/branch/sha) | the row self-flagged READY with a named branch sha before landing | the sha's bytes (E6) |
| E6 | Builder commits | sha `c0a63045` unreachable here (`git cat-file -t` fatal, exit 128, measured); the payload states it is the commit that first added the file alone and a restatement commit replaces the placeholder READY line only (`:272-274`) | M (absence) + B-text | at least two builder commits (add, then READY restatement) were collapsed by the squash | either commit's second or bytes; a FIX leg with no git trace |
| E7 | Landed squash | `73a16aff746bf9fd21cd304b81ecd8829f637491`, parent `f547624303d3068e892f191466c5bb02a2f17338` (git20), author == committer = landing bot, both 2026-12-12T21:26:43-05:00 = 2026-12-13T02:26:43Z, 1 file +282 -0 (`studies/git14-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `85d702ead0be45fa27d15d04865e4c3163c72b55` at `73a16af` == blob at HEAD for the wave247 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | LANDED note / done_at | done 2026-12-13T02:29:37Z (brief); note text not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`) | B (at) + M (sha identity) | the row left the seat at this instant; squash->done = 174 s | the note's own text or any other hub second |
| E10 | First-try / FIX | exactly 1 squash in `--all --grep` names this row, and each of the other 21 allocated rows (n=1 each, each 1 file, measured); no FIX relayed for git14 in this brief; the gate holds on any FIX after the newest READY (`superleader/land_gate.py:134-137`), so the landing itself proves none came after it | M + B | a bounded negative for a FIX round after READY | a FIX note with no git trace before the final READY; whether the READY-restatement commit (E6) followed a FIX (no evidence it did) |
| E11 | Payload row-id spelling + filing decode | `t_2612130151534ebb4f` spelled correctly 4/4 at `studies/git14-wave247-landing-1212.md:6,28,245,272` (grep measured). Its E12 (`:120`) states its own row (the audited row here) filed 2026-12-13T01:51:53Z (D); the first-12-digits decode of the audited row gives the same 01:51:53Z — 0 s disagreement, recomputed this run | M (spelling, decode) + B-text (payload clock) | spelling agrees with the squash subject in all four places; the payload's derived filing clock survives recomputation this generation | which instant the hub recorded at filing (NIC) |
| E12 | Latencies + refill leg | filing->READY 1448 s; READY->squash 642 s; squash->done 174 s; READY->done 816 s (point); filing->done 2264 s (decode clock, E1); done -> probe1 02:30:39Z 62 s -> probe2 02:33:20Z 223 s -> this row filed 02:36:18Z (D) 401 s after done, 178 s after probe2 | B + D + M | every leg that can be a point is a point; the pre-READY leg (64.0% of filing->done) is priced beside the landing legs | claim, SEEN-separation and mirror seconds (NIC) |

## Wave position — wave251 allocated seats (22 commits, one drain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
READY/done from this brief, tier D filing from row-id digits. Legs are stdlib
`datetime` arithmetic recomputed this run, never inherited. Squash order and
done order are identical 22/22; among the 19 seats with relayed READY seconds,
READY order matches squash order too, up to one tie (git22/git30 both
02:12:16Z). The three SL seats (git5/git18/git28) relay no READY second, so
their READY legs stay brackets (READY->done in [squash->done, filing->done]:
git5 [174 s, 822 s], git18 [178 s, 1702 s], git28 [178 s, 1698 s]). These 22
are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | done (B) | R->sq s | sq->done s | R->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git42 | `13540f5` | 02:25:34Z | 02:10:16Z | 02:29:07Z | 918 | 213 | 1131 |
| 2 | git49 | `fce19d0` | 02:25:42Z | 02:10:25Z | 02:29:09Z | 917 | 207 | 1124 |
| 3 | git23 | `41a098b` | 02:25:53Z | 02:10:46Z | 02:29:11Z | 907 | 198 | 1105 |
| 4 | git24 | `f31ebdc` | 02:26:01Z | 02:10:55Z | 02:29:14Z | 906 | 193 | 1099 |
| 5 | git21 | `391268f` | 02:26:07Z | 02:11:51Z | 02:29:16Z | 856 | 189 | 1045 |
| 6 | git22 | `f50927d` | 02:26:19Z | 02:12:16Z | 02:29:18Z | 843 | 179 | 1022 |
| 7 | git30 | `c3e952e` | 02:26:22Z | 02:12:16Z | 02:29:20Z | 846 | 178 | 1024 |
| 8 | git18 | `a8822c4` | 02:26:24Z | NIC | 02:29:22Z | NIC | 178 | NIC |
| 9 | git28 | `2c1ba68` | 02:26:26Z | NIC | 02:29:24Z | NIC | 178 | NIC |
| 10 | git26 | `aabe60d` | 02:26:29Z | 02:13:09Z | 02:29:27Z | 800 | 178 | 978 |
| 11 | git16 | `4b4c063` | 02:26:31Z | 02:13:58Z | 02:29:29Z | 753 | 178 | 931 |
| 12 | git12 | `8e5d3f8` | 02:26:34Z | 02:14:03Z | 02:29:31Z | 751 | 177 | 928 |
| 13 | git15 | `593f961` | 02:26:36Z | 02:14:10Z | 02:29:33Z | 746 | 177 | 923 |
| 14 | git20 | `f547624` | 02:26:40Z | 02:14:33Z | 02:29:35Z | 727 | 175 | 902 |
| 15 | git14 | `73a16af` | 02:26:43Z | 02:16:01Z | 02:29:37Z | 642 | 174 | 816 |
| 16 | git17 | `2c82c76` | 02:26:45Z | 02:16:44Z | 02:29:39Z | 601 | 174 | 775 |
| 17 | git19 | `8f35816` | 02:26:48Z | 02:16:47Z | 02:29:42Z | 601 | 174 | 775 |
| 18 | git11 | `9b32b85` | 02:26:50Z | 02:17:12Z | 02:29:44Z | 578 | 174 | 752 |
| 19 | git13 | `20f07ba` | 02:26:52Z | 02:17:15Z | 02:29:46Z | 577 | 174 | 751 |
| 20 | git5 | `4b5d5ae` | 02:26:54Z | NIC | 02:29:48Z | NIC | 174 | NIC |
| 21 | git29 | `55b3ee0` | 02:26:57Z | 02:23:14Z | 02:29:50Z | 223 | 173 | 396 |
| 22 | git50 | `50e7c3a` | 02:27:00Z | 02:25:04Z | 02:29:52Z | 116 | 172 | 288 |

Derived wave numbers (all stdlib, this run): on the 19 relayed seats, READY
span **888 s** (02:10:16Z-02:25:04Z), squash span **86 s**
(02:25:34Z-02:27:00Z; same extremes on the full 22), done span **45 s**
(02:29:07Z-02:29:52Z; same extremes on the full 22); span differences -802 s
(READY->squash) and -41 s (squash->done), -843 s total. READY->done lags
(n=19) range 288-1131 s, median 928 s, mean 882.4 s; git14's 816 s ranks 7 of
19 ascending, position 15 of 22 on both squash and done clocks. Split by
cohort, the main 17 (excluding the two late fill20b READYs git29/git50) span
READY **419 s** (02:10:16Z-02:17:15Z) -> squash **78 s**
(02:25:34Z-02:26:52Z) -> done **39 s** (02:29:07Z-02:29:46Z), lags 751-1131 s,
median 931 s, mean 945.9 s, git14 rank 5 of 17. READY->squash legs run
577-918 s on the main cohort (116 s git50, 223 s git29 at the drain tail),
squash->done legs 172-213 s (falling 213 s -> 178 s over positions 1-10, then
a flat 172-178 s band; git14 174 s). Filing->done ages at the same seats run
822 s (git5) to 3151 s (git21) — filing age is queue time, not work time.

## Findings

**F1 — The relay habit regressed at the edges: 19 of 22, not 22 of 22.**
Wave247's brief relayed READY seconds for all 21 allocated seats and closed
every seat to a point. This brief relays none for the three SL rows
(git5/git18/git28), leaving their READY->done as brackets up to 1524 s wide
(git18 [178 s, 1702 s]) while their squash and done stamps are exact. Git14's
own leg still closes to the 816 s point because its READY second was relayed;
the habit needs a count check against the allocation, not goodwill (rule 1).

**F2 — The 888 s READY span is two late seats, not cohort spread.**
Git29 (READY 02:23:14Z) and git50 (02:25:04Z) flagged READY minutes after the
main cohort's last READY (02:17:15Z) and landed at the drain tail, so their
legs (396 s, 288 s) are drain-timing artefacts that stretch the relayed READY
span from the main cohort's 419 s to 888 s and pull the median from 931 s to
928 s. Span compression quoted on the pooled set (-843 s) mixes this cohort
boundary with true compression (-341 s READY->squash on the main 17:
419 s -> 78 s). Quote cohort-split spans before any lag ranking.

**F3 — Order is FIFO on every clock that exists (22/22, 19/19, one tie).**
Squash order == done order exactly. Among relayed seats, READY order ==
squash order, with git22/git30 tied at 02:12:16Z broken the same way on both
later clocks (git22 squash pos 6, git30 pos 7). The three SL seats insert at
squash positions 8, 9 and 20 with no READY clock to check them against —
their FIFO grade rests on squash/done only, which is exactly the gap F1 names.

**F4 — First-try in the bounded sense, for all 22 seats.**
Exactly one squash names each allocated row and each touches exactly one file
(E10, measured n=22); no FIX is relayed for any of them in this brief; and the
gate's hold-on-FIX-after-READY rule (`superleader/land_gate.py:134-137`)
means a landed row had no FIX after its newest READY at land time. The honest
grade stays bounded: a FIX before the final READY has no git trace, and
git14's builder sha is unreachable (E6), so "one squash, no FIX in evidence"
is the claim — never bare "first-try".

**F5 — The payload spells its row 4/4 and its filing decode now recomputes
exact (0 s).** `t_2612130151534ebb4f` agrees at `:6,28,245,272` of the wave247
payload, and that file's E12 states this row's filing as 01:51:53Z (D), which
the first-12-digits decode confirms to the second (E11). The wave239 payload
made a 41 s decode error for its subject (wave247 F5); this generation does
not. The lesson is unchanged — recompute, never inherit — because only
recomputation distinguishes the two cases (`evals/cases/README.md` class 5
repeat and class 12 done-without-evidence, the forms E11 follows).

**F6 — Pre-READY wait still dominates, but its share fell.**
Filing->READY is 1448 s of 2264 s filing->done (64.0%) for git14, against
81.7% for wave247's subject — because git14's READY->done leg (816 s) is a
larger share of a shorter filing->done age this wave, not because pickup got
faster in any measured sense (claim seconds are NIC, E2). Wave-wide,
filing->done ages span 822-3151 s while main-cohort READY->done spans only
751-1131 s, so any ranking by filing age mostly ranks queue pickup, not seat
work. Report both stamps.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or a tight bracket), **C2** replayability
(a second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay the READY second for every allocated seat on a fill brief — SL rows included — and verify the count equals the allocation before the probes: 19/22 here left git5/git18/git28 bracketed ([174 s, 822 s], [178 s, 1702 s], [178 s, 1698 s]) where wave247's 21/21 closed every seat to a point.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote cohort-split spans before any lag comparison: relayed-19 READY span 888 s vs main-17 419 s here, so the pooled -843 s compression mixes a late-cohort boundary (git29/git50 READY 02:23:14Z/02:25:04Z) with true compression; git14's 816 s is rank 5 of 17 main, not a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Decompose READY->LANDED into READY->squash (main cohort 577-918 s here) and squash->done (172-213 s, flat 172-178 s band after position 10) with separate owners (seat push vs lander pass), because pooling mixes a seat leg with a fleet leg.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Recompute every row-id decode in the audit; never inherit it: the wave247 payload passes this generation (0 s disagreement, spelling 4/4) where wave239 was 41 s wrong — only recomputation tells them apart.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — one squash per allocated row (`--grep` = 1, measured n=22, each 1 file) + "FIX rounds: none in evidence after final READY" + builder-sha reachability named — never bare "first-try".** | 4 | 4 | 5 | 5 | **18** |
| 6 | **Report the pre-READY share beside the landing legs (git14: 1448 s of 2264 s, 64.0%), because filing->done ages (822-3151 s here) rank queue pickup, not work.** | 4 | 5 | 5 | 4 | **18** |

**Winner: rule 1 (20/20, tie with rule 2 broken by order of execution) — DO
THIS FIRST: make the brief relay READY seconds for every allocated seat, SL
rows included, and count them against the allocation.** It is the only rule
here that converts unknowns into measurements at zero cost; wave247 proved it
at 21/21 and wave251 proves the cost of 19/22 (three brackets, one 1524 s
wide). Rule 2 lands in the same breath: without the cohort split, the pooled
888 s span invites false speed rankings. Rule 3 keeps the two owners separate.
Rule 4 is one recomputation per audit. Rules 5-6 stop the two overclaims this
wave's clocks otherwise invite.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_261213023618b28966): audited row done 2026-12-13T02:29:37Z, SEEN+READY 02:16:01Z, 22 allocations with done seconds and 19 READY seconds, probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E4/E5/E9/E12; wave table; F1, F2 |
| S2 | git replay this session at HEAD `fead2d08` (committer 2026-12-13T02:41:29Z): squash `73a16aff746bf9fd21cd304b81ecd8829f637491` (parent `f547624`, 1 file +282), blob `85d702ea` == HEAD blob, ancestor exit 0, builder sha `c0a63045` fatal, `--grep` = 1 per allocated row id (n=22), each squash 1 file, squash stamps for the wave table | 2026-12-13 | tool (60d) | E6/E7/E8/E10; F3, F4 |
| S3 | method: the audited row's own landed payload — `studies/git14-wave247-landing-1212.md` (squash `73a16af`, study date 2026-12-13): row spellings `:6,28,245,272`, READY/evidence sha `:272-274`, its E12 filing clock `:120`, its STUDY note `:46-85` | 2026-12-13 | method (2y) | E3/E5/E6/E11; F5 |
| S4 | method: wave244 precedent — `studies/git44-wave244-landing-1212.md` (last touch `828c859`, 2026-12-13): tier discipline, READY-sha-unresolvable form, leg decomposition and ranked-lesson scoring | 2026-12-13 | method (2y) | E6 tiering; F4; form |
| S5 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, FIX after it holds, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E4/E10; F4 |
| S6 | tool: hub-clock blindness in-clone — `burst/supervisor.py:102-106` `notes_of` drops note `at` (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E2/E9; provenance tiers |
| S7 | method: row-id decode — `tests/test_fill23_claim_to_land_1210.py:147-148` (last touch `ba08c52`, 2026-12-11): first-12-digits YYMMDDHHMMSS UTC filing decode used for E1/E11/E12 | 2026-12-11 | method (2y) | E1/E11/E12; wave table |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: evidence discipline — `evals/cases/README.md` (read this session, 2026-12-13): class 5 repeat-a-finished-study and class 12 done-without-evidence (`:55`), the forms E11/F5 follow | 2026-12-13 | method (2y) | F5; stand-down |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and rank above | 2026-12-13 | proven math | E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the
5), every tool source inside the 60-day threshold at the 2026-12-13 reference
date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave251-landing-1212.md`
  -> measured below on the committed file (>= 5, Done-when 1); red first was
  exit 2 on the missing file (stand-down above).
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave251-landing-1212.md`
  -> measured below (exit and `dated=` count on the READY note).
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213023618b28966`; sha `71096211e1b34ff94ae74a6f508e9eb5f82a1131` — the
commit that first added this file alone (one file). A restatement commit
replaces the placeholder sha only, adding no dated line, so the counts stand.

CHECK output (measured 2026-12-13 this session, checker run): brief CHECK **30** >= 5 required; freshness exit 0 `dated=20 oldest=2026-12-09 reference=2026-12-13`; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0).
