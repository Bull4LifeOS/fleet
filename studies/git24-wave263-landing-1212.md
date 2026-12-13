# git24 wave263 landing 1212: subject row t_261213045456e8f5b1 — brief SEEN+READY 04:14:44Z refuted (2412 s before filing 04:54:56Z; it is the predecessor row's stamp), true READY bounded after 05:11:12Z, squash `16f4ea0` 05:32:19Z, done 05:37:33Z — squash->done 314 s, filed->done 2557 s, last (22nd) by squash and by done, commit order == done order 22/22, brief stamps valid on only 6 of 22 seats (16 refuted, naive READY->done 4854-6121 s), valid subset 0/15 inversions

Study date: 2026-12-13
Seat: git24 · Audited row: t_261213045456e8f5b1 (SL-GOAL fill10b study row; its
payload is `studies/git24-wave259b-landing-1212.md`) · This (fill22c) row:
t_261213054421a933a5
Slug: `git24-wave263-landing-1212.md` · File:
`studies/git24-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git24-wave259b-landing-1212.md`
(squash `16f4ea0831290973dd173f493d1576ea0a24843d`, 1 file +433 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git24-wave263-landing-1212.md` -> ABSENT before this row's
first write (measured this run); no `*wave263*` file exists in `studies/`;
`git log --all --oneline -- studies/git24-wave263-landing-1212.md` -> no
lines. No row landed this slug first, so nothing is stood down and this file
is written.

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T04:54:56Z (D, row-id decode
  `t_261213045456e8f5b1`: digits `261213045456`).
- Subject payload checker freeze at its builder HEAD: 2026-12-13T05:06:51Z,
  recheck 2026-12-13T05:11:12Z (P, quoted in its payload
  `studies/git24-wave259b-landing-1212.md:380-382`); the builder commit
  instants themselves are NIC in this clone (E6).
- Brief SEEN+READY stamp for the subject: 2026-12-13T04:14:44Z (B, this
  row's fill22c brief allocation) — **refuted**: it precedes filing by
  2412 s and is, second for second, the predecessor row's stamp (E4, F1).
- Landed squash `16f4ea0`: committer 2026-12-13T00:32:19-05:00 =
  2026-12-13T05:32:19Z (M), parent `10c1512` (git33).
- Sweep-22 squash window: 2026-12-13T05:26:03Z-05:32:19Z (M, 22 allocated
  squashes, see sweep table; two `SL-PLAN` riders interleaved in the same
  first-parent window); hub flip window 2026-12-13T05:34:45Z-05:37:33Z
  (B, 22 quoted `done_at` seconds); subject hub done 2026-12-13T05:37:33Z
  (B, last of the 22).
- Leader zero-open probes: 2026-12-13T05:38:20Z and 05:41:04Z, OPEN=0 each,
  identical zero-set (B, this row's brief); scoped landed >=1264 (cycle263, B).
- This study row filed: 2026-12-13T05:44:21Z (D, decode
  `t_261213054421a933a5`).
- This worktree: branch `burst/t_261213054421a933a5` at HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (M); wall-clock freeze
  2026-12-13T05:51:04Z (`date -u`, read this run before the first write). The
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
`studies/git24-wave259b-landing-1212.md:54-57`.

- **ASKS:** audit seat git24's just-landed row `t_261213045456e8f5b1`
  (fill10b, done 2026-12-13T05:37:33Z in the sweep-22 that zeroed 22 seats;
  probes 05:38:20Z + 05:41:04Z OPEN=0): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in
  the sweep, >=5 dated sources, ranked fleet lesson (first = do first). Cite
  row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave251 -> wave256 ->
  wave259b -> this file) rather than rebuilding, reusing its tier discipline,
  fused-stamp caveat and tail+dwell+flush decomposition. New here: (a) the
  brief's SEEN+READY stamp for this row fails the filing check outright —
  stamp, sha and cohort analysis must validate `filed <= stamp < done`
  first, and the refuted stamps turn out to be each seat's predecessor row's,
  proven against in-clone predecessor tables; (b) the timed denominator is
  therefore 6 of 22, not 22; (c) two `SL-PLAN` rider commits sit inside the
  sweep's first-parent window.
- **DATA:** (a) brief clocks (B/X): filing decode, SEEN+READY 04:14:44Z
  (refuted), done 05:37:33Z, 22 allocations (6 stamps validate, 16 predate
  filing, 5 READY shas relayed of which 2 are proven predecessor shas),
  probes, scoped landed >=1264 cycle263; (b) measured in this clone (M):
  squash `16f4ea0` 05:32:19Z, 1 file +433, blob `39702130` == HEAD blob,
  ancestor of HEAD, exactly 1 commit in `--all` names the row (the squash),
  builder `912f4f02` unresolved (`cat-file -e` exit 1), no local or remote
  burst ref for the row; all 22 sweep squashes paired by row id in
  first-parent order; (c) stdlib `datetime` arithmetic recomputed this run
  (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash (ancestor,
  parent, diff, blob at squash vs HEAD, builder resolution negative, ref
  state); (3) evidence table tiered per leg, interior claim/mirror/pulse
  censored NIC; (4) stamp-validation pass over all 22 allocations against
  filing decode, matched to predecessor tables where refuted; (5) sweep
  table for all 22 (commit order, lag decomposition tail+dwell+flush,
  READY legs on the 6 validated); (6) subject latency bounded, never
  point-valued on a refuted stamp; (7) first-try bounded negative; (8) >=5
  dated sources; (9) ranked lessons; (10) CHECK via checker sub-agent,
  freshness, full suite; (11) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK;
  evidence table carries row ids + timestamps + LANDED sha `16f4ea08` with
  freeze times and the refuted stamp named X; subject legs point-valued
  only where labelled clocks allow, READY legs bounded; sweep table 22/22
  with every lag decomposed as tail+dwell+flush; first-try a bounded
  negative; ranked conclusion winner first; `git status` shows only this
  studies file added (pre-existing harness `opencode.json` edit never
  staged); full suite green.

## Question

Seat git24's fill10b row `t_261213045456e8f5b1` — the row that wrote
`studies/git24-wave259b-landing-1212.md`, itself the audit of wave256 row
`t_261213035708740a4f`'s landing — is relayed in this row's fill22c brief
with SEEN+READY 2026-12-13T04:14:44Z and done 2026-12-13T05:37:33Z, last of
22 in the sweep. What does its note chain prove, what did READY->LANDED
cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer: the relayed stamp cannot be this row's. It precedes the row's
filing (04:54:56Z, D) by 2412 s and equals, second for second, the
predecessor row's stamp (`studies/git24-wave259b-landing-1212.md:1,185`).
The subject's true READY second is NIC in this clone, bounded below by its
payload checker recheck (05:11:12Z, P) and above by its squash (05:32:19Z,
M): READY->done lies in [314 s, 1581 s], never the naive 4969 s. What is
point-valued: filed->squash 2243 s, squash->done 314 s, filed->done
2557 s. The sweep drained in exact order again (commit order == done order
22/22, two `SL-PLAN` riders interleaved), and on the 6 seats whose stamps
validate, READY order == done order with 0/15 inversions and READY->done
clustered 1410-1454 s — but 16 of 22 brief stamps predate filing, so any
pooled READY->LANDED number from this brief is refuted arithmetic.
First-try is a bounded negative (payload self-reports a first-add commit
plus a checking restate; no FIX stanza; builder object NIC in this clone).

## Evidence table — subject row `t_261213045456e8f5b1`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T04:54:56Z | D (decode `t_261213045456e8f5b1`) | Filing instant; filed->done age 2557 s | When git24 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; this brief relays no BURST-404/mirror/pulse second for git24 (contrast the fill7e seats git16/git17/git29/git42, relayed BURST404 04:10Z -> mirror) | NIC | The seat took the row between filing and the payload checker freeze, by construction | Any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); payload checker claims suite `5093 passed, 4 skipped, 312 xfailed` at its 05:06:51Z freeze (`studies/git24-wave259b-landing-1212.md:394-395`, A) | M (form) + A (count) | A checker saw the work green at 05:06:51Z (P recheck 05:11:12Z); the SEEN posting mechanism is code-verified | A separate SEEN second; the pytest tail, agent seconds or model of the original note |
| E4 | READY at / sha (hub note) | brief at 2026-12-13T04:14:44Z is **refuted** (2412 s before E1 filing; equals predecessor row `t_261213035708740a4f`'s stamp, `studies/git24-wave259b-landing-1212.md:1,185`); no sha relayed for git24 in this brief (5 of 22 seats relay one, F7). True READY second bounded (2026-12-13T05:11:12Z, 2026-12-13T05:32:19Z] (P lower + M upper); gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | X (relayed stamp) + P/M (bound) + M (form) | A READY existed before the squash naming this branch; the relayed second names a different row | The subject's own READY second or sha (NIC in-clone) |
| E5 | READY stanza in payload | branch `burst/t_261213045456e8f5b1` correct; own sha quoted: first-add commit `912f4f02cf23a6b02de3429940a1f7448422bfd8`, 1 file 428 insertions at first add, second commit restates it with measured outputs (`studies/git24-wave259b-landing-1212.md:418-429`) | A (text M in blob) | The stanza names its own branch and carries a self-sha | That the quoted sha resolves or carries this file in *this* clone — it does not resolve here (E6) |
| E6 | Builder commit(s) | quoted sha `912f4f02…` (P, E5); payload checker freeze 2026-12-13T05:06:51Z and recheck 05:11:12Z (P, `:380-382`), so filed->checker-freeze 715 s and the restated builder tip existed after the recheck; `git cat-file -e 912f4f02…` -> exit 1 (unresolved); local `refs/heads/burst/t_261213045456e8f5b1` absent, remote ref absent (M) | P + M (negative) | The pushed bytes existed by the checker freezes; the builder object is unfetchable in this clone at this fetch state | The builder commit instants; builder==landed blob equality (NIC here, F3) |
| E7 | Landed squash | `16f4ea0831290973dd173f493d1576ea0a24843d`, committer 2026-12-13T05:32:19Z, parent `10c1512` (git33), 1 file +433, ancestor of HEAD, blob `39702130` == HEAD blob | M | Content main carries; push-floor instant; the unique landed sha naming this row | The push second; the hub LANDED note's quoted sha (NIC, must equal `16f4ea0` by E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T05:37:33Z | B (this brief) | Flip instant; squash->done 314 s; position 22 of 22 by done | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E7; builder objects NIC, E6); payload self-reports 2 builder commits (first-add + restate, E5); no FIX stanza addressing this row in the payload; brief relays no FIX for git24 | M + A (bounded negative) | FIX-rounds none in evidence; the restate corrected one exit-code literal the checker caught in the first draft (`studies/git24-wave259b-landing-1212.md:380-384`) — a pre-READY evidence-shape fix, not a send-back | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E10 | Branch retention | local and remote `burst/t_261213045456e8f5b1` refs both absent (exit 128, M); HEAD is `068963b1` (feed commit 05:46:54Z, after the flips) | M | Builder bytes are NOT fetchable in this clone — same fetch state as the wave259b subject | When/if branches were pruned elsewhere; that any other clone sees the same ref state |
| E11 | Latency legs | filed->squash 2243 s; squash->done 314 s; filed->done 2557 s (shares 87.72% / 12.28%); READY->squash in [0, 1267] s and READY->done in [314, 1581] s on the E4 bound; naive relayed legs filed->READY -2412 s, READY->done 4969 s are refuted arithmetic, kept only as the audit trail | B + D + M (+X) | Every priced leg point-valued or bounded on labelled clocks; 2243 + 314 = 2557 closes exactly | The subject's READY second; the split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this row) | done 05:37:33Z -> probes 05:38:20Z (+47 s) and 05:41:04Z (+211 s), OPEN=0 each -> this row filed 05:44:21Z (D) = 408 s after done, 197 s after probe2 | B + D | The fill22c wave was filed 197 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3/E6, E4 bound, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload checker freeze | 04:54:56Z -> 05:06:51Z (payload text, P) | **715 s** | D (E1 + E6) |
| checker freeze -> checker recheck | 05:06:51Z -> 05:11:12Z (payload text, P) | **261 s** | D (E6) |
| filed -> fused SEEN+READY stamp (relayed) | 04:54:56Z -> 04:14:44Z | **-2412 s (refuted)** | D (E1 + E4, X) |
| READY -> landed squash (bounded) | (05:11:12Z, 05:32:19Z] -> 05:32:19Z | **in [0, 1267] s** | D (E4 bound + E7) |
| squash -> LANDED note | 05:32:19Z -> 05:37:33Z | **314 s = 5m14s** | D (E7 + E8) |
| READY -> LANDED (bounded) | (05:11:12Z, 05:32:19Z] -> 05:37:33Z | **in [314, 1581] s** | D (E4 bound + E8) |
| filed -> landed squash | 04:54:56Z -> 05:32:19Z | **2243 s = 37m23s** | D (E1 + E7) |
| filed -> LANDED (row age) | 04:54:56Z -> 05:37:33Z | **2557 s = 42m37s** | D (E1 + E8) |

The READY point cannot be sourced from this brief: its relayed second
fails `filed <= stamp < done` and is the predecessor row's stamp (F1). The
bound's lower edge is the payload's checker recheck (P): the payload's
second builder commit restates the measured checker outputs
(`studies/git24-wave259b-landing-1212.md:424-425`), and the supervisor
posts SEEN then READY on the pushed branch (`burst/supervisor.py:537-538`),
so the hub READY cannot precede the recheck text it restates. Never
relabel squash->done (314 s) as READY->LANDED, and never quote the naive
4969 s.

## Sweep table — 22 allocated seats replayed from `main`, joined to the 22 quoted flips

Committer times (M) replayed this run at HEAD `068963b1`; `done_at` (B) and
READY stamps (B/X) from this row's fill22c brief; filing (D) decoded from
each row id. Landed commit per seat = the first-parent ancestor of HEAD in
the sweep window whose subject names the row id. Pairs matched by row id
in the subject, never by time proximity. tail = last commit − this commit;
dwell = last commit -> first flip (146 s, shared); flush = this flip −
first flip. Stamp-valid denominator is 6 of 22: a stamp counts only where
`filed <= stamp < done` (✓); the other 16 predate filing (✗, n/p). Brief
relays a READY sha for 5 of 22 seats (git11, git12, git16, git20, git23).

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY stamp (B/X) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git11 | `t_261213044712759cb2` | `b25942e` | 05:26:03 | 05:34:45 | **522** | 05:10:31 ✓ | 1454 | 376 + 146 + 0 |
| 2 | git29 | `t_2612130410229683fc` | `5a0a422` | 05:26:14 | 05:34:56 | **522** | 05:10:47 ✓ | 1449 | 365 + 146 + 11 |
| 3 | git16 | `t_261213041018441ccf` | `1adf4f9` | 05:26:21 | 05:35:02 | **521** | 05:10:58 ✓ | 1444 | 358 + 146 + 17 |
| 4 | git15 | `t_261213044720171f78` | `c255ac3` | 05:26:26 | 05:35:09 | **523** | 03:59:46 ✗ | n/p | 353 + 146 + 24 |
| 5 | git12 | `t_26121304471483fad5` | `82e44d6` | 05:26:38 | 05:35:14 | **516** | 03:56:04 ✗ | n/p | 341 + 146 + 29 |
| 6 | git20 | `t_261213044725155f66` | `6176dfe` | 05:26:45 | 05:35:19 | **514** | 03:56:19 ✗ | n/p | 334 + 146 + 34 |
| 7 | git23 | `t_26121304545490f3ed` | `34b338c` | 05:26:48 | 05:35:24 | **516** | 05:11:51 ✓ | 1413 | 331 + 146 + 39 |
| 8 | git17 | `t_261213041020ae708b` | `73d5dae` | 05:26:54 | 05:35:32 | **518** | 05:11:56 ✓ | 1416 | 325 + 146 + 47 |
| 9 | git22 | `t_26121304472832f0a0` | `9034843` | 05:27:03 | 05:35:38 | **515** | 04:10:49 ✗ | n/p | 316 + 146 + 53 |
| 10 | git32 | `t_26121304473328c672` | `7cad736` | 05:27:05 | 05:35:44 | **519** | 03:55:51 ✗ | n/p | 314 + 146 + 59 |
| 11 | git35 | `t_261213044737377d65` | `ba6181b` | 05:27:18 | 05:36:14 | **536** | 03:57:05 ✗ | n/p | 301 + 146 + 89 |
| 12 | git42 | `t_261213041023703e1b` | `2ebede2` | 05:27:23 | 05:36:19 | **536** | 05:12:49 ✓ | 1410 | 296 + 146 + 94 |
| 13 | git14 | `t_2612130447179f6f88` | `aaf15d8` | 05:27:28 | 05:36:24 | **536** | 04:01:54 ✗ | n/p | 291 + 146 + 99 |
| 14 | git13 | `t_2612130447168204c7` | `bbc1443` | 05:28:54 | 05:36:36 | **462** | 04:01:01 ✗ | n/p | 205 + 146 + 111 |
| 15 | git26 | `t_2612130454595bf942` | `d504b47` | 05:29:30 | 05:36:43 | **433** | 04:15:49 ✗ | n/p | 169 + 146 + 118 |
| 16 | git28 | `t_261213045501ebcfd6` | `da576c3` | 05:29:54 | 05:36:52 | **418** | 04:12:50 ✗ | n/p | 145 + 146 + 127 |
| 17 | git25 | `t_261213045457c532d1` | `56bdbbc` | 05:30:15 | 05:37:00 | **405** | 04:13:28 ✗ | n/p | 124 + 146 + 135 |
| 18 | git19 | `t_2612130447248789dc` | `50e6bff` | 05:31:01 | 05:37:11 | **370** | 03:55:34 ✗ | n/p | 78 + 146 + 146 |
| 19 | git27 | `t_261213044730684f3d` | `d933058` | 05:31:25 | 05:37:17 | **352** | 03:55:16 ✗ | n/p | 54 + 146 + 152 |
| 20 | git30 | `t_261213045502efdf77` | `c1b461f` | 05:31:41 | 05:37:22 | **341** | 04:12:25 ✗ | n/p | 38 + 146 + 157 |
| 21 | git33 | `t_261213044735117407` | `10c1512` | 05:32:06 | 05:37:29 | **323** | 03:56:32 ✗ | n/p | 13 + 146 + 164 |
| 22 | git24 **(subject)** | `t_261213045456e8f5b1` | `16f4ea0` | 05:32:19 | 05:37:33 | **314** | 04:14:44 ✗ | n/p | 0 + 146 + 168 |

Derived sweep numbers (all stdlib, recomputed this run): commit span
**376 s** (05:26:03Z-05:32:19Z), done span **168 s** (05:34:45Z-05:37:33Z),
dwell **146 s**; lags n = 22, min 314 s, max 536 s, mean 464.2 s, median
515.5 s; commit order == done order **22/22**, seat for seat. Validated
(n = 6: git11, git29, git16, git23, git17, git42): READY span **138 s**
(05:10:31Z git11 -> 05:12:49Z git42), validated done span **94 s**
(05:34:45Z-05:36:19Z), span difference **-44 s**; READY->done min 1410 s,
max 1454 s, median 1430 s, mean 1431.0 s; READY order == done order with
**0 inversions in 15 pairs**. Refuted (n = 16): briefed READY->done would
read 4854-6121 s — pure predecessor-stamp arithmetic, never a landing leg.
Lags by commit order: 522, 522, 521, 523, 516, 514, 516, 518, 515, 519,
536, 536, 536, then 462, 433, 418, 405, 370, 352, 341, 323, 314 — a
514-536 s head cluster for positions 1-13, then a fall to 314 s as tail
shrinks. Every lag decomposes exactly as tail+dwell+flush (recomputed
this run for all 22). Riders: two non-allocated `SL-PLAN` commits sit in
the same first-parent window (`1913b88` git2 05:27:14Z, `31797ca` git9
05:28:13Z, M this run) — the 05:26Z-05:32Z window is not sweep-exclusive,
and positions here count allocated seats only. The subject sits last by
squash and last by done; its 314 s lag is exactly dwell 146 s + flush
168 s with zero tail.

Refuted-stamp provenance (measured this run): the fill10b refuted stamps
(git24 04:14:44Z, git25 04:13:28Z, git26 04:15:49Z, git28 04:12:50Z, git30
04:12:25Z) are second-for-second the predecessor rows' stamps in the
wave259b tranche table (`studies/git24-wave259b-landing-1212.md:178-187`);
the eleven fill25 refuted stamps (03:55:16Z-04:10:49Z) are the predecessor
fill23/fill22b rows' stamps in the wave259 table
(`studies/git11-wave259-landing-1212.md:147-166`, e.g. git12 03:56:04Z at
`:151`, git20 03:56:19Z at `:152`, git22 04:10:49Z at `:166`). Two relayed
READY shas are likewise predecessor rows': git12 `1fc2c0d5987f`
(`studies/git12-wave259-landing-1212.md:62`, its fill23 row's sha) and
git20 `bebf41659158` (`studies/git20-wave259-landing-1212.md:123`). The six
validated stamps (05:10:31Z-05:12:49Z) postdate their filings on labelled
clocks; their relayed shas (git11, git16, git23) were not found in any
predecessor payload this run and are graded B, not proven fresh.

## Findings

**F1 — 16 of 22 brief stamps name the seat's previous row, not this row.**
Validation `filed <= stamp < done` (D decode + B clocks) refutes 16:
git12, git13, git14, git15, git19, git20, git22, git27, git32, git33, git35
(fill25, stamps 03:55:16Z-04:10:49Z against filings 04:47:12Z-04:47:37Z),
git24, git25, git26, git28, git30 (fill10b, stamps 04:12:25Z-04:15:49Z
against filings 04:54:56Z-04:55:02Z). Every refuted stamp matches that
seat's predecessor stamp in an in-clone predecessor table (sweep table
note), and two relayed shas do too. The allocation join is keyed by seat
at the previous sweep's snapshot for those seats, not by row id at this
sweep. Any READY->LANDED pooled from this brief without the validation
pass is refuted arithmetic (naive range 4854-6121 s, F2).

**F2 — The subject's READY->LANDED is a bound, not a point.** True READY
lies in (05:11:12Z, 05:32:19Z] (E4), so READY->done is in [314, 1581] s
and READY->squash in [0, 1267] s. The six validated seats cluster at
1410-1454 s (median 1430 s), consistent with a subject READY near the
05:10Z-05:12Z cluster — but that is cohort inference, labelled as such,
never a substitute second. Quote the bound; the naive 4969 s must never
appear as this row's latency.

**F3 — PASS-EQUIV is only half-provable in this clone.** Squash `16f4ea0`
is in `--all` exactly once for this row, ancestor of HEAD, 1 file +433,
parent `10c1512` (git33). Blob `39702130436f0aa1bc545034942950131569cf16`
for `studies/git24-wave259b-landing-1212.md` is identical at squash and
HEAD (M this run): the landed bytes are what main carries. But the
builder object `912f4f02` quoted by the payload stanza (E5) is a bad
object here (E6), so builder==landed equality is NIC in this clone. Grade
"landed==HEAD proven; builder leg NIC", never full PASS-EQUIV.

**F4 — Order is exact again; lags are position arithmetic.** Commit order
== done order 22/22. Lags cluster 514-536 s for positions 1-13, then fall
462->314 s. The decomposition explains both: head lags are tail-dominated
(376-291 s) plus the shared 146 s dwell with small flush, and the late
ones are flush-dominated as tail vanishes. The subject's 314 s lag is
0 tail + 146 dwell + 168 flush — the minimum lag in the sweep by
construction of being last. Ranking these lags ranks position, not seats.

**F5 — On validated stamps, order is exact and spans compress.** The 6
validated seats keep READY order == done order (0/15 inversions) with
READY span 138 s compressing to done span 94 s (-44 s), the same
compression signature as wave259b (-187 s) and wave256, on a denominator
this brief's defects shrink to 6. The validated READY->done cluster
(1410-1454 s, range 44 s) is tight enough that its median 1430 s describes
the cohort's queue leg better than any single seat's number.

**F6 — First-try is a bounded negative, and the bound is weaker here.** In
`--all` exactly 1 commit names the row (the squash): the two builder
commits the payload self-reports (first-add + CHECK restate, E5) are NIC
in-clone, and no FIX stanza addresses this row. The restate corrected an
exit-code literal the checker caught in the first draft before READY
(payload `:380-384`) — evidence-shape, not a send-back; the gate holds
only on FIX-after-READY (`superleader/land_gate.py:110` `decide()`).
Grade: "FIX rounds: none in evidence; pre-READY interior NIC" (E2/E9) —
never bare "first-try" for the hub chain.

**F7 — Relay completeness regressed on both clocks.** This brief relays
5 READY shas of 22 (git11, git12, git16, git20, git23), of which 2 are
proven predecessor shas (git12, git20; sweep table note), leaving at most
3 possibly-fresh; and 6 validated stamps of 22. Against wave259b's 0 shas
of 10 with 9 stamps of 10, the count rose while the validation fell: the
stamp worked (E4/X), not the stamp count, is the quality gate. The lander
demonstrably holds every sha (E7 uniqueness per row) and every second
(the sweep table pairs all 22), so full per-row relay is a brief-format
change keyed by row id.

**F8 — Zero confirmed twice, refilled in 197 s.** Probes 05:38:20Z (+47 s
after subject done) and 05:41:04Z (+211 s) both read OPEN=0 for the
identical zero-set; this fill22c row was filed 05:44:21Z, 197 s after
probe2. Scoped landed >=1264 (cycle263, B) against >=1239 (cycle259, B)
at the previous cut. Same recovery unit as wave251/wave256/wave259b:
sweep, two probes, one ordered refill batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a
misreading of this sweep's numbers), replayability (a second reader
derives the same numbers from labelled clocks), cost (5 = a habit the
fleet already has), and no invented data (NIC named where clocks miss).

1. **Validate every relayed READY stamp against the row's filing decode
   (`filed <= stamp < done`) before quoting any READY->LANDED; refuted
   stamps are named n/p, never pooled.** This brief: 16 of 22 stamps
   predate filing by 2199-3746 s of negative filed->READY, and the naive
   READY->done range they imply (4854-6121 s) is three times the validated
   cluster (1410-1454 s, median 1430 s, n = 6). The subject's own stamp is
   its predecessor's second for second (E4). One subtraction per seat —
   the cheapest check in this study — is the difference between a latency
   and a fiction.
2. **Key the fill-brief allocation join by row id, not by seat.** The
   refuted stamps and two relayed shas are each seat's predecessor row's
   (sweep table note: wave259b table `:178-187`, wave259 table `:147-166`,
   `studies/git12-wave259-landing-1212.md:62`,
   `studies/git20-wave259-landing-1212.md:123`). Relay stamp and sha from
   the row being allocated, at the sweep snapshot, or relay "none" —
   a predecessor's second is worse than none because it passes casual
   reading.
3. **Quote both clocks, both denominators and the riders before any
   sweep lag ranking: squash clock 05:26:03Z-05:32:19Z (376 s) vs flip
   clock 05:34:45Z-05:37:33Z (168 s), dwell 146 s; validated READY span
   138 s -> validated done span 94 s = -44 s on 6 of 22 seats (16 named
   refuted), 0 inversions in 15 pairs, commit order == done order 22/22;
   two `SL-PLAN` riders interleaved in the window.** The subject's
   READY->done is a bound [314, 1581] s (E11), its 314 s lag pure
   dwell+flush position arithmetic (F4).
4. **Build the post-land stanza-carry scan — and make it state clone fetch
   state first.** File it as a build row in the same act as this ranking
   (the wave251/wave256/wave259b winner lesson, a sixth consecutive git24
   naming with no in-tree test found this run: a grep over `tools/`,
   `superleader/`, `tests/`, `burst/` for `resolve-and-carry` and for
   `stanza` finds nothing, M). Accept only a quoted sha that resolves
   in-clone and carries that row's file, or the unique landed squash
   naming the row id (subject passes via `16f4ea0` carrying the wave259b
   file, M); fail deferrals-without-lander-stamp and HEAD-at-freeze
   quotes; record whether remote refs were fetched, because this clone
   resolves the subject's quoted builder sha to nothing (E6).
5. **Keep first-try in bounded form ("FIX rounds: none in evidence" +
   interior NIC) and report legs in seconds, never shares borrowed from
   a previous cut.** Filed->squash 2243 s + squash->done 314 s = 2557 s
   for the subject; the pre-READY share flipped between this seat's last
   three cuts (51.4% -> 35.0% -> READY-leg-unmeasurable here, F2/F6), so
   seconds, not shares, are the signal.

**Winner: rule 1 first — validate the stamp against filing decode before
any READY->LANDED is quoted**, because at 16/22 refuted the brief's READY
column is predominantly predecessor arithmetic, and every downstream
number (pooled medians, per-seat rankings, cohort comparisons) inherits
the defect silently until the subtraction is run. Rule 2 is the fix at
the source; rule 1 is the seat-side guard that works on today's brief.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief (row `t_261213054421a933a5`): 22-seat cycle263 allocation; subject done 05:37:33Z, relayed SEEN+READY 04:14:44Z, no sha; 5 relayed READY shas; probes 05:38:20Z + 05:41:04Z OPEN=0; scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E1-E4, E8, E12, sweep table, F1, F7, F8 |
| S2 | Git replay this run at HEAD `068963b1`: squash `16f4ea0` (05:32:19Z, parent `10c1512`), 1 file +433, blob `39702130` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, builder `912f4f02` unresolved (`cat-file -e` exit 1), both burst refs absent (exit 128); all 22 sweep squashes paired by row id, commit order == done order 22/22, two `SL-PLAN` riders in-window | 2026-12-13 | tool (60d) | E6, E7, E9, E10, F1, F3, F4, sweep table |
| S3 | Subject payload (landed blob) `studies/git24-wave259b-landing-1212.md`: checker freeze 05:06:51Z / recheck 05:11:12Z and suite claim `5093 passed` (`:380-395`), self-quoting READY stanza (`:418-429`) | 2026-12-13 | tool (60d) | E3, E5, E6, F2, F6 |
| S4 | Predecessor stamp tables: `studies/git24-wave259b-landing-1212.md:178-187` (fill22b tranche-2 stamps incl. subject predecessor 04:14:44Z) and `studies/git11-wave259-landing-1212.md:147-166` (fill23/fill22b stamps 03:55:16Z-04:10:49Z); sha reuse at `studies/git12-wave259-landing-1212.md:62` and `studies/git20-wave259-landing-1212.md:123` | 2026-12-13 | tool (60d) | E4, F1, F7, sweep table note |
| S5 | Same-seat predecessor chain `studies/git24-wave256-landing-1212.md` (2026-12-13) and `studies/git24-wave251-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (60d) | Method, F3-F6 |
| S6 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Sweep window, F8 |
| S7 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E11, F2, F5 |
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

- The subject's READY second is NIC (E4): READY->done is bounded to
  [314, 1581] s, and the cohort cluster (1410-1454 s on validated seats)
  is inference about the subject, never its measurement. The bounds
  themselves rest on the payload's checker-recheck text (P/A), not a hub
  read.
- Commit->done (314 s) and READY->squash (bounded [0, 1267] s) have
  different owners (lander drain vs READY-to-push wait); pooling them
  relabels one as the other. The squash clock (05:26:03Z-05:32:19Z) and
  flip clock (05:34:45Z-05:37:33Z) are distinct labelled clocks, never
  merged.
- Clone-relative stanza grading (F3): this clone resolves the subject's
  quoted builder sha to nothing; another clone at another fetch state may
  resolve it. Absence of refs proves only this clone's ref state at this
  freeze.
- First-try is a bounded negative; a hub FIX with no new commit is
  invisible.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Stamp validation assumes the row-id filing decode (house method, D):
  if a row id were minted before its hub filing, a stamp could validate
  spuriously — but the 16 refutations are corroborated independently by
  exact predecessor-stamp matches in landed tables (S4), which the decode
  does not explain away.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the
  other 21 payloads) is measured only where stated; the 21 sibling
  payloads were not re-scanned stanza-by-stanza this run.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave263-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213045456e8f5b1 --oneline` (subject
  line: squash only); `git rev-parse 16f4ea0:studies/git24-wave259b-landing-1212.md`
  == HEAD blob; `git cat-file -e 16f4ea0:studies/git24-wave259b-landing-1212.md`
  (exit 0); `git cat-file -e 912f4f02cf23a6b02de3429940a1f7448422bfd8` (exit 1,
  builder NIC here)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u`
2026-12-13T05:52:38Z), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave263-landing-1212.md
35

$ python3 tools/study_freshness_check.py studies/git24-wave263-landing-1212.md
studies/git24-wave263-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 142.71s (0:02:22)
(exit 0)

$ git log --all --grep=t_261213045456e8f5b1 --oneline
16f4ea0 SL-GOAL study git24-wave259b-landing-1212 [fill10b] (burst agent git24, row t_261213045456e8f5b1)
(1 line: the squash only, E9)

$ git rev-parse 16f4ea0:studies/git24-wave259b-landing-1212.md HEAD:studies/git24-wave259b-landing-1212.md
39702130436f0aa1bc545034942950131569cf16
39702130436f0aa1bc545034942950131569cf16

$ git cat-file -e 16f4ea0831290973dd173f493d1576ea0a24843d:studies/git24-wave259b-landing-1212.md ; echo exit=$?
exit=0
$ git cat-file -e 912f4f02cf23a6b02de3429940a1f7448422bfd8 ; echo exit=$?
exit=1

$ git status --porcelain
(clean at checker freeze, after the first-add commit 7c39d08)
```

Independent recompute by the checker (stdlib `datetime`): filed->squash
2243 s, squash->done 314 s, relayed stamp minus filed -2412 s — all as
stated in E11 and the stage table. Predecessor-stamp spot greps confirmed
(`studies/git24-wave259b-landing-1212.md:1` title stamp 04:14:44Z,
`studies/git11-wave259-landing-1212.md:151` git12 stamp 03:56:04Z).

## READY

READY: branch `burst/t_261213054421a933a5`; sha
`7c39d08f92cb7f7759d2cf9d2a2bb6655181d0e4` — the commit that first added
this file alone (one file, 453 insertions). CHECK output: brief CHECK
**38** >= 5 required (recounted on the final file this run after the
checker measurement of 35 on the first-add file);
freshness exit 0 `dated=23 oldest=2026-12-10 reference=2026-12-13`; full
suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second commit
restates that sha with the measured outputs (Done-when 3). Subject landed
sha `16f4ea0831290973dd173f493d1576ea0a24843d` (git-measured, ancestor of
HEAD, landed blob == HEAD blob; builder leg NIC in this clone, E6; brief
READY stamp refuted as the predecessor row's, E4/F1). The pre-existing
harness `opencode.json` modification was restored uncommitted and is not
staged.

## FILES

studies/git24-wave263-landing-1212.md (new — this row's only changed file)
