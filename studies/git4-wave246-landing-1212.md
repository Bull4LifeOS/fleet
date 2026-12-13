# git4 wave246 landing 1212: audited row t_261213002255fddcfb done 01:27:30Z — fill3g replacement study for seat git4 zeroed by the 01:27Z sweep landing

Study date: 2026-12-13

Slug: `git4-wave246-landing-1212` · Seat: git4 · Allocation row: `t_26121301364354737e` (SL-GOAL fill3g, cycle246 replacement; filed 2026-12-13T01:36:43Z by row-id decode) · Subject row: `t_261213002255fddcfb` (SL-GOAL fill7d study, payload `studies/git4-wave240-landing-1212.md`; filed 2026-12-13T00:22:55Z by row-id decode; hub done 2026-12-13T01:27:30Z per this row's brief allocation) · Landed sha: `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git4-wave246-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git4-wave246-landing-1212.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git4-wave246-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. The wave240 study this row
audits (`studies/git4-wave240-landing-1212.md`, landed squash `cfb1f5a9`) and the
sibling wave246 study for git21 (`studies/git21-wave246-landing-1212.md`) are
different slugs and are sources here, not stand-downs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence
recorded in-tree at `studies/git21-wave246-landing-1212.md:17` and
`studies/git4-wave240-landing-1212.md:44-46`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git4-wave246-landing-1212.md` auditing seat
  git4's just-landed row `t_261213002255fddcfb` (done 01:27:30Z, zeroing the
  seat; leader probes 01:31:58Z + 01:34:26Z OPEN=0): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC),
  freeze-times block and scored ranked lessons come from this seat's own
  predecessor `studies/git4-wave240-landing-1212.md` (2026-12-13 in this tree)
  and the sibling `studies/git21-wave246-landing-1212.md` (2026-12-13). The gaps
  only this file fills: (1) unlike the git21 sibling — whose allocation quoted
  no READY and whose payload carried no pre-edit wall freeze, leaving
  READY->LANDED in [130, 9694] s — the git4 subject payload states its wall
  freeze 2026-12-13T01:18:41Z read before its first edit
  (`studies/git4-wave240-landing-1212.md:30-32`) and names its READY sha
  `f3edd0755aab3d15261460333a3ba483cd62d3a1` (`:243-250`), so READY->LANDED
  tightens to a labelled [130, 529] s bound; (2) git4 landed middle of the
  three-row 01:25Z sweep (parent git1, child git21), so its sweep offset is
  priced instead of inherited from either neighbour; (3) the wave240
  payload's BURST-404 class belongs to ITS subject row
  `t_261212214629cef61b`, not to this row — the two must not be pooled.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z).
  Git: landing squash `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14` (author ==
  committer == landing bot, 2026-12-13T01:25:20Z; parent
  `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993` git1-wave240; child
  `d70e0c0498a683c8489a12fad7666fec810a76bb` git21 SL-E; 1 file
  `studies/git4-wave240-landing-1212.md` +257/-0; blob
  `775600de7ec0bc071d7823483c9c69cefe3be2a4` equals HEAD's and `main`'s blob
  for that path; ancestor of HEAD and of `main`; exactly one commit in `--all`
  names the subject row id; no surviving `burst/t_261213002255fddcfb` ref in
  this clone; builder READY sha `f3edd075...` is not resolvable here).
  Payload-clocks (tier P, from `studies/git4-wave240-landing-1212.md`):
  wall freeze 2026-12-13T01:18:41Z before first edit (`:30-32`); CHECK block
  grep `32`, freshness `dated=19` (`:232-239`); suite line `5093 passed,
  4 skipped, 312 xfailed in 131.41s` (`:247`); READY stanza sha at `:243-250`.
  Brief relays (tier B): hub done 01:27:30Z; leader zero-open probes
  01:31:58Z + 01:34:26Z, OPEN=0 each; scoped landed >=1053 (cycle246); git1
  neighbour SEEN+READY 01:22:53Z sha `37e6340d9a5d` quoted for git1 only.
  No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN-note or READY-note
  seconds are quoted for this row in the allocation, so those legs are NIC
  (ordering only; seconds from P-carriers where the payload carries them).

- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, parent/child chain, diff, blob equality vs HEAD and `main`,
  single-commit negative for FIX); (3) decode both row ids and compute every
  leg with stdlib `datetime`, bounding READY->LANDED from the payload's own
  wall freeze instead of borrowing the git1 neighbour's READY; (4) price the
  sweep position (git1/git4/git21 in one pass, span difference) and the
  zero->refill leg; (5) score the ranked fleet lessons; (6) run the brief
  CHECK, the freshness tool and the full suite (checker sub-agent); (7)
  commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED latency bounded [130, 529] s and labelled; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git4's subject row `t_261213002255fddcfb` — the fill7d study row whose
payload is `studies/git4-wave240-landing-1212.md` — was flipped done on the
hub at 2026-12-13T01:27:30Z, zeroing the seat (leader probes 01:31:58Z and
01:34:26Z, OPEN=0 each). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does the cycle say about
the lander?

Answer: The landed content is stable on `main` (commit
`cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14`, ancestor of HEAD and of `main`,
blob-equal to both). READY->LANDED is **not a point value for this row** —
the allocation quotes no READY at/by/sha for git4 — but it is a tight
labelled bound **[130, 529] s**: the floor is the git-anchored
commit->hub leg (130 s), the ceiling is the payload's own pre-edit wall
freeze 2026-12-13T01:18:41Z -> hub done (529 s), because the READY naming
builder sha `f3edd075...` cannot precede the first edit that freeze
preceded. First-try holds as a bounded negative for FIX (exactly one commit
names the row; no FIX in the brief chain). The row landed middle in a single
lander pass: three commits in 6 s (git1 01:25:16Z, git4 01:25:20Z, git21
01:25:22Z), hub flips 2 s apart, span difference -2 s.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T00:22:55Z (D, row-id decode `t_261213002255fddcfb`)
- Subject payload wall freeze: 2026-12-13T01:18:41Z, read before its first edit (P, `studies/git4-wave240-landing-1212.md:30-32`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN note -> READY note: no seconds or byline quoted for this row in the allocation (B ordering only, NIC seconds)
- Landed squash commit `cfb1f5a9`: 2026-12-13T01:25:20Z (M)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:27:30Z (B)
- Leader zero-open probes: 2026-12-13T01:31:58Z and 2026-12-13T01:34:26Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T01:36:43Z (D, row-id decode `t_26121301364354737e`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z); wall freeze 2026-12-13T03:04:41Z by `date -u` at stand-down

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted inside the landed payload in this
clone; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T00:22:55Z | D | The row existed by this instant | When git4 actually claimed it |
| E2 | Claim / BURST-404 | no seconds and no opening class quoted for this row in this allocation (`[fill7d]` only) | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row — the BURST-404 class in the payload (`studies/git4-wave240-landing-1212.md:79-82`) names ITS subject `t_261212214629cef61b`, not this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted; board not in clone | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | payload CHECK block: grep `32`, freshness exit 0 `dated=19` (`studies/git4-wave240-landing-1212.md:232-239`); suite line `5093 passed, 4 skipped, 312 xfailed in 131.41s` (`:247`); supervisor writes SEEN then READY on green (`burst/supervisor.py:537-538`) | P (M-text) + M (code form) | A green pytest instant existed before the squash, and SEEN precedes READY in the writer's order | The hub SEEN note's second or its exact tail text (agent/model fields are NIC) |
| E5 | READY at/by/sha | sha `f3edd0755aab3d15261460333a3ba483cd62d3a1` named in payload READY stanza (`studies/git4-wave240-landing-1212.md:243-250`, "the commit that first added this file alone"); not resolvable in this clone; no `burst/t_261213002255fddcfb` ref survives in `--all` | P (sha) + NIC (at/by) | READY->LANDED cannot be quoted as a point for this row; the sha postdates the payload's first edit, which postdates wall freeze 01:18:41Z (E4 clock) — hence the labelled [130, 529] s bound (derived table) | READY instant or byline; blob equivalence of the builder sha (landed squash vs builder bytes is NIC) |
| E6 | Landed squash commit `cfb1f5a9` | 2026-12-13T01:25:20Z; parent `f9caf16d` (git1); 1 file +257/-0 (`studies/git4-wave240-landing-1212.md`); author == committer == landing bot | M | The content `main` carries; ancestor of HEAD and of `main` | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T01:27:30Z; commit->flip 130 s (derived M+B) | B | Flip instant; READY->LANDED in [130, 529] s under the ordering assumptions READY <= squash commit (land gate decides on the newest READY, `superleader/land_gate.py:110-137`) and READY > payload wall freeze (P carrier, E5) | READY->LANDED as a point value |
| E8 | Blob equivalence | blob `775600de7ec0bc071d7823483c9c69cefe3be2a4` at `cfb1f5a9` == HEAD == `main` for `studies/git4-wave240-landing-1212.md`; `merge-base --is-ancestor` exit 0 both | M | What main carries is what this row landed; nothing about the file changed after landing in this clone | Equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213002255fddcfb` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY at row level (gate holds on post-READY FIX, `superleader/land_gate.py:134-137`) | A hub FIX note with no git trace |
| E10 | Sweep neighbours in the same pass | git1 `f9caf16d` 01:25:16Z -> git4 `cfb1f5a9` 01:25:20Z (middle) -> git21 `d70e0c04` 01:25:22Z (this row's child); hub dones 01:27:28Z / 01:27:30Z / 01:27:32Z; lags 132 / 130 / 130 s | M + B | One lander pass landed three rows: squash span 6 s, flip span 4 s, span difference -2 s; this row last-but-one on commits (+4 s vs first), middle on flips (+2 s vs first) | Any of the three rows' individual READY->LANDED point values (only git1's READY 01:22:53Z is quoted, in its own allocation) |
| E11 | Zero-open probes + refill | probes 01:31:58Z + 01:34:26Z OPEN=0; this row filed 01:36:43Z | B + D | Seat zeroed; probes at +268 s / +416 s after the flip; refill filed +553 s after the flip, 137 s after probe 2 | Leader intent or other seats' rows (out of scope) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload wall freeze | 00:22:55Z -> 01:18:41Z (2026-12-13) | **3346** |
| payload wall freeze -> landed commit | 01:18:41Z -> 01:25:20Z | **399** |
| filed -> landed commit | 00:22:55Z -> 01:25:20Z | **3745** |
| landed commit -> hub LANDED | 01:25:20Z -> 01:27:30Z | **130** |
| filed -> LANDED (total) | 00:22:55Z -> 01:27:30Z | **3875** |
| READY->LANDED (bounded, E5/E7) | READY in (01:18:41Z, 01:25:20Z] -> hub LANDED 01:27:30Z | **[130, 529]** |
| sweep lags git1 / git4 / git21 | squash->done per row (E10) | **132 / 130 / 130** |
| sweep: squash span / flip span / span difference | 01:25:16Z–01:25:22Z / 01:27:28Z–01:27:32Z / 4 - 6 | **6 / 4 / -2** |
| LANDED -> probe 1 / probe 2 | 01:27:30Z -> 01:31:58Z / 01:34:26Z | **268 / 416** |
| probe 2 -> this row filed | 01:34:26Z -> 01:36:43Z | **137** |
| LANDED -> this row filed | 01:27:30Z -> 01:36:43Z | **553** |

commit->hub is 130 / 3875 = 3.35% of filed->LANDED; 96.65% (3745 s) elapsed
before the squash existed. The wall-freeze anchor narrows the READY->LANDED
bound from the filed-based width 3745 s (3875 - 130) to 399 s (529 - 130),
an 89.3% narrower bracket — without inventing a READY second. Borrowing the
git1 neighbour's READY (01:22:53Z) would give 277 s for this row: inside the
bound, and still invented.

## Findings

1. **PASS-EQUIV holds for the landed squash: `cfb1f5a9` blob == HEAD blob
   == `main` blob for `studies/git4-wave240-landing-1212.md`**
   (`775600de7ec0bc071d7823483c9c69cefe3be2a4` all three sides) and `cfb1f5a9`
   is an ancestor of HEAD and of `main`. The squash is 1 file, +257/-0, and
   is the direct child of git1's `f9caf16d` and parent of git21's `d70e0c04`
   (E6, E8, E10).

2. **The payload is its own SEEN/READY carrier.** The landed file carries
   its CHECK block (grep `32`, freshness `dated=19`), its suite line
   (`5093 passed, 4 skipped, 312 xfailed in 131.41s`), its wall freeze read
   before its first edit, and its READY stanza naming builder sha
   `f3edd075...` (`studies/git4-wave240-landing-1212.md:30-32,232-250`).
   That is tier-P text, not a hub read — `notes_of` drops `at`
   (`burst/supervisor.py:102-106`), so hub-note seconds for this row are NIC
   in the clone by construction (E3–E5).

3. **READY->LANDED latency is bounded, not pointed — and the bound is
   tighter than the sibling's.** Git21's wave246 sibling payload carried no
   wall freeze usable as a READY lower anchor, so its bound stayed
   [130, 9694] s (`studies/git21-wave246-landing-1212.md:57,70`, 2026-12-13).
   Here the payload's pre-edit wall freeze (01:18:41Z) plus the READY sha
   naming the first-add commit (must postdate the first edit) give
   READY->LANDED in [130, 529] s (E5, E7). Quoting the 130 s commit->hub leg
   as READY->LANDED would still understate it by construction.

4. **The lander landed this row middle of a 3-row batch pass.** Squashes
   `f9caf16d` (git1) -> `cfb1f5a9` (git4) -> `d70e0c04` (git21) span 6 s;
   hub flips follow 2 s apart; lags are 132 / 130 / 130 s with span
   difference -2 s (flip span 4 - squash span 6). In this pass the span
   effect is 2 s, not the -69 s falling band of wave240
   (`studies/git4-wave240-landing-1212.md:126-130`, 2026-12-13) — quote this
   pass's own span difference, never import the previous wave's (E10).

5. **First-try is a bounded negative at row level.** Exactly one commit in
   `--all` names `t_261213002255fddcfb`, the payload's single READY stanza
   names `f3edd075...`, and the brief chain names no FIX note (consistent
   with `superleader/land_gate.py:134-137` holding on a post-READY FIX).
   The builder sha is unresolvable in this clone, so builder-byte equality
   stays NIC (E5, E9).

6. **Zero->refill is fast and measurable.** LANDED 01:27:30Z -> probe
   OPEN=0 at +268 s and +416 s -> this fill3g row filed at +553 s (137 s
   after probe 2) (E11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or a tight bracket), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented
data (brackets where clocks miss).

| Rank | Lesson | C1 | C2 | C3 | C4 | Total /20 |
|---|---|---:|---:|---:|---:|---:|
| 1 | **Do this first — anchor READY->LANDED on the payload's own pre-edit wall freeze when the allocation quotes no READY second.** This row: wall freeze 01:18:41Z -> hub done 01:27:30Z caps the bound at 529 s, and with the 130 s commit->hub floor the bracket is [130, 529] s (width 399 s, 89.3% narrower than the filed-based 3745 s width). Costs nothing beyond the freeze line the payload already carries; decidable today from E5/E7. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Embed freeze + CHECK + READY stanza in every study payload, as wave240 did (`:30-32,232-250`).** That embedded text is the only reason the next cycle's audit can bound this row at all from inside the clone, where `notes_of` drops `at` (`burst/supervisor.py:102-106`). A payload without them forces the [130, 9694] s filed-based bound its sibling got. | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote each pass's own span difference before any lag comparison: this pass is -2 s (4 - 6), so the 132/130/130 s lags are pass position, not seat speed — and not wave240's -69 s either.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Relay the READY at/by/sha on every fill allocation line, as the git1 line beside this one does (01:22:53Z, `37e6340d9a5d`).** One quoted second per seat turns every future [floor, ceiling] bracket into a point value; borrowing a neighbour's READY (277 s here) is inside the bound and still invented. | 5 | 4 | 4 | 5 | **18** |
| 5 | **Track probe2->refill-filing as the zero-open queue metric.** Probes at +268 s/+416 s and refill filed 137 s after probe 2 measure seat-recovery speed independently of lander pass speed; a growing probe->filing leg is a queue alarm even when landings look instant (E11). | 3 | 5 | 5 | 4 | **17** |

**Winner: lesson 1 first — anchor READY->LANDED on the payload's own
pre-edit wall freeze when no READY second is relayed.** It is the only move
this cycle that turned a 3745 s-wide bracket into a 399 s-wide one using
records already in the clone, and it costs one labelled sentence per audit.

**REJECTED:** quoting 130 s (commit->hub) as READY->LANDED; borrowing git1's
01:22:53Z READY (277 s); importing wave240's -69 s span difference into this
pass; treating the payload's BURST-404 class (its subject
`t_261212214629cef61b`) as this row's opening leg.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill3g brief allocation: git4 subject `t_261213002255fddcfb` done 01:27:30Z [fill7d]; probes 01:31:58Z + 01:34:26Z OPEN=0; scoped landed >=1053 (cycle246); git1 neighbour SEEN+READY 01:22:53Z sha `37e6340d9a5d` quoted for git1 only | 2026-12-13 | data (0d) | E7, E10, E11 |
| S2 | Landing squash `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14` (`git show -s --format=fuller`, diff, blob id, `merge-base --is-ancestor`, single-commit grep this clone); neighbours `f9caf16d` (git1) and child `d70e0c04` (git21) same pass | 2026-12-13 | tool/git (0d) | E6, E8, E9, E10 |
| S3 | Subject payload `studies/git4-wave240-landing-1212.md`: wall freeze 2026-12-13T01:18:41Z before first edit (`:30-32`), CHECK block (`:232-239`), READY stanza sha `f3edd075...` (`:243-250`); squash `cfb1f5a9` 2026-12-13 | 2026-12-13 | tool (0d) via P carrier | E4, E5; findings 2, 3 |
| S4 | Sibling same-pass audit `studies/git21-wave246-landing-1212.md` (squash `391268f`, 2026-12-13): no wall-freeze anchor, READY->LANDED bound [130, 9694] s (`:57,70`) | 2026-12-13 | tool (0d) | Finding 3 contrast; E10 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers on green pytest); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E3, E4; lesson 2 |
| S6 | `superleader/land_gate.py:110-137` — newest READY decides; SEEN before it; FIX after READY holds (last commit 2026-12-09) | 2026-12-09 | tool (4d) | E5, E7, E9 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11 |
| S8 | `studies/ready-to-landed-latency-1210.md` (last commit 2026-12-10) — point value only when the relay names READY, bound otherwise | 2026-12-10 | method (3d) | E5/E7 bound discipline |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day tool / 2-year method age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition, bound and sweep-span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per
the brief.

## FILES

studies/git4-wave246-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave246-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave246-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213002255fddcfb --oneline` (1 line); `git rev-parse cfb1f5a9:studies/git4-wave240-landing-1212.md` == `git rev-parse HEAD:studies/git4-wave240-landing-1212.md` == `git rev-parse main:studies/git4-wave240-landing-1212.md`; `git merge-base --is-ancestor cfb1f5a9 HEAD` and `--is-ancestor cfb1f5a9 main` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:04:41Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave246-landing-1212.md
40
# >= 5 dated sources verified (count on final file state, re-run after this block)

$ python3 tools/study_freshness_check.py studies/git4-wave246-landing-1212.md
studies/git4-wave246-landing-1212.md: dated=23 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213002255fddcfb --oneline
cfb1f5a SL-GOAL study git4-wave240-landing-1212 [fill7d] (burst agent git4, row t_261213002255fddcfb)
# exactly one commit names the subject row -> no FIX round at row level (E9)

$ git rev-parse cfb1f5a9:studies/git4-wave240-landing-1212.md ; git rev-parse HEAD:studies/git4-wave240-landing-1212.md ; git rev-parse main:studies/git4-wave240-landing-1212.md
775600de7ec0bc071d7823483c9c69cefe3be2a4
775600de7ec0bc071d7823483c9c69cefe3be2a4
775600de7ec0bc071d7823483c9c69cefe3be2a4
# PASS-EQUIV: landed blob == HEAD blob == main blob (E8); merge-base --is-ancestor HEAD and main both exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 3 warnings in 184.95s (0:03:04)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121301364354737e` @ `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (HEAD at this row's freeze; this worktree's only staged file is `studies/git4-wave246-landing-1212.md`). Subject landed sha `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14` (git-measured, ancestor of HEAD and of `main`, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git4-wave246-landing-1212.md (new — this file only)
