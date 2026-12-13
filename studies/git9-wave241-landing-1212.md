# git9 wave241 landing 1212: auditing my own fill10 row t_261212214631c50e5b — SEEN+READY 00:12:09Z, squash `65f62a8` 00:26:16Z, done 00:30:11Z — READY->done 1082 s (847 s + 235 s), filed->READY 8738 s = 89.0% of filed->done, wave241 FIFO 20/20 with 0 inversions, lags 231-254 s in a -23 s span-diff wave

Study date: 2026-12-13
Seat: git9 · Audited row: t_261212214631c50e5b (SL-GOAL fill10 study row, cycle228
replacement for seat git9; its payload is `studies/git9-wave228-landing-1212.md`) ·
This (fill20) row: t_261213003930057640
Slug: `git9-wave241-landing-1212.md` · File: `studies/git9-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git9-wave228-landing-1212.md` (squash
`65f62a84f5ee72c5b9a00726b3180d6bd20485d9`, 1 file +493 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git9-wave241-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git9-wave241-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave241` -> 0. No row landed this slug first, so nothing is stood
down and this file is written. The brief CHECK run before writing returned grep exit 2
(file absent) — the red half of the check.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); the
  burst_lander swept READY19 + git41 with done instants 00:29:57Z-00:31:39Z on
  2026-12-13, zeroing twenty seats; leader probes 2026-12-13T00:33:53Z and
  2026-12-13T00:36:34Z each OPEN=0, scoped landed >=1046 (cycle241), other open rows:
  git15/git42 READY pending lander (00:28:06Z / 00:30:20Z), git23 FIX round-2 LANDED
  00:31:36Z. This worktree branch is `burst/t_261213003930057640` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 =
  2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `65f62a8` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run — see E7).
- Wall-clock freeze (tier M): 2026-12-13T01:19:16Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/`grep`).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC) or stdlib `datetime`
arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/`
holds `study_freshness_check.py` only), so this 5-part note ships inside the row's
only file, as in `studies/git9-wave228-landing-1212.md:54-105` and
`studies/git38-wave238-landing-1212.md:39-70`.

- ASKS: audit my own just-landed row t_261212214631c50e5b (brief: done 00:30:11Z on
  2026-12-13, SEEN+READY 00:12:09Z, fill10): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave241 twenty-seat drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (wave206 subject -> wave228 auditor ->
  this file) instead of rebuilding the method. What is new here: (a) the wave241
  cohort is n=20 with relayed READY seconds for all 20 seats, so READY order,
  squash order and done order can be tested for inversions — 0 inversions, FIFO
  20/20 (E11); (b) the audited row is the wave228 auditor itself, so its READY-sha
  dead-pointer finding (payload lines 471-474) can be re-measured one cycle later
  on its own sha `957dc43` (E4); (c) this brief relays a FIX round in full for a
  sibling (git23), giving a positive control for the bounded first-try grade (E8).
- DATA: (a) brief clocks (B): SEEN+READY 00:12:09Z, done 00:30:11Z, wave window
  00:29:57Z-00:31:39Z, probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046
  cycle241, git23 FIX chain (RED-push 22:56:15Z -> pulse flip todo 00:02:36Z ->
  SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z -> re-READY 00:16:36Z sha
  `11d5ce2b7de5` -> LANDED `a7946bcb412f` 00:31:36Z); (b) measured in this clone
  (M): squash `65f62a8` (parent `a1a61993` git33, child `46266df3` git10, committer
  2026-12-12T19:26:16-05:00 = 2026-12-13T00:26:16Z, 1 file +493), blob `3480e237` at
  squash == HEAD, path log 1 commit, builder sha `957dc43` fatal, subject branch
  absent; (c) the other 19 allocated squashes replayed the same way for E11.
- PLAN: (1) stand-down check (done first, brief CHECK red recorded); (2) evidence
  table with a tier per cell; (3) wave241 table for the 20 allocated seats in
  squash order; (4) chain arithmetic on disjoint clock legs (filed->READY,
  READY->squash, squash->done); (5) FIFO/inversion test (READY vs squash vs done
  orders); (6) first-try bounded negative with the git23 positive control;
  (7) sources; (8) ranked lessons; (9) CHECK, freshness, suite via checker.
- DONE-10/10: 10/10 — stand-down measured, evidence table E0-E12 tiered, wave241
  table (20 seats, all three orders), legs point-valued (8738 s / 847 s / 235 s,
  READY->done 1082 s), FIFO 20/20 with 0 inversions, >=5 dated sources inside
  thresholds, ranked conclusion (first = do first), CHECK/freshness/suite measured
  below.

## Question

My fill10 row t_261212214631c50e5b — the builder row of the wave228 study — posted
SEEN+READY at 00:12:09Z and flipped done at 00:30:11Z in the wave241 mass landing.
Which legs of its note chain are repo-provable, how long was READY->LANDED (and how
much of it is the squash->flip tail), was it first-try or FIX rounds, where did it
sit in the twenty-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1082 s as a relayed point (847 s
READY->squash + 235 s squash->done), and 89.0% of filed->done (8738 s of 9820 s) is
the pre-READY leg whose internal split (claim / mirror / work) is NIC for this row;
the row is first-try-in-evidence (one squash, no FIX relayed for git9, against a
brief that relays git23's FIX in full); and in wave241 the READY order, the squash
order and the done order are identical for 20/20 seats with 0 inversions — git9 is
4th in all three — so READY->done is a queue wait until the sweep, not a per-seat
processing time.

## Evidence table — audited row t_261212214631c50e5b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | Stand-down / slug | `studies/git9-wave241-landing-1212.md` absent; path log 0 commits; `grep -c wave241` 0 (measured 2026-12-13) | M | no row landed this slug first | — |
| E1 | Filing | 2026-12-12T21:46:31Z (row-id digits `261212214631`); payload `studies/git9-wave228-landing-1212.md:4-6` states the same decode | D + P | the row existed from that instant | when git9 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | no seconds relayed for this row in the fill20 brief; code forms exist — BURST-404 note + `nobrief` return (`burst/supervisor.py:473-476`), SEEN/READY writers (`:537-538`); board not in clone (`.gitignore:8`, `notes_of` drops `at` `:102-106`) | NIC (seconds) + M (code form) | the chain opened before the relayed READY second, by construction | any of the four instants, or the split of the 8738 s pre-READY leg |
| E3 | SEEN + READY at / sha | 2026-12-13T00:12:09Z fused second (brief); no sha relayed for git9 in the allocation line. Code order (M): `SEEN: pytest on the branch: ...` then `READY <branch> <sha12>` posted back-to-back after a green pytest (`burst/supervisor.py:537-538`); gate needs SEEN before the newest READY and no FIX after it (`superleader/land_gate.py:110-159`), READY sha prefix-matches branch head (`:139-147`) | B (second) + M (order/form) | SEEN precedes READY in code order; the relayed second is the pair's posting region | separate SEEN and READY seconds; the READY sha's prefix-match (branch gone, E4/E5) |
| E4 | Builder commits (payload-recorded) | payload READY section (`studies/git9-wave228-landing-1212.md:467-474`, 2026-12-13) quotes add-commit `957dc43db37f48e339a1fdf4e988cc0f6a45287e` (1 file, 492 insertions) on branch `burst/t_261212214631c50e5b`; `git cat-file -t 957dc43...` fatal this run; `git rev-parse --verify burst/t_261212214631c50e5b` fatal | P (quoted sha) + M (absent now) | the builder committed before READY, and its sha is now a dead pointer — the payload's own warning (:471-474) re-measured on itself | the builder tip's bytes or commit second |
| E5 | Landed squash | `65f62a84f5ee72c5b9a00726b3180d6bd20485d9`, parent `a1a619931dab` (git33), child `46266df30ae4` (git10), author == committer 2026-12-12T19:26:16-05:00 = 2026-12-13T00:26:16Z, 1 file +493 -0 (`studies/git9-wave228-landing-1212.md`), subject names seat git9 + row id | M | the row's payload, identity and single file; exactly one squash names this row id in `--all --grep` | the builder head (lander-rewritten; branch copy gone) |
| E6 | LANDED note / done_at | done 2026-12-13T00:30:11Z (brief); squash->done = 235 s | B (at) + M (sha/clock) | the row left the seat at this instant; READY->done = 1082 s as a relayed point (upper bound if the fused second names SEEN) | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `3480e237ab9c7b8d49118856ada85f769e9bf803` at `65f62a8` == blob at HEAD for the wave228 file; path log = 1 commit (the create); `git merge-base --is-ancestor 65f62a8 HEAD` exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash names the row; brief relays no FIX for git9. Positive control: the same brief relays git23's full FIX chain (E10/DATA) — FIXes are relayed when present. Payload adds 493 lines vs its quoted 492-insertion add-commit (+1 annotation line, P) | M + B | a bounded negative: zero FIX rounds in evidence for git9; first-try-in-evidence | a hub FIX note with no git trace (NIC) |
| E9 | Chain legs (this row) | filed->READY 8738 s (89.0%); READY->squash 847 s; squash->done 235 s; READY->done 1082 s; filed->done 9820 s (2h43m40s) | D on B+M+D clocks | every leg is a point value on its named clocks; READY->done splits 847 + 235 exactly | the split of filed->READY into claim/mirror/work (E2) |
| E10 | Wave241 frame + git23 control | done window 00:29:57Z-00:31:39Z (102 s); probes 00:33:53Z + 00:36:34Z OPEN=0; scoped landed >=1046 (cycle241); git15 READY 00:28:06Z + git42 READY 00:30:20Z pending lander; git23: RED-push 22:56:15Z -> pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z (opencode.json outside FILES) -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f` 00:31:36Z (squash committer 2026-12-13T00:27:42Z, M) | B (+M for git23 squash) | the frame this row landed in, and proof the brief's FIX relay is live | a complete wave census beyond the 20 allocated seats |
| E11 | Wave241 FIFO test | READY order == squash order == done order for 20/20 allocated seats, 0 inversions (table below); squash span 00:25:43Z-00:27:48Z = 125 s; done span 102 s; span difference -23 s; lags 231-254 s | B + M + D | the lander sweep processed the queue in READY-arrival order; git9 is 4th in all three orders | per-seat processing speed (no such leg is measured) |
| E12 | Refill leg (this fill20 row) | done 00:30:11Z -> probe 00:33:53Z (222 s, OPEN=0) -> probe 00:36:34Z (383 s after done, OPEN=0) -> this row filed 2026-12-13T00:39:30Z (D, row-id digits `261213003930`) = 559 s after done, 176 s after probe 2 | B + D | the fill20 wave was filed 176 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave241 allocated seats (20 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY
and done seconds from this brief, tier D legs recomputed this run with stdlib
`datetime`. Rows are listed in squash order; the READY and done orders are the same
list (E11). Parent chain is consecutive from `9f0d767` (git49) through to
`a4e7b78` (git41): each row's parent is the previous row's squash (spot-verified at
git9: parent `a1a61993` git33, child `46266df3` git10). These twenty are the
allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git49 | `9f0d767c0846` | 00:25:43Z | 00:10:04Z | 00:29:57Z | 254 | 1193 |
| 2 | git17 | `e09398617fcf` | 00:25:50Z | 00:11:35Z | 00:30:01Z | 251 | 1106 |
| 3 | git33 | `a1a619931dab` | 00:26:09Z | 00:11:51Z | 00:30:06Z | 237 | 1095 |
| 4 | git9 | `65f62a84f5ee` | 00:26:16Z | 00:12:09Z | 00:30:11Z | 235 | 1082 |
| 5 | git10 | `46266df30ae4` | 00:26:25Z | 00:12:16Z | 00:30:19Z | 234 | 1083 |
| 6 | git39 | `5cd7b1c39ee2` | 00:26:31Z | 00:12:39Z | 00:30:23Z | 232 | 1064 |
| 7 | git36 | `bffab2565c54` | 00:26:34Z | 00:12:54Z | 00:30:28Z | 234 | 1054 |
| 8 | git8 | `fe54a02861da` | 00:26:39Z | 00:12:59Z | 00:30:35Z | 236 | 1056 |
| 9 | git40 | `be2afdefd0c3` | 00:26:42Z | 00:13:03Z | 00:30:41Z | 239 | 1058 |
| 10 | git5 | `5015080a6fad` | 00:26:48Z | 00:13:14Z | 00:30:47Z | 239 | 1053 |
| 11 | git35 | `751a3a6fac19` | 00:26:56Z | 00:13:16Z | 00:30:49Z | 233 | 1053 |
| 12 | git7 | `c6555f0514aa` | 00:27:02Z | 00:13:21Z | 00:30:54Z | 232 | 1053 |
| 13 | git32 | `deb3ac409268` | 00:27:09Z | 00:13:41Z | 00:31:05Z | 236 | 1044 |
| 14 | git6 | `e300976f5cf9` | 00:27:16Z | 00:14:14Z | 00:31:10Z | 234 | 1016 |
| 15 | git34 | `200a47f31a26` | 00:27:23Z | 00:14:46Z | 00:31:16Z | 233 | 990 |
| 16 | git31 | `8a046ff5159a` | 00:27:27Z | 00:15:07Z | 00:31:23Z | 236 | 976 |
| 17 | git38 | `b91100efb845` | 00:27:32Z | 00:15:31Z | 00:31:28Z | 236 | 957 |
| 18 | git37 | `49e1b2f2ea37` | 00:27:37Z | 00:16:29Z | 00:31:34Z | 237 | 905 |
| 19 | git23 | `a7946bcb412f` | 00:27:42Z | 00:16:36Z | 00:31:36Z | 234 | 900 |
| 20 | git41 | `a4e7b78a0986` | 00:27:48Z | 00:24:34Z | 00:31:39Z | 231 | 425 |

Derived wave numbers (all stdlib, this run): squash span **125 s**
(00:25:43Z-00:27:48Z), done span **102 s** (00:29:57Z-00:31:39Z), span difference
**-23 s**; READY span 870 s (00:10:04Z-00:24:34Z) collapses into the 102 s flip
window as the sweep runs; lags sit in a 231-254 s band (range 23 s, the span
difference itself) after the first two positions; READY->done runs 1193 s down to
425 s (median 1053 s, mean 1008.1 s), with git41's 425 s set by its late READY at
00:24:34Z — 69 s before the first squash at 00:25:43Z. FIFO test: the READY,
squash and done seat orders are identical lists, **0 inversions in 20 seats**.
git9's READY->done 1082 s is the 5th largest of 20 — ordinary for the 4th-earliest
READY (00:12:09Z) in a queue whose sweep starts at 00:25:43Z.

## Findings

**F1 — Wave241 is exact FIFO: READY order == squash order == done order, 0
inversions.** The sweep squashed in READY-arrival order and flipped done in the
same order (E11 table). There is no reordering to explain: whatever READY->done
measures here, it is time-in-queue until the sweep reaches your ticket, plus the
~235 s lander tail. git9 posting READY 4th and landing 4th is the rule, not a
coincidence to grade as seat speed. Wave228 showed the same shape on n=8 relayed
rows (998 s -> 412 s ladder, `studies/git9-wave228-landing-1212.md:229-286`); wave241
extends it to n=20 with zero exceptions on the relayed set — no censored rows this
time, because every allocation line relays a READY second.

**F2 — READY->done (1082 s) is mostly READY->squash (847 s, 78.3%); the squash->done
tail is 235 s (21.7%).** Quoting the 235 s tail as "the wait" understates
READY->done 4.60x (1082 / 235). The identity closes exactly on named clocks:
847 + 235 = 1082 (E9). The sweep's first squash is at 00:25:43Z, so git9's
READY->squash leg is 814 s of waiting-for-the-sweep plus ~33 s of in-sweep queue
position (00:25:43Z -> 00:26:16Z). Early READY rows cannot land faster than the
sweep start; late READY rows (git41, 425 s total) look "fast" for the mirror
reason. The lever is when the sweep starts, not per-seat landing speed.

**F3 — The pre-READY leg is 89.0% of this row's life and its split is NIC.** Filed
2026-12-12T21:46:31Z -> READY 2026-12-13T00:12:09Z = 8738 s of 9820 s filed->done
(E1/E9). The brief relays no claim, BURST-404, BRIEF-MIRROR or AGENT-PULSE second
for git9 (E2), so none of {cohort wait, mirror wait, work time} can be priced for
this row. Any report attributing the 8738 s to builder speed — or to mirror lag —
invents the split. Both halves of the honest statement are needed: the leg is
point-valued (8738 s), its anatomy is not in evidence.

**F4 — First-try-in-evidence, with a live positive control.** One squash names the
row, the path log is a single create, the blob is identical at squash and HEAD
(E5/E7), and the brief relays no FIX for git9. The same brief relays git23's FIX
chain in full — RED-push, pulse flip, SEEN+READY, FIX round-1 at 00:11:28Z for a
file outside FILES, re-READY, LANDED (E10) — so "no FIX relayed" is evidence of
absence, not absence of evidence about relays. Bounded grade: zero FIX rounds in
evidence; a hub FIX note with no git trace would remain NIC.

**F5 — The READY sha dead-pointer trap re-measures on the auditor itself.** The
wave228 payload warned that its quoted READY sha would be unrecoverable once the
burst branch was deleted (`studies/git9-wave228-landing-1212.md:471-474`).
One cycle later, `957dc43` is fatal and the branch ref is gone (E4): the gate's
prefix-match (`superleader/land_gate.py:139-147`) cannot be re-verified
post-landing for this row either. Landing integrity therefore rests on the squash
carriers (subject row id, single-create path log, blob equality, ancestor check),
exactly as the payload prescribed for its own subject. The trap is now confirmed
on three consecutive git9 rows (wave206 subject, wave228 auditor, this audit of
the auditor) — it is a structural property of the landing flow, not an accident.

**F6 — Lags are flat (231-254 s) because the spans nearly match; do not read a
ladder into them.** With span difference -23 s (102 - 125), done order = squash
order and lags stay in a 23 s band with no monotone trend (254, 251, then
231-239 jitter). Wave238's falling 188 s -> 155 s lag ladder came from a -33 s
span difference on n=4; wave241's near-zero span difference on n=20 produces a
flat band instead. The span difference, computed per wave, predicts the lag shape;
the lag shape alone does not grade the lander.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a misread), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has / one relayed second), **C4** no invented data (NIC named,
never filled).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Print the FIFO test and the span difference on every wave freeze — READY order vs squash order vs done order inversion count, plus flip span minus squash span (wave241: 0 inversions, -23 s): it decides before any per-seat number whether READY->done is queue wait or processing.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done into READY->squash + squash->done on every row and never quote the squash clock as the wait: git9 is 847 s + 235 s = 1082 s, and the 235 s tail alone understates it 4.60x.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **State the pre-READY share next to every wave latency (git9: 8738 s = 89.0% of filed->done) and name its split NIC when claim/mirror seconds are not relayed, instead of attributing it to speed or mirror lag.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade first-try on named carriers only (squash count, path log, blob equality, ancestor) plus the brief's FIX-relay record as positive control — git23's relayed FIX chain is what makes git9's zero-FIX grade evidence.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Treat every READY sha as a dead pointer after landing: verify by squash carriers, never by re-resolving the burst branch (row `957dc43` fatal, branch gone, this run).** | 4 | 5 | 5 | 4 | **18** |

**Winner: rule 1 (20/20, tied with rule 2 — DO THIS FIRST: print the 0-inversion
FIFO test and the -23 s span difference before quoting any wave241 lag or
READY->done, because at 0 inversions every seat's READY->done is its queue
position, and git9's 1082 s means "4th in line", nothing more).** Rule 2 lands
with it: the 847 s + 235 s split is what keeps the 235 s tail from being quoted as
the wait. Rule 3 keeps the 89.0% pre-READY leg visible and honestly unsplit.
Rule 4 is why "first-try-in-evidence" is a grade and not a guess. Rule 5 retires
the READY sha as post-landing evidence, now confirmed on three straight git9 rows.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_261213003930057640): 20 allocations with done/READY seconds, git23 FIX chain in full, mass-landing window 00:29:57Z-00:31:39Z, probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046 (cycle241) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E10/E11/E12; F1-F4 |
| S2 | git replay this session at HEAD `515968e`: 20 allocated squashes `9f0d767`..`a4e7b78` (git9 `65f62a84`, parent `a1a61993`, child `46266df3`, 1 file +493), blob `3480e237` == HEAD, ancestor exit 0, builder sha `957dc43` fatal, subject branch absent | 2026-12-13 | tool (60d) | E4/E5/E7/E8/E11; F1, F2, F4, F5, F6 |
| S3 | method: the audited row's own landed payload — `studies/git9-wave228-landing-1212.md` (squash `65f62a8`, 2026-12-13): READY section :465-489 quoting `957dc43`, dead-pointer warning :471-474, 562 s point and 8-of-10 ladder | 2026-12-13 | method (2y) | E1/E4/E8; F5 |
| S4 | method: the seat chain before it — `studies/git9-wave206-landing-1212.md` (git9 landing audit, 2026-12-12) and its tier/leg conventions reused here | 2026-12-12 | method (2y) | chain form; F3 |
| S5 | tool: supervisor note semantics — `burst/supervisor.py` read this run (2026-12-13): `notes_of` drops `at` :102-106, BURST-404 + `nobrief` :473-476, SEEN/READY writers :537-538 | 2026-12-13 | tool (60d) | E2/E3; F3 |
| S6 | tool: lander decision gate + READY format — `superleader/land_gate.py:110-159` `decide()` (newest READY, SEEN before, no FIX after, sha prefix-match :139-147) and `superleader/ready_note.py` `ready()` (READY = branch + sha12), read 2026-12-13 | 2026-12-13 | tool (60d) | E3/E8; F4, F5 |
| S7 | method: span-difference lag discipline — `studies/git38-wave238-landing-1212.md` (2026-12-12): -33 s span difference explained a falling 188 s -> 155 s lag ladder on n=4 | 2026-12-12 | method (2y) | F6; ranked rule 1 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py:4-8`, read 2026-12-13 | 2026-12-13 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, inversion count and median above | 2026-12-13 | proven math | E9/E11/E12; wave table |

Dated tally: S1-S8 = 8 dated sources >= 5 required (S9 proven math not counted
toward the 5), every tool source inside the 60-day threshold at the 2026-12-13
reference date; no number above rests on an invented timestamp.

## Risks and open questions

- **The hub done/READY seconds stay B until a board note quote lands.** If a board
  read contradicts E3 (00:12:09Z) or E6 (00:30:11Z), the 1082 s point, the FIFO
  test and the 89.0% share move; the git-measured legs (READY->squash is B+M
  mixed, squash->done is B+M mixed) shift with them, while blob/ancestor/FIX
  carriers (E5/E7/E8) do not.
- **SEEN and READY seconds are relayed fused.** 1082 s is the point if the relay
  names the READY second and an upper bound if it names the SEEN second (E3);
  the FIFO test inherits that caveat for all 20 seats equally.
- **The pre-READY split is NIC for git9 (E2/F3).** Claim, BURST-404, BRIEF-MIRROR
  and AGENT-PULSE instants are neither relayed for this row nor present in the
  clone; the 8738 s leg must not be attributed to any one cause.
- **git41 is the wave's edge case.** Its READY at 00:24:34Z is 69 s before the
  first squash; its 425 s READY->done is a queue-position artefact (F1/F2), and
  any cohort mean including it (mean 1008.1 s vs median 1053 s) should be quoted
  with the median, as here.
- **The FIFO result covers the 20 allocated seats with relayed READYs.** git15
  and git42 were READY pending the lander at 00:28:06Z / 00:30:20Z (E10) outside
  this allocation; whether they landed after the window in READY order is not
  claimed here.
- **`opencode.json` is pre-existing harness state**, modified before this row
  (model/MCP/subagent config, 1 insertion / 1 deletion); it stays unstaged and is
  never committed by this row — commits add this study file by explicit path.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave241-landing-1212.md` -> **32** (>= 5, Done-when 1; measured this session, exit 0, re-run by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave241-landing-1212.md` -> exit 0, `dated=16 oldest=2026-12-12 reference=2026-12-13`, no STALE line (measured this session, re-run by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 175.09s** (exit 0, measured this session by the checker; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213003930057640`; add-commit sha
`9b5af81f14d303c3ce48854e87e64ee1f2daf335` (measured with `git rev-parse HEAD`
after the commit that adds this file alone, 2026-12-13; this follow-up commit
supersedes it as branch tip, so the pushed tip sha at push time is the one to
post). CHECK output: brief
CHECK **32** >= 5 required; freshness exit 0 `dated=16` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). A follow-up commit on this row
restates the add-commit sha with these measured outputs.

## FILES

- studies/git9-wave241-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
