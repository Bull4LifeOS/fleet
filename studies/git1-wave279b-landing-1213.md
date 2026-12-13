# git1 wave279b landing audit: filed 08:29:00Z (D) -> pre-artefact note chain NIC this wave (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN -> READY relayed by no brief) -> squash 14da9bf 09:11:51Z (M) -> done 09:15:45Z (B); position 14 of 24; squash->done 234 s point, READY->LANDED bracket 234-2805 s; first-try bounded negative; payload studies/git1-cycle276-landing.md survives landing byte-identical (blob 2c77555 both at the squash and at HEAD)

Study date: 2026-12-13
Seat: git1 · Audited row: `t_261213082900a7c465` (SL-GOAL study git1-cycle276-landing [fill1b], burst agent git1; its payload is `studies/git1-cycle276-landing.md`) · This (fill19d) row: `t_261213091906e79eea`
Slug: `git1-wave279b-landing-1213` · File: `studies/git1-wave279b-landing-1213.md`
Vehicle landed by the audited row: `studies/git1-cycle276-landing.md` (squash `14da9bfbaa231dab8c0934c9d57afe05523aba68`, 1 file +307 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — red first)

`test -e studies/git1-wave279b-landing-1213.md` -> absent before the first content
edit to this file (exit 1); the brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file exits 2 — that is this
row's red, before the file exists to turn it green.
`git log --all --oneline -- studies/git1-wave279b-landing-1213.md` = 0 lines
(measured this run, before this row's first commit; after landing it is this
row's one commit, which Done-when 2 requires), and a landed relay agrees no
row took this slug first:
`studies/git29-wave279b-landing-1213.md:13-15` ("The sibling
studies/git1-wave279b-landing-1213.md is a different seat's slug") and `:41-43`
("none exists yet for this wave"), both written after the 09:14-09:16Z sweep.
So nothing is stood down and this file is written.
`git status --porcelain` at first freeze showed one pre-existing unstaged harness
edit (`M opencode.json`, not this row's work, excluded from the commit).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19d brief (cycle279b replacements); the
  lander swept the remaining READY rows 09:14-09:16Z on 2026-12-13, zeroing
  twenty-four seats (leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z stable
  zero-set: OPEN=0 each, open total 26-27); restores open >=50 and every-seat
  >=1. Burst fully recovered: 18 READY converted at 08:48Z (incl git8 SL-PLAN),
  lander swept 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain
  (claimed). git8 LANDED 08:58:52Z (623e0cfd6b36). The allocation line for this
  seat: `git1 -> studies/git1-wave279b-landing-1213.md — t_261213082900a7c465
  done 09:15:45Z (rebrief study)`.
- Repo freeze (tier M): HEAD `815c9aed1fe2e1d7b6a4684b5f010a133c84915a` on branch
  `burst/t_261213091906e79eea`; the audited squash `14da9bf` is an ancestor of
  HEAD (`git merge-base --is-ancestor` exit 0, measured this run); exactly 1
  *landing* commit in `--all` names the audited row id (its squash `14da9bf`;
  after this row's own READY lands, `git log --all --grep=t_261213082900a7c465`
  = 2 lines — the squash plus this study's own commit — so the claim is scoped
  to landing commits and to the payload path
  `git log --all -- studies/git1-cycle276-landing.md` = 1 line, never to every
  commit in the object store).
- Wall-clock freeze (tier M): 2026-12-13T11:10:47Z (`date -u`, read this session
  before the first content edit to this file; the fleet study date stays
  2026-12-13 per the slug).

## Provenance key

**M** = measured in this worktree this run (git replay, `date -u`).
**B** = brief-relayed hub clock (no live board read is claimed; hub note instants
are not in this clone — `burst/supervisor.py:102-106` `notes_of` drops `at`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method in
`tests/test_fill23_claim_to_land_1210.py:146-147`) or stdlib datetime arithmetic on
named instants (proven math, excluded from the source tally).
**P** = quoted by a landed file in this clone (the wave279b payload or the
cycle276 payload).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
`ls tools/` returns `study_freshness_check.py` only), so this 5-part note ships
inside the row's only file, as in `studies/git42-wave279b-landing-1213.md:51-54`
and `studies/git1-cycle276-landing.md:19-24`.

- ASKS: audit git1's just-landed fill1b row `t_261213082900a7c465` (payload
  `studies/git1-cycle276-landing.md`, done 09:15:45Z on 2026-12-13): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX rounds, its place in the twenty-four-seat sweep, then >=5 dated sources
  and a ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (cycle272 rebrief -> cycle276 fill1b
  -> this file) instead of rebuilding it. What is new here: (a) the fill19d
  brief relays done stamps and probe stamps only — no per-seat claim/404/mirror/
  pulse/SEEN/READY second for any of the twenty-four seats — so the entire chain
  before the artefact legs is NIC for this row too and READY->LANDED is a
  bracket, not a point; (b) git1's own row is where the "constant 226 s" cohort
  table in `studies/git42-wave279b-landing-1213.md:156` breaks: its displayed
  stamps for git1 (09:11:51Z -> 09:15:45Z) are 234 s, matching
  `studies/git37-wave279b-landing-1213.md:199`, `studies/git38-wave279b-landing-1213.md:124`
  and `studies/git35-wave279b-landing-1213.md:274` and inside git37's measured
  band 225-239 s (median 229, mean 231.25, n = 24); (c) this seat now holds a
  three-row landing chain (subject `t_261213070134cf624e` -> rebrief row
  `t_261213074928218180` -> this audited row) with two distinct landing shas
  that must not be conflated.
- DATA: (a) brief clocks (B): git1 done 09:15:45Z; twenty-four done stamps
  09:14:46Z-09:16:12Z; probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0; open total
  26-27; (b) measured (M): squash `14da9bf` committer 2026-12-13T09:11:51Z, 1
  file +307, blob `2c77555...` == blob at HEAD, ancestor exit 0, exactly 1
  *landing* commit names the audited row; (c) code form (M): `burst/supervisor.py:537-538`
  SEEN-then-READY on the push path; (d) payload interior (P): cycle276 freeze
  2026-12-13T08:54:02Z, its SEEN line 5093 passed / 4 skipped / 312 xfailed at
  08:08:39Z, its pytest tail the same 5093/4/312, CHECK 41 dated lines,
  freshness dated=19 oldest=2026-12-08.
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a
  tier per cell; (3) this row's position in the wave279b drain and the 226-vs-234
  discrepancy; (4) chain arithmetic, disjoint legs only; (5) note-chain refusal
  and READY bracket; (6) first-try bounded negative; (7) payload CHECK re-run on
  the landed blob; (8) sources; (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: stand-down measured, evidence table E1-E12 tiered, position 14 of
  24, squash->done 234 s point, READY->done bracket 234-2805 s (no point
  quotable), first-try bounded negative, payload blob equality + ancestor exit 0
  + payload CHECK 43 re-run on the landed blob, 13 dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill1b row `t_261213082900a7c465` landed carrying
`studies/git1-cycle276-landing.md`, squashed 09:11:51Z and done 09:15:45Z in the
09:14-09:16Z sweep. What note chain can honestly be reconstructed for it, what is
its READY->LANDED latency, was it first-try, where does it sit in the wave279b
drain, and what should the fleet do first?

Answer in its own terms: every note-chain leg before the artefact (claim,
BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN pytest line, READY at/by/sha) is NIC
for this row — the fill19d brief relays done and probe stamps only, no per-seat
note seconds (`studies/git42-wave279b-landing-1213.md:104-107`), and the board
state itself is not committed in this clone (`.gitignore:7-8` ignores
`.superleader/`; `superleader/sqlite_board.py:45` default path;
`burst/supervisor.py:102-106` drops each note's `at`) — so the chain is measured
only at the artefact legs (E6-E8, M+B); READY->done is the bracket [234, 2805] s
(READY bounded by E1 filing 08:29:00Z below and E6 squash 09:11:51Z above, the
lander landing only READY rows) and no point is quotable; first-try holds in the
bounded sense — exactly one *landing* commit names the row and no FIX is
relayed for it (E12); and the drain is FIFO by squash into a fixed sweep, squash order == done
order 24/24, position 14 of 24, with a squash->done offset of 234 s that refutes
the "constant 226 s" table a sibling printed for this very row (F4).

## Evidence table — audited row t_261213082900a7c465

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T08:29:00Z (row-id digits `261213082900`) | D | the row existed from that instant | when git1 claimed it |
| E2 | Brief allocation | the fill19d brief's allocation line naming `studies/git1-wave279b-landing-1213.md` as this seat's file and the audited row `t_261213082900a7c465` done 09:15:45Z | B | the row's payload file and done second | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts and seconds** | n/p for this row (the fill19d brief relays no claim/404/mirror/pulse/SEEN/READY second at all for any of the twenty-four seats) | NIC | nothing — refused, never estimated: no board state is committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102-106`) | any instant in this leg |
| E4 | SEEN (pytest) then READY | the fill19d brief relays **no** SEEN or READY second for this row; push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); the prior row's chain in the payload shows the same order with a quoted line — SEEN 08:08:39Z 5093 passed / 4 skipped / 312 xfailed | M (code form) + P (prior row) + B (absence) | a SEEN preceded READY on the push path for this row too | this row's SEEN second, pytest tail line, agent seconds, or READY second |
| E5 | READY at / by / sha | by git1 (seat identity, B); **no READY second or sha relayed for this row in this wave**; the only sha in clone for this row is the landed squash `14da9bf` (E6), a landing sha, not a READY sha | B + M + NIC | a checked READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | any READY second or artefact bytes — hence no READY->done point for the subject |
| E6 | Landed squash (payload) | `14da9bfbaa231dab8c0934c9d57afe05523aba68`, parent `e4e55590190f`, committer 2026-12-13T09:11:51Z, 1 file +307 -0 (`studies/git1-cycle276-landing.md`); position 14 of 24 in squash order | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | Squash equivalence | blob at `14da9bf` == blob at HEAD for the cycle276 file (`2c77555720744eb569b26e48048d162e19657752` both); ancestor of HEAD exit 0; `git log --all -- studies/git1-cycle276-landing.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E8 | LANDED note / done_at | sha `14da9bf`, at 2026-12-13T09:15:45Z | B (+M for the sha) | the flip that zeroed git1, position 14 of 24; squash->done = 234 s | any hub note second beyond the relayed `done_at` |
| E9 | Wave cohort (wave279b) | 24 allocated seats all landed 09:14:46Z-09:16:12Z; squash span 09:11:00Z-09:12:26Z (86 s); per-seat squash->done band 225-239 s, median 229 s, mean 231.25 s, n = 24 (`studies/git37-wave279b-landing-1213.md:211-218`); squash order == done order 24/24 | B + P | the lander drained the cohort FIFO by squash; git1 at position 14 of 24 is neither fast nor slow | per-seat READY latency (no READY stamps relayed) |
| E10 | Payload CHECK re-run | on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **43** dated lines (the payload's tail claims 41; the drift is the CHECK/FILES/READY lines appended after its own count, the same +1..+2 pattern as `studies/git42-wave279b-landing-1213.md:129`); payload freshness `dated=19 oldest=2026-12-08 reference=2026-12-13` (P, the payload's own recorded output) re-run this session on the landed blob: `dated=21 oldest=2026-12-08 reference=2026-12-13` exit 0 (M; +2, the appended-lines drift this table documents) | M (re-run this session) + P | the payload's numbers survive landing within the stated drift | anything about the payload's content claims |
| E11 | Latencies | filing->squash 2571 s (D+M point); squash->done 234 s (M+B point); filing->done 2805 s (D+B point); **READY->done bracket [234, 2805] s** and READY->squash bracket 0-2571 s (READY bounded by E1 filing below and E6 squash above, the lander landing only READY rows); no READY point is quotable because E5 is NIC | D + B + M | every leg is either a point from labelled clocks or an honestly tiered bracket | a payload-stamped READY second — this wave's relay writes none |
| E12 | First-try / FIX | exactly 1 *landing* commit names the audited row (`14da9bf`; scoped — `git log --all --grep=t_261213082900a7c465` = 2 lines only because this study's own READY commit names the row too); this brief relays no FIX for git1; a FIX after the newest READY would force the builder to redo the work (`superleader/land_gate.py:113`, `:134`) | M + B | a bounded negative for a FIX round after READY at git tier | a hub FIX note with no git trace |

Note the three different shas/clocks that must not be conflated on this seat:
the prior row's landed squash `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(2026-12-13T08:11:14Z, row `t_261213074928218180`, READY->LANDED point 296 s,
quoted in the payload at `studies/git1-cycle276-landing.md:1,5`), this row's
landed squash `14da9bf` (09:11:51Z, E6), and the subject-row READY sha
`3d0baec925ad` relayed by the fill1b brief and refuted by git —
`git cat-file -t 3d0baec925ad` exit 128, not an object
(`studies/git1-cycle276-landing.md:264-291`). The fill19d brief relays no sha for
any of the twenty-four seats.

## Wave279b cohort position (the audited row in the sweep)

| Pos | Seat | Squash (M, UTC) | Done (B, UTC) | Squash->done s |
|---:|---|---|---|---:|
| 13 | git21 | 09:11:47 | 09:15:42 | 235 |
| **14** | **git1** | **09:11:51** | **09:15:45** | **234** |

Squash span 86 s (09:11:00Z-09:12:26Z); done span 86 s (09:14:46Z-09:16:12Z);
per-seat squash->done band 225-239 s, median 229 s, mean 231.25 s, n = 24 (P,
`studies/git37-wave279b-landing-1213.md:211-218`); squash order == done order
24/24. The 24-seat table with every seat's stamps is quoted at
`studies/git42-wave279b-landing-1213.md:139-171` and
`studies/git37-wave279b-landing-1213.md:184-218`; this file carries only the two
rows around git1's position, re-stamped from this run's git replay for the
audited row and from the brief for the done second.

## Chain arithmetic (D, stdlib `datetime`, 2026-12-13) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->done |
|---|---:|---:|
| Filed (E1, D) -> squash (E6, M) | **2571** (42m51s) | 91.7% |
| Squash (E6, M) -> LANDED done (E8, B) | **234** (3m54s) | 8.3% |
| Filed -> LANDED (total) | **2805** (46m45s) | 100% |
| READY -> LANDED (bracket, E11) | 234 to 2805 | — |
| Relayed READY point | none quotable (E5 NIC) | — |

Identity closes: 2571 + 234 = 2805.

## Findings

1. **The lander is not the bottleneck for this row, again.** Squash->done is
   234 s (8.3% of the row's life); filed->squash is 2571 s (91.7%). The row sat
   READY (or carried) across the 08:48Z conversion wave, the 08:58-08:59Z lander
   sweep and into the 09:14-09:16Z sweep before landing — queue wait, not
   builder slowness.
2. **This wave's brief is thinner than the fill1b brief.** fill1b relayed, for
   the subject row, claim bounds, a SEEN line (5093 passed / 4 skipped / 312
   xfailed at 08:08:39Z) and a READY second + sha (08:08:40Z,
   `3d0baec925ad`) — and that sha was refuted by git (cat-file exit 128). fill19d
   relays done stamps + probe stamps only, so READY validation cannot run at all
   this wave; the refutable-stamp fault that fill1b proved live is invisible
   here by omission. (E3-E5, payload freeze table)
3. **Two landings, two shas, one seat — do not conflate.** This audited row
   `t_261213082900a7c465` landed `14da9bf` at 09:11:51Z (payload
   `studies/git1-cycle276-landing.md`); the prior row `t_261213074928218180`
   landed `a987ceb` at 08:11:14Z (payload `studies/git1-rebrief-cycle272.md`,
   which itself audits subject `t_261213070134cf624e` done 07:13:36Z). The
   fill19d brief's "(rebrief study)" label on my row is a naming slip: my
   payload is the cycle276 audit, not the rebrief study; an audit line must name
   the row id and the payload path, never a cycle label.
4. **The "constant 226 s" cohort table is refuted at git1's own row.**
   `studies/git42-wave279b-landing-1213.md:156` prints 226 for git1, but its own
   displayed stamps (09:11:51Z -> 09:15:45Z) are 234 s; git37 measures the band
   225-239 s (median 229, mean 231.25, n = 24) and git35 says so explicitly
   (`studies/git35-wave279b-landing-1213.md:232-237`: "not the single 226 s
   figure a sibling study rounded to"). An aggregate table must recompute its
   per-seat seconds from its own displayed stamps before landing.
5. **First-try holds in the bounded sense.** Exactly 1 *landing* commit in
   `--all` names the audited row (`git log --all --grep=t_261213082900a7c465`
   = 2 lines only because this study's own READY commit names it too) and no
   FIX is relayed for git1; per
   `superleader/land_gate.py:113` the newest READY decides and `:134` a FIX
   after it forces a redo, so a hub FIX note with no git trace is the only
   residual risk (bounded-negative, M+B).
6. **The payload survives landing byte-identical.** Blob at the squash == blob
   at HEAD == the on-disk blob (`2c77555...`), ancestor exit 0, exactly 1 commit
   touches the path; the payload's own re-checkable numbers (CHECK 43 dated
   lines on the landed blob vs its claimed 41; freshness dated=19 oldest
   2026-12-08 exit 0) are within the stated drift.

## Ranked conclusion (first = do first)

1. **Relay the full per-seat note chain in every fill brief — claim/BURST-404,
   BRIEF-MIRROR, AGENT-PULSE, SEEN (pytest tail), READY (at + branch + sha) —
   and gate each relayed READY on two git-measured checks: `git cat-file -t`
   must resolve the sha (it refused `3d0baec925ad`) and the READY second must
   sit between the row's filing (D) and its squash (M).** This single change
   restores point latencies for all twenty-four seats instead of twenty-four
   brackets, and retires the refutable-stamp class at relay time. (Finding 2,
   E4-E5)
2. **Make `burst/supervisor.py` `notes_of` carry the event `at`** (currently
   dropped, `:102-106`; the board itself is gitignored, `.gitignore:7-8`,
   `superleader/sqlite_board.py:45`) so the note chain is re-readable from a
   durable store after the fact — the root cause of every NIC leg this wave.
   (Finding 2)
3. **Recompute aggregate cohort seconds from displayed stamps and fail the row
   on a mismatch.** The 226-vs-234 slip passed into a landed file
   (`studies/git42-wave279b-landing-1213.md:156`) and was caught only by the
   measured band in git37 and git35's explicit correction. (Finding 4)
4. **Keep the lander's FIFO squash->done discipline** (squash order == done
   order 24/24; band 225-239 s): it is the one leg that is tight and
   predictable; do not trade it for parallelism that widens the band. (E9)
5. **Quote READY->LANDED as a bracket when no READY second is relayed** — this
   row: [234, 2805] s — never as a point. (E11)

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill19d brief (this row `t_261213091906e79eea`; allocation line `git1 -> studies/git1-wave279b-landing-1213.md — t_261213082900a7c465 done 09:15:45Z (rebrief study)`; sweep 09:14-09:16Z; probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0; open total 26-27; other open rows) | 2026-12-13 | tool / hub stamps, cohort done column |
| S2 | git replay this run: squash `14da9bf` parent `e4e55590190f` committer 2026-12-13T09:11:51Z, 1 file +307, blob `2c77555...` == HEAD blob; ancestor exit 0; exactly 1 *landing* commit names the audited row (2 grep lines only after this row's own READY) | 2026-12-13 | tool/git / landed sha, squash column |
| S3 | studies/git1-cycle276-landing.md (the audited payload; freeze 2026-12-13T08:54:02Z; SEEN line 08:08:39Z 5093/4/312; pytest tail 5093 passed, 4 skipped, 312 xfailed in 100.01s; CHECK 41; freshness dated=19 oldest=2026-12-08; prior landing `a987ceb` 08:11:14Z, READY->LANDED 296 s point; READY sha `3d0baec925ad` refuted exit 128) | 2026-12-13 | tool / chain rows E3-E5, prior legs |
| S4 | studies/git1-rebrief-cycle272.md (prior payload: subject `t_261213070134cf624e` done 2026-12-13T07:13:36Z; probes 07:14:20Z/07:15:17Z/07:16:27Z OPEN=0; rebrief row `t_261213074928218180` filed 07:49:28Z) | 2026-12-13 | tool / chain distinction, probe history |
| S5 | studies/git37-wave279b-landing-1213.md:184-218 (24-row cohort table; git1 09:11:51 / 09:15:45 / 234 s; lag band min 225 max 239 mean 231.25 median 229, n = 24; commit order == done order 24/24) | 2026-12-13 | tool / cohort table, band measurement |
| S6 | studies/git38-wave279b-landing-1213.md:124,:136-139 (git1 234 s; flush-only finding: relayed READY instants are NIC, the flush is the only seat-independent number) | 2026-12-13 | tool / corroborating seconds, framing |
| S7 | studies/git35-wave279b-landing-1213.md:232-237,:274 (per-seat band 225-239 s median 229 mean 231.2; explicit correction of the 226 figure; git1 234 s) | 2026-12-13 | tool / discrepancy correction |
| S8 | studies/git42-wave279b-landing-1213.md:38-39,:104-107,:133-137,:156,:168-171 (provenance key B; fill19d relays done+probe stamps only, no per-seat note seconds; no sha relayed; the constant-226 table cell for git1) | 2026-12-13 | tool / NIC proof, refuted table |
| S9 | studies/git29-wave279b-landing-1213.md:13-15,:41-43 (landed relay: no row landed git1's slug first) | 2026-12-13 | tool / stand-down corroboration |
| S10 | burst/supervisor.py:102-106 (`notes_of` drops `at`), :537-538 (SEEN posted before READY); last touch 2026-12-12 `d5cdeba` | 2026-12-12 | tool / chain order, note-seconds loss |
| S11 | superleader/land_gate.py:113,:134 (the newest READY decides; a FIX after the newest READY means the builder must redo the work); last touch 2026-12-09 `2bc5454` | 2026-12-09 | tool / first-try rule |
| S12 | tools/study_freshness_check.py:30 (`TOOL_LIMIT_DAYS = 60`); last touch 2026-12-10 `1a4a4c6` | 2026-12-10 | tool / source-dating rule |
| S13 | tests/test_fill23_claim_to_land_1210.py:146-147 (row-id YYMMDDHHMMSS filing decode); last touch 2026-12-11 `ba08c52` | 2026-12-11 | method / filing decode |

Dated tally: S1-S13 = 13 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-09). Stdlib datetime leg arithmetic is proven math, named and
excluded from the tally per the brief. The freshness tool's own count on this
file (25 date occurrences, oldest 2026-12-08) is larger: it counts every date
occurrence in the Sources section, including the 2026-12-08 quoted inside S3
and this freeze block; the source *dates* above are the tally per the brief.

## Risks

- Hub stamps are brief-tier (B); a hub replay could shift the done second and
  would supply the NIC claim/mirror/SEEN/READY stamps. Leg identities on named
  clocks would stand; the READY bracket would narrow to a point.
- "First-try" (Finding 5) is bounded-negative (M+B) until a hub note chain is
  read; a hub FIX note with no git trace would change it.
- Position 14 of 24 and the 234 s leg are queue/clock arithmetic, not seat
  effort; the squash->done band is the lander's fixed cost, not builder speed.
- The audited row's READY branch sha is NIC and this wave's brief carries no
  sha for any of the twenty-four seats: builder-side history past READY is
  bounded, not reconstructed.
- The 2571 s filing->squash gap spans two earlier sweeps; whether the row was
  READY throughout or carried between fills cannot be resolved without a hub
  replay.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave279b-landing-1213.md

## FILES

- studies/git1-wave279b-landing-1213.md (new; the only file this row adds)

## READY

READY: branch `burst/t_261213091906e79eea`; artefact sha =
`e8b7e58ff9475e2578b969db287a0def121648ce` (the first commit carrying this file
complete; recorded from the live commit, never written by hand — the later
fills of this READY note and the measured re-check corrections amended it,
leaving this sha in the reflog, per this fleet's READY-note pattern).
Only `studies/git1-wave279b-landing-1213.md` added by this row (every commit
this row makes touches only this file). CHECK outputs (measured this session,
2026-12-13): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave279b-landing-1213.md`
= 35 >= 5 required (exit 0; the count moves with appended CHECK lines —
31 at the first freeze, 33 at the checker's re-run); freshness
`python3 tools/study_freshness_check.py studies/git1-wave279b-landing-1213.md`
exit 0 (`dated=25 oldest=2026-12-08 reference=2026-12-13`); full suite
`python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed (exit 0; last
line carried on the RESULT line).