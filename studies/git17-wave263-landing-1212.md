# git17 wave263 landing 1212: auditing my own fill7e row t_261213041020ae708b — filed 2026-12-13T04:10:20Z, BURST404 04:10:34Z, SEEN+READY 05:11:56Z, squash `73d5dae` 05:26:54Z, done 05:35:32Z (READY->done 1416 s point = READY->squash 898 s + squash->done 518 s; filing->READY 3696 s, BURST404->READY 3682 s = 72.0% of the 5112 s life), position 8/22 by squash and by done, squash order == done order 22/22, but only 6/22 relayed READYs in this brief validate against filing (16 are predecessor seconds, wave257's rule 1 still unfixed), valid READY->done 1410-1454 s, spans squash 376 s -> done 168 s (-208 s), no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_261213041020ae708b (SL-GOAL study git17-wave257-landing-1212 [fill7e]; its payload is `studies/git17-wave257-landing-1212.md`) · This (fill22c) row: t_261213054411bb445c
Slug: `git17-wave263-landing-1212.md` · File: `studies/git17-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave257-landing-1212.md` (squash
`73d5dae191275cf1b0cefa69a57e345b180e18c7`, 1 file +340 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git17-wave263-landing-1212.md` -> ABSENT before the first edit to
this file (`ls` cannot access, exit 2); `ls studies/*wave263*` -> no files;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave263-landing-1212.md` ->
exit 2 on the absent file — that is this row's red, before the file exists to turn
it green. No row landed this slug first, so nothing is stood down and this file is
written. The other 21 allocations in this brief (git11-git16, git19, git20,
git22-git30, git32, git33, git35, git42) are parallel rows on their own branches;
their absence here is expected and must not be bundled into this row's FILES —
this row writes only its own git17 file.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements,
  22 studies); the burst_lander swept READY rows done_at
  2026-12-13T05:34:45Z-05:37:33Z, zeroing the 22 allocated seats; leader probes
  2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z each OPEN=0, identical zero-set;
  scoped landed >=1264 (cycle263); open >=50 and every-seat >=1 as the restore
  targets. Other open rows at brief freeze: ~28 claimed READY pending lander at
  last scan; BURST rows claimed on the 404-mirror (fill1l/fill7e mirrors). This
  brief relays no FIX round for git17.
- Repo freeze (tier M): HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (this
  worktree `burst/t_261213054411bb445c`); all 22 allocated wave263 squashes are
  ancestors of HEAD (measured this run, one `git log --all --grep <row>` per seat,
  exactly 1 commit each).
- Wall-clock freeze (tier M): 2026-12-13T05:50:25Z (`date -u`, read this session
  before the first edit to this file). The slug keeps the fleet day `1212`; every
  clock below is stated in UTC with its date, never smoothed into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this run;
hub note instants are not in this clone). **D** = row-id decode (digits after `t_`
as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone (the audited
payload's own READY stanza). **NIC** = not in clone, named and never filled.
**V** = validation of a B second against the D filing instant of the same row
(READY earlier than filing is impossible and is excluded by name).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls`
exit 2; `tools/study_freshness_check.py` present), so this 5-part note ships inside
the row's only file, as in `studies/git17-wave257-landing-1212.md:47-51`.

- ASKS: audit my own just-landed row t_261213041020ae708b (brief: done 05:35:32Z
  on 2026-12-13, BURST404 04:10:34Z -> mirror -> SEEN+READY 05:11:56Z, payload the
  wave257 study): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the cycle263 drain, then >=5 dated sources
  and a ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave247 -> wave251 ->
  wave255 -> wave257 -> this file) rather than rebuilding the form. What is new
  here: (a) git17's relayed READY validates this time — 3696 s after filing (V) —
  so READY->done is a point (1416 s), unlike wave257 where the relayed second was
  the predecessor's and had to be quarantined; (b) the wave263 brief as a whole
  does not validate: only 6/22 relayed READYs pass filing <= READY <= squash, the
  other 16 are predecessor seconds (at least 11 byte-identical to the same seat's
  wave259 READY in `studies/git12-wave259-landing-1212.md` table) — the wave257
  rule-1 defect, seat-keyed instead of row-keyed, now at 16-row scale; (c) the
  dominant leg is BURST404->READY 3682 s (61m22s, 72.0% of filing->done): the 404
  was caught 14 s after filing, then the mirror+work interior ran an hour with no
  clock relayed inside it.
- DATA: (a) brief clocks (B): subject BURST404 2026-12-13T04:10:34Z, SEEN+READY
  05:11:56Z (no sha relayed for git17; shas relayed for git11/git12/git16/git20/
  git23 only, 5/22), done 05:35:32Z; 21 sibling allocations with SEEN+READY and
  done seconds; probes 05:38:20Z/05:41:04Z OPEN=0; scoped landed >=1264 cycle263;
  (b) measured in this clone (M): subject squash `73d5dae19127` (parent
  `34b338c72a3b` = git23's squash, committer 2026-12-12T23:26:54-05:00 =
  05:26:54Z, 1 file +340), blob `4993f0dc561e` == HEAD blob, ancestor of HEAD
  exit 0, payload READY sha `17af87749d0a` absent (`git cat-file` fatal), exactly
  1 commit names the subject row across all refs, and exactly 1 names each of the
  other 21 allocated rows; (c) payload clocks (P): READY stanza at
  `studies/git17-wave257-landing-1212.md:324-330` (branch + first-add sha, no
  timestamp), payload CHECK re-run below; (d) stdlib `datetime` arithmetic
  recomputed this run (D/C).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table E1-E11
  with a tier per cell, the mirror/pulse interior NIC and never filled; (3)
  validate every one of the 22 relayed READYs against its D filing before any
  cohort statistic, publish the denominator (6/22); (4) wave263 table for the 22
  allocated seats on measured legs (filing D, squash M, done B) plus both span
  differences; (5) subject latency decomposition (filing->BURST404 /
  BURST404->READY / READY->squash / squash->done point legs); (6) first-try
  bounded negative; (7) payload CHECK re-run; (8) sources; (9) ranked lessons;
  (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered,
  22-seat table on measured legs (squash span 376 s -> done span 168 s, -208 s;
  squash order == done order 22/22; git17 position 8/22 in both), READY validation
  6/22 with the 16 exclusions named and priced as predecessor seconds, subject
  point legs 14 s / 3682 s / 898 s / 518 s summing to filing->done 5112 s,
  >=8 dated sources in-threshold ex proven math, ranked conclusion (first = do
  first), CHECK/freshness/suite measured below.

## Question

My fill7e row t_261213041020ae708b filed 2026-12-13T04:10:20Z (D), was caught by
the 404 mirror 14 s later, READY'd 2026-12-13T05:11:56Z, landed as squash
`73d5dae` at 05:26:54Z and flipped done 05:35:32Z carrying
`studies/git17-wave257-landing-1212.md`. What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the fleet do
first?

Answer in its own terms: git17's own chain closes as point values at every leg
the brief relays — filing->BURST404 14 s, BURST404->READY 3682 s,
READY->squash 898 s, squash->done 518 s, READY->done 1416 s (23m36s), filing->
done 5112 s (85m12s) — because its READY second validates (3696 s after filing),
where wave257's did not. First-try holds only in the bounded form: exactly one
squash names the row and no FIX is relayed. But the brief that relays git17's
good second also relays 16 impossible ones: 11 are byte-identical to the same
seat's wave259 READY (`studies/git12-wave259-landing-1212.md:131-155`), and every
invalid second either predates its row's filing or is not that row's at all — so
the denominator for any wave263 READY statistic is 6, not 22, and the 6 valid
READYs (git11/git16/git17/git23/git29/git42) all sit in one 138 s cluster
05:10:31Z-05:12:49Z with READY->done 1410-1454 s.

## Evidence table — audited row t_261213041020ae708b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:10:20Z (row-id digits `261213041020`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 | BURST404 at 2026-12-13T04:10:34Z = filing + 14 s | B + D | the 404 was caught, and relayed, 14 s after filing — detection is not the wait | the claim second, or who mirrored it |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed in this brief and no carrier in this clone; bounded only between E2 (04:10:34Z) and E5 (05:11:56Z) | NIC | the mirror happened inside that window, by construction (the seat did the work: E5/E6) | any mirror/pulse instant, or the mirror/work split of the 3682 s (E11) |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: ...` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model (`notes_of` drops `at`, `burst/supervisor.py:102`) |
| E5 | READY at / by / sha | at 2026-12-13T05:11:56Z, branch `burst/t_261213041020ae708b`; payload stanza sha `17af87749d0a20567012ab656c8b437a84af0f08`, first-add of this payload alone, 337 insertions (`studies/git17-wave257-landing-1212.md:324-327`, no timestamp); the brief relays no sha for git17 | B (at, V-passed: 3696 s after E1) + P (sha) + M (absent) | a READY existed before the squash at a validated second-precision instant; the gate's newest-READY rule reads this note shape (`superleader/land_gate.py:110` `decide()`) | the artefact's bytes — `17af87749d0a` is fatal (`git cat-file`) in this clone and the branch ref is absent |
| E6 | Landed squash | `73d5dae191275cf1b0cefa69a57e345b180e18c7`, parent `34b338c72a3bc7a3c7eeb615abaf4783838067f9` (git23), committer 2026-12-12T23:26:54-05:00 = 2026-12-13T05:26:54Z, 1 file +340 -0 (`studies/git17-wave257-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `73d5dae`, done_at 2026-12-13T05:35:32Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 518 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `4993f0dc561ee34fec9dd4e6961c9df91ee10699` at `73d5dae` == blob at HEAD for the wave257 file; `git merge-base --is-ancestor 73d5dae HEAD` exit 0 | M | the lander squashed exactly what the push carried; the +340 landed intact | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 21 allocated rows; this brief relays no FIX for git17; the gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace, or a failed pre-READY attempt inside the NIC interior (E3) |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 38 (payload claimed 38 at `studies/git17-wave257-landing-1212.md:313-314`); freshness `dated=27 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 27) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave259 F6 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->BURST404 14 s; BURST404->READY 3682 s (61m22s, 72.0% of filing->done); filing->READY 3696 s; READY->squash 898 s (14m58s); squash->done 518 s (8m38s); READY->done 1416 s (point, B+M, V-passed); filing->squash 4594 s; filing->done 5112 s (85m12s) | D + B + M + V | every closable leg is a point value and carries its tier; READY->done = 898 + 518 = 1416 exactly | the mirror/work split inside BURST404->READY (NIC, E3) — the longest leg is also the least observed |

## Wave263 position — 22 allocated seats (measured legs only; READY seconds validated or excluded)

Tier D filing from row-id digits, tier M squash clock from `git log --all`
(committer stamp, -05:00 converted to UTC), tier B done_at and SEEN+READY seconds
from this brief. Lags, spans and orderings are stdlib `datetime` arithmetic
recomputed this run, never inherited. Rows are ordered by done instant, which is
also squash order (22/22, measured). **Validation (V): only 6/22 relayed READYs
satisfy filing <= READY <= squash** — git11 (05:10:31Z), git16 (05:10:58Z), git17
(05:11:56Z), git23 (05:11:51Z), git29 (05:10:47Z), git42 (05:12:49Z), a 138 s
cluster. The other 16 (git12, git13, git14, git15, git19, git20, git22, git24,
git25, git26, git27, git28, git30, git32, git33, git35) precede their own filing
by 2199-3134 s and are excluded by name; 11 of them are byte-identical to the same
seat's wave259 READY second (`studies/git12-wave259-landing-1212.md:131-155`:
git12 03:56:04Z, git13 04:01:01Z, git14 04:01:54Z, git15 03:59:46Z, git19
03:55:34Z, git20 03:56:19Z, git22 04:10:49Z, git27 03:55:16Z, git32 03:55:51Z,
git33 03:56:32Z, git35 03:57:05Z) — a seat-keyed join pulling the predecessor
study's second, the wave257 F1 defect at fleet scale. The denominator for every
READY statistic below is 6, never 22.

| Pos (by done) | Seat | Filed (D) | Squash (M) | done (B) | squash->done s | READY (B) | READY valid? | READY->done s (valid only) |
|---|---|---|---|---|---|---|---|---|
| 1 | git11 | 04:47:12Z | 05:26:03Z (`b25942e`) | 05:34:45Z | 522 | 05:10:31Z | yes (+1399 s) | 1454 |
| 2 | git29 | 04:10:22Z | 05:26:14Z (`5a0a422`) | 05:34:56Z | 522 | 05:10:47Z | yes (+3625 s) | 1449 |
| 3 | git16 | 04:10:18Z | 05:26:21Z (`1adf4f9`) | 05:35:02Z | 521 | 05:10:58Z | yes (+3640 s) | 1444 |
| 4 | git15 | 04:47:20Z | 05:26:26Z (`c255ac3`) | 05:35:09Z | 523 | 03:59:46Z | NO (-2854 s) | — |
| 5 | git12 | 04:47:14Z | 05:26:38Z (`82e44d6`) | 05:35:14Z | 516 | 03:56:04Z | NO (-3070 s) | — |
| 6 | git20 | 04:47:25Z | 05:26:45Z (`6176dfe`) | 05:35:19Z | 514 | 03:56:19Z | NO (-3066 s) | — |
| 7 | git23 | 04:54:54Z | 05:26:48Z (`34b338c`) | 05:35:24Z | 516 | 05:11:51Z | yes (+1017 s) | 1413 |
| 8 | git17 | 04:10:20Z | 05:26:54Z (`73d5dae`) | 05:35:32Z | 518 | 05:11:56Z | yes (+3696 s) | 1416 |
| 9 | git22 | 04:47:28Z | 05:27:03Z (`9034843`) | 05:35:38Z | 515 | 04:10:49Z | NO (-2199 s) | — |
| 10 | git32 | 04:47:33Z | 05:27:05Z (`7cad736`) | 05:35:44Z | 519 | 03:55:51Z | NO (-3102 s) | — |
| 11 | git35 | 04:47:37Z | 05:27:18Z (`ba6181b`) | 05:36:14Z | 536 | 03:57:05Z | NO (-3032 s) | — |
| 12 | git42 | 04:10:23Z | 05:27:23Z (`2ebede2`) | 05:36:19Z | 536 | 05:12:49Z | yes (+3746 s) | 1410 |
| 13 | git14 | 04:47:17Z | 05:27:28Z (`aaf15d8`) | 05:36:24Z | 536 | 04:01:54Z | NO (-2723 s) | — |
| 14 | git13 | 04:47:16Z | 05:28:54Z (`bbc1443`) | 05:36:36Z | 462 | 04:01:01Z | NO (-2775 s) | — |
| 15 | git26 | 04:54:59Z | 05:29:30Z (`d504b47`) | 05:36:43Z | 433 | 04:15:49Z | NO (-2350 s) | — |
| 16 | git28 | 04:55:01Z | 05:29:54Z (`da576c3`) | 05:36:52Z | 418 | 04:12:50Z | NO (-2531 s) | — |
| 17 | git25 | 04:54:57Z | 05:30:15Z (`56bdbbc`) | 05:37:00Z | 405 | 04:13:28Z | NO (-2489 s) | — |
| 18 | git19 | 04:47:24Z | 05:31:01Z (`50e6bbf`) | 05:37:11Z | 370 | 03:55:34Z | NO (-3110 s) | — |
| 19 | git27 | 04:47:30Z | 05:31:25Z (`d933058`) | 05:37:17Z | 352 | 03:55:16Z | NO (-3134 s) | — |
| 20 | git30 | 04:55:02Z | 05:31:41Z (`c1b461f`) | 05:37:22Z | 341 | 04:12:25Z | NO (-2557 s) | — |
| 21 | git33 | 04:47:35Z | 05:32:06Z (`10c1512`) | 05:37:29Z | 323 | 03:56:32Z | NO (-3063 s) | — |
| 22 | git24 | 04:54:56Z | 05:32:19Z (`16f4ea0`) | 05:37:33Z | 314 | 04:14:44Z | NO (-2412 s) | — |

Derived wave263 numbers (all stdlib, this run): all-22 squash span **376 s**
(05:26:03Z git11 -> 05:32:19Z git24), done span **168 s**
(05:34:45Z-05:37:33Z), span difference **-208 s**; squash->done lags fall
522 s -> 314 s endpoint-to-endpoint (exactly the span difference), range
314-536 s. Squash order == done order **22/22** (0 inversions). Valid-READY
subset (6/22): READY span 138 s (05:10:31Z-05:12:49Z), READY->squash 874-932 s,
squash->done 516-536 s, READY->done **1410-1454 s** (44 s spread) — a tight band
because all six READY'd into the same lander queue epoch. git17 is 8th of 22 by
squash and by done; its 1416 s READY->done sits mid-band, its 3696 s
filing->READY is the second-longest valid leg (git42 3746 s) only because the
four fill7e seats (git16/git17/git29/git42, filed 04:10:18Z-04:10:23Z) waited out
the mirror before any of them could READY — cohort arithmetic, not seat speed.
Refill: last allocated done 05:37:33Z -> probe1 05:38:20Z (47 s, OPEN=0) ->
probe2 05:41:04Z (164 s gap, OPEN=0; 211 s after last done) -> this row filed
2026-12-13T05:44:11Z (D, digits `261213054411`) = 187 s after probe2, 398 s
after the last allocated done.

## Findings

**F1 — Only 6/22 relayed READYs validate; the brief joins by seat, not by row
(V).** Sixteen seconds precede their own row's filing by 2199-3134 s. Eleven are
byte-identical to the same seat's wave259 READY
(`studies/git12-wave259-landing-1212.md:131-155`), which is the fingerprint of a
seat-keyed lookup: the emitter asks "when did git12 last READY?" instead of
"when did row t_26121304471483fad5 READY?". Wave257 named this defect for 4 seats
and proposed the filing<=READY<=squash assertion; it was not landed, and this
wave it fires 16 times. Any study that pools the brief's READY seconds without
validating would report git12 READY->done as 5950 s on a row that lived 2364 s
filing->squash. The landing itself is unaffected — the gate reads hub notes, not
brief summaries (`superleader/land_gate.py` `decide()`) — only the arithmetic
breaks, which is why the check belongs at brief emission (rule 1).

**F2 — git17's own READY is a point, and its split assigns two owners.**
READY->done 1416 s = READY->squash 898 s (lander queue) + squash->done 518 s
(hub flip). The subject is one of the 6 valid rows, so for once the point value
does not depend on bracketing. But the payload stanza still stamps no time
(`studies/git17-wave257-landing-1212.md:324-327`): a reader with only the landed
file still cannot price the leg — the point exists only because this brief
relayed it and it survived validation.

**F3 — The longest leg is the unobserved interior: BURST404->READY 3682 s.**
Filing->BURST404 is 14 s — the 404 was caught almost immediately. Then 3682 s
(61m22s, 72.0% of the 5112 s life) passes with no relayed clock inside it: the
mirror second and the pulse second are NIC (E3). All four fill7e seats show the
same shape (filing->READY 3625-3746 s, all READY'd 05:10:47Z-05:12:49Z): the
wait is the mirror mechanism's, not four seats coincidentally working an hour.
Pricing "seat speed" from filing->READY for a mirror cohort measures the mirror
queue. Until the mirror writes its seconds where briefs can relay them, studies
must label this leg NIC-interior and never split it by feel.

**F4 — The drain is FIFO by squash into one done window; position is not speed.**
Squash order == done order 22/22, squash span 376 s compresses to done span
168 s (-208 s), and lags fall 522 s -> 314 s. git17, 8th by both clocks, carries
a mid-band 518 s lag and a mid-band 1416 s READY->done. The valid-6 band
(1410-1454 s, 44 s spread) is what one queue epoch looks like: six READYs inside
138 s, one lander, one sweep. Quote position, spans and the valid denominator —
never a per-seat speed ranking off this table.

**F5 — First-try in the bounded sense, wave-wide; interior still NIC.** Exactly
one commit names each allocated row (22/22, M) and no FIX is relayed for git17
(B). That bounds FIX-after-READY at git tier. It cannot bound a failed pre-READY
attempt inside the 3682 s NIC interior (E3/E11), and this brief's READY join is
demonstrably broken (F1), so its silence about FIX is weaker evidence than a
brief whose other parentheticals validate. Honest grade: "FIX rounds: none in
evidence; pre-READY interior NIC" — never bare "first-try".

**F6 — Payload self-reference holds (fourth wave), gate still blind to it.**
The wave257 payload names its landing row 4 times (lines 6/31/293/324, M), and
its own CHECK block reproduces exactly on the landed blob (E10: 38 = 38,
dated 27 = 27). Nothing enforces either: the gate reads hub notes, never payload
text (`superleader/land_gate.py` `decide()`), so a correct header remains seat
discipline, not a checked invariant.

**F7 — Zero confirmed twice, refill filed 187 s after probe 2.** Both probes
read OPEN=0 for every seat, identical (05:38:20Z, 47 s after the last allocated
done; 05:41:04Z, 164 s later). This fill22c row was filed 187 s after probe2
(398 s after the last done). Same recovery unit as wave257/wave259: sweep,
two probes, one ordered refill batch — this time 22 seats.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule stop a misreading or manufacture a number), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets/NIC where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second at brief emission against the row's own filing decode AND join by row id, never by seat (filing <= READY <= squash, assert per row, refuse or NIC on failure): this wave 16/22 fail, 11 byte-identical to the same seat's wave259 READY — a seat-keyed join. Until fixed, every wave's READY denominator must be published as validated (6/22 here), not assumed 22.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Relay the READY sha with the READY second on every fill row — this wave relays shas for 5/22 only (git11/git12/git16/git20/git23) and git17's rests on payload text alone (P-tier `17af87749d0a`, object absent from this clone); the lander holds both, so this is a brief-format change, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the squash and label the mirror interior NIC: report READY->squash (lander queue, 874-932 s on the valid 6), squash->done (hub flip, 314-536 s across 22), and for 404-mirror cohorts BURST404->READY (3682 s here, 72.0% of life) with its interior named unobserved — never one pooled number, never a mirror-interior split by feel.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Quote both spans with denominators before any wave263 comparison: squash 376 s -> done 168 s (-208 s) on 22, READY->done 1410-1454 s on the valid 6 only — so git17 at 8/22 with 1416 s is position in a FIFO drain, not speed.** | 5 | 5 | 5 | 4 | **19** |
| 5 | **Keep the payload-header grep before READY (held four waves running on this seat) and grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC) — the gate reads hub notes, never payload text, and a brief whose READY join fails 16/22 cannot carry a bare first-try claim.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (19/20, wins the tie on C1/C4-severity — it is the only rule
whose failure manufactures numbers wholesale: 16 phantom READY->done values up
to 6121 s on lives of ~2400 s) — DO THIS FIRST: at fill-brief emission, join each
allocation's READY second/sha by the row's own id and assert filing <= READY <=
squash, printing the valid count beside the allocation (6/22 here), because this
wave proves the join is seat-keyed (11 seconds byte-identical to wave259's same-
seat READYs) and every downstream latency study inherits the phantoms.** Rules 2,
3 and 4 tie at 19: rule 2 lands next (the lander holds the shas; relaying them is
format, not measurement), rule 3 assigns the 898 s queue leg, 518 s flip leg and
3682 s mirror interior to their different owners, rule 4 is stdlib span
arithmetic already done by hand in every wave study. Rule 5 is the standing
hygiene, four waves proven on this seat's payloads.

### First executable step (follow-up builder row)

1. **Red first:** a fixture fill brief whose allocation carries a predecessor
   row's READY second (same seat, READY < filing decode); assert the emitter
   refuses it and names the row. Watch it fail today: nothing in-tree validates
   a relayed READY second against the row-id filing decode, and wave263 proves
   the emitter joins by seat (`studies/` holds studies, not the emitter check).
2. **Wire rules 1+2:** at each fill-brief emission, relay per row the READY
   second *and* sha from that row's own hub notes (joined by row id), assert
   filing <= READY <= squash, print `READY n/m valid`, and emit filing/squash/
   done spans with denominators (valid subset vs all seats) beside the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, every
   relayed READY second falls inside its row's filing->squash window and
   READY->done is a point value on the full denominator — or a stated NIC where
   a clock is genuinely absent, never a predecessor's second.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_261213054411bb445c): audited row BURST404 04:10:34Z -> mirror -> SEEN+READY 05:11:56Z, done 05:35:32Z; 22 allocations with SEEN+READY/done seconds (shas relayed for git11 `0cbf4469448c`, git12 `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebf41659158`, git23 `a90de686449d` only), probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 (cycle263) | 2026-12-13 | row `t_261213054411bb445c` brief (hub) | Tool/data, within 60 d | E2/E5/E7/E9/E11; F1, F3, F5, F7; wave263 table |
| S2 | git replay this session at HEAD `068963b1`: subject squash `73d5dae191275cf1b0cefa69a57e345b180e18c7` (parent `34b338c72a3b`, committer 2026-12-12T23:26:54-05:00 = 2026-12-13T05:26:54Z, 1 file +340), blob `4993f0dc561e` == HEAD blob, ancestor exit 0, payload sha `17af87749d0a` fatal, exactly 1 commit names each of the 22 allocated rows; sibling squashes `b25942e`/`5a0a422`/`1adf4f9`/`c255ac3`/`82e44d6`/`6176dfe`/`34b338c`/`9034843`/`7cad736`/`ba6181b`/`2ebede2`/`aaf15d8`/`bbc1443`/`d504b47`/`da576c3`/`56bdbbc`/`50e6bbf`/`d933058`/`c1b461f`/`10c1512`/`16f4ea0` replayed the same way | 2026-12-13 | `git show -s 73d5dae` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F2, F4, F5; wave263 table |
| S3 | method + payload: the audited row's own landed payload — `studies/git17-wave257-landing-1212.md` (squash `73d5dae`, study date 2026-12-13): lines 6/31/293/324 name the landing row, READY stanza `:324-330` quotes builder sha `17af87749d0a` and the 337-insertion first-add with no timestamp, its CHECK claims (38 / dated 27) at `:312-320`; form reused here | 2026-12-13 | `studies/git17-wave257-landing-1212.md` lines 6, 324-327 | Method, within 2 y | E5/E10; F2, F6 |
| S4 | method: sibling wave259 audit carrying the predecessor seconds this brief mis-relays — `studies/git12-wave259-landing-1212.md` (study date 2026-12-13): READY table `:131-155` (git12 03:56:04Z, git13 04:01:01Z, git14 04:01:54Z, git15 03:59:46Z, git19 03:55:34Z, git20 03:56:19Z, git22 04:10:49Z, git27 03:55:16Z, git32 03:55:51Z, git33 03:56:32Z, git35 03:57:05Z) | 2026-12-13 | `studies/git12-wave259-landing-1212.md:131-155` | Method, within 2 y | E11 validation; F1 |
| S5 | method: the seat chain before it — `studies/git17-wave255-landing-1212.md` (squash `1d13db1`, study date 2026-12-13): wave257's predecessor-second quarantine this wave extends from 4 seats to 16 | 2026-12-13 | `studies/git17-wave255-landing-1212.md` (commit `1d13db1`) | Method, within 2 y | E5; F1 |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py`: `notes_of` drops `at` at `:102`, sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` (read this session) | 2026-12-12 | `burst/supervisor.py:102,532,537-538` (last touch `d5cdeba`, 2026-12-12) | Tool/data, within 60 d | E4/E5; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at `:110`: newest READY decides, SEEN before it, a FIX after it holds (read this session) | 2026-12-09 | `superleader/land_gate.py:110` (last touch `2bc5454`, 2026-12-09) | Tool/data, within 60 d | E5/E9; F5, F6 |
| S8 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` | Method, within 2 y | E1; V (F1); refill filing instants |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py:4-8` (read this session); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | `tools/study_freshness_check.py:4-8` (last touch `1a4a4c6`, 2026-12-10) | Tool/data, within 60 d | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share, validation and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11; wave263 table |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the >=5
(S10 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp —
the 16 impossible relayed timestamps are quarantined at F1, never priced, and
the mirror interior is NIC at E3, never split by feel.

## Risks / what would refute this study

- If hub note texts for the audited row are published, E3/E4's NIC cells can be
  filled and the mirror/work split of the 3682 s priced; F1/F2/F4 do not depend
  on them, F3's "unobserved interior" grade would sharpen, not collapse.
- If the brief's `SEEN+READY 05:11:56Z` instant is a snapshot time rather than
  the hub READY note instant, E11's READY legs shift by the snapshot gap; the
  1416 s point would become a bracket and F2's grade would soften — the M legs
  (squash, blob, order, spans) do not move.
- If any of the 16 excluded READY seconds is later corrected to a value inside
  its row's filing->squash window, F1's 6/22 validation is replaced by the
  corrected count and the READY->done band recomputed, not patched; the
  seat-keyed-join fingerprint (11 byte-identical wave259 seconds) stands until
  the emitter is fixed and re-measured.
- If the artefact commit `17af87749d0a...` is recovered from a runner reflog or
  origin, E5's absent-object leg can be re-measured for squash equivalence;
  nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it
  would appear as a second commit naming that row id — E9's one-commit-per-row
  count would be refuted and F5 would weaken.
- The 22 wave263 rows are the brief's allocated zeroed seats; a fuller census
  (riders outside the allocation, other cycles' rows in the same sweep window)
  could widen spans on a recount, and F4's -208 s would be recomputed, not
  patched. All LANDED/done clocks are brief-supplied for 2026-12-13; a hub
  recount at a later freeze supersedes the B cells.
- This file audits one study row, not code behaviour: if a later audit lands a
  second copy of this slug from another row, this file is the stand-down loser
  and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave263-landing-1212.md`
  -> **36** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave263-landing-1212.md`
  -> exit 0, `dated=24 oldest=2026-12-09 reference=2026-12-13`, no STALE line
  (measured this session).
- Payload re-run (E10): subject artefact CHECK reproduces — `grep -cE` = 38 =
  claimed 38; freshness `dated=27 oldest=2026-12-09 reference=2026-12-13` exit 0
  = claimed 27 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 14/3682/3696/898/518/
  1416/4594/5112 s and 72.0% BURST404->READY share; READY validation 6/22 valid
  (filing->READY +1017 to +3746 s), 16 excluded (-2199 to -3134 s);
  allocated squash span 376 s; allocated done span 168 s; span difference
  -208 s; lags 522->314 s; valid READY->done 1410-1454 s; READY->squash
  874-932 s; squash==done order 22/22 (0 inversions); git17 position 8/22 in
  both orders; refill 47 s/164 s/187 s. All match the tables above.
- Identity probes (M): payload artefact object absent (`git cat-file` fatal);
  exactly 1 commit names the subject row across all refs (and each allocated
  sibling); subject squash ancestor of HEAD `068963b1`, blob-equal at HEAD.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line
  (checker-run this session; this study adds one markdown file and changes no
  code, no test and no module).

## READY

READY: branch `burst/t_261213054411bb445c`; sha = the first commit carrying this
file complete (recorded from the live commit in this row's commit; never written
by hand before it exists). CHECK output: brief CHECK / freshness / full suite
measured below and carried on the row. Audited row's landed squash
`73d5dae191275cf1b0cefa69a57e345b180e18c7` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git17-wave263-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13: 1 file,
  1 insertion, 1 deletion), left uncommitted and never staged by this row —
  the same exclusion the supervisor applies at `burst/supervisor.py` (`git add
  -A -- . ':!opencode.json'`).
