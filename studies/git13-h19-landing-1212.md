# git13 h19 landing (01:27 wave): note chain and first-try evidence

Slug: `git13-h19-landing-1212` · Study date: 2026-12-12 · Seat: git13 ·
Row: t_2612120133104b2e1c (SL-GOAL fill17, cycle119 replacements) ·
Predecessor landed row: t_2612120048385ea68d (`own-help-blocked-update-1210`, fill19)

FILES: studies/git13-h19-landing-1212.md (new; this row's only file)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For git13's own-help-blocked-update row
  t_2612120048385ea68d, landed 2026-12-12T01:27:17Z per the fill17 brief:
  what is its note chain from the r14 HELP block to the landing, and what
  must an update-study cite — ranked, first = do first — to be landable
  first try (no FIX round before LANDED)? Done when: an evidence table
  (row ids + timestamps, freeze times stated, tiers labelled, nothing
  invented), >= 5 dated sources in the fleet age classes, and a ranked
  conclusion are in this one file; `git status` shows only this file
  added; the READY note names branch/sha + CHECK output. Stand-down
  first (Done-when 0): if this same file landed first from another row,
  write nothing.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings
  already give the pieces: the predecessor update itself, with its
  evidence table, check lines and FILES-risk finding
  (`studies/own-help-blocked-update-1210.md:99-118,151-161,316-328`), the
  coded landing gate (`superleader/land_gate.py:110-159`), the note-kind
  parser (`superleader/ready_note.py:96-104`), the git36 DECIDED-landing
  precedent (`studies/help-release-outcomes-1210.md:22-33`), and the
  freeze/tier discipline of the r27 landing study
  (`studies/own-r27-landing-1210.md:11-20`). Gap no predecessor holds:
  the r14 -> census -> commit -> LANDED -> probe chain at the
  2026-12-12T01:26:49Z-01:27:42Z wave, and the first-try citation list
  distilled from it. No prior file is edited.
- **DATA:** Measured live 2026-12-12T01:55:50Z in this worktree: this
  slug absent, 164 files in `studies/`, so no stand-down; predecessor
  commit `8bb5549187695d34e16449f0e4067ad527b669ab` measured by
  `git show` 2026-12-12 (1 file, 328 insertions, author/committer
  2026-12-11T20:24:41-05:00 = 2026-12-12T01:24:41Z); its check claim
  re-measured on that commit version 2026-12-12: grep count 31 as
  claimed (`studies/own-help-blocked-update-1210.md:321`). Repo grep
  for `01:27:17` = 0 hits — the LANDED time, the 25-flip wave window
  and the probe are brief-supplied and labelled so. Derived intervals
  computed 2026-12-12 (`python3`): r14 latest 2026-12-11T11:28:21Z ->
  census 2026-12-12T00:47:00Z = 13h18m39s; census -> LANDED
  2026-12-12T01:27:17Z = 40m17s; predecessor commit -> LANDED = 2m36s;
  wave start 2026-12-12T01:26:49Z -> LANDED = 28s; LANDED -> probe
  2026-12-12T01:32:52Z = 5m35s. The pre-existing harness `opencode.json`
  edit in this worktree was restored 2026-12-12 and is never staged.
  The FIRST-GO checker named in the kit preamble does not exist in
  this tree (`tools/test_study_door.py` absent, measured 2026-12-12);
  this in-file note is the house substitute, as in the predecessor
  (`studies/own-help-blocked-update-1210.md:7-62`).
- **PLAN:** (1) stand-down check + predecessor read (done above);
  (2) state what is NOT in this repo (row READY/SEEN note timestamps,
  the LANDED note) instead of inventing it; (3) lay the chain in tiers
  (git-measured / in-tree artifact / brief-supplied) with computed
  intervals; (4) score first-try citation options on stated criteria,
  name the winner, give a falsifiable check; (5) checker sub-agent runs
  the brief CHECK, the freshness tool and the full suite; hold each
  DONE-WHEN line against the file and fix gaps; commit this file only.
- **DONE-10/10:** file exists non-empty, slug free before the edit;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git13-h19-landing-1212.md` >= 5 with the count recorded in
  Check lines; freshness exit 0, no STALE; evidence table with row ids
  + timestamps and stated freezes, brief-supplied items labelled;
  >= 5 dated sources inside age classes; ranked recipe with arithmetic,
  named winner (first = do first) and a measurable falsifier;
  `git status` / commit diff show this one file only; full suite green
  with its pass count on the RESULT line.

## Question

Seat git13's fill19 update row t_2612120048385ea68d updated the seat's
HELP-blocked r14 row (latest note 11:28:21Z pre-gap). The fill17 brief
reports that update row LANDED at 2026-12-12T01:27:17Z, inside the
burst_lander wave that flipped 25 git rows between
2026-12-12T01:26:49Z and 2026-12-12T01:27:42Z, and that at the
2026-12-12T01:32:52Z leader probe git13 held zero open goals. **The
question: what was this row's note chain into that landing, and what
exact citations make an update-study landable first try?**

Terms that decide the answer, as the tree defines them:

- **Chain**: ordered dated events on the row (HELP re-fire, census,
  measured study, commit, READY/SEEN, LANDED). Only events whose
  timestamps are recorded may be chained; the rest are stated gaps.
- **Landable**: `land_gate.decide` returns land for the newest READY —
  a SEEN before it, no FIX after it, and the READY sha prefix-matching
  the branch head (`superleader/land_gate.py:110-159`). HELP, DECIDED
  and FILES prose are never read by the gate
  (`superleader/ready_note.py:96-104` parses READY/LANDED/SEEN/FIX).
- **First try**: LANDED with no intervening FIX note on the row. The
  predecessor's own predicted risk was a FILES FIX round
  (`studies/own-help-blocked-update-1210.md:151-161,296-299`); the
  brief reports LANDED with no FIX named.

One-sentence answer: **the chain that is verifiable in this tree runs
r14 (2026-12-11T11:28:21Z) -> census freeze 2026-12-12T00:47:00Z ->
predecessor commit 2026-12-12T01:24:41Z -> brief LANDED
2026-12-12T01:27:17Z, and an update-study lands first try when its
row READY names the tested head sha after a SEEN with no FIX after,
its check lines are re-measured on the final file at its own freeze
(never carried forward), its slug is still free and its diff is the
one allocated file — in that order.**

## Evidence table (freezes stated; tiers labelled)

Freezes: hub readings are frozen at the brief's leader probe
2026-12-12T01:32:52Z (OPEN=0 per seat, 26 READY rows still awaiting
lander verdicts, 7 HELP-blocked rows still blocked — all
brief-supplied at that freeze); in-tree readings are frozen at the
live measurement 2026-12-12T01:55:50Z in this worktree. Tiers:
**G** = git-measured this run, **P** = predecessor file in tree,
**B** = brief-supplied hub fact (no board export is committed in
this tree, `studies/own-help-blocked-update-1210.md:99-107`).

| # | Row / artifact | At-time (UTC) | Evidence | Tier |
|---|---|---|---|---|
| E1 | t_2612120048385ea68d, seat git13, fill19 update | predecessor study date 2026-12-12 | Allocation to `studies/own-help-blocked-update-1210.md` only; HELP-blocked r14 row, latest 11:28:21Z pre-gap (`studies/own-help-blocked-update-1210.md:3,111`) | P |
| E2 | git13 fill24 blocked row (the r14 ask itself) | latest 2026-12-11T11:28:21Z (date derived by census ordering) | r13 re-post 2026-12-11T06:26:49Z -> r14 latest = 5h01m32s (computed in predecessor); at census the row was still blocked, 13h18m39s after r14 latest (computed) | P + computed 2026-12-12 |
| E3 | Census freeze for the predecessor | 2026-12-12T00:47:00Z | 8 HELP-held rows, 7 FILES-ground at rounds 11-15; git4 READY flip 2026-12-11T12:44:28Z; git13 among 19 seats at zero open (`studies/own-help-blocked-update-1210.md:101-112`) | P (brief therein) |
| E4 | Predecessor study measured live | 2026-12-12T00:55:17Z | Slug absent, 122 `studies/*.md`, HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`; `files_of` seat-prefixed shape -> `['git13']` (`studies/own-help-blocked-update-1210.md:33-45,115`) | P |
| E5 | Predecessor commit `8bb5549187695d34e16449f0e4067ad527b669ab` | 2026-12-12T01:24:41Z (= 2026-12-11T20:24:41-05:00 author + committer) | `git show --stat` measured 2026-12-12: 1 file changed, 328 insertions, `studies/own-help-blocked-update-1210.md` only; commit subject names seat git13 + row t_2612120048385ea68d | G |
| E6 | Predecessor check claims, re-measured on E5 | measured 2026-12-12 | grep-date count on the E5 version = 31, matching the file's own Check line (`studies/own-help-blocked-update-1210.md:321`); freshness re-run 2026-12-12 -> `dated=20 oldest=2026-12-10 reference=2026-12-12`, exit 0 | G |
| E7 | LANDED flip of t_2612120048385ea68d | 2026-12-12T01:27:17Z | "own-help-blocked-update t_2612120048385ea68d landed 01:27:17Z" (fill17 brief allocation, git13 line); commit -> LANDED = 2m36s (computed); wave start -> LANDED = 28s (computed). Repo grep `01:27:17` = 0 hits measured 2026-12-12: the LANDED note lives on the hub row, not in this tree | B + computed 2026-12-12 |
| E8 | 25-flip wave window + git13 position | 2026-12-12T01:26:49Z-01:27:42Z (53 s) | Brief: burst_lander flipped 25 git rows in that window; among the 17 fill17 allocations the landed times run git35 01:27:06Z ... git13 01:27:17Z (6th of 17) ... git21 01:27:42Z, gaps 2-3 s (computed from the brief list). The other 8 flips are not allocated here, so position evidence covers the allocated sublist only | B + computed 2026-12-12 |
| E9 | Leader probe after the wave | 2026-12-12T01:32:52Z | OPEN=0 for each of the 17 zeroed seats incl. git13 (5m35s after E7, computed); 26 READY rows still await lander verdicts; 7 HELP-blocked rows still blocked at this freeze (brief). The git13 HELP-blocked row named there is a different row from t_2612120048385ea68d | B |
| E10 | This slug / tree state at writing | 2026-12-12T01:55:50Z | `studies/git13-h19-landing-1212.md` absent; 164 `studies/*.md`; harness `opencode.json` edit restored, `git status` clean before this file | G |
| E11 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + no FIX after (`:134-137` in predecessor reading) + sha prefix (`:139-143`) + SEEN-before, else hold. `ready_note` (`superleader/ready_note.py:96-104`): READY/LANDED/SEEN/FIX only | P/G code |

Reading of E7/E8: the commit-to-LANDED gap is 2m36s and the wave
averaged 53/25 = 2.12 s per flip (computed). Whatever the lander
read, it did not re-derive the predecessor's prose at landing time;
the gate-satisfying row notes (READY naming the head sha, SEEN
before, no FIX after) are the load-bearing input, and the prose
check lines are what let a builder post that READY honestly. The
READY/SEEN note timestamps themselves are not in this repo (E7
tier B) — the chain has a stated 2m36s hub-side segment, not an
invented one.

## Findings

1. **The verifiable chain is four dated events in three tiers, and
   the landing event is the only brief-tier one.** r14 latest
   2026-12-11T11:28:21Z (P, E2) -> census 2026-12-12T00:47:00Z (P,
   E3) -> predecessor commit 2026-12-12T01:24:41Z (G, E5) -> LANDED
   2026-12-12T01:27:17Z (B, E7). Census -> LANDED = 40m17s (computed)
   is the update row's whole hub-visible life at this freeze. Any
   claim about READY/SEEN note times inside the 2m36s segment would
   be invented (E7 grep = 0) and is excluded, not bridged.
2. **The predecessor landed first try against its own documented
   risk.** Its Finding 3 predicted the FILES-parser FIX shape on
   this very brief shape (`studies/own-help-blocked-update-1210.md:151-161`),
   and its seat's fill24 study had drawn three identical FILES FIX
   rounds before (`studies/own-help-blocked-update-1210.md:154-156`).
   The brief reports LANDED with no FIX named (E7). The difference
   the predecessor itself controlled was diff hygiene + recorded
   evidence: one-file commit (E5, G) and check lines whose counts
   re-measure true on the committed version (E6, G). The plain-FILES
   half remained the lead's; no builder prose can cite a FILES parse
   the brief shape does not produce.
3. **First-try landing is a gate property, not a prose-length
   property.** E11: the gate reads READY/SEEN/FIX/sha only. E8: at
   2.12 s per flip the wave cannot have re-verified 328-line studies
   per row; it flipped rows whose notes already satisfied the gate.
   Long prose helps the builder post an honest READY (E6) and helps
   the next audit attribute the landing, but a study with perfect
   prose and a stale-sha READY, a FIX after READY, or no SEEN holds
   exactly as long as a short one. This is the git36 precedent at
   wave scale: DECIDED + re-pass landed with zero seat re-pushes
   (`studies/help-release-outcomes-1210.md:22-33`).
4. **Update-studies fail by carrying numbers forward, not by being
   short.** Every predecessor count (31 dates, dated=20, 122 files,
   HEAD `bdd9f42`) is true only of its own freeze (E4/E6). Copied
   into a later update they become false at the new freeze — this
   tree already reads 164 `studies/*.md` at 2026-12-12T01:55:50Z
   (E10). The update's job is therefore re-measurement at its own
   freeze, plus recomputed intervals, with predecessor numbers
   quoted as predecessor-frozen evidence, never as current.
5. **Landing the update does not release the blocked row.** At the
   probe freeze git13 is OPEN=0 (E9) while a different git13 row
   stays HELP-blocked (E9, brief). Seat-free and row-released are
   different gauges (predecessor Finding 5,
   `studies/own-help-blocked-update-1210.md:172-177`): the landing
   chain above ends at t_2612120048385ea68d's LANDED, and says
   nothing about the r14 row's release, which needs its own quoted
   ground + gate-class route.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes: tool within 60 days; method within 2 years.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: fill17 cycle119 brief — 25 flips 2026-12-12T01:26:49Z-01:27:42Z, t_2612120048385ea68d landed 2026-12-12T01:27:17Z, probe 2026-12-12T01:32:52Z OPEN=0, 26 READY awaiting verdicts, 7 HELP-blocked still blocked, 17-seat allocation with landed times | 2026-12-12 | row `t_2612120133104b2e1c` brief (Intent + Other open rows + allocation) | tool (60d) | E7, E8, E9; Finding 1 tier-B segment |
| 2 | tool, 2026-12-12: predecessor update study — evidence table E1-E8, r14/census clocks, FILES-risk Finding 3, check lines, READY section | 2026-12-12 | `studies/own-help-blocked-update-1210.md:3,7-62,99-118,151-161,316-328` | tool (60d) | E1-E4, E11 reading; Findings 2, 5 |
| 3 | tool, 2026-12-12: predecessor commit measured by git show — 1 file, 328 insertions, author/committer 2026-12-11T20:24:41-05:00 | 2026-12-12 | `8bb5549187695d34e16449f0e4067ad527b669ab` (`git show --stat`, this run) | tool (60d) | E5; commit -> LANDED = 2m36s |
| 4 | tool, 2026-12-12: predecessor check claims re-measured — grep-date count 31 on E5 version, freshness `dated=20 oldest=2026-12-10 reference=2026-12-12` exit 0 | 2026-12-12 | `git show 8bb5549...:studies/own-help-blocked-update-1210.md` + `tools/study_freshness_check.py` (this run) | tool (60d) | E6; Finding 4 |
| 5 | tool, 2026-12-12: coded landing gate + note parser as read in this checkout — land only with SEEN-before, no FIX after, sha prefix; kinds READY/LANDED/SEEN/FIX only | 2026-12-12 | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:96-104` | tool (60d) | E11; Finding 3 |
| 6 | tool, 2026-12-12: 00:17 wave outcome audit — git36 HELP -> DECIDED -> LANDED 2026-12-11T00:17:08Z, zero seat re-pushes in wave | 2026-12-12 | `studies/help-release-outcomes-1210.md:22-33` (rows dated 2026-12-11) | tool (60d) | Finding 3 precedent |
| 7 | tool, 2026-12-11: git13 fill24 classify-first task + three measured FILES-FIX rounds on a one-file diff, parser root cause | 2026-12-11 | `tests/test_help_blocked_release_1210.py:81-119,193-205` (via predecessor `studies/own-help-blocked-update-1210.md:154-156`) | tool (60d) | Finding 2 (risk baseline) |
| 8 | tool, 2026-12-12: freeze/tier discipline of the r27 landing study — LANDED/census freezes + provenance tiers stated before evidence | 2026-12-12 | `studies/own-r27-landing-1210.md:11-20` | tool (60d) | Evidence-table form (E1-E11 tiers) |
| 9 | tool, 2026-12-12: live workspace measurement — this slug absent, 164 `studies/*.md`, `01:27:17` grep 0 hits, harness edit restored clean | 2026-12-12 | this worktree, measured 2026-12-12T01:55:50Z | tool (60d) | E7 tier-B proof, E10 stand-down |

## Proven math (flagged, any age — year-only, not dated sources)

- **Flow conservation** (proven math, flagged): a row leaves the
  open stock only by a LANDED event on that row id; seat OPEN gauges
  and other rows' landings cannot substitute (E9 vs Finding 5).
- **Attribution by sufficient last event** (proven math, flagged,
  20th-c): where a coded gate names sufficient conditions, credit
  the last event satisfying them before the outcome; this credits
  the READY+SEEN notes (hub-side, E7 segment) — not the commit alone
  (E5) and not prose length.

## Ranked recipe (what an update-study must cite, do in this order)

Criteria (stated before scoring, 1-5 per criterion, 5 best): **C1**
lands under the coded gate (SEEN-before + sha-prefix READY + no FIX
after) (0.30) · **C2** check lines re-measured true at its own freeze
(0.25) · **C3** slug-free + one-file diff at commit time (0.20) ·
**C4** tiers honest (brief vs git vs derived labelled) (0.15) · **C5**
intervals computed, gaps stated not bridged (0.10).

| Option | C1 0.30 | C2 0.25 | C3 0.20 | C4 0.15 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Full chain: gate notes on row + re-measured checks + tiered evidence + one-file diff (winner) | 5 | 5 | 5 | 5 | 5 | **5.00** |
| B. Strong prose, carried-forward check numbers | 3 | 2 | 4 | 3 | 2 | 2.85 |
| C. Copy predecessor numbers/timestamps forward by rename | 2 | 1 | 3 | 2 | 1 | 1.85 |
| D. Re-push same sha, no new SEEN/READY | 1 | 3 | 2 | 4 | 3 | 2.35 |
| E. Rely on batch wave (lander pace) instead of citations | 2 | 2 | 2 | 3 | 1 | 2.05 |

Arithmetic: A = 5x.30+5x.25+5x.20+5x.15+5x.10 = 1.50+1.25+1.00+0.75+0.50
= 5.00. B = 0.90+0.50+0.80+0.45+0.20 = 2.85. C = 0.60+0.25+0.60+0.30+0.10
= 1.85. D = 0.30+0.75+0.40+0.60+0.30 = 2.35. E = 0.60+0.50+0.40+0.45+0.10
= 2.05. Ranking: A > B > D > E > C.

**Winner: Option A — satisfy the gate on the row, re-measure every
number at the update's own freeze, label every tier.** First = do
first: the READY/SEEN/sha sequence, because E11 shows prose cannot
substitute for it and E8 shows the lander will not wait. B fails C2/C5
(carried counts are false at the new freeze, Finding 4). C fails C1/C2
(a renamed predecessor still names the old head). D fails C1 (a bare
re-push changes no gate input). E fails C1/C3 (the wave flipped rows
whose notes already satisfied the gate; E9 shows 26 READY rows still
awaiting verdicts at the probe freeze, so the batch is not a pass).

### Winner checklist (per update-study, in order)

1. **Gate sequence on the row.** Quote (from hub notes, tier B) or
   post: newest READY naming the tested head sha (prefix ok), a SEEN
   before it, no FIX after it (`superleader/land_gate.py:110-159`).
   Missing SEEN -> obtain SEEN first; FIX present -> repair + fresh
   READY answering it (kit K05) before re-entering.
2. **Own freeze + tiers.** State hub freeze and in-tree measurement
   time separately (e.g. probe 2026-12-12T01:32:52Z vs measured
   2026-12-12T01:55:50Z, E9/E10); label every row G/P/B; quote
   predecessor numbers only as predecessor-frozen (E4/E6 form).
3. **Re-measured check lines.** On the final file: brief grep count,
   freshness exit/output, full-suite pass count — recorded verbatim,
   never the predecessor's 31 / dated=20 / 5060 (E6, Finding 4).
4. **Slug + diff hygiene.** Target slug absent at commit time
   (stand-down, Done-when 0), `git status` shows only the allocated
   file, harness edits restored unstaged (E10; predecessor E5 form:
   1 file in the commit).
5. **Computed intervals, stated gaps.** Intervals from timestamps by
   `python3` (census -> LANDED = 40m17s form, E7); any segment whose
   notes are hub-only (the 2m36s commit -> LANDED segment) is named
   as a gap, in tiers, never narrated over.
6. **FILES shape named.** If the brief's FILES/allocation shape is
   the seat-prefixed form, cite the measured parse and the
   plain-path diff (`git diff --name-only` subset) so the lander
   verdict can be a content verdict, per predecessor Finding 3 —
   builder half only; the plain slice / DECIDED half is the lead's.

### Measurable check (falsifier for this ranking)

Option A predicts: an update-study satisfying checklist items 1-4 at
its READY lands with no intervening FIX, and the first FIX (if any)
names a checklist item that was in fact missing or false at READY.
Any FIX on such a row naming a satisfied item, or any landing of a
row missing items 1-2 without a DECIDED note, refutes the ranking —
rescore C1/C3 before the next update wave; do not re-word the
prediction to fit. Retrodiction on this chain: items 3-4 re-measure
true on E5/E6 (G) and the brief reports LANDED at E7 with no FIX
named (B) — consistent, with the item-1 segment hub-only.

## Risks and open questions

- **READY/SEEN timestamps are hub-only (E7).** The 2m36s segment
  (commit 2026-12-12T01:24:41Z -> LANDED 2026-12-12T01:27:17Z) is
  bounded, not observed; a hub export could confirm or refute the
  item-1 reading. Nothing here depends on times inside it.
- **Allocated-sublist timing (E8).** Position 6th-of-17 and gaps
  2-3 s are computed from the brief's 17 allocations, not the full
  25 flips; the wave-mean 2.12 s/flip is the only whole-wave number
  used, and it is arithmetic on brief totals (53 s / 25).
- **State at freeze, stated again:** at the 2026-12-12T01:32:52Z
  probe, 26 READY rows awaited lander verdicts and 7 HELP-blocked
  rows (incl. a git13 row, different from t_2612120048385ea68d)
  stayed blocked (E9, tier B). Later hub states are out of scope.
- **No code or provider rule changes** (C10/C12 unaffected): this
  study orders existing notes, gates and passes only.

## First executable step

Next update-study builder, this cycle: run checklist item 1 on its
row (READ/SEEN/FIX sequence + head sha) before writing prose, then
item 3's three re-measurements on the final file. Follow-up builder
row only if the lead wants it coded: a synthetic-bundle check
(gate-sequence bundle -> land; missing-SEEN bundle -> hold; FIX-after
bundle -> hold), stdlib only.

## FILES

- studies/git13-h19-landing-1212.md (new; this row's only file)

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim
in the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-h19-landing-1212.md` -> `54` (exit 0; >= 5 required; checker sub-agent, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-h19-landing-1212.md` -> `studies/git13-h19-landing-1212.md: dated=28 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 101.73s` (exit 0; checker sub-agent, 2026-12-12; this row adds no code).

## READY

READY burst/t_2612120133104b2e1c - sha and CHECK output in the row
note for this commit; branch pushed by the supervisor.
