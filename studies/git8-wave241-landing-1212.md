# git8 wave241 landing 1212: fill3d row t_2612122132210cab4a filed 2026-12-12T21:32:21Z -> SEEN+READY 2026-12-13T00:12:59Z -> squash fe54a028 00:26:39Z -> LANDED/done 00:30:35Z — first-try, median row on all 3 legs (READY->commit 820 s, READY->done 1056 s, commit->done 236 s), 20-row cohort in 125 s, READY sha relayed for only 5/20 seats

Study date: 2026-12-13
Seat: git8 · Audited row: `t_2612122132210cab4a` (SL-GOAL study, fill3d cycle227 replacements) ·
This row: `t_2612130039291396cb` (SL-GOAL study, fill20 cycle241 replacements) ·
Slug: `git8-wave241-landing-1212` · File: `studies/git8-wave241-landing-1212.md` ·
Vehicle landed by the audited row: `studies/git8-wave227-landing-1212.md`
(squash `fe54a02861daddcb02e00def541de17b279f733d`, 1 file +335, measured 2026-12-13).

Freeze times (stated once, each tier used below):
- Brief freeze (tier B): this row's fill20 brief, leader probes 2026-12-13T00:33:53Z and
  00:36:34Z with OPEN=0 each for the twenty allocated seats; todo-READY pending lander:
  git15 (00:28:06Z), git42 (00:30:20Z); BURST rows claimed on 404-mirror (fill5e/fill1i/fill7d
  briefs, mirrors arriving); git23 FIX round-2 LANDED 00:31:36Z; scoped landed >=1046 (cycle241).
- Repo freeze (tier M): this worktree HEAD `515968e353b54325358e1757e39c21c7df61283f`,
  committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z. Every wave241 commit cited
  below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T01:18:42Z (`date -u`, read this session, before
  the first edit to this file).
- Wave241 clocks: 20 lander squashes 00:25:43Z-00:27:48Z (M, git-measured); 20 done flips
  00:29:57Z-00:31:39Z (B, brief-relayed); probes 00:33:53Z + 00:36:34Z (B); audited row's
  SEEN+READY 00:12:59Z (B).

Provenance tiers: **M** measured in git/code this run (2026-12-13) · **B** brief-supplied /
hub-stated 2026-12-13, not re-measurable in this clone · **D** derived by stdlib `datetime`
from quoted clocks or row-id decode · **P** quoted by a landed payload or sister study ·
**NIC** not in clone, named and never filled. No number below rests on an invented timestamp;
every derived value names its two inputs.

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git8-wave241-landing-1212.md` -> absent; `ls studies/ | grep -c wave24` -> 0;
`git log --all --oneline -- studies/git8-wave241-landing-1212.md` (pre-write) -> 0 lines.
No other row landed this slug first, so this row writes it rather than standing down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: audit this seat's just-landed row `t_2612122132210cab4a` — the fill3d row whose
  payload is `studies/git8-wave227-landing-1212.md`, swept in the 00:29:57Z-00:31:39Z mass
  landing wave: its full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, >=5 dated sources, ranked fleet lesson (first = do first).
- **BEST**: reuse-after-audit. The landed payload (squash `fe54a028`, 2026-12-13T00:26:39Z,
  blob `68badd2b` == at HEAD) plus the same-seat wave227 method (two-clocks split, tiered
  evidence table, scored lessons) are the primary artefacts; the 20-row allocation in this
  brief gives a full cohort (READY instants, done instants, 5 READY shas) to recompute the
  lag band on n=20 instead of the wave227 n=3. The gap this file owns: git8 is the exact
  median row on all three legs, which no prior seat study has shown.
- **DATA**: read 2026-12-13. (1) This row's fill20 brief: git8 allocation
  `t_2612122132210cab4a` done 00:30:35Z (SEEN+READY 00:12:59Z) [fill3d]; 19 sibling
  allocations with READY/done instants (5 with READY sha quoted); probes 00:33:53Z +
  00:36:34Z OPEN=0; todo-READY git15/git42; BURST 404-mirror fill5e/fill1i/fill7d;
  git23 FIX chain RED-push -> pulse -> READY -> FIX -> re-READY -> LANDED `a7946bcb412f`;
  scoped landed >=1046 cycle241. (2) Git, measured this session: `fe54a028` committer
  2026-12-12T19:26:39-05:00 (= 2026-12-13T00:26:39Z), parent `bffab256`, one file
  `studies/git8-wave227-landing-1212.md` +335/-0, blob `68badd2b` identical at squash
  and HEAD, ancestor exit 0; 20 squashes 00:25:43Z-00:27:48Z (125 s), git8 8th by commit
  time; `git log --all --grep=t_2612122132210cab4a` = 1 commit. (3) Filing decode:
  audited row filed 2026-12-12T21:32:21Z (tier D, per `studies/git8-wave227-landing-1212.md:15`
  and the decode at `tests/test_fill23_claim_to_land_1210.py:147-149`). (4) Negative:
  grep for the audited row's 00:12:59 / 00:30:35 instants in-clone -> 0 hits; they exist
  only as this brief's relay. All intervals are stdlib `datetime` arithmetic, 2026-12-13.
- **PLAN**: (1) stand-down check; (2) tiered evidence table for the git8 chain; (3) cohort
  legs for all 20 seats from git committer + brief-relayed instants, git8 placed in band;
  (4) first-try by `--grep` count + FIX contrast with git23; (5) ranked lessons re-checked
  against wave227 adoption; (6) checker sub-agent runs brief CHECK + freshness + full pytest.
- **DONE-10/10**: evidence table (row ids + note timestamps + LANDED sha) with freeze times
  stated; >=5 dated sources inside thresholds (freshness exits 0); ranked conclusion winner
  first; `git status` shows only this one studies file added by this row (`opencode.json`
  is harness seat config, left uncommitted per `studies/git8-wave227-landing-1212.md:290-291`
  precedent); full `python3 -m pytest -q` green with pass count on the RESULT line.

`tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this checkout
(`tools/` holds `study_freshness_check.py` only, measured 2026-12-13), so per house
precedent on this seat (`studies/git8-wave227-landing-1212.md:80-83`, 2026-12-12) the STUDY
note lives in this, the row's only file, before the edit it governs — the door is not
claimed to pass.

## Question

The burst lander swept 20 READY seats on 2026-12-13 (done_at 00:29:57Z-00:31:39Z), zeroing
them; leader probes at 00:33:53Z and 00:36:34Z read OPEN=0 each, identically. Seat git8's
row `t_2612122132210cab4a` [fill3d] reached a joint SEEN+READY at 00:12:59Z. What does its
note chain prove, was it first-try, what is its READY->LANDED latency in the 20-row cohort,
and what should the fleet do first so the next mass-landing audit is mechanical instead of
prose-relayed?

Answer in its own terms: the landing half is fully git-provable (squash `fe54a028`,
2026-12-13T00:26:39Z, 1 file +335, blob byte-identical at HEAD, exactly one commit names
the row — first-try in evidence); the readiness half is point-measurable from the joint
SEEN+READY relay (READY->commit 820 s, READY->done 1056 s) but carries no READY sha for
this seat; git8 sits at the cohort median on all three legs; and the one rule that decides
what to do first is **stamp the READY branch/sha/at (and a separate SEEN second) into the
LANDED note mechanically**, because this brief already relays the instant for 20/20 seats
but the sha for only 5/20 — the relay exists, it is just not in the note the lander writes.

## Evidence table (subject row chain + cohort band; computed 2026-12-13)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed `t_2612122132210cab4a` | 2026-12-12T21:32:21Z | D | filing instant | claim second (NIC) |
| E2 | Claim / BURST-404 / mirror arrival | absent for git8 | NIC | — | no 404 leg is relayed in this allocation |
| E3 | SEEN + READY (joint instant) | 2026-12-13T00:12:59Z | B | readiness point value | SEEN second separable from READY; READY sha (NIC for git8) |
| E4 | SEEN pytest tail | not relayed for git8 | NIC | — | tail for siblings only in their own payloads |
| E5 | Squash `fe54a02861daddcb02e00def541de17b279f733d` | 2026-12-13T00:26:39Z (2026-12-12T19:26:39-05:00) | M | landing commit; parent `bffab256` (git36); `studies/git8-wave227-landing-1212.md` +335/-0 | builder branch tip pre-squash |
| E6 | LANDED / done (hub) | 2026-12-13T00:30:35Z | B | flip instant | LANDED note text/sha field (NIC) |
| E7 | Seat after landing | OPEN=0 at probes 00:33:53Z and 00:36:34Z | B | zeroing persisted >= 359 s | refill trigger instant |
| E8 | Wave position | 8th of 20 by commit time; commits 00:25:43Z-00:27:48Z | M | cohort placement | — |
| E9 | First-try? | 1 commit in `--all` names the row; no FIX in allocation | M+B | first-try at git-visible level | a FIX with no commit (invisible) |
| E10 | Payload blob | `68badd2b22d937396c4895921a1b8a0f8cb7a1ed` at `fe54a028` == at HEAD | M | squash equivalence (`merge-base --is-ancestor` exit 0; `git diff fe54a028 HEAD` on path = 0 lines) | — |
| E11 | READY sha relay (cohort) | quoted for 5/20 seats (git5 `8d2ed5f156c8`, git17 `61c9304fefaa`, git23 re-READY `11d5ce2b7de5`, git38 `d7d21b1a3a19`, git49 `63669c7362d6`); absent for git8 | B | relay is uneven, prose-carried | — |

| Leg | Duration | Clock pair (git8) | Cohort (n=20) | Verdict |
|---|---|---|---|---|
| filed -> SEEN+READY (E1->E3) | 9638 s (2h40m38s) | D -> B | joint instant relayed 20/20 | measured, mixed clocks labelled |
| SEEN+READY -> commit (E3->E5) | 820 s | B -> M | 194-939 s, median 819.5 s | measured; git8 = median |
| commit -> LANDED (E5->E6) | 236 s | M -> B | 231-254 s, median 235.5 s, spread 23 s | measured; git8 = median |
| SEEN+READY -> LANDED (E3->E6) | 1056 s (17m36s) | B -> B | 425-1193 s, median 1053 s | measured; git8 = median |
| filed -> LANDED (E1->E6) | 10694 s | D -> B | — | pre-READY is 9638/10694 = 90.1% |
| cohort commit span | 125 s (00:25:43Z-00:27:48Z) | M | step 125/19 = 6.6 s/commit | measured |
| cohort flip span | 102 s (00:29:57Z-00:31:39Z) | B | step 102/19 = 5.4 s/flip | measured |
| lag endpoints by commit order | first two commits carry the largest lags (git49 254 s, git17 251 s); last commit the smallest (git41 231 s) | M -> B | flips faster (5.4 < 6.6 s/step) | lag falls across the wave |

## Findings

F1. **The landing half is git-provable; the readiness half is point-measurable but sha-less
for this seat.** Squash `fe54a028` (2026-12-13T00:26:39Z) is on the linear wave chain
(parent `bffab256`, git36), adds exactly one file (`studies/git8-wave227-landing-1212.md`,
+335/-0), is an ancestor of HEAD, blob `68badd2b` identical at squash and HEAD (measured
2026-12-13). The brief relays a joint SEEN+READY (00:12:59Z) for git8, giving point values
READY->commit 820 s and READY->done 1056 s — but no READY sha (E11), and SEEN/READY share
one second. `notes_of` drops note `at` (`burst/supervisor.py:101-105`, read 2026-12-13)
while `land_gate.decide` already parses branch+sha from READY notes
(`superleader/land_gate.py:109-159`, read 2026-12-13): the gate *can* check the sha, the
audit trail just cannot see it for 15/20 seats this wave.

F2. **Git8 is the median row on all three legs.** Cohort medians (n=20, 2026-12-13):
READY->commit 819.5 s vs git8 820 s; commit->done 235.5 s vs git8 236 s; READY->done
1053 s vs git8 1056 s. Its extremes are git41 (READY->commit 194 s, READY relayed late at
00:24:34Z, still landed in-wave) and git49 (939 s, earliest READY 00:10:04Z). A one-seat
audit of the median row therefore prices the cohort's centre exactly; the tails are two
named seats, not a sample.

F3. **The lag band tightened in level and fell in direction.** Commit->done spans only
231-254 s (spread 23 s) across 20 rows whose commits span 125 s and flips 102 s. Level
moved up from wave227's 141-143 s (`studies/git8-wave227-landing-1212.md:171-176`,
2026-12-12) by ~95 s at the median — a level alarm trained on wave227 false-alarms here.
Direction is the stable signal: first two commits carry lags 254/251 s, last commit 231 s,
flips step at 5.4 s vs commits 6.6 s. Same sign rule as wave227 F3, now n=20.

F4. **Pre-READY time dominates and is unattributed below the joint instant.** Filed->READY
is 9638 s of 10694 s filed->LANDED (90.1%); no claim, mirror or separate SEEN second is
relayed for git8 (E2/E3 NIC). Wave227's winner (per-row `mirror_at`) remains unshipped for
the BURST rows named in this brief's other-open list (fill5e/fill1i/fill7d, tier B) — but
for git8 itself the honest statement is narrower: 9638 s with no intermediate stamp, not
a measured mirror wait.

F5. **First-try at the git-visible level; the wave's FIX path is exercised by git23, not
git8.** Exactly one commit names `t_2612122132210cab4a` (measured 2026-12-13); the
allocation names no FIX for git8. Contrast git23 in the same wave (tier B + M): RED-push
22:56:15Z -> pulse flip 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z ->
re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f` 00:31:36Z — the K05 chain
(FIX answered by a new READY) complete in one wave. Git8 needed none of it.

F6. **Refill is still probe-keyed, and now double-probed.** Done 00:30:35Z -> probe 1
00:33:53Z (+198 s) -> probe 2 00:36:34Z (+359 s from done), OPEN=0 identical at both
(tier B). The second identical probe is free evidence the zeroing persisted, but the next
rows (this fill20) still key on probe time ~6 min after the median flip, not on the flip
the leader itself posts. Fourth consecutive fill measured on this seat's clock with the
same trigger shape (446 s, 225 s, 148 s, now 198 s to first probe).

F7. **Scope honesty (C14).** All 20 landed payloads this wave are `studies/*.md` audits;
"scoped landed >=1046 (cycle241)" (tier B) counts landings, i.e. evidence produced, never
ships that beat live on unseen weeks. Zero code rows landed in this wave by this brief's
allocation; the two todo-READY rows (git15, git42) are the only pending landables named.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same set as wave227 for comparability): (1) recoverable
seconds on the next similar wave, weight 0.30; (2) measurability of the claim, 0.25;
(3) no added landing latency, 0.15; (4) false-block safety, 0.15; (5) cost, 0.10;
(6) coverage of the measured gaps (F1-F7), 0.05. A lesson this evidence cannot support
scores last.

| Rank | Lesson | Rec. | Meas. | Lat. | Safe | Cost | Cov. | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Stamp `READY <branch> <sha12> at <iso-z>` + a separate SEEN second into the LANDED note at flip time, mechanically — not in brief prose.** F1/E11: instant relayed 20/20, sha only 5/20 (git5, git17, git23 re-READY, git38, git49); git8's audit is sha-blind. `land_gate.decide` parses it (`superleader/land_gate.py:109-159`); `notes_of` drops `at` today (`burst/supervisor.py:101-105`). One field at flip closes 15/20 seats' audit gap per wave. | 5 | 5 | 5 | 5 | 4 | 5 | **4.90** |
| 2 | **Stamp claim/mirror_at/SEEN seconds separately per row for the pre-READY leg.** F4: git8's 9638 s filed->READY (90.1% of its life) has no intermediate stamp; wave227's mirror_at winner is still unshipped and this brief's BURST rows (fill5e/fill1i/fill7d) are exactly its case. Bound-only until stamped. | 5 | 4 | 5 | 5 | 4 | 3 | **4.55** |
| 3 | **Publish the per-wave lag band with both cadences; alarm on direction sign, never level.** F3: median lag 235.5 s here vs 141 s wave227 (+95 s level shift, spread only 23 s, lag falling 254->231 s endpoints). A level alarm false-alarms on every wave-size change. | 4 | 5 | 4 | 5 | 5 | 4 | **4.50** |
| 4 | **File refill rows from the LANDED flip event, not from the probe.** F6: +198 s to probe 1, +359 s to probe 2 (identical OPEN=0 proves persistence, not trigger need). ~3-6 min x 20 seats per mass wave, zero new tool. | 4 | 5 | 5 | 4 | 5 | 3 | **4.45** |
| 5 | **Audit the median-leg seat first; spend remaining audit budget on the two tail seats only.** F2: git8 = median on 3/3 legs (820/819.5, 236/235.5, 1056/1053); tails are git41 (194 s) and git49 (939 s). One median audit prices the centre; full 20-seat audits buy nothing but endpoints. | 3 | 4 | 5 | 5 | 5 | 3 | **4.05** |
| 6 | **Keep evidence and gain as two classes per drain report (C14).** F7: 20/20 studies, "scoped landed >=1046" is a meter. | 2 | 3 | 5 | 5 | 5 | 2 | **3.45** |

Winner: lesson 1 first — mechanical READY sha/at stamping in the LANDED note. It is the
only gap this wave proves is *already relayable* (achieved in prose for 5 seats and for
the instant on all 20) yet not carried by the note the lander writes; it costs one field
at flip time and makes every future wave audit (including this fill20 series) checkable
against `land_gate`'s own parse instead of brief prose. Lesson 2 is wave227's winner,
still open and now scoped to the BURST rows; lessons 3-5 keep measurement and refill
honest at zero landing risk.

First executable step: in the flip path that posts the LANDED note, append the newest
READY line verbatim (`READY <branch> <sha12> at <iso-z>`) plus the SEEN note's instant;
red first with a synthesised landed row whose LANDED note lacks the sha (today: 15/20
seats) and must survive the read. Baseline this wave: sha relayed 5/20, instant 20/20,
git8 READY->done 1056 s point-valued but sha-blind.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (`t_2612130039291396cb`): 20-seat allocation (git8 `t_2612122132210cab4a` done 00:30:35Z, SEEN+READY 00:12:59Z [fill3d]; 5 READY shas quoted); probes 00:33:53Z + 00:36:34Z OPEN=0; todo-READY git15/git42; BURST 404-mirror fill5e/fill1i/fill7d; git23 FIX chain -> LANDED `a7946bcb412f`; scoped landed >=1046 cycle241 | 2026-12-13 | data (0d) | E1-E11, F1-F7 |
| S2 | Landed squash `fe54a02861daddcb02e00def541de17b279f733d` (`git show`/`rev-parse`/`merge-base`/diff, this clone 2026-12-13): parent `bffab256`, 1 file +335, blob `68badd2b` at commit == at HEAD, row-id `--grep` = 1 commit | 2026-12-13T00:26:39Z | tool/git (0d) | E5, E8, E9, E10; F1, F5 |
| S3 | Wave241 cohort replay (git log, this clone 2026-12-13): 20 squashes 00:25:43Z-00:27:48Z; READY->commit 194-939 s median 819.5; commit->done 231-254 s median 235.5; git8 8th by commit time, median on all legs | 2026-12-13 | tool/git (0d) | legs table; F1-F3, F5 |
| S4 | Landed payload `studies/git8-wave227-landing-1212.md` (quoted): audited-row filing 2026-12-12T21:32:21Z (L15), its own landed chain `7d20a41` 2026-12-12T21:25:13Z -> LANDED 21:27:34Z, wave227 lag band 141-143 s, harness-edit exclusion precedent (L290-291) | 2026-12-12 | tool (0d) | E1; F3, F4, F6 |
| S5 | Same-wave comparator `studies/git38-wave238-landing-1212.md` squash `b91100efb845` 2026-12-13T00:27:32Z (git38 READY sha `d7d21b1a3a19` relayed in S1) and lean-format precedent `studies/git1-wave237-landing-1212.md` squash `c3f356b668a4` 2026-12-13T00:11:56Z | 2026-12-13 | tool (0d) | method/structure; E11 |
| S6 | Code reads at HEAD (M, this session 2026-12-13): `notes_of` drops note `at` (`burst/supervisor.py:101-105`, last touch 2026-12-12T18:03:39Z); `land_gate.decide` READY/SEEN/FIX/sha rules (`superleader/land_gate.py:109-159`, last touch 2026-12-09) | 2026-12-12 | tool (0d) | E11; F1, lesson 1 |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-149` | 2026-12-10 | method (2y) | E1; F4 |
| S8 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes; in tree, `tools/` holds it only) | 2026-12-13 | tool (0d) | source classes; CHECK |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-13 reference (>= 5 required). Proven math (not counted as sources):
interval, span, step, median, spread, endpoint and percentage arithmetic, inputs shown
above. The git8 claim/mirror/SEEN-separate seconds and READY sha are absent (NIC) and
are not counted or invented.

## Risks and what would refute this study

- All done_at, probe and SEEN+READY seconds are brief-relayed (tier B) from this fill20
  brief; a relay slip moves READY->done (1056 s) and the cohort medians by the same
  delta, never a squash stamp. No second relay of wave241 seconds exists in this clone.
- Git8's point values rest on a joint SEEN+READY instant; the SEEN second is not
  separable and the READY sha is NIC (E3/E11). A hub note contradicting 00:12:59Z would
  move legs 2-4 but not E5/E8/E10.
- First-try (F5) is a bounded negative at the git-visible level; a FIX with no commit
  or unrelayed note is invisible here. Git23's complete FIX chain in the same brief
  bounds that risk for the wave, not for this row.
- Cohort medians mix M committer times with B done instants; git8's 236 s sits 0.5 s
  above the 235.5 s median inside a 231-254 s band, so a few seconds of relay error
  moves it a rank or two, not off the centre — but endpoint claims (F3) carry the
  tier-B caveat in full.
- Filing instant rests on the row-id decode (S7); a board `created_at` differing by
  minutes moves filed->READY (9638 s) and the 90.1% share, not any leg from READY on.
- Freeze 2026-12-13T01:18:42Z at HEAD `515968e3`: a post-freeze commit touching
  `studies/git8-wave227-landing-1212.md` would break blob identity and must be
  re-measured before reusing squash equivalence.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal,
  present at freeze, measured 2026-12-13) is not this row's work and is excluded.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill20 brief, cited at the 2026-12-13T00:33:53Z / 00:36:34Z probes and
never re-measured at the hub: todo-READY pending lander git15 (00:28:06Z) and git42
(00:30:20Z); BURST rows claimed on 404-mirror (fill5e/fill1i/fill7d briefs, mirrors
arriving — a claimed row showing the same waits for BRIEF-MIRROR or a leader slice, per
brief KEEP; this row's brief was readable); git23 FIX round-2 LANDED 00:31:36Z (chain
complete, F5); scoped landed >=1046 (cycle241). None of these is this row's work.

## FILES

studies/git8-wave241-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave241-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave241-landing-1212.md
  --today 2026-12-13`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (pre-existing `opencode.json` harness edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git8-wave241-landing-1212.md` -> **48**, exit 0 (>= 5, Done-when 1; measured
  2026-12-13 this run).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave241-landing-1212.md
  --today 2026-12-13` -> exit 0, no STALE line, verbatim:
  `dated=19 oldest=2026-12-09 reference=2026-12-13` (measured 2026-12-13 this run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in
  180.83s (0:03:00)**, exit 0 (checker sub-agent run, 2026-12-13).
- `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, left
  unstaged) and `?? studies/git8-wave241-landing-1212.md` (this row's only added file;
  only this path is staged for the commit).

## READY

READY: branch `burst/t_2612130039291396cb`; the tip sha of the commit that adds only
`studies/git8-wave241-landing-1212.md` is the commit that carries this file (the
supervisor push records it; the lander rewrites it on landing). The brief CHECK,
freshness and full-suite outputs above go on the row note with the READY, per Done-when 3.
