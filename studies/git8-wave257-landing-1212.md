# git8 wave257 landing 1212: auditing my own fill2 row t_26121303213526c981 — filing->READY 1063 s, READY->squash 1140 s + squash->done 212 s = READY->done 1352 s (point-valued, identity closes), done 04:01:50Z 2nd of 7 in a 17 s cohort sweep, READY sha now relayed by the brief (52a9e3d6b21d, 12-char form) but no builder commit resolvable in this clone (squash only), pre-READY share collapsed >=93.4% -> 44.0%, no FIX in evidence

Study date: 2026-12-13
Seat: git8 · Audited row: t_26121303213526c981 (SL-GOAL fill2 study row,
cycle254 replacement; its payload is `studies/git8-wave254-landing-1212.md`) ·
This (fill7e, cycle257) row: t_26121304101691c5c0
Slug: `git8-wave257-landing-1212.md` · File: `studies/git8-wave257-landing-1212.md`
Vehicle landed by the audited row: `studies/git8-wave254-landing-1212.md`
(squash `d3081845620f284b74e5670017348bbeee86918e`, 1 file +312 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git8-wave257-landing-1212.md` -> ABSENT before this row's first
write; `git log --all --oneline -- studies/git8-wave257-landing-1212.md` -> 0
lines. No row landed this slug first, so nothing is stood down and this file
is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7e brief (cycle257 replacements);
  leader probes 2026-12-13T04:04:57Z and 2026-12-13T04:07:30Z each OPEN=0 for
  git2, git8, git16, git17, git29, git42 and git50 (identical zero-set, two
  probes); scoped landed >=1204 (cycle257). The brief allocates seven seats
  and relays done clocks for all seven and SEEN+READY clocks for six of them
  (git16 gets a done clock only), so cohort legs below are tier B-derived
  except git8's, which this clone prices exactly. Other open rows at brief
  freeze: READY15 pending at checker scan, BURST20x404 claimed. This worktree
  branch is `burst/t_26121304101691c5c0` at HEAD
  `60d9d93174ec2a91a2b2e58abd2d0016a847b159`.
- Repo freeze (tier M): HEAD `60d9d931` (above); the audited squash `d308184`
  is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this
  run). No builder commit of the audited row is resolvable in `--all` (E5).
- Wall-clock freeze (tier M): 2026-12-13T05:17:10Z (`date -u`, read this
  session before the first edit to this file). The slug keeps the fleet day
  `1212`; every clock below is stated in UTC with its date, never smoothed
  into the slug day. Note the audited squash stamps read
  2026-12-12T22:58:18-05:00 in git, which is 2026-12-13T03:58:18Z — the same
  instant, two notations.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`, blob ids,
`cat-file`, `grep`). **B** = brief-relayed hub clock (no live board read is
claimed this run; hub note instants are not in this clone). **D** = row-id
decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file
in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
`ls tools/test_study_door.py` -> No such file; `tools/study_freshness_check.py`
present), so this 5-part note ships inside the row's only file, as in
`studies/git8-wave254-landing-1212.md:47-93` (the audited payload itself). The
door is not claimed to pass.

- ASKS: audit my own just-landed row t_26121303213526c981 (brief: filed per
  row id, done 04:01:50Z on 2026-12-13, SEEN+READY 03:39:18Z sha
  `52a9e3d6b21d`, payload the wave254 study): its note chain claim/BURST-404
  -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids +
  timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's audit chain (wave241 -> wave247 -> wave254 -> this
  file) instead of rebuilding the form. What is new here, against the audited
  payload's own open gaps: (a) the brief-relay half of wave254 F3 closed —
  this brief relays the READY sha (`52a9e3d6b21d`, the supervisor's 12-char
  form, `burst/supervisor.py:538`) where the fill2 brief relayed a second
  only; (b) READY->done is point-valued with a closing identity for the first
  time in this chain (READY second != squash second; 1140 + 212 = 1352); (c)
  the landed cohort is priced whole (7 done stamps in 17 s, READYs spanning
  1734 s), which neither predecessor brief allowed — and it shows READY->done
  here is lander-sweep schedule, not seat speed.
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:39:18Z sha
  `52a9e3d6b21d`, done 04:01:50Z; cohort done stamps 04:01:47Z-04:02:04Z and
  READY stamps 03:10:24Z-03:39:18Z for the other six seats; probes
  04:04:57Z/04:07:30Z OPEN=0, scoped landed >=1204 cycle257; (b) measured in
  this clone (M): squash `d308184` (parent `01ca1756`, stamps
  2026-12-12T22:58:18-05:00 = 2026-12-13T03:58:18Z, 1 file +312), blob
  `0f5bca4f` at squash == blob at HEAD, ancestor exit 0, exactly 1 commit in
  `--all` touches the wave254 file (the squash), `git cat-file` fatal for
  both payload-quoted builder shas and for the brief-relayed sha prefix;
  (c) stdlib `datetime` arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, interior legs censored where no clock is relayed; (3) latency
  decomposition (point values, identity check) plus cohort pricing;
  (4) first-try bounded negative graded against surviving objects, honestly
  weaker where they do not survive; (5) refill leg across the two OPEN=0
  probes; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  legs point-valued and identity-closed (1063 s / 1140 s / 212 s / 1352 s /
  2415 s), cohort priced, dated sources >=5 in-threshold ex proven math,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill2 row t_26121303213526c981 posted SEEN+READY at 2026-12-13T03:39:18Z
(sha `52a9e3d6b21d`) and landed done at 2026-12-13T04:01:50Z; its payload is
the wave254 study. What does its note chain prove, what did READY->LANDED
cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is exactly 1352 s (22m32s) as a point
value — READY->squash 1140 s (03:39:18Z -> measured squash 03:58:18Z) plus
squash->done 212 s (03:58:18Z -> brief-relayed done 04:01:50Z), and the
identity closes because the READY second is not the squash second this time.
But the same brief prices the cohort: all seven done stamps fall inside
04:01:47Z-04:02:04Z (17 s) while their READY stamps span 1734 s, and
READY->done is bimodal by fill wave (fill23 seats 2975-3100 s, fill2 seats
1352 s and 1389 s). So 1352 s prices where git8 sat in the lander's sweep,
not how fast the seat landed: git8 was done 2nd of 7, 3 s after the first.
Filing->READY collapsed from the predecessor row's relayed 4720 s (bounded
[4513, 4720] s, wave254 F2) to 1063 s, so the pre-READY share fell from
>=93.4% to 44.0% of filing->done (2415 s) — the wave's real movement is the
pre-READY leg, and neither leg alone is a speed trend. The READY sha gap
changed sides rather than closing: the brief now relays it (the fill2 brief
did not), but neither that sha nor the payload's two quoted builder shas
resolve in this clone, so the builder bytes are provable only through the
squash blob (E5/E8). No FIX round is in evidence — one squash, no FIX
relayed — graded from absent builder objects this time, a weaker negative
than the audited row's own payload could give for its predecessor.

## Evidence table — audited row t_26121303213526c981

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:21:35Z (row-id digits `261213032135`) | D | the row existed from that instant | when git8 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git8 | NIC | the seat took the row between filing and READY, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor runs the suite, reads `git rev-parse HEAD`, pushes, then writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` and READY in the next statements (`burst/supervisor.py:530-538`); the brief relays "SEEN+READY 03:39:18Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, and READY follows the tip commit by construction | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T03:39:18Z, sha `52a9e3d6b21d` (12 chars — exactly the supervisor's truncation, `burst/supervisor.py:538`, M); payload separately quotes first-add `17e8789d563f244b1f0459ec9489a51de0fd385e` and a restating second commit (`studies/git8-wave254-landing-1212.md:302-306`, P); neither sha resolves here (`git cat-file` fatal for `52a9e3d6b21d` and `17e8789d563f`, M) | B (relay) + P + M (absent) | the row was READY at a named second naming a named tip, and the relay half of wave254 F3 is closed: this brief carries a sha where the fill2 brief carried none | that `52a9e3d6b21d` is the prefix of the payload's restating second commit (plausible by form, NIC by object); the tip's bytes (E5) |
| E5 | Builder commits | none resolvable: `git log --all -- studies/git8-wave254-landing-1212.md` returns exactly 1 commit (the squash `d308184`); both payload-quoted builder shas are `cat-file` fatal (E4) | M | the builder branch objects did not survive into this clone (branch deleted after landing, objects not fetched/retained), a regression against the wave247-audited row whose 2 builder commits survived in `--all` (wave254 E5) | the builder commit count, their seconds, or the work split inside filing->READY — the first-try grade in E9 rests on the squash alone |
| E6 | Landed squash | `d3081845620f284b74e5670017348bbeee86918e`, parent `01ca17567f256e297540148d2dccc8be63f69627`, author == committer = landing bot, both 2026-12-12T22:58:18-05:00 = 2026-12-13T03:58:18Z, 1 file +312 -0 (`studies/git8-wave254-landing-1212.md`), subject `SL-GOAL study git8-wave254-landing-1212 [fill2] (burst agent git8, row t_26121303213526c981)` | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id; the squash second (03:58:18Z) differs from the relayed READY second (03:39:18Z), so no same-second coincidence prices E11 | the builder head's bytes beyond blob equality (E8) |
| E7 | LANDED note / done_at | squash `d308184` (03:58:18Z, M), done_at 2026-12-13T04:01:50Z (B) | B (done_at) + M (sha/at) | the row left the seat at this instant, 2nd of the 7-seat cohort (3 s after git2's 04:01:47Z, brief cohort stamps), and squash->done = 212 s mixing one M and one B clock | any hub note second beyond the relayed `done_at`; which sweep pass wrote it |
| E8 | Squash equivalence | blob `0f5bca4f` at `d308184` == blob at HEAD for the wave254 file; `git merge-base --is-ancestor d308184 HEAD` exit 0 | M | the lander squashed exactly 312 insertions intact and the payload at HEAD is that squash's bytes, untouched since | equality against the builder's pre-squash bytes beyond the unresolvable builder commits (E5) |
| E9 | First-try / FIX | exactly 1 squash names the row (E6); this brief relays no FIX and no BURST note for any of the seven seats; builder commits absent (E5) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-138`) at squash strength only | a hub FIX or failed pre-READY attempt that left no relayed second and no surviving object — weaker than the wave254 grade, where 2 surviving builder commits evidenced the restate |
| E10 | Payload self-reference | correct: payload header names the audited predecessor `t_2612130151447fb72e` as audited and the landing row `t_26121303213526c981` as "this (fill2) row" (`studies/git8-wave254-landing-1212.md:4-6`), its READY section quotes concrete builder shas (:302-308) and its CHECK section records full-suite numbers (`:290-298`: 5093 passed, 4 skipped, 312 xfailed) | M + P | identity resolves from the payload alone, agreeing with the squash subject; the sha-stamping and CHECK habits held for a second consecutive git8 wave | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs (git8, point values) | filing->READY 1063 s (17m43s); READY->squash 1140 s (19m00s); squash->done 212 s; READY->done 1352 s; filing->done 2415 s (40m15s); shares of filing->done: pre-READY 44.02%, landing 55.98%; identity 1140 + 212 = 1352 closes exactly, and READY second != squash second so no interval is needed | B + D + M | every priced leg is a point value on labelled clocks (one leg, squash->done, mixes M squash with B done_at) — the first git8 row in this chain whose READY->done needs no code-order interval | the split of filing->READY into claim/mirror/pulse/work (NIC, E2); whether done_at seconds are sweep-write seconds or decision seconds (hub note NIC) |
| E12 | Cohort + refill legs | cohort (B): READY stamps 03:10:24Z (git17), 03:10:49Z (git50), 03:11:57Z (git42), 03:12:17Z (git29), 03:38:38Z (git2), 03:39:18Z (git8) — span 1734 s; done stamps 04:01:47Z (git2), 04:01:50Z (git8), 04:01:52Z (git29), 04:01:55Z (git16), 04:01:59Z (git50), 04:02:01Z (git42), 04:02:04Z (git17) — span 17 s; READY->done by seat: git17 3100 s, git50 3070 s, git42 3004 s, git29 2975 s, git2 1389 s, git8 1352 s (git16 READY not relayed, NIC). Refill: git8 done -> probe1 04:04:57Z (187 s, OPEN=0) -> probe2 04:07:30Z (+153 s, OPEN=0, identical zero-set) -> this row filed 2026-12-13T04:10:16Z (D) = 446 s after git8 done, 166 s after probe2; scoped landed >=1204 cycle257 (B) | B + D | the landing leg is bimodal by fill wave while done stamps cluster in one sweep — READY->done prices sweep position, and zero was confirmed twice before one ordered 7-seat refill batch | git16's READY second and leg; the trigger instant inside the probe2->file window |

## Findings

**F1 — READY->done is an exact point value (1352 s) for the first time in this
chain, and still must not be quoted as seat speed.** The decomposition closes
on labelled clocks: READY->squash 1140 s (B READY 03:39:18Z -> M squash
03:58:18Z), squash->done 212 s (-> B done 04:01:50Z), 1140 + 212 = 1352 (E11).
No same-second coincidence needs an interval, unlike the predecessor row's
[111, 318] s bound (wave254 F1). But exactness is not the same as attribution:
E12 shows the seven done stamps land within 17 s of each other after READYs
spread over 1734 s, so what 1352 s measures is mostly when the sweep reached
this row. The honest quote is "1352 s, 2nd of 7 in a 17 s sweep, READY->done
bimodal by fill wave" — the point value with its cohort beside it.

**F2 — The pre-READY share inverted: 44.0% now against >=93.4% for the row
the audited payload graded.** Filing->READY fell from relayed 4720 s (bounded
[4513, 4720] s) to 1063 s, a drop of 3450-3657 s, while READY->done rose from
[111, 318] s to exactly 1352 s and filing->done fell from 4831 s to 2415 s
(E11; wave254 E11). Quoting either leg across waves as a trend inverts the
other: the seat-side leg collapsed and the sweep-side leg grew, in the same
wave pair. The split inside filing->READY stays NIC (E2), but unlike the
predecessor row no surviving first commit bounds its head either (E5) — the
1063 s is relay-and-decode only.

**F3 — READY->done is priced by the sweep batch, not the seat (E12).** The
cohort READYs fall in two wave clusters (fill23: 03:10:24Z-03:12:17Z; fill2:
03:38:38Z-03:39:18Z) and their READY->done legs inherit the cluster gap almost
exactly: fill23 seats waited 2975-3100 s, fill2 seats 1352-1389 s, a gap of
~1600-1700 s that matches the 1586-1734 s gap between the clusters' READY
stamps, while all seven done stamps compress into 17 s. A seat ranked by
READY->done here is ranked by READY timestamp reversed. Any fleet lesson
drawn from a single row's landing leg without its cohort's done-stamp span
will mistake sweep schedule for seat performance — the cohort table this
brief itemises is what makes that visible, and briefs that clock one seat
(wave254's fill2 brief) structurally cannot.

**F4 — The READY sha gap changed sides: relay fixed, retention regressed.**
Wave254 F3 graded the gap "payload fixed, brief relay still drops it": the
payload quoted concrete shas, the brief relayed a second only. This brief
relays the sha (`52a9e3d6b21d`, 12-char supervisor form, E4) — that half is
closed. But no builder object survives in this clone: `cat-file` is fatal for
the relayed prefix and for both payload-quoted builder shas, and `--all`
holds only the squash for the audited file (E5). The row wave254 audited had
the mirror image (2 builder commits surviving, sha unrelayed). Blob equality
(E8) still proves the landed bytes; it cannot retro-prove the READY tip's
bytes. A sha relayed but unresolvable is a label, not evidence — retention
(fetch the branch objects at landing, or keep the branch) is the remaining
half of rule 2 from wave254, now the binding constraint.

**F5 — First-try in the bounded sense, at squash strength only (E9).** Exactly
one squash names this row and no FIX is relayed for any seat in this brief.
Against wave254's grade — where the second builder commit's own subject
("restate READY sha with measured CHECK output") evidenced the negative —
this row offers no builder object at all (E5), so the honest grade is
"builder commits: unresolvable here, squash: 1, FIX rounds: none in evidence,
interior NIC", never bare "first-try". The brief itemising no FIX for seven
seats strengthens the negative at cohort level (B) without strengthening it
at object level (M).

**F6 — Payload self-reference and CHECK discipline held a third consecutive
git8 wave; the gate still cannot see either (E10).** The wave254 payload
names its audited predecessor and its own landing row correctly (:4-6),
quotes builder shas (:302-308) and records a full-suite CHECK with numbers
(:290-298). As wave254 F5 noted, `decide()` reads hub notes, never payload
text (`superleader/land_gate.py:110-138`), so header/sha/CHECK correctness
remains seat discipline — three waves of it is a habit worth a checker, not
yet a rule.

**F7 — Zero confirmed twice, then refilled as one ordered 7-seat batch
(E12).** Probes at 187 s and +153 s after git8's done both read OPEN=0 with
an identical zero-set; this fill7e row was filed 166 s after the second
probe (446 s after done), one of seven seats allocated in the same brief to
restore open >=50 and every-seat >=1 (brief intent, B). Two probes here
against wave254's three: the stable-zero evidence is thinner by one probe,
and the probe->file window (166 s) is correspondingly the trigger bound, not
a trigger instant.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg attributable, a point value, an honest interval, or
stop a misreading), **C2** replayability (a second reader derives the same
numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote READY->done with its cohort sweep beside it: done-stamp span, seat's done rank, and READY->done by fill wave. Here: 1352 s, 2nd of 7, all done inside 17 s after READYs spanning 1734 s — the leg prices sweep position, and a lone 1352 s reads as seat speed it is not.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Retain the builder objects the relayed READY sha names: fetch/keep the burst branch at landing (or record the tip blob) so the 12-char sha the fill7e brief now relays resolves to bytes. Wave254's row had surviving commits and no relayed sha; this row has the relay and no objects — the pair is the evidence.** | 5 | 5 | 3 | 5 | **18** |
| 3 | **Keep the point/interval discipline of wave254 rule 1, now satisfiable exactly: quote a point READY->done only when READY second != squash second and the decomposition identity closes on labelled clocks (here 1140 + 212 = 1352); otherwise the code-order interval. The condition is checkable mechanically at brief emission.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Report the pre-READY share beside every landing leg: here it fell >=93.4% -> 44.02% (1063 s of 2415 s) in one wave pair while READY->done rose [111, 318] s -> 1352 s; either headline alone inverts the wave's movement, and this row's share is relay-only (no surviving first commit bounds it, E5).** | 5 | 4 | 4 | 5 | **18** |
| 5 | **Price the refill leg from the probes: two OPEN=0 probes 187 s / +153 s after done, batch filed 166 s after the second (446 s after done) — quote the probe->file window, never a trigger instant inside it; note this wave confirmed zero twice where wave254's confirmed three times.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (19/20, tied with rule 3 on points, ahead on new evidence) —
DO THIS FIRST: attach the cohort sweep (done-span 17 s, done-rank 2/7,
wave-bimodal READY->done) to every READY->done quoted from a batch landing,
because this wave proves a lone exact point value misattributes lander
schedule to the seat.** Rule 3 is the standing guard that made the point
value trustworthy here (identity closes, no coincidence); rule 1 is what
stops the trustworthy number being misread. Rule 2 lands next: the relay now
carries the sha, retention is the open half. Rule 4 keeps the 44.0%
pre-READY share beside the landing headline. Rule 5 prices the recovery unit
(two probes, one batch) at its measured thinness this wave.

### First executable step (follow-up builder row)

1. **Red first:** a fixture fill-brief emitter / LANDED-note reporter test
   asserting that for a multi-seat sweep it prints, per row, READY at+sha,
   squash sha+at, done_at, the cohort done-span and the seat's done-rank —
   and fails a bare READY->done with no cohort context when the done stamps
   cluster. Watch it fail today: no in-tree reporter stamps the LANDED note
   from relayed clocks (`studies/` holds studies, not the reporter).
2. **Wire rules 1+2+3:** at each burst_lander pass / fill-brief emission,
   relay per row the READY second and sha, the squash sha/at separately, the
   cohort done-span/rank for the sweep, and fetch the builder branch objects
   (or tip blob) before the branch is deleted so the relayed sha resolves.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, no
   READY->done is quoted without its sweep context, every relayed READY sha
   resolves in a fresh clone, and point values appear only where the
   decomposition identity closes.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-06 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill7e brief (row t_26121304101691c5c0): audited row done 04:01:50Z, SEEN+READY 03:39:18Z sha `52a9e3d6b21d`, cohort done/READY stamps for seven seats, probes 04:04:57Z/04:07:30Z OPEN=0, scoped landed >=1204 (cycle257) | 2026-12-13 | row `t_26121304101691c5c0` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1-F3, F5, F7 |
| S2 | git replay this session at HEAD `60d9d931`: squash `d308184` (parent `01ca1756`, both stamps 2026-12-12T22:58:18-05:00 = 2026-12-13T03:58:18Z, 1 file +312), blob `0f5bca4f` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` for the wave254 file, `cat-file` fatal for `52a9e3d6b21d` and `17e8789d563f` | 2026-12-13 | `git show -s d308184`; `git log --all -- studies/git8-wave254-landing-1212.md` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1, F4, F5 |
| S3 | method + payload: the audited row's own landed payload — `studies/git8-wave254-landing-1212.md` (squash `d308184`, study date 2026-12-13): header `:4-6` names audited predecessor and landing row, CHECK `:290-298` records full-suite numbers (5093 passed), READY `:302-308` quotes first-add sha `17e8789d` and a restating second commit, F3 grades the then-open relay gap | 2026-12-13 | `studies/git8-wave254-landing-1212.md` lines 4-6, 290-308 | Method, within 2 y | E4/E5/E10/E11; F2, F4, F6 |
| S4 | method: the predecessor audit — `studies/git8-wave247-landing-1212.md` (squash `4812b51`, 2026-12-12): 2 builder commits surviving in `--all` for its audited row, the retention pattern E5 contrasts | 2026-12-12 | `studies/git8-wave247-landing-1212.md` (commit `4812b51`), via `studies/git8-wave254-landing-1212.md` E5 | Method, within 2 y | E5/E9; F4, F5 |
| S5 | method: the seat chain before it — `studies/git8-wave241-landing-1212.md` (squash `6010161`, 2026-12-12): origin of the sha-stamping lesson wave254 F3/F5 tracks | 2026-12-12 | `studies/git8-wave241-landing-1212.md` (commit `6010161`) | Method, within 2 y | E10; F6 |
| S6 | method: sibling sha-absence pattern — `studies/git17-wave247-landing-1212.md` (squash `2c82c76`, 2026-12-12): builder sha `edb704d8` quoted in payload, `cat-file` absent in clone (`:68,101,111`), the retention failure mode E4/E5 grade here | 2026-12-12 | `studies/git17-wave247-landing-1212.md` lines 68, 101, 111 (commit `2c82c76`) | Method, within 2 y | E4/E5; F4 |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): suite at `:530`, sha from `git rev-parse HEAD` at `:532`, push at `:533`, `SEEN: pytest on the branch: ...` at `:537`, `READY ... sha.strip()[:12]` at `:538` | 2026-12-12 | `burst/supervisor.py:530-538` | Tool/data, within 60 d | E3/E4/E11; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110-138` (commit `2bc5454`) | Tool/data, within 60 d | E9/E10; F5, F6 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, bound, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; F1-F3, F7 |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the >=5
(S10 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.
The one unresolved identity (brief sha `52a9e3d6b21d` vs the payload's
unresolvable restating second commit) is flagged at E4/F4 wherever it is used,
never smoothed.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave257-landing-1212.md`
  -> **30** (>= 5 required, Done-when 1; checker sub-agent measured this
  session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave257-landing-1212.md --today 2026-12-13`
  -> exit 0, `dated=24 oldest=2026-12-06 reference=2026-12-13`, no STALE line
  (checker sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 172.98s** (exit 0, checker sub-agent measured this session; this study
  adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121304101691c5c0`; sha
`106ed307ca024cc631124f5be918d9754422ac14` — the commit that first added this
file alone (one file, 304 insertions). This second commit restates that sha
with the measured CHECK output above (Done-when 3), as the audited payload
did at
`studies/git8-wave254-landing-1212.md:302-308`. Audited row's landed squash
`d3081845620f284b74e5670017348bbeee86918e` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git8-wave257-landing-1212.md (new; the only file this row adds).
