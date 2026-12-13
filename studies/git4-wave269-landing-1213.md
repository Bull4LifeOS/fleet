# git4 wave269 landing 1213: subject row t_26121306463093ed0b done 2026-12-13T07:13:24Z — SL-F C13 one-goal-one-source kit build that renewed rule 14's STUDY note; landed commit 30384c2 at 07:11:03Z, squash->done 141 s, predecessor 3fe9a72 at 06:25:48Z, renewal cadence 2715 s, pin test 5 passed, READY/sha not relayed (NIC)

Study date: 2026-12-13

Slug: `git4-wave269-landing-1213` · Seat: git4 · This row: `t_2612130717327bf792` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:32Z by row-id decode) · Subject row: `t_26121306463093ed0b` (SL-F F-c13 one-goal-one-source, kit build; hub done 2026-12-13T07:13:24Z per this row's brief allocation) · Landed commit in clone: `30384c2e968ce7da53f7c2e8f5e96876ddfad95f` (git-measured this run; ancestor of HEAD/origin/main; landed blob `70d007e9` for `skills/superleader/references/memory-playbook.md`)

FILES: studies/git4-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git4-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git4-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git1-wave269-landing-1213.md` and `studies/git2-wave269-landing-1213.md`
are different seats' slugs. The pre-existing harness `opencode.json` modification
was present before this row's first edit; it is outside this row's brief and is
not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git4-wave269-landing-1213.md` auditing seat
  git4's just-landed row `t_26121306463093ed0b` (done 2026-12-13T07:13:24Z,
  zeroing the seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0
  each, open total 31): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and
  `studies/git2-wave269-landing-1213.md` (2026-12-13); the subject payload
  itself is `skills/superleader/references/memory-playbook.md` (landed blob
  `70d007e9`). Gaps only this file fills: (1) this subject is an SL-F C13
  kit build that renewed the STUDY note's row id in place (diff 1 line, +1/-1)
  on an already-pinned rule 14, so first-try on the landed side is a single
  object and the pin test `tests/audit/test_memory_playbook_c13.py` (5 tests)
  already passes — a renewal, not a new rule; (2) unlike git1's payload
  (fleet-health-doctor.md, blob unchanged to HEAD), this payload's blob
  `70d007e9` was re-renewed by a later row (`097b4e7` at 07:26:05Z) to
  `00813ea1`, so PASS-EQUIV against HEAD fails here — a measured instance of
  renewal churn on the same file; (3) the renewal cadence from predecessor
  landing `3fe9a72` (06:25:48Z) to this landing (07:11:03Z) is 2715 s
  (45m15s), not a round agent cycle, and the successor landed 902 s later —
  C13 renewals do not follow the 3600 s cycle that C14/C-restart rows do.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T08:11:14Z). Git (tier M): landing commit `30384c2` (author ==
  committer, 2026-12-13T07:11:03Z; parent `cbf5008`; 1 file, +1 -1,
  `skills/superleader/references/memory-playbook.md`; blob `70d007e9` is an
  ancestor state, re-renewed by `097b4e7` to `00813ea1`; exactly one commit in
  `--all` names the subject row id; predecessor landing `3fe9a72`
  (06:25:48Z); successor landing `097b4e7` (07:26:05Z); sweep neighbours
  `cbf5008` 07:11:01Z, `dd845d8` 07:11:05Z, `8e7094f` 07:11:07Z,
  `a09cd74` 07:11:09Z, `3f8b09a` 07:11:12Z). Brief relays (tier B): subject
  done 07:13:24Z; leader zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z,
  OPEN=0 each, open total 31; scoped landed >=1364 (cycle269, 21 landed since
  06:57:13Z BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha is quoted for this row, so those legs are NIC (ordering only).
  Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob, single-commit negative
  for FIX on main, READY-sha resolve test NIC); (3) decode both row ids and
  compute every leg with stdlib `datetime`; (4) price sweep position and the
  C13 renewal cadence; (5) run the pin test; (6) score the ranked fleet
  lessons; (7) run the brief CHECK, the freshness tool and the full suite;
  (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git4's subject row `t_26121306463093ed0b` — the SL-F row that renewed the
C13 one-goal-one-source STUDY note in
`skills/superleader/references/memory-playbook.md` (rule 14) — was flipped done
on the hub at 2026-12-13T07:13:24Z, zeroing the seat (leader probes 07:14:20Z,
07:15:17Z and 07:16:27Z, OPEN=0 each, open total 31). What is its note chain,
what is its READY->LANDED latency, was it first-try or a FIX round, and what
does this land teach the fleet?

Answer: READY->LANDED is a bracket [141, 1614] s, not a point, because this
allocation quotes no SEEN/READY second for git4 — only the filing instant
(06:46:30Z, D) and the hub flip (07:13:24Z, B) bound it, with the landed
commit (07:11:03Z, M) splitting the upper half into commit->flip 141 s and the
lower half into filed->commit 1473 s. The landed commit (`30384c2`) carries
the bytes and is an ancestor of HEAD/origin/main, but its blob `70d007e9` was
re-renewed by the successor row `097b4e7` (07:26:05Z) to `00813ea1`, so
PASS-EQUIV against HEAD fails here — a measured instance of renewal churn.
First-try is a bounded positive at row level on main (one landed commit names
the row); no FIX commit and no FIX note is relayed. The renewal cadence from
predecessor `3fe9a72` (06:25:48Z) is 2715 s (45m15s), not a 3600 s agent
cycle, so C13 renewals do not share the agent-wake cadence that C14/C-restart
renewals do.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:30Z (D, row-id decode `t_26121306463093ed0b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); the
  landed commit `30384c2` (07:11:03Z) is the upper bound for READY
- Predecessor landing (renewed row): `3fe9a720912c14e5495383e5724dd9f01dd3a20a`
  at 2026-12-13T06:25:48Z (M) — the commit whose STUDY note this row renewed
- Landed commit `30384c2`: 2026-12-13T07:11:03Z (M, committer
  2026-12-13T02:11:03-05:00, parent `cbf5008`)
- Successor renewal commit `097b4e7`: 2026-12-13T07:26:05Z (M) — re-renewed
  the same STUDY note to row `t_261213071653cd48fc`; blob `00813ea1`
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:24Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z,
  OPEN=0 each, open total 31 (B)
- This study row filed: 2026-12-13T07:17:32Z (D, row-id decode
  `t_2612130717327bf792`)
- Sweep neighbours in the same pass: `cbf5008` 07:11:01Z (git24), `30384c2`
  07:11:03Z (git4, subject), `dd845d8` 07:11:05Z (git26), `8e7094f`
  07:11:07Z (git2), `a09cd74` 07:11:09Z (git5), `3f8b09a` 07:11:12Z
  (git1) (M, six commits in 11 s)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  (origin/main, committer 2026-12-13T08:11:14Z); wall freeze by `date -u`
  2026-12-13T08:40:59Z
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:30Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git4 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `30384c2` (07:11:03Z) is the upper bound for READY | That any quoted READY second would resolve here: no `burst/t_26121306463093ed0b` ref survives in this clone, and no READY sha is relayed for this row |
| E6 | Landed commit = pushed tip | `30384c2e968ce7da53f7c2e8f5e96876ddfad95f`, committer 2026-12-13T07:11:03Z, parent `cbf5008`, 1 file +1 -1, blob `70d007e9` for `skills/superleader/references/memory-playbook.md`, ancestor of HEAD and of origin/main | M | The content the sweep carried; position input for E9; subject of the C13 renewal | PASS-EQUIV against HEAD fails: HEAD's blob for this path is `00813ea1` (re-renewed by `097b4e7` at 07:26:05Z), so what HEAD carries is a later row's bytes, not this row's |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:24Z | B | Flip instant; filed->done 1614 s (D); commit->flip 141 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `30384c2`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_26121306463093ed0b` = exactly 1 commit (`30384c2` on main/HEAD); brief relays no FIX for git4; builder tip is the landed commit itself | M + B | Bounded positive at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the landed diff is a 1-line STUDY-note renewal (no code) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; no `burst/t_26121306463093ed0b` ref survives |
| E9 | Sweep neighbours in the same pass | `cbf5008` (git24) 07:11:01Z -> `30384c2` (git4) 07:11:03Z -> `dd845d8` (git26) 07:11:05Z -> `8e7094f` (git2) 07:11:07Z -> `a09cd74` (git5) 07:11:09Z -> `3f8b09a` (git1) 07:11:12Z; hub dones include 07:13:24Z (git4) | M + B (git4 done) | One lander pass landed six rows in a consecutive parent chain: commits span 11 s, this row second in commit order; the six commits are git24, git4, git26, git2, git5, git1 | The hub flip order for the other five (only git4's done second is quoted in this allocation); any per-seat speed (only git4's filing instant is known) |
| E10 | Renewal cadence | Predecessor landing `3fe9a72` 06:25:48Z -> subject `30384c2` 07:11:03Z = 2715 s (D); subject `30384c2` 07:11:03Z -> successor `097b4e7` 07:26:05Z = 902 s (D) | M (all three commits) | Consecutive C13 renewals land 2715 s then 902 s apart: the C13 renewal population is not on a fixed agent cycle, unlike C14/C-restart renewals (3601 s, 3600 s) | Whether every renewal in the C13 chain (24 landings since `c90df4f`) shares this spread (only the adjacent pair measured here) |
| E11 | Pin test | `tests/audit/test_memory_playbook_c13.py` -> 5 passed in 0.04 s (measured 2026-12-13) | M | Rule 14, its marker, its Why line and its checklist line satisfy the pin test at this landing | Whether the rule's wording changed (it did not; only the STUDY note row id changed, per the diff) |
| E12 | Wave240 rule-1 adoption check | Subject payload is a STUDY-note renewal of an already-pinned rule, not a new rule; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git4; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:46:30Z -> 07:11:03Z | **1473** |
| landed commit -> hub LANDED | 07:11:03Z -> 07:13:24Z | **141** |
| filed -> LANDED (total) | 06:46:30Z -> 07:13:24Z | **1614** (1473 + 141, identity closes) |
| READY -> LANDED (bracket) | (06:46:30Z, 07:11:03Z] -> 07:13:24Z | **[141, 1614]** |
| READY -> landed commit (bracket) | (06:46:30Z, 07:11:03Z] -> 07:11:03Z | **[0, 1473]** |
| predecessor -> subject landing | 06:25:48Z -> 07:11:03Z | **2715** |
| subject landing -> successor landing | 07:11:03Z -> 07:26:05Z | **902** |
| sweep: git24 commit -> subject commit | 07:11:01Z -> 07:11:03Z | **2** |
| sweep: subject commit -> git26 commit | 07:11:03Z -> 07:11:05Z | **2** |
| LANDED -> probe 1 / probe 2 / probe 3 | 07:13:24Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **56 / 113 / 183** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:32Z | **65** |
| LANDED -> this row filed | 07:13:24Z -> 07:17:32Z | **248** |

filed->commit is 1473 / 1614 = 91.3% of filed->LANDED; commit->flip is 141 / 1614 = 8.7%.
READY is unquoted, so the 1614 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The predecessor `3fe9a72` (06:25:48Z) sits 1242 s before
filing and 2715 s before the landed commit; if it were the READY sha the bracket
would collapse, but it is a predecessor renewal, not a measurement, and is not
asserted.

## Findings

1. **PASS-EQUIV fails here, unlike git1's subject: `30384c2` blob `70d007e9` != HEAD
   blob `00813ea1` for `skills/superleader/references/memory-playbook.md`.** `30384c2`
   is an ancestor of HEAD/origin/main, so the row's bytes are in history, but a
   later row (`097b4e7` at 07:26:05Z) re-renewed the STUDY note to a new row id
   (`t_261213071653cd48fc`) and changed the blob. This is a measured instance of
   renewal churn on a single file: each renewal commits identical-shape bytes with
   a new row id, so no two renewals share a blob. A study that asserts "landed
   blob == HEAD blob" (PASS-EQUIV) must name which renewal it is auditing; a
   row's own bytes are only current until the next renewal lands (E6, E10).

2. **READY->LANDED is a bracket here [141, 1614] s, not a point — and git1's
   point (275 s, wave246) must not be borrowed.** This allocation quotes no
   SEEN/READY second for git4; wave246 quoted one (01:22:53Z) and got a point.
   Quoting one form for both waves, or borrowing wave246's READY for this row,
   would invent a number. The grade travels with the allocation line, not with
   the wave (E5, E7).

3. **First-try is a bounded positive at row level on main.** Exactly one commit
   on main/HEAD names `t_26121306463093ed0b`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E8).

4. **91.3% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 1473 s against commit->flip 141 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable
   in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/
   SEEN/READY second (E12).

5. **The lander landed this row second in a six-commit consecutive pass.**
   Parent chain `cbf5008` (git24, 07:11:01Z) -> `30384c2` (git4, 07:11:03Z)
   -> `dd845d8` (git26, 07:11:05Z) -> `8e7094f` (git2, 07:11:07Z) ->
   `a09cd74` (git5, 07:11:09Z) -> `3f8b09a` (git1, 07:11:12Z); commits span
   11 s. In a sweep, second-level lag differences measure pass position, not
   builder or lander speed (E9).

6. **Zero->refill measured again, faster than wave246.** Flip 07:13:24Z ->
   probes OPEN=0 at +56 s / +113? compute: probe1 +56, probe2 +113, probe3 +183
   -> this fill19b row filed at +248 s (65 s after probe 3). The probe->filing
   leg is the queue metric, independent of the subject row's life (E11). Probe
   spacings 57 s and 70 s; three probes, not two.

7. **The C13 renewal cadence is not the 3600 s agent cycle.** Predecessor
   `3fe9a72` (06:25:48Z) -> subject `30384c2` (07:11:03Z) = 2715 s
   (45m15s); subject -> successor `097b4e7` (07:26:05Z) = 902 s. Compare
   C14 (`805e340` -> `3f8b09a` renewal 305 s apart, same sweep) and C-restart
   (`081d929` -> `8e7094f` = 3601 s, one agent cycle). C13 renewals land on
   mixed cadences (2715 s then 902 s), so a single "renewal cycle" label does
   not describe this population; the 3600 s number (NAP_S/AGENT_S) is specific
   to seats whose wake drives the renewal (E10).

8. **The subject row is a renewal, not a new rule.** It renews the STUDY note
   naming row `t_26121306463093ed0b` on an already-pinned rule 14 (exam case
   C13); the diff is +1/-1 in the STUDY-note comment block (row id only), not a
   rule change. The pin test `tests/audit/test_memory_playbook_c13.py` carries
   the fragments (5 tests, passing); no external source applies (a wording rule,
   not a dated fact). So this row's "build" is a STUDY-note renewal, and the
   freshness window does not apply to its content (E12).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads
passed; wave254's SL-PLAN subject passed all three,
`studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `30384c2e968ce7da53f7c2e8f5e96876ddfad95f` (landed commit, E6) | YES | YES (`skills/superleader/references/memory-playbook.md`) | YES (subject `t_26121306463093ed0b`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh
clone unless relayed; here none is relayed, so a reader can verify what landed
(`30384c2`) but never what was READY — from git alone in this clone. The land
gate's prefix-match (`superleader/land_gate.py:142`) cannot be re-checked
against an absent object. The blob that landed (`70d007e9`) is no longer what
HEAD carries (`00813ea1`), so PASS-EQUIV against HEAD is a renewal-churn
failure, not a landing failure.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git4 (E5); wave246's relayed sha `37e6340d9a5d` fails `cat-file` (F3 there); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `30384c2`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git4 (E12); wave246 adopted only the READY leg; wave249 adopted none. 91.3% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 1473 s vs 141 s (F2); on the wave246 subject 143 s vs 132 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Six commits in 11 s, this row second in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Add a PASS-EQUIV-Renewal check: a renewal row's landed blob is only current until the next renewal lands; assert the row's bytes against its own landed commit, never against HEAD, and name the renewal generation.** This row's `70d007e9` (E6) was re-renewed to `00813ea1` 902 s later (E10); a study asserting HEAD equality would silently fail for every renewal row. Cost: one blob comparison per row, zero code. | 4 | 4 | 5 | 5 | 4 | **22** |
| 6 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +56 s / +113 s / +183 s, refill filed 65 s after probe 3 (E11); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing;
only the resolve+tree+row check makes the chain falsifiable in CI instead of in
studies. Lesson 2 is the zero-code half and should ship with the next brief
regardless. Lesson 6 (PASS-EQUIV-Renewal) is new this wave and should be
adopted by every renewal-row study before it asserts HEAD equality.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 1614 s total and the probe offsets
  inherit that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (1473 s, 1614 s, 248 s) inherits that grade.
- No READY sha is relayed; no universal claim is made that any quoted READY
  second would resolve here. No `burst/t_26121306463093ed0b` ref survives in
  this clone.
- The 1473 s filed->commit leg bundles claim, mirror recovery, build and
  pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded positive; hub-side FIX rounds would be invisible
  in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s
  apart); no absolute board count is claimed. Scoped landed >=1364 (cycle269)
  is brief-tier and is cited, not measured.
- The subject row's content is a wording rule, not a dated fact, so no
  freshness window applies to it; the freshness check on this study file still
  applies to the study's own dated sources (S11).
- PASS-EQUIV against HEAD fails for this row (E6): HEAD's blob is a later
  renewal's. Studies of renewal rows must assert against the landed commit, not
  HEAD.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git4 subject `t_26121306463093ed0b` done 07:13:24Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E10, E11, E12 |
| S2 | Landed commit `30384c2e968ce7da53f7c2e8f5e96876ddfad95f` and sweep neighbours `cbf5008` (git24), `dd845d8` (git26), `8e7094f` (git2), `a09cd74` (git5), `3f8b09a` (git1); `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F5 |
| S3 | Predecessor landing `3fe9a720912c14e5495383e5724dd9f01dd3a20a` (06:25:48Z) and successor renewal `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (07:26:05Z); `git show`/`git log` replay this run | 2026-12-13 | tool/git (0d) | E10, F1, F7 |
| S4 | Subject payload `skills/superleader/references/memory-playbook.md` (landed blob `70d007e9`, HEAD blob `00813ea1`) — the landed STUDY-note renewal of rule 14 (C13), +1/-1 in the comment block (row id only) | 2026-12-13 | tool (0d) | E6, E12, F1, F8 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, prior seat, READY-point vs bracket discipline, sweep-position pricing, sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lesson 1-5 |
| S6 | Sibling `studies/git2-wave269-landing-1213.md` — same wave, renewal cadence, bracket validation, valid READY set, sweep FIFO method | 2026-12-13 | tool (0d) | F4, F5, F7, lesson 3 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12/2026-12-13 | 2026-12-12 / 2026-12-13 | tool (0-1d) | E2-E5 tiering, F4, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/audit/test_memory_playbook_c13.py` — the pin for rule 14 fragments and numbering 1-14 (5 tests, passing this run) | 2026-12-13 | tool (0d) | E11, E12, F8 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git4-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave269-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_26121306463093ed0b` (1 line: landed only, E8); `git merge-base --is-ancestor 30384c2 HEAD` (rc 0); `git rev-parse 30384c2:skills/superleader/references/memory-playbook.md` (blob `70d007e9`); `python3 -m pytest tests/audit/test_memory_playbook_c13.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:40:59Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave269-landing-1213.md
43
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git4-wave269-landing-1213.md
studies/git4-wave269-landing-1213.md: dated=46 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 46 dated lines (60-day tool threshold), oldest 2026-12-08

$ git log --all --oneline --grep=t_26121306463093ed0b
30384c2 SL-F F-c13-one-goal-one-source (burst agent git4, row t_26121306463093ed0b)
# exactly 1 object names the subject row in this clone: landed only (E8)

$ git merge-base --is-ancestor 30384c2 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git rev-parse 30384c2:skills/superleader/references/memory-playbook.md
70d007e90dc03ae1c789b5e87ba7b88ebbf5e910
# landed blob (E6); HEAD blob is 00813ea1 (re-renewed by 097b4e7, F1)

$ python3 -m pytest tests/audit/test_memory_playbook_c13.py -q
5 passed in 0.04s

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 148.14s
# suite green on the final file state (checker run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130717327bf792` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `30384c2e968ce7da53f7c2e8f5e96876ddfad95f` (git-measured, ancestor of
HEAD and of origin/main, blob `70d007e9`). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git4-wave269-landing-1213.md (new — this file only)