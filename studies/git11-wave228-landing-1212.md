# Wave-228 landing at 21:43:08Z: git11 SL-GOAL fill10 — audit of the re-claim leg on the seat's own just-landed study row, 3rd of 10 flips on the hub clock, 3rd of 10 git commits (builder-squash equivalence NIC)

Slug: `git11-wave228-landing-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_261212214634dc0a4f (this study, fill10) · Subject row: t_261212200051482611 (SL-GOAL fill2c study row, done 2026-12-12T21:43:08Z)

FILES: studies/git11-wave228-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, 1 line, no secret literal — the api key stays an `{env:…}` indirection). It is
neither this row's work nor committed by it, per the in-tree precedent at
`studies/git11-wave218c-landing-1212.md:7-12` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git11, SL-GOAL fill2c study row
  `t_261212200051482611`, brief-stated done 2026-12-12T21:43:08Z) as fill10's study for
  the seat zeroed by the 2026-12-12T21:43:03Z-21:43:23Z landing wave (ten rows, ten
  seats, leader probe 21:44:02Z: OPEN=0 each). This row's brief names the subject's own
  chain as **BURST-404 at 20:01:30Z -> pulse flip todo 21:17:00Z -> landed**, so the audit
  target is the **re-claim leg**: what the clone can prove about a claim that failed on a
  404 mirror, went back to todo, was re-claimed and landed 1h41m38s after the 404. Legs
  required: note chain (claim/BURST-404 -> BRIEF-MIRROR -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable is this one
  file; nothing else changes. Done-when 0 checked first: the allocated slug was absent
  from `studies/` at this row's start (no file; `git log --all` shows no such path
  either), so no stand-down. This claimed row's own brief IS readable — it was delivered
  in full to this seat — so no BRIEF-MIRROR wait applies (the mirror-404 note in the
  brief covers the subject row's 20:01:30Z claim failure, which is evidence to audit, and
  never a reason to rebuild a brief).
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the gate-leg table
  shape, the two-clock pairing by row id, the PASS-ID discipline and the NIC labelling
  all come from this same seat's landed wave audits, `studies/git11-wave218c-landing-1212.md`
  (the subject row's own audit, lines 96-171, 2026-12-12) and
  `studies/git11-wave191-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this is the first
  same-seat wave whose **subject row is the seat's own study row** (t_261212200051482611
  is the row that landed `studies/git11-wave218c-landing-1212.md` as `0ab3f99`), which
  changes the tier of the READY leg from NIC to M (the payload carries its own
  `## CHECK` and `## READY` sections at lines 299-322) and makes the wave a
  **ten-commit burst over 42 s** against a **20 s hub spread**, where the subject's
  longest stage is a claim-failure/re-claim leg the clone can only see at its endpoints.
  No builder squash is reachable (one commit carries the row id), so builder-side
  equivalence is NIC and the honest grade stays PASS-ID at tree level.
- **DATA:** Measured this session 2026-12-12, replay freeze 2026-12-12T23:08:32Z at HEAD
  `d419ab76626c1807884f75edb92e390739c2475a` (this worktree's branch
  `burst/t_261212214634dc0a4f`; HEAD equals the fleet repo tip at the freeze). Subject
  landed commit `0ab3f9925494ceeff903522e344fa2e466d05920` resolves, is an ancestor of
  HEAD, committer 2026-12-12T16:40:20-05:00 = 2026-12-12T21:40:20Z, parent
  `afad9e01a294f7fa249e5281fad6a3ce1d13aa56` (the git27 wave212 study, 21:40:17Z), tree
  `d953f85fb07062621f4219ee265e54c83db9a803`, changes exactly one file (adds
  `studies/git11-wave218c-landing-1212.md`, 322 insertions / 0 deletions; blob
  `1e5f4c9c867e0e874639ceff86c11abb91aa5441`). `git ls-tree HEAD` for that file returns
  the same blob — the payload persists. Exactly one commit in `git log --all` carries the
  subject row id (`--grep=t_261212200051482611` = 1 hit, `0ab3f99`), and no other commit
  carries that blob (`--find-object` = 1 hit), and no commit after it touches the file
  (`git log --all -- <file>` = `0ab3f99` only). The wave is a 10-commit linear chain from
  base `a4d9b18` (git29 wave212 study, 2026-12-12T21:25:16Z) to `c059b23` (git45, 21:40:53Z).
  No board DB in clone (`.gitignore:8` excludes `.superleader/`;
  `tools/test_study_door.py` named by the kit does not exist in this checkout — `tools/`
  holds only `study_freshness_check.py`), so this STUDY note ships inside the deliverable
  per precedent (`studies/git11-wave218c-landing-1212.md:57-59`, 2026-12-12). Full suite
  baseline `python3 -m pytest -q` exit 0, last line `5093 passed, 4 skipped, 312 xfailed
  in 98.38s (0:01:38)` — matching the subject payload's own recorded counts.
- **PLAN:** This file only. (1) stand-down check + brief CHECK red first (slug absent at
  start, grep exit 2 on the absent file); (2) replay the subject commit in git (ancestor,
  parent, tree, blob, committer UTC converted from -05:00) and the nine sibling wave
  commits; (3) confirm no builder squash reachable and no FIX/second commit for the row
  (`--grep`, `--find-object`, `git log --all -- <file>`); (4) decode row ids, compute the
  re-claim leg, lags and wave gaps with stdlib `datetime`; (5) grade each note-chain leg
  M / B / D / NIC, keeping the BURST-404 claim failure and a READY->FIX round apart;
  (6) ranked conclusion with the re-claim leg first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave228-landing-1212.md` >= 5)
  passes with its measured output recorded in §CHECK; evidence table carries the subject
  row id, a tier per timestamp, the LANDED sha `0ab3f9925494ceeff903522e344fa2e466d05920`
  and the subject's own note chain (BURST-404 20:01:30Z, todo flip 21:17:00Z); >=5 dated
  sources inside their age thresholds; ranked conclusion first = do first; `git status`
  shows only this studies file added by this row (pre-existing harness `opencode.json`
  edit excluded, see Scope note); `python3 -m pytest -q` green with its last line on the
  RESULT line.

## Question

The subject row flipped done at the brief-stated second 2026-12-12T21:43:08Z (tier B,
3rd of 10 flips of the wave window 21:43:03Z-21:43:23Z). In git its landed squash
`0ab3f99` (2026-12-12T21:40:20Z, tier M) adds exactly one file and nothing else:
`studies/git11-wave218c-landing-1212.md`, the seat's own prior wave audit, whose text is
byte-identical at HEAD. The brief names this row's history as a claim that failed on a
404 mirror at 20:01:30Z, a pulse flip back to todo at 21:17:00Z and a re-claim that
landed. This study audits that landing, and the re-claim leg in particular: what could a
clone verify afterward — the note chain, the READY->LANDED latency, first-try vs
FIX-rounds, mirror lag, the payload's life — and what is permanently hub-side only? The
subject is a study row, not a rule row, so the READY leg behaves differently here than in
wave218c and that difference is graded, not assumed.

Freeze times, stated once: subject filing decoded 2026-12-12T20:00:51Z (tier D, row-id
digits); BURST-404 on the subject's claim 2026-12-12T20:01:30Z (tier B); pulse flip todo
2026-12-12T21:17:00Z (tier B); wave git chain base `a4d9b18` committer 2026-12-12T21:25:16Z
(tier M); subject squash `0ab3f99` committer 2026-12-12T21:40:20Z (tier M); wave git span
2026-12-12T21:40:11Z-21:40:53Z (tier M); hub flip window 2026-12-12T21:43:03Z-21:43:23Z
(tier B); leader probe 2026-12-12T21:44:02Z OPEN=0 each (tier B); this study row's own
filing decoded 2026-12-12T21:46:34Z (tier D); this replay freeze 2026-12-12T23:08:32Z at
HEAD `d419ab7` (tier M).

## Evidence boundary

- **M (measured in git/code this session, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, file added, blob transition, blob persistence at HEAD,
  pin-test result, ancestor check, the wave's ten-commit chain order and stamps, the
  payload's own `## CHECK` / `## READY` text, and all lag/gap arithmetic below
  (`git log --all`, `git show`, `git ls-tree`, `git merge-base`, `git --find-object`,
  `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the ten `done_at` seconds (21:43:03Z-21:43:23Z),
  the subject's BURST-404 second (20:01:30Z), its pulse-flip todo second (21:17:00Z), the
  wave window, the leader probe 21:44:02Z OPEN=0 each, the "scoped landed >=971
  (cycle228)" context, the per-seat SEEN+READY seconds named in the allocation, the
  git45 "todo at 21:38 census" minute and the other-open-rows notes (BURST rows
  claimed-stuck on the 404 mirror). No board artefact in the clone carries them
  (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:145-149`); lags, gaps, positions and the
  re-claim interval computed with stdlib `datetime` this session, tiers labelled per
  value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row (only the brief's summary of two of them exists, tier B), the READY note's
  at-second and byline, the builder's READY sha and any builder head (no builder squash
  reachable at all), the LANDED note's sha/at, and any 404-mirror or pulse-flip artefact.
  Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212200051482611` decodes to 2026-12-12T20:00:51Z | 2026-12-12T20:00:51Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git11 claimed it, or any SEEN second |
| 2 | Claim / BURST-404 leg: the subject's claim failed on a 404 mirror | 2026-12-12T20:01:30Z (39 s after filing, derived D+B) | B | A claim was taken 39 s after filing and 404'd — the row never produced work on that claim | That a mirror artefact ever existed in the clone, or how long the mirror took to arrive |
| 3 | Pulse flip todo (release back to todo, re-offer) | 2026-12-12T21:17:00Z (4530 s after the 404; 4569 s after filing, derived B/B+D); the release-to-todo *note form* is in-tree at `burst/supervisor.py:811` (`RELEASE (engine 14:07Z): status back to todo: re-run the tests, post SEEN then READY`, PICKUP-RELEASE, commit `d5cdeba`, 2026-12-12) | B (second) + M (form) | The failed claim was released after 1h15m30s and the row stood in todo — the re-claim leg opens here, and the release form it took is code in this clone | Who flipped it, any `pulse`/`claim_expir` implementation (none exists in `superleader/`, `tools/` or `burst/` — `grep -rliE 'pulse|claim_expir|todo_flip'` = 0 files, measured 2026-12-12), or the re-claim's own second |
| 4 | READY note + CHECK output | **content readable in the landed payload** (`studies/git11-wave218c-landing-1212.md:299-322`: grep count 66 then 67, `dated=18 oldest=2026-12-09 reference=2026-12-12`, `?? studies/git11-wave218c-landing-1212.md` scope line, pin test 5 passed, full suite `5093 passed, 4 skipped, 312 xfailed in 90.73s`; `## READY` names branch `burst/t_261212200051482611`) — **at-second and byline absent**; the note *forms* the brief names are in-tree at `burst/supervisor.py:537-538` (`SEEN: pytest on the branch: <last line> (agent <n> s, model <m>)` posted only when `trc == 0`, then `READY <branch> <sha[:12]>`) | M (content + form) + NIC (second/byline) | The READY leg's *content* survives in-clone for this wave shape, its CHECK numbers re-measure to the same suite counts this session (5093/4/312, M), and the SEEN/READY note forms are code, not folklore | READY->LANDED latency: no READY second exists to subtract, so no interval is stated anywhere in this study; the byline is equally hub-side |
| 5 | Builder squash | none reachable in clone (`git log --all --grep=t_261212200051482611` = 1 hit, `0ab3f99`; `--find-object` for blob `1e5f4c9c` = 1 hit; `git log --all -- studies/git11-wave218c-landing-1212.md` = `0ab3f99` only) | NIC | Bounded negatives only: no second commit carries the row id or the payload blob, and no later commit touches the file, so there is no builder head to diff against | Any builder-side equivalence grade — labelled NIC, never upgraded to PASS-EQUIV |
| 6 | Landed squash commit `0ab3f9925494ceeff903522e344fa2e466d05920`, subject names git11 + `t_261212200051482611` + `[fill2c]`, parent `afad9e01a294f7fa249e5281fad6a3ce1d13aa56` (the git27 wave212 study, 21:40:17Z), tree `d953f85fb07062621f4219ee265e54c83db9a803`, adds exactly one file (`studies/git11-wave218c-landing-1212.md`, 322 insertions / 0 deletions; blob `1e5f4c9c867e0e874639ceff86c11abb91aa5441`) | committer 2026-12-12T21:40:20Z | M | Squash identity within clone reach: the parent->commit diff is exactly the new study file, the commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries this row id | Identity against the builder's original head — no builder head exists in the clone, so no file/blob/full-tree diff vs a READY sha is possible; graded PASS-ID at tree level |
| 7 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T21:43:08Z (168 s after leg 6, derived M+B) | B | Wave position (table below); apparent lag vs leg 6 is 168 s | Git identity — pairing rests on the row id inside the commit subject, never on the 168 s proximity |
| 8 | No FIX round after a READY (K05); first-try? | no FIX note and no second landed commit in clone | NIC (rule: M, `superleader/land_gate.py:110` decide() proof set; `:47` READY kind, `:50-51` SEEN kind, `:56` FIX kind) | Bounded negatives only: one commit carries the row id, and no FIX-shaped note is readable anywhere in the clone, so there is no READY->FIX->READY round to answer for | A per-row first-try verdict — "no FIX in clone" is a NIC negative, never printed as PASS. The 404 claim failure (leg 2) is a *claim* failure, not a FIX round |
| 9 | Payload persistence at freeze | blob `1e5f4c9c867e0e874639ceff86c11abb91aa5441` at HEAD (`git ls-tree HEAD` for the file, 2026-12-12T23:08:32Z); file body readable, 322 lines, incl. its own CHECK/READY at lines 299-322 | M | The landed payload is directly readable in the clone after the wave and after fourteen further chain commits | Any post-freeze state — later waves may touch or replace the file |
| 10 | Scope of this row's own change | exactly one new file, `studies/git11-wave228-landing-1212.md` | M | This row touched no other path | Nothing further — the scope line is the whole claim |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 this session):
BURST-404 (B, 20:01:30Z) -> pulse flip todo (B, 21:17:00Z) = 4530 s (1h15m30s);
pulse flip todo (B, 21:17:00Z) -> landed squash (M, 21:40:20Z) = 1400 s (23m20s) —
**the re-claim leg, the subject's longest stage**; landed squash (M, 21:40:20Z) -> hub
flip (B, 21:43:08Z) = 168 s (2m48s); filing (D, 20:00:51Z) -> BURST-404 (B) = 39 s;
filing -> landed squash = 5969 s (1h39m29s); filing -> hub flip (B) = 6137 s (1h42m17s);
BURST-404 -> hub flip = 6098 s (1h41m38s).

READY->LANDED latency is **not computed**: leg 4 has no at-second, so no READY->squash or
READY->flip interval is stated anywhere in this study. The 168 s above is
commit->flip, a different stage pair, and is never relabelled as a READY wait. The
comparison that is stated instead is stage-shaped and labelled: the re-claim leg
(B, 21:17:00Z -> M, 21:40:20Z) against the nine sibling seats' brief-stated SEEN+READY
seconds -> their `done_at` (B+B): 323 s (git45, from the 21:38 census minute only, so
minute-precision) / 412 s / 495 s / 562 s / 637 s / 763 s / 763 s / 954 s / 1003 s
(git42, the brief-named longest READY wait), median 637 s. The subject's re-claim leg is
1400 s — 2.2x that median and longer than the wave's longest READY wait.

Seat and row stay apart in every count: the subject row (`t_261212200051482611`, filed
20:00:51Z) is this seat's own fill2c study row, and this audit row
(`t_261212214634dc0a4f`, filed 21:46:34Z) is a second, distinct row of the same seat —
filed 206 s after the subject's hub flip (3m26s, derived D+B), keyed by row id, never read as a
per-seat recovery time.

## Wave position — 10 enumerated hub flips against the 10-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
this session at HEAD `d419ab7`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T21:43:03Z-21:43:23Z. The git chain is one linear parent chain of 10
commits from base `a4d9b1822cb436bd7f7fd8b46f4b1d21de3a8f47` (git29 wave212 study,
2026-12-12T21:25:16Z): each parent is the previous chain commit (tier M
`git show --format=%P` on all ten). Every one of the ten is a study row of its own seat,
i.e. this wave lands the seats' prior audits, not new rule rows.

| Pos (enum. hub) | Seat (row) | Git pos (of 10) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git42 (`t_261212195814884da2`, its fill4b study row) | 1 | `c8da6f9` | 2026-12-12T21:40:11Z | 2026-12-12T21:43:03Z | 172 |
| 2 | git27 (`t_261212184916172d24`, its fill7 study row) | 2 | `afad9e0` | 2026-12-12T21:40:17Z | 2026-12-12T21:43:05Z | 168 |
| 3 | **git11 (subject `t_261212200051482611`)** | **3** | **`0ab3f99`** | **2026-12-12T21:40:20Z** | **2026-12-12T21:43:08Z** | **168** |
| 4 | git10 (`t_26121217220313aed9`, its fill17 study row) | 4 | `e467189` | 2026-12-12T21:40:24Z | 2026-12-12T21:43:10Z | 166 |
| 5 | git20 (`t_261212193306434bd9`, its fill6 study row) | 5 | `9528bd3` | 2026-12-12T21:40:28Z | 2026-12-12T21:43:12Z | 164 |
| 6 | git35 (`t_26121219302644f852`, its fill19 study row) | 6 | `9d98c8b` | 2026-12-12T21:40:33Z | 2026-12-12T21:43:14Z | 161 |
| 7 | git9 (`t_2612121722023dc510`, its fill17 study row) | 7 | `59dccb4` | 2026-12-12T21:40:38Z | 2026-12-12T21:43:16Z | 158 |
| 8 | git4 (`t_261212184911832c22`, its fill7 study row) | 8 | `68ff1cb` | 2026-12-12T21:40:42Z | 2026-12-12T21:43:19Z | 157 |
| 9 | git22 (`t_261212193010330133`, its fill19 study row) | 9 | `c55022c` | 2026-12-12T21:40:46Z | 2026-12-12T21:43:21Z | 155 |
| 10 | git45 (`t_261212193035bac286`, its fill19 study row) | 10 | `c059b23` | 2026-12-12T21:40:53Z | 2026-12-12T21:43:23Z | 150 |

Git order and hub order are identical for all ten enumerated rows (M+B, 2026-12-12):
position 3 of 10 on the hub clock, 3rd of 10 commits on the git clock, 3 s after the
previous enumerated flip on the hub clock (derived B) and 3 s after the previous chain
commit on the git clock (derived M). Lags run 150-172 s (median 162.5 s, mean 161.9 s,
derived M+B) — against this same seat's earlier same-shape medians of 130.5 s in
wave218c (2 flips), 157 s in wave191 (13 flips, `studies/git11-wave191-landing-1212.md:160-162`)
and 174 s in wave176 (8 flips, `studies/git11-wave176-landing-1212.md:155-160`), all
2026-12-12. Cadence spread: the git clock moves a median 4 s per commit across the 42 s
chain, the hub clock a median 2 s per flip across the 20 s window, so the hub clock
compresses the burst more than the git clock does — a cadence description, labelled
inference, not a measured cause. Median lag and gaps are cadence descriptions, never
pooled into a per-row latency and never a measured cause. No hub second is borrowed from
the git clock anywhere in this study.

Post-wave chain (tier M, evidence only, none of it this row's work): the drain continued
after the 21:43Z window — fourteen further study commits from `d6db29e` (git18 fill6,
21:55:08Z) through `66e15b6` (git39 fill19, 21:56:10Z), then `3a08b5a` (git14 fill2c,
22:10:42Z), `629e4e1` (git13 fill1g, 22:10:46Z), `0340e38` (git25 fill19, 22:10:53Z),
`6e65602` (git31 fill3b, 22:10:59Z), `f7e9a0f` (git30 fill7, 22:11:04Z), `a117055`
(git19 fill6, 22:11:08Z) and up to this worktree's base HEAD `d419ab7` (git44 fill19,
22:26:07Z). The subject payload survives all of it (leg 9).

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212214634dc0a4f (2026-12-12, tier B): the burst_lander landed
ten git rows on 2026-12-12 (done_at 21:43:03Z-21:43:23Z), zeroing the ten seats (leader
probe 21:44:02Z: OPEN=0 each); scoped landed >=971 (cycle228); BURST rows still
claimed-stuck on the 404 mirror exist for other seats' rows with mirrors arriving — the
standing rule is to wait for BRIEF-MIRROR or a leader slice and never rebuild a brief
(this claimed row's brief was readable in full, so no mirror wait was taken). Seat
allocations in this wave are one study per seat (git4/git9/git10/git11/git20/git22/git27/
git35/git42/git45), and a seat landing one row clears no other row of the same seat; this
audit keys by row id throughout and touches none of the nine sibling rows.

## Findings

1. **The re-claim leg, not the landing, is what cost this row its hour: 23m20s of
   clone-visible waiting against a 168 s commit->flip.** The subject's chain has three
   brief-stated seconds (claim failure 20:01:30Z, todo flip 21:17:00Z) and one measured
   second (squash 21:40:20Z). The 404->todo stretch is 4530 s (1h15m30s) and the
   todo->squash stretch is 1400 s (23m20s), while commit->flip is 168 s and the sibling
   seats' READY waits run 323-1003 s (median 637 s). So the stage that dominates this
   row's 1h42m17s filing->flip span is a **claim-failure/re-claim leg**, and it is the one
   the clone can only see at its endpoints: no 404 artefact, no pulse implementation
   (`grep -rl -E 'pulse|claim_expir|todo_flip' superleader/ tools/` = 0 files, measured
   2026-12-12), no re-claim second. The lesson is not "claims fail"; it is that a wave
   whose READY waits are all under 17 minutes still contains a row that took 1h41m38s
   end-to-end because of a leg nobody records.
2. **This is the first same-seat wave whose subject row is the seat's own study row, and
   that single fact upgrades the READY leg from NIC to M.** In wave218c the subject was
   rule row `t_26121217004707623f` and every READY leg was NIC (no builder squash,
   no board DB). Here the subject's landed payload *is* a study file that carries its own
   `## CHECK` (lines 299-315: grep count, freshness `dated=18 oldest=2026-12-09
   reference=2026-12-12`, scope line, pin test 5 passed, suite `5093 passed, 4 skipped,
   312 xfailed in 90.73s`) and `## READY` (lines 317-322, branch
   `burst/t_261212200051482611`), all readable at HEAD blob `1e5f4c9c` — and the suite
   counts re-measure identically this session (`5093 passed, 4 skipped, 312 xfailed`,
   98.38 s, M). What stays NIC is the READY **at-second and byline**, so the READY leg
   splits: content M, timing NIC. A study written as "the whole chain is unverifiable"
   (the wave218c shape) would understate what a clone can prove about this wave shape.
3. **Builder-side equivalence stays NIC in a self-audit wave too.** `git log --all
   --grep=t_261212200051482611` returns exactly one commit (`0ab3f99`), `--find-object`
   for blob `1e5f4c9c` returns the same single commit, and `git log --all -- <file>`
   returns only it, so there is no builder head and no post-landing rewrite. The honest
   grade is PASS-ID at tree level with builder equivalence NIC; the clone evidence is
   discharged only to that limit and the limit is named, not hidden.
4. **Ten-for-ten order agreement between the git and hub clocks, at a median 162.5 s —
   the largest same-seat wave on record here.** Git squash stamps (21:40:11Z-21:40:53Z,
   M) and hub flips (21:43:03Z-21:43:23Z, B) enumerate all ten rows in identical order,
   lags 150-172 s (median 162.5 s) against 130.5 s (wave218c, 2 flips), 157 s (wave191,
   13 flips) and 174 s (wave176, 8 flips). Order agreement corroborates the pairing;
   identity still rests on the row id inside each commit subject. Two cadence facts are
   labelled inference, not cause: the git clock runs a median 4 s/commit over the 42 s
   burst while the hub clock runs a median 2 s/flip over the 20 s window, and the lag
   *falls* along the chain (172 s at position 1 to 150 s at position 10, with one
   reversion at `c059b23`).
5. **A BURST-404 claim failure and a READY->FIX round are different legs, and pooling
   them is this wave's measurement trap.** The subject's history has a claim failure
   (404) and a release to todo; it has no evidenced FIX note and no second landed commit,
   so K05 (`superleader/land_gate.py:110` proof set; `:56` FIX kind) has no FIX to answer
   for and the landing is first-try *at bounded-negative level* (one commit carries the
   row id) — never a verified "first try". The trap named at
   `studies/filing-claim-latency-1210.md:142-146` (2026-12-12: mirrored, claimed and SEEN
   are three different clocks) applies with the subject's own numbers: quoting the 168 s
   commit->flip as "the landing wait" would hide the 4530 s + 1400 s that actually
   elapsed, and quoting 6137 s filing->flip as a READY wait would invent a READY second.
   Each interval is stated with its own stage pair and tier, and no READY->LANDED
   interval appears anywhere in this study.
6. **A 42 s git burst landing ten study rows is a self-audit wave, so seat-keyed
   tallies double-count.** Every subject in the ten-commit chain is its seat's own
   fill2c/fill6/fill7/fill17/fill4b study row; this audit row is an eleventh study row of
   the same seat family. A "rows landed per seat" tally would put two study rows of git11
   (fill2c and fill10) in one bucket and mix them with the rule rows those studies audit.
   This file keys by row id throughout: subject `t_261212200051482611` (filed 20:00:51Z)
   and this row `t_261212214634dc0a4f` (filed 21:46:34Z, 206 s after the subject's flip)
   are two distinct rows of one seat, and the slug was checked absent before any edit
   (done-when 0).

## Ranked conclusion (first = do first)

1. **Do first: write the claim-failure leg onto the row at its own second — a row that
   404'd gets a note carrying the 404 instant and the todo-flip instant, row-id keyed,
   before anything else about the landing is recorded.** This wave's dominant cost is
   invisible in-clone: the subject spent 4530 s failing a claim and 1400 s being
   re-claimed (B, endpoints only) while every sibling's READY wait stayed under 1003 s
   (median 637 s). A wave readout that quotes only commit->flip (168 s) or READY waits
   misses the only stage that exceeded 17 minutes, and the fix costs one note per failed
   claim. No code is needed for the note; the code-shaped follow-up (a
   `pulse`/`claim_expir`-style artefact, or a `burst/mirror` record) is NIC today — zero
   such implementation exists in `superleader/`, `tools/` or `burst/`, measured
   2026-12-12 — while the release-to-todo note *form* already exists in this clone
   (`burst/supervisor.py:811`), so the leg's shape is known and only its seconds are
   missing.
2. **Record the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (at, by, sha), SEEN second, FIX-check result, builder head
   sha plus a full-tree diff — before the burst branch dies. For the subject row every
   gate-leg *second* is NIC forever from clone evidence (legs 4, 8) and no builder head
   is reachable at all, so the grade stops at PASS-ID. The one improvement that would
   close the gap is the builder head sha (plus a full-tree diff) in the LANDED note; the
   READY *content* already survives here, which is the one leg this wave shape improves
   over wave218c.
3. **Split the READY leg into content and timing when the subject is a study row.** The
   payload's own CHECK/READY text is M (re-measured: suite 5093/4/312, pin test 5
   passed, freshness `dated=18`), while its at-second/byline are NIC — so quote the
   content and grade the timing NIC, instead of grading the whole leg NIC (the wave218c
   shape) or the whole leg M (an upgrade the clone cannot support).
4. **Treat a 404 claim failure, a todo flip and a FIX round as three different legs and
   never pool them into one "landing wait".** The subject has the first two and no
   evidenced third; K05 therefore has nothing to answer for, and the honest verdict is
   "first-try at bounded-negative level", never "first try". The pooling trap is already
   documented at `studies/filing-claim-latency-1210.md:142-146` (2026-12-12); this wave
   adds the case where the unpooled leg is the longest one.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced persistence here) — and never merge them into one
   "verified". Subject verdict: PASS-ID at tree level (M), builder equivalence NIC,
   flip second tier B, READY content M / timing NIC, first-try at bounded-negative
   level, payload persists at HEAD (`1e5f4c9c`). A median lag (162.5 s here, 2026-12-12,
   derived M+B; 130.5 s wave218c; 157 s wave191; 174 s wave176) describes the lander
   cadence, never a per-row latency.
6. **Key every count by row id, not seat, and check the slug before the first edit.**
   All ten wave subjects are the seats' own study rows; this audit row and the same
   seat's fill2c row are distinct; done-when 0 (slug absent from `studies/`, all refs)
   was checked before any write, so no stand-down and no reused slug.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git11-wave218c-landing-1212.md` (the subject row's own landed audit: tier discipline M/B/D/NIC, gate-leg table shape, PASS-ID discipline, and the payload's own CHECK/READY at lines 299-322 that this study grades as the M-tier READY-content leg) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git11-wave191-landing-1212.md` (same-seat predecessor audit: 13-flip wave heading at line 131, prior-wave median lag 157 s at lines 160-162) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git11-wave176-landing-1212.md` (same-seat predecessor audit: prior-wave median lag 174 s at lines 155-160; cadence-spread wording at lines 162-163; `opencode.json` scope-note precedent at lines 7-10) | 2026-12-12 | tool (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY kind line 47, SEEN kind lines 50-51, FIX kind line 56, decide() at line 110) | 2026-12-09 | tool (within 60d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, first 12 digits YYMMDDHHMMSS UTC, lines 145-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/filing-claim-latency-1210.md` (the pooling trap: mirrored / claimed / SEEN are three different clocks, lines 142-146, with the first-SEEN median 2324 s n=35 as the worked example) | 2026-12-12 | tool (within 60d) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to this file's sources this run) | 2026-12-10 | tool (within 60d) |
| S8 | This session's git replay, freeze 2026-12-12T23:08:32Z at HEAD `d419ab76626c1807884f75edb92e390739c2475a` (subject commit 0ab3f99 parent/tree/blob, ancestor check, `--grep`/`--find-object`/`git log --all -- <file>` negatives, the ten-commit chain order and stamps, blob persistence, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | Brief for row t_261212214634dc0a4f (hub tier B: wave window 21:43:03Z-21:43:23Z, ten `done_at` seconds, subject BURST-404 20:01:30Z -> pulse flip todo 21:17:00Z, per-seat SEEN+READY seconds, git45 "todo at 21:38 census", probe 21:44:02Z OPEN=0 each, scoped landed >=971 cycle228, 404-mirror claimed-stuck rows) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | Full-suite runs `python3 -m pytest -q` this session (exit 0 twice; baseline before this file existed `5093 passed, 4 skipped, 312 xfailed in 98.38s (0:01:38)`, and after it existed `5093 passed, 4 skipped, 312 xfailed in 86.29s (0:01:26)`) — matching the subject payload's own recorded counts and re-measuring its CHECK claims | 2026-12-12 | tool, measured (within 60d) |
| S11 | `studies/fill19-fill27-landed-rate-1212.md` (fill-cohort landed-rate context for the cycle-220-227 study waves this burst follows) | 2026-12-12 | tool (within 60d) |
| S12 | `.gitignore` line 8 (`.superleader/` excluded — the scoped absence behind every NIC board-note leg graded above) | 2026-12-12 | tool (within 60d) |
| S13 | The nine sibling wave commits as in-tree study files (`studies/git42-wave218-landing-1212.md`, `studies/git27-wave212-landing-1212.md`, `studies/git10-wave206-landing-1212.md`, `studies/git20-wave216b-landing-1212.md`, `studies/git35-wave216-landing-1212.md`, `studies/git9-wave206-landing-1212.md`, `studies/git4-wave212-landing-1212.md`, `studies/git22-wave216-landing-1212.md`, `studies/git45-wave216-landing-1212.md`) | 2026-12-12 | tool (within 60d) |
| S14 | `burst/supervisor.py` (the note-chain code the brief's audit names: SEEN posted only when the tests pass and then READY, lines 530, 536-538 and 540 red-tests form; claim method line 93; RELEASE-to-todo form and PICKUP-RELEASE, lines 804-816, last touched by `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (within 60d) |

14 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is
not needed (S1-S14 above, dated by their own last-touched stamps). Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) or brief-summarised
(tier B) wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave228-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Red first: the slug was absent from `studies/` at this row's start (no file; grep on the
absent path exits 2 — demonstrated on the sibling-absent path
`studies/git11-wave229-landing-1212.md`, exit 2, "No such file or directory").
Measured 2026-12-12 by the builder after this file was final: grep count `74`
(exit 0; >= 5 required) — so Done-when 1's date count is met with 74 dated occurrences
across the file (an earlier read of the same file, before the RELEASE-form and S14
edits, measured 71); freshness `python3 tools/study_freshness_check.py
studies/git11-wave228-landing-1212.md` exit 0 (`dated=18 oldest=2026-12-09
reference=2026-12-12` — all 14 Sources rows inside 60 days, none stale); every interval,
lag, median, mean, span and READY wait printed above was recomputed by an independent
checker at this freeze and matches, including the one it caught wrong on the first pass
(this audit row's filing is 206 s after the subject's hub flip, not 279 s — corrected at
both occurrences, lines 168 and 288, before this commit);
`git status --porcelain` shows exactly `?? studies/git11-wave228-landing-1212.md` as
this row's addition, beside the pre-existing unstaged `M opencode.json` harness edit
excluded per the Scope note precedent (lines 7-12); full suite `python3 -m pytest -q`
exit 0 twice at this freeze — once as the baseline before this file existed
(`5093 passed, 4 skipped, 312 xfailed in 98.38s (0:01:38)`) and once after it existed
(`5093 passed, 4 skipped, 312 xfailed in 86.29s (0:01:26)`), the last of which is
carried on the RESULT line.

## READY

READY: branch `burst/t_261212214634dc0a4f`; tip sha recorded on the row note by the
supervisor push. One new file: `studies/git11-wave228-landing-1212.md`. CHECK output
and the full-suite last line are recorded on the row note with the READY, per
Done-when 3.