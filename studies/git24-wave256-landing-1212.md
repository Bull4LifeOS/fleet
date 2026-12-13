# git24 wave256 landing 1212: subject row t_261213023634efe8a3 — SEEN+READY 03:14:04Z, squash 7728e49 03:46:18Z, done 03:49:30Z — READY->done 2126 s (1934+192), 12th done of 22 (11th timed of 20), commit order == done order 22/22, timed READY order == done order (0 of 190 inversions), lags fall 422->189 then jitter 189-194 in the dense tail, filing->READY 2250 s (51.4% of filing->done), builder blob == landed blob, stanza still defers its sha with no in-tree scan found

Study date: 2026-12-13
Seat: git24 · Audited row: t_261213023634efe8a3 (SL-GOAL fill22 study row, cycle251
replacement; its payload is `studies/git24-wave251-landing-1212.md`) · This (fill22b)
row: t_261213035708740a4f
Slug: `git24-wave256-landing-1212.md` · File: `studies/git24-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git24-wave251-landing-1212.md` (squash
`7728e491eb8e2c56c83e51a73cfa79a6399c8c47`, 1 file +202 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git24-wave256-landing-1212.md` -> ABSENT before this row's first
write (brief CHECK grep exit 2, measured this run); no `*wave256*` file exists in
`studies/`; `git log --all --oneline -- studies/git24-wave256-landing-1212.md` ->
no lines. No row landed this slug first, so nothing is stood down and this file
is written. (A sibling wave256 audit commit for another seat exists on a remote
ref in this clone; it names a different slug and does not stand this row down.)

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T02:36:34Z (D, row-id decode `t_261213023634efe8a3`:
  digits `261213023634`).
- Builder commit `6c27849`: 2026-12-13T03:12:08Z (M), parent `fead2d08`.
- Fused SEEN+READY stamp: 2026-12-13T03:14:04Z (B, this row's fill22b brief).
- Landed squash `7728e49`: 2026-12-13T03:46:18Z (M, committer
  2026-12-12T22:46:18-05:00), parent `47a08d8` (git41).
- Wave256 flip window: 2026-12-13T03:48:52Z-03:50:09Z (B, 22 quoted `done_at`
  seconds in this row's brief); subject hub done 2026-12-13T03:49:30Z (B).
- Leader zero-open probes: 2026-12-13T03:51:09Z and 03:54:02Z, OPEN=0 each,
  identical zero-set (B, this row's brief); scoped landed >=1192 (cycle256, B).
- This study row filed: 2026-12-13T03:57:08Z (D, decode `t_261213035708740a4f`).
- This worktree: branch `burst/t_261213035708740a4f` at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (M); wall-clock freeze
  2026-12-13T04:06:39Z (`date -u`, read this run before the first edit). The
  slug keeps the fleet day `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed; hub note
instants are not in this clone). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC) or stdlib `datetime` subtraction on labelled clocks. **P** =
quoted by a landed file in this clone. **A** = in-artefact text (text is M; the
instant it claims is agent-stated). **NIC** = not in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run;
`tools/` holds only `study_freshness_check.py`), so this 5-part note ships
in-file, the house substitute recorded at
`studies/git24-wave251-landing-1212.md:13-21`.

- **ASKS:** audit seat git24's just-landed row `t_261213023634efe8a3` (fill22,
  done 2026-12-13T03:49:30Z in the wave256 sweep that zeroed 22 seats; probes
  03:51:09Z + 03:54:02Z OPEN=0): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  wave, >=5 dated sources, ranked fleet lesson (first = do first). Cite row ids
  + timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave247 -> wave251 -> this file)
  and the wave255 form (point-valued legs, both span denominators) rather than
  rebuilding. New here: (a) timed denominator is 20 of 22 (git4 relays no READY
  stamp; git37 relays SEEN only); (b) timed READY order == done order with 0
  inversions, and commit order == done order 22/22, yet lags stop being
  monotonic in the dense tail (189-194 s jitter, 4 increases) — the wave251
  monotonic form breaks at position 16; (c) the subject builder object resolves
  in this clone via `remotes/origin/burst/t_261213023634efe8a3`, unlike the
  wave251 cohort's unresolved builder shas, so stanza grading is clone-relative.
- **DATA:** (a) brief clocks (B): filing decode, SEEN+READY 03:14:04Z, done
  03:49:30Z, 22 allocations (20 READY stamps, git37 SEEN-only, git4 none; one
  READY sha relayed, git39 `0e8d22e7f1be`), probes, scoped landed >=1192
  cycle256; (b) measured in this clone (M): builder `6c27849` 03:12:08Z and
  squash `7728e49` 03:46:18Z, both 1 file +202, blob `5281c905` identical at
  builder, squash and HEAD, ancestor exit 0, exactly 2 subject-side commits in `--all` name
  the row at audit freeze (1 builder + 1 squash; this audit commit `584f336`
  also quotes the id in its subject), remote ref resolves to the builder commit,
  no local branch ref; all 22 landed commits paired by row id; (c) stdlib
  `datetime` arithmetic recomputed this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject builder + squash (resolve,
  ancestor, parents, diff, blob equality, remote-ref state, single-builder
  negative); (3) evidence table tiered per leg, interior claim/mirror/pulse
  censored NIC; (4) wave table for all 22 (commit order, lag decomposition
  tail+dwell+flush, READY spans on the 20 timed); (5) latency decomposition
  filed->READY / READY->squash / squash->done; (6) first-try bounded negative;
  (7) >=5 dated sources; (8) ranked lessons; (9) CHECK via checker sub-agent,
  freshness, full suite; (10) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK;
  evidence table carries row ids + timestamps + LANDED sha `7728e49` with freeze
  times; legs point-valued on the relayed stamp with its fusion caveat in Risks;
  wave table 22/22 with every lag decomposed as tail+dwell+flush; first-try a
  bounded negative; ranked conclusion winner first; `git status` shows only
  this studies file added (pre-existing harness `opencode.json` edit restored
  uncommitted, never staged); full suite green.

## Question

Seat git24's fill22 row `t_261213023634efe8a3` — the row that wrote
`studies/git24-wave251-landing-1212.md`, itself the audit of wave247 row
`t_2612130152060a681e`'s landing — posted SEEN+READY at 2026-12-13T03:14:04Z
and flipped done at 2026-12-13T03:49:30Z, 12th of 22 done in the wave256 sweep
(11th READY of 20 timed). What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the fleet
do first?

Answer: READY->done is 2126 s (35m26s) on the relayed stamp, decomposing
exactly as READY->squash 1934 s + squash->done 192 s; filed->READY is 2250 s,
51.4% of the 4376 s filing->done. The wave drained in exact order twice over:
commit order == done order for all 22 seats, and timed READY order == done
order for all 20 timed seats (0 inversions in 190 pairs). But lag monotonicity
breaks in the dense tail: positions 1-15 fall 422->189 s, positions 16-22
jitter 189-194 s with four increases — so a per-seat lag ranking there is
noise. First-try is a bounded negative (one builder commit, one squash, no FIX
stanza). The stanza still defers its own sha (payload `:198`) — the fourth
consecutive git24 cut ranking a stanza check first, with no such test found in
this tree — yet the builder object resolves here via the remote ref, so the
wave251 cohort's "unresolved" verdict is now shown to be clone-relative.

## Evidence table — subject row `t_261213023634efe8a3`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T02:36:34Z | D (decode `t_261213023634efe8a3`) | Filing instant; filed->done age 4376 s | When git24 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; no second relayed in this brief for git24 | NIC | The seat took the row between filing and SEEN, by construction | Any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); brief relays fused "SEEN+READY 03:14:04Z". Payload claims suite `5093 passed` at its 03:05:12Z wall freeze (`studies/git24-wave251-landing-1212.md:171-178`, A) | B (stamp) + M (form) + A (count) | A checker saw the work green no later than the fused stamp; payload freeze precedes the stamp by 532 s | A separate SEEN second; the pytest tail, agent seconds or model of the original note |
| E4 | READY at / sha (hub note) | at 2026-12-13T03:14:04Z (B, fused stamp); sha relayed for only 1 of 22 seats (git39 `0e8d22e7f1be`), not git24 | B + M (absence in brief) | The row was READY at a named relayed second; the gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | That the hub READY note named any particular sha for git24 (NIC in-clone) |
| E5 | READY stanza in payload | branch `burst/t_261213023634efe8a3` correct; own sha deferred ("goes on the row note"); only quoted sha is its subject's landed `f31ebdcf60f0…` (`studies/git24-wave251-landing-1212.md:198`) | A (text M in blob) | The stanza names its own branch and defers honestly instead of quoting a resolving-but-wrong-file sha | That any in-artefact sha carries this row's file — it does not; the carrying squash `7728e49` postdates the stanza |
| E6 | Builder commit | `6c27849c7ff0ce26a75022e0fa41573d57c187fb`, 2026-12-13T03:12:08Z, parent `fead2d08`, 1 file +202; = `remotes/origin/burst/t_261213023634efe8a3` tip (M); 116 s before the fused stamp | M | The pushed bytes existed 116 s before the SEEN+READY relay; a single builder commit, no restate commit | The hub READY second itself (bundle relayed as E3/E4) |
| E7 | Landed squash | `7728e491eb8e2c56c83e51a73cfa79a6399c8c47`, committer 2026-12-13T03:46:18Z, parent `47a08d8` (git41 `47a08d8f…`), 1 file +202, ancestor of HEAD, blob `5281c905` == builder blob == HEAD blob | M | Content main carries; push-floor instant; PASS-EQUIV; the unique landed sha naming this row | The push second; the hub LANDED note's quoted sha (NIC, must equal `7728e49` by E6/E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T03:49:30Z | B (this brief) | Flip instant; squash->done 192 s; position 12 of 22 by done | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 2 subject-side commits in `--all` name the row at audit freeze (1 builder E6 + 1 squash E7; this audit commit `584f336` quotes the id second-hand); no FIX stanza in payload; brief relays no FIX for git24 | M (bounded negative) | First-try CONSISTENCY in clone; no send-back landed; subject had no restate commit (contrast git18/git23/git28, 3-4 commits each, M this run) | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E10 | Branch retention | local `refs/heads/burst/t_261213023634efe8a3` absent (exit 128); remote ref present -> `6c27849` | M | Builder bytes are fetchable in this clone via the remote ref — unlike wave251's 9 unresolved builder shas measured in that clone | When/if branches are pruned elsewhere; that any other clone sees the same ref state |
| E11 | Latency legs | filed->READY 2250 s; READY->squash 1934 s; squash->done 192 s; READY->done 2126 s; filed->done 4376 s (shares 51.42% / 44.19% / 4.39%) | B + D + M | Every priced leg point-valued on labelled clocks; 1934 + 192 = 2126 closes exactly | The split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this row) | done 03:49:30Z -> probes 03:51:09Z (+99 s) and 03:54:02Z (+272 s), OPEN=0 each -> this row filed 03:57:08Z (D) = 458 s after done, 186 s after probe2 | B + D | The fill22b wave was filed 186 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3/E4, E6, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> fused SEEN+READY stamp | 02:36:34Z -> 03:14:04Z | **2250 s = 37m30s** | D (E1 + E4) |
| payload wall freeze -> fused stamp | 03:05:18Z-ish freeze text `03:05:12Z` -> 03:14:04Z | **532 s** | D (A text + E4) |
| builder commit -> fused stamp | 03:12:08Z -> 03:14:04Z | **116 s** | D (E6 + E4) |
| fused stamp -> landed squash | 03:14:04Z -> 03:46:18Z | **1934 s = 32m14s** | D (E4 + E7) |
| squash -> LANDED note | 03:46:18Z -> 03:49:30Z | **192 s = 3m12s** | D (E7 + E8) |
| READY -> LANDED (relayed) | 03:14:04Z -> 03:49:30Z | **2126 s = 35m26s** = 1934 + 192 | D (E4 + E7 + E8) |
| filed -> LANDED (row age) | 02:36:34Z -> 03:49:30Z | **4376 s = 72m56s** | D (E1 + E8) |

The READY point is the relayed fused stamp: the brief gives one SEEN+READY
second per seat, so 2126 s is exact on that relay and an upper bound on the
true READY(only)->done interval if the READY note sat any time after SEEN
inside the same second-posting (`burst/supervisor.py:537-538` posts them in
consecutive statements). Never relabel squash->done (192 s) as READY->LANDED.

## Wave table — wave256 cohort replayed from `main`, joined to the 22 quoted flips

Committer times (M) replayed this run at HEAD `1d13db1c`; `done_at` and READY
stamps (B) from this row's fill22b brief. Landed commit per seat = the ancestor
of HEAD in the 03:40Z-03:48Z window whose subject names the row id (builder
commits on remote refs excluded by ancestor+window; git30's later wave256 audit
commit on a remote ref likewise excluded). Pairs matched by row id in the
subject, never by time proximity. tail = last commit − this commit; dwell =
last commit -> first flip (116 s, shared); flush = this flip − first flip.
Timed denominator 20 of 22: git37 relays SEEN only (03:13:18Z, no READY second),
git4 relays no stamp; git39 is the only seat whose READY sha is relayed.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY (B) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_26121302363561f1b6` | `6d0fb38` | 03:41:50 | 03:48:52 | **422** | 03:12:59 | 2153 | 306 + 116 + 0 |
| 2 | git21 | `t_26121302362995f3c4` | `e0b56c2` | 03:42:18 | 03:48:54 | **396** | 03:13:07 | 2147 | 278 + 116 + 2 |
| 3 | git23 | `t_2612130236322baf43` | `104e79c` | 03:42:40 | 03:48:57 | **377** | 03:13:11 | 2146 | 256 + 116 + 5 |
| 4 | git37 | `t_26121302523735ff0f` | `fc75803` | 03:43:03 | 03:49:00 | **357** | SEEN only | n/p | 233 + 116 + 8 |
| 5 | git18 | `t_261213023624d07444` | `ffa2d2e` | 03:44:11 | 03:49:02 | **291** | 03:13:21 | 2141 | 165 + 116 + 10 |
| 6 | git36 | `t_261213025235a2ebb0` | `d5f850c` | 03:44:35 | 03:49:04 | **269** | 03:13:29 | 2135 | 141 + 116 + 12 |
| 7 | git49 | `t_26121302364470b6be` | `42f1044` | 03:45:20 | 03:49:09 | **229** | 03:13:29 | 2140 | 96 + 116 + 17 |
| 8 | git30 | `t_261213023640935da3` | `3a6e73d` | 03:45:39 | 03:49:11 | **212** | 03:13:31 | 2140 | 77 + 116 + 19 |
| 9 | git31 | `t_26121302523165c897` | `86cff6c` | 03:45:53 | 03:49:13 | **200** | 03:13:44 | 2129 | 63 + 116 + 21 |
| 10 | git39 | `t_2612130252406aa782` | `ab08292` | 03:46:02 | 03:49:18 | **196** | 03:13:47 | 2131 | 54 + 116 + 26 |
| 11 | git41 | `t_26121302524357d880` | `47a08d8` | 03:46:10 | 03:49:23 | **193** | 03:13:49 | 2134 | 46 + 116 + 31 |
| 12 | git24 **(subject)** | `t_261213023634efe8a3` | `7728e49` | 03:46:18 | 03:49:30 | **192** | 03:14:04 | 2126 | 38 + 116 + 38 |
| 13 | git48 | `t_261213025253b310fa` | `3c6f9f4` | 03:46:23 | 03:49:35 | **192** | 03:14:05 | 2130 | 33 + 116 + 43 |
| 14 | git43 | `t_261213025245938eb0` | `aaabd3f` | 03:46:27 | 03:49:38 | **191** | 03:14:57 | 2081 | 29 + 116 + 46 |
| 15 | git25 | `t_261213022409251381` | `72991bd` | 03:46:32 | 03:49:41 | **189** | 03:15:06 | 2075 | 24 + 116 + 49 |
| 16 | git28 | `t_26121302363768d33d` | `21480f4` | 03:46:35 | 03:49:46 | **191** | 03:15:25 | 2061 | 21 + 116 + 54 |
| 17 | git34 | `t_261213025234bef7b2` | `6cdef9b` | 03:46:37 | 03:49:49 | **192** | 03:16:49 | 1980 | 19 + 116 + 57 |
| 18 | git44 | `t_261213025247e1fada` | `f1fac98` | 03:46:40 | 03:49:51 | **191** | 03:19:02 | 1849 | 16 + 116 + 59 |
| 19 | git22 | `t_2612130236304f10c9` | `d0a3d95` | 03:46:42 | 03:49:54 | **192** | 03:19:35 | 1819 | 14 + 116 + 62 |
| 20 | git7 | `t_2612130210274fc7e0` | `8a83fa5` | 03:46:47 | 03:49:58 | **191** | 03:20:59 | 1739 | 9 + 116 + 66 |
| 21 | git11 | `t_2612130236131adfce` | `4697ed7` | 03:46:52 | 03:50:06 | **194** | 03:22:49 | 1637 | 4 + 116 + 74 |
| 22 | git4 | `t_2612130316211fa328` | `c4dedcc` | 03:46:56 | 03:50:09 | **193** | n/p | n/p | 0 + 116 + 77 |

Derived wave numbers (all stdlib, recomputed this run): commit span **306 s**
(03:41:50Z-03:46:56Z), done span **77 s** (03:48:52Z-03:50:09Z), dwell **116 s**;
quoted lags n = 22, min 189 s, max 422 s, mean 238.6 s, median 193.5 s; commit
order == done order **22/22**, seat for seat. Timed (n = 20): READY span **590 s**
(03:12:59Z git26 -> 03:22:49Z git11; git36/git49 tie at 03:13:29Z), timed done
span **74 s**, span difference **-516 s**; READY->done min 1637 s, max 2153 s,
median 2129.5 s, mean 2044.7 s; timed READY order == done order with **0
inversions in 190 pairs**. Lags by commit order: 422, 396, 377, 357, 291, 269,
229, 212, 200, 196, 193, 192, 192, 191, 189, then 191, 192, 191, 192, 191, 194,
193 — strictly falling for 15 positions, then four increases (+2, +1, +1, +3)
inside a 189-194 s band as commit gaps shrink to 2-5 s. Every lag decomposes
exactly as tail+dwell+flush (assert-checked this run for all 22). The subject
sits 11th by READY and 11th by done among timed seats (12th done overall, after
untimed git37), and its 192 s lag is the exact middle of the tail jitter.

## Findings

**F1 — PASS-EQUIV holds at builder==landed==HEAD.** Squash `7728e491` is in
`--all` exactly once for this row, ancestor of HEAD, 1 file +202, parent
`47a08d8` (git41). Blob `5281c9059cfa40fe87fc8e661ae6385434c327c0` for
`studies/git24-wave251-landing-1212.md` is identical at builder `6c27849`,
squash `7728e49`, and HEAD (M this run, `git rev-parse`): the lander carried
the pushed bytes intact, no restatement needed.

**F2 — The priced leg is still the smaller leg, barely.** READY->done 2126 s
is 48.6% of filing->done 4376 s; filed->READY 2250 s is 51.4% (E11). Wave251's
audited row split 1129 s filed->stamp of 2228 s (50.7%) — the pre-READY share
is a coin-flip stable property of this seat chain, not a wait improvement.
Quoting either leg alone hides half the row; quote both, in seconds (Rule 4).

**F3 — Both orders are exact; the subject's lag is position, not speed.**
Commit order == done order 22/22 and timed READY order == done order 0/190
inversions. git24 READY'd 11th of 20 timed and flipped 11th timed (12th
overall): its READY->done 2126 s sits 3.5 s below the timed median 2129.5 s
because the 590 s READY span compressed into a 74 s done span (span difference
-516 s). Any per-seat speed ranking inside this wave ranks READY time.

**F4 — Lag monotonicity breaks in the dense tail — a new wave256 fact.**
Wave251 lags fell monotonically 213->172 s across all 22. Wave256 falls
422->189 s for 15 positions, then jitters 189-194 s with four increases, as
commit gaps shrink from 19-68 s (positions 1-9) to 2-5 s (positions 13-22).
The flip window (77 s) is now shorter than the commit spans of both clusters,
so tail lags are window arithmetic plus per-flip jitter of 1-3 s. Ranking the
last seven seats by lag (189-194 s) would rank noise; say so before ranking.

**F5 — The stanza still defers, the scan still does not exist, but the builder
object resolves here — grading is clone-relative.** Payload `:198` defers its
own sha to the row note, quoting only `f31ebdcf60f0…` (its subject's landed
sha, which carries `studies/git24-wave247-landing-1212.md`, not this file).
This is the same honest-deferral form wave251 graded, and the test it ranked
first has still not been built: a grep this run over `tests/`, `tools/`,
`superleader/`, `burst/` for `resolve-and-carry|cat-file -e` finds only one
unrelated `cat-file -e` use (`tests/test_own_fill12_journey_1210.py:66`) — no
stanza-carry scan. New this wave: the subject's builder commit resolves in
this clone via `remotes/origin/burst/t_261213023634efe8a3` -> `6c27849` (E10),
whereas wave251 measured 9 builder shas unresolved in its clone. A
resolve-and-carry verdict therefore depends on which refs were fetched; any
future scan must state fetch state before grading a sha unresolved.

**F6 — First-try is a bounded negative, and the bound is stronger here.**
Exactly 2 subject-side commits name the row in `--all` at audit freeze (this
audit commit quotes the id second-hand): one builder commit (blob-identical
to the squash, F1) and the squash. No restate commit (contrast git18, git23,
git28, git31, git43, git48 in this cohort, each with builder restate commits
before READY, M this run) and no FIX stanza in the payload. Restates before
READY are evidence-shape improvements, not send-backs; the gate holds only on
FIX-after-READY (`superleader/land_gate.py:110` `decide()`). Grade: "FIX
rounds: none in evidence; pre-READY interior NIC" (E2/E9) — never bare
"first-try" for the hub chain.

**F7 — Relay completeness regressed: 1 sha of 22, 20 timed of 22.** Wave255
relayed 2 READY shas of 23; wave256 relays 1 of 22 (git39 `0e8d22e7f1be`),
with git4 carrying no READY stamp and git37 SEEN-only. The lander
demonstrably holds every sha (E7 uniqueness per row) and every second (the
wave table above pairs all 22), so full relay is a brief-format change. Until
then every wave audit grades at least one seat's E4 on payload text alone
(subject here: deferral, E5) and quotes a 20-of-22 denominator by construction.

**F8 — Zero confirmed twice, refilled in 186 s.** Probes 03:51:09Z (+99 s
after subject done) and 03:54:02Z (+272 s) both read OPEN=0 for the identical
zero-set; this fill22b row was filed 03:57:08Z, 186 s after probe2. Same
recovery unit as wave251/wave255: sweep, two probes, one ordered refill batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a
misreading of this wave's numbers), replayability (a second reader derives the
same numbers from labelled clocks), cost (5 = a habit the fleet already has),
and no invented data (NIC named where clocks miss).

1. **Quote both span denominators and orders before any wave256 lag ranking:
   timed READY span 590 s -> timed done span 74 s = -516 s on 20 of 22 seats
   (git4 unstamped, git37 SEEN-only, named), 0 READY->done inversions in 190
   pairs, commit order == done order 22/22 — and flag that lags are monotonic
   only for positions 1-15 (422->189 s), jittering 189-194 s thereafter. The
   subject's 2126 s (11th READY -> 11th timed done, median 2129.5 s) is
   position arithmetic; the last seven lags must never be ranked.**
2. **Build the post-land stanza-carry scan — and make it state clone fetch
   state first.** File it as a build row in the same act as this ranking (the
   wave251 winner lesson, a fourth consecutive git24 naming with no in-tree
   test found this run). Accept only a quoted sha that resolves in-clone and
   carries that row's file, or the unique landed squash naming the row id
   (subject passes via `7728e49` carrying the wave251 file, M);
   fail deferrals-without-lander-stamp and HEAD-at-freeze quotes; and record
   whether remote refs were fetched, because this clone resolves `6c27849`
   via `remotes/origin/burst/…` where wave251's clone resolved 9 builder shas
   to nothing (F5).
3. **Relay the READY sha with the READY second — and a second (or stated none)
   — for every seat in every fill brief.** This wave relayed 1 sha of 22
   (git39) against wave255's 2 of 23: completeness regressed while the lander
   held both (F7). The relay is a brief-format change, not new measurement.
4. **Report the three legs in seconds with shares — filed->READY 2250 s
   (51.4%), READY->squash 1934 s, squash->done 192 s of filing->done 4376 s —
   and never relabel squash->done as READY->LANDED.** The pre-READY share is
   stable across this seat's chain (50.7% wave251 subject, 51.4% here), so the
   seconds, not the share, are the signal.
5. **Keep first-try in bounded form ("FIX rounds: none in evidence" + interior
   NIC) and the payload-header/branch grep before READY.** The subject is
   clean on both (E5/E6/E9: correct branch, one builder commit, blob-equal
   squash), but the gate reads hub notes, never payload text
   (`superleader/land_gate.py:110` `decide()`), so this stays seat discipline
   until Rule 2 exists as code.

**Winner: rule 1 first — denominators, spans and the two exact orders (plus the
tail-jitter flag) before any wave256 lag is quoted**, because at 0 inversions
the 2153 s -> 1637 s READY->done fall is READY-time arithmetic and the
subject's 2126 s means nothing until that is said; and because this wave adds
the monotonicity break (15 falls, then 189-194 s jitter) that forbids ranking
the dense tail at all. Rule 2 is the build the last four git24 cuts ranked
without filing; Rule 3 is the cheapest format fix in the table.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief (row `t_261213035708740a4f`): 22-seat wave256 allocation; subject done 03:49:30Z, SEEN+READY 03:14:04Z; git39 READY sha `0e8d22e7f1be` relayed (only sha); git37 SEEN-only 03:13:18Z; git4 no stamp; probes 03:51:09Z + 03:54:02Z OPEN=0; scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E1-E4, E8, E12, wave table, F7, F8 |
| S2 | Git replay this run at HEAD `1d13db1c`: builder `6c27849` (03:12:08Z, parent `fead2d08`) and squash `7728e49` (03:46:18Z, parent `47a08d8`), both 1 file +202, blob `5281c905` equal at builder/squash/HEAD, ancestor exit 0, exactly 2 commits in `--all` name the row, remote ref -> `6c27849`, local ref absent; all 22 landed commits paired by row id, commit order == done order 22/22 | 2026-12-13 | tool (60d) | E6, E7, E9, E10, F1, F5, F6, wave table |
| S3 | Subject payload (landed blob) `studies/git24-wave251-landing-1212.md`: header `:5`, wall freeze 03:05:12Z and suite claim `5093 passed` (`:171-178`), deferring READY stanza (`:198`), its own ranked stanza lesson (`:119-131`) | 2026-12-13 | tool (60d) | E3, E5, F2, F5 |
| S4 | Same-seat predecessor chain `studies/git24-wave251-landing-1212.md` (2026-12-13) and `studies/git24-wave247-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, monotonic-lag form wave256 breaks, 0-of-19 stanza hygiene scan | 2026-12-13 | tool (60d) | Method, F4, F5, rules 1-2 |
| S5 | Wave255 sibling audits `studies/git17-wave255-landing-1212.md`, `studies/git42-wave255-landing-1212.md`, `studies/git16-wave255-landing-1212.md` (study date 2026-12-13): point-valued legs, both span denominators, sha-relay completeness 2 of 23 | 2026-12-13 | tool (60d) | F3, F7, rule 1, rule 3 |
| S6 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | F2, legs |
| S7 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E9, F6 |
| S8 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E7, F5 |
| S9 | `studies/builder-landing-lessons-1210.md` (Date: 2026-12-10, seat git21): lander rounds and restatement shape | 2026-12-10 | method (2y) | F6 |
| S10 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E7, E8 |
| S11 | Code, re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-13 | tool (60d) | E3, E4, F6, tiers, CHECK |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at
the 2026-12-13 reference (oldest 2026-12-10). Proven math (any age, not
counted): every duration, span, lag, tail/dwell/flush sum, median, mean,
inversion count and share above (stdlib `datetime`, recomputed this run).

## Risks

- The READY point is a fused SEEN+READY relay (B): true READY-only ->done is
  <= 2126 s, equality only if READY sat at the stamp second. Same-second
  posting (`burst/supervisor.py:537-538`) makes the gap tiny but unprovable
  in-clone; hub note seconds are NIC (`burst/supervisor.py:102` drops `at`).
- Commit->done (192 s) and READY->squash (1934 s) have different owners
  (lander drain vs READY-to-push wait); pooling them relabels one as the other.
- Clone-relative stanza grading (F5): this clone resolves the subject builder
  via its remote ref; another clone at another fetch state may not. Absence of
  a local branch ref proves only this clone's ref state at this freeze.
- First-try is a bounded negative; a hub FIX with no new commit is invisible.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Cohort hygiene beyond the subject (F5 quote checks, restate counts in F6)
  is measured only where stated; the 21 study payloads were not re-scanned
  stanza-by-stanza this run, and git4's SL-PLAN landing (`c4dedcc`, 2
  `docs/next_rows/` files, M) is graded non-study, never assumed.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave256-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213023634efe8a3 --oneline` (subject
  lines: builder + squash, plus this audit commit quoting the id); `git rev-parse 7728e49:studies/git24-wave251-landing-1212.md`
  == `git rev-parse 6c27849:studies/git24-wave251-landing-1212.md` == HEAD blob;
  `git cat-file -e 7728e49:studies/git24-wave251-landing-1212.md` (exit 0);
  `git rev-parse remotes/origin/burst/t_261213023634efe8a3` -> `6c27849…`

## CHECK output

Measured by the checker sub-agent this run at HEAD
`584f336c2f16c4506fdc9908dc7dfcb521fa269b` (freeze `date -u`
2026-12-13T04:07:41Z), verdict 5/5 PASS; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave256-landing-1212.md
33

$ python3 tools/study_freshness_check.py studies/git24-wave256-landing-1212.md
studies/git24-wave256-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 189.10s (0:03:09)
(exit 0)

$ git log --all --grep=t_261213023634efe8a3 --oneline
584f336 t_261213035708740a4f: study git24-wave256-landing-1212 (fill22b audit of fill22 row t_261213023634efe8a3 landing)
7728e49 SL-GOAL study git24-wave251-landing-1212 [fill22] (burst agent git24, row t_261213023634efe8a3)
6c27849 t_261213023634efe8a3: study git24-wave251-landing-1212 (fill22 audit of row t_2612130152060a681e)
(3 lines: the 2 subject commits + this audit commit quoting the id, E9)

$ git rev-parse 7728e49:studies/git24-wave251-landing-1212.md 6c27849:studies/git24-wave251-landing-1212.md HEAD:studies/git24-wave251-landing-1212.md
5281c9059cfa40fe87fc8e661ae6385434c327c0
5281c9059cfa40fe87fc8e661ae6385434c327c0
5281c9059cfa40fe87fc8e661ae6385434c327c0

$ git cat-file -e 7728e49:studies/git24-wave251-landing-1212.md ; echo exit=$?
exit=0

$ git rev-parse remotes/origin/burst/t_261213023634efe8a3
6c27849c7ff0ce26a75022e0fa41573d57c187fb

$ git status --porcelain
(empty, exit 0)
```

## READY

READY: branch `burst/t_261213035708740a4f`; sha
`584f336c2f16c4506fdc9908dc7dfcb521fa269b` — the commit that first added this
file alone (one file, 390 insertions at first add). CHECK output: brief CHECK
**33** >= 5 required; freshness exit 0 `dated=21 oldest=2026-12-10
reference=2026-12-13`; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0). This second commit restates that sha with the measured outputs
(Done-when 3). Subject landed sha `7728e491eb8e2c56c83e51a73cfa79a6399c8c47`
(git-measured, ancestor of HEAD, blob-equal builder==landed==HEAD). The
pre-existing harness `opencode.json` modification was restored uncommitted
and is not staged.

## FILES

studies/git24-wave256-landing-1212.md (new — this row's only changed file)
