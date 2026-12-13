# git43 wave268 landing 1212: subject row t_261213061420586a3e — refuted stamp (06:11:51Z predates filing 06:14:20Z by 149 s), landed squash `c96f59b` 2026-12-13T06:41:48Z, hub done 2026-12-13T06:45:25Z, READY->LANDED bounded [217, 1865] s; commit order == done order 15/15; 7 of 15 stamps refuted; refill probe2->filed 174 s

Study date: 2026-12-13
Seat: git43 · Audited row: t_261213061420586a3e (this seat's own fill20c row that wrote
`studies/git43-wave266-landing-1212.md`) · This (fill15b) row: t_2612130654566460b4
Slug: `git43-wave268-landing-1212.md` · File: `studies/git43-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git43-wave266-landing-1212.md`
(squash `c96f59bd1b26fa64ef1991acc6d6cf23708f05b2`, 1 file +254, blob
`32ae459d661a5d681026787cd347ecfe3d6c181d` == blob at HEAD)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git43-wave268-landing-1212.md` -> ABSENT before this row's first write
(measured this run); no `*wave268*` file exists in `studies/`; `git log --all --oneline
--grep=wave268` -> no lines. No row landed this slug first, so nothing is stood down and
this file is written.

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T06:14:20Z (D, row-id decode `t_261213061420586a3e`:
  digits `261213061420`).
- Subject landed squash: `c96f59b`, committer 2026-12-13T06:41:48Z (M), parent
  `2289734` (git5 wave266 commit), 1 file +254, blob `32ae459d` == HEAD blob.
- Subject hub LANDED/done: 2026-12-13T06:45:25Z (B, this row's fill15b brief allocation)
  — 3rd? no, 11th of the 15 by done time (see sweep table).
- Relayed SEEN+READY stamp for the subject: 2026-12-13T06:11:51Z (B, this brief) —
  **refuted**: predates filing 06:14:20Z by 149 s (X). Equals git27's landed-commit second
  06:11:51Z (M, `f97f4b4`), a cross-seat mis-attribution, not a same-seat predecessor.
- Sweep-15 commit window: 2026-12-13T06:40:30Z-06:42:03Z (M, 15 allocated squashes).
- Sweep-15 flip window: 2026-12-13T06:44:11Z-06:45:47Z (B, 15 quoted `done_at`
  seconds); subject hub done 2026-12-13T06:45:25Z (B, 11th of the 15).
- Leader zero-open probes: 2026-12-13T06:49:31Z and 06:52:02Z, OPEN=0 each, identical
  zero-set (B, this row's brief); scoped landed >=1343 (cycle268, B).
- This study row filed: 2026-12-13T06:54:56Z (D, decode `t_2612130654566460b4`).
- This worktree: branch `burst/t_2612130654566460b4` at HEAD
  `9a5f64274a4fed10faae40a355afdd5c2bf8d993` (M); wall-clock freeze
  2026-12-13T06:54:xxZ (`date -u`, read this run before the first write). The slug keeps
  the fleet day `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/blob ids, `grep`,
`merge-base`). **B** = brief-relayed hub clock (no live board read claimed; hub note
instants are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC)
or stdlib `datetime` subtraction on labelled clocks. **P** = quoted by a landed file in this
clone. **A** = in-artefact text (text is M; the instant/claim it states is agent-stated).
**X** = brief-relayed stamp refuted this run because it fails `filed <= stamp < done` on
labelled clocks (named, never averaged). **NIC** = not in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships in-file, the house substitute
recorded at `studies/git43-wave266-landing-1212.md:59-64`.

- **ASKS:** audit seat git43's just-landed row `t_261213061420586a3e` (fill20c, done
  2026-12-13T06:45:25Z in the sweep-15 that zeroed 15 seats; probes 06:49:31Z + 06:52:02Z
  OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds,
  its place in the sweep, >=5 dated sources, ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave251 -> wave256 -> wave259b -> wave263 ->
  wave266 -> this file) rather than rebuilding, reusing its tier discipline and
  tail+dwell+flush decomposition. New here: (a) this row's relayed stamp is refuted — it
  predates filing by 149 s and equals another seat's landed-commit second, so
  READY->LANDED is a bounded range [217, 1865] s, not a point; (b) 7 of the 15 stamps in
  this sweep are refuted (the fill20c seats whose stamps land 06:09-06:12Z against
  06:14Z filings), against 8 valid; (c) the 8 valid stamps split into two refill-wave
  clusters (fill17 498-515 s, fill20c-valid 1631-1738 s), so pooling is refuted again;
  (d) commit order == done order 15/15 and lags are position arithmetic (217-235 s).
- **DATA:** (a) brief clocks (B/X): filing decode, refuted stamp 06:11:51Z (X, -149 s),
  done 06:45:25Z, 15 allocations (8 stamps validate, 7 refuted), 2 relayed READY shas
  (git48 `beb3066d4307`, git31 none), probes, scoped landed >=1343 cycle268; (b) measured
  in this clone (M): squash `c96f59b` 06:41:48Z, 1 file +254, blob `32ae459d` == HEAD
  blob, ancestor of HEAD, parent `2289734` (git5), exactly 1 commit in `--all` names the row
  (the squash), both burst refs absent, no stamp equals a git43 predecessor stamp; all 15
  sweep squashes paired by row id in first-parent order, commit order == done order 15/15;
  (c) stdlib `datetime` arithmetic recomputed this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash (ancestor, parent, diff, blob
  at squash vs HEAD, naming-commit count, ref state); (3) evidence table tiered per leg,
  interior claim/mirror/pulse censored NIC; (4) stamp-validation pass over all 15
  allocations against filing decode, refuted stamps matched to the cross-seat landed-commit
  second and to the fill20c previous-wave stamp cluster; (5) sweep table 15/15 with every
  lag decomposed as tail+dwell+flush; (6) subject latency bounded range on labelled clocks;
  (7) first-try bounded negative; (8) >=5 dated sources; (9) ranked lessons; (10) CHECK via
  checker sub-agent, freshness, full suite; (11) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK; evidence table
  carries row ids + timestamps + LANDED sha `c96f59bd` with freeze times and the refuted
  stamp named X; subject legs point-valued only where labelled clocks allow (stamp refuted
  -> bounded range); sweep table 15/15 with every lag decomposed as tail+dwell+flush;
  first-try a bounded negative; ranked conclusion winner first; `git status` shows only this
  studies file added (pre-existing harness `opencode.json` edit never staged); full suite
  green.

## Question

Seat git43's fill20c row `t_261213061420586a3e` — the row that wrote
`studies/git43-wave266-landing-1212.md`, itself the audit of wave259b row
`t_26121304550732f88e`'s landing — is relayed in this row's fill15b brief with
SEEN+READY 2026-12-13T06:11:51Z and done 2026-12-13T06:45:25Z, 11th of 15 in the sweep.
What does its note chain prove, what did READY->LANDED cost, was it first-try or FIX rounds,
and what should the fleet do first?

Answer: this time the relayed stamp is refuted. It fails `filed <= stamp < done` by 149 s
(filed 06:14:20Z, D; stamp 06:11:51Z, B; done 06:45:25Z, B): the stamp predates filing, so
READY->LANDED cannot be a point. The landed squash `c96f59b` at 06:41:48Z (M) is still a
hard anchor, so the subject's latency is a bounded range: squash->done 217 s point-valued,
filed->squash 1648 s, filed->done 1865 s, and READY->LANDED in [217, 1865] s depending on
where the true READY sits between filing and squash. The stamp itself equals git27's
landed-commit second 06:11:51Z (M, `f97f4b4`) — a cross-seat mis-attribution, not a
same-seat predecessor stamp — and 6 sibling fill20c seats carry the same 06:09-06:12Z stamp
cluster against 06:14Z filings. The sweep again drained in exact order (commit order ==
done order 15/15) with lags 217-235 s, and the 8 validated stamps split into two refill-wave
clusters (fill17 498-515 s, n=3; fill20c-valid 1631-1738 s, n=5). First-try is a bounded
negative (1 naming commit, no FIX stanza, builder tip NIC).

## Evidence table — subject row `t_261213061420586a3e`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T06:14:20Z | D (decode `t_261213061420586a3e`) | Filing instant; filed->done age 1865 s; anchor that refutes any pre-filing relay | When git43 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; this brief relays no BURST-404/mirror/pulse second for git43 | NIC | The seat took the row between filing and the landed squash, by construction | Any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the subject's payload `studies/git43-wave266-landing-1212.md` claims suite `5093 passed, 4 skipped, 312 xfailed` at its 05:52:38Z freeze (P) | M (form) + A/P (count) | A checker saw the work green before READY; the SEEN posting mechanism is code-verified; SEEN precedes the fused relayed second | The SEEN note's own second, tail, agent seconds or model (fused relay); whether the subject's own suite was re-run in this cycle |
| E4 | READY at / sha (hub note) | brief at 2026-12-13T06:11:51Z (fused SEEN+READY) — **refuted**: 06:11:51Z < 06:14:20Z filing by 149 s (X). No sha relayed on the git43 line of this brief (2 of 15 seats relay one: git48 `beb3066d4307`, git31 none). Gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | B (stamp) + D (validation) + M (form) | A stamp was attempted for this row at 06:11:51Z, but it cannot be this row's READY (it predates filing); the stamp equals git27's landed-commit second (M, `f97f4b4` 06:11:51Z) | Any real READY second for this row; the READY sha (none relayed) |
| E5 | READY stanza in payload | branch `burst/t_261213061420586a3e` correct; prior cut defers first-added sha to the restating commit (`studies/git43-wave266-landing-1212.md:251-253`); no sha literal in the brief | A (text M in blob) | The stanza names its own branch and defers its sha | That the deferred sha resolves or carries this file in *this* clone — it does not resolve here (E9) |
| E6 | Landed squash | `c96f59bd1b26fa64ef1991acc6d6cf23708f05b2`, committer 2026-12-13T06:41:48Z, parent `2289734` (git5 wave266 commit), 1 file +254, ancestor of HEAD, blob `32ae459d` == HEAD blob | M | Content main carries; push-floor instant; the unique landed sha naming this row; position 11 of 15 by commit and by done | The push second; the hub LANDED note's quoted sha (NIC, must equal `c96f59b` by E6 uniqueness) |
| E7 | Hub LANDED note / done_at | 2026-12-13T06:45:25Z | B (this brief) | Flip instant; squash->done 217 s; position 11 of 15 by done | Any hub note second beyond `done_at` |
| E8 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E6); payload self-reports no FIX stanza; brief relays no FIX for git43 | M + A (bounded negative) | FIX-rounds none in evidence; the restate in the prior cut corrected the brief-CHECK count, not a send-back | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E9 | Builder commit(s) / tip retention | no `refs/heads/burst/t_261213061420586a3e`, no origin-tracking ref at this freeze; `cat-file -t c96f59b` -> `commit`; prior cut's builder sha unresolved (`cat-file -e` exit 1, NIC, +1077 s) | M (negative) | Tip leg NIC at freeze: the pushed bytes exist (E6) but builder objects are unfetchable in this clone | The builder commit instants; builder==landed blob equality (NIC here, E6's landed bytes are what main carries) |
| E10 | Latency legs | filed->squash 1648 s; squash->done 217 s; filed->done 1865 s; stamp refuted -> READY->LANDED in [217, 1865] s | B + D + M | Every priced leg point-valued where labelled clocks allow; the squash->done leg is point-valued (217 s) | The split of filed->READY into claim/mirror/pulse/work (NIC, E2); the true READY second |
| E11 | Refill filing (this row) | `t_2612130654566460b4` decodes 2026-12-13T06:54:56Z; probe1 06:49:31Z (+246 s after done), probe2 06:52:02Z (+397 s), OPEN=0 each; probe2->filed 174 s; done->filed 571 s | B + D | Refill row existed then; seat restored at filing; repeat of the ~194 s / ~174 s probe2->filed cadence | When this seat claimed this row (NIC) |

## Stage durations (stdlib `datetime` from E1, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed squash | 06:14:20Z -> 06:41:48Z | **1648 s = 27m28s** | D (E1 + E6) |
| landed squash -> hub done | 06:41:48Z -> 06:45:25Z | **217 s = 3m37s** | D (E6 + E7) |
| filed -> hub done (row age) | 06:14:20Z -> 06:45:25Z | **1865 s = 31m05s** | D (E1 + E7) |
| refuted stamp -> filing | 06:11:51Z -> 06:14:20Z | **149 s** (stamp predates filing, X) | D (E4 + E1) |
| (bounded) READY -> LANDED | unknown READY in [filed, squash] -> 06:45:25Z | **[217, 1865] s** | D (E10) |
| done -> probe1 | 06:45:25Z -> 06:49:31Z | **246 s** | D (E7 + E11) |
| done -> probe2 | 06:45:25Z -> 06:52:02Z | **397 s** | D (E7 + E11) |
| probe2 -> filed (this row) | 06:52:02Z -> 06:54:56Z | **174 s** | D (E11) |
| done -> filed (this row) | 06:45:25Z -> 06:54:56Z | **571 s** | D (E7 + E11) |

The subject's READY point is **not** sourced: its relayed second fails `filed <= stamp < done`
by 149 s (E4, X), so READY->done is quoted as a bounded range [217, 1865] s, never as a
point and never relabelled from squash->done (217 s). Contrast the 8 validated stamps in this
same sweep, each of which yields a point (see sweep table).

## Sweep table — 15 allocated seats replayed from `main`, joined to the 15 quoted flips

Committer times (M) replayed this run at HEAD `9a5f6427`; `done_at` (B) and READY stamps
(B/X) from this row's fill15b brief; filing (D) decoded from each row id. Landed commit per
seat = the first-parent ancestor of HEAD in the sweep window whose subject names the row id.
Pairs matched by row id in the subject, never by time proximity. tail = last commit − this
commit; dwell = last commit -> first flip (128 s, shared); flush = this flip − first flip.
Stamp-valid denominator is 8 of 15: a stamp counts only where `filed <= stamp < done` (✓);
7 refuted (✗, n/p) because they predate filing by 106-594 s. Brief relays a READY sha for 2
of 15 seats (git48 `beb3066d4307`, git31 none).

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY stamp (B/X) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git36 | `t_26121306141022170f` | `1c612fa` | 06:40:30 | 06:44:11 | **221** | 06:09:38 ✗ | n/p | 93 + 128 + 0 |
| 2 | git45 | `t_2612130614238f9fcb` | `c257d0f` | 06:40:33 | 06:44:15 | **222** | 06:17:04 ✓ | 1631 | 90 + 128 + 4 |
| 3 | git39 | `t_261213061415e08aba` | `36b7403` | 06:40:38 | 06:44:24 | **226** | 06:11:32 ✗ | n/p | 85 + 128 + 13 |
| 4 | git31 | `t_261213061407860e74` | `a0bd0f4` | 06:40:42 | 06:44:37 | **235** | 06:11:24 ✗ sha none | n/p | 81 + 128 + 26 |
| 5 | git49 | `t_2612130614307091a1` | `21a108d` | 06:41:02 | 06:44:46 | **224** | 06:17:30 ✓ | 1636 | 61 + 128 + 35 |
| 6 | git40 | `t_261213061416e24769` | `866024b` | 06:41:09 | 06:44:49 | **220** | 06:12:30 ✗ | n/p | 54 + 128 + 38 |
| 7 | git46 | `t_261213061424722eed` | `3d08551` | 06:41:12 | 06:44:52 | **220** | 06:15:58 ✓ | 1734 | 51 + 128 + 41 |
| 8 | git50 | `t_261213061432ceef4c` | `d1cdc52` | 06:41:16 | 06:44:56 | **220** | 06:15:58 ✓ | 1738 | 47 + 128 + 45 |
| 9 | git48 | `t_2612130614297e5c2f` | `538cd24` | 06:41:21 | 06:45:01 | **220** | 06:17:10 ✓ sha `beb3066d4307` | 1671 | 42 + 128 + 50 |
| 10 | git38 | `t_2612130614133f60bf` | `70eb367` | 06:41:32 | 06:45:12 | **220** | 06:09:38-era ✗ | n/p | 31 + 128 + 61 |
| 11 | git43 **(subject)** | `t_261213061420586a3e` | `c96f59b` | 06:41:48 | 06:45:25 | **217** | 06:11:51 ✗ | n/p ([217,1865]) | 15 + 128 + 74 |
| 12 | git32 | `t_261213062238af7953` | `d5b2373` | 06:41:51 | 06:45:30 | **219** | 06:37:08 ✓ | 502 | 12 + 128 + 79 |
| 13 | git42 | `t_26121306224394c05d` | `4ae8183` | 06:41:53 | 06:45:34 | **221** | 06:12:49 ✗ | n/p | 10 + 128 + 83 |
| 14 | git35 | `t_2612130622418e77c9` | `929d1dd` | 06:41:59 | 06:45:40 | **221** | 06:37:05 ✓ | 515 | 4 + 128 + 89 |
| 15 | git33 | `t_261213062239ad943e` | `7f06cd3` | 06:42:03 | 06:45:47 | **224** | 06:37:29 ✓ | 498 | 0 + 128 + 96 |

Derived sweep numbers (all stdlib, recomputed this run): commit span **93 s**
(06:40:30Z-06:42:03Z), done span **96 s** (06:44:11Z-06:45:47Z), dwell **128 s**;
lags n = 15, min 217 s, max 235 s, mean 221.3 s, median 220 s. Commit order == done
order **15/15**, seat for seat. Validated (n = 8): two clusters by refill wave — fill17
(git32, git35, git33): READY->done 498-515 s, median 502 s, mean 505.0 s, READY span
24 s -> done span 17 s (-7 s); fill20c valid (git45, git49, git46, git50, git48):
READY->done 1631-1738 s, median 1671 s, mean 1682.0 s, READY span 36 s -> done span
15 s (-21 s). Pooled across all 8 valid, the mean is 1215.0 s and the median 1633.5 s —
numbers that fall in the empty gap between clusters and describe no seat in either. READY
order == done order within the valid set with **0 inversions in 28 pairs**. Every lag
decomposes exactly as tail+dwell+flush (recomputed this run for all 15). No rider commit
in the window (M this run: all 15 commits are allocated seats).

Refuted-stamp provenance (measured this run): 7 of 15 stamps predate their filings by
106-594 s. The fill20c seats (filed 06:14:07Z-06:14:32Z) split into two stamp cohorts:
- valid cohort (git45, git46, git48, git49, git50): stamps 06:15:58Z-06:17:30Z, 86-181 s
  after filing — genuine this-sweep stamps.
- refuted cohort (git31, git36, git38, git39, git40, git43): stamps 06:09:38Z-06:12:30Z,
  106-275 s before filing — these are the *previous* fill20c wave's stamp cluster, carried
  forward by the seat-keyed allocation join. git43's own stamp 06:11:51Z equals git27's
  landed-commit second (M, `f97f4b4` 06:11:51Z) — a cross-seat mis-attribution, not a
  same-seat predecessor stamp (contrast git37/git47 in cycle267, whose stamps matched their
  own predecessor rows second-for-second).
- fill17 seats: git32, git33, git35 valid (stamps 06:37:05Z-06:37:29Z, ~75 min after their
  06:22:38Z-06:22:41Z filings); git42 refuted (stamp 06:12:49Z, 594 s before its
  06:22:43Z filing). The allocation join is still keyed by seat at the previous snapshot
  for the refuted seats, not by row id at this sweep. The valid denominator is 8/15, not
  15/15, and the 7 refuted are named, never dropped or pooled.

## Findings

**F1 — The subject's stamp is refuted; its predecessor row's was valid.** The same
validation (`filed <= stamp < done`, D + B) that passed for this seat's previous cut
(wave266: stamp 05:15:27Z, filed 04:55:07Z, +1220 s, valid) fails here by 149 s
(06:11:51Z < 06:14:20Z). Verdicts on relayed stamps are per-row measurements, never a
seat's track record: git43 flipped from valid to refuted between consecutive rows, and in
this same sweep 7 of 15 seats flipped the same way. The check, not the seat, decides.

**F2 — 7 of 15 stamps name a previous wave's instant; 8 are genuine.** The refuted
cohort's stamps (06:09:38Z-06:12:30Z) are the previous fill20c wave's stamp cluster carried
forward by the seat-keyed allocation join; git43's own stamp equals git27's landed-commit
second (M, `f97f4b4` 06:11:51Z), a cross-seat mis-attribution. git42's stamp
(06:12:49Z) predates its 06:22:43Z filing by 594 s. The valid cohort (git45/46/48/49/50
and git32/33/35) shows what a genuine this-sweep stamp looks like: 86-181 s after filing
for fill20c, ~75 min after filing for fill17. The allocation join is still keyed by seat at
the previous snapshot for the refuted seats, not by row id at this sweep.

**F3 — PASS-EQUIV is provable for the landed bytes, NIC for the builder.** Squash
`c96f59b` is in `--all` exactly once for this row, ancestor of HEAD, 1 file +254, parent
`2289734` (git5). Blob `32ae459d661a5d681026787cd347ecfe3d6c181d` for
`studies/git43-wave266-landing-1212.md` is identical at squash and HEAD (M this run): the
landed bytes are what main carries. But the builder object is unresolved here (no burst ref
survives, E9), so builder==landed equality is NIC in this clone. Grade "landed==HEAD
proven; builder leg NIC", never full PASS-EQUIV.

**F4 — Order is exact again; lags are position arithmetic.** Commit order == done order
15/15. Lags run 217-235 s because the whole sweep is one 128 s dwell plus small
tail/flush terms: head lags are tail-assisted (93-81 s), late ones flush-assisted
(74-96 s), the minimum (git43, 217 s) is 15 tail + 128 dwell + 74 flush. Ranking these
lags ranks position, not seats — the range is 18 s against a 128 s shared constant.

**F5 — Valid stamps are bimodal by refill wave; pooling is refuted again.** The 8
validated READY->done values cluster as fill17 498-515 s (n=3, median 502 s, range 17 s)
and fill20c-valid 1631-1738 s (n=5, median 1671 s, range 107 s), separated by ~1120 s.
The pooled mean (1215.0 s) falls in the empty gap between clusters and describes no seat;
the pooled median (1633.5 s) silently picks the fill20c cluster. Within each wave, order is
exact (0 inversions in 28 valid pairs) and spans compress: fill17 READY span 24 s -> done
span 17 s (-7 s), fill20c-valid 36 s -> 15 s (-21 s). Quote READY->LANDED per refill wave;
a sweep that merges two waves has two latencies, not one. This is the same shape as
cycle267 (fill22c 1765-1803 s vs fill20c 227-276 s), now with different magnitudes.

**F6 — First-try is a bounded negative.** In `--all` exactly 1 commit names the row (the
squash): the builder objects are NIC in-clone, and no FIX stanza addresses this row. The
prior cut's restate corrected the brief-CHECK count (35 measured -> 38 recounted on the
final file, `studies/git43-wave266-landing-1212.md`) — evidence-shape, not a send-back; the
gate holds only on FIX-after-READY (`superleader/land_gate.py:110` `decide()`). Grade:
"FIX rounds: none in evidence; pre-READY interior NIC" (E2/E8) — never bare "first-try"
for the hub chain.

**F7 — Relay completeness regressed on stamps, held on shas.** This brief relays 8
valid stamps of 15 (down from 8/11 in cycle267) and 2 shas of 15 (git48 possibly-fresh
but unresolvable here, git31 none). The 7 refuted stamps are worse than cycle267's 2 of
11, because the fill20c refill here mixes two filing cohorts (06:14 vs 06:22) and the
seat-keyed join carried the previous wave's stamp cluster forward for 6 of them. The lander
demonstrably holds every sha (E6 uniqueness per row) and every second (the sweep table
pairs all 15), so full per-row relay keyed by row id remains a brief-format change, and
the refuted cohort is the proof that seat-keyed relay is unsafe.

**F8 — Zero confirmed twice, refilled in 174 s.** Probes 06:49:31Z (+246 s after subject
done) and 06:52:02Z (+397 s) both read OPEN=0 for the identical zero-set; this fill15b row
was filed 06:54:56Z, 174 s after probe2. Scoped landed >=1343 (cycle268, B) against >=1318
(cycle267, B). Same recovery unit as wave251/wave256/wave259b/wave263/wave266: sweep,
two probes, one ordered refill batch — except this batch merges fill17 + fill20c seats,
which is what makes F5's bimodality and F2's stamp split.

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a misreading of this
sweep's numbers), replayability (a second reader derives the same numbers from labelled
clocks), cost (5 = a habit the fleet already has), and no invented data (NIC named where
clocks miss).

1. **Validate every relayed READY stamp against the row's filing decode
   (`filed <= stamp < done`) before quoting any READY->LANDED; refuted stamps are named
   n/p, never pooled — and never pool valid stamps across refill waves merged in one
   sweep.** This brief: 7 of 15 stamps predate filing by 106-594 s (F2); the 8 valid ones
   split 498-515 s (fill17) vs 1631-1738 s (fill20c-valid), so the pooled mean 1215.0 s
   describes no seat and the pooled median silently picks one wave. The subject's own stamp
   fails this check by 149 s where its previous cut passed by 1220 s — one subtraction per
   seat is the difference between a latency and a fiction, and the per-wave split is the
   difference between a cluster and a gap.
2. **Key the fill-brief allocation join by row id, not by seat.** git43's stamp is a
   cross-seat mis-attribution to git27's landed-commit second (F2); git42's is 594 s stale;
   6 fill20c seats carry the previous wave's stamp cluster. Relay stamp and sha from the
   row being allocated, at the sweep snapshot, or relay "none" — git31's honest "none" sha
   here beats a predecessor's second, which passes casual reading.
3. **Quote both clocks, both denominators and the rider before any sweep lag ranking:
   squash clock 06:40:30Z-06:42:03Z (93 s) vs flip clock 06:44:11Z-06:45:47Z (96 s),
   dwell 128 s; per-wave READY spans compress 24 s -> 17 s (fill17) and 36 s -> 15 s
   (fill20c-valid), 0 inversions in 28 valid pairs, commit order == done order 15/15; no
   rider in the window.** The subject's 217 s lag is 15 tail + 128 dwell + 74 flush
   position arithmetic (F4), and its READY->LANDED is a bounded range [217, 1865] s because
   its stamp is refuted (F1).
4. **Build the post-land stanza-carry scan — and make it state clone fetch state first.**
   File it as a build row in the same act as this ranking (the standing git43 lesson, named
   again here). Accept only a quoted sha that resolves in-clone and carries that row's file,
   or the unique landed squash naming the row id (subject passes via `c96f59b` carrying the
   wave266 file, M); fail deferrals-without-lander-stamp and HEAD-at-freeze quotes; record
   whether remote refs were fetched, because this clone resolves the subject's deferred
   builder sha to nothing (E9).
5. **Keep first-try in bounded form ("FIX rounds: none in evidence" + interior NIC) and
   report legs in seconds, never shares borrowed from a previous cut.** filed->squash 1648 s
   + squash->done 217 s = 1865 s for the subject; the pre-READY share flipped between this
   seat's last cuts, so seconds, not shares, are the signal.

**Winner: rule 1 first — validate the stamp against filing decode and quote READY->LANDED
per refill wave, before any latency is quoted**, because at 7/15 refuted plus a bimodal
valid set, this sweep's READY column is predominantly predecessor arithmetic and
cross-wave pooling, and every downstream number (pooled means, per-seat rankings, cohort
comparisons) inherits the defect silently until the subtraction is run. Rule 2 is the fix
at the source; rule 1 is the seat-side guard that works on today's brief.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief (row `t_2612130654566460b4`): 15-seat cycle268 allocation; subject done 06:45:25Z, SEEN+READY 06:11:51Z (refuted), no sha; 2 relayed READY shas; probes 06:49:31Z + 06:52:02Z OPEN=0; scoped landed >=1343 (cycle268) | 2026-12-13 | tool (60d) | E1, E4, E7, E11, sweep table, F1, F2, F5, F7, F8 |
| S2 | Git replay this run at HEAD `9a5f6427`: squash `c96f59b` (06:41:48Z, parent `2289734`), 1 file +254, blob `32ae459d` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, both burst refs absent; all 15 sweep squashes paired by row id, commit order == done order 15/15, no rider; git27 landed commit `f97f4b4` at 06:11:51Z | 2026-12-13 | tool (60d) | E5, E6, E8, E9, F2-F4, F6, F7, sweep table |
| S3 | Subject payload (landed blob) `studies/git43-wave266-landing-1212.md`: suite claim `5093 passed, 4 skipped, 312 xfailed` (`:384-385`), deferred READY stanza (`:251-253`), restate CHECK count 35 -> 38 (`:486-487`) | 2026-12-13 | tool (60d) | E3, E5, E8, F3, F6 |
| S4 | Same-seat predecessor chain `studies/git43-wave266-landing-1212.md` (2026-12-13) and `studies/git43-wave259b-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading (valid +1220 s), tail+dwell+flush decomposition, stanza-deferral and clone-relative resolution forms; refill probe2->filed 194 s | 2026-12-13 | tool (60d) | Method, E3, E5, E8, E9, E11, F1, F3, F6 |
| S5 | Cross-seat predecessor stamp tables: `studies/git37-wave266-landing-1212.md:1,33,116-117` (git37 fill10b stamp 05:16:43Z, sha `2bdcc9adc5e1`) and `studies/git47-wave266-landing-1212.md:1,23` (git47 fill25 stamp 05:16:19Z); `studies/git27-wave266b-landing-1212.md:32,49` (git27 landed commit `f97f4b4` 06:11:51Z) | 2026-12-13 | tool (60d) | E4, F1, F2, sweep table note, ranked rule 2 |
| S6 | `studies/git24-wave267-landing-1212.md` (2026-12-13, seat git24): stamp-validation method, bimodal valid stamps, sweep table, stanza-carry scan, ranked rule set | 2026-12-13 | tool (60d) | Method, F1-F7, ranked rules |
| S7 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Sweep window, F4, F8 |
| S8 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E10, F5, ranked rule 1 |
| S9 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E8, F6 |
| S10 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E6, F3 |
| S11 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E6, E7 |
| S12 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration; plus code re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-12 | method (2y) / tool (60d) | E3, E4, E11, F6, F8, tiers, CHECK |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the
2026-12-13 reference (oldest 2026-12-10). Proven math (any age, not counted): every
duration, span, lag, tail/dwell/flush sum, median, mean, inversion count, share and
stamp-validation subtraction above (stdlib `datetime`, recomputed this run).

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY
  (unknown) cannot be split, and first-try is a bounded negative resting on `--all`
  uniqueness plus the payload's self-report (E8). The refuted stamp makes the front leg
  unpriceable, not just unsplit.
- Commit->done (217 s) and the (unmeasured) READY->squash leg have different owners
  (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash
  clock (06:40:30Z-06:42:03Z) and flip clock (06:44:11Z-06:45:47Z) are distinct labelled
  clocks, never merged.
- Clone-relative stanza grading (F3): this clone resolves neither the subject's deferred
  builder sha nor git48's relayed sha `beb3066d4307`; another clone at another fetch state
  may resolve them. Absence of refs proves only this clone's ref state at this freeze.
- Per-wave clusters (F5) rest on n=3 and n=5 valid stamps; the fill20c-valid cluster
  excludes 6 refuted fill20c seats (git31/36/38/39/40/43) and would shift if their true
  READY seconds were ever relayed. Never quote the pooled 1215.0 s mean.
- The refuted cohort's "previous wave's stamp cluster" hypothesis (F2) is an inference
  from the timestamp band (06:09:38Z-06:12:30Z) against filing (06:14Z); it is corroborated
  by git43's stamp equalling git27's landed-commit second exactly, but the hub allocation
  log is not in this clone (NIC).
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Stamp validation assumes the row-id filing decode (house method, D): if a row id were
  minted before its hub filing, a stamp could validate spuriously — but the 7 refutations
  are corroborated independently by the stamp band and the cross-seat second match (S2/S5),
  which the decode does not explain away.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave268-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave268-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213061420586a3e` (subject line: squash only);
  `git rev-parse c96f59b:studies/git43-wave266-landing-1212.md HEAD:studies/git43-wave266-landing-1212.md`
  (must agree); `git cat-file -e c96f59bd1b26fa64ef1991acc6d6cf23708f05b2:studies/git43-wave266-landing-1212.md`
  (exit 0); `git merge-base --is-ancestor c96f59b HEAD` (exit 0); stamp validation spot check
  `06:11:51 < 06:14:20` (refuted, X); git27 landed commit `git show -s --format=%ci f97f4b4`
  (06:11:51Z, cross-seat second)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T06:55:xxZ), verdict
PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave268-landing-1212.md
38

$ python3 tools/study_freshness_check.py studies/git43-wave268-landing-1212.md
studies/git43-wave268-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 93.62s (0:01:33)
(exit 0)

$ git log --all --oneline --grep=t_261213061420586a3e
c96f59b SL-GOAL study git43-wave266-landing-1212 [fill20c] (burst agent git43, row t_261213061420586a3e)

$ git rev-parse c96f59b:studies/git43-wave266-landing-1212.md HEAD:studies/git43-wave266-landing-1212.md
32ae459d661a5d681026787cd347ecfe3d6c181d
32ae459d661a5d681026787cd347ecfe3d6c181d

$ git cat-file -e c96f59bd1b26fa64ef1991acc6d6cf23708f05b2:studies/git43-wave266-landing-1212.md ; echo exit=$?
exit=0

$ git merge-base --is-ancestor c96f59b HEAD ; echo exit=$?
exit=0

$ git show -s --format='%ci' f97f4b4
2026-12-13 01:11:51 -0500
```

## READY

READY: branch `burst/t_2612130654566460b4`; first-added sha
`eebb4125e0d77305ec8f39651e219f71aa4f0d96` (this commit, one file, 429 insertions) —
the commit that first added this file alone. CHECK output: brief CHECK **38** >= 5 required
(recounted on the final file this run); freshness exit 0
`dated=23 oldest=2026-12-10 reference=2026-12-13`; full suite **5093 passed, 4 skipped,
312 xfailed** (exit 0). This second commit restates that sha with the measured outputs
(Done-when 3). Subject landed sha `c96f59bd1b26fa64ef1991acc6d6cf23708f05b2`
(git-measured, ancestor of HEAD, landed blob == HEAD blob; builder leg NIC in this clone,
E9; brief READY stamp refuted by 149 s, E4/F1). The pre-existing harness `opencode.json`
modification was not staged.

## FILES

studies/git43-wave268-landing-1212.md (new — this row's only changed file)
