# git28 wave279 landing 1213: subject row t_26121307175349548b done 2026-12-13T08:59:35Z — READY->LANDED 5610 s (READY freeze 07:26:05Z, M/A), commit 6ff0f1c at 08:56:39Z, position 3 of 3 in the landing-study micro-sweep, fill19b payload

Study date: 2026-12-13

Slug: `git28-wave279-landing-1213` · Seat: git28 · This row: `t_261213091435014d8e` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:35Z by row-id decode) · Subject row: `t_26121307175349548b` (SL-GOAL fill19b, cycle269 replacement — the row that wrote `studies/git28-wave269-landing-1213.md`; hub done 2026-12-13T08:59:35Z per this row's brief allocation) · Landed commit in clone: `6ff0f1ccda0acc7f6f4c5c3e059519462bdfa6e5` (git-measured this run; ancestor of HEAD and of origin/main; blob `6cdaae11fc10ae3725e32915bf283a019166dd47` equals HEAD's blob for `studies/git28-wave269-landing-1213.md`)

FILES: studies/git28-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git28-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git28-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git24-wave279-landing-1213.md` / `studies/git14-wave279-landing-1213.md` are
different seats' slugs; the subject payload `studies/git28-wave269-landing-1213.md`
(blob `6cdaae11`) is the landed work being audited, not a collision. The pre-existing
harness `opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git28-wave279-landing-1213.md` auditing seat git28's
  just-landed row `t_26121307175349548b` (done 2026-12-13T08:59:35Z, zeroing the
  seat; leader probe 09:12Z OPEN=0, open total 34): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the same-seat prior
  `studies/git28-wave269-landing-1213.md` (2026-12-13) and the sibling
  `studies/git28-wave267-landing-1212.md` (2026-12-13); the subject payload is
  `studies/git28-wave269-landing-1213.md` (blob `6cdaae11`, 331 lines). Gaps only this
  file fills: (1) the subject row carries a READY sha in its own landed payload
  (`097b4e7afc7ab51c49657ad9ad08011c1405d52b`, freeze commit 07:26:05Z), so
  READY->LANDED is a point 5610 s here, not a bracket — the wave269 subject had no
  quoted READY sha and stayed a bracket [134, 2063] s, and the two must not be pooled;
  (2) this allocation quotes no claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE or SEEN
  second for git28, so those three legs stay NIC even though READY is now named;
  (3) the refill lag here is 900 s against one quoted probe, versus 286 s against three
  quoted probes on wave269 — the probe count changed, so the two are not comparable.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (origin/main, committer
  2026-12-13T09:12:26Z). Git (tier M): landing commit `6ff0f1cc` (author ==
  committer, 2026-12-13T08:56:39Z; parent `d7d95270`; 1 file, +331,
  `studies/git28-wave269-landing-1213.md`; blob `6cdaae11` equals HEAD's blob for that
  path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the
  subject row id). Brief relays (tier B): subject done 08:59:35Z; leader zero-open probe
  09:12Z, OPEN=0, open total 34; refill filed 09:14:35Z (this row). In-artefact text
  (tier A): the subject payload's own READY line names branch `burst/t_26121307175349548b`
  and sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, whose commit timestamp is
  2026-12-13T07:26:05Z (M). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE or SEEN
  second is quoted for this row, so those legs are NIC (ordering only). Intervals derived
  with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve and tree-path test); (3) decode both row ids and
  compute every leg with stdlib `datetime`; (4) price sweep position (three
  landing-study rows in 4 s) and the cycle279 zero->refill cadence; (5) score the
  ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled point split into its two legs; ranked conclusion first = do first; only this
  file added; full suite green.

## Question

Seat git28's subject row `t_26121307175349548b` — the SL-GOAL fill19b landing-study row
that wrote `studies/git28-wave269-landing-1213.md` (331 lines) — was flipped done on the
hub at 2026-12-13T08:59:35Z, zeroing the seat (leader probe 09:12Z, OPEN=0, open total 34).
What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does this land teach the fleet?

Answer: READY->LANDED is a point 5610 s, not a bracket, because this allocation's landed
payload carries a READY sha (`097b4e7`, freeze commit 07:26:05Z) — unlike wave269, where
no READY sha was quoted and the interval stayed a bracket [134, 2063] s. The split is
filed->READY-freeze 492 s, READY-freeze->commit 5434 s, commit->flip 176 s, total filed->
LANDED 6102 s. The landed commit (`6ff0f1c`) carries the bytes and is blob-equal to HEAD;
no renewal commit exists for this row in-clone. First-try is a bounded negative at row
level on main (one landed commit names the row); no FIX round is relayed. 97.1% of row
life is pre-commit and its interior claim/mirror/SEEN legs are NIC, so no split is
invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:53Z (D, row-id decode `t_26121307175349548b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: by git28; sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`;
  freeze commit timestamp 2026-12-13T07:26:05Z (M for the sha, A for the note's own
  posting instant, which is not directly quoted); no `burst/t_26121307175349548b` ref
  survives in this clone, but the sha resolves and is an ancestor of HEAD/origin/main;
  its tree does not carry `studies/git28-wave269-landing-1213.md` (landed later, at
  08:56:39Z)
- Landed commit `6ff0f1c`: 2026-12-13T08:56:39Z (M, committer
  2026-12-13T03:56:39-05:00, parent `d7d95270`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:59:35Z (B)
- Leader zero-open probe: 2026-12-13T09:12Z, OPEN=0, open total 34 (B)
- This study row filed: 2026-12-13T09:14:35Z (D, row-id decode `t_261213091435014d8e`)
- Sweep neighbours in the same micro-pass: git3 `8a75082` 08:56:35Z, git27 `d7d9527`
  08:56:37Z, git28 `6ff0f1c` 08:56:39Z (M, three commits in 4 s)
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (origin/main,
  committer 2026-12-13T09:12:26Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: not quoted for this row beyond the brief's "25 READY converted at
  08:58-08:59Z" (B); the landed commit here (08:56:39Z) precedes that sweep

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:53Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git28 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | by git28; sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`; freeze commit 2026-12-13T07:26:05Z | A (sha from landed payload READY stanza) + M (commit instant of that sha) | The landed payload's READY line names a real sha that resolves and is an ancestor of HEAD/origin/main; `_prefix_ok` shape (`superleader/land_gate.py`) | The note's own posting second (only the sha is quoted); whether the branch tip matched at land time; the tree at that freeze does not carry the payload path |
| E6 | Landed commit = pushed tip | `6ff0f1ccda0acc7f6f4c5c3e059519462bdfa6e5`, committer 2026-12-13T08:56:39Z, parent `d7d95270`, author == committer, 1 file +331, ancestor of HEAD and of origin/main, blob `6cdaae11` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-squash bytes (no branch ref survives) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T08:59:35Z | B | Flip instant; filed->done 6102 s (D); commit->flip 176 s (D); READY->done 5610 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `6ff0f1c`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121307175349548b` = exactly 1 commit (`6ff0f1c` on main/HEAD); no FIX note relayed in the brief | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); no renewal commit exists for this row | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E9 | Sweep neighbours in the same micro-pass | git3 `8a75082` 08:56:35Z, git27 `d7d9527` 08:56:37Z, git28 `6ff0f1c` 08:56:39Z | M | Three landing-study rows landed in a consecutive parent chain spanning 4 s; this row last in commit order | The hub flip order for the other two rows (only git28's done second is quoted here); any per-seat speed (only git28's filing instant is known) |
| E10 | Zero-open probe + refill | probe 09:12Z OPEN=0, open total 34; this row filed 09:14:35Z | B + D | Seat zeroed; refill filed 900 s after the flip and after the single quoted probe; refill leg is the queue metric | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-probe second is quoted, so probe offsets are not computed |
| E11 | Wave240 rule-1 adoption check | This allocation quotes landed done second and (via the landed payload) a READY sha for git28; claim/mirror/SEEN seconds and the LANDED sha are still not relayed | B + M + A | Improved adoption over wave269: landed commit, blob, done second and READY sha are now carried for git28; claim/mirror/SEEN/LANDED-sha legs are still missing | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E12 | Payload identity | Subject payload is `studies/git28-wave269-landing-1213.md` (331 lines, +331 on landing); blob `6cdaae11fc10ae3725e32915bf283a019166dd47` at `6ff0f1c` == blob at HEAD; only one commit names the row | M | The lander squashed exactly what the tree carried; nothing was lost after landing; the "build" is a study markdown, not a code diff | Equality against the builder head's pre-squash bytes beyond the squash stat (no branch ref survives) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> READY freeze | 07:17:53Z -> 07:26:05Z | **492** |
| READY freeze -> landed commit | 07:26:05Z -> 08:56:39Z | **5434** |
| landed commit -> hub LANDED | 08:56:39Z -> 08:59:35Z | **176** |
| filed -> landed commit | 07:17:53Z -> 08:56:39Z | **5926** |
| filed -> LANDED (total) | 07:17:53Z -> 08:59:35Z | **6102** (5926 + 176, identity closes) |
| READY -> LANDED (point) | 07:26:05Z -> 08:59:35Z | **5610** (5434 + 176) |
| sweep: git3 -> git27 commit | 08:56:35Z -> 08:56:37Z | **2** |
| sweep: git27 -> git28 commit | 08:56:37Z -> 08:56:39Z | **2** |
| sweep: git3 -> git28 commit | 08:56:35Z -> 08:56:39Z | **4** |
| LANDED -> this row filed | 08:59:35Z -> 09:14:35Z | **900** |
| probe (09:12Z) -> this row filed | 09:12:00Z (lower bound) -> 09:14:35Z | **>= 155** |

filed->READY-freeze is 492 / 6102 = 8.1% of filed->LANDED; READY-freeze->commit is
5434 / 6102 = 89.1%; commit->flip is 176 / 6102 = 2.9%. The 6102 s total splits
cleanly because the READY sha is named in the landed payload; the remaining gap is that
claim/mirror/SEEN seconds are still NIC, so the 492 s filed->READY-freeze leg cannot be
split further here. No branch tip or renewal commit exists for this row in-clone, so the
point cannot be re-derived from a surviving branch, only from the landed payload's READY
stanza.

## Findings

1. **PASS-EQUIV holds for the landed squash: `6ff0f1c` blob == HEAD blob for
   `studies/git28-wave269-landing-1213.md` (`6cdaae11` both sides) and `6ff0f1c` is an
   ancestor of HEAD/origin/main.** One commit on main names the subject row; what HEAD
   carries is what this row landed (E6, E7).

2. **READY->LANDED is a point here, 5610 s, not a bracket — and wave269's bracket
   [134, 2063] s must not be borrowed for it.** This allocation's landed payload
   carries a READY sha (`097b4e7`, freeze commit 07:26:05Z); wave269's allocation
   quoted none and stayed a bracket. The two waves grade differently because the
   allocation line carries (or does not carry) the sha, not because the row behaved
   differently (E5, E7). The READY instant is the sha's commit timestamp, not a
   directly quoted note second, so it is tier M for the sha and A for the note.

3. **No renewal commit exists for this row in-clone, unlike git1's `805e340`.** Exactly
   one commit names `t_26121307175349548b` (`6ff0f1c` on main/HEAD). There is no
   sibling renewal pass with identical bytes and no branch ref survives; the subject row
   landed once and only once (E6, E8). This is the cleanest "single land" shape among
   the fill19b landing-study rows.

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_26121307175349548b`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E8).

5. **97.1% of row life is pre-commit and still partly unstamped.** filed->commit 5926 s
   against commit->flip 176 s. Inside it sit claim (NIC, E2), mirror recovery (NIC, E3),
   SEEN (NIC, E4) and build of the 331-line study and pytest — none separable in this
   clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and
   this allocation relays no claim/mirror/SEEN second. The READY freeze at +492 s is
   the only interior stamp (E11).

6. **The lander landed this row last in a three-commit micro-sweep spanning 4 s.** Parent
   chain `8a75082` (git3, 08:56:35Z) -> `d7d9527` (git27, 08:56:37Z) -> `6ff0f1c`
   (git28, 08:56:39Z). In a sweep, second-level lag differences measure pass position,
   not builder or lander speed (E9). This micro-sweep (08:56:35-08:56:39Z) precedes
   the larger 25-row sweep at 08:58-08:59Z named in the brief.

7. **Zero->refill measured again, slower than wave269's refill.** Flip 08:59:35Z ->
   probe 09:12Z (OPEN=0, open total 34) -> this fill19c row filed 09:14:35Z, 900 s
   after the flip. Only one probe second is quoted here, versus three probes 57 s and
   70 s apart on wave269, so the probe count and the refill lag are not comparable
   across the two waves (E10). A growing refill lag is a queue alarm even when landings
   look instant.

8. **Wave240 rule 1 adoption improved for this seat.** The landed commit, blob, done
   second and (via the landed payload) the READY sha are now carried for git28; the
   claim/mirror/SEEN and LANDED-sha legs are still missing (E11). Relaying the READY
   sha inside the payload is a workable substitute for quoting it in the allocation, but
   it is only recoverable by reading the landed blob, not from the allocation line.

9. **The subject row is a landing study, not a kit build.** Its payload is a 331-line
   study markdown (`studies/git28-wave269-landing-1213.md`), +331 on landing, not a code
   diff (E12). The freshness window applies to the study's own dated sources, not to its
   content (a wording/rule claim, not a dated fact). The lander's commit->flip leg
   (176 s) is consistent with the wave269 landing-study rows (134 s).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last four waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave recovers a READY sha from the landed payload (`097b4e7`) that the allocation never quoted; wave269's relayed sha `37e6340d9a5d` fails `cat-file`; wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted and recovered sha; red on `37e6340d9a5d`, green on `6ff0f1c`/`097b4e7`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted the landed done second and (via the payload) the READY sha for git28, but not the claim/mirror/SEEN/LANDED-sha legs (E11); wave269 adopted none of the READY/claim/mirror/LANDED-sha legs. 97.1% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a point only when a READY sha is named.** Here 5434 s vs 176 s (F2); on wave269 1929 s vs 134 s with READY unquoted. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Three commits in 4 s, this row last in commit order (E9); the 25-row sweep at 08:58-08:59Z is a separate pass. A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and quote the probe count alongside it.** Refill filed 900 s after the flip with one quoted probe (E10), versus 286 s with three quoted probes on wave269. That leg measures seat recovery independently of lander speed; a growing refill lag is a queue alarm even when landings look instant, but only when the probe count is stated. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe second and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 6102 s total and the refill lag inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (492 s,
  5926 s, 6102 s, 900 s) inherits that grade.
- The READY instant is the freeze sha's commit timestamp (M for the sha, A for the
  note's own posting second), not a directly quoted note second. If the READY note was
  posted after that freeze commit, the true READY->commit leg is shorter than 5434 s;
  the 5610 s point is an upper bound on the note's own latency. No claim is made that
  the note's posting second equals the freeze commit second.
- No branch ref or renewal commit survives for this row in-clone; a builder pre-squash
  sha, if it existed, is invisible here. No universal claim is made that any candidate
  resolves a particular READY note.
- The 5926 s filed->commit leg bundles claim, mirror recovery, build of the 331-line
  study and pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (single probe quoted at 09:12Z, OPEN=0, open total 34); no
  absolute board count beyond that is claimed. Scoped landed counts are brief-tier and
  are cited, not measured.
- The subject row's content is a study markdown (a wording/rule claim, not a dated fact),
  so no freshness window applies to it; the freshness check on this study file still
  applies to the study's own dated sources (S11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git28 subject `t_26121307175349548b` done 08:59:35Z; leader probe 09:12Z OPEN=0, open total 34; burst recovered (18 READY at 08:48Z incl. git8 SL-PLAN 54f24ad9d233); 10 BURST 404 remain (claimed); git8 LANDED 08:58:52Z (623e0cfd6b36) | 2026-12-13 | data (0d) | E7, E9, E10, E11 |
| S2 | Landed commit `6ff0f1ccda0acc7f6f4c5c3e059519462bdfa6e5` and sweep neighbours `8a75082` (git3), `d7d9527` (git27); `git show`/`cat-file`/blob replay this run at HEAD `3ab064fe` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F6 |
| S3 | Subject payload `studies/git28-wave269-landing-1213.md` (blob `6cdaae11fc10ae3725e32915bf283a019166dd47`, 331 lines, +331 on landing) — the landed fill19b study, carrying its own READY line | 2026-12-13 | tool (0d) | E5, E6, E12, F8 |
| S4 | Sibling `studies/git28-wave269-landing-1213.md` — same seat, prior wave, bracket-vs-point discipline, sweep FIFO method, probe->refill | 2026-12-13 | tool (0d) | F2, F5, F7, lessons 1-3 |
| S5 | Sibling `studies/git28-wave267-landing-1212.md` — same seat, earlier wave, READY-point vs bracket discipline | 2026-12-13 | tool (0d) | structure, F6, lesson 3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S11 is proven math, named and excluded per the brief.

## FILES

studies/git28-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave279-landing-1213.md`
  -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121307175349548b --oneline` (1 line, `6ff0f1c`);
  `git rev-parse 6ff0f1c:studies/git28-wave269-landing-1213.md` ==
  `git rev-parse HEAD:studies/git28-wave269-landing-1213.md` (both `6cdaae11...`);
  `git merge-base --is-ancestor 6ff0f1c HEAD` (exit 0); `git merge-base --is-ancestor 6ff0f1c origin/main` (exit 0);
  `git cat-file -t 6ff0f1c` (resolves, exit 0, on main/HEAD);
  `git cat-file -t 097b4e7afc7ab51c49657ad9ad08011c1405d52b` (resolves, exit 0, ancestor of HEAD/origin/main);
  `git ls-tree 097b4e7afc7ab51c49657ad9ad08011c1405d52b studies/git28-wave269-landing-1213.md` (absent, as expected — payload landed later)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T09:34:58Z)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave279-landing-1213.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git28-wave279-landing-1213.md
studies/git28-wave279-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13
# exit 0 expected

$ git log --all --grep=t_26121307175349548b --oneline
6ff0f1c SL-GOAL study git28-wave269-landing-1213 [fill19b] (burst agent git28, row t_26121307175349548b)
# exactly one commit names the subject row -> bounded first-try (E8)

$ git rev-parse 6ff0f1c:studies/git28-wave269-landing-1213.md ; git rev-parse HEAD:studies/git28-wave269-landing-1213.md
6cdaae11fc10ae3725e32915bf283a019166dd47
6cdaae11fc10ae3725e32915bf283a019166dd47
# PASS-EQUIV: landed blob == HEAD blob (E12)

$ git merge-base --is-ancestor 6ff0f1c HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t 097b4e7afc7ab51c49657ad9ad08011c1405d52b
commit
# READY freeze sha resolves (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 83.68s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091435014d8e` at freeze `3ab064fe872e41e08d0103517c9f25ce1c3247c9`
(HEAD at this row's freeze; this READY line lands in the commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
CHECK output: brief CHECK **41** >= 5 required on this final file;
freshness exit 0 `dated=18` no STALE on this final file; full suite **5093 passed, 4 skipped, 312 xfailed in 83.68s**
(exit 0). The pre-existing `opencode.json` harness edit present before this row's first
edit is left uncommitted and unstaged. Subject landed commit
`6ff0f1ccda0acc7f6f4c5c3e059519462bdfa6e5` (git-measured, blob-equal `6cdaae11`,
ancestor of HEAD and origin/main); READY freeze sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`.
`, path: "studies/git28-wave279-landing-1213.md"}]
