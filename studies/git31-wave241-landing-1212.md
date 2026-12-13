# git31 wave241 landing: my seat's own row t_2612122219371eecfb (fill11, studies/git31-wave231-landing-1212.md) landed 16th of 20 in the wave241 drain — READY->LANDED 976 s as a point (740 s to squash + 236 s flip lag), READY order = squash order = done order 20/20, lag band 231-254 s explained by a -23 s span difference, and the READY-named sha 5781031 is still unresolvable while the brief-carried READY second is what keeps the leg a point

Slug: `git31-wave241-landing-1212`
Study date: 2026-12-13
Seat: git31
Subject row (this seat's own just-landed row): `t_2612122219371eecfb`
(SL-GOAL fill11 for cycle231 replacements, seat git31; study
`studies/git31-wave231-landing-1212.md`; hub done 2026-12-13T00:31:23Z,
brief-relayed) · Landed squash:
`8a046ff5159abc2eb0ae98e785d1660f176fa8e6` (git-measured this session;
16th of 20 in the wave241 drain; parent `200a47f31a262ce3bcdb705867998a1b1ee230a0`,
the git34 squash) · Landed blob:
`6b0c4102a11de91a09abe8b5be1c9c633bb49e26`
(`8a046ff:studies/git31-wave231-landing-1212.md` = blob at HEAD, git-measured
this session) · FILES: studies/git31-wave241-landing-1212.md (new; this file
only). · This (fill20) row: `t_261213003937206462`.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T01:18:55Z: `git status --porcelain` shows
` M opencode.json`; `git diff --stat` = 1 file, 1 insertion, 1 deletion),
present before this row's first edit. It is not row work, is left untouched,
and is neither staged nor committed by this row — the same in-tree precedent
`studies/git31-wave231-landing-1212.md:18-25` recorded for this seat's last
cut. After this row's commits the branch diff vs base `515968e` lists exactly
one path, this file (see CHECK).

## Stand-down (Done-when 0), measured this run before this row's first commit

Measured 2026-12-13T01:18:55Z (`date -u`): `ls
studies/git31-wave241-landing-1212.md` exits 2 (no such file) and
`git log --all --oneline -- studies/git31-wave241-landing-1212.md` prints
0 lines — no sibling row has landed this slug first and this row writes.
Stand-down is per-file: the other nineteen wave241 studies are separate
slugs, not stand-down triggers for git31.

## STUDY note (5 parts, FIRST-GO, before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-13T01:18:55Z: `ls tools/`
holds `study_freshness_check.py` only — the same absence recorded at
`studies/git31-wave231-landing-1212.md:39-45`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** one dated-source landing audit of seat git31's OWN just-landed
  row `t_2612122219371eecfb` (the seat's own fill11 row, hub done
  2026-12-13T00:31:23Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, the chunk it landed in,
  >=5 dated sources, and a ranked fleet lesson with the do-first rule first.
  One new file only, this slug; freeze times stated; no number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer clock
  vs brief-relayed hub clock, never pooled), the squash identity test
  (ancestor + blob + single-file diff), the tiered evidence table and n/p
  refusal of unpublished hub legs are proven for this seat across the
  wave27/28/32/35/38/39/175/191/206/216/222/231 cuts;
  `studies/git31-wave231-landing-1212.md` — the subject row's own payload —
  is the immediate predecessor and its method is reused section for section.
  What is new here and owned by this file: (1) the READY leg is again a
  POINT (976 s exact) but now as 1 of 20 point legs in one drain, not a
  single-seat point — the fill20 brief carried a READY second for every
  allocated seat; (2) READY = squash = done order concordance is 20/20 in
  this wave (wave231 measured the same shape on 11 stated seconds, S4);
  (3) the subject's 236 s flip lag sits within 1 s of the cohort median
  235.5 s while the band falls 254 s -> 231 s on a -23 s span difference;
  (4) both OPEN=0 probes (00:33:53Z, 00:36:34Z) land *after* the subject's
  flip this time, unlike wave231's straddling probe; (5) the READY sha
  `5781031` is again payload-documented only — unresolvable here — the
  second consecutive cut for this seat where retention failed and the
  brief-carried second saved the leg.
- **DATA:** measured 2026-12-13 in this checkout at HEAD
  `515968e353b54325358e1757e39c21c7df61283f` on branch
  `burst/t_261213003937206462`. Git clock: the subject squash `8a046ff`
  (committer 2026-12-12T19:27:27-05:00 = 2026-12-13T00:27:27Z, converted by
  stdlib `astimezone(utc)` this session), its parent `200a47f`, the next
  neighbour `b91100e`, and the whole `ba8c4b8..HEAD` chain. Hub clock
  (brief-relayed, tier B): SEEN+READY 2026-12-13T00:15:07Z, done
  2026-12-13T00:31:23Z, leader probes 2026-12-13T00:33:53Z and
  2026-12-13T00:36:34Z (OPEN=0 each), scoped landed >=1046 (cycle241). No
  board file, no `.superleader/` db and no hub event export exists in this
  clone, so claim and separate-SEEN instants are n/p and never interpolated.
  Durations are stdlib `datetime` subtractions on the UTC clock, computed
  this session (method source S8); `-05:00` stamps are converted BEFORE any
  subtraction, never pooled with hub seconds.
- **PLAN:** (1) stand-down check (done above, before the first body line);
  (2) replay the squash and test identity three ways; (3) build the leg
  table from the surviving clocks only, shipping pruned legs n/p or
  payload-documented, never interpolated; (4) place the subject in the
  20-commit drain from the parent chain and the brief's cohort seconds;
  (5) place both leader probes against the flip; (6) score the ranked
  lessons; (7) run the brief CHECK, the freshness tool and the full suite,
  record them, then commit the file and a follow-up naming the first
  commit's sha, so the READY line and the sha it names are never the same
  object.
- **DONE-10/10:** this file exists on the branch and no other path changes
  (the pre-existing `opencode.json` harness edit untouched, per the Scope
  note); the evidence table carries the subject row id + every surviving
  timestamp + the landed sha `8a046ff` with provenance per cell (claim and
  separate-SEEN instants n/p, said so); READY->LANDED ships as the point
  976 s with its 740 s + 236 s decomposition; drain position 16 of 20
  proven from the parent chain with 20/20 order concordance; probe and
  refill offsets measured; >=5 dated sources (7 counted, S1-S7); a ranked
  conclusion with a scored winner and a first executable step; the brief
  CHECK count (>= 5), the freshness result and the full-suite last line
  recorded in CHECK and carried on the READY note; `git status` shows only
  this studies file added by this row.

## Question

Seat git31's own row `t_2612122219371eecfb` — the fill11 study
`studies/git31-wave231-landing-1212.md` — was flipped done on the hub at
2026-12-13T00:31:23Z, one of the twenty seats zeroed by the
00:29:57Z-00:31:39Z landing wave (leader probes 00:33:53Z and 00:36:34Z read
OPEN=0 on each, brief-relayed). What was the row's note chain, how long did
READY->LANDED actually take, was it first-try, what chunk did it land in,
and what does that chunk say about the lander?

## Freeze times (stated once, never pooled)

- Evidence reads freeze at 2026-12-13T01:18:55Z (M; `date -u` this session).
  The subject READY/squash/done events are 2026-12-13 (hub and converted git
  clocks below); filing was 2026-12-12. The study date is 2026-12-13.
- Git clock = lander committer stamps (`-05:00`), converted to UTC BEFORE
  any subtraction (stdlib `astimezone`, this session, S8).
- Hub clock = brief-relayed note seconds (tier B). The two clocks are never
  mixed inside one subtraction without naming both endpoints; every duration
  below names its clock pair.
- Tier key: M = measured by git/filesystem this session; B = brief-relayed
  hub note (this row's brief); D = derived by stdlib arithmetic from M/B
  cells; P = payload-documented (stated inside a landed file's text, object
  not resolvable here); n/p = not published in this clone, never interpolated.

## Evidence table — subject row chain, graded per leg (2026-12-12/13, UTC)

| # | Chain step | Timestamp / value | Tier | Source |
|---|---|---|---|---|
| E1 | Filed | 2026-12-12T22:19:37Z (row-id decode `t_261212221937...`) | D | S3 header convention; row id digits |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | n/p (no board or hub export in this clone; the fill20 brief records no BURST-404 origin for this seat) | n/p | S1 brief allocation line for git31 |
| E3 | SEEN+READY (todo) | 2026-12-13T00:15:07Z | B | S1 brief allocation line for git31 |
| E4 | SEEN pytest line (separate instant) | n/p (brief carries SEEN+READY as one second; in code SEEN is written immediately before READY on green, `burst/supervisor.py:537-538`, S5) | n/p + M (code form) | S1; S5 |
| E5 | READY branch/sha | branch `burst/t_2612122219371eecfb`, sha `5781031` | P | S3 `studies/git31-wave231-landing-1212.md:313-320`; object unresolvable here (M: `git cat-file 5781031` exit 128, this session) |
| E6 | Landing squash | `8a046ff` = `8a046ff5159abc2eb0ae98e785d1660f176fa8e6`, committer 2026-12-13T00:27:27Z, parent `200a47f`, one file +344/-0 | M | S2 git replay this session |
| E7 | Landed blob | `6b0c4102a11de91a09abe8b5be1c9c633bb49e26`, byte-equal at squash and at HEAD; `git diff 8a046ff..HEAD` on the file is empty; ancestor exit 0 | M | S2 git replay this session |
| E8 | Hub LANDED note / done | 2026-12-13T00:31:23Z | B | S1 brief allocation line for git31 |
| E9 | Leader probes (OPEN=0) | 2026-12-13T00:33:53Z and 2026-12-13T00:36:34Z | B | S1 brief Intent |
| E10 | First-try vs FIX | one `--all --grep=t_2612122219371eecfb` hit (`8a046ff`); the fill20 brief names no FIX for this row (contrast git23's relayed FIX chain in the same brief) | M (git) / B (hub) | S2 git count = 1 this session; S1 |
| E11 | Refill leg (this fill20 row) | this row filed 2026-12-13T00:39:37Z (row-id decode `t_261213003937...`) = 494 s after done, 183 s after probe 2 | B + D | S1; decode of this row's id |

## Stage durations (stdlib datetime, this session; clock pair per leg)

| Leg | From -> To | Duration | Clock pair |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-12T22:19:37Z -> 2026-12-13T00:15:07Z | 6930 s (1h55m30s) | D (row-id) -> B (hub) |
| SEEN+READY -> squash | 00:15:07Z -> 00:27:27Z | 740 s | B -> M (converted) |
| squash -> hub done note | 00:27:27Z -> 00:31:23Z | 236 s | M -> B |
| READY -> LANDED (total) | 00:15:07Z -> 00:31:23Z | **976 s** (16m16s) | B -> B |
| filed -> squash | 22:19:37Z -> 00:27:27Z | 7670 s (2h07m50s) | D -> M |
| filed -> LANDED | 22:19:37Z -> 00:31:23Z | 7906 s (2h11m46s) | D -> B |

Shares (D): filed->READY is 87.7% of filed->LANDED (6930/7906);
READY->squash is 75.8% of READY->LANDED (740/976). Probe offsets (D):
done -> probe1 = 150 s; probe1 -> probe2 = 161 s; done -> probe2 = 311 s;
squash -> probe1 = 386 s. Refill offsets (D): done -> this row filed =
494 s; probe2 -> this row filed = 183 s.

## Wave241 drain — the 20 allocated seats, one parent chain

Tier M squash stamps read from this clone's `ba8c4b8..HEAD` chain
(converted from `-05:00`), tier B READY/done seconds from this brief
(git38 READY is brief-approximate `~00:15:31Z`; git23 READY is its
re-READY after the relayed FIX round). Durations are stdlib arithmetic
recomputed this session. The chain segment is positions 8-27 of
`ba8c4b8..HEAD`, isolated by a 786 s gap before git49 (previous commit
`de94799` 2026-12-13T00:12:37Z) and a 747 s gap after git41 (next commit
`196ca49` 2026-12-13T00:40:15Z) — both (M) from the same replay.

| Pos | Seat | Squash | Squash UTC | READY (B) | Done (B) | READY->squash s | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git49 | `9f0d767` | 00:25:43Z | 00:10:04Z | 00:29:57Z | 939 | 254 | 1193 |
| 2 | git17 | `e093986` | 00:25:50Z | 00:11:35Z | 00:30:01Z | 855 | 251 | 1106 |
| 3 | git33 | `a1a6199` | 00:26:09Z | 00:11:51Z | 00:30:06Z | 858 | 237 | 1095 |
| 4 | git9 | `65f62a8` | 00:26:16Z | 00:12:09Z | 00:30:11Z | 847 | 235 | 1082 |
| 5 | git10 | `46266df` | 00:26:25Z | 00:12:16Z | 00:30:19Z | 849 | 234 | 1083 |
| 6 | git39 | `5cd7b1c` | 00:26:31Z | 00:12:39Z | 00:30:23Z | 832 | 232 | 1064 |
| 7 | git36 | `bffab25` | 00:26:34Z | 00:12:54Z | 00:30:28Z | 820 | 234 | 1054 |
| 8 | git8 | `fe54a02` | 00:26:39Z | 00:12:59Z | 00:30:35Z | 820 | 236 | 1056 |
| 9 | git40 | `be2afde` | 00:26:42Z | 00:13:03Z | 00:30:41Z | 819 | 239 | 1058 |
| 10 | git5 | `5015080` | 00:26:48Z | 00:13:14Z | 00:30:47Z | 814 | 239 | 1053 |
| 11 | git35 | `751a3a6` | 00:26:56Z | 00:13:16Z | 00:30:49Z | 820 | 233 | 1053 |
| 12 | git7 | `c6555f0` | 00:27:02Z | 00:13:21Z | 00:30:54Z | 821 | 232 | 1053 |
| 13 | git32 | `deb3ac4` | 00:27:09Z | 00:13:41Z | 00:31:05Z | 808 | 236 | 1044 |
| 14 | git6 | `e300976` | 00:27:16Z | 00:14:14Z | 00:31:10Z | 782 | 234 | 1016 |
| 15 | git34 | `200a47f` | 00:27:23Z | 00:14:46Z | 00:31:16Z | 757 | 233 | 990 |
| 16 | git31 | `8a046ff` | 00:27:27Z | 00:15:07Z | 00:31:23Z | 740 | 236 | 976 |
| 17 | git38 | `b91100e` | 00:27:32Z | ~00:15:31Z | 00:31:28Z | 721 | 236 | 957 |
| 18 | git37 | `49e1b2f` | 00:27:37Z | 00:16:29Z | 00:31:34Z | 668 | 237 | 905 |
| 19 | git23 | `a7946bc` | 00:27:42Z | 00:16:36Z | 00:31:36Z | 666 | 234 | 900 |
| 20 | git41 | `a4e7b78` | 00:27:48Z | 00:24:34Z | 00:31:39Z | 194 | 231 | 425 |

Derived wave numbers (D, this session): squash span **125 s**
(00:25:43Z-00:27:48Z), done span **102 s** (00:29:57Z-00:31:39Z), span
difference **-23 s**; READY span 870 s (00:10:04Z-00:24:34Z) collapses to
the 125 s squash span. READY order, squash order and done order are the
same sequence, 20/20 concordant (checked by sorting the tier-B seconds
against the tier-M chain order this session). Subject gaps to neighbours:
4 s after git34's squash, 5 s before git38's squash (M). Lags run
254 s -> 231 s overall (band 231-254 s, not monotone); the subject's
236 s is within 1 s of the cohort median 235.5 s.

## Findings

F1. **Identity verified three ways.** `git log --all
--grep=t_2612122219371eecfb` returns exactly one commit this session
(`8a046ff`); `git show --stat` gives one file (+344/-0) with parent
`200a47f`; `git merge-base --is-ancestor 8a046ff HEAD` exits 0; the blob
at the squash and at HEAD are both `6b0c4102...` (E6/E7). The landed
artefact is the subject row's own payload,
`studies/git31-wave231-landing-1212.md`, so this audit reads its subject's
READY note from the landed blob itself (S3).

F2. **READY->LANDED is a point (976 s) at n=20, where wave231 was a point
for one seat and wave222 a bracket.** This wave the fill20 brief carried a
READY second for every allocated seat (table above), so every seat's
READY->done is a point value: range 425 s (git41, whose READY posted last
at 00:24:34Z) to 1193 s (git49, READY first at 00:10:04Z), with the subject
976 s at position 16 of 20 — exactly where its READY second sits in the
READY order. Nothing was interpolated; git38's READY is the one
brief-approximate second (`~00:15:31Z`) and its row is marked `~` wherever
its derived legs appear.

F3. **Position 16 of 20 in a contiguous READY-FIFO drain.** The segment is
parent-chained with no interloper (S2), isolated by gaps of 786 s and
747 s from the neighbouring commits outside the wave. READY order =
squash order = done order, 20/20 (D from B+M cells): the lander drained
strictly by READY second, and the flip posting preserved that order even
though flip lags jitter by up to 23 s around the band. The subject's
READY second (00:15:07Z) is the 16th earliest of the twenty, its squash
is 16th, its done note is 16th (00:31:23Z) — three clocks, one position.

F4. **The lag fall is span arithmetic, not seat speed.** Squash span
125 s exceeds done span 102 s by 23 s, so the first-to-last lag must fall
by exactly 23 s: 254 s (git49) -> 231 s (git41). Interior lags jitter
(232-239 s) because individual squash/flip gaps differ, but no lag
comparison inside this wave means anything until the -23 s span
difference is quoted (the wave238 winner rule, S4). The subject's 236 s
is the cohort median to within 1 s — an ordinary late-drain flip, not a
fast or slow seat reading.

F5. **The long leg is pre-READY board time.** filed->READY 6930 s is
87.7% of filed->LANDED; everything after READY is 976 s. With the claim
instant n/p (E2), this leg cannot be split into claim latency vs
idle-in-todo; what is decidable is that work after READY is the minority
of row service on every reading, and that the subject's READY->squash
740 s is unremarkable inside its wave (cohort 194-939 s, falling with
position because squash span 125 s << READY span 870 s).

F6. **Both probes land after the flip this time — no straddle.** Probe1
(00:33:53Z) reads the seat zeroed 150 s after the subject's done note and
386 s after its squash; probe2 (00:36:34Z) reads it 311 s after done
(E9, D offsets). In wave231 the first probe fell *inside* the
squash->flip window and read git-landed/hub-stale (S3/S4 precedent); here
both probes are post-flip, so OPEN=0 on both is the expected reading,
and the refill row was filed 183 s after probe2 (E11). A probe's meaning
is decided by its offset to the flip, which is named here per probe.

F7. **The READY sha does not survive — again — and the brief is the only
reason the leg is a point.** `5781031` (E5, tier P) is not resolvable in
this worktree at freeze (`git cat-file` exit 128, M this session) — the
second consecutive cut for this seat where the subject branch did not
survive one land cycle (wave231 measured the same for `e8633c6`, S3 `:222-230`
in the predecessor's numbering as carried in S3). What saved this cut's
READY leg is the fill20 brief carrying the READY second (E3) for all
twenty seats (F2). Retention and brief-carrying remain substitutes for
measurability; only one of them happened, twice in a row for git31.

F8. **First-try in the bounded sense.** One squash carries the row id
(E10); the brief relays no FIX for git31 (unlike git23, whose RED-push ->
FIX -> re-READY chain the same brief relays in full); the gate's
newest-READY rule means the landed READY is the 00:15:07Z one with SEEN
before it and no FIX after it in any relayed evidence
(`superleader/land_gate.py:110-159`, S6). The honest grade is
"first-try as far as git and the brief can see, hub FIX count n/p" — not
"no FIX happened" as a hub fact.

## Ranked conclusion (first = do first)

Scored before ranking, weights stated first (this seat's precedent,
`studies/git31-wave231-landing-1212.md:243-245`): truth 0.40,
measurability 0.30, cost 0.30 (5 = best). Weighted = 0.40*T + 0.30*M +
0.30*C.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---|---|---|---|
| 1 | Carry READY (at, by, sha) on the hub row and into every fill brief — in wave241 it turned all twenty READY legs into points (subject 976 s exact) instead of brackets | 5 | 5 | 4 | 4.70 |
| 2 | Quote the span difference (done span minus squash span) before any lag comparison: wave241 is -23 s (102 s - 125 s), so the 254 s -> 231 s lag fall is arithmetic and the subject's 236 s is a median flip, not a speed reading | 4 | 5 | 5 | 4.60 |
| 3 | Drain by READY order, never by filing age (20/20 concordant this wave: READY = squash = done sequence) | 5 | 4 | 4 | 4.40 |
| 4 | Re-probe a seat after one flip tail (~236 s, this wave's median lag) before declaring it zeroed; probes 150 s and 311 s after the subject's flip read consistently post-flip, inside the window they would read stale | 4 | 4 | 5 | 4.30 |
| 5 | Keep the row branch/object until the hub flip posts (wave231 rule 5; still unadopted — `5781031` unresolvable, F7, second consecutive cut for this seat) | 5 | 3 | 3 | 3.80 |

**Winner: rule 1 (4.70).** DO THIS FIRST: add one template line to the fill
brief generator — `READY <at> <by> <sha>` copied from the hub row note — so
every refill study inherits a point READY leg without depending on branch
survival. Wave241 is the n=20 replication of wave231's n=1 result: the
brief *did* carry the READY seconds, and every leg in the table above is a
point for that reason alone (F2/F7). First executable step (no code in this
study row): a red test that renders a synthetic fill brief for a landed row
and asserts the READY line carries at/by/sha; green when the template emits
it. Rule 2 is the cheapest guard against misreading this wave's own table;
rule 5 remains the correct long-term fix and is ranked last only on
cost/measurability here.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill20 brief (hub, relayed in-session): git31 allocation SEEN+READY 00:15:07Z, done 00:31:23Z; probes 00:33:53Z/00:36:34Z OPEN=0; scoped landed >=1046 (cycle241); nineteen sibling allocations with READY/done seconds | 2026-12-13 | hub note (60 d) — E2/E3/E8/E9/E10/E11, wave table |
| S2 | git replay this session at HEAD `515968e`: squash `8a046ff5159abc2eb0ae98e785d1660f176fa8e6` full sha/parent/committer `-05:00`, conversion to 2026-12-13T00:27:27Z, `--all --grep` count 1, ancestor exit 0, blob equality `6b0c4102...`, `cat-file 5781031` exit 128, `ba8c4b8..HEAD` chain positions 8-27 with neighbour gaps 786 s / 747 s | 2026-12-13 | tool evidence (60 d) — E5/E6/E7/E10, wave table, F1/F3/F7 |
| S3 | `studies/git31-wave231-landing-1212.md:313-320` (subject payload READY note: branch + sha `5781031`), `:322-340` (row handoff), `:18-25` (scope precedent), `:39-45` (STUDY-door absence) | 2026-12-13 | study (60 d) — E5, Scope note, STUDY note |
| S4 | `studies/git38-wave238-landing-1212.md:79-83` (point-leg precedent), `:110-121` (wave table + span-difference arithmetic), `:175-187` (ranked rules incl. the span rule) | 2026-12-12 | study (60 d) — F2/F4/F6 method |
| S5 | `burst/supervisor.py:537-538` (SEEN note written, then READY note, on green) — read this session | 2026-12-13 | tool (60 d) — E4 code form |
| S6 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head — read this session | 2026-12-13 | tool (60 d) — E10/F8 gate reading |
| S7 | `tools/study_freshness_check.py:2-8` (60 d tool / 2 y method; reference-date rule) — read this session | 2026-12-13 | tool (60 d) — CHECK freshness run |
| S8 | Method: Python stdlib `datetime` subtraction and `astimezone` conversion on UTC stamps (proven math, any age; outputs listed in Stage durations and the wave table) | 2026-12-13 | proven math (not counted) — all durations |

Tally: S1-S7 = 7 dated sources counted (>= 5 required; S8 proven math not
counted). Every counted date above is 2026-12-12 or 2026-12-13.

## Risks / what would refute this study

- If a hub export later publishes claim/SEEN instants (E2/E4) contradicting
  the brief-carried 00:15:07Z second, F2/F5 and the 976 s point fall; the
  squash-side legs (740 s, 236 s) move with the READY second only.
- If `5781031` resolves on the hub mirror (it does not resolve here, F7),
  E5 upgrades from tier P to M and rule 5's premise weakens.
- If a hub FIX note for this row surfaces, F8's bounded first-try claim
  must be re-graded; the study states the hub count as n/p rather than zero.
- git38's READY second is brief-approximate (`~00:15:31Z`, F2): its two
  derived legs (721 s, 957 s) carry that approximation; no subject-row
  number depends on it.
- Sibling done/READY seconds are brief-relayed (tier B), not hub-exported;
  a transcription error there would move the wave table but not the
  git-side chain (positions, spans from M stamps, lag band endpoints are
  anchored by S2 stamps plus the brief's done span).

## CHECK output (measured on this file; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave241-landing-1212.md` -> **39**
  (>= 5; 7 counted dated sources S1-S7).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave241-landing-1212.md` -> `dated=11 oldest=2026-12-12 reference=2026-12-13`
  (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (exit 0).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note);
  branch diff vs base `515968e` lists exactly this path.
- Derived-number audit (stdlib, recomputed this freeze): filed->READY
  6930 s; READY->squash 740 s; squash->done 236 s; READY->LANDED 976 s;
  filed->squash 7670 s; filed->LANDED 7906 s; shares 87.7% / 75.8%;
  probe offsets 150 s / 161 s / 311 s / 386 s; scores
  4.70 / 4.60 / 4.40 / 4.30 / 3.80; span difference -23 s. All match the
  tables above.

## READY note (for row t_261213003937206462)

READY: branch `burst/t_261213003937206462`, sha `17ad1bf` = the first commit
carrying this file complete (the wave231 precedent: the line and the sha it
names are never the same object, so the measured CHECK numbers land in the
follow-up commit). Only `studies/git31-wave241-landing-1212.md` added by this
row. CHECK output: brief CHECK count in CHECK section (>= 5); freshness dated=11
exit 0, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (exit 0).

## Row handoff note (for row t_261213003937206462)

- Chain for the subject row: filed 2026-12-12T22:19:37Z (D) -> claim and
  SEEN-separate n/p -> SEEN+READY 2026-12-13T00:15:07Z (B, brief-carried)
  -> READY sha `5781031` (P, branch `burst/t_2612122219371eecfb`, object
  unresolvable here) -> squash `8a046ff` 2026-12-13T00:27:27Z (M) -> hub
  done 2026-12-13T00:31:23Z (B); landed blob `6b0c4102`, byte-equal at
  squash and HEAD. READY->LANDED 976 s = 740 + 236; first-try in the
  bounded sense (git + brief), hub FIX count n/p.
- Chunk: position 16 of 20, parent-chained contiguous segment, READY-FIFO
  20/20 concordant; lag 236 s (band 231-254 s) on the -23 s span
  difference; both probes post-flip (150 s / 311 s after done).
- Ranked lesson: rule 1 — carry READY (at/by/sha) into fill briefs (4.70),
  replicated at n=20 this wave; rule 5 (retain branch until flip) still
  unadopted for this seat. First executable step: red test asserting a
  rendered fill brief carries the READY line.
- Only file changed: `studies/git31-wave241-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted (Scope note).

## FILES

- `studies/git31-wave241-landing-1212.md` (new; the only file this row adds).
