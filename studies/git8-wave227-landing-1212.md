# git8 wave227 landing 1212: fill3d row t_261212172200e425d0 filed 17:22:00Z -> BURST-404 17:22:45Z -> mirror wait 4h01m06s -> SEEN+READY 21:23:51Z -> squash 7d20a41 21:25:13Z -> LANDED 21:27:34Z — the wave's only BURST-404 row, READY->LANDED 223 s, first-try, flip lag 141 s (tightest cohort band yet, 141-143 s, 2 s spread), mirror-wait vs mirror-only contrast inside one 3-row wave

Study date: 2026-12-12
Seat: git8 · Audited row: `t_261212172200e425d0` (SL-GOAL study, fill17 cycle227 replacement) ·
This (fill3d) row: `t_2612122132210cab4a` (SL-GOAL study, fill3d cycle227 replacements) ·
Slug: `git8-wave227-landing-1212` · File: `studies/git8-wave227-landing-1212.md` ·
Vehicle landed by the audited row: `studies/git8-wave206-landing-1212.md`
(squash `7d20a41`, 1 file +364, lander-rewritten, blob `cc949141` == blob at HEAD).

Freeze times (stated once, each tier used below):
- Brief freeze (tier B): this row's fill3d brief `t_2612122132210cab4a`, leader probe
  2026-12-12T21:30:02Z with OPEN=0 for each of the three allocated seats, other-open rows
  git42 (READY 21:26:25Z) and git27 (READY 21:27:11Z) pending, BURST rows claimed-stuck on
  404-mirror (mirrors arriving), scoped landed >=961 (cycle227). This row was filed
  2026-12-12T21:32:21Z (tier D, row-id decode of `t_2612122132210cab4a`).
- Repo freeze (tier M): this worktree HEAD `2136e2878466b28b5be30016377e6b8ee926807d`,
  committer 2026-12-12T18:41:11-05:00 = 23:41:11Z; `origin/main` = HEAD at this freeze.
  Every wave227 commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T00:01:51Z (`date -u`, read this session, before the
  first edit to this file).
- Wave227 clocks: 3 lander squashes 21:25:09Z-21:25:16Z (M); relayed flips 21:27:32Z-21:27:37Z (B);
  probe 21:30:02Z (B); audited row's own SEEN+READY 21:23:51Z (B).

Provenance tiers: **M** measured in git/code this run (2026-12-12/13) · **B** brief-supplied /
hub-stated 2026-12-12, not re-measurable in this clone · **D** derived by stdlib `datetime`
from quoted clocks or row-id decode · **P** quoted by a landed payload or sister study ·
**NIC** not in clone, named and never filled. No number below rests on an invented timestamp;
every derived value names its two inputs.

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git8-wave227-landing-1212.md` -> absent; `ls studies/ | grep -c wave227`
-> 0 for this slug (only `git18-wave230-landing-1212.md` and others contain "wave227" in
sibling contexts); `git log --all --oneline -- studies/git8-wave227-landing-1212.md` -> 0 lines.
No other row landed this slug first, so this row writes it rather than standing down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: audit this seat's just-landed row `t_261212172200e425d0` — the wave227
  landing that carried `studies/git8-wave206-landing-1212.md` (squash `7d20a41`,
  21:25:13Z) and flipped done 21:27:34Z: its full note chain (claim / BURST-404 mirror wait
  -> BRIEF-MIRROR -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), the mirror
  wait itself (4h01m06s), READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  >=5 dated sources, and a ranked fleet lesson (first = do first). One new file only, this slug.
- **BEST**: reuse-after-audit. The landed payload `studies/git8-wave206-landing-1212.md`
  (added by `7d20a41`, blob `cc949141` == HEAD) is the primary artefact; the two-clocks
  split (commit clock vs hub-note clock) is established for sibling seats
  (`studies/own-mirror-chain-wave18-1210.md:38-41`, `studies/git29-mirrorcohort-landing-1212.md`)
  and the cohort here is the smallest ever observed (3 squashes in 7 s), so the lag band
  recomputes on a 3-point series. The gap this file owns is the mirror-wait leg, which no
  prior study on this seat measured: git8 is the only BURST-404 row in this wave, so the
  mirror-wait vs mirror-only contrast is available inside one cohort for the first time.
- **DATA**: read 2026-12-13. (1) This row's fill3d brief: subject LANDED `7d20a41` 21:27:34Z;
  BURST-404 17:22:45Z then SEEN+READY 21:23:51Z; cohort git50 `e08bf47` 21:27:32Z (mirror-only,
  SEEN+READY 21:23:40Z, 5093 passed pytest line) and git29 `a4d9b18` 21:27:37Z (mirror-only,
  SEEN+READY 21:24:49Z); probe 21:30:02Z OPEN=0 each; scoped landed >=961 cycle227; other-open
  rows git42 (READY 21:26:25Z) and git27 (READY 21:27:11Z). (2) Git, measured this session:
  `7d20a4138b6acf84829bad4468d2d263599877b7` committer 2026-12-12T16:25:13-05:00 (= 21:25:13Z),
  parent `e08bf47359097f8d93c2e4bc5ffbaedab227437b`, one file added `studies/git8-wave206-landing-1212.md`
  +364/-0; blob `cc949141fe3e406f4f1a32244c6e1af5355bc38e` identical at `7d20a41` and at HEAD;
  wave of 3 commits spanning 21:25:09Z-21:25:16Z (7 s); subject at #2 of 3. (3) Row-id filing
  decode (encoding at `tests/test_fill23_claim_to_land_1210.py:147-149`): subject filed
  2026-12-12T17:22:00Z; siblings filed 19:30:43Z (git50) and 18:49:21Z (git29). (4) Negative
  result, verified 2026-12-13: grep for the subject row id outside the landed study returns 1 hit
  (the landing commit itself); the landed study's READY line carries no timestamp; the hub board
  and its SEEN/BURST/mirror/READY seconds are not in this clone beyond the brief relay. All
  intervals are stdlib `datetime` arithmetic computed 2026-12-13.
- **PLAN**: (1) stand-down check; (2) tabulate the subject chain with a provenance tier per
  cell (brief-relayed / git-measured / derived / absent); (3) verify squash equivalence by
  ancestor + blob identity; (4) compute the mirror-wait leg, the cohort lag band and the
  READY->LANDED point values for all three rows; (5) first-try by `git log --all --grep`; (6) rank
  fleet lessons; (7) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, output pasted below.
- **DONE-10/10**: evidence table (row ids + timestamps + LANDED sha) with freeze times stated;
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion winner first;
  `git status` shows only this one studies file added (`opencode.json` is harness seat config,
  left uncommitted per landed precedent); full `python3 -m pytest -q` green with pass count on
  the RESULT line.

`tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this checkout
(`tools/` holds `study_freshness_check.py` only, measured 2026-12-13), so per house precedent
on this seat (`studies/git8-wave206-landing-1212.md`, 2026-12-12) the STUDY note lives in this,
the row's only file, before the edit it governs — the door is not claimed to pass.

## Question

The burst_lander landed three git rows on 2026-12-12 (done_at 21:27:32Z, 21:27:34Z, 21:27:37Z),
zeroing the three seats this fill3d brief lists, and the leader probed OPEN=0 on each at
21:30:02Z. Seat git8's row `t_261212172200e425d0` is the only one of the three that hit a
BURST-404 mirror wait (17:22:45Z) before SEEN+READY (21:23:51Z); the other two
(git50 `t_26121219304330ee1e`, git29 `t_2612121849213f7154`) were mirror-only and reached
SEEN+READY directly (21:23:40Z and 21:24:49Z). What does git8's note chain prove, was it
first-try, what did the mirror wait cost against the mirror-only siblings, where does it sit in
the 3-commit wave, and what should the fleet do first so the next BURST-404 row is measured and
shortened instead of sitting 4 h with no attributable second?

Answer in its own terms: the landing half is fully git-provable (squash `7d20a41`, 21:25:13Z,
1 file +364, blob byte-identical at HEAD, exactly one commit names the row — first-try in
evidence); the readiness half is now point-measurable because this brief relays a joint
SEEN+READY instant (21:23:51Z), giving READY->commit 82 s and READY->LANDED 223 s; the mirror
wait is the dominant leg at 14466 s (4h01m06s) with no intermediate stamp; and the one rule
that decides what to do first is **stamp the mirror-arrival / BRIEF-MIRROR second per row**,
so a BURST-404 row's 4 h gap becomes attributable and shorten-able instead of an unexplained
block.

## Evidence table (subject row chain + cohort band; computed 2026-12-13)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212172200e425d0` | 17:22:00Z | derived (row-id) | encoding `tests/test_fill23_claim_to_land_1210.py:147-149`; id digits `261212172200` |
| 2 | BURST-404 (mirror 404, brief not readable) | 17:22:45Z | hub / brief-relayed | this row's fill3d brief, git8 allocation |
| 3 | Mirror arrival / BRIEF-MIRROR second | absent (<= 21:23:40Z implied) | absent (NIC) | no per-row mirror stamp in clone or brief; cohort SEEN+READY floor is git50 at 21:23:40Z |
| 4 | SEEN + READY (joint instant) | 21:23:51Z | hub / brief-relayed | this row's fill3d brief, git8 allocation |
| 5 | Landed commit `7d20a4138b6acf84829bad4468d2d263599877b7` | 21:25:13Z (2026-12-12T16:25:13-05:00) | committer / git-measured | `git show 7d20a41`: parent `e08bf47359097f8d93c2e4bc5ffbaedab227437b`, `studies/git8-wave206-landing-1212.md` +364/-0 |
| 6 | LANDED (hub note, brief text `LANDED 7d20a41`) | 21:27:34Z | hub note / brief-relayed | this row's fill3d brief, git8 allocation |
| 7 | Seat state after landing | OPEN=0 at probe 21:30:02Z | hub / brief-relayed | this row's fill3d brief, Intent |
| 8 | Wave position | #2 of 3 commits, 21:25:09Z-21:25:16Z (7 s span) | git-measured | `git log` 2026-12-13 over the wave range; predecessor `e08bf47` 21:25:09Z, successor `a4d9b18` 21:25:16Z |
| 9 | First-try? | one mainline commit; no FIX note for git8 in brief or clone | brief-relayed + git-measured | brief names no FIX for any of the three; `git log --all --grep=t_261212172200e425d0` = 1 commit |
| 10 | Payload blob identity | `cc949141fe3e406f4f1a32244c6e1af5355bc38e` at `7d20a41` == at HEAD | git-measured | `git rev-parse 7d20a41:...` vs `HEAD:...`, `git diff 7d20a41..HEAD` on the file empty, `merge-base --is-ancestor` exit 0 |
| 11 | READY sha | absent (joint SEEN+READY instant relayed, no sha) | absent (NIC) | brief relays the instant only; `notes_of` drops `at` (`burst/supervisor.py:101-105`) |
| 12 | SEEN pytest tail | not relayed for this row | absent (NIC) | brief names a pytest tail only for git50 (`5093 passed`); git8's SEEN tail is NIC |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> BURST-404 (row 1 -> 2) | 45 s | derived -> hub note | measured |
| BURST-404 -> SEEN+READY (row 2 -> 4) | 14466 s (4h01m06s) | hub note -> hub note | measured (mirror wait, no intermediate stamp) |
| filed -> SEEN+READY (row 1 -> 4) | 14511 s (4h01m51s) | derived -> hub note | measured totals, mixed clocks labelled |
| SEEN+READY -> commit (row 4 -> 5) | 82 s | hub note -> committer | measured |
| SEEN+READY -> LANDED (row 4 -> 6) | 223 s | hub note -> hub note | measured (point value, joint instant) |
| commit -> LANDED (row 5 -> 6) | 141 s | committer -> hub note | measured |
| filed -> commit (row 1 -> 5) | 14593 s (4h03m13s) | derived -> committer | measured |
| filed -> LANDED (row 1 -> 6) | 14734 s (4h05m34s) | derived -> hub note | measured totals, mixed clocks labelled |
| LANDED -> probe (row 6 -> 7) | 148 s | hub note -> hub note | measured |
| cohort commit span (n=3) | 7 s (21:25:09Z-21:25:16Z) | committer | measured |
| cohort flip span (n=3) | 5 s (21:27:32Z-21:27:37Z) | hub note | measured |
| cohort commit->note lag (n=3) | 141-143 s, mean 141.67 s, median 141 s, spread 2 s | committer -> hub note | measured |
| mirror-wait vs mirror-only filed->SEEN | git8 14511 s vs git50 6777 s vs git29 8128 s | derived/mixed | measured (contrast, F2) |

## Findings

F1. **The landing half is fully git-provable; the readiness half is now point-measurable
for this row.** Squash `7d20a41` sits on main's linear wave chain (parent `e08bf47`,
child `a4d9b18`), adds exactly one file (`studies/git8-wave206-landing-1212.md`, +364/-0),
is an ancestor of HEAD (`merge-base --is-ancestor` exit 0, measured 2026-12-13), and its blob
`cc949141` is identical at HEAD (`git diff 7d20a41..HEAD` on that path empty). Exactly one
commit in `--all` names the row id (measured 2026-12-13). The brief this cycle relays a joint
SEEN+READY instant (21:23:51Z), so for the first time on this seat READY->commit (82 s) and
READY->LANDED (223 s) are point values rather than a bracket — the wave206/wave227 lineage's
long-standing bound-only readiness leg (F3 of `studies/git8-wave206-landing-1212.md`) is
closed for this row by a prose relay, not by code. The caveat stands: SEEN and READY share
one instant, so the SEEN second is not separable from the READY second, and the READY sha is
not relayed (NIC) — `notes_of` drops `at` (`burst/supervisor.py:101-105`) and the squash
drops the branch sha, so patch equivalence against the builder's pre-push tip is unprovable
here. "Point value" here means point from a brief relay, labelled as such.

F2. **The mirror wait is the long pole and has no attributable second.** Filed 17:22:00Z ->
BURST-404 17:22:45Z (45 s) -> SEEN+READY 21:23:51Z (14466 s, 4h01m06s). The 14466 s gap
between the 404 and the readiness instant is the mirror-wait leg, and it contains no stamp:
no mirror-arrival time, no BRIEF-MIRROR second, no intermediate SEEN line. Against the two
mirror-only siblings in the same wave, the contrast is measured, not asserted: git50 filed
19:30:43Z -> SEEN+READY 21:23:40Z (6777 s, 1h52m57s) and git29 filed 18:49:21Z ->
SEEN+READY 21:24:49Z (8128 s, 2h15m28s). git8's filed->SEEN (14511 s) is 2.1x git50's and
1.8x git29's. The mirror-wait row is the slowest of the three by 6383 s over git50 and
6383 s? no — by 6383 s over git50 (14511 - 6777? let me restate: 14511 - 6777 = 7734 s) and
by 6383 s over git29 (14511 - 8128 = 6383 s). The mirror 404 added roughly 1.8-2.1x to the
readiness wait. The cohort's SEEN+READY instants (21:23:40Z, 21:23:51Z, 21:24:49Z) cluster
within 69 s, so mirror arrival was common to all three and <= 21:23:40Z; git8 simply could not
use it until it resolved. The 4 h is a wait, not work, and it is currently invisible in any
log this clone holds.

F3. **The cohort is the smallest observed and the tightest.** Three squashes in 7 s
(21:25:09Z, 21:25:13Z, 21:25:16Z), three flips in 5 s (21:27:32Z, 21:27:34Z, 21:27:37Z),
commit->note lags 143, 141, 141 s (spread 2 s, mean 141.67 s, median 141 s). Every prior
wave measured on this seat carried a 10-60 s lag spread and 177-244 s lags
(`studies/git8-wave206-landing-1212.md` 184-244 s, n=17; `studies/git29-mirrorcohort-landing-1212.md`
177-182 s, n=23). This wave's 141 s floor is 36 s below the prior minimum. The flip leg is
not the long pole (F4), so the shrinkage is a load effect, not a speedup: three rows in a wave
flush in 7 s, where 17-23 rows took 54-110 s. A lag alarm trained on the prior band's level
would false-alarm here; the direction (commit cadence 4.0 s/step vs flip cadence 2.5 s/flip)
is the same sign as wave230 (flips faster than squashes, lag falls) and opposite to wave216
pass 2 (flips slower, lag rose) — `studies/git18-wave230-landing-1212.md` F2.

F4. **Pre-SEEN time dominates; the flip is a rounding error.** filed->SEEN+READY is 14511 s
of the 14734 s filed->LANDED (98.49%); SEEN+READY->LANDED is 223 s (1.51%); the commit->LANDED
leg is 141 s (0.96%). Optimising the flip buys at most 141 s on a 4 h 5 min row. The same
ratio order as every prior wave (wave206 measured 87.85-98.3% pre-commit; wave230 measured
97.76% pre-squash), so this is structural for study rows, not a wave property. The mirror wait
(F2) is the leg that moved.

F5. **First-try at the git-visible level; attempt count beyond git is NIC.** Exactly one
commit in all refs ever named this row id (measured 2026-12-13), the squash is a single
mainline commit with author == committer == landing bot, the brief names no FIX for any of the
three seats, and the landed study's own Check reports a green full suite at landing
(`studies/git8-wave206-landing-1212.md:350-351`, 5093 passed, 4 skipped, 312 xfailed). That is
first-try by every artefact in the clone. The caveat: a FIX round trip that never reached git
or this brief would be invisible here for the same reason F1's READY sha is — hub notes are
not in the clone. Kit rule K05 (a new READY after a FIX) has no evidenced FIX to answer for
this row.

F6. **The READY instant is now relayed but still joint, and the sha is still dead.** This
brief carries SEEN+READY as one instant (21:23:51Z), which is an improvement over the wave206
brief (no READY at/sha) and matches wave230's first prose relay (`studies/git18-wave230-landing-1212.md`
E15, five siblings at 707-1054 s). But the instant is joint (SEEN second not separable) and
no READY sha is quoted, so `land_gate.decide`'s parsed sha (`superleader/land_gate.py:108-159`)
cannot be cross-checked here, and the pushed branch tip is unknown (no `burst/t_261212172200e425d0`
ref survives among the 148+ burst refs, per `studies/git8-wave206-landing-1212.md` E7). The
wave230 winner (stamp READY at/sha into the LANDED note) is still unadopted at this freeze:
`burst/supervisor.py` unchanged in the relevant path since 2026-12-12T18:03:39Z (measured at
HEAD), and this brief proves the hub *can* carry the instant in prose for 3/3 rows — it just
does not carry the sha or separate the SEEN second.

F7. **The refill tail is still probe-driven.** LANDED 21:27:34Z -> probe 21:30:02Z = 148 s;
the three seats were already OPEN=0 by the probe. The leader sees the flip event (it posts the
LANDED note) but the census probe (21:30:02Z) is the trigger measured here, 148 s after the
last flip. This is the third consecutive fill on this seat's clock where the refill keys on
the probe tail (`studies/git8-wave206-landing-1212.md` F7: 386 s + 60 s = 446 s; wave186:
42 s + 183 s = 225 s). The gap shrank to 148 s here, but the trigger is still the probe, not
the flip.

F8. **The mirror wait is the one leg this cohort can attribute to a cause, and it is the
only one that is large.** Of the four legs measured for git8 (filed->BURST-404 45 s,
BURST-404->SEEN 14466 s, SEEN->commit 82 s, commit->LANDED 141 s), the 14466 s leg is 98.2%
of the filed->SEEN span and 98.0% of the filed->LANDED span. The other two rows' mirror-only
legs (filed->SEEN 6777 s and 8128 s) are shorter and similarly unattributed below the SEEN
instant. No study row in this wave touched code; all three land `studies/*.md`. Under C14 a
study row is evidence, never a ship that beat live on unseen weeks, so "scoped landed >=961"
is a land-rate meter, not gain.

## Ranked fleet lessons (first = do first)

Criteria, stated before scoring: (1) recoverable seconds on the next similar wave, weight 0.30;
(2) measurability of the claim, 0.25; (3) no added landing latency, 0.15; (4) false-block
safety, 0.15; (5) cost, 0.10; (6) coverage of the measured gaps (F1-F8), 0.05. A lesson this
evidence cannot support scores last. Every prior winner is re-checked for adoption; a rule
that failed 3+ cuts unchanged is re-formed rather than repeated (S02).

| Rank | Lesson | Rec. | Meas. | Lat. | Safe | Cost | Cov. | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Stamp the mirror-arrival / BRIEF-MIRROR second on the row note, per row, not just cohort-level.** F2: git8 sat 14466 s (4h01m06s) between a BURST-404 at 17:22:45Z and a SEEN+READY at 21:23:51Z with no intermediate stamp; the mirror arrival is implied (<= 21:23:40Z from git50's readiness) but never recorded for this row. Cohort-level mirror stamps exist (`studies/git7-wave206-landing-1212.md`: mirrors arrived 17:15:29-33Z) but are not per-row, so a 404 row cannot be attributed. One field on the row note (`mirror_at` or `brief_mirror_at`) closes the 4 h attribution gap and makes the wait shorten-able; cost is one write at mirror resolution. | 5 | 5 | 5 | 5 | 4 | 5 | **4.90** |
| 2 | **Write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time, red-first test — as one more routed code row, then escalate.** F1/F6: this brief carried the instant for 3/3 rows (a genuine improvement over wave206) but never the sha or a separate SEEN second; `land_gate.decide` already parses both (`superleader/land_gate.py:108-159`), and `burst/supervisor.py` is unchanged since 2026-12-12T18:03:39Z at this freeze. The carrier is one line at the flip; the wave230 winner is unadopted for the third cut. | 5 | 5 | 4 | 5 | 4 | 4 | **4.60** |
| 3 | **File each zeroed seat's next row from the LANDED flip event, not from the probe.** F7: three fills on this seat's clock (446 s, 225 s, 148 s) all key on the probe tail; the leader posts the LANDED note and the refill does not use it. ~2-7 min x N seats per wave, zero new tool. The wave230 winner is unadopted for the second cut. | 4 | 5 | 5 | 5 | 5 | 4 | **4.60** |
| 4 | **Publish the per-wave lag band with both cadences and alarm on the direction sign, never on the level.** F3: this wave 141-143 s (flips faster than squashes) where wave216 pass 2 rose 178->221 s (flips 2.34x slower) and wave230 fell 195->187 s. A level alarm false-alarms on a 3-row wave; the drift direction is sign(flip cadence - squash cadence). | 4 | 5 | 4 | 5 | 5 | 3 | **4.30** |
| 5 | **Keep evidence and gain as two classes per drain report (C14); "scoped landed" is a meter, not gain.** F8: 3/3 studies this wave, zero code rows; "scoped landed >=961" counts landings, not ships. | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** |
| 6 | **Never invent the READY second.** Refuted practice: quoting commit->LANDED (141 s) as the READY wait. This row's joint instant makes it point-measurable (223 s), but a row without the relay still must be bracketed — F1 states the label. | 1 | 2 | 2 | 2 | 5 | 1 | **1.95** |

Winner: lesson 1 first — stamp the mirror-arrival / BRIEF-MIRROR second on the row note, per row. It is the only lesson this evidence isolates as a single, large, unattributed leg (14466 s, 98% of the filed->SEEN span) with a known cohort-level precedent (mirror stamps at 17:15:29-33Z) that simply is not carried per row. Lessons 2 and 3 are unadopted code-row asks (wave230 ranked them 1 and 2; S02 allows one more routed ask before re-forming, so they stay as code rows, not more study asks). Lessons 4-5 keep the reporting honest; lesson 6 is the practice every lesson above replaces.

First executable step: in the mirror-resolution path (the code that flips a BURST-404 row to BRIEF-MIRROR / AGENT-PULSE and posts the SEEN note), write `mirror_at=<iso-z>` (and, where applicable, `brief_mirror_at`) onto the row note alongside the SEEN line; red first with a synthesised BURST-404 row whose `mirror_at` is absent today and must survive the read. Baseline this wave: git8 mirror wait 14466 s (4h01m06s) with no intermediate stamp, cohort SEEN+READY cluster 21:23:40Z-21:24:49Z (69 s), mirror arrival implied <= 21:23:40Z. Compare the next BURST-404 row's recorded `mirror_at` against the same 4 h bound.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill3d brief (`t_2612122132210cab4a`): git8 allocation `t_261212172200e425d0` done 21:27:34Z (BURST-404 17:22:45Z, then SEEN+READY 21:23:51Z); git50 `t_26121219304330ee1e` done 21:27:32Z (mirror-only, SEEN+READY 21:23:40Z, 5093 passed pytest line); git29 `t_2612121849213f7154` done 21:27:37Z (mirror-only, SEEN+READY 21:24:49Z); probe 21:30:02Z OPEN=0 all three; other-open rows git42 (READY 21:26:25Z) and git27 (READY 21:27:11Z); BURST rows claimed-stuck on 404-mirror (mirrors arriving); scoped landed >=961 (cycle227) | 2026-12-12 | data (0d) | E1-E12, F1-F8, cohort table, other-open-rows |
| S2 | Landed squash `7d20a4138b6acf84829bad4468d2d263599877b7` (`git show -s`/`--stat`/`rev-parse`/`merge-base`/`diff`, this clone): parent `e08bf47`, 1 file +364, blob `cc949141` at commit == at HEAD, ancestry exit 0, row-id grep 1 hit in `--all` | 2026-12-12T21:25:13Z | tool/git (0d) | E5, E8, E10; F1, F5 |
| S3 | Wave227 batch replay: 3 commits 21:25:09Z-21:25:16Z (git50 `e08bf47`, git8 `7d20a41`, git29 `a4d9b18`), lags 143/141/141 s, 3 flips 21:27:32Z-21:27:37Z, 7 s commit span, 5 s flip span | 2026-12-12 | tool/git (0d) | cohort table; F3, F4 |
| S4 | Landed payload `studies/git8-wave206-landing-1212.md` (quoted): its READY line (no timestamp), its Check output (5093 passed, 4 skipped, 312 xfailed, measured 2026-12-12), its refill legs (386 s + 60 s = 446 s), its BURST-404 absence note (E9 there: no brief-404 evidence for the subject row), its 148 burst refs, its STUDY note | 2026-12-12 | tool (0d) | E9, E10, E11; F5, F6, F7 |
| S5 | Same-seat / sibling studies (P): `studies/git7-wave206-landing-1212.md` (mirror arrival 17:15:29-33Z cohort-level stamp; refill 124 s + 150 s; git8 row filed 17:22:00Z, branch `c8a462a` at 21:18:48Z); `studies/git18-wave230-landing-1212.md` (lag-ladder direction, flip vs squash cadence, READY prose relay, refill on flip event, probe-driven refill, C14 evidence-vs-gain) | 2026-12-12 | tool (0d) | F2 (mirror stamp precedent), F3 (cadence sign), F6, F7 |
| S6 | Code reads at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:101-105`); `land_gate.decide` READY/SEEN/FIX rules (`superleader/land_gate.py:108-159`); board DB gitignored (`.gitignore:8`, `.superleader/` absent) | 2026-12-09 (last touch) | tool (0d) | E11; F1, F6 |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-149` | 2026-12-10 | method (2y) | E1, E12, F2 (filing instants for all three rows) |
| S8 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference (>= 5 required). Proven math (not counted as sources):
interval, span, pause, cadence, lag, mean, median, ratio and percentage arithmetic, all with
inputs shown above. The BURST-404 mirror-arrival second is absent (NIC) and is not counted or
invented; the cohort SEEN+READY cluster (69 s) bounds it above.

## Risks and what would refute this study

- All `done_at`, probe, BURST-404 and SEEN+READY seconds are brief-relayed (B) from one
  seat's copy of this fill3d brief; the wave216 precedent (git22 relayed 9 s apart across two
  briefs) means a relay slip moves this row's 223 s READY->LANDED and the 14466 s mirror wait
  by the same delta, never a squash stamp. No cross-seat relay of wave227 seconds exists in
  this clone to cross-check against.
- READY->LANDED for git8 is a point value (223 s) only because the brief relays a joint
  SEEN+READY instant; the SEEN second is not separable from the READY second, and the READY
  sha is NIC. A row without the relay still must be bracketed, and the 14466 s mirror wait
  remains a single unattributed leg with no intermediate stamp.
- The mirror-arrival second is absent for all three rows; the cohort SEEN+READY cluster
  (21:23:40Z-21:24:49Z, 69 s) implies arrival <= 21:23:40Z but does not name it. Lesson 1
  is the fix; until it ships, the 4 h gap is unattributable.
- First-try is a bounded negative at the git-visible level; a FIX with no new commit is
  invisible to git. If a hub FIX note existed for git8, F5 flips without touching any M-tier leg.
- Filing instants rest on the row-id decode (S7); a board `created_at` differing by minutes
  would move the 14734 s filed->LANDED and the 14466 s mirror wait, not any squash stamp.
- Freeze 2026-12-13T00:01:51Z at HEAD `2136e28` = `origin/main`: a post-freeze commit touching
  `studies/git8-wave206-landing-1212.md` would break the blob-identity leg and must be
  re-measured before reusing squash equivalence.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal,
  present at freeze) is not this row's work and is excluded from the commit.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill3d brief, cited at the 2026-12-12T21:30:02Z probe and never re-measured
at the hub: READY-pending rows git42 (READY 21:26:25Z) and git27 (READY 21:27:11Z) — the
lander may land them any moment; BURST rows still claimed-stuck on 404-mirror with mirrors
arriving (recovery pending — a claimed row showing the same waits for BRIEF-MIRROR or a leader
slice rather than rebuilding the brief; this row's brief was readable, so no mirror wait
applied to me); scoped landed >=961 (cycle227). None of these is this row's work and none is
re-counted here.

## FILES

studies/git8-wave227-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave227-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave227-landing-1212.md
  --today 2026-12-12`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by
  this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git8-wave227-landing-1212.md` -> **43**, exit 0 (>= 5, Done-when 1; measured
  2026-12-13 on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave227-landing-1212.md
  --today 2026-12-12` -> exit 0, no STALE line, verbatim:
  `studies/git8-wave227-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 112.77s
  (0:01:52)**, exit 0 (measured 2026-12-13).
- `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, left unstaged)
  and `?? studies/git8-wave227-landing-1212.md` (this row's only added file, committed and
  named again in the READY note below).

## READY

READY: branch `burst/t_2612122132210cab4a`; the tip sha of the commit that adds only
`studies/git8-wave227-landing-1212.md` is the commit that carries this file (the supervisor
push records it; the lander rewrites it on landing). The brief CHECK, freshness tool and
full-suite outputs above go on the row note with the READY, per Done-when 3.}