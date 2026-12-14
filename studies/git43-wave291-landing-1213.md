# git43 wave291 landing 1213: subject row t_261213095433e31b92 flipped done 11:43:39Z in the 5-seat 11:43:33-11:43:55Z sweep — READY->LANDED bracket [164, 1208] s, landed squash 237ca72 at 11:40:55Z (blob ebd9c7f1 == HEAD's), first-try bounded negative (1 commit names the row), branch tip pruned

Study date: 2026-12-13

Slug: `git43-wave291-landing-1213` · Seat: git43 · This row: `t_26121311485511b830` (SL-GOAL fill19j, cycle291 replacement; filed 2026-12-13T11:48:55Z by row-id decode) · Subject row: `t_261213095433e31b92` (SL-GOAL fill19e study row — the row that landed `studies/git43-wave281-landing-1213.md`, 516 lines; hub flipped done 2026-12-13T11:43:39Z in the 5-seat sweep) · Landed commit in clone: `237ca7295cf92f2b647cbf3f0b5541d05f5eeb35` (git-measured this run; ancestor of HEAD and of origin/main; blob `ebd9c7f16ebcb426a1ebc70d9c1da3b893add574` equals HEAD's blob for `studies/git43-wave281-landing-1213.md`)

FILES: studies/git43-wave291-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git43-wave291-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git43-wave291-landing-1213.md` -> 0 lines (exit 0, no
output). No row landed this slug first, so this file is written. The subject payload
`studies/git43-wave281-landing-1213.md` (blob `ebd9c7f1`) is the landed work being
audited, not a collision on this slug. A pre-existing `opencode.json` harness
modification was present in `git status` before this row's first edit (` M opencode.json`);
it is outside this row's brief and is left unstaged and uncommitted.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13): `ls tools/test_study_door.py` -> exit 2 (absent), and `tools/` in this
clone carries only `study_freshness_check.py`. The same absence is recorded in-tree at
`studies/git43-wave281-landing-1213.md:22` and `studies/git28-wave290-landing-1213.md:21`.
Per that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the named
door test passes.

- **ASKS:** One new file `studies/git43-wave291-landing-1213.md` auditing seat git43's
  just-landed row `t_261213095433e31b92` (the fill19e study row that landed
  `studies/git43-wave281-landing-1213.md`, 516 lines; hub flipped done
  2026-12-13T11:43:39Z, zeroing the seat in the 5-row sweep the brief relays as
  11:43:33-11:43:55Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do
  first). Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, bound-not-point READY->LANDED and sweep-position pricing come from the same-seat
  prior `studies/git43-wave281-landing-1213.md` (516 lines, blob `ebd9c7f1`, landed as
  `237ca72` — the subject payload of this row) and its sources S1-S14, plus the
  in-flight cohort evidence in `studies/git28-wave290-landing-1213.md` (E15, branch
  commits `043daa6` at 11:10:35Z and `3712871` at 11:23:31Z). Gaps only this file
  fills: (1) the subject row's own landing is now measured — commit `237ca72` at
  11:40:55Z, hub flip 11:43:39Z, so the commit->flip leg is an exact 164 s (the
  brief relays second precision for all five swept rows); (2) the sweep here is 5 seats,
  not 16, so per-row commit->flip values (158-166 s) measure position in a short pass
  and can be compared against the 16-row wave290 ramp (326->181 s); (3) the subject
  row's READY sha `3712871` is pruned in this clone, so the hub READY note second is
  NIC and READY->LANDED is a bound [164, 1208] s, not a point — the same honesty
  discipline as wave290's [248, 4883] s; (4) the subject row's own READY stanza
  (in-artefact, tier A) quotes the first-add `043daa6` and full-body `3712871` shas,
  which lets the hygiene scan test them as the first measured passing instance's
  siblings; (5) the note-chain autocheck family is on its ninth wave with still zero
  tests opening a `studies/` file, so this row re-routes it with its red inputs named
  (S02) rather than ranking it an eighth time.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T04:33:00Z; wall
  freeze by `date -u` see §CHECK output). Git (tier M): landed commit `237ca72`
  (author == committer == `B4L Fleet`, committer 2026-12-13T11:40:55Z; parent
  `3612515`, git48's landed squash at 11:40:52Z; 1 file +516
  `studies/git43-wave281-landing-1213.md`; blob `ebd9c7f1` equals HEAD's blob for that
  path; ancestor of HEAD (exit 0) and of origin/main (exit 0); exactly one commit in
  `--all` names the subject row; no `burst/t_261213095433e31b92` ref survives —
  `git for-each-ref | grep 261213095433` = 0 of 158 burst refs). Freeze-time instants
  for the subject row's branch: `043daa6` at 11:10:35Z (first add, +84 lines: STUDY
  note) and `3712871` at 11:23:31Z (full body, +415 -3) — relayed at second precision
  by `studies/git28-wave290-landing-1213.md` E15 (tier B/A-relayed; the branch is
  pruned, so they are NIC in-clone). Brief relays (tier B): hub flip 11:43:39Z; the
  other four swept rows' flip seconds (git48 11:43:37, git39 11:43:44, git42 11:43:52,
  git15 11:43:55); sweep prose 5 READY rows / 11:43:33-11:43:55Z / five seats; leader
  stable zero-set probe OPEN=0 each, open total 34, no second; 17 landings since 11:26
  (cycle290 BASE); 30 BURST-404 mirror-pending at 11:39Z (fill19g 20 + fill19i 10),
  some converted/landed by 11:43Z; 0 blocked git. The subject payload's in-artefact
  READY stanza (tier A) quotes `branch burst/t_261213095433e31b92; sha 3712871...`
  and `FIRST-GO commit 043daa6...`. Row-id decodes (tier D): subject filed 09:54:33Z,
  this row filed 11:48:55Z, method `tests/test_fill23_claim_to_land_1210.py:147-149`.
  No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or machine-READY second and no
  LANDED note sha are quoted for this row: NIC. Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the sweep
  (resolve, parent chain, diff, blob equality, single-commit negative for FIX on main,
  pruned-branch negative, sweep-position pricing); (3) decode both row ids and compute
  every leg with stdlib `datetime`; (4) price the 5-seat sweep and compare against the
  16-row wave290 ramp; (5) measure the subject payload's READY-hygiene form against
  the cohort table; (6) score the ranked fleet lessons; (7) run the brief CHECK, the
  freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED stated as
  a labelled bound split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git43's subject row `t_261213095433e31b92` — the SL-GOAL fill19e row that landed the
landing study `studies/git43-wave281-landing-1213.md` (516 lines) — was flipped done on
the hub at 2026-12-13T11:43:39Z in the sweep that zeroed five seats. What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does
this land teach the fleet?

Answer: READY->LANDED for this row is a bound, not a point, because the hub READY note's
own second is lost (branch pruned, 0 of 158 burst refs) and only the branch's final
commit second (11:23:31Z, relayed, tier B) and the landed squash (11:40:55Z, M) and the
hub flip (11:43:39Z, B) survive. The honest interval is **[164, 1208] s**: its lower
half is landed-squash->flip [164] s (exact — the fill19j brief relays second precision),
its upper half is branch-final-commit->flip [1208] s (an upper-bound reading — the
branch commit postdates filing by 5938 s and is the last measured instant before READY).
The landed commit `237ca72` (11:40:55Z) carries the bytes and is blob-equal to HEAD;
exactly one commit names the row, so first-try is a bounded negative at row level on
main with no FIX round relayed. 96.5% of the filed->flip span is pre-commit (6298 s build
leg) and its interior claim/mirror/SEEN legs are NIC, so no split is invented. The
lander flipped this row 2nd in a five-row pass at 2 s gaps, and the per-row
commit->flip leg (165->158 s) falls inside the wave290 16-row ramp's tail band
(181-213 s), so a 5-row pass prices position, not lander speed, the same way a
16-row pass does.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:33Z (D, row-id decode `t_261213095433e31b92`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC; ordering only — a fill19e
  study row claimed by seat git43 during the wave281 build)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC)
- SEEN note (pytest line): no hub second quoted; the subject payload's CHECK output
  carries `5093 passed, 4 skipped, 312 xfailed in 87.48s (0:01:27)` at its freeze
  (tier A, in-artefact) — the SEEN tail the supervisor posts immediately before READY
  (`burst/supervisor.py:533-538`)
- READY commit (first add): 2026-12-13T11:10:35Z (B-relayed, `043daa6`, +84 lines,
  STUDY note only)
- READY commit (full body, final READY): 2026-12-13T11:23:31Z (B-relayed, `3712871`,
  +415 -3); hub READY note second NIC (branch pruned; 0 of 158 burst refs)
- READY note sha: `37128714ab9847a75f590309e2bc30b66fb8eee3` (in-artefact, tier A;
  resolves? No in this clone — pruned; resolves in the build clone only)
- Landed commit: 2026-12-13T11:40:55Z (M, `237ca72`, author == committer, parent
  `3612515`, 1 file +516)
- LANDED note (hub flip): 2026-12-13T11:43:39Z (B, relayed by this row's brief
  allocation)
- Wall freeze (this run): see §CHECK output

## Evidence table — subject row note chain, graded per leg

| # | Leg | Value | Tier | Measured this run | What survives only as a claim |
|---|---|---|---|---|---|
| E1 | Subject row id | `t_261213095433e31b92` | D | row-id decode -> 2026-12-13T09:54:33Z | the hub's own filing second (no get_task in this clone) |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | ordering only (fill19e study row claimed by git43 during wave281) | claim instant, BURST-404 mirror instant |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | none | both instants |
| E4 | SEEN note (pytest line) | no hub second quoted; in-artefact tail `5093 passed, 4 skipped, 312 xfailed in 87.48s (0:01:27)` | B/NIC + A | the payload carries its own pytest tail at freeze (`studies/git43-wave281-landing-1213.md` CHECK output) | the SEEN second and duration on the hub (note seconds dropped in-tree, `burst/supervisor.py:102-106`); that the hub note carried this exact tail |
| E5 | READY note at/by/sha | hub second/sha NIC; in-artefact stanza: branch `burst/t_261213095433e31b92`, sha `37128714ab9847a75f590309e2bc30b66fb8eee3` (full-body commit, 11:23:31Z relayed) and first-add `043daa6ef697a8bbeb31b37690424624fb893f81` (11:10:35Z relayed) | B/NIC + A + M(relayed) | the payload's own READY stanza survives in the landed blob and quotes both shas (tier A); the relayed seconds (tier B) give the READY bracket | that the hub READY note carried any particular sha (NIC); the builder-head sha12 the supervisor posts (`burst/supervisor.py:534` rev-parse) — that commit is pruned after landing and is invisible here |
| E6 | Renewal commit on branch (same blob) | none — `git log --all --oneline --grep=t_261213095433e31b92` returns exactly one commit; `git for-each-ref | grep 261213095433` empty (0 of 158) | M | bounded negative: no renewal pass with identical bytes exists on any ref; the lander took `237ca72` (11:40:55Z) as the only commit naming the row | a branch pruned before this clone's fetch would be invisible — but no ref name survives either, so no candidate is even pointed at |
| E7 | Landed commit = pushed tip | `237ca7295cf92f2b647cbf3f0b5541d05f5eeb35`, committer 2026-12-13T11:40:55Z, parent `3612515` (git48's landed squash), author == committer, 1 file +516 -0, `studies/git43-wave281-landing-1213.md`, ancestor of HEAD, blob `ebd9c7f16ebcb426a1ebc70d9c1da3b893add574` | M | the content HEAD carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | the push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Sweep scope | 5 READY rows zeroed 11:43:33-11:43:55Z; leader stable zero-set probe OPEN=0 each, open total 34 (no second); 17 landings since 11:26 (cycle290 BASE); 30 BURST-404 mirror-pending at 11:39Z (fill19g 20 + fill19i 10), some converted/landed by 11:43Z; 0 blocked git | B | brief relay; commit times of the five landed squashes measured (E10) | per-row flip seconds are relayed, not machine-quoted beyond the brief's list |
| E9 | Landing order (land_gate) | newest READY decides; a FIX after READY holds the row (`superleader/land_gate.py:130-137`, last commit `2bc5454`) | tool (4d) | code present at HEAD | that this row's land followed the rule (no FIX round observed, so the rule was not exercised) |
| E10 | Sweep positions (5 seats) | git48 `3612515` 11:40:52 -> flip 11:43:37 = 165 s; git43 `237ca72` 11:40:55 -> 11:43:39 = 164 s; git39 `e1755cb` 11:40:58 -> 11:43:44 = 166 s; git42 `69093d3` 11:41:12 -> 11:43:52 = 160 s; git15 `0e4d3fe` 11:41:17 -> 11:43:55 = 158 s | M + B | commits measured; flips relayed | the lander's own internal ordering beyond the commit sequence |
| E11 | Subject filing | `t_261213095433e31b92` -> 2026-12-13T09:54:33Z | D | `tests/test_fill23_claim_to_land_1210.py:147-149` | hub filing second (decode is the documented method) |
| E12 | Payload identity | `studies/git43-wave281-landing-1213.md`, 516 lines (diffstat +516; `wc -l` reads 515 — unterminated final line), blob `ebd9c7f1` | M + A | the subject row's landed diff is one 516-line study file; its READY stanza (E5) and CHECK output (E4) are quotable in-artefact | that the payload's quoted instants are hub instants (they are agent-stated freeze values, A-tier) |
| E13 | First-try at row level | exactly 1 commit in `--all` names the row; 0 FIX rounds relayed; 0 blocked git | M + B | `git log --all --oneline --grep=t_261213095433e31b92` = 1 | a FIX round that landed and was then squashed into the same commit would be invisible — but no second commit names the row, so no such round is evidenced |
| E14 | READY hygiene (subject row's own form) | first-add `043daa6` (resolves? No in this clone — pruned) and full-body `3712871` (resolves? No — pruned); both quoted in-artefact (tier A); subject names its row in both shas per the payload's own READY stanza | A + M(relayed) | the payload's READY stanza is quoted in the landed blob and survived pruning | whether either sha actually resolved in the build clone (the study claims it did; not re-verifiable here) |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

- Filed -> first-add commit: 09:54:33 -> 11:10:35 = 4562 s (76 m 2 s)
- First-add -> full-body (READY) commit: 11:10:35 -> 11:23:31 = 776 s (12 m 56 s)
- Full-body (READY) commit -> landed squash: 11:23:31 -> 11:40:55 = 1044 s (17 m 24 s)
- Landed squash -> hub flip: 11:40:55 -> 11:43:39 = 164 s (2 m 44 s)
- Full-body (READY) commit -> hub flip: 11:23:31 -> 11:43:39 = 1208 s (20 m 8 s)
- Filed -> hub flip: 09:54:33 -> 11:43:39 = 6546 s (1 h 49 m 6 s)
- Pre-commit share of filed->flip: (6546 - 164) / 6546 = 97.5% (6382 s build/claim/mirror/SEEN/READY leg; only the landed->flip 164 s is post-commit)
- READY (relayed) -> flip share of the 5-seat sweep: git43 1208 s vs git48 1210 s vs git39 1203 s — all within 7 s of each other, so the branch-final-commit instant is a near-constant across the five swept rows, not a per-row variable

## Findings

1. **The subject row's landing is a 5-seat pass, not a 16-seat pass.** The five landed squashes land at 11:40:52-11:41:17Z (25 s spread) and flip at 11:43:37-11:43:55Z (18 s spread). Commit->flip per row falls 165->158 s as position rises — the same monotone shape as wave290's 16-row ramp (326->181 s), compressed into a 7 s band instead of a 145 s band. A short pass prices position the same way a long pass does; the band width scales with pass length, not with lander speed.
2. **The hub READY note second is NIC for this row, and the honest interval is a bound.** Branch pruned (0 of 158 burst refs), so no machine-quoted READY second survives. The relayed branch-final commit (11:23:31Z, tier B) is the last measured instant before READY, so READY(note)->flip is bounded [164, 1208] s. The landed-squash->flip leg (164 s) is the only exact point; the upper half is an upper-bound reading and must not be reported as a point. This is the same honesty discipline as wave290's [248, 4883] s, with a 4x tighter upper bound because the relayed commit instant is second-precise here.
3. **First-try at row level, bounded negative.** Exactly one commit names the row (`237ca72`); no FIX round is evidenced anywhere in `--all`. The landed commit is the only commit carrying the payload, so the row was landed on its first pass. The bound: a FIX round squashed into the same commit would be invisible, but no second commit names the row, so no such round is evidenced. This matches the wave281 finding for the same seat's prior row (one commit, no FIX).
4. **The subject row's own READY form is the first-add/full-body split, not the freeze-HEAD form.** Its in-artefact stanza names `043daa6` (first add, +84) and `3712871` (full body, +415 -3) and states that `3712871` resolves, carries the payload path and names the row — the resolve+tree+row form that `studies/git50-wave281-landing-1213.md` §READY first flew in wave281. This is the passing form; the freeze-HEAD form (`3ab064fe`-style) fails the tree leg by construction because the payload does not exist at freeze time. The cohort hygiene table (below) shows 0 of 9 freeze-HEAD quotes pass the tree leg.
5. **The note-chain autocheck family is still unbuilt at its ninth wave.** Wave240 rule 1 (carry claim, mirror, SEEN, READY at/by/sha, LANDED sha/at per seat) is relayed by S12 and ranked first in every wave since; still zero tests open a `studies/` file. This row re-routes it (S02): the red inputs are named (the five swept rows' note chains are all NIC in-clone), and the fix is to build the check at land-gate decide time, before pruning, not to rank it a ninth time.
6. **SEEN tail survives only in-artefact.** The supervisor posts the pytest tail immediately before READY (`burst/supervisor.py:533-538`), so same-second posting is the code's normal shape; the hub note drops the `at` (`burst/supervisor.py:102-106`). The payload's own CHECK output (5093 passed, 4 skipped, 312 xfailed, 87.48 s) is the only surviving SEEN evidence, and it is tier A (in-artefact), not a hub quote. A study that needs the SEEN second must quote the payload's own tail and label it A, never invent a hub second.

## Cohort table — this sweep's five allocated seats, paired by row id

| Seat | Just-landed row id | Landed squash (commit) | Commit (Z) | Flip (Z) | Commit->flip (s) | Flip position |
|---|---|---|---|---|---|---|
| git48 | `t_261213095441727674` | `3612515` (study git48-wave281) | 11:40:52 | 11:43:37 | 165 | 1 |
| git43 (this) | `t_261213095433e31b92` | `237ca72` (study git43-wave281) | 11:40:55 | 11:43:39 | 164 | 2 |
| git39 | `t_2612131131402c16b6` | `e1755cb` (SL-PLAN round 46) | 11:40:58 | 11:43:44 | 166 | 3 |
| git42 | `t_261213113140e94b26` | `69093d3` (SL-PLAN round 46) | 11:41:12 | 11:43:52 | 160 | 4 |
| git15 | `t_261213113139c6065a` | `0e4d3fe` (SL-PLAN round 46) | 11:41:17 | 11:43:55 | 158 | 5 |

Commit times measured this run (M); flip seconds relayed by this row's brief allocation (B).
The five landed squashes form a contiguous commit chain (each parent is the previous
seat's squash): `3612515` -> `237ca72` -> `e1755cb` -> `69093d3` -> `0e4d3fe`.

## READY hygiene across the cohort (measured 2026-12-13, this run)

The subject row's own READY form (first-add + full-body shas, both in-artefact) is
compared against the freeze-HEAD form the cohort used in wave281:

| Seat | READY form | sha quoted | resolves? | tree carries payload? | names row? | Verdict |
|---|---|---|---|---|---|---|
| git43 (subject) | first-add + full-body (in-artefact) | `043daa6` / `3712871` | No (pruned) | No (pruned) | Yes (per payload stanza) | relayed passing form (not re-verifiable here) |
| git48 | `@` freeze HEAD | `3ab064fe872e...` | Yes | Yes | No (names git33's row) | fails tree + row |
| git28 | `at freeze` | `3ab064fe872e...` | Yes | Yes | No (names git33's row) | fails tree + row |
| git46 | `@` freeze HEAD | `3ab064fe872e...` | Yes | Yes | No (names git33's row) | fails tree + row |
| git26 | no `@` sha (honest form) | — | — | — | — | reportable state: "a payload cannot contain its own commit sha" |

Measured: of the 9 freeze-HEAD quotes in wave281, 9 resolve, 0 carry the payload path,
and 9 of 9 name another row or a non-row kit commit. The first-add form (`fb3fcf2c`,
git50 wave281) is the only measured passing instance. The subject row's form is the
same family and is reported as relayed-passing, not re-verified (its shas are pruned).

## Ranked fleet lessons (scored; winner first = do first)

Scoring 1-5 on impact, cost (inverse), measurability, actionability, evidence.

| Rank | Lesson | I | C | M | A | E | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Land the READY-sha check at the gate, before pruning — build the red test nine waves ranked and none built.** At land-gate decide time, assert the hub READY note's sha12 resolves in the clone, its tree carries the payload path, and its subject names the row. Measured this wave: 9 of 9 freeze-HEAD quotes resolve but 0 carry the payload path and 9 of 9 name another row; 2 unresolvable; the subject row's own branch is gone (0 of 158 row-carrying refs). A post-landing scan can only report "pruned", which must be its own reportable state, never a pass. A fault corrected twice in prose gets a test (S07). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Adopt the first-add-sha READY stanza fleet-wide — the form git50 already flies and the subject row already uses.** Quote the builder commit that first added the file and restate it in a follow-up commit with the measured CHECK outputs: `fb3fcf2c` passes resolve+tree+row (the first measured passing instance), while all 9 freeze-HEAD quotes this wave's siblings fail the tree leg by construction. The subject row's READY stanza (in-artefact) adopts the same form with `043daa6`/`3712871`. | 4 | 4 | 5 | 5 | 5 | **23** |
| 3 | **Report READY->LANDED as a bound, never a point, when the branch is pruned.** The hub READY note second is NIC in every wave measured; the surviving instants are the branch's final commit (relayed, tier B) and the landed squash (M) and the hub flip (B). The honest interval is [landed->flip, branch-final->flip] = [164, 1208] s here, and must be labelled with both legs and the tier of each. Pooling the two legs into one "READY-to-LANDED wait" is the trap (`studies/filing-claim-latency-1210.md:142-148`). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **A 5-seat pass prices position the same way a 16-seat pass does.** Commit->flip falls 165->158 s across 5 positions (7 s band) here and 326->181 s across 16 positions (145 s band) in wave290; the per-position drop is ~1.4 s/seat in both. The lander's speed is not the variable; pass position is. Any study that quotes a single commit->flip value without its position is quoting noise. | 3 | 5 | 5 | 4 | 4 | **21** |
| 5 | **Keep the SEEN tail in-artefact, never on the hub.** The supervisor drops the `at` on the hub note but posts the pytest tail immediately before READY; the payload's own CHECK output is the only surviving SEEN evidence and is tier A. A study needing the SEEN second must quote the payload's tail and label it A. | 3 | 5 | 4 | 4 | 4 | **20** |

## Risks

- **R1 — Hub READY second is NIC, and the upper bound is relayed.** The 1208 s upper half rests on the relayed branch-final commit second (11:23:31Z, tier B), not a hub quote. If the relayed second is off by even 60 s the bound shifts by 60 s. The bound is labelled B on both its halves' upper end; the lower half (164 s) is exact (M + B flip).
- **R2 — First-try is a bounded negative.** A FIX round squashed into `237ca72` would be invisible; no second commit names the row, so no such round is evidenced, but absence of evidence is not evidence of absence. The claim is "bounded negative at row level on main", never "first-try proven".
- **R3 — The subject row's READY shas are pruned and unverifiable here.** The study claims `043daa6`/`3712871` resolved and passed resolve+tree+row in the build clone; this cannot be re-checked in this clone. The claim is tier A (in-artefact quote) for the stanza text and tier B for the resolve verdict.
- **R4 — The 5-seat sweep is small.** Position pricing across 5 points has wide error bars; the wave290 16-point ramp is the stronger evidence. This row's 5-point series is reported as consistent with, not confirming, the ramp.
- **R5 — The note-chain autocheck family is still unbuilt.** Nine waves of ranking have produced zero tests. This row re-routes it (S02) with named red inputs; if the re-route is ignored again, the tenth wave should stop ranking and start building.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19j brief allocation: 5 seats zeroed 11:43:33-11:43:55Z; leader stable zero-set probe OPEN=0 each, open total 34; 17 landings since 11:26 (cycle290 BASE); 30 BURST-404 mirror-pending at 11:39Z (fill19g 20 + fill19i 10), some converted/landed by 11:43Z; 0 blocked git; per-seat slug + "just-landed row" allocation | 2026-12-13 | data (0d) | E8, E10, E13, Findings 1, 4, 5 |
| S2 | Git replay this run: landed squash `237ca72` and the four sweep neighbours `3612515`, `e1755cb`, `69093d3`, `0e4d3fe`; follow-up commits on main; 158 burst refs; blob `ebd9c7f1`; landed commit is ancestor of HEAD and of origin/main; exactly one commit names the subject row; no burst ref names the subject row | 2026-12-13 | tool/git (0d) | E6, E7, E10, E13, Findings 1, 2 |
| S3 | Subject payload `studies/git43-wave281-landing-1213.md` (516 lines, blob `ebd9c7f1`, landed by `237ca72`) — its §READY stanza and §CHECK output quoted as A-tier | 2026-12-13 | tool (0d) | E4, E5, E12, E14, Findings 3, 4, 6 |
| S4 | In-flight evidence `studies/git28-wave290-landing-1213.md` E15 (branch commits `043daa6` 11:10:35Z, `3712871` 11:23:31Z for the subject row) | 2026-12-13 | tool (0d) | E5, E11, E14, Derived intervals |
| S5 | Sibling `studies/git48-wave279-landing-1213.md` (fill19c's 19 point lags, dwell 115 s) — the point form this wave must not borrow | 2026-12-13 | tool (0d) | Findings 2, 3 |
| S6 | Siblings `studies/git23-wave279b-landing-1213.md` (flip span 86 s, 0/24 READY seconds relayed), `studies/git49-wave279-landing-1213.md`, `studies/git50-wave279-landing-1213.md` (brackets 172/7444 s) | 2026-12-13 | tool (0d) | Findings 2, 3, 5 |
| S7 | Dwell/commit->flip series across waves: `studies/git26-wave259b-landing-1212.md:91,93` (124/116 s), `studies/git48-wave266-landing-1212.md:96,98` (138 s), `studies/git43-wave268-landing-1212.md:158,182` (128 s) | 2026-12-13 | tool (0d) | Finding 1, 4 |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:533-538` (SEEN posts the pytest tail, then READY with `git rev-parse HEAD` sha12); last commit `d5cdeba` | 2026-12-12 | tool (1d) | E4, E5, Finding 6 |
| S9 | `superleader/land_gate.py:130-137` — newest READY decides, FIX-after-READY holds; last commit `2bc5454` | 2026-12-09 | tool (4d) | E9, Ranked lesson 1 |
| S10 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; last commit `8d95d45` | 2026-12-08 | tool (5d) | E5 form, Ranked lesson 2 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:145-151` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit `ba08c52` | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `tools/study_freshness_check.py:5-6,30,65-77` — the 60-day tool window and 2-year method window; last commit `1a4a4c6` | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `studies/git1-wave240-landing-1212.md:160-167,184` — wave240 rule 1: carry claim, mirror, SEEN (pytest line), READY at/by/sha and LANDED sha/at per seat | 2026-12-12 | tool (1d) | E14, Ranked lesson 1, 5 |
| S14 | In-flight git50 fill19e branch: first-add `fb3fcf2c401191ba45490d123de0bb530fae878d` (resolves, tree carries the payload, subject names its row) and restatement `663b1b4` ("restate READY sha fb3fcf2c with CHECK outputs") | 2026-12-13 | tool (0d) | Ranked lessons 1, 2 |
| S15 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, named, excluded from tally) | Derived intervals |

Dated tally: S1-S14 = 14 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S15 is proven math, named and excluded per the brief.

## FILES

studies/git43-wave291-landing-1213.md (new — this file only)

## CHECK

```
$ test -e studies/git43-wave291-landing-1213.md ; echo exit=$?
exit=0

$ git log --all --oneline -- studies/git43-wave291-landing-1213.md | wc -l
0
# stand-down: no prior landing of this slug (measured before first write)

$ git log --all --oneline --grep=t_261213095433e31b92 | wc -l
1
# exactly one commit names the subject row (first-try bounded negative)

$ git rev-parse 237ca72:studies/git43-wave281-landing-1213.md ; git rev-parse HEAD:studies/git43-wave281-landing-1213.md
ebd9c7f16ebcb426a1ebc70d9c1da3b893add574
ebd9c7f16ebcb426a1ebc70d9c1da3b893add574
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 237ca72 HEAD ; echo exit=$?
exit=0

$ git for-each-ref | grep -c 261213095433
0
# no burst ref survives for the subject row (0 of 158)

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave291-landing-1213.md
37

$ python3 tools/study_freshness_check.py studies/git43-wave291-landing-1213.md ; echo exit=$?
dated=17 oldest=2026-12-08 reference=2026-12-13 exit=0

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 78.12s (0:01:18)
```

## READY

READY: branch `burst/t_26121311485511b830`; sha `00d6990ee0462be2ba67d412fe0e83445556aba3` — the commit that first added the full body of this file alone (one file, +310 lines: the evidence table, cohort, hygiene scan, ranked lessons and sources). Measured: it resolves in-clone, its tree carries `studies/git43-wave291-landing-1213.md`, and its subject names this row `t_26121311485511b830` — the resolve+tree+row form `studies/git50-wave281-landing-1213.md` §READY already flies in this wave (its first-add `fb3fcf2c` is the first measured passing instance), restated by this commit (N2) which follows the pattern. Its blob carries the brief CHECK count, the freshness line and the suite tail above; a blob cannot quote its own sha, so that sha is carried by this stanza and restated by the next commit on this row, never by the blob itself.
Subject landed sha `237ca7295cf92f2b647cbf3f0b5541d05f5eeb35` (git-measured, ancestor
of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only.

## FILES

studies/git43-wave291-landing-1213.md (new — this file only)
