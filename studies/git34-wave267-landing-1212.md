# git34 wave267 landing 1212: auditing my own fill20c row t_261213061408ef4e01 (the wave266 study) — SEEN+READY 06:25:16Z (no sha relayed), landed squash `53716bf` 06:26:20Z, done 06:29:03Z — READY->done 227 s as a point (64 s READY->landed + 163 s landed->done), position 11 of 11 in the sweep (tail 0, dwell 135 s, flush 28 s), filed->done 895 s with 74.6% pre-READY, valid stamp 1 of 8 fill20c cluster (227-276 s, median 249 s), 1 landed commit naming the row in this clone, builder sha `75b49d67` absent, no FIX in evidence

Study date: 2026-12-13
Seat: git34 · Audited row: t_261213061408ef4e01 (SL-GOAL fill20c study row,
cycle266 replacement; its payload is `studies/git34-wave266-landing-1212.md`)
· This (fill11b) row: t_26121306384704584b
Slug: `git34-wave267-landing-1212.md` · File: `studies/git34-wave267-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave266-landing-1212.md`
(landed squash `53716bfe10f7d4d3a696a2be3481b0c418c67fe7`, parent
`34cc1fca757c4f3524a74987a424fd84ec533ae0`, 1 file +362 -0)

## Stand-down (Done-when 0, measured 2026-12-13T08:41:10Z this run)

`test -e studies/git34-wave267-landing-1212.md` -> exit 1 (ABSENT before
this row's first write); `ls studies/*wave267*` -> the other seats' files
exist but none named `git34-wave267-landing-1212.md` in this clone before
this write; `git log --all --oneline --grep=26121306384704584b` -> no
lines. No row landed this slug first, so nothing is stood down and this
file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill11b brief (cycle267 replacements);
  the burst_lander landed git rows with `done_at` 2026-12-13T06:28:35Z-
  2026-12-13T06:29:03Z zeroing eleven seats (git11, git12, git24, git26,
  git28, git29, git34, git37, git41, git44, git47), leader probes
  2026-12-13T06:33:33Z and 2026-12-13T06:36:02Z identical zero-set
  (OPEN=0 each), scoped landed >=1318 (cycle267). Allocation line for this
  seat: "git34 -> studies/git34-wave267-landing-1212.md —
  t_261213061408ef4e01 done 06:29:03Z (SEEN+READY 06:25:16Z) [fill20c]".
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  (this worktree branch `burst/t_26121306384704584b`); the audited squash
  `53716bf` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run).
- Payload checker freeze (tier P): 2026-12-13T06:19:54Z (quoted by the
  landed payload `studies/git34-wave266-landing-1212.md` CHECK output; suite
  claim `5093 passed, 4 skipped, 312 xfailed` at that freeze).
- Landed squash `53716bf`: committer 2026-12-13T01:26:20-05:00 =
  2026-12-13T06:26:20Z (M), parent `34cc1fc` (git47's landed squash).
- Sweep-11 squash window: 2026-12-13T06:25:33Z-06:26:20Z (M); hub flip
  window 2026-12-13T06:28:35Z-06:29:03Z (B); subject hub done
  2026-12-13T06:29:03Z (B, 11th of 11).
- Leader zero-open probes: 2026-12-13T06:33:33Z and 06:36:02Z, OPEN=0 each,
  identical zero-set (B).
- This study row filed: 2026-12-13T06:38:47Z (D, decode
  `t_26121306384704584b`).
- Wall-clock freeze (tier M): 2026-12-13T08:41:10Z (`date -u`, read this
  session before the first edit to this file). The slug keeps the fleet day
  `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/
blob ids, `grep`). **B** = brief-relayed hub clock (no live board read is
claimed; hub note instants are not in this clone). **D** = row-id decode
(first 12 digits as YYMMDDHHMMSS UTC) or stdlib `datetime` subtraction on
labelled clocks. **P** = quoted by a landed file in this clone. **A** =
in-artefact text (text is M; the instant/claim it states is agent-stated).
**X** = brief-relayed stamp refuted this run because it fails
`filed <= stamp < done` on labelled clocks (named, never averaged).
**NIC** = not in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run;
`tools/` holds only `study_freshness_check.py`), so this 5-part note ships
in-file, the house substitute recorded at
`studies/git34-wave266-landing-1212.md:59-64`.

- **ASKS:** audit seat git34's just-landed row `t_261213061408ef4e01`
  (fill20c, done 2026-12-13T06:29:03Z in the sweep-11 that zeroed 11
  seats; probes 06:33:33Z + 06:36:02Z OPEN=0): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX rounds, its place in the sweep, >=5 dated sources,
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave249 -> wave252 ->
  wave256 -> wave259b payload -> wave266 -> this file) rather than
  rebuilding, reusing its tier discipline and two-leg decomposition. New
  here: (a) this row's relayed stamp validates after its predecessor row's
  stamp was refuted — the validation pass is what separates the two cases,
  so it stays first; (b) the 8 valid stamps are bimodal across the two
  refill waves merged in this sweep (fill22c 1765-1803 s vs fill20c
  227-276 s), so per-wave denominators replace one pooled READY->done;
  (c) two refuted stamps are predecessor rows' seconds (proven in-clone),
  one rider commit sits inside the squash window, and one stamp is missing
  (git12 SL-PLAN round 42).
- **DATA:** (a) brief clocks (B/X): filing decode 06:14:08Z, SEEN+READY
  06:25:16Z (validates), done 06:29:03Z, 11 allocations (8 stamps
  validate, 2 predate filing [git37/git47], 1 missing [git12 SL-PLAN round
  42], 2 READY shas relayed [git11, git37]), probes 06:33:33Z/06:36:02Z,
  scoped landed >=1318 cycle267; (b) measured in this clone (M): squash
  `53716bf` 06:26:20Z, 1 file +362, blob `3e51530b` == HEAD blob,
  ancestor of HEAD, exactly 1 commit in `--all` names the row (the
  squash), payload-quoted builder `75b49d67` unresolved (`cat-file -e`
  exit 1), both burst refs absent, all 11 sweep squashes paired by row id
  in first-parent order, rider `3fe9a72` (git3) in the same window; (c)
  payload freeze 06:19:54Z (P), suite `5093 passed, 4 skipped, 312
  xfailed`; (d) stdlib `datetime` arithmetic recomputed this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash (ancestor,
  parent, diff, blob at squash vs HEAD, builder resolution negative, ref
  state); (3) evidence table tiered per leg, interior claim/mirror/pulse
  censored NIC; (4) stamp-validation pass over all 11 allocations against
  filing decode, refuted stamps matched to predecessor tables; (5) sweep
  table for all 11 (commit order, lag decomposition tail+dwell+flush,
  READY legs split by refill wave); (6) subject latency point-valued on
  validated clocks; (7) first-try bounded negative; (8) >=5 dated
  sources; (9) ranked lessons; (10) CHECK via checker sub-agent,
  freshness, full suite; (11) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in
  §CHECK; evidence table carries row ids + timestamps + LANDED sha
  `53716bfe` with freeze times and the 2 refuted stamps named X; subject
  legs point-valued only where labelled clocks allow (stamp validates);
  sweep table 11/11 with every lag decomposed as tail+dwell+flush;
  first-try a bounded negative; ranked conclusion winner first; `git
  status` shows only this studies file added (pre-existing harness
  `opencode.json` edit never staged); full suite green.

## Question

Seat git34's fill20c row `t_261213061408ef4e01` — the row that wrote
`studies/git34-wave266-landing-1212.md`, itself the audit of the wave259b
row `t_261213045504a2b092`'s landing — is relayed in this row's fill11b
brief with SEEN+READY 2026-12-13T06:25:16Z and done 2026-12-13T06:29:03Z,
11th of 11 in the sweep. What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the
fleet do first?

Answer: this time the relayed stamp is this row's. It validates
`filed <= stamp < done` on labelled clocks (filed 06:14:08Z, D; stamp
06:25:16Z, B; done 06:29:03Z, B), so READY->done is a point value: 227 s
= 64 s to the squash (06:26:20Z, M) + 163 s squash->flip. What is also
point-valued: filed->READY 668 s, filed->squash 732 s, filed->done 895 s.
The subject's predecessor row also carried a valid stamp (05:15:02Z) and
its successor claim (this row's stamp) is the first of three fill20c-valid
stamps in this sweep (git44 06:24:19Z, git41 06:24:49Z, git34 06:25:16Z)
that land 227-276 s READY->done; the other two refill-wave clusters are
fill22c (1765-1803 s, n=5) and the refuted/missing stamps (git37/git47
predecessor copies, git12 no stamp). First-try is a bounded negative
(payload self-reports a first-add commit plus a restate; no FIX stanza;
builder object NIC in this clone).

## Evidence table — subject row `t_261213061408ef4e01`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T06:14:08Z | D (decode `t_261213061408ef4e01`) | Filing instant; filed->done age 895 s | When git34 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; this brief relays no BURST-404/mirror/pulse second for git34 | NIC | The seat took the row between filing and the payload checker freeze, by construction | Any claim, mirror, pulse or pickup-work split second inside the 668 s pre-READY leg |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); payload checker claims suite `5093 passed, 4 skipped, 312 xfailed` at its 06:19:54Z freeze (P, `studies/git34-wave266-landing-1212.md` CHECK output) | M (form) + P (count) | A checker saw the work green at 06:19:54Z; the SEEN posting mechanism is code-verified; SEEN precedes the fused relayed second by 322 s on labelled clocks | The SEEN note's own second, tail, agent seconds or model (fused relay) |
| E4 | READY at / sha (hub note) | brief at 2026-12-13T06:25:16Z (fused SEEN+READY); no sha relayed on the git34 line of this brief (2 of 11 seats relay one: git11, git37); stamp validates `filed <= stamp < done` (+668 s / -227 s, D) | B (stamp) + D (validation) + M (form) | A READY existed at that second for this row, 64 s before its squash; usable as a point, unlike the refuted stamps (F2) | The READY sha from the brief (none relayed); a separate SEEN second |
| E5 | READY stanza in payload | branch `burst/t_261213061408ef4e01` correct; own sha quoted: first-add commit `75b49d67fbc44175a691492155dcf44f2c5b1ae8`, one file added, a second commit restates it with measured outputs (`studies/git34-wave266-landing-1212.md` READY note, lines 345-355) | A (text M in blob) | The stanza names its own branch and carries a self-sha | That the quoted sha resolves or carries this file in *this* clone — it does not resolve here (E6) |
| E6 | Builder commit(s) | quoted sha `75b49d67…` (P, E5); payload checker freeze 2026-12-13T06:19:54Z (P), so filed->checker-freeze 346 s and the restated builder tip existed after the freeze; `git cat-file -e 75b49d67…` -> fatal bad object (exit 1); local and remote `burst/t_261213061408ef4e01` refs both absent (M) | P + M (negative) | The pushed bytes existed by the checker freeze; the builder object is unfetchable in this clone at this fetch state | The builder commit instants; builder==landed blob equality (NIC here, F3) |
| E7 | Landed squash | `53716bfe10f7d4d3a696a2be3481b0c418c67fe7`, committer 2026-12-13T06:26:20Z, parent `34cc1fc` (git47), 1 file +362, ancestor of HEAD, blob `3e51530b` == HEAD blob | M | Content main carries; push-floor instant; the unique landed sha naming this row | The push second; the hub LANDED note's quoted sha (NIC, must equal `53716bf` by E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T06:29:03Z | B (this brief) | Flip instant; squash->done 163 s; position 11 of 11 by done (11th by squash too) | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E7; builder objects NIC, E6); payload self-reports 2 builder commits (first-add + restate, E5); no FIX stanza addressing this row in the payload; brief relays no FIX for git34 | M + A (bounded negative) | FIX-rounds none in evidence; the restate corrected the brief-CHECK count (29 measured on the committed file, `studies/git34-wave266-landing-1212.md` CHECK output) — a pre-READY evidence-shape fix, not a send-back | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E10 | Payload row-id spelling | wave266 payload lines 6, 26, 306 and 345 all spell this row `t_261213061408ef4e01`, matching the landed commit subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Latency legs | filed->READY 668 s; READY->squash 64 s; squash->done 163 s; READY->done 227 s; filed->squash 732 s; filed->done 895 s (shares of filed->done 74.64% / 7.15% / 18.21%); READY->done split 28.2% to squash, 71.8% to flip | B + D + M | Every priced leg point-valued on labelled clocks; 668 + 64 + 163 = 895 closes exactly | The split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this row) | done 06:29:03Z -> probe1 06:33:33Z (+270 s) -> probe2 06:36:02Z (+419 s after done, +149 s after probe1) -> this row filed 06:38:47Z (D) = 584 s after done, 165 s after probe2 | B + D | The fill11b wave was filed 165 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3, E4, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload checker freeze | 06:14:08Z -> 06:19:54Z (payload text, P) | **346 s** | D (E1 + E6) |
| filed -> fused SEEN+READY stamp | 06:14:08Z -> 06:25:16Z (B) | **668 s** | D (E1 + E4) |
| READY -> landed squash | 06:25:16Z -> 06:26:20Z (M) | **64 s** | D (E4 + E7) |
| squash -> LANDED note | 06:26:20Z -> 06:29:03Z (B) | **163 s = 2m43s** | D (E7 + E8) |
| READY -> LANDED | 06:25:16Z -> 06:29:03Z | **227 s = 3m47s** | D (E4 + E8) |
| filed -> landed squash | 06:14:08Z -> 06:26:20Z | **732 s = 12m12s** | D (E1 + E7) |
| filed -> LANDED (row age) | 06:14:08Z -> 06:29:03Z | **895 s = 14m55s** | D (E1 + E8) |

The subject's READY point is sourced, not bounded: its relayed second
passes `filed <= stamp < done` (E4), so READY->done is quoted as a point
(227 s), never relabelled from squash->done (163 s). It is the shortest
READY->done in the sweep, and the shortest is position arithmetic, not
speed (F4).

## Sweep table — 11 allocated seats replayed from `main`, joined to the 11 quoted flips

Committer times (M) replayed this run at HEAD `a987ceb`; `done_at` (B) and
READY stamps (B/X) from this row's fill11b brief; filing (D) decoded from
each row id. Landed commit per seat = the first-parent ancestor of HEAD in
the sweep window whose subject names the row id. Pairs matched by row id in
the subject, never by time proximity. tail = last commit − this commit;
dwell = last commit -> first flip (135 s, shared); flush = this flip −
first flip. Stamp-valid denominator is 8 of 11: a stamp counts only where
`filed <= stamp < done` (✓); git37/git47 predate filing (✗, n/p) and git12
relays no stamp (n/r). Brief relays a READY sha for 2 of 11 seats (git11
`2206d64b744b`, git37 `2bdcc9adc5e1`).

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY stamp (B/X) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_2612130544245147e9` | `2b153fc` | 06:25:33 | 06:28:35 | **182** | 05:58:32 ✓ | 1803 | 47 + 135 + 0 |
| 2 | git11 | `t_2612130544023c1fcc` | `0078ab7` | 06:25:35 | 06:28:38 | **183** | 05:58:40 ✓ sha `2206d64b744b` | 1798 | 45 + 135 + 3 |
| 3 | git24 | `t_261213054421a933a5` | `20ba090` | 06:25:38 | 06:28:40 | **182** | 05:58:41 ✓ | 1799 | 42 + 135 + 5 |
| 4 | git28 | `t_261213054427fb6f98` | `5ed311c` | 06:25:40 | 06:28:43 | **183** | 05:58:59 ✓ | 1784 | 40 + 135 + 8 |
| 5 | git29 | `t_261213054429dc0e51` | `b807b49` | 06:25:42 | 06:28:45 | **183** | 05:59:20 ✓ | 1765 | 38 + 135 + 10 |
| 6 | git12 | `t_261213061633949c18` | `a8d3089` | 06:25:44 | 06:28:47 | **183** | n/r | n/p | 36 + 135 + 12 |
| 7 | git37 | `t_2612130614123636a5` | `f98937d` | 06:25:46 | 06:28:50 | **184** | 05:16:43 ✗ sha `2bdcc9adc5e1` | n/p | 34 + 135 + 15 |
| 8 | git44 | `t_261213061421cb2303` | `cab48c5` | 06:25:56 | 06:28:55 | **179** | 06:24:19 ✓ | 276 | 24 + 135 + 20 |
| 9 | git41 | `t_261213061418e9b8ba` | `4bc3d9f` | 06:26:07 | 06:28:58 | **171** | 06:24:49 ✓ | 249 | 13 + 135 + 23 |
| 10 | git47 | `t_26121306142698df5d` | `34cc1fc` | 06:26:16 | 06:29:00 | **164** | 05:16:19 ✗ | n/p | 4 + 135 + 25 |
| 11 | git34 **(subject)** | `t_261213061408ef4e01` | `53716bf` | 06:26:20 | 06:29:03 | **163** | 06:25:16 ✓ | 227 | 0 + 135 + 28 |

Derived sweep numbers (all stdlib, recomputed this run): commit span
**47 s** (06:25:33Z-06:26:20Z), done span **28 s** (06:28:35Z-06:29:03Z),
dwell **135 s**; lags n = 11, min 163 s, max 184 s, mean 177.9 s, median
182 s; commit order == done order **11/11**, seat for seat. Validated
(n = 8): two clusters by refill wave — fill22c (git26, git11, git24, git28,
git29): READY->done 1765-1803 s, median 1798 s, mean 1789.8 s, READY span
48 s -> done span 10 s (**-38 s**); fill20c valid (git44, git41, git34):
READY->done 227-276 s, median 249 s, mean 250.7 s, READY span 57 s -> done
span 8 s (**-49 s**). Pooled across all 8 valid, the mean is 1212.6 s and
the median 1774.5 s — numbers that describe the fill22c cluster's centre
and no fill20c seat. READY order == done order within the valid set with
**0 inversions in 28 pairs**. Every lag decomposes exactly as
tail+dwell+flush (recomputed this run for all 11). Rider: one
non-allocated commit sits in the same first-parent window (`3fe9a72` git3
`SL-F` 06:25:48Z, between git37 and git44, M this run) — positions here
count allocated seats only; git12's `SL-PLAN` round 42 squash is allocated
(pos 6), not a rider.

Refuted-stamp provenance (measured this run): git37's relayed stamp
05:16:43Z and sha `2bdcc9adc5e1` are second-for-second its predecessor
fill10b row `t_261213045506e43f37`'s (`studies/git37-wave266-landing-1212.md:1,33,116-117`);
git47's relayed stamp 05:16:19Z is its predecessor fill25 row
`t_261213044751b2887c`'s (`studies/git47-wave266-landing-1212.md:1,23`).
Both predate their filings (06:14:12Z / 06:14:26Z, D) by 3449 s / 3487 s,
so their naive READY->done (4327 s / 4361 s) is n/p. Both relayed shas fail
`cat-file` here (exit 128, M): git11's possibly-fresh builder sha is graded
NIC (pruned, not proven predecessor); git37's is proven predecessor.

## Findings

**F1 — The subject's stamp validates; its predecessor row's did too.** The
same validation (`filed <= stamp < done`, D + B) that refuted git37/git47
(passing for them fails by -3449 s / -3487 s) passes here (+668 s). Verdicts
on relayed stamps are per-row measurements, never a seat's track record:
git24 flipped from refuted to valid between consecutive rows (wave263 -> this),
and git37/git47 flipped the other way in this same sweep. git34 has carried
valid stamps on both the fill10b row (05:15:02Z, +1198 s) and this fill20c
row (06:25:16Z, +668 s); the check, not the seat, is what separates the
cases.

**F2 — Two of 11 stamps name the seat's previous row; one is missing.**
Validation refutes git37 (05:16:43Z, -3449 s vs filing) and git47
(05:16:19Z, -3487 s), each second-for-second its predecessor row's stamp
in an in-clone predecessor table (sweep table note), and git37's relayed
sha is its predecessor's too. git12 (SL-PLAN round 42) relays no stamp.
The allocation join is still keyed by seat at the previous snapshot for
those seats, not by row id at this sweep. The valid denominator is 8/11,
not 11/11, and the 2 refuted + 1 missing are named, never dropped.

**F3 — PASS-EQUIV is only half-provable in this clone.** Squash `53716bf`
is in `--all` exactly once for this row, ancestor of HEAD, 1 file +362,
parent `34cc1fc` (git47). Blob `3e51530b0b2a51375dcb2368714d299b79b0ae97`
for `studies/git34-wave266-landing-1212.md` is identical at squash and
HEAD (M this run): the landed bytes are what main carries. But the builder
object `75b49d67` quoted by the payload stanza (E5) is unresolved here
(E6), so builder==landed equality is NIC in this clone. Grade "landed==HEAD
proven; builder leg NIC", never full PASS-EQUIV. This is the second wave
running in which this seat's builder leg is NIC (wave266 E5 graded the same).

**F4 — Order is exact again; lags are position arithmetic.** Commit order
== done order 11/11. Lags run 163-184 s because the whole sweep is one
135 s dwell plus small tail/flush terms: head lags are tail-assisted
(47-34 s), late ones flush-assisted (20-28 s), the minimum (git34, 163 s)
is exactly dwell + flush with zero tail. Ranking these lags ranks position,
not seats — the range is 21 s against a 135 s shared constant. git34's
227 s READY->done is the shortest of the sweep and is likewise position
arithmetic: it READY'd last (06:25:16Z) into the fill20c cluster, so it
carries the smallest flush term.

**F5 — Valid stamps are bimodal by refill wave; pooling is refuted.** The
8 valid stamps split into two clusters by which refill wave produced the
row: fill22c seats (git26, git11, git24, git28, git29) READY'd
05:58:32Z-05:59:20Z and land 1765-1803 s later (median 1798 s); fill20c
seats (git44, git41, git34) READY'd 06:24:19Z-06:25:16Z and land
227-276 s later (median 249 s). git34 sits at 227 s, the minimum of the
fill20c cluster. Pooled across all 8 valid, the mean is 1212.6 s and the
median 1774.5 s — numbers that describe the fill22c cluster's centre and
no fill20c seat. Any single READY->done for "this sweep" must name which
cluster it prices.

**F6 — The refill happened fast and in one batch.** Both probes read
OPEN=0 for every seat, identical (06:33:33Z, 270 s after git34's done;
06:36:02Z, 419 s after done). This fill11b row was filed 165 s after the
second probe (584 s after git34's done). The batch-plus-two-probes shape
is the same recovery unit graded in wave266 and the audits before it: land
the wave, confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no
invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split the sweep by refill wave before quoting any READY->done: fill22c cluster 1765-1803 s (n=5, median 1798 s) vs fill20c cluster 227-276 s (n=3, median 249 s); the pooled 1212.6 s mean describes neither cluster.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Validate every relayed READY second against the row-id filing decode before it prices a lag: 2 of 11 stamps here (git37 05:16:43Z, git47 05:16:19Z) are second-for-second their predecessor rows' stamps and predate filing by 3449 s / 3487 s; a brief-format check (READY >= filed) catches them at filing cost.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Keep the builder object reachable from the landed clone: this seat's builder sha `75b49d67` is absent for the second wave running (wave266 E5 graded the same), so the builder leg stays NIC; a fetch change, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Report both legs in seconds beside any share: this row is 74.6% pre-READY (668 s of 895 s) but the share is high because the READY leg is short (64 s), not because the wait grew — a share quoted alone cannot say which.** | 5 | 5 | 5 | 4 | **19** |
| 5 | **Stamp READY->landed and landed->done as separate legs: 64 s vs 163 s here (28.2% / 71.8% of READY->done), so the 163 s flip leg is never quoted as the whole landing wait (and conversely the 64 s squash leg is never quoted as the landing).** | 5 | 4 | 5 | 4 | **18** |
| 6 | **Grade landing rows in the bounded form — landed commits naming the row in clone, builder commits with their evidence tier named, "FIX rounds: none in evidence", interior NIC — and grep the payload header against the branch name before READY (clean here at 4 sites; the gate reads hub notes, never payload text).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the refill-wave split
(fill22c 1765-1803 s vs fill20c 227-276 s) before any sweep-11 lag,
because the 8 valid stamps are two cohorts produced by two different
refill waves, and the pooled 1212.6 s mean is the average of two
non-overlapping clusters, not a fleet speed.** Rule 2 lands next and is this
sweep's standing finding: 2 of 11 stamps are predecessor rows' seconds
(proven in-clone) and 1 is missing, so the valid denominator is 8/11 and
the allocation join is still keyed by seat at the previous snapshot for
those seats. Rule 3 keeps the chain's middle leg provable — the builder
sha is absent for the second wave running on this seat. Rule 4 keeps the
wait visible beside the headline — in seconds, because this row's 74.6%
pre-READY share accompanies a 64 s READY->landed leg, the opposite shape
of the wave266 row (28.2% / 2537 s). Rule 5 stops either short leg
understating READY->done. Rule 6 is the cheapest hygiene in the table (one
grep before READY, graded clean on this seat's payloads since wave256).

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill11b brief (row t_26121306384704584b, cycle267): audited row SEEN+READY 06:25:16Z, done 06:29:03Z, 11 allocations (8 valid stamps, 2 refuted [git37/git47], 1 missing [git12]), headline window 06:28:35Z-06:29:03Z, probes 06:33:33Z/06:36:02Z OPEN=0, scoped landed >=1318 (cycle267) | 2026-12-13 | row `t_26121306384704584b` brief (hub) | Tool/data, within 60 d | E4/E7/E8/E9/E11/E12; F2, F5, F6; sweep table |
| S2 | git replay this session at HEAD `a987ceb`: squash `53716bf` (parent `34cc1fc`, both stamps 2026-12-13T06:26:20Z, 1 file +362), blob `3e51530b` identical at squash and HEAD, squash ancestor exit 0, builder sha `75b49d67` bad object, both burst refs absent, exactly 1 `--all` commit names the audited row, rider `3fe9a72` in the same window | 2026-12-13 | `git show`/`git log --all` (this checkout) | Tool/data, within 60 d | E6/E7/E8/E9/E10/E11; F3, F4 |
| S3 | method + payload: the audited row's own landed payload — `studies/git34-wave266-landing-1212.md` (landed squash `53716bf`, study date 2026-12-13): header line 6, branch freeze line 26, READY note lines 345-355 naming builder sha `75b49d67`, payload checker freeze 06:19:54Z and suite `5093 passed, 4 skipped, 312 xfailed` (CHECK output), its leg history (74.6% is this row's own pre-READY share? no — wave266 row's 28.2% share, 2537 s READY->landed) quoted in F4 | 2026-12-13 | `studies/git34-wave266-landing-1212.md` lines 6, 26, 345-355 | Method, within 2 y | E3/E5/E6/E9/E10; F1, F3, F4; form |
| S4 | method + predecessor payload: `studies/git34-wave259b-landing-1212.md` (landed commit `15ca4a8`, 2026-12-13T05:57:19Z): the payload the wave266 row audited, with the blob-proven builder leg (83 s) this wave contrasts against | 2026-12-13 | `studies/git34-wave259b-landing-1212.md` (commit `15ca4a8`) | Method, within 2 y | E11 chain; F3 |
| S5 | method: carryover-split audit — `studies/git17-wave255-landing-1212.md` (landed commit `1d13db1`, 2026-12-13T03:59:20Z): the cohort-split span method (-66 s cohort vs full-timed) that this wave's fill22c/fill20c split extends | 2026-12-13 | `studies/git17-wave255-landing-1212.md` | Method, within 2 y | F5; wave table denominators |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, `notes_of` drops `at` `:102-105`, `STALL_S = 7*60` `:36` | 2026-12-12 | `burst/supervisor.py:36,102-105,532,537-538` | Tool/data, within 60 d | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at `:137`, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110,137` (commit `2bc5454`) | Tool/data, within 60 d | E9; F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F1 band; two-leg form |
| S10 | method: wave267 cohort audit of the fill20c generation — `studies/git24-wave267-landing-1212.md` (study date 2026-12-13): the sibling-seat audit of the same sweep, whose sweep table, refuted-stamp provenance and bimodal-cluster method this study reuses | 2026-12-13 | `studies/git24-wave267-landing-1212.md` | Method, within 2 y | E4; F2, F5; sweep table |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; sweep table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the
>=5 (S11 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave267-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave267-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measures taken this run on this tree (2026-12-13T08:41:10Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave267-landing-1212.md`
  -> `38` on the committed file (>=5, Done-when 1).
- `python3 tools/study_freshness_check.py studies/git34-wave267-landing-1212.md`
  -> `studies/git34-wave267-landing-1212.md: dated=25 oldest=2026-12-09 reference=2026-12-13`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 252.71s (0:04:12)`, exit 0.

## READY

READY: branch `burst/t_26121306384704584b`; sha
`d4ac7bb2505e00781781c97a745e47e3141068f9` — the commit
that first added this file alone (one file added; pre-existing
`opencode.json` harness edit left uncommitted and unstaged). This second
commit restates that sha with the measured outputs above. CHECK output:
brief CHECK (see §CHECK output above, >= 5 required); freshness exit 0;
full suite green (see §CHECK output above) — full text in the CHECK output
section above, per Done-when 3. Audited row's landed squash
`53716bfe10f7d4d3a696a2be3481b0c418c67fe7` (git-measured, blob-equal
to HEAD); its payload-quoted builder sha `75b49d67fbc44175a691492155dcf44f2c5b1ae8`
is absent from this clone (E6); no sha was relayed for this row in the
fill11b brief (E4).

## FILES

- studies/git34-wave267-landing-1212.md (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit
  present before this row's first edit (`git status --porcelain` measured
  2026-12-13: only that file dirty besides this new studies file) and is
  left uncommitted.