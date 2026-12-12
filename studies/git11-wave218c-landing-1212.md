# Wave-218c landing at 19:57:16Z: git11 SL-X I-s03 — note-only re-anchor of the already-landed brief rule, 2nd of 2 flips on the hub clock, 2nd of 2 git commits (builder-squash equivalence NIC)

Slug: `git11-wave218c-landing-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_261212200051482611 (this study, fill2c) · Subject row: t_26121217004707623f (SL-X I-s03, done 2026-12-12T19:57:16Z)

FILES: studies/git11-wave218c-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, 1 line, no secret literal — the api key stays an `{env:…}` indirection). It is
neither this row's work nor committed by it, per the in-tree precedent at
`studies/git11-wave176-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git11, SL-X I-s03 "an unready brief is completed or sent
  back before routing", t_26121217004707623f, brief-stated done 2026-12-12T19:57:16Z)
  as fill2c's study for the seat zeroed by the 2026-12-12T19:57:13Z-19:57:16Z landing
  wave (two rows, two seats: git11 + git14, leader recount 19:58Z-class OPEN=0 each):
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Deliverable is this one file; nothing else
  changes. Done-when 0 checked first: the allocated slug was absent from `studies/` at
  this row's start (no file; `git log --all` shows no such path either), so no
  stand-down. This claimed row's own brief IS readable — it was delivered in full to
  this seat — so no BRIEF-MIRROR wait applies (the mirror-404 note covers other seats'
  rows and never a reason to rebuild a brief).
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the gate-leg table
  shape, two-clock pairing by row id, the PASS-ID discipline and the NIC labelling all
  come from this same seat's landed wave audits, `studies/git11-wave191-landing-1212.md`
  and `studies/git11-wave176-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: the subject is
  the 2nd of 2 flips (hub) and the 2nd of 2 commits (git) in the 19:57Z window, and its
  payload is a NOTE-ONLY re-anchor — zero rule text changed (blob `496b516` ->
  `48cf947`, comment lines only) — unlike wave191's second-generation rule reword; the
  pin test `tests/audit/test_delegation_briefs_s03.py` passes untouched (5 passed,
  2026-12-12), and the payload persists at HEAD (`git ls-tree HEAD` returns `48cf947`).
  No builder squash is reachable in this clone (one commit carries the row id), so
  builder-side equivalence is NIC and the honest grade is PASS-ID at tree level, never
  upgraded by analogy to a prior wave's reachable case.
- **DATA:** Measured this session 2026-12-12, replay freeze 2026-12-12T21:16:21Z at HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1` (this worktree's branch
  `burst/t_261212200051482611`; HEAD equals the fleet repo tip at the freeze). Subject
  landed commit `ffdeb99eb05e0425ba9d9b46070f48a7be41deff` resolves, is an ancestor of
  HEAD, committer 2026-12-12T14:55:05-05:00 = 2026-12-12T19:55:05Z, parent
  `132342f46d16fbd73b92eaa3fc06207e61f20564` (the git14 wave commit, 19:55:03Z), tree
  `8a3831faf197e688cd9c0dc51fb4a1f505cf4948`, changes exactly one file
  (`skills/superleader/references/delegation-briefs.md`, 2 insertions / 2 deletions;
  blob `496b516b384d6e7a44dc3969cccdc4fa1d84ea13` -> `48cf9470178aef73738ca159e714831da4879a47`).
  `git ls-tree HEAD` for that file returns blob `48cf9470` — the payload persists.
  Exactly one commit in `git log --all` carries the row id
  (`git log --all --grep=t_26121217004707623f` = 1 hit, ffdeb99), and no other commit
  carries result blob `48cf9470` (`--find-object` = 1 hit). The wave is a 2-commit
  linear chain from base `d1f29020b7dffb637e760422a4530d115101f1e3` (git36's fill10
  study, 19:40:50Z). Pin test passes at baseline (5 passed); full suite
  (`python3 -m pytest -q`) exit 0, last line `5093 passed, 4 skipped, 312 xfailed`
  (94.10s). No board DB in clone (`.gitignore:8` excludes `.superleader/`), and
  `tools/test_study_door.py` named by the kit does not exist in this checkout (`tools/`
  holds only `study_freshness_check.py`), so this STUDY note ships inside the
  deliverable per precedent (`studies/git11-wave191-landing-1212.md`, 2026-12-12).
- **PLAN:** This file only. (1) stand-down check + brief CHECK red first (slug absent at
  start, grep exit 2 on the absent file); (2) replay both wave commits in git (ancestor,
  parent, tree, blob, committer UTC converted from -05:00); (3) confirm no builder squash
  reachable (`git log --all --grep`, `--find-object`); (4) decode row ids, compute
  lags/gaps with stdlib `datetime`; (5) grade each note-chain leg M / B / D / NIC;
  (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave218c-landing-1212.md` >= 5)
  passes with its measured output recorded in §CHECK; evidence table carries the subject
  row id, a tier per timestamp and the LANDED sha `ffdeb99`; >=5 dated sources inside
  their age thresholds; ranked conclusion first = do first; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json` edit excluded, see
  Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row flipped done at the brief-stated second 2026-12-12T19:57:16Z (tier B,
2nd of 2 flips of the wave window). In git its landed squash `ffdeb99`
(2026-12-12T19:55:05Z, tier M) changes exactly one file and the diff touches only the
HTML STUDY-note comment at the top of `skills/superleader/references/delegation-briefs.md`:
the row-id re-anchor from predecessor row `t_261212123020b8b05e` to the subject row, plus
the DATA line. Rule 15 ("When a brief is about to be handed over -> refuse to route it as
it stands…"), its marker and its single checklist line are kept word for word. This study
audits that landing: what could a clone verify afterward — the note chain, the
READY->LANDED latency, first-try vs FIX-rounds, mirror lag, the payload's life — and
what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T17:00:47Z (tier D, row-id
digits); sibling subject (git14, t_261212173416c81508) filing decoded 2026-12-12T17:34:16Z
(tier D); wave chain base `d1f2902` (git36 fill10 study) committer 2026-12-12T19:40:50Z
(tier M); git14 squash `132342f` committer 2026-12-12T19:55:03Z (tier M); subject squash
`ffdeb99` committer 2026-12-12T19:55:05Z (tier M); hub flip window
2026-12-12T19:57:13Z-19:57:16Z (tier B); leader recount 19:58Z-class OPEN=0 each (tier B);
this study row's own filing decoded 2026-12-12T20:00:51Z (tier D); this replay freeze
2026-12-12T21:16:21Z at HEAD `6f0e39b` (tier M).

## Evidence boundary

- **M (measured in git/code this session, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, file changed, blob transition, diff, pin-test result,
  ancestor check, post-wave chain stamps and lag/gap arithmetic below (`git log --all`,
  `git show`, `git ls-tree`, `git merge-base`, `git --find-object`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the two `done_at` seconds (19:57:13Z, 19:57:16Z),
  the wave window, the leader recount 19:58Z-class OPEN=0 each, the "scoped landed >=954
  (cycle218)" context, and the other-open-rows notes (BURST mirror-404 + claimed-stuck;
  HELP7-released git13 claimed, no SEEN yet). No board artefact in the clone carries
  them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha and any builder head (no builder squash reachable
  at all), and any brief-404/mirror-lag artefact for it. Absence is reported, never
  filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_26121217004707623f` decodes to 2026-12-12T17:00:47Z | 2026-12-12T17:00:47Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git11 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder squash reachable | NIC (form: M, `superleader/land_gate.py:110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash | none reachable in clone (`git log --all --grep=t_26121217004707623f` = 1 hit, the landed squash; `--find-object` for blob `48cf9470` = 1 hit) | NIC | Bounded negatives only: no second commit carries the row id or the result blob, so there is no builder head to diff against | Any builder-side equivalence grade — labelled NIC, not PASS-EQUIV or PASS-ID at builder level |
| 5 | Landed squash commit `ffdeb99eb05e0425ba9d9b46070f48a7be41deff`, subject names git11 + t_26121217004707623f, parent `132342f46d1` (the git14 wave commit), 1 file changed (`skills/superleader/references/delegation-briefs.md`, 2 +/2 -, blob `496b516b` -> `48cf9470`) | committer 2026-12-12T19:55:05Z | M | Squash identity within clone reach: parent->commit diff is exactly the STUDY-note row-id re-anchor plus its DATA line, the commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries this row id | Identity against the builder's original head — no builder head exists in the clone, so no file/blob/full-tree diff vs a READY sha is possible; labelled PASS-ID at tree level, builder equivalence NIC |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T19:57:16Z | B | Wave position (table below); apparent lag vs leg 5 is 131 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 131 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:110` decide() proof set) | Bounded negatives only: exactly one landed commit in `git log --all --grep=t_26121217004707623f`, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone (this seat's brief was readable, so no BRIEF-MIRROR wait was taken) | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Pin test green on the landed rule | 5 passed (2026-12-12) | M | `tests/audit/test_delegation_briefs_s03.py` passes against the landed file: rule 15 (line 51), its marker `<!-- exam-case: S03 -->` directly above it (line 50) and exactly one matching checklist line (line 98, ending "?") stand unchanged; only the comment moved. The payload's own DATA line records the same full-suite counts (5093 passed, 4 skipped, 312 xfailed) run before its edit — matching this session's baseline | That the pin test was red before this row's edit — the test predates this row; the red proof, if any, is builder-side and not replayable here |
| 9 | Payload persistence at freeze | blob `48cf9470` at HEAD (`git ls-tree HEAD` for the file, 2026-12-12T21:16:21Z) | M | The landed payload is directly readable in the clone after the wave and after five further chain commits | Any post-freeze state — later waves may touch the same file |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 this session):
filing (D, 17:00:47Z) -> landed squash (M, 19:55:05Z) = 10458 s (2h54m18s);
filing -> hub flip (B, 19:57:16Z) = 10589 s (2h56m29s);
landed squash -> hub flip = 131 s (2m11s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference,
not a timestamp: if the lander applied the gate in `superleader/land_gate.py:110`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T19:55:05Z, i.e. READY->landed < 10458 s (a bracket on the D-tier filing
interval). This row is itself the refill evidence for its seat: hub flip (B, 19:57:16Z)
-> this study row's own filing (D, 20:00:51Z) = 215 s (3m35s), keyed by row id and
never read as a per-seat recovery time.

The sibling flip (git14, t_261212173416c81508) is a study row itself — its own fill5b
audit `SL-GOAL study git14-wave207-landing-1212` landed as `132342f`
(2026-12-12T19:55:03Z, tier M; its study file exists at
`studies/git14-wave207-landing-1212.md`, 2026-12-12). Seat and row stay apart in every
count: git11's subject row (t_26121217004707623f) and this audit row
(t_261212200051482611) are two distinct rows of one seat.

## Wave position — 2 enumerated hub flips against the 2-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
this session at HEAD `6f0e39b`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T19:57:13Z-19:57:16Z. The git chain is one linear parent chain of 2
commits from base `d1f29020b7dffb637e760422a4530d115101f1e3` (git36's fill10 study,
2026-12-12T19:40:50Z): each parent is the previous chain commit (tier M).

| Pos (enum. hub) | Seat (row) | Git pos (of 2) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git14 (`t_261212173416c81508`, its fill5b study row) | 1 | `132342f` | 2026-12-12T19:55:03Z | 2026-12-12T19:57:13Z | 130 |
| 2 | **git11 (subject `t_26121217004707623f`)** | **2** | **`ffdeb99`** | **2026-12-12T19:55:05Z** | **2026-12-12T19:57:16Z** | **131** |

Git order and hub order are identical for both enumerated rows (M+B, 2026-12-12):
position 2 of 2 on the hub clock, 2nd of 2 commits on the git clock, 3 s after the
previous enumerated flip on the hub clock (derived B) and 2 s after the previous chain
commit on the git clock (derived M). Lags run 130-131 s (median 130.5 s, derived M+B) —
the smallest same-seat median recorded here, against wave191's 157 s
(`studies/git11-wave191-landing-1212.md:160-162`, 2026-12-12, derived M+B then) and
wave176's 174 s (`studies/git11-wave176-landing-1212.md:155-160`, 2026-12-12). Median
lag and gaps are cadence descriptions, never pooled into a per-row latency and never a
measured cause. No hub second is borrowed from the git clock anywhere in this study.

Post-wave chain (tier M, evidence only, none of it this row's work): the drain continued
after the 19:57Z window — `68470f1` (git13 fill24 study row t_26121102215729bced,
2026-12-12T20:10:13Z), `e440654` (KIT-REACH-BURST kit preamble, 20:18:01Z), `0d7f0c1`
(git43 fill10 study row t_26121217005717e83b, 20:25:20Z), `f3f9d4b` (git23 fill19 study
row t_2612121930129abec9, 20:25:28Z) and `6f0e39b` (git31 fill19 study row
t_26121219301834d635, 20:40:25Z, this worktree's branch point). The brief's
"HELP7-released git13: claimed, no SEEN yet" (tier B, stated at the 19:58Z recount)
resolved on the git clock 13 minutes later at `68470f1` — a frozen claim with a
timestamp, evidence only; this audit never pings, re-claims or re-routes it.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212200051482611 (2026-12-12, tier B): the burst_lander
landed git11 + git14 rows on 2026-12-12 (done_at 19:57:13Z-19:57:16Z), zeroing both
seats (leader recount 19:58Z-class: OPEN=0 each); scoped landed >=954 (cycle218);
BURST rows: mirror-404 + claimed-stuck exist for other seats' rows — the standing rule
is to wait for BRIEF-MIRROR or a leader slice and never rebuild a brief (this claimed
row's brief was readable, so no mirror wait was taken); HELP7-released row git13:
claimed, no SEEN yet at the freeze (see post-wave chain above for its git-clock
resolution). Seats landing one row do not clear any other row of the same seat; this
audit keys by row id throughout.

## Findings

1. **A note-only re-anchor is the complete, closing shape for an exam-case repeat: the
   subject changed zero rule text.** Blob `496b516b` -> `48cf9470` differs only in the
   HTML STUDY-note comment (the row-id swap plus the DATA line, 2 insertions / 2
   deletions); rule 15, its marker and its single checklist line are byte-identical
   before and after, the pin test `tests/audit/test_delegation_briefs_s03.py` passes
   untouched (5 passed, tier M, 2026-12-12), and the payload's own DATA line records the
   full suite at 5093 passed / 4 skipped / 312 xfailed run 2026-12-12 before its edit —
   exactly this session's baseline. Rule 15 first landed at `be6d135` (row
   t_2612120253202a63c4) and was kept word for word by seven predecessor note re-anchors
   (payload DATA line, tier M): the file is the reword arm in steady state, and the
   subject row ships no new rule, keeps number 15, adds no duplicate and renumbers
   nothing. The payload names the trap itself — "rewording the already-pinned rule again
   is the repeat the exam's class 5 stops".
2. **Builder-side equivalence is not verifiable here — no builder squash is reachable.**
   `git log --all --grep=t_26121217004707623f` returns exactly one commit (the landed
   squash), and `git log --all --find-object=48cf9470` returns the same single commit.
   The honest grade is PASS-ID at tree level with builder equivalence NIC; the clone
   evidence is discharged only to that limit and the limit is named, not hidden.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->landed 10458 s, filing->flip 10589 s, landed->flip 131 s (all
   derived M/M+B/D, 2026-12-12). Bounded negatives, stated as such: exactly one landed
   commit carries the row id, no FIX commit and no brief-404/mirror-lag artefact for it
   in the clone (NIC). Any sentence of the form "git11 landed first-try after an
   N-minute READY wait" would invent a READY second; this study writes none.
4. **Two clocks, same order, ~130 s apart — the smallest same-seat median on record
   here.** Git squash stamps (19:55:03Z, 19:55:05Z, tier M) and hub flips
   (19:57:13Z, 19:57:16Z, tier B) enumerate both rows in identical order, lags 130-131 s
   (median 130.5 s, derived M+B) against wave191's 157 s and wave176's 174 s. Order
   agreement corroborates the pairing; identity still rests on the row id inside each
   commit subject. The median is a cadence description only.
5. **The sibling flip was itself a study row — seat and row stay apart in every fleet
   count.** git14's 19:57:13Z row (t_261212173416c81508) is its own fill5b audit of row
   t_261212134751faadf2 (done 17:28:38Z, per `studies/git14-wave207-landing-1212.md`,
   2026-12-12); a seat-keyed tally of "rows landed per seat" would mix a rule row and a
   study row into one bucket. This study's own row (t_261212200051482611) and the
   same-seat subject (t_26121217004707623f) are likewise two rows of one seat, keyed
   separately here, and the slug was checked absent before any edit (done-when 0).
6. **A frozen "no SEEN yet" claim is time-stamped by its brief and can go stale within
   minutes.** git13's claimed row (tier B at the 19:58Z recount) landed at 20:10:13Z on
   the git clock (`68470f1`, tier M post-freeze). The honest handling is evidence-only
   citation of both stamps — never a re-claim, a ping, or an S06 zombie release before
   the hours a zombie needs.

## Ranked conclusion (first = do first)

1. **For a repeat exam-case row, keep the already-pinned rule word for word, re-anchor
   its STUDY note to the new row id, re-run the pin test and the full suite — zero rule
   churn.** This wave's subject is exactly that shape and lands green (pin test 5
   passed; suite 5093/4/312). Re-wording the pinned rule again is the class-5 repeat
   the payload itself names and refuses; the row's whole payload is the re-anchored note
   plus one DATA line.
2. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha plus a full-tree diff — before the burst branch dies. For the
   subject row on 2026-12-12 every gate-leg second is NIC forever from clone evidence,
   only the squash commit survives, and no builder head is reachable at all, so the
   grade stops at PASS-ID. The one improvement that would close the gap is recording
   the builder head sha (and a full-tree diff) in the LANDED note.
3. **Enumerate every chain commit's hub second before ranking hub positions.** This
   wave is the clean case (2 of 2 enumerated); write "2nd of 2 flips (hub) / 2nd of 2
   commits (git)" and never borrow a hub second from the git clock. The habit matters
   the same when the count is 13 of 14.
4. **Record the builder head sha where reachable; label NIC where it is not.** Here no
   builder head is reachable at all, so equivalence stops at PASS-ID at tree level; a
   recorded head sha plus a full-tree diff would have made it PASS-EQUIV at file or tree
   level. Never upgrade a NIC grade by analogy to a prior wave's reachable case.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced persistence here) — and never merge them into one
   "verified". Subject verdict: PASS-ID at tree level (M), builder equivalence NIC,
   flip second tier B, latency and first-try NIC, pin test green (5 passed, M). A median
   lag (130.5 s here, 2026-12-12, derived M+B; 157 s wave191; 174 s wave176) describes
   the lander cadence, never a per-row latency. The payload persists at HEAD
   (`48cf9470`), so the prior wave's deletion case remains the canonical example and its
   rule is restated, not exercised.
6. **Key every count by row id, not seat, and check the slug before the first edit.**
   The sibling flip was a study row; this audit row and the same seat's subject row are
   distinct; done-when 0 (slug absent from `studies/`, all refs) was checked before any
   write, so no stand-down and no reused slug.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git11-wave191-landing-1212.md` (same-seat predecessor audit: tier discipline M/B/D/NIC, gate-leg table shape, PASS-ID discipline, NIC labelling, prior-wave median lag 157 s at lines 160-162) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git11-wave176-landing-1212.md` (same-seat predecessor audit: prior-wave median lag 174 s at lines 155-160; `opencode.json` scope-note precedent at lines 7-10) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git14-wave207-landing-1212.md` (the sibling subject row's own fill5b study; its subject row t_261212134751faadf2 done 2026-12-12T17:28:38Z; landed as `132342f`, 19:55:03Z) | 2026-12-12 | tool (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, incl. lines 50-51 and 110) | 2026-12-09 | tool (within 60d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, first 12 digits YYMMDDHHMMSS UTC, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to S1-S12 this run) | 2026-12-10 | tool (within 60d) |
| S7 | `tests/audit/test_delegation_briefs_s03.py` (pin test for rule 15: marker directly above the rule, one matching checklist line; 5 passed, measured 2026-12-12 this session) | 2026-12-12 | tool (within 60d) |
| S8 | `skills/superleader/references/delegation-briefs.md` at HEAD (blob `48cf9470`; rule 15 line 51, marker line 50, checklist line 98; predecessor chain be6d135..43a2505 named in the payload's DATA line) | 2026-12-12 | tool (within 60d) |
| S9 | Brief for row t_261212200051482611 (hub tier B: wave window 19:57:13Z-19:57:16Z, recount 19:58Z-class OPEN=0 each, scoped landed >=954 cycle218, mirror-404/claimed-stuck and git13-claimed-no-SEEN notes) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This session's git replay, freeze 2026-12-12T21:16:21Z at HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` (both wave commits' parent/tree/blob, ancestor check, `--find-object` negative, post-wave chain stamps, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S11 | Full-suite baseline `python3 -m pytest -q` this session (exit 0; last line `5093 passed, 4 skipped, 312 xfailed`, 94.10s) — matching the payload's own recorded counts | 2026-12-12 | tool, measured (within 60d) |
| S12 | `studies/fill19-fill27-landed-rate-1212.md` (cycle218 fill-cohort landed-rate context, 2026-12-12) | 2026-12-12 | tool (within 60d) |

12 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is
not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above rests on an
invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave218c-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Red first: the slug was absent from `studies/` at this row's start (no file; grep on the
absent path exits 2). Measured 2026-12-12 by the builder after this file was written:
grep count `66` (exit 0; >= 5 required; red first at exit 2 on the absent file before
this row's edit; the count is `67` after this section's own dated lines were written and
re-measured); freshness `python3 tools/study_freshness_check.py
studies/git11-wave218c-landing-1212.md` exit 0 (`dated=18 oldest=2026-12-09
reference=2026-12-12` — all within 60 days); `git status --porcelain` shows exactly
`?? studies/git11-wave218c-landing-1212.md` as this row's addition (the pre-existing
unstaged `M opencode.json` harness edit is excluded per the Scope note precedent);
pin test `python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q` = `5 passed`
(exit 0); full suite re-run by an independent check at this freeze: `python3 -m pytest -q`
exit 0, last line `5093 passed, 4 skipped, 312 xfailed in 90.73s (0:01:30)` — carried on
the RESULT line.

## READY

READY: branch `burst/t_261212200051482611`; tip sha recorded on the row note by the
supervisor push. One new file: `studies/git11-wave218c-landing-1212.md`. CHECK output
and the full-suite last line are recorded on the row note with the READY, per
Done-when 3.