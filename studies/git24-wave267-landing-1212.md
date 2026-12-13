# git24 wave267 landing 1212: subject row t_261213054421a933a5 — SEEN+READY 05:58:41Z validates (filed 05:44:21Z, +860 s), squash `20ba090` 06:25:38Z, done 06:28:40Z — READY->done 1799 s (1617 to squash + 182 to flip), 3rd of 11 by squash and by done, commit order == done order 11/11, valid stamps 8/11 but bimodal (fill22c 1765-1803 s n=5, fill20c 227-276 s n=3; pooled mean 1212.6 s describes no seat), 2 refuted predecessor stamps (git37/git47), 1 missing (git12 SL-PLAN)

Study date: 2026-12-13
Seat: git24 · Audited row: t_261213054421a933a5 (SL-GOAL fill22c study row; its
payload is `studies/git24-wave263-landing-1212.md`) · This (fill11b) row:
t_261213063841a17e73
Slug: `git24-wave267-landing-1212.md` · File:
`studies/git24-wave267-landing-1212.md`
Vehicle landed by the audited row: `studies/git24-wave263-landing-1212.md`
(squash `20ba0900d9e23ed053028ba7063801d9521ce1e3`, 1 file +499 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git24-wave267-landing-1212.md` -> ABSENT before this row's
first write (measured this run); no `*wave267*` file exists in `studies/`;
`git log --all --oneline --grep=wave267` -> no lines. No row landed this slug
first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T05:44:21Z (D, row-id decode
  `t_261213054421a933a5`: digits `261213054421`).
- Subject payload checker freeze: 2026-12-13T05:52:38Z (P, quoted in its
  payload `studies/git24-wave263-landing-1212.md:443-445`); suite claim
  `5093 passed, 4 skipped, 312 xfailed` at that freeze (P, `:454-456`).
- Brief SEEN+READY stamp for the subject: 2026-12-13T05:58:41Z (B, this
  row's fill11b brief allocation) — **validates**: filed <= stamp < done
  (+860 s, -1799 s; E4).
- Landed squash `20ba090`: committer 2026-12-13T01:25:38-05:00 =
  2026-12-13T06:25:38Z (M), parent `0078ab7` (git11).
- Sweep-11 squash window: 2026-12-13T06:25:33Z-06:26:20Z (M, 11 allocated
  squashes, see sweep table; one non-allocated rider in the same
  first-parent window); hub flip window 2026-12-13T06:28:35Z-06:29:03Z
  (B, 11 quoted `done_at` seconds); subject hub done 2026-12-13T06:28:40Z
  (B, 3rd of the 11).
- Leader zero-open probes: 2026-12-13T06:33:33Z and 06:36:02Z, OPEN=0 each,
  identical zero-set (B, this row's brief); scoped landed >=1318 (cycle267, B).
- This study row filed: 2026-12-13T06:38:41Z (D, decode
  `t_261213063841a17e73`).
- This worktree: branch `burst/t_261213063841a17e73` at HEAD
  `9a5f64274a4fed10faae40a355afdd5c2bf8d993` (M); wall-clock freeze
  2026-12-13T06:49:03Z (`date -u`, read this run before the first write). The
  slug keeps the fleet day `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/blob
ids, `grep`). **B** = brief-relayed hub clock (no live board read is claimed;
hub note instants are not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC) or stdlib `datetime` subtraction on labelled
clocks. **P** = quoted by a landed file in this clone. **A** = in-artefact
text (text is M; the instant/claim it states is agent-stated). **X** =
brief-relayed stamp refuted this run because it fails
`filed <= stamp < done` on labelled clocks (named, never averaged). **NIC**
= not in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run;
`tools/` holds only `study_freshness_check.py`), so this 5-part note ships
in-file, the house substitute recorded at
`studies/git24-wave263-landing-1212.md:59-64`.

- **ASKS:** audit seat git24's just-landed row `t_261213054421a933a5`
  (fill22c, done 2026-12-13T06:28:40Z in the sweep-11 that zeroed 11 seats;
  probes 06:33:33Z + 06:36:02Z OPEN=0): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in
  the sweep, >=5 dated sources, ranked fleet lesson (first = do first). Cite
  row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave251 -> wave256 ->
  wave259b -> wave263 -> this file) rather than rebuilding, reusing its tier
  discipline and tail+dwell+flush decomposition. New here: (a) this row's
  relayed stamp validates after its predecessor row's stamp was refuted —
  the validation pass is exactly what separates the two cases, so it stays
  first; (b) the 8 valid stamps are bimodal across the two refill waves
  merged in this sweep (fill22c ~1790 s vs fill20c ~251 s), so per-wave
  denominators replace one pooled READY->done; (c) two refuted stamps are
  again predecessor rows' seconds (proven in-clone), and one rider commit
  sits inside the squash window.
- **DATA:** (a) brief clocks (B/X): filing decode, SEEN+READY 05:58:41Z
  (validates), done 06:28:40Z, 11 allocations (8 stamps validate, 2 predate
  filing [git37/git47], 1 missing [git12 SL-PLAN round 42], 2 READY shas
  relayed of which 1 is a proven predecessor sha), probes, scoped landed
  >=1318 cycle267; (b) measured in this clone (M): squash `20ba090`
  06:25:38Z, 1 file +499, blob `969efdc6` == HEAD blob, ancestor of HEAD,
  exactly 1 commit in `--all` names the row (the squash), payload-quoted
  builder `7c39d08f` unresolved (`cat-file -e` exit 1), both burst refs
  absent, both relayed shas unresolvable (exit 128); all 11 sweep squashes
  paired by row id in first-parent order; (c) stdlib `datetime` arithmetic
  recomputed this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash (ancestor,
  parent, diff, blob at squash vs HEAD, builder resolution negative, ref
  state); (3) evidence table tiered per leg, interior claim/mirror/pulse
  censored NIC; (4) stamp-validation pass over all 11 allocations against
  filing decode, refuted stamps matched to predecessor tables; (5) sweep
  table for all 11 (commit order, lag decomposition tail+dwell+flush,
  READY legs split by refill wave); (6) subject latency point-valued on
  validated clocks; (7) first-try bounded negative; (8) >=5 dated sources;
  (9) ranked lessons; (10) CHECK via checker sub-agent, freshness, full
  suite; (11) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK;
  evidence table carries row ids + timestamps + LANDED sha `20ba0900` with
  freeze times and the 2 refuted stamps named X; subject legs point-valued
  only where labelled clocks allow (stamp validates); sweep table 11/11
  with every lag decomposed as tail+dwell+flush; first-try a bounded
  negative; ranked conclusion winner first; `git status` shows only this
  studies file added (pre-existing harness `opencode.json` edit never
  staged); full suite green.

## Question

Seat git24's fill22c row `t_261213054421a933a5` — the row that wrote
`studies/git24-wave263-landing-1212.md`, itself the audit of wave259b row
`t_261213045456e8f5b1`'s landing — is relayed in this row's fill11b brief
with SEEN+READY 2026-12-13T05:58:41Z and done 2026-12-13T06:28:40Z, 3rd of
11 in the sweep. What does its note chain prove, what did READY->LANDED
cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer: this time the relayed stamp is this row's. It validates
`filed <= stamp < done` on labelled clocks (filed 05:44:21Z, D; stamp
05:58:41Z, B; done 06:28:40Z, B), so READY->done is a point value: 1799 s
= 1617 s to the squash (06:25:38Z, M) + 182 s squash->flip. What is also
point-valued: filed->READY 860 s, filed->squash 2477 s, filed->done
2659 s. The subject's predecessor row failed this same check (its stamp was
its own predecessor's second, wave263 F1); the check, not the seat, is what
changed the verdict. The sweep drained in exact order again (commit order
== done order 11/11, one rider interleaved), but the 8 validated stamps
split into two refill-wave clusters — fill22c 1765-1803 s (n=5, median
1798 s) and fill20c 227-276 s (n=3, median 249 s) — so any single pooled
READY->done for this sweep (mean 1212.6 s) describes no seat in it.
First-try is a bounded negative (payload self-reports a first-add commit
plus a restate; no FIX stanza; builder object NIC in this clone).

## Evidence table — subject row `t_261213054421a933a5`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T05:44:21Z | D (decode `t_261213054421a933a5`) | Filing instant; filed->done age 2659 s | When git24 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; this brief relays no BURST-404/mirror/pulse second for git24 | NIC | The seat took the row between filing and the payload checker freeze, by construction | Any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); payload checker claims suite `5093 passed, 4 skipped, 312 xfailed` at its 05:52:38Z freeze (`studies/git24-wave263-landing-1212.md:443-456`, A/P) | M (form) + A/P (count) | A checker saw the work green at 05:52:38Z; the SEEN posting mechanism is code-verified; SEEN precedes the fused relayed second by 363 s on labelled clocks | The SEEN note's own second, tail, agent seconds or model (fused relay) |
| E4 | READY at / sha (hub note) | brief at 2026-12-13T05:58:41Z (fused SEEN+READY); no sha relayed on the git24 line of this brief (2 of 11 seats relay one: git11, git37); stamp validates `filed <= stamp < done` (+860 s / -1799 s, D). Gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | B (stamp) + D (validation) + M (form) | A READY existed at that second for this row, 1617 s before its squash; usable as a point, unlike the predecessor row's refuted stamp | The READY sha from the brief (none relayed); a separate SEEN second |
| E5 | READY stanza in payload | branch `burst/t_261213054421a933a5` correct; own sha quoted: first-add commit `7c39d08f92cb7f7759d2cf9d2a2bb6655181d0e4`, 1 file 453 insertions at first add, second commit restates it with measured outputs (`studies/git24-wave263-landing-1212.md:483-495`) | A (text M in blob) | The stanza names its own branch and carries a self-sha | That the quoted sha resolves or carries this file in *this* clone — it does not resolve here (E6) |
| E6 | Builder commit(s) | quoted sha `7c39d08f…` (P, E5); payload checker freeze 2026-12-13T05:52:38Z (P, `:443-445`), so filed->checker-freeze 497 s and the restated builder tip existed after the freeze; `git cat-file -e 7c39d08f…` -> exit 1 (unresolved); local and remote `burst/t_261213054421a933a5` refs both absent (M) | P + M (negative) | The pushed bytes existed by the checker freeze; the builder object is unfetchable in this clone at this fetch state | The builder commit instants; builder==landed blob equality (NIC here, F3) |
| E7 | Landed squash | `20ba0900d9e23ed053028ba7063801d9521ce1e3`, committer 2026-12-13T06:25:38Z, parent `0078ab7` (git11), 1 file +499, ancestor of HEAD, blob `969efdc6` == HEAD blob | M | Content main carries; push-floor instant; the unique landed sha naming this row | The push second; the hub LANDED note's quoted sha (NIC, must equal `20ba090` by E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T06:28:40Z | B (this brief) | Flip instant; squash->done 182 s; position 3 of 11 by done (3rd by squash too) | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E7; builder objects NIC, E6); payload self-reports 2 builder commits (first-add + restate, E5); no FIX stanza addressing this row in the payload; brief relays no FIX for git24 | M + A (bounded negative) | FIX-rounds none in evidence; the restate corrected the brief-CHECK count (35 measured -> 38 recounted on the final file, `studies/git24-wave263-landing-1212.md:486-487`) — a pre-READY evidence-shape fix, not a send-back | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E10 | Branch retention | local and remote `burst/t_261213054421a933a5` refs both absent (exit 1 on `rev-parse --verify -q`, M); HEAD is `9a5f6427` (feed commit 06:46:33Z, after the flips) | M | Builder bytes are NOT fetchable in this clone — same fetch state as the wave263 subject | When/if branches were pruned elsewhere; that any other clone sees the same ref state |
| E11 | Latency legs | filed->READY 860 s; READY->squash 1617 s; squash->done 182 s; READY->done 1799 s; filed->squash 2477 s; filed->done 2659 s (shares of filed->done 32.34% / 60.81% / 6.84%); READY->done split 89.88% to squash, 10.12% to flip | B + D + M | Every priced leg point-valued on labelled clocks; 860 + 1617 + 182 = 2659 closes exactly | The split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this row) | done 06:28:40Z -> probes 06:33:33Z (+293 s) and 06:36:02Z (+442 s), OPEN=0 each -> this row filed 06:38:41Z (D) = 601 s after done, 159 s after probe2 | B + D | The fill11b wave was filed 159 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3, E4, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload checker freeze | 05:44:21Z -> 05:52:38Z (payload text, P) | **497 s** | D (E1 + E6) |
| filed -> fused SEEN+READY stamp | 05:44:21Z -> 05:58:41Z (B) | **860 s** | D (E1 + E4) |
| READY -> landed squash | 05:58:41Z -> 06:25:38Z (M) | **1617 s** | D (E4 + E7) |
| squash -> LANDED note | 06:25:38Z -> 06:28:40Z (B) | **182 s = 3m02s** | D (E7 + E8) |
| READY -> LANDED | 05:58:41Z -> 06:28:40Z | **1799 s = 29m59s** | D (E4 + E8) |
| filed -> landed squash | 05:44:21Z -> 06:25:38Z | **2477 s = 41m17s** | D (E1 + E7) |
| filed -> LANDED (row age) | 05:44:21Z -> 06:28:40Z | **2659 s = 44m19s** | D (E1 + E8) |

The subject's READY point is sourced, not bounded: its relayed second
passes `filed <= stamp < done` (E4), so READY->done is quoted as a point
(1799 s), never relabelled from squash->done (182 s). Contrast the
predecessor row in wave263, whose relayed second failed this check
second-for-second against its own predecessor and whose READY->done could
only be bounded [314, 1581] s.

## Sweep table — 11 allocated seats replayed from `main`, joined to the 11 quoted flips

Committer times (M) replayed this run at HEAD `9a5f6427`; `done_at` (B) and
READY stamps (B/X) from this row's fill11b brief; filing (D) decoded from
each row id. Landed commit per seat = the first-parent ancestor of HEAD in
the sweep window whose subject names the row id. Pairs matched by row id
in the subject, never by time proximity. tail = last commit − this commit;
dwell = last commit -> first flip (135 s, shared); flush = this flip −
first flip. Stamp-valid denominator is 8 of 11: a stamp counts only where
`filed <= stamp < done` (✓); git37/git47 predate filing (✗, n/p) and git12
relays no stamp (n/r). Brief relays a READY sha for 2 of 11 seats (git11
`2206d64b744b`, git37 `2bdcc9adc5e1`).

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY stamp (B/X) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_2612130544245147e9` | `2b153fc` | 06:25:33 | 06:28:35 | **182** | 05:58:32 ✓ | 1803 | 47 + 135 + 0 |
| 2 | git11 | `t_2612130544023c1fcc` | `0078ab7` | 06:25:35 | 06:28:38 | **183** | 05:58:40 ✓ sha `2206d64b744b` | 1798 | 45 + 135 + 3 |
| 3 | git24 **(subject)** | `t_261213054421a933a5` | `20ba090` | 06:25:38 | 06:28:40 | **182** | 05:58:41 ✓ | 1799 | 42 + 135 + 5 |
| 4 | git28 | `t_261213054427fb6f98` | `5ed311c` | 06:25:40 | 06:28:43 | **183** | 05:58:59 ✓ | 1784 | 40 + 135 + 8 |
| 5 | git29 | `t_261213054429dc0e51` | `b807b49` | 06:25:42 | 06:28:45 | **183** | 05:59:20 ✓ | 1765 | 38 + 135 + 10 |
| 6 | git12 | `t_261213061633949c18` | `a8d3089` | 06:25:44 | 06:28:47 | **183** | n/r | n/p | 36 + 135 + 12 |
| 7 | git37 | `t_2612130614123636a5` | `f98937d` | 06:25:46 | 06:28:50 | **184** | 05:16:43 ✗ sha `2bdcc9adc5e1` | n/p | 34 + 135 + 15 |
| 8 | git44 | `t_261213061421cb2303` | `cab48c5` | 06:25:56 | 06:28:55 | **179** | 06:24:19 ✓ | 276 | 24 + 135 + 20 |
| 9 | git41 | `t_261213061418e9b8ba` | `4bc3d9f` | 06:26:07 | 06:28:58 | **171** | 06:24:49 ✓ | 249 | 13 + 135 + 23 |
| 10 | git47 | `t_26121306142698df5d` | `34cc1fc` | 06:26:16 | 06:29:00 | **164** | 05:16:19 ✗ | n/p | 4 + 135 + 25 |
| 11 | git34 | `t_261213061408ef4e01` | `53716bf` | 06:26:20 | 06:29:03 | **163** | 06:25:16 ✓ | 227 | 0 + 135 + 28 |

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

**F1 — The subject's stamp validates; its predecessor row's did not.** The
same validation (`filed <= stamp < done`, D + B) that refuted the wave263
subject (stamp = its predecessor's second, -2412 s) passes here (+860 s).
Verdicts on relayed stamps are per-row measurements, never a seat's track
record: git24 flipped from refuted to valid between consecutive rows, and
git37/git47 flipped the other way in this same sweep (F2).

**F2 — Two of 11 stamps name the seat's previous row; one is missing.**
Validation refutes git37 (05:16:43Z, -3449 s vs filing) and git47
(05:16:19Z, -3487 s), each second-for-second its predecessor row's stamp
in an in-clone predecessor table (sweep table note), and git37's relayed
sha is its predecessor's too. git12 (SL-PLAN round 42) relays no stamp.
The allocation join is still keyed by seat at the previous snapshot for
those seats, not by row id at this sweep. The valid denominator is 8/11,
not 11/11, and the 2 refuted + 1 missing are named, never dropped.

**F3 — PASS-EQUIV is only half-provable in this clone.** Squash `20ba090`
is in `--all` exactly once for this row, ancestor of HEAD, 1 file +499,
parent `0078ab7` (git11). Blob `969efdc64eddd720de27fb3c0a236b6b6648022c`
for `studies/git24-wave263-landing-1212.md` is identical at squash and
HEAD (M this run): the landed bytes are what main carries. But the builder
object `7c39d08f` quoted by the payload stanza (E5) is unresolved here
(E6), so builder==landed equality is NIC in this clone. Grade "landed==HEAD
proven; builder leg NIC", never full PASS-EQUIV.

**F4 — Order is exact again; lags are position arithmetic.** Commit order
== done order 11/11. Lags run 163-184 s because the whole sweep is one
135 s dwell plus small tail/flush terms: head lags are tail-assisted
(47-34 s), late ones flush-assisted (20-28 s), the minimum (git34, 163 s)
is exactly dwell + flush with zero tail. Ranking these lags ranks
position, not seats — the range is 21 s against a 135 s shared constant.

**F5 — Valid stamps are bimodal by refill wave; pooling is refuted.** The
8 validated READY->done values cluster as fill22c 1765-1803 s (n=5, median
1798 s, range 38 s) and fill20c 227-276 s (n=3, median 249 s, range 49 s),
separated by ~1520 s. The pooled mean (1212.6 s) falls in the empty gap
between clusters and describes no seat; the pooled median (1774.5 s)
silently picks the fill22c cluster. Within each wave, order is exact
(0 inversions in 28 valid pairs overall) and spans compress: fill22c READY
span 48 s -> done span 10 s (-38 s), fill20c valid 57 s -> 8 s (-49 s).
Quote READY->LANDED per refill wave; a sweep that merges two waves has two
latencies, not one.

**F6 — First-try is a bounded negative.** In `--all` exactly 1 commit
names the row (the squash): the two builder commits the payload
self-reports (first-add + CHECK restate, E5) are NIC in-clone, and no FIX
stanza addresses this row. The restate corrected the brief-CHECK count the
checker measured (35 -> 38 on the final file, E9) — evidence-shape, not a
send-back; the gate holds only on FIX-after-READY
(`superleader/land_gate.py:110` `decide()`). Grade: "FIX rounds: none in
evidence; pre-READY interior NIC" (E2/E9) — never bare "first-try" for the
hub chain.

**F7 — Relay completeness improved on stamps, not on shas.** This brief
relays 10 stamps of 11 (git12 none), of which 8 validate and 2 are proven
predecessor stamps; it relays 2 shas of 11 (git11 possibly-fresh but
unresolvable here, git37 proven predecessor). Against wave263's brief
(6 validated stamps of 22, 5 shas of 22 with 2 proven predecessor), the
stamp validation rate rose to 8/11 while sha relay fell to 2/11 with 1/2
proven stale. The lander demonstrably holds every sha (E7 uniqueness per
row) and every second (the sweep table pairs all 11), so full per-row
relay keyed by row id remains a brief-format change.

**F8 — Zero confirmed twice, refilled in 159 s.** Probes 06:33:33Z (+293 s
after subject done) and 06:36:02Z (+442 s) both read OPEN=0 for the
identical zero-set; this fill11b row was filed 06:38:41Z, 159 s after
probe2. Scoped landed >=1318 (cycle267, B) against >=1289 (cycle266, B/P in
wave266 payloads). Same recovery unit as wave251/wave256/wave259b/wave263:
sweep, two probes, one ordered refill batch — except this batch merges two
refill waves (fill22c + fill20c + one SL-PLAN row), which is what makes
F5's bimodality.

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a
misreading of this sweep's numbers), replayability (a second reader
derives the same numbers from labelled clocks), cost (5 = a habit the
fleet already has), and no invented data (NIC named where clocks miss).

1. **Validate every relayed READY stamp against the row's filing decode
   (`filed <= stamp < done`) before quoting any READY->LANDED; refuted
   stamps are named n/p, never pooled — and never pool valid stamps across
   refill waves merged in one sweep.** This brief: 2 of 11 stamps predate
   filing by 3449-3487 s and are predecessor rows' seconds (F2); the 8
   valid ones split 1765-1803 s (fill22c) vs 227-276 s (fill20c), so the
   pooled mean 1212.6 s describes no seat and the pooled median silently
   picks one wave. The subject's own stamp passes this check (+860 s, E4)
   where its predecessor row's failed it — one subtraction per seat is the
   difference between a latency and a fiction, and the per-wave split is
   the difference between a cluster and a gap.
2. **Key the fill-brief allocation join by row id, not by seat.** git37's
   stamp+sha and git47's stamp are each seat's predecessor row's
   (sweep table note; `studies/git37-wave266-landing-1212.md:116-117`,
   `studies/git47-wave266-landing-1212.md:1`). Relay stamp and sha from the
   row being allocated, at the sweep snapshot, or relay "none" — git12's
   honest "none" here beats a predecessor's second, which passes casual
   reading.
3. **Quote both clocks, both denominators and the rider before any sweep
   lag ranking: squash clock 06:25:33Z-06:26:20Z (47 s) vs flip clock
   06:28:35Z-06:29:03Z (28 s), dwell 135 s; per-wave READY spans compress
   48 s -> 10 s (fill22c) and 57 s -> 8 s (fill20c valid), 0 inversions in
   28 valid pairs, commit order == done order 11/11; one `SL-F` rider
   interleaved in the window.** The subject's 182 s lag is 42 tail + 135
   dwell + 5 flush position arithmetic (F4), and its 1799 s READY->done is
   a fill22c-cluster value (F5).
4. **Build the post-land stanza-carry scan — and make it state clone fetch
   state first.** File it as a build row in the same act as this ranking
   (the standing git24 lesson, named again here: a grep over `tools/`,
   `superleader/`, `tests/`, `burst/` for `resolve-and-carry` and for
   `stanza` finds nothing proving one exists, M in wave263). Accept only a
   quoted sha that resolves in-clone and carries that row's file, or the
   unique landed squash naming the row id (subject passes via `20ba090`
   carrying the wave263 file, M); fail deferrals-without-lander-stamp and
   HEAD-at-freeze quotes; record whether remote refs were fetched, because
   this clone resolves the subject's quoted builder sha `7c39d08f` to
   nothing (E6).
5. **Keep first-try in bounded form ("FIX rounds: none in evidence" +
   interior NIC) and report legs in seconds, never shares borrowed from
   a previous cut.** Filed->READY 860 s + READY->squash 1617 s +
   squash->done 182 s = 2659 s for the subject; the pre-READY share flipped
   between this seat's last cuts (51.4% -> 35.0% -> 32.34% here), so
   seconds, not shares, are the signal.

**Winner: rule 1 first — validate the stamp against filing decode and
quote READY->LANDED per refill wave, before any latency is quoted**,
because at 2/11 refuted plus a bimodal valid set, this sweep's READY
column is predominantly predecessor arithmetic and cross-wave pooling,
and every downstream number (pooled means, per-seat rankings, cohort
comparisons) inherits the defect silently until the subtraction is run.
Rule 2 is the fix at the source; rule 1 is the seat-side guard that works
on today's brief.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill11b brief (row `t_261213063841a17e73`): 11-seat cycle267 allocation; subject done 06:28:40Z, SEEN+READY 05:58:41Z, no sha; 2 relayed READY shas; probes 06:33:33Z + 06:36:02Z OPEN=0; scoped landed >=1318 (cycle267) | 2026-12-13 | tool (60d) | E1-E4, E8, E12, sweep table, F1, F2, F5, F7, F8 |
| S2 | Git replay this run at HEAD `9a5f6427`: squash `20ba090` (06:25:38Z, parent `0078ab7`), 1 file +499, blob `969efdc6` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, builder `7c39d08f` unresolved (`cat-file -e` exit 1), both burst refs absent; both relayed shas unresolvable (exit 128); all 11 sweep squashes paired by row id, commit order == done order 11/11, one `SL-F` rider in-window | 2026-12-13 | tool (60d) | E6, E7, E9, E10, F2-F4, F7, sweep table |
| S3 | Subject payload (landed blob) `studies/git24-wave263-landing-1212.md`: checker freeze 05:52:38Z and suite claim `5093 passed` (`:443-456`), self-quoting READY stanza (`:483-495`) | 2026-12-13 | tool (60d) | E3, E5, E6, E9, F3, F6 |
| S4 | Predecessor stamp tables: `studies/git37-wave266-landing-1212.md:1,33,116-117` (git37 fill10b stamp 05:16:43Z, sha `2bdcc9adc5e1`) and `studies/git47-wave266-landing-1212.md:1,23` (git47 fill25 stamp 05:16:19Z) | 2026-12-13 | tool (60d) | E4, F1, F2, sweep table note, ranked rule 2 |
| S5 | Same-seat predecessor chain `studies/git24-wave256-landing-1212.md` (2026-12-13) and `studies/git24-wave251-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (60d) | Method, F3-F6 |
| S6 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Sweep window, F4, F8 |
| S7 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E11, F5, ranked rule 1 |
| S8 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E9, F6 |
| S9 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E7, F3 |
| S10 | `studies/builder-landing-lessons-1210.md` (Date: 2026-12-10, seat git21): lander rounds and restatement shape | 2026-12-10 | method (2y) | F6 |
| S11 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E7, E8 |
| S12 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration; plus code re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-12 | method (2y) / tool (60d) | E3, E4, E12, F6, F8, tiers, CHECK |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold
at the 2026-12-13 reference (oldest 2026-12-10). Proven math (any age, not
counted): every duration, span, lag, tail/dwell/flush sum, median, mean,
inversion count, share and stamp-validation subtraction above (stdlib
`datetime`, recomputed this run).

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC:
  filed->READY (860 s) cannot be split, and first-try is a bounded negative
  resting on `--all` uniqueness plus the payload's self-report (E9).
- Commit->done (182 s) and READY->squash (1617 s) have different owners
  (lander drain vs READY-to-push wait); pooling them relabels one as the
  other. The squash clock (06:25:33Z-06:26:20Z) and flip clock
  (06:28:35Z-06:29:03Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (F3): this clone resolves neither the
  subject's quoted builder sha nor either relayed sha; another clone at
  another fetch state may resolve them. Absence of refs proves only this
  clone's ref state at this freeze.
- Per-wave clusters (F5) rest on n=5 and n=3 valid stamps; the fill20c
  cluster excludes git37/git47 (refuted) and would shift if their true
  READY seconds were ever relayed. Never quote the pooled 1212.6 s mean.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Stamp validation assumes the row-id filing decode (house method, D):
  if a row id were minted before its hub filing, a stamp could validate
  spuriously — but the 2 refutations are corroborated independently by
  exact predecessor-stamp matches in landed tables (S4), which the decode
  does not explain away.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the
  other 10 payloads) is measured only where stated; the 10 sibling
  payloads were not re-scanned stanza-by-stanza this run.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave267-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave267-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054421a933a5 --oneline` (subject
  line: squash only); `git rev-parse 20ba090:studies/git24-wave263-landing-1212.md`
  == HEAD blob; `git cat-file -e 20ba090:studies/git24-wave263-landing-1212.md`
  (exit 0); `git cat-file -e 7c39d08f92cb7f7759d2cf9d2a2bb6655181d0e4` (exit 1,
  builder NIC here)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u`
2026-12-13T06:50:53Z), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave267-landing-1212.md
35

$ python3 tools/study_freshness_check.py studies/git24-wave267-landing-1212.md
studies/git24-wave267-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 92.57s (0:01:32)
(exit 0)

$ git log --all --grep=t_261213054421a933a5 --oneline
20ba090 SL-GOAL study git24-wave263-landing-1212 [fill22c] (burst agent git24, row t_261213054421a933a5)
(1 line: the squash only, E9)

$ git rev-parse 20ba090:studies/git24-wave263-landing-1212.md HEAD:studies/git24-wave263-landing-1212.md
969efdc64eddd720de27fb3c0a236b6b6648022c
969efdc64eddd720de27fb3c0a236b6b6648022c

$ git cat-file -e 20ba0900d9e23ed053028ba7063801d9521ce1e3:studies/git24-wave263-landing-1212.md ; echo exit=$?
exit=0
$ git cat-file -e 7c39d08f92cb7f7759d2cf9d2a2bb6655181d0e4 ; echo exit=$?
exit=1
```

Independent recompute by the checker (stdlib `datetime`): filed->READY
860 s, READY->squash 1617 s, squash->done 182 s, READY->done 1799 s,
filed->done 2659 s — all as stated in E11 and the stage table.
Predecessor-stamp spot greps confirmed (`studies/git37-wave266-landing-1212.md:33`
git37 stamp 05:16:43Z, `studies/git47-wave266-landing-1212.md:1` git47
stamp 05:16:19Z).

$ git status --porcelain
 M opencode.json   (pre-existing harness edit, never staged; studies
 file clean at the first-add commit 9972182d)
```

## READY

READY: branch `burst/t_261213063841a17e73`; sha
`9972182d3d9c49dc4ad7aa969cf3fd56ecec9233` — the commit that first added
this file alone (one file, 470 insertions). CHECK output: brief CHECK
**37** >= 5 required (recounted on the final file this run after the
checker measurement of 35 on the first-add file);
freshness exit 0 `dated=23 oldest=2026-12-10 reference=2026-12-13`; full
suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second commit
restates that sha with the measured outputs (Done-when 3). Subject landed
sha `20ba0900d9e23ed053028ba7063801d9521ce1e3` (git-measured, ancestor of
HEAD, landed blob == HEAD blob; builder leg NIC in this clone, E6; brief
READY stamp validated, E4/F1). The pre-existing harness `opencode.json`
modification was not staged.

## FILES

studies/git24-wave267-landing-1212.md (new — this row's only changed file)
