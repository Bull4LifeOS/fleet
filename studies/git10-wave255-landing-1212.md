# git10 wave255 landing 1212: auditing my own fill21 row t_2612130151474f1cc0 — SEEN+READY 03:10:44Z sha `b099be323ab1` (brief), squash `edb311b` 03:25:54Z, done 03:31:48Z (READY->done 1264 s = queue 910 s valid-wave minimum + flip 354 s second-highest), position 2/23 in READY/squash/done, first-try-in-evidence bounded, refill 181 s after probe 2

Study date: 2026-12-13
Seat: git10 · Audited row: t_2612130151474f1cc0 (SL-GOAL study git10-wave247-landing-1212 [fill21]; its payload is `studies/git10-wave247-landing-1212.md`) · This (fill23) row: t_261213034211033220
Slug: `git10-wave255-landing-1212.md` · File: `studies/git10-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git10-wave247-landing-1212.md` (squash `edb311bf0cbd3f172d3a4270c5892ed1a55cb624`, 1 file +327 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git10-wave255-landing-1212.md` -> ABSENT before the first edit to
this file (exit 1); the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent
file exits 2 — that is this row's red, before the file exists to turn it green. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); burst_lander
  swept READY rows done 03:31:45Z-03:33:11Z on 2026-12-13, zeroing the 23 allocated
  seats; leader probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z each OPEN=0,
  identical zero-set; scoped landed >=1167 (cycle255); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`
  (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z); the audited squash is an
  ancestor of HEAD (measured this run, exit 0).
- Wall-clock freeze (tier M): 2026-12-13T05:05:13Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled. **V** = validation of a B
second against the D filing instant of the same row (READY earlier than filing is impossible).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git10-wave247-landing-1212.md:49-92` and
`studies/git12-wave255-landing-1212.md:39-85`.

- ASKS: audit my own just-landed row t_2612130151474f1cc0 (brief: done 03:31:48Z,
  SEEN+READY 03:10:44Z sha `b099be323ab1`) [fill21]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own chain (`git10-wave241` -> `git10-wave247` -> this file),
  not rebuild it. What is new here: (a) git10 is position 2/23 here, so its legs diverge —
  READY->squash 910 s is the valid-wave minimum while squash->done 354 s is second-highest,
  and the pooled 1264 s (second-highest valid total) hides both extremes; (b) the brief
  relays builder sha `b099be323ab1`, which is not in the payload bytes (payload READY stanza
  `studies/git10-wave247-landing-1212.md:317-323` says the sha is on the row note) and is
  absent in this clone (`git cat-file` fatal exit 128, measured) — a third state beside
  git12's relayed-but-absent artefact and git32's stale relay; (c) valid READYs span 145 s
  but squashes span 216 s (expansion, unlike wave247's -109 s into squash), then done spans
  79 s, so the -137 s squash->done span difference repeats wave247's -137 s by a different
  route; (d) the same span difference with different leg signs is the pairing trap this
  seat's wave247 predecessor (1061 s at position 7/21) now brackets.
- DATA: (a) brief clocks (B): subject SEEN+READY 03:10:44Z sha `b099be323ab1`, done
  03:31:48Z; 22 sibling allocations (20 with SEEN+READY+done, git6 done only, git32 with
  an invalid READY second); probes 03:36:21Z/03:39:10Z OPEN=0; scoped landed >=1167
  cycle255; (b) measured in this clone (M): subject squash `edb311bf0cbd` (parent
  `3eb76d1d51d2` git17, committer 2026-12-12T22:25:54-05:00 = 03:25:54Z, 1 file +327),
  blob `7a132a780dbb` == HEAD blob, ancestor exit 0, artefact `b099be323ab1` absent
  (fatal exit 128), `b099be323ab1` absent from payload bytes (grep exit 1), exactly 1
  commit names the subject row across all refs, HEAD window 03:24:00Z-03:30:00Z holds 25
  commits (23 allocated + git1 `34ddc68` 03:27:17Z + git5 `d55de4e` 03:29:21Z);
  (c) payload clocks (P): READY stanza at `studies/git10-wave247-landing-1212.md:317-323`
  (branch, sha on row note, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against its D filing before any cohort
  statistic; (4) wave255 table for the 23 allocated seats with squash stamps from git;
  (5) READY->squash / squash->done split and order comparisons on the valid set;
  (6) first-try bounded negative wave-wide; (7) payload CHECK re-run; (8) sources;
  (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave255 table
  (23 seats, git squash stamps), subject READY->done point 1264 s split 910 s + 354 s
  (queue-min/flip-second-highest named), READY validation excluding git32 by name
  (denominator 21), drain order squash==done 23/23 and valid READY order 21/21, 9 dated
  sources, ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill21 row t_2612130151474f1cc0 landed in the 03:31:45Z-03:33:11Z sweep at
03:31:48Z, carrying `studies/git10-wave247-landing-1212.md`. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it first-try,
where does it sit in the wave255 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M+B); READY->done is the point 1264 s because the
brief relays the READY second (03:10:44Z) and it validates against filing (E5/E11);
the 1264 s splits into a 910 s lander queue (READY->squash, the valid-wave minimum) and a
354 s hub flip (squash->done, second-highest) — pooled, git10 looks merely second-slowest,
split, it is extreme in opposite directions on the two owners' legs; first-try holds in
the bounded sense wave-wide — exactly one commit names each allocated row and no FIX is
relayed for the subject (E9); and the drain is FIFO by valid READY into a fixed sweep
epoch: squash order == done order 23/23, valid READY order preserved 21/21 once git32's
impossible READY is excluded by name (F2/F3).

## Evidence table — audited row t_2612130151474f1cc0

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:47Z (row-id digits `261213015147`) | D | the row existed from that instant | when git10 claimed it |
| E2 | Brief allocation | the fill21 cycle247 replacement naming `studies/git10-wave247-landing-1212.md` as this seat's file; now the subject of this fill23 cycle255 allocation | P (payload header `studies/git10-wave247-landing-1212.md:4-6`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`); this brief relays no seconds for these legs for git10 | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_2612130151474f1cc0`; payload stanza (`studies/git10-wave247-landing-1212.md:317-323`) carries branch + "sha recorded on the row note" and **no timestamp and no sha bytes**; the READY second 2026-12-13T03:10:44Z and sha `b099be323ab1` are brief-relayed and the second validates: 4737 s after E1 filing (V) | P + B + M (code form) + V | a READY existed before the squash, naming this branch, at a second-precision instant | the artefact's bytes — `git cat-file b099be323ab1` is fatal (exit 128) in this clone, `b099be323ab1` grep-absent from payload bytes (exit 1), and the branch ref is absent |
| E6 | Landed squash | `edb311bf0cbd3f172d3a4270c5892ed1a55cb624`, parent `3eb76d1d51d256f59f47a4630099264a53a28045` (git17), committer 2026-12-12T22:25:54-05:00 = 03:25:54Z, 1 file +327 -0 (`studies/git10-wave247-landing-1212.md`); child git50 `637148c` | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T03:31:48Z (sha `edb311b` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 354 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `7a132a780dbb57f084e27bc3fa6d9d108134d9ca` at `edb311b` == blob at HEAD for the wave247 file; ancestor of HEAD exit 0; `git log --all -- studies/git10-wave247-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and 1 names each of the other 22 allocated rows (sibling measurement, git12 wave255); this brief relays no FIX for git10; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace — the payload's own wave241 counterexample (F5) |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 33 (payload claimed 33 at `studies/git10-wave247-landing-1212.md:309-312`); freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 19) | M (re-run this session) | the payload's own numbers survive landing unchanged | anything about the payload's content claims |
| E11 | Latencies | filing->READY 4737 s; READY->squash 910 s; squash->done 354 s; READY->done 1264 s (point, B+M, V-passed); filing->done 6001 s; READY->done is 21.06% and pre-READY is 78.94% of filing->done | P + B + M + D + V | every leg is a point value: the brief-relayed READY second (E5) is what the payload stanza alone could not give, and it survives validation | a payload-stamped READY second — the stanza writes none, and its sha lives only on the row note |

## Wave position — wave255 allocated seats (23 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief (n/p for git6, invalid for git32 — see note
below), tier D filing from row-id digits. Lags and ages are stdlib `datetime`
arithmetic recomputed this run, never inherited. Rows are ordered by done instant,
which is also squash order (23/23, measured) and follows one contiguous parent chain
(`3eb76d1` git17 -> git10 -> … -> git46, with riders git1/git5 inserted, see F6).
These 23 are the brief's allocated zeroed seats; the HEAD log searched over
03:24:00Z-03:30:00Z on 2026-12-13 contains 25 commits — these 23 plus git1 `34ddc68`
(03:27:17Z) and git5 `d55de4e` (03:29:21Z) — so inside that window the allocated
census and the git segment no longer coincide (contrast wave247, exact coincidence).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git17 | `3eb76d1d51d2` | 03:25:37Z | 03:10:24Z | 03:31:45Z | 368 | 1281 |
| 2 | git10 | `edb311bf0cbd` | 03:25:54Z | 03:10:44Z | 03:31:48Z | 354 | 1264 |
| 3 | git50 | `637148c91854` | 03:26:03Z | 03:10:49Z | 03:31:51Z | 348 | 1262 |
| 4 | git47 | `60cdbf811bc9` | 03:26:34Z | 03:11:07Z | 03:31:55Z | 321 | 1248 |
| 5 | git33 | `96ff4f9a4a12` | 03:26:59Z | 03:11:22Z | 03:31:59Z | 300 | 1237 |
| 6 | git45 | `9d92690d139e` | 03:27:23Z | 03:11:33Z | 03:32:09Z | 286 | 1236 |
| 7 | git35 | `6d68496e24c3` | 03:27:33Z | 03:11:37Z | 03:32:12Z | 279 | 1235 |
| 8 | git12 | `2a6e468492c7` | 03:27:39Z | 03:11:39Z | 03:32:16Z | 277 | 1237 |
| 9 | git32 | `e54b0c127285` | 03:27:45Z | 02:27:17Z † | 03:32:24Z | 279 | 3907 † |
| 10 | git42 | `18d0a955b37e` | 03:27:52Z | 03:11:57Z | 03:32:26Z | 274 | 1229 |
| 11 | git19 | `888637865728` | 03:27:57Z | 03:12:10Z | 03:32:29Z | 272 | 1219 |
| 12 | git29 | `38e8a5b516e6` | 03:28:03Z | 03:12:17Z | 03:32:31Z | 268 | 1214 |
| 13 | git13 | `22c681c6838d` | 03:28:07Z | 03:12:21Z | 03:32:33Z | 266 | 1212 |
| 14 | git20 | `0dcf97b559be` | 03:28:11Z | 03:12:26Z | 03:32:35Z | 264 | 1209 |
| 15 | git16 | `ee25ab85e490` | 03:28:15Z | 03:12:29Z | 03:32:38Z | 263 | 1209 |
| 16 | git40 | `087ed4d14ebc` | 03:28:17Z | 03:12:30Z | 03:32:40Z | 263 | 1210 |
| 17 | git9 | `aeb8f92a41f5` | 03:28:24Z | 03:12:32Z | 03:32:43Z | 259 | 1211 |
| 18 | git6 | `33bf11e2d14b` | 03:28:35Z | n/p | 03:32:48Z | 253 | n/p |
| 19 | git27 | `121bf4472ae2` | 03:28:39Z | 03:12:36Z | 03:32:51Z | 252 | 1215 |
| 20 | git38 | `d006acb54c19` | 03:28:50Z | 03:12:37Z | 03:32:56Z | 246 | 1219 |
| 21 | git15 | `ca592ce56116` | 03:28:57Z | 03:12:41Z | 03:32:59Z | 242 | 1218 |
| 22 | git14 | `8cbbe92d14c4` | 03:29:07Z | 03:12:42Z | 03:33:02Z | 235 | 1220 |
| 23 | git46 | `d3a85a99818e` | 03:29:13Z | 03:12:49Z | 03:33:04Z | 231 | 1215 |

† git32 READY is **invalid and excluded from every READY statistic below** (V): its
D filing is 2026-12-13T02:52:32Z (`t_2612130252325b7b8f`), 1515 s *after* the relayed
READY 02:27:17Z — impossible. The same second and builder sha `8051b83c575f` are named
in `studies/git32-wave252-landing-1212.md` as that seat's *prior* fill20b row's READY,
so the fill23 relay for git32 reads as a stale copy, not this row's. No corrected git32
READY second is invented here; its 3907 s is printed only so the exclusion is auditable.

Derived wave numbers (all stdlib, this run): allocated squash span **216 s**
(03:25:37Z-03:29:13Z; 224 s including the git5 rider at 03:29:21Z), allocated done
span **79 s** (03:31:45Z-03:33:04Z; the brief sweep window is 86 s to 03:33:11Z),
span difference **-137 s**; valid READY span **145 s** over the 21 valid READYs
(03:10:24Z-03:12:49Z) — a +71 s expansion into squash (216-145), then -137 s into done.
Lags fall 368 -> 231 s (endpoints, exactly the span difference) and are non-increasing
except git12 277 s -> git32 279 s (+2 s). Squash order == done order 23/23 measured;
valid READY order preserved 21/21 (git32 excluded by V, git6 n/p). Valid READY->done
ranges 1209 s (git20/git16) to 1281 s (git17); valid READY->squash ranges **910 s
(git10, the subject) to 985 s (git14)**; subject lag 354 s is second-highest (git17 368 s).
Refill: last allocated done 03:33:04Z -> probe 1 03:36:21Z (197 s, OPEN=0) -> probe 2
03:39:10Z (169 s gap, OPEN=0; 366 s after the last allocated done) -> this row filed
2026-12-13T03:42:11Z (D) = 181 s after probe 2, 547 s after the last allocated done.

## Findings

**F1 — The subject's READY point and sha both live outside the payload (E5/E11).**
The wave247 payload stanza (`studies/git10-wave247-landing-1212.md:317-323`) carries
branch + "sha recorded on the row note", no timestamp, and — measured here — does not
contain the brief-relayed sha `b099be323ab1` at all (grep exit 1). The fill23 brief
relays both the READY second (03:10:44Z) and that sha; the second validates (4737 s
after filing), so READY->done is the point 1264 s. But the sha is absent in this clone
(exit 128) and absent from the payload bytes, so no reader with only the landed file
can verify either leg — the point is brief-tier, not payload-tier. Four successors
(wave241, wave247, wave251-shape, here) have carried the same stanza gap in this seat's
chain; git12's wave255 F1 names three and this audit is the next measured instance.

**F2 — Validate every relayed READY against filing before any cohort statistic (V).**
git32's relayed READY precedes its own filing by 1515 s and reuses its prior row's
second+sha (`8051b83c575f`). Averaged in, it would stretch READY->done from a 72 s valid
range (1209-1281 s) to a false 2698 s range (1209-3907 s). Excluded by name with git6
(n/p), the honest denominator for every READY series in this wave is 21, not 23 — and
that denominator must travel with the number. The subject itself passes V by 4737 s, which
is why its 910 s queue minimum (F3) can be quoted as a point at all.

**F3 — Position 2/23 splits into opposite extremes: queue minimum, flip second-highest.**
Valid READY->squash ranges 910-985 s and git10 owns the minimum (910 s; next git17 913 s)
despite holding the second-earliest READY — because the squash burst compresses later
READYs less than their order (READY span 145 s expands to squash span 216 s). Valid
squash->done ranges 231-368 s and git10's 354 s is second-highest (only git17's 368 s,
squashed 17 s earlier, is higher), because the done epoch is fixed and its squash is
second-earliest. Pooled, git10's 1264 s is merely second-highest total; split, it is the
fastest queue and nearly the slowest flip in the wave. Any single-number ranking of
git10 in wave255 reverses one of its two owners' legs.

**F4 — The -137 s span difference repeats wave247's, by the opposite route.**
Wave247: READY span 198 s -> squash 89 s (-109 s) -> done 61 s (-28 s), total -137 s
(`studies/git10-wave247-landing-1212.md:157-163`). Wave255: valid READY span 145 s ->
squash 216 s (**+71 s expansion**) -> done 79 s (-137 s), squash->done difference again
-137 s, and endpoint lags again fall by exactly 137 s (368 -> 231 s here). The identical
-137 s is endpoint plumbing (done span minus squash span), not a fleet constant: the
READY->squash leg changed sign between the two waves (+71 s here vs -109 s there) while
the squash->done leg coincidentally carries the whole difference. Quoting "-137 s" as a
sweep law without its leg split would be refuted by this seat's own previous wave.

**F5 — Two owners, and first-try only in bounded form (E9).**
READY->squash (lander queue, valid 910-985 s, 75 s spread) and squash->done (hub flip,
231-368 s, 137 s spread) are different owners at different clocks; pooling them into
1264 s hides that git10 is queue-minimum and flip-second-highest simultaneously (F3).
First-try: exactly one commit names each allocated row and no FIX is relayed for the
subject, so no FIX round after READY is visible in git evidence for any of the 23 —
bounded form only, because the payload this row landed proved on wave241 that a
brief-proven FIX row (git23 there) presents identically in git: one squash, blob equal
(`studies/git10-wave247-landing-1212.md:186-192`).

**F6 — Payload CHECK reproduces, riders ride, refill is 181 s (E10, wave table).**
Re-running the landed wave247 artefact's named commands on its landed blob: `grep -cE`
= 33 = claimed 33 (`studies/git10-wave247-landing-1212.md:309-310`); freshness
`dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 19. The
03:24:00Z-03:30:00Z HEAD window holds 25 commits (measured this run): the 23 allocated
in one parent chain plus git1 `34ddc68` (03:27:17Z, parent git33) and git5 `d55de4e`
(03:29:21Z, parent git46, HEAD at git12's freeze) — a window census and the brief's
allocated census differ by 2 here. On refill: probe 2 (03:39:10Z, OPEN=0) -> this row
filed (03:42:11Z, D) is 181 s, against wave247's own 172 s for its fill21 row and
wave255's git12-row 182 s — same order, three rows now in the 170-190 s band.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a stale/queue artefact being read as seat speed), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against the row-id filing decode (D) before any cohort use: a READY earlier than filing is impossible — exclude it by name, print the reason, carry the smaller denominator (21, not 23, here). git32's 02:27:17Z precedes its filing by 1515 s; including it falsifies the range by 2698 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash and quote both legs before any pooled total: here git10 is queue-minimum (910 s of valid 910-985 s) and flip-second-highest (354 s of 231-368 s) at once, while its pooled 1264 s reads as merely second-slowest — the split is the only form in which the number does not reverse an owner's leg.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Quote drain order, sweep epoch and leg spans before any latency: valid READY rank (git10 2/21), squash==done order (23/23), READY->squash span (+71 s expansion here, -109 s in wave247) and squash->done span difference (-137 s both waves, different routes) — never a bare span difference as a law.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Write the READY second and builder sha in the payload READY stanza as well as relaying them on the brief: this subject measures a point only because the brief relays 03:10:44Z + `b099be323ab1` — the landed wave247 stanza (`:317-323`) stamps no time and contains no sha bytes, and the relayed sha is absent in this clone (exit 128).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (23/23) and no FIX relayed, with the hub-note qualifier stated; quote refill beside it (181 s here).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rules 1 and 2 tied (20/20) — DO THIS FIRST: validate the relayed READY second
against the D filing decode, then split at the squash.** Rule 1 wins on falsification
cost: one recycled leg (git32's prior-row 02:27:17Z + `8051b83c575f`, 1515 s before its
own filing) silently poisons every mean, range and rank it joins, and the exclusion costs
one subtraction the brief generator already has the inputs for. Rule 2 ties it here because
position 2/23 is the seat where pooling most visibly reverses both owners (queue-minimum
910 s, flip-second-highest 354 s, pooled second-highest 1264 s) — no pooled number a
reader sees for git10 in wave255 is true of either leg's owner. Rule 3 stops the repeated
-137 s being quoted as a sweep constant when its READY->squash leg flipped sign between
wave247 (-109 s) and wave255 (+71 s). Rule 4 closes the payload-tier gap (no second, no
sha bytes in the stanza; relayed sha absent in clone) this seat has carried four cuts.
Rule 5 keeps "first-try" honest at git tier, as the payload itself demands (F5).

First executable step (rules 1-2, as their own builder row — no code in this study row):
in the allocation/brief generator and the landing-study template, (a) compare each
relayed `SEEN+READY` second to the row-id filing decode; on failure print the row with
`READY INVALID (precedes filing by N s)` and a corrected relay or explicit NIC (the git6
shape), never the stale second; (b) require per-seat queue/flip/total triples with the
squash committer second, never a pooled READY->done alone. Check: the brief CHECK, the
freshness tool and `python3 -m pytest -q` green on that row, plus a fixture row whose
READY precedes filing. No new cap: a validation and a label, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034211033220): sweep done 03:31:45Z-03:33:11Z, subject git10 SEEN+READY 03:10:44Z sha `b099be323ab1` done 03:31:48Z, sibling allocations with SEEN+READY/done seconds (git6 done only; git32 02:27:17Z sha `8051b83c575f`), probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F6 |
| S2 | git replay this session at HEAD `aa0879d1`: 23 allocated squashes 03:25:37Z-03:29:13Z in one parent chain with git1/git5 riders (subject `edb311bf`, parent `3eb76d1d`, committer 03:25:54Z, 1 file +327), blob `7a132a780dbb` == HEAD blob, ancestors exit 0, artefact `b099be323ab1` fatal (exit 128) and grep-absent from payload bytes, exactly 1 commit names the subject row; HEAD log 03:24:00Z-03:30:00Z contains 25 commits (measured this run) | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F6 |
| S3 | method: the audited row's own landed payload — `studies/git10-wave247-landing-1212.md` (squash `edb311b`, 2026-12-13): READY stanza lines 317-323 (branch + sha-on-row-note, no timestamp), its wave247 legs 1061 s = 834 s + 227 s and span differences -109 s/-28 s/-137 s at lines 157-163, FIX-carrier counterexample at lines 186-192; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F4-F6 |
| S4 | method: this seat's chain before it — `studies/git10-wave241-landing-1212.md` (2026-12-12, landed `a993d77`) and the wave228 predecessor judgment it carries | 2026-12-12 | method (2y) | chain form; F5 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` `:102`, SEEN `:537` / READY `:538` writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants; V (F2) |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |
| S9 | method: sibling wave255 audits measured in this clone — `studies/git12-wave255-landing-1212.md` (2026-12-13): valid READY->squash 910-985 s, lag fall 368->231 s with sole +2 s uptick, squash==done 23/23, valid READY 21/21, refill 182 s for its row; and `studies/git32-wave252-landing-1212.md` (2026-12-13) validation precedent at lines 151-153 | 2026-12-13 | method (2y) | F2-F4, F6; wave table cross-check |

Dated tally: S1-S9 = 9 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells
  can be filled and the chain extended; F1-F6 do not depend on them.
- If the brief's `SEEN+READY 03:10:44Z` instant is a todo-snapshot time rather than the
  hub READY note instant, E11's READY legs shift by the snapshot gap; the 1264 s point
  (and F3's queue-minimum grade, which rests on a 3 s margin over git17's 913 s) would
  become a bracket — the M legs (squash, blob, order, flip endpoints) do not move.
- If the builder commit `b099be323ab1` is recovered from a runner reflog or origin,
  E5's absent leg can be re-measured for squash equivalence; F1's "sha not in clone"
  grade would be replaced by a measured equality or inequality.
- If git32's true READY second for its fill15 row is later relayed and validates
  (after its 02:52:32Z filing), F2's exclusion of that one leg is replaced by the
  corrected value and the valid denominator becomes 22; the stale-copy reading would
  need re-examination against the corrected relay.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken (the payload's own wave241 counterexample warns this
  presentation can hide a brief-proven FIX entirely).
- The 23 wave255 rows are the brief's allocated zeroed seats; the claim that the
  03:24:00Z-03:30:00Z HEAD window carries exactly two riders is a searched-window claim
  (2026-12-13, this session), not a whole-day census: commits outside that window
  could widen spans on a fuller recount, and F4's -137 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave255-landing-1212.md`
  -> measured below (>= 5 required, Done-when 1; red first was exit 2 on the absent file).
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave255-landing-1212.md`
  -> measured below (exit 0, no STALE line expected).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 33 = claimed 33;
  freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` = claimed 19 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 4737/910/354/1264/6001 s and
  78.94% pre-READY share; git32 validation failure -1515 s (READY before filing); allocated
  squash span 216 s; allocated done span 79 s; span difference -137 s; valid READY span 145 s
  over 21 valid READYs (+71 s into squash); lags 368->231 s with the sole +2 s uptick at git32;
  valid READY->done 1209-1281 s; valid READY->squash 910-985 s (subject at the minimum);
  squash==done order 23/23, valid READY order preserved 21/21; refill 197 s/169 s/181 s.
  All match the tables above.
- Identity probes (M): artefact object `b099be323ab1` absent (`git cat-file` exit 128) and
  grep-absent from payload bytes (exit 1); exactly 1 commit names the subject row across all
  refs; audited squash ancestor of HEAD `aa0879d1` (exit 0); HEAD log window
  03:24:00Z-03:30:00Z on 2026-12-13 contains the 23 allocated squashes plus git1/git5 riders (25 total).
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_261213034211033220`; artefact sha = `ab4b4f1eb441927a6813439612b004256810484c`
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git10-wave255-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path staged). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave255-landing-1212.md` = 34
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git10-wave255-landing-1212.md` exit 0
(`dated=19 oldest=2026-12-09 reference=2026-12-13`; measured this session); full suite
`python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 183.97s (checker-run
this session, exit 0; last line carried on the RESULT line).

## FILES

- studies/git10-wave255-landing-1212.md (new; the only file this row adds)
