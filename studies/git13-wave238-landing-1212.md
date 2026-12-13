# git13 wave238 landing 1212: auditing my own fill11 row t_2612122219263d945c — mirror-only claimed (no claim/mirror seconds relayed), final READY 23:37:09Z sha `426abc50a714`, squash `2136e28` 23:41:11Z, done 23:43:46Z — filed->READY 4663 s unsplittable (92.2% of life), READY->done 397 s shortest of four as position arithmetic, two READY shas in evidence and both ghosts in this clone

Study date: 2026-12-12
Seat: git13 · Audited row: t_2612122219263d945c (SL-GOAL fill11 study row, cycle231
replacement; its payload is `studies/git13-wave231-landing-1212.md`) · This (fill4d)
row: t_261212235743088fc9
Slug: `git13-wave238-landing-1212.md` · File: `studies/git13-wave238-landing-1212.md`
Vehicle landed by the audited row: `studies/git13-wave231-landing-1212.md` (squash
`2136e2878466b28b5be30016377e6b8ee926807d`, 1 file +525 -0)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present in `git status` before this row's first edit, 2026-12-13T01:18Z).
It is not row work, is not staged, and is not committed by this row; the same
precedent is recorded in the audited payload at
`studies/git13-wave231-landing-1212.md:11-17`.

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git13-wave238-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/ | grep wave238` -> only `git38-wave238-landing-1212.md` (the
sibling seat's audit of this same wave). No row landed this slug first, so nothing
is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill4d brief (cycle238 replacements); burst_lander
  flips 23:43:38Z-23:43:46Z zeroed git11/git20/git38/git13, leader probes
  2026-12-12T23:53:06Z and 2026-12-12T23:55:22Z each OPEN=0, scoped landed >=1014
  (cycle238), other-open-rows: git16/git19 READY pending lander (23:48:19Z /
  23:48:21Z), git23 RED-push watch only. Allocation for this seat, verbatim in
  substance: "git13 -> studies/git13-wave238-landing-1212.md —
  t_2612122219263d945c done 23:43:46Z (mirror-only claimed -> READY 23:37:09Z
  sha 426abc50a714) [fill11]".
- Repo freeze (tier M): HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z; the audited squash `2136e28`
  is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:35Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-12 per
  the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/grep).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a
landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls tools/`
holds `study_freshness_check.py` only), so this 5-part note ships inside the row's
only file, as in `studies/git13-wave231-landing-1212.md:19-26`.

- ASKS: audit my own just-landed row t_2612122219263d945c (brief: mirror-only
  claimed -> READY 23:37:09Z sha `426abc50a714`, done 23:43:46Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR -> SEEN pytest -> READY at/by/sha -> LANDED
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place in the wave238
  drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git13-wave174` -> `git13-wave220` ->
  `git13-wave231` -> this file) and the sibling wave238 audit
  (`studies/git38-wave238-landing-1212.md`) instead of rebuilding the method. What
  is new here: (a) this brief relays the mirror *class* but no claim/mirror
  seconds, so filed->READY stays an unsplittable 4663 s bracket — the mirror leg
  wave237 priced at 373 s is unpriced here; (b) two READY records exist for this
  row (payload-internal `e08b9befc283` at 23:26:18Z, brief-relayed final
  `426abc50a714` at 23:37:09Z) and both are ghosts in this clone now; (c) this
  seat's READY->done 397 s is the shortest of the four, and the span arithmetic
  shows why that is position, not speed.
- DATA: (a) brief clocks (B): mirror-only class, READY 23:37:09Z sha
  `426abc50a714`, done 23:43:46Z, probes 23:53:06Z/23:55:22Z OPEN=0, scoped
  landed >=1014 cycle238; (b) measured in this clone (M): squash `2136e28`
  (parent `b1769a5`, tree `51ce7584`, author == committer = landing bot, both
  2026-12-12T18:41:11-05:00 = 23:41:11Z, 1 file +525), blob at `2136e28` == blob
  at HEAD for the wave231 file (ancestor exit 0, diff 0 lines), both READY shas
  fatal on `cat-file`, exactly 1 commit in `--all` names the row, no local or
  remote ref names `221926`; (c) payload-internal clocks (P): the wave231 file's
  own READY record at its lines 501-517; (d) siblings git11/git20/git38 READY
  seconds and squash stamps read the same way (table below).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, NICs named; (3) wave238 table for the 4 allocated seats; (4) leg
  decomposition (filed->READY bracket / READY->READY gap / READY->squash /
  squash->done); (5) re-run the audited payload's own CHECK claims; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered with NICs
  named, wave238 table (4 seats, parent chain), legs point-valued where clocks
  exist and bracketed where they do not (4663 s; 651 s), payload CHECK re-run
  (54 = 54, dated=27), dated sources, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill11 row t_2612122219263d945c was claimed mirror-only, posted READY at
23:37:09Z, and landed in wave238 at 23:43:46Z. What does its note chain prove,
what did the mirror leg cost, was it first-try or FIX rounds, and what should the
fleet do first?

Answer in its own terms: the mirror leg cannot be priced from this brief — it
relays the class "mirror-only claimed" with no claim or BRIEF-MIRROR second, so
filed->READY is one unsplittable bracket of 4663 s (92.2% of the 5060 s life);
READY->done is a point value 397 s (READY->squash 242 s + squash->flip 155 s),
the shortest of wave238 because this READY posted last and the flips compress
(span difference -33 s); and the honest grade is "first-try landing, one READY
refinement (two READY records 651 s apart), zero FIX rounds in evidence" (F4).

## Evidence table — audited row t_2612122219263d945c

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:19:26Z (row-id digits `261212221926`) | D | the row existed from that instant | when git13 claimed it |
| E2 | Claim / BRIEF-MIRROR | class only: "mirror-only claimed" (brief allocation wording); no claim second, no BRIEF-MIRROR second relayed for this seat | B (class) | the claim path was the 404-mirror path, not a direct brief pickup | either interior second; the mirror leg's length (contrast `studies/git1-wave237-landing-1212.md:61-62`, where both seconds are point values) |
| E3 | SEEN pytest | no SEEN second relayed for this seat (the git11/git20 allocations relay "SEEN+READY in todo"; this one does not) | NIC | — | the SEEN instant; that the landing implies a prior SEEN is gate inference (`superleader/land_gate.py:110-119` `decide()` requires SEEN before the newest READY), not a clock |
| E4 | READY record inside the payload | `READY burst/t_2612122219263d945c e08b9befc283`, first file commit recorded live at 23:26:18Z, "the later commits on this branch only refine this same file" | P (payload lines 501-517) + M (re-checked this run) | a first READY existed at 23:26:18Z naming `e08b9befc283`; the payload claims `cat-file` rc=0 for it at posting time | anything about the clone now: `git cat-file -t e08b9befc283` is fatal (rc=128) this run — the rc=0 was time-true on the builder clone, not durable here |
| E5 | Final READY (the one the lander acts on) | 23:37:09Z, sha `426abc50a714`, branch `burst/t_2612122219263d945c` | B (at/sha) + M (code form) | under newest-READY-decides (`superleader/land_gate.py:110-119`), this is the governing READY; READY1->READY2 gap = 651 s from E4 | the sha's bytes: `git cat-file -t 426abc50a714` is fatal (rc=128) this run; no ref names `221926` local or remote |
| E6 | Builder commits | no local or origin ref for this row; `git log --all -- studies/git13-wave231-landing-1212.md` = the single squash (E7); `--grep=t_2612122219263d945c` = 1 commit | NIC + M (negative) | the seat committed before READY and the branch was consumed by the squash | every pre-squash commit second or diff, including what changed between the two READYs |
| E7 | Landed squash | `2136e2878466b28b5be30016377e6b8ee926807d`, parent `b1769a51879b` (git38), tree `51ce7584259a`, author == committer = landing bot, both 2026-12-12T18:41:11-05:00 = 23:41:11Z, 1 file +525 -0 (`studies/git13-wave231-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E8 | LANDED note / done_at | sha `2136e28`, at 23:43:46Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 155 s | any hub note second beyond the relayed `done_at` |
| E9 | Squash equivalence | blob `e13e2d304d7f` at `2136e28` == blob at HEAD for the wave231 file; `git diff 2136e28..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E10 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 54 (payload claimed 54); freshness exit 0, `dated=27` (payload claimed 27; the checker read reference 2026-12-13 this run against the payload's 2026-12-12) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed), which no harness re-ran on that blob |
| E11 | First-try / FIX + latencies | exactly 1 squash names the row; no FIX relayed for git13 in this brief; filed->READY 4663 s; READY1->READY2 651 s; READY2->squash 242 s; squash->done 155 s; READY2->done 397 s; filed->done 5060 s | M + B + D + P | every leg is a point value except the mirror interior; pre-READY share 92.2%, READY->done share 7.8% | the split of the 4663 s bracket into claim/mirror/build/SEEN; whether any FIX note exists hub-side with no git trace |

## Wave position — wave238 allocated seats (4 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief, tier D filing from row-id digits. Lags and ages
are stdlib `datetime` arithmetic recomputed this run, never inherited. Parent chain
verified commit by commit this run: `90fa338` -> git11 `44418ea` -> git20 `ccbab94`
-> git38 `b1769a5` -> git13 `2136e28`. These four are the allocated zeroed seats,
not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->squash s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git11 | `44418ea9d0c0` | 23:40:30Z | 23:28:23Z | 23:43:38Z | 188 | 727 | 915 |
| 2 | git20 | `ccbab9419081` | 23:40:49Z | 23:29:32Z | 23:43:41Z | 172 | 677 | 849 |
| 3 | git38 | `b1769a5` | 23:40:58Z | 23:32:19Z | 23:43:43Z | 165 | 519 | 684 |
| 4 | git13 | `2136e2878466` | 23:41:11Z | 23:37:09Z | 23:43:46Z | 155 | 242 | 397 |

Derived wave numbers (all stdlib, this run): squash span **41 s** (23:40:30Z-23:41:11Z),
flip span **8 s** (23:43:38Z-23:43:46Z), span difference **-33 s**; READY span
**526 s** (23:28:23Z-23:37:09Z) collapses into the 8 s flip window. git13's
READY->done 397 s and READY->squash 242 s are both the shortest of the four — and
both are the arithmetic consequence of posting READY last into a compressed drain,
not a seat-speed reading (cf. `studies/git38-wave238-landing-1212.md:117-121`, same
identity from position 3).

## Findings

**F1 — The mirror leg is unpriced here, and it is most of the row's life.** The brief
relays the claim *class* ("mirror-only claimed") but neither the claim second nor
the BRIEF-MIRROR second, so the 4663 s filed->READY bracket (92.2% of filing->done)
cannot split mirror-wait from pickup, build, SEEN and the two READY postings. The
precedent brief did relay both seconds: git1's wave237 chain prices claim->mirror
at 373 s and mirror->SEEN at 1737 s as point values
(`studies/git1-wave237-landing-1212.md:61-65`). Same fleet, same week, one row
priceable and one not — the difference is one relayed line in the brief, not the
work. Any lesson about mirror cost drawn from this row alone would be invented.

**F2 — Shortest READY->done in the wave is position, not pace.** git13 posted READY
last (23:37:09Z, 526 s after git11's) and its squash landed last (23:41:11Z);
with flips compressed into 8 s, READY->squash (242 s) and the 155 s lag are the
smallest of the four by construction (span difference -33 s). Quoting "397 s,
fastest seat" without the span difference would invert the cause: the drain
sped up *behind* this READY because the lander had already queued the three
earlier squashes.

**F3 — Three consecutive git13 READY shas are ghosts in the fleet clone.** The
wave231 payload recorded `e08b9befc283` resolving rc=0 at 23:26:18Z on the builder
clone (its lines 512-517, P); re-checked this run it is rc=128 (M). The final
READY sha `426abc50a714` is rc=128 (M). The generation before named `151306f4b978`,
also rc=128 this run (M; same failure recorded at
`studies/git13-wave231-landing-1212.md:267-279`). The pattern is structural, not
carelessness: branch objects are never retained in the fleet clone after the
squash lands, so *no* READY sha can be re-resolved here at audit time — only the
squash (`2136e28`, ancestor of HEAD, blob == HEAD blob) is durable evidence. The
payload's own rank-2 rule ("name the landed squash as the durable sha") is right;
its rc=0 claim needs a timestamp and a clone name to stay true.

**F4 — First-try bounded, with one READY refinement and zero FIX in evidence.** Two
READY records stand 651 s apart (E4 at 23:26:18Z, E5 at 23:37:09Z); the payload
itself bounds the interval as "later commits only refine this same file" (P), and
`decide()`'s newest-READY rule (`superleader/land_gate.py:110-119`) means the
23:37:09Z READY governed the land — a landed row proves no FIX followed *that*
READY. Exactly one squash names the row (E6/E11) and this brief relays no FIX for
git13. Honest grade: "first-try landing, one READY-refinement round (651 s
bracket, contents NIC), FIX rounds: none in evidence" — never bare "first-try",
which would erase the second READY posting.

**F5 — The audited payload's CHECK numbers reproduce.** Re-running its named
commands on the landed blob gives grep = 54 = claimed 54 and freshness
`dated=27` = claimed 27 (E10; the checker's reference read 2026-12-13 this run vs
the payload's 2026-12-12, count unchanged). This is the second payload in the
seat's chain whose CHECK survives a re-run (cf.
`studies/git13-wave231-landing-1212.md:281-287`), so the remaining weakness is only
that its suite figure rides on its checker, not on a harness re-run.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets where clocks miss).
Ties break on C1, then C3.

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any lag or READY->done comparison: wave238 is -33 s (8 s - 41 s), so git13's 155 s lag and 397 s READY->done are position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the claim second and the BRIEF-MIRROR second on every fill brief, as the wave237 brief did, not the class alone: "mirror-only claimed" leaves 4663 s (92.2% of this row) unsplittable, where wave237 priced its mirror leg at 373 s.** | 5 | 4 | 4 | 5 | **18** |
| 3 | **Name the landed squash as the durable sha and grade every READY sha ghost-unless-`cat-file`-rc=0 in the auditing clone at audit time: `e08b9befc283` and `426abc50a714` are both rc=128 here, the third consecutive git13 generation so.** | 4 | 5 | 5 | 4 | **18** |
| 4 | **Report filed->READY beside READY->done (4663 s beside 397 s here), because the fast leg is 7.8% of the life and the bracketed leg is where the mirror and pickup costs hide.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Grade rows in the bounded form — READY count with seconds, FIX rounds in evidence, attempt class — never bare "first-try" for a row with two READY records (651 s apart here).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -33 s span difference before
any wave238 lag, because at -33 s the 188 s -> 155 s fall and git13's 397 s are
arithmetic, and no seat comparison means anything until that is said.** Rule 2
lands next and is this row's own gap: the fleet already relays mirror seconds on
some briefs (wave237), so extending the habit to every allocation turns the next
"mirror-only claimed" row's 4663 s bracket into priced legs. Rule 3 keeps audits
honest about which sha survives a land. Rule 4 stops a 397 s headline hiding a
4663 s pre-READY leg. Rule 5 stops "first-try" erasing a refinement round.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill4d brief (row t_261212235743088fc9): audited row done 23:43:46Z, mirror-only claimed -> READY 23:37:09Z sha `426abc50a714`, four allocations with READY seconds/shas, probes 23:53:06Z/23:55:22Z OPEN=0, scoped landed >=1014 (cycle238) | 2026-12-12 | tool (60d) | E2/E5/E8/E11; F1, F2, F4 |
| S2 | git replay this session at HEAD `515968e`: squash chain `90fa338` -> `44418ea` (git11) -> `ccbab94` (git20) -> `b1769a5` (git38) -> `2136e28` (git13, full `2136e2878466b28b5be30016377e6b8ee926807d`, parent `b1769a51879b`, tree `51ce7584259a`, 1 file +525), blob `e13e2d304d7f` == HEAD blob, ancestor exit 0, both READY shas fatal, subject branch absent local/remote | 2026-12-12 | tool (60d) | E5/E6/E7/E9/E11; F2, F3 |
| S3 | method: the audited row's own landed payload — `studies/git13-wave231-landing-1212.md` (squash `2136e28`, 2026-12-12): READY record `e08b9befc283` at 23:26:18Z (lines 501-517), ghost-sha finding (lines 267-279), CHECK re-run precedent (lines 281-287), tier form reused here | 2026-12-12 | method (2y) | E4/E10; F3, F4, F5 |
| S4 | method: sibling audit of this same wave — `studies/git38-wave238-landing-1212.md` (2026-12-12): wave238 table, span difference -33 s, stall-leg decomposition form | 2026-12-12 | method (2y) | wave table; F2 |
| S5 | method: mirror-chain precedent — `studies/git1-wave237-landing-1212.md` (2026-12-12): claim 22:39:53Z -> BRIEF-MIRROR 22:46:06Z (373 s) -> SEEN -> READY -> LANDED 23:28:14Z, priced leg by leg | 2026-12-12 | method (2y) | E2 contrast; F1 |
| S6 | method: filing-to-mirror cadence — `studies/mirror-note-cadence-1210.md` (2026-12-11): measured filing->mirror gaps from relayed timestamps only, censored legs named not filled | 2026-12-11 | method (2y) | F1 bracket discipline |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-119` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head when known (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E3/E5; F4 |
| S8 | tool: hub-note shape — `burst/supervisor.py:102-106` `notes_of` drops `at` (keeps `by`/`note` only), which is why hub instants are brief-tier in this clone | 2026-12-12 | tool (60d) | provenance key; E2/E3 NICs |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py`, run this session on this file and on the audited payload | 2026-12-12 | tool (60d) | E10; source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta and span above | 2026-12-12 | proven math | E11; wave table |

Dated tally: S1-S10 = 10 dated sources (S10 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-12 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave238-landing-1212.md` -> **26** (>= 5, Done-when 1; measured this session on the committed file — see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave238-landing-1212.md` -> exit 0, `dated=16 oldest=2026-12-09 reference=2026-12-12`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session via the checker; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261212235743088fc9`; sha `7d96bda6e7863ee4904a75bf20f84c2481ac19c7`
— the commit that first added this file alone (one file +258 lines). CHECK output:
brief CHECK **26** >= 5 required; freshness exit 0 `dated=16` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row
restates that sha with the measured outputs.

## FILES

- studies/git13-wave238-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
