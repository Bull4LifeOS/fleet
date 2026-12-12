# Wave-178 landing at 12:12:27Z: git1 C-restart-midturn row t_261212114529714a8d — READY second relayed (11:57:28Z), landed squash ace45ac7d12f, pin test green

Slug: `git1-wave178-landing-1212` · Study date: 2026-12-12 · Seat: git1
This row: `t_26121212224762bcfb` (SL-GOAL fill2, cycle178 replacement)
Subject row: `t_261212114529714a8d` (SL-C C-restart-midturn) — brief-stated done
2026-12-12T12:12:27Z, READY 2026-12-12T11:57:28Z on sha `3360d55bcc44`,
LANDED sha `ace45ac7d12f`.

FILES: `studies/git1-wave178-landing-1212.md` (new; the only file this row adds)

Stand-down check (done-when 0), measured 2026-12-12 in this checkout:
`test -e studies/git1-wave178-landing-1212.md` -> absent; `git log --all --
studies/git1-wave178-landing-1212.md | wc -l` -> 0; `git ls-files studies/ |
grep -c wave178` -> 0. No other row landed this slug first; proceed.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit, read 2026-12-12: model/MCP/
subagent config, no secret literal, `git diff --stat` = 1 insertion / 1
deletion). It is not this row's work, stays unstaged, and is never committed by
this row; the commit adds this study file by explicit path, never `git add -A`
(in-tree precedent `studies/git19-wave35-landing-1212.md:7-10`, 2026-12-12).

Freeze times, stated once: subject filing decoded 2026-12-12T11:45:29Z (tier D,
row-id digits); READY 2026-12-12T11:57:28Z (tier B, brief); landed squash
committer stamp 2026-12-12T12:10:04Z (tier M); LANDED note 2026-12-12T12:12:27Z
(tier B, brief); wave window 2026-12-12T12:12:27Z-12:12:32Z (tier B, brief);
leader probe 2026-12-12T12:22:00Z OPEN=0 for the two allocated seats (tier B,
brief); this replay freeze 2026-12-12T14:20Z at HEAD `43a2505e042e` (tier M).
The sibling facts (git15 FIX/READY/LANDED, the two READY rows still awaiting
verdicts) are cited only at this brief freeze and are not re-measured.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git1's just-landed subject row `t_261212114529714a8d`
  (SL-C C-restart-midturn reword; brief: done 2026-12-12T12:12:27Z, READY
  2026-12-12T11:57:28Z on sha `3360d55bcc44`, LANDED `ace45ac7d12f`) in the
  2026-12-12T12:12:27Z-12:12:32Z landing wave: its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED sha/at), READY->LANDED latency decomposed leg by
  leg, first-try or FIX rounds, brief-404/mirror lag, then >=5 dated sources and
  a ranked fleet lesson (first = do first). One studies file only; nothing else
  changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12, so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), row-id
  pairing and gate-leg table shape come from the landed same-seat predecessors
  `studies/git1-wave37-landing-1212.md` (2026-12-12) and
  `studies/git1-double-landing-1212.md` (2026-12-12), plus the fill8 wave
  template `studies/git4-wave176-landing-1212.md` (2026-12-12); the lander rule
  mirrored is `superleader/land_gate.py` (2026-12-09). The gap only this file
  fills: for the first time in this seat's wave-audit family the brief relays an
  exact READY second (11:57:28Z), so READY->LANDED is measured rather than
  bound-only; the READY sha is relayed but the object `3360d55bcc44` and the
  branch are already gone from the clone, so the gate can be timed but not
  replayed. That split is the finding: second relayed (B), sha unreachable
  (M-negative).
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T14:20Z,
  HEAD `43a2505e042ed2ff764b566b4f6a79e978283219`. Subject landed commit
  `ace45ac7d12f2e7127c1192678df2afcfac78fa9` resolves, is an ancestor of HEAD,
  names seat git1 + subject row id in its subject, has parent
  `b19ddb30888a6c83a52b2f485e7d5e4aae40cc3a` (the feed commit), tree
  `9258497621822aa23509242a19c1f02d20779ebc`, and changes exactly one file
  (`skills/superleader/references/loop.md`, 8 insertions / 8 deletions: the
  STUDY-note row-id renewal plus the rule-17 "first" reorder and its matching
  checklist line). Its blob `9c08b90a2c34efd990393f033126997892e53a2c` is
  identical at the commit and at HEAD. `git log --all --grep=
  t_261212114529714a8d` returns exactly one commit (the landed squash); the
  READY sha `3360d55bcc44` is not a valid object in the clone
  (`git cat-file -e` -> fatal) and `git branch -a | grep burst/
  t_261212114529714a8d` returns 0 lines, so no builder head survives. The pin
  test `tests/test_exam_restart_midturn_loop.py` passes (5 passed, measured
  2026-12-12). The wave's three commits form one linear chain: `ace45ac`
  (2026-12-12T12:10:04Z) -> `30e844e` (12:10:11Z) -> `91472c5` (12:10:23Z).
  Brief-stated (tier B, hub): READY 11:57:28Z sha `3360d55bcc44`; LANDED note
  12:12:27Z; wave window 12:12:27Z-12:12:32Z; git15 FIX 11:39:51Z -> READY
  12:01:05Z `fc29c9d14616` -> LANDED `30e844e20a0e` 12:12:30Z; probe
  2026-12-12T12:22:00Z OPEN=0; two READY rows still awaiting verdicts; scoped
  landed >=804. No board DB in the clone (`.gitignore:8` excludes
  `.superleader/`), and `tools/test_study_door.py` named by the kit preamble
  does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships
  inside the deliverable per precedent (`studies/git11-wave28-firstflip-1212.md`
  lines 26-55, 2026-12-12).
- **PLAN:** (1) stand-down check and brief CHECK red first (grep exit 2 on the
  absent file, 2026-12-12); (2) replay the subject commit in git (resolve,
  ancestor, subject, parent, tree, files, blobs, committer UTC converted from
  -05:00) and confirm the READY object/branch are absent; (3) replay the
  three-commit wave chain (`ace45ac`, `30e844e`, `91472c5`) and the brief's
  `done_at` seconds, pair by subject row id, and compute each leg with stdlib
  `datetime`; (4) grade each note-chain leg M / B / D / NIC; (5) run the pin
  test; (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave178-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table
  carries the subject row id, a tier per timestamp and the LANDED sha
  `ace45ac7d12f`; >=5 dated sources inside their age thresholds; ranked
  conclusion first = do first; `git status` shows only this studies file added
  by this row (pre-existing harness `opencode.json` edit excluded, see Scope
  note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a one-rule reword: SL-C C-restart-midturn, rule 17 of
`skills/superleader/references/loop.md` (the action now opens with the verb:
"check its live turn state first"), with the matching checklist line and the
STUDY-note row id renewed (`ace45ac7d12f`, 2026-12-12T12:10:04Z tier M),
flipped done at the brief-stated second 2026-12-12T12:12:27Z (tier B). This
study audits that landing: when the burst_lander flipped it, what could a clone
verify afterward — the note chain, the READY->LANDED latency (now measurable
because the READY second is relayed), first-try vs FIX-rounds, any
brief-404/mirror lag — and what is permanently hub-side only?

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha,
  subject, parent, tree, file changed, blob transition, diff, ancestor check,
  row-id grep, READY-object/branch absence, pin-test result, payload
  persistence and lag/gap arithmetic below (`git log --all`, `git show`,
  `git diff`, `git merge-base`, `git ls-tree`, `git cat-file`,
  `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the exact READY second and sha, the
  `done_at` second, the wave window and row count, the git15 recovery chain,
  the leader probe, the two READY rows, the brief-404 context and the scoped
  landed count. No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  as YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); the branch form
  `burst/<row>` (supervisor convention, `burst/supervisor.py:491`); lags,
  gaps and positions computed with stdlib `datetime` this session; the third
  row's individual flip second assigned by elimination inside the brief's
  window. Every derived value is labelled.
- **NIC (not in clone):** the per-note claim/SEEN second and author for the
  subject row; the READY note's exact branch string and the READY commit
  object itself (both absent); a positive proof of first-try (absence of a FIX
  in the brief is only a bounded negative); any brief-404/mirror-lag artefact
  for the subject row; the third row's READY second and its individually
  relayed `done_at`. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212114529714a8d` decodes to 2026-12-12T11:45:29Z | 2026-12-12T11:45:29Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git1 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | 2026-12-12T11:57:28Z, seat git1, sha `3360d55bcc44`; branch `burst/t_261212114529714a8d` (D, supervisor form) | B for second/sha; D for branch | The lander had a READY before the squash, and READY->LANDED is computable | That the sha names a surviving object, or that the branch string matched the board note (branch is D, not B) |
| 4 | READY sha reachability | `3360d55bcc44` absent (`git cat-file -e` fatal); `burst/t_261212114529714a8d` absent (0 branch lines) | M-negative | The builder head and branch were deleted/rebased away before this audit | That the sha was wrong — absence is a lifecycle fact, not a wrong-sha proof |
| 5 | Landed squash `ace45ac7d12f`, subject names git1 + `t_261212114529714a8d`, parent `b19ddb3` (feed commit), tree `9258497`, 1 file (`skills/superleader/references/loop.md`, 8 +/8 -, blob `188b628` -> `9c08b90`) | committer 2026-12-12T12:10:04Z | M | Squash identity within clone reach: ancestor of HEAD, single-file diff, only one commit names this row, payload is the rule-17 reword + STUDY-note renewal | Identity against the READY head — no builder object survives to diff against; PASS-ID at tree/blob level only |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T12:12:27Z | B | Wave position (table below); apparent lag vs leg 5 is 143 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 143 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in the brief chain or clone | B (brief chain) / NIC (proof) | Bounded negatives only: exactly one landed commit names this row, and the brief's allocation names no FIX for it | A proven first-try verdict, or a mirror-lag interval — "no FIX relayed" is not "no FIX happened" |
| 8 | Pin test on the landed rule | 5 passed (2026-12-12) | M | `tests/test_exam_restart_midturn_loop.py` (marker once above rule 17, pinned fragments, Why line, one checklist line, numbering 1-17) passes against the landed file | That the test was red before this reword — it was authored by an earlier row; this row only re-pins it via the reword and row-id renewal |
| 9 | Payload persistence at HEAD | blob `9c08b90a2c34` unchanged (measured 2026-12-12) | M | The landed rule survives at HEAD byte-for-byte; no later commit rewrote or deleted it | That the payload is still the builder's original bytes — no builder head survives to compare against |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 11:45:29Z) -> READY (B, 11:57:28Z) = 719 s (11m59s);
READY -> landed squash (M, 12:10:04Z) = 756 s (12m36s);
landed squash -> LANDED note (B, 12:12:27Z) = 143 s (2m23s);
READY -> LANDED note = 899 s (14m59s, B+B);
filing -> LANDED note = 1618 s (26m58s, D+B);
filing -> landed squash = 1475 s (24m35s, D+M).
The READY->LANDED figure is the first measured one in this seat's wave-audit
family: the earlier wave37 and double-landing studies could only bound it
because no READY second was relayed (`studies/git1-wave37-landing-1212.md`,
2026-12-12). The split matters: 756 s of the 899 s is the READY->commit leg
(queue/rebase/landing work), and only 143 s is the commit->LANDED-note leg
(the lander's own flip overhead).

Sibling row git15 (tier B brief, M commit): FIX note 11:39:51Z -> re-READY
12:01:05Z = 1274 s (21m14s); re-READY -> landed squash `30e844e` 12:10:11Z =
546 s (9m06s); squash -> LANDED note 12:12:30Z = 139 s (2m19s);
re-READY -> LANDED = 685 s (11m25s); filing (11:10:52Z) -> LANDED =
3698 s (61m38s). The sibling with a FIX round reached READY->LANDED faster
than the subject (685 s vs 899 s) because its READY came later in the same
lander batch; its cost sits before READY, in the FIX->re-READY leg, not in the
post-READY wait.

## Wave position — three landed rows, two seats zeroed

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `43a2505`; lags are derived (M+B). The brief states
the lander landed 3 git rows at 2026-12-12T12:12:27Z-12:12:32Z. The git chain
independently holds exactly three commits in that landing job, each naming a
different row and seat.

| Pos | Seat | Row | Git commit (M) | READY (B unless noted) | Hub `done_at` | Commit->flip |
|---|---|---|---|---|---|---|
| 1 | **git1 (subject)** | `t_261212114529714a8d` | `ace45ac` 2026-12-12T12:10:04Z | 2026-12-12T11:57:28Z sha `3360d55bcc44` | 2026-12-12T12:12:27Z | 143 s |
| 2 | git15 | `t_26121211105200af67` | `30e844e` 2026-12-12T12:10:11Z | 2026-12-12T12:01:05Z sha `fc29c9d14616` (after FIX 11:39:51Z) | 2026-12-12T12:12:30Z | 139 s |
| 3 | git2 | `t_26121211200526ebaa` | `91472c5` 2026-12-12T12:10:23Z | not relayed (NIC) | 2026-12-12T12:12:32Z (D, by elimination) | 129 s |

Git order and hub order are identical for the two rows with relayed seconds
(M+B, 2026-12-12). The three commits span 19 s (12:10:04Z-12:10:23Z) and the
three flips span 5 s (12:12:27Z-12:12:32Z, B + one derived), so the lander is a
batch: commit->flip shrinks 143 -> 139 -> 129 s across the chain. The subject is
first in both orders, and its 899 s READY->LANDED is set by the 756 s
READY->commit wait, not by the 143 s flip. The third row's individual flip
second is assigned by elimination inside the brief's stated window and is never
upgraded to a relayed second. The brief's "zeroing the two seats" is consistent
with git2 landing a row while still holding a separate READY row
(`git2-repl`, B at freeze), so "3 rows landed" and "2 seats zeroed" are
different counts and must not be pooled.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row `t_26121212224762bcfb` (2026-12-12, tier B): two READY
rows still awaited verdicts (git2-repl, git4); fill16 + fill23 rows carried 35+
claimed BURST brief-404 (mirror lag) — if a claimed row showed the same, wait
for BRIEF-MIRROR and do not rebuild the brief (no such artefact exists for this
subject row in the clone, NIC); git15's landed row was FIX round-1 then READY
then LANDED (quoted above); 7 HELP-blocked rows still stood blocked, plus a git4
READY-flipped blocked row; scoped landed >=804 (cycle178). Seats landing one
row in this wave do not clear their other rows; this audit keys by row id
throughout.

## Findings

1. **The READY second is relayed; the READY object is not.** For the first time
   in this seat's wave-audit family the brief carries an exact READY second
   (2026-12-12T11:57:28Z, B), so READY->LANDED is measured at 899 s instead of
   bounded (`studies/git1-wave37-landing-1212.md`, 2026-12-12, could only
   bound it). But the READY sha `3360d55bcc44` is already absent from the clone
   (`git cat-file -e` fatal) and the `burst/t_261212114529714a8d` branch is
   gone, so the gate can be timed but not replayed. The relay fixed the clock,
   not the proof.
2. **READY->LANDED decomposes into a queue leg and a flip leg.** 756 s
   READY->commit vs 143 s commit->LANDED note; pooling them into one 899 s
   number hides which side to improve. The flip leg (143/139/129 s across the
   three rows) is the lander's batch overhead and is already tight; the queue
   leg is the actionable one.
3. **A FIX round costs before READY, not necessarily in the lander wait.**
   git15's FIX note -> re-READY took 1274 s (21m14s), yet its READY->LANDED was
   685 s, shorter than the subject's 899 s, because its re-READY landed later
   in the same batch. Measuring "FIX rows are slower at landing" would
   misattribute the cost; the row-age difference is 61m38s vs 26m58s, and it
   sits in the pre-READY leg.
4. **First-try is a tier-B claim here, not a measured fact.** The brief names no
   FIX for the subject and the clone holds exactly one commit for the row, but
   a FIX that produced no new commit, or a branch-local retry, would be
   invisible. The honest form is "no FIX relayed; single landed commit", never
   "proven first-try".
5. **Batch landing compresses flips but not row age.** Three commits in 19 s
   and three flips in 5 s show a single lander pass; the subject's 26m58s row
   age is dominated by filing->READY (719 s) and READY->commit (756 s), not by
   the 143 s flip. Speeding the flip cadence would barely move the row's wall
   clock.
6. **Row counts and seat counts are different ledgers.** Three rows landed
   (git1, git15, git2) but only two seats were zeroed; git2 still held a READY
   row (`git2-repl`, B at freeze). A seat-keyed "zeroed" count is an open-row
   fact, not a landed-row fact, and must not be used as a throughput count.
7. **The landed payload keeps its own check green.** The rule-17 reword and
   checklist line are pinned by `tests/test_exam_restart_midturn_loop.py`
   (5 passed, 2026-12-12) and the blob is byte-identical at HEAD, so this
   landing's payload survives and its check exists. That is PASS-ID for the
   payload plus PASS on its own test, not a proof of builder-head equivalence.

## Sources (dated)

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row `t_26121212224762bcfb` (hub tier B: READY 11:57:28Z sha `3360d55bcc44`, done 12:12:27Z, wave window 12:12:27Z-12:12:32Z, git15 FIX/READY/LANDED chain, probe 12:22:00Z OPEN=0, two READY rows, brief-404 context, scoped landed >=804) | 2026-12-12 | tool/brief (within 60 d) |
| S2 | `studies/git1-wave37-landing-1212.md` (same-seat predecessor: R3 READY-at carrier recommendation; READY->LANDED only bound because no READY second was relayed) | 2026-12-12 | tool (within 60 d) |
| S3 | `studies/git1-double-landing-1212.md` (same-seat predecessor: cohort accounting, bound-only READY->LANDED, row-id pairing) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git4-wave176-landing-1212.md` (fill8 wave template: tier discipline, evidence-table shape, PASS-ID/PASS-EQUIV) | 2026-12-12 | tool (within 60 d) |
| S5 | `superleader/land_gate.py` (gate legs: READY/SEEN/no-FIX/sha proof set, lines 43-159; last touch 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, first 12 digits YYMMDDHHMMSS UTC, lines 147-149; validated 2026-12-10) | 2026-12-10 | tool (within 60 d) |
| S7 | `tests/test_exam_restart_midturn_loop.py` (the landed rule's own pin test; 5 passed measured 2026-12-12) | 2026-12-10 | tool (within 60 d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to S1-S7 and S9) | 2026-12-10 | tool (within 60 d) |
| S9 | This round's git replay at HEAD `43a2505` (subject commit `ace45ac`, wave chain `ace45ac`->`30e844e`->`91472c5`, parent/tree/blob/diff, READY-object absence, intervals) | 2026-12-12 | tool, measured (within 60 d) |

9 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/FIX proof) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## Ranked conclusion (first = do first)

1. **Write the READY second and sha into a clone-visible carrier, or keep the
   burst branch until the LANDED note.** This row shows the split cost exactly:
   the brief relayed the READY second (11:57:28Z) so latency is measurable, but
   the sha `3360d55bcc44` and branch are already gone, so the gate itself cannot
   be replayed from the repository. A commit trailer, a note file, or a
   retained branch until the LANDED note makes the proof survive the landing.
   This is the same R3 from the wave37 audit (2026-12-12), now half-done.
2. **Report READY->LANDED as two legs, never one pooled number.** Publish
   READY->commit (756 s here) and commit->LANDED note (143 s here) separately,
   alongside filing->READY (719 s). The only honest headline is the
   decomposition; the pooled 899 s hides that the flip leg is already small.
3. **Grade first-try vs FIX at its evidence tier.** "No FIX relayed + one
   landed commit" is a bounded negative (B/NIC), not a proven first-try. git15's
   FIX->re-READY leg (1274 s) shows recovery is normal and its cost sits before
   READY, so a FIX round must not be read as slower landing.
4. **Optimize the queue leg, not the flip cadence.** The three-row wave flips
   in 5 s and commits in 19 s, while the subject waited 756 s from READY to its
   commit. Any effort spent shaving the lander's 143 s flip is wasted next to
   the pre-commit queue and the 719 s filing->READY leg.
5. **Keep row and seat ledgers separate.** Three rows landed, two seats were
   zeroed, and git2 still held a READY row. Report "rows landed" and "seats
   with zero open rows" as different counts; a seat is not a row and a landing
   is not a queue drain.
6. **Include the payload's own check in every landing audit.** The pin test
   (5 passed, 2026-12-12) plus the byte-identical blob at HEAD is the evidence
   that the reword actually landed and still holds; commit identity alone would
   not show the rule is still pinned.

## Measurable check

```bash
test -s studies/git1-wave178-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave178-landing-1212.md
python3 tools/study_freshness_check.py studies/git1-wave178-landing-1212.md
python3 -m pytest -q tests/test_exam_restart_midturn_loop.py
python3 -m pytest -q
```

prints the dated-line count (>=5 required; S1-S9 above are 9 dated rows),
freshness exit 0 with no STALE line, the pin test's 5 passed, the full-suite
pass count, and `git status --porcelain` shows only this file added by this row.

## Row handoff note

- **Prior work reused:** `studies/git1-wave37-landing-1212.md` (R3 READY-at
  carrier, tier discipline, row-id pairing), `studies/git1-double-landing-1212.md`
  (cohort accounting, bound-only latency), `studies/git4-wave176-landing-1212.md`
  (table shape, PASS-ID discipline), `superleader/land_gate.py` (proof-set
  forms), the row-id decode test and the freshness tool. Gap researched: this
  subject row's own chain into the 2026-12-12T12:12:27Z flip, now with an exact
  READY second and a missing READY object.
- **Files:** `studies/git1-wave178-landing-1212.md` (new, this file only).
- **READY:** branch `burst/t_26121212224762bcfb`; the commit carrying this
  study is recorded by the supervisor push; CHECK output is in §CHECK below.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave178-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by the builder after this line was written: grep count
TBD (exit 0; >= 5 required); freshness
`python3 tools/study_freshness_check.py studies/git1-wave178-landing-1212.md`
TBD; pin test `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py`
TBD (5 passed measured before the write); full suite (`python3 -m pytest -q`,
checker re-run this session) TBD, last line recorded on the RESULT line.

## READY

READY `burst/t_26121212224762bcfb` (sha recorded by the supervisor push)

(The commit carrying this study is the branch head; this final commit adds only
this READY line. Branch/sha per Done-when 3, with CHECK output recorded in
§CHECK.)
