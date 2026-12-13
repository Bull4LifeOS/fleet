# git12 wave255 landing 1212: auditing my own fill22 row t_261213023614e7ef3e — SEEN+READY in todo 03:11:39Z, squash `2a6e468` 03:27:39Z, done 03:32:16Z (READY->done 1237 s point = READY->squash 960 s + squash->done 277 s), wave255 squash order == done order 23/23 and == valid READY order 21/21, lags fall 368 s -> 231 s on a -137 s span difference with one +2 s uptick at git32, git32's relayed READY 02:27:17Z fails filing validation by 1515 s and is excluded, refill filed 182 s after probe 2

Study date: 2026-12-13
Seat: git12 · Audited row: t_261213023614e7ef3e (SL-GOAL study git12-wave251-landing-1212 [fill22], cycle251 replacement; its payload is `studies/git12-wave251-landing-1212.md`) · This (fill23) row: t_261213034212d6f402
Slug: `git12-wave255-landing-1212.md` · File: `studies/git12-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave251-landing-1212.md` (squash `2a6e468492c77fcf22f467c1c086b9f6a46e47b9`, 1 file +329 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave255-landing-1212.md` -> ABSENT before the first edit to
this file (exit 1); `ls studies/ | grep wave255` -> no files;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave255-landing-1212.md` -> exit 2 on the
absent file — that is this row's red, before the file exists to turn it green. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); burst_lander
  swept READY rows done 03:31:45Z-03:33:11Z on 2026-12-13, zeroing the 23 allocated
  seats; leader probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z each OPEN=0,
  identical zero-set; scoped landed >=1167 (cycle255); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`
  (committer 2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z); all 23 allocated wave255
  squashes are ancestors of HEAD (measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:48:31Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone (the audited payload's own READY stanza). **NIC** = not in clone,
named and never filled. **V** = validation of a B second against the D filing instant of
the same row (READY earlier than filing is impossible and is excluded by name).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git12-wave251-landing-1212.md:38-80`.

- ASKS: audit my own just-landed row t_261213023614e7ef3e (brief: done 03:32:16Z
  [fill22]): its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX
  rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave239` -> `git12-wave247` ->
  `git12-wave251` -> this file) instead of rebuilding it. What is new here: (a) the
  wave255 sweep carries 23 allocated seats from five sources (15 fill22 studies incl.
  git12, git6 fill20b, git27/git33/git35 fill4e, git32/git38/git40/git45/git46/git47
  fill15) and the relayed READY census is not 23 clean values — git6 relays no READY
  second and git32 relays 02:27:17Z, which precedes its own D filing 02:52:32Z by
  1515 s and carries the same second+sha `8051b83c575f` that
  `studies/git32-wave252-landing-1212.md:88,119-120` names for its prior fill20b row,
  so the valid READY denominator is 21, not 23; (b) valid READYs cluster in 145 s
  (03:10:24Z-03:12:49Z) against a 216 s allocated squash span and a 79 s allocated done
  span, so valid READY->done spans only 1209-1281 s; (c) the git segment in the
  03:24:00Z-03:30:00Z window holds 25 commits — the 23 allocated plus riders git1
  (03:27:17Z) and git5 (03:29:21Z, HEAD) — unlike wave251 where the window held exactly
  the allocated set; (d) the wave251 payload's READY stanza again stamps no time
  (`studies/git12-wave251-landing-1212.md:315-325`), three seats running.
- DATA: (a) brief clocks (B): subject SEEN+READY in todo 03:11:39Z, done 03:32:16Z;
  22 sibling allocations (20 with SEEN+READY and done seconds after validation, git6
  with done only, git32 with an invalid READY second); probes 03:36:21Z/03:39:10Z
  OPEN=0; scoped landed >=1167 cycle255; (b) measured in this clone (M): subject squash
  `2a6e468492c7` (parent `6d68496e24c3` git35, committer 2026-12-12T22:27:39-05:00 =
  03:27:39Z, 1 file +329), blob `74b71d5f54bf` == HEAD blob, ancestor of HEAD exit 0,
  artefact `f496f7a38453` absent (`git cat-file` fatal exit 128), exactly 1 commit
  names the subject row across all refs, and 1 commit names each of the other 22
  allocated rows; (c) payload clocks (P): READY stanza at
  `studies/git12-wave251-landing-1212.md:313-325` (branch + artefact sha, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against its D filing before any cohort
  statistic; (4) wave255 table for the 23 allocated seats with squash stamps from git;
  (5) READY->squash / squash->done split and order comparisons on the valid set;
  (6) first-try bounded negative wave-wide; (7) payload CHECK re-run; (8) sources;
  (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave255 table
  (23 seats, git squash stamps), subject READY->done point 1237 s split 960 s + 277 s,
  READY validation excluding git32 by name (denominator 21), drain order squash==done
  23/23 and valid READY order 21/21, 9 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22 row t_261213023614e7ef3e landed in the 03:31:45Z-03:33:11Z sweep at
03:32:16Z, carrying `studies/git12-wave251-landing-1212.md`. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it first-try,
where does it sit in the wave255 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M); READY->done is the point 1237 s because the
brief relays the READY second (03:11:39Z) and it validates against filing (E5/E11);
the 1237 s splits into a 960 s lander queue (READY->squash) and a 277 s hub flip
(squash->done); first-try holds in the bounded sense wave-wide — exactly one commit
names each allocated row and no FIX is relayed for the subject (E9); and the drain is
FIFO by valid READY into a fixed sweep epoch: squash order == done order 23/23, valid
READY order preserved 21/21 once git32's impossible READY is excluded by name (F2/F3).

## Evidence table — audited row t_261213023614e7ef3e

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:14Z (row-id digits `261213023614`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill22 cycle251 replacement naming `studies/git12-wave251-landing-1212.md` as this seat's file; now the subject of this fill23 cycle255 allocation | P (payload header `studies/git12-wave251-landing-1212.md:4-6`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`); this brief relays no seconds for these legs for git12 | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_261213023614e7ef3e`, artefact sha `f496f7a3845369098b398e368bc4c6fab2ae060f`; payload stanza (`studies/git12-wave251-landing-1212.md:313-325`) carries branch + sha and **no timestamp**; the READY second 2026-12-13T03:11:39Z is brief-relayed (`SEEN+READY in todo`) and validates: 2125 s after E1 filing (V) | P + B + M (code form `burst/supervisor.py:538`) + V | a READY existed before the squash, naming this branch and this artefact object, at a second-precision instant | the artefact's bytes — `git cat-file f496f7a38453…` is fatal (exit 128) in this clone and the branch ref is absent local and remote |
| E6 | Landed squash | `2a6e468492c77fcf22f467c1c086b9f6a46e47b9`, parent `6d68496e24c3fdf3ebe31e2c97c958ee234b8b7b` (git35), committer 2026-12-12T22:27:39-05:00 = 03:27:39Z, 1 file +329 -0 (`studies/git12-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T03:32:16Z (sha `2a6e468` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 277 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `74b71d5f54bf2c10da422ebc5a53a8ee8eed3f38` at `2a6e468` == blob at HEAD for the wave251 file; ancestor of HEAD exit 0; `git log --all -- studies/git12-wave251-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 22 allocated rows; this brief relays no FIX for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 31 (payload claimed 31); freshness `dated=18 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 18) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave251 F6 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->READY 2125 s; READY->squash 960 s; squash->done 277 s; READY->done 1237 s (point, B+M, V-passed); filing->done 3362 s; READY->done is 36.8% of filing->done (1237/3362) | P + B + M + D + V | every leg is a point value: the brief-relayed READY second (E5) is what the payload stanza alone could not give, and it survives validation | a payload-stamped READY second — the stanza writes none |

## Wave position — wave255 allocated seats (23 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief (n/p for git6, invalid for git32 — see note
below), tier D filing from row-id digits. Lags and ages are stdlib `datetime`
arithmetic recomputed this run, never inherited. Rows are ordered by done instant,
which is also squash order (23/23, measured) and follows one contiguous parent chain
(`3eb76d1` git17 -> git10 -> … -> git46, with riders git1/git5 inserted, see F6).
These 23 are the brief's allocated zeroed seats; the HEAD log searched over
03:24:00Z-03:30:00Z on 2026-12-13 contains 25 commits — these 23 plus git1 `34ddc681`
(03:27:17Z) and git5 `d55de4eb` (03:29:21Z, HEAD) — so inside that window the allocated
census and the git segment no longer coincide (contrast wave251, exact coincidence).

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
in `studies/git32-wave252-landing-1212.md:88,119-120` as that seat's *prior* fill20b
row's READY, so the fill23 relay for git32 reads as a stale copy of the prior row's
leg, not this row's. No corrected git32 READY second is invented here; its 3907 s is
brief arithmetic on a failed leg, printed only so the exclusion is auditable. The
validation rule itself is the one that payload states at
`studies/git32-wave252-landing-1212.md:151-153`.

Derived wave numbers (all stdlib, this run): allocated squash span **216 s**
(03:25:37Z-03:29:13Z; 224 s including the git5 rider at 03:29:21Z), allocated done
span **79 s** (03:31:45Z-03:33:04Z; the brief sweep window is 86 s to 03:33:11Z),
span difference **-137 s**; valid READY span **145 s** over the 21 valid READYs
(03:10:24Z-03:12:49Z). Lags fall 368 -> 231 s (endpoints, exactly the span difference)
and are non-increasing at every step except one: git12 277 s -> git32 279 s (+2 s,
squash gaps 6 s against done gaps 8 s at that step). Squash order == done order 23/23
measured; valid READY order is preserved in squash/done order 21/21 (git32 excluded
by V, git6 n/p). Valid READY->done ranges 1209 s (git20/git16) to 1281 s (git17);
valid READY->squash ranges 910 s (git10) to 985 s (git14). Refill: last allocated
done 03:33:04Z -> probe 1 03:36:21Z (197 s, OPEN=0) -> probe 2 03:39:10Z (169 s gap,
OPEN=0; 366 s after the last allocated done) -> this row filed 2026-12-13T03:42:12Z
(D) = 182 s after probe 2, 548 s after the last allocated done.

## Findings

**F1 — The subject's READY point still comes from the brief, not the payload (E5/E11).**
The wave251 payload stanza (`studies/git12-wave251-landing-1212.md:313-325`) carries
branch + artefact sha and no timestamp — the same gap wave247 named, wave251's own
rule 3 said to fix, and the successor payload still carries. The fill23 brief again
relays a second-precision READY (03:11:39Z) for git12, and it validates (2125 s after
filing), so READY->done is again the point 1237 s (960 s to squash + 277 s to done).
A reader with only the landed file still cannot price the leg.

**F2 — Validate every relayed READY against filing before any cohort statistic (V).**
git32's relayed READY precedes its own filing by 1515 s and reuses its prior row's
second+sha (`8051b83c575f`, wave252 payload lines 88, 119-120). Averaged in, it would
stretch READY->done from a 72 s valid range (1209-1281 s) to a false 2698 s range
(1209-3907 s) and move any mean by ~128 s. Excluded by name with git6 (n/p), the
honest denominator for every READY series in this wave is 21, not 23 — and that
denominator must travel with the number.

**F3 — READY->done prices the fixed sweep epoch and READY rank, not seat speed.**
Squash order equals done order 23/23 and follows valid READY order 21/21. Because
every done lands in one 79 s allocated window while valid READYs spread over only
145 s, valid READY->done is mostly (sweep epoch − READY instant) and stays in a
narrow 1209-1281 s band: git12's 1237 s at position 8/23 (valid READY rank 8/21) is
queue arithmetic, not a seat-speed reading — same lesson as wave251 rule 1, now with
a tight READY cluster instead of wave251's 888 s spread.

**F4 — The lag fall is exactly the span difference, with one +2 s uptick.**
Done span 79 s minus squash span 216 s = -137 s, and endpoint lags fall 368 -> 231 s
= 137 s by construction. The sole rise is git12 277 s -> git32 279 s, where the squash
gap (6 s) is smaller than the done gap (8 s). Every other step decreases or plateaus
(263 s twice at git16/git40). The endpoints identity is plumbing, not a per-seat law.

**F5 — Two different owners hide inside READY->done, and the queue leg dominates.**
Valid READY->squash (the lander queue) ranges 910-985 s (75 s spread); squash->done
(the hub flip after the push) ranges 231-368 s (137 s spread, span-driven). Pooling
them into one 1209-1281 s valid READY->done hides which owner moved. The subject's
split, 960 s + 277 s, is mid-queue on the first leg and near the fall's middle on the
second — invisible in the pooled 1237 s. (First-try, E9: exactly one commit names each
allocated row and no FIX is relayed for the subject, so no FIX round after READY is
visible in git evidence for any of the 23 — bounded form only, as in wave251 F5.)

**F6 — The payload's own CHECK block reproduces again, the git segment now carries
riders, and refill is 182 s (E10, wave table).** Re-running the landed wave251
artefact's named commands on its landed blob: `grep -cE` = 31 = claimed 31; freshness
`dated=18 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 18. The
03:24:00Z-03:30:00Z HEAD window holds 25 commits: the 23 allocated in one parent
chain plus git1 `34ddc681` (03:27:17Z, parent git33) and git5 `d55de4eb` (03:29:21Z,
parent git46, HEAD) — so a window census and the brief's allocated census differ by
2 here, unlike wave251. On refill: probe 2 (03:39:10Z, OPEN=0) -> this row filed
(03:42:12Z, D) is 182 s, against wave251's 174 s — same order of magnitude, with the
caveat that this file measures only its own row's filing instant.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a stale/queue artefact being read as seat speed), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against the row-id filing decode (D) before any cohort use: a READY earlier than filing is impossible — exclude it by name, print the reason, and carry the smaller denominator (21, not 23, here). git32's 02:27:17Z precedes its filing by 1515 s and reuses its prior row's second+sha; including it falsifies the range by 2698 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote drain order and the sweep epoch before any latency: valid READY rank (of the valid set), squash==done order (23/23 here), the -137 s span difference, and the fixed done window 03:31:45Z-03:33:04Z (allocated) — valid READY->done 1209-1281 s is then labelled sweep-position arithmetic.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Split READY->done at the squash: report READY->squash (lander queue, valid 910-985 s here) and squash->done (hub flip, 231-368 s) separately and tier-labelled, never one pooled number.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Write the READY second in the payload READY stanza as well as relaying it on the brief: this subject measures a point only because the brief relays 03:11:39Z — the landed wave251 stanza (`:313-325`) still stamps no time, three successors running.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (23/23) and no FIX relayed, with the hub-note qualifier stated; quote refill beside it (182 s here).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: validate the relayed READY second against
the D filing decode before computing any cohort latency, because one recycled leg
(git32's prior-row 02:27:17Z + `8051b83c575f`, 1515 s before its own filing) silently
poisons every mean, range and rank it joins — the exclusion costs one subtraction the
brief generator already has the inputs for.** Rule 2 lands next: it stops the valid
1209-1281 s band being read as seat speed. Rule 3 assigns the 960 s queue leg and
277 s flip leg to their different owners. Rule 4 closes the payload-tier gap three
successors have carried. Rule 5 keeps "first-try" honest at git tier.

First executable step (rule 1, as its own builder row — no code in this study row):
in the allocation/brief generator, compare each relayed `SEEN+READY` second to the
row-id filing decode; on failure print the row with `READY INVALID (precedes filing
by N s)` and a corrected relay or explicit NIC (the git6 shape), never the stale
second. Check: the brief CHECK, the freshness tool and `python3 -m pytest -q` green
on that row, plus a fixture row whose READY precedes filing. No new cap: a validation
and a label, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034212d6f402): sweep done 03:31:45Z-03:33:11Z, subject git12 SEEN+READY in todo 03:11:39Z done 03:32:16Z, sibling allocations with SEEN+READY/done seconds (git6 done only; git32 02:27:17Z sha `8051b83c575f`; git10 sha `b099be323ab1`), probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F6 |
| S2 | git replay this session at HEAD `d55de4eb`: 23 allocated squashes 03:25:37Z-03:29:13Z in one parent chain with git1/git5 riders (subject `2a6e4684`, parent `6d68496e`, committer 03:27:39Z, 1 file +329), blob `74b71d5f54bf` == HEAD blob, ancestors exit 0, artefact fatal, exactly 1 commit names each allocated row; HEAD log 03:24:00Z-03:30:00Z contains 25 commits | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F6 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave251-landing-1212.md` (squash `2a6e468`, 2026-12-13): READY stanza lines 313-325 (branch + artefact sha, no timestamp), its 1237 s subject leg for its own subject and its rule 3; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F6 |
| S4 | method: the seat chain before it — `studies/git12-wave247-landing-1212.md` (2026-12-13, landed `8e5d3f8`) and `studies/git12-wave239-landing-1212.md` (2026-12-13, landed `c9e44af`) | 2026-12-13 | method (2y) | chain form; F6 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` `:102`, SEEN `:537` / READY `:538` writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants; V (F2) |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |
| S9 | method: the validation precedent and the stale-leg identity — `studies/git32-wave252-landing-1212.md` (2026-12-13, landed `e54b0c1`): validates B READY against D filing at lines 151-153, names prior-row READY 02:27:17Z + sha `8051b83c575f` at lines 88, 119-120 | 2026-12-13 | method (2y) | F2; rule 1 |

Dated tally: S1-S9 = 9 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells
  can be filled and the chain extended; F1-F6 do not depend on them.
- If the brief's `SEEN+READY in todo 03:11:39Z` instant is a todo-snapshot time rather
  than the hub READY note instant, E11's READY legs shift by the snapshot gap; the
  1237 s point would become a bracket and F1's "brief tier saves the point" grade
  would soften — the M legs (squash, blob, order) do not move.
- If git32's true READY second for its fill15 row is later relayed and validates
  (after its 02:52:32Z filing), F2's exclusion of that one leg is replaced by the
  corrected value and the valid denominator becomes 22; the stale-copy reading would
  need re-examination against the corrected relay.
- If the artefact commit `f496f7a38453…` is recovered from a runner reflog or origin,
  E5's n/p branch-tip leg can be re-measured for squash equivalence; nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken.
- The 23 wave255 rows are the brief's allocated zeroed seats; the claim that the
  03:24:00Z-03:30:00Z HEAD window carries exactly two riders is a searched-window claim
  (2026-12-13, this session), not a whole-day census: commits outside that window
  could widen spans on a fuller recount, and F4's -137 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave255-landing-1212.md`
  -> **33** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave255-landing-1212.md`
  -> exit 0, no STALE line, dated count 19 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 31 = claimed 31;
  freshness `dated=18 oldest=2026-12-09 reference=2026-12-13` = claimed 18 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 2125/960/277/1237/3362 s and
  36.8% share; git32 validation failure -1515 s (READY before filing); allocated squash
  span 216 s; allocated done span 79 s; span difference -137 s; valid READY span 145 s
  over 21 valid READYs; lags 368->231 s with the sole +2 s uptick at git32; valid
  READY->done 1209-1281 s; valid READY->squash 910-985 s; squash==done order 23/23,
  valid READY order preserved 21/21; refill 197 s/169 s/182 s. All match the tables above.
- Identity probes (M): artefact object `f496f7a38453…` absent (`git cat-file` exit 128);
  exactly 1 commit names the subject row across all refs (and each allocated sibling);
  all 23 wave255 squashes ancestors of HEAD `d55de4eb`; HEAD log window
  03:24:00Z-03:30:00Z on 2026-12-13 contains the 23 allocated squashes plus git1/git5 riders.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_261213034212d6f402`; artefact sha = `40fe3839167cdc967b866faf4abe7920b5d3f97d`
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git12-wave255-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path staged). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave255-landing-1212.md` = 33
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave255-landing-1212.md` exit 0
(no STALE line, dated count 19; measured this session); full suite `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave255-landing-1212.md (new; the only file this row adds)
