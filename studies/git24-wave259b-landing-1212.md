# git24 wave259b landing 1212: subject row t_261213035708740a4f — SEEN+READY 04:14:44Z, squash 13179f8 04:43:37Z, done 04:47:25Z — READY->done 1961 s (1733+228), 8th done of 10 (8th of 9 timed), commit order == done order 10/10, timed READY order == done order (0 of 36 inversions), lags rise 360->378 then fall to 179, filed->READY 1056 s (35.0% of filed->done), landed blob == HEAD blob but builder object unresolved in this clone, stanza now quotes its own sha yet no in-tree stanza scan found

Study date: 2026-12-13
Seat: git24 · Audited row: t_261213035708740a4f (SL-GOAL fill22b study row; its
payload is `studies/git24-wave256-landing-1212.md`) · This (fill10b) row:
t_261213045456e8f5b1
Slug: `git24-wave259b-landing-1212.md` · File:
`studies/git24-wave259b-landing-1212.md`
Vehicle landed by the audited row: `studies/git24-wave256-landing-1212.md`
(squash `13179f8be3897335d1c5068ffac932046a11fefb`, 1 file +426 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git24-wave259b-landing-1212.md` -> ABSENT before this row's
first write (measured this run); no `*wave259*` file exists in `studies/`;
`git log --all --oneline -- studies/git24-wave259b-landing-1212.md` -> no
lines. No row landed this slug first, so nothing is stood down and this file
is written.

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T03:57:08Z (D, row-id decode
  `t_261213035708740a4f`: digits `261213035708`).
- Subject payload checker freeze at its builder HEAD `584f336c`:
  2026-12-13T04:07:41Z (P, quoted in its payload `:374-376`); the builder
  commit instant itself is NIC in this clone (E6).
- Fused SEEN+READY stamp: 2026-12-13T04:14:44Z (B, this row's fill10b brief).
- Landed squash `13179f8`: committer 2026-12-12T23:43:37-05:00 =
  2026-12-13T04:43:37Z (M), parent `42174df8` (git25).
- Tranche-2 squash window: 2026-12-13T04:40:41Z-04:44:37Z (M, 10 squashes,
  see wave table); hub flip window 2026-12-13T04:46:41Z-04:47:36Z (B, 10
  quoted `done_at` seconds); subject hub done 2026-12-13T04:47:25Z (B).
- Leader zero-open probes: 2026-12-13T04:50:16Z and 04:52:22Z, OPEN=0 each,
  identical zero-set (B, this row's brief); scoped landed >=1239 (cycle259, B).
- This study row filed: 2026-12-13T04:54:56Z (D, decode
  `t_261213045456e8f5b1`).
- This worktree: branch `burst/t_261213045456e8f5b1` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (M); wall-clock freeze
  2026-12-13T05:05:35Z (`date -u`, read this run before the first write). The
  slug keeps the fleet day `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/blob
ids, `grep`). **B** = brief-relayed hub clock (no live board read is claimed;
hub note instants are not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC) or stdlib `datetime` subtraction on labelled
clocks. **P** = quoted by a landed file in this clone. **A** = in-artefact
text (text is M; the instant/claim it states is agent-stated). **NIC** = not
in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run;
`tools/` holds only `study_freshness_check.py`), so this 5-part note ships
in-file, the house substitute recorded at
`studies/git24-wave256-landing-1212.md:49-52`.

- **ASKS:** audit seat git24's just-landed row `t_261213035708740a4f`
  (fill22b, done 2026-12-13T04:47:25Z in the tranche-2 sweep that zeroed 10
  seats; probes 04:50:16Z + 04:52:22Z OPEN=0): its note chain (claim/
  BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX
  rounds, its place in the tranche, >=5 dated sources, ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- **BEST:** extend this seat's own audit chain (wave251 -> wave256 -> this
  file) rather than rebuilding, reusing its tier discipline, fused-stamp
  caveat and tail+dwell+flush decomposition. New here: (a) this is tranche 2
  of the wave256 payload cohort — squashes 04:40:41Z-04:44:37Z after a 798 s
  gap from tranche 1's last commit, hub flips 04:46:41Z-04:47:36Z with no new
  commits in between in-clone; (b) the payload stanza DOES quote its own
  builder sha (`584f336c`, its `:413-415`), unlike its subject's deferral —
  but that object does not resolve in this clone, so builder==landed blob
  equality is NIC here and the graded verdict flips with fetch state;
  (c) timed denominator is 9 of 10 (git37 relays SEEN only) and this brief
  relays 0 READY shas of 10.
- **DATA:** (a) brief clocks (B): filing decode, SEEN+READY 04:14:44Z, done
  04:47:25Z, 10 allocations (9 READY stamps, git37 SEEN-only 04:29:14Z, 0
  READY shas relayed), probes, scoped landed >=1239 cycle259; (b) measured
  in this clone (M): squash `13179f8` 04:43:37Z, 1 file +426, blob
  `98316f6c` == HEAD blob, ancestor of HEAD, exactly 1 commit in `--all`
  names the row (the squash), builder `584f336c` unresolved (`cat-file -e`
  exit 1), no
  local or remote burst ref for the row; all 10 tranche-2 squashes paired by
  row id in first-parent order; (c) stdlib `datetime` arithmetic recomputed
  this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash (ancestor,
  parent, diff, blob at squash vs HEAD, builder resolution negative, ref
  state); (3) evidence table tiered per leg, interior claim/mirror/pulse
  censored NIC; (4) tranche table for all 10 (commit order, lag decomposition
  tail+dwell+flush, READY spans on the 9 timed); (5) latency decomposition
  filed->READY / READY->squash / squash->done; (6) first-try bounded
  negative; (7) >=5 dated sources; (8) ranked lessons; (9) CHECK via checker
  sub-agent, freshness, full suite; (10) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK;
  evidence table carries row ids + timestamps + LANDED sha `13179f8b` with
  freeze times; legs point-valued on the relayed stamp with its fusion caveat
  in Risks; tranche table 10/10 with every lag decomposed as
  tail+dwell+flush; first-try a bounded negative; ranked conclusion winner
  first; `git status` shows only this studies file added (pre-existing
  harness `opencode.json` edit restored uncommitted, never staged); full
  suite green.

## Question

Seat git24's fill22b row `t_261213035708740a4f` — the row that wrote
`studies/git24-wave256-landing-1212.md`, itself the audit of wave251 row
`t_261213023634efe8a3`'s landing — posted SEEN+READY at 2026-12-13T04:14:44Z
and flipped done at 2026-12-13T04:47:25Z, 8th of 10 done in the tranche-2
sweep (8th READY of 9 timed). What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the
fleet do first?

Answer: READY->done is 1961 s (32m41s) on the relayed stamp, decomposing
exactly as READY->squash 1733 s + squash->done 228 s; filed->READY is 1056 s,
35.0% of the 3017 s filing->done — the pre-READY share inverted versus the
wave256 subject (51.4%), so READY->done is now the larger leg (65.0%). The
tranche drained in exact order twice over again: commit order == done order
10/10, timed READY order == done order 0/36 inversions. But lags are not
monotonic here: they rise 360->378 s over the first three commits, cluster
352-378 s for positions 1-6, then fall 299->179 s — tail arithmetic, not
speed. First-try is a bounded negative (payload self-reports a first-add
commit plus a checking restate; no FIX stanza; builder object NIC in this
clone). The stanza fixed the wave251 deferral — it quotes its own builder
sha — yet that sha resolves nowhere in this clone, and still no in-tree
stanza scan exists: the fifth consecutive git24 cut ranking that scan.

## Evidence table — subject row `t_261213035708740a4f`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T03:57:08Z | D (decode `t_261213035708740a4f`) | Filing instant; filed->done age 3017 s | When git24 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; no second relayed in this brief for git24 | NIC | The seat took the row between filing and the payload checker freeze, by construction | Any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); brief relays fused "SEEN+READY 04:14:44Z". Payload checker claims suite `5093 passed, 4 skipped, 312 xfailed` at its 04:07:41Z freeze (`studies/git24-wave256-landing-1212.md:374-388`, A) | B (stamp) + M (form) + A (count) | A checker saw the work green no later than the fused stamp; payload freeze precedes the stamp by 423 s | A separate SEEN second; the pytest tail, agent seconds or model of the original note |
| E4 | READY at / sha (hub note) | at 2026-12-13T04:14:44Z (B, fused stamp); sha relayed for 0 of 10 seats in this brief, not git24 | B + M (absence in brief) | The row was READY at a named relayed second; the gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | That the hub READY note named any particular sha for git24 (NIC in-clone) |
| E5 | READY stanza in payload | branch `burst/t_261213035708740a4f` correct; own sha quoted: first-add commit `584f336c2f16c4506fdc9908dc7dfcb521fa269b`, 390 insertions at first add, second commit restates it with measured outputs (`studies/git24-wave256-landing-1212.md:413-422`) | A (text M in blob) | The stanza names its own branch and carries a self-sha, unlike its subject's deferral | That the quoted sha resolves or carries this file in *this* clone — it does not resolve here (E6) |
| E6 | Builder commit(s) | quoted sha `584f336c…` (P, E5); payload checker freeze at that HEAD 2026-12-13T04:07:41Z (P, `:374-376`), so filed->builder <= 633 s and builder->READY >= 423 s; `git cat-file -e 584f336c…` -> exit 1 (unresolved; `-p` form exit 128); local `refs/heads/burst/t_261213035708740a4f` absent, remote ref absent (M) | P + M (negative) | The pushed bytes existed by 04:07:41Z; the builder object is unfetchable in this clone at this fetch state | The builder commit instant; builder==landed blob equality (NIC here, F1) |
| E7 | Landed squash | `13179f8be3897335d1c5068ffac932046a11fefb`, committer 2026-12-13T04:43:37Z, parent `42174df8` (git25 `42174df8…`), 1 file +426, ancestor of HEAD, blob `98316f6c` == HEAD blob | M | Content main carries; push-floor instant; the unique landed sha naming this row | The push second; the hub LANDED note's quoted sha (NIC, must equal `13179f8` by E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T04:47:25Z | B (this brief) | Flip instant; squash->done 228 s; position 8 of 10 by done | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E7; builder objects NIC, E6); payload self-reports 2 builder commits (first-add + restate, E5); no FIX stanza in payload; brief relays no FIX for git24 | M + A (bounded negative) | FIX-rounds none in evidence; the restate was evidence-shape (CHECK output), not a send-back, per payload text | A hub FIX with no new commit, or a failed pre-READY attempt leaving no trace |
| E10 | Branch retention | local and remote `burst/t_261213035708740a4f` refs both absent (exit 128, M); HEAD is `aa0879d1` (git37 squash 04:44:37Z) | M | Builder bytes are NOT fetchable in this clone — opposite fetch state to the wave256 subject, whose builder resolved via its remote ref | When/if branches were pruned elsewhere; that any other clone sees the same ref state |
| E11 | Latency legs | filed->READY 1056 s; READY->squash 1733 s; squash->done 228 s; READY->done 1961 s; filed->done 3017 s (shares 35.00% / 57.44% / 7.56%) | B + D + M | Every priced leg point-valued on labelled clocks; 1733 + 228 = 1961 closes exactly | The split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this row) | done 04:47:25Z -> probes 04:50:16Z (+171 s) and 04:52:22Z (+297 s), OPEN=0 each -> this row filed 04:54:56Z (D) = 451 s after done, 154 s after probe2 | B + D | The fill10b wave was filed 154 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3/E4, E6, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> builder (bounded) | 03:57:08Z -> by 04:07:41Z (payload checker freeze, P) | **<= 633 s** | D (E1 + E6) |
| builder -> fused SEEN+READY stamp (bounded) | by 04:07:41Z -> 04:14:44Z | **>= 423 s** | D (E6 + E4) |
| filed -> fused SEEN+READY stamp | 03:57:08Z -> 04:14:44Z | **1056 s = 17m36s** | D (E1 + E4) |
| payload wall freeze -> fused stamp | `04:07:41Z` checker freeze text -> 04:14:44Z | **423 s** (lower bound on builder->stamp) | D (A text + E4) |
| fused stamp -> landed squash | 04:14:44Z -> 04:43:37Z | **1733 s = 28m53s** | D (E4 + E7) |
| squash -> LANDED note | 04:43:37Z -> 04:47:25Z | **228 s = 3m48s** | D (E7 + E8) |
| READY -> LANDED (relayed) | 04:14:44Z -> 04:47:25Z | **1961 s = 32m41s** = 1733 + 228 | D (E4 + E7 + E8) |
| filed -> LANDED (row age) | 03:57:08Z -> 04:47:25Z | **3017 s = 50m17s** | D (E1 + E8) |

The READY point is the relayed fused stamp: the brief gives one SEEN+READY
second per seat, so 1961 s is exact on that relay and an upper bound on the
true READY(only)->done interval if the READY note sat any time after SEEN
inside the same second-posting (`burst/supervisor.py:537-538` posts them in
consecutive statements). Never relabel squash->done (228 s) as READY->LANDED.

## Tranche table — fill22b tranche 2 replayed from `main`, joined to the 10 quoted flips

Committer times (M) replayed this run at HEAD `aa0879d1`; `done_at` and READY
stamps (B) from this row's fill10b brief. Landed commit per seat = the
first-parent ancestor of HEAD in the tranche-2 window whose subject names
the row id. Pairs matched by row id in the subject, never by time proximity.
tail = last commit − this commit; dwell = last commit -> first flip (124 s,
shared); flush = this flip − first flip. Timed denominator 9 of 10: git37
relays SEEN only (04:29:14Z, no READY second); this brief relays 0 READY shas
of 10.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY (B) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git43 | `t_261213035726d1f810` | `ead2a1a` | 04:40:41 | 04:46:41 | **360** | 04:11:51 | 2090 | 236 + 124 + 0 |
| 2 | git30 | `t_261213035714572102` | `543a9bb` | 04:40:45 | 04:46:59 | **374** | 04:12:25 | 2074 | 232 + 124 + 18 |
| 3 | git23 | `t_261213035706fb10b3` | `3616340` | 04:40:50 | 04:47:08 | **378** | 04:12:47 | 2061 | 227 + 124 + 27 |
| 4 | git28 | `t_261213035713991420` | `09e984b` | 04:40:54 | 04:47:12 | **378** | 04:12:50 | 2062 | 223 + 124 + 31 |
| 5 | git48 | `t_261213035730f63463` | `281a96d` | 04:41:05 | 04:47:15 | **370** | 04:13:04 | 2051 | 212 + 124 + 34 |
| 6 | git34 | `t_261213035718eff021` | `eb9bf0c` | 04:41:26 | 04:47:18 | **352** | 04:13:05 | 2053 | 191 + 124 + 37 |
| 7 | git25 | `t_2612130357106f483c` | `42174df` | 04:42:22 | 04:47:21 | **299** | 04:13:28 | 2033 | 135 + 124 + 40 |
| 8 | git24 **(subject)** | `t_261213035708740a4f` | `13179f8` | 04:43:37 | 04:47:25 | **228** | 04:14:44 | 1961 | 60 + 124 + 44 |
| 9 | git26 | `t_261213035711445552` | `85455dd` | 04:44:12 | 04:47:32 | **200** | 04:15:49 | 1903 | 25 + 124 + 51 |
| 10 | git37 | `t_261213035721e7ad6a` | `aa0879d` | 04:44:37 | 04:47:36 | **179** | SEEN only | n/p | 0 + 124 + 55 |

Derived tranche numbers (all stdlib, recomputed this run): commit span
**236 s** (04:40:41Z-04:44:37Z), done span **55 s** (04:46:41Z-04:47:36Z),
dwell **124 s**; quoted lags n = 10, min 179 s, max 378 s, mean 311.8 s,
median 356.0 s; commit order == done order **10/10**, seat for seat. Timed
(n = 9): READY span **238 s** (04:11:51Z git43 -> 04:15:49Z git26), timed
done span **51 s** (04:46:41Z-04:47:32Z), span difference **-187 s**;
READY->done min 1903 s, max 2090 s, median 2053 s, mean 2032.0 s; timed
READY order == done order with **0 inversions in 36 pairs**. Lags by commit
order: 360, 374, 378, 378, 370, 352, 299, 228, 200, 179 — a +18 s rise over
the first three positions, a 352-378 s cluster for positions 1-6, then a fall
to 179 s as tail shrinks. Every lag decomposes exactly as tail+dwell+flush
(recomputed this run for all 10). Tranche gap: tranche 1's last commit
`d113644` at 04:27:23Z -> tranche 2's first at 04:40:41Z = **798 s** — two
lander passes, and no in-clone commits exist between the last squash
(04:44:37Z, HEAD) and the flip window, so the 04:46:41Z-04:47:36Z flips are
hub events on already-pushed commits. The subject sits 8th by READY and 8th
by done among timed seats (8th done overall too), and its 228 s lag embeds
exactly 60 s of tail.

## Findings

**F1 — PASS-EQUIV is only half-provable in this clone.** Squash `13179f8` is
in `--all` exactly once for this row, ancestor of HEAD, 1 file +426, parent
`42174df8` (git25). Blob `98316f6cc7932d5cf1d1573bf3757daa5edbc99d` for
`studies/git24-wave256-landing-1212.md` is identical at squash and HEAD (M
this run): the landed bytes are what main carries. But the builder object
`584f336c` quoted by the payload stanza (E5) is a bad object here (E6), so
builder==landed equality — the leg the wave256 subject proved — is NIC in
this clone. Grade "landed==HEAD proven; builder leg NIC", never full
PASS-EQUIV.

**F2 — The priced leg is now the larger leg.** READY->done 1961 s is 65.0% of
filing->done 3017 s; filed->READY 1056 s is 35.0% (E11), inverting the
wave256 subject's 51.4% pre-READY share. The two cuts of this same seat
chain therefore do not share a stable share: quote both legs in seconds,
never a share borrowed from the previous cut.

**F3 — Both orders are exact again; the subject's number is position.** Commit
order == done order 10/10 and timed READY order == done order 0/36
inversions. git24 READY'd 8th of 9 timed and flipped 8th timed and overall:
its READY->done 1961 s sits 92 s below the timed median 2053 s because the
238 s READY span compressed into a 51 s timed done span (span difference
-187 s). Any per-seat speed ranking inside this tranche ranks READY time.

**F4 — Lags rise at the head here — monotonicity was never a law.** Wave251
lags fell monotonically; wave256 fell for 15 positions then jittered; this
tranche rises 360->374->378 s before falling. The decomposition explains it:
head lags are dominated by tail (236/232/227 s) plus the shared 124 s dwell,
so a 4-5 s commit gap against an 18 s flush gap makes position 2's lag exceed
position 1's. Ranking head-cluster lags (352-378 s, positions 1-6) ranks
tail arithmetic plus flip jitter; say so before ranking.

**F5 — The stanza fixed its deferral; resolution flipped with fetch state.**
The payload stanza quotes its own first-add sha and branch correctly (E5) —
the honest form wave251's payload lacked. Yet in this clone that sha is a
bad object and neither ref exists (E6/E10), where the wave256 subject's
builder resolved via `remotes/origin/burst/…`. A resolve-and-carry verdict
is therefore clone-relative in both directions now, and the scan ranked
first by four consecutive git24 cuts still does not exist: a grep this run
over `tools/`, `superleader/`, `tests/`, `burst/` for `resolve-and-carry`
finds nothing and for `stanza` finds nothing (M). Any future scan must state
fetch state before grading a sha unresolved.

**F6 — First-try is a bounded negative, and the bound is weaker here.** In
`--all` exactly 1 commit names the row (the squash): the two builder commits
the payload self-reports (first-add + CHECK restate, E5) are NIC in-clone,
and no FIX stanza addresses this row. Restates before READY are
evidence-shape improvements, not send-backs; the gate holds only on
FIX-after-READY (`superleader/land_gate.py:110` `decide()`). Grade: "FIX
rounds: none in evidence; pre-READY interior NIC" (E2/E9) — never bare
"first-try" for the hub chain.

**F7 — Relay completeness fell to zero shas.** This brief relays 0 READY shas
of 10 and 9 READY stamps of 10 (git37 SEEN-only), against wave256's 1 sha of
22 and 20 stamps of 22. The lander demonstrably holds every sha (E7
uniqueness per row) and every second (the tranche table pairs all 10), so
full relay is a brief-format change. Until then every tranche audit grades
at least one seat's E4 on payload text alone and quotes a 9-of-10 denominator
by construction.

**F8 — Zero confirmed twice, refilled in 154 s.** Probes 04:50:16Z (+171 s
after subject done) and 04:52:22Z (+297 s) both read OPEN=0 for the identical
zero-set; this fill10b row was filed 04:54:56Z, 154 s after probe2. Same
recovery unit as wave251/wave256: sweep, two probes, one ordered refill
batch — now twice within one cohort's two lander passes (798 s apart).

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a
misreading of this tranche's numbers), replayability (a second reader derives
the same numbers from labelled clocks), cost (5 = a habit the fleet already
has), and no invented data (NIC named where clocks miss).

1. **Quote both clocks, both denominators and both orders before any
   tranche-2 lag ranking: squash clock 04:40:41Z-04:44:37Z (236 s) vs flip
   clock 04:46:41Z-04:47:36Z (55 s), dwell 124 s; timed READY span 238 s ->
   timed done span 51 s = -187 s on 9 of 10 seats (git37 SEEN-only, named),
   0 READY->done inversions in 36 pairs, commit order == done order 10/10 —
   and flag that lags are not monotonic (rise 360->378 s, then fall to
   179 s). The subject's 1961 s (8th READY -> 8th done, median 2053 s) is
   position arithmetic; the head cluster 352-378 s must never be ranked.**
2. **Build the post-land stanza-carry scan — and make it state clone fetch
   state first.** File it as a build row in the same act as this ranking (the
   wave251/wave256 winner lesson, a fifth consecutive git24 naming with no
   in-tree test found this run). Accept only a quoted sha that resolves
   in-clone and carries that row's file, or the unique landed squash naming
   the row id (subject passes via `13179f8` carrying the wave256 file, M);
   fail deferrals-without-lander-stamp and HEAD-at-freeze quotes; and record
   whether remote refs were fetched, because this clone resolves the
   subject's quoted builder sha to nothing (E6) where the wave256 subject's
   clone resolved its builder via the remote ref (F5).
3. **Relay the READY sha with the READY second — and a second (or stated
   none) — for every seat in every fill brief.** This wave relayed 0 shas of
   10 (9 stamps of 10) against wave256's 1 of 22: completeness regressed
   while the lander held both (F7). The relay is a brief-format change, not
   new measurement.
4. **Report the three legs in seconds with shares — filed->READY 1056 s
   (35.0%), READY->squash 1733 s, squash->done 228 s of filing->done 3017 s —
   and never relabel squash->done as READY->LANDED.** The pre-READY share
   flipped between this seat's last two cuts (51.4% -> 35.0%, F2), so the
   seconds, not the share, are the signal.
5. **Keep first-try in bounded form ("FIX rounds: none in evidence" + interior
   NIC) and the payload-header/branch grep before READY.** The subject is
   clean on the stanza half (E5: correct branch, self-sha quoted) but its
   builder leg is NIC here (E6), and the gate reads hub notes, never payload
   text (`superleader/land_gate.py:110` `decide()`), so this stays seat
   discipline until Rule 2 exists as code.

**Winner: rule 1 first — both clocks, denominators and exact orders (plus the
non-monotonic-lag flag) before any tranche-2 lag is quoted**, because at 0
inversions the 2090 s -> 1903 s READY->done fall is READY-time arithmetic and
the subject's 1961 s means nothing until that is said; and because this
tranche adds the head-rise (360->378 s) that forbids treating monotonic lags
as a law. Rule 2 is the build the last five git24 cuts ranked without filing;
Rule 3 is the cheapest format fix in the table.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10b brief (row `t_261213045456e8f5b1`): 10-seat tranche-2 allocation; subject done 04:47:25Z, SEEN+READY 04:14:44Z; git37 SEEN-only 04:29:14Z; 0 READY shas relayed; probes 04:50:16Z + 04:52:22Z OPEN=0; scoped landed >=1239 (cycle259) | 2026-12-13 | tool (60d) | E1-E4, E8, E12, tranche table, F7, F8 |
| S2 | Git replay this run at HEAD `aa0879d1`: squash `13179f8` (04:43:37Z, parent `42174df8`), 1 file +426, blob `98316f6c` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, builder `584f336c` unresolved (`cat-file -e` exit 1), both burst refs absent; all 10 tranche-2 squashes paired by row id, commit order == done order 10/10 | 2026-12-13 | tool (60d) | E6, E7, E9, E10, F1, F5, F6, tranche table |
| S3 | Subject payload (landed blob) `studies/git24-wave256-landing-1212.md`: header `:5-9`, checker freeze 04:07:41Z and suite claim `5093 passed` (`:374-388`), self-quoting READY stanza (`:413-422`) | 2026-12-13 | tool (60d) | E3, E5, E6, F5, F6 |
| S4 | Same-seat predecessor chain `studies/git24-wave256-landing-1212.md` (2026-12-13) and `studies/git24-wave251-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (60d) | Method, F1-F5 |
| S5 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Tranche gap, F8 |
| S6 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | F2, legs |
| S7 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E9, F6 |
| S8 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E7, F5 |
| S9 | `studies/builder-landing-lessons-1210.md` (Date: 2026-12-10, seat git21): lander rounds and restatement shape | 2026-12-10 | method (2y) | F6 |
| S10 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E7, E8 |
| S11 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration | 2026-12-12 | method (2y) | F8, E12 |
| S12 | Code, re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-13 | tool (60d) | E3, E4, F6, tiers, CHECK |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold
at the 2026-12-13 reference (oldest 2026-12-10). Proven math (any age, not
counted): every duration, span, lag, tail/dwell/flush sum, median, mean,
inversion count and share above (stdlib `datetime`, recomputed this run).

## Risks

- The READY point is a fused SEEN+READY relay (B): true READY-only ->done is
  <= 1961 s, equality only if READY sat at the stamp second. Same-second
  posting (`burst/supervisor.py:537-538`) makes the gap tiny but unprovable
  in-clone; hub note seconds are NIC (`burst/supervisor.py:102` drops `at`).
- Commit->done (228 s) and READY->squash (1733 s) have different owners
  (lander drain vs READY-to-push wait); pooling them relabels one as the
  other. The squash clock (04:40:41Z-04:44:37Z) and flip clock
  (04:46:41Z-04:47:36Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (F5): this clone resolves the subject's
  quoted builder sha to nothing; another clone at another fetch state may
  resolve it. Absence of refs proves only this clone's ref state at this
  freeze.
- First-try is a bounded negative; a hub FIX with no new commit is invisible.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the
  other 9 payloads) is measured only where stated; the 9 sibling payloads
  were not re-scanned stanza-by-stanza this run.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave259b-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave259b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213035708740a4f --oneline` (subject
  line: squash only); `git rev-parse 13179f8b:studies/git24-wave256-landing-1212.md`
  == HEAD blob; `git cat-file -e 13179f8b:studies/git24-wave256-landing-1212.md`
  (exit 0); `git cat-file -e 584f336c2f16c4506fdc9908dc7dfcb521fa269b` (exit 1,
  builder NIC here)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u`
2026-12-13T05:06:51Z, recheck 05:11:12Z; full suite rerun under a 600 s
timeout after a first 120 s harness timeout at 53%), verdict PASS on every
check except one exit-code literal in this file's first draft (`cat-file -e`
128 claimed, 1 measured), corrected above before commit; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave259b-landing-1212.md
35

$ python3 tools/study_freshness_check.py studies/git24-wave259b-landing-1212.md
studies/git24-wave259b-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 128.66s (0:02:08)
(exit 0)

$ git log --all --grep=t_261213035708740a4f --oneline
13179f8 SL-GOAL study git24-wave256-landing-1212 [fill22b] (burst agent git24, row t_261213035708740a4f)
(1 line: the squash only, E9)

$ git rev-parse 13179f8b:studies/git24-wave256-landing-1212.md HEAD:studies/git24-wave256-landing-1212.md
98316f6cc7932d5cf1d1573bf3757daa5edbc99d
98316f6cc7932d5cf1d1573bf3757daa5edbc99d

$ git cat-file -e 13179f8b:studies/git24-wave256-landing-1212.md ; echo exit=$?
exit=0
$ git cat-file -e 584f336c2f16c4506fdc9908dc7dfcb521fa269b ; echo exit=$?
exit=1

$ git status --porcelain
 M opencode.json
?? studies/git24-wave259b-landing-1212.md
```

## READY

READY: branch `burst/t_261213045456e8f5b1`; sha
`912f4f02cf23a6b02de3429940a1f7448422bfd8` — the commit that first added this
file alone (one file, 428 insertions). CHECK output: brief CHECK
**38** >= 5 required (recounted on the final file this run after the checker
measurement of 35 on the draft); freshness exit 0
`dated=23 oldest=2026-12-10 reference=2026-12-13`; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). This second commit restates that sha with
the measured outputs (Done-when 3). Subject landed sha
`13179f8be3897335d1c5068ffac932046a11fefb` (git-measured, ancestor of HEAD,
landed blob == HEAD blob; builder leg NIC in this clone, E6). The
pre-existing harness `opencode.json` modification was restored uncommitted
and is not staged.

## FILES

studies/git24-wave259b-landing-1212.md (new — this row's only changed file)
