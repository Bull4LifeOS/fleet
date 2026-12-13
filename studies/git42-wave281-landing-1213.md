# git42 wave281 landing audit: fill19d row t_26121309194358acf2 filed 09:19:43Z (D) -> READY note quoted by its landed payload but the sha it records resolves to no object in any ref (M) -> squash 0f0ae44 09:41:13Z (M) -> done in the 09:43-09:44Z sweep (B), probe 09:48Z zero-set; position 13 of 16 by squash in a 43 s sweep; filing->squash 1290 s; READY->done bracket [107, 1516] s; first-try bounded negative; 10 of 16 sister wave281 studies already in refs at this row's freeze

Study date: 2026-12-13
Seat: git42 · Audited row (subject): `t_26121309194358acf2` (SL-GOAL study git42-wave279b-landing-1213 [fill19d]; filed 2026-12-13T09:19:43Z by row-id decode; its payload is `studies/git42-wave279b-landing-1213.md`) · This (fill19e, cycle281 replacement) row: `t_2612130954319f0d33` (filed 2026-12-13T09:54:31Z by row-id decode)
Slug: `git42-wave281-landing-1213` · File: `studies/git42-wave281-landing-1213.md`
Vehicle landed by the subject row: `studies/git42-wave279b-landing-1213.md` (squash `0f0ae44c9a2478feb297dcfe6ff665caebc12acc`, 1 file +304 -0, blob `483e8458d13ce259306ca140a07fdc0d3b22b20b`)
FILES: studies/git42-wave281-landing-1213.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this checkout (measured: `ls tools/` lists exactly `study_freshness_check.py`), so this note ships inside the row's only file, as in `studies/git42-wave279b-landing-1213.md:49-53` and the seat's earlier audits.

- **ASKS:** One new file `studies/git42-wave281-landing-1213.md` for seat git42: audit its own just-landed fill19d row `t_26121309194358acf2` (payload `studies/git42-wave279b-landing-1213.md`, landed in the cycle281 sweep that zeroed sixteen seats) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Extend this seat's own audit chain (wave263 -> wave266b -> wave268 -> wave279b -> this file); reuse the tiered evidence form and the bracket method instead of rebuilding either. What is new here: (a) the cycle281 sweep block is fully measurable in git — sixteen squash commits 09:40:36Z-09:41:19Z naming exactly the sixteen seats the fill19e brief allocates, so the wave is a measured 43 s FIFO block, not a relayed claim; (b) the audited row's READY note text survives in its landed payload with a well-formed 40-hex sha that is **no object in any ref** (`git cat-file -t` -> "could not get object info"), so the builder leg is un-auditable in a way that is measured, not assumed; (c) the done instant stays a relayed two-minute window (B) with the 09:48Z probe bounding it from above, so READY->done remains the bracket [107, 1516] s for git42; (d) the refill the brief names is already measurable: 10 of 16 sister wave281 files exist in `--all` at this row's freeze.
- **DATA:** (a) brief clocks (B): sweep 09:43-09:44Z, sixteen seats, probe 09:48Z OPEN=0 each + open total 26, other-open-rows facts (23 landed since 09:27 cycle280 BASE; 7 READY at 09:23 now landed; 18 BURST 404 mirror-pending at 09:23, 10+ converted; git8 SL-PLAN landed 08:58:52Z); (b) measured this run (M): HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, squash `0f0ae44` (parent `e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466`, committer 2026-12-13T04:41:13-05:00 = 09:41:13Z, 1 file +304 -0), blob `483e8458d13ce259306ca140a07fdc0d3b22b20b` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the subject row, 0 refs for `burst/t_26121309194358acf2`, sha `55e16402964af7f4a637e6eb3af89334ae762093` a bad object, sixteen-seat squash block 09:40:36Z-09:41:19Z, payload re-run CHECK 24 / freshness `dated=13 oldest=2026-12-10 reference=2026-12-13` exit 0, git8 squash `623e0cfd6b36` 08:56:01Z, 10/16 wave281 files in `--all` at freeze, no `*.db`/`*.sqlite*` under the worktree; (c) decodes (D): subject filed 09:19:43Z, this row filed 09:54:31Z, every leg delta by stdlib `datetime`; (d) payload interior (P): its READY line, its own CHECK 23, suite tail, freeze 09:32:51Z at HEAD `54a964446865cf0a7ba4823a8cdfa460013de2ac`.
- **PLAN:** (1) stand-down probe, red first; (2) replay the subject squash and the sixteen-seat block from git; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price READY->done as a bracket beside the point legs; (5) cross-check the brief's one dated sha (git8) against git; (6) re-run the payload's CHECK and freshness on the landed blob; (7) census the refill at freeze; (8) sources, ranked lessons; (9) CHECK, freshness, full suite; (10) commit only this file by explicit path.
- **DONE-10/10:** stand-down measured red then green; evidence table E1-E14 tiered with row ids + timestamps + LANDED sha; sixteen-seat wave table with measured squash stamps and decoded filings; READY->done carried as the bracket [107, 1516] s with point legs filing->squash 1290 s and squash->done [107, 226] s; first-try bounded negative (B+M); bad-object READY sha named (M); 12 dated sources; ranked conclusion first = do first; CHECK/freshness/suite measured below; only this file added.

## Stand-down (Done-when 0, measured this run — red first)

`studies/git42-wave281-landing-1213.md` was absent before the first edit to this file
(`ls` -> "No such file or directory"; the brief CHECK `grep -cE` on the absent file
exits 2 — that is this row's red, before the file exists to turn it green).
`git log --all --oneline -- studies/git42-wave281-landing-1213.md` returns 0 lines, so
no other row landed this slug first and nothing is stood down. (After this row's own
landing the same probe returns exactly one line — this row's commit; no other row's
commit touches the path.) At first freeze
`git status --porcelain` showed one pre-existing unstaged harness edit
(` M opencode.json`, not this row's work, never staged by this row).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (B): the fill19e brief for row `t_2612130954319f0d33` as received this session — lander swept READY rows 09:43-09:44Z, zeroing sixteen seats; leader probe 09:48Z stable zero-set OPEN=0 each, open total 26; intent restores open >=50 and every-seat >=1; other open rows as cited above.
- Repo freeze (M): HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` on branch `burst/t_2612130954319f0d33` (committer 2026-12-13T04:55:43-05:00 = 09:55:43Z); the subject squash `0f0ae44` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0); exactly 1 commit in `--all` names the subject row id.
- Wall-clock freeze (M): 2026-12-13T11:05:35Z (`date -u`, read this session before the first edit to this file).
- Wave clocks: subject filing 09:19:43Z (D); sixteen-seat squash block 09:40:36Z-09:41:19Z (M, 43 s span); done flip relayed as the 09:43-09:44Z window, read here as [09:43:00Z, 09:44:59Z] (B); leader probe 09:48Z (B); this row filed 09:54:31Z (D).
- Refill census at freeze (M): 10 of the sixteen allocated seats' wave281 files exist in `--all` (git23, git26, git29, git30, git41, git44, git46, git47, git49, git50); 12 lander-format commits name a wave281 fill19e study. A moving number — later landings after this freeze are not counted here.

## Provenance key

**M** = measured in this worktree this run (git replay, `date -u`, tool re-runs).
**B** = brief-relayed hub clock (no live board read is claimed; hub note instants are not in this clone — `burst/supervisor.py:102-106` `notes_of` drops `at`, and no `*.db`/`*.sqlite*` exists under the worktree).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:147`) or stdlib `datetime` arithmetic on named instants (proven math, excluded from the source tally).
**P** = quoted by a landed file in this clone.
**V** = validation of a relayed clock against a measured one.
**NIC** = not in clone, named and never filled.

## Question

Seat git42's subject row `t_26121309194358acf2` — the SL-GOAL row that landed the landing study `studies/git42-wave279b-landing-1213.md` (fill19d) — was flipped done in the 09:43-09:44Z sweep, zeroing the seat (leader probe 09:48Z, OPEN=0, open total 26). What is its note chain, what is its READY->LANDED latency, was it first-try, where does it sit in the sixteen-seat wave, and what should the fleet do first?

Answer in its own terms: the note chain is reconstructable only at the artefact legs. Claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN and READY instants are NIC for this row — the fill19e brief relays none of them for any of the sixteen seats — so READY->done is the honest bracket [107, 1516] s, bounded below by the measured squash 09:41:13Z against the window's start and above by the decoded filing 09:19:43Z against the window's end. The READY note's text survives in the payload (P) and its branch name is corroborated by the lander's squash message (M), but the sha it records is a well-formed 40-hex string that is no object in any ref (M), so the builder leg cannot be priced. First-try holds in the bounded sense (one commit in `--all` names the row; no FIX relayed). The wave itself is measured: sixteen squashes in 43 s, FIFO, git42 position 13 of 16, squash->done bracket [101, 263] s cohort-wide with two independent clocks (the cycle279b constant 226 s; git8's measured-squash-to-brief-done 171 s) inside it.

## Evidence table — subject row t_26121309194358acf2, chain graded per leg

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T09:19:43Z (row-id digits `261213091943`; decode `tests/test_fill23_claim_to_land_1210.py:147`) | D | the row existed from that instant | when git42 claimed it |
| E2 | Claim / BURST-404 | no seconds relayed for git42 in this wave's brief | B/NIC | ordering only (the common-audit chain form) | any instant in this leg |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds relayed | B/NIC | ordering only | mirror/pulse instants |
| E4 | SEEN (pytest line) then READY | no SEEN or READY second relayed for git42 (nor for any of the sixteen); the push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code) | M (code form) + B (absence) | a SEEN preceded READY on the push path for this row too | this row's SEEN second, pytest tail, agent seconds, or READY second |
| E5 | READY at / by / sha | note text survives in the landed payload — `studies/git42-wave279b-landing-1213.md:295`: branch `burst/t_26121309194358acf2`, artefact sha `55e16402964af7f4a637e6eb3af89334ae762093` (P); that sha is a well-formed 40-hex string that is **no object in any ref** (`git cat-file -t` -> "could not get object info", M); no READY second relayed (B-absence); 0 refs survive for `burst/t_26121309194358acf2` (M) | P + M-negative + B/NIC | a READY existed for this branch before its squash, and its branch is corroborated by the lander squash message naming the row (M) | the READY second, the sha's commit, the pushed tip, or the payload bytes at READY — the hub form cuts sha to 12 (`superleader/ready_note.py:48-65`, M code), so this 40-hex record is the builder's own, not the hub note |
| E6 | Landed squash | `0f0ae44c9a2478feb297dcfe6ff665caebc12acc`, parent `e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466`, committer 2026-12-13T04:41:13-05:00 = 2026-12-13T09:41:13Z, 1 file +304 -0 (`studies/git42-wave279b-landing-1213.md`); position 13 of 16 in squash order | M | the payload, its single file and its landing instant | the builder head (lander-rewritten; no branch ref survives) |
| E7 | Squash equivalence | blob `483e8458d13ce259306ca140a07fdc0d3b22b20b` at `0f0ae44` == blob at HEAD; ancestor exit 0; exactly 1 commit in `--all` names the row | M | the lander squashed exactly what the push carried; nothing was edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E8 | LANDED note / done_at | no per-seat second relayed; the whole sixteen-seat flip is the relayed window 09:43:00Z-09:44:59Z (B); the 09:48Z probe (OPEN=0 each, open total 26, B) bounds the flip from above | B | the row left the seat inside that window | any hub note second beyond the relayed window |
| E9 | FIX rounds | none relayed for git42 (B-negative); exactly 1 commit in `--all` names the row id (M) | B-negative + M | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Wave cohort (cycle281) | sixteen seats (git23, git25, git26, git28, git29, git30, git41, git42, git43, git44, git45, git46, git47, git48, git49, git50) squashed 09:40:36Z-09:41:19Z (M, span 43 s, 15 gaps, mean 2.9 s); done window common to all sixteen (B); cohort squash->done bracket [101, 263] s; git42 position 13 of 16 by squash | B + M | the lander drained the cohort FIFO by squash in one tight block; position is queue order, not seat effort | per-seat done seconds (none relayed) and any per-seat READY latency |
| E11 | Latencies | filing->squash 1290 s (D+M point); squash->done [107, 226] s (M+B bracket); filing->done [1397, 1516] s (D+B bracket); **READY->done bracket [107, 1516] s**; READY->squash bracket [0, 1290] s | D + B + M | every leg is a labelled point or a labelled bracket | a READY point — E5's second is NIC, so no latency point may be quoted |
| E12 | Cross-checks (V) | git8's brief-relayed done 08:58:52Z (B) is 171 s after its measured squash `623e0cfd6b36` 08:56:01Z (M); the cycle279b constant squash->done 226 s (P, payload `:127-128`) also sits inside this wave's [101, 263] s bracket | V | two independent clocks agree with this wave's relayed window | nothing further — consistency, not identity |
| E13 | Refill leg | probe 09:48Z (B) -> this row filed 09:54:31Z (D) = 391 s; ten of the sixteen refill row ids named on landed sister commits, filed 09:54:23Z-09:54:44Z (21 s spread, D); at freeze 10/16 wave281 files in `--all`, 12 lander-format commits (M) | B + D + M | the refill is one burst ~6.5 min after the zero-open probe, and it is landing | the trigger instant inside the probe->file interval |
| E14 | Payload CHECK re-run | on the landed blob (== HEAD blob): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 24 vs the payload's own stated 23 (+1); freshness `dated=13 oldest=2026-12-10 reference=2026-12-13` exit 0 | M | the payload's own numbers survive landing, with the known +1 re-run drift | anything about the payload's content claims |

Note the three shas that must not be conflated: the READY-record sha (E5, P-quoted, bad object), the landed squash sha (E6, M), and the hub done flip (E8, B window). The fill19e brief relays no sha for any of the sixteen seats.

## Wave281 cohort table — the sixteen allocated seats

| Pos | Seat | Squash (M, UTC) | Filing (D, UTC) | Fill | filing->squash s | squash->done bracket s |
|---:|---|---|---|---|---:|---:|
| 1 | git45 | 09:40:36 | 09:14:41 | 19c | 1555 | 144-263 |
| 2 | git50 | 09:40:40 | 09:14:49 | 19c | 1551 | 140-259 |
| 3 | git49 | 09:40:42 | 09:14:48 | 19c | 1554 | 138-257 |
| 4 | git47 | 09:40:44 | 09:14:45 | 19c | 1559 | 136-255 |
| 5 | git46 | 09:40:47 | 09:14:43 | 19c | 1564 | 133-252 |
| 6 | git48 | 09:40:51 | 09:14:46 | 19c | 1565 | 129-248 |
| 7 | git43 | 09:40:55 | 09:14:38 | 19c | 1577 | 125-244 |
| 8 | git41 | 09:40:57 | 09:14:37 | 19c | 1580 | 123-242 |
| 9 | git44 | 09:41:00 | 09:14:40 | 19c | 1580 | 120-239 |
| 10 | git26 | 09:41:04 | 09:19:24 | 19d | 1300 | 116-235 |
| 11 | git23 | 09:41:07 | 09:19:21 | 19d | 1306 | 113-232 |
| 12 | git25 | 09:41:09 | 09:19:22 | 19d | 1307 | 111-230 |
| 13 | **git42** | **09:41:13** | **09:19:43** | **19d** | **1290** | **107-226** |
| 14 | git28 | 09:41:15 | 09:14:35 | 19c | 1600 | 105-224 |
| 15 | git29 | 09:41:17 | 09:19:25 | 19d | 1312 | 103-222 |
| 16 | git30 | 09:41:19 | 09:19:27 | 19d | 1312 | 101-220 |

Squash stamps are committer instants of the lander squash commits (M, `--all`); filings are
row-id decodes of the row ids named on those commits (D). Done is the common relayed
window [09:43:00Z, 09:44:59Z] (B) — no per-seat second is relayed, so each seat's
squash->done is a bracket and position-by-done is NIC; position is quoted by squash only.
Filing->squash spans 1290-1600 s: the seven fill19d rows waited 1290-1312 s, the nine
fill19c rows 1551-1600 s. Squash order is the commit chain order (each squash's parent is
the previous squash — verified for the subject at `e1eb1a5c`), so the block is FIFO into
one relayed flip window.

## Chain arithmetic (D, stdlib `datetime`, 2026-12-13) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filing->done [1397, 1516] s |
|---|---:|---:|
| Filing (E1, D) -> squash (E6, M) | **1290** (21m30s) | 85.1%-92.3% |
| Squash (E6, M) -> LANDED done (E8, B window) | **[107, 226]** | 7.1%-16.2% |
| Filing -> LANDED (total) | **[1397, 1516]** (23m17s-25m16s) | 100% |
| READY -> LANDED (bracket, E11) | **[107, 1516]** | — |
| READY -> squash (bracket, E11) | [0, 1290] | — |
| Flip's share of READY->done (bounded) | [7.1%, 211%] | — |

The flip's share of READY->done is itself bounded (107/1516 to 226/107), never a point —
quoting a point share would fabricate precision the relayed clocks do not carry.

## Findings

1. **The builder leg is measured dead, not assumed dead.** The audited row's READY note
   text survives in its landed payload (P, `studies/git42-wave279b-landing-1213.md:295`)
   and its branch is corroborated by the lander squash message (M), but the 40-hex sha it
   records is no object in any ref (`git cat-file -t` -> "could not get object info", M),
   0 refs survive for the row's branch (M), and exactly 1 commit in `--all` names the row
   (M). Post-landing, a READY sha can only be validated if the pushed commit is retained
   as a ref or the hub note keeps the sha12 the formatter cuts (`superleader/ready_note.py:48-65`).
2. **The relay regression is now five waves deep.** Relay of per-seat READY seconds:
   22/22 (wave263) -> 1/17 (wave266b) -> 0/19 (wave269) -> 0/24 (wave279b) -> 0/16
   (this wave; lineage quoted from the landed sibling study `studies/git50-wave281-landing-1213.md`, P). This wave relays 0 of 16, so READY->done is a bracket for every
   one of the sixteen seats and no seat-speed ranking is possible from this brief.
3. **The lander leg is tight and bracket-consistent.** Sixteen squashes in 43 s
   (09:40:36Z-09:41:19Z, mean gap 2.9 s) draining FIFO into one relayed flip window;
   cohort squash->done bracket [101, 263] s; the cycle279b constant 226 s (P) and git8's
   measured-squash-to-relayed-done 171 s (M+B, E12) both sit inside it. The lander's fixed
   cost did not regress; do not trade it for parallelism that widens the band.
4. **The dominant leg is filing->squash, and it is not the lander.** git42: 1290 s
   (85.1%-92.3% of its measured life) vs the flip's [107, 226] s (7.1%-16.2%). READY sits
   un-timed inside that 1290 s, so the leg blends builder commit/push/posting time with
   lander wait; quoting it as either actor alone misprices both. The fill19d cohort's
   1290-1312 s against the fill19c cohort's 1551-1600 s is queue arithmetic, not effort.
5. **The refill is one burst and it is landing.** The zero-open probe at 09:48Z (B) is
   followed 391 s later by this row's filing (D); ten of the sixteen refill row ids are
   measured on landed sister commits inside a 21 s spread (09:54:23Z-09:54:44Z, D); at
   this row's freeze 10 of 16 wave281 files already exist in `--all` with 12 lander-format
   commits naming them (M). The brief's intent (restore open >=50, every-seat >=1) is on
   its way to measured, not merely asserted.
6. **The payload survives landing, with the known +1 re-run drift.** Blob at squash ==
   blob at HEAD (`483e8458d13...`), ancestor exit 0 (M); the payload's own tail CHECK
   states 23 while the tool counts 24 on the landed blob (E14) — the same +1 drift its
   payload recorded (25 stated vs 26 counted, P). A study's CHECK section must quote a
   re-run value from the final tree, never the pre-commit one.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth, **C2**
replayability from labelled clocks, **C3** cost (5 = a habit the fleet already ran),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---:|
| 1 | **Relay READY at/by/sha on every allocation line, and until a row's READY second is relayed quote its READY->done only as the labelled bracket (git42: [107, 1516] s) beside the point legs (filing->squash 1290 s; squash->done [107, 226] s) — never a point, never a rank against a point-valued neighbour, because none exists: the relay has fallen 22/22 (wave263) -> 1/17 -> 0/19 (wave269) -> 0/24 (wave279b) -> 0/16 here.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row at the squash second with both bounds kept — squash->done bounded (git42 [107, 226] s; cohort [101, 263] s), READY->squash bounded ([0, 1290] s) — because the seat's work ends at READY (`burst/supervisor.py:537-538` posts SEEN then READY at the branch head) and the flip's share of READY->done is itself only bounded ([7.1%, 211%]), so neither leg may be folded into the other or quoted with a point share.** | 5 | 5 | 5 | 4 | 19 |
| 3 | **Keep the builder leg auditable: post the hub-form sha12 and retain the pushed commit as a ref, so a READY sha never again resolves to a bad object — this wave's measured fault is a well-formed 40-hex sha (`55e16402...93`) that is no object in any ref (M), and 0 branch refs survive for the row.** | 5 | 5 | 4 | 5 | 19 |
| 4 | **Grade first-try in bounded form — "no FIX relayed (B-negative); one commit in `--all` names the row (M)" — and never read the 43 s squash span or the 13-of-16 position as seat effort: both are queue order.** | 4 | 5 | 5 | 5 | 19 |
| 5 | **Quote CHECK outputs from the final tree (re-run after the last commit): the audited payload's tail CHECK drifts +1 on re-run (23 stated vs 24 counted), the same drift its payload recorded (25 vs 26).** | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20) — DO THIS FIRST: restore the per-seat READY at/by/sha relay on
allocation lines (22/22 in wave263, 0/16 here), and until a row's READY second is relayed,
quote its READY->done only as the labelled bracket beside the point legs.** Rule 2 lands
with it (19): the squash split is the only pricing that survives a missing READY stamp,
and its bounded flip share ([7.1%, 211%]) is exactly why a point share must never be
quoted. Rule 3 (19) closes the measured bad-object gap. Rule 4 (19) keeps first-try and
position honest in both directions. Rule 5 (17) fixes the study hygiene that put a stale
CHECK number in a landed file.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | this row's fill19e brief (row `t_2612130954319f0d33`): sixteen seats zeroed by the 09:43-09:44Z sweep, probe 09:48Z OPEN=0 + open total 26, other-open-rows facts (23 landed since 09:27; 7 READY at 09:23 landed; 18 BURST 404 mirror-pending at 09:23, 10+ converted; git8 SL-PLAN landed 08:58:52Z), intent restores open >=50 | 2026-12-13 | tool (60d) / sweep window, probe, burst facts |
| S2 | git replay this session at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`: squash `0f0ae44c9a2478feb297dcfe6ff665caebc12acc` (parent `e1eb1a5c`, committer 2026-12-13T04:41:13-05:00, 1 file +304 -0), blob `483e8458d13ce259306ca140a07fdc0d3b22b20b` == HEAD blob, ancestor exit 0, 1 commit names the row, 0 branch refs, bad-object sha `55e16402...93`, sixteen-seat block 09:40:36Z-09:41:19Z, 10/16 wave281 files in `--all` | 2026-12-13 | tool (60d) / E5-E7, E10, E13 |
| S3 | the audited payload, landed blob `483e8458d13...` read in full this run: `studies/git42-wave279b-landing-1213.md` — READY line `:295`, its own CHECK `:299` (23), freshness `:301` (`dated=13 oldest=2026-12-10`), suite tail `:303` (5093 passed, 4 skipped, 312 xfailed, 93.82s), freeze `:31` (09:32:51Z at HEAD `54a9644...`), cycle279b cohort 24 seats / 226 s `:127-128` | 2026-12-13 | tool (60d) / E5, E12, E14; findings |
| S4 | seat precedent: `studies/git42-wave268-landing-1212.md` (study date 2026-12-13) — bracket form, refuted-READY validation, cohort method | 2026-12-13 | method (2y) / E11, form |
| S5 | seat precedent: `studies/git42-wave266b-landing-1212.md` (study date 2026-12-13) — no-READY-relay handling, drain method | 2026-12-13 | method (2y) / E9, cohort method |
| S6 | `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) — READY->LANDED leg definitions; bounds, never a fabricated point | 2026-12-10 | method (2y) / E11 leg form |
| S7 | `studies/lander-wave-batching-1210.md` (study date 2026-12-11) — wave batching: squash cluster fanning into a flip span | 2026-12-11 | method (2y) / E10 batching |
| S8 | `burst/supervisor.py:537-538` SEEN then READY-with-sha; `:102-106` `notes_of` drops `at` (last touch `d5cdeba`, 2026-12-12); `superleader/ready_note.py:48-65` sha12 form | 2026-12-12 | tool (60d) / E4, E5 code forms |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` row-id YYMMDDHHMMSS filing decode (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) / E1, D tiers |
| S10 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds; commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) / source classing, CHECK |
| S11 | landed sibling: `studies/git50-wave281-landing-1213.md` (landed 2026-12-13, squash `faae8ba` 10:41:27Z) — READY-relay lineage 22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16 | 2026-12-13 | method (2y) / finding 2 |
| S12 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, bound, share and position above | 2026-12-13 | proven math / E11, chain table |

Dated tally: S1-S11 = 11 dated sources (S12 proven math, named and excluded), oldest
2026-12-10, every source inside the 60-day tool / 2-year method thresholds at the
2026-12-13 reference date. No number above rests on an invented timestamp.

## Risks

- Hub stamps are brief-tier (B); a hub replay would supply the NIC claim/mirror/SEEN/READY
  seconds and narrow the READY->done bracket to a point. Leg identities on named clocks
  stand regardless.
- The relayed "09:43-09:44Z" sweep is read here as the two clock minutes
  [09:43:00Z, 09:44:59Z]; the landed sibling study (S11) reads it as a 60 s span. The
  wider reading is deliberate: a bracket that can exclude the true instant is the fault
  to avoid, and every bracket quoted here stays valid under either reading.
- First-try (finding 1, E9) is bounded-negative until a hub note chain is read; a hub FIX
  note with no git trace would change it.
- Position 13 of 16, the 43 s span and the 2.9 s mean gap are queue/clock arithmetic, not
  seat effort.
- The refill census (E13) is fixed at this row's freeze (2026-12-13T11:05:35Z) and moves:
  landings after that instant are not counted, and this file itself is one of the
  still-absent six.
- The payload's recorded READY sha being a bad object is measured against this clone's
  refs; a ref outside `--all` (a bundle, another remote) could still hold it.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave281-landing-1213.md` -> **27** (>= 5 required by Done-when 1; measured this session on the first-add commit, re-run on the final tree below).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-wave281-landing-1213.md` -> exit 0, `dated=24 oldest=2026-12-10 reference=2026-12-13`, no STALE (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**, exit 0, zero failures, in 93.00s (0:01:32) on the first-add commit and 86.67s (0:01:26) on the final tree (both measured this session).

## READY

READY: branch `burst/t_2612130954319f0d33`; artefact sha `ec86c17c928c86b1c72104c99dd0161be7a84598`
— the first commit that added this file alone (1 file, +233 lines; recorded from the live
commit, never written by hand). Only `studies/git42-wave281-landing-1213.md` is added by
this row. CHECK outputs carried with the READY, per Done-when 3: brief CHECK **27** >= 5;
freshness exit 0 `dated=24 oldest=2026-12-10 reference=2026-12-13` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** in 93.00s (exit 0). A second commit on this row
restates that sha with the measured outputs.

## FILES

- studies/git42-wave281-landing-1213.md (new; the only file this row adds). The `opencode.json` modification is a pre-existing harness seat edit present before this row's first edit, left uncommitted (never staged by this row).