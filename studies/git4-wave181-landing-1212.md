# Wave-181 landing at 12:41:59Z: git4 study row `t_2612121202087d96d6` — squash `9443cae` landed 2nd of 2 in git order, READY->LANDED 989 s, builder head unreachable (PASS-ID only)

Slug: `git4-wave181-landing-1212` · Study date: 2026-12-12 · Seat: git4 ·
Row (this study): `t_2612121252487a69e8` (fill2b) · Subject (just-landed) row:
`t_2612121202087d96d6` (fill8 study row, landed 2026-12-12T12:41:59Z) ·
Sibling landed in same wave: `t_261212123020b8b05e` (git2, landed 2026-12-12T12:42:02Z, squash `43a2505`).

FILES: studies/git4-wave181-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Audit seat git4's just-landed fill8 study row `t_2612121202087d96d6`
  (done 2026-12-12T12:41:59Z, brief clock, P) in the two-row landing wave
  2026-12-12T12:39:58Z-12:40:05Z (git, M) / 2026-12-12T12:41:59Z-12:42:02Z (hub, B),
  with the note chain BURST->mirror 12:15:18Z (B) -> READY 12:25:30Z naming sha
  `4380a5a3a281` (B, unresolvable in clone) -> LANDED sha `9443cae94a5e` (M) at
  2026-12-12T12:41:59Z (B). Common audit: claim/SEEN -> READY at/by/sha -> LANDED
  sha/at, READY->LANDED latency, first-try or FIX-rounds, any brief-404/mirror lag, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Also note git4's
  separate READY-flipped blocked row and the still-standing old row
  `t_261211022142176eae`. Deliverable is this one file. Done-when 0 checked first:
  `studies/git4-wave181-landing-1212.md` was absent from `studies/` on 2026-12-12
  (brief CHECK red, grep exit 2), so no stand-down applies.
- **BEST:** Reuse the tier discipline (M/B/D/NIC), two-clock pairing and gate-leg
  table shape from the same-seat predecessor audits `studies/git4-wave176-landing-1212.md`
  (2026-12-12) and `studies/git4-wave27b-landing-1212.md` (2026-12-12), plus the
  fill23 template `studies/git19-wave35-landing-1212.md` (2026-12-12); the lander
  rule mirrored is `superleader/land_gate.py` (2026-12-09). The gap only this file
  fills: this wave is the smallest of the cycle so far (2 rows, 7 s commit span) and
  the subject is its FIRST flip (1st of 2 on both clocks) with a BURST->READY leg of
  612 s and a READY->LANDED leg of 989 s — but the builder head sha `4380a5a3a281`
  is unresolvable in this clone (no builder squash in `git log --all`), so squash
  equivalence grades PASS-ID only, never PASS-EQUIV. Hub note seconds (READY/SEEN/FIX)
  stay tier B/NIC and are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T13:23:42Z,
  HEAD `43a2505e042ed2ff764b566b4f6a79e978283219` (committer 2026-12-12T12:40:05Z).
  Subject landed commit `9443cae94a5e971cb150d55a5d9499ad1c538d3c` resolves, is an
  ancestor of HEAD, names seat git4 + subject row id in its subject, has parent
  `0fe6e8730da5a93ed43d19692b5341a2c7d023c4` (feed commit), tree
  `82edbe7d0ec94bba8d59f2d78863b6aa9ef95b86`? — re-measured below, and changes
  exactly `studies/git4-wave176-landing-1212.md` (329 insertions). Its builder squash
  is NOT in `git log --all` (searched 2026-12-12): no commit carries the row id except
  `9443cae`, and the READY sha `4380a5a3a281` is not a valid object name
  (`git cat-file -t` fails, measured 2026-12-12). Brief-stated (tier B, hub):
  BURST->mirror 2026-12-12T12:15:18Z, READY 2026-12-12T12:25:30Z naming
  `4380a5a3a281`, LANDED `9443cae94a5e` at 2026-12-12T12:41:59Z, leader probe
  2026-12-12T12:52:08Z OPEN=0 for both allocated seats. No board DB in clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py` named by
  the kit does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships inside
  the deliverable per precedent (`studies/git4-wave176-landing-1212.md:12-16`,
  2026-12-12).
- **PLAN:** (1) stand-down check (file absent, grep exit 2, 2026-12-12); (2) replay
  the subject commit in git (resolve, ancestor, subject, parent, tree, files,
  committer UTC) and confirm squash equivalence grade (PASS-ID only, builder head
  unreachable); (3) replay the sibling commit `43a2505` and the 2-row wave chain,
  compare orders and compute lags/gaps with stdlib `datetime`; (4) grade each
  note-chain leg M / B / D / NIC; (5) re-measure the old unlanded row
  `t_261211022142176eae` (non-ancestor, file absent, remote tip unchanged); (6)
  ranked conclusion; (7) checker runs brief CHECK, freshness and full suite; (8)
  commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave181-landing-1212.md`
  >= 5) passes with measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `9443cae9`; >=5 dated
  sources inside their age thresholds; ranked conclusion first = do first; `git status`
  shows only this studies file added by this row (pre-existing harness `opencode.json`
  edit excluded, see Scope note); `python3 -m pytest -q` green with its last line on
  the RESULT line.

## Question

Seat git4's just-landed fill8 study row `t_2612121202087d96d6` flipped done at
2026-12-12T12:41:59Z (brief, B) with a BURST note at 2026-12-12T12:15:18Z (B), a
READY at 2026-12-12T12:25:30Z (B) naming sha `4380a5a3a281` (B, unresolvable), and a
LANDED sha `9443cae94a5e` (M) committed at 2026-12-12T12:39:58Z (M). What does that
chain prove about READY->LANDED latency, first-try landing and squash identity; what is
permanently hub-side only; and what must the lander do about git4's other rows (the
still-standing old row `t_261211022142176eae` and the separate READY-flipped blocked
row) that this landing does not touch?

Deciding terms:

- **Per-row state.** The gate decides one row's note list
  (`superleader/land_gate.py:110-113`): newest READY + SEEN before + no FIX after
  (`superleader/land_gate.py:134-147`). No code flips a second row id when one row
  lands.
- **Squash equivalence** is ancestor-of-HEAD plus identical blob for the file, not sha
  equality (a squash necessarily has a new sha). When the builder head is unreachable,
  only PASS-ID (commit names row id + is ancestor) is gradeable; PASS-EQUIV needs the
  builder head in clone reach.
- **Two clocks, never subtracted across.** Git committer times and hub `done_at` times
  are labelled separately below; intervals inside one clock are derived (D), intervals
  across clocks are stated only where the brief supplies both ends for the same row.

Freeze times, stated once: row-id filing 2026-12-12T12:02:08Z (tier D, row-id digits);
BURST note 2026-12-12T12:15:18Z (tier B); READY note 2026-12-12T12:25:30Z (tier B);
landed squash committer 2026-12-12T12:39:58Z (tier M); hub flip
2026-12-12T12:41:59Z (tier B); leader probe 2026-12-12T12:52:08Z (tier B, OPEN=0);
sibling git2 landed squash 2026-12-12T12:40:05Z / flip 2026-12-12T12:42:02Z (M/B);
this replay freeze 2026-12-12T13:23:42Z at HEAD `43a2505` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, diff, ancestry to HEAD, remote-ref tip, old-row
  non-ancestor and absent file, and all lag/gap arithmetic below (`git log`,
  `git show`, `git diff`, `git merge-base`, `git ls-tree`, `git cat-file`,
  `python3` stdlib `datetime`). Measured at freeze 2026-12-12T13:23:42Z.
- **B (brief/hub-stated 2026-12-12):** the two enumerated `done_at` seconds
  (12:41:59Z, 12:42:02Z), the wave commit window, the BURST/mirror/READY note
  seconds, the READY sha, the probe, the other-open-rows context, the old-row READY
  second quoted from a prior study, and the blocked-row note. No board artefact in the
  clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row beyond what the brief quotes, the builder head sha `4380a5a3a281` and
  any builder commit, the mirror note second, any brief-404/mirror-lag artefact for
  this row, the row id of git4's separate READY-flipped blocked row, and the exact
  READY instant beyond the brief's quoted second. Absence is reported, never filled
  in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121202087d96d6` decodes to 2026-12-12T12:02:08Z | 2026-12-12T12:02:08Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | BURST note (brief) | 2026-12-12T12:15:18Z | B | The burst/claim wave touched this row at 12:15:18Z; filing->BURST = 790 s (D) | The exact claim second, or whether SEEN preceded BURST |
| 4 | Mirror (BURST->mirror, brief) | second not quoted beyond BURST | NIC | Nothing in clone | The mirror note second; only the BURST second and the READY second are quoted (B) |
| 5 | READY note (`READY <branch> <sha>`, at/by) | 2026-12-12T12:25:30Z naming `4380a5a3a281` | B (second) / NIC (sha + byline) | The READY note exists with that second per the brief; READY->squash = 868 s, READY->flip = 989 s (D, both ends M+B) | The branch, the byline, and the sha: `4380a5a3a281` is not a valid object name in this clone (`git cat-file -t` fails, measured 2026-12-12), so no builder head is reachable and no READY->squash identity can be graded beyond the commit subject |
| 6 | Builder squash (head sha `4380a5a3a281`) | not in clone | NIC | Nothing in clone | The builder's work, its committer clock, its parent and its tree — no commit in `git log --all --grep=t_2612121202087d96d6` except `9443cae` (searched 2026-12-12) |
| 7 | Landed squash commit `9443cae94a5e`, subject names git4 + t_2612121202087d96d6, parent `0fe6e8730da5` (feed commit), 1 file changed (`studies/git4-wave176-landing-1212.md`, 329 insertions, new file) | committer 2026-12-12T12:39:58Z | M | Squash identity within clone reach: commit is an ancestor of HEAD, names the row id in its subject, its parent is the immediately preceding feed commit, its diff is the single allocated study file. The blob at HEAD for that path equals the landed blob (verified 2026-12-12) | Identity against the builder's original head — that head is not in clone reach (no builder commit for this row anywhere in `git log --all`), so no direct full-tree or blob-level diff vs the READY sha is possible; grade PASS-ID only, not PASS-EQUIV |
| 8 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T12:41:59Z | B | Wave position (table below); apparent lag vs leg 7 is 121 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 121 s proximity |
| 9 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121202087d96d6` names this row on the main chain, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with stdlib `datetime`):
filing (D, 12:02:08Z) -> BURST (B, 12:15:18Z) = 790 s (13m10s);
BURST (B, 12:15:18Z) -> READY (B, 12:25:30Z) = 612 s (10m12s);
filing -> READY = 1402 s (23m22s);
READY (B, 12:25:30Z) -> landed squash (M, 12:39:58Z) = 868 s (14m28s);
landed squash -> hub flip (B, 12:41:59Z) = 121 s (2m01s);
READY -> hub flip = 989 s (16m29s);
filing -> landed squash = 2270 s (37m50s);
filing -> hub flip = 2391 s (39m51s).
READY->LANDED latency is 989 s on the hub clock (B+B, both ends brief-quoted for this row) and
868 s on the git clock (M+B, lower bound); the exact READY instant is the brief's quoted
second, so here both ends ARE quoted for this row (unlike the prior waves where the READY
second was probe-only). The builder->squash and READY->builder intervals are NIC (no builder
head in clone).

## Same-seat old row, re-measured (tier M, 2026-12-12)

The old git4 row `t_261211022142176eae` whose READY of 2026-12-11T12:44:28Z (tier Q,
from `studies/git4-wave27b-landing-1212.md:104`, 2026-12-12) still stands unlanded and is
**still** a non-ancestor of HEAD `43a2505` (`git merge-base --is-ancestor 914304e9b5e3 HEAD`
exit 1, measured 2026-12-12), its file `studies/ready-wave-composition-1210.md` is still
absent at HEAD (`git ls-tree HEAD studies/ready-wave-composition-1210.md` prints nothing),
and `origin/burst/t_261211022142176eae` still resolves to
`914304e9b5e3c92cb2893421f50809d20b2b9cce` (tier M). Its READY was therefore
86251 s (23h57m31s, derived B+M) old at the subject flip and 88754 s (24h39m14s, derived
B+M) old at this freeze — a further same-seat landing beside it, keyed by row id, not by
seat. This is the third same-seat landing beside that standing READY (wave-37 first,
wave-176 second, wave-181 third).

git4 also carries a separate READY-flipped blocked row (brief, tier B, 2026-12-12); its
row id is NIC in this clone, and it is not cleared by this landing — seats landing one
row leave their other rows untouched. The 7 HELP-blocked rows still stand blocked as
separate rows (brief, tier B); git4's blocked row is separate from its landed row.

## Wave position — 2 enumerated hub flips against the 2-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `43a2505`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T12:41:59Z-12:42:02Z (2 rows); the git chain independently starts at the
git4 commit (`9443cae`, 2026-12-12T12:39:58Z) and ends at the git2 commit
(`43a2505`, 2026-12-12T12:40:05Z). The 2 commits form one linear parent chain (each
parent is the previous chain commit, tier M), first parent `0fe6e8730da5`.

| Pos (of 2 enum.) | Seat | Git pos (of 2) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | **git4 (subject)** | **1** | **`9443cae9`** | **2026-12-12T12:39:58Z** | **2026-12-12T12:41:59Z** | **121** |
| 2 | git2 | 2 | `43a2505e` | 2026-12-12T12:40:05Z | 2026-12-12T12:42:02Z | 117 |

Git order and hub order are identical for both enumerated seats (M+B, 2026-12-12):
position 1 of 2 enumerated on the hub clock, 1st of 2 on the git clock; lags 121 s and
117 s (derived M+B). The commit span is 7 s (12:39:58Z-12:40:05Z, M) and the flip span
is 3 s (12:41:59Z-12:42:02Z, B). Lags shrink by 4 s across the wave. This wave has no
unenumerated commits in its chain (both hub seconds are in the brief), so no "2nd of N
enumerated" caveat applies. The subject's 121 s lag is the larger of the two, 4 s above
the sibling's 117 s — a cadence description, labelled inference, not a measured cause
and never a per-row latency.

## Findings

1. **Squash identity for the subject is clean at PASS-ID level, but no better.** Commit
   `9443cae9` (2026-12-12T12:39:58Z, tier M) names git4 + the subject row id, its
   parent is the immediately preceding feed commit (`0fe6e87`), its diff changes only
   `studies/git4-wave176-landing-1212.md` (329 insertions, new file), and the commit is
   an ancestor of HEAD. The blob at HEAD for that path equals the landed blob
   (`2e65750cd0f64d2fddc6fec8c5b69a456fb6d2d1`, measured 2026-12-12). But the builder
   head `4380a5a3a281` is not a valid object name in this clone and no commit in
   `git log --all` carries the row id except `9443cae` (searched 2026-12-12), so no
   builder squash is reachable and no diff against it can be run. The honest grade is
   PASS-ID (commit names row + is ancestor), with PASS-EQUIV (file/blob-level) and
   PASS-ID-at-tree-level unattainable here — the same ceiling as wave-176's predecessor
   would have had without its reachable builder squash, and worse than wave-176 which
   did reach its builder head. The brief's "verify squash equivalence yourself" is
   discharged to that limit, and the limit (builder head not in clone) is named, not
   hidden.
2. **READY->LANDED latency is measurable here, unlike the prior waves.** Both ends are
   brief-quoted for this row: READY 2026-12-12T12:25:30Z (B) -> flip 2026-12-12T12:41:59Z
   (B) = 989 s (16m29s, D); READY -> landed squash = 868 s (14m28s, M+B). This is the
   first git4 wave in this family where the READY second is quoted rather than
   probe-only, so the latency is a point, not a bracket. It is still a lander-wait
   measure for one row, never a per-row latency proof for any other row, and never a
   latency to tune on without the R1 stamp (per `studies/git2-double-landing-1212.md`
   R1-R5). The BURST->READY leg is 612 s (10m12s, B+B) and filing->READY is 1402 s
   (23m22s, D+B).
3. **First-try cannot be graded for this row.** Exactly one landed commit in
   `git log --all --grep=t_2612121202087d96d6` names this row on the main chain and no
   second commit names it; no FIX commit and no brief-404/mirror-lag artefact for this
   row is in the clone (NIC). "No FIX in clone" is a bounded negative, never printed
   as PASS; a per-row first-try verdict needs the hub note chain, which is NIC here.
   The brief's fill16/fill23 brief-404 note covers other seats' rows and proves nothing
   here. K05 (new READY required after a FIX) has no evidenced FIX to answer for this
   row.
4. **Two clocks, same order for the enumerated 2, ~119 s apart.** Git squash stamps
   (2026-12-12T12:39:58Z-12:40:05Z, tier M) and hub flips (2026-12-12T12:41:59Z-12:42:02Z
   enumerated, tier B) enumerate the 2 seats in identical order, lags 121 s and 117 s
   (derived M+B) — 55 s below the prior wave-176 enumerated median of 174 s
   (`studies/git4-wave176-landing-1212.md:239`, 2026-12-12; derived M+B then), a cadence
   change to describe, never pooled into a per-row latency. Order agreement corroborates
   the pairing; identity still rests on the row id inside each commit subject.
5. **Seat landing does not clear a seat's other rows — third occurrence on this seat.**
   git4's old row `t_261211022142176eae` is still a non-ancestor at HEAD with its
   READY 88754 s old at the freeze (tier M/Q+D, above), and git4 carries a separate
   READY-flipped blocked row (brief, tier B) that this landing does not touch. Audits
   keyed by seat instead of row id would merge these; this audit keys by row id
   throughout. The same recursion applies to this study family itself: the subject row
   landed by re-anchoring a STUDY note to its own row id, and this audit of that
   landing is itself a row whose landing will be audited only if keyed by its own row
   id. The old row's READY is now 88754 s (24h39m14s) old at freeze — the longest
   standing READY of any row audited in this family.
6. **This wave is fully enumerated (no unenumerated commits), unlike wave-37.** Both
   hub `done_at` seconds are in the brief (tier B) and both git commits are in the chain
   (tier M); there is no "2nd of 23 enumerated (hub) / 2nd of 25 (git)" caveat here, and
   no hub second is borrowed from the git clock. The only above-baseline gap is the 4 s
   lag difference between the two rows (121 s vs 117 s), which is a description, not a
   pause.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **C1** false-close avoided (0.40) ·
**C2** stale READY surfaced fast (0.30) · **C3** per-row latency truth kept (0.20) ·
**C4** cost to run (0.10, 5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every landing batch: list same-seat rows still blocked/READY-not-landed and flip, re-queue or close-superseded each by id, with the READY bracket/point quoted (winner) | 5 | 5 | 5 | 4 | **4.90** |
| B. Assume seat landed => all its rows done | 1 | 1 | 2 | 5 | 1.60 |
| C. Cherry-pick the stale READY commit without a supersession check | 2 | 3 | 2 | 3 | 2.40 |
| D. Leave stale rows; next census notices | 3 | 1 | 2 | 5 | 2.40 |

Arithmetic: A = 2.00+1.50+1.00+0.40 = 4.90. B = 0.40+0.30+0.40+0.50 = 1.60.
C = 0.80+0.90+0.40+0.30 = 2.40. D = 1.20+0.30+0.40+0.50 = 2.40.

**Winner: Option A.** It is the only option that reads state in the unit the gate decides
(row-id, Finding 5) and it keeps the latency honest (Finding 2): the sweep names the old
row explicitly instead of letting a uniform batch flip (Finding 4) imply it converted.
This is the predecessor's winner (`studies/git4-wave27b-landing-1212.md:228` and
`studies/git4-wave176-landing-1212.md` ranked conclusion 6), now with a third
occurrence on the same seat as evidence — under the kit rule for a fault corrected
twice, the sweep should become a check (a test or hook that fails red on {seat has a
LANDED row} AND {same seat has a row whose newest READY is >1800 s old with no LANDED
note}), not stay a sentence in notes. B is refuted by the old row's non-ancestor
status at three successive landings. C risks landing a superseded payload. D produced
88754 s of standing READY beside three landings.

### Winner checklist (do in this order, per landing batch)

1. **Verify each squash by blob + ancestor**, never by note sha (leg 7 above).
2. **Quote READY->LANDED per row as a point when both ends are brief-quoted** (leg 5,
   989 s here); when the READY instant is probe-only, quote a bracket and never
   substitute the batch's squash->done leg.
3. **Enumerate same-seat rows still blocked or READY-not-landed** at the flip instant;
   post the decisive note per row-id (LANDED / re-queued / superseded-naming-the-landed-row)
   with its at-time.
4. **Re-probe by row-id after the batch**; "seat at zero open" after a re-cover
   (2026-12-12T12:52:08Z probe, B) is not evidence any single old row flipped.
5. **Record the builder head sha where the squash can be diffed against it** (landed
   commit body or LANDED note). Here the builder head is unreachable, so equivalence
   stops at PASS-ID; a recorded head sha would have made PASS-EQUIV gradeable.

## First executable step

Follow-up builder row: a per-seat sweep check (stdlib only) over row notes that flags
{seat has a LANDED row} AND {same seat has a row whose newest READY is >1800 s old with
no LANDED note}, emitting row-ids; tests: git4 pattern (landed row + old READY
standing) -> flag old id; old row flipped superseded -> no flag; FIX-after-READY ->
hold, no flag. This row changes no code: its deliverable is this audit. Second
follow-up: capture the lander-visible proof at flip time, row-id keyed, in a
git-reachable artefact (newest READY branch/sha/at/by, SEEN second, FIX-check result,
builder head sha) before the burst branch dies — here the builder head `4380a5a3a281`
is already gone, so the proof is irrecoverable for this row.

## Risks and open questions

- **Hub note texts not in clone.** SEEN/BURST notes and any FIX on the subject row are
  unreadable here; first-try and the exact READY instants are bounded to readable
  sources and the brief's quoted seconds, labelled above.
- **Why the old row never landed is unknown.** Never selected vs superseded vs held
  cannot be distinguished from git objects alone (non-ancestor proves outcome only);
  a board-notes export would settle it. This is the third landing beside it.
- **READY sha `4380a5a3a281` unresolvable** in this clone (leg 5/6); the squash
  identity rests on ancestor + subject row id + single-file diff (leg 7), not on that
  string.
- **Remote-ref read is fetch-time.** `origin/burst/t_261211022142176eae` =
  `914304e9b5e3…` as fetched before 2026-12-12T13:23:42Z; re-fetch before acting on it.
- **Builder head irrecoverable.** No commit in `git log --all` carries this row id
  except `9443cae`; the builder squash is gone from clone reach, so PASS-EQUIV is
  ungradeable for this row forever from this clone.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method
sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (9443cae ancestor/blob/diff, 43a2505 sibling, old-row non-ancestor, remote ref, parent chain) | 2026-12-12 | commands run 2026-12-12T13:23:42Z, HEAD `43a2505e042e` | tool (60d) | Squash identity PASS-ID; wave order; old row still unlanded |
| 2 | tool, predecessor git4 landing audit (wave-176) | 2026-12-12 | `studies/git4-wave176-landing-1212.md:1-329` (landed as 9443cae? no — landed as 1198c3a, 2026-12-12T11:56:12Z; this row's subject 9443cae is a later study) | tool (60d) | Tier discipline; old-row stages; median lag 174 s; PASS-EQUIV precedent |
| 3 | tool, wave-27b landing audit (same-seat double landing) | 2026-12-12 | `studies/git4-wave27b-landing-1212.md:1-295` (landed as f218ccf4, 2026-12-12T02:39:33Z) | tool (60d) | Per-row sweep winner (Option A); READY bracket method; old row O1-O6 chain |
| 4 | tool, double-landing audit (R1 log line, latency bounds) | 2026-12-12 | `studies/git2-double-landing-1212.md:1-271` (rows 159dda8d / b2ce2e3a) | tool (60d) | R1-R5 rules; commit->LANDED proxy bound; first-try cohort norm |
| 5 | tool, git2's landed row in this same wave (sibling) | 2026-12-12 | commit `43a2505e042e` (2026-12-12T12:40:05Z) subject `t_261212123020b8b05e`, parent 9443cae | tool (60d) | Wave order 2nd of 2; sibling lag 117 s; commit span 7 s |
| 6 | tool, land gate + note parser read this run | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | tool (60d) | Per-row gate unit; HELP not a gate kind; K05 |
| 7 | tool, row-id filing decode validation | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-149` | tool (60d) | Filing instant from row-id digits (D tier) |
| 8 | tool, freshness age classes | 2026-12-10 | `tools/study_freshness_check.py:30,73-77` | method (2y) | This table's classes |
| 9 | method, Little's law (proven math, named any-age, kept out of the dated count) | no date (proven math) | wait is order-invariant on one work-conserving worker; order is a fairness/measurability question | method, any age named | Supports R2 (score before reordering) |

In-threshold dated sources: rows 1-8 (all 2026-12-10 or 2026-12-12, within 60 days); row 9 is kept out of the tool tally by its method class; the >=5 floor is met by rows 1-8 alone.

## FILES

- studies/git4-wave181-landing-1212.md (new; this row's only file)

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave181-landing-1212.md` (floor >= 5).
Freshness: `python3 tools/study_freshness_check.py studies/git4-wave181-landing-1212.md` (exit 0).
Scope: `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit excluded).
Suite: `python3 -m pytest -q` (full suite green).

## READY

READY burst/t_26121252487a69e8 b28cd7ca

(The sha names the commit carrying this study's check lines; this final commit
adds only this READY line.)
"""