# git8 wave254 landing 1212: auditing my own fill21 row t_2612130151447fb72e — SEEN+READY 03:10:24Z (relay; equals the squash second, measured), done 03:12:15Z, READY->done 111 s relayed but bounded 111-318 s, filing->READY 4720 s relayed (>= 4513 s bounded, >= 93.4% pre-READY), builder commits survive (2, restate not FIX), READY sha quoted in payload but not relayed in brief, no FIX in evidence

Study date: 2026-12-13
Seat: git8 · Audited row: t_2612130151447fb72e (SL-GOAL fill21 study row,
cycle247 replacement; its payload is `studies/git8-wave247-landing-1212.md`) ·
This (fill2, cycle254) row: t_26121303213526c981
Slug: `git8-wave254-landing-1212.md` · File: `studies/git8-wave254-landing-1212.md`
Vehicle landed by the audited row: `studies/git8-wave247-landing-1212.md`
(squash `4812b512ee97bcf5ce7a6f30884356e783bf9314`, 1 file +346 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git8-wave254-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/ | grep -c wave254` -> 0 of 823 entries;
`git log --all --oneline -- studies/git8-wave254-landing-1212.md` -> no lines.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill2 brief (cycle254 replacements); leader
  probes 2026-12-13T03:14:54Z, 2026-12-13T03:17:08Z and 2026-12-13T03:19:16Z each
  OPEN=0 for git2 and git8 (stable zero-set, three probes); scoped landed >=1142
  (cycle254). The brief allocates two seats (git2, git8) but relays READY/done
  clocks only for git8's audited row, so no cohort table is priceable from it
  (unlike the 21-seat table the fill21 brief itemised, predecessor F3). Other
  open rows at brief freeze: BURST rows claimed/todo on the 404-mirror. This
  brief relays no FIX round for git8. This worktree branch is
  `burst/t_26121303213526c981` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`.
- Repo freeze (tier M): HEAD `d55de4eb` (above); the audited squash `4812b51`
  is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this
  run), as are both builder commits.
- Wall-clock freeze (tier M): 2026-12-13T03:33:48Z (`date -u`, read this session
  before the first edit to this file). The slug keeps the fleet day `1212`;
  every clock below is stated in UTC with its date, never smoothed into the
  slug day. Note the audited squash stamps read 2026-12-12T22:10:24-05:00 in
  git, which is 2026-12-13T03:10:24Z — the same instant, two notations.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`, blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this
run; hub note instants are not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
`ls tools/test_study_door.py` -> No such file; `tools/study_freshness_check.py`
present), so this 5-part note ships inside the row's only file, as in
`studies/git8-wave247-landing-1212.md:46-91` (the audited payload itself). The
door is not claimed to pass.

- ASKS: audit my own just-landed row t_2612130151447fb72e (brief: done
  03:12:15Z on 2026-12-13, SEEN+READY 03:10:24Z, payload the wave247 study):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/sha -> LANDED note sha/at, READY->LANDED latency, first-try
  or FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave247 -> this file)
  with its point-value method, instead of rebuilding the form. What is new
  here, against the audited payload's own open gaps: (a) the READY sha half
  closed — the wave247 payload quotes a concrete builder sha and a restating
  second commit, and both builder commits survive in `--all` (the wave241
  predecessor row had neither, wave247 E4/E5); (b) the relayed READY second
  (2026-12-13T03:10:24Z) is exactly the measured squash second, so the
  READY->done point value (111 s) carries a same-second coincidence the
  predecessor never faced — priced below as an interval [111, 318] s bounded
  by code order, not as a bare point; (c) this brief itemises no cohort clocks
  (2 seats allocated, 1 clocked), so wave position is censored by design and
  the study says so instead of reconstructing a table.
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 03:10:24Z, done
  03:12:15Z, probes 03:14:54Z/03:17:08Z/03:19:16Z OPEN=0, scoped landed >=1142
  cycle254; (b) measured in this clone (M): builder commits `f66cdcf8`
  (2026-12-13T03:06:51Z, 1 file +344) and `e5c4b8e8` (2026-12-13T03:06:57Z,
  1 file +6 -4, subject "restate READY sha with measured CHECK output"),
  squash `4812b51` (parent `79ac5cfc`, both stamps 2026-12-12T22:10:24-05:00 =
  2026-12-13T03:10:24Z, 1 file +346), blob `bd30316f` at squash == blob at HEAD
  for the wave247 file (ancestor exit 0), exactly 1 squash and exactly 2
  builder commits name the audited row id in `--all`; (c) stdlib `datetime`
  arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, interior legs censored where no clock is relayed; (3) latency
  decomposition both ways (relayed point values and code-order bounds);
  (4) first-try bounded negative strengthened by surviving builder commits;
  (5) refill leg across the three OPEN=0 probes; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  legs point-valued and interval-bounded (4720 s / 111 s / 4831 s relayed;
  READY->done in [111, 318] s by code order), dated sources >=5 in-threshold
  ex proven math, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill21 row t_2612130151447fb72e posted SEEN+READY at 2026-12-13T03:10:24Z
and landed done at 2026-12-13T03:12:15Z; its payload is the wave247 study.
What does its note chain prove, what did READY->LANDED cost, was it first-try
or FIX rounds, and what should the fleet do first?

Answer in its own terms: relayed READY->done is 111 s (1m51s) as a point
value, because this brief relays the READY second (03:10:24Z); it decomposes
as READY->squash 0 s + squash->done 111 s. But the relayed READY second is
exactly the measured squash second (M), so the 0 s leg is a coincidence to
flag, not a duration: by code order (pytest, push, SEEN, READY — supervisor
`:530-538`) READY cannot precede the builder tip `e5c4b8e8` at 03:06:57Z, and
cannot follow the squash that lands it, so true READY->done lies in
[111, 318] s and READY->squash in [0, 207] s. Either bound still sits far
below the predecessor row's 1042 s READY->done / 821 s READY->squash
(wave247 F1): the landing leg shrank by at least 724 s, while filing->READY
grew by 1637-1844 s (2876 s predecessor -> [4513, 4720] s here), so
filing->done grew 913 s (3918 s -> 4831 s) and the pre-READY share rose to
>= 93.4% (97.7% on relayed clocks). The READY sha, this seat's open gap since
wave241, is half closed: the payload quotes concrete shas and both builder
commits survive in `--all`, but this brief still relays no sha for the row
(E4). There is no FIX round in evidence — one squash, and the second builder
commit is a restate, not a fix — now with the builder commits themselves as
the negative's evidence instead of their absence.

## Evidence table — audited row t_2612130151447fb72e

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:44Z (row-id digits `261213015144`) | D | the row existed from that instant | when git8 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git8 | NIC | the seat took the row between filing and the first builder commit, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor runs the suite, reads `git rev-parse HEAD`, pushes, then writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` and READY in the next statements (`burst/supervisor.py:530-538`); the brief relays "SEEN+READY 03:10:24Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, and READY follows the tip commit by construction | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T03:10:24Z (B, no sha relayed in this brief); payload quotes concrete shas — first-add `f66cdcf85e531dbc99231c59f0f34007b25b8851`, branch tip `e5c4b8e8d29c9b34f0ea19b8eaf8c202e3790528` restated with CHECK output (`studies/git8-wave247-landing-1212.md:337-342`); both commits resolvable in `--all` (M) | B (at) + P/M (sha) | the row was READY at a named second, and the sha the gate checks survives as payload text and as git objects — the wave241/wave247 gap (E4 there: sha nowhere) is closed on the payload side | that the brief's READY second names that sha (no hub note in clone); the supervisor's READY sha is the tip `e5c4b8e8` by code form (:532), never relayed here |
| E5 | Builder commits | exactly 2: `f66cdcf8` 2026-12-13T03:06:51Z (1 file +344, parent `fead2d08`) and `e5c4b8e8` 2026-12-13T03:06:57Z (1 file +6 -4, subject "restate READY sha with measured CHECK output") — 6 s apart | M | the seat committed before READY, then restated READY with measured CHECK output instead of editing after landing; the tip->READY relay gap is 207 s, inside which the supervisor's pytest+push must fit (cf. the payload's own suite claim, 148.12 s, wave247 `:331-333`) | any commit second before `f66cdcf8`, or the work split inside filing->first-commit |
| E6 | Landed squash | `4812b512ee97bcf5ce7a6f30884356e783bf9314`, parent `79ac5cfcf5881b30a40a0354be342d9443fbee80`, author == committer = landing bot, both 2026-12-12T22:10:24-05:00 = 2026-12-13T03:10:24Z, 1 file +346 -0 (`studies/git8-wave247-landing-1212.md`), subject `SL-GOAL study git8-wave247-landing-1212 [fill21] (burst agent git8, row t_2612130151447fb72e)` | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id; the squash second equals the brief-relayed READY second exactly | the builder head's bytes beyond blob equality (E8); whether the equality is a same-second landing or a relay conflation (hub note NIC) |
| E7 | LANDED note / done_at | squash `4812b51`, done_at 2026-12-13T03:12:15Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 111 s on both relayed and measured clocks | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `bd30316f` at `4812b51` == blob at HEAD for the wave247 file; `git merge-base --is-ancestor 4812b51 HEAD` exit 0 | M | the lander squashed exactly what the push carried (+346 intact) | equality against the builder's pre-squash bytes beyond the two surviving builder commits (E5) |
| E9 | First-try / FIX | exactly 1 squash names the row; exactly 2 builder commits, the second a restate (subject measured, E5); this brief relays no FIX and no BURST note for git8, and itemises no FIX-round contrast row for any seat | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-138`), now evidenced by surviving builder commits rather than their absence | a hub FIX or failed pre-READY attempt that left no relayed second; the bound is weaker than the git17-wave247 pattern where a contrast was itemised |
| E10 | Payload self-reference | correct: payload header names the audited predecessor `t_2612130039291396cb` as audited and the landing row `t_2612130151447fb72e` as "this (fill21) row" (`studies/git8-wave247-landing-1212.md:4-6`), and its READY section quotes concrete builder shas (`:337-342`) where the wave241 payload quoted none (wave247 E4) | M + P | identity resolves from the payload alone, agreeing with the squash subject; the sha-stamping habit prescribed in wave241 lesson 2 was applied by this seat one wave later | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 4720 s relayed (79m40s), bounded [4513, 4720] s by tip order; READY->squash 0 s relayed, bounded [0, 207] s; squash->done 111 s; READY->done 111 s relayed, bounded [111, 318] s; filing->done 4831 s (1h20m31s); shares of filing->done: pre-READY 97.70% relayed, >= 93.41% bounded | B + D + M | every priced leg is a point value on relayed clocks and an interval on measured bounds; the identity 0 + 111 = 111 closes on relayed clocks, and [0,207] + 111 = [111,318] closes on bounds | the split of filing->READY into claim/mirror/pulse/work (NIC, E2); which end of the interval the true READY second sits at |
| E12 | Refill leg (this fill2 row) | done 03:12:15Z -> probe1 03:14:54Z (159 s, OPEN=0) -> probe2 03:17:08Z (293 s after done, 134 s after probe1, OPEN=0) -> probe3 03:19:16Z (421 s after done, 128 s after probe2, OPEN=0) -> this row filed 2026-12-13T03:21:35Z (D, digits `261213032135`) = 560 s after done, 139 s after probe3 | B + D | a three-probe stable zero-set, filed as one batch (git2 + git8) 139 s after the third probe | the trigger instant inside the probe3->file interval |

## Findings

**F1 — READY->done collapsed to 111 s relayed, but the point value rests on a
same-second coincidence; the honest quote is the interval [111, 318] s.**
READY->squash is 0 s on relayed clocks only because the brief's READY second
(2026-12-13T03:10:24Z, B) equals the squash's measured second (E6, M) to the
second. Two readings fit the in-clone evidence and neither is provable here:
the lander squashed in the very second the READY note posted, or the relay
conflates the squash second with the READY second. Code order bounds the
truth either way: the supervisor writes READY only after pytest, push and
`rev-parse HEAD` on the tip (`burst/supervisor.py:530-538`), so READY lies in
[03:06:57Z tip, 03:10:24Z squash], READY->squash in [0, 207] s and READY->done
in [111, 318] s (E11). Even the top of that interval is 724 s below the
predecessor row's 1042 s READY->done (wave247 E11), so the landing leg did
shrink — but quoting "111 s" alone would price a coincidence as a duration,
and quoting the predecessor's exact-closure identity (821 + 221 = 1042)
here would borrow certainty the relay does not carry.

**F2 — The priced leg is again the small leg; the pre-READY share rose to
>= 93.4% while the landing leg fell.** Filing->READY is [4513, 4720] s of the
4831 s filing->done (E11): 93.41% at the bounded floor, 97.70% on relayed
clocks. Against the predecessor row (2876 s of 3918 s, 73.41%, wave247 F2),
filing->READY grew by 1637-1844 s while READY->done fell by 724-931 s and
filing->done grew by exactly 913 s. The split inside filing->READY (claim /
BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC (E2) — but unlike
the predecessor row, its tail is now partially auditable: the first builder
commit at 03:06:51Z marks work-done by construction, 4513 s after filing, so
at most the interval's head is pickup and the rest is seat-side time the
clone cannot split further. Quoting READY->done across these waves as a
speed trend would again invert the real movement: the wait grew, the
landing leg shrank.

**F3 — The READY sha gap half closed: payload fixed, brief relay still drops
it.** Wave241's rank-1 lesson (stamp the READY sha/at mechanically) went
unshipped in the wave241 payload and again in the wave247 audit of it
(wave247 F4: sha in neither artefact, no builder commit in `--all`). The
audited row is the first git8 payload to ship it: concrete first-add sha
`f66cdcf8`, a restating second commit `e5c4b8e8` 6 s later carrying measured
CHECK output (E5), both resolvable in `--all` this run. The sibling pattern
already existed (git17-wave241 quotes builder sha `edb704d8`,
`studies/git17-wave247-landing-1212.md:101,111-112`); git8 now matches it.
What did not move: this fill2 brief relays the READY second and no sha, so
the sha still reaches the next auditor only through the payload, never
through the relay that carries every other clock. Blob equality at the
squash (E8) proves the lander carried the payload intact; it cannot
retro-prove a hub READY note's sha — but with both builder commits surviving
and the supervisor's form naming the tip (`burst/supervisor.py:532,538`),
E4 is now closable to tier P/M on the payload side, tier B-only on the
brief side.

**F4 — First-try in the bounded sense, with builder-commit evidence this
time.** Exactly one squash names this row (E6) and exactly two builder
commits precede it, the second explicitly a restate ("restate READY sha with
measured CHECK output", E5) — a commit whose subject is measured, not
inferred. No FIX is relayed in this brief. The bound is still bounded: a hub
FIX that left no git trace and no relayed second is NIC by construction
(E2/E9), and this brief itemises no FIX-round contrast row (2 seats
allocated, only git8 clocked), so the negative is weaker than a brief that
names FIX rounds when they exist. Honest grade: "builder commits: 2
(first-add + restate), squash: 1, FIX rounds: none in evidence; pre-READY
interior NIC" — never bare "first-try".

**F5 — Payload self-reference and CHECK discipline held; the gate still
cannot see either (E10).** The wave247 payload names its landing row
correctly in the header (`:4-6`), quotes its READY shas (`:337-342`), and
records a full-suite CHECK with numbers (`:331-333`: 5093 passed, 4 skipped,
312 xfailed in 148.12 s) — the habit wave247 F5 asked to keep, plus the sha
habit of F3. Nothing enforces any of it: the gate reads hub notes, never
payload text (`superleader/land_gate.py:110-138` `decide()`), so a correct
header and a concrete sha are seat discipline, not checked invariants. The
6 s restate commit (E5) shows the discipline costs one commit; making the
header/sha grep a checker would make it a rule.

**F6 — Zero was confirmed three times, then refilled in one batch (E12).**
All three probes read OPEN=0 for git2 and git8, identical zero-set
(03:14:54Z, 159 s after done; 03:17:08Z, +134 s; 03:19:16Z, +128 s). This
fill2 row was filed 139 s after the third probe (560 s after the audited
done). Three probes at ~130 s spacing, then one ordered batch of the zeroed
seats, is the same recovery unit graded in wave230/wave238/wave241/wave247
(wave247 F7): price the wave, confirm zero with repeated probes, refill in
one batch. The third probe is new evidence, not redundancy — it bounds the
refill trigger to a 139 s window after a confirmed-stable zero-set.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value, an honest interval, or stop a
misreading), **C2** replayability (a second reader derives the same numbers
from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **When the relayed READY second equals the measured squash second, quote READY->done as the code-order interval, never the point: here [111, 318] s (READY in [tip 03:06:57Z, squash 03:10:24Z] by supervisor form), with the pre-READY share beside it (>= 93.4% of 4831 s). A 0 s READY->squash leg prices a coincidence, not a duration.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief: the payload side is now fixed by this seat (concrete `f66cdcf8`/`e5c4b8e8`, commits surviving in `--all`), but this brief still relays seconds only, so the next auditor depends on payload text the gate never reads.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Keep the two-commit READY pattern (first-add, then a restate 6 s later carrying measured CHECK output) and grade first-try from surviving builder commits — "2 builder commits (first-add + restate), 1 squash, FIX: none in evidence, interior NIC" — instead of grading from their absence as the predecessor row forced.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Report the pre-READY share beside every READY->done, on bounds when clocks are relayed: here it rose 73.41% -> >= 93.41% (2876 s -> [4513, 4720] s of filing->done) while READY->done fell 1042 s -> [111, 318] s; either headline alone inverts the wave's real movement.** | 5 | 4 | 4 | 5 | **18** |
| 5 | **Price the refill leg from the probes: three OPEN=0 probes 134 s / 128 s apart, batch filed 139 s after the third (560 s after done) — quote the probe->file window, never a trigger instant inside it.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: interval-bound READY->done whenever
the relayed READY second is the squash second, because 111 s is the floor of
[111, 318] s, not a measured landing duration, and the 0 s READY->squash leg
it implies is an artefact of conflated or coincident clocks.** Rule 2 lands
next: this seat has now proved the payload half twice over (sha quoted,
commits surviving); the brief relay is the remaining gap. Rule 3 keeps the
evidence grade honest now that builder commits survive. Rule 4 keeps the
93.4%+ pre-READY wait visible beside the landing headline. Rule 5 prices the
recovery unit the fleet already runs (three probes, one batch).

### First executable step (follow-up builder row)

1. **Red first:** a fixture LANDED-note report asserting it prints, per row,
   READY at+sha, squash sha+at and done_at as separate labelled clocks, and
   refuses a bare point READY->done when READY second == squash second
   without printing the code-order interval beside it. Watch it fail today:
   no in-tree reporter stamps the LANDED note from relayed clocks
   (`studies/` holds studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission, relay
   per row the READY second *and* sha, the squash sha/at separately, and the
   builder-tip second when it survives — the three clocks that bound every
   leg in E11.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, no
   READY->done is quoted as a point when its READY second equals its squash
   second, and every fill brief carries a READY sha beside its second.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-06 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill2 brief (row t_26121303213526c981): audited row done 03:12:15Z, SEEN+READY 03:10:24Z (no sha relayed), probes 03:14:54Z/03:17:08Z/03:19:16Z OPEN=0 for git2+git8, scoped landed >=1142 (cycle254) | 2026-12-13 | row `t_26121303213526c981` brief (hub) | Tool/data, within 60 d | E1/E3/E4/E7/E9/E11/E12; F1, F2, F4, F6 |
| S2 | git replay this session at HEAD `d55de4eb`: builder commits `f66cdcf8` (2026-12-13T03:06:51Z, +344) and `e5c4b8e8` (2026-12-13T03:06:57Z, +6 -4, restate subject), squash `4812b512` (parent `79ac5cfc`, both stamps 2026-12-12T22:10:24-05:00 = 2026-12-13T03:10:24Z, 1 file +346), blob `bd30316f` == HEAD blob, ancestor exit 0, exactly 1 squash + 2 builder commits name the row | 2026-12-13 | `git show -s f66cdcf e5c4b8 4812b51` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1, F3, F4 |
| S3 | method + payload: the audited row's own landed payload — `studies/git8-wave247-landing-1212.md` (squash `4812b51`, study date 2026-12-13): header `:4-6` names audited predecessor and landing row, READY section `:337-342` quotes concrete builder shas, CHECK `:331-333` records the full-suite numbers (5093 passed, 148.12 s), rank-2 lesson prescribes relaying READY sha with second | 2026-12-13 | `studies/git8-wave247-landing-1212.md` lines 4-6, 331-333, 337-342 | Method, within 2 y | E3/E4/E5/E10; F2, F3, F5 |
| S4 | method: the predecessor payload — `studies/git8-wave241-landing-1212.md` (squash `6010161`, 2026-12-12T20:41:06-05:00 = 2026-12-13T01:41:06Z): READY section `:288-291` quotes no concrete sha12 (self-referential tip-sha form); predecessor legs 2876 s / 821 s / 221 s / 1042 s | 2026-12-13 | `studies/git8-wave241-landing-1212.md` lines 4-6, 288-291 (commit `6010161`) | Method, within 2 y | E4/E10; F1, F2, F3 |
| S5 | method: the seat chain before it — `studies/git8-wave227-landing-1212.md` (squash `fe54a02861daddcb02e00def541de17b279f733d`, 2026-12-12T19:26:39-05:00 = 2026-12-13T00:26:39Z) | 2026-12-13 | `studies/git8-wave227-landing-1212.md` (commit `fe54a028`) | Method, within 2 y | E10; F2, F5 |
| S6 | method: wave247 sibling audit — `studies/git17-wave247-landing-1212.md` (squash `2c82c76`, 2026-12-12T21:26:45-05:00 = 2026-12-13T02:26:45Z): payload-quoted builder sha `edb704d8abd37075c2a5d1287498ea7b58a4f0d0` pattern at `:101,111-112` that the audited payload now matches | 2026-12-13 | `studies/git17-wave247-landing-1212.md` lines 101, 111-112 (commit `2c82c76`) | Method, within 2 y | E4/E5; F3, F4 |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): pytest at `:530`, sha from `git rev-parse HEAD` at `:532`, push at `:533`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:530-538` | Tool/data, within 60 d | E3/E11; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110-138` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9/E10; F4, F5 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, bound, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; F1, F2, F6 |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the >=5
(S10 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.
The one unresolved equality (relayed READY second == measured squash second,
2026-12-13T03:10:24Z) is flagged at E6/F1 wherever it is used, never smoothed.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave254-landing-1212.md`
  -> **37** (>= 5 required, Done-when 1; checker sub-agent measured this
  session on the final file).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave254-landing-1212.md --today 2026-12-13`
  -> exit 0, `dated=30 oldest=2026-12-06 reference=2026-12-13`, no STALE line
  (measured this session before the checker sub-agent's re-run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 80.36s** (exit 0, checker sub-agent measured this session; this study
  adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121303213526c981`; sha
`17e8789d563f244b1f0459ec9489a51de0fd385e` — the commit that first added this
file alone (one file, 312 insertions). This second commit restates that sha
with the measured CHECK output above (Done-when 3), as the audited payload
did at `studies/git8-wave247-landing-1212.md:337-342`. Audited row's landed squash
`4812b512ee97bcf5ce7a6f30884356e783bf9314` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git8-wave254-landing-1212.md (new; the only file this row adds).
