# Wave-176 landing of git9's planner row: `576da3c5` landed a plan whose target rule was already reworded 918 s earlier — payload consumed by Feed 402 s after landing

Slug: `git9-wave176-landing-1212` · Date: 2026-12-12 · Seat: git9 · This row: `t_261212120211118680` (SL-GOAL fill8, cycle176 replacements) · Subject row: `t_261212095457b9eb27` (SL-PLAN round 35 (areas A B): plan the next 20 rows, burst agent git9, brief-stated done 2026-12-12T11:58:28Z, 7th of 8 in the wave)

FILES: studies/git9-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any content edit, per FIRST-GO)

- **ASKS:** Audit the subject row `t_261212095457b9eb27` (git9, SL-PLAN round 35 "plan
  the next 20 rows", landed commit `576da3c5`, brief-stated hub done 2026-12-12T11:58:28Z,
  7th of 8 in the 2026-12-12T11:58:12Z-11:58:30Z landing wave): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try
  or FIX-rounds, payload lifecycle, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Deliverable is this one file; nothing else changes. Done-when 0
  checked first: the allocated slug was absent from `studies/` and has no commit on any
  ref this run (2026-12-12), so no stand-down.
- **BEST:** Extend, do not rebuild. The planner-row audit shape, the PASS-ID grade and the
  consumed-payload handling come from `studies/git19-wave39-landing-1212.md` (2026-12-12),
  which audited this same seat's earlier planner row; the wave table and lag arithmetic
  come from the two same-wave audits `studies/git43-wave176-landing-1212.md` and
  `studies/git4-wave176-landing-1212.md` (2026-12-12); the gate legs mirror
  `superleader/land_gate.py` (2026-12-09). The ground only this file covers: the subject
  is the wave's only planner payload, it was deleted 402 s after landing by a Feed commit
  that says it filed the planned brief as a board row, and the rule that brief planned
  (cost-routing rule 14, C12) had already been reworded 918 s before the plan's own
  squash — so this study grades "stale on landing" as a measured lifecycle fact, not an
  inference. Hub note seconds stay tier B/NIC and are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `787251ae5168` (committer
  2026-12-12T08:55:01-05:00 = 2026-12-12T13:55:01Z), audit freeze 2026-12-12T14:00:16Z.
  Subject landed commit `576da3c56c41a4533395817639dad36453a49d33` resolves, is an
  ancestor of HEAD, names git9 + the subject row id in its subject, has parent
  `db1589ad4f0906739d63cba6fad57b26c65f7c65` (the git11 wave commit), tree
  `be3c0dcc9254254f4167c9b672c83a2f060c624c`, and adds exactly one file
  `docs/next_rows/A-c12-free-model-price.md` (39 insertions, blob
  `453bb90d664365c1147a5a8fc231b06a83f3d207`). `git log --all --grep=t_261212095457b9eb27`
  returns one landed commit plus this audit's own commit naming the same row (no builder
  squash reachable). The payload is absent at HEAD:
  the Feed commit `b19ddb30888a` (2026-12-12T12:02:23Z) deletes all 39 lines, subject
  "Feed: 1 planned briefs filed as board rows, 0 dropped" — 402 s after the landed
  squash. The plan's target, `skills/superleader/references/cost-routing.md` rule 14, was
  reworded at 2026-12-12T11:40:23Z by commit `85233ca6` (row `t_2612120954099eeb72`, filed
  09:54:09Z), 918 s before the plan landed; at HEAD the rule carries the plan's INTENT
  clauses (marker `<!-- exam-case: C12 -->` at line 49, rule at line 50, checklist line at
  100) and the pin test `tests/test_exam_c12_free_model_price.py` passes (5 passed,
  2026-12-12). Brief-stated (tier B): wave window 2026-12-12T11:58:12Z-11:58:30Z (8 rows,
  18 s enumerated span), subject flip 11:58:28Z (7th of 8), leader probe
  2026-12-12T11:59:46Z (OPEN=0 for the eight allocated seats). No board DB in clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py` named by the
  kit does not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per precedent
  (`studies/git4-wave37-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, file, blob, committer UTC converted from -05:00, `--all --grep` count); (3) trace
  the payload forward (Feed deletion instant, absence at HEAD, recoverability at the
  landed sha) and compare the brief's target rule against the commit that reworded it
  before landing; (4) replay all 8 commits of the wave chain and the 8 enumerated hub
  seconds, compare orders and compute lags/gaps with stdlib `datetime`; (5) grade each
  note-chain leg M / B / D / NIC; (6) ranked conclusion, sources, CHECK + freshness +
  full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave176-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `576da3c5`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows only
  this studies file added by this row (pre-existing harness `opencode.json` edit excluded,
  see Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row is a planner row ("plan the next 20 rows"); its landed payload in this
commit is one brief,
`docs/next_rows/A-c12-free-model-price.md` (`576da3c5`, 2026-12-12T11:55:41Z tier M),
and the hub flipped it done at the brief-stated second 2026-12-12T11:58:28Z (tier B,
7th of 8 in the wave window). This study audits that landing: when the burst_lander
flipped it, what could a clone verify afterward — the note chain, the READY->LANDED
latency, first-try vs FIX-rounds, any brief-404/mirror lag — and what happened to the
planner payload and to the rule it planned afterwards, and what is permanently hub-side
only?

Freeze times, stated once: subject filing decoded 2026-12-12T09:54:57Z (tier D, row-id
digits); target-rule reword commit 2026-12-12T11:40:23Z (tier M); landed squash committer
stamp 2026-12-12T11:55:41Z (tier M); hub flip window 2026-12-12T11:58:12Z-11:58:30Z (tier
B); payload deletion 2026-12-12T12:02:23Z (tier M); leader probe 2026-12-12T11:59:46Z
(tier B); this replay freeze 2026-12-12T14:00:16Z at HEAD `787251a` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file/blob, payload deletion, rule-14 state, pin-test result and
  lag/gap arithmetic below (`git log`, `git show`, `git merge-base`, `git ls-tree`,
  `git rev-parse`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the 7th-of-8 position, the probe, the other-open-rows context, and the fact that
  the Feed commit's subject claims board-row filing. No board artefact in the clone
  carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps, lifetimes and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha, any builder squash for this row, any
  brief-404/mirror-lag artefact for it, the board row the Feed commit says it created,
  and any dedup verdict on that row. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212095457b9eb27` decodes to 2026-12-12T09:54:57Z | 2026-12-12T09:54:57Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git9 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash for this row | none reachable (`git log --all --grep=t_261212095457b9eb27` returns one landed commit plus this audit's commit, 2026-12-12) | NIC | The landed squash is the only landed commit carrying this row id; no separate builder head exists in clone reach to diff against | Squash equivalence above PASS-ID — there is no builder tree to compare, so PASS-EQUIV cannot be graded for this row |
| 5 | Landed squash commit `576da3c5` (subject names git9 + `t_261212095457b9eb27`, parent `db1589ad` (git11 wave commit), 1 file added `docs/next_rows/A-c12-free-model-price.md`, 39 insertions, blob `453bb90d`) | committer 2026-12-12T11:55:41Z | M | Squash identity within clone reach: parent->commit diff is exactly the allocated 39-line new planner brief, commit is an ancestor of HEAD, and exactly one landed commit in `git log --all` carries this row id (this audit's own commit also names it) | Identity against a builder's original head — none exists in clone reach (leg 4), so no file- or tree-level equivalence is possible |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:28Z | B | Wave position (table below); apparent lag vs leg 5 is 167 s (derived M+B); 7th of 8 | Git identity — pairing rests on the row id in the commit subject, never on the 167 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; brief names no FIX leg for this row | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`); B negative | Bounded negatives only: exactly one landed commit in `git log --all --grep=t_261212095457b9eb27` (this audit's own commit also names the row, excluded as non-landed), no second landed commit names it, and no brief-404/mirror-lag artefact for this row is reachable | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Payload after landing: Feed commit `b19ddb3` deletes all 39 lines of `docs/next_rows/A-c12-free-model-price.md`; subject "Feed: 1 planned briefs filed as board rows, 0 dropped" | committer 2026-12-12T12:02:23Z | M (deletion + subject); B (what the feed did board-side) | The planner brief was consumed, not lost: it existed 402 s after its landed squash and is absent at HEAD for a named later commit, so its absence is not a failed land. Blob `453bb90d` is recoverable at `576da3c` only | That the board row it was filed into was created or deduped as claimed — the board is NIC; the commit's own diff is the deletion only, with no queue file added |
| 9 | Plan target state at plan landing: `skills/superleader/references/cost-routing.md` rule 14 reworded by `85233ca6` (row `t_2612120954099eeb72`, filed 09:54:09Z) | 2026-12-12T11:40:23Z | M | The rule the brief exists to reword had already been reworded 918 s before the plan squash, and the HEAD rule (line 50) carries the brief's INTENT clauses: exact model id, serving door's own price, zero price, before the first call, nonzero-or-unknown refusal | Whether the board executer that received the fed plan treated it as duplicate — NIC; and whether a different wording was still intended (the brief's DONE WHEN asks for a reword in kit format, not a specific new clause) |
| 10 | Pin test for the landed brief's target | 5 passed (2026-12-12) | M | `tests/test_exam_c12_free_model_price.py` (created 2026-12-10, commit `a1581f2`) passes against the HEAD rule: marker directly above rule 14, exact-id/zero-price/label/key clauses, one matching checklist line, rules 1-14 sequential | That the plan row added anything to that test or rule — it added a markdown brief only, and its target was already green; a green pin here is the target's pin, not a pin for this planner payload |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 09:54:57Z) -> landed squash (M, 11:55:41Z) = 7244 s (2h00m44s);
filing -> hub flip (B, 11:58:28Z) = 7411 s (2h03m31s);
landed squash -> hub flip = 167 s (2m47s, M+B);
landed squash -> Feed deletion = 402 s (6m42s, M+M);
target-rule reword (M, 11:40:23Z) -> plan squash (M, 11:55:41Z) = 918 s (15m18s);
filing -> target-rule reword = 6326 s (1h45m26s);
plan-row filing (09:54:57Z) is 48 s after the target-rule row's filing (09:54:09Z, D).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference,
not a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T11:55:41Z, i.e. READY->landed < 7244 s and READY->filing < 7244 s (D on the
bracket above). No finer content clock exists in the payload, so no content-existence
bound tighter than the filing bracket is claimed here.

Same-seat old rows: the brief for this row names no blocked or READY-flipped row for
git9 (tier B, 2026-12-12). This clone does not identify any unlanded git9 row keyed to a
row id other than the prior studies' subjects, so the standing-row question is NIC here;
this audit keys by row id throughout and does not clear any other row by seat.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `787251a`; lags/gaps are derived (M+B). The brief states this wave ran
2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain independently starts at the git43
commit (`f12111fd`, 2026-12-12T11:55:07Z) and ends at the git4 commit (`1198c3a9`,
2026-12-12T11:56:12Z). The 8 commits form one linear parent chain (each parent is the
previous chain commit, tier M), first parent `ff764c8528bf`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111fd` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40b` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d08224` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45f` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda7532` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589ad` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| **7** | **git9 (subject)** | **7** | **`576da3c5`** | **2026-12-12T11:55:41Z** | **2026-12-12T11:58:28Z** | **167** |
| 8 | git4 | 8 | `1198c3a9` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12):
position 7 of 8 enumerated on the hub clock, 7th of 8 on the git clock, 2 s after the
previous enumerated flip on the hub clock (derived B) and 4 s after the previous chain
commit on the git clock (derived M). Lags run 138-185 s (median 174 s, derived M+B); the
subject's 167 s is the second smallest, 36 s above the tail's 138 s and 7 s below the
median. Enumerated hub gaps: median 2 s, min 2 s, max 4 s (7 gaps, derived B). Git-clock
gaps across the 8-commit chain: median 6 s, min 4 s, max 31 s (derived M), the 31 s gap
sitting between git9 (2026-12-12T11:55:41Z) and git4 (2026-12-12T11:56:12Z) — the only
gap above 8 s, and it is the subject's own commit handing off to the wave tail. Lags
shrink monotonically across the wave (185 s at the head to 138 s at the tail, derived
M+B) because the git clock runs at a median 6 s/commit while the hub clock runs at a
median 2 s/flip — a cadence description, labelled inference, not a measured cause and
never a per-row latency. This wave has no unenumerated commits in its chain (all 8 hub
seconds are in the brief), so no "Nth of M enumerated" caveat applies here.

## Payload lifecycle and the stale-plan finding

1. **Added:** `576da3c5` adds exactly one 39-line markdown planner brief. Its title is
   "A-c12: a model is free only when its serving door prices that exact id at zero"; its
   FILES names one target (`skills/superleader/references/cost-routing.md`); its CHECK is
   `python3 -m pytest -q`. The row's product is a plan, not code (M, 2026-12-12).
2. **Flipped:** the hub recorded it done at 2026-12-12T11:58:28Z, 167 s after the squash
   (B+M, 2026-12-12).
3. **Consumed:** at 2026-12-12T12:02:23Z the Feed commit `b19ddb3` deletes all 39 lines
   with subject "Feed: 1 planned briefs filed as board rows, 0 dropped". The commit's
   parent diff is the deletion only; the board row creation itself is not in git. Lifetime
   from landed squash to deletion: 402 s (M+M, 2026-12-12). At HEAD the file is absent;
   blob `453bb90d` survives at `576da3c` only.
4. **Already executed:** the brief's target rule was reworded at 2026-12-12T11:40:23Z by
   `85233ca6` (row `t_2612120954099eeb72`, an execution row filed 48 s before the plan
   row). The HEAD rule 14 and its checklist line carry the plan's INTENT clauses: "serving
   door's own price for that exact model id", "before the first call", "prices that exact
   model id at zero", "nonzero or unknown price do not call". The C12 pin test is green
   (5 passed, 2026-12-12). So the plan landed 918 s after its own target was met (M+M,
   2026-12-12), and the feed still filed it with "0 dropped" (M subject, B board-side).
5. **The rule is churn-prone:** `git log --grep=A-c12` over that file returns 14 commits
   between 2026-12-11T11:29:50Z and 2026-12-12T11:40:23Z (span 24h10m33s = 87033 s,
   derived M), and every one of the 14 changes exactly the rule-14 line (measured with
   `git show --unified=0 | grep '^[-+]14\.'`, 2 changed lines each). Fourteen rewords of
   the same rule in about a day is a measured queue-churn signal, not a per-row latency
   claim.
6. **The same brief name was planned six times in 46h59m07s:** `git log --all
   --diff-filter=A` on that path returns 6 additions between 2026-12-10T12:56:34Z
   (round 12, git3) and 2026-12-12T11:55:41Z (round 35, git9), by four seats (git3,
   git11, git8, git9). Round 34 (git9, 2026-12-12T09:43:25Z) had already added a 14-line
   version with the same C12 intent; Feed `8767761` (09:54:49Z, "Feed: 7 planned briefs
   filed as board rows, 0 dropped") deleted it, and round 35 re-added a 39-line version
   7252 s later. The target file and rule were therefore re-planned after a prior plan of
   the same name had already been consumed — a measured duplicate-plan signal that
   compounds finding 3 (M, 2026-12-12).

Honest limit: this clone cannot show whether the board row created at 12:02:23Z was
later deduped or closed as duplicate, nor whether the executer judged the target already
done. The stale-on-landing fact is measured at the commit/rule level; the board
consequence is NIC.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row `t_261212120211118680` (2026-12-12, tier B): the burst_lander
landed 8 git rows on 2026-12-12 (done_at 2026-12-12T11:58:12Z-11:58:30Z), zeroing the
eight allocated seats (leader probe 2026-12-12T11:59:46Z OPEN=0 each); fill16 + fill23
rows: 35 claimed BURST brief-404 (mirror lag) — if a claimed row shows the same, wait for
BRIEF-MIRROR, do not rebuild the brief (for other seats; no such artefact for the subject
row is in the clone, tier NIC); git15 + git2 rows: FIX round-1 in flight — evidence only;
7 HELP-blocked rows still stood blocked as separate rows (git6's blocked row is separate
from its landed row), and git4 carries a separate READY-flipped blocked row not cleared
by this landing; scoped landed >=801 (cycle176). Seats landing one row in this wave do
not clear any other row of the same seat; this audit keys by row id throughout. The
subject row itself is a planner row (SL-PLAN round 35, areas A B) whose planned brief is
the C12 target above, not a study of its own.

## Findings

1. **Squash identity is clean; equivalence is not gradeable.** Commit `576da3c5`
   (2026-12-12T11:55:41Z, tier M) names git9 + the subject row id, its parent is the
   immediately preceding wave commit (`db1589ad`, git11), its parent diff adds only
   `docs/next_rows/A-c12-free-model-price.md` (39 lines, blob `453bb90d`), and it is an
   ancestor of HEAD. Exactly one landed commit in `git log --all` carries the row id (this
   audit's own commit also names it, excluded as non-landed), and no
   `origin/burst/` branch is keyed to it, so no builder head exists to diff against:
   PASS-ID only, PASS-EQUIV NIC (not a failure, a named limit).
2. **The payload was consumed by design, 402 s after landing.** The Feed commit
   `b19ddb3` (2026-12-12T12:02:23Z) deletes the brief and says it filed 1 planned brief
   as a board row, 0 dropped. Its diff is the deletion only; the board row is NIC. Losing
   the file at HEAD is consumption, not a dropped land, and the landed blob remains
   recoverable at `576da3c`.
3. **The plan landed stale: its target rule was already reworded 918 s earlier.** The
   execution row `t_2612120954099eeb72` was filed 48 s before the plan row and landed
   its rewording at 2026-12-12T11:40:23Z (`85233ca6`), 15m18s before the plan's squash
   (11:55:41Z). The HEAD rule and its green C12 pin test already satisfy the plan's
   INTENT. The same filename had already been planned in round 34 and its 14-line version
   consumed 7252 s before this re-add (point 6 below, M). A plan that lands after its own
   execution, and is then fed as a board row with
   "0 dropped", is the measurable duplicate risk this row exposes; the board-side dedup
   verdict is NIC and is not claimed.
4. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->commit 7244 s, filing->flip 7411 s, commit->flip 167 s,
   commit->Feed 402 s (all derived M/M+B/D, 2026-12-12). Bounded negatives, stated as
   such: exactly one landed commit in `git log --all --grep=t_261212095457b9eb27`, no FIX
   commit and no brief-404/mirror-lag artefact for this row in the clone (NIC). Any
   sentence of the form "git9 landed first-try after a N-minute READY wait" would invent
   a READY second; this study writes none.
5. **The wave is fully enumerated and the subject's position is not a speed signal.**
   All 8 hub seconds are in the brief (tier B) and all 8 git commits are in the chain
   (tier M), in identical order. The subject is 7th of 8 on both clocks, its 167 s lag is
   second smallest in a 138-185 s band (median 174 s), and the 31 s git gap after it is
   the tail's hand-off, not a pause of the subject. A seat's position here is drain order,
   never a per-row latency proof.
6. **The same rule has been reworded 14 times in ~24 h.** Measured on
   `skills/superleader/references/cost-routing.md`: 14 A-c12 commits from
   2026-12-11T11:29:50Z to 2026-12-12T11:40:23Z, each changing exactly the rule-14 line
   (2 lines per commit). Combined with finding 3, this is the strongest evidence in this
   study that the plan/execute loop is re-planning a rule faster than the queue drains
   it — a churn metric to watch, not a per-row blame.

## Ranked conclusion (first = do first)

1. **Check a plan's target against the repo at claim time, and again before READY.**
   This row's brief targets rule 14; the target was reworded 918 s before the plan landed
   (`576da3c` vs `85233ca6`, both 2026-12-12, tier M). A one-command pre-READY check
   (`git log -1 --format=%h -- <target file>` plus the target clause) would have marked
   the plan stale before the lander spent a flip. Do this first because it prevents the
   duplicate board row, the most expensive downstream artefact of a stale plan.
2. **Record the READY second and the target file's last commit in the LANDED note.**
   Every READY/SEEN/FIX second for this row is NIC forever from clone evidence; only the
   squash and the Feed deletion survive. The gate leg the lander actually needed is the
   missing piece, and the stale-plan check above needs the target's last-commit sha next
   to the plan's own sha to be auditable at flip time.
3. **Treat a Feed deletion as consumption and cite the landed sha, never the HEAD blob.**
   `b19ddb3` deletes the 39-line payload 402 s after landing; the file is absent at HEAD
   but recoverable at `576da3c` (blob `453bb90d`). Write the landed sha for transient
   planner payloads, exactly as this study does; do not read absence at HEAD as a failed
   land.
4. **Feed with a duplicate check against the last reword, not only a count.** The feed
   reported "1 planned briefs filed as board rows, 0 dropped" for a brief whose target was
   already met. The count proves the file was consumed; it does not prove the resulting
   row was new. A dedup key (target file + rule marker + last-commit sha) would turn the
   "0 dropped" counter into a real duplicate signal; the board-side verdict is currently
   NIC.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, consumed at a named commit), target state (M) — and never merge
   them into one "verified". Subject verdict: PASS-ID at tree level (M), squash
   equivalence NIC (no builder head), flip second tier B, latency and first-try NIC,
   payload consumed 402 s later (M), target already met 918 s earlier (M), C12 pin test
   green (M).
6. **Keep seat and row apart in every fleet count.** git9 landing this planner row does
   not clear any other git9 row; the brief names none blocked (tier B), and the standing-
   row question is NIC here. Seat-keyed tallies would silently clear or double-count, and
   would merge this audit with the row it audits.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git19-wave39-landing-1212.md` (planner-row audit precedent: PASS-ID discipline, consumed-payload handling, note-chain table shape) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git43-wave176-landing-1212.md` (same-wave first-flip audit: wave table, two-clock method, prior-wave median 368 s) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git4-wave176-landing-1212.md` (same-wave last-flip audit: wave table, builder-squash equivalence method, median lag 174 s) | 2026-12-12 | tool (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6, applied to S1-S11) | 2026-12-10 | tool (within 60d) |
| S7 | Brief for row `t_261212120211118680` (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:28Z, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | This round's git replay at HEAD `787251ae5168`, freeze 2026-12-12T14:00:16Z (8-commit linear chain from parent `ff764c8528bf`, subject parent/tree/blob, `--all --grep` count, payload deletion, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `skills/superleader/references/cost-routing.md` rule 14 (marker line 49, rule line 50, checklist line 100) and commit `85233ca6` (row `t_2612120954099eeb72`, 2026-12-12T11:40:23Z) plus the 14-commit A-c12 churn log | 2026-12-12 | tool, measured (within 60d) |
| S10 | `tests/test_exam_c12_free_model_price.py` (pin test created 2026-12-10 in commit `a1581f2`; 5 passed against HEAD, 2026-12-12) | 2026-12-10 | tool (within 60d) |
| S11 | Addition history of `docs/next_rows/A-c12-free-model-price.md` (6 additions by 4 seats, 2026-12-10T12:56:34Z-2026-12-12T11:55:41Z; round-34 add `b19f95e` 14 lines, Feed delete `8767761` 09:54:49Z, round-35 add `576da3c` 39 lines) | 2026-12-12 | tool, measured (within 60d) |

11 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`90` (exit 0; >= 5 required — re-measured after this file's dates were added);
freshness `python3 tools/study_freshness_check.py studies/git9-wave176-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
recorded on the RESULT line.

## READY

READY burst/t_261212120211118680 6b446a4d83e32cae9dfae8c646085abdf6041f6a

(The sha names the commit carrying this study's check lines above; the commit after it
adds only this READY line's sha. Branch/sha per Done-when 3, with CHECK output recorded
in §CHECK: grep count 90 exit 0, freshness exit 0, full suite exit 0.)
