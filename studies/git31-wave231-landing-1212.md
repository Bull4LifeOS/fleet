# git31 wave231 landing: my seat's own row t_261212204406ee442e (fill3b, studies/git31-wave222-landing-1212.md) landed 4th of the 12-commit wave231 drain — a POINT latency this time (READY->LANDED 757 s = 523 s to squash + 234 s flip lag) because the fill11 brief carried the SEEN+READY second 22:02:16Z, filed->commit 5213 s is the drain's shortest, the row is first-try in git, and the READY-named sha e8633c6 is already unresolvable in this worktree, so the brief carrying the second is the only reason this leg is a point and not wave222's bracket

Slug: `git31-wave231-landing-1212`
Study date: 2026-12-13
Seat: git31
Subject row (this seat's own just-landed row): `t_261212204406ee442e`
(SL-GOAL fill3b for cycle231 replacements, seat git31; study
`studies/git31-wave222-landing-1212.md`; hub LANDED note 2026-12-12T22:14:53Z,
brief-relayed) · Landed squash:
`6e656023c7b4398055e4fd27412f469d2121b2c9` (git-measured this session;
`git rev-parse 6e65602`; 4th of 12 in the wave231 drain; parent
`0340e389aae78a04cf816b3c996728e83cb486b2`, the git25 squash) · Landed blob:
`e283c21011bdab632b191f3eb7956a875bda1032`
(`6e65602:studies/git31-wave222-landing-1212.md` = blob at HEAD, git-measured
this session) · FILES: studies/git31-wave231-landing-1212.md (new; this file
only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T00:03:42Z: `git status --porcelain` shows
` M opencode.json`; `git diff --stat` = 1 file, 1 insertion, 1 deletion),
present before this row's first edit. It is not row work, is left untouched,
and is neither staged nor committed by this row — the same in-tree precedent
`studies/git31-wave222-landing-1212.md:14-23` recorded for this seat's last
cuts. After this row's commits the branch diff vs base `ba8c4b8` lists exactly
one path, this file (measured at freeze; see CHECK).

## Stand-down (Done-when 0), measured this run before this row's first commit

Measured 2026-12-13T00:03:42Z (`date -u`): `ls
studies/git31-wave231-landing-1212.md` exits 1 (no such file) and the brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the slug exits 2 — the file
does not exist, so no sibling row has landed this slug first and this row
writes. Sibling wave231 studies for other seats (`git13`, `git14`, `git19`)
exist in this checkout and are cited as dated sources (S4-S6), not stand-down
triggers: stand-down is per-file, and no `git31-wave231-*` file exists.

## STUDY note (5 parts, FIRST-GO, before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-13T00:03:42Z: `ls tools/`
holds `study_freshness_check.py` only — the same absence recorded at
`studies/git31-wave222-landing-1212.md:27-33`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** one dated-source landing audit of seat git31's OWN just-landed
  row `t_261212204406ee442e` (the seat's own fill3b row, hub LANDED note
  2026-12-12T22:14:53Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, the chunk it landed in,
  >=5 dated sources, and a ranked fleet lesson with the do-first rule first.
  One new file only, this slug; freeze times stated; no number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer clock
  vs brief-relayed hub clock, never pooled), the squash identity test
  (ancestor + blob + single-file diff), the tiered evidence table, scored
  ranked rules and n/p refusal of unpublished hub legs are proven for this
  seat across the wave27/28/32/35/38/39/175/191/206/216/222 cuts;
  `studies/git31-wave222-landing-1212.md` — which is the subject row's own
  payload — is the immediate predecessor and its method is reused section for
  section. What is new here and owned by this file: (1) the subject is again
  THIS SEAT'S OWN row, a self-audit whose payload is the wave222 cut itself;
  (2) the READY leg is a POINT (757 s exact), not wave222's bracket [135,
  2341] s, because the fill11 brief carried the SEEN+READY second; (3) the
  subject lands 4th of 12 in a contiguous drain and its flip lag 234 s sits
  on the falling band 242 s -> 184 s (F4); (4) filed->commit 5213 s is the
  drain's shortest filing age while filed->READY 4690 s is still 86.1% of
  filed->LANDED (F5); (5) the 22:14:18Z leader probe straddles the subject's
  flush: 199 s after the squash, 35 s before the hub flip (F6); (6) the
  READY-named sha `e8633c6` is payload-documented only — unresolvable in this
  worktree at freeze — so wave222's rule 1 (keep the branch until the flip)
  is still unadopted for this seat's own row (F7).
- **DATA:** measured 2026-12-13 in this checkout at HEAD
  `ba8c4b8a621952bef9abf81da45791ba31f86dea` on branch
  `burst/t_2612122219371eecfb`. Git clock: the subject squash `6e65602`
  (committer 2026-12-12T17:10:59-05:00 = 2026-12-12T22:10:59Z, converted by
  `date -u -d`, re-verified this session: output `2026-12-12T22:10:59Z`), its
  parent `0340e38`, the drain neighbours `629e4e1`/`3a08b5a` below it, and the
  whole `--all` object graph. Hub clock (brief-relayed, tier B): SEEN+READY
  todo 2026-12-12T22:02:16Z, LANDED note 2026-12-12T22:14:53Z, leader probes
  2026-12-12T22:14:18Z and 2026-12-12T22:16:43Z (OPEN=0 each). No board file,
  no `.superleader/` db and no hub event export exists in this clone (per the
  predecessor cuts), so claim/SEEN instants separate from READY are n/p and
  never interpolated. Durations are stdlib `datetime` subtractions on the UTC
  clock, computed this session (method source S10); the `-05:00` stamps are
  converted BEFORE any subtraction, never pooled with hub seconds.
- **PLAN:** (1) stand-down check (done above, before the first body line);
  (2) replay the squash and test identity three ways; (3) build the leg table
  from the surviving clocks only, shipping pruned legs n/p or payload-
  documented, never interpolated; (4) place the subject in the drain from the
  parent chain and the sibling cohort tables; (5) place both leader probes
  against the flush; (6) score the ranked lessons; (7) run the brief CHECK,
  the freshness tool and the full suite, record them, then commit the file
  and a follow-up naming the first commit's sha, so the READY line and the
  sha it names are never the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes
  (the pre-existing `opencode.json` harness edit untouched, per the Scope
  note); the evidence table carries the subject row id + every surviving
  timestamp + the landed sha `6e65602` with provenance per cell
  (claim/SEEN-separate instants n/p, said so); READY->LANDED ships as the
  point 757 s with its 523 s + 234 s decomposition; drain position 4 of 12
  proven from the parent chain; probe offsets measured; >=5 dated sources
  (10 carried, S1-S10); a ranked conclusion with a scored winner and a first
  executable step; the brief CHECK count (>= 5) and the freshness result and
  the full-suite last line recorded in CHECK and carried on the READY note;
  `git status` shows only this studies file added by this row.

## Question

Seat git31's own row `t_261212204406ee442e` — the fill3b study
`studies/git31-wave222-landing-1212.md` — was flipped done on the hub at
2026-12-12T22:14:53Z, one of the eleven seats zeroed by the 22:14:44Z-
22:15:21Z landing wave (leader probes 22:14:18Z and 22:16:43Z read OPEN=0 on
each, brief-relayed). What was the row's note chain, how long did
READY->LANDED actually take, was it first-try, what chunk did it land in, and
what does that chunk say about the lander?

## Freeze times (stated once, never pooled)

- Evidence reads freeze at 2026-12-13T00:04:12Z (G; `date -u` this session).
  The subject events are all 2026-12-12 (hub and git clocks below); the study
  date is 2026-12-13 because the reads froze after midnight UTC.
- Git clock = lander committer stamps (`-05:00`), converted to UTC by
  `date -u -d '<stamp>'` BEFORE any subtraction (measured this session, S2).
- Hub clock = brief-relayed note seconds (tier B). The two clocks are never
  mixed inside one subtraction without naming both endpoints; every duration
  below names its clock pair.
- Tier key: M = measured by git/filesystem this session; B = brief-relayed
  hub note (this row's brief); D = derived by stdlib arithmetic from M/B
  cells; P = payload-documented (stated inside a landed file's text, object
  not resolvable here); n/p = not published in this clone, never interpolated.

## Evidence table — subject row chain, graded per leg (2026-12-12, UTC)

| # | Chain step | Timestamp / value | Tier | Source |
|---|---|---|---|---|
| E1 | Filed | 2026-12-12T20:44:06Z (row-id decode `t_261212204406...`) | D | S4 `studies/git14-wave231-landing-1212.md:230`; S5 `studies/git13-wave231-landing-1212.md:211` |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | n/p (no board or hub export in this clone; the fill11 brief records no BURST-404 origin for this seat, unlike git3/git19) | n/p | S1 brief allocation line for git31 |
| E3 | SEEN+READY (todo) | 2026-12-12T22:02:16Z | B | S1 brief; corroborated S4 `:230`, S5 `:211`, S6 `studies/git19-wave231-landing-1212.md:220` |
| E4 | SEEN pytest line (separate instant) | n/p (brief carries SEEN+READY as one todo second; no separate SEEN line survives in this clone) | n/p | S3 subject payload READY note `:508-520` |
| E5 | READY branch/sha | branch `burst/t_261212204406ee442e`, sha `e8633c6` | P | S3 `studies/git31-wave222-landing-1212.md:508-514`; object unresolvable here (M: `git show e8633c6` = unknown revision, this session) |
| E6 | Landing squash | `6e65602` = `6e656023c7b4398055e4fd27412f469d2121b2c9`, committer 2026-12-12T22:10:59Z, parent `0340e38`, one file +552/-0 | M | S2 git replay this session; S4 `:230` |
| E7 | Landed blob | `e283c21011bdab632b191f3eb7956a875bda1032`, byte-equal at squash and at HEAD | M | git rev-parse this session (both refs printed the same blob) |
| E8 | Hub LANDED note | 2026-12-12T22:14:53Z | B | S1 brief; corroborated S4 `:230`, S5 `:211`, S6 `:220` |
| E9 | Leader probes (OPEN=0) | 2026-12-12T22:14:18Z and 2026-12-12T22:16:43Z | B | S1 brief Intent |
| E10 | First-try vs FIX | one `--all --grep=t_261212204406ee442e` hit (`6e65602`); no FIX round named for this row in the sibling replays | M (git) / B-replay (hub) | git count this session = 1; S4 `:100-103,318-326` via reader replay of the drain |

## Stage durations (stdlib datetime, this session; clock pair per leg)

| Leg | From -> To | Duration | Clock pair |
|---|---|---|---|
| filed -> SEEN+READY | 20:44:06Z -> 22:02:16Z | 4690 s (1h18m10s) | D (row-id) -> B (hub) |
| SEEN+READY -> squash | 22:02:16Z -> 22:10:59Z | 523 s | B -> M (converted) |
| squash -> hub LANDED note | 22:10:59Z -> 22:14:53Z | 234 s | M -> B |
| READY -> LANDED (total) | 22:02:16Z -> 22:14:53Z | **757 s** | B -> B |
| filed -> squash | 20:44:06Z -> 22:10:59Z | 5213 s (1h26m53s) | D -> M |
| filed -> LANDED | 20:44:06Z -> 22:14:53Z | 5447 s (1h30m47s) | D -> B |

Shares (D): READY->squash is 69.1% of READY->LANDED (523/757); filed->READY
is 86.1% of filed->LANDED (4690/5447); filed->squash is 95.7% of
filed->LANDED (5213/5447). Probe offsets (D): squash -> probe1 = 199 s;
probe1 -> hub flip = 35 s; hub flip -> probe2 = 110 s.

## Findings

F1. **Identity verified three ways.** `git log --all
--grep=t_261212204406ee442e` returns exactly one commit this session
(`6e65602`); `git show --stat` gives one file (+552/-0) with parent
`0340e38`; `git merge-base --is-ancestor 6e65602 HEAD` exits 0; the blob at
the squash and at HEAD are both `e283c210...` (E6/E7). The landed artefact is
the subject row's own payload, `studies/git31-wave222-landing-1212.md`, so
this audit reads its subject's READY note from the landed blob itself (S3).

F2. **READY->LANDED is a point (757 s), where last cut it was a bracket.**
Wave222 shipped its subject's READY->LANDED as the bracket [135, 2341] s
because no READY second survived (`studies/git31-wave222-landing-1212.md`
Row handoff note `:522-529`). This wave the fill11 brief carried the
SEEN+READY second 22:02:16Z (E3), so the leg decomposes exactly: 523 s to
the squash (69.1%) + 234 s squash-to-flip. Nothing was interpolated; the
second would still be n/p without the brief — the point is brief-carried,
not git-recoverable (see F7).

F3. **First-try in git; no FIX round named.** One squash commit carries the
row id (E10). A hub-side FIX counter is n/p in this clone; the sibling
wave231 replays report one-hit-per-row for all twelve drain commits and name
no FIX for any of the eleven briefed seats (S4). The honest claim is
therefore: first-try as far as git and the sibling replay can see, hub FIX
count n/p — not "no FIX happened" as a hub fact.

F4. **Position 4 of 12 in a contiguous READY-FIFO drain.** Own git replay:
`3a08b5a` 22:10:42Z -> `629e4e1` 22:10:46Z -> `0340e38` 22:10:53Z ->
`6e65602` 22:10:59Z, parent-chained with no interloper (S2/S4). Commit gaps
around the subject are 6 s (git25->git31) and 5 s (git31->git30, 22:11:04Z
per S4). The subject's READY second (22:02:16Z) is the 4th earliest of the
eleven stated READY seconds, matching its commit position; filing age
anti-orders the same drain (youngest-filed row commits 4th) — the queue key
is the READY note, 55/55 concordant in the sibling replay (S4 `:248-255`).
The subject's flip lag 234 s sits on the drain's falling commit->note band
242 s (pos 1) -> 234 s (pos 4) -> 184 s (pos 12); the band direction is set
by commit span (95 s) exceeding hub span (37 s), not by a first-flip tax
(S4 `:256-265`).

F5. **The long leg is pre-READY board time, and the subject's filing age is
the drain's shortest.** filed->READY 4690 s is 86.1% of filed->LANDED, yet
it is still the shortest pickup stall of the eleven stated rows — every
other seat waited longer between filing and READY (S5 `:245` stall table;
S6 `:220`). filed->commit 5213 s is likewise the drain's shortest
(S4 `:271`). With claim instants n/p (E2), this leg cannot be split into
claim latency vs idle-in-todo; what is decidable is that work after READY
(757 s to flip, 523 s to squash) is the minority of row service on
every reading.

F6. **Both leader probes straddle the subject's flush.** Probe1 at
22:14:18Z read the seat OPEN=0 199 s after the squash but 35 s before the
hub flip posted (22:14:53Z); probe2 at 22:16:43Z read OPEN=0 110 s after the
flip (E9, D offsets). A probe landing in the 234 s squash->flip window
therefore sees the seat already landed in git while the hub note is still
stale — the same mid-flush trap wave222 measured at 74 s/61 s offsets
(S3 `:542-544`), now with the brief carrying both probe seconds so the
offsets are decidable rather than arguable.

F7. **The READY sha does not survive; the brief carried the second instead.**
`e8633c6` (E5, tier P) is not resolvable in this worktree at freeze
(`git show` = unknown revision, measured this session) — the subject branch
did not survive one land cycle here, exactly the decay wave222's rule 1
warned against (`studies/git31-wave222-landing-1212.md:535-541`). The drain
replay found the same for every pre-squash seat branch (S4 `:102-103`). What
saved this cut's READY leg is not branch retention but the fill11 brief
carrying the READY second (E3). Retention and brief-carrying are substitutes
for measurability; only one of them happened.

F8. **This is a seat-series self-audit, third cut running.** Wave222 audited
this seat's wave216 row; wave231 audits this seat's wave222 row — the payload
under audit is the previous cut of this same series (S3 header `:3-11`).
Self-audit keeps the clocks honest (the seat cannot grade its own READY leg
kindly without the squash disagreeing) but it also means a seat-specific
blind spot — e.g. F7's pruned branch — repeats until a rule from outside the
seat lands. The ranked rules below are therefore written for the fleet, not
for git31.

## Ranked conclusion (first = do first)

Scored before ranking, weights stated first (this seat's precedent,
`studies/git31-wave222-landing-1212.md:382-384`): truth 0.40, measurability
0.30, cost 0.30 (5 = best). Weighted = 0.40*T + 0.30*M + 0.30*C.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---|---|---|---|
| 1 | Carry READY (at, by, sha) on the hub row and into every fill brief — this wave it turned a bracket into a point (757 s exact) | 5 | 5 | 4 | 4.70 |
| 2 | Re-probe a seat after one flip tail (~234 s) before declaring it zeroed; a probe inside squash->flip reads git-landed/hub-stale | 4 | 4 | 5 | 4.30 |
| 3 | Drain by READY order, never by filing age (55/55 concordant; youngest-filed committed 4th) | 5 | 3 | 4 | 4.10 |
| 4 | Convert lander stamps with `date -u -d` before subtracting; never pool git and hub clocks (converter re-verified S2) | 4 | 3 | 5 | 4.00 |
| 5 | Keep the row branch/object until the hub flip posts (wave222 rule 1; still unadopted — `e8633c6` unresolvable, F7) | 5 | 3 | 3 | 3.80 |

**Winner: rule 1 (4.70).** DO THIS FIRST: add one template line to the fill
brief generator — `READY <at> <by> <sha>` copied from the hub row note — so
every refill study inherits a point READY leg without depending on branch
survival. First executable step (no code in this study row): a red test that
renders a synthetic fill brief for a landed row and asserts the READY line
carries at/by/sha; green when the template emits it. Rule 5 remains the
correct long-term fix and is ranked last only on cost/measurability here:
retention needs a lander change, rule 1 needs one brief line — and rule 1 is
what actually happened this wave (F2/F7).

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief (hub, relayed in-session): SEEN+READY 22:02:16Z, LANDED 22:14:53Z, probes 22:14:18Z/22:16:43Z OPEN=0, allocation git31 fill3b | 2026-12-12 | hub note (60 d) — E3/E8/E9 |
| S2 | git replay this session: `6e65602` full sha/parent/committer `-05:00`, `date -u -d` conversion output 2026-12-12T22:10:59Z, `--all --grep` count 1, ancestor exit 0, blob equality | 2026-12-12 | tool evidence (60 d) — E6/E7/E10, legs |
| S3 | `studies/git31-wave222-landing-1212.md:508-520` (subject payload READY note: branch + sha `e8633c6`), `:522-544` (bracket + probe offsets) | 2026-12-12 | study (60 d) — E4/E5, F2/F6/F7 |
| S4 | `studies/git14-wave231-landing-1212.md:225-238` cohort table (pos 4 row), `:248-265` FIFO + band, `:271` shortest filed->commit, `:100-103` one-hit drain | 2026-12-12 | study (60 d) — E1/E3/E6/E8, F3/F4/F5 |
| S5 | `studies/git13-wave231-landing-1212.md:211` row (5213 s) and `:245` stall table (4690 s, shortest stall) | 2026-12-12 | study (60 d) — E1/E3, F5 |
| S6 | `studies/git19-wave231-landing-1212.md:220` cohort row (4690/523/234/5447) | 2026-12-12 | study (60 d) — E3/E8 corroboration, legs |
| S7 | `studies/git31-wave222-landing-1212.md:25-33` STUDY-door absence precedent; `:14-23` opencode.json scope precedent | 2026-12-12 | study (60 d) — STUDY note, Scope note |
| S8 | `tools/study_freshness_check.py:2-8` (60 d tool / 2 y method; reference-date rule) | 2026-12-13 | tool (60 d) — CHECK freshness run |
| S9 | `studies/git31-wave216-landing-1212.md` (predecessor method, cited via S3/S7 lines) | 2026-12-12 | study (60 d) — method reuse |
| S10 | Method: Python stdlib `datetime` subtraction on UTC-converted stamps (proven math, any age; outputs listed in Stage durations) | 2026-12-13 | method (2 y) — all durations |

Tally: S1-S10 = 10 dated sources (>= 5 required). Every date above is
2026-12-12 or 2026-12-13 except the any-age proven-math method (S10).

## Risks / what would refute this study

- If a hub export later publishes claim/SEEN instants (E2/E4) contradicting
  the brief-carried 22:02:16Z second, F2/F5 and the 757 s point fall; the
  squash-side legs (523 s, 234 s) move with the READY second only.
- If `e8633c6` resolves on the hub mirror (it does not resolve here, F7),
  E5 upgrades from tier P to M and rule 5's premise weakens.
- If a hub FIX note for this row surfaces, F3's git-only first-try claim must
  be re-graded; the study states the hub count as n/p rather than zero.
- Sibling tables S4-S6 are same-wave studies, not hub exports; a transcription
  error there would propagate. The subject row's own cells were re-derived
  here from S1+S2 (legs above) and agree with all three siblings.

## CHECK output (measured on this file; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave231-landing-1212.md` -> **34** (>= 5; 10 dated
  sources S1-S10).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave231-landing-1212.md` -> `dated=13 oldest=2026-12-12 reference=2026-12-13` (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (exit 0).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note);
  branch diff vs base `ba8c4b8` lists exactly this path.
- Derived-number audit (stdlib, recomputed this freeze): filed->READY
  4690 s; READY->squash 523 s; squash->note 234 s; READY->LANDED 757 s;
  filed->squash 5213 s; filed->LANDED 5447 s; shares 69.1% / 86.1% / 95.7%;
  probe offsets 199 s / 35 s / 110 s; commit gaps 6 s / 5 s; scores
  4.70 / 4.30 / 4.10 / 4.00 / 3.80. All match the tables above.

## READY note (for row t_2612122219371eecfb)

READY: branch `burst/t_2612122219371eecfb`, sha `5781031` = the first commit
carrying this file complete (the wave222 precedent: the line and the sha it
names are never the same object, so the measured CHECK numbers land in the
follow-up commit). Only `studies/git31-wave231-landing-1212.md` added by this
row. CHECK output: brief CHECK = **34** (>= 5); freshness `dated=13 oldest=2026-12-12 reference=2026-12-13`
exit 0, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (exit 0).

## Row handoff note (for row t_2612122219371eecfb)

- Chain for the subject row: filed 20:44:06Z (D) -> claim/SEEN-separate n/p ->
  SEEN+READY 22:02:16Z (B, brief-carried) -> READY sha `e8633c6` (P, branch
  `burst/t_261212204406ee442e`, object unresolvable here) -> squash `6e65602`
  22:10:59Z (M) -> hub LANDED note 22:14:53Z (B); landed blob `e283c210`,
  byte-equal at squash and HEAD. READY->LANDED 757 s = 523 + 234; first-try
  in git, hub FIX count n/p.
- Chunk: position 4 of 12, parent-chained, READY-FIFO; flip lag 234 s on the
  falling 242 s -> 184 s band; filed->commit 5213 s is the drain's shortest.
- Ranked lesson: rule 1 — carry READY (at/by/sha) into fill briefs (4.70),
  which is what made this cut a point instead of wave222's bracket; rule 5
  (retain branch until flip) still unadopted. First executable step: red
  test asserting a rendered fill brief carries the READY line.
- Probes: 22:14:18Z read the seat zeroed 199 s after squash / 35 s before
  the flip; 22:16:43Z read it 110 s after the flip.
- Only file changed: `studies/git31-wave231-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted (Scope note).

## FILES

- `studies/git31-wave231-landing-1212.md` (new; the only file this row adds).
